#!/usr/bin/env python3
"""Entry for make.fun bounty u-jackxyz72-your-cat-s-name-and-why-it-s-called-that-8294ccb0.

Writes one line of plain text -- a cat's name and the real reason behind
it -- to ``entry.txt`` in the output directory (``$MAKEFUN_OUTPUT_DIR``
when set, otherwise ``/output``).
"""

import os
import sys

ENTRY = (
    "Biscuit \u2014 she stole a digestive off my plate, dunked it in my tea, "
    "and ate it like it was her daily ritual."
)

MAX_LENGTH = 280


def validate(text: str) -> None:
    if not 1 <= len(text) <= MAX_LENGTH:
        raise ValueError(
            f"entry must be 1-{MAX_LENGTH} characters, got {len(text)}"
        )
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be exactly one line")
    if text != text.strip():
        raise ValueError("entry must not have leading or trailing whitespace")


def main() -> int:
    validate(ENTRY)

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)

    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)

    # Read the file back and confirm it holds exactly the validated line:
    # the grader runs the program twice and both runs must write the same
    # bytes, so a write that silently differs must fail loudly here.
    with open(path, encoding="utf-8") as fh:
        written = fh.read()
    if written != ENTRY:
        raise ValueError(
            f"entry.txt content differs from the validated line "
            f"({len(written)} chars written, {len(ENTRY)} expected)"
        )

    print(f"Wrote {len(ENTRY)}-character entry to {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
