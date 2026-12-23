# Operation 2 — map the 14 recovery fields to existing MPE contracts

Sources were fetched from the same branch. This mapping describes what the existing formats can carry; it does not add schema fields.

| # | Recovery field | Existing location | Coverage |
|---|---|---|---|
| 1 | Task ID | Registry `experiment_id`; Run Report `run_id` and `task` | PARTIAL — experiment ID can serve this experiment, but registry has no general task ID |
| 2 | Original goal | Registry `why`; Run Report `task` | IMPLEMENTED |
| 3 | Assigned executor | No assignment property; Run Report `experts_invoked` means invoked parties | MISSING as an assignment field |
| 4 | Repository | Registry `repo`; Run Report `project` | IMPLEMENTED |
| 5 | Branch | No dedicated property; can be recorded in task text / artifact refs | PARTIAL |
| 6 | Last confirmed commit SHA | GitHub commit history; can be linked in Run Report `artifact_refs` or `source_refs` | PARTIAL; not a typed field |
| 7 | Checkpoint | Committed Run Report instance and Git commit | IMPLEMENTED by existing record + Git persistence |
| 8 | Completed operations | Run Report `task`, `files_changed`, gate evidence | PARTIAL; free-text/derived from evidence |
| 9 | Incomplete operations | Registry `next_action`; Run Report `task` / `unresolved_risks` | PARTIAL |
| 10 | Artifacts and links | Run Report `artifact_refs`; registry `evidence_links` | IMPLEMENTED |
| 11 | Owner decisions | Run Report `approvals` | PARTIAL — text only |
| 12 | Blockers | Run Report `unresolved_risks`; registry `result_summary` | IMPLEMENTED |
| 13 | Next concrete step | Registry `next_action` | IMPLEMENTED |
| 14 | Current status | Registry `status`; Run Report `outcome` | IMPLEMENTED, with distinct meanings |

Two important limits are confirmed: exact assigned executor and a typed last-confirmed commit field are absent. This task records executor/commit in the Run Report prose/evidence links without changing the contract.
