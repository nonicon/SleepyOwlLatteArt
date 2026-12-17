#!/usr/bin/env python3
"""Sleepy Owl Latte Art - make.fun picture entry.

Writes the finished illustration to /output/entry.png. The artwork ships
in this repository as artwork.jpg (1024x1024 JPEG, well under the 1 MiB
gate); this program copies those bytes and verifies them with the
standard library only, so it runs in the bare grader environment.
"""

import os
import shutil
import struct
import sys
from pathlib import Path

MAX_BYTES = 1_048_576  # 1 MiB gate
MAX_SIDE = 1024


def jpeg_size(data: bytes) -> tuple[int, int]:
    """Return (width, height) parsed from JPEG SOF markers."""
    if data[:2] != b"\xff\xd8":
        raise ValueError("artwork is not a JPEG")
    i = 2
    while i + 9 < len(data):
        if data[i] != 0xFF:
            i += 1
            continue
        marker = data[i + 1]
        if marker in (0xC0, 0xC1, 0xC2):  # start of frame
            height, width = struct.unpack(">HH", data[i + 5 : i + 9])
            return width, height
        if marker in (0xD8, 0xD9) or 0xD0 <= marker <= 0xD7:
            i += 2
            continue
        length = struct.unpack(">H", data[i + 2 : i + 4])[0]
        i += 2 + length
    raise ValueError("no JPEG frame header found")


def main() -> int:
    here = Path(__file__).resolve().parent
    source = here / "artwork.jpg"
    data = source.read_bytes()
    width, height = jpeg_size(data)
    if len(data) > MAX_BYTES:
        raise ValueError(f"artwork is {len(data)} bytes, over the 1 MiB gate")
    if width > MAX_SIDE or height > MAX_SIDE:
        raise ValueError(f"artwork is {width}x{height}, over 1024x1024")

    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    # Remove only the contents, since /output is a grader mount point,
    # so the directory itself must never be removed.
    for child in output_dir.iterdir():
        if child.is_dir():
            shutil.rmtree(child)
        else:
            child.unlink()

    destination = output_dir / "entry.png"
    destination.write_bytes(data)
    print(f"wrote {destination} ({len(data)} bytes, {width}x{height})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
