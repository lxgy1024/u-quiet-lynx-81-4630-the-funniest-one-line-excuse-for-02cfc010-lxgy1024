"""One-line excuse for being late."""

import os

LINE = "Sorry I'm late; my Roomba held my left shoe hostage under the couch and demanded three crumbs, exact change only."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
