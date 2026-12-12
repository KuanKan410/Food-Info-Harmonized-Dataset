#!/usr/bin/env python3
"""Standalone invariant check for foods_zh.csv after known-issues fix.

Replaces pytest test_merge_output.py food-side checks (nutrient side unchanged).
"""
import csv
import collections
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
USDA_DIR = HERE.parent
SRC_FOODS = USDA_DIR / "foods.csv"
OUT_FOODS = HERE / "foods_zh.csv"

csv.field_size_limit(10**7)

passed = 0
failed = 0

def check(name, condition, detail=""):
    global passed, failed
    if condition:
        passed += 1
        print(f"  PASS  {name}")
    else:
        failed += 1
        print(f"  FAIL  {name}  {detail}")

def read_csv(path, encoding="utf-8"):
    with open(path, newline="", encoding=encoding) as f:
        return list(csv.DictReader(f))

print("=" * 60)
print("USDA foods_zh.csv invariant check (post-fix)")
print("=" * 60)

src = read_csv(SRC_FOODS)
out = read_csv(OUT_FOODS, encoding="utf-8-sig")

# 1. Row count
check("Row count matches source (13658)", len(out) == 13658, f"got {len(out)}")

# 2. ID order preserved
check("food_id order preserved", 
      [r["food_id"] for r in out] == [r["food_id"] for r in src])

# 3. ID unique
ids = [r["food_id"] for r in out]
check("food_id globally unique", len(ids) == len(set(ids)))

# 4. No empty translation
empty = [r["food_id"] for r in out if not r["food_name_zh"].strip()]
check("No empty food_name_zh", empty == [], f"empty: {empty[:5]}")

# 5. English name preserved
mismatch = [(s["food_id"], s["food_name"], o["food_name_en"]) 
            for s, o in zip(src, out) if o["food_name_en"] != s["food_name"]]
check("food_name_en preserved verbatim", mismatch == [], f"mismatches: {mismatch[:3]}")

# 6. Metadata untouched
meta_cols = ["source_database", "countries", "name_language", 
             "food_category_id", "nutrient_count", "publication_date"]
for col in meta_cols:
    bad = [(s["food_id"], s[col], o[col]) for s, o in zip(src, out) if o[col] != s[col]]
    check(f"Metadata '{col}' untouched", bad == [], f"bad: {bad[:2]}")

# 7. Quality grade valid
bad_grades = [r["food_id"] for r in out if r["quality_grade"] not in {"Q1", "Q2", "Q3"}]
check("Quality grade valid (Q1/Q2/Q3)", bad_grades == [], f"bad: {bad_grades[:5]}")

# 8. Quality distribution (updated after fix: 26 Q3 -> Q2)
g = collections.Counter(r["quality_grade"] for r in out)
check("Q1 count = 11883", g["Q1"] == 11883, f"got {g['Q1']}")
check("Q2 count = 1775 (was 1749 + 26 Q3 upgrades)", g["Q2"] == 1775, f"got {g['Q2']}")
check("Q3 count = 0 (all 26 refined to Q2)", g["Q3"] == 0, f"got {g['Q3']}")

# 9. No ASCII comma in food_name_zh
comma_rows = [r["food_id"] for r in out if "," in r["food_name_zh"]]
check("No ASCII comma in food_name_zh", comma_rows == [], f"rows: {comma_rows[:5]}")

print()
print(f"{'=' * 60}")
print(f"Results: {passed} passed, {failed} failed")
print(f"{'=' * 60}")
sys.exit(0 if failed == 0 else 1)
