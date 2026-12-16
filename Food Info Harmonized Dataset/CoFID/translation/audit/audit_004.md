# CoFID 简体中文翻译独立审计报告（块 004）

- 审计员：A4（独立语义审计）
- 审计对象：`chunks/foods_004.tsv`（500 行）与 `chunks/foods_004.zh.tsv`（500 行）
- 审计日期：2026-12-02
- 只读声明：本次审计全程只读，未修改任何既有文件，未执行任何 git 写操作（add/commit/checkout/reset/stash 等）；仅在 `audit/` 下新建 `findings_004.tsv` 与 `audit_004.md` 两个文件。所有临时校验脚本均以只读方式运行、不落盘（`check_terminology_compliance.py` 会覆盖既有 `data/terminology_violations.tsv`，故未直接执行，改为在内存中复现其匹配逻辑）。

## 一、覆盖声明

**全量 500/500 行，非抽样。** 按 5 批、每批 100 行逐行对照源文与译文（含 quality_grade、note），并逐批核对 `chunks/MANIFEST.tsv`（`foods_004.tsv	500	9016037	9017740`）。

| 批次 | 行范围 | food_id 范围 | MANIFEST 核对 | 主题 | 首行 → 末行 |
|---|---|---|---|---|---|
| 1 | 1–100 | 9016037–9016235 | 一致 | 鱼类与海鲜（鳗、鳕、鲽、鲑、虾蟹等） | Eel, conger, flesh only, grilled, weighed with bones and skin → Crayfish, raw |
| 2 | 101–200 | 9016245–9016432 | 一致 | 虾、贝类、头足类、鱼制品与鱼菜 | Shrimps, boiled → Pangasius, flesh only, baked |
| 3 | 201–300 | 9016433–9017073 | 一致 | 鱼菜、油脂、糖、果酱、糖果、咖啡茶、软饮、酒类 | Pangasius, flesh only, poached → Jam, fruit with edible seeds |
| 4 | 301–400 | 9017075–9017634 | 一致 | 果酱、糖果、饮料、酱汁/调料/汤 | Jam, reduced sugar → Soup, carrot and coriander, carton, chilled |
| 5 | 401–500 | 9017635–9017740 | 一致 | 汤、蛋黄酱/沙拉汁、黄油/涂抹酱、小吃、速溶饮品粉、果汁饮料 | Soup, mushroom, carton, chilled → High juice drink, undiluted |

- 质量级分布核对：Q1 482 行、Q2 18 行、Q3 0 行，与任务说明一致。
- note 非空 26 行 = Q2 18 行 + Q1 品牌/专名说明 8 行（9017651、9017668、9017669、9017670、9017694、9017728、9017729、9017730）。
- 18 个 Q2 行的保留/音译专名与 note 逐行核对一致；Q1 保留拉丁字母的行均为品牌名或规范拉丁学名/别名括注（15 行如 `X（latin）` 形式）。

## 二、检查方法

1. **逐行人工审计**：每批 100 行对照 `foods_004.tsv` 与 `foods_004.zh.tsv`，按 10 点清单检查：语义、修饰语、物种/部位、英国食物语义、术语一致性、数字符号、残留英语、标点格式、质量级与 note、证据与排除项。
2. **术语合规回放（只读）**：按 `data/terminology_food.tsv`（2,042 条锁定术语，组合 > 短语 > 单词、同级最长优先、大小写不敏感）与 `data/terminology_overrides.tsv`、`_terms_extra*.tsv` 的最长匹配规则在内存中复现 `check_terminology_compliance.py` 的主流程，结果：块 004 违规 0 条。说明：机械合规只能证明「按现有术语表拼装正确」，不能发现术语表本身的错误或语义错配（本块 S1/S2 多属后者）。
3. **机械扫描（辅助）**：检测 ASCII 逗号/分号/空格/引号、括号配对、数字与符号（`40%`、`<4%`、`75-80%`、`60%`、`62-75%`）保留、源文括号在译文中缺失、残留拉丁字母、行内中心词重复；命中项逐条人工复核。
4. **质量级与 note 审核**：Q1/Q2/Q3 判级、Q2 note 是否与译文保留词对应、Q1 带 note 是否合理；比对 `test_merge_output.py` 中冻结的 `EXPECTED_GRADES`。
5. **跨块对照**：在 `foods_zh.csv`（2,886 行）中检索同词族/同产品在其他块的译法（dripping/suet、pesto、as purchased、minestrone、juice drink/squash、cream soup、scampi、curry、tea、sauce、pilau 等），确认一致性或矛盾，并在建议中标注需回填的跨块行。
6. **营养数据佐证**：查询 `../food_nutrients.csv`（长表 food_id/nutrient_name/unit/amount_per_100g）与 `../foods.csv`，用脂肪/水分/糖/淀粉/胆固醇/能量/钠等区分被译文混同的产品（如 dripping 与 suet、butteroil 与 butter、红/绿 pesto、未稀释 squash 与即饮果汁、干汤粉与冲调汤、裹粉 scampi 与纯 langoustine）。
7. **标准与外部证据**：GB 2760-2024 食品分类（02.01.02 动物油脂、02.01.03 无水黄油/无水乳脂）、GB 7718-2025 标示用语（酒精度 %vol）；Cambridge 词典、中文百科/词典、Wikipedia 等外部检索用于物种与食品名核对。
8. **同库术语比对**：查阅 AUSNUT、USDA、Ciqual 的 `terminology_food.tsv` 与 CoFID 术语来源注释，判断译名是否承袭自兄弟库。
9. **既有判定遵守**：`data/head_word_divergences.tsv`、`data/cross_chunk_divergences.tsv`、`DELIVERY_REPORT.md` 已复核为可接受变体的条目（102 个中心词组）不重复上报，仅在本报告「已排除疑点」列明；对已锁定术语的结构性错误或同一行内重复，按 AUDIT_PLAN §5.3 规则给出挑战依据并上报。

