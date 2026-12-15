#!/usr/bin/env python3
"""When the Mountain Calls: ships the ASCII roguelike page."""
import os
import shutil
from pathlib import Path

page = Path(__file__).resolve().parent / "index.html"
html = page.read_text(encoding="utf-8")
assert "When the Mountain Calls" in html, "the game page ships"
assert "'@'" in html, "the adventurer is drawn as @"
assert "relic" in html and "seed" in html, "seeded quest present"
out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
out.mkdir(parents=True, exist_ok=True)
shutil.copyfile(page, out / "index.html")
(out / "entry.txt").write_text(
    "When the Mountain Calls: open index.html, pick a seed, "
    "take gear (R/L/B), recover the relic (*), return to the gate (G).\n",
    encoding="utf-8")
print("the mountain calls; index.html shipped")
# Revised: seeded pass, gear gates, relic return.
