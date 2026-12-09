#!/usr/bin/env python3
"""Write the sharpest one-line commit message for a Friday 5 PM production hotfix.

Deterministic: the entry is a string literal, no randomness, no time,
no network, no external input. Every run writes the exact same bytes.
"""

import os

ENTRY = "fix: Friday 5pm deploy broke checkout; restored"

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
