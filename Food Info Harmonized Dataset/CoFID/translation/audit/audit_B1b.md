# CoFID 术语表简体中文语义审计报告（B1b：排序后半区 1,021 条）

- 审计对象：`CoFID/translation/data/terminology_food.tsv`（全表 2,042 条）
- 审计范围：按 `(en.lower(), en)` 排序后的后半区 `[1021:2042]`，首条 `Lychees`→荔枝（半区序号 0），末条 `young`→嫩（半区序号 1020），共 1,021 条
- 配套清单：`CoFID/translation/audit/findings_B1b.tsv`（24 条，字段：term_en / term_zh / issue_type / severity / evidence / suggested_fix / confidence）
- 审计性质：只读审计（未改动任何既有文件）

## 1. 覆盖声明与批次记录

**覆盖声明：全量 1021/1021 条，非抽样。** 本半区 1,021 条逐条评读，并配合全量自动扫描、实际食品名上下文核对与跨表对照；无任何跳过条目。每条均在下列 11 个批次中完成评读（每批 100 条，末批 21 条）。

| 批次 | 半区序号（0 基） | en 范围（首条 – 末条） | 条数 | 覆盖 |
|---|---|---|---|---|
| 1 | 0–99 | Lychees – mixed beans | 100 | 100/100 |
| 2 | 100–199 | Mixed curry spices – Oil, soya | 100 | 100/100 |
| 3 | 200–299 | Oil, sunflower – Pesto sauce | 100 | 100/100 |
| 4 | 300–399 | Pheasant – Pudding, rice | 100 | 100/100 |
| 5 | 400–499 | Pudding, sponge – Rocket | 100 | 100/100 |
| 6 | 500–599 | Roe – Shepherd's pie | 100 | 100/100 |
| 7 | 600–699 | sherbert – stewing | 100 | 100/100 |
| 8 | 700–799 | stewing steak – Tea | 100 | 100/100 |
| 9 | 800–899 | Tea, black – Water chestnuts | 100 | 100/100 |
| 10 | 900–999 | Watercress – with skin | 100 | 100/100 |
| 11 | 1000–1020 | with spaghetti – young | 21 | 21/21 |

不属本半区（由 B1a 负责）：`'30% less fat'` … `luxury` 共 1,021 条。本报告仅在“跨半区一致性提示”处引用，不对 B1a 条目出具 findings。

## 2. 方法与脚本口径

1. **切分口径**：用 WSL 内 `python3`（csv 模块，读取 `utf-8-sig`）载入 `data/terminology_food.tsv` 全部 2,042 条，按 `sorted(rows, key=lambda r: (r["en"].lower(), r["en"]))` 稳定排序，取 `[1021:]` 作为本半区；脚本断言 `len == 1021`、首条 `Lychees`、末条 `young`，确保与 B1a 的分工可复现。
2. **完整性全量扫描**（对 1,021 条 × 约 20 项规则）：空 zh、zh==en 直通、en/zh 首尾空白、zh 内 ASCII 字符、拉丁字母、半角空格、全角括号配对、ASCII 括号配对、含逗号但 match_type≠组合、组合但 en 无逗号、单词但 en 含空格、短语但 en 无空格、单词但 en 含逗号、zh 不含汉字；以及 en 大小写不敏感重复、(en, zh) 重复、zh 相同分组、category / match_type / source 分布。
3. **语义评读**：逐条对读 en 与 zh，结合 category、match_type、source 判断是否偏离英国英语食品语义（courgette/swede/mince/chips/crisps/biscuit/pudding/scone/crumpet/black pudding/offal 等英式用语）、是否存在错译、漏译、增译、术语不一致、修饰语缺失、物种部位错配等。
4. **上下文核对**：对可疑词条，用 `CoFID/foods.csv`（2,886 条英文食品名）与 `translation/foods_zh.csv`（合成后的中文食品名）反查实际出现位置，确认术语在真实条目中的含义与合成结果；必要时查阅 `CoFID/food_nutrients.csv`（仅用于个别物种/配料歧义判断，例如 `Mushrooms, Chinese` 与 `Mushrooms, shiitake, dried` 的营养差异、`Wiener schnitzel` 的成分特征）。
5. **设计约束核对**：对照 `DESIGN.md`、`data/terminology_overrides.tsv`（47 条锁定覆盖）、`data/_context_dependent.tsv`（whole/brown/thick/light/mature 规则）、`DELIVERY_REPORT.md`、`REVIEW_LISTS.md`、`data/cross_chunk_divergences.tsv`、`data/head_word_divergences.tsv`。锁定覆盖（override）与上下文规则本身不重复上报；只有当覆盖组合在具体条目中产生错误（如 `Sweetcorn, baby`）时才出具发现。
6. **一致性对照**：
   - 半区内：同一英语概念译名不一致（shortcrust / short pastry、wedges / Potato wedges、with bones and skin / with skin and bones、with vegetable oil / with rapeseed oil / with butter、lean beef / lean lamb / lean pork、spread 系列、black bean sauce 系列等）；
   - 跨半区：用本半区 zh 反查低半区“同 zh 不同 en”清单，逐项判断是否为良性同义/语境差异；
   - 跨库：将本半区每条 en 对 `AUSNUT / USDA / Ciqual` 三库 `translation/data/terminology_food.tsv` 做大小写不敏感精确匹配：共 204 条同 en 同 zh、51 条同 en 异 zh，逐条核对，差异均源于已锁定的 override 或 AUSNUT 优先继承（见第 5 节），未发现需要上报的跨库语义错误。
