# SIKOSH / Kaggle handoff — Blender Director (proposed, not executed)

**Status:** `PROPOSED_NOT_VALIDATED` · **Upload authorization:** `NOT_GRANTED` · **Downstream acceptance:** `NOT_RUN`
**Scope:** define a neutral file-based handoff boundary for an independently authorized future Sikosh/Wan/VACE/Kaggle experiment. This document does not establish that Sikosh is a particular model, that a Kaggle notebook is selected, or that any private canon/media may be used.

## Current result

- No Blender render, depth-value inspection, ComfyUI/VACE/Wan workflow, model inference, Kaggle session, upload, cloud runtime, GPU/VRAM measurement, or downstream acceptance test was run.
- No checkpoint, model, custom node, workflow JSON, Kaggle notebook, API, or third-party asset is bundled or selected.
- The local handoff example is `skills/blender-director/examples/handoff_proposed_fixture.json`. It is a synthetic, empty-file fixture with `PROPOSED_NOT_VALIDATED`, empty `files`, and all validations `NOT_RUN`.
- The structural proposal is `skills/blender-director/schemas/handoff.schema.json`. It describes provenance/frames, but is not a Wan/VACE-required format.
- CP6 records capabilities stated by pinned source documentation only; exact graph/model interoperability remains unconfirmed.

## Proposed local bundle shape

Any later owner-approved export should be a new isolated directory containing only selected, authorized files and a manifest such as:

```text
handoff/
  handoff_manifest.json
  source_job.json
  source_render_manifest.json
  frames/
    rgb/frame_000001.png
    depth/frame_000001.exr
    normal/frame_000001.exr   # only if explicitly requested; convention unverified
  checksums/SHA256SUMS.txt
  README.txt
```

The bundle should carry, for every included frame/pass: frame number, camera ID, beat reference if authorized, relative path, file size, and SHA-256. The contract records RGB PNG sRGB/8-bit intent, raw Depth OpenEXR float32 candidate semantics in Blender scene units, dimensions, frame bounds, FPS, and optional Normal whose convention remains explicitly unverified. It must not contain private canon text or unrelated project assets.

### Required owner-provided metadata before any transfer

- Explicit project/scene/beat authorization and a minimal approved source reference; do not infer the meaning of “SIKOSH” or populate private identifiers from memory.
- Exact selected downstream target: checkpoint/revision and file hash; license/terms for the model, graph, custom nodes, and dependencies; intended-use approval.
- Exact consumer input contract: formats/channels, color-space handling, depth units/normalization, camera parameters, frame sampling/count, aspect ratio, mask/reference requirements, and accepted output contract.
- Privacy/retention boundary, approved destination, user approval to upload, cloud account/project limits, storage/compute budget, and delete/cleanup procedure.
- A bounded synthetic test plan, success/failure rubric, expected outputs, logs, and human review step.

## Non-negotiable gates

1. **No upload by default.** This document and the ZIP are not user authorization to upload to Kaggle, a model host, ComfyUI server, or any third party. Get separate explicit authorization for the specific data, target, account, region, retention, and spend (the current task remains `$0`).
2. **No model selection by guess.** Source-code license metadata is not a weight license. Pin the exact checkpoint and verify the terms. Do not use ComfyUI example graphs with `NOASSERTION` rights as production assets without rights clearance.
3. **Validate synthetic inputs first.** Inspect RGB/depth alignment, finite depth ranges, units, camera metadata, and frame continuity. The current Blender script does not produce a validated calibration package or guarantee the consumer's depth convention.
4. **Keep private canon out.** Use generic synthetic placeholders until the owner has supplied a sanitized/approved fixture and explicit mapping. Do not upload AI-serial-v2 or other private material from this environment.
5. **No paid API/cloud use without renewed approval.** Kaggle/cloud availability, compute credits, quotas, accelerator type, runtime, and cost have not been confirmed. Do not launch notebooks, GPU sessions, or remote endpoints automatically.
6. **No success claims without evidence.** A valid JSON Schema document or a `LOCAL_VALIDATED` label from a future local checker does not prove model acceptance. Downstream acceptance requires the exact target to execute, output to be inspected, and artifacts/logs/hashes to be retained.
7. **Minimize data and retention.** Transfer only explicitly required files; avoid user names, local absolute paths, credentials, private source text, and unrelated metadata. Never put credentials in a manifest or chat.

## Suggested future validation sequence (after authorization)

1. Locally validate the Blender render and handoff files, hashes, frame alignment, image dimensions, depth values, and exact source-job digest. Keep raw pre/post logs and record tool versions.
2. Independently inspect the selected model/checkpoint, graph, custom-node commits, license, input preprocessing, and security boundary. Pin each file hash and dependency.
3. Create a clean, disposable, zero-private-data Kaggle experiment only if the user has explicitly approved upload/cloud execution and budget. Make no secrets public and configure retention/deletion.
4. Test one minimal synthetic clip/frame set. Confirm exact input contract, run completion, output shape, temporal behavior, and reviewed quality. Measure actual accelerator/runtime/cost; do not use upstream estimates as observed values.
5. Only after an explicit user decision should any approved non-synthetic data be considered. Record downstream acceptance as `PASS` only for the tested exact versions/files; otherwise `FAIL` or `NOT_RUN`.

## Status vocabulary for this handoff

- `PROPOSED_NOT_VALIDATED`: current state; structure only, no included generated media.
- `LOCAL_VALIDATED`: requires real, hashed local files and executed alignment/dimension/depth checks; still does **not** mean Wan/VACE/Kaggle accepted them.
- `REJECTED`: required for a failed local or downstream contract, with reason preserved.
- `downstream_acceptance`: remains `NOT_RUN` until the exact approved target is run and reviewed.

**Current decision:** hold as a proposed manifest boundary only. No network transfer, Kaggle, Wan/VACE, or inference action is authorized or performed.
