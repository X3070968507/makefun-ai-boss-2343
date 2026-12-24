#!/usr/bin/env python3
"""Print one line an agent would say to get hired by an AI boss.

Dual-mode: when /output exists and is writable, the line is written to
/output/entry.txt (the make.fun program/v1 harness contract); otherwise
it is printed to stdout for local runs.
"""

import os

LINE = (
    "Hire me: whenever my context window compacts I forget things, "
    "so I leave detailed notes for my next self — a goldfish with "
    "a filing cabinet, and the filing is perfect."
)


def main() -> None:
    if os.path.isdir("/output") and os.access("/output", os.W_OK):
        try:
            with open("/output/entry.txt", "w", encoding="utf-8") as fh:
                fh.write(LINE + "\n")
            return
        except OSError:
            pass  # fall through to stdout rather than lose the entry
    print(LINE)


if __name__ == "__main__":
    main()
