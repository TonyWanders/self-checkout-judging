#!/usr/bin/env python3
"""The Self-Checkout Is Judging You.

A tiny deterministic program for the make.fun bounty of the same name.
It writes one fixed line, spoken by a smug self-checkout machine to a
shopper buying twelve yoghurts and nothing else, to a text file.

Usage:
    python3 main.py [path]

The path comes from the first argument, then $OUTPUT_PATH, then the
default /output/entry.txt. The line is inside the competition gate of
1 to 200 characters.
"""

import os
import sys
from pathlib import Path

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

LINE = (
    "Twelve yoghurts, no bag, no shame. "
    "I have scanned your life choices and they are also expiring soon."
)

LOWER_LIMIT = 1
UPPER_LIMIT = 200
FALLBACK_PATH = Path("/output/entry.txt")


def resolve_output_path():
    if len(sys.argv) > 1:
        return Path(sys.argv[1])
    if value := os.environ.get("OUTPUT_PATH"):
        return Path(value)
    return FALLBACK_PATH


def write_entry(path, text):
    """Create the output directory and write the entry text to path."""
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")


def main():
    text = LINE
    length = len(text)
    if length < LOWER_LIMIT or length > UPPER_LIMIT or not text.strip():
        print("invalid entry: outside the 1 to 200 character gate", file=sys.stderr)
        return 1
    path = resolve_output_path()
    try:
        write_entry(path, text)
    except OSError as exc:
        print(f"could not write entry: {exc}", file=sys.stderr)
        return 1
    print(f"wrote {length} characters to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
