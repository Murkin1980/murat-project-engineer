# Style DNA domain map

Status labels: `AVAILABLE_PATTERN` means an MPE pattern can be reused; it does not mean the domain adapter is ready. All domain adapters are `PROPOSAL/UNVERIFIED` at CP1.

| Domain | Inputs | Extracted style traits | Result | Existing MPE components | Candidates / experiments | Constraints | Minimum future test | Quality criteria | CP1 availability |
|---|---|---|---|---|---|---|---|---|---|
| Web DNA | URL, screenshot, UI capture, tokens | palette, type, hierarchy, composition, density, spacing, states, responsive cues | shared profile + `domains.web` + token/component mapping | UX/UI Skill; project `DESIGN.md`; S2C bounded QA | awesome-design-md, dembrandt, design.md; EXP-32, EXP-55 | rights/terms; a11y; no new design-system authority | synthetic Kupe or Business Discovery screen; baseline vs profile mapping; desktop/mobile/keyboard | facts/behavior unchanged; a11y; existing tokens/components; evidence ledger | `PROPOSAL`; existing UI patterns available |
| Image DNA | owner/cleared image(s) | palette, contrast, composition, shapes, texture, lighting, mark-making abstraction | shared profile + `domains.image` | provenance/rights and minimal-diff governance only | claude-copy-style/other CP0 candidates, unadopted | asset and style rights; no identity/asset copying; tool precision unknown | cleared synthetic image → original owner image brief | recognizable abstractions without copied content; source/evidence coverage | `UNVERIFIED` |
| Cinema DNA | video, frames, storyboard, script/beat ledger | framing, camera behavior, lighting, palette, rhythm, transitions, continuity | profile + cue/shot ledger | EXP-24 derived-artifact; EXP-23 mark sync | claude-copy-style, MotionClone; EXP-30, 36, 40, 52 | uploads, model costs, canon, private frames, provider rights | rights-cleared 20–30 s synthetic beat ledger, no generation in design | source action coverage; continuity; timing evidence; no invented canon | `PROPOSAL`; derived-artifact pattern available |
| Animation DNA | animation/video, timing/cue data | tempo, easing, transition grammar, staging, cue alignment | profile + `domains.animation` + timing ledger | EXP-23/24 patterns | skill-multik; EXP-47 | dependency/security/license/credits unverified | anonymized EXP-24 fixture, manual cue alignment, one minimal diff | cue coverage, timing consistency, reduced-motion note | `PROPOSAL`; timing patterns available |
| Spatial DNA | scene captures/map, interactive scene | spatial composition, perspective, camera distance/angle, depth, screen placement | profile + scene map | stable scene/asset slots; mobile readability | HtmlVR; EXP-37 | not CAD/engineering geometry; browser/render and rights unverified | one approved three-scene map before any render | stable IDs; no canon invention; spatial readability | `UNVERIFIED` |
| Diagram DNA | diagram, architecture source, Mermaid/SVG | topology emphasis, grouping, line/label grammar, density, hierarchy | profile + diagram rules + source mapping | Mermaid path; UX/UI legibility | sandrinodm/skills; EXP-35 | semantic truth outranks style; accessibility and text accuracy | one small canonical diagram, style-only transform | topology/text 100% preserved; readable; contrast | `UNVERIFIED` |
| Writing DNA | owner-cleared text corpus/brief | voice dimensions, cadence, sentence/paragraph shape, formality, rhetorical pattern | profile + `domains.writing` + style brief | project-local briefs; provenance/rights governance | Writing DNA upstream from CP0 | upstream non-commercial concern; no author impersonation; facts/quotes unchanged | owner-authored samples → original new passage, human review | factual equivalence; tone traits; no copied phrases; rights clear | `HOLD` pending rights and explicit fixture |
| Presentation DNA | PPT/PDF/images/template | hierarchy, grid, typography, pacing, visual rhythm, chart/diagram treatment | profile + slide mapping | owning template; derived-artifact pattern | Presenton/Handraw candidates from CP0 | template/gallery/image rights; paid APIs; editable output unproven | synthetic 5-slide deck using existing template only | content coverage; editability when claimed; visual/a11y review | `UNVERIFIED` |

## Cross-media compatibility hypotheses

| Source → target | Candidate transferable traits | Explicit loss / boundary | State |
|---|---|---|---|
| Web → presentation | palette roles, typography hierarchy, spacing rhythm | interaction/state behavior does not transfer directly | hypothesis |
| Cinema → animation | beat tempo, transition intent, lighting/palette | camera realism/easing need target interpretation | hypothesis |
| Image → web | palette, contrast, shape language, texture restraint | image composition cannot dictate UI layout or accessibility | hypothesis |
| Writing → presentation | tone, information hierarchy, cadence | prose cannot set visual structure without content design | hypothesis |
| Spatial → cinema | camera positions, depth relationships, scene bounds | engineering geometry/canon remain separate | hypothesis |

No hypothesis is available for production use until CROSS-MEDIA passes on named fixtures.

## Governance-only patterns

Creative Tools and EXP-38 may inform provenance, fenced execution, uncertain outcomes and approval discipline. They do not supply a Style DNA executor, store, runtime or UI module.
