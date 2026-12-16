from __future__ import annotations

import json
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

from camera_library import CAMERA_NAMES, check_clearance, sample_path, validate_preset  # noqa: E402
from motion_library import BONES, MOTION_NAMES, pose_for_motion, sequence_frames, validate_request  # noqa: E402


class MotionCameraRigTests(unittest.TestCase):
    def test_motion_library_contains_all_requested_names(self):
        data = json.loads((ROOT / "examples/MOTION_LIBRARY.json").read_text(encoding="utf-8"))
        self.assertEqual({item["name"] for item in data["motions"]}, set(MOTION_NAMES))
        for name in MOTION_NAMES:
            request = validate_request(name, speed=1.2, amplitude=0.8)
            self.assertEqual(request["name"], name)
            self.assertEqual(set(pose_for_motion(name, 0.5)["bones"]), set(BONES))

    def test_sequence_frames_are_ordered_and_parameterized(self):
        frames = sequence_frames([{"name": "idle", "duration": 0.5, "amplitude": 0.5}, {"name": "walk", "duration": 0.5}], 16)
        self.assertEqual(frames[0]["frame"], 1)
        self.assertEqual(frames[-1]["frame"], len(frames))
        self.assertEqual(frames[-1]["motion"], "walk")

    def test_camera_library_contains_all_requested_presets(self):
        data = json.loads((ROOT / "examples/CAMERA_LIBRARY.json").read_text(encoding="utf-8"))
        self.assertEqual({item["name"] for item in data["presets"]}, set(CAMERA_NAMES))
        for name in CAMERA_NAMES:
            value = validate_preset(name)
            sample = sample_path(name, 0.5)
            self.assertEqual(value["name"], name)
            self.assertEqual(len(sample["location"]), 3)
            self.assertEqual(check_clearance(name), [])

    def test_invalid_parameters_fail_closed(self):
        with self.assertRaises(ValueError):
            validate_request("walk", duration=0)
        with self.assertRaises(ValueError):
            validate_preset("close_up", focal_length=500)
        with self.assertRaises(ValueError):
            pose_for_motion("not-a-motion", 0.5)


if __name__ == "__main__":
    unittest.main()
