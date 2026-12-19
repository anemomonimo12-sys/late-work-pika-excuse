import os

LINE = (
    "LateAgain turns morning panic into boss-ready excuses in one tap "
    "— mine today: 'My Roomba unionized, barricaded the hallway, "
    "and demanded weekends off.'"
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
