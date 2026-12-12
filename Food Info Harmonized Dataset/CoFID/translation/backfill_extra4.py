#!/usr/bin/env python3
"""Backfill chunk 002 after the _terms_extra4.tsv terminology addition.

Same rule as backfill_extra2.py: a terminology addition only counts once the finished
rows are patched, and the patch lives in the chunk file so the deliverable can be
regenerated from it.

Run:  python3 backfill_extra4.py
"""

from __future__ import annotations

import csv
from pathlib import Path

HERE = Path(__file__).resolve().parent
CHUNK = HERE / "chunks" / "foods_002.zh.tsv"

PATCH = {
    "9013143": "甜脆豌豆，生的",
    "9013594": "甜脆豌豆，无盐水煮",
    "9013495": "新马铃薯与沙拉马铃薯，无盐水煮，肉与皮",
    "9013610": "新马铃薯与沙拉马铃薯，盐水煮，肉与皮",
    "9013618": "新马铃薯与沙拉马铃薯，仅肉，生的",
    "9013293": "平菇，生的",
    "9014039": "富尔特鳄梨，仅肉",
    "9014040": "富尔特鳄梨，仅肉，连皮连核称重",
    "9014159": "加利亚甜瓜，仅肉",
    "9014160": "加利亚甜瓜，仅肉，整只称重",
    "9014161": "加利亚甜瓜，仅肉，连皮称重",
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
