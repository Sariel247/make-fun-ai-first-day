"""make.fun entry: Planet Earth v2.0 Patch Notes.

Writes a dry changelog-style patch note for Planet Earth v2.0 to /output/entry.txt.
"""

import os

ENTRY = "Fixed a bug where the elevator only arrived after you had already committed to the stairs."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
