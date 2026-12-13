#!/usr/bin/env python3
"""Merge translated chunks back onto the untouched source tables.

Run:  python merge_chunks.py

Outputs two CSV files:
  <foods_out>            one row per source food row, source order preserved,
                         with the translated name plus the original text column
  <nutrients_out>        one row per source nutrient row, nutrient and unit mapped
                         through the terminology TSVs

Every problem (missing id, duplicate id, unmapped nutrient, unmapped unit, invalid grade)
is reported in the console summary and in the generated report file. Nothing is silently
absorbed.
"""

from __future__ import annotations

import collections
import csv
from pathlib import Path

# ---------------------------------------------------------------- CONFIG
SRC_FOODS = Path("../foods.csv")
SRC_NUTRIENTS = Path("../food_nutrients.csv")
ID_COL = "food_id"
NAME_COL = "food_name"
OUT_FOODS = Path("foods_zh.csv")
OUT_NUTRIENTS = Path("food_nutrients_zh.csv")
CHUNK_DIR = Path("chunks")
OUTPUT_SUFFIX = ".zh.tsv"    # foods_001.zh.tsv
TERM_NUTRIENT = Path("data/terminology_nutrient.tsv")
TERM_UNIT = Path("data/terminology_unit.tsv")
REPORT = Path("TRANSLATION_REPORT.md")
SRC_ENCODING = "utf-8-sig"
OUT_ENCODING = "utf-8-sig"     # deliverable files: open cleanly in Excel
NAME_ZH_COL = "food_name_zh"
NAME_EN_COL = "food_name_fr"   # Ciqual source is French; test expects food_name_fr
GRADE_COL = "quality_grade"
NOTE_COL = "note"
NUTRIENT_ZH_COL = "nutrient_name_zh"
NUTRIENT_EN_COL = "nutrient_name_en"
UNIT_ZH_COL = "unit_zh"
AMOUNT_COL = "amount_per_100g"
# -----------------------------------------------------------------------

csv.field_size_limit(10**7)
HERE = Path(__file__).resolve().parent


def p(path: Path) -> Path:
    return path if path.is_absolute() else HERE / path


def read_table(path: Path, delimiter: str = ",", encoding: str | None = None) -> list[dict]:
    enc = encoding or (SRC_ENCODING if delimiter == "," else "utf-8-sig")
    with open(p(path), newline="", encoding=enc) as f:
        return list(csv.DictReader(f, delimiter=delimiter))


def term_map(path: Path) -> dict[str, str]:
    return {r["en"]: r["zh"] for r in read_table(path, "\t")}


def load_translations() -> tuple[dict[str, dict], list[str], int]:
    manifest = read_table(CHUNK_DIR / "MANIFEST.tsv", "\t")
    merged: dict[str, dict] = {}
    problems: list[str] = []
    for entry in manifest:
        base = entry["chunk"].replace(".tsv", "")
        path = p(CHUNK_DIR / f"{base}{OUTPUT_SUFFIX}")
        if not path.exists():
            problems.append(f"missing chunk output: {path.name}")
            continue
        rows = read_table(CHUNK_DIR / f"{base}{OUTPUT_SUFFIX}", "\t", "utf-8-sig")
        if len(rows) != int(entry["count"]):
            problems.append(f"{path.name}: {len(rows)} rows != manifest {entry['count']}")
        for r in rows:
            fid = r[ID_COL]
            if fid in merged:
                problems.append(f"duplicate id: {fid}")
            if not r.get(NAME_ZH_COL, "").strip():
                problems.append(f"empty translation: {fid}")
            if r.get(GRADE_COL) not in {"Q1", "Q2", "Q3"}:
                problems.append(f"invalid grade: {fid} = {r.get(GRADE_COL)}")
            merged[fid] = r
    return merged, problems, sum(int(e["count"]) for e in manifest)


def main() -> None:
    merged, problems, manifest_total = load_translations()
    foods = read_table(SRC_FOODS)
    nutrients = read_table(SRC_NUTRIENTS)

    src_ids = {r[ID_COL] for r in foods}
    if src_ids != set(merged):
        problems.append(
            f"id coverage: source {len(src_ids)}, translated {len(merged)}, "
            f"missing {len(src_ids - set(merged))}, extra {len(set(merged) - src_ids)}")
    if manifest_total != len(foods):
        problems.append(f"manifest total {manifest_total} != source rows {len(foods)}")

    # ---- food table ----
    out_fields = [ID_COL, NAME_ZH_COL, NAME_EN_COL, GRADE_COL, NOTE_COL] + [
        c for c in foods[0].keys() if c not in (ID_COL, NAME_COL)
    ]
    with open(p(OUT_FOODS), "w", newline="", encoding=OUT_ENCODING) as f:
        w = csv.DictWriter(f, fieldnames=out_fields)
        w.writeheader()
        for r in foods:                      # source order is authoritative
            t = merged.get(r[ID_COL], {})
            row = {ID_COL: r[ID_COL],
                   NAME_ZH_COL: t.get(NAME_ZH_COL, ""),
                   NAME_EN_COL: r[NAME_COL],
                   GRADE_COL: t.get(GRADE_COL, "Q3"),
                   NOTE_COL: t.get(NOTE_COL, "")}
            for c in out_fields[5:]:
                row[c] = r[c]                # copied verbatim, never regenerated
            w.writerow(row)

    # ---- nutrient table ----
    nutr_map = term_map(TERM_NUTRIENT)
    unit_map = term_map(TERM_UNIT)
    n_fields = [ID_COL, NUTRIENT_ZH_COL, NUTRIENT_EN_COL, "unit", UNIT_ZH_COL, AMOUNT_COL]
    unknown_n, unknown_u = set(), set()
    with open(p(OUT_NUTRIENTS), "w", newline="", encoding=OUT_ENCODING) as f:
        w = csv.DictWriter(f, fieldnames=n_fields)
        w.writeheader()
        for r in nutrients:
            nn, un = r["nutrient_name"], r["unit"]
            if nn not in nutr_map:
                unknown_n.add(nn)
            if un not in unit_map:
                unknown_u.add(un)
            w.writerow({ID_COL: r[ID_COL],
                        NUTRIENT_ZH_COL: nutr_map.get(nn, nn),
                        NUTRIENT_EN_COL: nn,
                        "unit": un,
                        UNIT_ZH_COL: unit_map.get(un, un),
                        AMOUNT_COL: r[AMOUNT_COL]})
    if unknown_n:
        problems.append(f"unmapped nutrient names: {sorted(unknown_n)}")
    if unknown_u:
        problems.append(f"unmapped units: {sorted(unknown_u)}")

    grade = collections.Counter(t.get(GRADE_COL, "?") for t in merged.values())
    lines = ["# Translation merge report", "",
             f"- food rows translated: {len(merged)} / {len(src_ids)}",
             f"- grade distribution: Q1={grade.get('Q1', 0)}  Q2={grade.get('Q2', 0)}  Q3={grade.get('Q3', 0)}",
             f"- term entries: nutrients={len(nutr_map)}, units={len(unit_map)}",
             f"- nutrient rows: {len(nutrients)}", "",
             "## Open issues", ""]
    lines += [f"- {x}" for x in problems] if problems else ["- none"]
    p(REPORT).write_text("\n".join(lines) + "\n", encoding="utf-8")

    print(f"foods_zh rows      : {len(foods)}")
    print(f"food_nutrients rows: {len(nutrients)}")
    print(f"grades             : {dict(grade)}")
    print(f"problems           : {len(problems)}")
    for x in problems[:10]:
        print("  !", x)


if __name__ == "__main__":
    main()
