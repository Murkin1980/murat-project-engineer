# Results

## Outcome

`PASS`

The existing isolated EXP-29 A/B proof was reused as the practical experiment. It
compared normal canonical-file rediscovery with a repository-native derived packet
and produced identical answers for the fixed question set.

## Measured result

See `evidence/cp03.json` and `evidence/proof_run.log` for the raw run output. The
experiment records the exact file/tool counts and byte reduction produced by the
existing harness; no metrics are estimated or invented here.

| Measure | Arm A: rediscovery | Arm B: packet | Result |
|---|---:|---:|---|
| Files read | 5 | 1 | 80% fewer |
| Tool operations | 7 | 1 | 85.71% fewer |
| Context bytes | 93,730 | 13,631 | 85.46% fewer |
| Answers | — | — | identical on every fixed question |
| Failed reads | 0 | 0 | PASS |

The packet was independently checked as `FRESH` before both arms ran, and both arms
reproduced the stop conditions and task facts.

## Architecture review

- Goal-oriented prompting: already present in task/architect/handoff contracts; the
  new operating-model paragraph makes the owner-goal/executor-method boundary
  explicit in one canonical place.
- Repository-native principles: already present through `AGENTS.md`, context maps,
  governance, skills, playbooks and contracts; the context-map addition makes the
  resolution order and non-authoritative status of derived packets explicit.
- Verify: reused from `docs/VERIFY_SKILL.md` and the existing acceptance evidence.
- Harness²: remains responsible for context, checkpoints, recovery and evidence.

## Conclusion

The principles are suitable for broader MPE use as documentation and execution
defaults. No runtime integration is justified. The existing EXP-29 result is the
stronger implementation proof; this checkpoint adds only the missing explicit
principle linkage and records its reuse on the current branch.
