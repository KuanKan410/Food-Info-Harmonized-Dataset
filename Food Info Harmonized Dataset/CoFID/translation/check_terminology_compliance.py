#!/usr/bin/env python3
"""Terminology compliance audit: does every translated row honour the locked terminology?

CoFID names are structured comma-segment strings and a large share of the locked table is
组合 entries that collapse several source segments into one Chinese unit. Segment-count
pairing (check_cross_chunk.py) therefore cannot see most of the wording, so this script
replays the longest-match walk over each source name and reports rows whose translation
does not contain the locked Chinese string.

Reported rows are candidates, not verdicts: a term may legitimately be reworded when the
context makes the locked entry wrong. Every candidate must be triaged by hand.

Run:  python3 check_terminology_compliance.py
Writes: data/terminology_violations.tsv
"""

from __future__ import annotations

import collections
import csv
from pathlib import Path

HERE = Path(__file__).resolve().parent
CHUNKS = HERE / "chunks"
TERM = HERE / "data" / "terminology_food.tsv"
OUT = HERE / "data" / "terminology_violations.tsv"
MAX_RUN = 6

csv.field_size_limit(10**7)


def main() -> None:
    with open(TERM, newline="", encoding="utf-8-sig") as f:
        entries = list(csv.DictReader(f, delimiter="\t"))

    # Longest run first so the walk is deterministic.
    terms: list[tuple[tuple[str, ...], str, str, str]] = []
    for r in entries:
        segs = tuple(s.strip().lower() for s in r["en"].split(",") if s.strip())
        if segs:
            terms.append((segs, r["zh"], r["match_type"], r["en"]))
    terms.sort(key=lambda t: (-len(t[0]), t[3]))

    with open(CHUNKS / "MANIFEST.tsv", newline="", encoding="utf-8-sig") as f:
        manifest = list(csv.DictReader(f, delimiter="\t"))

    violations: list[list[str]] = []
    checked = 0
    matched_terms = collections.Counter()
    for entry in manifest:
        base = entry["chunk"].replace(".tsv", "")
        src_p = CHUNKS / f"{base}.tsv"
        out_p = CHUNKS / f"{base}.zh.tsv"
        if not (src_p.exists() and out_p.exists()):
            continue
        src = [l.rstrip("\n").split("\t") for l in open(src_p, encoding="utf-8") if l.strip()]
        with open(out_p, newline="", encoding="utf-8-sig") as f:
            out = list(csv.reader(f, delimiter="\t"))[1:]
        if len(src) != len(out):
            print(f"SKIP {base}: {len(src)} source rows vs {len(out)} translated rows")
            continue
        for (fid, en), row in zip(src, out):
            zh = row[1]
            segs = [s.strip() for s in en.split(",")]
            low = [s.lower() for s in segs]
            i = 0
            while i < len(low):
                hit = None
                for j in range(min(i + MAX_RUN, len(low)), i, -1):
                    run = tuple(low[i:j])
                    for t in terms:
                        if t[0] == run:
                            hit = (j, t)
                            break
                    if hit:
                        break
                if hit is None:
                    i += 1
                    continue
                j, (run, term_zh, mt, term_en) = hit
                checked += 1
                matched_terms[term_en] += 1
                if term_zh not in zh:
                    violations.append([fid, base, term_en, term_zh, mt, en, zh, row[2]])
                i = j

    with open(OUT, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f, delimiter="\t", lineterminator="\n")
        w.writerow(["food_id", "chunk", "term_en", "term_zh", "match_type",
                    "source_name", "translated_name", "grade"])
        w.writerows(violations)

    by_term = collections.Counter(v[2] for v in violations)
    print(f"chunks scanned           : {sum(1 for e in manifest if (CHUNKS / e['chunk'].replace('.tsv', '.zh.tsv')).exists())}")
    print(f"term matches checked     : {checked}")
    print(f"distinct terms matched   : {len(matched_terms)}")
    print(f"violation rows           : {len(violations)}")
    print(f"distinct terms violated  : {len(by_term)}")
    for term, n in by_term.most_common(20):
        print(f"  {n}\t{term}")
    print(f"written: {OUT.relative_to(HERE)}")


if __name__ == "__main__":
    main()
