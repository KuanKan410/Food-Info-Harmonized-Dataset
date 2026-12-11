#!/usr/bin/env python3
"""Split a named column of a food table into fixed-size translation chunks.

Edit CONFIG, then run:  python chunk_names.py

Writes chunks/<prefix>_001.tsv ... plus chunks/MANIFEST.tsv. Chunk files carry no header
and two tab-separated columns (id, name); the manifest records per-chunk row counts and
id ranges so the merge step can prove nothing was lost.
"""

from __future__ import annotations

import csv
from pathlib import Path

# ---------------------------------------------------------------- CONFIG
SRC_CSV = Path("../foods.csv")      # source table, relative to this script
ID_COL = "food_id"
NAME_COL = "food_name"
OUT_DIR = Path("chunks")
PREFIX = "foods"                    # -> foods_001.tsv
CHUNK_SIZE = 500
ENCODING = "utf-8-sig"              # source CSVs often carry a BOM
# -----------------------------------------------------------------------

csv.field_size_limit(10**7)


def main() -> None:
    src = SRC_CSV if SRC_CSV.is_absolute() else (Path(__file__).resolve().parent / SRC_CSV)
    out = OUT_DIR if OUT_DIR.is_absolute() else (Path(__file__).resolve().parent / OUT_DIR)
    out.mkdir(parents=True, exist_ok=True)

    with open(src, newline="", encoding=ENCODING) as f:
        rows = list(csv.DictReader(f))
    if not rows:
        raise SystemExit(f"no rows in {src}")
    for col in (ID_COL, NAME_COL):
        if col not in rows[0]:
            raise SystemExit(f"column {col!r} not in {list(rows[0])}")

    total = len(rows)
    manifest: list[tuple[str, int, str, str]] = []
    for i in range(0, total, CHUNK_SIZE):
        block = rows[i : i + CHUNK_SIZE]
        n = len(manifest) + 1
        name = f"{PREFIX}_{n:03d}.tsv"
        with open(out / name, "w", newline="", encoding="utf-8") as f:
            w = csv.writer(f, delimiter="\t", lineterminator="\n")
            for r in block:
                w.writerow([r[ID_COL], r[NAME_COL]])
        manifest.append((name, len(block), block[0][ID_COL], block[-1][ID_COL]))

    with open(out / "MANIFEST.tsv", "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f, delimiter="\t", lineterminator="\n")
        w.writerow(["chunk", "count", "first_id", "last_id"])
        w.writerows(manifest)

    counts = sum(m[1] for m in manifest)
    print(f"source rows : {total}")
    print(f"chunks      : {len(manifest)}")
    print(f"manifest sum: {counts}" + ("  OK" if counts == total else "  MISMATCH"))
    print(f"written to  : {out}")


if __name__ == "__main__":
    main()
