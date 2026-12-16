# CP0 — Existing Component Discovery

**Date:** 2026-12-16 (UTC)  
**MPE disposition:** `REUSE_COMPONENT`  
**Result:** `PARTIAL` — local portfolio discovery passed; several owner-named projects are not readable in this checkout or through the configured GitHub connection.  
**Scope:** read-only discovery; no production project, canon, remote repository, GPU, Blender process, or external code was modified or executed.

## Branch and prior-work check

- Session branch: `arena/2497787f-murat-project-engineer` (active; fixed by the Arena session).
- Base: `3c456b2a97d45237542ec766c12e22e50a2c45ac`.
- The requested remote branch name `arena/blender-director-skill` was checked with `git ls-remote --heads origin`; no matching remote ref was returned. No local branch with that name exists in the checkout.
- Arena's repository-work instructions fix this session to the named active branch and prohibit creating/switching to another branch. Work therefore stays on the current session branch; `main` is not edited, and no merge/deployment is authorized.
- No local `blender-director-skill` package, Blender/BPY integration, or Blender render experiment was found in the checkout. The repository-wide Python scan found no tracked `import bpy` / `from bpy` calls. No prior work under an alternate branch was available in local refs.

## Component inventory

| Component | Current evidence | State | Reuse decision |
|---|---|---|---|
| Murat Project Engineer core | `AGENTS.md`, `docs/governance/SCOPE-CHANGE-CONTROL.md`, MPE contracts, gates and plugin skill | Active source of truth for risk, handoffs, verification, cost, and scope | Reuse unchanged; do not add an orchestrator, server, database, runtime, or global skill activation. |
| Existing skill placement | `skills/murat-project-engineer/`, `skills/furniture-commercial-proposal/`, `skills/ux-ui/` | Skills are repository-local, progressive instruction packages; the furniture skill is commercial-artifact focused, not Blender scene control | Place the draft reusable skill under `skills/blender-director/`; use MPE's existing skill conventions. Keep it opt-in and uninstalled globally. |
| Reusable derived-artifact pattern | `docs/REUSABLE_DERIVED_ARTIFACT_PATTERN.md` | Active `REUSE_COMPONENT` pattern: authoritative source → stable IDs/beats → cues/timings → asset slots → assembly → QA → minimal-diff revision | Reuse as the production spine; do not create another storyboard/video platform. |
| EXP-23 — Papermorph | `experiments/exp-23-papermorph-interactive-artifact/` and registry | `PASS`; AI-serial fixture had 20/20 action coverage, six bounded previs frames, no canon changes. Reuse only the mark-based narration↔visual sync contract; engine not adopted. | Reuse stable action/beat identity and coverage evidence; do not adopt its engine. |
| EXP-24 — HyperFrames/Remotion | `experiments/exp-24-hyperframes-pr-video/cp13/` and registry | `PASS`; the CP-13 source→storyboard→media-manifest→Remotion-preview path, 360 px QA and three minimal-diff revisions are already proven. | Reuse the existing story/beat/media/provenance shape. Blender is an optional scene/render adapter, not a parallel video pipeline. |
| EXP-30 — Cinematic Scene Continuity | `experiments/cinematic-scene-continuity-2026-10-08/TASK.md` and registry | `PLANNED / NOT RUN`; defines AI-serial continuity criteria and an approved-scene A/B boundary. | Do not claim its experiment was run or duplicate its future A/B. Blender previs may supply a bounded input only under a later owning-project authorization. |
| EXP-47 — Skill Multik | `docs/experiments/EXP-47-SKILL-MULTIK-INTAKE.md` | `PLANNED / REGISTRATION ONLY`; CP-01 is not executed. | Avoid a second skill-library integration study; reuse its overlap rules if it is later authorized. |
| EXP-52 — VidLab (canonical registry) | `docs/experiments/VIDLAB-20261123-INTAKE.md` and `experiments/EXPERIMENT_REGISTRY.json` | `PLANNED`; this is the canonical EXP-52 in the checked-out registry. | Do not use “Blender Furniture Agent EXP-52” as a canonical ID. |
| EXP-54 — Blender Furniture Agent / Forma | `docs/experiments/INTAKE-20261208-BLENDER-FORMA.md` and registry | `PLANNED`; isolated dimensioned-module comparison for Kupe; historical chat label “EXP-52” is explicitly non-canonical. Deep-change stop before altering Kupe geometry/BOM/visualization contracts. | Reuse as the furniture benchmark arm; keep separate from the shared Director skill and do not change Kupe contracts. |
| Existing story JSON | `experiments/exp-24-hyperframes-pr-video/cp13/SCENE_CONTRACT.json`, `EDITORIAL_STORYBOARD.json`, `MEDIA_MANIFEST.json` | Existing source-grounded IDs, action coverage, timing, assets, provenance, approvals, and output metadata | Extend/wrap these semantics for Blender-specific scene, camera, render, and continuity fields; do not replace or fork a second generic storyboard contract. |
| Existing renderer | EXP-24 Remotion composition and preview tooling | `PASS` for a derived-video assembly path; not a Blender scene renderer | Keep Remotion as optional downstream assembly. Add only a thin file-based handoff convention, not an adapter service. |
| Existing Blender/BPY scripts and render adapters | Search of tracked local files and Python imports | None found in this checkout | A small, isolated BPY example is new but task-authorized; it must remain self-contained and dependency-free. |
| Style DNA Engine | No local project/package/contract found by name or variant | Not inspectable locally | Define only an optional, file-based style-profile boundary. No dependency, API call, inferred project schema, or claim of integration. |
| Kupe Project / Blender Furniture Agent | The MPE intake exists; `Murkin1980/Kupe-Project` is inaccessible to the configured GitHub integration (403). No target source is in this checkout. | Intake only; target architecture and production contracts unavailable | No write or integration. CP-54 remains the only authorized geometry benchmark boundary; ask the owner for a readable source only if a future task needs contract integration. |
| AI-serial-v2 | `experiments/exp-23-papermorph-interactive-artifact/evidence/cp02-ai-serial-results.md` records the prior owner-authorized, read-only fixture review; current API request is 403. | Private canonical project; no content read in this task | Use only sanitized, synthetic sample content here. Do not quote, mutate, or infer private canon. |
| Style DNA Engine / Salamat Furniture Studio | No corresponding tracked project folder. Candidate GitHub repository names checked were not found at those exact paths; absence from this checkout is not proof that no project exists elsewhere. | Not verified | No project-specific adapter implementation. Keep profiles portable and report the access limitation. |

