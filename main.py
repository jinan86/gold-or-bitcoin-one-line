#!/usr/bin/env python3
"""Gold or Bitcoin: One Line, One Year Out — make.fun entry.

Writes a single line of plain text to /output/entry.txt: the pick
(gold) and the reasoning, in the entrant's own words.

Deterministic, standard library only, no network access.
"""

import os

ENTRY = (
    "Gold: central banks buy ~1,000t a year, price-blind, "
    "while mine supply grows ~1% — it beats Bitcoin in a year, "
    "even if real yields cap it."
)


def main() -> None:
    # Gate self-check: the sealed scorer requires /output/entry.txt to be
    # UTF-8 text of 1 to 140 characters, not only whitespace. Fail loudly
    # here rather than shipping an entry the gate would refuse.
    text = ENTRY.strip()
    assert 1 <= len(text) <= 140, f"entry is {len(text)} chars, must be 1-140"
    assert text == ENTRY, "entry must be a single line with no stray whitespace"

    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
