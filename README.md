# FIHD — 食品成分数据库中文翻译

把多国食品成分数据库（USDA / CoFID / Ciqual / AUSNUT）的英文食物名、营养素名与单位
翻译为简体中文，并保留原始 ID、数值与日期的逐字节完整性。

当前状态：**USDA 已完成并交付**，其余三库待译（术语层可直接复用）。

---

## 数据来源

原始数据集：*Food Info Harmonized Food Composition Dataset (v1)*
DOI: [10.5281/zenodo.21527348](https://doi.org/10.5281/zenodo.21527348)

四个子库已按 `source_database` 拆分，各自目录内含 `foods.csv`、`food_nutrients.csv` 与
`SOURCE.md`（原始许可与署名要求）。

| 子库 | 国家 / 发布机构 | 食物数 | 营养值行数 | 原始许可 |
| --- | --- | --- | --- | --- |
| USDA | 美国 · USDA ARS FoodData Central | 13,658 | 1,010,670 | 公有领域（美国政府作品） |
| CoFID | 英国 · OHID（原 PHE） | 2,886 | 95,549 | Open Government Licence v3.0 |
| Ciqual | 法国 · ANSES | 3,442 | 103,283 | Licence Ouverte 2.0 (Etalab) |
| AUSNUT | 澳大利亚新西兰 · FSANZ | 3,735 | 134,460 | CC BY 3.0 AU |

合计 23,721 条食物、1,343,962 行营养值。数据粒度为每 100 g 可食部；营养素名称与单位
已由上游 Food Info 统一，未保留各库原始营养素 ID。

**署名要求**：各库 `SOURCE.md` 中的 Required attribution 条款必须随数据一并保留。
三方数据（CoFID / Ciqual / AUSNUT）的使用还受各自许可约束。

---

## 目录结构

```
FIHD/
├── Food Info Harmonized Dataset/
│   ├── README.md, DATA_DICTIONARY.md        上游文档
│   ├── food-info-harmonized-composition-v1.zip   原始下载包（校验用）
│   ├── USDA/                                已翻译
│   │   ├── foods.csv, food_nutrients.csv, SOURCE.md   原始数据（未改动）
│   │   └── translation/
│   │       ├── data/                        术语层（食物 / 营养素 / 单位）
│   │       │   ├── terminology_food.tsv            925 条
│   │       │   ├── terminology_nutrient.tsv        251 条
│   │       │   ├── terminology_unit.tsv            8 条
│   │       │   └── duplicate_names.csv             重复名明细
│   │       ├── chunks/                      分块文件
│   │       │   ├── MANIFEST.tsv                    块清单（行数 / ID 区间）
│   │       │   ├── foods_001.tsv … foods_028.tsv   待译原文（id + 名称）
│   │       │   └── foods_001.zh.tsv … 028.zh.tsv   译文（4 列 + 质量级）
│   │       ├── foods_zh.csv                 合并产物：食物表（13,658 行）
│   │       ├── food_nutrients_zh.csv        合并产物：营养表（1,010,670 行）
│   │       ├── DELIVERY_REPORT.md           交付报告
│   │       ├── REVIEW_LISTS.md              复核清单（重复名三类 + Q3）
│   │       ├── PLAN.md, DESIGN.md           设计与实施计划
│   │       ├── chunk_foods.py               切块
│   │       ├── merge_translations.py        合并
│   │       ├── gen_review_lists.py          复核清单生成
│   │       └── test_merge_output.py         不变量测试（19 项）
│   ├── CoFID/ Ciqual/ AUSNUT/               待翻译（结构同 USDA，尚无 translation/）
│   └── GB/                                  食品安全国家标准提取与对照（另一任务）
├── .workbuddy/
│   ├── skills/food-db-translation/          本次沉淀的可复用技能
│   └── memory/                              工作日志
└── food-db-translation.zip                  技能分发包
```

---

## USDA 交付内容

| 文件 | 内容 | 规模 |
| --- | --- | --- |
| `foods_zh.csv` | 中文名 + 英文原名 + 质量级 + 备注 + 原始元数据 | 13,658 行 / 2.1 MB |
| `food_nutrients_zh.csv` | 中文营养素名 + 中文单位 + 英文原名 + 原数值 | 1,010,670 行 / 54 MB |

列结构：

```
foods_zh.csv
  food_id, food_name_zh, food_name_en, quality_grade, note,
  source_database, countries, name_language, food_category_id, nutrient_count, publication_date

food_nutrients_zh.csv
  food_id, nutrient_name_zh, nutrient_name_en, unit, unit_zh, amount_per_100g
```

未改动字段：`food_id`、`amount_per_100g`、`publication_date`、`food_category_id`、
`nutrient_count`、`source_database`、`countries`、`name_language`、`unit`。

质量分布：Q1 11,883（87.0%）、Q2 1,749（12.8%）、Q3 26（0.19%）。

---

## 复现

```bash
cd "Food Info Harmonized Dataset/USDA/translation"

python merge_translations.py                # 合并 28 块 → 两份中文 CSV
python gen_review_lists.py                  # 生成复核清单
python -m pytest test_merge_output.py -q    # 19 项不变量校验
```

不变量测试逐行比对 1,010,670 行数值与全部元数据列，依赖 pytest：

```bash
python -m pip install pytest
```

---

## 翻译方法

术语层锁定 → 切块（500 条/块）→ 子 agent 逐块翻译（每块主 agent 独立校验）→ 合并 →
重复名三分类复核 → 不变量测试。方法论与 20 条踩坑记录已沉淀为技能
`food-db-translation`（`.workbuddy/skills/food-db-translation/`），
含可复用脚本：切块、块校验、合并、重复名分类，以及 worker 提示词模板。

---

## 后续工作

1. 翻译 CoFID / Ciqual / AUSNUT：营养素与单位术语层可原样复用，食物术语层需按新语料扩充。
2. USDA 可选精修：A 类术语碰撞中 20 组建议区分（见 `REVIEW_LISTS.md`）；
   26 条 Q3 条目定向精修。
3. 源数据拼写缺陷 2 处（`Bluberries`、`Turrnip greens`）已在备注标注，未改动源文件。
