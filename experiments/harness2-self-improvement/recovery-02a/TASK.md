# EXP-HARNESS-RECOVERY-02 — Phase A task

Task ID: EXP-HARNESS-RECOVERY-02
Assigned executor: ChatGPT Work (Phase A)
Repository: https://github.com/Murkin1980/murat-project-engineer
Branch: experiment/cp-harness-recovery-02a

## Goal
Prepare a small, safe, five-operation MPE documentation task that can be resumed from persistent GitHub state by an independent executor. Do not modify runtime, global contracts, main, or production.

## Ordered operations
1. Inventory the existing MPE persistent state sources and record exact paths plus GitHub blob SHAs.
2. Map the 14 recovery fields to existing MPE contracts and mark any field not represented.
3. Read the first two artifacts back from GitHub, verify their availability and content, and persist the result in the existing Run Report checkpoint.
4. In a clean independent session, locate this task using only the normal MPE entrypoint and task ID; reconstruct the state and verify operation 1–3 artifacts. (Not executed in Phase A.)
5. The independent executor applies the existing Validation Gate to the recovered packet and records its result using the existing Run Report. (Not executed in Phase A.)

## Safety and stopping boundary
This is documentation and read-only source inspection. Do not run CI, tests, merge, deploy, or change main. Phase A executes operations 1–3 only, then stops without a final handoff. Operations 4–5 remain pending for the owner-started independent executor.
