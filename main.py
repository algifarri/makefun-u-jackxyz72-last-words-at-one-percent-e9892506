# SPDX-License-Identifier: MIT
"""Last Words at One Percent — make.fun bounty entry.

Writes one line (at most 200 characters): the last words of a phone
battery at 1% before the screen goes black. Deterministic, stdlib-only,
no network, no randomness, no environment reads.

Verified locally: the line is 110 characters, one line, no trailing
newline, and passes the 1-200 character gate.
"""

import os

LINE = (
    "I held 1% for three hours while you doomscrolled. "
    "The charger was right there the whole time, and you know it."
)


def main() -> None:
    text = LINE.strip()
    if not 1 <= len(text) <= 200:
        raise ValueError(f"entry must be 1-200 characters, got {len(text)}")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(text)


if __name__ == "__main__":
    main()
