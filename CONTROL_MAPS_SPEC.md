# CONTROL_MAPS_SPEC

`neutral-pose-map-v1` is a local, repository-specific export format.

- `armature.json`: bone names, parent links, rest head/tail coordinates.
- `control_maps.json`: FK bone list, neutral IK target names, projection coordinate convention, and compatibility boundary.
- `poses/pose_######.json`: frame, motion, normalized phase, world joint positions, and Euler rotations.
- `camera_projection/projection_######.json`: normalized camera x/y, camera-space depth, and visibility per joint.
- `frames/rgb`, `frames/depth`, and `frames/normal`: synchronized per-frame image sequences.

The pose format has no Wan/VACE adapter and is explicitly `NOT_CLAIMED` compatible with either system. Coordinate projections are measured from Blender's `world_to_camera_view` and are not a model-specific keypoint standard.
