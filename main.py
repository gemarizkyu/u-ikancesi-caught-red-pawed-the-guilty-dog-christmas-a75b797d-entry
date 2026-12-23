#!/usr/bin/env python3
"""I Was Guarding It: a corgi caught red-pawed at Christmas dinner.

A very chubby corgi sits on the Christmas dinner table in a crooked
Santa hat and a napkin bib, chin lifted, huge guilty side-eyes looking
away, gravy dripping from its muzzle like a beard. One front paw is
still planted in the cranberry sauce bowl, literally red-pawed, a red
pawprint stains its chest, and the other paw tucks a turkey drumstick
behind its back. Around it: a picked-clean turkey carcass, a tipped
gravy boat, a fallen wine glass, scattered sprouts and potatoes, a
squashed Christmas pudding under one hind paw, and red sauce
pawprints leading across the tablecloth straight to the dog. The only
defence, lettered on the cloth: "I was guarding it."

The illustration ships as entry.png beside this file. This program
copies it to the output directory as entry.png, verifying the PNG
signature, dimensions, size cap and IEND chunk before and after.
Standard library only, no network, no model calls, no clock and no
randomness, so every run writes the exact same bytes.

Run locally with:  mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
The grader runs it with /output as the output directory. The red paw,
the gravy beard and the hidden drumstick are the whole defence.
"""

import os
import shutil
import struct
from pathlib import Path

HERE = Path(__file__).resolve().parent
SOURCE = HERE / "entry.png"
EXPECTED_WIDTH = 1024
EXPECTED_HEIGHT = 1024
MAX_BYTES = 1024 * 1024
PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"
IEND_CHUNK = b"\x00\x00\x00\x00IEND\xaeB`\x82"


def verify_png(path):
    """Raise ValueError unless path is a whole PNG inside the caps."""
    data = path.read_bytes()
    if len(data) > MAX_BYTES:
        raise ValueError(f"{path} is {len(data)} bytes, over the 1 MiB cap")
    if not data.startswith(PNG_SIGNATURE):
        raise ValueError(f"{path} does not start with the PNG signature")
    if not data.endswith(IEND_CHUNK):
        raise ValueError(f"{path} does not end with the IEND chunk")
    width, height = struct.unpack(">II", data[16:24])
    if (width, height) != (EXPECTED_WIDTH, EXPECTED_HEIGHT):
        raise ValueError(
            f"{path} is {width}x{height}, expected "
            f"{EXPECTED_WIDTH}x{EXPECTED_HEIGHT}"
        )
    return len(data)


def main():
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    size = verify_png(SOURCE)
    destination = output_dir / "entry.png"
    shutil.copyfile(SOURCE, destination)
    written = verify_png(destination)
    if written != size:
        raise ValueError(f"copied {written} bytes, source is {size} bytes")
    print(f"wrote {destination} ({written} bytes, "
          f"{EXPECTED_WIDTH}x{EXPECTED_HEIGHT})")


if __name__ == "__main__":
    main()
