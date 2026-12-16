from __future__ import annotations

import sys
import unittest
from pathlib import Path
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

import diagnose  # noqa: E402


class DiagnosticsTests(unittest.TestCase):
    def test_missing_binary_is_reported_without_install_attempt(self):
        result = diagnose._version(None, "Blender")
        self.assertFalse(result["available"])
        self.assertIsNone(result["version"])
        self.assertIn("not found", result["error"])

    def test_report_never_turns_unknown_vram_into_zero(self):
        with patch.object(diagnose, "_nvidia_gpus", return_value=[]), patch.object(diagnose, "_windows_gpu_estimate", return_value=[]):
            report = diagnose._gpu_report()
        self.assertEqual(report["detection_method"], "UNAVAILABLE")
        self.assertEqual(report["gpus"], [])
        self.assertIn("unknown, not zero", report["warning"])

    def test_inspect_is_a_read_only_summary_and_reports_missing_tools(self):
        with patch.object(diagnose, "_version", side_effect=[
            {"available": False, "version": None, "error": "missing Blender"},
            {"available": False, "version": None, "error": "missing ffmpeg"},
        ]), patch.object(diagnose, "_gpu_report", return_value={"detection_method": "UNAVAILABLE", "gpus": [], "warning": "unknown"}):
            report = diagnose.inspect(blender_path=None, ffmpeg_path=None)
        self.assertFalse(report["requirements_met"])
        self.assertIsInstance(report["cpu_logical_count"], (int, type(None)))
        self.assertIsInstance(report["ram_total_mb"], (int, type(None)))
        self.assertFalse(report["blender"]["available"])
        self.assertFalse(report["ffmpeg"]["available"])


if __name__ == "__main__":
    unittest.main()
