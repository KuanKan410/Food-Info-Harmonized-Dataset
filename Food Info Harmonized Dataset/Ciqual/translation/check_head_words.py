#!/usr/bin/env python3
"""Post-merge scan: find head-noun / copy-paste errors invisible to duplicate analysis.

Duplicate detection compares whole translated names. It cannot see that
`Ostrich, meat, cooked` was rendered with the Chinese word for emu, because no other row
shares that exact translation. This script groups rows by the source name's first segment
and reports rows whose Chinese first segment departs from the established wording for that
head. Every reported group needs human judgement: many are legitimate (rice 米饭/米,
duck 鸭肉/鸭蛋), a few are genuine species or category errors.

Run from the translation/ directory:  python check_head_words.py
Optional CONFIG overrides below. Writes data/head_word_divergences.tsv.
"""

from __future__ import annotations

import collections
import csv
from pathlib import Path

# ---------------------------------------------------------------- CONFIG
SRC = Path("foods_zh.csv")
EN_COL = "food_name_fr"   # Ciqual source column name in foods_zh.csv
ZH_COL = "food_name_zh"
ID_COL = "food_id"
OUT = Path("data/head_word_divergences.tsv")
MIN_FREQ = 3          # ignore one-off heads; they cannot establish a "usual" wording
ENCODING = "utf-8-sig"
# -----------------------------------------------------------------------

csv.field_size_limit(10**7)
HERE = Path(__file__).resolve().parent


def path(p: Path) -> Path:
    return p if p.is_absolute() else (HERE.parent / p if (HERE.parent / p).exists() else Path.cwd() / p)


def main() -> None:
    src = path(SRC)
    with open(src, newline="", encoding=ENCODING) as f:
        rows = list(csv.DictReader(f))
    if not rows:
        raise SystemExit(f"no rows in {src}")

    by_head: dict[str, dict[str, list[str]]] = collections.defaultdict(lambda: collections.defaultdict(list))
    for r in rows:
        head = r[EN_COL].split(",")[0].strip().lower()
        first = r[ZH_COL].split("，")[0].strip()
        if head and first:
            by_head[head][first].append(r[ID_COL])

    out_rows = []
    for head, variants in by_head.items():
        total = sum(len(ids) for ids in variants.values())
        if len(variants) < 2 or total < MIN_FREQ:
            continue
        ranked = sorted(variants.items(), key=lambda kv: -len(kv[1]))
        out_rows.append([
            head,
            str(total),
            str(len(variants)),
            " | ".join(f"{zh}({len(ids)})" for zh, ids in ranked),
            ",".join(sorted({i for ids in variants.values() for i in ids})[:20]),
        ])
    out_rows.sort(key=lambda r: (-int(r[2]), -int(r[1])))

    out = path(OUT)
    out.parent.mkdir(parents=True, exist_ok=True)
    with open(out, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f, delimiter="\t", lineterminator="\n")
        w.writerow(["source_head", "occurrences", "distinct_zh_first", "zh_variants(count)", "example_ids"])
        w.writerows(out_rows)

    print(f"rows scanned               : {len(rows)}")
    print(f"heads with divergent first segment (>= {MIN_FREQ}x): {len(out_rows)}")
    print(f"written: {out}")
    print("Triage: context-dependent variants are normal; look for species/category swaps.")


if __name__ == "__main__":
    main()
