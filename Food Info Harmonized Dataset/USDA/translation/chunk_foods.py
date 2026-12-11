#!/usr/bin/env python3
"""把 foods.csv 按原始顺序切成 28 块（500 条/块），生成切块清单。

产物：chunks/foods_NNN.tsv  列：food_id \t food_name
      chunks/MANIFEST.tsv   列：chunk \t start \t end \t count
"""

from __future__ import annotations

import csv
from pathlib import Path

HERE = Path(__file__).resolve().parent
USDA_DIR = HERE.parent
SRC = USDA_DIR / "foods.csv"
CHUNK_DIR = HERE / "chunks"
CHUNK_SIZE = 500


def main():
    CHUNK_DIR.mkdir(exist_ok=True)
    with open(SRC, newline="", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))

    manifest = []
    for i, start in enumerate(range(0, len(rows), CHUNK_SIZE), start=1):
        block = rows[start:start + CHUNK_SIZE]
        name = f"foods_{i:03d}"
        path = CHUNK_DIR / f"{name}.tsv"
        with open(path, "w", encoding="utf-8", newline="") as f:
            for r in block:
                # 用转义保证 TSV 单元格不被换行/制表符破坏
                fid = r["food_id"]
                fname = r["food_name"].replace("\t", " ").replace("\r", " ").replace("\n", " ")
                f.write(f"{fid}\t{fname}\n")
        manifest.append((f"{name}.tsv", block[0]["food_id"], block[-1]["food_id"], len(block)))

    with open(CHUNKS_MANIFEST, "w", encoding="utf-8", newline="") as f:
        f.write("chunk\tfirst_id\tlast_id\tcount\n")
        for name, first, last, count in manifest:
            f.write(f"{name}\t{first}\t{last}\t{count}\n")

    print(f"切块完成：{len(manifest)} 块，合计 {sum(m[3] for m in manifest)} 条")


CHUNKS_MANIFEST = CHUNK_DIR / "MANIFEST.tsv"

if __name__ == "__main__":
    main()
