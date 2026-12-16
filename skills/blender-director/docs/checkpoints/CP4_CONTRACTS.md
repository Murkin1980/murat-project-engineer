# Blender Director — CP4 Production Contracts

**Date:** 2026-12-16 (UTC)
**CP4 target:** versioned JSON Schemas plus semantic contracts for local rendering and downstream handoff.
**Validation status:** file syntax and JSON Schema checks are performed as part of this checkpoint; they do not certify Blender API or render behavior.

## Contract files

- `skills/blender-director/schemas/job.schema.json` — immutable-per-run request, synthetic/approved source references, timeline, exactly two generic placeholders, three cameras/camera cuts, output passes, resume requirement, and profile gates.
- `skills/blender-director/schemas/run_manifest.schema.json` — run lifecycle, SHA-256 binding to the exact input job, tool/host diagnostic slots, per-frame state, stable beat references, measured render seconds, and relative output records with size/SHA-256.
- `skills/blender-director/schemas/handoff.schema.json` — neutral frame-pass package contract. A `PROPOSED_NOT_VALIDATED` handoff may contain no files; a `LOCAL_VALIDATED` handoff requires actual file records and local frame/dimension/depth checks.
- `skills/blender-director/examples/` — schema fixtures only. These are not render evidence and do not contain measured machine values or generated images.

All schemas use JSON Schema Draft 2020-12. `scripts/validate_job.py` will be a dependency-free semantic preflight for runtime-critical invariants; it is deliberately not represented as a complete Draft 2020-12 validator. A standards-compliant schema validator is used for Arena validation.

## Job semantics

| Field/rule | Meaning |
|---|---|
| `job_id` | Lowercase stable identifier; only safe characters for a local output directory. |
| `scene.scene_id` | Source/fixture identity. The two examples use synthetic IDs; no canon text is carried. |
| `scene.characters` | Exactly two objects of `GENERIC_PLACEHOLDER`; their color and origin are explicit. No external model/character asset is accepted by this fixture contract. |
| `scene.cameras` | Exactly three IDs: `wide`, `two-shot`, `close-up`. Their positions/targets are job inputs, but cuts must cover the full rendered timeline contiguously. |
| `timeline` | Inclusive `frame_start`/`frame_end`; runtime validates `frame_end = frame_start + duration_seconds × fps − 1`. Smoke emits only listed control frames; Preview/Production emits all frames. |
| `render.passes` | `RGB` and `DEPTH` are required. `NORMAL` is optional and is experimental until its coordinate/data semantics are checked locally. No pose, flow, mask, or Cryptomatte pass is claimed. |
| `render.depth_encoding` | Intended output is 32-bit float linear OpenEXR in Blender scene units with camera clipping metadata; actual values/alignment must be verified after a local render. |
| `output.root` | Relative path only. Runtime must reject absolute paths, `..`, and paths that resolve outside the selected run root. |
| `resume` | Both resume and SHA-256 verification are required. A frame is skippable only if all required outputs exist and match the manifest hashes. |
| `production_gate` | The Production schema branch requires explicit approval ID, local relative JSON benchmark reference, and benchmark SHA-256. The semantic preflight requires that report to exist under the job directory and match its digest; the launcher also requires an explicit `-EnableProduction` switch. No production settings/benchmark values are supplied here. |

## Profile contract

| Profile | Structural settings | Operational rule |
|---|---|---|
| `SMOKE` | 640×360, 16 FPS, 10–15 second synthetic timeline; `CONTROL_FRAMES` only. | Small diagnostic sample. Does not need or emit MP4. |
| `PREVIEW` | 832×480, 16 FPS, 10–15 seconds, all frames. | Lightweight EEVEE path; MP4 is optional after sequence validation. |
| `PRODUCTION` | 1920×1080, 24 FPS, all frames. | Rejected until the user benchmarks the target machine and supplies approval + benchmark evidence; never silently enabled by schema defaults. |

Schema validation can constrain dimensions, timing and approval fields, but cross-field camera-cut continuity, frame-end arithmetic, output path containment, unique camera/character IDs, and actual file integrity are semantic checks performed by the host validator and manifest QA.

## Provenance and state contract

- All media paths in run/handoff manifests are relative; no user home-directory path is required.
- Each recorded file includes `size_bytes` and lowercase hexadecimal SHA-256.
- Manifest writes are atomic. A `COMPLETE` frame requires RGB and Depth records; if Normal is requested, semantic validation also requires its record.
- On restart, verify every stored digest before skipping a frame. Any absent, modified, or incomplete output is re-rendered.
- A local render may transition only after checks are actually executed. The handoff example stays `PROPOSED_NOT_VALIDATED` with empty files and `NOT_RUN` checks.
- Manifest timestamps are UTC. The committed examples are fixed schema fixtures, not measurements from Arena or a target Windows machine.

## Limits

JSON Schema acceptance proves that a document matches declared structure. It does not prove that the installed Blender release exposes the required compositor outputs, that EXR depth values are finite/correct, that the cameras frame the scene, that ffmpeg supports the requested encoder, that a frame sequence is visually coherent, or that Wan/VACE accepts any file. Those remain CP5/CP6 local validation conditions.

## CP4 validation record (Arena)

- `python -m unittest discover -s skills/blender-director/tests -v` — 9 standard-library tests passed (schema/example JSON parsing, semantic job gates, camera-cut continuity, frame arithmetic, resume/output safety fixture checks, and truthful unmeasured manifest/handoff examples).
- `python -m py_compile skills/blender-director/scripts/validate_job.py skills/blender-director/tests/test_contracts.py` — syntax check passed. This does not import Blender's `bpy` or prove the BPY script, which is added under CP5, runs.
- `npx --yes ajv-cli@5.0.0 compile --spec=draft2020 --validate-formats=false` — all three schemas compile.
- Ajv Draft 2020-12 validation passed for `smoke_job.json`, `preview_job.json`, `manifest_prepared_fixture.json`, and `handoff_proposed_fixture.json`. `production_locked.json` was rejected as expected. `--validate-formats=false` was required because this CLI invocation did not load an `ajv-formats` plugin; the standard-library fixture test separately parses the ISO-8601 timestamps.
- Ajv was used as a temporary validation tool via npm; it is not a runtime/package dependency. The deliverable still has no third-party Python dependency.
