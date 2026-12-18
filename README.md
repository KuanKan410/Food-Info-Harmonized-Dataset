# 开放食物成分数据集 · 中文版

本仓库汇总了七个公开来源的食物成分参考数据，并将食物名称与营养素词表统一翻译为简体中文。

- **FIHD v1 四国子集**：取自 *Food Info Harmonized Food Composition Dataset (v1)*
  （DOI: [10.5281/zenodo.21527348](https://doi.org/10.5281/zenodo.21527348)）中的
  USDA（美国）、AUSNUT（澳大利亚）、Ciqual（法国）、CoFID（英国）四个官方数据库子集，
  沿用其统一 schema 与营养素词汇。
- **日本食品標準成分表（八訂）**：文部科学省 2020 年版（八訂）増補 2023 年，本表并按食品番号
  并入氨基酸、脂肪酸、炭水化物等 5 张分表。
- **韩国国家标准食品成分 DB 10.4**：농촌진흥청（RDA）《국가표준식품성분 DB 10.4》，
  收录 131 个营养列（含食盐当量，排除废弃率）。
- **Swiss Food Composition Database 7.1**：瑞士联邦食品安全与兽医局（Federal Food Safety
  and Veterinary Office, FSVO）《Swiss Food Composition Database V 7.1（01.07.2026）》，
  英文工作簿，收录 Generic Foods 1,216 条与 Branded foods 30 条（26 条矿泉水、4 条酒精饮料），
  共 1,246 条、45 个营养列。

七个来源统一整理为相同的 `foods.csv` + `food_nutrients.csv` 长表 schema（每 100 g 可食部），
并在各库 `translation/` 下提供简体中文翻译、`quality_grade` 质量分级与 `note` 复核注释；
共计 **30,871 条食物名、1,959,710 行营养值**。各库仍保留其原始数据与许可条款，具体来源与署名见
各库 `SOURCE.md`、`LICENSE` 及根目录 `NOTICE`。

> **翻译说明：** 本仓库的食物名与营养素中文翻译主要由 AI（大语言模型）生成，并经过脚本校验与人工抽查复核；翻译仍可能存在不准确或待核定之处，使用前请结合原始数据库及 `SOURCE.md` 核对。

## 翻译状态

| 数据库 | 国家 | 食物数 | 翻译后 | 质量分布 | 状态 |
|---|---|---|---|---|---|
| USDA | 美国 | 13,658 | 13,658 | Q1=87.0% / Q2=13.0% / Q3=0% | ✅ 完成 |
| AUSNUT | 澳大利亚 | 3,735 | 3,735 | Q1=94.2% / Q2=5.8% / Q3=0% | ✅ 完成 |
| Ciqual | 法国 | 3,442 | 3,442 | Q1=63.0% / Q2=37.0% / Q3=0% | ✅ 完成 |
| CoFID | 英国 | 2,886 | 2,886 | Q1=93.3% / Q2=6.7% / Q3=0% | ✅ 完成 |
| 日本食品標準成分表（八訂） | 日本 | 2,538 | 2,538 | Q1=98.5% / Q2=1.5% / Q3=0% | ✅ 完成 |
| 국가표준식품성분표（10.4） | 韩国 | 3,366 | 3,366 | Q1=79.5% / Q2=20.5% / Q3=0% | ✅ 完成 |
| SwissFoodCompositionDatabase（7.1） | 瑞士 | 1,246 | 1,246 | Q1=90.8% / Q2=9.2% / Q3=0% | ✅ 完成 |

合计已翻译 30,871 条食物名，1,959,710 行营养值。
日本库 `foods.csv` 的 `food_category_id`、`publication_date` 留空；`nutrient_count` 已按 `food_nutrients.csv` 回填（20–151，均值 99.83）。韩国库 `foods.csv` 的 `food_category_id`、`publication_date` 留空；`nutrient_count` 已按 `food_nutrients.csv` 回填（6–131，均值 91.44）。瑞士库 `foods.csv` 的 `food_category_id` 留空、`publication_date` 为 `2026-07-01`；`nutrient_count` 已按 `food_nutrients.csv` 回填（8–45，均值 43.82）。

## 目录结构

```
/
├── README.md              本文件
├── DATA_DICTIONARY.md     字段说明
├── NOTICE                 法律声明与许可汇总
├── dataset_registry.csv   数据集代码/ISO 数字码注册表
├── food_id_map.csv        旧整数 food_id → 新字符串 food_id 映射
├── USDA/
│   ├── LICENSE            Public Domain（美国政府作品）
│   ├── SOURCE.md          来源与署名
│   ├── foods.csv          原始数据
│   ├── food_nutrients.csv 原始数据
│   └── translation/
│       ├── foods_zh.csv   中文翻译（13,658 行）
│       ├── food_nutrients_zh.csv 中文翻译（1,010,670 行）
│       └── Q2_Q3_REVIEW.csv Q2/Q3 复核清单（Q2 1,775 / Q3 0 条）
├── AUSNUT/
│   ├── LICENSE            CC-BY 3.0 AU
│   ├── SOURCE.md
│   ├── foods.csv
│   ├── food_nutrients.csv
│   └── translation/
│       ├── foods_zh.csv   中文翻译（3,735 行）
│       ├── food_nutrients_zh.csv 中文翻译（134,460 行）
│       └── Q2_Q3_REVIEW.csv Q2/Q3 复核清单（Q2 217 / Q3 0 条）
├── Ciqual/
│   ├── LICENSE            Licence Ouverte 2.0
│   ├── SOURCE.md
│   ├── foods.csv
│   ├── food_nutrients.csv
│   └── translation/
│       ├── foods_zh.csv   中文翻译（3,442 行）
│       ├── food_nutrients_zh.csv 中文翻译（103,283 行）
│       └── Q2_Q3_REVIEW.csv Q2/Q3 复核清单（Q2 1,274 / Q3 0 条）
├── CoFID/
│   ├── LICENSE            Open Government Licence v3.0
│   ├── SOURCE.md
│   ├── foods.csv
│   ├── food_nutrients.csv
│   └── translation/
│       ├── foods_zh.csv   中文翻译（2,886 行）
│       ├── food_nutrients_zh.csv 中文翻译（95,549 行）
│       └── Q2_Q3_REVIEW.csv Q2/Q3 复核清单（Q2 193 / Q3 0 条）
├── 日本食品標準成分表（八訂）/
│   ├── LICENSE            政府標準利用規約（第2.0版）
│   ├── SOURCE.md          来源与署名
│   ├── foods.csv          原始数据
│   ├── food_nutrients.csv 原始数据（本表 + 5 张成分表）
│   └── translation/
│       ├── foods_zh.csv   中文翻译（2,538 行）
│       ├── food_nutrients_zh.csv 中文翻译（253,360 行）
│       └── Q2_Q3_REVIEW.csv Q2/Q3 复核清单（Q2 38 / Q3 0 条）
├── 국가표준식품성분표（10.4）/
│   ├── LICENSE            공공누리 제1유형（KOGL Type 1）
│   ├── SOURCE.md          来源与署名
│   ├── foods.csv          原始数据
│   ├── food_nutrients.csv 原始数据（131 个营养列）
│   └── translation/
│       ├── foods_zh.csv   中文翻译（3,366 行）
│       ├── food_nutrients_zh.csv 中文翻译（307,785 行）
│       └── Q2_Q3_REVIEW.csv Q2/Q3 复核清单（Q2 691 / Q3 0 条）
├── SwissFoodCompositionDatabase（7.1）/
│   ├── LICENSE            FSVO terms_by（Open use. Must provide the source）
│   ├── SOURCE.md          来源与署名
│   ├── foods.csv          原始数据
│   ├── food_nutrients.csv 原始数据（45 个营养列）
│   └── translation/
│       ├── foods_zh.csv   中文翻译（1,246 行）
│       ├── food_nutrients_zh.csv 中文翻译（54,603 行）
│       └── Q2_Q3_REVIEW.csv Q2/Q3 复核清单（Q2 115 / Q3 0 条）
└── GB/                    食品安全国家标准 PDF 参考文档
```

## food_id 规则

`food_id` 为字符串主键，格式为 `<ISO 3166-1 三位数字码>-<数据集代码>-<源内 ID>`：
`840-USDA-<源ID>`、`036-AUSNUT-<源ID>`、`250-CIQUAL-<源ID>`、`826-COFID-<源ID>`、
`392-MEXT-<食品番号>`、`410-RDA-<DB10.4 색인>`；现行瑞士库为
`756-FSVO-G<ID>`（Generic）/ `756-FSVO-B<ID>`（Branded）。数据集代码注册表见
`dataset_registry.csv`；旧整数 `food_id` 到新字符串 `food_id` 的迁移映射见
`food_id_map.csv`（仅覆盖原先使用旧整数 ID 的六个库 29,625 行，瑞士库自创建起即使用字符串 ID，不在此映射中）。

## 翻译方法

术语层锁定 → 切块（500 条/块）→ 子 agent 逐块翻译 → 合并 → 重复名三分类复核 →
跨块短语审计 → 不变量测试。翻译仅改动 `food_name_zh`、`nutrient_name_zh`、`unit_zh`
及 `quality_grade`/`note` 列，`food_id`、`amount_per_100g` 等元数据逐字节保留。

日本食品標準成分表（八訂）沿用同样流程完成食物名翻译：2,538 条按 6 块（每块 423 条）切块翻译后合并；
`food_id` 规则为 `392-MEXT-<食品番号>`（`source_database=MEXT (Japan)`、`countries=JP`、`name_language=ja`）；
跨块短语审计已检查「生 / ゆで / 焼き」等状态词译法（主译法分别为 生的 / 水煮 / 烤制）。
Q2 43 条复核：5 条有可靠中文规范名的物种条目（两型豆×2、怒平鲉、羽鼬䲁、银鰤鲳）提升为 Q1，其余 38 条保持 Q2（含 11 条暂无通行中文名、保留原文或采用描述性译法的日本地方食品，以及 3 条原表含 `カラダ` 的疑似笔误条目）；明细见本地审计文件（不入库，`.gitignore`）。
营养素表以源表 `表全体` 的 53 个营养成分列为基线（不含 `REFUSE`；43 个映射到 FIHD 既有词汇、10 个为 JP 新增词汇），并按食品番号并入 5 张每 100 g 基准的分表（`_04` 氨基酸第1表、`_09` 脂肪酸第1表、`_13` 炭水化物本表、`_14` 食物繊維別表1、`_15` 有機酸別表2），最终 253,360 行、171 个 (营养素, 单位) 组合（119 个使用四库共享词名、52 个 JP 独有：22 个已确认、30 个暂定）；`_05`–`_07`（按 g 基准氮/蛋白质）与 `_10`–`_11`（按 100 g 脂肪酸 / 1 g 脂质基准）因基准不同未并入。括号推定值保留数值、`Tr` 按 0、`-` / `*` 记为缺失；`_14` 的 `FIBTG` 与主表 `Fiber, total dietary` 有 184/1451 个食物数值不同，保留主表值；详见 `translation/audit/qa_report.md` §9。
已修订 3 组译名同名冲突：猪/羊「ロース」统一译「外脊」（与「ヒレ」里脊区分），にんじん「根 皮」译「根皮」（与「皮つき」带皮区分）；修订后 `food_name_zh` 无同名冲突。

韩国食品标准成分表（10.4）沿用同一流程：3,366 条按 7 块（481×6 + 480）串行翻译后合并；`food_id` 规则为 `410-RDA-<DB10.4 색인>`（`source_database=RDA (Korea)`、`countries=KR`、`name_language=ko`）；术语锁定「생것→生的、말린것→干制、삶은것→水煮、데친것→焯水、구운것→烤制、찐것→蒸制、볶은것→炒制、튀긴것→油炸」及 등심→外脊 / 안심→里脊 等部位词，跨块短语审计一致；Q2 691 条复核全部维持 Q2（韩国品种名、肉类细分部位、无通行中文名的鱼类与地方食品等保留原文并附依据）；合并后 `food_name_zh` 同名冲突 0。营养素表基于主表 `국가표준식품성분 Database 10.4` 的 131 个营养列（列 5–135，`폐기율` 列 136 排除；`식염상당량` 列为 `Salt equivalent||G`），映射到共享词表：114 对共享、7 对复用 JP-only、10 对 KR-only（5 confirmed / 5 provisional），共 307,785 行、131 个 (营养素, 单位) 组合；括号推定值保留数值、`Tr`/`(Tr)` 按 0、`-` 缺失不输出、`(6,229)` 千分位去逗号、浮点噪声规范化；氨基酸与个别脂肪酸按 `mg→g`（÷1000）精确换算，单位仅用 G/MG/UG/KCAL；`nutrient_count` 已回填（6–131，均值 91.44）。

瑞士食品成分数据库（7.1）沿用同一流程并基于英文工作簿：1,246 条按 3 块（416 + 415 + 415）翻译后合并，覆盖 Generic Foods（1,216 条）与 Branded foods（30 条：26 条矿泉水、4 条酒精饮料）；`food_id` 规则为 `756-FSVO-G<ID>`（Generic）/ `756-FSVO-B<ID>`（Branded）（`source_database=FSVO (Switzerland)`、`countries=CH`、`name_language=en`、`publication_date=2026-07-01`、`food_category_id` 留空）；术语锁定「raw→生的、steamed→蒸制、baked→烘焙、roasted→烤制、fried→油炸」等状态词，Branded 品牌名保留原文或通行音译并记 Q2；合并后 `food_name_zh` 同名冲突 0。Q2 复核从初始 139 条（Q3 0）中提升 25 条至 Q1（24 条 `promote_Q1` + 1 条 `fix_translation_promote_Q1`）、改译 6 条（含升 Q1 的 G1053），另统一 1 条 Q1→Q2（Nutella），最终 Q1=1,131 / Q2=115 / Q3=0；明细见本地审计文件（不入库，`.gitignore`）。营养素表基于工作簿 45 个营养列（源列 8–140，每列后附 `Derivation of value`/`Source`），映射为 45 个 (营养素, 单位) 对：39 个共享四库词、4 个复用 JP-only（`Carbohydrate, available, by difference||G`、`Salt equivalent||G`、`Carotene, beta equivalent||UG`、`Niacin equivalent||MG`）、2 个 CH-only 新词（`Chloride||MG` 氯（Cl）为 confirmed、`Vitamin A, RE||UG` 维生素A（视黄醇当量 RE）为 provisional，待上游统一）；共 54,603 行（Generic 53,575 + Branded 1,028），按每 100 g 可食部；`tr.` 与 `<x` 记 `0`（486 + 453 个单元格）、`n.d.`/空/`-` 缺失不输出（1,467 个单元格）、浮点噪声与科学计数法规范化（如 `74.099999999999994`→`74.1`）；按 FIHD 原 schema 不增加 `Derivation`/`Source` 列，估算与计算值（`Estimation` 7,983、`Automated calculation` 9,334、`Calculation on the basis of ingredients` 21,338、`-` 15,948）均保留数值不丢弃；仅 ID 1539（`756-FSVO-G1539`）的 `Matrix unit` 为空，按 100 g 可食部处理，不做 Density/ml 换算；`nutrient_count` 已回填（8–45，均值 43.82；Generic 8–45 均值 44.06，Branded 10–41 均值 34.27）。

## Q2 / Q3 复核清单

每个库的 `translation/Q2_Q3_REVIEW.csv` 列出该库所有 `Q2` 与 `Q3` 级别的食物名条目，字段为：
`food_id, source_database, name_language, food_name_original, food_name_zh, quality_grade, note`
（现行翻译 = `food_name_zh`，原名 = `food_name_original`，注释 = `note`；UTF-8 BOM + CRLF）。
当前所有库的 Q3 均为 0，因此清单实际只包含 Q2 条目；Q2 合计 4,303 条。

| 数据库 | Q1 | Q2 | Q3 | 清单文件 |
|---|---:|---:|---:|---|
| USDA | 11,883 | 1,775 | 0 | [USDA/translation/Q2_Q3_REVIEW.csv](USDA/translation/Q2_Q3_REVIEW.csv) |
| AUSNUT | 3,518 | 217 | 0 | [AUSNUT/translation/Q2_Q3_REVIEW.csv](AUSNUT/translation/Q2_Q3_REVIEW.csv) |
| Ciqual | 2,168 | 1,274 | 0 | [Ciqual/translation/Q2_Q3_REVIEW.csv](Ciqual/translation/Q2_Q3_REVIEW.csv) |
| CoFID | 2,693 | 193 | 0 | [CoFID/translation/Q2_Q3_REVIEW.csv](CoFID/translation/Q2_Q3_REVIEW.csv) |
| 日本食品標準成分表（八訂） | 2,500 | 38 | 0 | [日本食品標準成分表（八訂）/translation/Q2_Q3_REVIEW.csv](<日本食品標準成分表（八訂）/translation/Q2_Q3_REVIEW.csv>) |
| 국가표준식품성분표（10.4） | 2,675 | 691 | 0 | [국가표준식품성분표（10.4）/translation/Q2_Q3_REVIEW.csv](<국가표준식품성분표（10.4）/translation/Q2_Q3_REVIEW.csv>) |
| SwissFoodCompositionDatabase（7.1） | 1,131 | 115 | 0 | [SwissFoodCompositionDatabase（7.1）/translation/Q2_Q3_REVIEW.csv](<SwissFoodCompositionDatabase（7.1）/translation/Q2_Q3_REVIEW.csv>) |
| **合计** | **26,568** | **4,303** | **0** | — |

## 许可与分发

本仓库的编译成果（schema、营养素映射、中文翻译）以 **CC-BY 4.0** 许可发布。

各源数据受各自原始许可约束，分发时必须满足：

| 源库 | 许可 | 署名要求 |
|---|---|---|
| USDA | 公有领域 | 无需（但建议标注） |
| AUSNUT | CC-BY 3.0 AU | **必须**：FSANZ, AUSNUT 2011-13 |
| Ciqual | Licence Ouverte 2.0 | **必须**：ANSES, Ciqual + 版本日期 |
| CoFID | Open Government Licence v3.0 | **必须**：OGL v3.0 声明 |
| 日本食品標準成分表（八訂） | 政府標準利用規約（第2.0版，CC BY 4.0 兼容） | **必须**：文部科学省「日本食品標準成分表2020年版（八訂）増補2023年」 |
| 국가표준식품성분표（10.4） | 공공누리 제1유형（KOGL Type 1，출처표시） | **必须**：농촌진흥청, 2026. 국가표준식품성분 DB 10.4. https://koreanfood.rda.go.kr |
| SwissFoodCompositionDatabase（7.1） | terms_by（Open use. Must provide the source） | **必须**：Swiss Food Composition Database, Federal Food Safety and Veterinary Office (FSVO), naehrwertdaten.ch, Version 7.1 (01.07.2026) |

完整法律文本见各库 `LICENSE` 文件，汇总见 `NOTICE` 文件（已含日本 MEXT、韩国 RDA、瑞士 FSVO 章节）。

分发时请保留：
1. 各库 `LICENSE` 和 `SOURCE.md` 文件
2. `NOTICE` 文件中的署名声明
3. 数据文件中的来源标注

## 后续工作

1. Ciqual 4 项待裁决：Q2 分级口径、营养素命名体系、Nectar 译法、巧克力/焦糖语境。
2. 四库合并时统一澳式 vs 美式术语碰撞（Biscuit→饼干 vs 比司吉、Potato chips→薯条 vs 薯片）。
3. JP 独有营养素词汇（52 个，其中 30 个 provisional）待上游词汇统一确认；详见 `日本食品標準成分表（八訂）/SOURCE.md`。
4. KR 独有营养素词汇（10 个，其中 5 个 provisional）待上游词汇统一确认；详见 `국가표준식품성분표（10.4）/SOURCE.md`。
5. 瑞士独有营养素词汇 2 个：`Chloride||MG`（confirmed）、`Vitamin A, RE||UG`（provisional）待上游词汇统一确认；详见 `SwissFoodCompositionDatabase（7.1）/SOURCE.md`。
