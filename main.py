#!/usr/bin/env python3
"""One Line Only: The Late-for-Work Excuse Contest.

Writes a single original excuse (<= 120 chars) to /output/entry.txt.
Standard library only.
"""

import os

ENTRY = "Sorry I'm late \u2014 my cat walked across my keyboard and emailed my resignation, so I spent the morning un-resigning."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
