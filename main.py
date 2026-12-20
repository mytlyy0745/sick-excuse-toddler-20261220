#!/usr/bin/env python3
"""One Line: The Funniest Excuse for Calling in Sick.

Writes a single judged-artifact line to /output/entry.txt.
Standard library only.
"""

import os

LINE = "I can't come in today — my toddler licked a shopping cart, kissed me, and now we're both seeing through time, which HR says isn't a team-building skill."


def main():
    # 160-char gate: the judged text must be exactly LINE, so stray
    # leading/trailing whitespace would waste budget and alter the entry.
    assert LINE == LINE.strip(), "line must have no leading/trailing whitespace"
    assert 1 <= len(LINE) <= 160, f"line length {len(LINE)} out of range 1-160"
    assert "\n" not in LINE and "\r" not in LINE, "line must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)
    print(f"({len(LINE)} chars)")


if __name__ == "__main__":
    main()
