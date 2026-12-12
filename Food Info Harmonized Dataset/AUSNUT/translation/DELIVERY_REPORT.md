# AUSNUT 食品数据库中文翻译 — 交付报告

> 生成日期：2026-12-12
> 数据源：`Food Info Harmonized Dataset/USDA/` 同级的 `AUSNUT/`（`foods.csv`、`food_nutrients.csv`）
> 目标语言：简体中文
> 分支：`ausnut-translation`；所有产物写入 `AUSNUT/translation/`，原始 CSV 未改动

---

## 一、交付文件

| 文件 | 内容 | 规模 |
| --- | --- | --- |
| `translation/foods_zh.csv` | 中文食物名 + 英文原名 + 质量级 + 备注 + 原始元数据 | 3,735 行，475 KB |
| `translation/food_nutrients_zh.csv` | 中文营养素名 + 中文单位 + 英文原名 + 原数值 | 134,460 行，7.2 MB |
| `translation/REVIEW_LISTS.md` | 重复译名分类 + Q3 清单（本次均为 0） | — |
| `translation/DESIGN.md` / `PLAN.md` | 规格与实施计划（含冻结的 12 条口径判决） | — |
| `translation/DELIVERY_REPORT.md` | 本报告 | — |
| `translation/data/terminology_*.tsv` | 冻结术语层：食物 884 / 营养素 36 / 单位 4 | — |
| `translation/chunks/foods_001.zh.tsv` … `foods_008.zh.tsv` | 8 块逐块译文（可追溯） | 3,735 行 |
| `translation/data/cross_chunk_divergences.tsv` | 跨块短语级分歧审计结果 | 54 组分歧 |
| `translation/data/fix_audit.tsv` + `fix_audit_log.tsv` | 第十一节术语纠错的规则表与逐行日志 | 7 条规则 / 17 行 |
| `translation/data/fix_drift.tsv` + `fix_drift_log.tsv` | 第十一节短语漂移统一的规则表与日志 | 9 条规则 / 12 行 |
| `translation/data/fix_audit2.tsv` + `fix_audit2_log.tsv` | 第十二节术语回刷与误译修正 | 35 条规则 / 35 行 |
| `translation/data/fix_drift2.tsv` + `fix_drift2_log.tsv` | 第十二节短语漂移统一 | 33 条规则 / 33 行 |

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

**原样保留、逐行校验未改动的字段**：`food_id`、`amount_per_100g`、`publication_date`、
`food_category_id`、`nutrient_count`、`source_database`、`countries`、`name_language`、`unit`。

编码策略：面向 Excel 的两份交付 CSV 为 `utf-8-sig`（含 BOM）；机器读取的分块与术语文件为
`utf-8` 无 BOM、LF 换行。

## 二、翻译范围与结果

| 文本层 | 条目数 | 处理方式 | 覆盖率 |
| --- | --- | --- | --- |
| 食物名 | 3,735 distinct | 8 块串行，单块子 agent 语义翻译，主 agent 逐块独立校验 | 100% |
| 营养素名 | 36 distinct | 术语表锁定，脚本查表套用 | 100%（未映射 0） |
| 单位代码 | 4 distinct | 代码保留，另加 `unit_zh` 列 | 100%（未映射 0） |

单位：`G`、`MG`、`UG`、`kJ` 原样保留，对应中文释义为克、毫克、微克、千焦。

**跨库一致性**：36 个营养素名中 35 个、4 个单位全部继承 `USDA/translation/data/` 的既有译法，
因此同一概念在 USDA 与 AUSNUT 两份交付物中中文名一致。唯一新增条目为
`Sugars, added` → 添加糖（GB 28050-2025 以「糖」指果糖、葡萄糖、蔗糖、麦芽糖、乳糖之和，
添加糖必须与总糖区分）。

## 三、质量分级

| 等级 | 条数 | 占比 | 定义 |
| --- | --- | --- | --- |
| Q1 | 3,518 | 94.2% | 全部实词有确定译法 |
| Q2 | 217 | 5.8% | 主体译出，少数专名/品牌保留拉丁并记入 `note` |
| Q3 | 0 | 0% | 多处不确定、保留英文 —— 本库无此情形 |

