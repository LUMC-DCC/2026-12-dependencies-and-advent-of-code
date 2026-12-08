"""Advent of Code starter: copy to day01.py, day02.py, ...

Usage:
    python day01.py input.txt      # your puzzle input (don't commit it)
    python day01.py --example      # the small example from the puzzle text
"""
import sys

# Paste the example from the puzzle page between the quotes.
# Keep it local: the puzzle text isn't ours to publish.
EXAMPLE = """\
"""
EXPECTED_PART1 = None  # the example answer the puzzle gives for part 1
EXPECTED_PART2 = None  # ... and for part 2, once you get there


def parse(text):
    """Turn the raw input into something useful. Start with a list of lines."""
    return text.strip().splitlines()


def part1(data):
    return None


def part2(data):
    return None


def main():
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    if sys.argv[1] == "--example":
        data = parse(EXAMPLE)
        for name, solve, expected in [("part 1", part1, EXPECTED_PART1), ("part 2", part2, EXPECTED_PART2)]:
            got = solve(data)
            status = "ok" if got == expected else f"expected {expected}"
            print(f"{name}: {got} ({status})")
    else:
        with open(sys.argv[1]) as f:
            data = parse(f.read())
        print("part 1:", part1(data))
        print("part 2:", part2(data))


if __name__ == "__main__":
    main()
