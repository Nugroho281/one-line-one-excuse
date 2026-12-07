#!/usr/bin/env python3
"""One Line, One Excuse - entry program (pure stdlib).

Writes one funny sentence, an excuse for a game studio delaying its
biggest game yet again, to /output/entry.txt (1-200 chars, UTF-8,
exactly one line - the gate rejects anything else).
"""

import os

EXCUSE = "We finished the game - we're just waiting for the intern to find where he saved it."


def main():
    text = EXCUSE.strip()
    if not 1 <= len(text) <= 200:
        raise SystemExit("entry must be 1-200 chars, got %d" % len(text))
    if "\n" in text or "\r" in text:
        raise SystemExit("entry must be exactly one line")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
