"""CP-CHAR-01.5 expression library and contact-frame renderer."""
import hashlib
import importlib
import json
import math
import os
from pathlib import Path
import bpy
from mathutils import Vector

bpy.ops.preferences.addon_enable(module="bl_ext.user_default.mpfb")
bpy.ops.preferences.addon_enable(module="rigify")

def dynamic_import(suffix, symbol):
    for name in list(__import__("sys").modules):
        if name.endswith(suffix):
            return getattr(importlib.import_module(name), symbol)
    raise RuntimeError(f"module not loaded: {suffix}")

HumanService = dynamic_import("mpfb.services.humanservice", "HumanService")
FaceService = dynamic_import("mpfb.services.faceservice", "FaceService")
TargetService = dynamic_import("mpfb.services.targetservice", "TargetService")
face_module = next(importlib.import_module(name) for name in list(__import__("sys").modules) if name.endswith("mpfb.services.faceservice"))
ALL_FACEUNITS = list(face_module.ARKIT_FACEUNITS)

root = Path(os.environ["CP_CHAR_ROOT"])
out = root / "results" / "expression-library"
expr_dir = out / "expressions"
frames = out / "frames"
expr_dir.mkdir(parents=True, exist_ok=True)
frames.mkdir(parents=True, exist_ok=True)

if not FaceService.is_faceunits01_installed(force_recheck=True):
    raise RuntimeError("Faceunits 01 is not installed")
catalog = []
for unit in ALL_FACEUNITS:
    path = TargetService.target_full_path(unit)
    if not path:
        raise RuntimeError(f"FaceUnit target not resolved: {unit}")
    catalog.append({"name": unit, "path": path})

presets = {
    "neutral": {},
    "happy": {"cheekSquintLeft": 0.25, "cheekSquintRight": 0.25, "mouthSmileLeft": 0.8, "mouthSmileRight": 0.8},
    "sad": {"browInnerUp": 0.5, "mouthFrownLeft": 0.6, "mouthFrownRight": 0.6, "mouthLowerDownLeft": 0.2, "mouthLowerDownRight": 0.2},
    "angry": {"browDownLeft": 0.7, "browDownRight": 0.7, "eyeSquintLeft": 0.3, "eyeSquintRight": 0.3, "mouthFrownLeft": 0.4, "mouthFrownRight": 0.4},
    "fear": {"browInnerUp": 0.8, "eyeWideLeft": 0.8, "eyeWideRight": 0.8, "mouthStretchLeft": 0.3, "mouthStretchRight": 0.3, "jawOpen": 0.2},
    "surprise": {"browInnerUp": 0.8, "eyeWideLeft": 0.8, "eyeWideRight": 0.8, "jawOpen": 0.5},
    "disgust": {"noseSneerLeft": 0.6, "noseSneerRight": 0.6, "cheekSquintLeft": 0.3, "cheekSquintRight": 0.3, "mouthFrownLeft": 0.4, "mouthFrownRight": 0.4},
    "confused": {"browDownLeft": 0.5, "browOuterUpRight": 0.4, "eyeLookInLeft": 0.2, "mouthLeft": 0.2},
    "tired": {"eyeSquintLeft": 0.4, "eyeSquintRight": 0.4, "mouthFrownLeft": 0.2, "mouthFrownRight": 0.2},
    "anxious": {"browInnerUp": 0.4, "browDownLeft": 0.3, "browDownRight": 0.3, "eyeWideLeft": 0.3, "eyeWideRight": 0.3, "mouthPressLeft": 0.3, "mouthPressRight": 0.3},
    "sleeping": {"eyeBlinkLeft": 0.95, "eyeBlinkRight": 0.95, "mouthClose": 0.2},
    "waking_up": {"eyeBlinkLeft": 0.15, "eyeBlinkRight": 0.15, "browInnerUp": 0.35, "eyeWideLeft": 0.25, "eyeWideRight": 0.25, "jawOpen": 0.2},
}

for name, values in presets.items():
    for unit in values:
        if unit not in ALL_FACEUNITS:
            raise RuntimeError(f"preset {name} uses unknown FaceUnit {unit}")
    FaceService.save_expression(str(expr_dir / f"{name}.json"), values, {"name": name, "description": f"Reusable MPFB FaceUnits preset: {name}", "tags": ["CP-CHAR-01.5", "candidate"], "author": "Local Codex", "license": "CC0 inputs; project preset"})

