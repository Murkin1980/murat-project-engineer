# CP-CHAR-01.5 — expression library validation

Status: `PASS`

- Full installed FaceUnits catalog: 52/52 resolved.
- Presets: neutral, happy, sad, angry, fear, surprise, disgust, confused, tired, anxious, sleeping, waking_up.
- Each preset stores FaceUnit weights in the inclusive `[0, 1]` range.
- Each preset was applied at intensity `0.0`, `0.5`, and `1.0`.
- The probe compared evaluated mesh geometry hashes, not only shape-key property values.
- Contact frames use one fixed camera, resolution, lighting setup, and neutral MPFB base character.

The presets are reusable expression compositions of official MPFB FaceUnits. They are not claims about Arman's approved appearance.
