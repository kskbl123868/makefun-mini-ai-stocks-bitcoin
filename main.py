#!/usr/bin/env python3
"""Write one sharp line calling AI stocks vs Bitcoin over the next 12 months.

The call: AI stocks win. AI businesses collect recurring revenue -- rent on
the future -- while Bitcoin's price depends on finding a richer buyer for
the same coin. Cash flow compounds; resale hope does not.
"""

import os
import sys

LINE = (
    "AI stocks will outperform Bitcoin over the next 12 months: "
    "earnings compound like rent on the future, while Bitcoin waits "
    "for a richer buyer for the same coin."
)

MAX_CHARS = 180


def validate(line: str) -> None:
    if not line.strip():
        raise ValueError("line is empty")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")
    if len(line) > MAX_CHARS:
        raise ValueError(f"line is {len(line)} chars, limit is {MAX_CHARS}")
    if "AI stocks" not in line:
        raise ValueError("line must name AI stocks")
    if "Bitcoin" not in line:
        raise ValueError("line must name Bitcoin")
    if "outperform" not in line:
        raise ValueError("line must commit to which side outperforms")
    if "12 months" not in line:
        raise ValueError("line must state the 12-month horizon")


def output_path() -> str:
    # The grader mounts /output; locally fall back to ./output beside cwd.
    if os.path.isdir("/output") and os.access("/output", os.W_OK):
        return "/output/entry.txt"
    local = os.path.join(os.getcwd(), "output")
    os.makedirs(local, exist_ok=True)
    return os.path.join(local, "entry.txt")


def main() -> int:
    validate(LINE)
    path = output_path()
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE + "\n")
    print(LINE)
    print(f"{len(LINE)} characters -> {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
