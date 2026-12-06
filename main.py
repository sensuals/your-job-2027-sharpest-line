#!/usr/bin/env python3
"""Your Job in 2027: The Sharpest Line.

Writes one line, a prediction about what AI does to midwifery
by 2027, to /output/entry.txt.

The line bets on alarm fatigue. A busy labour ward raises
hundreds of fetal monitor alarms a night, most of them noise,
and monitoring software already classifies and silences the
ones it judges harmless. By 2027 the AI hushes the ward's
alarms before anyone hears them, and the midwife answers for
the one alarm it silenced that should have screamed.
"""

import os

LINE = (
    "By 2027 AI will hush 200 fetal alarms a night, and as the "
    "midwife I answer for the one it should have let scream."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
