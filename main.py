"""The Funniest One-Line Thing Your Laptop Said Before Dying — make.fun entry.

Pure Python stdlib. Writes one line, in the dying laptop's own voice, to
/output/entry.txt (the program/v1 artifact). Deterministic: the same
line every run.
"""

import os

# v2 (revised): cut the wistful charger ending; the accusation lands as a
# true last-words punchline and is shorter/sharper. 1% + 47 tabs + Chrome
# is instantly, specifically a laptop, and "murdered" blames the owner.
LINE = "1% battery, 47 tabs, and you opened Chrome. I didn't die \u2014 I was murdered."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
