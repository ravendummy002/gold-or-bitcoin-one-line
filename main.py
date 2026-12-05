#!/usr/bin/env python3
"""Gold or Bitcoin: One Line, One Year Out.

Writes a single original line to /output/entry.txt: gold is the better
store of value a year from today, because the buyers who matter most --
central banks -- bought a net 321 tonnes in Q3 2026 (World Gold Council)
while Bitcoin lost 30% of its value in 45 hours on a quantum-cryptography
scare, and gold still wins even 34% below its own January peak.
"""

import os

LINE = (
    "Gold: central banks bought 321 tonnes in Q3 while Bitcoin lost 30% "
    "in 45 hours \u2014 patient buyers win, even 34% off January's peak."
)


def main():
    # Gate self-check: one line, 1-140 UTF-8 characters, no newline inside.
    assert 1 <= len(LINE) <= 140, f"entry is {len(LINE)} chars"
    assert "\n" not in LINE and "\r" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
