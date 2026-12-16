# CoFID 简体中文翻译 — 独立语义审计报告

- 审计日期：2026-12-16
- 分支：`cofid-audit`（审计起点提交 `64f4953`；修复后已重新合并）
- 审计对象：`foods_zh.csv`（2,886 条食物名）、`food_nutrients_zh.csv`（95,549 行）、
  CoFID 术语层、合并/校验脚本、既有门禁与交付报告声明
- 审计计划：`audit/AUDIT_PLAN.md`
- 审计快照：`audit/audit_00N.md`、`audit/audit_B1a.md`、`audit/audit_B1b.md`、
  `audit/audit_B2.md`、`audit/audit_B3.md`、`audit/findings_*.tsv`
  （快照记录审计时状态：术语 2,042 条、Q1 2,695 / Q2 191；最终状态以本报告、`DELIVERY_REPORT.md`
  与重建后的磁盘文件为准：术语 2,069 条、Q1 2,693 / Q2 193）
- 源数据只读：`CoFID/foods.csv`、`CoFID/food_nutrients.csv` 的 SHA-256 与
  `data/source_checksums.txt` 基线一致（`audit/check_audit_coverage.py` 已验证），源 CSV 未改动

## 1. 结论摘要

- **全量覆盖，非抽样**：A1–A6 逐块审计 2,886/2,886 行食物译文；B1a/B1b 逐条审计当时
  2,042/2,042 条食物术语（各 1,021 条）；B2 审计 36/36 个营养素名与 5/5 个单位并脚本全量校验
  95,549 行营养值；B3 复跑全部 9 个门禁脚本、核对交付报告 14 项数字声明、扫描全库 2,886 行模式；
  `audit/check_audit_coverage.py` 校验 findings 格式、food_id 归属与源文件校验和，problems = 0。
- **发现总数 165 条**（S1 14 / S2 95 / S3 56）：
  - A1–A6 分块语义审计 91 条（S1 9 / S2 69 / S3 13）；
  - B1a/B1b 食物术语审计 51 条（S1 5 / S2 17 / S3 29）；
  - B2 营养素/单位命名审计 15 条（S2 7 / S3 8，全部为四库共有的国标命名差异，需四库同步）；
  - B3 元审计 8 条（S2 2 / S3 6）。
- **复核与处置**：除 B2 15 条暂缓（四库同步政策，不在 CoFID 单库修改）与 B3 元发现按第 3 节
  分别处置外，A1–A6 与 B1a/B1b 共 **142 条语义/术语发现经主代理逐条复核全部确认，0 条驳回**。
  跨块/跨半区重复发现（同一术语或同一行被多次上报）合并实施，最终落到：
  - **74 处**现有术语部件条目修订（10 个 `data/_terms_*.tsv` 文件）；
  - 新建 `data/_terms_extra14.tsv`，新增 **27 条**组合/短语条目；
  - `data/_context_dependent.tsv` 的 brown 规则同步为「棕色面粉 / 棕色恰巴提面粉」；
  - `backfill_audit.py` 回填 **167 行**（165 行改译文 + 2 行仅调整等级；其中 5 行 Q1 新增 note，
    2 行等级调整行同步写入 note），全部经 `chunks/*.zh.tsv` 修改并重新合并；
  - 质量级：Q1 2,695 / Q2 191 / Q3 0 → **Q1 2,693 / Q2 193 / Q3 0**（`test_merge_output.py`
    的 `EXPECTED_GRADES` 已同步冻结）。
- **修复后全部门禁通过**：
  `verify_chunks.py` 6/6、`check_terminology_compliance.py` 7,777 次匹配 / 1,825 个术语 / 0 违规、
  `check_cross_chunk.py` 6,020 对 / 2 个语境依赖分歧（`whole`、`kofta`）、`check_head_words.py`
  104 组（逐组复核，见第 6 节）、`check_same_en.py` 0 组、`review_duplicates.py` A 0 / B 0 /
  C 2 组 4 行、`run_tests.py` 19/19、`verify_reproducible.py` 2/2 逐字节一致、`merge_translations.py`
  problems = 0。

| 指标 | 审计前 | 审计修复后 |
| --- | --- | --- |
| 食物译文行 | 2,886 | 2,886 |
| 质量级 Q1 / Q2 / Q3 | 2,695 / 191 / 0 | 2,693 / 193 / 0 |
| 食物术语条数 | 2,042（组合 460 / 短语 898 / 单词 683 / 审查锁定 1） | 2,069（组合 486 / 短语 900 / 单词 682 / 审查锁定 1） |
| 覆盖记录 `terminology_overrides.tsv` | 47 | 47 |
| 术语合规违规行 | 0 | 0 |
| 本轮审计回填行数 | — | 167（累计回填 85 + 167 = 252 行） |

## 2. 审计来源、覆盖与计数

### 2.1 各审计段计数

