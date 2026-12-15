#!/usr/bin/env python3
"""Backfill chunk 002 after aligning the Annona wording with the sibling databases.

USDA locks `sweetsop` -> 释迦果. CoFID calls the same species `Sugar apple`, and the
frozen CoFID layer had it as 番荔枝, which would split one species across two Chinese
names in a four-database merge. `_terms_extra3.tsv` is corrected to 释迦果 and the one
affected chunk row is patched here.

Run:  python3 backfill_extra5.py
"""

from __future__ import annotations

import csv
from pathlib import Path

HERE = Path(__file__).resolve().parent
CHUNK = HERE / "chunks" / "foods_002.zh.tsv"

PATCH = {
    "9014076": "释迦果，仅肉",
    # AUSNUT/USDA now lock watercress -> 西洋菜 (the sibling terminology was updated after
    # chunk 002 was written); the CoFID rebuild inherited the new wording.
    "9013669": "西洋菜，生的",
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
