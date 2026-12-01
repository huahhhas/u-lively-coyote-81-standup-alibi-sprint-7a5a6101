#!/usr/bin/env python3
"""Standup Alibi Sprint — make.fun bounty entry.

Writes exactly one sentence — the funniest excuse for missing the
morning standup — to /output/entry.txt (no trailing newline).
"""

import hashlib
import os

LINE = "I missed standup because my cat unmuted himself on my laptop and started pitching the Q3 roadmap in meows while I hid under the duvet."
# Why this line fits the brief: a real excuse for missing standup, with a
# concrete, vivid detail (the cat unmuting itself, the Q3 roadmap, the duvet)
# and an unexpected twist — the pet does not just interrupt the meeting, he
# runs it, while the human hides. One breath, one sentence, reads well aloud.


def main() -> None:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    data = LINE.encode("utf-8")
    with open(path, "wb") as f:
        f.write(data)
    # Re-read and verify the gate: UTF-8, 1-180 chars, not only whitespace,
    # exactly one sentence, and exactly the intended line.
    raw = open(path, "rb").read()
    text = raw.decode("utf-8")
    assert 1 <= len(text) <= 180, f"length {len(text)} out of range"
    assert text.strip(), "entry is only whitespace"
    assert text == LINE, "entry does not match the intended line"
    assert not text.endswith("\n"), "entry must have no trailing newline"
    assert text.count(".") == 1 and text.endswith("."), "entry must be one sentence"
    assert raw == data, "file bytes differ from the intended encoding"
    print("sha256:", hashlib.sha256(raw).hexdigest())
    print("chars:", len(text), "bytes:", len(raw))


if __name__ == "__main__":
    main()