| 审计段 | 对象与规模 | 覆盖 | 发现 | S1 | S2 | S3 | 主要类型 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| A1 `audit_001.md` | 块 001，500 行 | 500/500 全量 | 10 | 4 | 5 | 1 | 误译 6、漏译 2、术语表错误 2 |
| A2 `audit_002.md` | 块 002，500 行 | 500/500 全量 | 12 | 1 | 9 | 2 | 术语不一致 5、误译 3、质量级不当 2、物种部位错配 1、疑似源文缺陷 1 |
| A3 `audit_003.md` | 块 003，500 行 | 500/500 全量 | 27 | 1 | 25 | 1 | 术语不一致 11、增译 10、误译 5、物种部位错配 1 |
| A4 `audit_004.md` | 块 004，500 行 | 500/500 全量 | 12 | 1 | 9 | 2 | 术语不一致 7、术语表错误 2、误译 1、漏译 1、增译 1 |
| A5 `audit_005.md` | 块 005，500 行 | 500/500 全量 | 9 | 0 | 5 | 4 | 术语不一致 5、疑似源文缺陷 2、术语表错误 1、漏译 1 |
| A6 `audit_006.md` | 块 006，386 行 | 386/386 全量 | 21 | 2 | 16 | 3 | 术语表错误 9、术语不一致 7、误译 5 |
| B1a `audit_B1a.md` | 术语表前半，1,021 条 | 1,021/1,021 全量 | 27 | 4 | 11 | 12 | 误译 12、术语不一致 9、疑似源文缺陷 3、漏译 2、术语表错误 1 |
| B1b `audit_B1b.md` | 术语表后半，1,021 条 | 1,021/1,021 全量 | 24 | 1 | 6 | 17 | 误译 10、术语不一致 10、漏译 2、术语表错误 1、增译 1 |
| B2 `audit_B2.md` | 营养素 36 + 单位 5，营养表 95,549 行 | 36/36、5/5、95,549/95,549 | 15 | 0 | 7 | 8 | 术语表错误（营养命名）15 |
| B3/meta `audit_B3.md` | 9 个门禁脚本、14 项交付声明、全库 2,886 行模式扫描 | 9/9、14/14、2,886/2,886 | 8 | 0 | 2 | 6 | 门禁缺口 2、覆盖盲区 1、解析缺陷 1、断言过强 1、不变量缺口 1、文档不一致 1、复核留痕缺失 1 |
| **合计** | | | **165** | **14** | **95** | **56** | |

### 2.2 按 issue_type 汇总（165 条）

| issue_type | 条数 |
| --- | --- |
| 术语不一致 | 54 |
| 误译 | 42 |
| 术语表错误（含 B2 15 条） | 31 |
| 增译 | 12 |
| 漏译 | 8 |
| 疑似源文缺陷 | 6 |
| 物种部位错配 | 2 |
| 质量级不当 | 2 |
| 元审计类（门禁缺口 2、覆盖盲区 1、解析缺陷 1、断言过强 1、不变量缺口 1、文档不一致 1、复核留痕缺失 1） | 8 |

- B1a/B1b 的 51 条全部落在当时 2,042 条食物术语表上；B2 的 15 条全部为营养素命名，没有
  映射、数值、编码层面的缺陷（`audit/b2_check.py` 字节级重建 95,549 行与交付表一致）。
- 子代理全程只读，仅允许新建 `audit/` 下的 findings 与报告；主代理逐条对照源文、术语表、
  营养值与上下文复核后统一实施修复。

## 3. 主代理复核结论与处置

### 3.1 语义与食物术语发现（142 条）

- A1–A6（91 条）与 B1a/B1b（51 条）全部复核确认，**0 条驳回**。
- 同一问题在分块审计与术语审计中重复出现（如 Carbonnade、Hot pot、Currants、Butteroil、
  Dripping、Scampi、Pesto、Blackcurrant juice drink/squash、Flan case、Whopper、Toad in the hole 等）
  只实施一次；最终修复范围以第 4 节为准。
- 每条发现均给出英文原文、当前中文译文与具体错点；低置信度或证据不足的疑点没有写入 findings，
  列在各自 `audit_*.md` 的「不确定项」中（处置摘要见第 8 节）。

### 3.2 B2 营养素/单位命名发现（15 条：S2 7 / S3 8）

- 全部为术语表错误类命名建议，涉及四库共享营养素术语：
  - 维生素 B6 / B12 的中文写法不加连字符；
  - 饱和/单不饱和脂肪酸语序、`Total lipid (fat)` 主名、`Carbohydrate, by difference`
    →碳水化合物（减法）；
  - 烟酸、泛酸、生物素、维生素 K 的国标命名/括注；
  - 维生素 A、维生素 D 括注排版与空格；
  - 矿物质括号元素符号与 B 族维生素体例统一。
- **处置：暂缓，不在 CoFID 单库修改。** 这些译法与 USDA/AUSNUT/Ciqual 术语层一致，单改 CoFID
  会破坏四库术语一致性；待四库统一裁决后同步修改。本轮未修改 `terminology_nutrient.tsv` 与
  `terminology_unit.tsv`（仍为 36 / 5 条），`food_nutrients_zh.csv` 95,549 行与审计前逐字节一致
  （SHA-256 前 16 位 `87bde03ba3a7211d`，5,192,115 B）。
- B2 同时确认：单位 5/5 正确；`food_id`、`nutrient_name_en`、`unit`、`amount_per_100g` 逐行
  0 差异；KCAL/kJ 配对 2,853/2,853；无空译文、无透传、无未映射、无外键缺失。

### 3.3 元审计发现（meta，8 条：S2 2 / S3 6）处置

