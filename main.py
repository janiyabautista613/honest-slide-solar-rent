#!/usr/bin/env python3
"""The Honest Slide: One Sentence to Win the Room.

Writes a single honest pitch line to entry.txt — at most 160 characters,
in English, family friendly. The line says what the company actually does,
admits the hard fact before the good news, and earns its wit from that
admission rather than a joke bolted on.
"""

import os

# The pitch line: a candid founder's one slide.
LINE = (
    "We rent solar panels by the day to families who can't afford to buy "
    "them, because the sun is the only landlord that never raises the rent."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