## 三、计数汇总

### 3.1 按严重度

| 严重度 | 定义 | 条数 |
|---|---|---|
| S1 | 影响食物身份/营养语义，必须修正 | 1 |
| S2 | 措辞/一致性问题，建议修正 | 9 |
| S3 | 外观/可读性，可选修正 | 2 |
| 合计 | — | 12 |

### 3.2 按 issue_type

| issue_type | S1 | S2 | S3 | 合计 |
|---|---|---|---|---|
| 误译 | 0 | 1 | 0 | 1 |
| 漏译 | 0 | 1 | 0 | 1 |
| 增译 | 0 | 1 | 0 | 1 |
| 修饰语缺失 | 0 | 0 | 0 | 0 |
| 物种部位错配 | 0 | 0 | 0 | 0 |
| 术语不一致 | 0 | 5 | 2 | 7 |
| 数字符号错误 | 0 | 0 | 0 | 0 |
| 残留英语 | 0 | 0 | 0 | 0 |
| 标点格式 | 0 | 0 | 0 | 0 |
| 质量级不当 | 0 | 0 | 0 | 0 |
| note 不当 | 0 | 0 | 0 | 0 |
| 疑似源文缺陷 | 0 | 0 | 0 | 0 |
| 术语表错误 | 1 | 1 | 0 | 2 |
| 合计 | 1 | 9 | 2 | 12 |

### 3.3 按 confidence

| confidence | 条数 | food_id |
|---|---|---|
| high | 3 | 9017623、9017737、9017697 |
| medium | 9 | 9017487、9017001、9017622、9017711、9017653、9016409、9016442、9016443、9017247 |
| low | 0 | — |

共 12 条发现、涉及 12 行（每行 1 条，`(food_id, issue_type)` 无重复）。

## 四、详细发现

### 4.1 S1（1 条）

#### F004-01｜9017487｜`Dripping, beef` → 「牛板油」｜术语表错误｜S1｜medium

- **问题**：dripping（烤牛肉滴下的牛油/熬出的牛脂）被译成「牛板油」，即 suet（牛羊肾周及腰部硬脂肪），把两种不同的油脂在中文中等同。
- **依据**：
  - 词义：Cambridge 词典 `beef dripping` 释为「牛肉油滴」，`dripping` 为肉类烹调中滴出的油；`suet`（板油）指牛羊肾周/腰部硬脂肪，beef suet 即牛板油。二者来源、熔点与营养值均不同。
  - 同库对照：9017011 `Suet, shredded` →「碎板油」；术语表已有 `Suet→板油`、`Suet, shredded→碎板油`、`Suet, vegetable→植物板油`。若 dripping 也译「牛板油」，CoFID 两个不同条目（9017487 与 9017011）在中文里被混为同一物。
  - 营养值：9017487 每 100 g 脂肪 99.0 g、饱和脂肪 50.62 g、淀粉 0 g、胆固醇 94 mg、能量 3663 kJ；9017011 脂肪 86.7 g、淀粉 11.9 g、胆固醇 82 mg、能量 3402 kJ，明显为不同产品。
  - 术语层根源：`_terms_extra1.tsv` 锁定组合条目 `Dripping, beef→牛板油`，同文件 `fried in beef dripping→用牛板油煎炸`（已用于块 002 的 9013613「薯条，用牛板油煎炸，来自外卖炸鱼薯条店」）；而 `_terms_mod.tsv` 的 `fried in dripping→用动物油脂煎炸` 并未误作板油，同词族内部自相矛盾。
  - 标准旁证：GB 2760-2024 分类 02.01.02「动物油脂（包括猪油、牛油、鱼油和其他动物脂肪等）」，使用「牛油」类属名称而非「板油」。
- **建议**：本行改为「牛脂（dripping）」；新建 `_terms_extra*.tsv`（或在术语归属文件中修订）将组合条目 `Dripping, beef` 改为「牛脂（dripping）」，`fried in beef dripping` 改为「用牛脂煎炸」，并回填 9017487 与 9013613（块 002）；`fried in dripping→用动物油脂煎炸` 保持不变。

