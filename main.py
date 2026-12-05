"""make.fun entry: Sell a Comb to a Bald Man in One Line.

Writes a one-line pitch that sells something absurd to the person who needs it least, to /output/entry.txt.
"""

import os

LINE = "A life jacket, $19 — even the ocean's best swimmer deserves a day off, and your shark has never had one."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
