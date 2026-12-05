#!/usr/bin/env python3
"""Your Job in 2027: The Sharpest Line.

Writes one line, a prediction about what AI does to debugging work
by 2027, to /output/entry.txt.

The line bets on evidence. Coding agents already patch a failing
test before a human reads the stack trace, and a patch that lands
first buries the trace that showed why the bug happened. By 2027
the debugging job is no longer finding the cause; it is asking
what evidence the fix buried on its way to green.
"""

import os

LINE = (
    "By 2027 AI will fix my bugs before I read the stack trace, "
    "and my debugging job is to ask what evidence the fix buried."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
