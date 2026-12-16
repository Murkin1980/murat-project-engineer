# Blender Director — CP5 local Windows tooling

**Date:** 2026-12-16 UTC
**CP5 status:** `PREPARED / EXECUTION NOT RUN`
**Disposition:** bounded local tools prepared for a user-authorized Windows Codex run. Arena did not install Blender or FFmpeg and did not run Blender, render, video encoding, or PowerShell.

## Implementation delivered

| File | Purpose | Evidence/limits |
|---|---|---|
| `skills/blender-director/scripts/diagnose.py` | Read-only discovery of Blender/FFmpeg, CPU logical count, RAM, NVIDIA-SMI GPU/VRAM, and best-effort Windows WMI adapter estimate; JSON report. | Arena unit tests cover missing tools/unknown VRAM reporting. No target Windows hardware was probed. |
| `scripts/validate_job.py` | Dependency-free semantic preflight for profile, scene/camera/beat mapping, output path, resume, and Production benchmark gates. | Executed on Smoke/Preview; locked Production rejected. Not a full JSON Schema validator. |
| `scripts/manifest_utils.py` | Atomic JSON write, safe contained paths, file records/hashes, PNG header and OpenEXR magic checks, frame/camera/beat helpers. | Standard-library fixture tests; no Blender output inspected. |
| `scripts/build_test_scene.py` | Blender-side procedural room, two generic placeholders, simple motion, three camera cuts/markers, automated lights, RGB + Depth and optional Normal, per-frame save/resume/manifest. | Python-compiled only. `bpy` and Blender APIs were not loaded or executed. |
| `scripts/validate_manifest.py` | Frame coverage, camera/beat identity, file containment/hash, dimensions/header, elapsed time, saved scene, and optional final MP4 metadata checks. | Executed on synthetic/header fixture data only. PNG header validation is not full decode; depth values are not validated. |
| `scripts/assemble_video.py` | Requires contiguous, validated RGB frames; uses installed FFmpeg via argv/no shell; checks `libx264`, `-xerror`, reported frame count, MP4 signature, and records hash/metadata. | Command/parser unit tests only. FFmpeg and MP4 playback were not run. |
| `scripts/windows/Run-BlenderDirector.ps1` | Windows launcher, safe output-root checks, installed-tool discovery, preflight logs, Python validator, Blender run, manifest QA, and optional MP4. | No PowerShell executable was available; script was not parsed or executed. |
| `tests/` | Independent standard-library tests for contracts, diagnostics, resume/path/file integrity, and FFmpeg command/progress behavior. | 27 tests passed in Arena. Tests use synthetic fixtures and do not call Blender/FFmpeg. |

The room and characters are generated primitives with procedural materials. No upstream code, model, texture, HDRI, audio, or other third-party asset is included. Normal is optional and is justified only as a geometry-orientation cue for downstream inspection/experimentation; its coordinate convention remains unverified.

## Profile and gate summary

- `SMOKE`: 640×360, 16 FPS, six example control frames from a 10-second synthetic timeline; no MP4.
- `PREVIEW`: 832×480, 16 FPS, 10–15 seconds, all frames; optional Normal; MP4 only when requested and an installed `libx264` build is available. Frame QA runs before assembly; post-assembly QA uses `--require-video`.
- `PRODUCTION`: 1920×1080 at 24 FPS, disabled by default. It requires explicit approval reference, a contained benchmark JSON with matching SHA-256, and the launcher `-EnableProduction` switch. No benchmark values are supplied.

## Arena checks actually performed

- `python -m unittest discover -s skills/blender-director/tests -v` — **27 tests passed**.
- `python -m py_compile skills/blender-director/scripts/*.py skills/blender-director/tests/*.py` — passed. This is syntax compilation only; it did not import `bpy`.
- JSON parsing for every skill schema and example — passed.
- Ajv CLI 5.0.0 Draft 2020-12: all three schemas compiled; Smoke/Preview job fixtures, prepared manifest, and proposed handoff fixture validated; locked Production fixture rejected as expected. Ajv was invoked ephemerally through `npx`; it is not a project runtime dependency.
- Semantic CLI preflight: Smoke and Preview passed; locked Production emitted its expected disabled/missing-approval/missing-benchmark/launcher-opt-in errors.
- `git diff --check` — passed at the checkpoint before final packaging.
- Checked for `pwsh`, `powershell`, `blender`, and `ffmpeg` in `PATH`; none were available. No installation was attempted.

## Explicit `NOT_RUN` items

PowerShell syntax/execution, Blender startup/BPY compatibility, scene creation, render and saved `.blend`, RGB/Depth/Normal artifacts, actual file resume, visual review, depth values/units/channel layout, hardware measurements, FFmpeg encoder/output, MP4 playback, Wan/VACE/ComfyUI acceptance, Kaggle upload/inference, Production benchmark, and economic/VRU measurement remain `NOT_RUN`.

## Hand-off

- Local instructions: `skills/blender-director/docs/WINDOWS_EXECUTION.md`.
- Limitations/evidence matrix: `skills/blender-director/docs/CP5_LIMITATIONS.md`.
- Local Codex prompt: repository-root `CODEX_EXECUTION_PROMPT.md` and its package copy.
- Neutral downstream boundary: repository-root `SIKOSH_KAGGLE_HANDOFF.md` and its package copy.
- No global activation, paid operation, private canon access, model download, external service, or production rollout is authorized by this phase.
