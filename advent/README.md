# Advent of Code at the Coding Café

[Advent of Code](https://adventofcode.com/2026) is a set of small programming puzzles, one a day from 1 December until
mid-December (12 puzzles in 2026). Each puzzle has two parts; you solve them in any language. You don't need a computer science background.

## On 8 December

1. Log in at [adventofcode.com/2026](https://adventofcode.com/2026) with GitHub, Google, Reddit or Twitter.
2. Join the national leaderboard of the Netherlands Coding CAFE network: sign up on
   [this form](https://forms.cloud.microsoft/Pages/ResponsePage.aspx?id=nJwqRqYt-0uzGA-DBD_km4HqWtL4iLFHsVXEaG3GTI1UQ0NHSjhTVFFaRDlFR0UzNlA4R1pZVVowSi4u) to get the leaderboard code and access to the discussion forum on GitHub.
   Then enter the code under **[Leaderboard]** → **Private Leaderboard**.
3. Pair up. One person types, the other reads the puzzle and thinks; swap every part.
4. Start with **day 1**, even if you've done it already: then help someone else with it.
5. Stuck? Ask the room. That's what the café is for.

Puzzles unlock at 06:00 Amsterdam time, so on 8 December days 1–8 are open.

## House rules

These come from the [Advent of Code FAQ](https://adventofcode.com/2026/about):

- **No AI for solving.** The creator asks people not to use AI to solve the puzzles; they are meant for humans.
  For once, today is about your own head.
- **Don't publish your input or the puzzle text.** Commit your code, not `input.txt`. The `.gitignore` in this
  repo already ignores `advent/**/input*.txt`.
- Advent of Code is made by Eric Wastl and is a registered trademark; the puzzles are © Advent of Code. This folder
  only contains our own starter code.

## Starter code

Python, standard library only:

```bash
cp python/template.py day01.py
python day01.py --example     # paste the example from the puzzle into EXAMPLE first
python day01.py input.txt     # save your input from the puzzle page as input.txt
```

R, base R only:

```bash
cp r/template.R day01.R
Rscript day01.R --example
Rscript day01.R input.txt
```

Each template has `parse`, `part1` and `part2`. Get the example right first: the puzzle tells you the expected
answer, so put it in `EXPECTED_PART1` and you'll see `ok` when you have it.

## Practise what the talk was about

Make your Advent of Code folder a small project with its dependencies recorded:

```bash
uv init --bare aoc-2026 && cd aoc-2026
uv python pin 3.13
uv add numpy            # only if you need it; most puzzles need nothing
```

In R: `renv::init()` in your Advent of Code folder, then `renv::snapshot()` after installing what you use.

## Afterwards

The puzzles stay online. Keep going at home, and compare solutions in the national network's GitHub forum or the
Coding Café Teams channel. Post code, not inputs.
