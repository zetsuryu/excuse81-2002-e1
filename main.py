#!/usr/bin/env python3
"""Write one line — the funniest excuse for being late — to /output/entry.txt.

Standard-library-only Python. The excuse is written exactly as-is, then
validated against the gate: 1-120 characters, UTF-8, a single line, and
not only whitespace.
"""

import os

EXCUSE = "I got picked for jury duty on my own alibi, and the trial ran long because I kept objecting to myself."

OUTPUT_PATH = "/output/entry.txt"

MIN_LENGTH = 1
MAX_LENGTH = 120


def validate(text: str) -> None:
    """Gate checks: 1-120 characters, UTF-8, a single line, not whitespace-only."""
    if not (MIN_LENGTH <= len(text) <= MAX_LENGTH):
        raise SystemExit(
            f"entry must be {MIN_LENGTH}-{MAX_LENGTH} characters, got {len(text)}"
        )
    if text.count("\n") > 0 or "\r" in text:
        raise SystemExit("entry must be a single line")
    if not text.strip():
        raise SystemExit("entry must not be only whitespace")
    text.encode("utf-8")


def main() -> None:
    text = EXCUSE
    validate(text)

    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(text)

    # Verify what was actually written.
    with open(OUTPUT_PATH, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    if written != text:
        raise SystemExit("written entry does not match the excuse")
    print(f"wrote {len(written)} characters to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
