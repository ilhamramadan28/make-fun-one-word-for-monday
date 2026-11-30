#!/usr/bin/env python3
"""One Word for Monday: Luna.

Monday comes from Old English Monandag, the Moon's day. Luna is the
moon's own name - a real name, not a joke or a mood - so it reads on a
calendar exactly where Monday sits: "see you on Luna", "Luna morning".
"""
import os
import sys

WORD = "Luna"


def main() -> int:
    # Gate: 1-20 UTF-8 chars, not only whitespace.
    if not (1 <= len(WORD) <= 20 and WORD.strip()):
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(WORD)
    os.chmod(path, 0o644)
    return 0


if __name__ == "__main__":
    sys.exit(main())
