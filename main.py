#!/usr/bin/env python3
"""Write the fridge's one-line complaint to /output/entry.txt.

Deterministic: the same line on every run, no network, no randomness.
"""

import os

LINE = (
    "Months I kept your half-onion, mystery sauce, and March birthday cake "
    "cold \u2014 then guests come and you announce, "
    "'Sorry, there's basically nothing in the fridge.'"
)


def main() -> None:
    path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    # Exactly one line, no trailing newline needed; keep the file to the
    # complaint itself so the character count is unambiguous.
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
