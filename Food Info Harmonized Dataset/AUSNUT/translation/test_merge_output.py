"""Invariant tests for the AUSNUT Chinese delivery.

Written BEFORE the deliverables exist, so the first run is RED by construction and the
suite proves the pipeline rather than describing it afterwards.

Run:  python -m pytest test_merge_output.py -q
"""

from __future__ import annotations

import collections
import csv
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
AUSNUT = HERE.parent
csv.field_size_limit(10**7)

METADATA_COLS = ["source_database", "countries", "name_language",
                 "food_category_id", "nutrient_count", "publication_date"]
GRADES = {"Q1", "Q2", "Q3"}

# Frozen after the translation stage. Update only together with a full re-run, never to
# make a failing run look clean.
EXPECTED_GRADES = {"Q1": 3518, "Q2": 217}   # frozen from the 8 independently verified chunks


def read(path: Path, enc: str = "utf-8"):
    with open(path, newline="", encoding=enc) as f:
        return list(csv.DictReader(f))


@pytest.fixture(scope="module")
def src_foods():
    return read(AUSNUT / "foods.csv", "utf-8-sig")


@pytest.fixture(scope="module")
def out_foods():
    return read(HERE / "foods_zh.csv", "utf-8-sig")


@pytest.fixture(scope="module")
def src_nutrients():
    return read(AUSNUT / "food_nutrients.csv", "utf-8-sig")


@pytest.fixture(scope="module")
def out_nutrients():
    return read(HERE / "food_nutrients_zh.csv", "utf-8-sig")


def test_row_count(src_foods, out_foods):
    assert len(out_foods) == len(src_foods) == 3735


def test_id_order(src_foods, out_foods):
    assert [r["food_id"] for r in out_foods] == [r["food_id"] for r in src_foods]


def test_id_unique(out_foods):
    ids = [r["food_id"] for r in out_foods]
    assert len(ids) == len(set(ids))


def test_translation_not_empty(out_foods):
    assert [r["food_id"] for r in out_foods if not r["food_name_zh"].strip()] == []


def test_no_ascii_comma_in_translation(out_foods):
    """A half-width comma inside the name field breaks downstream CSV consumers."""
    bad = [r["food_id"] for r in out_foods if "," in r["food_name_zh"]]
    assert bad == []


def test_original_text_backfilled(src_foods, out_foods):
    for s, o in zip(src_foods, out_foods):
        assert o["food_name_en"] == s["food_name"], s["food_id"]


@pytest.mark.parametrize("col", METADATA_COLS)
def test_metadata_untouched(src_foods, out_foods, col):
    for s, o in zip(src_foods, out_foods):
        assert o[col] == s[col], f"{col} changed at {s['food_id']}"


def test_grades_valid(out_foods):
    assert {r["quality_grade"] for r in out_foods} <= GRADES


def test_grade_distribution_frozen(out_foods):
    if EXPECTED_GRADES is None:
        pytest.skip("grade freeze not yet set")
    g = collections.Counter(r["quality_grade"] for r in out_foods)
    assert dict(g) == EXPECTED_GRADES


def test_nutrient_row_count(src_nutrients, out_nutrients):
    assert len(out_nutrients) == len(src_nutrients) == 134460


def test_nutrient_values_row_by_row(src_nutrients, out_nutrients):
    for i, (s, o) in enumerate(zip(src_nutrients, out_nutrients)):
        assert o["food_id"] == s["food_id"], f"row {i}"
        assert o["amount_per_100g"] == s["amount_per_100g"], f"row {i} id {s['food_id']}"
        assert o["nutrient_name_en"] == s["nutrient_name"], f"row {i}"
        assert o["unit"] == s["unit"], f"row {i}"


def test_nutrient_names_all_translated(out_nutrients):
    assert {r["nutrient_name_en"] for r in out_nutrients if not r["nutrient_name_zh"].strip()} == set()


def test_units_all_translated(out_nutrients):
    assert {r["unit"] for r in out_nutrients if not r["unit_zh"].strip()} == set()


def test_source_files_untouched():
    """Byte-level proof that the read-only boundary held."""
    import hashlib
    expected = HERE / "data" / "source_checksums.txt"
    if not expected.exists():
        pytest.skip("no checksum baseline recorded")
    for line in expected.read_text(encoding="utf-8").splitlines():
        digest, name = line.split("  ", 1)
        actual = hashlib.sha256((AUSNUT / name).read_bytes()).hexdigest()
        assert actual == digest, f"{name} modified"
