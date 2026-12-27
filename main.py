#!/usr/bin/env python3
"""Write the fridge's one-line complaint to /output/entry.txt.

Deterministic: the same line on every run, no network, no randomness.
"""

import os

# The complaint is assembled from its two beats so the joke's timing
# stays readable: months of loyal cold storage first, then the owner's
# public betrayal in front of guests. Keeping the kept items and the
# announcement as named constants makes either half easy to revise
# without disturbing the other.
KEPT_ITEMS = "your half-onion, mystery sauce, and March birthday cake"
ANNOUNCEMENT = "'Sorry, there's basically nothing in the fridge.'"

LINE = (
    f"Months I kept {KEPT_ITEMS} cold \u2014 then guests come "
    f"and you announce, {ANNOUNCEMENT}"
)


def validate(line: str) -> str:
    """Return ``line`` unchanged, or fail loudly if it breaks the spec.

    The entry must be exactly one line of 1-280 characters. Checking
    here, before any file is touched, means a future edit to the
    complaint can never silently produce an invalid submission file.
    """
    if not 1 <= len(line) <= 280:
        raise ValueError(f"line must be 1-280 chars, got {len(line)}")
    if "\n" in line or "\r" in line:
        raise ValueError("line must not contain a newline")
    return line


def main() -> None:
    line = validate(LINE)
    path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    directory = os.path.dirname(os.path.abspath(path))
    os.makedirs(directory, exist_ok=True)
    # Exactly one line, no trailing newline; keep the file to the
    # complaint itself so the character count is unambiguous.
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(line)


if __name__ == "__main__":
    main()
