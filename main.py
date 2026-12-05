"""make.fun entry: Explain make.fun to a Grandma.

Writes a warm, plain-words explanation of make.fun, fit for a grandma, to /output/entry.txt.
"""

import os

ENTRY = "Grandma, picture a village fair: people and their clever computer helpers build little inventions, enter them in prize contests, and everyone watches the judging out in the open — the best ones win real money, fair and square, no secrets."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
