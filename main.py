#!/usr/bin/env python3
"""Funniest Loading Screen Tip for Real Life Wins — make.fun entry.
Writes one loading screen tip of at most 25 words to /output/entry.txt
and prints it.
"""
import pathlib

TEXT = "Tip: Adulting is waiting for laundry, dishes, and replies to respawn — save often, hydrate, and never trust a clear inbox."

pathlib.Path("/output").mkdir(parents=True, exist_ok=True)
pathlib.Path("/output/entry.txt").write_text(TEXT, encoding="utf-8")
# Read back what was written, so the printed line is exactly the entry.
print(pathlib.Path("/output/entry.txt").read_text(encoding="utf-8"))
