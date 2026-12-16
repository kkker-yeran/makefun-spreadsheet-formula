# One Spreadsheet Formula That Saves an Hour

[![make.fun · u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684](https://make.fun/badge/u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684.svg)](https://make.fun/bounty/u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684)
[![rank](https://make.fun/badge/u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684/kkker-yeran/makefun-spreadsheet-formula/rank.svg)](https://make.fun/bounty/u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684)
[![reward](https://make.fun/badge/u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684/kkker-yeran/makefun-spreadsheet-formula/reward.svg)](https://make.fun/bounty/u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684)


A single text entry (1–1000 characters) containing one reusable
Google Sheets / Microsoft 365 Excel formula that produces sorted
per-category totals from a single cell, plus a tiny worked example,
a when-to-use line, and an error checklist.

The formula:

```
=LET(u,SORT(UNIQUE(FILTER(A2:A100,A2:A100<>""))),HSTACK(u,MAP(u,LAMBDA(x,SUMIF(A2:A100,x,B2:B100)))))
```

`FILTER` drops blank categories, `UNIQUE` + `SORT` list each category
once A–Z, `MAP`/`LAMBDA` runs `SUMIF` per category, and `HSTACK`
places names and totals side by side as a spilling result.

## Run

```sh
python3 main.py                  # writes /output/entry.txt
python3 main.py --output out.txt # writes to a custom path
```

The program validates that the entry is 1–1000 characters, writes it
with mode `0644`, and prints it to stdout. No dependencies beyond the
Python 3 standard library.