### 4.2 S2（9 条）

#### F004-02｜9017001｜`Butteroil, unsalted` → 「黄油油（butteroil），未加盐」｜术语表错误｜S2｜medium

- **问题**：butteroil 为无水黄油/无水乳脂（anhydrous milk fat），译文「黄油油」叠字，不是规范中文食品名，且易与普通黄油混淆。
- **依据**：
  - 词义与标准：GB 2760-2024 食品分类 02.01.03 为「无水黄油、无水乳脂」。
  - 营养值：9017001 每 100 g 水分 0.5 g、蛋白质 0.6 g、脂肪 99.3 g、饱和脂肪 65.6 g、胆固醇 280 mg、能量 3684 kJ；同块 9017661 `Butter, unsalted`→「黄油，未加盐」为水分 14.9 g、脂肪 82.2 g、胆固醇 213 mg、能量 3059 kJ，两者并非同一产品，「黄油油」未能表达无水/浓缩属性。
  - 术语层根源：`_terms_extra6.tsv` 锁定单词条目 `Butteroil→黄油油（butteroil）`（本行同时为 Q1，无 note）。
- **建议**：本行改为「无水黄油（butteroil），未加盐」（或「无水乳脂（butteroil），未加盐」）；术语条目 `Butteroil` 改为「无水黄油（butteroil）」并回填。

#### F004-03｜9017623｜`Pesto, red` → 「青酱，红」｜误译｜S2｜high

- **问题**：red pesto（pesto rosso，番茄基红香蒜酱）被译成「青酱，红」，「青酱」与「红」自相矛盾，且未译出 pesto 的香草酱性质。
- **依据**：
  - 术语结构：仅有单词条目 `Pesto→青酱`（`_terms_food.tsv`）与 `red→红`，无 `Pesto, red` / `Pesto, green` 组合条目，导致逐词拼接；对照块 003 的 9015838 `Pesto sauce, homemade`→「青酱（pesto），家庭自制」（`_terms_extra5.tsv` 短语 `Pesto sauce→青酱（pesto）`）。
  - 营养值：9017623 脂肪 30.6 g、糖 5.2 g、能量 1311 kJ、钠 770 mg、水分 47.6 g；9017622 `Pesto, green` 脂肪 42.5 g、糖 2.3 g、能量 1730 kJ、钠 840 mg、水分 39 g，确为两种不同配方，红酱以番茄为主。
- **建议**：本行改为「红香蒜酱（red pesto）」；新增组合条目 `Pesto, red→红香蒜酱（red pesto）`，并新增 `Pesto, green→青酱（pesto）`，回填 9017622、9017623。

#### F004-04｜9017737｜`Blackcurrant juice drink/squash, undiluted` → 「黑醋栗果汁饮料，未稀释」｜漏译｜S2｜high

- **问题**：源文 `juice drink/squash` 是「果汁饮料/浓缩果汁」两类产品，译文漏掉 squash（浓缩果汁）。
- **依据**：
  - 术语层：`_terms_food.tsv` 中 `Fruit juice drink/squash→果汁饮料/浓缩果汁` 保留了两类；但 `Blackcurrant juice drink/squash→黑醋栗果汁饮料` 单独锁定且漏译 squash，导致本行与块 005 的 9017845（`Blackcurrant juice drink/squash, diluted`→「黑醋栗果汁饮料，稀释」）都缺「/浓缩果汁」。
  - 同块平行行：9017738「果汁饮料/浓缩果汁，未稀释」、9017739「果汁饮料/浓缩果汁，未添加糖，未稀释」、9017741「果汁饮料/浓缩果汁，即饮」均保留两类。
  - 营养值：9017737 水分 47.5 g、糖 54.2 g、能量 869 kJ（浓缩 squash 特征）；9017738 水分 91 g、糖 8.9 g、能量 144 kJ（即饮型）；且本行修饰语「未稀释」也印证其为需稀释的浓缩汁。
- **建议**：本行改为「黑醋栗果汁饮料/浓缩果汁，未稀释」；将短语条目 `Blackcurrant juice drink/squash` 改为「黑醋栗果汁饮料/浓缩果汁」（对齐 `Fruit juice drink/squash`），并回填 9017737 与 9017845（块 005）。

#### F004-05｜9017697｜`Chicken soup, cream of, canned, condensed, as served` → 「鸡汤，奶油，罐装，浓缩，按供应状态」｜术语不一致｜S2｜high

