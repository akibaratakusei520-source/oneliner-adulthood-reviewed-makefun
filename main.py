#!/usr/bin/env python3
"""Adulthood, Reviewed in One Sentence.

Writes a single-line product review of being an adult to /output/entry.txt
(the file the grader reads) and prints it too.

Gate: 1-160 characters, at most 25 words, one line, plain text.
"""

import os

# Where the grader reads the entry from; override with ENTRY_OUT for local runs.
OUT_PATH = os.environ.get("ENTRY_OUT", "/output/entry.txt")

ENTRY = (
    "One star: nobody mentioned the subscription renews daily, costs your "
    "knees, and the free trial of childhood ended without a refund policy."
)


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= 160, "entry must be 1-160 characters"
    assert len(text.split()) <= 25, "entry must be at most 25 words"
    assert "\n" not in text, "entry must be a single line"
    parent = os.path.dirname(OUT_PATH)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(OUT_PATH, "w", encoding="utf-8") as f:
        f.write(text)
    print(text)


if __name__ == "__main__":
    main()
