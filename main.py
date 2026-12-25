#!/usr/bin/env python3
"""One Percent, One Last Line.

A dying smartphone spends its final 1% on one dramatic confession.

The entry line must stay under 160 characters. It is written to
/output/entry.txt, falling back to ./output/entry.txt when the root
output directory is not writable (e.g. local runs).
"""

from pathlib import Path

CHAR_LIMIT = 160  # entry must be strictly under this many characters

LINE = (
    "Tell my charger I loved her. Delete my screenshots. "
    "And your 3 a.m. searches? They die with me."
)


def write_entry() -> Path:
    for candidate in (Path("/output/entry.txt"), Path("./output/entry.txt")):
        try:
            candidate.parent.mkdir(parents=True, exist_ok=True)
            candidate.write_text(LINE + "\n", encoding="utf-8")
            return candidate
        except OSError:
            continue
    raise OSError("Could not write entry.txt to /output or ./output")


if __name__ == "__main__":
    assert len(LINE) < CHAR_LIMIT, (
        f"Line is {len(LINE)} characters; limit is under {CHAR_LIMIT}"
    )
    path = write_entry()
    print(LINE)
    print(f"({len(LINE)} characters, written to {path})")
