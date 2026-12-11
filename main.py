"""The Funniest One-Line Thing Your Laptop Said Before Dying — make.fun entry.

Pure Python stdlib. Writes one line, in the dying laptop's own voice, to
/output/entry.txt (the program/v1 artifact). Deterministic: the same
line every run.
"""

import os

# v4 (final): dropped "battery" — "1%" alone is how a laptop reports
# itself — and added "again", so the owner is a repeat offender, not a
# first-timer. The short evidence list makes the murder accusation hit
# faster; 1% + 47 tabs + Chrome is instantly, specifically a laptop.
LINE = "1%, 47 tabs, and you opened Chrome again. I didn't die \u2014 I was murdered."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
