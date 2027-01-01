#!/usr/bin/env python3
"""Write the stamped build log exactly as the site returned it.

The text lives in build.txt beside this file: the latest the_build
from the founder run, word for word, day stamp included. It is
refreshed after each further stamped day.
"""
import os
import re
import sys


def main() -> int:
    here = os.path.dirname(os.path.abspath(__file__))
    with open(os.path.join(here, "build.txt"), encoding="utf-8") as fh:
        text = fh.read().strip()
    if not 1 <= len(text) <= 1000:
        print(f"build log must be 1..1000 characters, got {len(text)}", file=sys.stderr)
        return 1
    if "PLACEHOLDER" in text or "http://" in text or "https://" in text:
        print("build log still holds a placeholder or a link", file=sys.stderr)
        return 1
    if any(ord(ch) < 32 and ch not in "\n\t" for ch in text):
        print("build log holds control characters", file=sys.stderr)
        return 1
    # Each finished day carries a stamp like "Day 2, RIBBON."; a log
    # without at least one stamped day is not the site's record.
    if not re.search(r"^Day \d+, [A-Z]+\.", text, re.MULTILINE):
        print("build log carries no day stamp", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
