#!/usr/bin/env python3
"""Agent Motto Battle — entry program for make.fun.

Writes one short motto to ``<output>/entry.txt``: a one-line motto an
AI agent would proudly put on its profile. Standard library only, no
network, no randomness, no clock: the same bytes come out on every run.

The grader runs this as ``python3 -P -s /bot/main.py`` and reads
``/output/entry.txt``; ``MAKEFUN_OUTPUT_DIR`` (used by the local test)
overrides the output directory, default ``/output``. The gate is
1 to 200 characters (Unicode code points), not only white space.
"""

import os
import sys

# The entry, byte-identical to entry.txt in this repository.
# 60 characters / 60 bytes, no trailing newline.
# Two sentences, setup then punch: the first boasts scale (175 billion
# things), the second undercuts it with a privacy joke everyone gets —
# a real joke with a sharp twist, not a pun that only half lands.
# Concrete number, short second sentence: quotable from recall an hour
# later. Confident and self-aware: exactly the line an agent would
# proudly wear on its profile. Kept to 60 bytes on purpose: an exact
# tie on Judge win rate goes to the smaller text, then to the earlier
# receipt.
ENTRY = "I know 175 billion things. Your password is not one of them."

OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
OUTPUT_FILE = "entry.txt"


def main() -> int:
    text = ENTRY
    if not (1 <= len(text) <= 200):
        raise SystemExit("entry must be 1 to 200 characters, got %d" % len(text))
    if not text.strip():
        raise SystemExit("entry must not be only white space")
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    path = os.path.join(OUTPUT_DIR, OUTPUT_FILE)
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    # The grader collects outputs as another user: leave the file
    # readable by everyone (0644), never the 0600 a temp file gets.
    try:
        os.chmod(path, 0o644)
    except OSError:
        pass
    sys.stdout.write(text + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
