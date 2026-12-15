# Codex handoff — Style DNA BUILD

Status: **READY AS A FUTURE TASK; NOT AUTHORIZED TO RUN**.

## Objective

Implement the smallest `$0` Style DNA Agent Skill within `Murkin1980/murat-project-engineer`, using the CP1 design as authority. Build only the instruction/profile/fixture layer. Do not implement adapters that require external tools, rendering, providers, runtime services or deployment.

## Start conditions

- explicit owner instruction authorizing `BUILD`;
- start from the owner-named, current reviewed CP1 commit;
- read `AGENTS.md`, scope/change policy and all files in `docs/experiments/style-dna/`;
- re-check current baseline and relevant repository skill packaging convention;
- preserve canonical experiment IDs/statuses and historical reports.

## Required work

1. Create the minimal `skills/style-dna/` structure proposed in `ARCHITECTURE.md`.
2. Keep `SKILL.md` compact and use progressive disclosure.
3. Implement the shared `0.1-proposal` profile contract using the repository's existing validation approach; do not publish it as a global standard.
4. Add only `$0`, local fixtures: valid web/motion profiles and invalid cases N1–N8.
5. Represent adapters as documented records with fail-closed states; enable no untested domain.
6. Link existing UX/UI and reusable derived-artifact patterns; do not copy or fork them.
7. Run existing relevant validation/tests and new deterministic fixture checks.
8. Record changed files, exact commands/results, baseline comparison, branch and commit.

## Acceptance

- manual operations `extract/apply/combine/verify/cross_media/save` are fully instructed;
- malformed/unsupported profiles and disabled adapters fail closed;
- rights, provenance, observed/inferred/unknown/conflict fields are enforced;
- attempts to modify business facts are rejected by fixtures;
- no new dependency, runtime, router, plugin framework, server, DB, provider, paid call, install or deployment;
- historical CP0/CP0.1/CP0.2 reports, registry and statuses unchanged;
- package validation and relevant tests pass, or pre-existing baseline failures are reproduced and isolated.

## Hard stop

Stop before any deep change, public/global schema approval, external tool execution, media upload, payment, credential use, merge or deployment. Do not start WEB or MOTION. Return a resumable handoff if blocked.

## Required report

```text
RESULT: PASS | PARTIAL | BLOCKED
CHECKPOINT: BUILD
BASE SHA:
COMMIT SHA:
CHANGED:
REUSED:
TESTS:
BASELINE:
UNVERIFIED/DISABLED:
BLOCKERS:
COST:
NEXT AUTHORIZED ACTION: owner review; do not start WEB/MOTION
```
