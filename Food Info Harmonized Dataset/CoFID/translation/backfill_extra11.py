#!/usr/bin/env python3
"""Backfill chunk 005 after the chump disambiguation and _terms_extra11.tsv.

- `chump chops` was locked to the same string as `chump steaks` (臀肉排), which collided
  two different cuts. chops is now 臀肉带骨排.
- `Chicken, skin` / `Turkey, skin` / `Brain, lamb` fell back to 鸡肉，皮 / 火鸡肉，皮 /
  脑，羊肉 while the parallel offal entries are single units; they are now 组合 entries.
- `Chicken, portions` (comma-split source) had no 组合 entry, so it fell back to 鸡肉，块.

Run:  python3 backfill_extra11.py
"""

from __future__ import annotations

import csv
from pathlib import Path

HERE = Path(__file__).resolve().parent
CHUNK = HERE / "chunks" / "foods_005.zh.tsv"

PATCH = {
    "9018115": "羊肉，臀肉带骨排，生的，瘦肉与脂肪",
    "9018116": "羊肉，臀肉带骨排，生的，瘦肉与脂肪，连骨称重",
    "9018117": "羊肉，臀肉带骨排，油炸，瘦",
    "9018118": "羊肉，臀肉带骨排，油炸，瘦，连脂肪连骨称重",
    "9018119": "羊肉，臀肉带骨排，油炸，瘦肉与脂肪",
    "9018120": "羊肉，臀肉带骨排，油炸，瘦肉与脂肪，连骨称重",
    "9018292": "鸡皮，生的",
    "9018316": "鸡皮，砂锅炖制",
    "9018332": "鸡皮，烘烤/烧烤，干",
    "9018333": "鸡皮，烘烤/烧烤，湿润",
    "9018351": "火鸡皮，生的",
    "9018362": "火鸡皮，干，烘烤",
    "9018363": "火鸡皮，湿润，烘烤",
    "9018392": "羊脑，水煮",
    "9018327": "鸡块（部位），未裹层，深油炸，肉与皮",
    "9018328": "鸡块（部位），未裹层，深油炸，肉与皮，连骨称重",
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
