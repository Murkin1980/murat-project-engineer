# Style DNA v0.1 · BUILD PASS within checkpoint

Owner-approved EXTEND_EXISTING on codex/style-dna-build-v0.1 from
work/style-dna-cp1-design at fe41d19ec670d946dddada6e6f247981f3dc238b.
Implementation commit 9e6f1fd1a6410f68cebbd69c0914313948ef7b93.
The follow-up documentation commit contains this report and REVIEW_HANDOFF.md.
Resolve the complete snapshot with git rev-parse HEAD on the reviewed branch.

## Delivered

- skills/style-dna/SKILL.md provides experimental manual EXTRACT, APPLY (brief only),
  COMBINE, VERIFY, CROSS_MEDIA (feasibility only) and SAVE (authorized local only).
- references/PROFILE_SPEC.md retains the CP1 JSON schema and adds manual gates.
  references/ADAPTER_CONTRACT.md defines inherited records for references/domains/
  web, image, cinema, animation, spatial, diagram, writing and presentation Markdown files.
- examples/web-profile.json, motion-profile.json and invalid/N1-N8.json cover synthetic
  metadata and negative scenario inputs. tests/test_style_dna.py uses Python stdlib
  unittest and the embedded CP1 schema subset. No runtime or added dependency.
- [Connection and examples](../../../skills/style-dna/references/USAGE.md) cover explicit
  reading and optional project discovery in Codex, Claude Code, OpenCode and other clients.
  Example from repository root — read skills/style-dna/SKILL.md and VERIFY
  skills/style-dna/examples/web-profile.json for unknowns without editing.
  Static metadata, links and documented paths checked. No installation or host trial.

MPE UX/UI, bounded correction, EXP-23/24 cue and derived-artifact patterns and the
furniture proposal lock remain authoritative. This adds a reusable brief without a
second design system. No competing infrastructure, registry edits or deep change.
Keep effort bounded to two profile examples. Later compare owner minutes and fact
coverage against existing workflows before prioritizing expansion. No relief claimed.

## Evidence

Windows, Python UTF-8 mode, separate worktree with required basename murat-project-engineer.
First diagnostic under mpe-style-dna failed the package folder-name gate and yielded
458 tests, 50 failures, 2 skips. Moved worktree before edits and repeated both checks.
Historical CP1 reported 458/35/1. Use the same-path fresh comparison below.

| Command | Before | After |
|---|---|---|
| python scripts/validate_package.py . | PASS | PASS |
| python -m unittest discover -s tests -v | 458, 43 failures, 2 skipped | 468, 43 failures, 2 skipped |
| python -m unittest discover -s tests -p test_style_dna.py -v | absent | 10 passed |

Both full runs exited 1. Compared all 45 failure/skip identities ignoring temporary
paths in skip messages. Zero differences. Failures by module — dashboard_registry_views
30, exp29_bootstrap 11, registry_to_reladraw 2. Both runtime coordination symlink
tests skipped. No unrelated fixes. Checks cover the implementation commit's contents.

| Git blob | Fixture and local evidence |
|---|---|
| a52454a76b7018cdcf844a7614cb2cf9bf8e8876 | Web draft, provenance, observed and null unknown |
| 57d2d0c7d20c8e758b77225338899bab2eca37b9 | Motion draft, three IDs, inferred transition, round trip |
| 051e71a8616c23a81bffa0f3574b1e5e32bc450f | N1–N8 inputs, Web base where applicable |

N1 denies reuse/publication. N2 models a recorded DESIGN.md override. N3 rejects
malformed/versioned input. N4 checks unavailable media. N5 checks spending instructions
and static package contents. N6 rejects five structured mutations including nested
fields with unchanged fixture facts. N7 checks disabled records despite availability
claims. N8 requires a conflict ledger and blocks unresolved reuse. All use local
Python checks and no adapter. No actual target ledger outside synthetic N6.
Scenario models and static checks cannot establish agent behavior, prose safety,
absence of host egress or visual fidelity. Date-time format is annotation only.
Reviewer Codex (author). Independent review and owner minutes NOT_OBSERVABLE.

All adapters disabled, writing on hold, transfers blocked. No rendering, provider,
deployment, merge, settings change or WEB/MOTION trial. Paid spend $0.
Local post-commit graph refresh recursed in the linked worktree. Stopped before push,
excluded generated commits and left separate private-context graph changes untouched.
No graph files belong to BUILD. Review that hook before further linked-worktree commits.

## Stop and rollback

Owner review only. Future separately approved WEB should compare desktop/mobile,
keyboard and design authority. MOTION should compare source IDs, cue coverage and
one correction. Keep CROSS_MEDIA blocked pending two accepted domains and mapping tests.
To roll back on the working branch, revert the documentation commit then the implementation
commit using git revert. No migration or global uninstall required.
