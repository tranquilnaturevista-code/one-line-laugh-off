#!/usr/bin/env python3
"""The One-Line Laugh-Off -- a one-liner writer.

This program has exactly one job: take the single funny line this entry
is built around, run it through a few sanity gates, and drop it into the
file the bounty harness reads. No network, no third-party packages, just
the standard library and a short joke about a dog that cracked the
treat-jar code.

How to run it
--------------
``python3 main.py`` writes the line to ``/output/entry.txt``. Set the
``OUTPUT_DIR`` environment variable to aim the file somewhere else, which
is handy for a quick local dry run without touching ``/output``.

If any gate complains, the program says so on stderr, exits with status
1, and writes nothing at all -- a rejected line never leaves a
half-finished file behind.
"""

from __future__ import annotations

import os
import sys

# The joke itself. One sentence, one line, 127 characters.
LAUGH_LINE = (
    "My dog learned to open the treat jar, so the treats now live in "
    "the tax folder — the one place in this house nobody ever opens."
)

# Bounty rules for the line: at least 1 character, at most 200.
SHORTEST_ALLOWED = 1
LONGEST_ALLOWED = 200

# Characters that close a sentence. A valid entry carries exactly one of
# these, and it has to sit at the very end of the line.
SENTENCE_CLOSERS = (".", "!", "?")


class GateFailure(Exception):
    """Raised when the entry line trips one of the pre-write gates."""


def pick_output_folder() -> str:
    """Decide where entry.txt goes.

    ``OUTPUT_DIR`` wins when it is set to something non-blank; otherwise
    the harness default ``/output`` is used.
    """
    wanted = os.environ.get("OUTPUT_DIR", "").strip()
    return wanted if wanted else "/output"


def sniff_problems(line: str) -> list[str]:
    """Collect every gate the line fails, in plain language.

    Returns an empty list when the line is good to go. All checks run
    before anything is written, so a bad line can never leave a
    half-finished file behind.
    """
    problems: list[str] = []

    if not isinstance(line, str):
        return ["the entry is not text at all -- expected a string"]

    try:
        line.encode("utf-8")
    except UnicodeEncodeError:
        problems.append("the entry is not encodable as UTF-8")

    if len(line) < SHORTEST_ALLOWED:
        problems.append("the entry is empty -- it needs at least one character")
    if len(line) > LONGEST_ALLOWED:
        problems.append(
            f"the entry is {len(line)} characters, over the {LONGEST_ALLOWED} limit"
        )

    if "\n" in line or "\r" in line:
        problems.append("the entry must be a single line -- it contains a line break")

    if line and not line.strip():
        problems.append("the entry is only whitespace -- it needs real words")

    if line != line.strip():
        problems.append("the entry has leading or trailing whitespace -- trim it first")

    stripped = line.strip()
    if stripped:
        closers_inside = sum(stripped[:-1].count(mark) for mark in SENTENCE_CLOSERS)
        ends_with_closer = stripped[-1] in SENTENCE_CLOSERS
        if closers_inside:
            problems.append(
                "the entry holds more than one sentence -- keep it to a single sentence"
            )
        if not ends_with_closer:
            problems.append("the entry must end with a sentence-closing mark")

    return problems


def guard_line(line: str) -> None:
    """Raise GateFailure naming every problem, if the line has any."""
    problems = sniff_problems(line)
    if problems:
        raise GateFailure("; ".join(problems))


def drop_entry(line: str, folder: str) -> str:
    """Write the validated line to ``entry.txt`` inside *folder*.

    The folder is created when it does not exist yet. Returns the full
    path of the file that was written.
    """
    os.makedirs(folder, exist_ok=True)
    target = os.path.join(folder, "entry.txt")
    with open(target, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(line + "\n")
    return target


def run() -> int:
    """Entry point: validate first, write second, report last."""
    try:
        guard_line(LAUGH_LINE)
    except GateFailure as complaint:
        print(f"entry rejected: {complaint}", file=sys.stderr)
        return 1

    folder = pick_output_folder()
    try:
        target = drop_entry(LAUGH_LINE, folder)
    except OSError as trouble:
        print(f"could not write into {folder!r}: {trouble}", file=sys.stderr)
        return 1

    print(f"wrote {len(LAUGH_LINE)} characters to {target}")
    return 0


if __name__ == "__main__":
    raise SystemExit(run())
