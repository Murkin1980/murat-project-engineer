# CP-CHAR-01.10 — Quality gate

Overall status: `PASS_WITH_DECLARED_LIMITS`

## Passed

- Blender 4.5.17 LTS portable runtime reopened the saved demo BLEND.
- Existing Blender Director tests: `31 passed` (`py -m pytest -q skills/blender-director/tests`).
- Missing FaceUnits fail the complete-rig probe.
- The complete-rig probe compares evaluated vertex coordinates and detected
  geometry changes across animation frames.
- The expression library has 12 named presets, 0–1 intensity metadata and
  control frames under identical lighting/camera settings.
- The animation demo has 240 frames at 16 FPS, 832×480, and a completed MP4
  preview within the 30-minute gate.
- All useful artifacts are saved under the persistent runtime, not a temp
  directory.

## Declared limits

- The runtime character is a neutral MPFB proxy; it is not approved Arman
  likeness and has no final approved hair, clothing or materials.
- Russian/Kazakh audio lip-sync was not run because no local/provided audio
  fixtures or Rhubarb binary were present. See `LIPSYNC_VALIDATION_REPORT.md`.
- The mouth action in `FACIAL_ANIMATION_DEMO.mp4` is a manual motion demo, not
  lip-sync.
- Pose/Viseme data is not claimed compatible with Wan/VACE.

