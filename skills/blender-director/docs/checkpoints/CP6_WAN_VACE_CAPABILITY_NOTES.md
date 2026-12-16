# Blender Director — CP6 Wan/VACE capability notes

**Date:** 2026-12-16 UTC
**Disposition:** `REUSE_COMPONENT`
**CP6 status:** `PASS — pinned-source documentation review; runtime interoperability NOT_RUN`
**Scope:** record only capabilities/requirements visible in the pinned Wan, VACE, and ComfyUI source/documentation inventory from CP1. This is not a model evaluation, license approval, graph validation, or Blender-to-video pipeline certification.

## Evidence boundary

“Confirmed” in this checkpoint means *confirmed in the identified upstream source/documentation snapshot*. It does not mean executed or independently reproduced. The original source audit was static; no model weights, custom nodes, Python environments, graphs, servers, or Kaggle notebooks were installed or run. Hardware, runtime, storage, and cost are unknown. See `CP1_SOURCE_AUDIT.md` and the package `skills/blender-director/docs/SOURCE_REGISTER.md` for the pins and license distinctions.

## Pinned capability notes

| Component | What the pinned source/docs state | Confidence boundary / not established here |
|---|---|---|
| [Wan2.1](https://github.com/Wan-Video/Wan2.1/tree/9737cba9c1c3c4d04b33fcad41c111989865d315) | The README documents VACE 1.3B/14B variants, input/inference options, and 480p/720p-related usage constraints. The source repository reports Apache-2.0. | No checkpoint selected/downloaded; source license does not establish weight terms. Exact accepted input maps, Blender conventions, runtime, VRAM, and output quality are not measured in this phase. |
| [Official VACE](https://github.com/ali-vilab/VACE/tree/48eb44f1c4be87cc65a98bff985a26976841e9f3) | The repository documents preprocessing and inference pipelines and Gradio demos. Setup documentation names Python 3.10.13, CUDA 12.4, and Torch ≥2.5.1. The source repository/package reports Apache-2.0. | Checkpoint/model terms depend on the selected base/variant; no weights or environment were resolved. Setup values are documentation, not a successfully reproduced install. |
| [Wan2.2](https://github.com/Wan-Video/Wan2.2/tree/1ea34ff48f87168174e12956e200b1d908b1c5ff) | The README documents 5B TI2V and 14B variants and publishes GPU examples/requirements. | Published GPU examples (including 24-GB and 80-GB class claims recorded in CP1) are upstream claims only; no local capacity, performance, or cost is established. |
| [ComfyUI core](https://github.com/Comfy-Org/ComfyUI/tree/d01a94788a03b30ee1772a764e438686dcdc0408) | Pinned documentation/source includes Wan2.1 VACE inpainting/first-last-frame example blueprints and workflow queue/history mechanisms. | Core license is GPL-3.0. No ComfyUI server, API, graph, node, or checkpoint was run. Custom-node/model licenses remain separate. |
| [ComfyUI examples](https://github.com/comfyanonymous/ComfyUI_examples/tree/f9431bb000ce792094ff345446e22cac1ea6cef3) | The pinned examples tree contains `wan/vace_reference_to_video.json`, which names `wan2.1_vace_14B_fp16.safetensors`. | Repository metadata is `NOASSERTION`. The graph's own license, exact node requirements, checkpoint terms, dependency versions, inputs, and outputs are not validated; the graph is not bundled. |
| [WanVideoWrapper](https://github.com/kijai/ComfyUI-WanVideoWrapper/tree/a7439db30bed0c5b5fa437d77ae8a7bb220dfd00) | Identified in CP1 as a possible third-party wrapper; repository metadata reports Apache-2.0. | Not chosen; no compatibility, version matrix, dependency, model, or workflow validation is claimed. |

## What the Blender package proposes (not a compatibility result)

The CP4/CP5 contracts describe a *candidate neutral handoff* consisting of job identity/hash, scene/frame/timing, camera and beat references, RGB PNG, raw-depth OpenEXR, optional Normal OpenEXR, dimensions, file sizes, SHA-256, and a manifest. This records reproducible provenance for later inspection. It is not a Wan/VACE-required schema.

No source establishes that an arbitrary RGB/depth/normal triplet produced by this package is directly accepted by Wan2.1, VACE, Wan2.2, or any given ComfyUI node graph. Specifically, this checkpoint does **not** confirm:

- camera intrinsics/extrinsics or depth unit/normalization conventions;
- required masks, reference images, frame counts, aspect ratios, temporal sampling, or channel encoding for a selected graph;
- interoperability of Blender OpenEXR channel names/data with a particular preprocessing path;
- correct graph/node/checkpoint combinations or license terms for a chosen use;
- hardware sufficiency, runtime, memory headroom, or zero-cost operation;
- output fidelity, temporal consistency, identity/canon preservation, or user value.

## Decision and future gate

- Keep CP5 disconnected from inference. No model is selected and no checkpoint or ComfyUI graph is packaged.
- Keep the SIKOSH handoff neutral and `PROPOSED_NOT_VALIDATED`; do not upload files to Kaggle or call a paid/hosted API.
- A separately authorized local experiment must first pin the exact model/checkpoint and terms, ComfyUI/custom-node commits (if any), graph and its license, input/output schema, preprocessing, target hardware, storage/time budget, and test rubric. Then validate a tiny synthetic fixture with exact hashes before any project content.
- Report practical hardware and cost from measurements only; upstream memory claims cannot unlock Production or justify resource forecasts.

**CP6 conclusion:** the requested source-grounded capability notes are consolidated and pinned. **Interoperability remains `NOT_RUN / UNCONFIRMED`.** This phase adds no new integration or dependency.
