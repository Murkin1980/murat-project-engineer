# Local Windows execution guide

**Purpose:** provide a cautious, reproducible first run for a local Codex/PowerShell user. This guide is not evidence that the scripts work under Blender; no Blender/FFmpeg execution has been performed in Arena.

## 1. Prerequisites (install/select locally)

- Windows PowerShell 5.1 or PowerShell 7; do not change machine-wide execution policy. If local policy blocks a script, follow the machine owner's approved approach rather than bypassing policy globally.
- Host Python 3.9+ on `PATH` (`py.exe -3` is preferred when present). All host scripts use only the standard library.
- An installed Blender executable reachable as `blender.exe` or configured with `BLENDER_EXE`.
- For Preview MP4 only: an installed `ffmpeg.exe` on `PATH` or configured with `FFMPEG_EXE`, reporting the `libx264` encoder. FFmpeg is optional for Smoke and when Preview assembly is explicitly skipped.
- A writable output location with sufficient free space. Disk space and runtime are intentionally not forecast without a real benchmark.

The BPY implementation is written against the contemporary Blender 4.x/5.x API surface, but its exact minimum supported version is **not established**. Confirm the selected local build with the Smoke profile first. Do not infer support from upstream documentation or Python syntax checks.

## 2. Read and verify the package

- Extract `BLENDER_DIRECTOR_CODEX_HANDOFF.zip` beside the archive in a user-controlled directory. The archive contains one top-level folder named `BLENDER_DIRECTOR_CODEX_HANDOFF`.
- From the directory containing the ZIP, verify the archive SHA-256 and then the extracted file list:

  ```powershell
  $ZipPath = (Resolve-Path .\BLENDER_DIRECTOR_CODEX_HANDOFF.zip).Path
  $ExpectedZipHash = (Get-Content ($ZipPath + '.sha256') -Raw).Trim().Split(' ')[0].ToLowerInvariant()
  $ActualZipHash = (Get-FileHash -LiteralPath $ZipPath -Algorithm SHA256).Hash.ToLowerInvariant()
  if ($ActualZipHash -ne $ExpectedZipHash) { throw 'ZIP SHA-256 mismatch.' }
  Set-Location (Join-Path (Split-Path -Parent $ZipPath) 'BLENDER_DIRECTOR_CODEX_HANDOFF')
  Get-Content .\SHA256SUMS.txt | ForEach-Object {
      $Parts = $_ -split '\s{2}', 2
      if ($Parts.Count -ne 2) { throw 'Malformed SHA256SUMS.txt entry.' }
      $Actual = (Get-FileHash -LiteralPath $Parts[1] -Algorithm SHA256).Hash.ToLowerInvariant()
      if ($Actual -ne $Parts[0]) { throw ("SHA-256 mismatch: {0}" -f $Parts[1]) }
  }
  ```

- Read `SKILL.md`, `docs/CP5_LIMITATIONS.md`, and `docs/SOURCE_REGISTER.md` before execution.
- Keep the package in the extracted folder; there is no `pip install`, skill activation, MCP setup, or repository config edit.

## 3. Run host-only tests

Open PowerShell in the extracted package root:

```powershell
python -m unittest discover -s tests -v
python -c "import pathlib, py_compile; [py_compile.compile(str(p), doraise=True) for folder in ('scripts', 'tests') for p in pathlib.Path(folder).glob('*.py')]"
```

These tests exercise the host-side contract, path, diagnostics, resume, and command-construction logic with synthetic fixtures. They neither load `bpy` nor prove Blender, FFmpeg, EXR correctness, or the launcher parser.

## 4. Run the Smoke profile

Default launcher invocation uses `examples/smoke_job.json`, six selected frames, 640×360 at 16 FPS, and no MP4:

```powershell
.\scripts\windows\Run-BlenderDirector.ps1
```

To specify paths:

```powershell
.\scripts\windows\Run-BlenderDirector.ps1 `
  -JobPath .\examples\smoke_job.json `
  -OutputBase (Join-Path $env:USERPROFILE 'BlenderDirector\Runs')
```

Before Blender starts, the launcher checks the job path/profile/output path, discovers installed tools, writes `logs\preflight.json`, runs the dependency-free semantic job validator, then invokes Blender in background/factory-startup mode. No install, download, GPU-driver change, network call, or global skill activation is attempted.

Inspect the run directory for:

- `scene.blend` — saved synthetic procedural scene;
- `render_manifest.json` — exact job hash, tool/host facts when available, frame IDs/camera/beat mapping, measured frame times, file sizes/hashes, and state;
- `frames/rgb/*.png`, `frames/depth/*.exr`, and `frames/normal/*.exr` if requested;
- `logs/preflight.json` — tool and hardware diagnostics; `logs/host-tools.log` and `logs/blender.log` — launcher/Python and Blender process output. Missing GPU/VRAM information remains null/unknown; WMI VRAM is only an estimate.

The builder checks RGB PNG signatures and dimensions, OpenEXR magic, pass presence, and hashes. These checks do not verify rendered visual quality or that depth is meaningful in physical scene units. Inspect representative RGB images and depth values yourself before any downstream use.

## 5. Resume and Preview

The launcher resumes a matching manifest and reuses only completed frames whose expected outputs pass path, size, hash, and format/header checks. The exact job file must remain byte-identical: modifying it changes the job SHA and is rejected for resume. Use a new `output.root` for a changed job. `-Fresh` refuses an existing manifest; it does not erase your output directory.

Preview runs every frame (10–15 seconds at 16 FPS, 832×480). The included example also requests the optional Normal pass. To reduce storage/render work, remove `NORMAL` from `render.passes` before running, then retain the edited job as the exact source for the run. Review the complete frame sequence before assembly.

If `output.mp4_preview` is true and `-SkipVideo` is not passed, the launcher requires FFmpeg and `libx264`; the assembler uses an argument vector (no shell), `-xerror`, an explicit H.264/MP4 configuration, and FFmpeg progress to verify the requested encoded frame count. After assembly it checks the MP4 file record/hash/signature and metadata. FFmpeg is not run in the Arena sandbox.

## 6. Production remains locked

Do not enable Production until the target machine has completed the approved local Smoke/Preview benchmark and the project owner has authorized the workload. A valid Production job must include:

- `production_gate.enabled: true`;
- a non-empty approval reference;
- a relative JSON benchmark report stored under the job file's directory;
- the exact report's lowercase SHA-256; and
- the launcher's separate `-EnableProduction` switch.

The sample `production_locked.json` intentionally fails. Do not fill in guessed benchmark numbers or use synthetic test timings as production evidence.

## 7. Recover and report

- If interrupted, rerun the same launcher/job/output root. Review `render_manifest.json` first; only hash-verified complete frames are eligible for skip.
- If the render fails, retain the manifest, logs, diagnostics and error output. Do not manually mark frames complete.
- Record the exact job SHA-256, package SHA-256, Blender/FFmpeg/Python versions, CPU/RAM/GPU/VRAM detection method, per-frame render times, output checks, and visual QA result.
- Separate `PASS`, `PARTIAL`, `NOT_RUN`, and `BLOCKED`. A six-frame Smoke pass is not production evidence or a VRU.
- Do not upload the output or invoke Wan/VACE/Kaggle inference; see `SIKOSH_KAGGLE_HANDOFF.md` for the proposed, unvalidated boundary.
