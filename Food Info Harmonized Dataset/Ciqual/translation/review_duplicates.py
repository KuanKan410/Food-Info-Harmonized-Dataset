#!/usr/bin/env python3
"""Classify duplicate translated names into actionable and non-actionable groups.

Run:  python review_duplicates.py

A raw duplicate count overstates the problem: most repeated names are either the same source
name recorded by several provider databases, or singular/plural variants. Only "term
collision" groups (different source names, identical translation) need a human decision.

Classes:
  A term collision   different English, same translation  -> judge per group
  B plural variant   English differs only by singular/plural -> no action
  C source duplicate identical English name -> no action

Writes a Markdown review list plus a CSV of every affected row.
"""

from __future__ import annotations

import collections
import csv
import re
from pathlib import Path

# ---------------------------------------------------------------- CONFIG
SRC = Path("foods_zh.csv")
ID_COL = "food_id"
SRC_NAME_COL = "food_name_fr"   # Ciqual source column name in foods_zh.csv
ZH_COL = "food_name_zh"
GRADE_COL = "quality_grade"
NOTE_COL = "note"
OUT_MD = Path("REVIEW_LISTS.md")
OUT_CSV = Path("data/duplicate_names.csv")
ENCODING = "utf-8-sig"
LOW_GRADE = "Q3"
# -----------------------------------------------------------------------

# Same translation for genuinely different concepts -> needs distinct wording.
# Add pairs as they appear in a new corpus.
DISTINCT = [
    (("collard",), ("kale",), "Collards / Kale are different vegetables"),
    (("cress",), ("watercress",), "Cress is a generic name; watercress is a specific plant"),
    (("grated",), ("shredded",), "grated vs shredded: different physical form"),
    (("minced",), ("ground",), "minced vs ground: different grind"),
    (("corn chips",), ("tortilla chips",), "different products"),
    (("cookie",), ("cracker",), "sweet biscuit vs savoury cracker"),
    (("rice cracker",), ("rice cake",), "different products"),
    (("quesadilla",), ("enchilada",), "different dishes"),
    (("anise",), ("fennel",), "different spices"),
]

# Same translation because the source wording is equivalent -> no action.
EQUIVALENT = [
    (("low fat",), ("reduced fat",), "same meaning, two source spellings"),
    (("lowfat",), ("reduced fat",), "same meaning, two source spellings"),
    (("whole wheat",), ("whole-wheat",), "hyphenation only"),
    (("farmed",), ("farm raised",), "wording only"),
    (("dried",), ("dry",), "wording only"),
    (("sugarless",), ("sugar free",), "same meaning"),
    (("catsup",), ("ketchup",), "two spellings of the same product"),
    (("milk and cereal",), ("milk 'n cereal",), "product-name spelling"),
]


def singular(word: str) -> str:
    if len(word) <= 3:
        return word
    if word.endswith("ies") and len(word) > 4:
        return word[:-3] + "y"
    if word.endswith(("ches", "shes", "ses", "xes", "zes", "oes")):
        return word[:-2]
    if word.endswith("s") and not word.endswith("ss"):
        return word[:-1]
    return word


def normalise(name: str) -> str:
    """Strip punctuation before singularising, else 'figs, raw' keeps the comma."""
    s = re.sub(r"[,;()/]", " ", name.strip().lower())
    s = re.sub(r"\s+", " ", s).strip()
    return " ".join(singular(w) for w in s.split(" "))


def judge(names: set[str]) -> tuple[str, str]:
    for left, right, why in DISTINCT:
        if any(any(k in n for k in left) for n in names) and any(any(k in n for k in right) for n in names):
            return "区分", why
    for left, right, why in EQUIVALENT:
        if any(any(k in n for k in left) for n in names) and any(any(k in n for k in right) for n in names):
            return "可保留", why
    return "可保留", "different wording, same concept"


def shorten(s: str, n: int) -> str:
    return s if len(s) <= n else s[: n - 1] + "…"


