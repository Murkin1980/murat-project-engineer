# Blender Director — CP7 production-economics model

**Date:** 2026-12-16 UTC
**Disposition:** `REUSE_COMPONENT`
**CP7 status:** `MODEL_DEFINED / MEASUREMENTS NOT AVAILABLE`
**Purpose:** define what to measure and how to compare, using MPE's `docs/VALUE_UNIT_ECONOMICS.md`. No local render, benchmark, monetary price, hardware reading, throughput, storage figure, or ROI is invented here.

## Economic unit and present decision

The economic unit is one **locally accepted synthetic/approved preview sequence** with a verified manifest and visual review—not a frame, a successful process exit, or an AI-generated clip. A future project-level VRU would require real, user-relevant relief, attributable before/after evidence, and a usable accepted output. This fixture-only tooling produces no such evidence. **VRUs recorded: 0.**

CP7 is a measurement plan and formula set only. Production remains disabled until local measurements and explicit approval exist. The user-specified Arena execution spend remains `$0`; that constraint does not prove a local Windows run has zero electricity, storage, hardware, license, support, or human-review cost.

## Workload arithmetic (contract-derived, not benchmark data)

For a full sequence, frame count is `duration_seconds × FPS`:

| Profile | Contract | Full-sequence frame-count arithmetic |
|---|---|---:|
| Smoke | 10–15 sec × 16 FPS; selected control frames only | 160–240 timeline frames; the sample job renders 6 selected frames |
| Preview | 10–15 sec × 16 FPS; all frames | 160–240 rendered frames |
| Production | 10–15 sec × 24 FPS; all frames | 240–360 rendered frames |

These are counts derived from the contract, **not** runtime or storage estimates. The Smoke control-frame sample is not a valid basis for multiplying up to full Production runtime. Three requested passes (RGB, Depth, optional Normal) do not imply equal processing or file-size cost.

## Local measurement model

Capture from the exact byte-hashed job, final `render_manifest.json`, diagnostics, and a local review record:

| Measure | Source/definition | Evidence status now |
|---|---|---|
| `N` frames completed | manifest frame records matched to the job | `NOT_RUN` on Blender |
| Per-frame render seconds `t_i` | builder's `time.perf_counter()` interval around `bpy.ops.render.render(write_still=True)` (includes Blender compositor/file output; excludes host-side hashing/manifest work) | `NOT_RUN`; unit-test values are synthetic fixtures and excluded |
| Render wall time | elapsed wall clock for setup + renders + recovery, read from an external run log/clock; compare with `Σ t_i` | no local observation |
| Throughput | `N / observed_render_wall_seconds`, reported with profile/version/machine and only after the complete intended sequence | no measurement |
| CPU/RAM/GPU/VRAM | diagnostic output plus OS/driver facts; identify whether VRAM is NVIDIA-SMI or WMI estimate | no target hardware data |
| Storage | sum of actual saved frame, scene, manifest, diagnostics, log, and video byte sizes; keep temporary staging separately noted | no output files |
| Failure/retry cost | failed frames, rerendered frames, and human recovery/inspection time | no local run |
| Acceptance/rework | pass/fail by rubric, human edit/rework minutes, rejected sequences, and reason | no user-facing workflow observed |
| Encoder | FFmpeg version/build, `libx264` presence, encode elapsed time, reported output frame count, output hash, and playback review | `NOT_RUN` |
| Electricity cost (if meaningful) | measured average draw in kW × measured hours × user-supplied local price per kWh | input values unavailable; do not assume |
| Human cost (if monetized) | measured validation/support hours × approved internal rate | rate/time unavailable; do not assume |

Do not substitute GPU name, VRAM capacity, or upstream render claims for a benchmark. Do not extrapolate from selected Smoke frames to Production without an independently justified workload model and uncertainty range.

## Cost and value equations (variables only)

For a measured accepted sequence `s`, report components separately:

```text
C_compute(s)     = measured local electricity (only if measured and priced)
C_storage(s)     = observed incremental storage cost (if any)
C_human(s)       = validation + rework + support hours × approved rate (if supplied)
C_ops(s)         = observed recurring maintenance/support allocation
C_failure(s)     = measured expected recovery effort/cost under a stated test population
C_amortized(s)   = approved implementation cost / defensible accepted-run count
C_total(s)       = C_compute + C_storage + C_human + C_ops + C_failure + C_amortized

Accepted yield   = accepted sequences / attempted sequences
Cost per accepted sequence = Σ C_total / number of accepted sequences
Net time relief  = baseline human minutes − (local run oversight + QA + rework minutes)
```

If reliable monetary inputs do not exist, preserve non-monetary MPE value dimensions: time returned, work removed, errors prevented, rework avoided, waiting/context switches, unlock value, reuse multiplier, and confidence. `Cost per accepted sequence` is undefined until there is at least one measured accepted sequence; no zero-cost or positive-ROI claim follows from the formula.

## Benchmark protocol before Production

The current Production gate checks that the referenced contained file is a UTF-8 JSON object and that its SHA-256 matches. It does **not** independently certify measurement provenance, completeness, or representativeness; retain and human-review the underlying run evidence.

1. Run Smoke on the actual target machine, review all selected RGB/depth frames, record tool versions and diagnostics; fix any API/format issues.
2. Run the full Preview sequence with the intended passes, capture elapsed wall time, per-frame times, CPU/RAM/GPU/VRAM observations, output sizes, failure/recovery, encoder details, playback review, and human QA time.
3. Repeat enough to expose variability; record exact run count, warm/cold state, hardware/driver, concurrent load, and failed/aborted runs. Do not average away failed evidence.
4. Preserve raw result JSON/text, job hash, manifest, and checksums. If Production gating is proposed, store a genuine benchmark JSON next to the Production job, compute its SHA-256, provide an explicit approval reference, and get separate owner approval. Never write guessed timings to satisfy the schema.
5. Recalculate capacity and cost with those measured inputs and a visible uncertainty/risk statement. If capacity, safety, or value is uncertain, remain at Preview or stop.

## Current economics disposition

- No Arena Blender/FFmpeg execution or production benchmark occurred; this session did not measure local hardware.
- No local run cost, render duration, production capacity, accepted output, revenue, savings, or ROI is claimed.
- No production job is unlocked. Sample Production remains intentionally rejected.
- No VRU is claimed. This report is a prospective measurement model, not delivered user relief.
