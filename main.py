#!/usr/bin/env python3
"""The Moon Finally Answers Back.

Writes one line of text — the Moon's reply to everyone who has ever
stared up at it — to /output/entry.txt.

Stdlib only, deterministic: the same line every run.
"""

import os

LINE = (
    "You howl at me, wish on me, make promises at 3 a.m. \u2014 "
    "and in 4.5 billion years, not one of you has ever asked how I'm doing. "
    "I'm a rock."
)


def main() -> None:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
