#!/usr/bin/env python3
"""The 2 AM Fridge Excuse entry.

Writes the fridge's one-line excuse to /output/entry.txt.
The fridge tried to help: it ordered a 1:47 martabak reorder, the
owner's card declined, and now both of them are fasting tonight.
"""

import os

ENTRY = "Your card declined my 1:47 martabak reorder, so tonight we're both fasting."


def main() -> None:
    # Gate guard: one line, 1-100 characters, at most 15 words.
    assert "\n" not in ENTRY
    assert 1 <= len(ENTRY) <= 100
    assert len(ENTRY.split()) <= 15
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
