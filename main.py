"""make.fun entry: One-Star Review Written by the Cat.

Writes a one-star review from the cat's point of view to /output/entry.txt.
"""

import os

LINE = "One star. My human hogs MY chair, types on MY keyboard, ignores me for a glowing box. I deleted his meeting. No regrets."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
