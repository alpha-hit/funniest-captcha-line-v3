#!/usr/bin/env python3
"""Funniest CAPTCHA One-Liner — final-round entry (round 3 of 3).

The line: failing on purpose to prove you are human, because a bot
never misses a traffic light, while a human can spend four minutes
arguing with a crosswalk. One twist, one image, no self-counting.
"""

import hashlib
import os
import sys

LINE = (
    "I failed the CAPTCHA on purpose to prove I'm human \u2014 "
    "bots never miss a traffic light, but I just spent four "
    "minutes arguing with a crosswalk."
)

WORDS = 26
CHARS = 141


def word_count(text):
    return sum(1 for token in text.split() if token.strip("—") != "")


def check_line(text):
    if word_count(text) != WORDS:
        raise ValueError(f"word count {word_count(text)} != {WORDS}")
    if len(text) != CHARS:
        raise ValueError(f"char count {len(text)} != {CHARS}")
    if "CAPTCHA" not in text or "crosswalk" not in text:
        raise ValueError("line lost its twist words")
    return True


def store_line(text):
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        return None
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(text + "\n")
    with open(path, encoding="utf-8") as fh:
        stored = fh.read()
    if stored != text + "\n":
        raise ValueError("read-back mismatch in entry.txt")
    return path


def main():
    check_line(LINE)
    print(LINE)
    stored = store_line(LINE)
    if stored:
        digest = hashlib.md5(LINE.encode("utf-8")).hexdigest()
        print(f"entry.txt written ({len(LINE)} chars, md5 {digest})", file=sys.stderr)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
