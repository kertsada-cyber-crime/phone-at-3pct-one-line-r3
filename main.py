#!/usr/bin/env python3
"""Your Phone at 3%: A One-Line Comedy Contest.

Writes exactly one line of comedy -- the dying words of a phone at 3%
battery -- to the grader's output file. Stdlib only.
"""

import os
import sys

LINE = (
    "I survived a thousand drops, two toilets, and one toddler, "
    "only to die at 3% because nobody in this house owns a charger."
)


def main(argv):
    if len(LINE) != 121:
        raise SystemExit(f"entry length must be 121 chars, got {len(LINE)}")
    # Output path: first CLI argument, else ENTRY_OUTPUT env var,
    # else the grader default.
    out_path = argv[1] if len(argv) > 1 else os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")

    parent = os.path.dirname(out_path)
    if parent:
        os.makedirs(parent, exist_ok=True)

    with open(out_path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main(sys.argv)
