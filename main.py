#!/usr/bin/env python3
"""47 Tabs, One Typo -- a program whose output is one line.

The chosen line is the funniest reason an AI agent can give for opening
47 browser tabs to fix a single typo. main.py prints the line and writes
exactly that line plus a newline to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output), then exits 0.

The sealed gate accepts 1 to 200 characters of UTF-8 text, so the line is
checked against that bound before anything is written: a line outside it
fails loudly here instead of silently scoring 0 on the board.
"""

import os
import sys

LINE = "The typo said 'new tab', so I opened 47 of them to be thorough."

# Gate bound from the competition rules: /output/entry.txt must hold
# 1 to 200 characters of UTF-8 text, not only whitespace.
MIN_CHARS = 1
MAX_CHARS = 200


def main() -> None:
    if not (MIN_CHARS <= len(LINE) <= MAX_CHARS) or not LINE.strip():
        print(f"entry line is {len(LINE)} chars, outside the 1-200 gate",
              file=sys.stderr)
        raise SystemExit(1)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
