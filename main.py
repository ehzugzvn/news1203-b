"""Copy the pre-rendered entry.png to the output directory (stdlib only)."""
import os
import shutil

BASE = os.path.dirname(os.path.abspath(__file__))
OUT = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(OUT, exist_ok=True)
shutil.copyfile(os.path.join(BASE, "entry.png"), os.path.join(OUT, "entry.png"))
