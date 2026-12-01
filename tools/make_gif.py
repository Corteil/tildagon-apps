#!/usr/bin/env python3
"""Build a looping GIF from a Screengrab time-lapse.

    python3 tools/make_gif.py SHOTS_DIR images/ace-commander/demo.gif
    python3 tools/make_gif.py SHOTS_DIR out.gif --first 12 --last 80 --frame-ms 300

SHOTS_DIR holds the shot_<number>_<time>.png files copied off the SD card.
Frames are taken in shot-number order, scaled up with nearest-neighbour so the
pixels stay sharp (never wider than 1200 px), and runs of identical frames are
merged into one longer frame. Needs Pillow.
"""
import argparse
import pathlib
import re
import sys

from PIL import Image, ImageChops

MAX_WIDTH = 1200
SHOT = re.compile(r"shot_(\d+)_.*\.png$", re.IGNORECASE)


def shots(folder, first, last):
    found = []
    for path in pathlib.Path(folder).iterdir():
        match = SHOT.match(path.name)
        if match:
            number = int(match.group(1))
            if first <= number <= last:
                found.append((number, path))
    return [path for _, path in sorted(found)]


def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("shots", help="folder of shot_NNNN_*.png files")
    parser.add_argument("output", help="GIF to write")
    parser.add_argument("--first", type=int, default=0, help="first shot number to use")
    parser.add_argument("--last", type=int, default=10**9, help="last shot number to use")
    parser.add_argument("--frame-ms", type=int, default=250,
                        help="time each shot stays on screen (default 250: 4x real time)")
    parser.add_argument("--scale", type=int, default=2, help="pixel scale (default 2: 480 px)")
    args = parser.parse_args()

    paths = shots(args.shots, args.first, args.last)
    if len(paths) < 2:
        sys.exit(f"Need at least 2 shots in {args.shots}, found {len(paths)}")

    frames, durations = [], []
    for path in paths:
        frame = Image.open(path).convert("RGB")
        if frames and ImageChops.difference(frame, frames[-1]).getbbox() is None:
            durations[-1] += args.frame_ms  # same picture: hold the last frame longer
            continue
        frames.append(frame)
        durations.append(args.frame_ms)

    width, height = frames[0].size
    scale = max(1, min(args.scale, MAX_WIDTH // width))
    size = (width * scale, height * scale)
    frames = [f.resize(size, Image.NEAREST) for f in frames]

    out = pathlib.Path(args.output)
    out.parent.mkdir(parents=True, exist_ok=True)
    frames[0].save(out, save_all=True, append_images=frames[1:], duration=durations,
                   loop=0, optimize=True, disposal=1)
    kb = out.stat().st_size // 1024
    print(f"{out}: {len(paths)} shots -> {len(frames)} frames, {size[0]}x{size[1]}, {kb} KB")
    if kb > 5 * 1024:
        print("Over 5 MB: try --first/--last to trim it, or --scale 1")


if __name__ == "__main__":
    main()
