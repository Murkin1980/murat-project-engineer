"""Reusable camera preset metadata and deterministic trajectory sampling."""
from __future__ import annotations

import math
from typing import Any

CAMERA_NAMES = (
    "establishing_shot", "wide_shot", "medium_shot", "close_up", "extreme_close_up",
    "over_the_shoulder", "shot_reverse_shot", "tracking", "dolly_in", "dolly_out",
    "orbit", "pan", "tilt", "static",
)

PRESETS: dict[str, dict[str, Any]] = {
    "establishing_shot": {"focal_length": 28, "height": 5.5, "distance": 11.0, "trajectory": "static"},
    "wide_shot": {"focal_length": 35, "height": 3.8, "distance": 8.0, "trajectory": "static"},
    "medium_shot": {"focal_length": 50, "height": 2.8, "distance": 5.2, "trajectory": "static"},
    "close_up": {"focal_length": 75, "height": 2.65, "distance": 3.0, "trajectory": "static"},
    "extreme_close_up": {"focal_length": 100, "height": 2.75, "distance": 1.8, "trajectory": "static"},
    "over_the_shoulder": {"focal_length": 55, "height": 2.8, "distance": 4.0, "trajectory": "static"},
    "shot_reverse_shot": {"focal_length": 60, "height": 2.7, "distance": 4.5, "trajectory": "reverse"},
    "tracking": {"focal_length": 45, "height": 2.9, "distance": 6.0, "trajectory": "tracking"},
    "dolly_in": {"focal_length": 50, "height": 2.8, "distance": 7.0, "trajectory": "dolly_in"},
    "dolly_out": {"focal_length": 50, "height": 2.8, "distance": 3.0, "trajectory": "dolly_out"},
    "orbit": {"focal_length": 50, "height": 3.1, "distance": 6.0, "trajectory": "orbit"},
    "pan": {"focal_length": 45, "height": 3.0, "distance": 6.0, "trajectory": "pan"},
    "tilt": {"focal_length": 45, "height": 3.0, "distance": 6.0, "trajectory": "tilt"},
    "static": {"focal_length": 50, "height": 3.0, "distance": 6.0, "trajectory": "static"},
}


def validate_preset(name: str, **overrides: Any) -> dict[str, Any]:
    if name not in CAMERA_NAMES:
        raise ValueError(f"unknown camera preset: {name}")
    value = dict(PRESETS[name])
    value.update(overrides)
    if not 18 <= float(value["focal_length"]) <= 200:
        raise ValueError("focal_length must be between 18 and 200mm")
    if float(value["height"]) <= 0 or float(value["distance"]) <= 0:
        raise ValueError("camera height and distance must be positive")
    value.update({"name": name, "easing": value.get("easing", "smoothstep"), "depth_of_field": bool(value.get("depth_of_field", False))})
    return value


def sample_path(name: str, phase: float, *, target: tuple[float, float, float] = (0.0, 0.0, 1.8), direction: float = 0.0) -> dict[str, Any]:
    preset = validate_preset(name)
    p = max(0.0, min(1.0, float(phase)))
    eased = p * p * (3.0 - 2.0 * p)
    tx, ty, tz = target
    distance = float(preset["distance"])
    height = float(preset["height"])
    trajectory = preset["trajectory"]
    if trajectory == "orbit":
        angle = math.radians(-55.0 + 110.0 * eased + direction)
        location = (tx + distance * math.sin(angle), ty - distance * math.cos(angle), height)
    elif trajectory == "tracking":
        location = (tx - distance + 2.0 * eased, ty - distance * 0.65, height)
    elif trajectory == "dolly_in":
        d = distance - 3.0 * eased
        location = (tx, ty - max(1.5, d), height)
    elif trajectory == "dolly_out":
        d = distance + 3.0 * eased
        location = (tx, ty - d, height)
    elif trajectory == "reverse":
        location = (tx, ty + distance, height)
    elif trajectory == "pan":
        location = (tx, ty - distance, height)
        target = (tx + 1.6 * (eased - 0.5), ty, tz)
    elif trajectory == "tilt":
        location = (tx, ty - distance, height)
        target = (tx, ty, tz + 1.0 * (eased - 0.5))
    else:
        location = (tx, ty - distance, height)
    return {"location": [round(x, 6) for x in location], "target": [round(x, 6) for x in target], "focal_length": preset["focal_length"], "easing": preset["easing"]}


def check_clearance(name: str, samples: int = 17) -> list[str]:
    errors: list[str] = []
    for index in range(samples):
        point = sample_path(name, index / (samples - 1))
        x, y, z = point["location"]
        if z <= 0.25 or abs(x) > 14 or abs(y) > 14:
            errors.append(f"{name} sample {index} leaves the synthetic room envelope")
        if math.dist(point["location"], point["target"]) < 0.75:
            errors.append(f"{name} sample {index} intersects the target clearance sphere")
    return errors
