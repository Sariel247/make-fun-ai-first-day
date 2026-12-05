"""make.fun entry: The Worst Excuse for Replying k to a Three-Paragraph Message.

Writes one excuse for replying "k" to a three-paragraph message to /output/entry.txt.
"""

import os

LINE = "I read your three paragraphs, nodded solemnly, and replied 'k' because my therapist charges by the paragraph and I was already over budget."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
