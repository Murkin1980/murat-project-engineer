# CP-CHAR-01.11A — Smile root-cause report

Status: `CONFIRMED_WITH_CALIBRATED_CANDIDATE`

## Evidence

The v1 animation was inspected at frames 48, 80 and 224 and compared with
isolated tests. The important measured values were:

| Frame | mouthSmileLeft | mouthSmileRight | jawOpen | jaw bone z |
|---:|---:|---:|---:|---:|
| 48 | 0.3034 | 0.0000 | 0.4928 | 0.0000 |
| 80 | 0.2158 | 0.0000 | 0.3810 | 0.0000 |
| 224 | 0.1800 | 0.0000 | 0.5200 | 0.0000 |

## Confirmed causes

1. The old animation keyed `jawOpen` only later in the timeline. Its non-zero
   value therefore persisted through frames 48 and 80 instead of being reset.
2. v1 used only `mouthSmileLeft`; the right-side smile key was absent from the
   old template, producing an asymmetric mouth.
3. The old control did not couple smile with cheek/eye squint, so the mouth
   deformation read as a stretched mechanical shape.
4. The v1 mesh had no material slots. White-on-white lips, teeth and mouth
   geometry obscured the contour and made the deformation look harsher.
5. An isolated test confirms that combining a smile, jaw shape and jaw bone is
   unsafe, even though the recorded v1 frame 224 itself had no jaw-bone
   rotation. v2 uses one jaw authority for this demo and resets all FaceUnits
   before each independent sample.

## Calibration response

- Loaded the complete installed MPFB FaceUnits set; v2 has 78 shape keys.
- Added symmetric `mouthSmileLeft` and `mouthSmileRight` control.
- Added bounded cheek/eye squint coupling.
- Removed jaw motion from smile presets.
- Used clamped Bezier interpolation and explicit reset-before-apply.
- Added an official MPFB v2 skin material plus diagnostic lip/eye/teeth/cavity
  slots for readability.

The v2 result remains a technical candidate and is not artistic approval.

