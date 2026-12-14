#!/usr/bin/env python3
"""Bitcoin Next Friday: One Number, One Reason.

Writes one line to /output/entry.txt: a single exact Bitcoin USD price
for next Friday (18 Dec 2026) and the one reason behind it.
The gate allows 1-160 UTF-8 characters.
"""

import os

CALL = (
    "Bitcoin $47,850 next Friday: monthly options expire that day; "
    "pinned near max pain after a 26% monthly slide, dealer hedging "
    "sells rallies into the print."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(CALL)


if __name__ == "__main__":
    main()
