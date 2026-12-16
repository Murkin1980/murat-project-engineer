# CP-CHAR-01.7 — Arman candidate variants

Status: `CANDIDATE` for A, B and C. None is approved canon.

## Reference

- Source: `AI-serial-v2/production/characters/arman_seitov/ARMAN_SEITOV_MASTER_CHARACTER_SHEET.jpg`
- SHA-256: `BE44046E1A5D1D2C940894948D2FFE616406F1B8FEE438883EB65779CEACB797`
- Use: visual reference only; no canon or approved likeness was inferred.

## Construction

All variants are copies of the validated `CHARACTER_MASTER_TEMPLATE.blend`.
Only existing MPFB shape keys were adjusted. No topology, anatomy, skeleton,
or custom facial deformation was created. Files and control renders are in the
persistent runtime folder `results/arman-candidates/`.

| Variant | Existing MPFB parameters | Status |
|---|---|---|
| A | universal male/young/average base `0.45` | `CANDIDATE` |
| B | universal base `0.70`, existing `$md-$as-$ma-$yn` `0.20` | `CANDIDATE` |
| C | universal base `0.55`, existing `$md-$ca-$ma-$yn` `0.15` | `CANDIDATE` |

Each candidate was saved as a separate BLEND and rendered in front,
three-quarter and profile views under the same camera/light setup. The
comparison sheet is a technical selection aid, not an approval document.

## Known limitation

The current template is a neutral MPFB proxy with no approved hair, clothing,
or final materials. The candidate renders must not be presented as the final
appearance of Arman. Owner approval is required before using a candidate in
production scenes.

