#!/usr/bin/env python3
"""合并 28 个子 agent 的逐块译文，生成最终中文 CSV。

输入：
  chunks/foods_NNN.zh.tsv   （子 agent 产出：food_id, food_name_zh, quality_grade, note）
  data/terminology_nutrient.tsv / terminology_unit.tsv
  USDA/foods.csv / food_nutrients.csv（原表，只读）
输出：
  foods_zh.csv, food_nutrients_zh.csv
  TRANSLATION_REPORT.md（质量分布 + 未决问题）
"""

from __future__ import annotations

import collections
import csv
from pathlib import Path

HERE = Path(__file__).resolve().parent
USDA_DIR = HERE.parent
CHUNK_DIR = HERE / "chunks"
DATA_DIR = HERE / "data"


def read_tsv(path, encoding="utf-8-sig"):
    with open(path, newline="", encoding=encoding) as f:
        return list(csv.DictReader(f, delimiter="\t"))


def load_term_map(path):
    return {r["en"]: r["zh"] for r in read_tsv(path)}


def merge_food_translations():
    manifest = read_tsv(CHUNK_DIR / "MANIFEST.tsv")
    merged = {}
    problems = []
    for entry in manifest:
        name = entry["chunk"].replace(".tsv", "")
        zh_path = CHUNK_DIR / f"{name}.zh.tsv"
        if not zh_path.exists():
            problems.append(f"缺失译文块：{zh_path.name}")
            continue
        rows = read_tsv(zh_path, encoding="utf-8")
        if len(rows) != int(entry["count"]):
            problems.append(f"{zh_path.name} 行数 {len(rows)} != 清单 {entry['count']}")
        for r in rows:
            fid = r["food_id"]
            if fid in merged:
                problems.append(f"重复 food_id：{fid}")
            if not r.get("food_name_zh", "").strip():
                problems.append(f"空译文：{fid}")
            if r.get("quality_grade", "") not in {"Q1", "Q2", "Q3"}:
                problems.append(f"非法质量级：{fid} = {r.get('quality_grade')}")
            merged[fid] = r
    return merged, problems, manifest


def main():
    merged, problems, manifest = merge_food_translations()

    with open(USDA_DIR / "foods.csv", newline="", encoding="utf-8") as f:
        foods = list(csv.DictReader(f))
    with open(USDA_DIR / "food_nutrients.csv", newline="", encoding="utf-8") as f:
        nutrients = list(csv.DictReader(f))

    nutr_map = load_term_map(DATA_DIR / "terminology_nutrient.tsv")
    unit_map = load_term_map(DATA_DIR / "terminology_unit.tsv")

    # 校验覆盖
    src_ids = {r["food_id"] for r in foods}
    if src_ids != set(merged):
        problems.append(f"food_id 覆盖不一致：源 {len(src_ids)}，译 {len(merged)}，"
                        f"缺 {len(src_ids - set(merged))}，多 {len(set(merged) - src_ids)}")

    # 写 foods_zh.csv
    fields = ["food_id", "food_name_zh", "food_name_en", "quality_grade", "note",
              "source_database", "countries", "name_language", "food_category_id",
              "nutrient_count", "publication_date"]
    with open(HERE / "foods_zh.csv", "w", newline="", encoding="utf-8-sig") as f:
        w = csv.DictWriter(f, fieldnames=fields)
        w.writeheader()
        for r in foods:
            t = merged.get(r["food_id"], {})
            w.writerow({
                "food_id": r["food_id"],
                "food_name_zh": t.get("food_name_zh", ""),
                "food_name_en": r["food_name"],
                "quality_grade": t.get("quality_grade", "Q3"),
                "note": t.get("note", ""),
                "source_database": r["source_database"],
                "countries": r["countries"],
                "name_language": r["name_language"],
                "food_category_id": r["food_category_id"],
                "nutrient_count": r["nutrient_count"],
                "publication_date": r["publication_date"],
            })

    # 写 food_nutrients_zh.csv
    nfields = ["food_id", "nutrient_name_zh", "nutrient_name_en", "unit", "unit_zh", "amount_per_100g"]
    unknown_nutr = set()
    with open(HERE / "food_nutrients_zh.csv", "w", newline="", encoding="utf-8-sig") as f:
        w = csv.DictWriter(f, fieldnames=nfields)
        w.writeheader()
        for r in nutrients:
            nn = r["nutrient_name"]
            un = r["unit"]
            if nn not in nutr_map:
                unknown_nutr.add(nn)
            w.writerow({
                "food_id": r["food_id"],
                "nutrient_name_zh": nutr_map.get(nn, nn),
                "nutrient_name_en": nn,
                "unit": un,
                "unit_zh": unit_map.get(un, un),
                "amount_per_100g": r["amount_per_100g"],
            })
    if unknown_nutr:
        problems.append(f"未收录营养素名：{sorted(unknown_nutr)}")

    # 质量分布
    grade = collections.Counter(t.get("quality_grade", "?") for t in merged.values())
    report = [
        "# USDA 中文 CSV 翻译 — 质量与覆盖报告",
        "",
        f"- 食物名译文：{len(merged)} / {len(src_ids)} 条",
        f"- 质量分布：Q1={grade.get('Q1',0)}  Q2={grade.get('Q2',0)}  Q3={grade.get('Q3',0)}",
        f"- 营养素名术语：{len(nutr_map)} 条；单位：{len(unit_map)} 条",
        f"- 营养值行：{len(nutrients)} 条",
        "",
        "## 未决问题",
        "",
    ]
    if problems:
        report += [f"- {p}" for p in problems]
    else:
        report.append("- 无（已知问题的修复记录见 DELIVERY_REPORT.md 第六、七节）")
    report += ["", "> AI生成"]
    (HERE / "TRANSLATION_REPORT.md").write_text("\n".join(report) + "\n", encoding="utf-8")

    print(f"合并完成：foods_zh={len(merged)}，nutrients_zh={len(nutrients)}，问题={len(problems)}")
    print(f"质量分布：{dict(grade)}")
    for p in problems[:10]:
        print("  !", p)


if __name__ == "__main__":
    main()
