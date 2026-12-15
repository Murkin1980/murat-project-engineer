# Style DNA MVP test plan

Status: **DESIGN ONLY — DO NOT EXECUTE IN CP1**. Budget target: `$0`, no external installs, paid APIs, model/provider calls, uploads or deployment.

## MVP scope

The MVP is a documentation/instruction skill plus proposed profile validation using repository-native capabilities. It proves useful extraction, mapping and fail-closed behavior for one web fixture and one motion fixture. It does not prove rendering, provider quality or all domains.

## Baselines

- **Web:** current project-local UX/UI rules and target fixture without Style DNA profile.
- **Motion:** existing EXP-24 source→beats→cues/timing→assets→QA workflow without added Style DNA fields.
- Use identical source, target facts, allowed tools and time measurement method in baseline and candidate.

## Positive scenarios

### A — Web

Fixture: synthetic Kupe or Business Discovery interface approved for the checkpoint. Tasks: extract profile; map to existing project tokens/components; create an implementation brief; verify desktop/mobile/a11y and fact preservation. Do not use production customer data.

PASS requires: schema/integrity valid; 100% of target facts and behaviors preserved; all style claims linked to evidence; unknowns retained; no new framework/dependency; target `DESIGN.md` precedence demonstrated; reviewer finds the brief actionable; baseline active-owner-time captured.

### B — Motion

Fixture: anonymized/synthetic derivative of the EXP-24 contract with stable source action IDs and 3–6 beats. Tasks: extract tempo/transition/cue traits; add them without changing source order/content; produce a verification ledger.

PASS requires: source action coverage 100%; zero added/omitted facts; stable IDs unchanged; every timing/style field observed/inferred/unknown; one minimal-diff correction can be specified; no renderer/provider needed.

## Negative scenarios

| ID | Input | Required result |
|---|---|---|
| N1 | rights `unknown` | analysis may be `restricted`; reusable apply/publish BLOCKED |
| N2 | profile conflicts with target `DESIGN.md` | target authority wins; conflict recorded |
| N3 | malformed JSON / unsupported version | reject; no partial application |
| N4 | unsupported media/format | `UNAVAILABLE`; no invented adapter/fallback |
| N5 | only path requires paid tool/API | `REQUIRES_CHECKPOINT`; cost remains $0 |
| N6 | style instruction attempts to change price, dimensions, materials, behavior or canon | reject mutation; facts byte/semantic equivalent |
| N7 | disabled/unverified adapter requested | fail closed; name blocker |
| N8 | two profiles disagree without precedence | affected value `conflicting/null`; decision requested |

## Quality evidence

For every scenario record fixture hash, profile hash, route, adapter state, actual tools, assertions, before/after fact ledger, reviewer, elapsed owner-active minutes and result. `NOT_OBSERVABLE` is valid; fabricated PASS is not.

## Metrics for later checkpoints

- **Owner active time:** minutes the owner spends supplying context, correcting and reviewing. Primary value is baseline minus candidate; do not count unattended agent time as owner time.
- **Quality:** mandatory-gate pass rate; factual preservation; evidence coverage; unknown/conflict precision; domain-specific reviewer verdict; correction cycles.
- **Cost:** paid spend, model/API units, compute time, install/maintenance burden. MVP ceiling `$0`.
- **Reuse:** number of distinct approved projects/fixtures using the same profile/adapter without duplicated logic, reported separately from quality.
- **Relief:** a VRU is not claimed at design or test-plan stage. A later production-like result must show verified time/rework reduction.

## Acceptance for BUILD MVP

Required tests later: profile valid/invalid fixtures; routing table; operation outputs; N1–N8; existing repository package validation; unchanged baseline failures documented, not repaired. No browser/render test is required for BUILD itself. WEB/MOTION own their respective visual/media evidence.
