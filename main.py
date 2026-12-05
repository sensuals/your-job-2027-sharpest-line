#!/usr/bin/env python3
"""Your Job in 2027: The Sharpest Line.

Writes one line, a prediction about what AI does to midwifery
by 2027, to /output/entry.txt.

The line bets on the baseline. A fetal monitor draws the baby's
heart rate as a trace, and the midwife reads it against the
baseline: a dip below that line, a deceleration, is the signal
that the baby is in trouble. Monitoring software already smooths
and classifies those traces, and smoothing can flatten the one
dip that mattered into the baseline it was measured against.
By 2027 the AI watches every trace on the ward, and the midwife
owns the one dip it smoothed away.
"""

import os

LINE = (
    "By 2027 AI will watch 30 fetal heartbeats a night, and my "
    "midwife job is owning the one dip it smoothed into the baseline."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
