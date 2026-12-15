# Style DNA — architecture proposal

Status: **CP1-DESIGN / PROPOSAL / NOT A GLOBAL STANDARD**

MPE decision: `EXTEND_EXISTING`

Runtime status: none; BUILD is not authorized.

## Purpose and boundary

Style DNA is one optional Agent Skill for separating transferable style characteristics from source content, recording them with provenance and rights, and mapping compatible characteristics onto owner-authored work. It is not a renderer, model, service, router, plugin framework, database, registry, provider gateway, or new design system.

Authority, highest first:

1. owner instruction and approved checkpoint;
2. MPE governance and target-project rules;
3. target-project facts, `DESIGN.md`, tokens, components, accessibility and design locks;
4. approved Style DNA profile;
5. external references and inferred traits.

Style must never overwrite business facts, prices, dimensions, materials, product behavior, technical constraints, canon, source order, or original content.

## User journey

1. **Intake** — receive one or more websites, interfaces, images, video/animation, presentations, text, diagrams, or interactive scenes.
2. **Clearance** — record provenance, rights state, intended use, target project, tool/cost constraints and sensitive-data exclusions.
3. **Route** — manually select only applicable domain guidance; unsupported media remains `unknown` or `unavailable`.
4. **Extract** — separate observations from inferences and content; produce a draft profile.
5. **Resolve** — expose conflicts and precedence; never average incompatible rules silently.
6. **Map** — translate approved traits to the target project's existing tokens, components, content plan or derived-artifact contract.
7. **Apply** — produce instructions or a bounded artifact through already-authorized tools.
8. **Verify** — compare the result with the profile and the target project's non-style constraints.
9. **Save** — persist the profile in the owning project only when requested and rights permit reuse.

Supported operations at the instruction layer:

| Operation | Instruction-only capability | Tool/test boundary |
|---|---|---|
| Extract style | Describe observable traits; mark inference/unknown | Pixel, font, audio, video, timing or 3D measurement needs a suitable reader and validation |
| Apply saved style | Produce a target mapping and implementation brief | Editing/rendering requires an existing authorized project tool |
| Combine profiles | Compose compatible traits with explicit precedence | Automated optimization is not included |
| Check conformity | Checklist/ledger and evidence-based review | Objective visual/motion measurements require approved fixtures/tools |
| Cross-media transfer | Transfer only declared compatible abstractions | Each mapping needs a domain test; no universal equivalence is assumed |
| Save/reuse | Write a versioned project-local profile | No shared DB or global registry; persistence follows repository rules |

## Skill layout and progressive disclosure

The future `SKILL.md` remains short: trigger, authority, intake, clearance, route table, shared workflow, output and stop rules. It links domain references only when the media requires them. The proposed minimum BUILD tree is:

```text
skills/style-dna/
  SKILL.md
  references/
    PROFILE_SPEC.md
    ADAPTER_CONTRACT.md
    domains/
      web.md
      image.md
      cinema.md
      animation.md
      spatial.md
      diagram.md
      writing.md
      presentation.md
  examples/
    web-profile.json
    motion-profile.json
    invalid/
```

CP1 creates design documents only under `docs/experiments/style-dna/`; it does not create this active tree.

## Manual router

The agent chooses routes from the actual inputs and requested output. Multi-format work may load multiple references, but one route owns each field. Shared fields are palette, typography, composition, hierarchy, geometry, spacing, light/texture, tempo/dynamics, transitions and writing tone. Domain fields live under `domains.<name>`.

Route selection is explicit in the result:

```yaml
routes_requested: [web, animation]
routes_used: [web]
routes_unavailable:
  animation: "no time-based evidence supplied"
```

Creative Tools and EXP-38 contribute governance ideas only. They are not executable adapters.

## Component lifecycle

An adapter is a documentation component, not executable plugin code. It is `disabled` by default until its source, license, security, cost, compatibility, fixture and quality result are recorded. Allowed states:

- `proposal` — documented, not usable for claims;
- `trial` — usable only with named fixtures and checkpoint;
- `available` — passed the declared bounded test;
- `disabled` — excluded because evidence is stale, rights/cost/security changed, or a regression occurred;
- `rejected` — duplicates or conflicts with MPE.

Unknown adapter state fails closed. Disabled/unverified components cannot be selected as a fallback.

## Conflicts and unknowns

Conflict resolution order is authority order, then explicit owner precedence, then narrower target context, then higher-confidence observation. If still unresolved, preserve both candidates in `conflicts[]`, set the affected value to `null`, and request a bounded decision. Missing evidence is `unknown`, never a guessed default. Rights `unknown` permits analysis but blocks reusable application or publication.

## Quality model

Quality has four independent gates:

1. **Integrity** — schema-valid, provenance present, observed/inferred separated, unknowns retained.
2. **Safety** — rights, privacy, cost and tool boundaries satisfied; facts unchanged.
3. **Fit** — mapping respects target authority, accessibility, existing components and content.
4. **Fidelity** — declared traits are present without copying protected identity/content.

A result cannot PASS on an average score if any mandatory gate fails. Review evidence must name what was actually inspected. EXP-S2C-01 provides the bounded correction-loop pattern only; EXP-23/24 provide derived-artifact coverage and minimal-diff patterns.

## Explicit non-goals

- cloning a brand, logo, proprietary layout, copyrighted asset or living person's distinctive voice;
- inferring commercial or engineering truth from appearance;
- installing candidates, invoking paid APIs, uploading private media or deploying;
- changing canonical experiment IDs/statuses or applying the CP0.2 registry diff;
- declaring cross-media transfer universally solved.
