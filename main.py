#!/usr/bin/env python3
"""Coffee machine's Monday excuse, selected from twelve scored candidates.

Selection followed the locked winner pattern: an exact owner quote, witness
proof only the machine could supply, an exact time, a named second actor, a
consequence already in motion, and a short closing punch. Candidates using
stock Monday complaints, generic appliance grievances, or a second gag were
scored down. The full scoring table lives in build-log.md.
"""

import os
import sys

# Revised after testing the first pick: the cup-counter gag is a common
# caffeine joke, while a broken descale promise is fresher, unmistakably
# this machine's voice (scale, drip), and lands the blame in three words.
ENTRY = (
    'Friday 5:02 you told Jonah, "I\'ll descale it Monday." '
    "It's 6:15; he's filming my drip crawl. You did this."
)


def main() -> int:
    # Gate guard: one non-blank line of 1-160 characters.
    if not ENTRY.strip() or "\n" in ENTRY or not 1 <= len(ENTRY) <= 160:
        print("entry violates gate", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