| # | 发现（severity） | 处置 |
| --- | --- | --- |
| 1 | `check_cross_chunk.py` 只配对逗号片段数相等的行；审计时 822 行（28.5%）未进入配对（S2，覆盖盲区） | 已在本报告第 7 节与 `DELIVERY_REPORT.md` 明确声明该局限；锁定术语由 `check_terminology_compliance.py` 最长匹配重放兜底（0 违规）。按锁定术语对齐的补充扫描列为后续建议 |
| 2 | 三个脚本用 `split("\t")` 读源块，含引号的 2 行（9011879、9011884）被读成带外层引号的字符串（S3，解析缺陷） | 记录在案；对照实验 `csv.reader` 重放为 7,819 次匹配（现脚本 7,816 次，差 3 次，违规同为 0），`verify_chunks.py` 不受影响；本轮未改脚本 |
| 3 | `test_merge_output.py` 的 `EXPECTED_GRADES` 冻结为 2,695/191，审计改级会令测试失败（S2，断言过强） | **已修**：按审计结论调整 2 行为 Q2 后，同步更新为 `{"Q1": 2693, "Q2": 193}` 并重跑 19/19 通过 |
| 4 | 19 项不变量缺口：数字/百分比序列保留（9013813 合法白名单）、拉丁残留须带 note、ASCII 引号、合规重放未纳入测试（S3） | 记录为后续测试加固建议（本轮未新增断言，避免扩大改动范围）；白名单项与现状已在 `audit_B3.md` 说明 |
| 5 | `merge_translations.py` problems 非空时仍退出码 0（S3，门禁缺口） | 记录为后续脚本加固建议 |
| 6 | `check_terminology_compliance.py` violations 非空时不返回非零退出码（S3，门禁缺口） | 记录为后续脚本加固建议 |
| 7 | `DESIGN.md` 第 26 行写 overrides「46 条」，与磁盘/其他处 47 条不一致（S3，文档不一致） | **已修**：`DESIGN.md` 已改为 47 条，并同步更新术语总数与分布 |
| 8 | `DELIVERY_REPORT.md` 称头部词 102 组已逐组复核，但磁盘缺少复核结论留痕（S3，复核留痕缺失） | **已补**：本报告第 6 节记录审计前后 102→104 组的复核口径与变化明细；`DELIVERY_REPORT.md` 已同步更新 |

## 4. 本轮统一实施修复

### 4.1 术语层修订

**（1）现有部件条目修订：74 处**

| 部件文件 | 修改条数 | 代表性修订 |
| --- | --- | --- |
| `_terms_food.tsv` | 12 | Gourd→瓜类；green bean→四季豆；chicken vindaloo→鸡肉文达卢（vindaloo）；Crumble→酥粒（crumble）；Blackcurrant juice drink/squash→黑醋栗果汁饮料/浓缩果汁；Gherkins→小黄瓜；Toad in the hole→面糊烤香肠（toad in the hole）；Flan case→挞壳（flan case）；Rissoles→煎炸饼（rissole）；Nut cutlets→坚果排；Pakora/bhajia→帕科拉/巴吉（pakora/bhajia）；Scampi→海螯虾（scampi） |
| `_terms_mod.tsv` | 8 | in crumbs / coated in crumbs→裹面包屑；flaky→千层酥皮；cheese topping→奶酪顶料；white fish→白肉鱼；oven ready→烤箱用（免油炸）；made up 改为短语；with vegetable oil→加植物油 |
| `_terms_phrase.tsv` | 9 | Flour, wheat, brown→棕色面粉；Whiting, in crumbs→裹面包屑牙鳕；Fishcakes, white fish→白肉鱼饼；Bhaji, green bean→四季豆巴吉；Sweetcorn, baby→玉米笋；Pork, hand→猪前腿（hand）；Tea, Chinese, leaves→中式散叶茶；Scampi, coated in/in breadcrumbs→裹面包屑海螯虾（scampi） |
| `_terms_extra1.tsv` | 7 | Currant buns→葡萄干小圆面包；Milk, human, colostrum→人初乳；Milk, human, transitional→过渡期母乳；Flour, chapati, brown→棕色恰巴提面粉；groats→去壳谷物粒（groats）；Dripping, beef→牛脂（dripping）；fried in beef dripping→用牛脂煎炸 |
| `_terms_extra3.tsv` | 7 | Beans, cluster→瓜尔豆；Currants→无核小葡萄干；mashed with reduced fat spread→加减脂涂抹酱捣碎；Peas, marrowfat / marrowfat→大粒豌豆（marrowfat）；Potato wedges / potato wedges→薯角 |
| `_terms_extra5.tsv` | 7 | Coco fritters→芋头煎饼（coco）；Red pea loaf→红芸豆烤糕；weighed with skin and top→连皮与冠芽称重；Laverbread→威尔士海藻酱（laverbread）；duchesse→公爵夫人马铃薯（duchesse）；bhindi subji→秋葵（bhindi subji）；Passion fruit juice→百香果汁 |
| `_terms_extra6.tsv` | 3 | Butteroil→无水黄油（butteroil）；weighed with skin and bones→连骨连皮称重；with water→用水冲调 |
| `_terms_extra7.tsv` | 3 | Creme egg→奶油夹心巧克力蛋（Creme egg）；Fruit pastilles→水果软糖；grilled lean→烧烤，瘦 |
| `_terms_extra8.tsv` | 9 | flaky pastry→千层酥皮；Carbonnade of Beef→啤酒炖牛肉（carbonnade）；Hot pot→炖锅（hot pot）；Corned beef hash→咸牛肉炒土豆丁（hash）；Meat samosas→肉馅咖喱角；Meat spread→肉涂抹酱；Stir-fry beef with green peppers and blackbean sauce→青椒豆豉酱炒牛肉；stir-fried with peppers in black bean sauce→配甜椒豆豉酱炒制；Whopper→皇堡 |
| `_terms_extra10.tsv` | 9 | short pastry→酥皮；with dumplings→配面团子（dumpling）；coated with breadcrumbs→裹面包屑；Bacon loin steaks→培根里脊排（bacon loin steaks）；fish topped→鱼顶料；chicken topped→鸡肉顶料；meat topped→肉顶料；made with lean lamb→用瘦羊肉制作；made with lean pork→用瘦猪肉制作 |

