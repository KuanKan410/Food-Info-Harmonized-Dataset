# AUSNUT 食品数据库中文翻译 — 设计文档

- **状态**：已确认方向（用户选择「串行 + 每块审批」与「复用 USDA 术语表 + 覆盖澳洲差异」）
- **输入**：`AUSNUT/foods.csv`（3,735 行）、`AUSNUT/food_nutrients.csv`（134,460 行）、`AUSNUT/SOURCE.md`
- **方法来源**：Skill `food-db-translation`（量化 → 冻结术语 → 切块 → 子 agent 逐块 → 合并 → 重复名分类 → 不变量测试）
- **术语一致性来源**：Skill `gb-standard-translation` 的 `references/terminology.md` 与 `GB_28050-2025.translation.md`（营养素中文命名的国标依据）
- **工程纪律来源**：Skill `superpowers`（先规格后计划、证据优于声称、TDD、完成前验证）

## 1. 目标与边界

### 1.1 目标

在不改动原始 CSV 的前提下，为 AUSNUT 子集产出中文视图：

1. `foods_zh.csv` — 3,735 行，中文名 + 英文原名 + 质量级 + 备注 + 原始元数据；
2. `food_nutrients_zh.csv` — 134,460 行，中文营养素名 + 中文单位 + 原数值；
3. 冻结的术语层（食物 635 条 / 营养素 36 条 / 单位 4 条）；
4. 重复译名分类清单（A 碰撞 / B 单复数 / C 源重名）；
5. 不变量测试套件与交付报告 + 复现命令。

### 1.2 明确不翻译（数据保全边界）

| 字段 | 处理 | 理由 |
| --- | --- | --- |
| `food_id` | 原样保留 | 主键，与营养表连接键 |
| `amount_per_100g` | 原样保留 | 数值；重新格式化即失去科学含义 |
| `nutrient_count` / `food_category_id` / `publication_date` | 原样保留 | 数值/编码/日期 |
| `source_database` | 原样保留 | 数据库专名 `AUSNUT (Australia)` |
| 单位代码 `G/MG/UG/kJ` | 原样保留代码，另加 `unit_zh` 释义列 | 代码属数据字典 |
| 化学记号与营养素英文名（`Total lipid (fat)`、`Vitamin D (D2 + D3)`） | 英文列原样保留 | 检索与溯源需要 |

### 1.3 关键前提

| 编号 | 前提 | 依据 |
| --- | --- | --- |
| A1 | 目标语言为**简体中文** | 工作区中文语境，与 USDA 交付一致 |
| A2 | 交付形态为**中文 CSV 双文件**，英文列并列保留 | 与 USDA 交付同构，便于四库合并 |
| A3 | 食物名由子 agent 语义翻译，**不使用规则引擎拼装** | Skill 明令：组合式拼装在真实食物名上不可读（USDA 已证伪） |
| A4 | 营养素名与单位由脚本套用术语表 | 封闭词表，模型翻译会产生跨块漂移 |

## 2. 数据画像（实测，均以 Python `csv` 模块解析）

| 层 | 规模 | 说明 |
| --- | --- | --- |
| 食物名 | 3,735 条，distinct 3,735 | 无重复、无空值 |
| 营养素名 | 36 个 distinct | 134,460 行营养值共用 |
| 单位代码 | 4 个（`G`/`MG`/`UG`/`kJ`） | 无大小写变体，无 kcal |
| 命名结构 | 首段 = 食物主体，逗号分隔限定语 | 3 段最多（1,330 条），最长 12 段 |
| `food_category_id` / `name_language` / `countries` | 全为空 | 分类名称表未随数据发布 |

**规模对比**：USDNUT 仅为 USDA 的 27%（3,735 / 13,658），8 块 × 500 条即可覆盖，串行 8 轮。

## 3. 术语层（已冻结，878 + 36 + 4）

### 3.1 跨库继承

