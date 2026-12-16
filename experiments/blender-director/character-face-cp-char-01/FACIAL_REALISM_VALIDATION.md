# CP-CHAR-01.11 — Facial realism validation

Status: `CALIBRATED_CANDIDATE_NOT_APPROVED`

## Completed

- Root cause was measured rather than inferred.
- v1 was preserved.
- Smile calibration samples: `0.10, 0.20, 0.30, 0.40, 0.50, 0.80`.
- Symmetric smile and cheek/eye squint coupling were rendered.
- All 12 expressions were rendered at 0%, 25%, 50%, 75% and 100% in front,
  three-quarter and profile views: 180 PNG control frames, all readable and
  verified as valid PNG files.
- A diagnostic material preset was rendered with identical camera and lights.
- v2 template was saved and reopened by Blender during the generation run.

## Materials

The base skin uses the installed MPFB `MaterialService.create_v2_skin_material`
path. The current neutral proxy did not contain official eye/lip/teeth material
slots, so additional diagnostic slots were added only for visual calibration.
They are not a claim that final Arman materials are approved.

## Remaining limitation

The current mesh is still a neutral MPFB proxy, not an approved Arman likeness.
The v2 preview must be reviewed by the owner before mass character creation.
No production, GPU, Kaggle, Wan/VACE or paid service was used.