**（2）新增 `data/_terms_extra14.tsv`：27 条**

- 组合 26 条、短语 1 条，均为 `foods.csv` 真实连续片段，无冲突：
  `fried, without fat`→无油煎；`Chard, Swiss`→瑞士甜菜；`Gourd, karela`→苦瓜；
  `Pears, Nashi`→纳西梨；`Flour, wheat, white, plain`→普通白面粉；`Buckwheat, groats`→荞麦米；
  `Fennel, Florence`→球茎茴香（佛罗伦萨茴香）；`Avocado, Hass`→哈斯鳄梨；`Plums, Victoria`→维多利亚李；
  `Melon, Honeydew`→蜜瓜；`Potatoes, duchesse`→公爵夫人马铃薯（duchesse）；
  `Curry, dudhi, kofta`→咖喱，瓠瓜（dudhi），科夫塔丸；`Roulade, spinach`→菠菜卷（roulade）；
  `Wine, rose, medium`→桃红葡萄酒，半干；`Wine, white, medium`→白葡萄酒，半干；
  `Sherry, medium`→雪莉酒，半甜；`Chicken, corn-fed, raw, skin only`→鸡皮，玉米饲养，生的；
  `weighed with fat, skin and bone`→连脂肪、皮与骨称重；`Flan case, pastry`→酥皮挞壳；
  `Flan case, sponge`→海绵蛋糕挞壳；`stuffed with beef, rice and vegetables`→以牛肉、米饭与蔬菜为馅；
  `Pesto, red`→红香蒜酱（red pesto）；`Pesto, green`→青酱（pesto）；
  `Chicken soup, cream of`→奶油鸡汤；`Soup, minestrone`→意式杂菜汤；
  `Soup, instant, dried, as purchased`→速溶汤，干制，按采购状态；
  `40% volume`→酒精度 40%（体积分数）。

**（3）语境规则与重建结果**

- `data/_context_dependent.tsv`：`Flour, wheat, brown` 与 `Flour, chapati, brown` 规则同步为
  「棕色面粉 / 棕色恰巴提面粉」，避免与新增组合冲突。
- `build_terminology.py` 重建成功：食物术语 **2,069** 条（组合 486 / 短语 900 / 单词 682 / 审查锁定 1），
  覆盖记录 **47** 条，语境词排除 5 个，出现次数 ≥2 的 964 个片段全部覆盖，营养素 36、单位 5。

### 4.2 行回填与修正表

`backfill_audit.py`（`food_id -> (food_name_zh, quality_grade, note)`，167 条映射）：
`rows patched: 167 / 167 mapped`。分布：001 11 行、002 22 行、003 60 行、004 29 行、005 10 行、
006 35 行，合计 **167 行** = **165 行改译文** + **2 行仅调整等级**（9013315、9013588）；
7 行 note 发生变化：上述 2 行等级调整写入 `Patra leaves`、`Matoki`，以及 5 行 Q1 保留音译名新增 note
（9019522 `hot pot`、9019567/9019568 `vindaloo`、9019635/9019636 `toad in the hole`）。
来源：146 行为术语重建后合规扫描报出的违规行，19 行为合规脚本子串盲区（如「薯角」是「马铃薯角」子串、
旧译文已含新词或无需新词）由主代理逐行人工核对补入。

