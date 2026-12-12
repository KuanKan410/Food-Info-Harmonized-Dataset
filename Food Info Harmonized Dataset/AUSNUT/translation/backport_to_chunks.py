#!/usr/bin/env python3
"""Resynchronise chunks/*.zh.tsv with the delivered foods_zh.csv.

Hard rule 12 of the translation skill says the chunk files are the source of truth
for translation and the deliverable must be regenerable from them. Commit 176a999
broke that: fix_known_issues.py patched foods_zh.csv directly, so re-running
merge_translations.py silently reverted 49 rows.

This script closes the gap in the safe direction (deliverable -> chunks) once, so the
deliverable stays byte-identical and every later fix can be made in the chunks as the
rule requires. Each patched id is checked against the untouched source table first:
the English name of the chunk row must equal food_name_en in the deliverable, so a
stale or miskeyed id can never rewrite the wrong row.

Usage:
    python backport_to_chunks.py [--dry-run]
"""
import csv
import glob
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SRC_PATH = os.path.join(HERE, "..", "foods.csv")
CSV_PATH = os.path.join(HERE, "foods_zh.csv")
CHUNK_GLOB = os.path.join(HERE, "chunks", "foods_*.zh.tsv")
FIELDS = ["food_id", "food_name_zh", "quality_grade", "note"]
PATCHED = ["food_name_zh", "quality_grade", "note"]


def main():
    dry = "--dry-run" in sys.argv

    with open(CSV_PATH, "r", encoding="utf-8-sig", newline="") as f:
        deliverable = {r["food_id"]: r for r in csv.DictReader(f)}
    with open(SRC_PATH, "r", encoding="utf-8-sig", newline="") as f:
        source = {r["food_id"]: r["food_name"] for r in csv.DictReader(f)}
    print(f"deliverable rows: {len(deliverable)}  source rows: {len(source)}")

    ids = set()
    changed = 0
    for path in sorted(glob.glob(CHUNK_GLOB)):
        with open(path, "r", encoding="utf-8", newline="") as f:
            reader = csv.DictReader(f, delimiter="\t")
            if reader.fieldnames != FIELDS:
                sys.exit(f"{os.path.basename(path)}: unexpected header {reader.fieldnames}")
            rows = list(reader)

        touched = False
        for row in rows:
            fid = row["food_id"]
            if fid in ids:
                sys.exit(f"duplicate id across chunks: {fid}")
            ids.add(fid)
            d = deliverable.get(fid)
            if d is None:
                sys.exit(f"{fid} in {os.path.basename(path)} is not in the deliverable")
            if source.get(fid) != d["food_name_en"]:
                sys.exit(f"{fid}: source name {source.get(fid)!r} != deliverable "
                         f"{d['food_name_en']!r}")
            for field in PATCHED:
                if row[field] != d[field]:
                    print(f"[{os.path.basename(path)}] {fid} {field}: "
                          f"{row[field]!r} -> {d[field]!r}")
                    row[field] = d[field]
                    changed += 1
                    touched = True

        if touched and not dry:
            tmp = path + ".tmp"
            with open(tmp, "w", encoding="utf-8", newline="\n") as f:
                w = csv.DictWriter(f, FIELDS, delimiter="\t", lineterminator="\n")
                w.writeheader()
                w.writerows(rows)
            os.replace(tmp, path)

    missing = set(deliverable) - ids
    if missing:
        sys.exit(f"{len(missing)} deliverable ids are in no chunk: {sorted(missing)[:5]} ...")

    print(f"chunk rows scanned: {len(ids)}")
    print(f"field values backported: {changed}")
    if dry:
        print("(dry run, nothing written)")


if __name__ == "__main__":
    main()
