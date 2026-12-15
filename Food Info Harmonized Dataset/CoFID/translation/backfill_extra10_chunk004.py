#!/usr/bin/env python3
"""Backfill chunk 004 after the _terms_extra10.tsv addition.

Two kinds of fix:
- `Horlicks, powder` / `Ovaltine, powder`: the locked entry is a 短语 spanning two source
  segments, so the single-segment walk matched `powder` -> 粉末 and reported a false
  violation. The 组合 entries make the two-segment match explicit; the translations were
  already correct and are unchanged.
- Head echoes: 寿司，三文鱼握寿司 / 咖喱，普纳咖喱虾 — the head noun is now part of the
  组合 entry.

Run:  python3 backfill_extra10_chunk004.py
"""

from __future__ import annotations

import csv
from pathlib import Path

HERE = Path(__file__).resolve().parent
CHUNK = HERE / "chunks" / "foods_004.zh.tsv"

PATCH = {
    "9016361": "三文鱼握寿司",
    "9016362": "金枪鱼握寿司",
    "9016365": "普纳咖喱虾（prawn bhuna），外卖",
    "9016366": "马德拉斯咖喱虾，外卖",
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
