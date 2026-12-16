#!/usr/bin/env python3
"""Report local render prerequisites and best-effort hardware data; install nothing."""
from __future__ import annotations

import argparse
import ctypes
import json
import os
import platform
import re
import shutil
import subprocess
import sys
from pathlib import Path
from typing import Any, Iterable


def _run(argv: list[str], timeout: int = 15) -> subprocess.CompletedProcess[str] | None:
    try:
        return subprocess.run(argv, capture_output=True, text=True, errors="replace", timeout=timeout, check=False)
    except (OSError, subprocess.TimeoutExpired):
        return None


def _version(binary: str | None, label: str) -> dict[str, Any]:
    if not binary:
        return {"available": False, "version": None, "error": f"{label} not found on PATH or at the supplied path"}
    # Some recent Windows FFmpeg builds print the version correctly for the
    # GNU-style long option but return a non-zero compatibility code. The
    # short option is equivalent and returns a normal success code.
    version_flag = "-version" if label == "ffmpeg" else "--version"
    result = _run([binary, version_flag], timeout=20)
    if result is None:
        return {"available": False, "version": None, "error": f"could not start {label} or its version check timed out"}
    text = (result.stdout or result.stderr).strip()
    version_line = text.splitlines()[0] if text else None
    return {
        "available": result.returncode == 0,
        "version": version_line,
        "error": None if result.returncode == 0 else f"{label} --version exited {result.returncode}",
    }


