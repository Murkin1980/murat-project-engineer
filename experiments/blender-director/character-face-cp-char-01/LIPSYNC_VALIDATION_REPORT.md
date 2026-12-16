# CP-CHAR-01.6 — Lip-sync validation

Status: `BLOCKED_PENDING_AUDIO_AND_TOOL`

## Scope

This checkpoint audits the already installed MPFB Visemes 01/02 assets and
free local lip-sync options. No speech recognizer or custom phoneme recognizer
was created.

## Installed components

- MPFB2: `2.0.18`
- Visemes 01/02: present in the persistent runtime under
  `tools/blender-user-extensions/.user/user_default/mpfb/data/targets/visemes`
- MPFB `FaceService`: exposes the official `configure_lip_sync` mapping path
  for the `iocgpoly_lip_sync` add-on, but that add-on is not installed or
  initialized in this runtime.
- Rhubarb Lip Sync executable: not present in the persistent runtime at audit
  time.
- Local test audio: no WAV/MP3/OGG/FLAC files were present in the persistent
  CP runtime at audit time.

## Rhubarb assessment

Rhubarb is a free, MIT-licensed command-line tool. Its default recognizer is
intended for English; its phonetic recognizer is the relevant path for
non-English recordings. This is a compatibility option, not proof of Russian
or Kazakh accuracy. Official references:

- https://github.com/DanielSWolf/rhubarb-lip-sync
- https://github.com/DanielSWolf/rhubarb-lip-sync/releases
- https://github.com/DanielSWolf/rhubarb-lip-sync/blob/master/LICENSE.md

The official release history documents the phonetic-recognition path for
non-English recordings. Russian and Kazakh still require an audio fixture and
manual visual validation against the FaceUnits/Visemes mapping.

## Test status

| Test | Result | Reason |
|---|---|---|
| Russian: `Что происходит? Где я?` | `NOT RUN` | No local/provided audio fixture |
| Kazakh: `Не болып жатыр? Мен қайдамын?` | `NOT RUN` | No local/provided audio fixture |
| Kazakh phonetic mode | `NOT RUN` | Rhubarb executable and audio absent |
| MPFB Visemes 01/02 asset audit | `PASS` | Asset directories resolved |
| Wan/VACE compatibility | `NOT CLAIMED` | Separate compatibility check required |

## Reproduction gate

When audio is supplied, run the external Rhubarb binary in the persistent
runtime, export JSON, map its mouth cues to the installed MPFB Visemes, and
render a short control clip. The result must be reviewed visually before any
status is changed to `PASS`.

