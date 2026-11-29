#!/usr/bin/env python3
"""Render FTW's mark, Planbandet (assets/mark.svg, the brand kit's ftw-icon-bleed.svg), to every PNG the plugin ships.

Run from the repository root: python3 scripts/render-mark.py
Needs Google Chrome or Chromium (set CHROME to its path if it is elsewhere) and Pillow.
Chrome draws the SVG once at 1024 px; Pillow scales it down and drops the alpha channel,
so every PNG is square, opaque and full bleed. Changing a PNG in openai/package means a new
OpenAI submission: raise the version and update openai/SHA256SUMS.
"""
import os
import pathlib
import shutil
import subprocess
import sys
import tempfile

from PIL import Image

ROOT = pathlib.Path(__file__).resolve().parent.parent
SOURCE = ROOT / "assets/mark.svg"
OUTPUTS = {
    "assets/logo.png": 512,
    "assets/icon.png": 96,
    "openai/package/assets/ftw-icon-512.png": 512,
    "openai/package/assets/ftw-icon-96.png": 96,
}


def chrome():
    for c in [os.environ.get("CHROME"), "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
              shutil.which("google-chrome"), shutil.which("chromium"), shutil.which("chromium-browser")]:
        if c and pathlib.Path(c).exists():
            return c
    sys.exit("no Chrome found; set CHROME to its path")


with tempfile.TemporaryDirectory() as tmp:
    page = pathlib.Path(tmp) / "mark.html"
    page.write_text('<!doctype html><html><body style="margin:0">'
                    f'<img src="{SOURCE.as_uri()}" width="1024" height="1024" style="display:block">'
                    "</body></html>")
    shot = pathlib.Path(tmp) / "mark.png"
    subprocess.run([chrome(), "--headless=new", "--disable-gpu", "--hide-scrollbars",
                    "--force-device-scale-factor=1", "--window-size=1024,1024",
                    f"--user-data-dir={tmp}/profile", f"--screenshot={shot}", page.as_uri()],
                   check=True, capture_output=True)
    full = Image.open(shot).convert("RGB")
    if full.size != (1024, 1024):
        sys.exit(f"Chrome drew {full.size}, not 1024 x 1024")
    for rel, size in OUTPUTS.items():
        img = full if size == 1024 else full.resize((size, size), Image.LANCZOS)
        img.save(ROOT / rel, optimize=True)
        print(f"{rel}: {size} x {size}")
