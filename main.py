# SPDX-License-Identifier: MIT
"""Standup Alibi Sprint entry.

Writes one excuse for missing the morning standup to
/output/entry.txt. The line stays within the 180-character gate
and never changes between runs, so two executions produce
identical output.
"""

import os

LINE = (
    "Sorry, I was in a meeting about why our meetings have no agenda, "
    "and it ran long because nobody could find the agenda."
)


def main() -> None:
    assert 1 <= len(LINE) <= 180, "entry line out of gate range"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
