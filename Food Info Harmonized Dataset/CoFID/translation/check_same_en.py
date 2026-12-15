#!/usr/bin/env python3
"""Gate: one English name must map to exactly one Chinese name.

Rows that share `food_name_en` are the same food from different provider databases, so a
second wording is always inconsistency, never context. This script counts those groups and
(optionally) the singular/plural variants that the rule engine cannot see as identical.

Run from USDA/translation:
    python check_same_en.py            # summary only
    python check_same_en.py --list     # dump every offending group
"""
import collections
import csv
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
PLURAL = {"s": "", "es": "", "ies": "y"}


def norm(word):
    for suf, rep in PLURAL.items():
        if word.endswith(suf) and len(word) - len(suf) >= 3:
            return word[:len(word) - len(suf)] + rep
    return word


def main():
    listing = "--list" in sys.argv
    with open(os.path.join(HERE, "foods_zh.csv"), "r", encoding="utf-8-sig", newline="") as f:
        rows = list(csv.DictReader(f))

    exact = collections.defaultdict(set)
    loose = collections.defaultdict(set)
    for r in rows:
        en = r["food_name_en"].lower()
        exact[en].add(r["food_name_zh"])
        loose[" ".join(norm(w) for w in en.replace(",", " ").split())].add(r["food_name_zh"])

    d_exact = {k: v for k, v in exact.items() if len(v) > 1}
    d_loose = {k: v for k, v in loose.items() if len(v) > 1}
    print(f"identical-name groups with >1 translation: {len(d_exact)} "
          f"({sum(len(v) for v in d_exact.values())} wordings)")
    print(f"same after singular/plural folding:       {len(d_loose)} "
          f"({sum(len(v) for v in d_loose.values())} wordings)")
    if listing:
        for k, v in sorted(d_loose.items()):
            print(f"\n{k}\n" + "\n".join(f"  - {x}" for x in sorted(v)))
    return 1 if d_exact else 0


if __name__ == "__main__":
    sys.exit(main())