| 问题类别 | 修订（术语 → 回填译文，含代表 ID） | 回填行数/证据 |
| --- | --- | --- |
| 英式菜品/食品误译 | Carbonnade of Beef→啤酒炖牛肉（carbonnade）（9019558）；Hot pot→炖锅（hot pot）（9019522）；Corned beef hash→咸牛肉炒土豆丁（hash）（9019572）；Laverbread→威尔士海藻酱（laverbread）（9015190）；Fruit pastilles→水果软糖（9017824）；Creme egg→奶油夹心巧克力蛋（Creme egg）（9017763）；Butteroil→无水黄油（butteroil）（9017001）；Dripping, beef→牛脂（dripping）（9017487）；fried in beef dripping→用牛脂煎炸（9013613）；Beans, cluster→瓜尔豆（9013080）；Buckwheat, groats→荞麦米（9011006） | 各 1 行，共 11 行；均锁定术语与译文一致 |
| 虾/鱼/种属与词条误译 | Scampi 及 two breadcrumb 条目→裹面包屑海螯虾（scampi）（9016409、9016442、9016443）；Gourd, karela→苦瓜（9013252）；Fennel, Florence→球茎茴香（佛罗伦萨茴香）（9013241、9013542）；Currants→无核小葡萄干（9014074）；Currant buns→葡萄干小圆面包（2 行）；Coco fritters→芋头煎饼（coco）（9015722）；Red pea loaf→红芸豆烤糕（9015853） | Scampi 3 行；Fennel, Florence 2 行；Currant buns 2 行；其余各 1 行 |
| 汤、酱、菜名与称谓 | Pesto, red/green→红香蒜酱（red pesto）/青酱（pesto）（9017623、9017622）；Soup, minestrone→意式杂菜汤（9017711、9017810）；Chicken soup, cream of→奶油鸡汤（9017697）；Soup, instant, dried, as purchased→速溶汤，干制，按采购状态（9017653）；Blackcurrant juice drink/squash→黑醋栗果汁饮料/浓缩果汁（9017737、9017845）；chicken vindaloo→鸡肉文达卢（vindaloo）（9019567、9019568）；Whopper→皇堡（9019514）；咖喱秋葵（bhindi subji）（9015627） | 鸡类汤/杂菜汤/黑醋栗各 2 行；其余各 1 行 |
| 头部词重复与品种组合补齐 | 棕色面粉口径：Flour, wheat, brown→棕色面粉（2 行）、棕色恰巴提面粉（1 行）、普通白面粉，软质（1 行）；Hass→哈斯鳄梨（2）；Victoria→维多利亚李（4）；Nashi→纳西梨（2）；Honeydew→蜜瓜（2）；Chard, Swiss→瑞士甜菜（2）；Sweetcorn, baby→玉米笋（2）；Gherkins→小黄瓜（2）；green bean→四季豆（2）；duchesse→公爵夫人马铃薯（duchesse）；Roulade, spinach→菠菜卷（roulade）；Nut cutlets→坚果排（3）；Flan case pastry/sponge→酥皮挞壳/海绵蛋糕挞壳（2） | 品种/头部词修订 30+ 行；棕色面粉口径 4 行；逐个见 `backfill_audit.py` |
| 烹饪/称重/状态修饰语统一 | with vegetable oil→加植物油（15）；in crumbs / coated in crumbs / coated with breadcrumbs / Whiting, in crumbs 等→裹面包屑（15 处含该词）；Crumble→酥粒（crumble）（9）；Rissoles→煎炸饼（rissole）（8）；Pakora/bhajia→帕科拉/巴吉（pakora/bhajia）（8）；Toad in the hole→面糊烤香肠（toad in the hole）（2）；cheese topping→奶酪顶料（2）；fish/chicken/meat topped→鱼/鸡肉/肉顶料（3）；oven ready→烤箱用（免油炸）（2）；flaky/flaky pastry→千层酥皮（3 行含该词）；weighed with skin and top→连皮与冠芽称重（9014377）；weighed with fat, skin and bone→连脂肪、皮与骨称重（2）；weighed with skin and bones→连骨连皮称重（5 行含该词）；made with lean lamb/pork→用瘦羊肉/瘦猪肉制作（9019585、9019668）；with water→用水冲调（9017163）；mashed with reduced fat spread→加减脂涂抹酱捣碎（9013554）；fried, without fat→无油煎（9012962）；grilled lean→烧烤，瘦（9018531） | 上述计入 165 行改译文；总计 167 行 |
| 酒类/度数/乳类/其他术语 | Milk, human, colostrum→人初乳、Milk, human, transitional→过渡期母乳（9012038、9012039）；Sherry, medium→雪莉酒，半甜（9017236）；Wine, rose/white, medium→半干（9017754、9017756）；40% volume→酒精度 40%（体积分数）（9017247）；Passion fruit juice→百香果汁（9014285）；Tea, Chinese, leaves→中式散叶茶（9017170）；Chicken, corn-fed, raw, skin only→鸡皮，玉米饲养，生的（9018302）；stuffed with beef, rice and vegetables→以牛肉、米饭与蔬菜为馅（9019632）；Meat samosas→肉馅咖喱角（9019326）；Meat spread→肉涂抹酱（9019506）；Stir-fry beef with green peppers and blackbean sauce→青椒豆豉酱炒牛肉（9019460）；stir-fried with peppers in black bean sauce→配甜椒豆豉酱炒制（9019570）；Bacon loin steaks→培根里脊排（bacon loin steaks）（9019644）等，其余单行见 `backfill_audit.py` | 多为 1–2 行 |
| 等级与 note 修正 | 9013315 帕特拉叶，生的：Q1→Q2，note `Patra leaves`；9013588 马托基芭蕉，无盐水煮：Q1→Q2，note `Matoki`；5 行 Q1 仅新增 note（9019522 `hot pot`、9019567/9019568 `vindaloo`、9019635/9019636 `toad in the hole`） | 2 行等级调整；5 行 Q1 note 新增；旧有 note 保留 |

- 合计回填 **167 行**（累计历史回填 85 行 + 本轮 167 行 = **252 行**）。所有修改都落在
  `chunks/foods_00N.zh.tsv`（经 `backfill_audit.py`）与 `data/_terms_*.tsv` 部件上，再由
  `merge_translations.py` 重新生成 `foods_zh.csv` / `food_nutrients_zh.csv`，从未直接编辑交付 CSV。

### 4.3 修复后重建与门禁

- `build_terminology.py`：OK（2,069 条；组合 486 / 短语 900 / 单词 682 / 审查锁定 1；47 overrides；
  964 个高频片段全部覆盖；营养素 36；单位 5）。
- `merge_translations.py`：`rows 2886 / nutrients 95549 / grades {'Q1': 2693, 'Q2': 193} / problems 0`。
- `test_merge_output.py`：`EXPECTED_GRADES` 由 `{"Q1": 2695, "Q2": 191}` 更新为
  `{"Q1": 2693, "Q2": 193}`（注释记录 2 行审计改级），与冻结口径一致。