36 个营养素名中 35 个、4 个单位全部，直接继承 `USDA/translation/data/` 的既有译法，
保证同一概念在四库间译法一致。唯一新增：

| 英文 | 中文 | 决策依据 |
| --- | --- | --- |
| `Sugars, added` | 添加糖 | GB 28050-2025 以「糖」指果糖+葡萄糖+蔗糖+麦芽糖+乳糖之和，故添加糖必须与总糖区分；USDA 表无此条 |

### 3.2 澳洲特有词（不得沿用美式译法）

| 英文 | 中文 | 频次 | 说明 |
| --- | --- | --- | --- |
| `Biscuit` | 饼干 | 90 | **USDA 表译为「比司吉」是美式松饼，此处强制覆盖** |
| `Capsicum` | 甜椒 | 8 | 美式作 bell pepper |
| `Choko` | 佛手瓜 | 2 | 澳新叫法，即 chayote |
| `Rockmelon` | 网纹甜瓜 | 1 | 即 cantaloupe |
| `Paw paw` | 番木瓜 | — | 即 papaya |
| `Sultana` | 无核葡萄干（苏丹娜） | 2 | 与 `Raisin` 葡萄干区分 |
| `Cordial` | 糖浆饮料 | 6 | 兑水饮用的浓缩糖浆，非「利口酒」 |
| `Muesli` | 什锦麦片 | 13 | 与 `Granola` 格兰诺拉麦片区分 |
| `Damper` / `Lamington` / `Vegemite` / `Chiko roll` / `Dim sim` / `Pikelet` / `Crumpet` | 澳式炭火面包 / 拉明顿蛋糕 / 维吉麦酱 / 奇科卷 / 澳式炸点心 / 澳式小圆饼 / 英式烤面饼 | 5/2/6/1/2/2/2 | 地域专名，直译会失真 |
| `Silverbeet` | 银甜菜 | 2 | 即 Swiss chard |
| `Prawn` | 虾 | 24 | 澳式用词，即 shrimp |

### 3.3 近义对判决（冻结，不得中途修改）

| 对 | 判决 |
| --- | --- |
| `Biscuit` / `Cracker` / `Crispbread` | 饼干 / 苏打饼干 / 脆面包片 —— 三者形态不同 |
| `Muesli` / `Granola` | 什锦麦片 / 格兰诺拉麦片 |
| `Sultana` / `Currant` / `Raisin` | 无核葡萄干 / 无核小葡萄干 / 葡萄干 |
| `added fat` / `no added fat` | 添加油脂 / 未添加油脂 |
| `added sugar` / `sugar sweetened` / `intense sweetened` | 添加糖 / 加糖 / 添加高强度甜味剂 |
| `reduced fat` / `regular fat` / `low fat` | 减脂 / 常规脂肪 / 低脂 |
| `commercial` / `homemade` / `fast food chain` / `takeaway` | 市售 / 家庭自制 / 快餐连锁店 / 外卖 |
| `not further defined` / `as purchased` | 未进一步说明 / 按采购状态（含不可食部分） |
| `raw` / `uncooked` / `cooked` | 生的 / 未烹制 / 熟的 —— `uncooked` 指原料谷物未经烹调，与 `raw` 不完全等同 |
| `Couscous` / `Cous cous` | 蒸粗麦粉 / 蒸粗麦粉 —— 源数据两种拼写，按 C 类源重名处理 |
| `no added fat` / `no fat added` | 未添加油脂 / 未添加油脂 —— 源数据两种语序，同一概念同一译法（2 行 + 104 行） |
| `whole`（蛋类） | 整只 —— 与蛋黄、蛋白相对；非蛋类语境仍用「整」 |
| `Dumpling, sweet` / `Dumpling, savoury` | 汤圆 / 饺子 —— 按实际食物形态区分，不强行统一 |
| `Cheese, goat` / `goat`（肉类） | 奶酪，山羊 / 山羊肉 —— 「山羊奶酪」指奶源，不作肉解 |
| `Biscuit`（澳）/ `Biscuit`（US） | 饼干 / 比司吉 —— AUSNUT 属英联邦体系，USDA 表的美式译法在本库一律覆盖 |

