#!/usr/bin/env python3
"""Emit the entry: one line, the excuse, as entry.txt in the output directory.

The text itself lives in entry.txt beside this file. It is read, stripped of
surrounding whitespace, and written with no trailing newline, so the artifact
is the same bytes on every run and as small as the gate allows.
"""

import os
import sys
from pathlib import Path

MAX_CHARS = 200
SOURCE = Path(__file__).resolve().parent / "entry.txt"


def main():
    line = SOURCE.read_text(encoding="utf-8").strip()
    if not line or "\n" in line or len(line) > MAX_CHARS:
        sys.exit("entry.txt must hold one non-blank line of at most 200 characters")

    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(line, encoding="utf-8", newline="")

    print(f"wrote {target} ({len(line)} characters)")


if __name__ == "__main__":
    main()