human = HumanService.create_human()
human.name = "CP_CHAR_01_expression_contact_sheet"
mesh = human

def snapshot(intensity):
    bpy.context.view_layer.update()
    depsgraph = bpy.context.evaluated_depsgraph_get()
    evaluated = mesh.evaluated_get(depsgraph)
    data = evaluated.to_mesh()
    raw = json.dumps([(round(v.co.x, 7), round(v.co.y, 7), round(v.co.z, 7)) for v in data.vertices], separators=(",", ":")).encode()
    evaluated.to_mesh_clear()
    return hashlib.sha256(raw).hexdigest()

def set_expression(values, intensity):
    FaceService.clear_expression(mesh)
    FaceService.set_expression(mesh, {name: float(value) * intensity for name, value in values.items()})
    bpy.context.view_layer.update()

transitions = {}
for name, values in presets.items():
    digests = [snapshot(0.0)]
    set_expression(values, 0.5); digests.append(snapshot(0.5))
    set_expression(values, 1.0); digests.append(snapshot(1.0))
    transitions[name] = {"intensities": [0.0, 0.5, 1.0], "geometry_sha256": digests, "changed_at_full_intensity": digests[0] != digests[2]}
    set_expression(values, 1.0)

# Fixed close-up camera and lights for comparable frames.
scene = bpy.context.scene
scene.render.engine = "BLENDER_EEVEE_NEXT"
scene.render.resolution_x = 832; scene.render.resolution_y = 480; scene.render.resolution_percentage = 100
scene.render.image_settings.file_format = "PNG"; scene.render.image_settings.color_mode = "RGB"; scene.render.fps = 16
scene.world.color = (0.025, 0.035, 0.05)
cam_data = bpy.data.cameras.new("expression_camera"); cam = bpy.data.objects.new("expression_camera", cam_data); bpy.context.collection.objects.link(cam); scene.camera = cam
cam.location = (0.0, -2.35, 1.65); cam.data.lens = 88.0; cam.rotation_euler = (Vector((0.0, 0.0, 1.65)) - cam.location).to_track_quat("-Z", "Y").to_euler()
bpy.ops.object.light_add(type="AREA", location=(-2.0, -2.0, 3.5)); key = bpy.context.object; key.data.energy = 500; key.data.size = 3.0; key.rotation_euler = (Vector((0, 0, 1.4)) - key.location).to_track_quat("-Z", "Y").to_euler()
bpy.ops.object.light_add(type="AREA", location=(2.0, -1.0, 2.2)); fill = bpy.context.object; fill.data.energy = 180; fill.data.size = 2.0; fill.rotation_euler = (Vector((0, 0, 1.4)) - fill.location).to_track_quat("-Z", "Y").to_euler()

for index, (name, values) in enumerate(presets.items(), start=1):
    set_expression(values, 1.0)
    scene.frame_set(index); scene.render.filepath = str(frames / f"expression_{index:02d}_{name}.png")
    bpy.ops.render.render(write_still=True)

library = {"format_version": 1, "checkpoint": "CP-CHAR-01.5", "intensity_range": [0.0, 1.0], "faceunit_count": len(catalog), "faceunits": catalog, "presets": [{"name": name, "default_intensity": 1.0, "transition": "linear", "face_units": values, "json": f"expressions/{name}.json"} for name, values in presets.items()], "transitions": transitions, "blend_shape_source": "MPFB2 FaceUnits 01", "likeness_status": "NOT_ARMAN", "wan_vace_compatibility": "NOT_CLAIMED"}
(out / "CHARACTER_EXPRESSION_LIBRARY.json").write_text(json.dumps(library, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
bpy.ops.wm.save_as_mainfile(filepath=str(out / "CHARACTER_EXPRESSION_LIBRARY.blend"))
print(json.dumps({"faceunit_count": len(catalog), "preset_count": len(presets), "all_transitions_changed": all(v["changed_at_full_intensity"] or name == "neutral" for name, v in transitions.items())}, ensure_ascii=False))
