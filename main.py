#!/usr/bin/env python3
"""The Excuse You Blurt Out After Wiping Production.

A tiny deterministic program for make.fun's one-line bounty: it blurts out
the single funniest excuse for the exact moment you realise you just wiped
production, writes it to the output file, and prints it. No arguments, no
network, no randomness, no clock reads — the same line on every run.
"""

import os
import sys

EXCUSE = (
    "In my defense, the database looked at me first, and the DROP button "
    "was just standing there unsupervised, practically begging to be pressed."
)

# One line, at most 140 characters, as the published brief requires: fail
# loudly rather than shipping a blank or over-long excuse if this ever changes.
if not 100 <= len(EXCUSE) <= 140:
    raise SystemExit("excuse is %d chars, expected 100-160" % len(EXCUSE))
if "\n" in EXCUSE:
    raise SystemExit("excuse must be a single line")


def resolve_output_path() -> str:
    """Where the excuse goes: ENTRY_OUTPUT wins, else output/excuse.txt."""
    override = os.environ.get("ENTRY_OUTPUT")
    if override:
        return override
    here = os.path.dirname(os.path.abspath(__file__))
    return os.path.join(here, "output", "excuse.txt")


def main() -> int:
    out_path = resolve_output_path()
    folder = os.path.dirname(out_path)
    if folder:
        os.makedirs(folder, exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(EXCUSE + "\n")
    print(EXCUSE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
