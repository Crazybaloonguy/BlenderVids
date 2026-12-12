#!/usr/bin/env python3
"""Extract targeted JPG screenshots from a video based on a JSON timestamp plan."""

import argparse
import json
import subprocess
import sys
from pathlib import Path

import imageio_ffmpeg


def main() -> int:
    parser = argparse.ArgumentParser(description="Extract screenshots at planned timestamps from a video.")
    parser.add_argument("--video", required=True, help="Path to input video file.")
    parser.add_argument("--plan", required=True, help="Path to JSON file listing {time, filename, caption}.")
    parser.add_argument("--out-dir", required=True, help="Output directory (screenshots placed in <out-dir>/screenshots/).")
    args = parser.parse_args()

    video_path = Path(args.video)
    if not video_path.is_file():
        print(f"ERROR: Video file not found: {video_path}", file=sys.stderr)
        return 1

    plan_path = Path(args.plan)
    if not plan_path.is_file():
        print(f"ERROR: Plan JSON file not found: {plan_path}", file=sys.stderr)
        return 1

    items = json.loads(plan_path.read_text(encoding="utf-8"))
    if not isinstance(items, list) or not items:
        print("ERROR: Plan JSON must be a non-empty list of screenshot entries.", file=sys.stderr)
        return 1

    screenshots_dir = Path(args.out_dir) / "screenshots"
    screenshots_dir.mkdir(parents=True, exist_ok=True)
    ffmpeg_exe = imageio_ffmpeg.get_ffmpeg_exe()

    ok_count = 0
    for idx, item in enumerate(items, start=1):
        ts = item["time"]
        filename = Path(item["filename"]).name
        out_path = screenshots_dir / filename
        cmd = [
            ffmpeg_exe,
            "-hide_banner",
            "-loglevel",
            "error",
            "-y",
            "-ss",
            str(ts),
            "-i",
            str(video_path),
            "-frames:v",
            "1",
            "-q:v",
            "2",
            str(out_path),
        ]
        proc = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace")
        if proc.returncode != 0 or not out_path.is_file() or out_path.stat().st_size == 0:
            print(
                f"ERROR [{idx}/{len(items)}] Failed to extract {filename} at {ts}: {proc.stderr}",
                file=sys.stderr,
            )
            return 1
        size_kb = out_path.stat().st_size / 1024.0
        print(f"[{idx}/{len(items)}] {ts} -> {out_path.name} ({size_kb:.1f} KB)", flush=True)
        ok_count += 1

    print(f"[done] Extracted {ok_count}/{len(items)} screenshots into {screenshots_dir}", flush=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
