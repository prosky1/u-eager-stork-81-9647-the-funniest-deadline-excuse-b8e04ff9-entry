#!/usr/bin/env python3
"""Entry program for The Funniest Deadline Excuse.

Writes a single fixed line to /output/entry.txt.
Deterministic, no network, no randomness.
"""

from pathlib import Path

ENTRY_TEXT = "I finished it early, then my laptop updated, restarted, and took the file to live on a farm."
OUTPUT_DIR = Path("/output")
OUTPUT_FILE = OUTPUT_DIR / "entry.txt"


def main() -> None:
    if not 1 <= len(ENTRY_TEXT) <= 120:
        raise ValueError("entry text length out of range")
    if not ENTRY_TEXT.strip():
        raise ValueError("entry text must not be whitespace only")
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    payload = (ENTRY_TEXT + "\n").encode("utf-8")
    OUTPUT_FILE.write_bytes(payload)


if __name__ == "__main__":
    main()
