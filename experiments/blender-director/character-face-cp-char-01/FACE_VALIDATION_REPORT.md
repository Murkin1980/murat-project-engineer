# CP-CHAR-01.4 — complete character rig validation

Status: `PASS`

The complete neutral character was created with MPFB2 2.0.18 and Rigify bundled with Blender 4.5.17 LTS. No custom human topology, anatomy, skeleton, or facial deformation was added.

## Verified

- Rigify generated a single `Human.rigify` armature with 930 pose bones.
- Public controls used by the probe: `head`, `neck`, `jaw_master`, `eye.L`, `eye.R`.
- FaceUnits loaded as real MPFB shape keys: blink left/right, eye look out left/right, jaw open, mouth smile left, brow down left.
- Shape keys remained present after Rigify generation.
- Shape keys were keyframed through Python.
- Head, neck, jaw and eye controls were keyframed through Python.
- Evaluated mesh geometry changed between frame 1 and frame 10; the test compares evaluated vertex coordinates, not only shape-key values.
- Saved `CHARACTER_MASTER_TEMPLATE.blend` was reopened in a separate Blender process; armature and face shape keys were present.

## Fail-fast checks

The probe exits with an error if a requested FaceUnit cannot be resolved, if required public controls are missing, or if evaluated geometry is identical between animated frames. This prevents a false PASS based only on metadata or un-applied shape-key values.

## Scope boundary

This PASS covers the reusable neutral rig and face deformation integration. It does not claim Arman likeness, final facial performance, expression library completeness, or audio lip-sync.
