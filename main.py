#!/usr/bin/env python3
"""Lost Sock entry: write one status update in the voice of a lost sock.

v2: entry assembled from SETUP + PUNCH fragments; validate() enforces
the sealed gate (UTF-8 text, 1-120 characters, not only whitespace).
"""
import os

SETUP = "Day 47 behind the dryer. My partner got the foot. I got the lint, the dust,"
PUNCH = "and a spider who charges rent."
MAX_CHARS = 120


def assemble():
    return SETUP + " " + PUNCH


def validate(text):
    assert isinstance(text, str)
    assert 1 <= len(text) <= MAX_CHARS, f"entry length {len(text)} outside 1-120"
    assert text.strip(), "entry is only whitespace"
    text.encode("utf-8")
    return text


def main():
    line = validate(assemble())
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
