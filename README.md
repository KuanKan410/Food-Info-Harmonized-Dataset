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
│   │       ├── data/                        术语层（食物 / 营养素 / 单位）+ 修复规则表
│   │       │   ├── terminology_food.tsv            994 条
│   │       │   ├── terminology_nutrient.tsv        251 条
│   │       │   ├── terminology_unit.tsv            8 条
│   │       │   ├── duplicate_names.csv             重复名明细
│   │       │   ├── fix_audit.tsv / fix_dups*.tsv   审查修复规则表（+ 同名 _log.tsv）
│   │       │   └── cross_chunk_/head_word_divergences.tsv   暂缓项明细
│   │       ├── chunks/                      分块文件
│   │       │   ├── MANIFEST.tsv                    块清单（行数 / ID 区间）
│   │       │   ├── foods_001.tsv … foods_028.tsv   待译原文（id + 名称）
│   │       │   └── foods_001.zh.tsv … 028.zh.tsv   译文（4 列 + 质量级）
│   │       ├── foods_zh.csv                 合并产物：食物表（13,658 行）
│   │       ├── food_nutrients_zh.csv        合并产物：营养表（1,010,670 行）
│   │       ├── DELIVERY_REPORT.md           交付报告
│   │       ├── FIX_SUMMARY.md               修复批次 / 门禁 / 暂缓项一页总结
│   │       ├── REVIEW_LISTS.md              复核清单（重复名三类 + Q3）
│   │       ├── PLAN.md, DESIGN.md           设计与实施计划
│   │       ├── chunk_foods.py               切块
│   │       ├── merge_translations.py        合并
│   │       ├── apply_fixes.py               规则表 → chunk 补丁（支持 --dry-run）
│   │       ├── backport_to_chunks.py        把历史直接改动回灌到 chunk
│   │       ├── verify_reproducible.py       门禁：交付物可由 chunk 逐字节重建
│   │       ├── verify_fix.py                修复后 16 项校验
│   │       ├── check_same_en.py             门禁：同名多译必须为 0
│   │       ├── check_cross_chunk.py         跨块短语级一致性审计
│   │       ├── check_head_words.py          合并后头部词扫描
│   │       ├── gen_review_lists.py          复核清单生成
│   │       ├── run_tests.py                 不变量测试运行器（pytest shim）
│   │       └── test_merge_output.py         不变量测试（19 项）
│   ├── AUSNUT/                              已翻译
│   │   ├── foods.csv, food_nutrients.csv, SOURCE.md   原始数据（未改动）
│   │   └── translation/
│   │       ├── data/                        术语层 884 / 36 / 4 条 + 跨块分歧 + 修复规则表
│   │       ├── chunks/                      8 块（7×500 + 235）+ MANIFEST
│   │       ├── foods_zh.csv                 合并产物：食物表（3,735 行）
│   │       ├── food_nutrients_zh.csv        合并产物：营养表（134,460 行）
│   │       ├── DELIVERY_REPORT.md, REVIEW_LISTS.md, PLAN.md, DESIGN.md
│   │       ├── build_terminology.py         术语层重建
│   │       ├── chunk_foods.py               切块
│   │       ├── apply_fixes.py               规则表 → chunk 补丁（支持 --dry-run）
│   │       ├── verify_reproducible.py       门禁：交付物可由 chunk 逐字节重建
│   │       ├── check_cross_chunk.py         跨块短语级一致性审计
│   │       ├── check_head_words.py          合并后头部词扫描
│   │       ├── verify_chunks.py             逐块结构校验
│   │       ├── merge_translations.py        合并
│   │       ├── gen_review_lists.py          复核清单生成
│   │       ├── run_tests.py                 不变量测试运行器（pytest shim）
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

质量分布：Q1 11,883（87.0%）、Q2 1,775（13.0%）、Q3 0（26 条已精修为 Q2）。

USDA 的 28 块中有 7 块（019 / 021 / 022 / 024 / 025 / 026 / 028）不是子 agent 直接产出，
而是由 `make_chunk_019.py`、`make_chunk_021.py`、`make_chunk_022.py`、
`build_024.py`、`build_025.py`、`build_026.py`、`build_028.py` 依据冻结术语层规则装配；
其余 21 块为子 agent 语义翻译。两者都写入 `chunks/*.zh.tsv`，是译文的唯一真源。

---

## AUSNUT 交付内容

| 文件 | 内容 | 规模 |
| --- | --- | --- |
| `foods_zh.csv` | 中文名 + 英文原名 + 质量级 + 备注 + 原始元数据 | 3,735 行 / 475 KB |
| `food_nutrients_zh.csv` | 中文营养素名 + 中文单位 + 英文原名 + 原数值 | 134,460 行 / 7.2 MB |

列结构与 USDA 完全一致。质量分布：Q1 3,518（94.2%）、Q2 217（5.8%）、Q3 0。
重复译名 0 组；36 营养素与 4 单位覆盖率 100%；19 项不变量测试全绿。
术语层 884 条中，食物层按澳洲语料独立扩充，营养素层 35/36、单位层 4/4 继承 USDA 译法。

---

## 一致性校验与实际修正记录

### 三层校验

| 层级 | 工具 | 检出对象 |
| --- | --- | --- |
| 逐块结构 | `verify_chunks.py` | 行数、ID 顺序、4 列、空译文、质量级、BOM/CRLF、中文名内半角逗号 |
| 跨块短语 | `check_cross_chunk.py` | 按逗号对齐源/译段落，发现「同一英文短语在不同块译成不同中文」——逐块校验的盲区 |
| 交付前全库 | `gen_review_lists.py` + `check_head_words.py` + SHA-256 | 重复译名三类、源头部词与中文首段错配、源文件是否被改动 |
| 交付后门禁 | `verify_reproducible.py` + `check_same_en.py` | 交付物能否由 chunk 逐字节重建；同名多译是否归零 |

