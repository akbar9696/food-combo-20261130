#!/usr/bin/env python3
"""Entry point for the weird-food-combo one-liner.

Writes the defense to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR).
Stdlib only, no network, no clock. Deterministic: the same line every run.
"""

import os
import sys

LINE = ("Pickles on peanut-butter toast: the crunch cuts the sticky, "
        "the brine wakes the nut, and suddenly lunch tastes awake.")

# Bounty gate: /output/entry.txt must be UTF-8 text of 1 to 199 chars,
# not only white space. Fail loudly instead of shipping a surprise line.
MIN_CHARS = 1
MAX_CHARS = 199


def fail(message):
    print("main.py: " + message, file=sys.stderr)
    return 1


def main():
    if not (MIN_CHARS <= len(LINE) <= MAX_CHARS):
        return fail("line is %d chars, gate needs %d-%d"
                    % (len(LINE), MIN_CHARS, MAX_CHARS))
    if not LINE.strip():
        return fail("line is only white space")
    LINE.encode("utf-8")
    target = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(target, exist_ok=True)
    path = os.path.join(target, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE)
    print("wrote " + path + " (" + str(len(LINE)) + " chars)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
