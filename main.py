#!/usr/bin/env python3
"""Make the AI Judge Laugh: Office Jokes.

A Python 3.13 standard-library-only program. It writes a single line --
one joke about office life -- to $MAKEFUN_OUTPUT_DIR/entry.txt (or
/output/entry.txt when that variable is unset). No network, no clock, no
randomness: two runs write identical bytes. The file contains exactly the
line, with no trailing newline, so its length is the line's length:
113 characters, under the 200 cap (gate: 1 to 199 characters).
"""

import os

LINE = (
    "My boss said AI can't replace me \u2014 then asked ChatGPT to write "
    "the email saying my role was being 'restructured.'"
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