7. **外部核验**：对少数文化/物种专名做了定向网络检索（red peas、marrowfat peas、Weetabix 中文名、whelks 中文名、wing quarter 分割、baby corn 中文名、Toad in the hole 中文译名、Chinese dried mushrooms、Wiener schnitzel 常见中译），用于支撑或排除疑点；非系统性外部审查。
8. **输出口径**：`findings_B1b.tsv` 以 Python csv.writer 生成（编码 utf-8 **无 BOM**、分隔符 `\t`、行结束 `\n`、字段内无制表符/换行、无 ASCII 双引号）；issue_type 使用任务词表（本报告实际用到：误译、漏译、增译、术语不一致、术语表错误）；S1/S2 每条都给出具体证据与可替换译名；不重复 (term_en, issue_type)。

## 3. 结果汇总

**共 24 条发现：S1 = 1 条，S2 = 6 条，S3 = 17 条。** 置信度：high 11 条、medium 13 条、low 0 条。

| issue_type | S1 | S2 | S3 | 合计 |
|---|---|---|---|---|
| 误译 | 1 | 3 | 6 | 10 |
| 术语不一致 | 0 | 3 | 7 | 10 |
| 漏译 | 0 | 0 | 2 | 2 |
| 增译 | 0 | 0 | 1 | 1 |
| 术语表错误 | 0 | 0 | 1 | 1 |
| 合计 | 1 | 6 | 17 | 24 |

本半区结构（1,021 条）：
- **category**：食品 688、加工 121、部位 58、描述 43、配餐 34、计量 18、营养 17、香料 12、风味 12、称重 6、菜式 5、包装 4、产地 2、分级 1。
- **match_type**：短语 442、单词 354、组合 225。
- **source**（16 个）：`_terms_mod.tsv` 197、`_terms_phrase.tsv` 169、AUSNUT 157、`_terms_food.tsv` 118、`_terms_extra1.tsv` 68、USDA 63、`_terms_extra3.tsv` 61、`_terms_extra5.tsv` 56、`_terms_extra10.tsv` 34、`_terms_extra6.tsv` 30、`_terms_extra8.tsv` 25、override_uk 17、`_terms_extra7.tsv` 15、`_terms_extra2.tsv` 6、`_terms_extra4.tsv` 4、`_terms_extra11.tsv` 1。
- 发现按 category 分布：食品 13、加工 7、配餐 2、称重 1、部位 1；按 match_type 分布：短语 17、组合 5、单词 2（`made up`、`marrowfat`）。

## 4. 详细发现

### 4.1 S1（必须修复，1 条）

**1) `Red pea loaf` → 「红豆糕」（误译；置信 medium）**
- 证据：en 条 `Red pea loaf`（`_terms_extra5.tsv`，对应食品 9015853）。在加勒比/牙买加英语中 **red peas 即红芸豆/红腰豆（red kidney beans）**（Wikipedia “Red peas soup”：“made with kidney beans (known locally as red peas)”；“Kidney bean” 条目：“In Jamaica, they are referred to as red peas”）。该菜为以红芸豆为主料的咸味豆糕/loaf（烤糕）。zh「红豆糕」是中式**赤小豆（adzuki）甜点**。豆种（红芸豆 vs 赤小豆）与菜品性质（咸味主食烤糕 vs 甜点）双重错配，读者会把它当成中式红豆糕，属食物身份错误，应列为 S1。
- 建议修复：`红芸豆烤糕`
- 说明：也可写作「红芸豆素烤糕（red pea loaf）」；“烤糕”措辞可再议，但「红豆糕」必须改。

### 4.2 S2（建议修复，6 条）

**2) `Sweetcorn, baby` → 「嫩玉米」（误译；置信 high）**
- 证据：en 条 `Sweetcorn, baby`（`_terms_phrase.tsv`），食品 9013634 «Sweetcorn, baby, boiled in unsalted water» → 「嫩玉米，无盐水煮」、9013635 «…stir-fried in rapeseed oil» → 「嫩玉米，用菜籽油炒」。baby corn 指**整穗食用的幼嫩玉米穗**，标准中文名为「玉米笋」；「嫩玉米」在中文通常指**籽粒食用**的嫩甜玉米。本行是 override `baby`→嫩（对 `Spinach, baby`→嫩菠菜成立）与 `Sweetcorn`→甜玉米 的机械组合：把整穗的玉米笋译成“嫩的甜玉米”，部位与品类错配。
- 建议修复：`玉米笋`（应在组合层新增 `Sweetcorn, baby → 玉米笋`，不要改 `baby` 的通用覆盖）

**3) `with water` → 「配水」（误译；置信 high）**
- 证据：en 条 `with water`（`_terms_extra6.tsv`）仅见于食品 9017163 «Coffee and chicory essence, with water» → 「咖啡与菊苣香精，配水」。低半区另有未稀释的 `Coffee and chicory essence` → 「咖啡与菊苣香精」，可见 “with water” 指**加水冲调/稀释后饮用**，不是“配餐饮用水”；与同表 `made up with water` → 「用水冲调」等系列相悖。「配水」会被理解为佐餐饮品。
- 建议修复：`用水冲调`