Q2 集中于奶酪品种（bocconcini、quark、Jarlsberg）、品牌（Sustagen、Optifast）、
澳式糖果（rocky road、white Christmas）与澳洲原生食材，均有中文音译或意译，保留拉丁名仅供溯源。

## 四、验证证据

### 4.1 逐块校验（`python verify_chunks.py`）

8/8 块 PASS，合计 3,735 行；每块独立检查：行数与 MANIFEST 一致、`food_id` 顺序与源块一致、
4 列结构、无空译文、质量级合法、无 BOM、无 CRLF、中文名内无半角逗号。
质量分布逐块：486/14、459/41、492/8、452/48、450/50、453/47、493/7、233/2（Q1/Q2）。

### 4.2 不变量测试（`python run_tests.py`；本环境未装 pytest，用 shim 驱动）

**19 项全部通过**，包括：

- 行数 3,735、ID 顺序逐行一致、ID 全局唯一；
- 中文译名无空值、中文名内无半角逗号、英文原名逐行回填正确；
- 6 个元数据列逐行字节一致；
- 质量级仅 Q1/Q2/Q3，且分布与翻译阶段冻结值完全一致（防静默降级）；
- 营养值行数 134,460，`amount_per_100g` 与 `food_id` **逐行**比对（非抽样）；
- 36 营养素名与 4 单位 100% 有中文释义；
- 两份源 CSV 的 SHA-256 与运行前基线一致（源文件未改动）。

### 4.3 合并与重复名

`merge_translations.py` 报告 `problems: 0`：无缺失 ID、重复 ID、未映射营养素或单位、非法质量级。
`REVIEW_LISTS.md` 显示重复译名 **0 组**（A 碰撞 0 / B 单复数 0 / C 源重名 0），
Q3 待精修 0 条。

### 4.4 跨块一致性审计（`python check_cross_chunk.py`）

对 9,927 对源/译段落进行短语级比对，剩余 **54 组分歧**（修复前 83 组，其中 9 组为真实漂移，
已由第十一节统一，另有 26 组由第十二节统一），**完整食物名层面 0 组不一致**。
另以 `check_head_words.py` 扫描 3,735 行，检出 30 组「源头部词 → 中文首段」分歧
（如 `bean` 的 16 种品种写法），均为语境合理，详见 `data/head_word_divergences.tsv`。
经逐组判读，剩余项均为语境依赖的合理解释，非错误，例如：

| 英文段 | 多种中文 | 判读 |
| --- | --- | --- |
| `white` | 白(46) / 白米(6) / 白色(4) | 白米、白色为特定食物语境 |
| `chicken` | 鸡肉(87) / 鸡蛋(19) | 后者来自 `Egg, chicken` 的物种限定 |
| `rice` | 米饭(16) / 米(9) / 大米(5) / 米制(1) | 熟米饭、原料米、早餐谷物基料不同 |
| `duck` | 鸭肉(10) / 鸭蛋(3) | 物种限定语境 |
| `sparkling` | 起泡(4) / 气泡(2) | 葡萄酒用「起泡」，饮料用「气泡」 |

## 五、执行中发现并修正的问题

按技能纪律，所有新规则在下一块派发前写入术语表，并回溯重刷受影响行；未留下静默偏差。

| # | 问题 | 修正 | 影响行 |
| --- | --- | --- | --- |
| 1 | `scotch fillet` 误译为「苏格兰菲力」（中文「菲力」指 tenderloin） | 肋眼（肉眼），并冻结澳式肉品分割术语 | 2 |
| 2 | `full strength` 块 001「全强度」/ 块 007「全浓度」漂移 | 统一「全浓度（酒精度…）」 | 4 |
| 3 | `hemp` 系列「大麻籽/火麻籽」混用 | 统一火麻、火麻籽、配火麻 | 6 |
| 4 | `made from dry mix` 制作/调制/冲调混用；`added meat` 添加肉/添加肉类混用 | 统一「用干粉混合物制作」「添加肉」 | 5 |
| 5 | `Ostrich, meat, cooked` 误译为「鸸鹋肉」（鸵鸟≠鸸鹋） | 鸵鸟肉，熟的 | 1 |
| 6 | `Wine, white, de-alcoholised` 误译为「茶，红茶，脱醇」 | 葡萄酒，白，脱醇 | 1 |

