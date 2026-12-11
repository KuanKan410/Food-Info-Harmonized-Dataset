# USDA 食品数据库中文翻译 — 交付报告

> 生成时间：2026-12-11
> 数据源：`Food Info Harmonized Dataset/USDA/`（foods.csv / food_nutrients.csv）
> 目标语言：简体中文
> 交付形态：中文 CSV（原始英文 CSV 未改动）

---

## 一、交付文件

| 文件 | 内容 | 规模 |
| --- | --- | --- |
| `translation/foods_zh.csv` | 中文食物名 + 英文原名 + 质量级 + 备注 + 原始元数据 | 13,658 行，2.1 MB |
| `translation/food_nutrients_zh.csv` | 中文营养素名 + 中文单位 + 英文原名 + 原数值 | 1,010,670 行，55.7 MB |
| `translation/REVIEW_LISTS.md` | 人工复核清单（重复名三类 + Q3 待精修） | 37 KB |
| `translation/data/duplicate_names.csv` | 重复名明细，便于表格软件筛选 | 474 行明细 |
| `translation/DELIVERY_REPORT.md` | 本报告 | — |

### 列结构

`foods_zh.csv`
```
food_id, food_name_zh, food_name_en, quality_grade, note,
source_database, countries, name_language, food_category_id, nutrient_count, publication_date
```
`food_nutrients_zh.csv`
```
food_id, nutrient_name_zh, nutrient_name_en, unit, unit_zh, amount_per_100g
```

**原样保留、未做任何改动的字段**：`food_id`、`amount_per_100g`、`publication_date`、
`food_category_id`、`nutrient_count`、`source_database`、`countries`、`name_language`、`unit`。

---

## 二、翻译范围与结果

| 文本层 | 条目数 | 处理方式 | 结果 |
| --- | --- | --- | --- |
| 食物名 | 13,658 | 28 块 × 子 agent 逐块翻译 | 100% 有中文译名 |
| 营养素名 | 251（distinct） | 术语表锁定，脚本套用 | 100% 覆盖 |
| 单位代码 | 8（distinct） | 保留原代码 + 新增中文释义列 | 100% 覆盖 |

单位代码 `G / MG / UG / KCAL / kJ / IU / mg / SP_GR` 保留原文，
中文释义映射为：克 / 毫克 / 微克 / 千卡 / 千焦 / 国际单位 / 毫克 / 比重
（`MG` 与 `mg` 同义，均译为「毫克」，故中文释义共 7 个不同值）。

---

## 三、质量分级

| 等级 | 条数 | 占比 | 定义 |
| --- | --- | --- | --- |
| Q1 | 11,883 | 87.0% | 全部实词有确定译法 |
| Q2 | 1,749 | 12.8% | 主体译出，少数专名音译并附英文原词 |
| Q3 | 26 | 0.19% | 生僻/区域性食物名，保留英文原词 |

Q3 的 26 条集中在极端个案（Abiyuch、Rowal、Nance、Eppaw、Poi、Cupu assu、
Glug、Barfi、Licuado 等），逐条列于 `REVIEW_LISTS.md` 第五节，
可定向精修后替换 `food_name_zh` 并改质量级。

---

## 四、验证证据

不变量测试 `translation/test_merge_output.py`，**19 项全部通过**（38.9 秒）：

| 校验项 | 结果 |
| --- | --- |
| 食物行数与源表一致（13,658） | 通过 |
| `food_id` 顺序与源表逐行一致 | 通过 |
| `food_id` 全局唯一（无重复、无遗漏） | 通过 |
| 中文译名无空值 | 通过 |
| 英文原名逐行回填正确 | 通过 |
| 6 个元数据列逐行未被改动 | 通过 |
| 质量级仅 Q1/Q2/Q3 | 通过 |
| 质量分布与翻译阶段统计一致（防静默降级） | 通过 |
| 营养值行数与源表一致（1,010,670） | 通过 |
| `amount_per_100g` 与 `food_id` 逐行原值比对 | 通过 |
| 营养素名 / 单位英文原值保留 | 通过 |
| 251 个营养素名全部有译名 | 通过 |
| 8 个单位全部有中文释义 | 通过 |

翻译阶段另做了逐块校验：28 块每块的行数、ID 顺序、4 列结构、
空译文、质量级合法性均独立核对通过。

---

## 五、已知问题与建议

### 1. 重复中文名：219 组 / 474 行（3.5%）

按方案 A 保留现有译文，另出清单。经逐组比对分为三类：

| 类别 | 组数 | 条目数 | 性质 | 建议 |
| --- | --- | --- | --- | --- |
| A 术语碰撞 | 37 | 79 | 英文不同、中文相同 | **20 组建议区分**，17 组为同义表述可保留 |
| B 单复数差异 | 29 | 60 | Nectarine / Nectarines | 无需处理 |
| C 源数据同名 | 153 | 335 | 不同来源库同名条目 | 无需处理 |

A 类中建议区分的代表项：Collards / Kale（羽衣甘蓝）、Cress / Watercress（水田芥）、
parmesan grated / shredded（磨碎 / 切丝）、corn chips / tortilla chips（玉米片）、
Cookie / Crackers（饼干）、quesadilla / enchilada（奶酪玉米卷饼）、anise / fennel（茴香籽）。
如需区分，仅改 `food_name_zh`，不影响 ID 与数值。

### 2. 一处跨块译名不一致（1 行）

`2708293 Cracker chips` 译为「咸味饼干片」，而全库其余 140 条含 cracker 的条目
均译为「饼干」（如 `Crackers, cream` → 饼干，奶油）。成因：「Crackers→咸味饼干」
消歧规则在块 023 引入，未回溯到块 001–022。

判断：`Crackers` 译为「饼干」在「奶油饼干」「燕麦饼干」等语境下更自然，
「咸味饼干」反而偏离。**建议将该 1 行改为「饼干片」**，成本极低且不破坏方案 A 原则。

### 3. 源数据拼写错误（2 处）

`Bluberries`（应为 Blueberries）、`Turrnip greens`（应为 Turnip greens）。
译文按正确语义处理，原拼写保留在 `note` 列，源文件未改动。

### 4. 块内内容预判偏差（流程教训，不影响结果）

执行过程中主 agent 两次据 USDA 分类习惯预判块内容（如认定块 027 以沙拉酱为主），
实际内容为饮料、咖啡、酒精饮品等。子 agent 均按实际内容翻译，未套用错误假设；
后续块已改为先抽样核对再派发。

---

## 六、复现方式

```bash
cd "Food Info Harmonized Dataset/USDA/translation"

python merge_translations.py                # 合并 28 块译文 → 两份中文 CSV
python gen_review_lists.py                  # 生成复核清单
python -m pytest test_merge_output.py -q    # 19 项不变量校验
```

术语层文件位于 `data/`：`terminology_food.tsv`（925 条）、
`terminology_nutrient.tsv`（251 条）、`terminology_unit.tsv`（8 条）。
逐块译文位于 `chunks/foods_001.zh.tsv` … `foods_028.zh.tsv`。
