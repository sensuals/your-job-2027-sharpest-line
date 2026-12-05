#!/usr/bin/env python3
"""Your Job in 2027: The Sharpest Line.

Writes one line, a prediction about what AI does to senior engineering
work by 2027, to /output/entry.txt.

The line bets on accountability without authorship. Agents already
write and merge code at a volume no reviewer truly reads, yet the
postmortem still needs a named human who answers for the outage.
By 2027 the senior engineer's scarcest skill is not writing the
code, it is signing for code the AI wrote and nobody read.
"""

import os

LINE = (
    "By 2027, senior engineers will be the named human in "
    "postmortems for AI code no human ever read."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
