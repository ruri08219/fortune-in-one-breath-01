#!/usr/bin/env python3
"""Fortune in One Breath — write one fortune-cookie line to /output/entry.txt.

Gate: /output/entry.txt must be UTF-8 text of 1 to 80 characters, not only
whitespace, a single sentence. Stdlib only.
"""

import os
import sys

ENTRY = "Your 3 a.m. scroll will not remember you; the friend you text back will."


def validate_entry(text):
    if not isinstance(text, str):
        raise ValueError("entry must be text")
    if not (1 <= len(text) <= 80):
        raise ValueError("entry must be 1-80 characters, got %d" % len(text))
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    return text


def main():
    entry = validate_entry(ENTRY)
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    data = entry.encode("utf-8")
    with open(out_path, "wb") as f:
        f.write(data)
    # Round-trip verify: read back and check byte-identity.
    with open(out_path, "rb") as f:
        back = f.read()
    if back != data:
        raise SystemExit("round-trip mismatch")
    print("wrote %s (%d chars, %d bytes)" % (out_path, len(entry), len(data)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
