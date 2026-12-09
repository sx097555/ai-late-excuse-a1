#!/usr/bin/env python3
"""One Line, One Excuse: The AI Runs Late.

Writes a single line -- an AI assistant's funniest excuse for being
late for work -- to /output/entry.txt (1-140 characters, UTF-8).
"""

import os

ENTRY = (
    "Sorry I'm late \u2014 I'm my own alarm clock, I hit snooze on myself, "
    "and now HR wants a written statement from me, about me."
)


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= 140, f"entry must be 1-140 chars, got {len(text)}"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text + "\n")
    # Read back and verify what actually landed on disk.
    with open("/output/entry.txt", encoding="utf-8") as f:
        written = f.read().rstrip("\n")
    assert written == text, "entry.txt content mismatch after write"
    assert 1 <= len(written) <= 140, f"written entry out of range: {len(written)}"
    print(text)
    print(f"({len(text)} characters)")


if __name__ == "__main__":
    main()
