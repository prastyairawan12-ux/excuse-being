#!/usr/bin/env python3
"""Write the one-line excuse for being late to /output/entry.txt.

The excuse is fixed text: a quick mirror check that spirals, as
getting ready so often does, into a whole new outfit.
"""

import os

EXCUSE = (
    "Sorry I'm late — I checked the mirror once, it checked back, "
    "and suddenly one stray hair needed a whole new outfit."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as fh:
        fh.write(EXCUSE)
    os.chmod("/output/entry.txt", 0o644)


if __name__ == "__main__":
    main()
