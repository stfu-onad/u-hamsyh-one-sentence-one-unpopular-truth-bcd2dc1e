#!/usr/bin/env python3
"""One Sentence, One Unpopular Truth - entry program.

Writes a single sentence (1-200 UTF-8 characters) to /output/entry.txt.
"""

import os

SENTENCE = (
    "Nobody is ignoring your message \u2014 they read it, decided it wasn't "
    "worth a reply, and are hoping you'll forget you ever sent it."
)


def main() -> None:
    # Guard: exactly one sentence, 1-200 UTF-8 characters, non-blank.
    text = SENTENCE.strip()
    assert 1 <= len(text) <= 200, "entry must be 1-200 characters"
    assert text.count(".") == 1 and text.endswith("."), "entry must be one sentence"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
