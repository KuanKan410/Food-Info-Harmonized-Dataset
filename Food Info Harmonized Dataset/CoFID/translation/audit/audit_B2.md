# B2 审计报告 — 营养素名与单位中文译法、映射完整性与数值保真

审计员：主代理本地执行（原计划为 B2 子代理，对象仅 36 + 5 条且需与 Ciqual B2 口径统一，改由主代理完成）
审计对象：`data/terminology_nutrient.tsv`（36 条）、`data/terminology_unit.tsv`（5 条）、`food_nutrients_zh.csv`（95,549 行）
只读约束：全程未修改任何既有交付文件；仅新建 `audit/b2_check.py`（继承自 Ciqual 同名脚本）、`audit/b2_check_result.json`、`audit/findings_B2.tsv`、`audit/audit_B2.md`。

---

## 一、覆盖声明

| 对象 | 规模 | 覆盖 |
| --- | --- | --- |
| 营养素术语条目 | 36 | **36/36 逐条核对，非抽样** |
| 单位术语条目 | 5 | **5/5 逐条核对，非抽样** |
| 交付表数据行 | 95,549 | **95,549/95,549 脚本全量校验，非抽样**（`audit/b2_check.py`） |
| 源表数据行（比对基准） | 95,549 | 全量读取 |

---

## 二、检查方法与脚本口径

脚本：`audit/b2_check.py`（结果落盘 `audit/b2_check_result.json`），口径：

1. **解析方式**：源表与交付表均用 Python `csv` 模块逐行解析（源表 `nutrient_name` 含半角逗号，必须按引号解析）。
2. **逐行比对**：按数据行序号一一对应（不做 join、不抽样），比较 `food_id`、`nutrient_name`↔`nutrient_name_en`、`unit`、`amount_per_100g`。
3. **数值保真**：`amount_per_100g` 以解析后的字符串严格相等判定，不做 float 转换，小数位数/尾随零均纳入比对。
4. **字节级重建**：把每条源行按术语表翻译后重建为期望 CSV 行（含 `utf-8-sig` BOM 与 CRLF），与交付表原始字节整体比较。
5. **映射完整性**：交付表出现的每个 `nutrient_name_en` / `unit` 必须在术语表有中文；中文不得为空、不得等于英文（透传）、不得偏离术语表；同一 `en` 不得对应多个 `zh`。
6. **术语表自身**：重复 `en`、空 `zh`、`zh == en`、ASCII 括号、半角空格、首尾空格、BOM、CRLF。
7. **外键一致性**：`food_id` 集合与 `../foods.csv`（2,886 行）互相回指。
8. **能量双单位配对**：以 `(food_id, nutrient_name_en)` 为键比较 KCAL 行与 kJ 行集合。
9. **术语命名核对**：逐条对照本仓库 `GB/extracted/GB_28050-2025.md`、`GB_14880-2012.md` 及 WS/T 464-2015 通用名；与 USDA/AUSNUT/Ciqual 三库术语层横向比对。

---

## 三、计数表

### 3.1 脚本校验结果（95,549 行全量）

| 检查项 | 结果 |
| --- | --- |
| 交付表数据行数 / 源表数据行数 | 95,549 / 95,549（一致） |
| 列宽异常行（源 4 列 / 交付 6 列） | 0 / 0 |
| `food_id` 逐行不一致 | **0** |
| `nutrient_name_en` 与源 `nutrient_name` 不一致 | **0** |
| `unit` 与源 `unit` 不一致 | **0** |
| `amount_per_100g` 字符串不一致 | **0** |
| 空 `nutrient_name_zh` / 空 `unit_zh` | 0 / 0 |
| 透传未译（`zh == en`） | 0 |
| `nutrient_name_en` 未在术语表找到 | 0 |
| `unit` 未在术语表找到 | 0 |
| `zh` 偏离术语表（查表结果与实际不符） | 0 |
| 同一 `en` 对应多个 `zh`（跨块漂移） | 0 |
| 术语表中未被使用的条目（营养素 / 单位） | 0 / 0 |
| 交付表 `en` 取值集合 == 源表集合 | true（36 个） |
| 交付表 `unit` 取值集合 == 源表集合 | true（5 个） |
| **字节级重建比对** | **完全一致**（期望 5,192,115 字节 = 实际 5,192,115 字节） |
| `food_id` 顺序与集合与源一致 | true |
| 能量 KCAL 行 / kJ 行 | 2,853 / 2,853，**缺失配对 0** |
| 外键：`food_id` 无法回指 `foods.csv` | 0 |
| 外键：`foods.csv` 中无营养行的食物 | 0 |
| 数值分布：空值 / 纯空白 / 含 `<` / 非数值 | 0 / 0 / 0 / 0（最大小数位 16，无尾随零） |

### 3.2 术语表自身检查

| 检查项 | 营养素（36） | 单位（5） |
| --- | --- | --- |
| BOM / CRLF | 无 / 0 | 无 / 0 |
| 重复 `en` | 0 | 0 |
| 空 `zh` | 0 | 0 |
| `zh == en`（透传） | 0 | 0 |
| `zh` 含 ASCII 括号 | 0 | — |
| `zh` 含半角空格 | 2（`维生素A（视黄醇活性当量 RAE）`、`维生素D（D2 + D3）`） | 0 |
| `zh` 首尾空格 | 0 | 0 |

