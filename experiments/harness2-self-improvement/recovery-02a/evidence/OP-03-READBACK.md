# Operation 3 — GitHub readback verification

Read both artifacts from branch `experiment/cp-harness-recovery-02a` using GitHub after their commits.

| Artifact | Readback | Blob SHA | Check |
|---|---|---|---|
| [Operation 1 source inventory](https://github.com/Murkin1980/murat-project-engineer/blob/experiment/cp-harness-recovery-02a/experiments/harness2-self-improvement/recovery-02a/evidence/OP-01-SOURCE-INVENTORY.md) | Success | 1f95e054924fd0e6d44cf46440b1cc73450f65f3 | Expected title/content present |
| [Operation 2 field map](https://github.com/Murkin1980/murat-project-engineer/blob/experiment/cp-harness-recovery-02a/experiments/harness2-self-improvement/recovery-02a/evidence/OP-02-STATE-FIELD-MAP.md) | Success | bdf527999075a36d74b667bbf902d8a43d41613f | Expected title/content present |

Result: PASS for GitHub availability and content identity against the earlier fetched blob IDs. This confirms persistence/readback only; independent recovery and semantic validation are still pending.
