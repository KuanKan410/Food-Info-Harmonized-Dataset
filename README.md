# FIHD — 食品成分数据库中文翻译

把多国食品成分数据库（USDA / CoFID / Ciqual / AUSNUT）的英文食物名、营养素名与单位
翻译为简体中文，并保留原始 ID、数值与日期的逐字节完整性。

当前状态：**USDA、AUSNUT 已完成并交付**，CoFID / Ciqual 待译（术语层可直接复用）。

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
│   ├── AUSNUT/                              已翻译
│   │   ├── foods.csv, food_nutrients.csv, SOURCE.md   原始数据（未改动）
│   │   └── translation/
│   │       ├── data/                        术语层 878 / 36 / 4 条 + 跨块分歧清单
│   │       ├── chunks/                      8 块（7×500 + 235）+ MANIFEST
│   │       ├── foods_zh.csv                 合并产物：食物表（3,735 行）
│   │       ├── food_nutrients_zh.csv        合并产物：营养表（134,460 行）
│   │       ├── DELIVERY_REPORT.md, REVIEW_LISTS.md, PLAN.md, DESIGN.md
│   │       ├── build_terminology.py         术语层重建
│   │       ├── chunk_foods.py               切块
│   │       ├── check_cross_chunk.py         跨块短语级一致性审计
│   │       ├── verify_chunks.py             逐块结构校验
│   │       ├── merge_translations.py        合并
│   │       ├── gen_review_lists.py          复核清单生成
│   │       └── test_merge_output.py         不变量测试（19 项）
│   ├── CoFID/ Ciqual/                       待翻译（结构同上，尚无 translation/）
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

## AUSNUT 交付内容

| 文件 | 内容 | 规模 |
| --- | --- | --- |
| `foods_zh.csv` | 中文名 + 英文原名 + 质量级 + 备注 + 原始元数据 | 3,735 行 / 475 KB |
| `food_nutrients_zh.csv` | 中文营养素名 + 中文单位 + 英文原名 + 原数值 | 134,460 行 / 7.2 MB |

列结构与 USDA 完全一致。质量分布：Q1 3,518（94.2%）、Q2 217（5.8%）、Q3 0。
重复译名 0 组；36 营养素与 4 单位覆盖率 100%；19 项不变量测试全绿。
术语层 878 条中，食物层按澳洲语料独立扩充，营养素层 35/36、单位层 4/4 继承 USDA 译法。

---

## 一致性校验与实际修正记录

### 三层校验

| 层级 | 工具 | 检出对象 |
| --- | --- | --- |
| 逐块结构 | `verify_chunks.py` | 行数、ID 顺序、4 列、空译文、质量级、BOM/CRLF、中文名内半角逗号 |
| 跨块短语 | `check_cross_chunk.py` | 按逗号对齐源/译段落，发现「同一英文短语在不同块译成不同中文」——逐块校验的盲区 |
| 交付前全库 | `gen_review_lists.py` + 头部词扫描 + SHA-256 | 重复译名三类、源头部词与中文首段错配、源文件是否被改动 |

AUSNUT 跨块审计检查 9,918 对段落，剩余 83 组分歧全部为语境依赖
（`rice` 米饭/米、`chicken` 鸡肉/鸡蛋、`sparkling` 起泡/气泡等），完整食物名层面 0 组不一致。

### 跨库一致性

- 同一英文概念固定一个中文串；新规则必须在下一块派发前冻结，并回溯重刷已完成的块。
- AUSNUT 的 36 个营养素名中 35 个、4 个单位全部沿用 USDA 译法；唯一新增
  `Sugars, added` → 添加糖（GB 28050-2025 区分「糖」与「添加糖」）。
- 有意保留的跨库差异：`Biscuit` 在 USDA（美式）译为「比司吉」，在 AUSNUT（英联邦体系）
  译为「饼干」；`Capsicum` 甜椒、`Choko` 佛手瓜、`Cordial` 糖浆饮料等澳洲词义另行冻结，
  不可混用。

