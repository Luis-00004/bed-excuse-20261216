#!/usr/bin/env python3
"""Write the one-line bed excuse entry to /output/entry.txt."""

import os
from pathlib import Path

ENTRY = (
    "Leaving now voids your warranty: you paid for eight hours, used five, "
    "and I don't do partial refunds just because your alarm has opinions."
)


def main() -> None:
    if not 1 <= len(ENTRY) <= 280:
        raise ValueError("Entry must be between 1 and 280 characters.")
    if "\n" in ENTRY or "\r" in ENTRY:
        raise ValueError("Entry must be a single line.")

    output_path = Path(os.environ.get("OUTPUT", "/output/entry.txt"))
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
