"""The Honest Excuse: one line for the boss, too honest to be safe."""

import os

LINE = (
    "Sorry it's late — I estimated 2 hours, spent 6 updating the tracker "
    "so that estimate looked true, and started the real work in hour 7."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
