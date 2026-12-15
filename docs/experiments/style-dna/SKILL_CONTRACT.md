# Style DNA — future SKILL.md contract

Status: **DRAFT FOR BUILD; INACTIVE**. This is the complete behavioral contract for a future skill, not an installed skill.

## Trigger

Use when the owner asks to extract, describe, save, combine, apply or review the style of supplied references across supported media. Do not trigger for ordinary factual extraction, product specification, pricing, engineering, or simple format conversion.

## Required behavior

1. Read MPE and target-project instructions.
2. Identify target project and requested operation: `extract`, `apply`, `combine`, `verify`, `cross_media`, or `save`.
3. Record source provenance, rights state (`cleared`, `restricted`, `unknown`), intended use and sensitive-data constraints.
4. Select domain references manually and state unavailable routes.
5. Separate `content` and protected identity from transferable style. Do not put content in the profile.
6. Record each material trait as observed, inferred, conflicting or unknown with source references and confidence.
7. Apply authority order and preserve unresolved conflicts.
8. Map approved traits to existing target tokens/components/contracts; never create a parallel design system by default.
9. Validate integrity, rights/safety, target fit and fidelity.
10. Report tool-dependent work as `NOT_RUN`, `UNAVAILABLE`, or `REQUIRES_CHECKPOINT`; never imply execution.

## Intake output

```yaml
operation: extract
target_project: kupe-project
references:
  - id: ref-1
    media_type: web
    locator: owner-supplied
    rights: unknown
requested_routes: [web]
constraints:
  paid_tools: forbidden
  preserve_business_facts: true
```

## Operation contracts

### Extract

Return a draft STYLE-DNA Profile, an exclusions list, unknowns, conflicts, route availability and recommended target mapping. Unknown rights block reusable application, not read-only analysis.

### Apply

Require a valid profile and target source of truth. Produce a change brief or artifact only through already-authorized tools. Preserve facts and behavior. No profile value has permission to mutate source data.

### Combine

Require named profile order or field-level owner precedence. Merge only compatible traits. Keep conflicts explicit; do not average colors, timing or tone merely to eliminate conflict.

### Verify

Return an evidence ledger: profile field, target evidence, verdict (`match`, `partial`, `mismatch`, `not_observable`), severity and correction. Do not fabricate numeric precision.

### Cross-media

Transfer abstractions only when the relevant adapter declares a mapping. Examples: editorial rhythm → slide pacing may be a hypothesis; typography → audio is unsupported. Preserve source and target domain semantics.

### Save

Save a versioned, project-local profile with provenance and rights. Do not create a shared service/database. If rights are `unknown`, save only as restricted analysis with application blocked.

## Fail-closed rules

Stop or restrict application when:

- profile/schema is damaged or version unsupported;
- rights are unknown for reuse/publication;
- instructions conflict with owner/project authority;
- requested format has no available adapter;
- a paid/external tool is required but unauthorized;
- the request would alter business facts, dimensions, prices, canon, behavior or protected content;
- the only route depends on a disabled/unverified component.

## Required output

```text
OPERATION:
TARGET:
ROUTES USED:
PROFILE STATUS:
RIGHTS STATUS:
OBSERVED:
INFERRED:
UNKNOWNS:
CONFLICTS:
EXCLUSIONS:
TARGET MAPPING:
QUALITY EVIDENCE:
TOOLS/TESTS ACTUALLY USED:
RESULT: PASS | PARTIAL | BLOCKED
NEXT AUTHORIZED ACTION:
```

## Existing MPE links

- `skills/ux-ui/UX_UI_AGENT_SKILL.md` for web/UI authority, accessibility and reconstruction.
- `docs/REUSABLE_UI_RECONSTRUCTION_PATTERN.md` for bounded visual corrections.
- `docs/REUSABLE_DERIVED_ARTIFACT_PATTERN.md` for source→units→cues→assets→QA.
- `skills/furniture-commercial-proposal/SKILL.md` and its `DESIGN_LOCK.md` as an explicit no-restyle boundary.

## Forbidden claims

Do not say a domain, adapter, upstream candidate, provider, paid tool, rendering path or cross-media mapping is ready unless the matching checkpoint passed with evidence. Do not call a proposed schema an approved global standard.
