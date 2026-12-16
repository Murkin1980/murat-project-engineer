# CP5 local tooling — limitations and evidence ledger

**State:** `PREPARED / LOCAL EXECUTION NOT RUN`. This page deliberately distinguishes code-side checks from Blender/FFmpeg/Windows execution.

## Confirmed in the Arena sandbox

- Independent standard-library unit tests for profile gates, path containment, diagnostics reporting, hash-verified resume logic, manifest checks, FFmpeg argument construction, and progress parsing.
- Python compilation for the scripts and tests. The Blender builder is only compiled; `bpy` is not imported or executed.
- JSON parsing and Draft 2020-12 schema compilation/fixture validation, when recorded in the CP8 report. Schema checks validate contracts and fixtures only.
- The synthetic tests use header/hash fixtures, including intentionally non-decodable test PNG stubs. They do not simulate a Blender image or an accepted production render.

## Not run / not established

- PowerShell parse or execution; Windows host execution; `py.exe` discovery behavior; Windows path handling under an actual Windows filesystem.
- Blender start-up, BPY APIs, engine/property compatibility, scene creation, animation, camera framing, lights, compositor execution, PNG/EXR output, saved `.blend`, resume against a real render, render timing, CPU/GPU selection, hardware detection accuracy, or image quality.
- FFmpeg startup, actual `libx264` discovery, image decoding, contiguous sequence behavior, MP4 frame-count output, MP4 playback, or metadata validation.
- Depth units/linearization, RGB/depth registration, EXR channel naming, numerical range/NaN handling, normal-map coordinate convention, or downstream Wan/VACE acceptance.
- Performance, storage growth, RAM/VRAM capacity, duration, operating cost, production ROI, and production readiness.
- Private AI-serial-v2 canon access, modification, or fresh verification.

## Design limitations

- The local builder supports only the fixed synthetic fixture shape in the job contract: two generic placeholder characters, a procedurally generated room, three known cameras, contiguous camera cuts, simple keyframed motion, automated lights, RGB and Depth, and optional Normal. It is not a general scene planner, character rig, simulation system, or DCC integration.
- Camera selection is driven explicitly per frame from the job's cut table; timeline camera markers are also written for inspection. There is no dialogue, sound, asset library, pose estimation, image-to-video graph, camera calibration, denoising policy, or visual style engine.
- The current depth output is a candidate raw float EXR pass in Blender scene units. No camera intrinsics/extrinsics package or metric-depth conversion is performed beyond the schema intent. Verify pass/channel/range and scene-unit semantics before use.
- Resume verifies the recorded output hashes and headers/dimensions, not visual correctness. It re-renders missing/changed outputs; it cannot guarantee crash-proof recovery from every power loss or filesystem failure.
- Manifest QA performs dependency-free file/header/metadata checks. A PNG IHDR check is not full image decode; FFmpeg's encode path uses `-xerror` and progress-count validation, but this still needs local execution and playback review.
- The proposed Wan/VACE handoff is a neutral file/metadata boundary only. No model, workflow JSON, checkpoint, custom node, or Kaggle notebook is bundled or endorsed.
- `PRODUCTION` is structurally represented but disabled in all examples and lacks a real benchmark report. The preflight checks that the referenced contained file is a UTF-8 JSON object with the supplied SHA-256; it does not verify that its measurements are genuine, sufficient, or representative. Human review and explicit approval remain mandatory. The requested 1920×1080 at 24 FPS dimensions do not imply that any given machine can render that profile.

## Stop conditions for local Codex

Stop before Blender if the job fails schema/semantic validation, the exact job hash differs during resume, the output path escapes the selected output base, or required local tools are not found. Stop before encoding if any requested frame/pass/hash is missing or invalid. Stop before Production unless a real local benchmark, benchmark digest, explicit approval, and the separate launcher switch are all present. Never bypass a failed check by editing a manifest state or by substituting a fake measurement.
