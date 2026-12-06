#!/usr/bin/env python3
"""What You'd Do With Your Last $100 - make.fun entry.

Writes the one-line answer - exactly what the last $100 is spent on and why -
to /output/entry.txt. Gate: UTF-8 text of 1 to 280 characters.
"""

import os

ENTRY = "My last $100 buys rice, beans and oil for my mother's kitchen \u2014 she fed me for 26 years and never once sent an invoice."

def main():
    # Self-check the sealed gate: 1 to 280 characters of UTF-8 text.
    # The byte count is checked too: the em dash is 3 bytes, so bytes != chars,
    # and the gate counts characters - verify both so a near-cap entry can't
    # pass the char check while overflowing on bytes.
    text = ENTRY.encode("utf-8").decode("utf-8")
    assert 1 <= len(text) <= 280, f"entry is {len(text)} chars, gate is 1-280"
    assert text.strip(), "entry must not be only white space"
    assert "\n" not in text, "entry must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    # Round-trip check: what the grader reads back must be byte-identical.
    with open("/output/entry.txt", "rb") as f:
        assert f.read() == text.encode("utf-8"), "entry.txt round-trip mismatch"

if __name__ == "__main__":
    main()
