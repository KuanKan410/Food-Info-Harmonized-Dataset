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
| Q2 | 1,775 | 13.0% | 主体译出，少数专名音译并附英文原词 |
| Q3 | 0 | 0% | 生僻/区域性食物名 —— 已全部精修为 Q2（见第六节） |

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

## 五、已知问题与建议（已修复，详见第六节）

### 1. 重复中文名：219 组 / 474 行（3.5%）→ 术语碰撞已消歧

按方案 A 保留现有译文，另出清单。经逐组比对分为三类：

| 类别 | 组数 | 条目数 | 性质 | 处理 |
| --- | --- | --- | --- | --- |
| A 术语碰撞 | 37 | 79 | 英文不同、中文相同 | **20 组已区分**（见第六节 6.1），17 组为同义表述可保留 |
| B 单复数差异 | 29 | 60 | Nectarine / Nectarines | 无需处理 |
| C 源数据同名 | 153 | 335 | 不同来源库同名条目 | 无需处理 |

### 2. 一处跨块译名不一致（1 行）→ 已修复

`2708293 Cracker chips` 原译「咸味饼干片」→ 已修正「饼干片」。

### 3. 源数据拼写错误（2 处）

`Bluberries`（应为 Blueberries）、`Turrnip greens`（应为 Turnip greens）。
译文按正确语义处理，原拼写保留在 `note` 列，源文件未改动。

### 4. 块内内容预判偏差（流程教训，不影响结果）

执行过程中主 agent 两次据 USDA 分类习惯预判块内容（如认定块 027 以沙拉酱为主），
实际内容为饮料、咖啡、酒精饮品等。子 agent 均按实际内容翻译，未套用错误假设；
后续块已改为先抽样核对再派发。

---

## 六、已知问题修复（2026-12-12）

修复脚本 `fix_known_issues.py`，共 **49 处修改**，仅改 `food_name_zh`（及质量级/备注列），
不影响 `food_id`、`amount_per_100g` 或任何元数据列。

### 6.1 术语碰撞消歧（20 组 / 22 行）

| 碰撞 | 原译 | 修正 | food_id |
|---|---|---|---|
| Collards vs Kale | 均译「羽衣甘蓝」 | Collards → 芥蓝 | 170406, 2709576, 168523, 170407, 2709577, 2709578, 2709579 |
| Parmesan grated vs shredded | 均译「磨碎」 | shredded → 切丝 | 173431 |
| Watercress vs Cress | 均译「水田芥」 | Cress → 豆瓣菜 | 2709586, 2709587 |
| Quesadilla vs Enchilada | 均译「奶酪玉米卷饼」 | enchilada → 辣酱玉米卷 | 169854, 169855 |
| Cookie vs Crackers (婴幼儿) | 均译「婴幼儿饼干」 | crackers → 婴幼儿脆饼干 | 2708190 |
| Ham minced vs ground | 均译「绞碎」 | ground → 粗绞 | 2705881 |
| Corn chips vs Tortilla chips | 均译「玉米片」 | tortilla → 墨西哥玉米片 | 2708202, 2708204, 2708212 |
| Rice crackers vs Rice cake | 均译「米饼」 | rice cake → 米制膨化饼 | 2708162 |
| Cookie vs Crackers (NFS/燕麦) | 均译「饼干」 | crackers → 脆饼干 | 2708132, 2708136 |
| Anise vs Fennel | 均译「茴香籽」 | anise → 茴芹籽；fennel → 小茴香籽 | 171316, 171323 |

### 6.2 跨块不一致（1 行）

`2708293 Cracker chips` 原译「咸味饼干片」→ 修正「饼干片」，与全库其余 140 条 cracker 条目一致。

### 6.3 Q3 精修（26 条 → Q2）

全部 26 条 Q3 条目精修为 Q2，译文附英文原词与中文释义：