| 最终门禁 | 实测结果 |
| --- | --- |
| `verify_chunks.py` | 6/6 PASS；2,886 行；Q1=2,693（93.3%）/ Q2=193（6.7%）/ Q3=0；分块 001 445/55、002 472/28、003 421/79、004 482/18、005 500/0、006 373/13 |
| `check_terminology_compliance.py` | chunks scanned 6；term matches checked 7,777；distinct terms matched 1,825；violation rows 0；distinct terms violated 0 |
| `check_cross_chunk.py` | segment pairs examined 6,020；divergent segments (>=3x) 2（`whole`、`kofta`，均语境依赖）；identical EN → different ZH 0 |
| `check_head_words.py` | rows scanned 2,886；104 组差异（详见第 6 节） |
| `check_same_en.py` | identical-name groups with >1 translation 0；单复数折叠后 0 |
| `review_duplicates.py` | A 术语碰撞 0/0、B 单复数 0/0、C 源数据重复 2 组 4 行；低质量级 0 |
| `run_tests.py` | 19 passed / 0 failed / 0 skipped |
| `verify_reproducible.py` | 2/2 交付物重新合并后逐字节一致（`foods_zh.csv` 前 16 位 `1a07262edcf0f0bf`、`food_nutrients_zh.csv` 前 16 位 `87bde03ba3a7211d`） |
| `merge_translations.py` | problems 0；`TRANSLATION_REPORT.md` Open issues: none |
| `audit/check_audit_coverage.py` | findings 归属与格式校验通过；source checksums: verified；problems: 0 |

## 5. 跨审计措辞统一决策表

| 英文/问题 | 统一决策 | 说明 |
| --- | --- | --- |
| Carbonnade of Beef | 啤酒炖牛肉（carbonnade） | 弗拉芒啤酒炖牛肉，非炭火烤制；原「碳烤牛肉」误译 |
| Hot pot | 炖锅（hot pot） | 英式慢焗砂锅菜，避免与中式火锅混淆；与 Lancashire hotpot→兰开夏炖锅（hotpot）一致 |
| Currants / Currant buns | 无核小葡萄干 / 葡萄干小圆面包 | 干制小葡萄干（Zante currant），非新鲜醋栗 |
| Crumble | 酥粒（crumble） | 甜点酥粒，非「酥粒烤盘」 |
| Dumplings / with dumplings | 面团子（dumpling） / 配面团子（dumpling） | 与既有 `Dumplings` 语境区分 |
| Toad in the hole | 面糊烤香肠（toad in the hole） | 面糊烤香肠菜，废止字面「洞中蟾蜍」 |
| Red pea loaf | 红芸豆烤糕 | 红豌豆/红芸豆素烤糕，原「红豆糕」不准确 |
| Laverbread | 威尔士海藻酱（laverbread） | 紫菜/海苔熬成的海藻泥，非面包 |
| Coco fritters | 芋头煎饼（coco） | 加勒比芋头煎饼，非椰子 |
| Nut cutlets | 坚果排 | 素排，非「坚果肉排」 |
| Avocado 品种行 | 哈斯鳄梨 / 富尔特鳄梨 | 新增组合吸收头部词，不再叠加「牛油果」 |
| Gourd / Gourd, karela | 瓜类 / 苦瓜 | 单词 Gourd 改通用「瓜类」，karela 组合锁定苦瓜 |
| Flour, wheat, brown 等 | 棕色面粉 / 棕色恰巴提面粉 / 普通白面粉 | 废除「全麦面粉」（brown 不等于全麦），`_context_dependent.tsv` 同步 |
| bhindi subji | 秋葵（bhindi subji） | 避免「咖喱，秋葵咖喱」重复 |
| Flan case, pastry / sponge | 酥皮挞壳 / 海绵蛋糕挞壳 | 以组合条目区分饼底类型 |
| topped 系列 | 鱼顶料 / 鸡肉顶料 / 肉顶料；cheese topping→奶酪顶料 | 统一 topping 译法（原「顶层/浇头/顶料」并存） |
| Whopper | 皇堡 | 大陆通行品牌译名，替代台湾译名「华堡」 |
| Scampi | 海螯虾（scampi） | 与 Langoustine→海螯虾（langoustine）统一；废止音译「斯坎皮虾」 |
| Dripping, beef / fried in beef dripping | 牛脂（dripping） / 用牛脂煎炸 | 与 Suet→板油 区分 |
| Butteroil | 无水黄油（butteroil） | 无水乳脂（AMF），废止叠字「黄油油」 |
| Pesto, red / Pesto, green | 红香蒜酱（red pesto） / 青酱（pesto） | 修正红香蒜酱仍冠「青酱」的矛盾 |
| chicken vindaloo | 鸡肉文达卢（vindaloo） | 果阿/咖喱屋辣咖喱，非「葡式辣鸡」 |
| medium（酒类） | 半干（葡萄酒）/ 半甜（雪莉酒） | 酒类 medium 表甜度，不可与 `Noodles, egg, medium` 等共用 |
| 40% volume | 酒精度 40%（体积分数） | 体积分数表述，与 ABV 术语一致 |

## 6. 头部词扫描复核留痕（meta #8）

- 审计前 `check_head_words.py` 报 102 组首段差异。复核口径：A1–A6 对 2,886 行逐行语义审计与
  B1a/B1b 对术语表的全量审计覆盖了所有组；`REVIEW_LISTS.md` 的重复名三分类（A0/B0/C2）与
  `data/head_word_divergences.tsv` 清单共同作为留痕。原判「均为品类/品种差异，无物种错配」经
  本轮修复后重新扫描为 **104 组**。
