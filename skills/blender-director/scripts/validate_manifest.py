#!/usr/bin/env python3
"""Validate run-state, frame coverage, contained paths, file hashes and image headers."""
from __future__ import annotations

import argparse
import hashlib
import json
import sys
from pathlib import Path
from typing import Any, Iterable

from manifest_utils import beats_for_frame, camera_for_frame, expected_frames, is_openexr, png_dimensions, positive_finite_number, required_passes, verify_file_record
from validate_job import validate_job


def validate_run(job: Any, manifest: Any, run_root: Path, *, require_complete: bool = True, require_video: bool = False, allow_production: bool = False, job_base_dir: Path | None = None, expected_job_sha256: str | None = None) -> list[str]:
    errors = validate_job(job, allow_production=allow_production, base_dir=job_base_dir)
    if errors:
        return [f"job: {item}" for item in errors]
    if not isinstance(manifest, dict):
        return ["manifest root must be a JSON object"]
    run_root = run_root.resolve()
    if manifest.get("schema_version") != "1.0":
        errors.append("manifest schema_version must be '1.0'")
    if manifest.get("job_id") != job.get("job_id"):
        errors.append("manifest job_id does not match job")
    if manifest.get("profile") != job.get("profile"):
        errors.append("manifest profile does not match job")
    if expected_job_sha256 and manifest.get("job_sha256") != expected_job_sha256:
        errors.append("manifest job_sha256 does not match the exact job file")
    state = manifest.get("state")
    if not isinstance(state, str) or state not in {"PREPARED", "RUNNING", "PAUSED", "FAILED", "COMPLETE"}:
        errors.append("manifest state is invalid")
    if require_complete and manifest.get("state") != "COMPLETE":
        errors.append("manifest run state is not COMPLETE")

    render = manifest.get("render")
    if not isinstance(render, dict):
        errors.append("manifest render must be an object")
        render = {}
    for key in ("width", "height", "fps", "frame_start", "frame_end"):
        expected = job["render"].get(key, job["timeline"].get(key))
        if key == "fps":
            expected = job["timeline"]["fps"]
        if key in {"frame_start", "frame_end"}:
            expected = job["timeline"][key]
        value = render.get(key)
        if type(value) is not int or value != expected:
            errors.append(f"manifest render.{key} does not match job")
    expected_passes = list(job["render"]["passes"])
    if render.get("passes") != expected_passes:
        errors.append("manifest render.passes does not match job")
    scene_file = manifest.get("scene_file")
    if manifest.get("state") == "COMPLETE" and not isinstance(scene_file, dict):
        errors.append("COMPLETE manifest requires the saved scene_file record")
    if scene_file is not None:
        _, scene_error = verify_file_record(run_root, scene_file)
        if scene_error:
            errors.append(f"scene_file: {scene_error}")
        elif scene_file.get("relative_path") != "scene.blend":
            errors.append("scene_file must be stored as scene.blend under the run root")

    video = manifest.get("video")
    if video is not None:
        video_path, video_error = verify_file_record(run_root, video)
        if video_error:
            errors.append(f"video: {video_error}")
        elif video.get("relative_path") != "video/preview.mp4":
            errors.append("video must be stored as video/preview.mp4 under the run root")
        elif video_path is not None:
            try:
                with video_path.open("rb") as stream:
                    signature = stream.read(12)
            except OSError as exc:
                errors.append(f"video: cannot read MP4 file: {exc}")
            else:
                if len(signature) < 8 or signature[4:8] != b"ftyp":
                    errors.append("video file has no MP4 ftyp signature")
            if video.get("fps") != job["timeline"]["fps"] or video.get("frame_count") != len(expected_frames(job)):
                errors.append("video metadata does not match the selected timeline")

    frame_records = manifest.get("frames")
    if not isinstance(frame_records, list):
        errors.append("manifest frames must be an array")
        return errors
    frame_numbers = [item.get("frame") for item in frame_records if isinstance(item, dict)]
    if len(frame_numbers) != len(frame_records) or any(not isinstance(value, int) or isinstance(value, bool) for value in frame_numbers):
        errors.append("manifest frame records must be objects with integer frame numbers")
        return errors
    if len(frame_numbers) != len(set(frame_numbers)):
        errors.append("manifest frame records must have unique frame numbers")
        return errors
    expected = expected_frames(job)
    if frame_numbers != expected:
        errors.append("manifest frame records do not exactly match the selected job frames in order")

    required = required_passes(job)
    for record in frame_records:
        frame = record.get("frame")
        if frame not in expected:
            continue
        try:
            expected_camera = camera_for_frame(job, frame)
        except ValueError as exc:
            errors.append(str(exc))
            continue
        if set(record.keys()) != {"frame", "state", "camera_id", "beat_ids", "outputs", "render_seconds"} and record.get("state") == "COMPLETE":
            errors.append(f"frame {frame}: COMPLETE frame record keys do not match the manifest contract")
        if record.get("camera_id") != expected_camera:
            errors.append(f"frame {frame}: manifest camera_id does not match camera cut")
        if record.get("beat_ids") != beats_for_frame(job, frame):
            errors.append(f"frame {frame}: manifest beat_ids do not match the referenced camera cut")
        state = record.get("state")
        if not isinstance(state, str) or state not in {"PENDING", "RENDERING", "COMPLETE", "FAILED"}:
            errors.append(f"frame {frame}: state is invalid")
            continue
        if state != "COMPLETE":
            if require_complete:
                errors.append(f"frame {frame}: state is {state}, not COMPLETE")
            continue
        elapsed = record.get("render_seconds")
        if not positive_finite_number(elapsed):
            errors.append(f"frame {frame}: render_seconds must be a finite positive measurement")
        outputs = record.get("outputs")
        if not isinstance(outputs, dict):
            errors.append(f"frame {frame}: outputs must be an object")
            continue
        if set(outputs) != {item.lower() for item in required}:
            errors.append(f"frame {frame}: output pass keys do not exactly match the job")
        for pass_name in sorted(required):
            output = outputs.get(pass_name.lower())
            if not isinstance(output, dict):
                errors.append(f"frame {frame}: missing {pass_name} output record")
                continue
            expected_relative = (
                f"frames/rgb/frame_{frame:06d}.png"
                if pass_name == "RGB"
                else f"frames/{pass_name.lower()}/frame_{frame:06d}.exr"
            )
            if output.get("relative_path") != expected_relative:
                errors.append(f"frame {frame} {pass_name}: path does not match the frame naming contract")
                continue
            path, file_error = verify_file_record(run_root, output)
            if file_error:
                errors.append(f"frame {frame} {pass_name}: {file_error}")
                continue
            if pass_name == "RGB":
                try:
                    dimensions = png_dimensions(path)
                except (OSError, ValueError) as exc:
                    errors.append(f"frame {frame} RGB: {exc}")
                    continue
                if dimensions != (job["render"]["width"], job["render"]["height"]):
                    errors.append(f"frame {frame} RGB: dimensions {dimensions} do not match job")
            elif not is_openexr(path):
                errors.append(f"frame {frame} {pass_name}: OpenEXR magic/header signature not found")
        if "NORMAL" in required and not isinstance(outputs.get("normal"), dict):
            errors.append(f"frame {frame}: requested NORMAL output is missing")

    if require_complete and not errors and manifest.get("state") != "COMPLETE":
        errors.append("all frames may be complete, but manifest state must be COMPLETE")
    if require_video and job["output"].get("mp4_preview") is not True:
        errors.append("--require-video is valid only when job.output.mp4_preview is true")
    if require_video and not isinstance(video, dict):
        errors.append("final preview QA requires assembled MP4 video metadata")
    return errors


