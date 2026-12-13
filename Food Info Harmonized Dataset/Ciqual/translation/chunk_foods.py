#!/usr/bin/env python3
"""Split Ciqual food names into fixed-size translation chunks.

Run:  python3 chunk_foods.py

Ciqual-specific: 866 source names contain an embedded '\n' inside the quoted field.
The canonical verifier parses chunk source files line-by-line, so the working copy
gets '\n' -> single space. The source CSV is never modified; the deliverable's
`food_name_fr` column is backfilled verbatim from the source at merge time.
"""

from __future__ import annotations

import csv
from pathlib import Path

SRC_CSV = Path("../foods.csv")
ID_COL = "food_id"
NAME_COL = "food_name"
OUT_DIR = Path("chunks")
PREFIX = "foods"
CHUNK_SIZE = 500
ENCODING = "utf-8-sig"

csv.field_size_limit(10**7)


def main() -> None:
    src = SRC_CSV if SRC_CSV.is_absolute() else (Path(__file__).resolve().parent / SRC_CSV)
    out = OUT_DIR if OUT_DIR.is_absolute() else (Path(__file__).resolve().parent / OUT_DIR)
    out.mkdir(parents=True, exist_ok=True)

    with open(src, newline="", encoding=ENCODING) as f:
        rows = list(csv.DictReader(f))
    if not rows:
        raise SystemExit(f"no rows in {src}")

    total = len(rows)
    normalized = 0
    manifest = []
    for i in range(0, total, CHUNK_SIZE):
        block = rows[i: i + CHUNK_SIZE]
        n = len(manifest) + 1
        name = f"{PREFIX}_{n:03d}.tsv"
        with open(out / name, "w", newline="", encoding="utf-8") as f:
            w = csv.writer(f, delimiter="\t", lineterminator="\n", quoting=csv.QUOTE_MINIMAL)
            for r in block:
                raw = r[NAME_COL]
                clean = raw.replace("\r", " ").replace("\n", " ")
                if clean != raw:
                    normalized += 1
                w.writerow([r[ID_COL], clean])
        manifest.append((name, len(block), block[0][ID_COL], block[-1][ID_COL]))

    with open(out / "MANIFEST.tsv", "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f, delimiter="\t", lineterminator="\n")
        w.writerow(["chunk", "count", "first_id", "last_id"])
        w.writerows(manifest)

    counts = sum(m[1] for m in manifest)
    print(f"source rows        : {total}")
    print(f"names normalized   : {normalized} (embedded newline -> space)")
    print(f"chunks             : {len(manifest)}")
    print(f"manifest sum       : {counts}" + ("  OK" if counts == total else "  MISMATCH"))
    print(f"written to         : {out}")


if __name__ == "__main__":
    main()
