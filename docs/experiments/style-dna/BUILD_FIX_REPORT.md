# CP-BUILD-FIX-01 · PASS for supplied reproducible findings

EXTEND_EXISTING · Murkin1980/murat-project-engineer · codex/style-dna-build-v0.1
Base dcdba5eb8c8a53c4401f74428f65fbfacc08fb66. Budget and spend $0.
The full independent review was unavailable in the accessible project history and worktrees.
Only the supplied findings were examined. No claim of closing all seven P2 items.

## Findings and evidence

- P1-1. The old workflow lacked mandatory human sign-off. SKILL.md now requires a
  human-confirmed original ledger, independently extracted after-ledger, two-way diff,
  full coverage, zero changes and recorded human verdict for WEB and MOTION on every
  revision. No runtime guard exists. Tests model decisions only.
- P1-2. Before the fix, nested cost, width, material, sku, unitPrice, height_mm,
  productCode and behaviour were accepted. The test oracle now normalizes Unicode,
  case and separators and checks bounded aliases recursively. Regression coverage
  includes four nested locations, Russian keys and style-key controls. Arbitrary
  synonyms, disguised content and prose still require human inspection. Ambiguous
  keys such as width require review even when intended as styling.
- Restricted rights. The analysis path accepted draft profiles with restricted or
  unknown rights. It now requires restricted status and explicit permission. Reuse
  remains blocked for both states even when the use is listed.
- Specification. The previous major-version wording was ambiguous against the exact
  schema constant. Clarified exact 0.1-proposal, closed keys, inert open data and shared
  trait scope. No schema change. Both fixtures and the embedded CP1 schema agree.
- No duplicate source-ID bypass reproduced. Added checks for repeated IDs with same
  and different locators. Frontmatter parsed as YAML with name and description and
  matched the skill folder. No metadata change warranted.

## Verification and boundary

- python -m unittest discover -s tests -p test_style_dna.py -v — 10/10 before,
  13/13 after. Three new regression tests. No shared runtime changes or full suite rerun.
- python scripts/validate_package.py . — PASS. git diff --check — clean.
- Graphify local AST on a disposable test copy confirmed permit → validate →
  reject_fact_fields. No graph sync. Ponytail kept changes local. Verify and Principles
  skills unavailable. Used direct checks and existing MPE rules.
- Files changed — skills/style-dna/SKILL.md, its references/PROFILE_SPEC.md,
  tests/test_style_dna.py, this report and [WEB trial handoff](WEB_TRIAL_HANDOFF.md).

WEB is prepared for separate approval. MOTION has the shared review procedure but
still needs an approved cue fixture, reviewer and separate scope. Neither trial ran.
No adapter enabled, deployment, merge or private-context edit. Stop after BUILD FIX.
Rollback by reverting the single fix commit with graph synchronization disabled.