**4) `mashed with reduced fat spread` → 「加减脂涂抹脂捣碎」（术语不一致；置信 high）**
- 证据：en 条 `mashed with reduced fat spread`（`_terms_extra3.tsv`），食品 9013554 «Potatoes, old, mashed with reduced fat spread» → 「老马铃薯，加减脂涂抹脂捣碎」。本表 spread 类统一作「……涂抹酱」：`Fat spread`→脂肪涂抹酱、`Tofu spread`→豆腐涂抹酱、`Chocolate spread`→巧克力涂抹酱、`Chocolate nut spread`→巧克力坚果涂抹酱。「涂抹脂」不成词，且与同系列 `mashed with butter`→加黄油捣碎 不对称。
- 建议修复：`加减脂涂抹酱捣碎`

**5) `short pastry` → 「短酥皮」（术语不一致；置信 high）**
- 证据：en 条 `short pastry`（`_terms_extra10.tsv`），食品 9019643 «Sausage rolls, short pastry, homemade» → 「香肠卷，短酥皮，家庭自制」。short pastry 即 shortcrust pastry（英式油酥面团，short 指“酥性”）；本表 `shortcrust`→酥皮、`Pastry, shortcrust`→酥皮、`one crust`/`single crust`→单层酥皮。「短酥皮」把 short 直译成“短”，与同表「酥皮」并存，同一概念两种译名。
- 建议修复：`酥皮`

**6) `Passion fruit juice` → 「西番莲汁」（术语不一致；置信 high）**
- 证据：en 条 `Passion fruit juice`（`_terms_extra5.tsv`），食品 9014285 → 「西番莲汁」；而同一水果在表内已有通行译名：`Passion fruit`→百香果，食品 9014178/9014179 «Passion fruit, flesh and pips» → 「百香果，果肉与籽」。「西番莲」是西番莲属/百香果的别称，虽不算错，但同表一名两译，读者容易误认为两种水果；合成名称「西番莲汁」与「百香果，果肉与籽」无法对应。
- 建议修复：`百香果汁`

**7) `stir-fried with peppers in black bean sauce` → 「配辣椒黑豆酱炒制」（误译；置信 medium）**
- 证据：en 条（`_terms_extra8.tsv`），食品 9019570 «Chicken, stir-fried with peppers in black bean sauce, homemade» → 「鸡肉，配辣椒黑豆酱炒制，家庭自制」。英语结构为 with peppers（甜椒；本表 override `Peppers`→甜椒、`Peppers, green`→青椒）＋in black bean sauce（豆豉酱；低半区 `in black bean sauce`→豆豉酱）。zh「配辣椒黑豆酱炒制」把 peppers 并入酱名，读成“辣椒黑豆酱”，并使酱名从「豆豉酱」变成「黑豆酱」，配料与酱名同时偏移。
- 建议修复：`配甜椒豆豉酱炒制`

### 4.3 S3（细节/可选修复，17 条）