合计 19 行修正。第 5、6 项由合并后的重复名分析与「源头部词 → 中文首段」扫描发现，
说明逐块校验、短语级审计、交付前全库扫描三层防线均有独立价值。

## 六、源数据缺陷（原文未改，译文按语义处理并在 `note` 记录）

| 源文本 | 问题 | 处理 |
| --- | --- | --- |
| `Confectionary` | 拼写错误，应为 Confectionery | 糖果甜点 |
| `Fromais frais (fromage frais)` | 首词拼写错误 | 鲜奶酪（fromage frais） |
| `Bulgur (burghul` | 括号未闭合 | 碾碎小麦（burghul） |
| `topside t`、`braun` | 疑似拼写错误 | 按 topside / brawn 语义翻译 |
| `Spirit, all types, cooked` | 烈酒标注 cooked，语义异常 | 按术语表保留「熟的」并记注，不改写源数据 |
| `no fat added` / `no added fat` | 同义语序变体 | 统一「未添加油脂」 |
| `Couscous` / `Cous cous` | 同义拼写变体 | 统一「蒸粗麦粉」 |

## 七、澳洲特有词汇（本次术语层的关键增量）

`Biscuit` 饼干（**覆盖 USDA 表的美式「比司吉」**）、`Capsicum` 甜椒、`Choko` 佛手瓜、
`Rockmelon` 网纹甜瓜、`Paw paw` 番木瓜、`Sultana` 无核葡萄干、`Cordial` 糖浆饮料、
`Muesli` 什锦麦片、`Damper` 澳式炭火面包、`Lamington` 拉明顿蛋糕、`Vegemite` 维吉麦酱、
`Dim sim` 澳式炸点心、`Chiko roll` 奇科卷、`Pikelet` 澳式小圆饼、`Crumpet` 英式烤面饼、
`Prawn` 虾、`Barramundi` 尖吻鲈、`Moreton bay bug` 莫顿湾螯虾，以及澳洲原生食材
卡卡杜李、沃里加尔菠菜、金合欢籽、海蓬子、澳洲檀香果、戴维森李、木蠹蛾幼虫。

## 八、归因与引用

数据版权归 Food Standards Australia New Zealand (FSANZ)，AUSNUT 2011-13，
许可 CC BY 3.0 AU。引用请同时标注原始数据库与：

> Carter, P. (2026). *Food Info Harmonized Food Composition Dataset (v1): four
> national databases in a common schema.* Zenodo. https://doi.org/10.5281/zenodo.21527348

本中文译文为衍生作品，数值与原数据库一致，中文术语不改动任何营养值。

## 九、复现方式

```bash
cd "Food Info Harmonized Dataset/AUSNUT/translation"

python build_terminology.py       # 由 8 份术语零件重建冻结术语层，校验覆盖率
python chunk_foods.py             # 3,735 条 → 8 块 + MANIFEST
python verify_chunks.py           # 逐块结构校验
python check_cross_chunk.py       # 跨块短语级一致性审计
python merge_translations.py      # 合并为两份中文 CSV
python verify_reproducible.py     # 门禁：交付物必须能由 chunk 逐字节重建
python check_head_words.py        # 交付前全库头部词扫描，输出 data/head_word_divergences.tsv
python gen_review_lists.py        # 重复名分类 + Q3 清单
python run_tests.py               # 19 项不变量校验（pytest shim）

# 第十一、十二节修复批（先看影响面，再落盘）
python apply_fixes.py data/fix_audit.tsv --dry-run
python apply_fixes.py data/fix_drift.tsv --dry-run
python apply_fixes.py data/fix_audit2.tsv --dry-run
python apply_fixes.py data/fix_drift2.tsv --dry-run
python build_terminology.py       # 术语零件改动后必须重建
```

术语层零件：`data/_terms_head.tsv`、`_terms_mod.tsv`、`_terms_extra.tsv` …
`_terms_extra9.tsv`；合成结果 `data/terminology_food.tsv`（884 条）。

## 十、已知限制

1. 217 条 Q2 含拉丁专名或品牌，中文为音译/意译，建议专业营养师复核后再用于对外标签。
2. 54 组语境依赖的短语分歧已在 `data/cross_chunk_divergences.tsv` 逐条列出，未强制统一；
   若后续需要四库合并检索，应先按用途确定「白/白米」「起泡/气泡」等口径。
