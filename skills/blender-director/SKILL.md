---
name: blender-director
version: 0.1.0
status: experimental
scope: repository-local, opt-in, no global installation
---

# Blender Director (experimental local fixture)

## Purpose

Direct a bounded, local Blender scene workflow: turn an explicitly approved scene/beat brief into a validated job file, build a deterministic procedural test scene, render resumable frames, check outputs, and optionally assemble a local preview MP4. This skill is a preparation package, not a claim that Blender or the included BPY script has been run successfully.

## Non-negotiable boundaries

- Stay inside this repository and the user-selected output directory. Do not activate or install this skill globally.
- Use MPE scope, privacy, licensing, approval, and evidence rules. `REUSE_COMPONENT` means reuse existing MPE contracts; it does not authorize new runtime services or private-project writes.
- Keep the owning source/storyboard authoritative. Reuse existing `scene_id`, `action_id`, `beat_id`, approvals, and provenance when supplied. A Blender shot/frame is a derived visual artifact, never canon.
- The bundled test scene is synthetic: two generic placeholder characters, simple room geometry, procedural materials, no external assets. Do not imply likeness, canon, or real production value.
- Do not install Blender, ffmpeg, drivers, Python packages, custom nodes, models, or assets. Do not call MCP servers, open network listeners, change agent configuration, upload to Kaggle, or use a paid API.
- Never claim a Blender render, depth export, video, performance result, or VACE compatibility unless the local user actually ran and inspected it.
- `PRODUCTION` is disabled by default. Do not enable it without a benchmark on the target machine and explicit user approval.

## Workflow

### 1. Intake and source boundary

Clarify output class (`SMOKE`, `PREVIEW`, or an explicitly benchmarked production request), duration, frame rate, resolution, scene facts, intended output directory, and whether any existing owner-approved source/beat IDs should be referenced. Do not request or reproduce private canon if an approved sanitized fixture is sufficient. Do not infer dimensions, dialogue, identity, brand, or factual details.

For the synthetic CP5 fixture, use the supplied `examples/smoke_job.json` or `examples/preview_job.json`. The sample placeholders are not representations of any AI-serial characters. Existing MPE source/storyboard/media contracts remain authoritative; do not create a parallel narrative manifest.

### 2. Validate and preflight

On Windows, run `scripts/windows/Run-BlenderDirector.ps1` from the skill directory. It checks the selected profile, discovers installed Blender and ffmpeg, records CPU/RAM and best-effort GPU/VRAM diagnostics, validates the job, and prints the exact local command before execution. No binary is downloaded.

The standard-library `scripts/validate_job.py` enforces critical semantic and path rules. The JSON Schemas in `schemas/` are the normative structural contracts. If schema and semantic validator disagree, stop and report the mismatch; do not bypass validation.

### 3. Build and render

- `SMOKE`: 640×360 at 16 FPS; render only the listed control frames. No MP4 is required.
- `PREVIEW`: 832×480 at 16 FPS for 10–15 seconds; render a full sequence and optionally assemble MP4 only after continuity and frame/hash checks.
- `PRODUCTION`: 1920×1080 at 24 FPS, but the quality settings must be chosen only after local benchmark. Default is disabled; the launcher must reject the profile unless the job contains explicit approval and benchmark evidence.

The BPY script builds the procedural room, two generic characters, simple animation, three fixed cameras, and automatic lights. It is expected to write RGB PNG and raw depth EXR frames, plus optional normal EXR when enabled. These outputs are design intent until the user runs CP5 locally. If a Blender version lacks the expected pass/compositor API, stop with an error; do not substitute a misleading image and mark it complete.

### 4. Resume and quality checks

The run manifest is atomically updated per frame. On resume, skip only frames with `COMPLETE` state whose required files exist and match their SHA-256 records. Re-render incomplete, missing, or mismatched frames. Never infer completion from file names alone.

Before MP4 assembly, the package checks that the requested RGB sequence is contiguous, PNG headers/dimensions and hashes match the manifest, and each required frame is present. FFmpeg's `-xerror` path and reported encoded-frame count add checks during assembly; this is not a standalone full-decode or visual-quality certification. Review playback and actual depth/normal values locally, then save logs and hardware diagnostics with the output.

### 5. Handoff and reporting

Return the job path, output path, manifest, checks performed, and any missing files. Distinguish:

- `PASS`: an executed check has recorded evidence;
- `PARTIAL`: some checks are unavailable or unverified;
- `NOT_RUN`: no local Blender/ffmpeg execution occurred;
- `BLOCKED`: an explicit prerequisite failed.

For Wan/VACE/Kaggle handoff, follow `docs/SIKOSH_KAGGLE_HANDOFF.md`. The contract is a proposed file boundary, not proof that Wan, VACE, ComfyUI, or a Kaggle notebook accepts the output. Do not upload or invoke inference without separate authorization.

## Files

- Architecture: `docs/checkpoints/CP3_ARCHITECTURE.md`
- Capability/reuse decisions: `docs/checkpoints/CP2_CAPABILITY_MATRIX.md`
- Source audit: `docs/checkpoints/CP1_SOURCE_AUDIT.md`
- Job/frame schemas: `schemas/`
- Local launcher, diagnostics, validator, builder, encoder: `scripts/`
- Synthetic examples: `examples/`
- Independent host tests: `tests/`
- Detailed local execution prompt and limitations: `docs/CODEX_EXECUTION_PROMPT.md` and `docs/CP5_LIMITATIONS.md`
- Static Wan/VACE capability notes and production economics model: `docs/checkpoints/CP6_WAN_VACE_CAPABILITY_NOTES.md` and `docs/checkpoints/CP7_PRODUCTION_ECONOMICS.md`
