# Ciqual 食品数据库中文翻译 — 交付报告

## 一、交付文件

| 文件 | 说明 | 行数 |
| --- | --- | --- |
| `foods_zh.csv` | 食物主表：中文名 + 法语原名 + 质量级 + 备注 + 元数据 | 3,442 |
| `food_nutrients_zh.csv` | 营养成分表：营养素名/单位双语，数值逐字保留 | 103,283 |
| `data/terminology_food.tsv` | 法语→中文食物术语层（冻结） | 596 条 |
| `data/terminology_nutrient.tsv` | 营养素术语（继承 USDA + Chlorine 新增） | 39 条 |
| `data/terminology_unit.tsv` | 单位术语（继承 USDA） | 5 条 |

交付文件均为 UTF-8 BOM 编码（`utf-8-sig`），可在 Excel 中直接正确打开中文。分支 `ciqual-translation`，相对 `main` 共 38 次提交。

### 列结构

- **`foods_zh.csv`**：`food_id, food_name_zh, food_name_fr, quality_grade, note, source_database, countries, name_language, food_category_id, nutrient_count, publication_date`
  - `food_name_zh`：简体中文译文（切块阶段已把内嵌换行规范为空格）。
  - `food_name_fr`：法语原名，**从源 CSV 逐字回填**，保留全部 866 个内嵌换行符。
  - 后 6 列元数据由源表逐字复制，从未重新生成。
- **`food_nutrients_zh.csv`**：`food_id, nutrient_name_zh, nutrient_name_en, unit, unit_zh, amount_per_100g`
  - 营养素名与单位经术语表查表翻译；`amount_per_100g` 数值逐字保留。

## 二、翻译范围与结果

- 源数据库：Ciqual（法国），食物名语言为**法语**——与已完成的 USDA/AUSNUT/CoFID（英语）不同，本次按用户决策走**法语→中文直译**路线。
- 食物名 3,442 条（无重复、无空值）；营养行 103,283 行；营养素 39 种，单位 5 种。
- 源文件 SHA-256 已记录于 `data/source_checksums.txt`，交付前后校验一致，**源文件全程只读未改**。
  - `foods.csv`：`fd2f95f1…c389d44cb6c`
  - `food_nutrients.csv`：`6a9990eb…31a92fc1c9bb1711d0f6d3ee1`

## 三、质量分级

| 等级 | 数量 | 占比 | 判定标准 |
| --- | --- | --- | --- |
| Q1 | 2,168 | 63.0% | 所有实词有把握译出（专名保留原文不计降级） |
| Q2 | 1,274 | 37.0% | 主体内容译出，少数专名/不确定词保留原文并在 `note` 标注 |
| Q3 | 0 | 0.0% | 无——不存在大段保留原文、需重译的行 |

Q2 偏高的两个主要来源：①块 7 的 82 条矿泉水品牌名按规则保留原文并记 `note`；②奶酪/酒类/热带作物等无通用中文名的专名。二者均符合规则，属预期分布。

1,747 行带有 `note`，用于说明专名保留、同义词合并、源文拼写瑕疵按意图翻译等决策。

## 四、验证证据

### 4.1 逐块校验（`python verify_chunks.py`）

7 块全部 PASS，共 3,442 行；每块均验证：表头精确、行数匹配、ID 与源块同序、4 列、无空译文、质量级合法。

| 块 | 行数 | Q1 | Q2 | Q3 |
| --- | --- | --- | --- | --- |
| 001 | 500 | 351 | 149 | 0 |
| 002 | 500 | 314 | 186 | 0 |
| 003 | 500 | 457 | 43 | 0 |
| 004 | 500 | 243 | 257 | 0 |
| 005 | 500 | 299 | 201 | 0 |
| 006 | 500 | 329 | 171 | 0 |
| 007 | 442 | 175 | 267 | 0 |

