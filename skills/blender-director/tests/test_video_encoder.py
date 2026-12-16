from __future__ import annotations

import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

from assemble_video import build_ffmpeg_argv, encoded_frame_count  # noqa: E402
from manifest_utils import beats_for_frame, camera_for_frame, safe_relative_path  # noqa: E402


class VideoCommandTests(unittest.TestCase):
    def test_encoder_uses_argument_list_and_explicit_h264_mp4_settings(self):
        argv = build_ffmpeg_argv(
            r"C:\Program Files\ffmpeg\bin\ffmpeg.exe",
            "C:/user output/frames/rgb/frame_%06d.png",
            1,
            160,
            16,
            "C:/user output/video/preview.tmp.mp4",
        )
        self.assertEqual(argv[0], r"C:\Program Files\ffmpeg\bin\ffmpeg.exe")
        self.assertIn("C:/user output/frames/rgb/frame_%06d.png", argv)
        self.assertIn("libx264", argv)
        self.assertIn("yuv420p", argv)
        self.assertIn("-nostdin", argv)
        self.assertIn("-xerror", argv)
        self.assertIn("-progress", argv)
        self.assertNotIn("shell", argv)

    def test_progress_parser_requires_final_encoded_frame_count(self):
        output = "frame=   1\nfps=1.0\nprogress=continue\nframe= 160\nfps=16.0\nprogress=end\n"
        self.assertEqual(encoded_frame_count(output), 160)
        self.assertIsNone(encoded_frame_count("progress=end\n"))

    def test_relative_manifest_paths_reject_traversal_and_windows_absolute(self):
        with self.assertRaises(ValueError):
            safe_relative_path(Path("/tmp/run"), "../../outside.exr")
        with self.assertRaises(ValueError):
            safe_relative_path(Path("/tmp/run"), "C:/outside.exr")
        with self.assertRaises(ValueError):
            safe_relative_path(Path("/tmp/run"), r"frames\rgb\frame.png")
        with self.assertRaises(ValueError):
            safe_relative_path(Path("/tmp/run"), "frames:stream")
        with self.assertRaises(ValueError):
            safe_relative_path(Path("/tmp/run"), "frames/CON/output.png")


if __name__ == "__main__":
    unittest.main()
