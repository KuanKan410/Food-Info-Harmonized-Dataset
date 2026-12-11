#!/usr/bin/env python3
"""Verify translated chunk files against their source chunks and the manifest.

Run:  python verify_chunks.py            # all chunks listed in MANIFEST
      python verify_chunks.py 23         # a single chunk

Checks per chunk: row count vs manifest, id order vs source chunk, four columns,
non-empty translation, grade in {Q1,Q2,Q3}, header exact, no BOM, no CRLF.
Exit code 1 if any chunk fails.
"""

from __future__ import annotations

import csv
import collections
import sys
from pathlib import Path

# ---------------------------------------------------------------- CONFIG
CHUNK_DIR = Path("chunks")
SOURCE_SUFFIX = ".tsv"        # foods_001.tsv
OUTPUT_SUFFIX = ".zh.tsv"     # foods_001.zh.tsv
HEADER = ["food_id", "food_name_zh", "quality_grade", "note"]
GRADES = {"Q1", "Q2", "Q3"}
# -----------------------------------------------------------------------


def verify(chunk_dir: Path, base: str, expected_count: int | None) -> tuple[bool, str]:
    src_p = chunk_dir / f"{base}{SOURCE_SUFFIX}"
    out_p = chunk_dir / f"{base}{OUTPUT_SUFFIX}"
    if not out_p.exists():
        return False, "missing output file"
    if out_p.open("rb").read(3) == b"\xef\xbb\xbf":
        return False, "output has BOM"
    if b"\r\n" in out_p.read_bytes():
        return False, "output has CRLF"

    with open(src_p, encoding="utf-8") as f:
        src = [line.rstrip("\n").split("\t") for line in f if line.strip()]
    with open(out_p, newline="", encoding="utf-8-sig") as f:
        rows = list(csv.reader(f, delimiter="\t"))
    if not rows:
        return False, "empty output file"
    header, data = rows[0], rows[1:]

    problems: list[str] = []
    if header != HEADER:
        problems.append(f"header {header}")
    if expected_count is not None and len(data) != expected_count:
        problems.append(f"rows {len(data)} != manifest {expected_count}")
    if len(data) != len(src):
        problems.append(f"rows {len(data)} != source {len(src)}")
    if [r[0] for r in data] != [s[0] for s in src]:
        problems.append("id order differs")
    if any(len(r) != 4 for r in data):
        problems.append("column count")
    empty = sum(1 for r in data if len(r) > 1 and not r[1].strip())
    if empty:
        problems.append(f"{empty} empty translation(s)")
    bad = {r[2] for r in data if len(r) > 2 and r[2] not in GRADES}
    if bad:
        problems.append(f"grades {sorted(bad)}")

    grades = dict(collections.Counter(r[2] for r in data if len(r) > 2))
    if problems:
        return False, "; ".join(problems)
    return True, f"{len(data)} rows {grades}"


def main() -> int:
    here = Path(__file__).resolve().parent
    chunk_dir = CHUNK_DIR if CHUNK_DIR.is_absolute() else here / CHUNK_DIR
    manifest_p = chunk_dir / "MANIFEST.tsv"
    if not manifest_p.exists():
        raise SystemExit(f"no manifest at {manifest_p}")

    with open(manifest_p, newline="", encoding="utf-8-sig") as f:
        manifest = list(csv.DictReader(f, delimiter="\t"))

    wanted = set(sys.argv[1:])
    rows_total, grade_total, failures = 0, collections.Counter(), 0
    for entry in manifest:
        base = entry["chunk"].replace(SOURCE_SUFFIX, "")
        number = base.rsplit("_", 1)[-1]
        if wanted and number not in wanted and base not in wanted:
            continue
        ok, msg = verify(chunk_dir, base, int(entry["count"]))
        print(f"{base:14s} {'PASS' if ok else 'FAIL'}  {msg}")
        if not ok:
            failures += 1
            continue
        rows_total += int(entry["count"])
        with open(chunk_dir / f"{base}{OUTPUT_SUFFIX}", newline="", encoding="utf-8-sig") as f:
            for r in list(csv.reader(f, delimiter="\t"))[1:]:
                grade_total[r[2]] += 1

    print()
    print(f"chunks failed : {failures}")
    print(f"rows verified : {rows_total}")
    if grade_total:
        total = sum(grade_total.values())
        print("grades        : " + "  ".join(
            f"{g}={grade_total[g]} ({grade_total[g] / total * 100:.1f}%)" for g in ("Q1", "Q2", "Q3")))
    return 1 if failures else 0


if __name__ == "__main__":
    raise SystemExit(main())