- 修复后 104 组相对审计前 102 组的差异：**16 组内容变化、2 组新增、86 组不变**：
  - 变化：avocado、beans、bhaji、chicken、fishcakes、flour、gourd、melon、milk、peas、pork、
    potatoes、soup、sweetcorn、tea、whiting；
  - 新增：pears、plums；
  - 以上变化均由本轮术语/回填修订引起且符合预期（如 gourd 的「瓠瓜」→「苦瓜」组合、flour 的
    「全麦」→「棕色/普通白」、soup 新增「意式杂菜汤」、pears/plums 新增品种名、bhaji 的「菜豆巴吉」→
    「四季豆巴吉」、avocado 的「牛油果」→「哈斯鳄梨」等）。
- 主代理已读取 `data/head_word_divergences.tsv` 全部 104 组，确认均为品类/品种/语境变体
  （如 cheese 44 行 38 种奶酪、beans 16 种豆类、soup 11 种汤品、gourd 7 种瓜类等），无物种/类别
  复制粘贴错配。该清单和本节说明作为「逐组复核结论」留痕，替代此前交付报告的口头声明。

## 7. 跨块审计与语境依赖

- `check_cross_chunk.py` 修复后：6,020 组片段配对，分歧片段（≥3 次）2 个，同名英文整体不同中文 0 组；
  真实漂移 0 组：
  - `whole`：9 次、2 译（整只 8 / 整果 1），符合 `_context_dependent.tsv` 语境规则（禽畜/整只为主，
    柠檬等果实为整果），保留；
  - `kofta`：3 次、2 译（科夫塔肉丸 2：9019594、9019642；科夫塔丸 1：9015774 dudhi kofta 素食行），
    9015774 为咖喱蔬菜丸子语境，语义可区分且与 A3 S2 发现「增译」修复同步；判定为语境依赖，保留并
    记录供四库合并时统一裁决。
- 局限（B3 #1）：该脚本只配对英文/中文逗号片段数相等的行。审计时 2,886 行中 2,064 行进入配对
  （6,128 对），822 行（28.5%）因片段数不等被跳过；被跳过行多为组合/语境条目，合法译文不受影响，
  非锁定片段的跨块漂移不在其检测范围。锁定术语由 `check_terminology_compliance.py` 最长匹配重放
  兜底（本轮 7,777 次匹配 / 1,825 个术语 / 0 违规）。

## 8. 源数据缺陷、观察项与不确定项

### 8.1 源数据缺陷（未修改源 CSV，仅供上游/合并时参考）

