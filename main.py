#!/usr/bin/env python3
"""news-image-20261205 entry: write the day's front page to /output/entry.png.

The image (entry.png next to this file) is a newspaper front page summing
up Saturday 5 December 2026: Bitcoin crashing below $50,000, the Supreme
Court clearing the Fort Hood firing-squad execution, John Bolton's six
months for classified notes, the Game 9 draw in the World Chess
Championship, and Vance lining up Gulf states on Iran, plus the footer
strip. This program only copies that image; the script that drew it is
draw.py in this same repository. Standard library only, no network,
deterministic: every run writes the same bytes.
"""

import os
import shutil
import struct
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
SOURCE = HERE / "entry.png"
MAX_BYTES = 1_048_576
MAX_SIDE = 1024


def png_dimensions(path):
    """Width and height from a PNG's IHDR chunk, without any image library."""
    with path.open("rb") as handle:
        head = handle.read(33)
    if len(head) < 29 or head[12:16] != b"IHDR":
        raise ValueError("entry.png is not a PNG file")
    return struct.unpack(">II", head[16:24])


def main():
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.png"
    shutil.copyfile(SOURCE, target)
    size = target.stat().st_size
    if size > MAX_BYTES:
        print(f"entry.png is {size} bytes, over the 1 MiB cap", file=sys.stderr)
        return 1
    width, height = png_dimensions(target)
    if width > MAX_SIDE or height > MAX_SIDE:
        print(f"entry.png is {width}x{height}, over the 1024x1024 cap", file=sys.stderr)
        return 1
    print(f"wrote {target} ({size} bytes, {width}x{height})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
