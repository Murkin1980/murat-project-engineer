# Blender Director CP5 Local Validation — 2026-12-16

Disposition: `REUSE_COMPONENT`  
Branch: `codex/blender-director-local-validation`  
Pinned source HEAD: `c417bb29fb434a89c6f1a8c0eaa64ca289319250`

## CP5.0 — Recovery

`PASS`: created isolated ASCII worktree at `C:\Projects\murat-project-engineer-blender-director`; preserved the pre-existing dirty checkout. No prior local render manifest existed. Package extraction baseline is `C:\tmp\blender-director-local-validation-package-20261216\BLENDER_DIRECTOR_CODEX_HANDOFF`.

Package archive SHA-256 matched the requested value:
`df7d7f3fcfd5f0208baf9eb2b3eb381e26b475d2ef718153ac28bd63e1f7af50`.

Embedded `SHA256SUMS.txt`: 36 files checked, 0 mismatches.

## CP5.1 — Hardware diagnostics

`PASS`: Windows 11 build 22631; Python 3.13; 16 logical CPUs; 15,693 MiB RAM; AMD Radeon(TM) Graphics, 512 MiB WMI estimate (not a measured VRAM value); free C: disk at diagnostic time: 118,910,636,032 bytes.

Portable tools used from `C:\tmp` (no system installation/PATH change): Blender 4.5.17 LTS and FFmpeg 9.1 essentials with `libx264`. Blender 5.3.1 was also downloaded and tested, but its compositor API is incompatible with the existing builder (`Scene.node_tree` and `CompositorNodeOutputFile.base_path/file_slots` unavailable); retained as a compatibility failure record.

## CP5.2 — Static validation

`PASS` on the extracted package: 27 unittest tests passed; Python compilation passed; PowerShell launcher parse passed; Smoke and Preview semantic preflight passed; locked Production fixture rejected. `jsonschema` was available locally.

The worktree checkout's three fixture hash assertions are affected by Windows CRLF conversion; the byte-stable extracted package is the authoritative static result and passes all 27 tests.

## CP5.3 — Smoke test

`PASS` after a minimal compatibility fix in `build_test_scene.py` and `diagnose.py`. Blender 5.3.1 first failed and was not used for the successful run; Blender 4.5.17 LTS rendered the synthetic Smoke job. Run `synthetic-smoke-001`: 6/6 control frames complete, manifest QA passed, RGB/depth/scene.blend outputs present. Smoke job SHA-256: `1e09c6ac9b993d540217e667a67f5ca04ac01c179c9369bf7b927d90e4fcbd70`.

## CP5.4 — Recovery test

`PASS`: reran the same byte-stable job/output root without `-Fresh`; the PREPARED manifest resumed and completed without manually changing frame state. Frame times were positive (14.64 s setup frame, 0.32–0.49 s remaining control frames).

## CP5.5 — Preview benchmark

Pending at first checkpoint commit; execution evidence is retained under `local-validation-2026-12-16\cp5.5-preview`.

## CP5.6 — Video assembly

Pending at first checkpoint commit.

## CP5.7 — Final handoff

Pending at first checkpoint commit.
