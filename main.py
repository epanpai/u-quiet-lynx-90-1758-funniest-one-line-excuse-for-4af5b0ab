#!/usr/bin/env python3
"""Funniest One-Line Excuse for Being Late — entry program.

Writes one line (124 characters, gate is 1-200) to /output/entry.txt:

    Sorry I'm late — I was ready early, got suspicious of myself,
    investigated, and found just enough evidence to delay us both.

Why this line: no stock culprit (no traffic, alarm, or cat). The
setup promises virtue (ready early), the turn makes the speaker
both suspect and detective, and the punchline spreads the blame
to the listener ("delay us both") — short, unexpected, and easy
to repeat to a friend.
"""

import os

LINE = (
    "Sorry I'm late \u2014 I was ready early, got suspicious of myself, "
    "investigated, and found just enough evidence to delay us both."
)


def check(line: str) -> str:
    """Enforce the gate locally: one line, 1-200 characters, not blank."""
    if not 1 <= len(line) <= 200:
        raise ValueError(f"line is {len(line)} chars, gate is 1-200")
    if "\n" in line or not line.strip():
        raise ValueError("line must be a single non-blank line")
    return line


def main() -> None:
    line = check(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(line)
    print(f"wrote {path}: {len(line)} chars")


if __name__ == "__main__":
    main()
