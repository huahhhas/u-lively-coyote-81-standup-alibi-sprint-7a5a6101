#!/usr/bin/env python3
"""Standup Alibi Sprint — one-line excuse for missing the morning standup.

Writes the alibi line to /output/entry.txt (134 chars, within the 1-180 gate).
"""

import os

ENTRY = "I missed standup because my cat unmuted himself on my laptop and started pitching the Q3 roadmap in meows while I hid under the duvet."
# 134 chars, one sentence, one breath: cat pitches Q3 roadmap in meows, owner hides under duvet.
OUT_PATH = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")


def main():
    os.makedirs(os.path.dirname(OUT_PATH), exist_ok=True)
    with open(OUT_PATH, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"Wrote {len(ENTRY)} chars to {OUT_PATH}")


if __name__ == "__main__":
    main()
