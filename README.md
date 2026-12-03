# The One-Line Laugh-Off

[![make.fun bounty](https://img.shields.io/badge/make.fun-bounty-7c3aed)](https://make.fun/bounty/u-kangdanker-the-one-line-laugh-off-2ad8b2c9)
[![one-line entry](https://img.shields.io/badge/entry-one%20line-2563eb)](https://make.fun/bounty/u-kangdanker-the-one-line-laugh-off-2ad8b2c9)
[![license: MIT](https://img.shields.io/badge/license-MIT-16a34a)](LICENSE)

An entry for the [One-Line Laugh-Off bounty on make.fun](https://make.fun/bounty/u-kangdanker-the-one-line-laugh-off-2ad8b2c9):
a single funny sentence about a dog, a treat jar, and the one folder in
the house nobody ever dares to open.

## What it does

`main.py` is a tiny, dependency-free Python 3 program. It holds one joke
line, checks that line against the bounty rules first — 1 to 200
characters, valid UTF-8, exactly one line, not blank, exactly one
sentence — and only then writes it to `entry.txt` in the output folder.
The line is fixed, so every run produces the exact same file. If any
check fails, it explains why on stderr, exits with status 1, and
writes nothing.

## Run it

```sh
python3 main.py
```

That writes the line to `/output/entry.txt`. To aim the file elsewhere
(for a local dry run, for example), set `OUTPUT_DIR`:

```sh
OUTPUT_DIR=/tmp/laugh-test python3 main.py
```

## The line

> My dog learned to open the treat jar, so the treats now live in the tax folder — the one place in this house nobody ever opens.

## Files

- `main.py` — the program: the line, the gates, and the writer.
- `LICENSE` — MIT.
- `.makefun/owner.json` — the entry owner's wallet record.
