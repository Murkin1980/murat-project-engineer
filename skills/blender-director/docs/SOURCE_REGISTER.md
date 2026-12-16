# Blender Director — source and rights register

**Audit date:** 2026-12-16 UTC. **Method:** static review only; no source code, workflow, Blender add-on, model, checkpoint, or custom node was installed or run for this package. The source findings are summarized in `docs/checkpoints/CP1_SOURCE_AUDIT.md` and the repository-level `experiments/blender-director/CP1_SOURCE_AUDIT.md`.

## Design references (not dependencies)

| Source at pinned revision | License evidence recorded in CP1 | Design facts used | Status/limits |
|---|---|---|---|
| [Wan2.1](https://github.com/Wan-Video/Wan2.1/tree/9737cba9c1c3c4d04b33fcad41c111989865d315) | Repository/source metadata: Apache-2.0; model weights have separate terms. | README documents VACE 1.3B/14B variants, inputs, 480p/720p limits, and inference options. | Documentation/source was inspected statically; no checkpoint, inference, VRAM, or Blender interchange test. |
| [Official VACE repository](https://github.com/ali-vilab/VACE/tree/48eb44f1c4be87cc65a98bff985a26976841e9f3) | Repository/package metadata: Apache-2.0; checkpoint terms vary by base model/variant. | Source documents preprocessing/inference paths and demo workflows; setup documentation names Python 3.10.13, CUDA 12.4, and Torch ≥2.5.1. | These are pinned-source/documentation facts, not an Arena environment or compatibility test. No model rights conclusion for a future checkpoint. |
| [Wan2.2](https://github.com/Wan-Video/Wan2.2/tree/1ea34ff48f87168174e12956e200b1d908b1c5ff) | Repository/source metadata: Apache-2.0; weights separately governed. | README describes 5B TI2V and 14B variants and publishes GPU examples/requirements. | Any 24-GB/80-GB statements are upstream documentation, not measured capacity or cost. No model selection is made. |
| [ComfyUI](https://github.com/Comfy-Org/ComfyUI/tree/d01a94788a03b30ee1772a764e438686dcdc0408) | Repository metadata: GPL-3.0. | Pinned docs/source include Wan2.1 VACE video-inpainting/first-last-frame blueprints and workflow queue/history mechanisms. | No server, graph, node, API, or model was executed. Custom nodes/weights have separate terms. |
| [ComfyUI examples](https://github.com/comfyanonymous/ComfyUI_examples/tree/f9431bb000ce792094ff345446e22cac1ea6cef3) | Repository metadata: `NOASSERTION`; pinned to `master`. | The tree includes a `wan/vace_reference_to_video.json` example naming `wan2.1_vace_14B_fp16.safetensors`. | The graph license, exact node compatibility, weights, inputs, and output semantics are unverified; graph is not copied into this package. |
| [Kijai WanVideoWrapper](https://github.com/kijai/ComfyUI-WanVideoWrapper/tree/a7439db30bed0c5b5fa437d77ae8a7bb220dfd00) | Repository metadata: Apache-2.0. | Identified as a possible wrapper in the CP1 source inventory. | No source-level compatibility certification, test, or workflow adoption. Not a dependency. |

## Blender skill/MCP audit pointers

The following pinned repositories were examined only as references to prevent accidental duplication or unsafe integration. None is a runtime dependency, and no code or assets are included from them. License labels are GitHub metadata / repository notices, not legal clearance for bundled assets.

| Repository | Pin | Recorded license | Decision |
|---|---|---|---|
| `ahujasid/mcp-for-blender` | `c1f669ad7766e6b7625f4a9d42d9b923e0c5ed3f` | GPL-3.0 | No MCP server; arbitrary Python execution is outside this package. |
| `EL4CTEO/blender-skills` | `1c54784c5d8fa96e542fa0d570c0db1124cf7073` | MIT | Reference only; no source copied. |
| `EL4CTEO/rust-blender-mcp` | `96989a480a7423ba25dffed77ba09716590b7e31` | Apache-2.0 | Not selected; server/bridge not needed. |
| `ifBars/blender-agent-studio` | `3f4fc0a26825806beee455b7831ca56b3b70f045` | MIT | Reference only; no runtime. |
| `arjun988/blender-skills` | `7b6c2b12b00c9774d4e504f785db32ce9761f250` | MIT | No skill/backend setup or paid Meshy/API calls. |
| `djeada/blender-mcp-server` | `8fbb898420d010917632934f7ea3d6b216e8a4d5` | MIT | No server. Its documented controls do not make Python execution an OS sandbox. |
| `mromidev/claude-blender-skills` | `567116bf3514ce0e469c2cb5cb04fa974fca217a` | MIT code; sample media separately CC BY 4.0 | No code/media copied; no TTS/API. |
| `manfye/blender-film-making` | `ab6335b5e6d7f5a86ab44d0e3ff544884200cf17` | MIT code; example media CC BY 4.0 | Cost/workflow reference only; no code/assets copied. |
| `RobLe3/cc-blender-skill` | `a2634b588e80265e796aa53f8ab178d75105c2af` | MIT | Reference only; backend terms remain separate. |
| `digitalkeed/blender-agent-skills` | `98ce7f7d4d5b9eea79782736cf08e671e0a7e87c` | `NOASSERTION` / Other | No content copied; rights remain unclear. |
| `cn00/blender-mcp` (mirror) | `00b9ee68aecb174fff29793b48ef7675230d5004` | Mirror manifest says GPL-3.0-or-later | Mirror is not canonical proof; not adopted or run. |

## Rights and provenance rules

1. This package's Python/PowerShell/schema/test files are minimal independent implementation; no upstream source was copied. This statement does not override repository-wide licensing or the terms of Blender/FFmpeg selected by the local user.
2. No model weights, third-party characters, textures, HDRIs, photos, music, or example workflow files are bundled. The synthetic scene is created procedurally by the script.
3. An upstream source-code license does not clear a checkpoint, custom node, workflow JSON, external service, or generated-media use. Verify the exact intended checkpoint and all dependencies before any later inference test.
4. CP6 establishes documented capability notes from pinned official repositories only. It does not establish that an exact Wan/VACE graph accepts these Blender outputs.
5. The exact pins and caveats above derive from the CP1 audit; refresh and re-review them before using any source or model. Do not treat this register as legal advice.