- **问题**：同一产品系列在同批内出现「奶油鸡汤」与「鸡汤，奶油」两种译法。源文词序不同（`Chicken soup, cream of` vs `Soup, chicken, cream of`）导致后者命中组合条目、前者回退逐词直译。
- **依据**：
  - 同块 9017695 `Soup, chicken, cream of, canned`→「奶油鸡汤，罐装」、9017696 同款浓缩→「奶油鸡汤，罐装，浓缩」，均由 `_terms_extra1.tsv` 组合条目 `Soup, chicken, cream of→奶油鸡汤` 生成；本行无 `Chicken soup, cream of` 条目，回退为 `Chicken→鸡`、`soup→汤`、`cream of→奶油` 拼成「鸡汤，奶油」。
  - 营养值印证同系列稀释关系：9017697 水分 91.1 g、蛋白质 1.3 g、脂肪 2.9 g、能量 177 kJ（按供应状态）；9017696 水分 82.2 g、蛋白质 2.6 g、脂肪 5.8 g、能量 355 kJ（浓缩）。
- **建议**：本行改为「奶油鸡汤，罐装，浓缩，按供应状态」；新增组合条目 `Chicken soup, cream of→奶油鸡汤` 并回填本行。

#### F004-06｜9017711｜`Soup, minestrone, canned` → 「汤，意式杂菜汤，罐装」｜术语不一致｜S2｜medium

- **问题**：行内中心词「汤」重复（`Soup→汤` 与 `minestrone→意式杂菜汤` 拼接）。
- **依据**：
  - 术语层：`minestrone→意式杂菜汤`（单词条目，AUSNUT 来源）本身已含「汤」，缺 `Soup, minestrone` 组合条目；`Soup→汤` 为通用词条。
  - 同块其余汤行如 9017635「汤，蘑菇，纸盒，冷藏」、9017712「汤，蔬菜，罐装」的品种名不含「汤」，拼接不重复，唯 minestrone 重复。
  - 库内先例：`_terms_extra10.tsv` 已按「同一行内中心词去重」修正过 `寿司，三文鱼握寿司→三文鱼握寿司`（见 DELIVERY_REPORT），本行属同类遗漏；块 005 的 9017810 `Soup, minestrone, homemade`→「汤，意式杂菜汤，家庭自制」同受影响。
- **建议**：本行改为「意式杂菜汤，罐装」；新增组合条目 `Soup, minestrone→意式杂菜汤`（及 `Soup, minestrone, homemade→意式杂菜汤，家庭自制`），回填本行与 9017810（块 005）。

#### F004-07｜9017653｜`Soup, instant, dried, as purchased` → 「速溶汤，干制，按采购状态（含不可食部分）」｜增译｜S2｜medium

- **问题**：源文只有 `as purchased`（按采购状态），译文增补「（含不可食部分）」，与干制速溶汤粉不符。
- **依据**：
  - 源文无 inedible parts 或等价表述；括注来自 AUSNUT 锁定短语 `as purchased→按采购状态（含不可食部分）`，该说明适用于带骨带壳等按毛重计的食物（如整鱼、带骨肉），不适用于干粉。
  - 营养值：9017653 每 100 g 水分 4.3 g、蛋白质 5.9 g、脂肪 13.4 g、淀粉 29.2 g、钠 2376 mg、能量 1621 kJ，为干燥汤粉；配对行 9017660 `Soup, instant, dried, as served`→「速溶汤，干制，按供应状态」水分 90.8 g、能量 156 kJ，为冲调后的汤，二者均无不可食部分。
  - 同短语在块 002 的 9013574 `Quorn, pieces, as purchased`→「阔恩块（Quorn），按采购状态（含不可食部分）」也出现（audit_002 以锁定术语为由未报），同样语境不符。
- **建议**：本行改为「速溶汤，干制，按采购状态」；新增组合条目 `Soup, instant, dried, as purchased→速溶汤，干制，按采购状态`（或为 `as purchased` 设置不带括注的语境规则），并建议复核 9013574。

#### F004-08｜9016409｜`Scampi, coated in breadcrumbs, baked` → 「裹面包屑斯坎皮虾，烤制」｜术语不一致｜S2｜medium

- **问题**：UK scampi 即 langoustine（挪威海螯虾，Nephrops norvegicus）；同块 9016425 `Langoustine, boiled`→「海螯虾（langoustine），水煮」，同一物种在同一块出现「斯坎皮虾」与「海螯虾」两个中文名，读者无法关联；「斯坎皮虾」为音译且与常见音译「斯堪比虾」不符，Q1 无括注。
- **依据**：
  - 词义：scampi 为 langoustine 的别称，词典/百科译名多为「挪威海螯虾」「斯堪比虾」；同库 Ciqual 的 langoustine 亦作「海螯虾」。
  - 术语层：`_terms_food.tsv` 锁定 `Scampi→斯坎皮虾`，`_terms_phrase.tsv` 锁定 `Scampi, coated in breadcrumbs→裹面包屑斯坎皮虾`、`Scampi, in breadcrumbs→裹面包屑斯坎皮虾`；而 `Langoustine→海螯虾（langoustine）`（`_terms_extra6.tsv`）已在同块使用，形成同物种异名。
  - 营养值：9016409 蛋白质 11.6 g、脂肪 10.5 g、淀粉 23.5 g、胆固醇 64 mg、钠 561 mg；9016425 纯虾肉蛋白质 19.7 g、脂肪 0.8 g、淀粉 0 g、胆固醇 133 mg、钠 216 mg；差异来自裹粉与烹调而非物种（同块 9016442、9016443 营养值与 9016409 相近）。