| food_id | 原译 | 精修后 |
|---|---|---|
| 167782 | Abiyuch，生的 | 非洲山药（Abiyuch），生的 |
| 167783 | Rowal，生的 | 非洲山药（Rowal），生的 |
| 167788 | Nance，罐装，糖浆，沥干的 | 南美酸浆（Nance），罐装，糖浆，沥干的 |
| 167789 | Nance，冷冻，未加糖的 | 南美酸浆（Nance），冷冻，未加糖的 |
| 168106 | Papad | 印度薄脆饼（Papad） |
| 168418 | Pepeao，干的 | 佩佩奥蘑菇（Pepeao），干的 |
| 170078 | Eppaw，生的 | 埃帕乌山药（Eppaw），生的 |
| 170431 | 波伊 | 波伊（夏威夷芋泥） |
| 170849 | 奶酪，port de salut | 奶酪，波尔萨吕（Port de Salut） |
| 170852 | 奶酪，提尔西特 | 奶酪，提尔西特（Tilsit） |
| 171240 | 奶酪，gjetost | 奶酪，棕奶酪（Gjetost） |
| 171246 | 奶酪，neufchatel | 奶酪，纽夏特（Neufchatel） |
| 172176 | 奶酪，brick | 奶酪，砖形奶酪（Brick） |
| 173563 | 油，cupu assu | 油，古普阿苏脂（Cupu assu） |
| 173570 | 油，ucuhuba 脂 | 油，乌库哈巴脂（Ucuhuba） |
| 334720 | 餐厅，拉丁，pupusas con frijoles（豆馅 pupusas） | 餐厅，拉丁，豆馅玉米饼（pupusas con frijoles） |
| 335428 | 豆类，干，Flor de Mayo（0%水分） | 豆类，干，弗洛尔·德·五月豆（0%水分） |
| 335433 | 豆类，干，Carioca（0%水分） | 豆类，干，卡里奥卡豆（0%水分） |
| 747432 | 同 335428 | 同 335428 |
| 747436 | 同 335433 | 同 335433 |
| 2705512 | 利夸多或巴蒂多 | 利夸多或巴蒂多（拉美奶昔） |
| 2705700 | 巴菲或布尔菲，印度甜点 | 巴菲或布尔菲（印度甜点） |
| 2708506 | 弗里托玉米片派 | 弗里托玉米片派（Frito pie） |
| 2708717 | 炸鳕鱼饼，波多黎各风味 | 炸鳕鱼饼（Bacalaitos fritos），波多黎各风味 |
| 2708718 | 阿亚卡斯玉米粽，波多黎各风味 | 阿亚卡斯玉米粽（Hayacas），波多黎各风味 |
| 2710698 | 格鲁格（热啤酒饮） | 格鲁格（Glug，热啤酒饮） |

### 6.4 修复后质量分布

| 等级 | 修复前 | 修复后 | 变化 |
|---|---|---|---|
| Q1 | 11,883 (87.0%) | 11,883 (87.0%) | — |
| Q2 | 1,749 (12.8%) | 1,775 (13.0%) | +26（Q3 精修） |
| Q3 | 26 (0.19%) | 0 (0%) | −26（全部精修） |

### 6.5 验证

`python verify_fix.py`：**16 项全部通过**（行数、ID 顺序/唯一性、英文名保留、
6 列元数据逐行比对、质量级合法、质量分布、无半角逗号）。

---

## 七、复现方式

```bash
cd "Food Info Harmonized Dataset/USDA/translation"

python merge_translations.py                # 合并 28 块译文 → 两份中文 CSV
python gen_review_lists.py                  # 生成复核清单
python -m pytest test_merge_output.py -q    # 19 项不变量校验
```

术语层文件位于 `data/`：`terminology_food.tsv`（925 条）、
`terminology_nutrient.tsv`（251 条）、`terminology_unit.tsv`（8 条）。
逐块译文位于 `chunks/foods_001.zh.tsv` … `foods_028.zh.tsv`。

> AI生成
