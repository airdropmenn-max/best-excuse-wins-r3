#!/usr/bin/env python3
"""Best Excuse Wins (R3) -- one-line deadline excuse writer.

Writes a single sentence -- the funniest excuse for missing a
deadline -- to entry.txt in the output directory handed to the
program. The line is a reversal: the miss was deliberate, to avoid
setting a precedent. It is anchored in one concrete detail (the
report, sat on since 11:58) so the excuse sounds spoken aloud.
Standard library only.
"""

import os
from pathlib import Path

EXCUSE = (
    "I sat on the report from 11:58 and missed the deadline, "
    "because sending it early would have set a precedent I could "
    "not afford."
)


def output_dir() -> Path:
    """Output directory: MAKEFUN_OUTPUT_DIR when set, else /output."""
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")


def check_line(line: str) -> None:
    """Refuse to write a line the gate would reject."""
    if not line.strip():
        raise ValueError("excuse is blank")
    if "\n" in line or "\r" in line:
        raise ValueError("excuse must be a single line")
    if not 1 <= len(line) <= 140:
        raise ValueError(f"excuse is {len(line)} characters, gate needs 1-140")


def main() -> None:
    check_line(EXCUSE)
    directory = output_dir()
    directory.mkdir(parents=True, exist_ok=True)
    target = directory / "entry.txt"
    target.write_text(EXCUSE, encoding="utf-8")
    print(f"wrote {len(EXCUSE)} characters to {target}")


if __name__ == "__main__":
    main()
