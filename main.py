"""Laugh Track: The Crypto Trading Joke Contest.

Writes a single one-line joke about crypto trading life to
/output/entry.txt. The joke must be 1-200 characters, one line,
with a setup, a surprise turn, and the punchline at the end.

The joke: every trader has bought a dip that kept dipping. The
setup stacks the dip three deep, then the punchline reframes the
whole losing streak as a family tree -- a recognisable trading
truth (averaging down into a falling chart) turned into a line
a trader would actually repeat to a friend.
"""

from __future__ import annotations

import os
import sys

# The entry: one line, 116 characters, punchline last.
JOKE = (
    "I bought the dip, then the dip's dip, then the dip's dip's dip "
    "-- my portfolio is now a family tree of bad decisions."
)

OUTPUT_PATH = "/output/entry.txt"
MIN_LENGTH = 1
MAX_LENGTH = 200


def validate(text: str) -> None:
    """Enforce the contest gate: 1-200 chars, not only whitespace."""
    if not text or text.strip() == "":
        raise ValueError("joke must not be empty or only whitespace")
    if len(text) < MIN_LENGTH or len(text) > MAX_LENGTH:
        raise ValueError(
            f"joke must be {MIN_LENGTH}-{MAX_LENGTH} characters, "
            f"got {len(text)}"
        )
    if "\n" in text or "\r" in text:
        raise ValueError("joke must be a single line")
    if text != text.strip():
        raise ValueError("joke must not start or end with whitespace")


def write_entry(text: str, path: str = OUTPUT_PATH) -> str:
    """Write the joke exactly as-is (no trailing newline) and return it."""
    validate(text)
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(text)
    verify(path, text)
    return text


def verify(path: str, expected: str) -> None:
    """Read the file back and confirm it holds exactly the joke."""
    with open(path, "r", encoding="utf-8", newline="") as handle:
        actual = handle.read()
    if actual != expected:
        raise ValueError(
            f"read-back mismatch: file holds {len(actual)} characters, "
            f"expected {len(expected)}"
        )
    validate(actual)


def main() -> int:
    written = write_entry(JOKE)
    print(
        f"Wrote {len(written)} characters to {OUTPUT_PATH} "
        f"({MAX_LENGTH - len(written)} under the {MAX_LENGTH} cap)"
    )
    print(written)
    return 0


if __name__ == "__main__":
    sys.exit(main())
