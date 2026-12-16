"""Build three MPFB-based Arman candidate variants from the validated template.

The variants only adjust existing MPFB shape keys. They are explicitly
candidate proxies and do not assert likeness approval.
"""
import json
from pathlib import Path
import bpy
from mathutils import Vector

ROOT = Path(r"C:\Projects\ai-serial-character-face-cp-char-01")
TEMPLATE = ROOT / "results" / "CHARACTER_MASTER_TEMPLATE.blend"
OUT = ROOT / "results" / "arman-candidates"
OUT.mkdir(parents=True, exist_ok=True)
MESH_NAME = "CP_CHAR_01_complete_character"

VARIANTS = {
    "A": {
        "label": "neutral_mpbf_baseline",
        "shape_keys": {"$md-universal-$ma-$yn-$av$mu-$av$wg": 0.45},
    },
    "B": {
        "label": "young_average_soft",
        "shape_keys": {
            "$md-universal-$ma-$yn-$av$mu-$av$wg": 0.70,
            "$md-$as-$ma-$yn": 0.20,
        },
    },
    "C": {
        "label": "young_average_structured",
        "shape_keys": {
            "$md-universal-$ma-$yn-$av$mu-$av$wg": 0.55,
            "$md-$ca-$ma-$yn": 0.15,
        },
    },
}

def look_at(obj, target):
    obj.rotation_euler = (Vector(target) - obj.location).to_track_quat("-Z", "Y").to_euler()

def setup_scene():
    scene = bpy.context.scene
    scene.render.engine = "BLENDER_EEVEE_NEXT"
    scene.render.resolution_x = 832
    scene.render.resolution_y = 480
    scene.render.resolution_percentage = 100
    scene.render.image_settings.file_format = "PNG"
    scene.render.image_settings.color_mode = "RGB"
    scene.render.fps = 16
    scene.world.color = (0.055, 0.055, 0.055)
    cam_data = bpy.data.cameras.get("arman_candidate_camera") or bpy.data.cameras.new("arman_candidate_camera")
    cam = bpy.data.objects.get("arman_candidate_camera") or bpy.data.objects.new("arman_candidate_camera", cam_data)
    if cam.name not in scene.objects:
        scene.collection.objects.link(cam)
    scene.camera = cam
    cam.location = (0.0, -2.35, 1.65)
    cam.data.lens = 88.0
    look_at(cam, (0.0, 0.0, 1.65))
    if not bpy.data.objects.get("arman_candidate_key"):
        bpy.ops.object.light_add(type="AREA", location=(-2.0, -2.0, 3.5))
        key = bpy.context.object; key.name = "arman_candidate_key"; key.data.energy = 500; key.data.size = 3.0; look_at(key, (0, 0, 1.4))
        bpy.ops.object.light_add(type="AREA", location=(2.0, -1.0, 2.2))
        fill = bpy.context.object; fill.name = "arman_candidate_fill"; fill.data.energy = 180; fill.data.size = 2.0; look_at(fill, (0, 0, 1.4))

def set_variant(mesh, spec):
    if not mesh.data.shape_keys:
        raise RuntimeError("validated template has no shape keys")
    for key in mesh.data.shape_keys.key_blocks:
        key.value = 0.0
    for name, value in spec["shape_keys"].items():
        key = mesh.data.shape_keys.key_blocks.get(name)
        if key is None:
            raise RuntimeError(f"missing existing MPFB key: {name}")
        key.value = value

def main():
    bpy.ops.wm.open_mainfile(filepath=str(TEMPLATE))
    setup_scene()
    mesh = bpy.data.objects.get(MESH_NAME)
    if mesh is None:
        raise RuntimeError(MESH_NAME)
    for name, spec in VARIANTS.items():
        set_variant(mesh, spec)
        mesh["candidate_status"] = "CANDIDATE"
        mesh["approved_reference_sha256"] = "BE44046E1A5D1D2C940894948D2FFE616406F1B8FEE438883EB65779CEACB797"
        bpy.context.scene["candidate_variant"] = name
        bpy.context.scene["candidate_label"] = spec["label"]
        blend = OUT / f"ARMAN_CANDIDATE_{name}.blend"
        bpy.ops.wm.save_as_mainfile(filepath=str(blend))
        for view, location, target, lens in [
            ("front", (0.0, -2.35, 1.65), (0, 0, 1.65), 88.0),
            ("three_quarter", (1.15, -2.05, 1.65), (0, 0, 1.65), 88.0),
            ("profile", (2.35, 0.0, 1.65), (0, 0, 1.65), 88.0),
        ]:
            cam = bpy.data.objects["arman_candidate_camera"]
            cam.location = location; cam.data.lens = lens; look_at(cam, target)
            bpy.context.scene.render.filepath = str(OUT / f"candidate_{name}_{view}.png")
            bpy.ops.render.render(write_still=True)
        (OUT / f"ARMAN_CANDIDATE_{name}.json").write_text(json.dumps({
            "status": "CANDIDATE",
            "variant": name,
            "label": spec["label"],
            "approved_reference_sha256": mesh["approved_reference_sha256"],
            "source_template": str(TEMPLATE),
            "existing_mpfb_shape_keys": spec["shape_keys"],
            "note": "Proxy candidate only; owner approval required before canon use."
        }, indent=2), encoding="utf-8")

if __name__ == "__main__":
    main()
