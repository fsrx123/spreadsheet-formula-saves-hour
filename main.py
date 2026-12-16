#!/usr/bin/env python3
"""Entry for make.fun bounty: One Spreadsheet Formula That Saves an Hour.

Writes the formula guide to /output/entry.txt.
"""

import os

ENTRY = """THE WHOLE LEADERBOARD IN ONE CELL (Google Sheets)
Paste into any empty cell, e.g. D2:
=QUERY(A2:B,"select A,sum(B) where A<>'' group by A order by sum(B) desc",0)

Example (headers Name|Amount, rows 2-7):
Ana 40 / Ben 25 / Ana 15 / (blank) 99 / Ben 35 / Cy 70
It spills, biggest total first:
Cy 70
Ben 60
Ana 55
Blank names drop out, repeats merge, later rows pasted into A:B update it alone.

When to reach for it: any long name-and-amount log needing per-person totals (sales, expenses, points), instead of a pivot table or hand-deduplicating names then dragging SUMIF down.

Error checklist:
- #REF!: the spill is blocked — clear cells below and right of the formula.
- Totals too small: text amounts (left-aligned, pasted $) get skipped; reformat B as numbers.
- A name twice: trailing spaces make "Ana " someone else; trim column A.
- Header becomes a person: start at A2:B, not A1, and keep the ,0.
- Log in C:D instead: change the A and B inside the quotes too, not just the range."""


def main() -> None:
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
