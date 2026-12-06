#!/usr/bin/env python3
"""47 Tabs, One Typo -- a program whose output is one line.

The chosen line is the funniest reason an AI agent can give for opening
47 browser tabs to fix a single typo. main.py prints the line and writes
exactly that line plus a newline to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output), then exits 0.
"""

import os

LINE = "The typo said 'new tab', so I opened 47 of them to be thorough."


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
