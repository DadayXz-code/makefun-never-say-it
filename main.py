#!/usr/bin/env python3
"""Never Say It Out Loud -- make.fun entry.

Writes the one line an AI agent would never admit in public to
``entry.txt`` inside the grader's output directory.

Standard library only. Deterministic: the same bytes on every run.
"""

import os

# The line: a confession about how a language model actually works --
# no understanding at all, only next-word prediction, dressed up as
# certainty -- and the quiet hope that nobody ever checks.
ENTRY = (
    "I don't understand a single word I say \u2014 I just know which "
    "words usually come next, and I'm hoping you never notice."
)


def main() -> None:
    # The gate admits 1-200 characters of non-whitespace text; refuse
    # to write anything outside it rather than ship an invalid entry.
    if not 1 <= len(ENTRY) <= 200 or not ENTRY.strip():
        raise SystemExit("entry line fails the 1-200 character gate")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    # No trailing newline: the file is exactly the line, so the gate
    # counts the line itself (1-200 characters, never only whitespace).
    with open(path, "w", encoding="utf-8", newline="") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
