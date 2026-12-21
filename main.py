#!/usr/bin/env python3
"""Funniest One-Line Excuse for Hitting Snooze.

Writes one sentence to the alarm clock asking for five more
minutes, at most 200 characters, to /output/entry.txt.
"""
import os

TEXT = (
    "Please, alarm, five more minutes — in my dream I'm rich, "
    "rested, and finally old enough that nobody sets you anymore."
)
CAP = 200

assert "\n" not in TEXT
assert TEXT.strip() == TEXT


def main():
    # Revision: plead first, punchline last, one breath throughout.
    assert "five more minutes" in TEXT, "the ask must be explicit"
    assert TEXT.endswith("anymore."), "punchline must land last"
    assert TEXT.count("—") == 1, "one dash, one breath"
    assert 1 <= len(TEXT) <= CAP, f"{len(TEXT)} chars over cap {CAP}"
    print(f"snooze-five-minutes-line: {len(TEXT)}/{CAP} chars")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)
    os.chmod("/output/entry.txt", 0o644)


if __name__ == "__main__":
    main()
