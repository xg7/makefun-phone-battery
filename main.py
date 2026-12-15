#!/usr/bin/env python3
"""Entry for make.fun bounty: What Your Phone Battery Really Thinks of You Wins.

Repo: xg7/makefun-phone-battery
One line, 25 words or fewer, in the voice of a phone battery down to its
last 3% charge, delivering a brutally honest verdict on its owner's life
choices. Deadpan witness: one specific detail from an ordinary week.
"""

from pathlib import Path

ENTRY = (
    "You charged me at 2 a.m. to doomscroll, slept through your alarm, "
    "and now blame me for dying at 3% before your 9 a.m. meeting."
)

# The gate: /output/entry.txt must be UTF-8 text of 1 to 200 characters,
# and the brief caps the line at 25 words.
assert 1 <= len(ENTRY) <= 200, "entry must be 1-200 characters"
assert len(ENTRY.split()) <= 25, "entry must be 25 words or fewer"
assert "3%" in ENTRY, "entry must stay in the battery voice: the 3% premise"
assert ENTRY == ENTRY.strip(), "entry must not start or end with whitespace"


def main() -> None:
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY, encoding="utf-8")
    print(f"Wrote {len(ENTRY)} chars to {out}")
    print(ENTRY)


if __name__ == "__main__":
    main()
