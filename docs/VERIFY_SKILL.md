# Universal Verify

Status: EXPERIMENTAL — CP-HARNESS-VERIFY-01

This is the canonical, executor-neutral verification instruction for MPE work. It is compatible with ChatGPT Work, Codex, Claude Code, OpenCode and other MPE executors. An executor may add only a thin adapter for its available launch or evidence tools; it must not replace this decision rule.

## Required behavior

1. State the expected end result in user-visible terms.
2. Build and really run the product when the task changes runnable behavior.
3. Perform the primary user scenario, not only static checks or unit tests.
4. Check the smallest set of relevant edge cases, selected from the task's actual risk.
5. If an error appears, fix it only within the approved scope and repeat the failed verification.
6. Preserve factual evidence: commands, exit codes, timings, outputs, hashes or screenshots where relevant, and the produced artifact.
7. Report exactly one factual terminal status: `PASS`, `PARTIAL`, `FAIL`, or `BLOCKED`.

## Boundaries

- Never claim successful verification when the required runtime, product, input, or evidence is unavailable.
- A successful build, typecheck, lint run or unit-test run is supporting evidence, not proof of the end-user result by itself.
- For documentation-only changes, verify rendered/readable content and links as applicable; do not require an application launch.
- `PARTIAL` means some acceptance criteria were verified and others were not. `FAIL` means the requested result was exercised and did not work. `BLOCKED` means the required exercise could not be performed.
- Reuse the project's existing build, acceptance, artifact, checkpoint and experiment-registration mechanisms. Do not add a parallel test framework or make Graphify/Ponytail a dependency.

## Executor adapter contract

An adapter, if needed, supplies only:

- how to launch the project in the current executor;
- how to perform the primary user action (browser, CLI, simulator or file operation);
- where the executor stores captured evidence.

The canonical instruction, acceptance decision and status vocabulary remain this file. Harness² remains responsible for context, scope, checkpoints and recovery; Graphify remains responsible for structural understanding; Ponytail remains responsible for complexity reduction.
