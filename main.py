#!/usr/bin/env python3
"""One Line, No Mercy: Roast Your Wi-Fi — make.fun entry.

Prints the roast to stdout and writes it to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output). The bounty requires a single line of at most 180
characters, roasting the entrant's own home Wi-Fi.
"""

import os
import sys

LINE = "My Wi-Fi has quietly quit: full bars, zero internet, and a buffering wheel that now has tenure and a pension plan."

MAX_CHARS = 180


def main() -> int:
    line = LINE.strip()
    if not line:
        print("error: roast line is empty", file=sys.stderr)
        return 1
    if "\n" in line or "\r" in line:
        print("error: roast must be a single line", file=sys.stderr)
        return 1
    if len(line) > MAX_CHARS:
        print(
            f"error: roast is {len(line)} chars, over the {MAX_CHARS} limit",
            file=sys.stderr,
        )
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    entry_path = os.path.join(out_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as f:
        f.write(line + "\n")
    # Read the deliverable back: never print a line the file does not hold.
    with open(entry_path, encoding="utf-8") as f:
        if f.read() != line + "\n":
            print("error: entry.txt does not match the validated line", file=sys.stderr)
            return 1
    print(line)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