| # | term_en | term_zh | issue_type | 证据与说明 | 建议修复 | 置信 |
|---|---|---|---|---|---|---|
| 8 | `made up` | 冲调 | 术语表错误 | en 含空格，按 DESIGN 的 match_type 规则应为「短语」（同族 `made up with water` 等均为短语）；本行 source=`_terms_mod.tsv` 却标「单词」，是本半区唯一“单词+空格”条目（全表也仅此一例）。 | match_type 改为 `短语`（zh 不变） | high |
| 9 | `with vegetable oil` | 用植物油 | 术语不一致 | 同类句式“菜品, with 油, homemade”15 处作「用植物油」（category=加工，如食品 9015675 «Bhaji, cabbage and potato, with vegetable oil» → 「巴吉（bhaji），卷心菜马铃薯，用植物油」）；而 4 处 `with rapeseed oil` 作「加菜籽油」（category=配餐，如 9015397「…加菜籽油，家庭自制」）、`with butter` 作「加黄油」。同结构条目动词与 category 均不一致。 | `加植物油`（category 统一为 配餐） | high |
| 10 | `weighed with skin and bones` | 带皮带骨称重 | 术语不一致 | 同义条 `weighed with bones and skin`→「连骨连皮称重」（合成食品名中约 40 处使用），又有 `weighed with skin`→连皮称重、`weighed with bones`→连骨称重；本行「带皮带骨称重」另立体例，食品 9016488「沙丁鱼，仅肉，烧烤，带皮带骨称重」成为孤例。 | `连骨连皮称重` | high |
| 11 | `Potato wedges` | 马铃薯角 | 术语不一致 | 同义条 `wedges`→「薯角」（AUSNUT）；同一食品两种译名并存：9013493「老马铃薯，薯角…」（Potatoes, old, wedges）与 9013566「老马铃薯，马铃薯角…」（Potatoes, old, potato wedges），9013483「马铃薯角，零售，熟的」。「薯角」为通行菜名。 | `薯角` | high |
| 12 | `made with lean lamb` | 用瘦肉羊肉制作 | 术语不一致 | 同系列 `made with lean beef`→「用瘦牛肉制作」（`_terms_mod.tsv`），`lean`→瘦；食品 9019585「爱尔兰炖菜，用瘦肉羊肉制作，家庭自制」重复累赘。 | `用瘦羊肉制作` | high |
| 13 | `made with lean pork` | 用瘦肉猪肉制作 | 术语不一致 | 同系列 `made with lean beef`→「用瘦牛肉制作」，`lean`→瘦；食品 9019668「猪肉，糖醋，用瘦肉猪肉制作，家庭自制」叠字重复。 | `用瘦猪肉制作` | high |
| 14 | `Meat spread` | 肉酱涂抹 | 术语不一致 | 本表 spread 类食品统一作「……涂抹酱」（脂肪涂抹酱、豆腐涂抹酱、巧克力涂抹酱、巧克力坚果涂抹酱）；食品 9019506。zh 把中心词「涂抹酱」倒置为动词性「涂抹」，且「肉酱」易读作意面肉酱。 | `肉涂抹酱` | medium |
| 15 | `marrowfat` | 髓粒豌豆（marrowfat） | 误译 | marrowfat（peas）为英国大粒豌豆品种（mushy peas 原料），词典作「大粒豌豆」（Collins：大粒豌豆；Marrowfat peas：大粒豌豆）；zh「髓粒」按 marrow=骨髓 字面生造，与骨髓无关，虽有英文括注仍易误导。 | `大粒豌豆（marrowfat）` | medium |
| 16 | `Peas, marrowfat` | 髓粒豌豆（marrowfat） | 误译 | 同上；食品 9013562 «Peas, marrowfat, canned, re-heated, drained» → 「髓粒豌豆（marrowfat），罐装，重新加热，沥干」。「髓粒豌豆」非中文通用名。 | `大粒豌豆（marrowfat）` | medium |
| 17 | `Whiting, in crumbs` | 裹碎屑牙鳕 | 漏译 | 英式炸鱼的 in crumbs 即 in breadcrumbs（裹面包屑）；同表已有 `Plaice, in breadcrumbs`→裹面包屑欧鲽、`Scampi, in breadcrumbs`→裹面包屑斯坎皮虾。食品 9016162–9016167 均作「裹碎屑牙鳕」，漏“面包”义。（低半区 `in crumbs`→裹碎屑、`coated in crumbs`→裹碎屑 属 B1a 范围，建议一并统一。） | `裹面包屑牙鳕` | medium |
| 18 | `Pakora/bhajia` | 帕科拉 | 漏译 | en 并列两种印度炸物：pakora（`Pakora`→帕科拉（pakora））与 bhajia（bhaji 变体，`Bhaji`→巴吉（bhaji））；zh 只译「帕科拉」，漏 bhajia 且未保留英文括注。食品 9015653、9015826–9015832 均如此。 | `帕科拉/巴吉（pakora/bhajia）` | medium |
| 19 | `white fish` | 白鱼 | 误译 | white fish 是鳕鱼、黑线鳕等白肉鱼的统称（White fish, dried, salted；Fishcakes, white fish；Pie, fish, white fish），不是物种名；中文「白鱼」常指鲤科白鱼（翘嘴鲌），易与「白肉鱼」这一类别名相混。食品 9016158「白鱼，干制，加盐」、9016407「白鱼鱼饼」等沿用。（低半区组合 `Fishcakes, white fish`→白鱼鱼饼 属 B1a 范围。） | `白肉鱼` | medium |
| 20 | `oven ready` | 烤箱即食 | 误译 | 仅见于食品 9013487/9013488 «Potato chips, oven ready, no batter, baked» → 「薯条，烤箱即食，无面糊，烤制」；oven ready 指冷冻/预加工薯条无需油炸、可直接入烤箱烤制，「即食」意为开袋即食，与同条已标「烤制」矛盾。 | `烤箱用（免油炸）` | medium |
| 21 | `with dumplings` | 配饺子 | 误译 | 食品 9019590 «Stew, beef, with dumplings, homemade» → 「牛肉炖菜，配饺子，家庭自制」；英国炖菜中的 dumplings 是面粉/板油面团子，并非中式饺子，易误解为配水饺。（低半区 `Dumplings`→饺子 属 B1a 范围。） | `配英式面团子（dumplings）` | medium |
| 22 | `Tea, Chinese, leaves` | 中式茶叶茶 | 增译 | 食品 9017170 «Tea, Chinese, leaves, infusion» → 「中式茶叶茶，冲泡」；en 的 Tea 与 leaves 分别为「茶」与「茶叶（散叶）」，直拼成「茶叶茶」重复「茶」字，读来不通。 | `中式散叶茶` | medium |
| 23 | `Stir-fry beef with green peppers and blackbean sauce` | 青椒黑豆酱炒牛肉 | 术语不一致 | 本表 `in black bean sauce`→「豆豉酱」（低半区）；本行把 blackbean sauce 译作「黑豆酱」，与「豆豉酱」不一致；同源问题亦见第 7 条 `stir-fried with peppers in black bean sauce`。 | `青椒豆豉酱炒牛肉` | medium |
| 24 | `Pork, hand` | 猪前腿（手部） | 误译 | 食品 9018601–9018604 «Pork, hand, shoulder joint, …» → 「猪前腿（手部），肩肉整块，…」。Pork, hand 为英式分割的猪前腿（含肩关节）；括注「（手部）」把分割词 hand 按人体部位直译，猪并无“手部”。同表分割词习惯保留英文括注（如「肩排（collar）」）。 | `猪前腿（hand）` | medium |