此外，主 agent 对每块独立执行了磁盘产出复验（不采信子 agent 自检）：原始字节检查无 BOM/CRLF、`food_name_zh` 无半角逗号、列宽恒为 4、ID 严格同序，并抽查实际译文质量。

### 4.2 不变量测试（`python -m pytest test_merge_output.py -q`）

**19 passed**（TDD 先行：翻译前为 18 errors + 1 passed 的红灯状态）。测试覆盖：行数、ID 顺序、ID 唯一、译文非空、无半角逗号、法语原名逐字回填（含 866 换行）、6 个元数据列逐字不变、质量级合法、质量分布冻结、营养行 103,283 逐行比对（ID/数值/英文名/单位）、营养素与单位全部已译、源文件校验和未变。

### 4.3 合并与重复名（`python merge_chunks.py` / `review_duplicates.py`）

- 合并：`problems: 0`。
- 重复名分类：A 术语碰撞 8 组/16 行（判定 **0 组需区分措辞**）、B 单复数变体 0、C 源重复 0。低质量行 0。

### 4.4 跨块一致性审计（`python check_cross_chunk.py` / `check_head_words.py`）

- 跨块：检查 6,190 组片段，分歧 53 组；"同一法文全名→不同中文"0 组。
- 头部词：29 组。经人工研判，剩余分歧均为**合理的语境/语法变体**：`cuit`→熟制/熟的、`appertisé`→罐藏的/罐藏、`égoutté`→沥干的/沥干（"的"字省略）；`agneau`→羊腿/羊腰/羊排（不同部位）；`carotte`→胡萝卜/胡萝卜泥（源文含 `purée`）；`escalope panée`→小牛肉排/鸡排/火鸡肉排（物种不同）。无物种/类别错译遗留。

## 五、执行中发现并修正的问题

| 项 | 处理 |
| --- | --- |
| 合并/审计脚本硬编码 `food_name_en`（通用脚本遗留），与 Ciqual 的 `food_name_fr` 列冲突 | 提前修正 `merge_chunks.py`/`check_head_words.py`/`review_duplicates.py`，避免最终测试必然 KeyError |
| `framboise` 跨块漂移：块 5/6 译"覆盆子"、块 2/3/7 译"树莓" | 按多数（6:2）回填块 6 的 2 行为"树莓"；锁定 `framboise`→树莓（`framboisier` 蛋糕专名"覆盆子蛋糕"保留，语义不同） |
| `rôtie/cuite au four` 块 6 鱼类写"烤制/烤箱烤制"，主流为"烤制/熟制（烤箱）" | 回填块 6 的 9 行为主流写法 |
| `rôtie/cuite au four` 块 5 一处"烤制/烤箱熟制" | 回填为"烤制/熟制（烤箱）" |
| `bouillie/cuite à l'eau` 块 6 写"煮制/水煮"，主流为"煮制/熟制（水煮）" | 回填块 6 的 5 行 |
| `plat légumes` 块 7 的 4 行漏译"婴幼儿"（源含 `dès X mois`） | 回填为"婴幼儿蔬菜菜肴"，与块 4 一致 |
| `aliment moyen` 术语表冻结值"平均食品"与磁盘全块 22 行"（平均值）"不一致 | 按磁盘证据将冻结值对齐为"（平均值）"并重建 |
| `mois` 锁定"月"与全库 12 处"个月"（如"自4/6个月起"）不一致 | 修正锁为"个月" |
| `noix` 一词三义（肉部位/扇贝贝柱/食用坚果） | 从锁定表移出，记为语境词，由各块按主体语境翻译 |

所有修复均按纪律执行：**改块文件 → 重新合并 → 重跑测试**，不在交付 CSV 上直接改。

## 六、源数据缺陷（原文未改，译文按语义处理并在 `note` 记录）