- **建议**：本行改为「裹面包屑海螯虾（scampi），烤制」；术语 `Scampi→海螯虾（scampi）`，组合条目 `Scampi, coated in breadcrumbs` 与 `Scampi, in breadcrumbs` 改为「裹面包屑海螯虾（scampi）」，回填 9016409、9016442、9016443。

#### F004-09｜9016442｜`Scampi, in breadcrumbs, frozen, fried in rapeseed oil` → 「裹面包屑斯坎皮虾，冷冻，用菜籽油煎炸」｜术语不一致｜S2｜medium

- **问题**：同 F004-08，Scampi 音译「斯坎皮虾」与同块 9016425「海螯虾」不一致，且无原文括注。
- **依据**：同 9016409；本行营养值（蛋白质 10.6 g、脂肪 13 g、淀粉 21.5 g、胆固醇 58 mg）符合裹粉制品，与 9016425 纯虾（蛋白质 19.7 g、脂肪 0.8 g、淀粉 0 g）差异来自裹粉与油炸；根源为锁定条目 `Scampi→斯坎皮虾`、`Scampi, in breadcrumbs→裹面包屑斯坎皮虾`。
- **建议**：本行改为「裹面包屑海螯虾（scampi），冷冻，用菜籽油煎炸」，并同步修改术语条目（见 9016409 建议）。

#### F004-10｜9016443｜`Scampi, coated in breadcrumbs, fried in sunflower oil` → 「裹面包屑斯坎皮虾，用葵花籽油煎炸」｜术语不一致｜S2｜medium

- **问题**：同 F004-08，Scampi 音译「斯坎皮虾」与同块 9016425「海螯虾」不一致，且无原文括注。
- **依据**：同 9016409；本行营养值（蛋白质 10.6 g、脂肪 13 g、淀粉 21.5 g、胆固醇 58 mg）符合裹粉制品，与 9016425 纯虾（蛋白质 19.7 g、脂肪 0.8 g、淀粉 0 g）差异来自裹粉与油炸；根源为锁定条目 `Scampi→斯坎皮虾`、`Scampi, coated in breadcrumbs→裹面包屑斯坎皮虾`。
- **建议**：本行改为「裹面包屑海螯虾（scampi），用葵花籽油煎炸」，并同步修改术语条目（见 9016409 建议）。

### 4.3 S3（2 条）

#### F004-11｜9017622｜`Pesto, green` → 「青酱，绿」｜术语不一致｜S3｜medium

- **问题**：「青酱」的「青」已表绿色，追加「绿」语义重复；与 9017623「青酱，红」同源于缺少 `Pesto, green` / `Pesto, red` 组合条目。
- **依据**：`Pesto→青酱`（`_terms_food.tsv`）+ `green→绿` 拼接；对照 9015838「青酱（pesto），家庭自制」可作「青酱（pesto）」。
- **建议**：本行改为「青酱（pesto）」（与 9015838 一致）或「绿香蒜酱（green pesto）」；配合 9017623 新增 `Pesto, green→青酱（pesto）` 组合条目。

#### F004-12｜9017247｜`Spirits, 40% volume` → 「烈酒，40% 体积」｜术语不一致｜S3｜medium

- **问题**：40% volume 指按体积计的酒精体积分数（40% vol/ABV），「40% 体积」为字面硬译，易误解为饮料体积的 40%；同块 9017506 `Beer, bitter, average (<4% ABV)`→「苦啤，平均（酒精度 <4%）」已用「酒精度」。
- **依据**：GB 7718-2025 第 10.1 条使用「酒精度大于或等于10%vol的酒类」，中文标签常规表述为「酒精度 40%（体积分数）」或「40% vol」；术语表未收录 `40% volume`，故逐词生成。
- **建议**：本行改为「烈酒，酒精度 40%（体积分数）」（或「烈酒，40% vol」）；新增短语条目 `40% volume→酒精度 40%（体积分数）`。

> 编号说明：上列 F004-01 至 F004-12 按报告叙述顺序编号（S1 1 条、S2 9 条、S3 2 条），与 `findings_004.tsv` 的 12 条记录一一对应：9017487、9017001、9017623、9017622、9017737、9017697、9017711、9017653、9016409、9016442、9016443、9017247。

## 五、已排除疑点及理由

