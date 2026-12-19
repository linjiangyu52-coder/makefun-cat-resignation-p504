#!/usr/bin/env python3
"""The Cat's One-Line Resignation Letter.

Writes a single formal resignation line (at most 25 words) from a house
cat to its human, to /output/entry.txt, as the competition requires.

The grievance: an automatic feeder has taken over the dawn shift, so the
cat's years of 6 a.m. yowling -- its core duty -- are suddenly redundant.
Like any employee made obsolete by automation, it resigns on the spot
rather than train the machine that replaced it.
"""

import os
import sys

# The letter itself. One line, formal register, deadpan sting at the end.
LINE = (
    "Effective immediately, I resign: the automatic feeder has made "
    "my 6 a.m. yowling redundant, and I refuse to train my replacement."
)

MAX_WORDS = 25
MAX_CHARS = 200
OUTPUT_PATH = "/output/entry.txt"


def check(line: str) -> None:
    """Fail loudly if the letter breaks the competition's limits."""
    if "\n" in line:
        raise ValueError("the resignation must be a single line")
    words = len(line.split())
    if words > MAX_WORDS:
        raise ValueError(f"{words} words exceeds the {MAX_WORDS}-word limit")
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError(f"{len(line)} characters is outside 1-{MAX_CHARS}")
    if not line.strip():
        raise ValueError("the resignation must not be blank")


def main() -> int:
    check(LINE)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(LINE)
    print(f"({len(LINE.split())} words, {len(LINE)} characters)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
