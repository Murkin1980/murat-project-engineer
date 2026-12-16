# Blender Director — CP3 Single-Skill Architecture

**Date:** 2026-12-16 (UTC)
**CP3 result:** `PASS (architecture specified)`
**Disposition:** `REUSE_COMPONENT` · local-only · opt-in · zero-budget
**Runtime status:** architecture and code paths are preparatory; Blender execution has not been verified.

## Design decision

One repository-local `skills/blender-director/SKILL.md` directs a small, deterministic, file-based workflow. “Director”, “cinematographer”, “lighting”, “animation”, “render”, and “continuity QA” are logical phases, not separate agents, services, MCP servers, or long-running processes.

The prototype constructs only a synthetic procedural room with two non-identifiable placeholder characters. It does not load source-project media, licensed assets, textures, HDRIs, music, weights, or private canon. Any later project-specific scene must be explicitly authorized and derived from existing MPE source/storyboard/manifest contracts.

## Data flow

```text
approved brief / existing scene-beat IDs
        │  (facts remain in owning source contract)
        ▼
job.json ──> schema + semantic preflight ──> resource diagnostics
                                              │
                                              ▼
                              installed local Blender CLI + BPY script
                                  │ scene build / camera cuts
                                  │ RGB PNG + raw Depth EXR
                                  │ optional Normal EXR
                                  ▼
                        frame files + atomic render_manifest.json
                                  │ hash / continuity / completeness QA
                                  ▼
                         optional local ffmpeg MP4 (Preview only)
                                  │
                                  ▼
             neutral file handoff to an explicitly authorized downstream owner
```

The default launch path is a user-invoked PowerShell script on Windows. It resolves an installed Blender and ffmpeg, gathers host diagnostics, validates the job and passes a local script to Blender in background/factory-startup mode. No project service, network listener, remote renderer, or agent API is involved.

## Responsibilities and module boundaries

| Module | Responsibility | Deliberate non-responsibility |
|---|---|---|
| `SKILL.md` | Intake, scope gates, profile selection, local invocation instructions, QA and truthful handoff. | No implicit execution, global activation, asset download, private-repo access, or production approval. |
| `schemas/job.schema.json` | Structural constraints for job, timeline, cameras, profile, passes and approvals. | Cannot prove that Blender supports a property or that a model accepts a pass. |
| `scripts/validate_job.py` | Standard-library semantic checks mirroring critical schema invariants; path and profile gates. | Not a general JSON Schema implementation. The JSON Schemas remain the normative machine-readable contracts. |
| `scripts/diagnose.py` | Locate/report Blender and ffmpeg; collect CPU/RAM and best-effort GPU/VRAM; emit JSON. | No hardware benchmarking, driver install, or automatic quality selection. Missing VRAM is reported as unknown, not guessed. |
| `scripts/build_test_scene.py` | Standalone BPY fixture: room, two placeholder characters, simple animation, three cameras, lights and frame outputs. | No imported upstream implementation, external assets, production-quality rig, or Wan/VACE-specific graph. |
| `scripts/assemble_video.py` | Invoke an already installed ffmpeg with argument-list subprocess calls after frame validation. | No ffmpeg installation, shell command interpolation, cloud upload, audio, or paid API. |
| `scripts/package_handoff.py` | Deterministic ZIP and SHA-256 inventory of the package. | Does not include generated renders or weights unless a user separately chooses an allowed output folder. |
| `schemas/render_manifest.schema.json` | Run/frame state, hashes, camera IDs, pass paths, toolchain and errors. | Does not assert output pixels are visually correct; that needs local review. |

## State machine and resume semantics

`PREPARED → RUNNING → COMPLETE` with terminal/interruptible states `PAUSED` and `FAILED`. The manifest is updated via write-to-temporary-file then atomic replace. Each frame transitions `PENDING → RENDERING → COMPLETE` or `FAILED`.

A frame can be skipped on resume only when its manifest record is `COMPLETE`, each required output exists, and its recorded SHA-256 matches the current bytes. Incomplete staging folders are discarded/re-rendered. A crash after writing a file but before committing the manifest cannot create a false `COMPLETE` record. MP4 assembly starts only after the selected sequence is contiguous and every required RGB frame passes manifest/hash checks.

The prototype is sequential. There is no concurrent render queue; this reduces write races and makes pause/resume evidence simpler. Operating-system interruption remains possible; the next run should validate previous outputs rather than assume completion.

## Profile policy

| Profile | Contract | Runtime gate |
|---|---|---|
| `SMOKE` | 640×360, 16 FPS, selected control frames only; no MP4 required. | Default and minimum-load setup. The schema/example should select only a small set of frames across the timeline. |
| `PREVIEW` | 832×480, 16 FPS, 10–15 seconds (160–240 full frames), lightweight EEVEE path, RGB + Depth. | Local benchmark/preflight and user invocation; MP4 optional after sequence QA. |
| `PRODUCTION` | 1920×1080, 24 FPS; quality/sample/engine/limits must come from a measured local benchmark. | Disabled by default. Launcher and validator must reject it unless explicit approval and benchmark evidence are supplied. This checkpoint provides no quality settings or time estimate. |

The renderer never silently escalates profiles or infers an acceptable resource budget from a GPU name. The diagnostics are an inventory, not a benchmark. A local user can run a small target-machine benchmark before editing the production approval fields.

## Output and provenance contract

```text
output/<job-id>/
  job.json
  render_manifest.json
  frames/rgb/frame_000001.png ...
  frames/depth/frame_000001.exr ...
  frames/normal/frame_000001.exr ...  # optional experiment only
  video/preview.mp4                  # only after contiguous-frame QA
  logs/
```

Paths in the manifest are relative to the run root. RGB is intended as sRGB PNG. Depth is intended as raw, linear 32-bit float EXR in scene units with camera clipping metadata. Normal is a technical pass with coordinate/color-space semantics that must be checked locally before downstream use. Every pass has the same frame ID and camera-cut identity. These are intended semantics, not a claim that the unrun BPY script already produces correct files.

A downstream handoff must preserve stable source/beat/shot/frame IDs and hashes; it cannot claim a particular Wan/VACE input acceptance until an authorized local test confirms shape, color/data range, timing and conditioning behavior. See `SIKOSH_KAGGLE_HANDOFF.md`.

## Trust, licensing and failure boundaries

- Use only files supplied by the user or generated by the fixture. No remote fetch, telemetry, model weights, licensed media, credentials, private canon, or third-party source code.
- Invoke only the explicitly installed Blender/ffmpeg binaries. Do not use MCP servers, open network ports, write agent configuration, or run upstream installers.
- Production approval is a hard gate. Any hidden driver/model/cloud install, paid API, or project-canon write is out of scope and requires a new decision.
- Blender API/version compatibility is unknown until CP5 runs locally. The BPY script must fail closed with a useful error if a required pass/node is unavailable; it must not emit a false `COMPLETE` status.
- A successful schema/test result proves structure or independent helper behavior only. It does not prove Blender scene appearance, render performance, depth alignment, MP4 quality, or VACE acceptance.

## CP3 acceptance

- One local opt-in skill and one Windows launcher entry point are specified.
- MPE narrative/media contracts remain authoritative and are referenced, not cloned.
- Python/BPY work is separated from host preflight/diagnostics and from ffmpeg assembly.
- File-based outputs, stable IDs, hashes and crash-recovery states are specified.
- Production is disabled until measured benchmark and explicit local approval.
- **CP3:** `PASS` for architecture specification only. Runtime validation is reserved for local CP5.
