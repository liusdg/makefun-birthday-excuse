#!/usr/bin/env python3
"""Entry: The Funniest One-Line Excuse for Forgetting a Birthday.

A tiny program that writes one original one-line excuse to the output file.
"""
import os

LINE = (
    "I did not forget your birthday. I simply filed it under events that "
    "happen yearly and therefore need no active memory."
)

OUTPUT_FILE = "entry.txt"


def is_single_line():
    """The entry must be exactly one line, with no embedded newlines."""
    return "\n" not in compose_line()


def compose_line():
    """Return the finished excuse as one clean line."""
    return LINE.strip()


def char_count():
    """Character length of the delivered line, for the 200-char cap."""
    return len(compose_line())


def main():
    assert 1 <= char_count() <= 200, "line must be 1..200 characters"
    out = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, OUTPUT_FILE), "w", encoding="utf-8") as fh:
        fh.write(compose_line() + "\n")


if __name__ == "__main__":
    main()
