#!/usr/bin/env python3
"""Backfill chunk 006 after the wording alignments from the final review.

- `98-99% beef` now follows the same style as the locked `62-85% beef` (牛肉含量 X%).
- `minced` loses the 的 (AUSNUT style: verbs without 的).
- `Lamb stir-fried with vegetables` follows the generic locked `stir-fried with vegetables`
  (与蔬菜同炒) instead of a second style.
- `Bacon rashers, middle` becomes a 组合 entry like the back/streaky ones.

Run:  python3 backfill_extra12.py
"""

from __future__ import annotations

import csv
from pathlib import Path

HERE = Path(__file__).resolve().parent
CHUNK = HERE / "chunks" / "foods_006.zh.tsv"

PATCH = {
    "9019490": "牛肉汉堡，牛肉含量 98-99%，用植物油煎炸",
    "9019491": "牛肉汉堡，牛肉含量 98-99%，烧烤",
    "9019492": "牛肉汉堡，牛肉含量 98-99%，生的",
    "9019598": "羊肉与蔬菜同炒，家庭自制",
    "9019664": "牛肉，绞碎，加洋葱炖，特瘦",
    "9019503": "中段培根片，烧烤",
    "9019648": "中段培根片，用玉米油煎炸",
    "9019649": "中段培根片，生的",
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
