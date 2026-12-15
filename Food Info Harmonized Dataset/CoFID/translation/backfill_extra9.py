#!/usr/bin/env python3
"""Backfill chunk 003 after the _terms_extra9.tsv addition.

Head `Chilli` in CoFID is the chilli-con-carne style dish, not the pepper. The worker had
to follow the locked single entry (辣椒) and flagged the three rows; the dish wording is
now locked as 组合 entries and the rows are patched here.

Run:  python3 backfill_extra9.py
"""

from __future__ import annotations

import csv
from pathlib import Path

HERE = Path(__file__).resolve().parent
CHUNK = HERE / "chunks" / "foods_003.zh.tsv"

PATCH = {
    "9015640": "蔬菜辣味炖菜（chilli），家庭自制",
    "9015719": "豆与小扁豆辣味炖菜（chilli），家庭自制",
    "9015720": "阔恩（Quorn）辣味炖菜，家庭自制",
}


def main() -> None:
    with open(CHUNK, newline="", encoding="utf-8-sig") as f:
        rows = list(csv.reader(f, delimiter="\t"))
    header, body = rows[0], rows[1:]
    changed = 0
    for row in body:
        new = PATCH.get(row[0])
        if new is None or row[1] == new:
            continue
        print(f"{row[0]}: {row[1]}  ->  {new}")
        row[1] = new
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
