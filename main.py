#!/usr/bin/env python3
"""The Funniest Gym Excuse — make.fun bounty entry.

A tiny deterministic program: it writes one gloriously lazy reason to
skip the gym to the output file. No arguments, no network, no randomness,
no wall-clock reads — the same excuse every single run.
"""

import os
import sys

EXCUSE = (
    "I packed my gym bag, drove all the way there, then remembered "
    "my couch had booked me for a very important nap, and the couch "
    "never cancels."
)

# The bounty asks for one line of roughly 100-140 characters; fail loudly
# instead of shipping a blank or over-long excuse if this ever changes.
if not 100 <= len(EXCUSE) <= 140:
    raise SystemExit(f"excuse is {len(EXCUSE)} chars, expected 100-140")


def main() -> int:
    out_path = os.environ.get("ENTRY_OUTPUT") or "/output/entry.txt"
    directory = os.path.dirname(out_path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(EXCUSE + "\n")
    print(EXCUSE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