AUSNUT 跨块审计检查 9,927 对段落，剩余 54 组分歧（`rice` 米饭/米/大米、`chicken` 鸡肉/鸡蛋、
`sparkling` 起泡/气泡等语境依赖项），完整食物名层面 0 组不一致。
USDA 同名多译 71 组已归零，剩余 400 组跨块片段分歧与 88 组首词分歧逐条落盘待四库合并时统一。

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
| USDA | `Cracker chips` 跨块漂移为「咸味饼干片」（与其余 140 条 cracker 译法不一致） | 改为「饼干片」 | 1 |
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

### 交付后审查修复（2026-12-13）

两库交付后做了深度审查，所有修正**一律经 `apply_fixes.py` 写入 chunk 再重新合并**，
不直接改交付 CSV；修正后 `verify_reproducible.py` 2/2 通过。

| 库 | 批次 | 规则表 | 行数 | 要点 |
| --- | --- | --- | --- | --- |
| USDA | 深度审查：误译与未译 | `data/fix_audit.tsv`（75 条） | 397 | 物种/菜品错译 176、未译残留 157、术语统一 53、部位错译 11 |
| USDA | 同名多译统一 | `data/fix_dups.tsv`（93 条） | 123 | 71 组同名不同译 → 0 组；按语料主词频定写法 |
| USDA | Egg, white 系列补齐 | `data/fix_dups2.tsv`（1 条） | 4 | 统一「蛋清」 |
| AUSNUT | 术语纠错 | `data/fix_audit.tsv`（7 条） | 17 | Tart / Crumble / Squash / Rissole / Spirit / Currant / Pretzel |
| AUSNUT | 短语漂移统一 | `data/fix_drift.tsv`（9 条） | 12 | 此前误判为「语境依赖」的 9 组实为漂移 |
| AUSNUT | 漏译/误译复核：术语回刷 + 误译 | `data/fix_audit2.tsv`（35 条） | 35 | 漏译 0 处；`dairy` 乳制→乳制品 10 行、Silverbeet / Sugar snap pea / Watercress 回刷、未烹制米「米饭→大米」等 |
| AUSNUT | 漏译/误译复核：短语漂移 | `data/fix_drift2.tsv`（33 条） | 33 | 26 组同概念多写法按语料多数统一（schnitzel、stir-fry strips、canned in water 等） |

术语层同步修正（否则重新翻译会回归）：USDA `make_food_terms.py` 新增 69 条审查锁定条目并
修正 `junior` / `egg white` / `scallop`，925 → 994 条；AUSNUT 修正 7 条并新增 1 条短语，
878 → 879 条；第二批复核再修正 3 条（Watercress / mochi / protein increased）并新增零件
`_terms_extra9.tsv` 5 条，879 → 884 条。

门禁现状（两库均通过）：`verify_reproducible.py` 2/2、`run_tests.py` 19/19、
USDA `verify_fix.py` 16/16、USDA `check_same_en.py` 0 组同名多译、
`merge_translations.py` problems=0。

---

## 复现

```bash
cd "Food Info Harmonized Dataset/USDA/translation"

python merge_translations.py            # 合并 28 块 → 两份中文 CSV
python verify_reproducible.py           # 门禁：交付物必须能由 chunk 逐字节重建
python verify_fix.py                    # 16 项修复后校验
python check_same_en.py                 # 门禁：同名多译必须为 0
python gen_review_lists.py              # 生成复核清单
python check_cross_chunk.py             # 跨块片段分歧明细
python check_head_words.py              # 首词分歧明细
python run_tests.py                     # 19 项不变量校验（pytest shim）
```

不变量测试逐行比对 1,010,670 行数值与全部元数据列。若环境装有 pytest，可直接
`python -m pytest test_merge_output.py -q`；否则用仓库自带的 `run_tests.py`（不依赖 pytest）。

AUSNUT 复现（额外包含术语层重建与跨块审计）：

```bash
cd "Food Info Harmonized Dataset/AUSNUT/translation"

python build_terminology.py            # 重建冻结术语层并校验覆盖率
python chunk_foods.py                  # 3,735 条 → 8 块 + MANIFEST
python verify_chunks.py                # 逐块结构校验
python check_cross_chunk.py            # 跨块短语级一致性审计
python merge_translations.py           # 合并为两份中文 CSV
python verify_reproducible.py          # 门禁：交付物必须能由 chunk 逐字节重建
python check_head_words.py             # 合并后头部词扫描
python gen_review_lists.py             # 重复名分类
python run_tests.py                    # 19 项不变量校验（pytest shim）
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
2. 若四库需要合并检索，先统一语境依赖的分歧口径：USDA 的 400 组跨块片段分歧、88 组首词分歧
   （`data/cross_chunk_divergences.tsv`、`data/head_word_divergences.tsv`）与 AUSNUT 的 54 组
   短语分歧；`reduced fat` 的「低脂 100 / 减脂 18」与 `Egg white` / `Egg, white` 的
   「蛋白 18 / 蛋清 12」拼写相关差异也需先定口径。
3. 源拼写缺陷 2 处（`Bluberries`、`Turrnip greens`）已备注标注，未改动源文件；
   USDA 1,613 行含拉丁字母的品牌/专名保留原样（其中 9 行完全无汉字），建议合并前确认检索策略。
