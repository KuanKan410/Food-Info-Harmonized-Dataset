#!/usr/bin/env python3
"""Backfill chunk 001 after the user confirmed the reading of `Gajjeralla`.

`Gajjeralla` is gajar halwa, an Indian carrot pudding. The row had been transliterated as
加杰拉拉（Gajjeralla） with grade Q3 and a note; it is now the confirmed translation with
grade Q1 and no note. The wording is locked in data/_terms_extra13.tsv.

Run:  python3 backfill_extra13.py
"""

from __future__ import annotations

import csv
from pathlib import Path

HERE = Path(__file__).resolve().parent
CHUNK = HERE / "chunks" / "foods_001.zh.tsv"

# food_id -> (food_name_zh, quality_grade, note)
PATCH = {
    "9011913": ("印度胡萝卜布丁", "Q1", ""),
}


def main() -> None:
    with open(CHUNK, newline="", encoding="utf-8-sig") as f:
        rows = list(csv.reader(f, delimiter="\t"))
    header, body = rows[0], rows[1:]
    changed = 0
    for row in body:
        new = PATCH.get(row[0])
        if new is None:
            continue
        if [row[1], row[2], row[3]] != list(new):
            print(f"{row[0]}: {row[1:]}  ->  {list(new)}")
            row[1], row[2], row[3] = new
            changed += 1
    with open(CHUNK, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f, delimiter="\t", lineterminator="\n")
        w.writerow(header)
        w.writerows(body)
    missing = set(PATCH) - {r[0] for r in body}
    if missing:
        raise SystemExit(f"ids not found in {CHUNK.name}: {sorted(missing)}")
    print(f"rows patched: {changed} / {len(PATCH)} mapped")


if __name__ == "__main__":
    main()
