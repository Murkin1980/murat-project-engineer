from __future__ import annotations

import hashlib
import json
import struct
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

from manifest_utils import OPENEXR_MAGIC, PNG_SIGNATURE, file_record  # noqa: E402
from manifest_utils import beats_for_frame, camera_for_frame, expected_frames  # noqa: E402
from validate_manifest import validate_run  # noqa: E402


def png_header_stub(width: int, height: int) -> bytes:
    # Header-only test fixture; intentionally not presented as a decodable PNG image.
    return PNG_SIGNATURE + struct.pack(">I", 13) + b"IHDR" + struct.pack(">II", width, height)


def make_complete_fixture(run_root: Path) -> tuple[dict, dict, str]:
    job_path = ROOT / "examples/smoke_job.json"
    job_bytes = job_path.read_bytes()
    job = json.loads(job_bytes)
    manifest = json.loads((ROOT / "examples/manifest_prepared_fixture.json").read_text(encoding="utf-8"))
    manifest["state"] = "COMPLETE"
    scene_file = run_root / "scene.blend"
    scene_file.write_bytes(b"fixture-only-scene-file")
    manifest["scene_file"] = file_record(run_root, scene_file)
    for frame_record in manifest["frames"]:
        frame = frame_record["frame"]
        rgb = run_root / "frames" / "rgb" / f"frame_{frame:06d}.png"
        depth = run_root / "frames" / "depth" / f"frame_{frame:06d}.exr"
        rgb.parent.mkdir(parents=True, exist_ok=True)
        depth.parent.mkdir(parents=True, exist_ok=True)
        rgb.write_bytes(png_header_stub(job["render"]["width"], job["render"]["height"]))
        depth.write_bytes(OPENEXR_MAGIC + b"fixture-only-header-stub")
        frame_record["state"] = "COMPLETE"
        frame_record["render_seconds"] = 0.125  # synthetic unit-test fixture value; never an economics result
        frame_record["outputs"] = {
            "rgb": file_record(run_root, rgb),
            "depth": file_record(run_root, depth),
        }
    return job, manifest, hashlib.sha256(job_bytes).hexdigest()


class ResumeAndManifestTests(unittest.TestCase):
    def test_complete_fixture_checks_frame_coverage_hash_and_containment(self):
        with tempfile.TemporaryDirectory() as temporary:
            run_root = Path(temporary)
            job, manifest, job_hash = make_complete_fixture(run_root)
            errors = validate_run(
                job,
                manifest,
                run_root,
                expected_job_sha256=job_hash,
                job_base_dir=ROOT / "examples",
            )
            self.assertEqual(errors, [])

    def test_render_time_must_be_positive_finite_number_not_bool(self):
        for elapsed in (True, 10 ** 10000):
            with self.subTest(elapsed_type=type(elapsed).__name__):
                with tempfile.TemporaryDirectory() as temporary:
                    run_root = Path(temporary)
                    job, manifest, job_hash = make_complete_fixture(run_root)
                    manifest["frames"][0]["render_seconds"] = elapsed
                    errors = validate_run(job, manifest, run_root, expected_job_sha256=job_hash, job_base_dir=ROOT / "examples")
                    self.assertTrue(any("render_seconds must be" in item for item in errors))

    def test_tampered_frame_is_not_resume_safe(self):
        with tempfile.TemporaryDirectory() as temporary:
            run_root = Path(temporary)
            job, manifest, job_hash = make_complete_fixture(run_root)
            depth_path = run_root / manifest["frames"][0]["outputs"]["depth"]["relative_path"]
            original = depth_path.read_bytes()
            depth_path.write_bytes(original[:-1] + bytes([original[-1] ^ 1]))
            errors = validate_run(job, manifest, run_root, expected_job_sha256=job_hash, job_base_dir=ROOT / "examples")
            self.assertTrue(any("SHA-256 mismatch" in item for item in errors))

    def test_path_traversal_is_rejected(self):
        with tempfile.TemporaryDirectory() as temporary:
            run_root = Path(temporary)
            job, manifest, job_hash = make_complete_fixture(run_root)
            manifest["frames"][0]["outputs"]["depth"]["relative_path"] = "../../outside.exr"
            errors = validate_run(job, manifest, run_root, expected_job_sha256=job_hash, job_base_dir=ROOT / "examples")
            self.assertTrue(any("path does not match" in item for item in errors))

    def test_stale_job_hash_blocks_resume(self):
        with tempfile.TemporaryDirectory() as temporary:
            run_root = Path(temporary)
            job, manifest, _ = make_complete_fixture(run_root)
            errors = validate_run(job, manifest, run_root, expected_job_sha256="0" * 64, job_base_dir=ROOT / "examples")
            self.assertTrue(any("job_sha256" in item for item in errors))

    def test_preview_can_pass_frame_qa_before_mp4_then_require_video_after(self):
        job = json.loads((ROOT / "examples/preview_job.json").read_text(encoding="utf-8"))
        manifest = json.loads((ROOT / "examples/manifest_prepared_fixture.json").read_text(encoding="utf-8"))
        manifest["profile"] = "PREVIEW"
        manifest["job_id"] = job["job_id"]
        manifest["render"] = {
            "width": job["render"]["width"],
            "height": job["render"]["height"],
            "fps": job["timeline"]["fps"],
            "frame_start": job["timeline"]["frame_start"],
            "frame_end": job["timeline"]["frame_end"],
            "passes": job["render"]["passes"],
        }
        manifest["frames"] = [
            {
                "frame": frame,
                "state": "PENDING",
                "camera_id": camera_for_frame(job, frame),
                "beat_ids": beats_for_frame(job, frame),
                "outputs": {},
            }
            for frame in expected_frames(job)
        ]
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            self.assertEqual(validate_run(job, manifest, root, require_complete=False), [])
            errors = validate_run(job, manifest, root, require_complete=False, require_video=True)
            self.assertTrue(any("requires assembled MP4" in item for item in errors))

    def test_malformed_state_and_frame_numbers_are_reported_not_raised(self):
        with tempfile.TemporaryDirectory() as temporary:
            run_root = Path(temporary)
            job = json.loads((ROOT / "examples/smoke_job.json").read_text(encoding="utf-8"))
            manifest = json.loads((ROOT / "examples/manifest_prepared_fixture.json").read_text(encoding="utf-8"))
            manifest["state"] = []
            manifest["frames"][0]["frame"] = []
            errors = validate_run(job, manifest, run_root, require_complete=False)
            self.assertTrue(any("manifest state is invalid" in item for item in errors))
            self.assertTrue(any("integer frame numbers" in item for item in errors))

    def test_prepared_run_is_inspectable_but_not_complete(self):
        with tempfile.TemporaryDirectory() as temporary:
            run_root = Path(temporary)
            job = json.loads((ROOT / "examples/smoke_job.json").read_text(encoding="utf-8"))
            manifest = json.loads((ROOT / "examples/manifest_prepared_fixture.json").read_text(encoding="utf-8"))
            errors = validate_run(
                job,
                manifest,
                run_root,
                require_complete=False,
                expected_job_sha256=manifest["job_sha256"],
                job_base_dir=ROOT / "examples",
            )
            self.assertEqual(errors, [])
            errors = validate_run(job, manifest, run_root, expected_job_sha256=manifest["job_sha256"], job_base_dir=ROOT / "examples")
            self.assertTrue(any("not COMPLETE" in item for item in errors))


if __name__ == "__main__":
    unittest.main()