## 5. 交叉核对结果（跨库与跨半区）

### 5.1 跨库（AUSNUT / USDA / Ciqual）

- 本半区 en 在三库中的精确匹配：AUSNUT 884 条、USDA 994 条、Ciqual 601 条有同名词条；其中 **同 en 同 zh 204 条**、**同 en 异 zh 51 条**。
- 51 条差异逐条核对，均为已锁定的 override 或 AUSNUT 优先继承，不构成需要上报的问题，例如：
  - override 类：`Marrow` 菜瓜（USDA 骨髓）、`mince` 肉末（AUSNUT 绞肉）、`minced` 绞碎（USDA 切碎）、`Pasty` 馅饼（pasty）（AUSNUT 康沃尔馅饼）、`Peppers` 甜椒（USDA 辣椒）、`Potato chips` 薯条（USDA 薯片）、`Potatoes` 马铃薯（USDA 土豆）、`Rice` 米（AUSNUT 米饭/USDA 大米）、`Squash` 南瓜（AUSNUT 西葫芦）、`Tortilla` 薄饼（tortilla）（USDA 玉米薄饼）、`pink` 粉红（USDA 粉色）、`old` 老（USDA 陈）、`steamed` 蒸制（USDA 蒸的）、`sweetened` 加糖（USDA 加糖的）、`trimmed` 修整（USDA 修整的）、`unsweetened` 未加糖（USDA 未加糖的）、`yellow` 黄（USDA 黄色）、`scrambled` 炒蛋（USDA 炒蛋的）等。
  - 继承/风格类：`meat` 肉（AUSNUT 肉类/USDA 肉）、`Marmalade` 柑橘果酱（USDA 橘子酱）、`Pastry` 酥皮点心（USDA 糕点）、`Quiche` 乳蛋饼（USDA 法式咸派）、`Shortbread` 苏格兰酥饼（USDA 黄油酥饼）、`Trail mix` 什锦果仁（trail mix）（USDA 无括注）、`Trifle` 英式分层甜点（trifle）（AUSNUT 分层甜点）、`UHT` UHT 灭菌（Ciqual 超高温灭菌）、`Sole` 鳎鱼（Ciqual 龙利鱼）、`white` 白（USDA 白肉）、`made with water` 用水制作（AUSNUT 用水冲调，本表区分 made with water 与 made up with water，属有意设计）等。
- 结论：跨库未发现新的 S1/S2 语义问题；本报告发现的 S2/S3 问题均与跨库选择无关（`Red pea loaf`、`Sweetcorn, baby`、`with water` 等在三库中无同名条目，或问题来自 CoFID 独有的组合/override 结构）。

### 5.2 跨半区提示（不生成 B1a findings）

以下同一概念在低半区（B1a 范围）与本半区译法不一致，供主代理合并处理：
- `in crumbs` / `coated in crumbs`（低半区）→「裹碎屑」vs 本半区 `Whiting, in crumbs`（第 17 条，建议「裹面包屑…」）——建议同步统一。
- `Fishcakes, white fish`（低半区组合）→「白鱼鱼饼」vs 本半区 `white fish`（第 19 条，建议「白肉鱼」）——建议同步统一。
- `Dumplings`（低半区）→「饺子」vs 本半区 `with dumplings`（第 21 条，建议「配英式面团子（dumplings）」）——建议同步统一。
- `Pastry, flaky`（低半区）→「酥皮」与本半区 `Pastry, shortcrust`→「酥皮」同 zh（低半区另有 `Pastry, flaky/puff`→千层酥皮），属 B1a 范围；本报告仅提示，不出具 findings。
- 其他跨半区同 zh 异 en（如 裹面糊 battered / coated in batter、黄油糖霜 Icing, butter / with butter icing 类、腹肉 streaky / flank、臀肉排 rump steak / chump steaks、番茄酱 Tomato sauce / ketchup、甜椒 系列、嫩 tender / baby 等）经逐项核对，均为同义互见或语境限定（不同部位/不同物种由食品名中的其他词限定），不构成语义错误或必须统一的冲突。

## 6. 已排除疑点及理由

