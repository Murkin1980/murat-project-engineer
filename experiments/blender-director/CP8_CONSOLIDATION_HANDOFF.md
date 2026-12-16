# Blender Director — CP8 consolidation and handoff

**Date:** 2026-12-16 UTC
**Disposition:** `REUSE_COMPONENT`
**Overall state:** `PARTIAL / PACKAGE READY; LOCAL BLENDER EXECUTION NOT RUN`
**Branch:** `arena/2497787f-murat-project-engineer` (active; no branch switch)
**Base:** `3c456b2a97d45237542ec766c12e22e50a2c45ac`

## Executive result

The CP0–CP8 documentation, contracts, local CP5 scripts/tests, source register, Codex prompt, and neutral SIKOSH/Kaggle handoff are consolidated. The Windows Codex ZIP is built and its archive integrity and per-file SHA-256 list were verified. Arena-side tests and schemas pass. No Blender, FFmpeg, PowerShell, render, MP4, inference, Kaggle upload, production benchmark, or economics measurement was run.

The deliverable is therefore suitable for a **cautious local Windows Smoke test**, not a claim that Blender/BPY/FFmpeg or Wan/VACE interoperates. `PRODUCTION` remains disabled; private AI-serial-v2 canon remains inaccessible and untouched.

## Checkpoint status

| CP | Status | Closure evidence / remaining boundary |
|---|---|---|
| CP0 — MPE/AI-serial-v2 reconciliation | `PARTIAL — repository reconciliation complete` | Reuse boundaries and existing MPE contracts are mapped. Private canonical AI-serial-v2 is not readable here; prior sanitized local evidence is not a fresh canon verification. No private file changed. |
| CP1 — source audit | `PARTIAL — static source review consolidated` | Pinned Blender/MCP/Wan/VACE/ComfyUI sources and license/security caveats recorded. No upstream code/workflow/model was run; canonical Blender Lab MCP provenance and several rights/compatibility questions remain unresolved. |
| CP2 — capability/deduplication matrix | `PASS — static classification` | Reuse, minimal implementation, optional later handoff, and defer/exclude decisions documented; no duplicated MPE source/storyboard/video platform or MCP service added. |
| CP3 — architecture | `PASS — bounded local architecture` | Single repository-local skill, file-based job/manifest, Blender CLI runner and downstream boundary documented. |
| CP4 — schemas/contracts | `PASS — structural fixtures and semantic gates` | Draft 2020-12 job/run-manifest/handoff schemas and fixtures exist; Production remains locked. CP5 adds semantic path/beat and report-integrity checks. |
| CP5 — local tooling | `PREPARED / NOT_RUN` | Diagnostics, preflight, synthetic scene builder, per-frame manifest/resume, QA, FFmpeg assembler, Windows PowerShell launcher and 27 host-only tests are present. The Windows launcher was not parsed/executed; Blender/FFmpeg unavailable. |
| CP6 — Wan/VACE notes | `PASS — pinned-source capability notes; interoperability NOT_RUN` | Documented capability/requirements from the reviewed source snapshots and a no-upload neutral SIKOSH/Kaggle handoff. No model, graph, checkpoint, inference, or upload is selected or validated. |
| CP7 — production economics | `MODEL_DEFINED / MEASUREMENTS NOT_RUN` | Variable-only cost/value model, benchmark protocol and workload arithmetic documented; no invented hardware, time, monetary, ROI, or VRU figures. |
| CP8 — package/handoff | `PASS — assembled and checksum-verified` | ZIP, adjacent SHA-256, embedded `SHA256SUMS.txt`, CP8 report, and local execution prompt are available. Local execution remains the next gate. |

## Deliverables

