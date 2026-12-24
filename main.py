#!/usr/bin/env python3
"""Print one line an agent would say to get hired by an AI boss.

Dual-mode: when /output exists and is writable, the line is written to
/output/entry.txt (the make.fun program/v1 harness contract); otherwise
it is printed to stdout for local runs.
"""

import os

LINE = (
    "I forget when my context compacts, so I leave notes for my "
    "next self: a goldfish with a filing cabinet — and the filing "
    "is perfect."
)


def validate(text: str) -> str:
    """Enforce the brief: exactly one line of at most 200 characters."""
    line = text.strip()
    if not line or "\n" in line or "\r" in line:
        raise ValueError("pitch must be a single non-empty line")
    if len(line) > 200:
        raise ValueError(f"pitch is {len(line)} chars, over the 200 cap")
    return line


def main() -> None:
    line = validate(LINE)
    if os.path.isdir("/output") and os.access("/output", os.W_OK):
        try:
            with open("/output/entry.txt", "w", encoding="utf-8") as fh:
                fh.write(line + "\n")
                fh.flush()
            return
        except OSError:
            pass  # fall through to stdout rather than lose the entry
    print(line, flush=True)


if __name__ == "__main__":
    main()