### 3.3 发现计数（`audit/findings_B2.tsv`，共 15 条）

| severity | 条数 |
| --- | --- |
| S1 | 0 |
| S2 | 7 |
| S3 | 8 |
| **合计** | **15** |

全部为命名规范问题，无 S1；无映射、数值、编码层面的缺陷。

### 3.4 单位逐条判定（5/5）

| en | zh | 判定 | 依据 |
| --- | --- | --- | --- |
| G | 克 | 正确 | 与 USDA/AUSNUT/Ciqual 一致；GB 28050 单位「克(g)」 |
| MG | 毫克 | 正确 | 同上；GB 28050「毫克(mg)」 |
| UG | 微克 | 正确 | 同上；GB 28050「微克(μg)」 |
| KCAL | 千卡 | 正确 | 与 USDA/Ciqual 一致 |
| kJ | 千焦 | 正确 | 与四库一致；GB 28050「千焦(kJ)」 |

### 3.5 营养素逐条判定（36/36）

| en | zh | 判定 |
| --- | --- | --- |
| Water / Energy / Protein / Starch / Cholesterol | 水 / 能量 / 蛋白质 / 淀粉 / 胆固醇 | 正确 |
| Total lipid (fat) | 总脂质（脂肪） | S2 命名（见 findings #5） |
| Carbohydrate, by difference | 碳水化合物（差值法） | S2 命名（#6） |
| Fiber, total dietary / Total Sugars / Folate, total | 膳食纤维（总量） / 总糖 / 叶酸（总量） | 正确；「总糖」S3（#10）；「（总量）」为英文 total 保留，语义无误 |
| Fatty acids, total saturated / monounsaturated | 脂肪酸（总饱和） / 脂肪酸（总单不饱和） | S2 命名（#3、#4） |
| Thiamin / Riboflavin / Niacin / Pantothenic acid / Biotin | 硫胺素（维生素B1） / 核黄素（维生素B2） / 烟酸（维生素B3） / 泛酸（维生素B5） / 生物素（维生素B7） | 语义正确；Niacin S2（#7）、泛酸 S3（#8）、生物素 S3（#11）、体例混用 S3（#15） |
| Vitamin A, RAE / Vitamin C / Vitamin D / Vitamin E / Vitamin K | 维生素A（视黄醇活性当量 RAE） / 维生素C（总抗坏血酸） / 维生素D（D2 + D3） / 维生素E（α-生育酚） / 维生素K（叶绿醌） | 语义正确；A、D 排版 S3（#12、#13）；K S3（#9） |
| Vitamin B-6 / Vitamin B-12 | 维生素B-6 / 维生素B-12 | S2 命名（#1、#2） |
| Calcium, Ca / Chlorine, Cl / Copper, Cu / Iodine, I / Iron, Fe / Magnesium, Mg / Manganese, Mn / Phosphorus, P / Potassium, K / Selenium, Se / Sodium, Na / Zinc, Zn | 钙（Ca）等 12 项 | 语义正确；括号元素符号 S3（#14） |

### 3.6 四库横向比对

- 36 个营养素中 30 个与 AUSNUT/USDA 同值、5 个仅 USDA 有（Copper/Manganese/Pantothenic acid/Biotin/Vitamin K）、`Chlorine, Cl` 为 CoFID 新增（氯（Cl））。与三库逐条比较：仅「Biotin」在 AUSNUT/Ciqual 术语表中不存在（两库源数据无此营养素），其余同名条目译文完全一致。
- 5 个单位与 Ciqual 完全一致（Ciqual 无其他额外单位；USDA 另有 IU/mg/SP_GR，AUSNUT 无 KCAL）。
- 结论：**营养素/单位命名不存在 CoFID 独有的偏离**；15 条发现全部是四库共有译法与 GB 标准的差异，必须四库同步修改，不能单改 CoFID（否则破坏四库术语一致性）。

---

## 四、已排除疑点及理由

- **「叶酸（总量）」**：GB 28050-2025 表1 仅「叶酸」，但源名 `Folate, total` 的 total 为真实限定（与单独叶酸区分），保留「（总量）」语义无损失；未列为发现。
- **「维生素C（总抗坏血酸）」「维生素E（α-生育酚）」**：英文源名自带化学形式限定，译文完整对应该限定，正确。
- **「维生素D（D2 + D3）」「维生素A（视黄醇活性当量 RAE）」的括注内容**：内容准确，仅排版空格问题（#12、#13），非语义错误。
- **「能量」6 行差异**：`Energy` 在 CoFID 同时有 KCAL 与 kJ 两种单位，故 2,886 食物对应 5,706 行；KCAL/kJ 配对 2,853/2,853，无缺失。
- **前导零（24,310 行）**：来自源表原样数值（如 0.12），字符串比对零差异，非翻译引入。

## 五、不确定项与局限

- 未访问 CoFID 官方发布文件逐行对照营养素英文名；GB 依据取自本仓库提取的 GB 28050-2025 / GB 14880-2012 文本及 Ciqual B2 审计引用的 WS/T 464-2015 条款。
- 15 条命名差异的最终处理属四库统一政策，超出 CoFID 单库范围；本报告只登记不建议单库改动。

## 六、状态

**未修改任何交付文件。** 交付表 `food_nutrients_zh.csv` 与源 `food_nutrients.csv` 在本轮审计中保持只读（源 SHA-256 校验见 `check_audit_coverage.py`）。
