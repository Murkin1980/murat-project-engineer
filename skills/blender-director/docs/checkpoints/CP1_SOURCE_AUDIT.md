# Blender Director — CP1/CP2 Cross-Source Audit

**Audit date:** 2026-12-16 (UTC)
**MPE disposition:** `REUSE_COMPONENT`
**Result:** `PARTIAL` — static source comparisons are consolidated; no upstream component, model, or workflow was executed or adopted.
**Related record:** [`CP0_EXISTING_COMPONENTS.md`](CP0_EXISTING_COMPONENTS.md)
**Scope:** read-only review of pinned public source snapshots and GitHub metadata. No install, test/build, Blender or ComfyUI launch, model download, inference, render, paid/API call, or production-project access was performed.

## Checkpoint readout

| Area | State | Meaning |
|---|---|---|
| CP0 — existing components | `PARTIAL` | Prior local-repository and access discovery remains as recorded in CP0. |
| CP1 — external source audit | `PARTIAL` | Selected skill/MCP and video-generation sources were read statically. Claims and compatibility were not independently reproduced. The canonical Blender Lab MCP source was not identified. |
| Cross-source matrix | `CONSOLIDATED / STATIC ONLY` | Compatibility, license, and security evidence below is a comparison aid, not a compatibility certification or legal opinion. |
| CP5 — Blender/ffmpeg render | `NOT_RUN` | Both Blender and ffmpeg are unavailable in this environment. No render or generated artifact is claimed. |
| Wan/VACE workflow | `NOT_VALIDATED` | Example graphs and upstream source were located; no single pinned, rights-cleared, resource-bounded, reproducible Blender-to-video workflow was established. |

## Method and evidence limits

- Ten Blender skill/MCP repositories plus one Blender Lab mirror were pinned and selectively inspected using temporary snapshots under `/tmp/blender-source-audit/` and GitHub API source reads; VACE, Wan 2.2 and ComfyUI example materials were read through GitHub API. No upstream source was run.
- GitHub license metadata and repository-level license files do not establish the licensing of every bundled asset, model weight, graph, dependency, generated output, or downstream use. Upstream test/performance statements below are attributed claims, not session results.
- Test-file counts are static inventory counts only. No test, installer, Blender add-on, server, MCP tool, workflow JSON, inference, or security control was executed.
- The exact canonical Blender Lab MCP repository remains unverified. `cn00/blender-mcp` is a mirror and is not treated as canonical evidence.
- The temporary source snapshots may be removed with the sandbox; the pinned public URLs in the source register are the durable references.

## 1. Blender skills and MCP compatibility matrix

“Compatibility” here means only what the inspected source advertises or declares. `Unverified here` means there was no independent run in this session.