1. **牛排熟度三分/五分/全熟**（`grilled rare`→烧烤至三分熟、`grilled medium-rare`→烧烤至五分熟、`roasted medium-rare`→烤至五分熟、`well done`/`roasted well done`→全熟）：全表统一采用中式牛排三级熟度约定，前后一致；非错误，不列为发现。
2. **single / double cream → 单倍 / 双倍**（`single`→单倍、`with single cream`→配单倍奶油、`Cream, fresh, single`→单倍鲜奶油、`Cream, fresh, double`→双倍鲜奶油）：内部一致的直译；中文行业更常说“稀奶油/淡奶油”“高脂奶油”，可作可选优化，但不构成错误，未报。
3. **zh 内含 ASCII 字符 58 条**（其中拉丁字母 47 条、半角空格 16 条，如 `曼密苹果（mammea）`、`馅饼（pasty）`、`薄饼（tortilla）`、`夸克（quark）`、`UHT 灭菌`、`1% 脂肪牛奶`、`减脂（41-62%）`、`高度（酒精度 >5%）`、`玉米/黄瓜/洋葱佐餐酱`、`几乎无脂/减肥型`、`整粒/红扁豆`）：均为英文/拉丁原名括注、数字/百分比/单位或斜杠并列约定，符合 DESIGN“数字、百分比、单位、品牌、拉丁/英文原名保留、括号保留并翻译”的规则；半角空格只出现在数字/单位/英文括注中，无中文词间空格；未报。
4. **括号内英文普通词（`（collar）` 3 条：`shoulder chops (collar)`、`shoulder joint (collar)`、`shoulder steaks (collar)`）**：为分割术语的英文括注惯例（与 tortilla、pasty、quark、tabouleh 等全表括注体例一致），且中文已译出「肩排/肩肉整块/肩肉排」；不按“残留英语”处理，未报。
5. **match_type 为「短语」但 en 无空格 48 条**（如 Mangoes、Molasses、medium、other、premium、retail、rum、spaghetti、Spirits、Squid、Strawberries、Tilapia、Tofu、Tomatoes、Vegetables、Vinegar、Walnuts、watermelon、Yogurt、Shrimps、Scallops、Peaches、Peanuts、Pears、Peas、Plums、Raisins、Raspberries、Nectarines、Nuts、Onions、Oranges、Oysters、Mussels、Mustard、Mushrooms、Noodles、Pine nuts、Jam、Lettuce、Lychees、Macadamia nuts 等）：均为 USDA/AUSNUT 源表 match_type 的原样继承（`build_terminology.py` 复制源标签），非 CoFID 人工分类错误，且不改变译文；不逐条上报。仅 `made up`（`_terms_mod.tsv`，CoFID 自制源）的“单词+空格”属 CoFID 内部异常，已列为第 8 条。
6. **连字符单词标为「短语」**（`mange-tout`、`semi-dried`、`ready-to-eat`、`non-dairy`、`sugar-snap`、`take-away` 等）：与第 5 点同类，源表标签继承或混合词惯例；未报。
7. **zh 相同的 64 组 132 条**（如 Mango/Mangoes、Milk shake/Milkshake/shake、mushroom/Mushrooms、Nut/Nuts、olive/Olives、onion/Onions、pea/Peas、potato/Potatoes、prawn/Prawns/Shrimps、Tart/Tarts、sausage/Sausages、Strawberries/strawberry、tomato/Tomatoes、vegetable/Vegetables、egg/eggs 类、weighed with bone/bones、shell/shells、stone/stones、reheated/re-heated、no added sugar/no sugar added、unbattered/no batter、one crust/single crust、re-heated/reheated、Treacle/Treacle, black、wholemeal/wholewheat、whole/masoor 等）：单复数、异体拼写或同义互见，译文本身正确；未报。其中 `no added sugar`（营养）与 `no sugar added`（加工）、`ready to eat`（包装）与 `ready-to-eat`（加工）仅 category 元数据不一致，属小瑕疵，列入不确定项/备注，不单列发现。
8. **`Milk, 1% fat` → 「1% 脂肪牛奶」**：数字+空格格式与全表（`减脂（41-62%）`、`可涂抹（75-80% 脂肪）`）一致；未报。
9. **`Radish` → 「萝卜」**：字典义正确（白萝卜另有 `Radish, white/mooli`→白萝卜）；合成名「萝卜，红，肉与皮，生的」（Radish, red…）为分段拼合，不构成错译；未报。
10. **`Mushrooms, Chinese` → 「中式蘑菇」**：与 `Salted fish, Chinese`→中式咸鱼、`Luncheon meat, Chinese`→中式午餐肉 的“中式X”系列一致；食品 9013288 «Mushrooms, Chinese, dried, raw» → 「中式蘑菇，干制，生的」可理解。虽可能更贴近英国商品名“中国干菇/冬菇”，但 CoFID 另有独立香菇条目、物种不确定，且改动会破坏系列一致性；列入不确定项，不列为发现。
11. **`Toad in the hole` → 「洞中蟾蜍」**：英语菜名比喻的直译，中文食谱/媒体常见（“蟾蜍在洞/洞中蟾蜍/洞里的蟾蜍”），并非真含蟾蜍；可选加英文括注「洞中蟾蜍（toad in the hole）」，但不属错译，未报。
12. **`Smoothies` → 「冰沙」**：中文商业常用名（水果冰沙/思慕雪），非错误；未报。
13. **`Pilaf` → 「皮拉夫饭」与 `Pilau` → 「皮劳饭」**：两词为同一菜式的不同英文拼写，但源文各自拼写不同、音译各自成立，且 `Pilau, egg and potato` 等组合均按「皮劳饭」系列一致；不强制统一，未报。
14. **`Thai green` → 「泰式青咖喱」、`Thai fragrant` → 「泰国香米」、`Rice` → 「米」override 导致的合成名重复**（如「咖喱，鸡肉，泰式青咖喱，外卖与餐厅」、「米，泰国香米，生的」、「米，皮劳饭，原味，家庭自制」、「米，咸味，含鸡肉，牛肉，蘑菇蔬菜多种口味，干制，未烹制」）：术语本身正确，重复属于分段拼合产物（其中一个片段自带中心词），非术语语义错误；建议在合并层或新增组合条目优化，未列为 findings。
15. **`white meat` → 「蟹肉」、`white and brown meat` → 「蟹肉与蟹黄」**：全库中 “white meat” 只出现在蟹类条目（«Crab, white meat, purchased cooked» 9016441 等），现有语境下正确；但该通用词条若遇到非蟹类 white meat 会误译，已列入不确定项作风险提示，未报。
16. **`Truffles` → 「松露巧克力」**：CoFID 中仅 «Truffles, mocha/rum, homemade» 等糖点条目，正确。
17. **`Weetabix type` → 「维他麦（Weetabix）型」**：Weetabix 官方中文名「维他麦」（亦有「维多麦」），可接受；未报。
18. **`Whelks` → 「峨螺」**：辞书「峨螺/蛾螺」并用；未报。
19. **`Whitebait` → 「银鱼」**：英式 whitebait（幼鲱/小杂鱼整条油炸）与中式银鱼（银鱼科）并非同一物种，但为词典常用译名，CoFID 亦为整条油炸的小鱼语境；未报，列入备注。
20. **`Yam` → 「山药」、`Tapioca` → 「木薯淀粉」**（AUSNUT 继承；食品 9011027 «Tapioca, raw» → 「木薯淀粉，生的」）：中文惯用名/继承译法，未报，Tapioca 列入不确定项。
21. **`urad gram` → 「乌拉德豆」**：与 `Black gram`→黑绿豆、组合 `Black gram, urad gram, whole`→黑绿豆（乌拉德豆），组合条已把双名备齐；`Urad dahl`→乌拉德达尔豆糊 亦一致；未报。
22. **`Nashi` → 「纳西梨」**（合成名「梨，纳西梨，肉与皮，生的」）：音译名可接受（亦作沙梨/亚洲梨）；未报，列入备注。
23. **`Whopper` → 「华堡」**：汉堡王该产品在台湾译「华堡」，大陆常用「皇堡」；品牌译名地区差异，非误译；未报，列入备注。
24. **音译+英文括注类**（`Scampi`→斯坎皮虾、`Saveloy`→萨韦洛伊香肠、`Rohu`→露胡鱼（rohu）、`Tannia`→箭叶黄体芋（tannia）、`Pangasius`→巴丁鱼（pangasius）、`Ortaniques`→奥坦尼克柑橘（ortanique）、`Pastichio`→希腊千层面（pastichio）、`Mchicha`→姆奇查（mchicha）、`Mammie apple`→曼密苹果（mammea）、`Taramasalata`→塔拉马沙拉酱（taramasalata）、`Tabouleh`→塔布勒沙拉（tabouleh）、`Quorn`→阔恩（Quorn）、`Pavlova`→帕夫洛娃蛋糕、`Ratatouille`→普罗旺斯炖菜（ratatouille）等）：音译/功能名+英文括注规范可接受；未报。
25. **`stir-fried  in corn oil`（双空格）与 `stir-fried in corn oil` 并存**：双空格源于 `foods.csv` 中同名食品本身的双空格（«Lamb, neck fillet, strips, stir-fried  in corn oil»），为精确匹配保留；非笔误，未报。
26. **`with butter icing` → 「黄油糖霜」**（省略 with；对照 `with white sauce`→加白酱、`with cream`→含奶油）：在合成名「巧克力蛋糕，黄油糖霜，家庭自制」中作为并列成分可读；未报，列为可选优化。
27. **`Vegetable bake` → 「蔬菜烘焙」、`Turkey and pasta bake` → 「火鸡意面烘焙」、`Potato, leek and celery bake` → 「马铃薯，韭葱与芹菜烘焙」**：三处一致，bake 直译「烘焙」（焗烤菜的广义），可理解；未报，列为可选优化（「焗烤」）。
28. **`meat topped` → 「肉浇头」**（披萨，肉浇头，零售与外卖）：浇头为口语化但可理解的“配料”译法；未报，列为可选优化。
29. **`mixed flavours`→混合口味、`mushroom and vegetable varieties`→蘑菇蔬菜多种口味**：varieties 泛指“品种/口味”，在合成名「…含鸡肉，牛肉，蘑菇蔬菜多种口味…」中可读；未报。
30. **`Fishcakes, white fish`（低半区）等跨半区同 zh**：见 5.2，均不属本半区 findings。

