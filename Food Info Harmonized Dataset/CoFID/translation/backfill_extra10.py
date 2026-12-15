#!/usr/bin/env python3
"""Backfill chunk 001 after the _terms_extra8.tsv wording for `made with water`.

`made with water` is locked as 用水制作 (extra8). Two chunk-001 jelly rows had been
written as 用水冲调, which is the wording locked for `made up with water`; leaving both
spellings would split one concept across the dataset.

Run:  python3 backfill_extra10.py
"""

from __future__ import annotations

import csv
from pathlib import Path

HERE = Path(__file__).resolve().parent
CHUNK = HERE / "chunks" / "foods_001.zh.tsv"

PATCH = {
    "9012237": "果冻，用水制作",
    "9012516": "无糖果冻，用水制作",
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
