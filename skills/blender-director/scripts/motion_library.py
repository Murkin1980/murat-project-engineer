"""Neutral procedural motion library for the synthetic Blender Director rig."""
from __future__ import annotations

import math
from typing import Any

MOTION_NAMES = (
    "idle", "walk", "run", "turn_left", "turn_right", "sit_down",
    "stand_up", "look_at", "talk_gesture", "reach", "point", "head_nod",
    "head_shake",
)

DEFAULTS: dict[str, dict[str, float]] = {
    name: {"speed": 1.0, "duration": 0.75, "direction": 0.0, "amplitude": 1.0, "transition": 0.12}
    for name in MOTION_NAMES
}

BONES = (
    "root", "spine", "neck", "head", "upper_arm.L", "forearm.L", "hand.L",
    "upper_arm.R", "forearm.R", "hand.R", "thigh.L", "shin.L", "foot.L",
    "thigh.R", "shin.R", "foot.R",
)


def validate_request(name: str, **params: float) -> dict[str, float | str]:
    if name not in MOTION_NAMES:
        raise ValueError(f"unknown motion: {name}")
    result: dict[str, float | str] = {"name": name, **DEFAULTS[name]}
    for key in ("speed", "duration", "direction", "amplitude", "transition"):
        if key in params:
            value = float(params[key])
            if key in {"speed", "duration"} and value <= 0:
                raise ValueError(f"{key} must be positive")
            if key in {"amplitude", "transition"} and value < 0:
                raise ValueError(f"{key} must be non-negative")
            result[key] = value
    return result


def _zero() -> dict[str, list[float]]:
    return {bone: [0.0, 0.0, 0.0] for bone in BONES}


def pose_for_motion(name: str, phase: float, *, amplitude: float = 1.0, direction: float = 0.0) -> dict[str, Any]:
    """Return deterministic Euler offsets and root translation for a normalized phase."""
    if name not in MOTION_NAMES:
        raise ValueError(f"unknown motion: {name}")
    p = max(0.0, min(1.0, float(phase)))
    wave = math.sin(p * math.tau)
    half = math.sin(p * math.tau + math.pi / 2)
    a = float(amplitude)
    pose = _zero()
    pose["spine"][2] = 0.05 * a * wave
    pose["head"][1] = 0.03 * a * half
    if name in {"walk", "run"}:
        stride = (0.42 if name == "walk" else 0.68) * a
        arm = 0.28 * a if name == "walk" else 0.52 * a
        pose["thigh.L"][0] = stride * wave
        pose["thigh.R"][0] = -stride * wave
        pose["shin.L"][0] = max(0.0, -stride * wave) * 0.55
        pose["shin.R"][0] = max(0.0, stride * wave) * 0.55
        pose["upper_arm.L"][0] = arm * wave
        pose["upper_arm.R"][0] = -arm * wave
        pose["root"][1] = (0.08 if name == "run" else 0.035) * half * a
    elif name in {"turn_left", "turn_right"}:
        sign = 1.0 if name == "turn_left" else -1.0
        pose["root"][2] = sign * math.radians(70.0) * p * a
        pose["head"][2] = sign * math.radians(12.0) * wave * a
    elif name == "sit_down":
        bend = math.sin(p * math.pi) * a
        pose["thigh.L"][0] = -0.95 * bend
        pose["thigh.R"][0] = -0.95 * bend
        pose["shin.L"][0] = 0.7 * bend
        pose["shin.R"][0] = 0.7 * bend
        pose["spine"][0] = 0.18 * bend
        pose["root"][2] = -0.28 * bend
    elif name == "stand_up":
        bend = (1.0 - math.sin(p * math.pi)) * a
        pose["thigh.L"][0] = -0.95 * bend
        pose["thigh.R"][0] = -0.95 * bend
        pose["shin.L"][0] = 0.7 * bend
        pose["shin.R"][0] = 0.7 * bend
        pose["root"][2] = -0.28 * bend
    elif name == "look_at":
        pose["neck"][1] = math.radians(22.0) * wave * a
        pose["head"][1] = math.radians(30.0) * wave * a
    elif name == "talk_gesture":
        pose["upper_arm.L"][0] = -0.35 * half * a
        pose["upper_arm.R"][0] = 0.35 * half * a
        pose["forearm.L"][2] = 0.18 * wave * a
        pose["forearm.R"][2] = -0.18 * wave * a
        pose["head"][0] = 0.08 * wave * a
    elif name == "reach":
        pose["upper_arm.R"][0] = -0.75 * a
        pose["forearm.R"][0] = -0.4 * a * p
        pose["hand.R"][1] = 0.18 * a
    elif name == "point":
        pose["upper_arm.R"][0] = -0.65 * a
        pose["upper_arm.R"][2] = -0.2 * a
        pose["forearm.R"][0] = -0.25 * a
        pose["hand.R"][1] = 0.12 * a
    elif name == "head_nod":
        pose["neck"][0] = math.radians(15.0) * wave * a
        pose["head"][0] = math.radians(24.0) * wave * a
    elif name == "head_shake":
        pose["neck"][2] = math.radians(18.0) * wave * a
        pose["head"][2] = math.radians(28.0) * wave * a
    pose["root"][2] += math.radians(direction) * 0.0
    return {"bones": pose, "root_translation": [0.0, 0.0, pose["root"][2]]}


def sequence_frames(sequence: list[dict[str, Any]], fps: int, frame_start: int = 1) -> list[dict[str, Any]]:
    if fps <= 0:
        raise ValueError("fps must be positive")
    frames: list[dict[str, Any]] = []
    frame = frame_start
    for item in sequence:
        request = validate_request(item["name"], **{k: item[k] for k in ("speed", "duration", "direction", "amplitude", "transition") if k in item})
        count = max(2, round(float(request["duration"]) * fps))
        for index in range(count):
            phase = index / (count - 1)
            frames.append({"frame": frame, "motion": item["name"], "phase": phase, "pose": pose_for_motion(item["name"], phase, amplitude=float(request["amplitude"]), direction=float(request["direction"]))})
            frame += 1
    return frames
