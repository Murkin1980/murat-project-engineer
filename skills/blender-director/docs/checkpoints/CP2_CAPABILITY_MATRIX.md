# Blender Director — CP2 Capability and Deduplication Matrix

**Date:** 2026-12-16 (UTC)
**Disposition:** `REUSE_COMPONENT` · **CP2 result:** `PASS (static inventory and design boundary)`
**Scope:** classify capabilities, MPE overlap, and decisions using local MPE evidence plus the CP1 source audit. This is not runtime compatibility certification. No upstream code is imported or run.

## Decision summary

Build one opt-in, repository-local `skills/blender-director/` instruction package with a small independent, file-based Blender CLI fixture. Reuse MPE governance, EXP-23 action/beat coverage, EXP-24 source/storyboard/media/provenance semantics, and downstream Remotion as already recorded. Do not add an MCP server, persistent agents, new narrative engine, second video composer, external asset library, global skill installation, or Wan/VACE dependency.

CP2 is complete for **static capability classification and duplicate elimination**. Blender runtime behavior, external-project compatibility, and Wan/VACE interoperability remain unverified and belong to later local execution gates.

## Capability matrix

| Capability | Existing MPE component/evidence | External evidence from CP1 | CP2 decision | Boundary / remaining proof |
|---|---|---|---|---|
| Scope, approvals, privacy, zero-budget, run states | `AGENTS.md`, governance docs, experiment/skill conventions | Every external skill has its own setup and runtime assumptions | **REUSE unchanged** | No new policy engine, global activation, credentials, paid service, or production access. |
| Canonical source and action identity | EXP-23 action/beat evidence; EXP-24 frozen source contract and 20-action/6-beat local sanitized fixture | Skill packs advertise source-to-scene orchestration but do not replace MPE's source authority | **REUSE IDs and coverage model** | AI-serial-v2 stays authoritative; private canonical repo remains inaccessible. Do not copy/reconstruct canon text. |
| Beat mapping, storyboard marks, timings and cues | EXP-24 `SCENE_CONTRACT.json` + `EDITORIAL_STORYBOARD.json`; EXP-23 mark/action coverage | External film skills provide workflow ideas, not a need for a new source/storyboard format | **REUSE existing contracts** | Blender shot records reference beat/action IDs; timings/camera/render fields are derived extensions only. |
| Media slots, output identity, provenance, revision | EXP-24 `MEDIA_MANIFEST.json` (slot-to-file mapping, SHA-256, approval/replacement history) | External packages vary in asset naming and rights | **REUSE semantics; adapt output types** | Add RGB/depth/optional normal frame records without forking the generic manifest. Record generated outputs as derived artifacts. |
| Scene construction and placeholder assets | No tracked BPY implementation found in MPE | Public repositories demonstrate different builders/runners; licenses and safety vary | **New minimal independent fixture** | Procedural geometry/materials only, no third-party code, textures, HDRI, music, or characters. Keep it experiment-local. |
| Characters, animation, camera cuts, lighting | No existing MPE Blender runtime | External skill packs provide examples, but none is adopted as a runtime | **Implement as one bounded scene script** | Two explicitly synthetic placeholders, three fixed cameras, simple keyframes and deterministic lights; not a production character system. |
| Render orchestration, checkpoint/resume | No MPE Blender frame runner/manifest | Several upstream runners exist; claims are not reproduced and some accept arbitrary Python | **New file-based, per-frame manifest** | Hash outputs, atomically update state, skip only complete hash-verified frames. No queue, daemon, remote server, or parallel render farm. |
| RGB frame export | No MPE Blender exporter | Native Blender render outputs are documented upstream, but untested here | **Implement in local fixture** | PNG RGB; host run required before declaring operational. |
| Depth export | No MPE depth contract | VACE/Wan documentation and example graphs establish interest in video-conditioning workflows, not Blender depth interchange | **Implement as raw float EXR candidate** | Declare units/camera clip metadata; verify actual channel, alignment, values and reader behavior locally. No claim that VACE accepts this exact map. |
| Additional control maps | No MPE contract | CP1 found VACE/ComfyUI examples but no validated Blender map input contract | **Optional normal EXR only** | Rationale: geometric orientation cue for downstream review/conditioning experiments. Mark coordinate/color-space semantics unverified. No mask, pose, optical-flow, or cryptomatte promise. |
| MP4 assembly | EXP-24 Remotion composition/preview path already exists and passed its own test boundary | Some external Blender film skills use ffmpeg | **Keep Remotion optional downstream; use ffmpeg only in the standalone local CP5 package** | Do not introduce another product-level composition engine. Smoke renders remain frame-only; Preview may assemble MP4 after contiguous-frame QA. |
| Style DNA / visual profile | No accessible Style DNA contract/source | External art-direction skill packs cannot establish the private project contract | **Explicit local style fields only** | No Style DNA API, inferred schema, dependency, or integration claim. |
| Wan/VACE generation or restyling | No verified MPE integration | Official VACE/Wan docs and ComfyUI example graphs reviewed statically in CP1 | **Optional later handoff only** | No model/node selection, download, training, inference, Kaggle upload, or automatic step in CP5. See CP6 and `SIKOSH_KAGGLE_HANDOFF.md`. |
| MCP/agent tools | No Blender server in MPE and none required by the local workflow | CP1 describes Djeada, ahujasid, Rust, Blender Lab mirror, and wrappers with different controls/licenses | **Do not add/adopt** | A local Codex session can run an explicit PowerShell command; that is enough. Arbitrary-Python MCP servers add an unnecessary execution boundary. |
| Audio/TTS | Not required by the synthetic test scene; EXP-23/24 remain separate | Some external skills use paid audio APIs | **Exclude** | No voice, music, ElevenLabs, TTS, or paid API call. |
| Furniture/product adapter | EXP-54 is planned and isolated | External modeling skills do not authorize Kupe/Salamat integration | **Defer** | Do not alter dimensions, BOM, or project contracts; no furniture assets in CP5. |
| Test/evidence packaging | MPE uses checklists, manifests, hashes and experiment records | External test claims are upstream claims only | **Use independent stdlib tests + JSON Schema** | Validate schema/examples in Arena; syntax-check the Blender script without importing `bpy`; runtime/render remains `NOT_RUN` until local Windows execution. |