| Candidate | Declared compatibility / footprint | Available validation evidence | Static disposition |
|---|---|---|---|
| [RobLe3/cc-blender-skill](https://github.com/RobLe3/cc-blender-skill/tree/a2634b588e80265e796aa53f8ab178d75105c2af) | v1.4.0 reports 30 skills. Plugin manifest lists Blender Lab MCP at Blender ≥5.1 or ahujasid MCP at Blender ≥4.0. | Upstream integration report claims Blender 5.1.1 checks: 6/6 host tests, 12/12 export checks, and 35/35 recipes through each MCP backend. Native Codex workflows are reported; native Claude Code workflow, Unreal import behavior, and Blender 4.x/newer-version validation remain incomplete in that report. Not reproduced here. | Reference material only. The selected MCP backend retains its own license and security boundary; the skill pack does not certify either backend. |
| [digitalkeed/blender-agent-skills](https://github.com/digitalkeed/blender-agent-skills/tree/98ce7f7d4d5b9eea79782736cf08e671e0a7e87c) | Eight skills. Installer uses Python 3.9+ standard library and copies skills into Codex or Claude skill directories. Validation document reports Blender 5.2.3 LTS, Cycles CPU and AgX. | These are upstream documentation claims. Claude skill discovery/workflow is explicitly untested there; this session ran no tests. | Potential instruction-only reference; the repository-level license is `NOASSERTION`/“Other”, and gallery media has additional restrictions (see license matrix). Do not copy assets or assume commercial rights. |
| [djeada/blender-mcp-server](https://github.com/djeada/blender-mcp-server/tree/8fbb898420d010917632934f7ea3d6b216e8a4d5) | Python ≥3.10. README says Blender ≥3.6, while the add-on manifest sets a minimum of 4.2. Compatibility docs claim Linux Blender 3.6.23, 4.5.3, 5.0.0 and Windows 4.5.3. README says 59 recipes; inspected `recipes.json` contains 68. | 83 `test_*.py` files counted statically; none run. Version claims and the recipe-count mismatch remain upstream-only. | Most explicit policy controls among the reviewed Python MCP sources, but Python execution is not sandboxed. Do not treat policy limits as an OS isolation boundary. |
| [ahujasid/mcp-for-blender](https://github.com/ahujasid/mcp-for-blender/tree/c1f669ad7766e6b7625f4a9d42d9b923e0c5ed3f) | Python ≥3.10. Exact Blender minimum was not independently established in this pass; RobLe's manifest separately lists its backend path at Blender ≥4.0. | Safe-mode and telemetry modules/tests were found in source, alongside external/premium generation/provider integrations. No setup, add-on, or behavior was run. | Arbitrary Python execution and external provider/API use require separate review. The presence of a safe-mode module is not proof that a deployed setup is constrained. |
| [EL4CTEO/blender-skills](https://github.com/EL4CTEO/blender-skills/tree/1c54784c5d8fa96e542fa0d570c0db1124cf7073) | README advertises 28 skills and 45 headless tools for Blender 5.2 LTS/5.3. CI lists Blender 5.2.3, 5.2.5, 5.3.0 and 5.3.1. The host runner documents Python ≥3.9; the npm installer is another install path. | CI configuration and tests were inspected, not run. | Useful workflow/reference surface, not a sandbox: helpers launch local Blender scripts. The inspected runner has no demonstrated wall-clock/resource isolation. |
| [EL4CTEO/rust-blender-mcp](https://github.com/EL4CTEO/rust-blender-mcp/tree/96989a480a7423ba25dffed77ba09716590b7e31) | Apache-2.0; advertises 21 typed tools and Blender ≥4.2. | README's “30×” comparison is against ahujasid 2.4.1 on Blender 5.3/Windows 11; not reproduced. Crate tests/E2E materials were inspected, not run or built. | Guarded execution is still explicitly not a sandbox. `--exec off` disables scripts; optional TCP bridge uses an unencrypted token, with loopback/SSH tunneling recommended by its docs. Not selected. |
| [ifBars/blender-agent-studio](https://github.com/ifBars/blender-agent-studio/tree/3f4fc0a26825806beee455b7831ca56b3b70f045) | MIT. CI pins Bun 1.3.5. A definitive Blender-version compatibility matrix was not established in this review. | Static inventory found 32 TypeScript tests and 14 Python `test_*.py` files. None run. | Source documents bounded tool parameters/output handling, but that is not a demonstrated sandbox or complete security review. |
| [arjun988/blender-skills](https://github.com/arjun988/blender-skills/tree/7b6c2b12b00c9774d4e504f785db32ce9761f250) | MIT; README advertises 95 skills. Setup uses ahujasid Blender MCP (including `uvx` configuration); a Blender-version support matrix was not established. | Static docs require reading live MCP schemas. Meshy guidance requires explicit user approval because it can consume paid API credits. No setup or tool call was run. | Skill pack license does not subsume the separately licensed ahujasid backend or any paid/provider terms. No integration selected. |
| [mromidev/claude-blender-skills](https://github.com/mromidev/claude-blender-skills/tree/567116bf3514ce0e469c2cb5cb04fa974fca217a) | README targets Blender 4.4+; workflows were made on 5.2. Requires Python and ffmpeg; NumPy/SciPy are needed for some sound workflows. | Tutorial/workflow materials and scripts were read statically; no test or render was run. | Not a generic controlled runtime. Its local Blender bridge accepts arbitrary Python, and an included ElevenLabs script can use a secret API key and incur external charges. |
| [manfye/blender-film-making](https://github.com/manfye/blender-film-making/tree/ab6335b5e6d7f5a86ab44d0e3ff544884200cf17) | MIT code. README targets Blender 4.2+ (tested on 5.3), recent ffmpeg with `drawtext`, Claude Code, and a capable GPU. Three example films are supplied. | README reports Apple M2/Metal renders and logged multi-hour render totals; those results are upstream claims. No test/CI run or render in this session. | Useful cost-budgeting and film-workflow reference; local headless Python/render scripts are not a sandbox. Example films/media are separately CC BY 4.0. |
| [cn00/blender-mcp](https://github.com/cn00/blender-mcp/tree/00b9ee68aecb174fff29793b48ef7675230d5004) — **mirror** | Mirror manifest says Blender ≥5.1; Python ≥3.10; `mcp[cli]>=1.2,<2`, `docutils`, `pyyaml`; 41 tool modules and 7 `test_*.py` files counted. | Static inspection only; no tests or server run. Guessed GitHub slugs for the canonical project returned 404; the candidate canonical location `https://projects.blender.org/lab/blender_mcp` was not queried. | Do not substitute this mirror for canonical-source verification. Its inspected network/execution path is a high-risk candidate (security matrix below), not an adopted backend. |

## 2. License and asset-rights matrix

License labels below reflect repository metadata or the inspected license notice at the pinned revision. They are not a full compatibility opinion. No source, graph, image, model weight, or media asset was copied into MPE by this audit.

| Source | Code/repository license evidence | Separate assets, weights, or dependencies | Reuse gate for this work |
|---|---|---|---|
| RobLe3/cc-blender-skill | GitHub metadata: MIT. | Its manifest can select Blender Lab MCP or ahujasid MCP; each backend retains its own terms. | Do not bundle a backend or infer its terms from the skill pack's MIT license. |
| digitalkeed/blender-agent-skills | GitHub metadata: `NOASSERTION` / “Other”; not a clear standard license grant. | Gallery notice is narrower than the source: display/attribution only; no standalone redistribution or commercial reuse. | Rights clarification required before reuse; do not redistribute gallery art. |
| djeada/blender-mcp-server | GitHub metadata: MIT. | Python packages and optional integrations still have their own terms. | No code copied; MIT does not establish runtime safety. |
| ahujasid/mcp-for-blender | GitHub metadata: GPL-3.0. | External/premium provider integrations and generated services have independent terms/costs. | No code copied or installed; assess GPL obligations and provider terms before any future distribution/use. |
| EL4CTEO/blender-skills | GitHub metadata: MIT. | Local helpers/installers and Blender itself remain separate components. | No code copied. |
| EL4CTEO/rust-blender-mcp | GitHub metadata: Apache-2.0. | Rust crates, Blender add-on, and any remote bridge deployment have separate review requirements. | No code copied. |
| ifBars/blender-agent-studio | GitHub metadata: MIT. | Runtime dependencies and any Blender-side component remain separate. | No code copied. |
| arjun988/blender-skills | GitHub metadata: MIT. | Its documented ahujasid MCP backend is GPL-3.0; Meshy/provider service terms and charges are separate. | MIT skill files do not license the backend or paid service. No integration. |
| mromidev/claude-blender-skills | Code: MIT. | Example rendered films, posters and preview GIFs: CC BY 4.0 with attribution/change notice. ElevenLabs use has separate service terms and cost. | Do not reuse media without CC BY attribution; no API call. |
| manfye/blender-film-making | Skills/scripts: MIT. | Example MP4 films, JPG posters and preview GIFs: CC BY 4.0, with credit to `github.com/manfye/blender-film-making` and change indication. | Keep source/media license notices distinct; no media copied. |
| cn00/blender-mcp mirror | Mirror manifest: GPL-3.0-or-later. | Mirror status leaves provenance/canonical correspondence unverified. | No use as a substitute for the canonical source; no code copied. |
| ali-vilab/VACE | Repository/package metadata: Apache-2.0 for code. | VACE checkpoints inherit the relevant base-model terms; VACE-LTX is identified as RAIL-M, while Wan variants inherit Wan terms. | Code license does not clear weights. Exact checkpoint and intended use must be checked separately. |
| Wan-Video/Wan2.1 | Repository metadata: Apache-2.0 for source. | Model/checkpoint terms are separate and must be checked per weight. | No weights downloaded; do not infer checkpoint rights from source-code license. |
| Wan-Video/Wan2.2 | Repository metadata: Apache-2.0 for source. | Model/checkpoint terms are separate and must be checked per weight. | No weights downloaded; do not infer checkpoint rights from source-code license. |
| Comfy-Org/ComfyUI | Repository metadata: GPL-3.0. | Custom nodes, partner/API nodes, models, and workflows can have independent licenses/terms. | No install or run. Exclude paid/partner nodes from any future zero-budget candidate. |
| comfyanonymous/ComfyUI_examples | Repository metadata: `NOASSERTION`. | Example workflow JSONs and referenced models/nodes have no blanket license clearance established here. | Do not copy/package the example graph as if its license were established. |
| kijai/ComfyUI-WanVideoWrapper | Repository metadata: Apache-2.0. | Its compatibility/dependency/model terms were not reviewed in this audit. | Lead only; no workflow inclusion or license clearance. |

## 3. Execution and security boundary matrix

This is a static threat-screen, not a penetration test. “No evidence found” means only that the reviewed paths did not establish the control; it is not proof about every configuration.

| Candidate | Inspected execution/network boundary | Main risk or unknown | Gate |
|---|---|---|---|
| Blender Lab MCP mirror (`cn00`) | Add-on defaults to `127.0.0.1:9876`, schedules Python `exec`, and has a weak sandbox blocking only four Blender operators. Inspected HTTP handler uses wildcard CORS; no authentication mechanism was found in that path. Optional MCP HTTP transport disables DNS-rebinding protection and allows wildcard CORS. | Treat as high-risk arbitrary local code execution. The source is a mirror; canonical code and deployment controls are unresolved. | Do not run or expose it. Require canonical-source verification and a separately reviewed security design before any future use. |
| ahujasid MCP | Add-on executes supplied Python using `exec`; safe-mode and telemetry modules exist; external/premium provider references are present. | Arbitrary code runs in Blender's user context. Safe-mode defaults/effectiveness and provider/network behavior were not exercised. | No setup, install, client-config write, or tool call. |
| djeada MCP | Policy documents authenticated loopback bridge, command/path/time limits, disabling Python/inline code, and network-off mode. Approved Python runs with Blender's OS-user permissions. | Policy controls constrain inputs but do not sandbox approved Python or protect the host from it. | Better-documented controls are not sufficient to authorize a runtime here; no process launched. |
| EL4CTEO Rust MCP | Guarded execution; `--exec off` disables scripts. Optional TCP remote bridge uses an unencrypted token; docs recommend loopback/SSH tunneling. | Not a sandbox against a determined attacker; remote token is not encrypted in transit. | No server/build; remote transport not accepted. |
| mromidev bridge | Skill source creates an unauthenticated local socket on `127.0.0.1:9876` and sends arbitrary Python to Blender. A separate script reads `ELEVENLABS_API_KEY`. | Local code execution plus possible secret use/external charge. Loopback binding alone is not an authorization boundary. | Do not launch; never provide credentials or allow paid calls in this scope. |
| EL4CTEO skills/runner | Installer copies skill files; helpers invoke local Blender scripts. | Skill instructions and a local subprocess runner do not sandbox Blender Python or impose a demonstrated OS resource boundary. | Reference only; no installation or runner invocation. |
| RobLe skill | Package can select either the Blender Lab or ahujasid backend. | Backend security and licensing are inherited; upstream test counts are not security evidence. | Do not treat the package as a safe wrapper around MCP. |
| arjun988 skill pack | Uses ahujasid MCP; Meshy skill calls for explicit approval because it can spend API credits. | Inherits arbitrary-code/backend risk; Meshy is an external, potentially paid service. | No backend setup or Meshy/API call. |
| digitalkeed skill pack | Installer documentation says it copies skills without downloads or agent-config edits. | Installer simplicity is not a sandbox guarantee for scripts or future agent execution. | No install; inspect any invoked script separately before use. |
| ifBars agent studio | Source documents bounded parameters/output handling. | A full sandbox/security boundary was not established from the selected files; tests were not run. | No launch or adoption. |
| manfye film skills | Headless Blender and shell/Python scripts execute locally; render helper includes a hard render-budget workflow. | Local code has the invoking user's permissions; no separate sandbox was established. | Reference-only; no script or render run. |
| VACE / Wan / ComfyUI graph stack | Code, custom-node graph, weights and inference were not executed. | Dependency/supply-chain, server exposure, model load and per-node behavior remain unaudited. Paid/partner nodes are outside scope. | No install, weight download, server exposure or inference. Any future test must be local, pinned, reviewed and explicitly authorized. |

## 4. Wan/VACE/ComfyUI workflow evidence and compatibility gaps

| Component | Pinned source evidence | What was found | What remains unverified |
|---|---|---|---|
| [Wan2.1](https://github.com/Wan-Video/Wan2.1/tree/9737cba9c1c3c4d04b33fcad41c111989865d315) | Apache-2.0 source; README covers VACE 1.3B/14B variants, inputs, 480p/720p limits and inference options. | VACE is an upstream Wan video-generation path; source code and model weights have separate terms. | No model weights, GPU run, runtime/VRAM measurement, or Blender interchange test. |
| [VACE](https://github.com/ali-vilab/VACE/tree/48eb44f1c4be87cc65a98bff985a26976841e9f3) | Apache-2.0 repository/package. Setup docs report Python 3.10.13, CUDA 12.4 and Torch ≥2.5.1; preprocessing/inference pipelines and Gradio demos are documented. | Official source and model-license distinctions were reviewed; the dependency stack is substantial. | No environment resolution, checkpoint download, inference, throughput/VRAM measurement, or proof that a selected checkpoint's terms fit the intended use. |
| [Wan2.2](https://github.com/Wan-Video/Wan2.2/tree/1ea34ff48f87168174e12956e200b1d908b1c5ff) | Apache-2.0 source. README describes 5B text/image-to-video and 14B variants. | Upstream claims TI2V-5B can run on 24-GB GPU and 14B examples use 80-GB GPU. | Claims not measured; no model weights or inference run. This is not proof of local availability, acceptable cost, or workflow compatibility. |
| [ComfyUI](https://github.com/Comfy-Org/ComfyUI/tree/d01a94788a03b30ee1772a764e438686dcdc0408) | GPL-3.0 core at the pinned source snapshot. | Source includes `Video Inpainting (Wan2.1 VACE)` and `FLF2V (Wan2.1 VACE)` blueprints and queue/history/WebSocket workflow routes. | No server, graph, node, API route, model or inference run. Core license does not clear custom nodes or weights. |
| [ComfyUI_examples](https://github.com/comfyanonymous/ComfyUI_examples/tree/f9431bb000ce792094ff345446e22cac1ea6cef3) | GitHub metadata: `NOASSERTION`; default branch was `master` when pinned. | `wan/vace_reference_to_video.json` is described with `wan2.1_vace_14B_fp16.safetensors`; Wan2.2 examples are also present. | Graph license, exact node versions, graph validity, required weights/terms, hardware, runtime, cost and Blender image/mask/video handoff were not verified. |
| [ComfyUI-WanVideoWrapper](https://github.com/kijai/ComfyUI-WanVideoWrapper/tree/a7439db30bed0c5b5fa437d77ae8a7bb220dfd00) | GitHub metadata: Apache-2.0. | Identified as a possible third-party wrapper. | Not source-reviewed for compatibility; no tests or workflow use. |

**Result:** examples exist, but there is no reproducible, rights-cleared, zero-budget workflow evidenced by this audit. In particular, the graph's license and exact node/model stack are not pinned together; checkpoint terms are distinct from source-code licenses; no GPU capacity or cost was measured; and Blender-to-VACE/ComfyUI input/output semantics were not tested. Do not call this a validated pipeline or a no-cost path.

## 5. Consolidated findings and stop conditions

1. **Keep `REUSE_COMPONENT`.** Continue reusing MPE governance, EXP-23 action/beat evidence, EXP-24 source/storyboard/media-manifest semantics and EXP-54's isolated furniture boundary as recorded in CP0. This audit does not authorize a new runtime, global skill activation, upstream code execution, model download, private-project integration or production rollout.
2. **No MCP backend is approved by this review.** Djeada documents useful policy controls but executes approved Python with the Blender user's permissions. Rust MCP explicitly is not a sandbox and its optional TCP token is unencrypted. The inspected Blender Lab mirror is especially unsuitable as a default due to unauthenticated arbitrary execution/CORS findings and unresolved canonical provenance.
3. **Keep skill packs as reference-only.** Their code licenses vary, some are unclear, and their host/version claims are heterogeneous. A skill package is not an execution sandbox. No upstream skill files or gallery assets were imported.
4. **Do not select a Wan/VACE graph yet.** Before any authorized test, the exact graph, ComfyUI/custom-node commits, checkpoint files/hashes and license terms, GPU/runtime budget, and Blender handoff contract must all be fixed. Exclude paid/partner nodes and API services from a zero-budget candidate.
5. **Resolve open source and rights questions first.** Identify and inspect the canonical Blender Lab MCP repository (the `cn00` mirror is not a substitute); obtain rights clarity for digitalkeed's `NOASSERTION` package/gallery and the ComfyUI example graph; select model terms based on intended usage, not code-license metadata.
6. **No CP5 evidence exists.** Blender and ffmpeg are unavailable here. No Blender scene, render, generated video, inference output, VRAM figure, cost figure, performance claim or Verified Relief Unit is produced by this report.

## Pinned source register

The links in the matrices above point to the pinned revisions. For the reviewed Blender skill/MCP repositories, the corresponding pinned commits are:

| Repository | Commit | GitHub license metadata |
|---|---|---|
| `ahujasid/mcp-for-blender` | `c1f669ad7766e6b7625f4a9d42d9b923e0c5ed3f` | GPL-3.0 |
| `EL4CTEO/blender-skills` | `1c54784c5d8fa96e542fa0d570c0db1124cf7073` | MIT |
| `EL4CTEO/rust-blender-mcp` | `96989a480a7423ba25dffed77ba09716590b7e31` | Apache-2.0 |
| `ifBars/blender-agent-studio` | `3f4fc0a26825806beee455b7831ca56b3b70f045` | MIT |
| `arjun988/blender-skills` | `7b6c2b12b00c9774d4e504f785db32ce9761f250` | MIT |
| `djeada/blender-mcp-server` | `8fbb898420d010917632934f7ea3d6b216e8a4d5` | MIT |
| `mromidev/claude-blender-skills` | `567116bf3514ce0e469c2cb5cb04fa974fca217a` | MIT |
| `manfye/blender-film-making` | `ab6335b5e6d7f5a86ab44d0e3ff544884200cf17` | MIT (code; examples separately CC BY 4.0) |
| `RobLe3/cc-blender-skill` | `a2634b588e80265e796aa53f8ab178d75105c2af` | MIT |
| `digitalkeed/blender-agent-skills` | `98ce7f7d4d5b9eea79782736cf08e671e0a7e87c` | NOASSERTION / Other |
| `cn00/blender-mcp` (mirror) | `00b9ee68aecb174fff29793b48ef7675230d5004` | GPL-3.0-or-later (mirror manifest) |

Video-source pins are embedded in the workflow table. `ComfyUI_examples` was pinned to `f9431bb000ce792094ff345446e22cac1ea6cef3` on its `master` branch; its repository metadata reports `NOASSERTION`.
