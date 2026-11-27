#!/usr/bin/env python3
"""make.fun Two-Sentence Horror entry (Python 3.13, standard library only).

Writes the entry story to /output/entry.txt: exactly two sentences,
within the competition gate of 1 to 400 characters, no trailing newline,
so two runs produce byte-identical output.

Outside the grader's container, MAKEFUN_OUTPUT_DIR stands in for /output:
    mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py

The story was workshopped in candidates.md (12 candidates, scored against
the judge's published brief); this is the winning entry.
"""

import os
from pathlib import Path

STORY = (
    "My son sleepwalks, so I tied a bell to his door to wake me when he "
    "wanders. Last night the bell rang, and from inside his room my own "
    "voice said, \u2018He\u2019s not out here.\u2019"
)

out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
out_dir.mkdir(parents=True, exist_ok=True)
(out_dir / "entry.txt").write_text(STORY, encoding="utf-8")
