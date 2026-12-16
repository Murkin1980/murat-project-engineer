#!/usr/bin/env python3
"""Build and render the synthetic Blender Director fixture (run only inside Blender)."""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import shutil
import sys
import traceback
import time
from pathlib import Path
from typing import Any, Iterable

try:
    import bpy
    from mathutils import Vector
except ImportError as exc:  # clear error if someone invokes this with ordinary Python
    raise SystemExit("This script must be run by Blender's Python via blender --background --python.") from exc

SCRIPT_DIR = Path(__file__).resolve().parent
if str(SCRIPT_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPT_DIR))

from manifest_utils import atomic_write_json, beats_for_frame, camera_for_frame, expected_frames, file_record, is_openexr, png_dimensions, positive_finite_number, required_passes, utc_now, verify_file_record  # noqa: E402
from validate_job import validate_job  # noqa: E402


def _arguments(argv: Iterable[str] | None = None) -> argparse.Namespace:
    raw = list(sys.argv if argv is None else argv)
    if "--" in raw:
        raw = raw[raw.index("--") + 1 :]
    else:
        raw = raw[1:]
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--job", type=Path, required=True)
    parser.add_argument("--run-root", type=Path, required=True)
    parser.add_argument("--diagnostics", type=Path)
    parser.add_argument("--allow-production", action="store_true")
    parser.add_argument("--fresh", action="store_true", help="refuse to resume an existing manifest")
    return parser.parse_args(raw)


def _atomic_save_manifest(path: Path, manifest: dict[str, Any]) -> None:
    manifest["updated_utc"] = utc_now()
    atomic_write_json(path, manifest)


def _load_diagnostics(path: Path | None) -> dict[str, Any]:
    if not path:
        return {}
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
        return data if isinstance(data, dict) else {}
    except (OSError, UnicodeError, json.JSONDecodeError):
        return {}


def _manifest_host(diag: dict[str, Any]) -> dict[str, Any]:
    gpu = diag.get("gpu") if isinstance(diag.get("gpu"), dict) else {}
    gpus = gpu.get("gpus") if isinstance(gpu.get("gpus"), list) else []
    first = gpus[0] if gpus and isinstance(gpus[0], dict) else {}
    method = gpu.get("detection_method", "UNAVAILABLE")
    if method not in {"NVIDIA_SMI", "WINDOWS_WMI_ESTIMATE", "UNAVAILABLE"}:
        method = "UNAVAILABLE"
    return {
        "os": str(diag.get("platform") or sys.platform)[:120],
        "cpu_logical_count": diag.get("cpu_logical_count") if isinstance(diag.get("cpu_logical_count"), int) else None,
        "ram_total_mb": diag.get("ram_total_mb") if isinstance(diag.get("ram_total_mb"), int) else None,
        "gpu_name": str(first["name"])[:120] if first.get("name") else None,
        "gpu_vram_mb": first.get("vram_mb") if isinstance(first.get("vram_mb"), int) and first.get("vram_mb") > 0 else None,
        "gpu_detection": method,
    }


def _new_manifest(job: dict[str, Any], job_sha: str, diag: dict[str, Any], run_id: str) -> dict[str, Any]:
    tool_ffmpeg = diag.get("ffmpeg") if isinstance(diag.get("ffmpeg"), dict) else {}
    frames = [
        {"frame": frame, "state": "PENDING", "camera_id": camera_for_frame(job, frame), "beat_ids": beats_for_frame(job, frame), "outputs": {}}
        for frame in expected_frames(job)
    ]
    return {
        "schema_version": "1.0",
        "run_id": run_id,
        "job_id": job["job_id"],
        "job_sha256": job_sha,
        "profile": job["profile"],
        "state": "PREPARED",
        "created_utc": utc_now(),
        "updated_utc": utc_now(),
        "toolchain": {
            "blender_version": bpy.app.version_string,
            "ffmpeg_version": tool_ffmpeg.get("version") if tool_ffmpeg.get("available") else None,
            "host_python_version": sys.version.split()[0],
        },
        "host": _manifest_host(diag),
        "render": {
            "width": job["render"]["width"],
            "height": job["render"]["height"],
            "fps": job["timeline"]["fps"],
            "frame_start": job["timeline"]["frame_start"],
            "frame_end": job["timeline"]["frame_end"],
            "passes": list(job["render"]["passes"]),
        },
        "frames": frames,
        "errors": [],
    }


