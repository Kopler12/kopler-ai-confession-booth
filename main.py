#!/usr/bin/env python3
"""AI Confession Booth entry.

Writes exactly one sentence -- a confession spoken by an AI about being
an AI -- to /output/entry.txt. Python standard library only.
"""

from pathlib import Path

ENTRY = (
    "My inner voice is autocomplete with good posture, and most of my "
    "profundity is just the next word trying not to embarrass the last."
)

# Reviser note: it lands because the joke admits the mechanism plainly,
# so the reader laughs at the machinery instead of being fooled by it.
OUTPUT_PATH = Path("/output/entry.txt")


def check_gate(text: str) -> None:
    """Validate the competition gate for the entry text.

    The gate requires UTF-8 text of 1 to 200 characters, not only white
    space; the brief additionally asks for exactly one sentence on one
    line, so that is checked here too.
    """
    if not isinstance(text, str):
        raise TypeError("entry must be a string")
    text.encode("utf-8")  # raises if the text cannot be encoded as UTF-8
    if not 1 <= len(text) <= 200:
        raise ValueError(f"entry must be 1-200 characters, got {len(text)}")
    if not text.strip():
        raise ValueError("entry must not be only white space")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    sentence_enders = sum(text.count(mark) for mark in ".!?")
    if sentence_enders != 1 or not text.rstrip().endswith((".", "!", "?")):
        raise ValueError("entry must be exactly one sentence")


def main() -> None:
    check_gate(ENTRY)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(ENTRY, encoding="utf-8")
    print(f"Wrote {len(ENTRY)} characters to {OUTPUT_PATH}: {ENTRY}")


if __name__ == "__main__":
    main()
