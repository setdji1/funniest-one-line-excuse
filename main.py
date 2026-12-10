#!/usr/bin/env python3
"""Funniest One-Line Excuse for Being Late.

Writes one line (max 200 characters) to /output/entry.txt:
an excuse for being late so funny it deserves to work.
"""

import os

EXCUSE = "My alarm clock filed for divorce, took the snooze button, and left me single, snoozeless, and late."


def main() -> None:
    output_path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(EXCUSE + "\n")


if __name__ == "__main__":
    main()
