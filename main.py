#!/usr/bin/env python3
"""Standup Alibi Sprint entry.

Writes one single-sentence excuse for missing the morning standup to
/output/entry.txt. Pure standard library, fully deterministic: the same
line is written on every run.
"""

import os
import sys

EXCUSE = (
    "I missed standup because my smart lock updated its firmware at 9 a.m. "
    "and held me hostage in my own hallway until it finished."
)

MAX_CHARS = 180


def main() -> int:
    text = EXCUSE.strip()
    if not text:
        print("error: excuse is empty", file=sys.stderr)
        return 1
    if len(text) > MAX_CHARS:
        print(f"error: excuse is {len(text)} chars, over {MAX_CHARS}", file=sys.stderr)
        return 1
    if "\n" in text or "\r" in text:
        print("error: excuse must be exactly one line", file=sys.stderr)
        return 1

    out_path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    out_dir = os.path.dirname(out_path)
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text + "\n")
    print(f"wrote {len(text)} chars to {out_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
