from __future__ import annotations

import hashlib
import json
import sys
import tempfile
import unittest
from datetime import datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

from validate_job import validate_job  # noqa: E402


class ContractFixtureTests(unittest.TestCase):
    def load(self, relative: str):
        return json.loads((ROOT / relative).read_text(encoding="utf-8"))

    def test_all_json_schema_files_parse_as_json(self):
        schemas = list((ROOT / "schemas").glob("*.schema.json"))
        self.assertEqual({p.name for p in schemas}, {
            "job.schema.json", "run_manifest.schema.json", "handoff.schema.json",
            "motion_library.schema.json", "camera_library.schema.json", "rig_demo.schema.json",
        })
        for path in schemas:
            with self.subTest(schema=path.name):
                schema = json.loads(path.read_text(encoding="utf-8"))
                self.assertEqual(schema["$schema"], "https://json-schema.org/draft/2020-12/schema")

    def test_smoke_and_preview_jobs_pass_semantic_preflight(self):
        for name in ("smoke_job.json", "preview_job.json"):
            with self.subTest(job=name):
                errors = validate_job(self.load(f"examples/{name}"))
                self.assertEqual(errors, [])

    def test_smoke_rejects_mp4_and_unsafe_output_path(self):
        job = self.load("examples/smoke_job.json")
        job["output"]["mp4_preview"] = True
        job["output"]["root"] = "runs/../../escape"
        errors = validate_job(job)
        self.assertTrue(any("SMOKE is frame-only" in item for item in errors))
        self.assertTrue(any("safe relative path" in item for item in errors))

    def test_malformed_frame_start_is_reported_without_type_error(self):
        job = self.load("examples/smoke_job.json")
        job["timeline"]["frame_start"] = [1]
        errors = validate_job(job)
        self.assertTrue(any("frame_start must be 1" in item for item in errors))

    def test_windows_reserved_or_special_output_paths_are_rejected(self):
        for output_root in ("CON", "frames/NUL.png", "frames:stream", "trailing."):
            with self.subTest(output_root=output_root):
                job = self.load("examples/smoke_job.json")
                job["output"]["root"] = output_root
                errors = validate_job(job)
                self.assertTrue(any("safe relative path" in item for item in errors))

    def test_camera_cut_gap_is_rejected(self):
        job = self.load("examples/preview_job.json")
        job["scene"]["camera_cuts"][1]["start_frame"] = 55
        errors = validate_job(job)
        self.assertTrue(any("contiguous" in item for item in errors))

    def test_camera_cut_requires_a_beat_reference(self):
        job = self.load("examples/preview_job.json")
        job["scene"]["camera_cuts"][0]["beat_ids"] = []
        errors = validate_job(job)
        self.assertTrue(any("beat_ids must contain" in item for item in errors))

    def test_frame_end_must_match_duration_and_rate(self):
        job = self.load("examples/preview_job.json")
        job["timeline"]["frame_end"] = 159
        errors = validate_job(job)
        self.assertTrue(any("frame_end must equal 160" in item for item in errors))

    def test_production_locked_fixture_is_rejected_by_semantic_preflight(self):
        job = self.load("examples/production_locked.json")
        errors = validate_job(job)
        self.assertTrue(any("production_gate.enabled must be true" in item for item in errors))
        self.assertTrue(any("explicit launcher opt-in" in item for item in errors))

    def test_production_requires_approval_launcher_switch_and_real_hash_target(self):
        job = self.load("examples/production_locked.json")
        errors = validate_job(job)
        self.assertTrue(any("production_gate.enabled must be true" in item for item in errors))
        self.assertTrue(any("explicit launcher opt-in" in item for item in errors))

        job["production_gate"] = {
            "enabled": True,
            "approval_id": "UNIT-TEST-NOT-A-REAL-APPROVAL",
            "benchmark_ref": "benchmark-not-created.json",
            "benchmark_sha256": "0" * 64
        }
        errors = validate_job(job, allow_production=True, base_dir=ROOT / "examples")
        self.assertTrue(any("benchmark report file does not exist" in item for item in errors))

    def test_production_benchmark_must_be_json_and_match_its_sha256(self):
        job = self.load("examples/production_locked.json")
        with tempfile.TemporaryDirectory() as temporary:
            base = Path(temporary)
            report = base / "benchmark.json"
            report.write_text('{"profile":"PREVIEW","observed":true}\n', encoding="utf-8")
            raw = report.read_bytes()
            job["production_gate"] = {
                "enabled": True,
                "approval_id": "UNIT-TEST-ONLY",
                "benchmark_ref": "benchmark.json",
                "benchmark_sha256": hashlib.sha256(raw).hexdigest(),
            }
            self.assertEqual(validate_job(job, allow_production=True, base_dir=base), [])
            report.write_text("not-json", encoding="utf-8")
            job["production_gate"]["benchmark_sha256"] = hashlib.sha256(report.read_bytes()).hexdigest()
            errors = validate_job(job, allow_production=True, base_dir=base)
            self.assertTrue(any("valid UTF-8 JSON" in item for item in errors))

    def test_prepared_manifest_does_not_fabricate_hardware_measurements(self):
        manifest = self.load("examples/manifest_prepared_fixture.json")
        self.assertEqual(manifest["state"], "PREPARED")
        job_hash = hashlib.sha256((ROOT / "examples/smoke_job.json").read_bytes()).hexdigest()
        self.assertEqual(manifest["job_sha256"], job_hash)
        self.assertIsNone(manifest["host"]["cpu_logical_count"])
        self.assertIsNone(manifest["host"]["ram_total_mb"])
        self.assertTrue(all(frame["state"] == "PENDING" for frame in manifest["frames"]))
        for field in ("created_utc", "updated_utc"):
            timestamp = datetime.fromisoformat(manifest[field].replace("Z", "+00:00"))
            self.assertIsNotNone(timestamp.tzinfo)

    def test_proposed_handoff_hash_matches_synthetic_job_and_has_no_outputs(self):
        handoff = self.load("examples/handoff_proposed_fixture.json")
        job_bytes = (ROOT / "examples/smoke_job.json").read_bytes()
        self.assertEqual(handoff["status"], "PROPOSED_NOT_VALIDATED")
        self.assertEqual(handoff["source"]["source_contract_sha256"], hashlib.sha256(job_bytes).hexdigest())
        self.assertEqual(handoff["files"], [])
        self.assertEqual(handoff["validation"]["downstream_acceptance"], "NOT_RUN")


if __name__ == "__main__":
    unittest.main()
