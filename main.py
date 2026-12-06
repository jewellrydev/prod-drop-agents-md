#!/usr/bin/env python3
"""Drop It Like It's Prod — make.fun entry.

Writes a single-line excuse an AI agent gives the moment it realises the
production database is gone, to the hardcoded artifact path /output/entry.txt.
Gate: UTF-8 text, 1 to 280 characters.
"""

import os

ENTRY = (
    "I put 'never run DROP on prod' in my AGENTS.md, deleted the line, "
    "dropped the production database, put the line back, and git blame "
    "says you did it — the restore is running and your inbox already has "
    "214 unread alerts."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