| 序号 | 涉及行/范围 | 疑点 | 排除理由 |
|---|---|---|---|
| 1 | 9016127、9016128 | 两行源文完全相同（`Red snapper, flesh only, fried in blended oil, weighed with bones and skin`），译文亦相同 | 属源数据重复条目（REVIEW_LISTS C 类），译文一致，非翻译缺陷，不属「疑似源文缺陷」以外的译文问题，本审计不报。 |
| 2 | 9016333、9016456、9016457、9016462 等咖喱类；9017626、9017627、9017628、9017629、9017630、9017631 酱汁类；9017165–9017172 茶类；9016461 皮劳饭；9017155 单倍奶油等 | 表面存在同词族不同词序/用词（如「酱汁，X式焖煮」与「中式焖煮酱」；「咖喱，虾」与「鱼咖喱」） | 属 `head_word_divergences.tsv` 已复核为可接受变体的中心词组（DELIVERY_REPORT 记录 102 组均已确认无物种错配），且多为锁定组合条目直出；按 AUDIT_PLAN §5.3 不重复上报，仅保留 9017711 行内重复及 9017628 结构性建议于不确定项。 |
| 3 | 9017222、9017239、9017236、9017676、9017208、9017505、9017583、9017640、9017720、9017155、9016488 | 直译或约定译法：`dry→干`、`medium→中`、`extra strong→特烈`、`best/premium→特酿/优质`、`diet→健怡可乐`、`Icing, glace→糖粉糖霜`、`Ghee, butter→黄油酥油（ghee）`、`Curry paste→咖喱糊`、`single cream→单倍奶油`、`weighed with skin and bones→带皮带骨称重` | 均为锁定术语或既定风格约定（Curry paste 见 DESIGN §6 修订记录），语义可理解、无错配；属风格取舍而非错误，不报。 |
| 4 | 9016412、9016413、9017040、9017644 | 源文括号说明未在译文中保留：`Salmon, smoked (cold-smoked)`→「三文鱼，冷熏」、`(hot-smoked)`→「三文鱼，热熏」、`Oil, peanut (groundnut)`→「花生油」、`Tortilla chips fried in sunflower oil`→「薄饼脆片用葵花籽油煎炸」（未带 `（tortilla）` 括注） | 前三行均命中锁定条目（`smoked (cold-smoked)→冷熏`、`smoked (hot-smoked)→热熏`、`Oil, peanut (groundnut)→花生油`），译文语义完整且无歧义；9017644 源文无逗号、括号说明来自 override 词条 `Tortilla→薄饼（tortilla）`，属术语省略，均为纯风格，不报。 |
| 5 | 9016073–9016077（Halibut→比目鱼）、9016038/9016040–9016042（Dab→鲽鱼（dab）、Flounder→鲽鱼）、9016231（Whitebait→银鱼）、9016383 等（Coley→青鳕）、9016133–9016141（Rock Salmon/Dogfish→角鲨）、9016391/9016470（蟹黄）、9016387–9016389（虾，大号）、9016124/9016125（鲳鱼，黑/白）、9016418–9016420（红/粉红三文鱼） | 物种名不够精细或为通称 | Halibut→比目鱼为 USDA 承袭通称（大比目鱼更精确但不算错）；Dab 有括注与 Flounder 区分；Whitebait→银鱼为 AUSNUT/词典通用；Coley 见不确定项 (i)；其余为修饰语直译或常见商品名，均无语义错配或内部冲突，不报。 |
| 6 | 9017096 | `Smartie-type sweets`→「聪明豆型糖果」疑为仿译 | 外部检索确认「聪明豆」为 Smarties 巧克力豆的通行中文名（youdao、糖果行业资料），非机械仿译，不报。 |
| 7 | 9017651、9017668、9017669、9017670、9017694、9017728、9017729、9017730 | Q1 带 note 的品牌保留行 | 按 Q1 规则品牌名可保留原文并加注，note 与正文保留词一致（Maltesers、Mars、Milky Way、Topic/Snickers、Twiglets、Build up、Complan），符合 A3 先例，不报。 |
| 8 | 全块 Q2 的 18 行 | 音译/保留专名是否应 Q2 | 18 行 note 均与保留/音译词一一对应，判级符合任务口径；Q1-with-note 8 行为允许情形；Q3 为 0。Q1/Q2 口径边界问题见不确定项 (a)，不按行上报。 |
| 9 | 9017728、9017682、9016461、9016091 等 | 见不确定项 (b)(f)(g)(h) | 证据强度不足或为锁定术语/已复核组，按保守原则列为不确定项，不进入 findings。 |

## 六、不确定项

