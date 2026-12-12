# CoFID 翻译设计说明

## 1. 范围

| 项 | 值 |
| --- | --- |
| 源文件 | `CoFID/foods.csv`（2,886 行）、`CoFID/food_nutrients.csv`（95,549 行） |
| SHA-256 | 见 `data/source_checksums.txt`（翻译前后必须一致） |
| 待译列 | `food_name`（2,886 个不同值）、`nutrient_name`（36 个）、`unit`（5 个） |
| 目标语言 | 简体中文（`zh`） |
| 切片 | 500 条/块 → 6 块（5×500 + 386），见 `chunks/MANIFEST.tsv` |

源 CSV 只读；所有产物写在 `CoFID/translation/`。

## 2. 术语层结构

`data/terminology_food.tsv`（1,760 条，列 `en, zh, category, match_type, source`）由部件文件经
`build_terminology.py` 合并生成，优先级：

```
AUSNUT 继承 < USDA 继承 < 手工部件（_terms_food / _terms_mod / _terms_phrase / _terms_extra*）
        < _terms_override_uk
```

- 手工部件之间同一 `en` 译法冲突 → 构建失败。
- 手工部件覆盖继承条目 → 记入 `data/terminology_overrides.tsv`（46 条，含原因）。
- 覆盖门禁：出现次数 ≥2 的 964 个片段必须全部有条目，或在 `_context_dependent.tsv` 中显式排除。

### match_type

| 类型 | 含义 | 匹配方式 |
| --- | --- | --- |
| 组合 | `en` 含逗号，对应源名中**连续**的若干片段 | 逐片段序列匹配，最长优先 |
| 短语 | 单个片段内含空格 | 单片段匹配，最长优先 |
| 单词 | 单个片段 | 单片段匹配 |

组合层是 CoFID 特有的：源名是高度结构化的逗号片段串，逐段直译会产生「油，玉米」「豆类，绿豆」
这类不可读结果，因此对 385 组常见搭配整体锁定译法。

## 3. 跨库继承与英式覆盖

CoFID 为英国 McCance & Widdowson 数据，命名体系与 AUSNUT（澳）同属英联邦，故**优先继承 AUSNUT
用词**，AUSNUT 缺失时继承 USDA，再对英式语义做显式覆盖（`_terms_override_uk.tsv`，35 条）。

关键覆盖（完整清单与原因见 `data/terminology_overrides.tsv`）：

| en | 继承值 | CoFID 值 | 原因 |
| --- | --- | --- | --- |
| Biscuits | 比司吉（USDA） | 饼干 | 英式 biscuits 为饼干 |
| Potato chips | 薯片（USDA） | 薯条 | 英式 chips 为薯条；与 AUSNUT chips→薯条 一致 |
| Potatoes | 土豆（USDA） | 马铃薯 | 与 AUSNUT potato→马铃薯 统一 |
| Squash | 冬南瓜（AUSNUT） | 南瓜 | CoFID squash 为南瓜 |
| Marrow | 骨髓（USDA） | 菜瓜 | CoFID marrow 为菜瓜 |
| Peppers | 辣椒（USDA） | 甜椒 | 辣椒由组合短语 `Peppers, capsicum, chilli` 覆盖 |
| Rice | 米饭（AUSNUT） | 米 | CoFID 头部 Rice 指生米 |
| Cheesecake / cheeseburger | 芝士…（USDA） | 奶酪… | 项目统一使用奶酪 |
| steamed / braised / chilled / diluted / sweetened / unsweetened / trimmed / scrambled / condensed | …的（USDA） | 动词式 | 与 AUSNUT 风格一致 |

营养素与单位：36 个营养素中 30 个继承 AUSNUT、5 个继承 USDA（Copper/Manganese/Pantothenic
acid/Biotin/Vitamin K），`Chlorine, Cl` 两个兄弟库都没有，新增为 **氯（Cl）**；5 个单位全部继承
（KCAL→千卡 来自 USDA）。

## 4. 语境词（不入锁定表）

`whole`(71)、`brown`(18)、`thick`(2)、`light`(1)、`mature`(3) 在不同语境下译法不同，不进入锁定表，
全部由组合短语覆盖，规则见 `data/_context_dependent.tsv`：

- 牛奶→全脂；蛋→整只；豆类/扁豆→整粒；禽畜→整只/整鸡；柠檬→整果；`weighed whole`→整只称重
- brown：糙米 / 黑面包 / 红糖 / 褐鳟 / 全麦面粉
- thick：鸡蛋粗面 / 浓稠奶昔；light：低脂淡炼乳；mature：成熟期母乳 / 成熟菠菜

## 5. 译文风格

沿用 AUSNUT 交付风格：中文片段以全角逗号 `，` 连接，顺序与数量跟随源名；括号保留并翻译其内容；
数值、百分比、单位、编号、品牌名原样保留；名称字段内禁止 ASCII 逗号。

## 6. 冻结与后续增补

术语层在第 001 块派发前冻结。块与块之间如需新增术语：追加到新的 `data/_terms_extra*.tsv` →
`python3 build_terminology.py` → 回填已完成的块 → 再派发下一块。禁止直接改
`terminology_food.tsv` 或 `foods_zh.csv`。

已发生的增补：第 001 块完成后新增 `_terms_extra2.tsv`（38 条组合条目，1,583 → 1,621 条），
用于消除「头部词 + 品种」回退造成的重复（如 `奶酪，格吕耶尔奶酪` → `格吕耶尔奶酪`），
并锁定 `Noodles, egg` 系列与 `Rice, white, pudding`。回填由 `backfill_extra2.py` 完成（38 行）。

第 002 块派发前新增 `_terms_extra3.tsv`（130 条，1,621 → 1,751 条），覆盖该块的蔬菜/水果/
香料物种与烹饪介质短语；烹调用语沿用 `_terms_mod.tsv` 既有风格（`用菜籽油烤`、`用X油煎炸`、
`无盐水煮`），新增条目与之对齐，未产生冲突。

第 002 块完成后新增 `_terms_extra4.tsv`（9 条组合条目，1,751 → 1,760 条）：锁定该块暴露的
两处问题——头部词重复（`豌豆，甜脆豌豆` → `甜脆豌豆`、`马铃薯，新马铃薯与沙拉马铃薯` →
`新马铃薯与沙拉马铃薯`、`甜瓜，加利亚甜瓜` → `加利亚甜瓜`）与单词条目在特定语境下误用
（`ash`=灰分 / `bottle`=瓶 / `oyster`=牡蛎 / `West Indian`=西印度式）。回填由
`backfill_extra4.py` 完成（11 行）。

## 7. 复现命令

```bash
cd "Food Info Harmonized Dataset/CoFID/translation"
python3 build_terminology.py     # 由部件文件重建术语层（含覆盖门禁）
python3 chunk_foods.py           # 生成 chunks/foods_00N.tsv 与 MANIFEST.tsv
python3 verify_chunks.py [NNN]   # 逐块结构校验（必须打印 chunks checked > 0）
```

本环境无 Windows Python，命令通过 `wsl -e bash -lc '...'` 执行。