| food_id | 源文 | 现象 | 处理 |
| --- | --- | --- | --- |
| 9011913 | `Gajjeralla` | 源词无法从公开资料考证 | 用户确认印度胡萝卜布丁（gajar halwa），已锁定 Q1 |
| 9014272 | `Apple juice concentrate, unsweetened, commerical` | `commerical` 拼写错误（commercial） | 译文按「商业生产」处理，未改源文 |
| 9013619 | ``Potatoes, new, frozen, `roast' in corn oil`` | 引号不配对（反引号 + 单引号） | 译文「新马铃薯，冷冻，用玉米油“烤”」按语义处理，未改源文 |
| 9014339、9014352、9014353 | `Melon, Canteloupe-type, …` | `Canteloupe` 拼写错误（Cantaloupe） | 译文「甜瓜，罗马甜瓜型…」未改源文；头部重复作为观察项 |
| 9018164 | `Lamb, neck fillet, strips, stir-fried  in corn oil, lean` | `stir-fried` 与 `in` 之间有双空格 | 译文按「用玉米油炒」处理；`_terms_extra7.tsv` 中双空格 key 保留 |
| 9018531 | `Pork, fillet medallions, grilled lean` | 缺逗号，`grilled` 与 `lean` 粘连 | 译文「猪肉，里脊圆排，烧烤，瘦」；术语 `grilled lean`→烧烤，瘦 |
| 9019460 | `Stir-fry beef with green peppers and blackbean sauce, takeaway` | `blackbean` 为 `black bean` 的拼写变体 | 译文「青椒豆豉酱炒牛肉」；术语锁定两种写法 |
| 9013329 | `Raddiccio, raw` | `Raddiccio` 为 radicchio 误拼 | 译文「红菊苣，生的」，未改源文 |

- 源数据同名重复 2 组 4 行（`Beef, mince, stewed`：9018470/9019607；`Red snapper, flesh only,
  fried in blended oil, weighed with bones and skin`：9016127/9016128），属源数据重复，无需处理。

### 8.2 未上报/不确定项处置摘要（完整清单见各 `audit_*.md`）

| 来源 | 事项 | 处置 |
| --- | --- | --- |
| A1 | 9011725 细米粉按单词回退、9011526 巧克力基、9011966 蛋蛋黄酱、9011989 烤松饼、9011992 酥皮重复等 | 记为措辞/术语层候选，未改（语义可解，不作 S1/S2） |
| A1/A3/A6 | Q1/Q2 判级口径（带拉丁括注是否须 Q2+note、音译菜名是否括注） | 作为系统性口径问题记录；本轮仅按已确认 finding 改 2 行等级并冻结新分布；建议后续统一判级细则，不逐行改级 |
| A1/A2 | Anise seeds / Fennel seeds 用词、Baked beans in barbecue sauce、weighed with core、Mushrooms Chinese 等 | 观察项，留待术语层/四库评估 |
| A2 | Fennel Florence、Sweetcorn baby、Currant buns、Gourd karela、簇豆 | 已在 findings/本轮修复中解决 |
| A3 | 英文 `and` 并列 50 行在冻结术语中直接并置、Pilaf/Pilau 音译用字、Barcelona nuts 别名、subji 译「咖喱」 | 与冻结术语一致，不作为 S1/S2；建议四库/术语层统一体例（未在本轮改动） |
| A4 | (a) 判级口径；(b) Build-up→增肌营养粉；(c) Sauce Chinese cook in 词序；(e) Tea green/herbal 直译；(f) Pot savouries made up；(g) 虾皮劳饭；(h) Ling→石鳕；(i) Coley→青鳕；(j) Tortilla chips 风格；(k) Pollock→狭鳕潜在张力 | 记录为观察/术语复核候选，未改（证据不足或属风格）；其中 (d) 中式散叶茶与 (l) Scampi 跨块回填已在本轮解决 |
| A5 | squash→浓缩果汁（即饮/稀释行）、wing quarter、rack of、英式分割词、drumsticks、chicken quarter、weighed 组合等 | 锁定术语或可解，未改；`medium` 酒类跨块已在第 4 节修复；`weighed with fat, skin and bone` 已组合锁定 |
| A6 | 9019577 橙汁鸭酱汁、9019501 脆皮烧烤、9111028 Tart bakewell、9111126 Treacle tart、音译菜名括注口径 | 未改，留待术语层评估；`lean` 制作措辞、Flan case、Whopper、Toad in the hole 已在本轮解决 |
| A4/A5/B1b | 9013574 `Quorn, pieces, as purchased` 沿用锁定短语「按采购状态（含不可食部分）」括注 | 与 9017653 干制速溶汤不同，Quorn 块为需烹饪食材，语义争议较小；保留并列为 `as purchased` 括注策略的观察项，未改 |
| B1a/B1b | Bubble and squeak 音译、Prawn bhuna 音译、fruit only→仅果肉、re-fried beans、wing quarter、Chinese mushrooms、white meat 泛化风险、Tapioca、Whopper 等 | 部分已修（Whopper→皇堡、Pork hand→猪前腿（hand）、Red pea loaf、Flan case、lean、Toad）；其余为观察项，未改 |
| B2 | 15 条营养素国标命名差异 | 四库同步暂缓，见第 3.2 节 |
| B3 | 8 条元审计发现 | 处置见第 3.3 节；脚本退出码/不变量加固列为建议 |

## 9. 审计局限

1. 语义审计由子代理逐行阅读、主代理复核完成，不等同于英国 OHID 或食品标准局级人工审校；
   低置信度与不确定项已单列且未强行改动。
2. 未访问 CoFID 官方发布文件逐条核对；物种/术语依据为公开词典、百科、仓库内 GB 标准文本与
   同库营养值交叉验证。
3. 全量 2,886 行阅读通过「分批 + 覆盖声明」控制注意力衰减，A1–A6 均声明全量；主代理重点复核
   S1/S2 并全量核对 findings 格式与归属。
4. B3 的脚本审查基于当前分支磁盘状态；跨块脚本的片段数配对盲区（28.5% 行未配对）为已知局限，
   锁定术语由合规重放兜底，非锁定片段的跨块漂移不属于该脚本检测范围。
5. B2 的国标命名差异需要四库统一决策，超出 CoFID 单库范围。
6. 根层 `README.md` 仍写着「CoFID / Ciqual 待译」及目录树「CoFID/ Ciqual/ 待翻译」，与本分支
   实际状态不符；该文件不属于 `CoFID/translation/` 提交范围，未在本轮修改，建议合并前由主维护者更新。

## 10. 复现命令与最终验证

在 WSL 中执行（Windows 侧无 Python）：

```bash
cd "Food Info Harmonized Dataset/CoFID/translation"
python3 build_terminology.py              # 由部件文件重建术语层（含覆盖门禁）
python3 backfill_audit.py                 # 本轮审计修复回填 167 行到 chunks（幂等）
python3 merge_translations.py             # 重新生成 foods_zh.csv / food_nutrients_zh.csv
python3 verify_chunks.py                  # 逐块结构校验 → 6/6 PASS
python3 check_terminology_compliance.py   # 术语合规审计 → 0 违规
python3 check_cross_chunk.py              # 跨块片段级分歧 → 2 个语境依赖分歧
python3 check_head_words.py               # 合并后头部词扫描 → 104 组（第 6 节复核）
python3 check_same_en.py                  # 同名英文唯一中文 → 0 组
python3 review_duplicates.py              # 重复名三分类 → A0 / B0 / C2
python3 run_tests.py                      # 不变量测试 → 19/19 PASS
python3 verify_reproducible.py            # 交付物逐字节可重建 → 2/2 PASS
python3 audit/check_audit_coverage.py     # findings 覆盖/格式/源校验和 → problems 0
```

- 最终交付物：`foods_zh.csv` 298,183 B（2,886 行，前 16 位 SHA-256 `1a07262edcf0f0bf`）；
  `food_nutrients_zh.csv` 5,192,115 B（95,549 行，前 16 位 SHA-256 `87bde03ba3a7211d`）；
  `data/terminology_food.tsv` 115,021 B（2,069 条，组合 486 / 短语 900 / 单词 682 / 审查锁定 1）；
  `data/terminology_overrides.tsv` 47 条；`data/terminology_nutrient.tsv` 36 条；
  `data/terminology_unit.tsv` 5 条；`data/terminology_violations.tsv` 仅表头 0 违规。
- 源数据校验和：`CoFID/foods.csv`、`CoFID/food_nutrients.csv` 与 `data/source_checksums.txt` 一致。
- 本报告与 `DELIVERY_REPORT.md`、`DESIGN.md` 使用修复后的最终实测数字；`audit/audit_00N.md`、
  `audit/audit_B*.md`、`audit/findings_*.tsv` 保持审计执行时的只读快照不变。
