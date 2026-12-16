"""Build and render the synthetic armature/camera library demonstration in Blender."""
from __future__ import annotations

import argparse
import hashlib
import json
import math
import shutil
import sys
import time
from pathlib import Path
from typing import Any

import bpy
from mathutils import Vector
from bpy_extras.object_utils import world_to_camera_view

SCRIPT_DIR = Path(__file__).resolve().parent
if str(SCRIPT_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPT_DIR))

from camera_library import CAMERA_NAMES, check_clearance, sample_path  # noqa: E402
from motion_library import BONES, MOTION_NAMES, pose_for_motion, sequence_frames  # noqa: E402


def write_json(path: Path, value: Any) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    temporary = path.with_suffix(path.suffix + ".tmp")
    temporary.write_text(json.dumps(value, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    temporary.replace(path)


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for block in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(block)
    return digest.hexdigest()


def file_record(root: Path, path: Path) -> dict[str, Any]:
    return {"relative_path": path.relative_to(root).as_posix(), "size_bytes": path.stat().st_size, "sha256": sha256(path)}


def material(name: str, color: tuple[float, float, float], roughness: float = 0.7) -> Any:
    value = bpy.data.materials.new(name)
    value.diffuse_color = (*color, 1.0)
    value.use_nodes = True
    principled = value.node_tree.nodes.get("Principled BSDF")
    if principled:
        principled.inputs["Base Color"].default_value = (*color, 1.0)
        principled.inputs["Roughness"].default_value = roughness
    return value


def add_cube(name: str, location: tuple[float, float, float], scale: tuple[float, float, float], mat: Any) -> Any:
    bpy.ops.mesh.primitive_cube_add(location=location)
    obj = bpy.context.object
    obj.name = name
    obj.scale = scale
    obj.data.materials.append(mat)
    return obj


def add_sphere(name: str, location: tuple[float, float, float], scale: tuple[float, float, float], mat: Any) -> Any:
    bpy.ops.mesh.primitive_uv_sphere_add(segments=16, ring_count=8, location=location)
    obj = bpy.context.object
    obj.name = name
    obj.scale = scale
    obj.data.materials.append(mat)
    return obj


def clear_scene() -> None:
    bpy.ops.object.select_all(action="SELECT")
    bpy.ops.object.delete(use_global=False)
    for collection in (bpy.data.armatures, bpy.data.cameras, bpy.data.curves, bpy.data.materials, bpy.data.meshes):
        for item in list(collection):
            if item.users == 0:
                collection.remove(item)


def create_armature() -> tuple[Any, dict[str, Any]]:
    armature = bpy.data.armatures.new("simple_humanoid_v1")
    armature_object = bpy.data.objects.new("character_rig", armature)
    bpy.context.collection.objects.link(armature_object)
    bpy.context.view_layer.objects.active = armature_object
    armature_object.select_set(True)
    bpy.ops.object.mode_set(mode="EDIT")
    definitions = {
        "root": ((0, 0, 0), (0, 0, 0.9), None),
        "spine": ((0, 0, 0.9), (0, 0, 2.25), "root"),
        "neck": ((0, 0, 2.25), (0, 0, 2.65), "spine"),
        "head": ((0, 0, 2.65), (0, 0, 3.35), "neck"),
        "upper_arm.L": ((-0.25, 0, 2.1), (-0.8, 0, 1.55), "spine"),
        "forearm.L": ((-0.8, 0, 1.55), (-0.95, 0, 0.9), "upper_arm.L"),
        "hand.L": ((-0.95, 0, 0.9), (-0.98, 0, 0.62), "forearm.L"),
        "upper_arm.R": ((0.25, 0, 2.1), (0.8, 0, 1.55), "spine"),
        "forearm.R": ((0.8, 0, 1.55), (0.95, 0, 0.9), "upper_arm.R"),
        "hand.R": ((0.95, 0, 0.9), (0.98, 0, 0.62), "forearm.R"),
        "thigh.L": ((-0.22, 0, 0.9), (-0.28, 0, 0.0), "root"),
        "shin.L": ((-0.28, 0, 0.0), (-0.3, 0, -0.85), "thigh.L"),
        "foot.L": ((-0.3, 0, -0.85), (-0.3, -0.35, -0.95), "shin.L"),
        "thigh.R": ((0.22, 0, 0.9), (0.28, 0, 0.0), "root"),
        "shin.R": ((0.28, 0, 0.0), (0.3, 0, -0.85), "thigh.R"),
        "foot.R": ((0.3, 0, -0.85), (0.3, -0.35, -0.95), "shin.R"),
    }
    edit_bones: dict[str, Any] = {}
    for name, (head, tail, parent) in definitions.items():
        bone = armature.edit_bones.new(name)
        bone.head = head
        bone.tail = tail
        edit_bones[name] = bone
        if parent:
            bone.parent = edit_bones[parent]
            bone.use_connect = False
    bpy.ops.object.mode_set(mode="POSE")
    for bone in armature_object.pose.bones:
        bone.rotation_mode = "XYZ"
    bpy.ops.object.mode_set(mode="OBJECT")
    return armature_object, definitions


def attach_bone_visuals(armature_object: Any, definitions: dict[str, Any], skin: Any) -> None:
    for bone_name, (head, tail, _parent) in definitions.items():
        length = max(0.08, (Vector(tail) - Vector(head)).length)
        bpy.ops.mesh.primitive_cylinder_add(vertices=10, radius=0.11 if bone_name not in {"head", "root"} else 0.22, depth=length, location=(0, 0, length / 2))
        obj = bpy.context.object
        obj.name = f"visual_{bone_name}"
        obj.data.materials.append(skin)
        obj.parent = armature_object
        obj.parent_type = "BONE"
        obj.parent_bone = bone_name
    bpy.ops.mesh.primitive_uv_sphere_add(segments=16, ring_count=8, location=(0, 0, 0))
    head = bpy.context.object
    head.name = "visual_head"
    head.scale = (0.38, 0.38, 0.42)
    head.data.materials.append(skin)
    head.parent = armature_object
    head.parent_type = "BONE"
    head.parent_bone = "head"
    head.location = (0, 0, 0.45)


def create_camera() -> Any:
    data = bpy.data.cameras.new("demo_camera")
    camera = bpy.data.objects.new("demo_camera", data)
    bpy.context.collection.objects.link(camera)
    bpy.context.scene.camera = camera
    return camera


def aim_at(camera: Any, target: tuple[float, float, float]) -> None:
    camera.rotation_euler = (Vector(target) - camera.location).to_track_quat("-Z", "Y").to_euler()


def setup_scene(job: dict[str, Any]) -> tuple[Any, Any, dict[str, Any], dict[str, Any]]:
    clear_scene()
    scene = bpy.context.scene
    scene.render.engine = "BLENDER_EEVEE_NEXT"
    scene.render.resolution_x = job["width"]
    scene.render.resolution_y = job["height"]
    scene.render.resolution_percentage = 100
    scene.render.fps = job["fps"]
    scene.render.image_settings.file_format = "PNG"
    scene.render.image_settings.color_mode = "RGB"
    scene.render.image_settings.color_depth = "8"
    scene.render.film_transparent = False
    scene.render.use_file_extension = True
    scene.render.filepath = ""
    scene.world.color = (0.035, 0.045, 0.06)
    room = material("room", (0.12, 0.16, 0.22))
    skin = material("synthetic_skin", (0.18, 0.55, 0.85))
    accent = material("accent", (0.9, 0.42, 0.16))
    add_cube("floor", (0, 0, -1.05), (6, 6, 0.1), room)
    add_cube("back_wall", (0, 4.5, 2), (6, 0.1, 3), room)
    add_cube("platform", (0, 0, -0.8), (2.5, 1.8, 0.12), accent)
    armature, definitions = create_armature()
    attach_bone_visuals(armature, definitions, skin)
    camera = create_camera()
    bpy.ops.object.light_add(type="AREA", location=(-3, -4, 6))
    key = bpy.context.object
    key.data.energy = 900
    key.data.shape = "DISK"
    key.data.size = 5
    aim_at(key, (0, 0, 1.3))
    bpy.ops.object.light_add(type="AREA", location=(4, -1, 3))
    fill = bpy.context.object
    fill.data.energy = 500
    fill.data.size = 4
    aim_at(fill, (0, 0, 1.3))
    return scene, armature, camera, definitions


def setup_compositor(scene: Any, root: Path) -> tuple[Any, Any]:
    bpy.context.view_layer.use_pass_z = True
    bpy.context.view_layer.use_pass_normal = True
    scene.use_nodes = True
    tree = scene.node_tree
    for node in list(tree.nodes):
        tree.nodes.remove(node)
    layers = tree.nodes.new("CompositorNodeRLayers")
    depth = tree.nodes.new("CompositorNodeOutputFile")
    depth.base_path = str(root / "frames" / "depth")
    depth.format.file_format = "OPEN_EXR"
    depth.format.color_depth = "32"
    depth.format.color_mode = "BW"
    normal = tree.nodes.new("CompositorNodeOutputFile")
    normal.base_path = str(root / "frames" / "normal")
    normal.format.file_format = "OPEN_EXR"
    normal.format.color_depth = "32"
    normal.format.color_mode = "RGB"
    depth_socket = layers.outputs.get("Depth") or layers.outputs.get("Z")
    normal_socket = layers.outputs.get("Normal")
    if depth_socket is None or normal_socket is None:
        raise RuntimeError("Blender compositor did not expose required Z/Normal sockets")
    tree.links.new(depth_socket, depth.inputs[0])
    tree.links.new(normal_socket, normal.inputs[0])
    return depth, normal


def pose_export(armature: Any, camera: Any, scene: Any, root: Path, frame: int, motion_name: str, phase: float) -> tuple[Path, Path]:
    joints: dict[str, Any] = {}
    projected: dict[str, Any] = {}
    for bone in armature.pose.bones:
        world_head = armature.matrix_world @ bone.head
        camera_point = world_to_camera_view(scene, camera, world_head)
        joints[bone.name] = {"world": [round(float(v), 6) for v in world_head], "rotation_euler": [round(float(v), 6) for v in bone.rotation_euler]}
        projected[bone.name] = {"x": round(float(camera_point.x), 6), "y": round(float(camera_point.y), 6), "depth": round(float(camera_point.z), 6), "visible": bool(camera_point.z > 0)}
    pose_path = root / "poses" / f"pose_{frame:06d}.json"
    projection_path = root / "camera_projection" / f"projection_{frame:06d}.json"
    write_json(pose_path, {"schema_version": "1.0", "format": "neutral-pose-map-v1", "frame": frame, "motion": motion_name, "phase": phase, "joints": joints})
    write_json(projection_path, {"schema_version": "1.0", "frame": frame, "camera": camera.name, "coordinates": projected})
    return pose_path, projection_path


def apply_motion(armature: Any, motion_name: str, phase: float) -> None:
    pose = pose_for_motion(motion_name, phase)
    for bone_name, rotation in pose["bones"].items():
        bone = armature.pose.bones.get(bone_name)
        if bone:
            bone.rotation_euler = rotation
    root = armature.pose.bones.get("root")
    if root:
        root.location = pose["root_translation"]


def camera_for_frame(camera: Any, frame: int, frame_end: int) -> str:
    schedule = ("establishing_shot", "tracking", "medium_shot", "dolly_in", "orbit", "close_up")
    return schedule[min(len(schedule) - 1, int((frame - 1) / max(1, frame_end) * len(schedule)))]


def run(job_path: Path, run_root: Path, *, fresh: bool = False, control_only: bool = False) -> int:
    job_path = job_path.resolve()
    run_root = run_root.resolve()
    job = json.loads(job_path.read_text(encoding="utf-8"))
    manifest_path = run_root / "rig_manifest.json"
    if fresh and manifest_path.exists():
        raise RuntimeError("existing rig manifest found; use a new output root")
    run_root.mkdir(parents=True, exist_ok=True)
    for folder in ("frames/rgb", "frames/depth", "frames/normal", "poses", "camera_projection", "logs"):
        (run_root / folder).mkdir(parents=True, exist_ok=True)
    scene, armature, camera, definitions = setup_scene(job)
    depth_node, normal_node = setup_compositor(scene, run_root)
    clearance = {name: check_clearance(name) for name in CAMERA_NAMES}
    if any(clearance.values()):
        raise RuntimeError(f"camera clearance failed: {clearance}")
    sequence = [{"name": name, "duration": 0.7, "amplitude": 0.9} for name in MOTION_NAMES]
    motion_frames = sequence_frames(sequence, job["fps"])
    if len(motion_frames) < job["frame_end"]:
        last = dict(motion_frames[-1])
        for frame in range(len(motion_frames) + 1, job["frame_end"] + 1):
            repeated = dict(last)
            repeated["frame"] = frame
            motion_frames.append(repeated)
    motion_frames = motion_frames[:job["frame_end"]]
    write_json(run_root / "armature.json", {"schema_version": "1.0", "skeleton_id": "simple_humanoid_v1", "bones": [{"name": name, "parent": definitions[name][2], "head": definitions[name][0], "tail": definitions[name][1]} for name in BONES]})
    write_json(run_root / "control_maps.json", {"schema_version": "1.0", "format": "neutral-pose-map-v1", "fk": list(BONES), "ik": {"left_hand": "hand.L", "right_hand": "hand.R", "left_foot": "foot.L", "right_foot": "foot.R"}, "camera_projection": "normalized-xy-depth", "wan_vace_compatibility": "NOT_CLAIMED"})
    manifest = json.loads(manifest_path.read_text(encoding="utf-8")) if manifest_path.exists() else {"schema_version": "1.0", "job_id": job["job_id"], "state": "PREPARED", "profile": "RIG_DEMO", "job_sha256": sha256(job_path), "host": {"blender": bpy.app.version_string, "fps": job["fps"], "width": job["width"], "height": job["height"]}, "camera_clearance": clearance, "frames": {}}
    allowed = set(job["control_frames"] if control_only else range(job["frame_start"], job["frame_end"] + 1))
    for item in motion_frames:
        frame = item["frame"]
        if frame not in allowed:
            continue
        rgb = run_root / "frames" / "rgb" / f"frame_{frame:06d}.png"
        depth = run_root / "frames" / "depth" / f"frame_{frame:06d}.exr"
        normal = run_root / "frames" / "normal" / f"frame_{frame:06d}.exr"
        record = manifest["frames"].get(str(frame), {})
        records = record.get("outputs", {})
        if record.get("state") == "COMPLETE" and all(path.exists() for path in (rgb, depth, normal)) and all(records.get(key, {}).get("sha256") == sha256(path) for key, path in (("rgb", rgb), ("depth", depth), ("normal", normal))):
            continue
        manifest["frames"][str(frame)] = {"state": "RENDERING", "motion": item["motion"], "camera": camera_for_frame(camera, frame, job["frame_end"])}
        write_json(manifest_path, manifest)
        scene.frame_set(frame)
        apply_motion(armature, item["motion"], item["phase"])
        preset = camera_for_frame(camera, frame, job["frame_end"])
        path = sample_path(preset, (frame - 1) / max(1, job["frame_end"] - 1))
        camera.location = path["location"]
        camera.data.lens = path["focal_length"]
        aim_at(camera, tuple(path["target"]))
        depth_node.file_slots[0].path = f"frame_{frame:06d}"
        normal_node.file_slots[0].path = f"frame_{frame:06d}"
        scene.render.filepath = str(rgb)
        started = time.perf_counter()
        bpy.ops.render.render(write_still=True)
        elapsed = time.perf_counter() - started
        for pass_name, expected in (("depth", depth), ("normal", normal)):
            candidates = sorted((run_root / "frames" / pass_name).glob(f"frame_{frame:06d}*.exr"), key=lambda path: path.stat().st_mtime)
            if not candidates:
                raise RuntimeError(f"missing {pass_name} EXR for frame {frame}")
            if candidates[-1] != expected:
                candidates[-1].replace(expected)
        pose_path, projection_path = pose_export(armature, camera, scene, run_root, frame, item["motion"], item["phase"])
        outputs = {"rgb": file_record(run_root, rgb), "depth": file_record(run_root, depth), "normal": file_record(run_root, normal), "pose": file_record(run_root, pose_path), "projection": file_record(run_root, projection_path)}
        manifest["frames"][str(frame)] = {"state": "COMPLETE", "motion": item["motion"], "camera": preset, "render_seconds": round(elapsed, 6), "outputs": outputs}
        write_json(manifest_path, manifest)
    manifest["state"] = "COMPLETE" if not control_only and all(manifest["frames"].get(str(frame), {}).get("state") == "COMPLETE" for frame in range(job["frame_start"], job["frame_end"] + 1)) else "PARTIAL_CONTROL"
    manifest["scene_file"] = None
    blend_path = run_root / "rig_demo.blend"
    bpy.ops.wm.save_as_mainfile(filepath=str(blend_path))
    manifest["scene_file"] = file_record(run_root, blend_path)
    write_json(manifest_path, manifest)
    print(json.dumps({"state": manifest["state"], "frames": len(manifest["frames"]), "run_root": str(run_root)}, indent=2))
    return 0


def main() -> int:
    raw = list(sys.argv)
    args_raw = raw[raw.index("--") + 1 :] if "--" in raw else raw[1:]
    parser = argparse.ArgumentParser()
    parser.add_argument("--job", type=Path, required=True)
    parser.add_argument("--run-root", type=Path, required=True)
    parser.add_argument("--fresh", action="store_true")
    parser.add_argument("--control-only", action="store_true")
    args = parser.parse_args(args_raw)
    try:
        return run(args.job, args.run_root, fresh=args.fresh, control_only=args.control_only)
    except Exception as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
