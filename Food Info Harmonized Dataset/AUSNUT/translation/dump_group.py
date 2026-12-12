#!/usr/bin/env python3
"""Print delivered rows whose English name contains one of the given phrases.

    python dump_group.py 'broilers or fryers' 'Chicken, roasting'
    python dump_group.py --ids 167761 171725
"""
import csv
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))


def main():
    args = sys.argv[1:]
    ids_mode = args and args[0] == "--ids"
    pats = args[1:] if ids_mode else [p.lower() for p in args]
    want = set(pats) if ids_mode else None
    with open(os.path.join(HERE, "foods_zh.csv"), "r", encoding="utf-8-sig", newline="") as f:
        rows = list(csv.DictReader(f))
    hits = []
    for r in rows:
        if ids_mode:
            if r["food_id"] in want:
                hits.append(r)
        elif any(p in r["food_name_en"].lower() for p in pats):
            hits.append(r)
    for r in hits:
        print(f"{r['food_id']}\t{r['quality_grade']}\t{r['food_name_zh']}\t{r['note']}\t{r['food_name_en']}")
    print(f"# {len(hits)} rows")


if __name__ == "__main__":
    main()
