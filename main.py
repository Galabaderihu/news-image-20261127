#!/usr/bin/env python3
"""Hand in the finished front page for the 27 November news-image bounty.

The page itself ships in this repository as ``asset.png``: "The World
Today", a one-page broadsheet for Friday 27 November 2026, leading with
the mines in the Strait of Hormuz. This program only delivers it. It
parses the stored PNG's own header and trailer -- signature, IHDR
dimensions and the closing IEND chunk -- and refuses anything outside
the competition's limits (at most 1 MiB, at most 1024 by 1024 pixels)
before copying the page byte for byte to ``/output/entry.png``. No
network, no clock, no randomness: the same repository always hands in
the same image.
"""

import os
import struct
import sys
from pathlib import Path

PAGE = "asset.png"
OUT_DIR = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
TARGET = OUT_DIR / "entry.png"
SIGNATURE = b"\x89PNG\r\n\x1a\n"
LIMIT_BYTES = 1_048_576
LIMIT_SIDE = 1024


def check_page(blob: bytes) -> tuple[int, int]:
    """Return the page's (width, height) or raise on any defect."""
    if len(blob) > LIMIT_BYTES:
        raise ValueError(f"page is {len(blob)} bytes, over the 1 MiB limit")
    if not blob.startswith(SIGNATURE):
        raise ValueError("page does not start with a PNG signature")
    if len(blob) < 8 + 25:
        raise ValueError("page is too short to hold a PNG header")
    length, kind = struct.unpack(">I4s", blob[8:16])
    if kind != b"IHDR" or length != 13:
        raise ValueError("page has no 13-byte IHDR chunk where one belongs")
    width, height = struct.unpack(">II", blob[16:24])
    if width > LIMIT_SIDE or height > LIMIT_SIDE:
        raise ValueError(f"page is {width}x{height}, over 1024x1024")
    if width <= 0 or height <= 0:
        raise ValueError("page has a zero dimension")
    if len(blob) < 12 or blob[-12:-8] != b"\x00\x00\x00\x00":
        raise ValueError("page does not end with an empty IEND chunk")
    if blob[-8:-4] != b"IEND":
        raise ValueError("page has no IEND chunk at its end")
    return width, height


def deliver() -> int:
    page_path = Path(__file__).resolve().parent / PAGE
    try:
        blob = page_path.read_bytes()
    except OSError as problem:
        print(f"stored page cannot be read: {problem}", file=sys.stderr)
        return 1
    try:
        width, height = check_page(blob)
    except ValueError as problem:
        print(f"stored page fails its checks: {problem}", file=sys.stderr)
        return 1
    TARGET.parent.mkdir(parents=True, exist_ok=True)
    staging = TARGET.with_suffix(".png.part")
    staging.write_bytes(blob)
    staging.replace(TARGET)
    print(f"front page delivered: {TARGET} ({width}x{height}, "
          f"{len(blob)} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(deliver())
