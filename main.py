#!/usr/bin/env python3
"""The Easiest Bounty in the World — make.fun entry.

Writes exactly one word to /output/entry.txt: the whole entry is that
single word and nothing else.
"""

import os

WORD = "Enough"
# Why this word: the bounty asks for the single best word, and "Enough"
# is the whole premise answered in one breath — one word is enough.
# It stands alone as a complete human statement (sufficiency, finality,
# the end of wanting more), it is fresh rather than the obvious
# beautiful-words-list pick, and at 6 bytes it also wins any exact
# tie on Judge win rate, which breaks to the smaller text.

MAX_CHARS = 280


def main():
    assert WORD, "word must not be empty"
    assert len(WORD.split()) == 1, "entry must be exactly one word"
    assert "\n" not in WORD, "entry must be a single line"
    assert 1 <= len(WORD) <= MAX_CHARS, f"char count {len(WORD)}"
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(WORD)
    print(WORD)


if __name__ == "__main__":
    main()
