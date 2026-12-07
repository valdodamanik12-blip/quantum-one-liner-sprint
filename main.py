#!/usr/bin/env python3
"""Quantum One-Liner Sprint — writes one funny quantum line to /output/entry.txt.

The line is fixed and deterministic: the same bytes on every run, no
network, no randomness, no input. The joke is first-person, as the
quantum computer itself: an IRS audit is a measurement, and a
measurement collapses the superposition — so it refuses to be audited.
"""

import os

MAX_CHARS = 280

LINE = (
    "I filed my taxes in superposition: I owe the IRS $0 and $40,000 "
    "at the same time, and I refuse to be audited \u2014 observation "
    "changes the outcome."
)


def main() -> None:
    text = LINE.strip()
    assert 1 <= len(text) <= MAX_CHARS, f"line is {len(text)} chars, must be 1-280"
    assert text.strip(), "line must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(text)


if __name__ == "__main__":
    main()