### 3.4 规则冻结声明

核心判决在 **第 1 块派发前** 写入 `data/terminology_food.tsv`；其后每块新增术语均在下一块派发前回溯冻结，最终 878 条。
运行期新增规则必须回溯全库重刷并重跑重复名分析（Skill 硬规则 5）。

## 4. 目录与产物

```
AUSNUT/
├── foods.csv, food_nutrients.csv, SOURCE.md     # 只读
└── translation/
    ├── DESIGN.md / PLAN.md / DELIVERY_REPORT.md
    ├── build_terminology.py                     # 术语层重建
    ├── chunk_foods.py                           # 切块
    ├── merge_translations.py                    # 合并为中文 CSV
    ├── gen_review_lists.py                      # 重复名分类 + Q3 清单
    ├── verify_chunks.py                         # 逐块校验
    ├── test_merge_output.py                     # 不变量测试
    ├── data/terminology_{food,nutrient,unit}.tsv
    └── chunks/foods_00N.tsv, foods_00N.zh.tsv, MANIFEST.tsv
```

## 5. 关键决策

### 决策 1：串行逐块 + 每块审批（用户已选）

每块派一个全新子 agent，主 agent 校验磁盘产出后才报告并停下等批准。
理由：术语漂移在串行下可即时发现；并行会放大跨块不一致（Skill 硬规则 6）。

### 决策 2：术语继承而非重建（用户已选）

继承 USDA 的 251 条营养素表，但**只取 AUSNUT 实际出现的 36 条**写入本库术语表；
食物层不整体继承，只继承与澳洲语境兼容的部分，并对碰撞项强制覆盖。
代价：需逐条甄别；收益：四库合并使用时同一营养素不出现两种中文名。

### 决策 3：不改写原始 CSV

所有产物写入 `translation/`，源文件字节不变，测试中以逐行比对证明。

### 决策 4：质量级自评 + 冻结断言

`Q1` 全部实词确定 / `Q2` 主体译出、专名音译 / `Q3` 多处不确定、保留英文。
分布写入测试，阻止后续静默降级。

## 6. 验收标准

1. `foods_zh.csv` 行数 = 3,735，`food_id` 顺序与源表逐行一致，ID 唯一。
2. `food_nutrients_zh.csv` 行数 = 134,460，`amount_per_100g` 逐行与原值字节一致。
3. 中文译名无空值；质量级仅 `Q1/Q2/Q3`；元数据列逐行未改动。
4. 36 个营养素名与 4 个单位 100% 有中文释义，零未映射项。
5. 8 块逐块校验通过（行数 / ID 顺序 / 4 列 / 空译文 / 质量级 / 无 BOM）。
6. `python -m pytest test_merge_output.py -q` 全绿。
7. 交付报告披露质量分布、重复名三类计数、源数据缺陷与复现命令。

## 7. superpowers 纪律落实

| 纪律 | 落实 | 偏离 |
| --- | --- | --- |
| 先规格后计划 | 本文件 → `PLAN.md` → 执行 | 无 |
| 隔离工作区 | git 分支 `ausnut-translation` + `translation/` 目录隔离，源 CSV 只读 | 无 |
| TDD | 先写 `test_merge_output.py` 并跑出 RED（产物不存在）→ 实施 → GREEN | 测试针对交付产物而非单元函数，因本任务是数据管线 |
| YAGNI | 只建 3 张术语表 + 8 块 + 2 份 CSV + 1 份清单，不建通用框架 | 无 |
| 每任务可验证 | PLAN 每任务附验证命令 | 无 |
| 证据优于声称 | 子 agent 自检视为「声称」；主 agent 独立复验磁盘文件 | 无 |
