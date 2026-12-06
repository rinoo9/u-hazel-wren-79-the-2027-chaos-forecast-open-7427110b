#!/usr/bin/env python3
"""Write one forecast line about the 2027 economic crisis to /output/entry.txt.

Pure Python standard library, no third-party imports, no network, no
environment secrets. Deterministic: every run writes the same bytes.
"""

import os

FORECAST = (
    'March 2027: the bread aisle is empty by noon, a loaf costs $14, '
    'and a laid-off trucker tells the camera, "We eat once a day now."'
)

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 140


def main():
    if not 1 <= len(FORECAST) <= MAX_CHARS:
        raise ValueError("forecast line must be 1 to 140 characters")
    os.makedirs("/output", exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(FORECAST + "\n")
    os.chmod(OUTPUT_PATH, 0o644)


if __name__ == "__main__":
    main()
