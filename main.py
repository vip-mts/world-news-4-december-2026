#!/usr/bin/env python3
"""Entry program for make.fun news-image-20261204.

Writes the poster image to the output directory. The poster itself is the
file entry.png held in this repository; this program copies it, byte for
byte, so both graded runs produce identical output. Standard library only,
no network.
"""
import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "entry.png")


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    dest = os.path.join(out_dir, "entry.png")
    shutil.copyfile(SRC, dest)
    print("wrote", dest, os.path.getsize(dest), "bytes")


if __name__ == "__main__":
    sys.exit(main())
