# Claude Code · independent BUILD review

Repository Murkin1980/murat-project-engineer, branch codex/style-dna-build-v0.1.
Read-only. Record remote HEAD and local SHA before review. Compare against
fe41d19ec670d946dddada6e6f247981f3dc238b. Expect implementation
9e6f1fd1a6410f68cebbd69c0914313948ef7b93 followed by two documentation files.

1. Read AGENTS.md, scope policy, CP1 design and BUILD_REPORT.md. Owner authorized BUILD only.
2. Inspect git diff --name-status from base. Expect 15 skill files, one test module
   and two reports. Flag any registry, private graph, historical or unrelated edits.
3. From a clean checkout named murat-project-engineer run all three report commands
   with PYTHONUTF8=1. Compare failures and skips by name against the same-path base.
4. Check CP1 schema parity, unique provenance, null semantics, unsupported versions,
   opaque data retention, restrictions and unresolved conflicts. Probe free-text and
   nested mutation risks. Distinguish test oracles from actual enforcement.
5. Trace six workflows, manual route links, target locks, disabled states, host
   documentation and N1–N8. Identify any unsupported readiness or safety claim.
6. Return PASS/PARTIAL/BLOCKED, severity, file and line, reproduction, evidence,
   smallest correction and residual limitations. Report differences without editing.

Stop after review. No installs, credentials, external tools for media, payments,
generation, WEB/MOTION, activation, commits, merge, deployment or deep change.