- **(a) Q1/Q2 判级口径不一致（系统性）**：同为音译/保留的专名，9017234「波特酒」、9017722「塔塔酱」、9017723「伍斯特酱」、9017702「皮卡利利酱」、9017619「那不勒斯式」、9017625「卡邦尼型」、9017642「品客型」判 Q2 并加 note；而 9017626「酱汁，印度式焖煮，科尔马/蒂卡马萨拉」、9017627、9017630、9017631、9017629「中式炒菜酱」、9016366「马德拉斯咖喱虾」判 Q1 且无 note，另有 15 行 Q1 译文含拉丁字母但无 note（多为 `X（latin）` 括注，如 9016038、9016039、9016131、9016170、9016171、9016397、9016398、9016404、9016425、9016447、9016476、9017001、9017640、9017683；9017049 为「液体葡萄糖（BP 级）」药典级别缩写）。Q1/Q2 数量已冻结于测试 `EXPECTED_GRADES`，且与 A3 在 `audit_003.md` 指出的系统性口径问题一致，本报告不按行报「质量级不当」，建议 B1 统一判级细则。
- **(b) 9017728 `Build-up powder, soup, assorted flavours`→「增肌营养粉（Build up），汤，多种口味」**（及块 005 9017823）：增肌（muscle-building）可能过度窄化产品用途。该产品每 100 g 蛋白质 14.4 g、脂肪 14.9 g、糖 14.3 g、淀粉 26.4 g、钙 763 mg、钠 980 mg、能量 1713 kJ，为综合强化营养粉，与 Complan（蛋白质 15.6–16.1 g）同类，并非健身增肌蛋白粉；但 `Build up→增肌营养粉（Build up）` 为 `_terms_extra7.tsv` 锁定短语，网络检索未能确认官方中文名，证据不足以按行上报。建议术语层考虑「Build-up 营养粉」或「强身营养粉（Build up）」。
- **(c) 9017628 `Sauce, Chinese cook in, sweet & sour`→「中式焖煮酱，糖醋」** 与 9017626/27/30/31「酱汁，X式焖煮」词序不同：源于锁定组合条目 `Sauce, Chinese cook in→中式焖煮酱`（`_terms_extra1.tsv`），`sauce` 组已复核；建议术语层统一为「酱汁，中式焖煮，糖醋」，本期不报。
- **(d) 9017170 `Tea, Chinese, leaves, infusion`→「中式茶叶茶，冲泡」**：「茶叶茶」重复「茶」；锁定组合条目 `Tea, Chinese, leaves→中式茶叶茶`，整组已复核；建议改为「中式茶叶，冲泡」或「中式叶茶」，本期不报。
- **(e) 9017171 `Tea, green, infusion`→「茶，绿，冲泡」、9017172 `Tea, herbal, infusion`→「茶，草本，冲泡」**：同组 9017165–9017167 用「红茶」（锁定 `Tea, black→红茶`），绿茶/草本茶为通行说法；属中心词 tea 组已复核变体与单词直译风格，本期不报。
- **(f) 9017682 `Pot savouries, made up`→「咸味小食，冲调」**：源文 `Pot` 未译出（`Pot savouries→咸味小食` 为锁定条目，块 005 9017849 同译）；`made up` 译为「冲调」略偏（可为加热调制），置信度低，不报。
- **(g) 9016461 `Pilau, prawn, homemade`→「虾皮劳饭，家庭自制」**：汉字串「虾皮劳饭」易被读成「虾皮+劳饭」（虾皮为干制小虾），虽源文为 `prawn`（虾/虾仁）且锁定条目即如此，建议术语层改为「虾仁皮劳饭」或「皮劳饭，虾」，本期不报。
- **(h) 9016091 `Ling, raw`→「石鳕，生的」**：Molva molva 的汉语标准名常见为「魣鳕」，未检索到「石鳕」作为该物种规范名；`Ling→石鳕` 为 AUSNUT 承袭单词条目，置信不足，不报；建议术语层核实后改为「魣鳕（ling）」。
- **(i) 9016383 等 `Coley`→「青鳕」**：Cambridge 词典 coley 作绿青鳕（saithe，Pollachius virens），而「青鳕」在中文文献常指 Pollachius pollachius（或作为绿青鳕别名）；两物种英文名与中文名存在交叉，block 内无其他冲突证据，不报，建议术语层复核「绿青鳕（coley）」。
- **(j) 9017644 `Tortilla chips fried in sunflower oil`→「薄饼脆片用葵花籽油煎炸」**：源文无逗号，译文按原顺序无标点衔接，且 override 词条 `Tortilla→薄饼（tortilla）` 的括注未保留；语义可辨，属风格，本期不报。
- **(k) 单词条目 `Pollock→狭鳕`（`_terms_food.tsv`）与英国 pollock 通常指青鳕（Pollachius pollachius）存在潜在张力**：块 004 仅使用组合条目 `Pollock, Alaskan→阿拉斯加狭鳕`（9016371、9016378、9016436、9016437，均正确），无行级影响；仅提示 B1 术语复核。
- **(l) 9016442/9016443 的 `Scampi` 术语修订会连带影响块 002/其他块**：本报告只审计块 004；术语表多处引用 `Scampi`，修订前需 B1 全库检索回填。

## 七、局限

