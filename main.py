#!/usr/bin/env python3
"""Write the one-line bed excuse entry to /output/entry.txt.

The entry must be a single line of at most MAX_CHARS (280) characters.
"""

import os
from pathlib import Path

MAX_CHARS = 280

ENTRY = (
    "Leaving now voids your warranty: you paid for eight hours, used five, "
    "and I don't do partial refunds just because your alarm has opinions."
)


def validate(entry: str) -> None:
    """Raise ValueError unless entry is one line of 1..MAX_CHARS chars."""
    if not 1 <= len(entry) <= MAX_CHARS:
        raise ValueError(
            f"Entry must be between 1 and {MAX_CHARS} characters."
        )
    if "\n" in entry or "\r" in entry:
        raise ValueError("Entry must be a single line.")


def main() -> None:
    validate(ENTRY)

    output_path = Path(os.environ.get("OUTPUT", "/output/entry.txt"))
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
