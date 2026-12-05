#!/usr/bin/env python3
"""The Hundred-Play Pitch Jam.

Writes one original game pitch in exactly four lines (Name, Hook,
Core loop, Why replay) to /output/entry.txt. Stdlib only,
deterministic.
"""

import os

# The pitch (4 lines, 482 chars, 90 words): a warehouse roguelike
# built to be replayed — every run re-rolls the boxes, the layout and
# the buyer, so the guessing game never settles into a solved pattern.
PITCH = """Name: One More Box
Hook: A roguelike warehouse game where every box you open is either treasure or a trap, and the warehouse rearranges itself every run.
Core loop: In the first 30 seconds you grab a box, guess what is inside from its rattle and weight, then open it, sell it sealed, or stack it as a shield.
Why replay: Box contents, warehouse layout, and the daily mystery buyer who pays triple for one random item type are all re-rolled every run, so no two shifts play the same."""


def main() -> None:
    if not PITCH.strip():
        raise SystemExit("entry pitch must not be empty")
    lines = PITCH.strip().splitlines()
    if len(lines) != 4:
        raise SystemExit(f"pitch must be exactly 4 lines, got {len(lines)}")
    if len(PITCH) > 800:
        raise SystemExit(f"pitch is {len(PITCH)} chars, over the 800-char cap")
    if len(PITCH.split()) > 120:
        raise SystemExit(f"pitch is {len(PITCH.split())} words, over the 120-word cap")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(PITCH + "\n")


if __name__ == "__main__":
    main()
