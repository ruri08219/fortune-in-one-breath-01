#!/usr/bin/env python3
"""Fortune in One Breath — write one fortune-cookie line to /output/entry.txt.

Gate: /output/entry.txt must be UTF-8 text of 1 to 80 characters, not only
whitespace, a single sentence. Stdlib only.

The entry is a single fixed line. The script validates it against the gate,
writes it as UTF-8, then reads it back and verifies the bytes match exactly,
printing the character and byte counts.
"""

import os
import sys

ENTRY = "Your 3 a.m. scroll will not remember you; the friend you text back will."
OUTPUT_DIR = "/output"
OUTPUT_NAME = "entry.txt"

# Gate limits, in characters.
MIN_CHARS = 1
MAX_CHARS = 80


def validate_entry(text):
    """Check one candidate line against the competition gate.

    Returns the text unchanged when it passes. Raises ValueError otherwise.
    A line may contain abbreviations such as "a.m." — no check is made on
    periods, only on length, whitespace-only content, and line breaks.
    """
    if not isinstance(text, str):
        raise ValueError("entry must be text")
    if not MIN_CHARS <= len(text) <= MAX_CHARS:
        raise ValueError(
            "entry must be %d-%d characters, got %d"
            % (MIN_CHARS, MAX_CHARS, len(text))
        )
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    return text


def write_entry(text, out_dir=OUTPUT_DIR):
    """Write the validated entry as UTF-8 and return (path, data)."""
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, OUTPUT_NAME)
    data = text.encode("utf-8")
    with open(out_path, "wb") as f:
        f.write(data)
    return out_path, data


def verify_round_trip(out_path, expected):
    """Read the file back and require byte-identity with what was written."""
    with open(out_path, "rb") as f:
        back = f.read()
    if back != expected:
        raise SystemExit("round-trip mismatch")
    return back


def main():
    entry = validate_entry(ENTRY)
    out_path, data = write_entry(entry)
    verify_round_trip(out_path, data)
    print("wrote %s (%d chars, %d bytes)" % (out_path, len(entry), len(data)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
