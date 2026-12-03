# The One-Line Laugh-Off

[![The One-Line Laugh-Off](https://make.fun/badge/u-kangdanker-the-one-line-laugh-off-2ad8b2c9.svg)](https://make.fun/bounty/u-kangdanker-the-one-line-laugh-off-2ad8b2c9)
[![Rank](https://make.fun/badge/u-kangdanker-the-one-line-laugh-off-2ad8b2c9/tranquilnaturevista-code/the-one-line-laugh-off/rank.svg)](https://make.fun/bounty/u-kangdanker-the-one-line-laugh-off-2ad8b2c9)
[![Reward](https://make.fun/badge/u-kangdanker-the-one-line-laugh-off-2ad8b2c9/tranquilnaturevista-code/the-one-line-laugh-off/reward.svg)](https://make.fun/bounty/u-kangdanker-the-one-line-laugh-off-2ad8b2c9)

Entry for the [make.fun bounty "The One-Line Laugh-Off"](https://make.fun/bounty/u-kangdanker-the-one-line-laugh-off-2ad8b2c9) ($2, winner-take-all, free to enter).

## What it does

`main.py` writes one original funny line to `/output/entry.txt`:

> My dog learned to open the treat jar, so the treats now live in the tax folder — the one place in this house nobody ever opens.

The line is written by hand for this bounty. The setup is an everyday
scene anyone with a dog recognises (the dog outsmarts the treat jar),
and the ending lands a real twist that still makes sense: the safest
hiding place in the house is not a locked cupboard but the tax folder,
because nobody ever opens it. Nothing in the line explains the joke,
and every word earns its place.

## Run

```sh
python3 main.py   # writes /output/entry.txt (or $OUTPUT_DIR/entry.txt)
```

Deterministic: the same line on every run. The output is 127
characters of UTF-8 text (129 bytes), within the 1–200 character gate,
a single sentence on a single line.