## Explicit duplicate-elimination map

| Avoid creating | Existing authoritative owner | Blender Director relationship |
|---|---|---|
| New AI-serial source, beat map, action ledger, dialogue/canon store | AI-serial-v2 owner source; local EXP-24 frozen contract/approved sanitized fixture | Read approved IDs and refer to them. Do not copy private canon into the package. |
| New generic storyboard, timing, cue, or media-manifest engine | EXP-23/EXP-24 | Add only scene/shot/camera/render fields that reference existing scene/beat/action identities. |
| New second video-composition platform | EXP-24 Remotion preview/composition | Export a small explicit image-sequence manifest; downstream owner chooses an existing composer. ffmpeg is only the local CP5 convenience output. |
| Separate director, cinematographer, lighting, animation, QA agents | MPE opt-in skill convention | One `SKILL.md` with logical phases/roles, one deterministic local scene script. No autonomous multi-agent graph. |
| Blender MCP, Rust MCP, socket bridge, remote HTTP service | No MPE component; not required | None. PowerShell invokes installed Blender locally and returns output paths/errors. |
| Asset library or borrowed scene/content pack | None required | Procedural primitives and materials only. Every asset in the fixture is generated from the script. |
| Wan/VACE wrapper, custom nodes, model registry or inference server | Not present in MPE and not validated | None. Provide a neutral handoff contract; leave inference to a separately authorized owner environment. |
| Style DNA integration | No readable owner contract | Keep an optional inline/file profile boundary; no adapter until the owner contract is accessible. |

## Compatibility and rights gates inherited from CP1

- CP1 is a static source audit. Upstream version claims and tests are not reproduced. No third-party code is copied into the implementation.
- License metadata does not clear gallery art, workflow JSON, models, custom nodes, weights, or generated-media usage. The CP5 fixture avoids these materials entirely.
- No MCP backend is approved. No unauthenticated bridge, arbitrary Python socket, remote token, wildcard-CORS service, or paid provider enters the package.
- The Wan/VACE handoff is a file-format proposal only; model-specific terms, exact conditioning inputs, GPU capacity, and graph compatibility remain open.

## CP2 acceptance record

- Every requested capability is assigned to **reuse**, **minimal independent implementation**, **optional later handoff**, or **defer/exclude**.
- Existing MPE narrative/video contracts have clear ownership; no parallel source/storyboard/manifest engine is proposed.
- No third-party source code, model, texture, HDRI, sound, or image asset is bundled.
- No new service, global activation, paid operation, or private-project write is authorized.
- **CP2:** `PASS` for the static capability/deduplication decision. This does not upgrade CP0/CP1 access limits or prove Blender/VACE execution.

## References

- `experiments/blender-director/CP0_EXISTING_COMPONENTS.md`
- `experiments/blender-director/CP1_SOURCE_AUDIT.md`
- `experiments/exp-23-papermorph-interactive-artifact/evidence/cp02-ai-serial-results.md`
- `experiments/exp-24-hyperframes-pr-video/cp13/SCENE_CONTRACT.json`
- `experiments/exp-24-hyperframes-pr-video/cp13/EDITORIAL_STORYBOARD.json`
- `experiments/exp-24-hyperframes-pr-video/cp13/MEDIA_MANIFEST.json`
- `docs/experiments/INTAKE-20261208-BLENDER-FORMA.md`