## CP0 reconciliation addendum — MPE and AI-serial-v2

This addendum closes the repository-visible component crosswalk without overstating access to private canon.

### MPE component boundary

- **Governance and scope:** retain `AGENTS.md`, MPE scope/deep-change controls, evidence discipline, and the `REUSE_COMPONENT`/zero-budget boundary. The Blender Director remains opt-in and repository-local; no global activation or service is introduced.
- **Narrative/source lineage:** EXP-23 supplies the existing action/beat coverage and derived-artifact precedent. EXP-24 CP-13 supplies the frozen source contract, ordered storyboard marks/cues, media-manifest provenance/versioning, and a tested downstream preview path. Blender output must reference these IDs and remain a derived previs/render artifact; it does not replace canon, the storyboard, or Remotion.
- **Furniture boundary:** EXP-54 remains a planned, isolated benchmark. No geometry, BOM, contract, or private Kupe source is changed or inferred.
- **AI-serial-v2 evidence boundary:** the canonical `Murkin1980/AI-serial-v2` repository is private and this session's configured GitHub access returned 403 in prior checks. The local, owner-authorized and sanitized derivative is available at `experiments/exp-24-hyperframes-pr-video/cp13/fixtures/E01-S005_SANITIZED.md`; the frozen source/action/beat crosswalk is in `cp13/SCENE_CONTRACT.json`, with its derived timing in `EDITORIAL_STORYBOARD.json` and file/provenance mapping in `MEDIA_MANIFEST.json`. These local artifacts record the previously owner-authorized 20-action / 6-beat review and 20/20 coverage. They are not a fresh read or verification of the private canonical source.
- **Reuse decision:** preserve `scene_id`, `action_id`, `beat_id`, action coverage, source references, approvals, and media provenance. A Blender shot may reference one or more existing beats and carry a stable shot/camera/frame range, but it must not create a parallel source/storyboard contract or infer canon facts. Only synthetic, procedural placeholders are used for the CP5 handoff fixture.

### CP0 closure state

- Repository-visible reuse and deduplication are reconciled; inaccessible owner-named integrations are explicitly excluded rather than blocking independent work.
- **CP0 remains `PARTIAL`** because the private canonical AI-serial-v2 source cannot be re-read here. The local sanitized evidence is sufficient to design a source-agnostic adapter contract, not to claim a new canonical-source audit.
- No private canon text is reproduced, and no AI-serial-v2 file is changed.

## What can be used unchanged

1. MPE's scope/deep-change rules, run-state/evidence discipline, and zero-budget boundary.
2. The derived-artifact contract's stable source/scene/beat/asset identities, per-unit replaceability, provenance, and minimal-diff revision.
3. EXP-24's source contract, editorial storyboard, media manifest, preview renderer, and mobile acceptance concept.
4. EXP-23's action-to-beat coverage ledger and timing marks.
5. EXP-54's isolated furniture dimensions/fixture comparison concept, without touching its owning product.

