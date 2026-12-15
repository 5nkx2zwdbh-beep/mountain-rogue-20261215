#!/usr/bin/env python3
"""When the Mountain Calls: ship the ASCII roguelike page."""
import os
import shutil
from pathlib import Path

BLURB = (
    "When the Mountain Calls: open index.html, pick a seed, "
    "take gear (R/L/B), recover the relic (*), return to the gate (G)."
)


def main():
    page = Path(__file__).resolve().parent / "index.html"
    html = page.read_text(encoding="utf-8")
    assert "When the Mountain Calls" in html
    assert '"@"' in html and "relic" in html and "seed" in html
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(page, folder / "index.html")
    (folder / "entry.txt").write_text(BLURB + "\n", encoding="utf-8")
    print("the mountain calls; index.html shipped")


if __name__ == "__main__":
    main()
