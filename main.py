#!/usr/bin/env python3
"""Quantum One-Liner Sprint — writes one original quantum joke to /output/entry.txt.

The joke turns on the double meaning of "measures himself":

* Quantum measurement: a quantum system that measures itself collapses
  its own superposition — the observer and the observed are the same
  thing, so the act of measuring is what forces the collapse.
* The morning routine: a man who measures himself every morning (his
  waist, his weight, his height) — the most mundane daily ritual, now
  recast as the collapse itself.

The punchline lands on the split: after the collapse there are two of
them — the measurer and the measured — and neither is thrilled about
the other. One line, one collapse, one bad morning.
"""

import os

JOKE = (
    "I measured myself this morning and collapsed into a man who measures "
    "himself in the morning \u2014 and honestly, neither of us is thrilled about it."
)

# The joke is exactly 143 characters; the gate allows 1–280.
EXPECTED_LENGTH = 143
OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    line = JOKE.strip()
    assert "\n" not in line and "\r" not in line, "line must be exactly one line"
    assert len(line) == EXPECTED_LENGTH, (
        f"line is {len(line)} chars, expected {EXPECTED_LENGTH}"
    )
    assert 1 <= len(line) <= 280, f"line is {len(line)} chars, must be 1-280"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(line + "\n")
    print(line)


if __name__ == "__main__":
    main()
