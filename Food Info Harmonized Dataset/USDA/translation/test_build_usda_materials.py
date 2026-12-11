#!/usr/bin/env python3
"""测试套件：USDA 中文 CSV 翻译材料的不变量校验。

TDD RED 阶段：本文件先于 build_usda_materials.py 写成。
运行：python -m pytest translation/test_build_usda_materials.py -q
"""

from __future__ import annotations

import csv
import importlib.util
import re
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
USDA_DIR = HERE.parent
SRC_FOODS = USDA_DIR / "foods.csv"
SRC_NUTRIENTS = USDA_DIR / "food_nutrients.csv"
OUT_FOODS_ZH = HERE / "foods_zh.csv"
OUT_NUTRIENTS_ZH = HERE / "food_nutrients_zh.csv"
TERM_NUTRIENT = HERE / "data" / "terminology_nutrient.tsv"
TERM_UNIT = HERE / "data" / "terminology_unit.tsv"
TERM_FOOD = HERE / "data" / "terminology_food.tsv"


def _load_module():
    """Dynamically import the build module from the same directory."""
    path = HERE / "build_usda_materials.py"
    spec = importlib.util.spec_from_file_location("build_usda_materials", path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


@pytest.fixture(scope="module")
def build():
    return _load_module()


def _read_csv(path):
    with open(path, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


# ---------- 不变量 1：ID 唯一且连续 ----------

def test_ids_unique_and_sequential(build):
    foods = _read_csv(SRC_FOODS)
    n_nutr = len(build.distinct_values(_read_csv(SRC_NUTRIENTS), "nutrient_name"))
    n_unit = len(build.distinct_values(_read_csv(SRC_NUTRIENTS), "unit"))
    assert len(build.assign_ids(len(foods), "UF", 5)) == len(foods)
    assert len(build.assign_ids(n_nutr, "UN", 4)) == n_nutr
    assert len(build.assign_ids(n_unit, "UU", 3)) == n_unit
    food_ids = list(build.assign_ids(len(foods), "UF", 5).values())
    assert len(set(food_ids)) == len(food_ids)
    assert food_ids[0] == "UF-00001"
    assert food_ids[-1] == f"UF-{len(foods):05d}"


# ---------- 不变量 2：工作表原文逐字一致 ----------

def test_source_text_verbatim(build):
    foods = _read_csv(SRC_FOODS)
    ws = HERE / "USDA_foods.translation.md"
    content = ws.read_text(encoding="utf-8")
    # 抽查首条与末条食物名在工作表中出现（转义后）
    for idx in (0, len(foods) - 1):
        original = foods[idx]["food_name"]
        assert original in content, f"原文未逐字出现在工作表：{original!r}"


# ---------- 不变量 3：数值/ID/日期原样 ----------

def test_numeric_fields_unchanged(build):
    src = _read_csv(SRC_FOODS)
    out = _read_csv(OUT_FOODS_ZH)
    assert len(src) == len(out)
    for s, o in zip(src, out):
        assert s["food_id"] == o["food_id"]
        assert s["publication_date"] == o["publication_date"]
        assert s["nutrient_count"] == o["nutrient_count"]
        assert s["food_category_id"] == o["food_category_id"]


def test_nutrient_amounts_unchanged(build):
    src = _read_csv(SRC_NUTRIENTS)
    out = _read_csv(OUT_NUTRIENTS_ZH)
    assert len(src) == len(out)
    for s, o in zip(src, out):
        assert s["food_id"] == o["food_id"]
        assert s["amount_per_100g"] == o["amount_per_100g"]
        assert s["unit"] == o["unit"]


# ---------- 不变量 4–5：术语层 100% 覆盖 ----------

def test_nutrient_terminology_full(build):
    with open(TERM_NUTRIENT, encoding="utf-8-sig") as f:
        rows = list(csv.DictReader(f, delimiter="\t"))
    assert len(rows) == 251
    for r in rows:
        assert r["zh"].strip(), f"营养素译法为空：{r['en']}"


def test_unit_terminology_full(build):
    with open(TERM_UNIT, encoding="utf-8-sig") as f:
        rows = list(csv.DictReader(f, delimiter="\t"))
    assert len(rows) == 8
    for r in rows:
        assert r["zh"].strip(), f"单位释义为空：{r['en']}"


# ---------- 不变量 6：CSV 往返完整 ----------

def test_csv_roundtrip(build):
    foods_src = _read_csv(SRC_FOODS)
    nutr_src = _read_csv(SRC_NUTRIENTS)
    foods_zh = _read_csv(OUT_FOODS_ZH)
    nutr_zh = _read_csv(OUT_NUTRIENTS_ZH)
    assert len(foods_zh) == len(foods_src)
    assert len(nutr_zh) == len(nutr_src)
    food_ids = {r["food_id"] for r in foods_zh}
    for r in nutr_zh:
        assert r["food_id"] in food_ids, f"孤儿营养行：{r}"
    # 营养名/单位原文回读一致
    for s, o in zip(nutr_src, nutr_zh):
        assert s["nutrient_name"] == o["nutrient_name_en"]
        assert s["unit"] == o["unit"]


# ---------- 不变量 7：食物名质量分级 ----------

def test_quality_grade_present(build):
    out = _read_csv(OUT_FOODS_ZH)
    grades = {r["quality_grade"] for r in out}
    assert grades <= {"Q1", "Q2", "Q3"}, f"未知质量级：{grades - {'Q1','Q2','Q3'}}"
    assert all(r["food_name_zh"].strip() for r in out)
    # Q1 必须给出纯中文译文（允许保留数字、括号、化学记号）
    for r in out:
        if r["quality_grade"] == "Q1":
            zh = re.sub(r"[0-9A-Za-z()\-+,.'\"/ ]", "", r["food_name_zh"])
            assert len(zh) > 0, f"Q1 译文无中文字符：{r['food_name_zh']}"


# ---------- 不变量 8：单位大小写敏感 ----------

def test_unit_case_sensitive(build):
    with open(TERM_UNIT, encoding="utf-8-sig") as f:
        units = {r["en"]: r["zh"] for r in csv.DictReader(f, delimiter="\t")}
    assert "MG" in units and "mg" in units
    assert units["MG"] == units["mg"] == "毫克"  # 译法相同但代码区分
    src_units = build.distinct_values(_read_csv(SRC_NUTRIENTS), "unit")
    assert set(src_units) == set(units), "单位集合与术语表不一致"
