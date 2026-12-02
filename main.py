"""Dinner Table Argument Line V2.

Writes a single sharp, funny sentence stating an unpopular food
opinion to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).

The angle: the gravy boat as the table's loaded gun. One careless
pour drowns the whole roast while everyone at the table pretends
nothing happened. It is a concrete object (the gravy boat) doing one
specific surprising thing (acting like a loaded gun) in a vivid scene
(the roast drowning mid-meal) -- the pattern the paid-board winners
use, instead of a generic category take about secret recipes.
"""

import os

LINE = (
    "The gravy boat is the table's loaded gun: one careless pour "
    "and the whole roast is drowning while everyone pretends it's fine."
)

MAX_CHARS = 180
MAX_WORDS = 25


def normalise(line):
    """Collapse runs of whitespace to single spaces; the entry must stay one line."""
    return " ".join(line.split())


def validate(line):
    """Keep the entry inside the competition gate: 1-180 chars, one sentence."""
    text = normalise(line.strip())
    if not text or len(text) > MAX_CHARS:
        raise ValueError("line outside 1-180 character gate")
    if len(text.split()) > MAX_WORDS:
        raise ValueError("line over 25 words")
    if text.count(".") != 1 or not text.endswith("."):
        raise ValueError("line must be exactly one sentence")
    if "\n" in text or "\r" in text:
        raise ValueError("line must be a single line")
    if any(mark in text for mark in ("!", "?")):
        raise ValueError("line must end with a single period, no other sentence marks")
    return text


def main():
    line = validate(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "wb") as f:
        f.write(line.encode("utf-8"))
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
