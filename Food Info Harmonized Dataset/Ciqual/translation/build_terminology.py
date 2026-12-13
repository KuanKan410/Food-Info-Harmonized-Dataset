#!/usr/bin/env python3
"""Rebuild the Ciqual terminology layer from part files.

Run:  python3 build_terminology.py

Inputs  (translation/data/):
  _segment_inventory.tsv   segment / count / is_head
  _token_inventory.tsv     token / count
  _context_dependent.tsv   fr / occurrences / rule   (words kept out of the locked table)
  _terms_head.tsv          curated food nouns
  _terms_mod.tsv           curated modifiers, preparation, descriptors
  _terms_phrase.tsv        curated multi-word phrases (match_type 组合/短语)
  _terms_extra*.tsv        later curated additions

Outputs (translation/data/):
  terminology_food.tsv     en / zh / category / match_type / source
                           (the `en` column holds FRENCH source terms for schema compatibility)
  terminology_nutrient.tsv en / zh / note
  terminology_unit.tsv     en / zh

Nutrients/units are inherited verbatim from USDA (harmonised English vocabulary);
`Chlorine, Cl` is the only nutrient addition. Curated-vs-curated conflicts fail the build.
Coverage gate: every token with count >= COVER_MIN not excluded as context-dependent must
have a locked translation.
"""

import csv
import glob
import os
import sys

csv.field_size_limit(10**7)

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(HERE, "data")
DATASET = os.path.dirname(HERE)
ROOT = os.path.dirname(DATASET)
USDA = os.path.join(ROOT, "USDA", "translation", "data")

CURATED_PARTS = ["_terms_head.tsv", "_terms_mod.tsv", "_terms_phrase.tsv"] + sorted(
    os.path.basename(p) for p in glob.glob(os.path.join(DATA, "_terms_extra*.tsv"))
)
COVER_MIN = 15

NUTRIENT_ADDITIONS = {"Chlorine, Cl": ("氯（Cl）", "not in USDA/AUSNUT/CoFID; see DESIGN")}
UNIT_ADDITIONS = {}

MATCH_RANK = {"组合": 0, "短语": 1, "单词": 2}


def read_tsv(path):
    with open(path, encoding="utf-8-sig", newline="") as fh:
        return list(csv.DictReader(fh, delimiter="\t"))


def write_tsv(path, header, rows):
    with open(path, "w", encoding="utf-8", newline="") as fh:
        w = csv.writer(fh, delimiter="\t", lineterminator="\n")
        w.writerow(header)
        w.writerows(rows)


def fail(msg):
    print("FAIL:", msg)
    sys.exit(1)


def main():
    excluded = {r["en"].strip().lower(): r["rule"] for r in read_tsv(os.path.join(DATA, "_context_dependent.tsv"))}
    tokens = {r["token"]: int(r["count"]) for r in read_tsv(os.path.join(DATA, "_token_inventory.tsv"))}

    # ---- curated parts
    curated = {}
    for part in CURATED_PARTS:
        path = os.path.join(DATA, part)
        if not os.path.exists(path):
            continue
        for r in read_tsv(path):
            en, zh = r["en"], r["zh"].strip()
            if not zh:
                fail(f"empty zh in {part}: {en!r}")
            if "," in zh:
                fail(f"ASCII comma in zh ({part}: {en!r})")
            key = en.strip().lower()
            prev = curated.get(key)
            if prev and prev[0] != zh:
                fail(f"curated conflict for {en!r}: {prev[3]}={prev[0]!r} vs {part}={zh!r}")
            curated[key] = (zh, r["category"], r["match_type"], part, en)

    # none of the context-dependent words may be locked
    clash = sorted(set(excluded) & set(curated))
    if clash:
        fail(f"context-dependent words found in locked table: {clash}")

    # ---- coverage gate on high-frequency tokens
    gaps = sorted(((tokens[t], t) for t in tokens
                   if tokens[t] >= COVER_MIN and t not in excluded and t not in curated),
                  reverse=True)
    if gaps:
        print(f"UNCOVERED tokens (count>={COVER_MIN}, not excluded, not curated): {len(gaps)}")
        for c, t in gaps:
            print(f"  {c}\t{t}")
        fail(f"{len(gaps)} uncovered high-frequency tokens")

    # ---- write food table
    rows = sorted(curated.values(), key=lambda v: (MATCH_RANK.get(v[2], 9), v[4].lower()))
    write_tsv(os.path.join(DATA, "terminology_food.tsv"),
              ["en", "zh", "category", "match_type", "source"],
              [(v[4], v[0], v[1], v[2], v[3]) for v in rows])

    # ---- nutrients and units from USDA (harmonised vocabulary)
    need_nut = sorted({r["nutrient_name"] for r in csv.DictReader(
        open(os.path.join(DATASET, "food_nutrients.csv"), newline="", encoding="utf-8-sig"))})
    need_unit = sorted({r["unit"] for r in csv.DictReader(
        open(os.path.join(DATASET, "food_nutrients.csv"), newline="", encoding="utf-8-sig"))})
    usd_nut = {r["en"]: (r["zh"], r["note"]) for r in read_tsv(os.path.join(USDA, "terminology_nutrient.tsv"))}
    usd_unit = {r["en"]: r["zh"] for r in read_tsv(os.path.join(USDA, "terminology_unit.tsv"))}

    nut_out, nut_missing = [], []
    for n in need_nut:
        if n in usd_nut:
            nut_out.append((n, usd_nut[n][0], usd_nut[n][1]))
        elif n in NUTRIENT_ADDITIONS:
            nut_out.append((n, NUTRIENT_ADDITIONS[n][0], NUTRIENT_ADDITIONS[n][1]))
        else:
            nut_missing.append(n)
    if nut_missing:
        fail(f"nutrients without a translation: {nut_missing}")

    unit_out, unit_missing = [], []
    for u in need_unit:
        if u in usd_unit:
            unit_out.append((u, usd_unit[u]))
        elif u in UNIT_ADDITIONS:
            unit_out.append((u, UNIT_ADDITIONS[u]))
        else:
            unit_missing.append(u)
    if unit_missing:
        fail(f"units without a translation: {unit_missing}")

    write_tsv(os.path.join(DATA, "terminology_nutrient.tsv"), ["en", "zh", "note"], nut_out)
    write_tsv(os.path.join(DATA, "terminology_unit.tsv"), ["en", "zh"], unit_out)

    by_src = {}
    for v in curated.values():
        by_src[v[3]] = by_src.get(v[3], 0) + 1
    print(f"food terms: {len(curated)}  by part: {by_src}")
    print(f"context-dependent excluded: {len(excluded)}")
    print(f"tokens count>={COVER_MIN}: {sum(1 for c in tokens.values() if c >= COVER_MIN)} (all covered or excluded)")
    print(f"nutrients: {len(nut_out)}  units: {len(unit_out)}")
    print("coverage gates: PASS")
    print("OK")


if __name__ == "__main__":
    main()
