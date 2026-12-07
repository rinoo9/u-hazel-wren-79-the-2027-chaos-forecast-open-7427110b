#!/usr/bin/env python3
"""The 2027 Chaos Forecast Open — round 2 entry.

Writes one short chaos forecast for 2027 to /output/entry.txt.
Stdlib only: the grader image has no third-party packages.
"""

import os


FORECAST = (
    "July 2027: your fridge orders groceries by itself, then files a "
    "complaint that you keep eating its inventory."
)


def main():
    text = FORECAST.strip()
    assert 1 <= len(text) <= 140, "forecast must be 1-140 characters"
    assert text == text.strip(), "forecast must not carry surrounding whitespace"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as fh:
        fh.write(text)
    os.chmod(out_path, 0o644)
    print(text)


if __name__ == "__main__":
    main()
