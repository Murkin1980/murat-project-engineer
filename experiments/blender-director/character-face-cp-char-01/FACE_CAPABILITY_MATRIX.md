# CP-CHAR-01 — face capability matrix

| Capability | Test | Result | Evidence |
|---|---|---|---|
| MPFB neutral human | `HumanService.create_human()` | PASS | `CP-CHAR-01-neutral-face-probe.blend` |
| Faceunits asset resolution | `TargetService.target_full_path()` | PASS | five target paths resolved |
| Blink deformation | `eyeBlinkLeft`, `eyeBlinkRight` | PASS | 783 changed vertices each |
| Jaw deformation | `jawOpen` | PASS | 2543 changed vertices |
| Mouth deformation | `mouthSmileLeft` | PASS | 1698 changed vertices |
| Brow deformation | `browDownLeft` | PASS | 581 changed vertices |
| Rigify availability | bundled `rigify` module and MPFB sample | PASS | generated neutral Rigify test BLEND |
| Full facial controller rig | Face Rigify/FaceUnits integration | NOT RUN | CP-CHAR-01.4 follow-up |
| Expression presets | neutral…waking_up | NOT RUN | CP-CHAR-01.5 |
| Audio-driven lip-sync | Russian/Kazakh audio | NOT RUN | CP-CHAR-01.6 |
| Arman face candidate | approved master comparison | NOT RUN | CP-CHAR-01.7; owner review required |

The probe uses the installed official components and does not introduce custom base topology or empty placeholder shape keys.
