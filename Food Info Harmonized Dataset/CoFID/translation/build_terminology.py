#!/usr/bin/env python3
"""Rebuild the CoFID terminology layer from part files.

Run:  python3 build_terminology.py

Inputs  (translation/data/):
  _segment_inventory.tsv   segment / count / is_head   (CoFID name segments)
  _context_dependent.tsv   en / occurrences / rule     (words kept out of the locked table)
  _terms_food.tsv          curated food nouns
  _terms_mod.tsv           curated modifiers, cuts, weighing, descriptors
  _terms_phrase.tsv        curated multi-segment phrases (match_type 组合)
  _terms_extra*.tsv        later curated additions
  _terms_override_uk.tsv   curated UK overrides of inherited entries (5th column = reason)
  ../../AUSNUT, ../../USDA terminology_*.tsv   inherited layers

Outputs (translation/data/):
  terminology_food.tsv       en / zh / category / match_type / source
  terminology_nutrient.tsv   en / zh / note
  terminology_unit.tsv       en / zh
  terminology_overrides.tsv  en / inherited_source / inherited_zh / zh / reason

Precedence: AUSNUT < USDA < curated parts (food, mod, phrase, extra*) < override_uk.
Curated-vs-curated conflicts fail the build; curated-over-inherited is logged as an override.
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
AUSNUT = os.path.join(ROOT, "AUSNUT", "translation", "data")
USDA = os.path.join(ROOT, "USDA", "translation", "data")

CURATED_PARTS = ["_terms_food.tsv", "_terms_mod.tsv", "_terms_phrase.tsv"] + sorted(
    os.path.basename(p) for p in glob.glob(os.path.join(DATA, "_terms_extra*.tsv"))
)
OVERRIDE_PART = "_terms_override_uk.tsv"

# Nutrients present in CoFID but absent from both sibling tables.
NUTRIENT_ADDITIONS = {
    "Chlorine, Cl": "氯（Cl）",
}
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
    inventory = read_tsv(os.path.join(DATA, "_segment_inventory.tsv"))
    segments = {r["segment"]: int(r["count"]) for r in inventory}
    excluded = {r["en"]: r["rule"] for r in read_tsv(os.path.join(DATA, "_context_dependent.tsv"))}

    # ---- inherited layers (case-insensitive lookup, CoFID spelling kept on output)
    inherited = {}
    for source, path in (("AUSNUT", os.path.join(AUSNUT, "terminology_food.tsv")),
                         ("USDA", os.path.join(USDA, "terminology_food.tsv"))):
        for r in read_tsv(path):
            inherited.setdefault(r["en"].lower(), []).append(
                (r["en"], r["zh"], r["category"], r["match_type"], source))

    def inherited_for(seg):
        """AUSNUT wording wins over USDA; within a source the exact-case entry wins."""
        cands = inherited.get(seg.lower(), [])
        for source in ("AUSNUT", "USDA"):
            pool = [c for c in cands if c[4] == source]
            if not pool:
                continue
            for en, zh, cat, mt, src in pool:
                if en == seg:
                    return zh, cat, mt, src
            en, zh, cat, mt, src = pool[0]
            return zh, cat, mt, src
        return None

    # ---- curated parts
    curated = {}
    for part in CURATED_PARTS:
        for r in read_tsv(os.path.join(DATA, part)):
            en, zh = r["en"], r["zh"].strip()
            if not zh:
                fail(f"empty zh in {part}: {en!r}")
            if "," in zh:
                fail(f"ASCII comma in zh ({part}: {en!r})")
            prev = curated.get(en)
            if prev and prev[0] != zh:
                fail(f"curated conflict for {en!r}: {prev[1]}={prev[0]!r} vs {part}={zh!r}")
            curated[en] = (zh, r["category"], r["match_type"], part)

    # ---- UK overrides (must not collide with curated parts)
    overrides = {}
    for r in read_tsv(os.path.join(DATA, OVERRIDE_PART)):
        en = r["en"]
        if en in curated:
            fail(f"override_uk duplicates curated entry {en!r}")
        overrides[en] = (r["zh"].strip(), r["category"], r["match_type"], r.get("reason", ""))

    for en in excluded:
        if en in curated or en in overrides:
            fail(f"context-dependent word {en!r} must not appear in the locked table")

    # ---- merge
    merged = {}
    override_log = []
    for en, (zh, cat, mt, src) in curated.items():
        merged[en] = (zh, cat, mt, src)
        base = inherited_for(en)
        if base and base[0] != zh:
            override_log.append((en, base[3], base[0], zh, f"curated part {src}"))
    for en, (zh, cat, mt, reason) in overrides.items():
        base = inherited_for(en)
        if base is None:
            fail(f"override_uk entry {en!r} has no inherited counterpart")
        if base[0] == zh:
            print(f"note: override {en!r} identical to inherited {base[3]} wording")
        merged[en] = (zh, cat, mt, "override_uk")
        override_log.append((en, base[3], base[0], zh, reason))
    for seg in segments:
        if seg in merged or seg in excluded:
            continue
        base = inherited_for(seg)
        if base is None:
            continue
        zh, cat, mt, src = base
        if "," in seg:
            print(f"note: inherited comma phrase skipped (curated 组合 layer covers phrases): {seg!r}")
            continue
        merged[seg] = (zh, cat, mt, src)

    # ---- coverage gate
    gaps = sorted(
        ((segments[s], s) for s in segments
         if segments[s] >= 2 and s not in merged and s not in excluded),
        reverse=True,
    )
    if gaps:
        print("UNCOVERED segments (count>=2):")
        for c, s in gaps:
            print(f"  {c}\t{s}")
        fail(f"{len(gaps)} uncovered segments")

    # ---- phrase sanity: every 组合 entry must match a real segment sequence
    import collections
    names = [r["food_name"] for r in csv.DictReader(
        open(os.path.join(DATASET, "foods.csv"), newline="", encoding="utf-8-sig"))]
    seqs = collections.Counter()
    for n in names:
        segs = [s.strip() for s in n.split(",")]
        for i in range(len(segs)):
            for j in range(i + 1, min(i + 6, len(segs)) + 1):
                seqs[tuple(segs[i:j])] += 1
    dead = []
    for en, (zh, cat, mt, src) in merged.items():
        if mt != "组合":
            continue
        key = tuple(s.strip() for s in en.split(","))
        if seqs.get(key, 0) == 0:
            dead.append((en, src))
    if dead:
        print("WARNING: 组合 entries that match no source segment sequence:")
        for en, src in dead:
            print(f"  {en}\t({src})")

    # ---- write food table
    # Collapse case-only duplicates so one concept has one row: the lookup in the audit
    # scripts is case-insensitive, and a second row can only introduce a conflicting
    # wording (the AUSNUT `Cottage` -> 农家型（cottage） next to the UK override `cottage`
    # -> 茅屋). Precedence: override_uk > curated parts > AUSNUT > USDA.
    def rank(item):
        src = item[1][3]
        if src == "override_uk":
            return 0
        if src.startswith("_terms"):
            return 1
        return 2 if src == "AUSNUT" else 3

    by_lower = {}
    for en, v in merged.items():
        by_lower.setdefault(en.lower(), []).append((en, v))
    final = {}
    collapsed = 0
    for items in by_lower.values():
        items.sort(key=rank)
        final[items[0][0]] = items[0][1]
        for en, v in items[1:]:
            collapsed += 1
            if v[0] != items[0][1][0]:
                print(f"note: dropped case duplicate {en!r}={v[0]!r} ({v[3]}), "
                      f"kept {items[0][0]!r}={items[0][1][0]!r} ({items[0][1][3]})")
    if collapsed:
        print(f"note: collapsed {collapsed} case-only duplicate entries")

    rows = sorted(final.items(), key=lambda kv: (MATCH_RANK.get(kv[1][2], 9), kv[0].lower()))
    write_tsv(os.path.join(DATA, "terminology_food.tsv"),
              ["en", "zh", "category", "match_type", "source"],
              [(en, v[0], v[1], v[2], v[3]) for en, v in rows])
    write_tsv(os.path.join(DATA, "terminology_overrides.tsv"),
              ["en", "inherited_source", "inherited_zh", "zh", "reason"],
              sorted(override_log))

    # ---- nutrients and units
    nut_rows = list(csv.DictReader(open(os.path.join(DATASET, "food_nutrients.csv"),
                                        newline="", encoding="utf-8-sig")))
    need_nut = sorted({r["nutrient_name"] for r in nut_rows})
    need_unit = sorted({r["unit"] for r in nut_rows})
    aus_nut = {r["en"]: r["zh"] for r in read_tsv(os.path.join(AUSNUT, "terminology_nutrient.tsv"))}
    usd_nut = {r["en"]: r["zh"] for r in read_tsv(os.path.join(USDA, "terminology_nutrient.tsv"))}
    aus_unit = {r["en"]: r["zh"] for r in read_tsv(os.path.join(AUSNUT, "terminology_unit.tsv"))}
    usd_unit = {r["en"]: r["zh"] for r in read_tsv(os.path.join(USDA, "terminology_unit.tsv"))}

    nut_out, nut_missing = [], []
    for n in need_nut:
        if n in aus_nut:
            nut_out.append((n, aus_nut[n], "AUSNUT"))
        elif n in usd_nut:
            nut_out.append((n, usd_nut[n], "USDA"))
        elif n in NUTRIENT_ADDITIONS:
            nut_out.append((n, NUTRIENT_ADDITIONS[n], "CoFID addition"))
        else:
            nut_missing.append(n)
    if nut_missing:
        fail(f"nutrients without a translation: {nut_missing}")

    unit_out, unit_missing = [], []
    for u in need_unit:
        if u in aus_unit:
            unit_out.append((u, aus_unit[u]))
        elif u in usd_unit:
            unit_out.append((u, usd_unit[u]))
        elif u in UNIT_ADDITIONS:
            unit_out.append((u, UNIT_ADDITIONS[u]))
        else:
            unit_missing.append(u)
    if unit_missing:
        fail(f"units without a translation: {unit_missing}")

    write_tsv(os.path.join(DATA, "terminology_nutrient.tsv"), ["en", "zh", "note"], nut_out)
    write_tsv(os.path.join(DATA, "terminology_unit.tsv"), ["en", "zh"], unit_out)

    # ---- summary
    by_src = collections.Counter(v[3] for v in final.values())
    by_mt = collections.Counter(v[2] for v in final.values())
    print(f"food terms: {len(final)}  by source: {dict(by_src)}")
    print(f"match types: {dict(by_mt)}")
    print(f"overrides logged: {len(override_log)}")
    print(f"context-dependent words excluded: {len(excluded)}")
    print(f"segments count>=2: {sum(1 for s in segments if segments[s] >= 2)} (all covered)")
    print(f"nutrients: {len(nut_out)}  units: {len(unit_out)}")
    print("OK")


if __name__ == "__main__":
    main()
