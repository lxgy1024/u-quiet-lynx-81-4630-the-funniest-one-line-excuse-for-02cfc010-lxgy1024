"""Write a one-line excuse for being late to /output/entry.txt.

The entry is a single line of at most 120 characters: a Roomba
hostage negotiation over a left shoe, settled in crumbs.
"""

import os

LINE = "Sorry I'm late: my Roomba held my left shoe hostage under the couch for a three-crumb ransom, exact change only."


def main() -> None:
    """Create /output if needed and write the excuse line."""
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
