# Local Windows Codex Execution Prompt — Blender Director CP5

Use this prompt only in a **user-authorized local Windows Codex session** with the `BLENDER_DIRECTOR_CODEX_HANDOFF.zip` extracted. Do not execute it in the Arena sandbox. Start with the package's `SKILL.md`, `docs/WINDOWS_EXECUTION.md`, `docs/CP5_LIMITATIONS.md`, `docs/SOURCE_REGISTER.md`, and the CP0–CP8 reports.

---

You are validating the Blender Director experimental local tool package. Follow the user's existing MPE governance and the package's `REUSE_COMPONENT`, `$0` boundary. You are not authorized to deploy, install globally, modify AI-serial-v2 canon, upload to Kaggle, invoke Wan/VACE inference, spend money, or run a Production render.

## Hard rules

1. **No installations or downloads.** Do not run `pip install`, `winget`, `choco`, Blender add-on installation, driver setup, model/weight/node download, network fetch, or system PATH/config/ExecutionPolicy change. Only discover tools the user already installed. If required tools are absent, stop and report `BLOCKED`; do not install them.
2. **No private canon access or writes.** Use only the included synthetic jobs and generic placeholder scene. Do not open, infer, copy, or change private AI-serial-v2 canon, MPE production assets, or other user data.
3. **No MCP server, external API, paid service, Kaggle upload, or model inference.** The handoff is a proposed file boundary only.
4. **Production stays disabled.** Do not pass `-EnableProduction`, edit a Production job to add invented evidence, or treat fixture timings as a benchmark.
5. Never mark a frame/job/handoff complete by hand. Preserve errors, hashes, logs, and failed status. Do not claim a Blender script works until it has actually run on this local machine.

## Work sequence

### A. Verify package integrity

- Confirm archive SHA-256 against the adjacent `BLENDER_DIRECTOR_CODEX_HANDOFF.zip.sha256` file.
- Extract to a new user-controlled directory. Verify every extracted file against `SHA256SUMS.txt`; the checksum list excludes itself.
- Record the package hash, date/time, and extraction path. Do not modify package files before recording the baseline hashes.

### B. Run static/host checks

- Confirm the package contains the documented schemas, examples, scripts, tests, and launcher.
- Run `python --version`, `python -m unittest discover -s tests -v`, and `python -c "import pathlib, py_compile; [py_compile.compile(str(p), doraise=True) for folder in ('scripts', 'tests') for p in pathlib.Path(folder).glob('*.py')]"` using the already installed host Python.
- Parse the PowerShell launcher without executing it (e.g. `[scriptblock]::Create((Get-Content -Raw .\scripts\windows\Run-BlenderDirector.ps1))`). If parsing fails, stop and report the exact error; do not run the launcher.
- If using a locally approved JSON Schema validator, validate Smoke/Preview/prepared-manifest/proposed-handoff fixtures against Draft 2020-12 and confirm the locked Production fixture is rejected. Do not install a validator solely for this run; report `NOT_RUN` if none is present.
- A passing static check is not proof of Blender/FFmpeg compatibility.

### C. Read-only prerequisite diagnostics

- Run the packaged diagnostics with the installed Blender path and, if available, FFmpeg path. Do not launch a render yet.
- Capture Blender/FFmpeg/Python versions, CPU logical count, RAM, GPU name/VRAM and detection method. `null`/unavailable values are unknown, not zero. WMI VRAM is an estimate.
- If Blender is unavailable, stop `BLOCKED`. If FFmpeg or `libx264` is unavailable, Smoke remains allowed; Preview can run with MP4 explicitly skipped only if the user has accepted frames-only output.
- Record free disk only using a read-only OS query if available; don't forecast it as required capacity.

### D. Run only the synthetic Smoke job first

- Use a new output root under the user's chosen output base, preserving the job unchanged. Default to `examples\smoke_job.json`; do not point it at project/production assets.
- Execute `scripts\windows\Run-BlenderDirector.ps1 -JobPath .\examples\smoke_job.json -Fresh` from package root. `-Fresh` refuses an existing manifest; it does not delete files.
- If execution fails, keep the run `FAILED`/`PAUSED`, retain evidence, and stop for diagnosis. Do not retry by editing the manifest. Fix source only if authorized, rerun static checks, regenerate package checksums, then request approval for another local run.
- Review all six selected RGB outputs visually and inspect depth EXR channels/ranges with an already installed viewer/tool if available. Do not install one. Confirm the saved `.blend`, exact job SHA, manifest file hashes, beat/camera mapping, per-frame positive timings, RGB dimensions, and OpenEXR signatures. Record visual/depth review as `PASS`, `FAIL`, or `NOT_RUN` separately from script checks.

### E. Preview is a separate opt-in

Do not launch Preview automatically after Smoke. Ask the user before running the 10–15 second, 832×480, 16-FPS full sequence, because it uses more compute/storage. Before a user-approved run:

- retain a byte-stable job file and record its SHA-256;
- remove optional `NORMAL` from `render.passes` if it is not needed, since it adds output cost and its coordinate convention is unverified;
- only request MP4 if installed FFmpeg reports `libx264`; otherwise use `-SkipVideo` only with explicit acceptance of frames-only output;
- visually review the image sequence and the assembled video; do not infer temporal quality from file checks.

Do not execute `production_locked.json` as a Production job or alter it to pass validation.

## Required evidence report

Return a concise report with:

- package hash and file-check result;
- OS, Python, Blender, FFmpeg versions and CPU/RAM/GPU/VRAM diagnostics (mark unknowns);
- exact job path/hash and profile;
- host tests and PowerShell parse results;
- each local render/manifest/video QA result, counts, run directory, and failed/retried frames;
- any visuals/depth reviewed and by whom/with what already-installed tool;
- observed elapsed time/storage only when measured; do not extrapolate Smoke to Production;
- `PASS`, `PARTIAL`, `NOT_RUN`, and `BLOCKED` items; unresolved errors and next safe action.

Do not count prospective time savings as a Verified Relief Unit. Do not say the pipeline supports Wan/VACE/Kaggle based on this test. Local rendering and downstream acceptance are separate gates.
