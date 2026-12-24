# CP-HARNESS-VERIFY-01 — Universal Verify

## Decision and scope

- MPE decision: `EXTEND_EXISTING`
- Priority: `P1`
- Budget: `$0`
- Mode: Harness² B2 — result first
- Branch: `experiment/cp-harness-verify-01`
- Parent task branch: `experiment/harness2-self-improvement-lab`
- Deep Change: `NOT_DETECTED`

The existing `playbooks/verified.md`, MPE gates, experiment registry, artifact evidence and B2 checkpoint rules already cover most of the required behavior. This checkpoint adds one short executor-neutral canonical instruction, without changing the central runtime, contracts or production.

## Candidate selection

The preferred `Murkin1980/ai-microtask-factory` target is unavailable; this was previously recorded in the repository's UX/UI experiment evidence. It was not used and no result was fabricated. The practical candidate is the existing MPE dashboard, which has a real local build, preview server and user-facing route/asset checks.

## Practical acceptance scenario

Build the dashboard, start its local preview, open the root dashboard, `/registry/`, `/brief`, and an unknown deep route, and confirm the served assets remain byte-identical to committed dashboard sources. Also exercise the existing mobile-view and 390px checks.

## Stop boundary

Do not modify `main`, merge, deploy, change the central runtime or Harness² contracts, install Graphify/Ponytail, or touch the Recovery experiments.