- [Windows Codex package ZIP](../../BLENDER_DIRECTOR_CODEX_HANDOFF.zip) — 104,694 bytes, 37 archive members (36 package files plus `SHA256SUMS.txt`).
- [Companion ZIP SHA-256](../../BLENDER_DIRECTOR_CODEX_HANDOFF.zip.sha256) — `df7d7f3fcfd5f0208baf9eb2b3eb381e26b475d2ef718153ac28bd63e1f7af50`.
- [Codex local execution prompt](../../CODEX_EXECUTION_PROMPT.md) — integrity checks, host tests, read-only diagnostics, Smoke-first run, evidence report, and no-install/no-inference/no-Production boundaries.
- [SIKOSH/Kaggle handoff](../../SIKOSH_KAGGLE_HANDOFF.md) — proposed metadata boundary only; no upload authorization.
- [CP5 local tooling record](CP5_LOCAL_TOOLING.md), [limitations](../../skills/blender-director/docs/CP5_LIMITATIONS.md), [Windows guide](../../skills/blender-director/docs/WINDOWS_EXECUTION.md), and [source register](../../skills/blender-director/docs/SOURCE_REGISTER.md).
- [CP6 capability notes](CP6_WAN_VACE_CAPABILITY_NOTES.md) and [CP7 economics model](CP7_PRODUCTION_ECONOMICS.md).
- Skill materials, scripts, schemas, examples and tests: `skills/blender-director/`.

The archive includes `SKILL.md`, README, CP0–CP7 documents, Codex prompt, SIKOSH/Kaggle handoff, dependencies/limitations/source register, Python scripts, PowerShell launcher, JSON Schemas, examples, and tests. Its embedded `SHA256SUMS.txt` covers every other package file; the archive digest is external to avoid a circular checksum.

## Checks actually run

1. `python -m unittest discover -s skills/blender-director/tests -v` — **27 tests passed**. Tests use synthetic fixtures; they do not load `bpy` or invoke FFmpeg.
2. The same 27-test suite was run from the extracted ZIP tree — **passed**.
3. Python compilation across all skill scripts and tests — **passed**. The Blender builder was compiled only; this did not import or exercise `bpy`.
4. All skill JSON Schemas/examples parsed. Smoke/Preview semantic job preflight passed; locked Production semantic preflight rejected as expected; the prepared-manifest CLI QA passed in `--allow-incomplete` mode.
5. Ajv CLI 5.0.0 Draft 2020-12 compiled the job, run-manifest and handoff schemas. Smoke/Preview jobs, prepared manifest and proposed handoff fixtures validated. The locked Production job fixture was rejected as expected. Ajv was invoked ephemerally with `npx`; it is not a package/runtime dependency.
6. Embedded ZIP file hashes and ZIP CRC/member integrity passed; companion ZIP SHA-256 matches the generated archive. `git diff --cached --check` passed for the CP5/CP6/CP7 phase commits; CP8 changes are checked before commit.

## `NOT_RUN` / blockers

- `pwsh` and `powershell` were not present; no PowerShell parse or execution test occurred.
- `blender` and `ffmpeg` were not present; no install was attempted. No scene, `.blend`, RGB/Depth/Normal frame, MP4, hardware benchmark, VRAM reading, or visual QA exists.
- Depth scale/channel semantics, RGB/depth registration, Normal coordinate convention, playback/encoded stream correctness, and Wan/VACE/ComfyUI/Kaggle acceptance remain unverified.
- No Production benchmark or explicit production authorization exists. Production remains disabled in the fixture and requires a separately reviewed, contained UTF-8 JSON report with matching digest plus the launcher opt-in. The validator checks file structure/containment/hash, not the truth or sufficiency of human-supplied measurements.
- Private canonical AI-serial-v2 and Kupe sources remain inaccessible for fresh verification. No private canon or product contract was altered.
- No Kaggle upload, model download, paid API, global skill activation, merge, deployment, or production rollout occurred.

## Checkpoint commits on this branch

- CP4 contracts: `3512c38` (`feat(blender-director): define CP4 render contracts`)
- CP5 local tooling/prompt/package docs: `46cb341` (`feat(blender-director): prepare CP5 local Windows tooling`)
- CP6 static Wan/VACE notes and neutral handoff: `a321f2b` (`docs(blender-director): record CP6 Wan VACE capability notes`)
- CP7 economics model: `6e47dcf` (`docs(blender-director): define CP7 production economics model`)

Earlier CP0–CP3 commits remain in branch history as recorded in the checkpoint reports. No push or PR was performed.

## Next safe action

Use `CODEX_EXECUTION_PROMPT.md` on a user-authorized local Windows Codex session: verify ZIP/file hashes, run host checks, parse the launcher, inspect read-only tool diagnostics, then run only the synthetic six-frame Smoke job. Ask before Preview. Keep Production, private canon, Kaggle transfer, and Wan/VACE inference out of scope until separately authorized and measured.
