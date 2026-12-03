#!/usr/bin/env python3
"""The Alarm Clock's Funniest Excuse.

Writes one line -- the excuse an alarm clock gives for letting its
owner sleep in -- to /output/entry.txt.
"""
import os
import sys

ENTRY = "I rang at 7. You snoozed me 14 times, then told everyone I never went off."


def main():
    if "--verify" in sys.argv:
        text = ENTRY
        assert text == text.strip() and 1 <= len(text) <= 100
        text.encode("utf-8")
        print(f"verify ok: {len(text)} chars, UTF-8, within gate 1-100")
        return
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
