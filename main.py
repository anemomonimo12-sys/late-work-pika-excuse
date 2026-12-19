"""LateAgain: one-line App Store-style pitch for a late-excuse app."""

import os

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 160

LINE = (
    "LateAgain turns late-morning panic into boss-ready excuses "
    "in one tap — download today's: 'My Roomba unionized, "
    "barricaded the hall, demanded weekends off.'"
)


def main() -> None:
    assert "\n" not in LINE, "entry must be a single line"
    assert len(LINE) <= MAX_CHARS, f"entry is {len(LINE)} chars, max {MAX_CHARS}"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
