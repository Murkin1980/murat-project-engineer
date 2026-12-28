# Style DNA adapter contract

Status: **proposal**. An adapter is a domain guidance document and evidence record, not runtime plugin code.

## Required adapter record

```yaml
id: web
version: 0.1-proposal
state: proposal            # proposal | trial | available | disabled | rejected
inputs: [url, screenshot]
outputs: [profile.domains.web, target_mapping]
shared_fields: [palette, typography, composition, visual_hierarchy, space_spacing]
source_components: []
experiments: []
license_state: unknown
security_state: reviewed|unknown
cost_ceiling: 0
fixtures: []
quality_gates: []
last_verified_at: null
disable_reason: null
```

## Integration procedure for a future experiment

1. Keep its canonical experiment ID, history and owner unchanged.
2. Demonstrate an incremental capability on a bounded, rights-cleared fixture; do not duplicate an existing experiment.
3. Record exact source/version, license, asset rights, security, data egress, credentials, cost/quota and compatibility.
4. Compare with existing MPE components and document `REUSE_COMPONENT`, `REUSE_PATTERN_ONLY`, `HOLD`, `REJECT`, or another approved disposition.
5. Map only proven outputs to existing profile paths; list unsupported fields.
6. Run negative cases and a baseline comparison; record actual evidence.
7. Set state to `trial` for the named fixture. `available` requires the domain checkpoint's PASS and owner acceptance.
8. Add the smallest reference link; never copy a runtime or create a router/framework merely to connect it.
9. Revalidate on source, license, cost, security or contract change.
10. Disable fail-closed when evidence becomes stale or a mandatory gate fails.

## Compatibility rules

- An adapter may enrich `domains.<id>` and declared shared fields only.
- It cannot mutate content/business sources, permissions, project design authority or another adapter's private fields.
- Cross-media mappings must name source path, target path, loss/assumptions and test evidence.
- Missing values remain `unknown`; no fallback to another adapter without explicit routing.
- Profile version and adapter version are independent and both recorded.

## Quality and disable gates

Mandatory: valid profile output, source coverage, facts unchanged, rights policy satisfied, cost within checkpoint, no unapproved egress/dependency, target-source authority preserved, and domain acceptance thresholds met.

Automatic disable conditions: unsupported source version, license/rights regression, newly required payment or credential, security regression, schema incompatibility, fixture regression, or stale evidence beyond a checkpoint-defined period. Disabling never deletes prior evidence; it blocks new use and marks outputs restricted.

## Candidate handling

GitHub projects and provider tools are candidates, not dependencies. Their mention does not authorize install, execution, upload, model calls or adoption. A candidate without pinned source, license and bounded evidence remains `proposal` or `disabled`.

## BUILD record defaults

Each domain note supplies id, inputs, outputs and shared_fields. All inherit
version 0.1-proposal, state disabled, source_components [], experiments [],
license_state unknown, security_state unknown, cost_ceiling 0, fixtures [],
quality_gates [integrity, safety, fit, fidelity], last_verified_at null,
disable_reason "no accepted domain checkpoint". No mappings declared.
Treat any missing or unrecognized record as unavailable. Local JSON examples
test profile shape only. No domain extension is approved for application.