## 7. 完整性扫描结果（全量 1,021 条）

- 空 zh：**0**；zh==en（直通）：**0**；en/zh 首尾空白：**0**。
- 全角括号不配对：**0**；ASCII 括号不配对：**0**。
- 含逗号但 match_type≠组合：**0**；组合但 en 无逗号：**0**；短语但 en 含逗号：**0**；zh 不含汉字：**0**。
- **单词但 en 含空格：1 条** → `made up`（第 8 条，已列 S3 术语表错误）。
- 短语但 en 无空格：48 条（源表标签继承/连字符词，见第 6 节第 5、6 点）。
- zh 含 ASCII 字符：58 条（拉丁字母 47、含空格 16；均为括注、数字、单位、百分号、斜杠约定，见第 6 节第 3 点）。
- en 大小写不敏感重复：**0**；(en, zh) 重复：**0**；zh 相同分组：64 组、涉及 132 条（同义互见，见第 6 节第 7 点）。
- category：食品 688、加工 121、部位 58、描述 43、配餐 34、计量 18、营养 17、香料 12、风味 12、称重 6、菜式 5、包装 4、产地 2、分级 1；无空值。match_type：短语 442、单词 354、组合 225；无空值。source：无空值/未知来源（16 个来源，分布见第 3 节）。

## 8. 不确定项