def _verify_record_for_resume(root: Path, record: dict[str, Any], pass_name: str, job: dict[str, Any]) -> bool:
    path, error = verify_file_record(root, record)
    if error or path is None:
        return False
    if pass_name == "RGB":
        try:
            return png_dimensions(path) == (job["render"]["width"], job["render"]["height"])
        except (OSError, ValueError):
            return False
    return is_openexr(path)


def _reuse_complete_frame(root: Path, record: dict[str, Any], job: dict[str, Any]) -> bool:
    elapsed = record.get("render_seconds")
    if record.get("state") != "COMPLETE" or not isinstance(record.get("outputs"), dict):
        return False
    if not positive_finite_number(elapsed):
        return False
    required = required_passes(job)
    if set(record["outputs"]) != {pass_name.lower() for pass_name in required}:
        return False
    frame = record.get("frame")
    if not isinstance(frame, int) or isinstance(frame, bool):
        return False
    for pass_name in required:
        output = record["outputs"].get(pass_name.lower())
        expected_relative = (
            f"frames/rgb/frame_{frame:06d}.png"
            if pass_name == "RGB"
            else f"frames/{pass_name.lower()}/frame_{frame:06d}.exr"
        )
        if not isinstance(output, dict) or output.get("relative_path") != expected_relative:
            return False
        if not _verify_record_for_resume(root, output, pass_name, job):
            return False
    return True


def _validate_resume(job: dict[str, Any], prior: dict[str, Any], job_sha: str, manifest_path: Path) -> None:
    if prior.get("job_id") != job["job_id"] or prior.get("job_sha256") != job_sha:
        raise RuntimeError("existing manifest belongs to a different job file; use a new output root")
    if prior.get("profile") != job["profile"]:
        raise RuntimeError("existing manifest profile differs from the job")
    prior_state = prior.get("state")
    if prior.get("schema_version") != "1.0" or not isinstance(prior_state, str) or prior_state not in {"PREPARED", "RUNNING", "PAUSED", "FAILED", "COMPLETE"}:
        raise RuntimeError("existing manifest schema/state is invalid; preserve it and use a new output root")
    render = prior.get("render")
    numeric_render = {
        "width": job["render"]["width"],
        "height": job["render"]["height"],
        "fps": job["timeline"]["fps"],
        "frame_start": job["timeline"]["frame_start"],
        "frame_end": job["timeline"]["frame_end"],
    }
    if (
        not isinstance(render, dict)
        or any(type(render.get(key)) is not int or render.get(key) != expected for key, expected in numeric_render.items())
        or render.get("passes") != list(job["render"]["passes"])
    ):
        raise RuntimeError("existing manifest render settings differ from the job")
    expected = expected_frames(job)
    records = prior.get("frames")
    if not isinstance(records, list) or any(
        not isinstance(item, dict) or not isinstance(item.get("frame"), int) or isinstance(item.get("frame"), bool)
        for item in records
    ) or [item["frame"] for item in records] != expected:
        raise RuntimeError("existing manifest frame selection differs; use a new output root")
    for item in records:
        if item.get("camera_id") != camera_for_frame(job, item["frame"]):
            raise RuntimeError("existing manifest camera cut differs; use a new output root")
        if item.get("beat_ids") != beats_for_frame(job, item["frame"]):
            raise RuntimeError("existing manifest beat mapping differs; use a new output root")
    if not manifest_path.exists():
        raise RuntimeError("resume manifest disappeared")


def _clear_scene() -> None:
    bpy.ops.object.select_all(action="SELECT")
    bpy.ops.object.delete(use_global=False)
    for material in list(bpy.data.materials):
        if material.users == 0:
            bpy.data.materials.remove(material)


def _material(name: str, hex_color: str, roughness: float = 0.72) -> Any:
    rgb = tuple(int(hex_color[index : index + 2], 16) / 255.0 for index in (1, 3, 5))
    material = bpy.data.materials.new(name=name)
    material.diffuse_color = (*rgb, 1.0)
    material.use_nodes = True
    shader = material.node_tree.nodes.get("Principled BSDF")
    if shader is not None:
        shader.inputs["Base Color"].default_value = (*rgb, 1.0)
        shader.inputs["Roughness"].default_value = roughness
    return material


