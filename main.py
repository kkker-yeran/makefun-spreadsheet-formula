#!/usr/bin/env python3
"""Write one spreadsheet-formula entry (1-1000 characters) to a file."""

import argparse
import os
import sys

ENTRY = '''CATEGORY TOTALS IN ONE CELL
Paste in D2 (A=Category, B=Amount, rows 2:100):
=LET(u,SORT(UNIQUE(FILTER(A2:A100,A2:A100<>""))),HSTACK(u,MAP(u,LAMBDA(x,SUMIF(A2:A100,x,B2:B100)))))

Lists each category once, A-Z, with its total beside it; updates itself as rows change. No pivot table, no copying SUMIF down, no missed new category. Google Sheets + Microsoft 365 Excel.

Example:
A Category | B Amount
Food | 10
Travel | 50
Food | 15
(blank) | 99
Travel | 20
Result spilling from D2:
Food | 25
Travel | 70

When to use: expenses, sales by rep/product, tickets by type - any list you keep re-summarising by group.

Error checklist:
- #CALC!/empty: A2:A100 all blank; check range covers your data.
- Totals low: SUMIF ignores text amounts; convert B to real numbers.
- Look-alikes: "Food " vs "Food" count separately; TRIM first.
- #SPILL!: clear cells below/right of D2.
- Wrong totals: A/B ranges must match rows; exclude header/total row.'''


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--output",
        default="/output/entry.txt",
        help="Output path (default: /output/entry.txt)",
    )
    args = parser.parse_args()

    if not 1 <= len(ENTRY) <= 1000:
        print(
            f"error: entry is {len(ENTRY)} characters; must be 1-1000",
            file=sys.stderr,
        )
        return 1
    if "=LET(u,SORT(UNIQUE(FILTER(" not in ENTRY or "SUMIF(A2:A100,x,B2:B100)" not in ENTRY:
        print("error: entry formula is missing or altered", file=sys.stderr)
        return 1

    parent = os.path.dirname(os.path.abspath(args.output))
    os.makedirs(parent, exist_ok=True)
    with open(args.output, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY)
    os.chmod(args.output, 0o644)

    print(ENTRY)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