### 已修正的实际问题

| 库 | 问题 | 修正 | 行数 |
| --- | --- | --- | --- |
| USDA | `Cracker chips` 跨块漂移为「咸味饼干片」（与其余 140 条 cracker 译法不一致） | 已识别并建议改为「饼干片」，**尚未修改** | 1 |
| USDA | 源拼写 `Bluberries`、`Turrnip greens` | 按正确语义翻译，原拼写记入 `note`，源文件未改 | 2 |
| AUSNUT | `scotch fillet` 误译「苏格兰菲力」（中文「菲力」指 tenderloin） | 肋眼（肉眼），并冻结澳式肉品分割术语 | 2 |
| AUSNUT | `full strength` 块间「全强度 / 全浓度」漂移 | 统一「全浓度（酒精度…）」 | 4 |
| AUSNUT | `hemp` 系列「大麻籽 / 火麻籽」混用 | 统一火麻、火麻籽、配火麻 | 6 |
| AUSNUT | `made from dry mix`、`added meat` 多译法混用 | 统一「用干粉混合物制作」「添加肉」 | 5 |
| AUSNUT | `Ostrich, meat, cooked` 误译「鸸鹋肉」（鸵鸟≠鸸鹋） | 鸵鸟肉，熟的 | 1 |
| AUSNUT | `Wine, white, de-alcoholised` 误译「茶，红茶，脱醇」 | 葡萄酒，白，脱醇 | 1 |
| AUSNUT | `rice bran` 误登记为「米糠油」（实为米糠） | 术语表改为「米糠」，油脂条目另作「米糠油」 | — |

AUSNUT 共回溯修正 19 行。另有两次由下游证据纠正主 agent 判断
（`scotch fillet`、`rice bran`）及一次纠正派发指令（蛋类 `whole` 依磁盘既有译法作「整只」），
处理原则一律为：**以磁盘产出与源数据为准，不以其上游的指令或推测为准**。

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

AUSNUT 复现（额外包含术语层重建与跨块审计）：

```bash
cd "Food Info Harmonized Dataset/AUSNUT/translation"

python build_terminology.py            # 重建冻结术语层并校验覆盖率
python chunk_foods.py                  # 3,735 条 → 8 块 + MANIFEST
python verify_chunks.py                # 逐块结构校验
python check_cross_chunk.py            # 跨块短语级一致性审计
python merge_translations.py           # 合并为两份中文 CSV
python gen_review_lists.py             # 重复名分类
python -m pytest test_merge_output.py -q   # 19 项不变量校验
```

---

## 翻译方法

术语层锁定 → 切块（500 条/块）→ 子 agent 逐块翻译（每块主 agent 独立校验）→ 合并 →
重复名三分类复核 → 跨块短语审计 → 不变量测试。方法论与 20 条踩坑记录已沉淀为技能
`food-db-translation`（`.workbuddy/skills/food-db-translation/`），
含可复用脚本：切块、块校验、合并、重复名分类，以及 worker 提示词模板。
AUSNUT 交付另沉淀了跨块短语审计（`check_cross_chunk.py`）与合并后头部词扫描
（`check_head_words.py`），已纳入 `food-db-translation` 技能与分发包，可移植到其他库使用。

---

## 后续工作

1. 翻译 CoFID / Ciqual：营养素与单位术语层可原样复用，食物术语层需按新语料扩充。
2. 若四库需要合并检索，先统一语境依赖的分歧口径（USDA 的 A 类碰撞 20 组、
   AUSNUT 的 83 组短语分歧，分别见各库 `REVIEW_LISTS.md` 与 `data/cross_chunk_divergences.tsv`）。
3. USDA 可选精修：26 条 Q3 条目定向精修；源拼写缺陷 2 处
   （`Bluberries`、`Turrnip greens`）已备注标注，未改动源文件。
