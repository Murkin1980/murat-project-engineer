"""Assemble the rig demo RGB sequence using the existing Blender Director encoder contract."""
from __future__ import annotations

import argparse
import json
import subprocess
from pathlib import Path

from assemble_video import build_ffmpeg_argv, encoded_frame_count
from manifest_utils import file_record, png_dimensions


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--manifest", type=Path, required=True)
    parser.add_argument("--run-root", type=Path, required=True)
    parser.add_argument("--ffmpeg", type=Path, required=True)
    args = parser.parse_args()
    root = args.run_root.resolve()
    manifest_path = args.manifest.resolve()
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    frames = sorted(int(key) for key in manifest["frames"])
    if frames != list(range(1, 161)):
        raise SystemExit(f"expected contiguous rig frames 1..160, got {frames[:2]}..{frames[-2:]}")
    for frame in frames:
        rgb = root / "frames" / "rgb" / f"frame_{frame:06d}.png"
        if png_dimensions(rgb) != (832, 480):
            raise SystemExit(f"unexpected RGB dimensions at frame {frame}")
    output = root / "video" / "rig_demo.mp4"
    temporary = output.with_name("rig_demo.tmp.mp4")
    output.parent.mkdir(parents=True, exist_ok=True)
    argv = build_ffmpeg_argv(str(args.ffmpeg), (root / "frames" / "rgb" / "frame_%06d.png").as_posix(), 1, 160, 16, temporary.as_posix())
    result = subprocess.run(argv, capture_output=True, text=True, errors="replace", timeout=3600, check=False)
    if result.returncode != 0:
        temporary.unlink(missing_ok=True)
        raise SystemExit((result.stderr or result.stdout)[-3000:])
    if encoded_frame_count(result.stdout) != 160:
        temporary.unlink(missing_ok=True)
        raise SystemExit("FFmpeg did not report 160 encoded frames")
    if not temporary.is_file() or temporary.stat().st_size <= 0:
        raise SystemExit("FFmpeg produced no MP4")
    temporary.replace(output)
    manifest["video"] = {**file_record(root, output), "fps": 16, "frame_count": 160}
    manifest_path.write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")
    print(f"MP4 assembled: {output}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
