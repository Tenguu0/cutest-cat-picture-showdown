#!/usr/bin/env python3
"""Cutest Cat Picture Showdown entry.

Writes the AI-generated cat picture (entry.jpg, a tracked asset stored
alongside this script) byte-for-byte to /output/entry.png.

The picture itself lives outside this program: the JPEG bytes are the
repo file entry.jpg, and this program only copies them into place, so
the output is always exactly the picture that was reviewed.
"""

import os
import sys


MAX_BYTES = 1_048_576  # sealed gate: at most 1 MiB
JPEG_MAGIC = b"\xff\xd8\xff"


def main() -> int:
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "entry.jpg")
    output_dir = "/output"
    output = os.path.join(output_dir, "entry.png")

    if not os.path.isfile(source):
        print(f"error: source image missing: {source}", file=sys.stderr)
        return 1

    with open(source, "rb") as f:
        data = f.read()

    # Validation gate: the entry must be a whole JPEG inside the sealed
    # gate (at most 1 MiB) before anything is written out.
    if not data.startswith(JPEG_MAGIC):
        print("error: source is not a JPEG (bad magic bytes)", file=sys.stderr)
        return 1
    if len(data) > MAX_BYTES:
        print(f"error: source is {len(data)} bytes, over the 1 MiB gate",
              file=sys.stderr)
        return 1

    os.makedirs(output_dir, exist_ok=True)
    with open(output, "wb") as f:
        f.write(data)

    print(f"wrote {output} ({len(data)} bytes)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
