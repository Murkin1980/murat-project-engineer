# Style DNA release plan

Status: **future checkpoints; only CP1-DESIGN is authorized now**. No new experiment ID.

| Checkpoint | Executor | Dependencies | PASS criteria | Blockers / stop conditions | Budget |
|---|---|---|---|---|---|
| BUILD | Codex | owner BUILD approval; CP1 docs; clean branch; baseline recorded | minimal inactive-to-active skill package, shared profile validation/fixtures, manual router, negatives N1–N8; no runtime/deps | contract/deep change, new infra/store/router, baseline regression | $0 |
| WEB | ChatGPT Work + Codex; owner review | BUILD PASS; cleared synthetic Kupe/BD fixture; target design rules | scenario A PASS; desktop/mobile/a11y evidence; existing tokens/components | overlaps EXP-32/55, unclear rights, production data, new framework | $0 |
| MOTION | Work + domain executor; owner review | BUILD PASS; anonymized EXP-24 fixture | scenario B PASS; 100% source coverage; timing/cue ledger | renderer/provider/payment/upload required; canon ambiguity | $0 design/manual test |
| IMAGE | Work + image-capable executor | BUILD; cleared synthetic/owner images; explicit tool authority | extraction/application on original target; no copied content; rights and evidence complete | identity/style-rights concern, paid call, unclear asset license | $0 unless separately approved |
| WRITING | Work + owner reviewer | BUILD; owner-authored/cleared corpus; rights resolved | factual equivalence, declared tone match, no phrase copying/impersonation | upstream license/non-commercial issue; author imitation request | $0 |
| PRESENTATION | Work + presentation executor | BUILD; owning template; cleared assets | 5-slide fixture, content coverage, template authority, editability only if verified | paid image API, unclear gallery rights, template conflict | $0 |
| DIAGRAM/SPATIAL | Codex + domain reviewer | proven consumer need; BUILD; canonical diagram/scene source | topology/canon preserved; readability/spatial criteria pass | no concrete consumer; CAD/engineering confusion; renderer dependency | $0; otherwise HOLD |
| CROSS-MEDIA | Work + independent reviewer | at least two relevant domain PASS results | named mapping passes on fixtures; loss/assumptions explicit; no unsupported equivalence | fewer than two proven adapters; semantics ambiguous | $0 |
| REVIEW | independent coding/review agent | all intended release checkpoints complete; frozen commit | requirements-to-evidence audit; rights/security/cost/schema review; no overclaims | author self-certification only; missing evidence; stale adapter | $0 |
| RELEASE | Codex + owner acceptance | REVIEW PASS; owner authorization | package/version/docs consistent; rollback; links/readback; owner acceptance | deployment/public-contract change not approved; regression | $0 |

## Execution sequence

1. BUILD only after explicit owner authorization.
2. WEB and MOTION may proceed independently after BUILD, but must not share mutable fixtures.
3. Other domain checkpoints are demand-driven; no need to complete every domain before a limited release.
4. CROSS-MEDIA requires the relevant domain evidence; REVIEW uses a frozen candidate.
5. RELEASE packages only capabilities whose adapters are `available`; others stay disabled/proposal.

## Stop rules

Stop the affected checkpoint on unapproved spend, credentials, external installation, private-data egress, rights ambiguity that affects use, new runtime/store/router/framework, public-contract change, source-of-truth change, or need to alter canonical experiment identity/status. Preserve handoff evidence and continue only safe in-scope documentation.

## BUILD change boundary

Expected BUILD files are the proposed `skills/style-dna/` tree plus existing repository registration/index changes only if the repository requires them. No production deployment, provider integration, background service, database or global experiment registry mutation.
