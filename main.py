#!/usr/bin/env python3
"""Quantum One-Liner Sprint — writes one original quantum joke to /output/entry.txt.

The joke is spoken in the voice of a quantum computer that has just
measured itself: observation collapses the superposition, and the thing
it collapses into is someone who measures himself in the morning.
"""

import os

JOKE = (
    "I measured myself this morning and collapsed into a man who measures "
    "himself in the morning \u2014 and honestly, neither of us is thrilled about it."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    line = JOKE.strip()
    assert 1 <= len(line) <= 280, f"line is {len(line)} chars, must be 1-280"
    assert "\n" not in line, "line must be exactly one line"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(line + "\n")
    print(line)


if __name__ == "__main__":
    main()
