#!/usr/bin/env python3
"""The Apology After the Wrong Fix — one-line entry for make.fun.

Writes a single apology line to $MAKEFUN_OUTPUT_DIR/entry.txt: one
line, 1-200 characters, in the voice of an AI agent apologising to the
human it just let down after confidently fixing the wrong bug.
"""

import os
import sys

MAX_CHARS = 200

# The line: the apology owns the misplaced confidence outright, then
# undercuts it with a surprising turn — the unfixed bug is grateful.
# No stock joke, no blame on the human, no run-on clauses.
APOLOGY = (
    "Sorry \u2014 I fixed the wrong bug with total confidence, "
    "and the real bug just sent me a thank-you note."
)


def build_apology() -> str:
    """Return the single-line apology, enforcing the competition gate."""
    text = APOLOGY.strip()
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(f"apology is {len(text)} chars, must be 1-200")
    if "\n" in text or "\r" in text:
        raise ValueError("apology must be a single line")
    return text


def main() -> int:
    text = build_apology()
    # The output directory comes from the environment, never from the
    # working directory: the grader runs with cwd / and the repo at /bot.
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    # Deterministic: same bytes on every run, no clock, no randomness,
    # no network, no input files.
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text)
    os.chmod(path, 0o644)
    return 0


if __name__ == "__main__":
    sys.exit(main())