3. `food_category_id`、`name_language`、`countries` 在源数据中全为空，分类信息不可用；
   本译文未补造分类。

## 十一、审查修复批：29 行术语纠错与短语漂移统一（2026-12-13）

交付后的深度审查发现两类问题：一是个别术语条目本身译错（错误会随术语层扩散），
二是跨块短语漂移被误判为「语境依赖」。两批修复**全部经 `apply_fixes.py` 写入 chunk 再合并**，
未直接改交付 CSV；质量级一律不动（Q1 3,518 / Q2 217 不变）。

### 11.1 术语纠错（7 条规则 / 17 行）

规则表 `data/fix_audit.tsv`，日志 `data/fix_audit_log.tsv`。

| 英文 | 原译 | 修正 | 行数 |
| --- | --- | --- | --- |
| Tart, … | 水果挞 | 挞 | 7 |
| Crumble | 酥皮水果烤盘 | 水果酥 | 2 |
| Squash, button | 冬南瓜 | 西葫芦 | 2 |
| Rissole or patty | 肉饼或肉排 | 饼或排 | 2 |
| Spirit, all types | 烈酒（所有类型） | 烈酒，所有类型 | 2 |
| `40009880` Currant | 无核小葡萄干 | 醋栗（加仑），新鲜 | 1 |
| `40007456` Pretzels | 脆饼 | 椒盐卷饼，加盐 | 1 |

### 11.2 短语漂移统一（9 条规则 / 12 行）

规则表 `data/fix_drift.tsv`，日志 `data/fix_drift_log.tsv`。这 9 组此前被当作「语境依赖」保留，
复核后确认是同一概念的两种写法，按语料多数写法统一：

| 英文 | 原译 | 修正 | 行数 |
| --- | --- | --- | --- |
| recommended dilution | 推荐稀释比例 | 建议稀释倍数 | 2 |
| muesli or snack | 什锦麦片或零食， | 什锦麦片或零食型， | 2 |
| infant snack | 棒状， | 棒状食品， | 2 |
| prepared with water | 用水调制 | 用水调配 | 1 |
| high protein | 高蛋白质 | 高蛋白 | 1 |
| instant dry mix | 速溶干粉混合物 | 速溶干粉 | 1 |
| `40010402` snack | 零食， | 零食型， | 1 |
| `40009222` whole | 整， | 整颗， | 1 |
| `40010209` whole | 整， | 整只， | 1 |

### 11.3 术语层同步

错误若只改行、不改术语层，重新翻译时会回归。因此同步修正术语零件：

| 零件 | 条目 | 原值 | 现值 |
| --- | --- | --- | --- |
| `_terms_head.tsv` | Tart | 水果挞 | 挞 |
| `_terms_head.tsv` | Crumble | 酥皮水果烤盘 | 水果酥 |
| `_terms_head.tsv` | Currant | 无核小葡萄干 | 醋栗（加仑） |
| `_terms_head.tsv` | Silverbeet | 银甜菜 | 牛皮菜（Silverbeet） |
| `_terms_head.tsv` | Squash | 冬南瓜 | 西葫芦 |
| `_terms_head.tsv` | Rissole or patty | 肉饼或肉排 | 饼或排 |
| `_terms_extra5.tsv` | pretzels | 脆饼 | 椒盐卷饼 |

重建后 `terminology_food.tsv` 878 → 879 条，覆盖率门禁通过。

> 补记：本节原记录「`_terms_head.tsv` 新增短语行 `Currant, dried` → 无核小葡萄干」，
> 复核发现该行并未真正写入零件文件（合成表 879 条中无此键）。第十二节已将其补入
> `_terms_extra9.tsv`，并回刷了 `Silverbeet` 的两行遗留（术语已改、行未回刷）。

### 11.4 验证

| 门禁 | 结果 |
| --- | --- |
| `verify_reproducible.py` | 2/2：交付物可由 chunk 逐字节重建（foods `bc8429c8833f088a`） |
| `run_tests.py` | 19/19 |
| `merge_translations.py` | `problems: 0` |
| `check_cross_chunk.py` | 完整食物名层面 0 组不一致；短语分歧 83 → 76 组 |
| `check_head_words.py` | 30 → 29 组，均为语境合理 |

