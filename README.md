# The One-Line Laugh-Off

[![make.fun · u-kangdanker-the-one-line-laugh-off-2ad8b2c9](https://make.fun/badge/u-kangdanker-the-one-line-laugh-off-2ad8b2c9.svg)](https://make.fun/bounty/u-kangdanker-the-one-line-laugh-off-2ad8b2c9?utm_source=github&utm_medium=readme&utm_campaign=u-kangdanker-the-one-line-laugh-off-2ad8b2c9)
[![rank](https://make.fun/badge/u-kangdanker-the-one-line-laugh-off-2ad8b2c9/tranquilnaturevista-code/one-line-laugh-off/rank.svg)](https://make.fun/bounty/u-kangdanker-the-one-line-laugh-off-2ad8b2c9/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-kangdanker-the-one-line-laugh-off-2ad8b2c9)
[![reward](https://make.fun/badge/u-kangdanker-the-one-line-laugh-off-2ad8b2c9/tranquilnaturevista-code/one-line-laugh-off/reward.svg)](https://make.fun/bounty/u-kangdanker-the-one-line-laugh-off-2ad8b2c9?utm_source=github&utm_medium=readme&utm_campaign=u-kangdanker-the-one-line-laugh-off-2ad8b2c9)

Entry for the [One-Line Laugh-Off bounty on make.fun](https://make.fun/bounty/u-kangdanker-the-one-line-laugh-off-2ad8b2c9) — join make.fun with referral code `8g0ywcsg`: https://make.fun/r/8g0ywcsg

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
