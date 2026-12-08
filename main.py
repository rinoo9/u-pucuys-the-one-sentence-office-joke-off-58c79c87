#!/usr/bin/env python3
"""The One-Sentence Office Joke-Off — round 2 entry.

Writes a single office one-liner to /output/entry.txt.
Pure standard library, deterministic: same bytes on every run.
"""

import hashlib
import os

ENTRY = "The office printer jammed on my resignation letter, so technically I'm still employed by a paper jam."

# Gate: sealed scorer requires UTF-8 text of 1 to 199 characters.
MIN_LEN = 1
MAX_LEN = 199


def main():
    # The joke's turn: "employed by a paper jam" reads the jam literally —
    # the printer, not the boss, now decides whether I still work here.
    text = ENTRY
    if not (MIN_LEN <= len(text) <= MAX_LEN):
        raise SystemExit(
            "entry length %d outside gate %d-%d" % (len(text), MIN_LEN, MAX_LEN)
        )
    if not text.strip():
        raise SystemExit("entry must not be only whitespace")
    # Single-sentence guard: one sentence means no newline and exactly
    # one terminal full stop, at the very end.
    if "\n" in text or text.count(".") != 1 or not text.endswith("."):
        raise SystemExit("entry must be exactly one sentence")
    out_path = "/output/entry.txt"
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text)
    digest = hashlib.sha256(text.encode("utf-8")).hexdigest()
    print("wrote %s (%d chars) sha256=%s" % (out_path, len(text), digest))


if __name__ == "__main__":
    main()
