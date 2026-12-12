#!/usr/bin/env python3
"""测试套件：合并产出的中文 CSV 数据不变量校验。

架构说明：v1 的 build_usda_materials.py（规则引擎 + 工作表）已废弃，
改为「术语层锁定 + 28 块子 agent 串行翻译 + 主 agent 合并」流程。
本文件校验最终交付文件的数据完整性：ID / 数值 / 日期必须与源表逐字节一致，
译文必须非空且质量级合法。

运行：python -m pytest translation/test_merge_output.py -q
"""

from __future__ import annotations

import csv
import collections
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
USDA_DIR = HERE.parent
SRC_FOODS = USDA_DIR / "foods.csv"
SRC_NUTRIENTS = USDA_DIR / "food_nutrients.csv"
OUT_FOODS = HERE / "foods_zh.csv"
OUT_NUTRIENTS = HERE / "food_nutrients_zh.csv"

csv.field_size_limit(10**7)


def _read(path, encoding="utf-8"):
    with open(path, newline="", encoding=encoding) as f:
        return list(csv.DictReader(f))


@pytest.fixture(scope="module")
def src_foods():
    return _read(SRC_FOODS)


@pytest.fixture(scope="module")
def out_foods():
    return _read(OUT_FOODS, encoding="utf-8-sig")


@pytest.fixture(scope="module")
def src_nutrients():
    return _read(SRC_NUTRIENTS)


@pytest.fixture(scope="module")
def out_nutrients():
    return _read(OUT_NUTRIENTS, encoding="utf-8-sig")


# ---------- foods_zh.csv ----------

def test_foods_row_count_matches_source(src_foods, out_foods):
    assert len(out_foods) == len(src_foods) == 13658


def test_foods_id_order_preserved(src_foods, out_foods):
    assert [r["food_id"] for r in out_foods] == [r["food_id"] for r in src_foods]


def test_foods_id_unique(out_foods):
    ids = [r["food_id"] for r in out_foods]
    assert len(ids) == len(set(ids))


def test_foods_translation_not_empty(out_foods):
    empty = [r["food_id"] for r in out_foods if not r["food_name_zh"].strip()]
    assert empty == []


def test_foods_english_name_preserved(src_foods, out_foods):
    for s, o in zip(src_foods, out_foods):
        assert o["food_name_en"] == s["food_name"]


@pytest.mark.parametrize(
    "col",
    ["source_database", "countries", "name_language", "food_category_id",
     "nutrient_count", "publication_date"],
)
def test_foods_metadata_untouched(src_foods, out_foods, col):
    for s, o in zip(src_foods, out_foods):
        assert o[col] == s[col], f"{col} 被改动于 food_id={s['food_id']}"


def test_foods_quality_grade_valid(out_foods):
    bad = [r["food_id"] for r in out_foods if r["quality_grade"] not in {"Q1", "Q2", "Q3"}]
    assert bad == []


def test_foods_quality_distribution(out_foods):
    """质量分布须与翻译阶段统计一致，禁止静默降级。"""
    g = collections.Counter(r["quality_grade"] for r in out_foods)
    assert g["Q1"] == 11883
    assert g["Q2"] == 1775  # was 1749 + 26 Q3 upgrades
    assert g["Q3"] == 0     # all 26 Q3 refined to Q2


# ---------- food_nutrients_zh.csv ----------

def test_nutrients_row_count_matches_source(src_nutrients, out_nutrients):
    assert len(out_nutrients) == len(src_nutrients) == 1010670


def test_nutrients_amount_untouched(src_nutrients, out_nutrients):
    """数值列必须逐行原样保留（含 0 值与小数）。"""
    for s, o in zip(src_nutrients, out_nutrients):
        assert o["amount_per_100g"] == s["amount_per_100g"]
        assert o["food_id"] == s["food_id"]


def test_nutrients_name_en_preserved(src_nutrients, out_nutrients):
    for s, o in zip(src_nutrients, out_nutrients):
        assert o["nutrient_name_en"] == s["nutrient_name"]
        assert o["unit"] == s["unit"]


def test_nutrients_all_translated(out_nutrients):
    empty = {r["nutrient_name_en"] for r in out_nutrients if not r["nutrient_name_zh"].strip()}
    assert empty == set()


def test_nutrient_names_fully_covered(src_nutrients, out_nutrients):
    """251 个 distinct 营养素名必须全部有中文译名。"""
    src_names = {r["nutrient_name"] for r in src_nutrients}
    out_map = {r["nutrient_name_en"]: r["nutrient_name_zh"] for r in out_nutrients}
    assert len(src_names) == 251
    missing = [n for n in src_names if not out_map.get(n)]
    assert missing == []


def test_units_translated(out_nutrients):
    src_units = {r["unit"] for r in out_nutrients}
    assert len(src_units) == 8
    empty = {r["unit"] for r in out_nutrients if not r["unit_zh"].strip()}
    assert empty == set()