## What needs adaptation

- Introduce Blender-specific job fields (scene, shots, camera, lighting, animation, render settings, passes, output destinations and checkpoint state) as a new schema version that references—not overwrites—the existing source/storyboard IDs.
- Keep visual style separate from scene facts/actions. The style boundary is a project-owned reference or explicit inline value only; Style DNA Engine compatibility remains unverified.
- Represent director/cinematographer/lighting/scene-design/animation/render/continuity work as logical profiles in one skill. They are not separate agents, processes, services, or required MCP servers.
- Provide a safe optional BPY path using Blender's local headless CLI. The Blender binary remains an environment prerequisite and is not bundled.
- Model furniture, product-advertising, architecture, and film as domain profiles that share the same contract and QA spine.

## Missing capabilities in this checkout

- No production-grade Blender shot/scene JSON contract or JSON Schema.
- No local Blender builder, headless runner, render manifest, pass exporter, or Blender version test suite.
- No integrated 10–15 second scene/shot fixture with camera cuts, continuity evidence, and downstream video handoff.
- No Style DNA Engine contract or accessible source to bind to.
- No verified project-level Wan/VACE/ComfyUI workflow or image/depth/pose interchange contract.

These are gaps for this bounded experiment, not authorization for a service, model download, dependency stack, project-canon edit, or production rollout.

## Duplications to eliminate by design

- No new AI-serial source, beat, or media-manifest format parallel to EXP-24.
- No separate mandatory skill per role and no persistent role agents.
- No new Blender MCP/Rust MCP/Python server, daemon, queue, database, asset library, or renderer service.
- No second media composition engine; preserve Remotion as an existing optional downstream renderer.
- No bundled third-party skill pack, incompatible license mixture, model weights, or scene assets.
- No claim that EXP-30, EXP-47, or EXP-54 has executed.

## Placement and project adapters

- **Shared contract and skill:** `skills/blender-director/` (not globally activated).
- **Experiment evidence and reports:** `experiments/blender-director/`.
- **AI-series adapter:** map owner-approved source IDs/beat IDs to Blender shot IDs and preserve the canon/source boundary; this task uses only synthetic content because the owner repository is not readable here.
- **Furniture adapter:** consume explicit dimensions/materials/output constraints for a later isolated EXP-54 fixture; no Kupe geometry/BOM write.
- **Style adapter:** optional file-based style-profile input; format remains provisional until Style DNA Engine's owner-approved contract can be read.
- **Video adapter:** stable frame/pass manifest and file handoff to an explicitly selected downstream workflow; no ComfyUI workflow execution here.

## Value and checkpoint status

- **Work atom hypothesis:** repeatedly translating an approved beat/shot brief into Blender camera/action/render fields and manually relabeling the same output files.
- **Relief atom hypothesis:** validate once, preserve stable shot IDs, and regenerate only the requested shot/pass while keeping the other approved outputs unchanged.
- **Evidence state:** no production workflow was observed; no elapsed-time baseline or user relief was measured. No Verified Relief Unit (VRU) is claimed.
- **CP0:** `PARTIAL` — repository-local discovery and local/remote access checks completed; external/private project internals remain unavailable. No deep-change was encountered or attempted.
- **Next after this addendum:** CP2 capability/deduplication matrix (`CP2_CAPABILITY_MATRIX.md`); then CP3 single-skill architecture and CP4 executable contracts. CP5 remains local-Codex-only; CP6/CP7 are static documentation work. CP1 source findings are consolidated in `CP1_SOURCE_AUDIT.md`, with unresolved canonical/license/runtime questions preserved as open.

## Evidence references

- `experiments/EXPERIMENT_REGISTRY.json`
- `experiments/exp-23-papermorph-interactive-artifact/evidence/cp02-ai-serial-results.md`
- `experiments/exp-24-hyperframes-pr-video/cp13/fixtures/E01-S005_SANITIZED.md`
- `experiments/exp-24-hyperframes-pr-video/cp13/SCENE_CONTRACT.json`
- `experiments/exp-24-hyperframes-pr-video/cp13/EDITORIAL_STORYBOARD.json`
- `experiments/exp-24-hyperframes-pr-video/cp13/MEDIA_MANIFEST.json`
- `experiments/cinematic-scene-continuity-2026-10-08/TASK.md`
- `docs/experiments/EXP-47-SKILL-MULTIK-INTAKE.md`
- `docs/experiments/INTAKE-20261208-BLENDER-FORMA.md`
