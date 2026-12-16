"""CP-CHAR-01 neutral human and faceunits capability probe for Blender 4.5.17."""
import importlib
import json
import os
from pathlib import Path
import bpy

MPFB = importlib.import_module("bl_ext.user_default.mpfb")
bpy.ops.preferences.addon_enable(module="bl_ext.user_default.mpfb")
bpy.ops.preferences.addon_enable(module="rigify")

def dynamic_import(suffix, symbol):
    for name in list(__import__("sys").modules):
        if name.endswith(suffix):
            mod = importlib.import_module(name)
            return getattr(mod, symbol)
    raise RuntimeError(f"module not loaded: {suffix}")

HumanService = dynamic_import("mpfb.services.humanservice", "HumanService")
TargetService = dynamic_import("mpfb.services.targetservice", "TargetService")
LocationService = dynamic_import("mpfb.services.locationservice", "LocationService")

root = Path(os.environ["CP_CHAR_ROOT"])
out = root / "results"
out.mkdir(parents=True, exist_ok=True)
human = HumanService.create_human()
human.name = "CP_CHAR_01_neutral_face_probe"
targets_root = Path(LocationService.get_mpfb_data("targets"))
requested = ["eyeBlinkLeft", "eyeBlinkRight", "jawOpen", "mouthSmileLeft", "browDownLeft"]
records = []
for target_name in requested:
    path = TargetService.target_full_path(target_name)
    record = {"target": target_name, "resolved_path": path, "loaded": False, "deformed_vertices": 0}
    if path:
        shape = TargetService.load_target(human, path, weight=1.0, name=f"!ex-{target_name}")
        record["loaded"] = True
        record["shape_key"] = shape.name
        basis = human.data.shape_keys.key_blocks.get("Basis")
        deformed = human.data.shape_keys.key_blocks.get(shape.name)
        if basis and deformed:
            record["deformed_vertices"] = sum(1 for a, b in zip(basis.data, deformed.data) if (a.co - b.co).length > 1e-7)
    records.append(record)

payload = {
    "checkpoint": "CP-CHAR-01.3-01.4",
    "mpfb_version": list(MPFB.VERSION),
    "blender_version": bpy.app.version_string,
    "targets_root": str(targets_root),
    "human_object": human.name,
    "shape_keys": [key.name for key in human.data.shape_keys.key_blocks] if human.data.shape_keys else [],
    "targets": records,
    "face_deformation_claim": all(item["loaded"] and item["deformed_vertices"] > 0 for item in records),
}
(out / "face_capability_probe.json").write_text(json.dumps(payload, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
bpy.ops.wm.save_as_mainfile(filepath=str(out / "CP-CHAR-01-neutral-face-probe.blend"))
print(json.dumps(payload, ensure_ascii=False))
