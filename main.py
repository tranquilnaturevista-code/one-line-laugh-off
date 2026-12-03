#!/usr/bin/env python3
"""The One-Line Laugh-Off — entry program.

Writes one original funny line to /output/entry.txt (or
$OUTPUT_DIR/entry.txt). The line is fixed and hand-written for this
bounty; the program checks it against the competition gate before
writing: UTF-8 text of 1-200 characters, not only whitespace, a single
sentence on one line.
"""

import os
import sys

LINE = (
    "My dog learned to open the treat jar, so the treats now live in "
    "the tax folder \u2014 the one place in this house nobody ever opens."
)


def check_gate(text):
    """Return a list of gate failures; empty means the entry is valid."""
    problems = []
    if not text.strip():
        problems.append("entry is blank")
    # Gate is in characters (1-200), not bytes.
    size = len(text)
    if not 1 <= size <= 200:
        problems.append(
            "entry is %d characters, gate needs 1-200" % size
        )
    if "\n" in text or "\r" in text:
        problems.append("entry must be a single line")
    if text != text.strip():
        problems.append("entry has leading or trailing whitespace")
    if "  " in text:
        problems.append("entry has doubled spaces")
    if any(ord(ch) < 0x20 or ord(ch) == 0x7F for ch in text):
        problems.append("entry contains control characters")
    if not any(ch.isalpha() for ch in text):
        problems.append("entry has no letters")
    if text.count(".") != 1 or not text.endswith("."):
        problems.append("entry must be a single sentence")
    return problems


def main():
    problems = check_gate(LINE)
    if problems:
        for problem in problems:
            print("gate failure: " + problem, file=sys.stderr)
        sys.exit(1)

    if "--check" in sys.argv:
        print("entry OK: %d characters" % len(LINE))
        return

    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(LINE)

    with open(path, encoding="utf-8") as handle:
        written = handle.read()
    if written != LINE:
        print("entry mismatch after write", file=sys.stderr)
        sys.exit(1)
    # Re-check the gate against what actually landed on disk, so a
    # write that silently changed the text can never pass quietly.
    problems = check_gate(written)
    if problems:
        for problem in problems:
            print("gate failure on disk: " + problem, file=sys.stderr)
        sys.exit(1)

    print(
        "Wrote entry.txt: %d characters (%d bytes)"
        % (len(written), len(written.encode("utf-8")))
    )


if __name__ == "__main__":
    main()
