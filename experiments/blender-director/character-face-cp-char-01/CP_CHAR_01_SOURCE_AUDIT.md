# CP-CHAR-01 — source audit and installation record

Status: `CP-CHAR-01.1 PASS / CP-CHAR-01.2 PASS / CP-CHAR-01.3-01.4 CAPABILITY PROBE PASS`

Disposition: `REUSE_COMPONENT`.

## Runtime boundary

- Persistent pipeline root: `C:\Projects\ai-serial-character-face-cp-char-01`.
- Blender: portable Blender 4.5.17 LTS, isolated copy under the pipeline root.
- Blender Director base: `442716a8343a9811f4bb20feaf9b28180200fe9c`.
- Worktree branch: `codex/character-face-cp-char-01`.
- No change was made to `main`, the base branch, or global Blender installation.

## Candidate decision

MPFB2 is the primary candidate. The official extension platform lists MPFB 2.0.18 and the official release notes state that it supports Blender 4.2 through 5.2-era APIs. It is therefore the selected candidate for Blender 4.5.17 LTS. Rigify is already bundled with Blender 4.5.17 and was enabled without installing a second copy. CharMorph and other alternatives were not installed.

MPFB's official source code is GPLv3. Its bundled graphical assets and the official MakeHuman asset packs used here are CC0 according to the project license material. The output is not being treated as an automatically reconstructed likeness of Arman.

## Installed components

| Component | Version/source | SHA-256 | License/status |
|---|---|---|---|
| MPFB2 extension | official Blender Extensions, 2.0.18 | `C075B3E9B94B8E5556A5F03F4653602D02EA306DE08126E8F55ED6DEE28A2DAD` | GPLv3 code; official assets CC0 |
| MPFB2 source archive | GitHub tag `v2.0.18` | `ADA7C4FF11E79CF6ED9B441BCCABC52C9359F2848B988F66E89C14C30B21FED7` | GPLv3 source reference |
| MakeHuman system assets | official MakeHuman Community pack | `B542127A8E25547C7C29C19F2D1D2ADB9A664C80396ECD694095DBC8028A0107` | CC0 |
| Faceunits 01 | official MakeHuman Community functional pack | `D113107BD7EB59F3AF4DF6FC0EC29BFCC593F496D0B336AEC14F086A80CE7146` | CC0 |
| Visemes 01 | official MakeHuman Community functional pack | `F61F4F36BB4FE43486EFA2A644EEA9D6760E510BDE10EECC97A4DDF28424E4D3` | CC0 |
| Visemes 02 | official MakeHuman Community functional pack | `A69AB6FB95DDD5F56F70ACC7E859F5F9C6AE613C527D577EA1571EFF2183D29E` | CC0 |
| Rigify | Blender 4.5.17 bundled addon | bundled | Blender GPL; enabled, not duplicated |

## Execution evidence

- `MPFB_MODULE_VERSION (2, 0, 18)` — PASS.
- `RIGIFY_MODULE rigify` — PASS.
- Official MPFB sample `04_adding_and_generating_rigify.py` — PASS.
- Saved test: `results/CP-CHAR-01-neutral-rigify-test.blend`.
- Blender version: `4.5.17 LTS (hash 2f5ec98689b8)`.
- Asset packs were extracted only into the local MPFB user repository under the persistent pipeline root.

## Face capability probe

The neutral MPFB human was created through the MPFB Python API. Five official Faceunits 01 targets were resolved and loaded as real shape keys. The probe found non-zero vertex deformation for all five targets: `eyeBlinkLeft` 783 vertices, `eyeBlinkRight` 783, `jawOpen` 2543, `mouthSmileLeft` 1698, and `browDownLeft` 581. The probe BLEND and JSON evidence remain in the persistent pipeline results directory.

This is evidence that the installed faceunits can deform the MPFB base mesh. It is not yet evidence of a complete facial rig, expression library, lip-sync, or Arman likeness.

## Not yet claimed

Face shape controls, FaceUnits deformation, expression presets, Russian/Kazakh lip-sync, Arman face matching, and final facial animation remain unvalidated. The next gate is a neutral face creation test followed by actual deformation checks; no production character or canon change is authorized by this audit.
