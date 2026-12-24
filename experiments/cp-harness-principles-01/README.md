# CP-HARNESS-PRINCIPLES-01

## Decision and scope

- MPE decision: `EXTEND_EXISTING`
- Priority: `P1`
- Budget: `$0`
- Mode: Harness² B2 — result first
- Branch: `experiment/cp-harness-principles-01`
- Deep Change: `NOT_DETECTED`

This checkpoint reuses the existing MPE operating model, context map, EXP-29 bootstrap
harness and Verify instruction. It adds no runtime, contract, infrastructure layer or
second source of truth.

## Hypothesis

An executor-neutral goal contract plus a repository-native derived context packet can
reduce prompt/context retrieval work without changing the answers to the task's
genealogy, constraints, disposition and next-action questions.

## Practical experiment

Reuse the existing EXP-29 isolated A/B proof on the MPE repository itself:

- Arm A receives a task pointer and rediscovers canonical repository files.
- Arm B receives the derived repository-native context packet and reads one file.
- Both arms answer the same fixed question set.
- Existing Verify evidence is used; no new test framework is introduced.

## Stop boundary

No `main` changes, merge, deploy, central-runtime changes, contract changes, new
repository, new infrastructure or modifications to Recovery experiments.
