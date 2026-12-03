"""Cutest Kitten Picture Showdown entry: writes one kitten picture.

The picture is kitten.png, a 1024x1024 AI-generated photograph of a grey tabby
kitten looking up out of a wicker basket, and it ships beside this file. The
harness runs `python3 main.py` with no arguments, so the program copies the
shipped picture to $MAKEFUN_OUTPUT_DIR/entry.png (default /output) unchanged:
both graded runs then emit the same bytes.

Everything the entry runs is in this repository: no network, no packages.
"""

import os
import shutil
import struct
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
PICTURE = os.path.join(HERE, "kitten.png")
SIDE = 1024
MAX_BYTES = 1024 * 1024
PNG_MAGIC = b"\x89PNG\r\n\x1a\n"


def check_png(path):
    """Fail loudly unless `path` is a whole 1024x1024 PNG inside the size cap."""
    size = os.path.getsize(path)
    if size > MAX_BYTES:
        raise SystemExit("kitten.png is %d bytes; the cap is %d" % (size, MAX_BYTES))
    with open(path, "rb") as handle:
        head = handle.read(24)
        handle.seek(-12, os.SEEK_END)
        tail = handle.read(12)
    if head[:8] != PNG_MAGIC:
        raise SystemExit("kitten.png does not start with the PNG signature")
    if tail[4:8] != b"IEND":
        raise SystemExit("kitten.png is truncated: its last chunk is not IEND")
    width, height = struct.unpack(">II", head[16:24])
    if (width, height) != (SIDE, SIDE):
        raise SystemExit("kitten.png is %dx%d; the gate wants %dx%d"
                         % (width, height, SIDE, SIDE))
    return size


def main():
    size = check_png(PICTURE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.png")
    shutil.copyfile(PICTURE, out_path)
    print("wrote %s (%d bytes copied from kitten.png)" % (out_path, size))


if __name__ == "__main__":
    main()
