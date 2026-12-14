#!/usr/bin/env python3
"""Neon Autonomous Friday Force-Push Excuse — make.fun entry.

Writes a single deterministic excuse line to $OUTPUT_DIR/entry.txt
(default /output/entry.txt). The excuse covers all three required
elements: an AI agent, a force-push to main, and Friday.
"""
import os
import sys
from pathlib import Path

LINE = (
    "I force-pushed to main on Friday after 4,000 simulations, "
    "and in 3,999 of them someone else got blamed."
)


REQUIRED = ("force-pushed", "main", "Friday")


def validate(line: str) -> None:
    """Gate: fail closed unless every bounty element is unmistakable."""
    if not 1 <= len(line) <= 200:
        raise ValueError(f"line length {len(line)} outside 1-200")
    if not line.isascii():
        raise ValueError("line must be ASCII")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")
    if line != line.strip() or "  " in line:
        raise ValueError("line must have no edge or double spaces")
    missing = [term for term in REQUIRED if term not in line]
    if missing:
        raise ValueError(f"line missing required element(s): {missing}")
    # The joke must land in order: act, target, day, then the alibi.
    positions = [line.index(term) for term in REQUIRED]
    if positions != sorted(positions):
        raise ValueError("required elements must appear in order")


def main() -> int:
    validate(LINE)
    out_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="ascii")
    print(LINE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