def _ram_total_mb() -> int | None:
    if os.name == "nt":
        class MemoryStatusEx(ctypes.Structure):
            _fields_ = [
                ("dwLength", ctypes.c_ulong),
                ("dwMemoryLoad", ctypes.c_ulong),
                ("ullTotalPhys", ctypes.c_ulonglong),
                ("ullAvailPhys", ctypes.c_ulonglong),
                ("ullTotalPageFile", ctypes.c_ulonglong),
                ("ullAvailPageFile", ctypes.c_ulonglong),
                ("ullTotalVirtual", ctypes.c_ulonglong),
                ("ullAvailVirtual", ctypes.c_ulonglong),
                ("ullAvailExtendedVirtual", ctypes.c_ulonglong),
            ]

        try:
            status = MemoryStatusEx()
            status.dwLength = ctypes.sizeof(status)
            if ctypes.windll.kernel32.GlobalMemoryStatusEx(ctypes.byref(status)):
                return int(status.ullTotalPhys // (1024 * 1024))
        except (AttributeError, OSError):
            return None
        return None

    try:
        for line in Path("/proc/meminfo").read_text(encoding="ascii").splitlines():
            if line.startswith("MemTotal:"):
                return int(line.split()[1]) // 1024
    except (OSError, ValueError, IndexError):
        pass
    try:
        page_size = os.sysconf("SC_PAGE_SIZE")
        pages = os.sysconf("SC_PHYS_PAGES")
        return int(page_size * pages // (1024 * 1024))
    except (ValueError, OSError, AttributeError):
        return None


def _nvidia_gpus() -> list[dict[str, Any]]:
    binary = shutil.which("nvidia-smi")
    if not binary:
        return []
    result = _run(
        [binary, "--query-gpu=name,memory.total,driver_version", "--format=csv,noheader,nounits"],
        timeout=8,
    )
    if result is None or result.returncode != 0:
        return []
    gpus: list[dict[str, Any]] = []
    for line in result.stdout.splitlines():
        columns = [part.strip() for part in line.split(",")]
        if len(columns) < 3:
            continue
        try:
            memory = int(columns[1])
        except ValueError:
            memory = None
        gpus.append({"name": columns[0], "vram_mb": memory, "driver": columns[2], "method": "NVIDIA_SMI"})
    return gpus


def _windows_gpu_estimate() -> list[dict[str, Any]]:
    if os.name != "nt":
        return []
    powershell = shutil.which("powershell.exe") or shutil.which("pwsh.exe")
    if not powershell:
        return []
    command = "Get-CimInstance Win32_VideoController | Select-Object Name,AdapterRAM | ConvertTo-Json -Compress"
    result = _run([powershell, "-NoProfile", "-NonInteractive", "-Command", command], timeout=12)
    if result is None or result.returncode != 0 or not result.stdout.strip():
        return []
    try:
        data = json.loads(result.stdout)
    except json.JSONDecodeError:
        return []
    if isinstance(data, dict):
        data = [data]
    gpus = []
    for item in data if isinstance(data, list) else []:
        if not isinstance(item, dict) or not item.get("Name"):
            continue
        try:
            adapter_bytes = int(item.get("AdapterRAM") or 0)
            memory_mb = adapter_bytes // (1024 * 1024) if adapter_bytes > 0 else None
        except (TypeError, ValueError):
            memory_mb = None
        gpus.append({"name": str(item["Name"]), "vram_mb": memory_mb, "driver": None, "method": "WINDOWS_WMI_ESTIMATE"})
    return gpus


def _gpu_report() -> dict[str, Any]:
    gpus = _nvidia_gpus()
    method = "NVIDIA_SMI"
    if not gpus:
        gpus = _windows_gpu_estimate()
        method = "WINDOWS_WMI_ESTIMATE" if gpus else "UNAVAILABLE"
    return {
        "detection_method": method,
        "gpus": gpus,
        "warning": "WMI AdapterRAM is an estimate and may be capped or inaccurate; no GPU benchmark was run."
        if method == "WINDOWS_WMI_ESTIMATE"
        else ("No GPU/VRAM detector succeeded; values are unknown, not zero." if not gpus else None),
    }


def _encoder_available(ffmpeg_path: str | None, encoder: str) -> bool | None:
    if not ffmpeg_path:
        return None
    result = _run([ffmpeg_path, "-hide_banner", "-encoders"], timeout=20)
    if result is None or result.returncode != 0:
        return None
    return bool(re.search(rf"\b{re.escape(encoder)}\b", result.stdout + result.stderr))


def inspect(*, blender_path: str | None = None, ffmpeg_path: str | None = None, check_encoder: bool = False) -> dict[str, Any]:
    blender = blender_path or shutil.which("blender") or shutil.which("blender.exe")
    ffmpeg = ffmpeg_path or shutil.which("ffmpeg") or shutil.which("ffmpeg.exe")
    gpu = _gpu_report()
    report: dict[str, Any] = {
        "schema_version": "1.0",
        "platform": platform.platform(),
        "cpu_logical_count": os.cpu_count(),
        "ram_total_mb": _ram_total_mb(),
        "gpu": gpu,
        "blender": _version(blender, "Blender"),
        "ffmpeg": _version(ffmpeg, "ffmpeg"),
    }
    if check_encoder:
        report["ffmpeg"]["libx264_available"] = _encoder_available(ffmpeg, "libx264")
    report["requirements_met"] = bool(report["blender"]["available"])
    if check_encoder:
        report["requirements_met"] = report["requirements_met"] and bool(report["ffmpeg"]["available"]) and report["ffmpeg"].get("libx264_available") is True
    return report


def _atomic_json(path: Path, value: Any) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    temporary = path.with_name(path.name + ".tmp")
    temporary.write_text(json.dumps(value, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    os.replace(temporary, path)


def main(argv: Iterable[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--blender", help="optional installed Blender executable path")
    parser.add_argument("--ffmpeg", help="optional installed ffmpeg executable path")
    parser.add_argument("--require-blender", action="store_true")
    parser.add_argument("--require-ffmpeg", action="store_true")
    parser.add_argument("--require-libx264", action="store_true")
    parser.add_argument("--json-out", type=Path)
    args = parser.parse_args(argv)
    report = inspect(blender_path=args.blender, ffmpeg_path=args.ffmpeg, check_encoder=args.require_libx264)
    print(json.dumps(report, indent=2, ensure_ascii=False))
    if args.json_out:
        _atomic_json(args.json_out, report)
    if args.require_blender and not report["blender"]["available"]:
        return 2
    if args.require_ffmpeg and not report["ffmpeg"]["available"]:
        return 3
    if args.require_libx264 and report["ffmpeg"].get("libx264_available") is not True:
        return 4
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
