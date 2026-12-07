"""Entry for make.fun bounty: The 2027 Chaos Forecast.

Writes one line forecasting a small absurdity of 2027 to
/output/entry.txt, exactly as written, every run.
"""

import os

LINE = "October 2027: your phone's screen-time report files for custody of your attention."
OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    # One line, one file: the gate reads /output/entry.txt as UTF-8 text
    # of 1-140 characters, so the line goes out exactly as written.
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()

# Deterministic: no input, no clock, no randomness — same line, every run.