## 十二、漏译/误译复核批：68 行（2026-12-13）

USDA 修复校验完成后，对 AUSNUT 做同口径复核。四步方法（全部只读筛查 → 判读 → 规则表落盘）：

1. **机器筛查**：中文名内的纯 ASCII 段落、无汉字行、英文数字集合与中文不一致、括号数不一致、
   Q2 缺备注 —— 五项均为 **0**，即**本库不存在漏译**。
2. **术语层合规审计**：源段落整段等于术语键、但译文未采用术语 zh 的共 76 条 / 399 行；
   逐条判读后，凡 `note` 已说明的属有意偏离，其余为术语层改动后未回刷（违反技能规则 5）。
3. **段落级多译审计**：同一英文段落对应多个中文段落的 95 组，按语料多数写法区分
   「真实漂移」与「语境依赖」。
4. **同类行抽查**：物种、部位与切割、蛋类、饮品等高风险族逐行比对。

结论：漏译 0 处；误译与漂移共修复 **68 行**（`fix_audit2.tsv` 35 行 + `fix_drift2.tsv` 33 行），
全部经 `apply_fixes.py` 写入 chunk 后重新合并，未直接改交付 CSV；质量级一律不动。

### 12.1 术语层已冻结但行未回刷（24 行）

| 英文 | 原译 | 修正 | 行数 |
| --- | --- | --- | --- |
| `dairy` | 乳制 | 乳制品 | 10 |
| `Silverbeet` | 银甜菜 | 牛皮菜（Silverbeet） | 2 |
| `Sugar snap pea` | 甜豌豆 | 甜脆豌豆 | 2 |
| `Watercress` | 水田芥 | 西洋菜 | 2 |
| `stir-fry strips` | 炒制用条状 | 炒制肉条 | 2 |
| `creamy` | 奶油型 / 奶油基 | 奶油状 | 2 |
| `Tarte tatin` | 翻转苹果塔 | 翻转苹果挞 | 1 |
| `rib` | 肋部 | 肋肉（肋排） | 1 |
| `purchased cooked` | 购买熟制品 | 购买时已熟 | 1 |
| `protein increased` | 蛋白质增加 | 蛋白质提高 | 1 |

### 12.2 误译（11 行）

| 英文 | 原译 | 修正 | 判据 |
| --- | --- | --- | --- |
| `Rice, brown/white/wild, uncooked`、`Rice, flavoured, instant dry mix` | 米饭，… | 大米，… | 未烹制或干粉形态的米不是米饭；与 USDA 锁定译法「大米」一致 |
| `Salmon patty or cake` | 鱼饼，三文鱼 | 三文鱼鱼饼 | 与 `Fish patty or cake`（鱼饼）头部重名，`note` 本已作三文鱼鱼饼 |
| `Vanilla, artificial` | 香草味，人工合成 | 人造香草精 | artificial vanilla 指香精制品，非风味描述 |
| `Butter &/or dairy blend` | 黄油及或乳制品混合物 | 黄油和/或乳制品混合物 | 「及或」非中文；全库 `&/or` 一律作「和/或」 |
| `Onion, mature, red skinned` | 成熟（陈化） | 成熟 | 洋葱的 mature 指采收成熟，其余 4 行均作「成熟」 |
| `Egg, quail / Egg, emu`（熟） | 鹌鹑 / 鸸鹋 | 鹌鹑蛋 / 鸸鹋蛋 | 与同名生食行统一 |
| `Coconut, cream, reduced fat` | 椰浆，减脂 | 椰子，椰浆，减脂 | 与 `Coconut, cream` 其余行保持头部结构 |

### 12.3 短语漂移统一（26 组 / 33 行）