def main(argv: Iterable[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--job", type=Path, required=True)
    parser.add_argument("--manifest", type=Path, required=True)
    parser.add_argument("--run-root", type=Path, required=True)
    parser.add_argument("--allow-incomplete", action="store_true", help="inspect a resumable partial run without claiming completion")
    parser.add_argument("--require-video", action="store_true", help="require verified MP4 metadata after assembly for a preview job")
    parser.add_argument("--allow-production", action="store_true", help="requires the separately supplied local approval and benchmark fields")
    args = parser.parse_args(argv)
    try:
        job_bytes = args.job.read_bytes()
        job = json.loads(job_bytes.decode("utf-8"))
        manifest = json.loads(args.manifest.read_text(encoding="utf-8"))
    except (OSError, UnicodeError, json.JSONDecodeError) as exc:
        print(f"ERROR: cannot read job/manifest: {exc}", file=sys.stderr)
        return 2
    errors = validate_run(
        job,
        manifest,
        args.run_root,
        require_complete=not args.allow_incomplete,
        require_video=args.require_video,
        allow_production=args.allow_production,
        job_base_dir=args.job.resolve().parent,
        expected_job_sha256=hashlib.sha256(job_bytes).hexdigest(),
    )
    if errors:
        for error in errors:
            print(f"ERROR: {error}", file=sys.stderr)
        return 2
    print(f"Manifest checks passed for {job['job_id']} ({manifest['state']})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