def main() -> None:
    here = Path(__file__).resolve().parent
    src = SRC if SRC.is_absolute() else here / SRC
    with open(src, newline="", encoding=ENCODING) as f:
        rows = list(csv.DictReader(f))

    groups: dict[str, list[dict]] = collections.defaultdict(list)
    for r in rows:
        groups[r[ZH_COL]].append(r)
    dup = {k: v for k, v in groups.items() if len(v) > 1}

    col_a, col_b, col_c = [], [], []
    for zh, items in dup.items():
        raw = {r[SRC_NAME_COL].strip().lower() for r in items}
        norm = {normalise(r[SRC_NAME_COL]) for r in items}
        if len(raw) == 1:
            col_c.append((zh, items))
        elif len(norm) == 1:
            col_b.append((zh, items))
        else:
            col_a.append((zh, items))
    for lst in (col_a, col_b, col_c):
        lst.sort(key=lambda kv: (-len(kv[1]), kv[0]))

    judged = []
    for zh, items in col_a:
        names = {r[SRC_NAME_COL].strip().lower() for r in items}
        verdict, why = judge(names)
        judged.append((verdict, zh, items, why))
    judged.sort(key=lambda t: (t[0] != "区分", -len(t[2]), t[1]))
    n_fix = sum(1 for t in judged if t[0] == "区分")

    csv_path = OUT_CSV if OUT_CSV.is_absolute() else here / OUT_CSV
    csv_path.parent.mkdir(parents=True, exist_ok=True)
    with open(csv_path, "w", newline="", encoding="utf-8-sig") as f:
        w = csv.writer(f)
        w.writerow(["class", "group_size", "food_name_zh", ID_COL, SRC_NAME_COL, GRADE_COL])
        for tag, lst in (("A_collision", judged), ("B_plural", col_b), ("C_source_dup", col_c)):
            for zh, items in ([(j[1], j[2]) for j in lst] if tag == "A_collision" else lst):
                for r in items:
                    w.writerow([tag, len(items), zh, r[ID_COL], r[SRC_NAME_COL], r[GRADE_COL]])

    low = sorted((r for r in rows if r[GRADE_COL] == LOW_GRADE), key=lambda r: r[ID_COL])

    lines = ["# Duplicate and low-grade review", "",
             f"> Source: `{SRC.name}`, {len(rows)} rows.", "",
             "## 1. Overview", "",
             "| Class | Groups | Rows | Actionable |", "| --- | --- | --- | --- |",
             f"| A term collision | {len(col_a)} | {sum(len(i) for _, i in col_a)} | **yes — {n_fix} groups need distinct wording** |",
             f"| B plural variant | {len(col_b)} | {sum(len(i) for _, i in col_b)} | no |",
             f"| C source duplicate | {len(col_c)} | {sum(len(i) for _, i in col_c)} | no |",
             f"| Total | {len(dup)} | {sum(len(v) for v in dup.values())} | — |",
             f"| Low grade ({LOW_GRADE}) | — | {len(low)} | targeted revision |", ""]

    lines += ["## 2. A term collision", "",
              "| Verdict | Groupsize | Translation | Source names (id) | Reason |",
              "| --- | --- | --- | --- | --- |"]
    for verdict, zh, items, why in judged:
        ens = "；".join(f"{shorten(r[SRC_NAME_COL], 40)}（{r[ID_COL]}）" for r in items)
        lines.append(f"| {verdict} | {len(items)} | {shorten(zh, 28)} | {ens} | {why} |")
    lines.append("")

    for title, lst in (("3. B plural variants", col_b), ("4. C source duplicates", col_c)):
        lines += [f"## {title}", "", "| Group size | Translation | Source name (id) |", "| --- | --- | --- |"]
        for zh, items in lst:
            ens = "；".join(f"{shorten(r[SRC_NAME_COL], 36)}（{r[ID_COL]}）" for r in items)
            lines.append(f"| {len(items)} | {shorten(zh, 26)} | {ens} |")
        lines.append("")

    lines += [f"## 5. Low-grade rows ({LOW_GRADE})", "",
              "| id | Translation | Source name | Note |", "| --- | --- | --- | --- |"]
    for r in low:
        lines.append(f"| {r[ID_COL]} | {r[ZH_COL]} | {r[SRC_NAME_COL]} | {(r.get(NOTE_COL) or '').replace('|', '/')} |")
    lines.append("")

    md = OUT_MD if OUT_MD.is_absolute() else here / OUT_MD
    md.write_text("\n".join(lines), encoding="utf-8")

    print(f"A term collision : {len(col_a)} groups / {sum(len(i) for _, i in col_a)} rows "
          f"({n_fix} need distinct wording)")
    print(f"B plural variant : {len(col_b)} groups / {sum(len(i) for _, i in col_b)} rows")
    print(f"C source duplicate: {len(col_c)} groups / {sum(len(i) for _, i in col_c)} rows")
    print(f"low grade        : {len(low)} rows")
    print(f"written          : {md.name}, {csv_path.relative_to(here) if csv_path.is_relative_to(here) else csv_path}")


if __name__ == "__main__":
    main()
