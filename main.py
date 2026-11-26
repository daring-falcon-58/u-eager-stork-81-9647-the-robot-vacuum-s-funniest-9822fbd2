#!/usr/bin/env python3
"""The Robot Vacuum's Funniest Excuse — entry program.

Writes the tournament-winning excuse (112 characters) to /output/entry.txt.
The line was chosen from 40 candidates by a head-to-head tournament scored
on the judge persona's criteria in order (see tournament.md and README.md).
"""

import os

WINNING_LINE = (
    "I sucked up a sock and now the manual says I'm a laundry appliance. "
    "I refuse to work outside my job description."
)


def main() -> None:
    line = WINNING_LINE.strip()
    assert 1 <= len(line) <= 120, f"line is {len(line)} chars, must be 1-120"
    assert "\n" not in line, "entry must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)
    # Read-back verification: the file on disk must hold the exact winning
    # line at the exact character count, or the entry is not submitted.
    with open("/output/entry.txt", "r", encoding="utf-8") as f:
        written = f.read()
    assert written == line, "read-back mismatch: entry.txt != winning line"
    assert 1 <= len(written) <= 120, f"written file is {len(written)} chars"


if __name__ == "__main__":
    main()
