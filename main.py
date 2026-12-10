"""Funniest One-Line Excuse for Being Late.

Writes exactly one line of text (at most 200 characters) to
``entry.txt`` inside the grader-provided output directory.

Standard library only. Deterministic: the same bytes on every run.
"""

import os
import sys

ENTRY = (
    "Coat check lost my ticket at 8:06, so I spent 14 minutes "
    "describing my own coat to Vic, who was holding it \u2014 he "
    "charged me $2.50 for the description."
)


def entry_byte_count(entry):
    """Number of UTF-8 bytes of the entry (the tie-break counts bytes)."""
    return len(entry.encode("utf-8"))


def validate_entry(entry):
    """Check the entry against the competition gate.

    Returns a list of problems; an empty list means the entry is valid:
    exactly one line, 1-200 characters, not only whitespace.
    """
    problems = []
    if not entry or not entry.strip():
        problems.append("entry is empty or only whitespace")
    if "\n" in entry or "\r" in entry:
        problems.append("entry must be a single line")
    if len(entry) > 200:
        problems.append("entry is %d characters, over the 200 limit" % len(entry))
    return problems


def main():
    problems = validate_entry(ENTRY)
    if problems:
        for problem in problems:
            print("invalid entry: %s" % problem, file=sys.stderr)
        return 2
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get("OUT_DIR")
    if not out_dir:
        print("neither MAKEFUN_OUTPUT_DIR nor OUT_DIR is set", file=sys.stderr)
        return 2
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(ENTRY)
    print(
        "wrote %s (%d characters, %d bytes)"
        % (path, len(ENTRY), entry_byte_count(ENTRY)),
        file=sys.stderr,
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
