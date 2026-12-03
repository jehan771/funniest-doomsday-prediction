#!/usr/bin/env python3
"""Funniest Doomsday Prediction entry.

Writes one line naming the day the world ends and a short funny reason
to /output/entry.txt. Deterministic: the same bytes on every run.
Standard library only, no randomness, no clock, no network.
"""

import os

LINE = (
    "The world ends on December 31st, 2099, when the calendar "
    "runs out of pages and nobody ordered more."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    # Write exactly the line, no trailing newline, so the file bytes
    # are the prediction itself and nothing else.
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
