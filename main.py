#!/usr/bin/env python3
"""Your houseplant's one-line review of you.

Writes a single line — the plant's own performance review of its owner —
to $MAKEFUN_OUTPUT_DIR/entry.txt (program/v1 harness).
"""
import os
import sys

LINE = "You moved me to the dark corner 'for the aesthetic' \u2014 now my yellowing leaves ARE the aesthetic, and you're still taking credit."

def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        print("MAKEFUN_OUTPUT_DIR is not set", file=sys.stderr)
        return 1
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
