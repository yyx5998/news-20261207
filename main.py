#!/usr/bin/env python3
"""Entry program for the Dec 7 2026 news image.

Copies the front-page image entry.png (shipped in this repository) to
/output/entry.png, verifying the file is really a PNG and that the copy
is byte-identical to the source. No network, no randomness: two runs
write identical bytes.

Run:  python3 main.py
Output directory: $MAKEFUN_OUTPUT_DIR or /output
"""
import hashlib
import os
import struct
import sys

PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"
CHUNK = 1024 * 1024
EXPECTED_WIDTH = 1024
EXPECTED_HEIGHT = 1024


def fingerprint(path):
    """SHA-256 of a file, read in 1 MiB chunks."""
    h = hashlib.sha256()
    with open(path, "rb") as fh:
        while True:
            block = fh.read(CHUNK)
            if not block:
                break
            h.update(block)
    return h.hexdigest()


def check_png(path):
    """The first eight bytes must be the PNG signature."""
    with open(path, "rb") as fh:
        head = fh.read(8)
    if head != PNG_SIGNATURE:
        raise ValueError(
            "not a PNG file: first 8 bytes are %r, expected the PNG "
            "signature" % head
        )


def check_dimensions(path):
    """Read the IHDR chunk and require exactly 1024x1024 pixels.

    Returns the actual (width, height) so the caller can report them.
    A PNG's IHDR starts at byte 16: 4-byte length, 4-byte type "IHDR",
    then width and height as big-endian 32-bit integers.
    """
    with open(path, "rb") as fh:
        header = fh.read(33)
    if len(header) < 33 or header[12:16] != b"IHDR":
        raise ValueError("missing IHDR chunk: not a well-formed PNG")
    width, height = struct.unpack(">II", header[16:24])
    if (width, height) != (EXPECTED_WIDTH, EXPECTED_HEIGHT):
        raise ValueError(
            "wrong dimensions: image is %dx%d, expected %dx%d"
            % (width, height, EXPECTED_WIDTH, EXPECTED_HEIGHT)
        )
    return width, height


def publish():
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "entry.png")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    target = os.path.join(out_dir, "entry.png")

    if not os.path.isfile(source):
        print("error: entry.png not found next to main.py", file=sys.stderr)
        return 1
    try:
        check_png(source)
    except (OSError, ValueError) as exc:
        print("error: source failed PNG signature check: %s" % exc,
              file=sys.stderr)
        return 1
    try:
        width, height = check_dimensions(source)
    except (OSError, ValueError) as exc:
        print("error: source failed dimension check: %s" % exc,
              file=sys.stderr)
        return 1

    os.makedirs(out_dir, exist_ok=True)
    with open(source, "rb") as src, open(target, "wb") as dst:
        while True:
            block = src.read(CHUNK)
            if not block:
                break
            dst.write(block)

    if fingerprint(target) != fingerprint(source):
        print("error: written entry.png does not match the source",
              file=sys.stderr)
        return 1
    print("wrote %s (%d bytes, %dx%d, sha256 %s)"
          % (target, os.path.getsize(target), width, height,
             fingerprint(target)))
    return 0


if __name__ == "__main__":
    sys.exit(publish())
