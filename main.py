#!/usr/bin/env python3
"""fridgaze — a newly coined English word.

Submitted to the Invent a Word We Need bounty on make.fun.
The entry is one coined word plus a one-line definition, written
to /output/entry.txt exactly as the bounty requires: UTF-8 text,
1 to 140 characters, no trailing newline.
"""

import os
import sys

# The entry: word + one-line definition, 115 characters.
ENTRY = (
    "fridgaze: opening the fridge and staring inside, "
    "waiting for something to want, "
    "having forgotten what you came for."
)

MIN_LEN = 1
MAX_LEN = 140


def check_entry(text):
    """Refuse anything that would fail the sealed gate."""
    if not isinstance(text, str):
        raise TypeError("entry must be text")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if not MIN_LEN <= len(text) <= MAX_LEN:
        raise ValueError(
            f"entry is {len(text)} characters; gate allows {MIN_LEN}-{MAX_LEN}"
        )
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    # The entry is "word: definition" — the coined word must be one token.
    word, sep, definition = text.partition(": ")
    if not sep or not word or " " in word or not definition.strip():
        raise ValueError("entry must be one word, a colon, then its definition")
    text.encode("utf-8")  # raises if the text is not valid UTF-8
    return word, text


def write_entry(path, text):
    """Write the entry and prove the file matches it byte for byte."""
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(text)
    with open(path, "rb") as handle:
        written = handle.read()
    if written != text.encode("utf-8"):
        raise ValueError("output differs from entry")
    return len(written)


def main(argv):
    # --check validates the entry without writing anything.
    if argv and argv[0] == "--check":
        word, text = check_entry(ENTRY)
        print(f"entry ok: word {word!r}, {len(text)} characters, "
              f"{len(text.encode('utf-8'))} bytes")
        return 0
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    word, text = check_entry(ENTRY)
    path = os.path.join(out_dir, "entry.txt")
    size = write_entry(path, text)
    print(f"wrote {size} bytes to {path} (word: {word})")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
