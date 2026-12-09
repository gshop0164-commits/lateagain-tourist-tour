#!/usr/bin/env python3
"""Late Again: The One-Line Excuse-Off.

Writes a single funny, believable excuse for arriving late to
/output/entry.txt (one sentence, under 140 characters).
"""

import os

EXCUSE = (
    "Sorry I'm late \u2014 I stopped to help a lost tourist, who turned "
    "out to be a tour guide and gave me the full walking tour back."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(EXCUSE + "\n")


if __name__ == "__main__":
    main()
