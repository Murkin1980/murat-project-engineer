"""Pure-Python helpers shared by the Blender builder, QA, and ffmpeg encoder."""
from __future__ import annotations

import hashlib
import json
import math
import os
import re
import struct
from datetime import datetime, timezone
from pathlib import Path, PurePosixPath
from typing import Any

PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"
OPENEXR_MAGIC = b"\x76\x2f\x31\x01"


def utc_now() -> str:
    return datetime.now(timezone.utc).isoformat(timespec="seconds").replace("+00:00", "Z")


def positive_finite_number(value: Any) -> bool:
    if not isinstance(value, (int, float)) or isinstance(value, bool):
        return False
    try:
        return value > 0 and math.isfinite(value)
    except (OverflowError, TypeError, ValueError):
        return False


def atomic_write_json(path: Path, value: Any) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    temporary = path.with_name(path.name + ".tmp")
    temporary.write_text(json.dumps(value, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    os.replace(temporary, path)


def sha256_file(path: Path, block_size: int = 1024 * 1024) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        while True:
            chunk = stream.read(block_size)
            if not chunk:
                break
            digest.update(chunk)
    return digest.hexdigest()


def safe_relative_path(root: Path, relative: str) -> Path:
    """Resolve a manifest path under root; reject absolute paths and traversal."""
    if not isinstance(relative, str) or not relative or "\\" in relative or "\x00" in relative:
        raise ValueError("manifest path must be a non-empty relative POSIX path")
    posix = PurePosixPath(relative)
    if posix.is_absolute() or (len(relative) >= 2 and relative[1] == ":"):
        raise ValueError("absolute paths are forbidden in the run manifest")
    reserved = {"CON", "PRN", "AUX", "NUL", *(f"COM{i}" for i in range(1, 10)), *(f"LPT{i}" for i in range(1, 10))}
    for part in relative.split("/"):
        if not re.fullmatch(r"[A-Za-z0-9_.-]+", part) or part in {".", ".."} or part.endswith("."):
            raise ValueError("manifest path contains an unsafe path segment")
        if part.split(".", 1)[0].upper() in reserved:
            raise ValueError("manifest path contains a Windows-reserved path segment")
    try:
        root_resolved = root.resolve()
        target = (root_resolved / Path(*posix.parts)).resolve()
    except (OSError, RuntimeError, ValueError) as exc:
        raise ValueError(f"manifest path cannot be resolved safely: {exc}") from exc
    try:
        target.relative_to(root_resolved)
    except ValueError as exc:
        raise ValueError("manifest path resolves outside the run root") from exc
    return target


def file_record(root: Path, file_path: Path) -> dict[str, Any]:
    root_resolved = root.resolve()
    file_resolved = file_path.resolve()
    try:
        relative = file_resolved.relative_to(root_resolved).as_posix()
    except ValueError as exc:
        raise ValueError(f"output is outside run root: {file_path}") from exc
    if not file_resolved.is_file():
        raise ValueError(f"output is not a regular file: {relative}")
    size = file_resolved.stat().st_size
    if size <= 0:
        raise ValueError(f"output is empty: {relative}")
    return {"relative_path": relative, "size_bytes": size, "sha256": sha256_file(file_resolved)}


def verify_file_record(root: Path, record: Any) -> tuple[Path | None, str | None]:
    if not isinstance(record, dict):
        return None, "file record is not an object"
    try:
        path = safe_relative_path(root, record.get("relative_path"))
    except (TypeError, ValueError) as exc:
        return None, str(exc)
    try:
        if not path.is_file():
            return None, f"missing file: {record.get('relative_path')}"
        size = path.stat().st_size
        if size <= 0 or not isinstance(record.get("size_bytes"), int) or isinstance(record.get("size_bytes"), bool) or record.get("size_bytes") != size:
            return None, f"size mismatch or empty file: {record.get('relative_path')}"
        expected_hash = record.get("sha256")
        if not isinstance(expected_hash, str) or sha256_file(path) != expected_hash:
            return None, f"SHA-256 mismatch: {record.get('relative_path')}"
    except OSError as exc:
        return None, f"cannot read file record target: {exc}"
    return path, None


def png_dimensions(path: Path) -> tuple[int, int]:
    with path.open("rb") as stream:
        header = stream.read(24)
    if len(header) != 24 or header[:8] != PNG_SIGNATURE or header[12:16] != b"IHDR":
        raise ValueError(f"not a valid PNG header: {path.name}")
    width, height = struct.unpack(">II", header[16:24])
    if width <= 0 or height <= 0:
        raise ValueError(f"invalid PNG dimensions: {path.name}")
    return width, height


def is_openexr(path: Path) -> bool:
    try:
        with path.open("rb") as stream:
            return stream.read(4) == OPENEXR_MAGIC
    except OSError:
        return False


def expected_frames(job: dict[str, Any]) -> list[int]:
    timeline = job["timeline"]
    selection = timeline["frame_selection"]
    if selection["mode"] == "CONTROL_FRAMES":
        return list(selection["frames"])
    return list(range(timeline["frame_start"], timeline["frame_end"] + 1))


def camera_for_frame(job: dict[str, Any], frame: int) -> str:
    for cut in job["scene"]["camera_cuts"]:
        if cut["start_frame"] <= frame <= cut["end_frame"]:
            return cut["camera_id"]
    raise ValueError(f"no camera cut covers frame {frame}")


def beats_for_frame(job: dict[str, Any], frame: int) -> list[str]:
    for cut in job["scene"]["camera_cuts"]:
        if cut["start_frame"] <= frame <= cut["end_frame"]:
            return list(cut["beat_ids"])
    raise ValueError(f"no camera cut covers frame {frame}")


def required_passes(job: dict[str, Any]) -> set[str]:
    return set(job["render"]["passes"])
