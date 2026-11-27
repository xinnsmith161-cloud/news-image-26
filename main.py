#!/usr/bin/env python3
"""Write the front-page image to /output/entry.png.

The image is held in this repository as entry.png; this program copies
its exact bytes to the output path. No network, no randomness: every
run writes the same bytes.
"""

import os
import shutil


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    outdir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(outdir, exist_ok=True)
    dst = os.path.join(outdir, "entry.png")
    with open(src, "rb") as fsrc, open(dst, "wb") as fdst:
        shutil.copyfileobj(fsrc, fdst)


if __name__ == "__main__":
    main()