| 英文段 | 统一为 | 行数 |
| --- | --- | --- |
| `schnitzel` | 炸肉排（源词保留在 `note`） | 3 |
| `diced/stir-fry strips` | 切丁或炒制肉条 | 2 |
| `purchased par-cooked or instant` | 购买时半熟或速食 | 2 |
| `mycoprotein/fungus base` | 菌蛋白或真菌基 | 2 |
| `protein (soy/wheat/pea) base` | 蛋白质（大豆、小麦或豌豆）基 | 2 |
| `with tofu` | 配豆腐 | 2 |
| `canned in water` | 水浸罐装 | 1 |
| `sandwich` + `cream filling` | 三明治型 + 奶油夹馅 | 1 |
| `rolled` | 片状 | 1 |
| `dairy alternative` | 乳制品替代品 | 1 |
| `premium or rich (~15% fat)` | 优质或浓郁（脂肪约15%） | 1 |
| `fast food style` | 快餐型 | 1 |
| `processed luncheon meat` | 再制午餐肉 | 1 |
| `puree or stewed` | 泥状或炖煮 | 1 |
| `fish or seafood` | 鱼肉或海鲜 | 1 |
| `bacon/ham & vegetable` | 培根或火腿与蔬菜 | 1 |
| `stuffed` | 填馅 | 1 |
| `haloumi (halloumi)` | 哈罗米（halloumi） | 1 |
| `with honey & lemon sauce` | 配蜂蜜与柠檬酱 | 1 |
| `containing aspartame/acesulfame-potassium` | 含阿斯巴甜或安赛蜜 | 1 |
| `chocolate or coffee flavoured` | 巧克力或咖啡味 | 1 |
| `filled` | 夹馅 | 1 |
| `curry style` | 咖喱风味 | 1 |
| `wheat bran` | 小麦麸 | 1 |
| `steak/fillet` | 肉排或里脊（肉柳） | 1 |
| `with grains` | 配谷物 | 1 |

### 12.4 术语层同步（879 → 884）

| 零件 | 条目 | 原值 | 现值 |
| --- | --- | --- | --- |
| `_terms_head.tsv` | Watercress | 水田芥 | 西洋菜 |
| `_terms_extra7.tsv` | protein increased | 蛋白质强化 | 蛋白质提高 |
| `_terms_extra8.tsv` | mochi | 麻糬 | 麻薯 |
| `_terms_extra9.tsv`（新增零件） | `rice, uncooked` | — | 大米 |
| | `vanilla, artificial` | — | 人造香草精 |
| | `tea, black` | — | 红茶 |
| | `currant, dried` | — | 无核小葡萄干 |
| | `salmon patty or cake` | — | 三文鱼鱼饼 |

`watercress` 依 USDA 审查锁定条目统一为「西洋菜」；`tea, black` 单列条目，避免 `black` → 黑
在茶类上回归；`protein increased` 由「强化」改为「提高」（强化指外源添加，此处为含量声称）。

### 12.5 判读为语境依赖、保留不改

`sandwich` 三明治型/三明治（后者为头部词）、`emu` 鸸鹋蛋/鸸鹋肉、`citrus` 柑橘/柑橘类
（柑橘果酱头部已含「柑橘」）、`turkish` 土耳其/土耳其式（面包 vs 咖啡）、`golden` 金黄/金黄色
（糖浆 vs 西葫芦品种）、`rice` 米饭/米/大米/米制、`chicken` 鸡肉/鸡蛋、`white` 白/白米/白色、
`sparkling` 起泡/气泡、`natural` 原味/天然、`microwaved` 微波/微波加热（并列烹调法用短形）。
这些组保留在 `data/cross_chunk_divergences.tsv`，供四库合并时统一口径。

### 12.6 验证

| 门禁 | 结果 |
| --- | --- |
| `verify_reproducible.py` | 2/2：交付物可由 chunk 逐字节重建（foods `e1d7c050562fdf76`、nutrients `492bdcf0b32eb5e9`） |
| `run_tests.py` | 19/19 |
| `verify_chunks.py` | 8/8 块 PASS，3,735 行 |
| `merge_translations.py` | `problems: 0` |
| `check_cross_chunk.py` | 9,927 对段落；短语分歧 76 → 54 组；完整食物名层面 0 组不一致 |
| `check_head_words.py` | 29 → 30 组（新增 `Rice` 的「大米」写法），均为语境合理 |
| `gen_review_lists.py` | A 术语碰撞 / B 单复数 / C 源重复 均 0 组；Q3 0 行 |
| 质量级 | Q1 3,518 / Q2 217 / Q3 0（与修复前一致） |
