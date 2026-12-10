#!/usr/bin/env python3
"""Write the 3 a.m. refactor commit message to /output/entry.txt.

One line, fixed text, standard library only. No clock, no network, no randomness.
"""

import os

ENTRY = (
    "refactor(3am): moved every TODO in the repo into one file called "
    "later.py so the future finally has a single address"
)


def main() -> None:
    # Gate check, mirroring the scorer: UTF-8 text, 1-160 chars, not only whitespace.
    assert 1 <= len(ENTRY) <= 160, f"entry is {len(ENTRY)} chars"
    assert ENTRY.strip(), "entry is only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
