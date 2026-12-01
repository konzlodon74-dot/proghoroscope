#!/usr/bin/env python3
"""One-line programmer horoscope entry.

Writes a single UTF-8 line (1..159 chars, no trailing newline)
to /output/entry.txt.
"""

from pathlib import Path

LINE = (
    "Mercury blesses your clarity today: you will explain the bug perfectly "
    "in the postmortem you write after you ship it."
)


def main() -> None:
    if "\n" in LINE or "\r" in LINE:
        raise ValueError("entry must be a single line")
    if not 1 <= len(LINE) <= 159:
        raise ValueError("entry must be 1..159 characters")
    if not LINE.strip():
        raise ValueError("entry must not be only whitespace")
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE, encoding="utf-8")
    print(len(LINE))


if __name__ == "__main__":
    main()
