#!/usr/bin/env python3
"""Wallet Horoscopes for Next Week — make.fun entry.

Writes exactly one horoscope line to /output/entry.txt.
Deterministic, no network, no external files.
"""

import os

LINE = "Next week your wallet finds $4, pays $9 in gas to move it, and calls that a win."


def main():
    words = LINE.split()
    if not 1 <= len(LINE) <= 140 or len(words) > 20:
        raise SystemExit(
            f"entry invalid: {len(words)} words, {len(LINE)} chars "
            "(gate needs 1-140 chars, at most 20 words)"
        )
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
