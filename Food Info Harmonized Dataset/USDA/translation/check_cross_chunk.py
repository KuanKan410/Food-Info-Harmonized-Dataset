#!/usr/bin/env python3
"""Cross-chunk consistency audit: find one English phrase mapped to several Chinese strings.

The per-chunk verifier proves structure; it cannot see that chunk 001 said 全强度 while
chunk 007 said 全浓度 for the same English phrase. This script reconstructs the phrase-level
mapping by pairing source segments with translated segments only when the segment counts
match, so it reports divergences with a concrete id list for manual judgement.

Run:  python check_cross_chunk.py
Writes: data/cross_chunk_divergences.tsv
"""

from __future__ import annotations

import collections
import csv
from pathlib import Path

HERE = Path.cwd() if (Path.cwd() / "chunks" / "MANIFEST.tsv").exists() else Path(__file__).resolve().parent
CHUNKS = HERE / "chunks"
MANIFEST = CHUNKS / "MANIFEST.tsv"
OUT = HERE / "data" / "cross_chunk_divergences.tsv"
MIN_FREQ = 3

csv.field_size_limit(10**7)


def segments(s: str, sep: str) -> list[str]:
    return [x.strip().lower() for x in s.split(sep) if x.strip()]


def main() -> None:
    with open(MANIFEST, newline="", encoding="utf-8-sig") as f:
        manifest = list(csv.DictReader(f, delimiter="\t"))

    pairs: list[tuple[str, str, str, str]] = []
    exact: dict[str, set[str]] = collections.defaultdict(set)
    for entry in manifest:
        base = entry["chunk"].replace(".tsv", "")
        src_p = CHUNKS / f"{base}.tsv"
        out_p = CHUNKS / f"{base}.zh.tsv"
        if not (src_p.exists() and out_p.exists()):
            continue
        src = [l.rstrip("\n").split("\t") for l in open(src_p, encoding="utf-8") if l.strip()]
        with open(out_p, newline="", encoding="utf-8-sig") as f:
            out = list(csv.reader(f, delimiter="\t"))[1:]
        for (fid, en), row in zip(src, out):
            zh = row[1]
            exact[en.strip().lower()].add(zh)
            en_seg, zh_seg = segments(en, ","), segments(zh, "，")
            if len(en_seg) == len(zh_seg):
                for e, z in zip(en_seg, zh_seg):
                    if e and z:
                        pairs.append((e, z, fid, base))

    by_en: dict[str, dict[str, set[str]]] = collections.defaultdict(lambda: collections.defaultdict(set))
    for en, zh, fid, base in pairs:
        by_en[en][zh].add(fid)

    rows = []
    for en, zh_to_ids in sorted(by_en.items()):
        total = sum(len(v) for v in zh_to_ids.values())
        if len(zh_to_ids) < 2 or total < MIN_FREQ:
            continue
        zh_sorted = sorted(zh_to_ids.items(), key=lambda kv: -len(kv[1]))
        zh_list = " | ".join(f"{z}({len(ids)})" for z, ids in zh_sorted)
        ids = sorted({i for v in zh_to_ids.values() for i in v})
        rows.append([en, str(total), str(len(zh_to_ids)), zh_list, ",".join(ids[:20])])

    rows.sort(key=lambda r: (-int(r[2]), -int(r[1])))
    with open(OUT, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f, delimiter="\t", lineterminator="\n")
        w.writerow(["en_segment", "occurrences", "distinct_zh", "zh_variants(count)", "example_ids"])
        w.writerows(rows)

    dup_names = {en: zhs for en, zhs in exact.items() if len(zhs) > 1}
    print(f"segment pairs examined    : {len(pairs)}")
    print(f"divergent segments (>=3x) : {len(rows)}")
    print(f"identical EN -> different ZH (full name): {len(dup_names)}")
    for en, zhs in list(dup_names.items())[:10]:
        print("  !", en, "->", sorted(zhs))
    print(f"written: {OUT.relative_to(HERE)}")


if __name__ == "__main__":
    main()