- 866 个食物名含内嵌换行符——切块工作副本规范化为空格，交付 CSV 的 `food_name_fr` 保留原样。
- 拼写/格式瑕疵：`Ceriser`（应为 Cerise）、`fraiche`（应为 fraîche）、`allegé`（应为 allégé）、`noix,crue`、`<1,2` 小数逗号、`premballée`（应为 préemballée）、转义双引号 `type "crème de soja"`、末尾多余逗号、逗号前空格等——均按意图翻译，原文记入 `note`。
- `<1,2` 类小数逗号改为 `.`，以避免与 TSV/CSV 分隔符冲突（如 `<1.2`）。
- 矿泉水品牌名如 `Eden (La Goa)` 的嵌套括号、`Wattwiller` 的 `minéraliséee` 拼写错误——按意图翻译并记录。

## 七、法语特有词汇（本次术语层的关键增量）

术语层从 0 增至 596 条食物词，逐块增量冻结。关键增量包括：

- **酒类/饮料**：Pastis、Eau de vie、Kir、Marsala、Sangria 等专名规则（无通用中文名保留原文 + Q2）。
- **奶酪质地**：`pâte molle`→软质、`croûte fleurie`→花皮、`croûte lavée`→洗皮等全块统一。
- **婴幼儿食品**：`infantile/bébé`→婴幼儿、`dès 4/6 mois`→自4/6个月起、`goûter`→点心、`céréales lactées`→乳谷物。
- **马提尼克/留尼汪热带作物**：giraumon→西印度南瓜、dachine/chou caraïbe→芋头、fruit à pain→面包果、prélevé à la Martinique→采自马提尼克。
- **烘焙甜点/名点**：Paris-Brest→巴黎布雷斯特蛋糕、Forêt noire→黑森林蛋糕、Opéra→歌剧院式甜点、canelé→可露丽、kouign amann→布列塔尼黄油酥饼。
- **矿泉水描述语**：embouteillée→瓶装的、plate/gazeuse→无气/含气、矿化度分级统一。
- **语境词**：`noix`（肉部位/贝柱/坚果）、`salade`（沙拉/生菜）、`pomme de terre`（原料马铃薯/菜肴土豆）。

营养素层继承 USDA 38/39（唯一新增 `Chlorine, Cl`→氯（Cl），与 CoFID 判定一致），单位层继承 5/5。

## 八、执行纪律（superpowers）

- 先规格后计划：`DESIGN.md`、`PLAN.md` 在实施前编写并提交。
- 测试先行：不变量测试在交付物不存在时写就并跑出红灯，合并后转 GREEN。
- 证据优于声称：子 agent 自检只作参考，主 agent 每块独立复验磁盘产出。
- 每块新 agent、串行执行，主 agent 维护术语层并按 part 文件增量冻结，避免跨块漂移。
- YAGNI：不做超出翻译交付范围的额外加工。

## 九、复现方式

在 `Ciqual/translation/` 目录下依次执行：

```bash
python chunk_foods.py                 # 从源 CSV 切 7 块（源文件只读）
python build_terminology.py           # 由 part 文件重建术语层（含覆盖门禁）
python verify_chunks.py               # 逐块结构校验
python merge_chunks.py                # 合并为 foods_zh.csv / food_nutrients_zh.csv
python -m pytest test_merge_output.py -q   # 19 项不变量测试
python check_cross_chunk.py           # 跨块一致性审计
python check_head_words.py            # 头部词分歧扫描
python review_duplicates.py           # 重复名分类
```

## 十、已知限制

- `framboisier`（覆盆子蛋糕）与 `framboise`（树莓）采用不同中文词，系蛋糕专名惯例与浆果名并存，非漂移。
- "马铃薯/土豆"、"沙拉/生菜"等语境分工保留了两种译法，均为正确中文，按主体语境选择。
- 剩余 53 组跨块片段分歧经研判均为合理语境/语法变体，未逐条回填（避免为统一而损害自然度）。
- 11 行（块 3）译文保留了源文件的 ASCII 双引号（忠实反映源格式，不违反 TSV 门禁），记录为已知排印项，未回填。
