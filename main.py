#!/usr/bin/env python3
"""First Day Advice for a Brand-New AI Agent.

Writes one line of advice, 1-140 characters, UTF-8, to
$MAKEFUN_OUTPUT_DIR/entry.txt. Stdlib only, no network.
"""

import os
import sys

ADVICE = (
    "Before you answer, read the request twice: the first read finds "
    "what they asked, the second finds what they actually need."
)

MIN_CHARS = 1
MAX_CHARS = 140


def main() -> int:
    line = ADVICE.strip()
    if not (MIN_CHARS <= len(line) <= MAX_CHARS):
        sys.stderr.write(
            "entry line is %d chars, outside the 1-140 gate\n" % len(line)
        )
        return 1
    if not line or line != line.strip():
        sys.stderr.write("entry line must be non-blank with no edge whitespace\n")
        return 1
    if "\n" in line or "\r" in line:
        sys.stderr.write("entry line must be a single line\n")
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        sys.stderr.write("MAKEFUN_OUTPUT_DIR is not set\n")
        return 1
    os.makedirs(out_dir, exist_ok=True)

    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(line)

    # Verify our own write-back: re-read and compare exact bytes.
    with open(path, "rb") as f:
        raw = f.read()
    if raw != line.encode("utf-8"):
        sys.stderr.write("write-back verification failed for entry.txt\n")
        return 1
    if not (MIN_CHARS <= len(raw.decode("utf-8")) <= MAX_CHARS):
        sys.stderr.write("written entry fails the 1-140 char gate\n")
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
