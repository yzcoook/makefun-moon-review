#!/usr/bin/env python3
"""Write one line -- the Moon's review of Earth -- to /output/entry.txt.

Stdlib only, no network, deterministic: the same line every run.
"""

import os

LINE = "Four billion years of tides, and you finally looked up — then pointed a telescope at me instead of saying thanks."

# The gate requires one line of 1-140 characters: refuse to write anything else.
assert "\n" not in LINE and 1 <= len(LINE) <= 140, "entry line must be a single line of 1-140 characters"
assert LINE.strip() == LINE, "entry line must not start or end with whitespace"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
