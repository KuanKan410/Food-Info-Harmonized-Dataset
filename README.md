# Food Info Harmonized Dataset — 中文翻译

多国食品成分数据库中文翻译项目。原始数据集为 *Food Info Harmonized Food Composition
Dataset (v1)*（DOI: [10.5281/zenodo.21527348](https://doi.org/10.5281/zenodo.21527348)），
将四个国家的官方食品成分数据库统一为同一 schema，并翻译为简体中文。

## 翻译状态

| 数据库 | 国家 | 食物数 | 翻译后 | 质量分布 | 状态 |
|---|---|---|---|---|---|
| USDA | 美国 | 13,658 | 13,658 | Q1=87.0% / Q2=13.0% / Q3=0% | ✅ 完成 |
| AUSNUT | 澳大利亚 | 3,735 | 3,735 | Q1=94.2% / Q2=5.8% / Q3=0% | ✅ 完成 |
| Ciqual | 法国 | 3,442 | 3,442 | Q1=63.0% / Q2=37.0% / Q3=0% | ✅ 完成 |
| CoFID | 英国 | 2,886 | 1,000 | — | ⚠️ 部分（2/6 块） |

合计已翻译 22,835 条食物名，1,279,762 行营养值。

## 目录结构

```
/
├── README.md              本文件
├── DATA_DICTIONARY.md     字段说明
├── NOTICE                 法律声明与许可汇总
├── USDA/
│   ├── LICENSE            Public Domain（美国政府作品）
│   ├── SOURCE.md          来源与署名
│   ├── foods.csv          原始数据
│   ├── food_nutrients.csv 原始数据
│   └── translation/
│       ├── foods_zh.csv   中文翻译（13,658 行）
│       └── food_nutrients_zh.csv 中文翻译（1,010,670 行）
├── AUSNUT/
│   ├── LICENSE            CC-BY 3.0 AU
│   ├── SOURCE.md
│   ├── foods.csv
│   ├── food_nutrients.csv
│   └── translation/
│       ├── foods_zh.csv   中文翻译（3,735 行）
│       └── food_nutrients_zh.csv 中文翻译（134,460 行）
├── Ciqual/
│   ├── LICENSE            Licence Ouverte 2.0
│   ├── SOURCE.md
│   ├── foods.csv
│   ├── food_nutrients.csv
│   └── translation/
│       ├── foods_zh.csv   中文翻译（3,442 行）
│       └── food_nutrients_zh.csv 中文翻译（103,283 行）
├── CoFID/
│   ├── LICENSE            Open Government Licence v3.0
│   ├── SOURCE.md
│   ├── foods.csv
│   ├── food_nutrients.csv
│   └── translation/
│       ├── foods_zh.csv   中文翻译（部分，1,000 行）
│       └── food_nutrients_zh.csv 中文翻译（部分，31,849 行）
└── GB/                    食品安全国家标准 PDF 参考文档
```

## 翻译方法

术语层锁定 → 切块（500 条/块）→ 子 agent 逐块翻译 → 合并 → 重复名三分类复核 →
跨块短语审计 → 不变量测试。翻译仅改动 `food_name_zh`、`nutrient_name_zh`、`unit_zh`
及 `quality_grade`/`note` 列，`food_id`、`amount_per_100g` 等元数据逐字节保留。

## 许可与分发

本仓库的编译成果（schema、营养素映射、中文翻译）以 **CC-BY 4.0** 许可发布。

各源数据受各自原始许可约束，分发时必须满足：

| 源库 | 许可 | 署名要求 |
|---|---|---|
| USDA | 公有领域 | 无需（但建议标注） |
| AUSNUT | CC-BY 3.0 AU | **必须**：FSANZ, AUSNUT 2011-13 |
| Ciqual | Licence Ouverte 2.0 | **必须**：ANSES, Ciqual + 版本日期 |
| CoFID | Open Government Licence v3.0 | **必须**：OGL v3.0 声明 |

完整法律文本见各库 `LICENSE` 文件，汇总见 `NOTICE` 文件。

分发时请保留：
1. 各库 `LICENSE` 和 `SOURCE.md` 文件
2. `NOTICE` 文件中的署名声明
3. 数据文件中的来源标注

## 后续工作

1. 完成 CoFID 剩余 4 块翻译（块 003–006，共 1,886 条）。
2. Ciqual 4 项待裁决：Q2 分级口径、营养素命名体系、Nectar 译法、巧克力/焦糖语境。
3. 四库合并时统一澳式 vs 美式术语碰撞（Biscuit→饼干 vs 比司吉、Potato chips→薯条 vs 薯片）。
