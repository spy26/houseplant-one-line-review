#!/usr/bin/env python3
"""Your houseplant's one-line review of you.

Writes a single line — the plant's own performance review of its owner —
to $MAKEFUN_OUTPUT_DIR/entry.txt (program/v1 harness).
"""
import hashlib
import os
import sys

LINE = "You moved me to the dark corner 'for the aesthetic' \u2014 now my yellowing leaves ARE the aesthetic, and you take the credit."

MAX_CHARS = 199  # competition cap: a single line, no more than 199 characters


def validate_entry(line: str) -> str:
    """Gate-check the entry the same way the harness does, before writing it.

    Returns the line unchanged when it passes; raises ValueError otherwise.
    """
    if not line or not line.strip():
        raise ValueError("entry is empty")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if len(line) > MAX_CHARS:
        raise ValueError(f"entry is {len(line)} chars, over the {MAX_CHARS} cap")
    line.encode("utf-8").decode("utf-8")  # must round-trip as UTF-8
    if "my" not in line.lower() and " i " not in f" {line.lower()} ":
        raise ValueError("entry is not in the plant's own voice (no first person)")
    return line

def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        print("MAKEFUN_OUTPUT_DIR is not set", file=sys.stderr)
        return 1
    line = validate_entry(LINE)
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(line + "\n")
    digest = hashlib.sha256(line.encode("utf-8")).hexdigest()
    print(f"chars={len(line)} bytes={len(line.encode('utf-8'))} sha256={digest}")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
