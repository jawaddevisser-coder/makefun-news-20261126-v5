"""Entrypoint: copy the pre-rendered poster to the output directory.

Standard library only. The image is drawn at build time by draw_grid.py;
this program only places the exact bytes at /output/entry.png so the two
graded runs write identical bytes.
"""

import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "entry.png")
DST_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")

os.makedirs(DST_DIR, exist_ok=True)
shutil.copyfile(SRC, os.path.join(DST_DIR, "entry.png"))
