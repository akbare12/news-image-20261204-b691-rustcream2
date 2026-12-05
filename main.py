#!/usr/bin/env python3
"""Copy the pre-rendered entry image to the output directory (stdlib only)."""
import os
import shutil

SRC = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
DST = os.path.join(os.environ.get("MAKEFUN_OUTPUT_DIR", "out"), "entry.png")


def main():
    out_dir = os.path.dirname(DST)
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)
    shutil.copyfile(SRC, DST)


if __name__ == "__main__":
    main()
