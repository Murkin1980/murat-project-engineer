"""CP-CHAR-01.4 probe using MPFB and Rigify only."""
import hashlib
import importlib
import json
import os
from pathlib import Path
import bpy

bpy.ops.preferences.addon_enable(module="bl_ext.user_default.mpfb")
bpy.ops.preferences.addon_enable(module="rigify")

def dynamic_import(suffix, symbol):
    for name in list(__import__("sys").modules):
        if name.endswith(suffix):
            return getattr(importlib.import_module(name), symbol)
    raise RuntimeError(f"module not loaded: {suffix}")

HumanService = dynamic_import("mpfb.services.humanservice", "HumanService")
TargetService = dynamic_import("mpfb.services.targetservice", "TargetService")
RigService = dynamic_import("mpfb.services.rigservice", "RigService")

root = Path(os.environ["CP_CHAR_ROOT"])
out = root / "results"
out.mkdir(parents=True, exist_ok=True)
human = HumanService.create_human()
human.name = "CP_CHAR_01_complete_character"
face_names = ["eyeBlinkLeft", "eyeBlinkRight", "eyeLookOutLeft", "eyeLookOutRight", "jawOpen", "mouthSmileLeft", "browDownLeft"]
loaded = []
for name in face_names:
    path = TargetService.target_full_path(name)
    if not path:
        raise RuntimeError(f"required FaceUnit missing: {name}")
    TargetService.load_target(human, path, weight=0.0, name=f"!ex-{name}")
    loaded.append(name)

metarig = HumanService.add_builtin_rig(human, "rigify.human")
rig = RigService.generate_rigify_rig(metarig, meta_rig_action="delete")
pose_names = [bone.name for bone in rig.pose.bones]
lower = {name.lower(): name for name in pose_names}

def choose(*needles):
    for needle in needles:
        for low, original in lower.items():
            if needle in low:
                return original
    return None

def exact(*names):
    for name in names:
        if name in pose_names:
            return name
    return None

controls = {
    "head": exact("head", "head_fk"),
    "neck": exact("neck", "neck_fk"),
    "jaw": exact("jaw_master", "jaw"),
    "eye_left": exact("eye.L", "eye_target.L"),
    "eye_right": exact("eye.R", "eye_target.R"),
}
if not controls["head"] or not controls["neck"] or not controls["jaw"]:
    raise RuntimeError(f"required Rigify face/body controls missing: {controls}")

def set_pose(frame, head_z, neck_y, jaw_x, eye_z):
    bpy.context.scene.frame_set(frame)
    for key, value in {"!ex-eyeBlinkLeft": 0.0, "!ex-eyeBlinkRight": 0.0, "!ex-eyeLookOutLeft": 0.0, "!ex-eyeLookOutRight": 0.0, "!ex-jawOpen": 0.0, "!ex-mouthSmileLeft": 0.0, "!ex-browDownLeft": 0.0}.items():
        human.data.shape_keys.key_blocks[key].value = value
    human.data.shape_keys.key_blocks["!ex-eyeBlinkLeft"].value = 0.8 if frame == 1 else 0.0
    human.data.shape_keys.key_blocks["!ex-eyeBlinkRight"].value = 0.8 if frame == 1 else 0.0
    human.data.shape_keys.key_blocks["!ex-jawOpen"].value = 0.55 if frame >= 10 else 0.0
    human.data.shape_keys.key_blocks["!ex-mouthSmileLeft"].value = 0.35 if frame >= 10 else 0.0
    human.data.shape_keys.key_blocks["!ex-browDownLeft"].value = 0.25 if frame >= 10 else 0.0
    for key in ["!ex-eyeBlinkLeft", "!ex-eyeBlinkRight", "!ex-jawOpen", "!ex-mouthSmileLeft", "!ex-browDownLeft"]:
        human.data.shape_keys.key_blocks[key].keyframe_insert("value", frame=frame)
    for key, value in [("head", (0.0, 0.0, head_z)), ("neck", (0.0, neck_y, 0.0)), ("jaw", (jaw_x, 0.0, 0.0))]:
        bone = rig.pose.bones[controls[key]]
        bone.rotation_mode = "XYZ"
        bone.rotation_euler = value
        bone.keyframe_insert("rotation_euler", frame=frame)
    for key in ("eye_left", "eye_right"):
        bone_name = controls[key]
        if bone_name:
            bone = rig.pose.bones[bone_name]
            bone.rotation_mode = "XYZ"
            bone.rotation_euler = (0.0, eye_z, 0.0)
            bone.keyframe_insert("rotation_euler", frame=frame)

def geometry_snapshot(frame):
    bpy.context.scene.frame_set(frame)
    bpy.context.view_layer.update()
    depsgraph = bpy.context.evaluated_depsgraph_get()
    points = []
    for obj in bpy.context.scene.objects:
        if obj.type != "MESH":
            continue
        evaluated = obj.evaluated_get(depsgraph)
        mesh = evaluated.to_mesh()
        points.extend((obj.name, round(v.co.x, 7), round(v.co.y, 7), round(v.co.z, 7)) for v in mesh.vertices)
        evaluated.to_mesh_clear()
    raw = json.dumps(points, separators=(",", ":"), ensure_ascii=True).encode()
    return {"sha256": hashlib.sha256(raw).hexdigest(), "vertex_records": len(points)}

set_pose(1, 0.0, 0.0, 0.0, 0.0)
first = geometry_snapshot(1)
set_pose(10, 0.22, -0.12, -0.18, 0.16)
second = geometry_snapshot(10)
if first["sha256"] == second["sha256"]:
    raise RuntimeError("evaluated geometry did not change across rig/face animation")

payload = {
    "checkpoint": "CP-CHAR-01.4",
    "blender": bpy.app.version_string,
    "mpfb": "2.0.18",
    "human": human.name,
    "rig": rig.name,
    "faceunits_loaded": loaded,
    "rigify_pose_bone_count": len(pose_names),
    "controls": controls,
    "geometry_frame_1": first,
    "geometry_frame_10": second,
    "computed_geometry_changed": True,
    "shape_keys_preserved_with_skeleton": bool(human.data.shape_keys and rig.animation_data),
}
(out / "complete_character_rig_probe.json").write_text(json.dumps(payload, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
bpy.ops.wm.save_as_mainfile(filepath=str(out / "CHARACTER_MASTER_TEMPLATE.blend"))
print(json.dumps(payload, ensure_ascii=False))
