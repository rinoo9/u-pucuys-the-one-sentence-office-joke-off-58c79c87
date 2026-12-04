#!/usr/bin/env python3
"""The One-Sentence Office Joke-Off — make.fun bounty entry.

Writes one original office-life joke, in a single sentence, to
/output/entry.txt. Deterministic: the same text on every run.
"""

import os

ENTRY = "HR rebranded our layoffs as 'career liberation', which explains why my desk plant is the only one of us still employed."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
