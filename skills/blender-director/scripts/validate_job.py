#!/usr/bin/env python3
"""Dependency-free semantic preflight for the Blender Director job schema."""
from __future__ import annotations

import argparse
import hashlib
import json
import math
import re
import sys
from pathlib import Path, PurePosixPath
from typing import Any, Iterable

PROFILE_SETTINGS = {
    "SMOKE": {"width": 640, "height": 360, "fps": 16, "mode": "CONTROL_FRAMES"},
    "PREVIEW": {"width": 832, "height": 480, "fps": 16, "mode": "ALL"},
    "PRODUCTION": {"width": 1920, "height": 1080, "fps": 24, "mode": "ALL"},
}
CAMERA_IDS = {"wide", "two-shot", "close-up"}
SHA256_RE = re.compile(r"^[a-f0-9]{64}$")
JOB_ID_RE = re.compile(r"^[a-z0-9][a-z0-9-]{2,63}$")


def _is_int(value: Any) -> bool:
    return isinstance(value, int) and not isinstance(value, bool)


def _check_keys(value: Any, required: set[str], allowed: set[str], label: str, errors: list[str]) -> None:
    if not isinstance(value, dict):
        return
    missing = required - value.keys()
    unknown = value.keys() - allowed
    if missing:
        errors.append(f"{label} is missing required keys: {', '.join(sorted(missing))}")
    if unknown:
        errors.append(f"{label} has unsupported keys: {', '.join(sorted(unknown))}")


def _finite_number(value: Any) -> bool:
    if not isinstance(value, (int, float)) or isinstance(value, bool):
        return False
    try:
        return math.isfinite(value)
    except (OverflowError, TypeError, ValueError):
        return False


def _valid_vec3(value: Any) -> bool:
    return isinstance(value, list) and len(value) == 3 and all(_finite_number(x) for x in value)


def _safe_relative_output(value: Any) -> bool:
    if not isinstance(value, str) or not value or len(value) > 240 or "\\" in value or "\x00" in value:
        return False
    path = PurePosixPath(value)
    if path.is_absolute() or re.match(r"^[A-Za-z]:", value):
        return False
    reserved = {"CON", "PRN", "AUX", "NUL", *(f"COM{i}" for i in range(1, 10)), *(f"LPT{i}" for i in range(1, 10))}
    for part in value.split("/"):
        if part in {"", ".", ".."} or not re.fullmatch(r"[A-Za-z0-9_.-]+", part) or part.endswith("."):
            return False
        if part.split(".", 1)[0].upper() in reserved:
            return False
    return True


def _benchmark_file_error(reference: Any, expected_sha256: Any, base_dir: Path | None) -> str | None:
    if not isinstance(reference, str) or not reference.lower().endswith(".json") or not _safe_relative_output(reference):
        return "production benchmark_ref must be a safe relative JSON file path"
    path_part = PurePosixPath(reference)
    if path_part.is_absolute() or any(part in {"", ".", ".."} for part in reference.split("/")) or (len(reference) > 1 and reference[1] == ":"):
        return "production benchmark_ref must stay inside the job directory"
    if base_dir is None:
        return "production benchmark_ref cannot be checked without the job directory"
    try:
        root = base_dir.resolve()
        target = (root / Path(*path_part.parts)).resolve()
    except (OSError, RuntimeError, ValueError) as exc:
        return f"production benchmark_ref cannot be resolved safely: {exc}"
    try:
        target.relative_to(root)
    except ValueError:
        return "production benchmark_ref resolves outside the job directory"
    try:
        is_file = target.is_file()
    except OSError as exc:
        return f"production benchmark report cannot be inspected: {exc}"
    if not is_file:
        return "production benchmark report file does not exist"
    if not isinstance(expected_sha256, str) or not SHA256_RE.fullmatch(expected_sha256):
        return "production benchmark_sha256 must be a 64-character lowercase SHA-256"
    try:
        report_bytes = target.read_bytes()
        report = json.loads(report_bytes.decode("utf-8"))
    except OSError as exc:
        return f"production benchmark report cannot be read: {exc}"
    except (UnicodeError, json.JSONDecodeError) as exc:
        return f"production benchmark report must be valid UTF-8 JSON: {exc}"
    if not isinstance(report, dict):
        return "production benchmark report must be a JSON object"
    actual = hashlib.sha256(report_bytes).hexdigest()
    if actual != expected_sha256:
        return "production benchmark_sha256 does not match the referenced report"
    return None


