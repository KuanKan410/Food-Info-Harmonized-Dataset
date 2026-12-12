#!/usr/bin/env python3
"""Build the locked terminology layer for the AUSNUT translation.

Inputs
  data/_terms_head.tsv   curated food head nouns + AU-specific overrides
  data/_terms_mod.tsv    curated descriptor / modifier terms
  ../../USDA/translation/data/terminology_nutrient.tsv   (251 entries, reused)
  ../../USDA/translation/data/terminology_unit.tsv       (8 entries, reused)

Outputs
  data/terminology_food.tsv       en, zh, category, match_type
  data/terminology_nutrient.tsv   en, zh, note
  data/terminology_unit.tsv       en, zh

Cross-database consistency is the point: nutrient and unit wording is inherited from the
USDA delivery so one English concept keeps one Chinese string across both databases.
Anything missing from the inherited table is added here explicitly, never silently.

Run:  python build_terminology.py
"""

from __future__ import annotations

import csv
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
DATASET = HERE.parent                      # .../AUSNUT
USDA_TERMS = DATASET.parent / "USDA" / "translation" / "data"
DATA = HERE / "data"

# Nutrient entries absent from the USDA table. Each addition is a deliberate decision.
NUTRIENT_ADDITIONS = {
    "Sugars, added": ("添加糖", "GB 28050-2025 使用「糖」；「添加糖」需与总糖区分"),
}

csv.field_size_limit(10**7)


def read(path: Path, delimiter: str = "\t") -> list[dict]:
    with open(path, newline="", encoding="utf-8-sig") as f:
        return list(csv.DictReader(f, delimiter=delimiter))


def write(path: Path, header: list[str], rows: list[list[str]]) -> None:
    with open(path, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f, delimiter="\t", lineterminator="\n")
        w.writerow(header)
        w.writerows(rows)


def build_food() -> int:
    rows: list[tuple[str, str, str, str]] = []
    seen: dict[str, str] = {}
    for part in ("_terms_head.tsv", "_terms_mod.tsv", "_terms_extra.tsv", "_terms_extra2.tsv", "_terms_extra3.tsv", "_terms_extra4.tsv", "_terms_extra5.tsv", "_terms_extra6.tsv", "_terms_extra7.tsv", "_terms_extra8.tsv", "_terms_extra9.tsv"):
        for r in read(DATA / part):
            en = r["en"].strip()
            if not en:
                raise SystemExit(f"{part}: empty en")
            if not r["zh"].strip():
                raise SystemExit(f"{part}: empty zh for {en!r}")
            if en in seen and seen[en] != r["zh"]:
                raise SystemExit(f"conflicting duplicate {en!r}: {seen[en]!r} vs {r['zh']!r}")
            seen.setdefault(en, r["zh"])
            if en not in {s[0] for s in rows}:
                rows.append((en, r["zh"].strip(), r["category"].strip(), r["match_type"].strip()))
    write(DATA / "terminology_food.tsv", ["en", "zh", "category", "match_type"], [list(r) for r in rows])
    return len(rows)


def build_nutrient() -> tuple[int, int]:
    src = read(DATASET / "food_nutrients.csv", ",")
    needed = {r["nutrient_name"] for r in src}
    inherited = {r["en"]: r["zh"] for r in read(USDA_TERMS / "terminology_nutrient.tsv")}

    rows, added = [], 0
    for name in sorted(needed):
        if name in inherited:
            rows.append([name, inherited[name], "inherited from USDA terminology"])
        elif name in NUTRIENT_ADDITIONS:
            zh, note = NUTRIENT_ADDITIONS[name]
            rows.append([name, zh, note])
            added += 1
        else:
            raise SystemExit(f"nutrient not covered and no decision recorded: {name!r}")
    write(DATA / "terminology_nutrient.tsv", ["en", "zh", "note"], rows)
    return len(rows), added


def build_unit() -> int:
    src = read(DATASET / "food_nutrients.csv", ",")
    needed = {r["unit"] for r in src}
    inherited = {r["en"]: r["zh"] for r in read(USDA_TERMS / "terminology_unit.tsv")}
    missing = needed - set(inherited)
    if missing:
        raise SystemExit(f"unit not covered: {sorted(missing)}")
    rows = [[u, inherited[u]] for u in sorted(needed)]
    write(DATA / "terminology_unit.tsv", ["en", "zh"], rows)
    return len(rows)


def main() -> None:
    n_food = build_food()
    n_nutr, n_add = build_nutrient()
    n_unit = build_unit()

    # coverage gates
    src = read(DATASET / "food_nutrients.csv", ",")
    assert {r["nutrient_name"] for r in src} == {r["en"] for r in read(DATA / "terminology_nutrient.tsv")}
    assert {r["unit"] for r in src} == {r["en"] for r in read(DATA / "terminology_unit.tsv")}

    print(f"terminology_food.tsv     : {n_food} entries")
    print(f"terminology_nutrient.tsv : {n_nutr} entries ({n_add} added, rest inherited)")
    print(f"terminology_unit.tsv     : {n_unit} entries (all inherited)")
    print("coverage gates           : PASS")


if __name__ == "__main__":
    sys.exit(main())
