#!/usr/bin/env python3
"""Assemble a validated contiguous RGB sequence with an already-installed ffmpeg."""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import re
import shutil
import subprocess
import sys
from pathlib import Path
from typing import Iterable

from manifest_utils import atomic_write_json, beats_for_frame, camera_for_frame, file_record, png_dimensions, positive_finite_number, safe_relative_path
from validate_job import validate_job
from validate_manifest import validate_run


def build_ffmpeg_argv(ffmpeg: str, rgb_pattern: str, start_frame: int, frame_count: int, fps: int, output_path: str) -> list[str]:
    return [
        ffmpeg,
        "-hide_banner",
        "-loglevel", "error",
        "-xerror",
        "-nostdin",
        "-y",
        "-framerate", str(fps),
        "-start_number", str(start_frame),
        "-i", rgb_pattern,
        "-progress", "pipe:1",
        "-nostats",
        "-frames:v", str(frame_count),
        "-an",
        "-c:v", "libx264",
        "-preset", "medium",
        "-crf", "20",
        "-pix_fmt", "yuv420p",
        "-movflags", "+faststart",
        "-f", "mp4",
        output_path,
    ]


def encoded_frame_count(progress_output: str) -> int | None:
    values = re.findall(r"(?m)^frame=\s*(\d+)\s*$", progress_output)
    return int(values[-1]) if values else None


def assemble(job_path: Path, manifest_path: Path, run_root: Path, ffmpeg: str | None, *, overwrite: bool = False, timeout_seconds: int = 3600, allow_production: bool = False) -> Path:
    job_bytes = job_path.read_bytes()
    job = json.loads(job_bytes.decode("utf-8"))
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    job_errors = validate_job(job, allow_production=allow_production, base_dir=job_path.resolve().parent)
    if job_errors:
        raise ValueError("job preflight failed: " + "; ".join(job_errors))
    if job["profile"] == "SMOKE":
        raise ValueError("SMOKE is a control-frame-only profile and does not produce MP4")
    if job["output"].get("mp4_preview") is not True:
        raise ValueError("job.output.mp4_preview must be true before MP4 assembly")
    issues = validate_run(
        job,
        manifest,
        run_root,
        require_complete=True,
        allow_production=allow_production,
        job_base_dir=job_path.resolve().parent,
        expected_job_sha256=hashlib.sha256(job_bytes).hexdigest(),
    )
    if issues:
        raise ValueError("run QA failed: " + "; ".join(issues))

    binary = ffmpeg or shutil.which("ffmpeg") or shutil.which("ffmpeg.exe")
    if not binary:
        raise FileNotFoundError("ffmpeg not found; install it separately and put it on PATH")
    encoders = subprocess.run([binary, "-hide_banner", "-encoders"], capture_output=True, text=True, errors="replace", timeout=20, check=False)
    if encoders.returncode != 0 or not re.search(r"\blibx264\b", encoders.stdout + encoders.stderr):
        raise RuntimeError("installed ffmpeg does not report the libx264 encoder")

    run_root = run_root.resolve()
    frame_numbers = [item["frame"] for item in manifest["frames"]]
    if not frame_numbers or frame_numbers != list(range(frame_numbers[0], frame_numbers[-1] + 1)):
        raise ValueError("MP4 assembly requires a contiguous sequence; control-frame gaps cannot be encoded as a full preview")
    rgb_records = [item["outputs"]["rgb"] for item in manifest["frames"]]
    expected_paths = [f"frames/rgb/frame_{frame:06d}.png" for frame in frame_numbers]
    if [item.get("relative_path") for item in rgb_records] != expected_paths:
        raise ValueError("RGB frame paths do not match the package's contiguous frame naming contract")
    for frame, frame_record, record in zip(frame_numbers, manifest["frames"], rgb_records):
        elapsed = frame_record.get("render_seconds")
        if not positive_finite_number(elapsed):
            raise ValueError(f"frame {frame} lacks a finite positive render-time measurement")
        if frame_record.get("camera_id") != camera_for_frame(job, frame) or frame_record.get("beat_ids") != beats_for_frame(job, frame):
            raise ValueError(f"frame {frame} metadata does not match the job camera/beat contract")
        path = safe_relative_path(run_root, record["relative_path"])
        if png_dimensions(path) != (job["render"]["width"], job["render"]["height"]):
            raise ValueError(f"RGB frame {frame} dimensions changed after validation")

    output_rel = "video/preview.mp4"
    output_path = safe_relative_path(run_root, output_rel)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    if output_path.exists() and not overwrite:
        raise FileExistsError(f"{output_rel} already exists; pass --overwrite to replace it")
    temporary = output_path.with_name("preview.tmp.mp4")
    if temporary.exists():
        temporary.unlink()
    rgb_pattern = (run_root / "frames" / "rgb" / "frame_%06d.png").as_posix()
    argv = build_ffmpeg_argv(binary, rgb_pattern, frame_numbers[0], len(frame_numbers), job["timeline"]["fps"], temporary.as_posix())
    print("Running ffmpeg with an argument list (no shell):")
    print(" ".join(f'"{arg}"' if " " in arg else arg for arg in argv))
    result = subprocess.run(argv, capture_output=True, text=True, errors="replace", timeout=timeout_seconds, check=False)
    if result.returncode != 0:
        temporary.unlink(missing_ok=True)
        tail = (result.stderr or result.stdout)[-3000:]
        raise RuntimeError(f"ffmpeg exited {result.returncode}: {tail}")
    encoded_frames = encoded_frame_count(result.stdout)
    if encoded_frames != len(frame_numbers):
        temporary.unlink(missing_ok=True)
        raise RuntimeError(f"ffmpeg reported {encoded_frames!r} encoded frames; expected {len(frame_numbers)}")
    if not temporary.is_file() or temporary.stat().st_size <= 0:
        raise RuntimeError("ffmpeg returned success but created no MP4")
    with temporary.open("rb") as stream:
        header = stream.read(12)
    if len(header) < 8 or header[4:8] != b"ftyp":
        temporary.unlink(missing_ok=True)
        raise RuntimeError("ffmpeg output has no MP4 ftyp signature")
    os.replace(temporary, output_path)
    manifest["video"] = {
        **file_record(run_root, output_path),
        "fps": job["timeline"]["fps"],
        "frame_count": len(frame_numbers),
    }
    atomic_write_json(manifest_path, manifest)
    return output_path


def main(argv: Iterable[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--job", type=Path, required=True)
    parser.add_argument("--manifest", type=Path, required=True)
    parser.add_argument("--run-root", type=Path, required=True)
    parser.add_argument("--ffmpeg")
    parser.add_argument("--overwrite", action="store_true")
    parser.add_argument("--allow-production", action="store_true")
    parser.add_argument("--timeout-seconds", type=int, default=3600)
    args = parser.parse_args(argv)
    if not 1 <= args.timeout_seconds <= 24 * 3600:
        parser.error("--timeout-seconds must be between 1 and 86400")
    try:
        result = assemble(
            args.job,
            args.manifest,
            args.run_root,
            args.ffmpeg,
            overwrite=args.overwrite,
            timeout_seconds=args.timeout_seconds,
            allow_production=args.allow_production,
        )
    except (OSError, ValueError, RuntimeError, subprocess.TimeoutExpired) as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 2
    print(f"MP4 assembled: {result}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
