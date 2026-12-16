# Blender Director — local Codex handoff package

**Status:** experimental, prepared for local Windows execution. The package has no runtime dependency beyond Python's standard library; Blender's bundled `bpy` is used only by the render script. Blender and FFmpeg are user-installed tools and are never installed by the launcher.

## Safety and ownership

- This is an opt-in repository-local skill, not a global Codex skill installation or a production rollout.
- MPE remains the owner of scope/privacy/governance and existing scene, action, beat, source, media, and composition contracts. The fixture's IDs and characters are synthetic; it neither contains nor changes AI-serial-v2 canon.
- The included scene uses procedurally generated primitives and materials only. No third-party model, texture, HDRI, music, image, or code is bundled.
- No MCP server, API, paid operation, external service, Kaggle upload, or inference run is part of CP5.
- Blender/BPY, depth, video, and Windows launcher behavior remain **NOT_RUN** on a target machine. Review `docs/CP5_LIMITATIONS.md` before relying on results.

## Contents

- `SKILL.md` — workflow and non-negotiable boundaries.
- `scripts/` — dependency-free preflight, diagnostics, Blender synthetic builder, manifest QA, FFmpeg assembler, and Windows launcher.
- `schemas/` — Draft 2020-12 job, run-manifest, and neutral handoff contracts.
- `examples/` — Smoke/Preview jobs plus explicitly non-evidentiary fixture manifests and a Production job that is locked by default.
- `tests/` — host-side independent tests. They do not import Blender, render, or exercise FFmpeg.
- `docs/` — local Windows instructions, limitations, phase reports, source register, Codex prompt, and downstream handoff notes.
- `requirements.txt` — no third-party Python dependencies.
- `SHA256SUMS.txt` in the handoff ZIP — digests for the package files except the checksum list itself.

## Profiles

| Profile | Settings | Expected use |
|---|---|---|
| `SMOKE` | 640×360, 16 FPS, six selected control frames in the example; RGB + float Depth EXR. | Small first-run check; no MP4. |
| `PREVIEW` | 832×480, 16 FPS, 10 seconds in the example (schema allows 10–15 seconds), all frames; RGB + Depth, with optional Normal in the example; MP4 preview. | Full local sequence, then manifest-checked MP4 if FFmpeg with `libx264` is present. Disable `NORMAL` if its extra storage/render cost is not needed. |
| `PRODUCTION` | 1920×1080, 24 FPS. | Disabled by default. Requires a real, local benchmark JSON within the job directory, matching SHA-256, a non-empty approval reference, and a separate `-EnableProduction` switch. No benchmark or production measurement is included. |

## Windows quick start

1. Read `docs/WINDOWS_EXECUTION.md` and `docs/CP5_LIMITATIONS.md`.
2. Install/select Blender, Python 3.9+, and (only for MP4) FFmpeg with `libx264` yourself, in accordance with local policy and license terms. This package downloads nothing.
3. Open PowerShell in the extracted package folder; run the default six-frame synthetic Smoke job:

   ```powershell
   .\scripts\windows\Run-BlenderDirector.ps1
   ```

4. Inspect the generated RGB frames, raw depth values, saved `.blend`, manifest, and diagnostics before trying Preview. For MP4, review the contiguous RGB sequence and the encoder report. Do not treat a passing file check as visual acceptance.
5. Do not use `production_locked.json` as a runnable Production job. It is intentionally rejected; no production benchmark exists.

The default output directory is under `$env:USERPROFILE\BlenderDirector\Runs`. A job's `output.root` selects a relative child directory. Pass `-JobPath`, `-OutputBase`, `-SkipVideo`, `-OverwriteMp4`, or `-Fresh` only as needed. The launcher rejects path traversal and Windows-reserved path components.

## Host-only checks (no Blender/FFmpeg)

From the extracted package root:

```powershell
python -m unittest discover -s tests -v
python -c "import pathlib, py_compile; [py_compile.compile(str(p), doraise=True) for folder in ('scripts', 'tests') for p in pathlib.Path(folder).glob('*.py')]"
```

The project files are also intended to be checked with a Draft 2020-12 JSON Schema validator. The runtime semantic preflight deliberately has no third-party Python dependencies and does not claim to implement all of JSON Schema.

## Important result semantics

- A manifest `COMPLETE` state means the script recorded frame files, dimensions/header checks, file sizes, hashes, and positive per-frame elapsed times. It does **not** mean visual quality, correct depth scale, smooth animation, downstream VACE acceptance, or production readiness.
- `validate_manifest.py` checks frames before encoding. After a requested Preview MP4 is assembled, rerun it with `--require-video` for final video hash/signature/metadata checks.
- Normal maps are experimental; their coordinate-space convention and any downstream interpretation must be independently inspected.
- The handoff to Wan/VACE is neutral metadata only. No specific checkpoint, graph, custom node, or Kaggle environment is approved by this package.
