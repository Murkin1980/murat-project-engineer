# CHARACTER_RIG_SPEC

Synthetic `simple_humanoid_v1` armature used only for local validation.

Bones: `root`, `spine`, `neck`, `head`, paired `upper_arm`, `forearm`, `hand`, `thigh`, `shin`, and `foot` bones. Parenting is hierarchical from root through spine/neck/head and from root through each limb chain.

The demo drives pose bones with deterministic Euler offsets. FK is the primary control path. IK control targets are declared in `control_maps.json` for hands and feet as a neutral map; no external IK solver or production rig is claimed. Motion names are mapped to the same pose-bone names and exported per frame.

The test character is procedural geometry parented to the armature bones. It is not a third-party model, canon asset, or likeness.
