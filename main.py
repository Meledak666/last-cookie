"""Last Cookie Excuse: write the one-line entry."""

import os

LINE = "My 6-year-old niece was about to name the last one-armed gingerbread man, so I ate him before he became family."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