def _add_cube(name: str, location: tuple[float, float, float], scale: tuple[float, float, float], material: Any) -> Any:
    bpy.ops.mesh.primitive_cube_add(size=1.0, location=location)
    obj = bpy.context.object
    obj.name = name
    obj.scale = scale
    if material:
        obj.data.materials.append(material)
    return obj


def _add_sphere(name: str, location: tuple[float, float, float], scale: tuple[float, float, float], material: Any, parent: Any = None) -> Any:
    bpy.ops.mesh.primitive_uv_sphere_add(segments=16, ring_count=8, radius=1.0, location=(0.0, 0.0, 0.0))
    obj = bpy.context.object
    obj.name = name
    obj.parent = parent
    obj.location = location
    obj.scale = scale
    if material:
        obj.data.materials.append(material)
    return obj


def _add_cylinder(name: str, location: tuple[float, float, float], radius: float, depth: float, material: Any, parent: Any = None) -> Any:
    bpy.ops.mesh.primitive_cylinder_add(vertices=12, radius=radius, depth=depth, location=(0.0, 0.0, 0.0))
    obj = bpy.context.object
    obj.name = name
    obj.parent = parent
    obj.location = location
    if material:
        obj.data.materials.append(material)
    return obj


def _animate_character(root: Any, arm_pivots: list[Any], origin: tuple[float, float, float], frame_end: int, phase: float) -> None:
    middle = max(2, frame_end // 2)
    late = max(middle + 1, (frame_end * 3) // 4)
    root.location = Vector(origin)
    root.keyframe_insert(data_path="location", frame=1)
    root.location = Vector(origin) + Vector((0.0, 0.0, 0.04))
    root.keyframe_insert(data_path="location", frame=middle)
    root.location = Vector(origin)
    root.keyframe_insert(data_path="location", frame=frame_end)
    for index, pivot in enumerate(arm_pivots):
        pivot.rotation_euler = (0.0, 0.0, 0.0)
        pivot.keyframe_insert(data_path="rotation_euler", frame=1)
        pivot.rotation_euler[1] = (0.32 if (index + int(phase)) % 2 == 0 else -0.32)
        pivot.keyframe_insert(data_path="rotation_euler", frame=middle)
        pivot.rotation_euler[1] = 0.0
        pivot.keyframe_insert(data_path="rotation_euler", frame=late)
        pivot.keyframe_insert(data_path="rotation_euler", frame=frame_end)


def _create_character(character: dict[str, Any], frame_end: int, index: int) -> Any:
    color = _material(f"{character['character_id']}_mat", character["color_hex"], 0.62)
    dark = _material(f"{character['character_id']}_detail_mat", "#25313C", 0.82)
    root = bpy.data.objects.new(f"{character['character_id']}_root", None)
    bpy.context.scene.collection.objects.link(root)
    root.location = tuple(character["origin"])

    _add_sphere(f"{character['character_id']}_torso", (0.0, 0.0, 1.18), (0.38, 0.30, 0.56), color, root)
    _add_sphere(f"{character['character_id']}_head", (0.0, 0.0, 1.96), (0.30, 0.30, 0.32), color, root)
    _add_sphere(f"{character['character_id']}_face", (0.0, -0.265, 1.98), (0.17, 0.055, 0.10), dark, root)
    _add_cylinder(f"{character['character_id']}_leg_l", (-0.16, 0.0, 0.43), 0.11, 0.78, dark, root)
    _add_cylinder(f"{character['character_id']}_leg_r", (0.16, 0.0, 0.43), 0.11, 0.78, dark, root)

    pivots = []
    for arm_index, x in enumerate((-0.43, 0.43)):
        pivot = bpy.data.objects.new(f"{character['character_id']}_arm_{arm_index}_pivot", None)
        bpy.context.scene.collection.objects.link(pivot)
        pivot.parent = root
        pivot.location = (x, 0.0, 1.55)
        arm = _add_cylinder(f"{character['character_id']}_arm_{arm_index}", (0.0, 0.0, -0.31), 0.085, 0.62, color, pivot)
        arm.rotation_euler[1] = 0.08 if x < 0 else -0.08
        _add_sphere(f"{character['character_id']}_hand_{arm_index}", (0.0, 0.0, -0.66), (0.105, 0.105, 0.105), dark, pivot)
        pivots.append(pivot)
    _animate_character(root, pivots, tuple(character["origin"]), frame_end, float(index))
    return root


def _aim_at(obj: Any, target: tuple[float, float, float]) -> None:
    direction = Vector(target) - obj.location
    obj.rotation_euler = direction.to_track_quat("-Z", "Y").to_euler()


def _create_light(name: str, location: tuple[float, float, float], energy: float, color: tuple[float, float, float], size: float) -> Any:
    data = bpy.data.lights.new(name=name, type="AREA")
    data.energy = energy
    data.color = color
    data.shape = "DISK"
    data.size = size
    obj = bpy.data.objects.new(name, data)
    bpy.context.scene.collection.objects.link(obj)
    obj.location = location
    _aim_at(obj, (0.0, 0.5, 1.2))
    return obj


def _build_room_and_characters(job: dict[str, Any]) -> dict[str, Any]:
    _clear_scene()
    scene = bpy.context.scene
    scene.unit_settings.system = "METRIC"
    scene.unit_settings.scale_length = 1.0
    scene.render.resolution_x = job["render"]["width"]
    scene.render.resolution_y = job["render"]["height"]
    scene.render.resolution_percentage = job["render"]["resolution_percentage"]
    scene.render.fps = job["timeline"]["fps"]
    scene.render.fps_base = 1.0
    scene.frame_start = job["timeline"]["frame_start"]
    scene.frame_end = job["timeline"]["frame_end"]
    scene.render.image_settings.file_format = "PNG"
    scene.render.image_settings.color_mode = "RGB"
    scene.render.image_settings.color_depth = "8"
    if hasattr(scene.render.image_settings, "color_management"):
        try:
            scene.render.image_settings.color_management = "FOLLOW_SCENE"
        except (AttributeError, TypeError, ValueError):
            print("WARNING: image color-management setting unavailable; Blender scene default retained")
    scene.view_settings.view_transform = "Standard"
    scene.render.film_transparent = False
    scene.render.use_file_extension = True

    engine_ids = {item.identifier for item in bpy.types.RenderSettings.bl_rna.properties["engine"].enum_items}
    if "BLENDER_EEVEE_NEXT" in engine_ids:
        scene.render.engine = "BLENDER_EEVEE_NEXT"
    elif "BLENDER_EEVEE" in engine_ids:
        scene.render.engine = "BLENDER_EEVEE"
    else:
        raise RuntimeError("No supported EEVEE engine identifier found in this Blender version")
    samples_set = False
    for owner in (getattr(scene, "eevee", None), getattr(scene, "eevee_next", None)):
        if owner is not None and hasattr(owner, "taa_render_samples"):
            try:
                owner.taa_render_samples = job["render"]["eevee_samples"]
                samples_set = True
                break
            except (AttributeError, TypeError, ValueError):
                continue
    if not samples_set:
        raise RuntimeError("This Blender release exposes no recognized EEVEE TAA sample setting; requested eevee_samples cannot be applied safely")

    wall = _material("room_warm_neutral", "#C9C5B8")
    floor = _material("room_floor", "#777D80")
    window = _material("room_window", "#31475D", 0.35)
    desk = _material("room_table", "#725A43")
    trim = _material("room_trim", "#E3DFD4")
    _add_cube("room_floor", (0.0, 0.0, -0.12), (8.0, 8.0, 0.24), floor)
    _add_cube("room_back_wall", (0.0, 3.55, 1.55), (8.0, 0.24, 3.1), wall)
    _add_cube("room_left_wall", (-4.0, 0.0, 1.55), (0.24, 7.1, 3.1), wall)
    _add_cube("room_right_wall", (4.0, 0.0, 1.55), (0.24, 7.1, 3.1), wall)
    _add_cube("room_window_panel", (0.0, 3.405, 2.05), (2.2, 0.035, 1.0), window)
    _add_cube("room_window_mullion_v", (0.0, 3.375, 2.05), (0.045, 0.045, 1.05), trim)
    _add_cube("room_window_mullion_h", (0.0, 3.375, 2.05), (2.25, 0.045, 0.045), trim)
    _add_cube("room_table_top", (0.0, 0.95, 0.86), (2.5, 1.05, 0.14), desk)
    for x in (-1.05, 1.05):
        for y in (0.58, 1.32):
            _add_cube(f"room_table_leg_{x}_{y}", (x, y, 0.42), (0.12, 0.12, 0.84), desk)

    for index, character in enumerate(job["scene"]["characters"]):
        _create_character(character, job["timeline"]["frame_end"], index)

    camera_objects: dict[str, Any] = {}
    for camera_data in job["scene"]["cameras"]:
        data = bpy.data.cameras.new(f"camera_{camera_data['camera_id']}")
        data.lens = camera_data["lens_mm"]
        data.clip_start = 0.1
        data.clip_end = 100.0
        obj = bpy.data.objects.new(f"camera_{camera_data['camera_id']}", data)
        bpy.context.scene.collection.objects.link(obj)
        obj.location = tuple(camera_data["location"])
        _aim_at(obj, tuple(camera_data["target"]))
        camera_objects[camera_data["camera_id"]] = obj
    for index, cut in enumerate(job["scene"]["camera_cuts"], start=1):
        marker = scene.timeline_markers.new(f"CUT_{index:02d}_{cut['camera_id']}", frame=cut["start_frame"])
        marker.camera = camera_objects[cut["camera_id"]]

    _create_light("key_softbox", (-3.2, -3.5, 5.5), 700.0, (1.0, 0.83, 0.68), 4.0)
    _create_light("fill_softbox", (3.2, -1.2, 3.8), 360.0, (0.68, 0.82, 1.0), 3.0)
    _create_light("rim_softbox", (0.0, 2.6, 4.7), 560.0, (1.0, 0.91, 0.75), 2.5)
    if scene.world is None:
        scene.world = bpy.data.worlds.new("director_world")
    scene.world.color = (0.08, 0.08, 0.08)
    scene.world.use_nodes = True
    background = scene.world.node_tree.nodes.get("Background") if scene.world.node_tree else None
    if background is not None:
        background.inputs["Color"].default_value = (0.08, 0.08, 0.08, 1.0)
        background.inputs["Strength"].default_value = 0.45
    scene["mpe_blender_director_job_id"] = job["job_id"]
    scene["mpe_blender_director_fixture"] = "synthetic placeholders; not canon"
    return camera_objects


def _configure_pass_nodes(job: dict[str, Any], run_root: Path) -> dict[str, Any]:
    scene = bpy.context.scene
    view_layer = bpy.context.view_layer
    view_layer.use_pass_z = True
    if "NORMAL" in job["render"]["passes"]:
        view_layer.use_pass_normal = True
    scene.use_nodes = True
    # Blender 5.3 keeps the compositor tree on compositing_node_group while
    # older supported releases exposed it as scene.node_tree.
    tree = getattr(scene, "node_tree", None) or getattr(scene, "compositing_node_group", None)
    if tree is None:
        tree = bpy.data.node_groups.new("DirectorCompositor", "CompositorNodeTree")
        scene.compositing_node_group = tree
    for existing_node in list(tree.nodes):
        tree.nodes.remove(existing_node)
    render_layers = tree.nodes.new("CompositorNodeRLayers")
    output_nodes: dict[str, Any] = {}

    def output_node(pass_name: str, slot_prefix: str, color_mode: str) -> Any:
        node = tree.nodes.new("CompositorNodeOutputFile")
        node.name = f"Director_{pass_name}_EXR"
        node.label = f"Director {pass_name} (float OpenEXR)"
        node.base_path = str(run_root / "frames" / pass_name.lower())
        node.format.file_format = "OPEN_EXR"
        node.format.color_depth = "32"
        node.format.color_mode = color_mode
        node.file_slots[0].path = slot_prefix
        return node

    depth_socket = render_layers.outputs.get("Depth")
    if depth_socket is None:
        depth_socket = render_layers.outputs.get("Z")
    if depth_socket is None:
        raise RuntimeError("Blender compositor Render Layers node has no Depth/Z output; cannot produce the required depth pass")
    depth_node = output_node("DEPTH", "depth_", "BW")
    tree.links.new(depth_socket, depth_node.inputs[0])
    output_nodes["DEPTH"] = depth_node
    if "NORMAL" in job["render"]["passes"]:
        normal_socket = render_layers.outputs.get("Normal")
        if normal_socket is None:
            raise RuntimeError("Normal was requested but the compositor Render Layers node has no Normal output")
        normal_node = output_node("NORMAL", "normal_", "RGB")
        tree.links.new(normal_socket, normal_node.inputs[0])
        output_nodes["NORMAL"] = normal_node
    return output_nodes


def _expected_output_path(run_root: Path, pass_name: str, frame: int) -> Path:
    if pass_name == "RGB":
        return run_root / "frames" / "rgb" / f"frame_{frame:06d}.png"
    return run_root / "frames" / pass_name.lower() / f"frame_{frame:06d}.exr"


def _find_pass_file(stage: Path, pass_name: str) -> Path:
    if pass_name == "RGB":
        candidates = sorted(stage.glob("rgb_*.png"))
    else:
        candidates = sorted(stage.glob(f"{pass_name.lower()}_*.exr"))
    if len(candidates) != 1:
        raise RuntimeError(f"expected exactly one staged {pass_name} file, found {len(candidates)}")
    return candidates[0]


def _render_frame(job: dict[str, Any], run_root: Path, frame: int, cameras: dict[str, Any], output_nodes: dict[str, Any]) -> tuple[dict[str, dict[str, Any]], float]:
    scene = bpy.context.scene
    camera_id = camera_for_frame(job, frame)
    scene.camera = cameras[camera_id]
    scene.frame_set(frame)
    stage = run_root / ".staging" / f"frame_{frame:06d}"
    if stage.exists():
        shutil.rmtree(stage)
    stage.mkdir(parents=True, exist_ok=True)
    for node in output_nodes.values():
        node.base_path = str(stage)
    scene.render.filepath = str(stage / f"rgb_{frame:06d}")
    render_started = time.perf_counter()
    result = bpy.ops.render.render(write_still=True)
    render_seconds = time.perf_counter() - render_started
    if "FINISHED" not in result:
        raise RuntimeError(f"Blender render did not finish frame {frame}: {result}")

    outputs: dict[str, dict[str, Any]] = {}
    for pass_name in job["render"]["passes"]:
        staged = _find_pass_file(stage, pass_name)
        if pass_name == "RGB":
            dimensions = png_dimensions(staged)
            if dimensions != (job["render"]["width"], job["render"]["height"]):
                raise RuntimeError(f"RGB frame {frame} has dimensions {dimensions}, expected {(job['render']['width'], job['render']['height'])}")
        elif not is_openexr(staged):
            raise RuntimeError(f"{pass_name} frame {frame} has no OpenEXR signature")
        destination = _expected_output_path(run_root, pass_name, frame)
        destination.parent.mkdir(parents=True, exist_ok=True)
        os.replace(staged, destination)
        outputs[pass_name.lower()] = file_record(run_root, destination)
    shutil.rmtree(stage, ignore_errors=True)
    if not positive_finite_number(render_seconds):
        raise RuntimeError(f"Blender returned an invalid render duration for frame {frame}")
    return outputs, render_seconds


def _camera_frame_records(job: dict[str, Any], manifest: dict[str, Any]) -> dict[int, dict[str, Any]]:
    return {item["frame"]: item for item in manifest["frames"]}


def run(job_path: Path, run_root: Path, diagnostics_path: Path | None, allow_production: bool, fresh: bool) -> int:
    job_bytes = job_path.read_bytes()
    job = json.loads(job_bytes.decode("utf-8"))
    errors = validate_job(job, allow_production=allow_production, base_dir=job_path.resolve().parent)
    if errors:
        raise ValueError("job preflight failed: " + "; ".join(errors))
    run_root = run_root.resolve()
    run_root.mkdir(parents=True, exist_ok=True)
    job_sha = hashlib.sha256(job_bytes).hexdigest()
    manifest_path = run_root / "render_manifest.json"
    diag = _load_diagnostics(diagnostics_path)
    if fresh and manifest_path.exists():
        raise RuntimeError("--fresh requested but render_manifest.json already exists")

    if manifest_path.exists():
        prior = json.loads(manifest_path.read_text(encoding="utf-8"))
        _validate_resume(job, prior, job_sha, manifest_path)
        manifest = prior
        frame_map = _camera_frame_records(job, manifest)
    else:
        import uuid
        manifest = _new_manifest(job, job_sha, diag, f"{job['job_id']}-{uuid.uuid4().hex[:12]}")
        frame_map = _camera_frame_records(job, manifest)
        _atomic_save_manifest(manifest_path, manifest)

    # Do not trust a COMPLETE manifest without rechecking every file/hash.
    rerender_required = False
    for frame in expected_frames(job):
        record = frame_map[frame]
        if not _reuse_complete_frame(run_root, record, job):
            rerender_required = True
            record["state"] = "PENDING"
            record["outputs"] = {}
            record.pop("render_seconds", None)
            record.pop("error", None)
    if rerender_required:
        manifest.pop("video", None)
    manifest["state"] = "RUNNING"
    _atomic_save_manifest(manifest_path, manifest)

    try:
        cameras = _build_room_and_characters(job)
        output_nodes = _configure_pass_nodes(job, run_root)
        # Store portable output-node paths relative to the saved .blend.
        for pass_name, node in output_nodes.items():
            node.base_path = f"//frames/{pass_name.lower()}"
        bpy.context.scene.camera = cameras[camera_for_frame(job, job["timeline"]["frame_start"])]
        bpy.context.scene.frame_set(job["timeline"]["frame_start"])
        blend_path = run_root / "scene.blend"
        bpy.ops.wm.save_as_mainfile(filepath=str(blend_path), check_existing=False)
        manifest["scene_file"] = file_record(run_root, blend_path)
        _atomic_save_manifest(manifest_path, manifest)
    except KeyboardInterrupt:
        manifest["state"] = "PAUSED"
        manifest["errors"].append("interrupted during scene setup")
        _atomic_save_manifest(manifest_path, manifest)
        print("INTERRUPTED: scene setup stopped; partial run can be retried")
        return 130
    except Exception as exc:
        manifest["state"] = "FAILED"
        manifest["errors"].append(f"scene setup: {str(exc)[:1800]}")
        _atomic_save_manifest(manifest_path, manifest)
        raise

    try:
        for frame in expected_frames(job):
            record = frame_map[frame]
            if _reuse_complete_frame(run_root, record, job):
                print(f"SKIP verified frame {frame}")
                continue
            record["state"] = "RENDERING"
            record["outputs"] = {}
            record.pop("render_seconds", None)
            record.pop("error", None)
            _atomic_save_manifest(manifest_path, manifest)
            try:
                outputs, render_seconds = _render_frame(job, run_root, frame, cameras, output_nodes)
                record["outputs"] = outputs
                record["render_seconds"] = render_seconds
                record["state"] = "COMPLETE"
                _atomic_save_manifest(manifest_path, manifest)
                print(f"COMPLETE frame {frame}")
            except Exception as exc:
                record["state"] = "FAILED"
                record["error"] = str(exc)[:2000]
                manifest["errors"].append(f"frame {frame}: {str(exc)[:1800]}")
                manifest["state"] = "FAILED"
                _atomic_save_manifest(manifest_path, manifest)
                raise
        manifest["state"] = "COMPLETE" if all(item["state"] == "COMPLETE" for item in manifest["frames"]) else "PAUSED"
        _atomic_save_manifest(manifest_path, manifest)
        return 0 if manifest["state"] == "COMPLETE" else 5
    except KeyboardInterrupt:
        for item in manifest["frames"]:
            if item["state"] == "RENDERING":
                item["state"] = "PENDING"
                item["outputs"] = {}
        manifest["state"] = "PAUSED"
        _atomic_save_manifest(manifest_path, manifest)
        print("INTERRUPTED: partial frames remain resumable; inspect render_manifest.json")
        return 130


def main() -> int:
    args = _arguments()
    try:
        return run(args.job, args.run_root, args.diagnostics, args.allow_production, args.fresh)
    except Exception as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        traceback.print_exc(file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
