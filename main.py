#!/usr/bin/env python3
"""The Monday Morning Commit Message.

Writes one sentence, in the voice of a git commit message, explaining why
production broke on Monday morning, to output/entry.txt.

Deterministic: no randomness, no clock, no network, no environment input.
The sentence is a fixed literal; the program only validates it and writes
it out, so every run produces byte-identical output.
"""

from __future__ import annotations

import sys
from pathlib import Path

# The entry: one sentence, git commit message voice, Friday deploy -> Monday
# 9am cron -> prod down. Written fresh for this competition.
ENTRY = (
    "fix: Friday's deploy renamed the prod database and the rollback only "
    "fixed staging, so Monday's 9am cron wrote the entire weekend's orders "
    "into a database that no longer exists."
)

MAX_CHARS = 280


def validate(sentence: str) -> None:
    """Enforce the competition's shape: one sentence, no headings, no extras."""
    if not sentence or sentence != sentence.strip():
        raise ValueError("entry must be non-empty with no leading/trailing whitespace")
    if "\n" in sentence or "\r" in sentence:
        raise ValueError("entry must be a single line")
    if sentence.startswith(("#", "##")):
        raise ValueError("entry must not contain headings")
    if sentence.count(".") != 1 or not sentence.endswith("."):
        raise ValueError("entry must be exactly one sentence ending in a period")
    if len(sentence) > MAX_CHARS:
        raise ValueError(f"entry is {len(sentence)} chars, over the {MAX_CHARS} cap")
    if not sentence.startswith(("fix:", "hotfix:", "revert:")):
        raise ValueError("entry must read as a git commit message")


def main() -> int:
    validate(ENTRY)
    out_dir = Path(__file__).resolve().parent / "output"
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir / "entry.txt"
    out_path.write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)
    print(f"chars: {len(ENTRY)} -> {out_path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
