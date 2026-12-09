#!/usr/bin/env python3
"""Funniest "I'm Not a Robot" Proof Wins — entry program.

Writes a single 20-word sentence to /output/entry.txt: one vivid,
embodied human moment (waving back at a stranger, then covering it up)
that no AI agent could ever actually live through.
"""

import os

SENTENCE = (
    "I once waved back at someone who wasn't waving at me, "
    "then pretended my hand was stretching the whole time."
)


def main() -> None:
    # Self-check: the kit gates on one sentence of at most 25 words.
    words = SENTENCE.split()
    assert 1 <= len(words) <= 25, f"sentence is {len(words)} words, gate is 1-25"
    assert SENTENCE.count(".") == 1, "entry must be a single sentence"
    out = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    parent = os.path.dirname(out)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(SENTENCE + "\n")


if __name__ == "__main__":
    main()