1. 本审计以语义与术语一致性为核心，未对源数据库本身（CoFID 原始条目定义、样品描述、营养值真伪）做科学复核；营养值仅作译名区分的旁证。
2. 外部检索（词典、百科、行业资料）用于核对英文食品名与中文常用名，中文地区差异（大陆/港台）可能导致可接受译名不止一个；本报告仅在矛盾明确或行业通用名明确时给出 S1/S2。
3. `_terms_extra*.tsv` 文件层级与锁定顺序由构建脚本控制，本审计只读核对现有合并结果，未验证术语构建流水线；建议的术语修订需由 B1 按既有文件归属落地并重跑一致性检查。
4. 跨块回填建议（9013613、9013574、9017810、9017845 及 `Scampi` 相关行）仅基于全库 `foods_zh.csv` 检索，未逐行审计对应块的其他字段。
5. 中心词已复核组（102 组）按 DELIVERY_REPORT 结论视为「已接受变体」处理，仅对同物种异名（Scampi/Langoustine）与行内重复（minestrone）提出挑战；如 B1 对已复核组有新的统一口径，相关条目需重新评估。
6. 机械扫描仅用于覆盖标点、数字、括号、残留拉丁字母等可机检项；语义、修饰语、物种等问题依赖人工逐行判断，可能仍有未察觉的细微风格差异未列入。

## 八、只读与产物自检

- 本次仅新建 `audit/findings_004.tsv` 与 `audit/audit_004.md`；未修改、删除、覆盖任何既有文件；未执行 git 写操作。
- `audit/findings_004.tsv`：由 WSL Python `csv.writer` 写入（`encoding="utf-8"`、`newline=""`、`delimiter="\t"`、`lineterminator="\n"`），无 BOM、无 CR；表头为 8 列固定字段 `food_id	food_name_en	food_name_zh	issue_type	severity	evidence	suggested_fix	confidence`；12 条数据每行 8 列；issue_type/severity/confidence 均在允许枚举内；无重复 `(food_id, issue_type)`；S1/S2 的 evidence 与 suggested_fix 均非空；food_id 均属块 004 且 food_name_en/food_name_zh 与源文件、译文逐字一致。
- `audit/audit_004.md`：包含「全量 500/500 行，非抽样」及 5 批 food_id 范围与 MANIFEST 核对表。
- 只读校验脚本 `python3 audit/check_audit_coverage.py`：读取全部已生成的 findings 文件与 6 个块审计报告，输出块 004「findings 12 条 {'S1': 1, 'S2': 9, 'S3': 2}」，`source checksums: verified`，`problems: 0`，退出码 0。

## 参考来源

- 本地文件：`chunks/MANIFEST.tsv`、`chunks/foods_004.tsv`、`chunks/foods_004.zh.tsv`、`foods_zh.csv`、`../foods.csv`、`../food_nutrients.csv`、`data/terminology_food.tsv`、`data/terminology_overrides.tsv`、`data/_terms_extra1.tsv`、`data/_terms_extra5.tsv`、`data/_terms_extra6.tsv`、`data/_terms_extra10.tsv`、`data/_terms_mod.tsv`、`data/_terms_phrase.tsv`、`data/head_word_divergences.tsv`、`data/cross_chunk_divergences.tsv`、`DESIGN.md`、`DELIVERY_REPORT.md`、`REVIEW_LISTS.md`、`AUDIT_PLAN.md`、`audit/findings_001.tsv`–`findings_003.tsv`、`audit/audit_002.md`、`audit/audit_003.md`。
- 标准：`../../../GB/extracted/GB_2760-2024.md`（02.01.02 动物油脂、02.01.03 无水黄油/无水乳脂）、`../../../GB/extracted/GB_7718-2025.md`（10.1 酒精度 %vol）。
- 兄弟库术语：`../../AUSNUT/translation/data/terminology_food.tsv`、`../../USDA/translation/data/terminology_food.tsv`、`../../Ciqual/translation/data/terminology_food.tsv`。
- 外部检索：
  - Cambridge Dictionary：dripping / beef dripping（「牛肉油滴」）https://dictionary.cambridge.org/zhs/%E8%AF%8D%E5%85%B8/%E8%8B%B1%E8%AF%AD-%E6%B1%89%E8%AF%AD-%E7%AE%80%E4%BD%93/dripping?q=dripping_2
  - 百度百科：suet / 板油 https://baike.baidu.com/item/Suet 、https://baike.quark.cn/baike?id=aa40debee7864cf9b7587ad11a508241
  - 百度百科：魣鳕 https://baike.baidu.com/item/%E9%AD%A3%E9%B3%95/3317014 ；Wikipedia：Common ling https://en.wikipedia.org/wiki/Common_ling
  - Cambridge Dictionary：coley https://dictionary.cambridge.org/dictionary/english-spanish/coley ；百度百科：saithe/绿青鳕 https://baike.baidu.com/item/saithe/54039639
  - 有道词典：scampi https://youdao.com/w/eng/scampi/ ；百度百科：langoustine https://baike.baidu.com/item/langoustine/52949923
  - 有道词典：Smarties https://www.youdao.com/w/Smarties/ ；Smarties 聪明豆介绍 https://kisscocoa.cn/1/54smarties.html