1. **`wing quarter` → 「翅腿四分之一」**：CoFID 有 8 条 «Chicken, wing quarter, raw/casseroled/roasted…» 食品。英式禽肉分割 “wing quarter” 具体指带翼的前四分之一（胸+翼+部分背）还是“翅+腿”组合，网络检索未获权威定义（美国 9 CFR 有 “breast quarter = half a breast with the wing and a portion of the back”，但无 “wing quarter” 定义）。暂保留原译并按不确定处理；建议由禽肉分割标准核实后命名（如“翼部四分之一（带翼胸肉）”或“翅腿四分之一”）。
2. **`Mushrooms, Chinese` → 「中式蘑菇」**：可能对应英国商品名 “Chinese dried mushrooms”（干冬菇/香菇），但 CoFID 另有独立条目 «Mushrooms, shiitake, dried, raw»（9013294），两者营养数据不同（9013288：蛋白 10.0 g、碳水 59.9 g、钠 38 mg、能量 1188 kJ；9013294：蛋白 9.6 g、碳水 63.9 g、钠 13 mg、能量 1238 kJ），不宜断定为中国香菇；且“中式X”与中式咸鱼/中式午餐肉 系列一致，故暂不列为发现。
3. **`white meat` → 「蟹肉」**：当前 CoFID 仅在蟹类条目出现，语境正确；作为通用词条存在泛化风险（若未来有非蟹类 white meat 将误译），建议保留观察或限定语境。
4. **`Tapioca` → 「木薯淀粉」**：英文 Tapioca, raw（9011027）可能指木薯珍珠/木薯颗粒或木薯淀粉；为 AUSNUT 继承译法，未改动。
5. **`Nashi` → 「纳西梨」**：音译名；中文标准或作“沙梨/亚洲梨”。
6. **`Whopper` → 「华堡」**：台湾译名；大陆常用“皇堡”。
7. **`Whitebait` → 「银鱼」**：英式 whitebait 与中式银鱼物种不同，属词典译名；可考虑改“油炸小杂鱼（whitebait，银鱼状小海鱼）”，但非必须。
8. **分类元数据小瑕疵**：`no added sugar`（营养）vs `no sugar added`（加工）；`ready to eat`（包装）vs `ready-to-eat`（加工）；`with vegetable oil`（加工）vs `with rapeseed oil`/`with butter`（配餐）——其中 `with vegetable oil` 已在第 9 条提示统一 category，其余视为主代理可选的元数据清理，不影响译文。
9. **`Red pea loaf` 的修复译名**：「红芸豆烤糕」中“烤糕”措辞可再商（如“红芸豆素糕/红芸豆 loaf（咸味）”），但「红豆糕」必须更正。
10. **可选风格优化（不计为错误）**：single/double cream 的「单倍/双倍」；`Toad in the hole` 加英文括注；`with butter icing` 改为“加黄油糖霜”；`Vegetable bake`/`Turkey and pasta bake` 改“焗烤”；`meat topped` 改“肉类配料”。

## 9. 局限

1. 本审计以术语表（en/zh/category/match_type/source）为核心，未对 1,021 条术语所涉全部食品的营养数值逐一复核；营养数据仅用于个别物种/配料歧义的判断（如蘑菇、Wiener schnitzel）。
2. 外部核验为非系统性的定向检索（red peas、marrowfat、Weetabix、whelks、wing quarter、baby corn、Toad in the hole、Chinese mushrooms 等）；未穷尽所有地区性食品标准/词典译名（如 GB 标准、地方别名）。
3. 对音译类/地方性食品名（斯坎皮虾、萨韦洛伊香肠、帕特拉叶、帕科拉、露胡鱼等）采用“可接受即不报”的口径；未逐一另拟替代译名。
4. 合成食品名（`foods_zh.csv`）只做定向抽查（约 100+ 次上下文查询），用于确认术语在真实条目中的用法与合成效果，未对合并层做全量审计；合成层的重复/拼合问题（第 6 节第 14 点）仅作备注。
5. 跨库核对仅基于三库 `terminology_food.tsv` 的 en 精确（大小写不敏感）匹配，不处理同义异名、音译对应或仅存在于 foods 表的条目；差异判定依据 DESIGN 与 override 记录。
6. “正确译名”的判断存在主观区间（尤其 S3 类措辞与可选优化）；本报告对每条发现给出了置信度与可执行修复建议，最终采纳由主代理统筹。
7. 本次为只读审计，未实际修改术语表或验证修复后的合成输出；修复后建议重跑 `build_terminology.py` 相关校验与合并回归。

## 10. 状态声明（只读）

本次审计全程只读：**未修改、未删除、未移动任何已有文件**；**未运行 git add / commit / checkout / reset / stash 或其他任何 git 写操作**。仓库内仅新增本报告 `audit/audit_B1b.md` 与配套清单 `audit/findings_B1b.tsv` 两个文件；所有临时分析脚本位于 WSL 的 `/tmp/b1b/`，未写入仓库。

- `audit/findings_B1b.tsv`：UTF-8（无 BOM）、Tab 分隔、`\n` 换行、表头为 `term_en	term_zh	issue_type	severity	evidence	suggested_fix	confidence`，24 条数据行；S1 1 / S2 6 / S3 17；无重复 (term_en, issue_type)。
- 全量覆盖：**全量 1021/1021 条，非抽样**。
