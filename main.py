#!/usr/bin/env python3
"""The 2 AM fridge excuse: one guilty line, written to /output/entry.txt."""

import os
import sys

# Twelve words: an apology that turns into a filter-change ransom note.
# The fridge confesses nothing until its filter is changed.
LINE = "Sorry. Change my filter and I'll tell you where the pudding went."
MAX_CHARS = 100
MAX_WORDS = 15


def checked_bytes() -> bytes:
    # Enforce the gate (1-100 chars) and the judge cap (15 words).
    if not 1 <= len(LINE) <= MAX_CHARS:
        raise ValueError("gate wants 1..100 characters")
    if len(LINE.split()) > MAX_WORDS:
        raise ValueError("judge brief caps the line at 15 words")
    if LINE != LINE.strip() or "\n" in LINE or "\r" in LINE:
        raise ValueError("exactly one clean line")
    return LINE.encode("utf-8")


def main(argv: list[str]) -> int:
    target = argv[1] if len(argv) > 1 else "/output/entry.txt"
    folder = os.path.dirname(os.path.abspath(target))
    os.makedirs(folder, exist_ok=True)
    with open(target, "wb") as fh:
        fh.write(checked_bytes())
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
