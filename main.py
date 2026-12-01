#!/usr/bin/env python3
"""Standup Alibi Sprint entry: write one excuse line to /output/entry.txt.

Pure stdlib, deterministic: the same line on every run.
"""

import os
import sys

LINE = (
    "Sorry I missed standup \u2014 I got stuck behind a hearse, a wedding car "
    "and a tractor on a single-lane road, and honestly I respected the commitment."
)


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    text = LINE.strip()
    if not 1 <= len(text) <= 180:
        print(f"entry length {len(text)} outside gate 1-180", file=sys.stderr)
        return 1
    if text != text.splitlines()[0]:
        print("entry must be a single line", file=sys.stderr)
        return 1
    if not text.endswith("."):
        print("entry must be one sentence ending in a full stop", file=sys.stderr)
        return 1
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    with open(path, encoding="utf-8") as f:
        assert f.read() == text
    print(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
