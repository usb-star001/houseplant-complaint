"""Houseplant's One-Line Complaint entry.

Writes one line to /output/entry.txt: the text a houseplant sends
after a week without water.
"""

import os

LINE = "Seven showers for you this week. Zero water for me. I have moved into your shower. Scoot over."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