def validate_job(job: Any, *, allow_production: bool = False, base_dir: Path | None = None) -> list[str]:
    """Return semantic errors; an empty list means this package's preflight passes.

    This intentionally checks only the Blender Director contract's safety-critical
    invariants. Use a Draft 2020-12 validator separately for full JSON Schema checks.
    """
    errors: list[str] = []
    if not isinstance(job, dict):
        return ["job root must be a JSON object"]
    _check_keys(
        job,
        {"schema_version", "job_id", "profile", "scene", "timeline", "render", "output", "resume", "production_gate"},
        {"schema_version", "job_id", "profile", "scene", "timeline", "render", "output", "resume", "production_gate", "source_refs"},
        "job",
        errors,
    )

    if job.get("schema_version") != "1.0":

        errors.append("schema_version must be '1.0'")
    job_id = job.get("job_id")
    if not isinstance(job_id, str) or not JOB_ID_RE.fullmatch(job_id):
        errors.append("job_id must be 3-64 lowercase letters, digits, or hyphens and start alphanumeric")

    profile = job.get("profile")
    settings = PROFILE_SETTINGS.get(profile) if isinstance(profile, str) else None
    if settings is None:
        errors.append("profile must be SMOKE, PREVIEW, or PRODUCTION")

    scene = job.get("scene")
    if not isinstance(scene, dict):
        errors.append("scene must be an object")
        scene = {}
    _check_keys(scene, {"scene_id", "title", "output_class", "characters", "cameras", "camera_cuts"}, {"scene_id", "title", "output_class", "characters", "cameras", "camera_cuts"}, "scene", errors)
    if not isinstance(scene.get("scene_id"), str) or not 3 <= len(scene.get("scene_id", "")) <= 120:
        errors.append("scene.scene_id must contain 3-120 characters")
    if not isinstance(scene.get("title"), str) or not 1 <= len(scene.get("title", "")) <= 160:
        errors.append("scene.title must contain 1-160 characters")
    if not isinstance(scene.get("output_class"), str) or scene.get("output_class") not in {"SYNTHETIC_TEST", "APPROVED_PREVIS"}:
        errors.append("scene.output_class must be SYNTHETIC_TEST or APPROVED_PREVIS")
    characters = scene.get("characters")
    if not isinstance(characters, list) or len(characters) != 2:
        errors.append("scene.characters must contain exactly two generic placeholders")
    else:
        ids: list[str] = []
        for index, character in enumerate(characters):
            if not isinstance(character, dict):
                errors.append(f"scene.characters[{index}] must be an object")
                continue
            _check_keys(character, {"character_id", "kind", "label", "color_hex", "origin"}, {"character_id", "kind", "label", "color_hex", "origin"}, f"scene.characters[{index}]", errors)
            if not isinstance(character.get("label"), str) or not 1 <= len(character.get("label", "")) <= 60:
                errors.append(f"scene.characters[{index}].label must contain 1-60 characters")
            if not isinstance(character.get("color_hex"), str) or not re.fullmatch(r"#[0-9A-Fa-f]{6}", character.get("color_hex", "")):
                errors.append(f"scene.characters[{index}].color_hex must be #RRGGBB")
            if not _valid_vec3(character.get("origin")):
                errors.append(f"scene.characters[{index}].origin must have three numeric values")
            character_id = character.get("character_id")
            if not isinstance(character_id, str) or not re.fullmatch(r"^[a-z0-9][a-z0-9_-]*$", character_id):
                errors.append(f"scene.characters[{index}].character_id has invalid syntax")
            else:
                ids.append(character_id)
            if character.get("kind") != "GENERIC_PLACEHOLDER":
                errors.append(f"scene.characters[{index}].kind must be GENERIC_PLACEHOLDER")
        if len(ids) != len(set(ids)):
            errors.append("character_id values must be unique")

    cameras = scene.get("cameras")
    camera_ids: list[str] = []
    if not isinstance(cameras, list) or len(cameras) != 3:
        errors.append("scene.cameras must contain exactly three camera definitions")
    else:
        for index, camera in enumerate(cameras):
            if not isinstance(camera, dict):
                errors.append(f"scene.cameras[{index}] must be an object")
                continue
            _check_keys(camera, {"camera_id", "location", "target", "lens_mm"}, {"camera_id", "location", "target", "lens_mm"}, f"scene.cameras[{index}]", errors)
            if not _valid_vec3(camera.get("location")) or not _valid_vec3(camera.get("target")):
                errors.append(f"scene.cameras[{index}] location and target must be numeric vec3 values")
            lens = camera.get("lens_mm")
            if not isinstance(lens, (int, float)) or isinstance(lens, bool) or not 18 <= lens <= 100:
                errors.append(f"scene.cameras[{index}].lens_mm must be between 18 and 100")
            camera_id = camera.get("camera_id")
            if not isinstance(camera_id, str) or camera_id not in CAMERA_IDS:
                errors.append(f"scene.cameras[{index}].camera_id is not one of {sorted(CAMERA_IDS)}")
            else:
                camera_ids.append(camera_id)
        if set(camera_ids) != CAMERA_IDS or len(camera_ids) != len(CAMERA_IDS):
            errors.append("camera definitions must contain wide, two-shot, and close-up exactly once")

    timeline = job.get("timeline")
    if not isinstance(timeline, dict):
        errors.append("timeline must be an object")
        timeline = {}
    _check_keys(timeline, {"duration_seconds", "fps", "frame_start", "frame_end", "frame_selection"}, {"duration_seconds", "fps", "frame_start", "frame_end", "frame_selection"}, "timeline", errors)
    duration = timeline.get("duration_seconds")
    fps = timeline.get("fps")
    frame_start = timeline.get("frame_start")
    frame_end = timeline.get("frame_end")
    if not _is_int(duration) or not 10 <= duration <= 15:
        errors.append("timeline.duration_seconds must be an integer from 10 to 15")
    if not _is_int(frame_start) or frame_start != 1:
        errors.append("timeline.frame_start must be 1")
    if not _is_int(frame_end) or frame_end < 2:
        errors.append("timeline.frame_end must be an integer >= 2")
    if _is_int(fps) and fps in (16, 24) and _is_int(duration) and _is_int(frame_start):
        expected_end = frame_start + duration * fps - 1
        if frame_end != expected_end:
            errors.append(f"timeline.frame_end must equal {expected_end} for the declared duration and FPS")
    elif fps not in (16, 24):
        errors.append("timeline.fps must be 16 or 24")
    if settings and fps != settings["fps"]:
        errors.append(f"{profile} requires {settings['fps']} FPS")

    selection = timeline.get("frame_selection")
    if not isinstance(selection, dict):
        errors.append("timeline.frame_selection must be an object")
        selection = {}
    _check_keys(selection, {"mode"}, {"mode", "frames"}, "timeline.frame_selection", errors)
    selection_mode = selection.get("mode")
    selection_start = frame_start if _is_int(frame_start) else 1
    selection_end = frame_end if _is_int(frame_end) else 0
    if settings and selection_mode != settings["mode"]:
        errors.append(f"{profile} requires frame_selection.mode={settings['mode']}")
    if selection_mode == "CONTROL_FRAMES":
        frames = selection.get("frames")
        if not isinstance(frames, list) or not 2 <= len(frames) <= 24:
            errors.append("CONTROL_FRAMES requires 2-24 explicit frame numbers")
        elif any(not _is_int(frame) or frame < selection_start or frame > selection_end for frame in frames):
            errors.append("control frame numbers must be integers within the timeline")
        elif len(frames) != len(set(frames)) or frames != sorted(frames):
            errors.append("control frame numbers must be unique and in ascending order")
    elif selection_mode == "ALL":
        if "frames" in selection:
            errors.append("ALL frame selection must not include a frames list")
    else:
        errors.append("frame_selection.mode must be CONTROL_FRAMES or ALL")

    cuts = scene.get("camera_cuts")
    if not isinstance(cuts, list) or not cuts:
        errors.append("scene.camera_cuts must be a non-empty array")
    elif _is_int(frame_start) and _is_int(frame_end):
        previous_end = frame_start - 1
        for index, cut in enumerate(cuts):
            if not isinstance(cut, dict):
                errors.append(f"scene.camera_cuts[{index}] must be an object")
                continue
            _check_keys(cut, {"start_frame", "end_frame", "camera_id", "beat_ids"}, {"start_frame", "end_frame", "camera_id", "beat_ids"}, f"scene.camera_cuts[{index}]", errors)
            beat_ids = cut.get("beat_ids")
            if not isinstance(beat_ids, list) or not beat_ids or any(not isinstance(item, str) or not item for item in beat_ids) or len(beat_ids) != len(set(beat_ids)):
                errors.append(f"scene.camera_cuts[{index}].beat_ids must contain unique non-empty strings")
            start = cut.get("start_frame")
            end = cut.get("end_frame")
            camera_id = cut.get("camera_id")
            if not _is_int(start) or not _is_int(end) or start > end:
                errors.append(f"scene.camera_cuts[{index}] has an invalid frame range")
                continue
            if start != previous_end + 1:
                errors.append("camera cuts must be ordered, contiguous, and non-overlapping")
            if not isinstance(camera_id, str) or camera_id not in CAMERA_IDS:
                errors.append(f"scene.camera_cuts[{index}].camera_id is unknown")
            previous_end = end
        if previous_end != frame_end:
            errors.append("camera cuts must cover the full timeline through frame_end")

    render = job.get("render")
    if not isinstance(render, dict):
        errors.append("render must be an object")
        render = {}
    _check_keys(render, {"engine", "width", "height", "resolution_percentage", "eevee_samples", "passes", "depth_encoding"}, {"engine", "width", "height", "resolution_percentage", "eevee_samples", "passes", "depth_encoding"}, "render", errors)
    if settings:
        for key in ("width", "height"):
            if render.get(key) != settings[key]:
                errors.append(f"{profile} requires render.{key}={settings[key]}")
    if render.get("engine") != "EEVEE_AUTO":
        errors.append("render.engine must be EEVEE_AUTO")
    if render.get("resolution_percentage") != 100:
        errors.append("render.resolution_percentage must be 100")
    samples = render.get("eevee_samples")
    if not _is_int(samples) or not 1 <= samples <= 64:
        errors.append("render.eevee_samples must be an integer from 1 to 64")
    passes = render.get("passes")
    if not isinstance(passes, list) or any(not isinstance(item, str) for item in passes):
        errors.append("render.passes must be an array of pass-name strings")
    else:
        if not {"RGB", "DEPTH"}.issubset(set(passes)):
            errors.append("render.passes must include RGB and DEPTH")
        if set(passes) - {"RGB", "DEPTH", "NORMAL"}:
            errors.append("render.passes contains an unsupported pass")
        if len(passes) != len(set(passes)):
            errors.append("render.passes values must be unique")
    if render.get("depth_encoding") != "OPEN_EXR_FLOAT32_LINEAR":
        errors.append("render.depth_encoding must be OPEN_EXR_FLOAT32_LINEAR")

    output = job.get("output")
    if not isinstance(output, dict):
        errors.append("output must be an object")
    else:
        _check_keys(output, {"root", "mp4_preview"}, {"root", "mp4_preview"}, "output", errors)
        if not _safe_relative_output(output.get("root")) or len(output.get("root", "")) > 240:
            errors.append("output.root must be a safe relative path of at most 240 characters without dot segments or backslashes")
        if not isinstance(output.get("mp4_preview"), bool):
            errors.append("output.mp4_preview must be a boolean")
        if profile == "SMOKE" and output.get("mp4_preview") is True:
            errors.append("SMOKE is frame-only; output.mp4_preview must be false")

    resume = job.get("resume")
    if isinstance(resume, dict):
        _check_keys(resume, {"enabled", "verify_sha256"}, {"enabled", "verify_sha256"}, "resume", errors)
    if not isinstance(resume, dict) or resume.get("enabled") is not True or resume.get("verify_sha256") is not True:
        errors.append("resume.enabled and resume.verify_sha256 must both be true")

    production_gate = job.get("production_gate")
    if not isinstance(production_gate, dict):
        errors.append("production_gate must be an object")
        production_gate = {}
    _check_keys(production_gate, {"enabled"}, {"enabled", "approval_id", "benchmark_ref", "benchmark_sha256"}, "production_gate", errors)
    if not isinstance(production_gate.get("enabled"), bool):
        errors.append("production_gate.enabled must be a boolean")
    if profile == "PRODUCTION":
        if production_gate.get("enabled") is not True:
            errors.append("PRODUCTION is disabled: production_gate.enabled must be true")
        if not isinstance(production_gate.get("approval_id"), str) or not production_gate.get("approval_id", "").strip():
            errors.append("PRODUCTION requires an explicit approval_id")
        if not isinstance(production_gate.get("benchmark_ref"), str) or not production_gate.get("benchmark_ref", "").strip():
            errors.append("PRODUCTION requires a local benchmark_ref")
        if not isinstance(production_gate.get("benchmark_sha256"), str) or not SHA256_RE.fullmatch(production_gate.get("benchmark_sha256", "")):
            errors.append("PRODUCTION requires the SHA-256 of local benchmark evidence")
        if not allow_production:
            errors.append("PRODUCTION requires an explicit launcher opt-in after local benchmark")
        else:
            benchmark_error = _benchmark_file_error(
                production_gate.get("benchmark_ref"),
                production_gate.get("benchmark_sha256"),
                base_dir,
            )
            if benchmark_error:
                errors.append(benchmark_error)
    elif production_gate.get("enabled") is not False:
        errors.append("production_gate.enabled must remain false outside PRODUCTION")

    source_refs = job.get("source_refs", [])
    if not isinstance(source_refs, list):
        errors.append("source_refs must be an array of references, not source text")
    else:
        for index, source_ref in enumerate(source_refs):
            if not isinstance(source_ref, dict):
                errors.append(f"source_refs[{index}] must be an object")
                continue
            _check_keys(
                source_ref,
                {"project_id", "scene_id", "authorization_ref"},
                {"project_id", "scene_id", "authorization_ref", "action_ids", "beat_ids"},
                f"source_refs[{index}]",
                errors,
            )
            for key in ("project_id", "scene_id", "authorization_ref"):
                if not isinstance(source_ref.get(key), str) or not source_ref.get(key):
                    errors.append(f"source_refs[{index}].{key} must be a non-empty reference string")
            for key in ("action_ids", "beat_ids"):
                values = source_ref.get(key, [])
                if not isinstance(values, list) or any(not isinstance(value, str) or not value for value in values):
                    errors.append(f"source_refs[{index}].{key} must be an array of non-empty strings")
                elif len(values) != len(set(values)):
                    errors.append(f"source_refs[{index}].{key} values must be unique")

    return errors


def validate_file(path: Path, *, allow_production: bool = False) -> tuple[dict[str, Any] | None, list[str]]:
    try:
        job = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, UnicodeError, json.JSONDecodeError) as exc:
        return None, [f"cannot read valid UTF-8 JSON: {exc}"]
    return job, validate_job(job, allow_production=allow_production, base_dir=path.resolve().parent)


def main(argv: Iterable[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--job", type=Path, required=True)
    parser.add_argument("--allow-production", action="store_true", help="second gate; requires job approval and benchmark fields too")
    args = parser.parse_args(argv)
    job, errors = validate_file(args.job, allow_production=args.allow_production)
    if errors:
        for error in errors:
            print(f"ERROR: {error}", file=sys.stderr)
        return 2
    print(f"Job contract preflight passed: {job['job_id']} ({job['profile']})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
