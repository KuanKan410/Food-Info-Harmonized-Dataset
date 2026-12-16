# CoFID 术语表 B1a 审计报告（前半区）

- 审计对象：`data/terminology_food.tsv` 排序后前半区（1,021 条）
- 审计类型：独立语义审计（只读）
- 交付：`audit/findings_B1a.tsv`（27 条）、`audit/audit_B1a.md`（本文件）
- 结论：**S1 4 条、S2 11 条、S3 12 条，合计 27 条**。问题集中在英式食品语义误读（carbonnade、hot pot、currants、laverbread 等）、干果/鲜果混淆、少量跨半区头词重复及源文拼写瑕疵；表体完整性扫描全部通过，未发现空译、残留英语正文、标点或重复项问题。

## 1. 范围与覆盖声明

全量 1021/1021 条，非抽样

- 切分口径（与 `audit/AUDIT_PLAN.md` 一致）：对 `data/terminology_food.tsv`（共 2,042 行）按 `(en.lower(), en)` 排序，取索引 0–1020（含）共 1,021 条为 B1a 审计范围；索引 1021 起为 B1b 范围，仅就「同一 zh / 同一概念跨半区不一致」做交叉核对，不逐条审计 B1b。
- 边界核对：第 0 条 `'30% less fat'` → `脂肪减少 30%`；第 1020 条 `luxury` → `高档`；第 1021 条（B1b 首条，未审计）`Lychees` → `荔枝`。已用脚本核对表内共 2,042 行、排序稳定、前 1,021 行与契约完全一致。
- 阅读方式：按排序后索引每 100 条为一批逐条人工阅读（共 11 批，最后一批 21 条），并辅以自动扫描、跨库对照、最长匹配回退走查、食材成分数据核对。所有 1,021 条均至少完整阅读 1 次，候选疑点逐条二次回查原文与食物行输出。

### 分批阅读记录（每 100 条，含 en 起止）

| 批次 | 索引范围 | 条数 | 起始 en | 结束 en |
|---|---|---|---|---|
| 1 | 0–99 | 100 | `'30% less fat'` | `Beans, chick peas, Kabuli, whole` |
| 2 | 100–199 | 100 | `Beans, cluster` | `Bread, ciabatta` |
| 3 | 200–299 | 100 | `Bread, white` | `Cereal bars, with fruit and/or nuts` |
| 4 | 300–399 | 100 | `Channel islands` | `Chinese 5 spice` |
| 5 | 400–499 | 100 | `Chinese barbecue` | `Cream crackers` |
| 6 | 500–599 | 100 | `cream filled` | `Duck with pineapple` |
| 7 | 600–699 | 100 | `Duck, crispy` | `Flour, chapati, brown` |
| 8 | 700–799 | 100 | `Flour, rice` | `Green beans` |
| 9 | 800–899 | 100 | `green flesh` | `Jackfruit` |
| 10 | 900–999 | 100 | `Jam` | `loaf` |
| 11 | 1000–1020 | 21 | `Lobster` | `luxury` |
| 合计 | 0–1020 | 1021 | | |

## 2. 方法、口径与工具

- 环境：Windows 下无可用 Python，统一通过 `wsl -e bash -lc 'python3 ...'` 调用 WSL Python 3。所有数据文件以 `utf-8-sig` 只读打开；`findings_B1a.tsv` 以 `csv.writer`（`delimiter="\t"`、`lineterminator="\n"`、`encoding="utf-8"`、`newline=""`）写出，无 BOM、无 CRLF。辅助脚本只放在仓库外（WSL `/tmp/b1a/` 与 Windows `%TEMP%`），未写入仓库。
- 参考文件（只读）：`DESIGN.md`、`DELIVERY_REPORT.md`、`REVIEW_LISTS.md`、`data/terminology_overrides.tsv`（47 条 override）、`data/_context_dependent.tsv`（whole/brown/thick/light/mature 规则）、`data/cross_chunk_divergences.tsv`、`data/head_word_divergences.tsv`、`data/terminology_nutrient.tsv`、`data/terminology_unit.tsv`（仅用于确认边界，营养素与单位表属 B2 不在本次范围）、`chunks/foods_001..006.tsv` 及 `.zh.tsv`、`foods_zh.csv`、`../AUSNUT|../USDA|../Ciqual/translation/data/terminology_food.tsv`、`../../foods.csv` 与 `../../food_nutrients.csv`（核对食品行与营养数据）、`build_terminology.py`、`check_terminology_compliance.py`、`audit/AUDIT_PLAN.md`、`audit/findings_B2.tsv`（格式参照）。未使用 GB 标准文本裁定食品名称（GB 28050/GB 2760 主要适用于 B2 营养素术语）。
- 辅助脚本（只读，均在 WSL `/tmp/b1a/`）：
  - `show.py`：按索引区间打印前半区条目（en/zh/category/match_type/source）。
  - `walk.py`：用与 `check_terminology_compliance.py` 相同的「按逗号切段、大小写不敏感、最长匹配（MAX_RUN=6）」规则走查全部食品行，按词条汇总实际输出（`term` 模式、`unused` 模式）。用于验证某词条在真实食品行中的落地结果，以及回退错误（如 `Gourd`）。
  - `crossdb.py`：把前半区 en（小写）与 AUSNUT/USDA/Ciqual 术语表对照，列出跨库差异，逐条判断是「文档化继承/override」还是「真实漂移」。
  - 食材成分核对：直接读取 `CoFID/food_nutrients.csv`（列 `food_id, nutrient_name, unit, amount_per_100g`），用于证实 `Currants` 为果干（水分/能量/碳水对比）。
- 每条审计按 8 项清单执行：语义正确性（误译/漏译/增译/修饰语/物种部位）、英式英语食品语义、术语表完整性、表内一致性、与锁定设计/上下文词/生僻词回退的冲突、category/match_type/source 合理性、跨库一致性、排除项（不报纯风格偏好、不重报正确 override 与可接受异译）。

## 3. 统计汇总

### 3.1 严重度

| 严重度 | 条数 | 含义 |
|---|---|---|
| S1 | 4 | 错认食品身份或营养上误导，必须修复 |
| S2 | 11 | 语义/措辞/一致性问题，建议修复 |
| S3 | 12 | 轻微措辞、重复、跨半区体例或源文小疵 |
| 合计 | 27 | |

### 3.2 问题类型

| issue_type | 条数 |
|---|---|
| 误译 | 12 |
| 术语不一致 | 9 |
| 漏译 | 2 |
| 疑似源文缺陷 | 3 |
| 术语表错误 | 1 |
| 增译 / 修饰语缺失 / 物种部位错配 / 数字符号错误 / 残留英语 / 标点格式 / 质量级不当 / note 不当 | 0 |
| 合计 | 27 |

### 3.3 置信度

| confidence | 条数 |
|---|---|
| high | 15 |
| medium | 12 |
| low | 0 |

### 3.4 半区表体结构

- match_type 分布：短语 456、单词 329、组合 235、审查锁定 1（`Gruyere` → `格吕耶尔`）。
- category 分布：食品 694、加工 123、部位 91、描述 45、香料 23、菜式 15、风味 12、营养 7、产地 4、包装 2、计量 2、分级 1、成分 1、称重 1。
- source 分布：`_terms_mod.tsv` 175、`_terms_food.tsv` 146、`_terms_phrase.tsv` 140、AUSNUT 116、`_terms_extra1.tsv` 83、`_terms_extra3.tsv` 68、USDA 67、`_terms_extra5.tsv` 42、`_terms_extra8.tsv` 37、`_terms_extra2.tsv` 32、`_terms_extra6.tsv` 29、`_terms_extra7.tsv` 29、`_terms_extra10.tsv` 26、override_uk 18、`_terms_extra4.tsv` 5、`_terms_extra11.tsv` 3、`_terms_extra9.tsv` 3、`_terms_extra12.tsv` 1、`_terms_extra13.tsv` 1。

### 3.5 完整性自动扫描（前半区 1,021 条）

| 检查项 | 结果 |
|---|---|
| zh 为空 | 0 |
| zh == en（直通） | 0 |
| en/zh 首尾空白 | 0 |
| zh 含 ASCII 标点 `, ; : ( ) ? !` | 0 |
| 全角括号不配对 | 0 |
| en 非 ASCII 字符 | 0 |
| en 大小写折叠后重复 | 0 |
| 组合（235 条）无逗号 | 0 |
| 单词（329 条）含空格 | 0 |
| 短语（456 条）不含空格 | 60（多为 USDA/AUSNUT 继承的单字条目或连字符/斜杠词，如 `Almonds`、`Apples`、`average`、`alcohol-free`、`baked/grilled`、`Bread, strong`… 属来源表的 match_type 分类习惯，不产生错误，见第 6 节） |
| zh 含拉丁字母 | 85（均为全角括号内英文/拉丁名/品牌/缩写释义，或 `BP`、`Quorn`、`Complan`、`Build up`、`St Paulin`、`UHT`、`Creme egg` 等品牌与缩写，属允许体例） |
| zh 含半角空格 | 26（均为 CJK 与数字/符号间的 pangu 风格空格，如 `脂肪减少 30%`、`1% 脂肪`、`低脂（26-39%）`、`酒精度 <4%`，与表内其他条目一致，非缺陷） |
| zh 含全角括号 | 97（均为成对括号） |
| 半区内「不同 en、相同 zh」组 | 均为单复数/同义异形（如 `almond`/`Almonds`、`Beans, green`/`Green beans`、`batter`/`battered` 系列）或有意合并，无冲突 |

## 4. 发现详述

以下按严重度叙述；每条对应 `audit/findings_B1a.tsv` 中一行（同 `term_en` + `issue_type`），完整证据与建议改法见 TSV。

### 4.1 S1（4 条，必须修复）

1. **`Carbonnade of Beef` → `碳烤牛肉（carbonnade）`（误译，high）**
   carbonnade（carbonnade flamande）是比利时弗拉芒式啤酒炖牛肉，是慢炖菜，不是炭火烤制；zh 显系把 carbonnade 误读为 charcoal（碳烤）。实测行 9019558 输出「碳烤牛肉（carbonnade），家庭自制」，烹饪方式与菜品身份均错。建议改 `弗拉芒啤酒炖牛肉（carbonnade）`。
2. **`Hot pot` → `火锅`（误译，high）**
   英式 hot pot 是羊肉/牛肉与马铃薯层叠、加汤汁入烤箱慢焗的砂锅炖菜；行 9019522（`Hot pot, lamb/beef with potatoes, retail, reheated`）输出「火锅，羊肉/牛肉配马铃薯，零售，重新加热」。「火锅」在中文中默认指中式涮火锅，属食品身份错误；表内第 945 条 `Lancashire hotpot` 已译「兰开夏炖锅（hotpot）」，本表自身的正确对应即「炖锅」。建议改 `炖锅（hot pot）`。
3. **`Currants` → `醋栗`（误译，S1，high）**
   CoFID 的 `Currants`（行 9014074）为干制小葡萄干（dried currants / Zante 小葡萄干），非新鲜醋栗或鹅莓。营养数据为水分 15.7 g、能量 267 kcal、碳水 67.8 g、总糖 67.8 g /100 g，与同表 `Sultanas`（水分 15.2 g、275 kcal、碳水 69.4 g）同属果干；而新鲜红醋栗 9014249 为水分 82.8 g、21 kcal、碳水 4.4 g，新鲜黑醋栗 9014053 为水分 77.4 g、28 kcal、碳水 6.6 g。把高糖果干译成鲜食浆果，在营养与份量理解上均有误导；AUSNUT 术语表亦区分 `Currant`→「醋栗（加仑）」与 `Currant, dried`→「无核小葡萄干」。建议改 `无核小葡萄干`。
4. **`Gourd` → `瓠瓜`（术语表错误，S1，high）**
   表中 `Gourd` 已有 6 个具体组合（ash→冬瓜、bottle→葫芦、kantola→康托拉瓜、ridge→棱角丝瓜、snake→蛇瓜、tinda→印度圆瓜），唯缺 `Gourd, karela`。最长匹配回退到单词 `Gourd`（瓠瓜）＋ `karela`（苦瓜），使行 9013252（`Gourd, karela, raw`）输出「瓠瓜，苦瓜，生的」：同一食品出现两种不同瓜种，且把苦瓜（bitter gourd）误标为瓠瓜（bottle gourd）。建议 `Gourd` 改为通用「瓜类」，并新增组合 `Gourd, karela` → `苦瓜`（输出「苦瓜，生的」）。

### 4.2 S2（11 条，建议修复）

- **干果/果干同源**：`Currant buns` → `醋栗面包`（行 9011948、9111009 输出「醋栗面包，烘烤/零售」）——英式 currant bun 用干制小葡萄干，建议 `小葡萄干面包（currant bun）`。
- **咖喱屋菜式**：`chicken vindaloo` → `葡式辣鸡` 与同表 `lamb vindaloo` → `羊肉文达卢（vindaloo）` 不一致（行 9019567/9019568 对 9019599）；vindaloo 是印度果阿/咖喱屋辣咖喱，非「葡式」菜。建议统一为 `鸡肉文达卢（vindaloo）`。
- **鳄梨品种**：`Hass` → `哈斯鳄梨` 与 `Avocado` → `牛油果`、`Avocado, Fuerte` → `富尔特鳄梨` 冲突：行 9014386/9014387 输出「牛油果，哈斯鳄梨，仅肉…」（avocado 重复翻译），行 9014039/9014040 输出「富尔特鳄梨，仅肉」。建议新增组合 `Avocado, Hass` → `哈斯鳄梨`，并统一 `Avocado` 为 `鳄梨`。
- **四季豆漂移**：`green bean` → `菜豆`，而同表 override `Green beans` → `四季豆`、组合 `Beans, green` → `四季豆`；行 9015024 输出「菜豆巴吉」、9015755 输出「咖喱，菜豆，玛莎拉，家庭自制」，而行 9013608 输出「四季豆，干制」。建议 `green bean` → `四季豆`（`Bhaji, green bean` 同步改为「四季豆巴吉」）。
- **裹粉用语**：`coated with breadcrumbs` → `裹面包糠`，而同表 `coated in breadcrumbs`、`in breadcrumbs` 均作 `裹面包屑`（9016407、9016408、9016370）；行 9019594 输出「科夫塔肉丸，羊肉，裹面包糠，家庭自制」。建议统一为 `裹面包屑`。
- **乳脂术语**：`Butteroil` → `黄油油（butteroil）` 为字面硬译、不成词；行 9017001 输出「黄油油（butteroil），未加盐」。butteroil 即无水乳脂（无水黄油），参照同表 `Ghee` → `酥油（ghee）`。建议 `无水黄油（butteroil）`。
- **威尔士海藻**：`Laverbread` → `海藻面包（laverbread）`；laverbread 是熬煮紫菜/海苔成泥，并非面包，行 9015190 输出「海藻面包（laverbread）」易误认为烘焙面食。建议 `威尔士海藻酱（laverbread）`。
- **印度豆类**：`Beans, cluster` → `簇豆`；cluster bean 即瓜尔豆（guar），「簇豆」为生造词，行 9013080 输出「簇豆，生的」。建议 `瓜尔豆`。
- **谷物粒度**：`groats` → `碎粒`；groats 为去壳整粒（hulled kernels）而非碎粒，行 9011006 输出「荞麦，碎粒」；同项目 AUSNUT `Buckwheat groats` → `荞麦米`。建议 `去壳谷物粒（groats）` 或新增组合 `Buckwheat, groats` → `荞麦米`。
- **球茎茴香**：`Florence` → `佛罗伦萨`；CoFID 的 `Fennel, Florence` 指 Florence fennel（球茎茴香），Florence 为品种/产地名而非城市名。行 9013241/9013542 输出「茴香，佛罗伦萨，生的/无盐水煮」，与 `Fennel`→`茴香`、`Fennel seeds`→`小茴香籽` 无法区分。建议新增组合 `Fennel, Florence` → `球茎茴香（佛罗伦萨茴香）`。
- **培根漏译**：`Bacon loin steaks` → `猪腰肉排`；行 9019644 输出「猪腰肉排，瘦，烧烤」，漏译 bacon（腌制），且与新鲜猪肉行 9018521–9018526（`Pork, loin steaks…` →「猪肉，腰肉排」）几乎同名；该行钠 990 mg/100 g，明显为腌制培根。建议 `培根里脊排（bacon loin steaks）`。

### 4.3 S3（12 条，轻微/体例/源文）

- **漏译 squash**：`Blackcurrant juice drink/squash` → `黑醋栗果汁饮料`，漏「/squash（浓缩果汁）」；同表第 741 条 `Fruit juice drink/squash` → `果汁饮料/浓缩果汁`；行 9017737/9017845 输出「黑醋栗果汁饮料，未稀释/稀释」。建议 `黑醋栗果汁饮料/浓缩果汁`。
- **咸牛肉薯泥**：`Corned beef hash` → `咸牛肉薯泥`；hash 为土豆丁煎炒碎丁菜而非薯泥，行 9019572 输出「咸牛肉薯泥，家庭自制」。建议 `咸牛肉炒土豆丁（hash）`。
- **水果含片糖**：`Fruit pastilles` → `水果含片糖`；pastilles 为胶质耐嚼水果软糖（如 Rowntree's Fruit Pastilles），非含片，行 9017824 输出「水果含片糖」。建议 `水果软糖`。
- **flaky 三译**：`flaky` → `千层酥`，与 `flaky pastry` → `酥皮`、`flaky/puff` → `千层酥皮` 并存；行 9111139/9111140 输出「酥皮点心，千层酥，…」而零售款 9011852/9011854 输出「千层酥皮，…」；且 `flaky pastry` → `酥皮` 与 B 半区 `shortcrust` → `酥皮` 相撞（9019468 香肠卷仅作「酥皮」）。建议 `flaky` → `千层酥皮`（`flaky pastry` 同步）。
- **跨半区头词重复（duchesse）**：`duchesse` → `公爵马铃薯（duchesse）` 与 B 半区 `Potatoes` → `马铃薯` 叠加，行 9015850 输出「马铃薯，公爵马铃薯（duchesse）」。建议 `duchesse` → `公爵式（duchesse）` 或新增组合 `Potatoes, duchesse` → `公爵马铃薯（duchesse）`。
- **跨半区头词重复（Chard）**：`Chard` → `瑞士甜菜` 与 B 半区 `Swiss` → `瑞士` 叠加，行 9013223/9013224 输出「瑞士甜菜，瑞士，生的/无盐水煮」。建议新增组合 `Chard, Swiss` → `瑞士甜菜`，或将 `Chard` 改为 `莙荙菜`。
- **巧克力蛋**：`Creme egg` → `奶油蛋（Creme egg）`，漏译巧克力蛋壳，行 9017763 输出「奶油蛋（Creme egg）」易误认为奶油鸡蛋。建议 `奶油夹心巧克力蛋（Creme egg）`。
- **裹碎屑**：`coated in crumbs` → `裹碎屑`（与 `in crumbs` 同）；行 9016062–9016064、9015657 输出「…，裹碎屑，…」，而同表 breadcrumbs 系均作「裹面包屑」。建议 `裹面包屑`。
- **topping 三译**：`cheese topping` → `奶酪顶层`，`chicken topped` → `鸡肉浇头`、`fish topped` → `鱼浇头`，B 半区 `topping` → `顶料`（行 9015663、9015852、9111011、9111012、9017689）。建议 `奶酪顶料`，并统一 topped 系列为「顶料」。
- **源文拼写**：`commerical`（应为 commercial；zh `商业生产` 正确）；`` `roast' in corn oil ``（引号不配对，应为 `'roast' in corn oil`；zh `用玉米油“烤”` 正确）；`Canteloupe-type`（应为 Cantaloupe-type；zh `罗马甜瓜型` 正确；CoFID 源表 `foods.csv` 中 `Melon, Canteloupe-type` 同错）。三条均为源文缺陷，建议源表更正，zh 无须改动。

## 5. 跨半区核对（同一 zh / 同一概念）

- 半区边界：前 1,021 条 en 与后 1,021 条 en（小写）无交集（`'with added fibre'` 带引号版本在前半区，B 半区为不带引号的 `with added fibre`，zh 同为 `添加膳食纤维`，属 CoFID 原文引号写法差异导致的重复词条，无害，见第 6 节）。
- 前半区 zh 与 B 半区 zh 精确相同的组共 44 组，逐组核对：绝大多数为同概念异形词（如 `Barley, pearl`/B `pearl`、`Capsicum`/B `Peppers, capsicum`、`Cheese, Mozzarella`/B `Mozzarella`、`English style`/B `UK type`、`grapeseed`/B `Oil, grapeseed` 等），无冲突。
- 确认的跨半区冲突 3 处（已计入 findings）：`Chard`（对 B `Swiss`）、`duchesse`（对 B `Potatoes`）、`cheese topping`（对 B `topping`）。另 `flaky pastry` → `酥皮` 与 B 半区 `shortcrust` → `酥皮` 撞名，已在 `flaky` 条证据中记录。
- 已核对且判定不构成冲突：`Canteloupe-type`（前半区「罗马甜瓜型」）＋ B `Melon`（「甜瓜」）→「甜瓜，罗马甜瓜型」，语义等价于 Melon, cantaloupe-type，属可接受的同位语式展开（与 `Melon, Galia` 等有组合条目的处理不同，但不错译）；`Honeydew`（前半区「蜜瓜」）＋ B `Melon` →「甜瓜，蜜瓜」同理；`chump steaks`（「臀肉排」）与 B `rump steak`（「臀肉排」）属部位同义（chump 即 rump 尾端），不判冲突；`baby`→`嫩` 与 B `tender`/`young`→`嫩` 属同义合并。

## 6. 已排除疑点及理由

1. **CJK–数字/符号间半角空格（26 条）**：如 `'30% less fat'` → `脂肪减少 30%`、`1% fat` → `1% 脂肪`、`average (<4% ABV)` → `平均（酒精度 <4%）`、`low fat (26-39%)` → `低脂（26-39%）`。表内一致采用 pangu 风格留白，且位于全角括号/中文与数字之间，属排版风格，不报。
2. **括号内保留英文/拉丁名（85 条含拉丁字母）**：如 `布里（brie）`、`卡芒贝尔（camembert）`、`波特萨吕奶酪（St Paulin 型）`、`（BP 级）`、`（Build up）`、`（Quorn）`、`（Creme egg）`、`（faggots）`、`（karela）` 等，均作释义/品牌/缩写用，非残留英语正文，不报。
3. **match_type 与结构不一致（60 条短语无空格）**：如 `Almonds`、`Apples`、`Bananas`、`Biscuits`、`average`、`infant`、`large`、`bass`、`bitter` 等，系 USDA/AUSNUT 源表对单字条目也标「短语」的继承习惯；`match_type` 仅为信息字段，不参与匹配与合规判断（见 `build_terminology.py`/`check_terminology_compliance.py`），且前半区「单词含空格」0 条、「组合无逗号」0 条，不逐条报。`tendersweet`、`alcohol-free`、`baked/grilled`、`flaky/puff`、`Chevda/chevra/chewra` 等含连字符/斜杠者亦属同类的合理短语化标注。
4. **上下文词规则（`_context_dependent.tsv`）**：whole/brown/thick/light/mature 五个词未以裸词锁定；半区内出现的均为组合或短语（`Beans, …, whole`、`Bread, brown`、`brown meat`、`brown rice`、`light (60% fat)`、`light meat`、`light meat only` 等），未违反设计；`whole` 的跨块分歧（整只/整果）在 `cross_chunk_divergences.tsv` 已记录为上下文相关，不重报。
5. **47 条文档化 override**：半区内 18 条 override_uk（battered、Biscuits、braised、cheeseburger、Cheesecake、chilled、condensed、cottage、deep fried、dessert、diluted、evaporated、Fudge、Green beans、half、lentil、Lentils、loaf）逐条核对语义正确，不重报。`cottage` → `茅屋` 虽使 `Cottage pie`/`Cottage/Shepherd's` 输出「茅屋派/茅屋/牧羊人派」略显直译，但系已文档化的 override，且可理解，不重报；`dessert` → `鲜食用`、`condensed`/`evaporated` 同作 `浓缩` 亦属已批准异译（炼乳/淡炼乳区分由 B 半区处理）。
6. **`'with added fibre'` 与 B 半区 `with added fibre` 重复**：前者带引号（CoFID 原文 `Bread, white, 'with added fibre'` 写法），两者 zh 同为 `添加膳食纤维`，匹配结果一致，无冲突，不作为缺陷；仅提示构建脚本可按去引号归一化去重。
7. **`62-85%` → `牛肉含量 62-85%`；`62-85% beef` 同译**：en 单独「62-85%」不含 beef，但仅出现于 `Burger, beef, 62-85%, beef, grilled`（原文逗号断句怪异，疑为源文 `62-85% beef` 的断写）；zh 补出「牛肉含量」在上下文中正确，不报（源文小疵可留意）。
8. **`Ham, gammon joint` → `腌猪腿整块火腿`；`Ham, gammon rashers` → `火腿，腌猪腿片`**：前者组合译法与分段译法略不统一、略显重复（腌猪腿＋火腿），但语义准确（gammon joint 即整块腌猪后腿/火腿），不报。
9. **`light (60% fat)` → `低脂（60% 脂肪）`**：英式 butter 的「light」为相对黄油（约 80% 脂肪）的减脂宣称，60% 脂肪属实，且输出仅用于 `Butter, spreadable, light (60% fat)`，「低脂（60% 脂肪）」传达了产品定位与脂肪含量，可接受，不报（若追求严谨可作 `减脂型（60% 脂肪）`，属风格偏好）。
10. **`best` → `特酿`**（`Beer, bitter, best, premium` → 「苦啤，特酿，优质」）：英式啤酒强度/等级词，译「特酿」可接受，不报。
11. **`Chinese cook in` → `中式焖煮`、`Indian cook in` → `印度式焖煮`、`made with cook-in sauce` → `用焖煮酱制作`**：cook-in sauce 为英式超市「入锅同煮酱料」，译「焖煮酱」可理解，属可接受意译，不报。
12. **`Baking powder` → `发酵粉`**（USDA 继承）：泡打粉的通用中文旧称，不报。
13. **`Halibut` → `比目鱼`**（USDA 继承）：比目鱼为广类名（鲽形目），halibut 为其中大比目鱼/庸鲽；作为通用译名可接受，不报（精确可作 `大比目鱼`）。
14. **`globe` → `球形`**（`Artichoke, globe, raw` → 「洋蓟，球形，生的」）：globe artichoke 为朝鲜蓟标准种，「球形」为字面直译但可理解、不误导，不报。
15. **`Bread, brown` / `Bread rolls, brown` → `黑面包`**：英式 brown bread 为带麸皮的面包，中文常译「黑面包」，非严格对应黑麦面包但属惯用译名，不报。
16. **`flesh only` → `仅肉`（209 行）、`flesh and skin` → `肉与皮`（46 行）**：通用切段词跨肉类/鱼类/果蔬使用，对水果（如 `Pumpkin, flesh only` →「南瓜，仅肉」、`Apricots, raw, flesh and skin` →「杏，生的，肉与皮」）中文习惯更常说「果肉/果皮」，但「仅肉/肉与皮」可理解且不改变语义，属通用词粒度取舍，不报（列入不确定项供参考）。
17. **`coated` → `裹层`**（`Chicken pieces, coated` → 「鸡块，裹层，外卖」等 4 行）：直译但可理解，不报。
18. **`Beans, pinto, re-fried beans` / `Re-fried beans` → `复炸豆`**：refried beans 为墨西哥重煎豆泥（煮烂后捣泥再煎），「复炸」字面易解为「二次油炸」，属可商榷直译，列入不确定项，不报。
19. **`Cream of` → `奶油`**（`Chicken soup, cream of, canned…` → 「鸡汤，奶油，罐装，浓缩，按供应状态」）：作为切段词可理解，不报。
20. **`Custard` → `蛋奶糊` 与 `Custard, egg` → `蛋奶羹`**：同一 custard 两译，但后者特指加蛋配方，属可接受近义区分，不报。
21. **`Bacon rashers, back/middle/streaky`、`Bacon loin steaks` 以外的部位组合**：`chump chops`→臀肉带骨排、`best end neck cutlets`→颈背肉排、`fore-rib/rib-roast`→前肋/肋烤、`half knuckle`→半肘、`hand`→手部（前腿）等均属英式分割部位，译名可理解，不报（`fore-rib/rib-roast` 的「肋烤」与 `half knuckle` 的「半肘」修辞略生硬，列入不确定项）。
22. **`Roe/Scampi/Pilchards` 等 B 半区词条**：不在本次审计范围，未审。

## 7. 不确定项（未计入 findings，供主代理/B1b 参考）

1. **`Bubble and squeak` → `泡泡吱吱`**：常见音译（亦有「卷心菜土豆煎饼」意译），作为菜名音译可接受，未报为误译；若追求可读性可考虑「卷心菜马铃薯煎饼（bubble and squeak）」。
2. **`Curry, Prawn bhuna` → `普纳咖喱虾（prawn bhuna）`**：bhuna 为印度烹调法（布纳/干炒香料），「普纳」音译与印度城市 Pune（普纳）同音，易混；因附英文原名，暂列不确定。
3. **`fruit only` → `仅果肉`**（`Physalis, fruit only` → 「灯笼果（酸浆），仅果肉」）：此处的 fruit only 指去除纸质宿萼后的整颗果实（含皮与籽），译「仅果肉」略偏；因仅 1 行、影响小，列不确定项（建议 `仅果实（去萼）`）。
4. **`flesh only` → `仅肉`、`flesh and skin` → `肉与皮` 用于果蔬**：见第 6 节第 16 条，建议后续版本可按食材类型区分「果肉/果皮」，本次不作缺陷。
5. **`Beans, pinto, re-fried beans` / `Re-fried beans` → `复炸豆`**：见第 6 节第 18 条，建议 `重煎豆泥（refried beans）`，因 B 半区也有同词，宜由 B1b/后续统一处理。
6. **`fore-rib/rib-roast` → `前肋/肋烤`、`half knuckle` → `半肘`**：英式分割词，译法生硬但可理解，未报。
7. **`Pork, hand, shoulder joint` → `猪前腿（手部），肩肉整块`**：`hand` → `手部（前腿）` 括注略显解释体，但输出可理解，未报。
8. **`Fennel, Florence`（S2 已报）以外的 `Fennel` → `茴香`**：表内无独立 `Fennel` 食物行（仅 `Fennel seeds` 与 `Fennel, Florence`），故 `Fennel` 词条当前不影响输出，未报。
9. **`Canteloupe-type` 的拼写**已作为源文缺陷 S3 报出，其与 B `Melon` 叠加输出「甜瓜，罗马甜瓜型」本身可接受，未另报；若 B1b 对 `Melon` 或 `Honeydew` 有改动，需一并复核。

## 8. 局限

- 仅依据仓库内 CoFID 英文原表、`foods_zh.csv`、`food_nutrients.csv` 及三库同级术语表判断，未查阅 CoFID 官方说明或外部权威词典原文核对每一个英式菜名。
- 未使用 GB 2760/GB 28050 文本裁定食品名称（其适用范围为营养素术语，属 B2）；食品译名依赖通用中文食品名与英式烹饪常识。
- 语义严重度（S1/S2/S3）含审计员判断成分：S1 仅保留食品身份错误或营养理解上明显误导的 4 条，其余边界项（如 Laverbread、Florence、Beans, cluster）保守定为 S2/S3 并已在不确定项说明。
- 全量 1,021 条由同一审计员逐条阅读并二次回查候选，仍可能存在未识别的细微语义问题（尤其是我不熟悉的地方性菜名，如加勒比/孟加拉鱼名 `Ayr`、`Bacha`、`Bele`、`Boal`、`Chital`、`Kalabasu`、`Katla` 及 `Khatiyu`、`Khadhi`、`Dal Dhokari` 等，按音译处理，未发现矛盾证据故未报）。
- `findings_B1a.tsv` 的 `term_en` 均核对属于前半区、`term_zh` 与 `terminology_food.tsv` 对应行逐字一致；`evidence` 中的食品行输出引自当前 `foods_zh.csv` 快照，若后续修复术语表，相应输出行会同步变化。
- 未对 B 半区做系统审计；第 5 节之外的 B 半区问题（例如 `Toad in the hole` → `洞中蟾蜍` 的明显直译、`mashed with reduced fat spread` → `加减脂涂抹脂捣碎`、`Meat spread` → `肉酱涂抹`、`topping` → `顶料` 体例等）属于 B1b 范围，未写入 `findings_B1a.tsv`，仅在此提示主代理转交 B1b。

## 9. 只读与交付声明

- 本次审计未修改任何既有文件：未编辑 `data/`、`chunks/`、`foods_zh.csv`、`DESIGN.md`、`DELIVERY_REPORT.md` 等任何交付或设计文件；未执行 `git add` / `git commit` / `git checkout` / `git reset` / `git stash` 等写操作。
- 在仓库内仅新建两个文件：`audit/findings_B1a.tsv`、`audit/audit_B1a.md`。辅助脚本置于仓库外（WSL `/tmp/b1a/` 与 Windows `%TEMP%\b1a_write_findings.py`），不属于仓库内容。
- `findings_B1a.tsv` 格式核验：UTF-8 无 BOM、LF 换行、7 列、表头精确为 `term_en	term_zh	issue_type	severity	evidence	suggested_fix	confidence`，共 28 行（表头 1 + 发现 27），无重复 `(term_en, issue_type)`，所有 S1/S2 均有实质 `evidence` 与可落地的 `suggested_fix`。

## 附录：findings_B1a.tsv 条目索引（27 条）

| # | term_en | term_zh | issue_type | severity | confidence | suggested_fix |
|---|---|---|---|---|---|---|
| 1 | Carbonnade of Beef | 碳烤牛肉（carbonnade） | 误译 | S1 | high | 弗拉芒啤酒炖牛肉（carbonnade） |
| 2 | Hot pot | 火锅 | 误译 | S1 | high | 炖锅（hot pot） |
| 3 | Currants | 醋栗 | 误译 | S1 | high | 无核小葡萄干 |
| 4 | Gourd | 瓠瓜 | 术语表错误 | S1 | high | Gourd 改为通用「瓜类」并新增组合 Gourd, karela → 苦瓜 |
| 5 | Currant buns | 醋栗面包 | 误译 | S2 | high | 小葡萄干面包（currant bun） |
| 6 | chicken vindaloo | 葡式辣鸡 | 术语不一致 | S2 | high | 鸡肉文达卢（vindaloo） |
| 7 | Hass | 哈斯鳄梨 | 术语不一致 | S2 | high | 新增组合 Avocado, Hass → 哈斯鳄梨，并统一 Avocado 为 鳄梨 |
| 8 | green bean | 菜豆 | 术语不一致 | S2 | medium | green bean → 四季豆（Bhaji, green bean 同步改为 四季豆巴吉） |
| 9 | coated with breadcrumbs | 裹面包糠 | 术语不一致 | S2 | high | 裹面包屑 |
| 10 | Butteroil | 黄油油（butteroil） | 误译 | S2 | high | 无水黄油（butteroil） |
| 11 | Laverbread | 海藻面包（laverbread） | 误译 | S2 | medium | 威尔士海藻酱（laverbread） |
| 12 | Beans, cluster | 簇豆 | 误译 | S2 | medium | 瓜尔豆 |
| 13 | groats | 碎粒 | 误译 | S2 | medium | 去壳谷物粒（groats），或新增组合 Buckwheat, groats → 荞麦米 |
| 14 | Florence | 佛罗伦萨 | 误译 | S2 | medium | 新增组合 Fennel, Florence → 球茎茴香（佛罗伦萨茴香） |
| 15 | Bacon loin steaks | 猪腰肉排 | 漏译 | S2 | medium | 培根里脊排（bacon loin steaks） |
| 16 | Blackcurrant juice drink/squash | 黑醋栗果汁饮料 | 漏译 | S3 | high | 黑醋栗果汁饮料/浓缩果汁 |
| 17 | Corned beef hash | 咸牛肉薯泥 | 误译 | S3 | medium | 咸牛肉炒土豆丁（hash） |
| 18 | Fruit pastilles | 水果含片糖 | 误译 | S3 | medium | 水果软糖 |
| 19 | flaky | 千层酥 | 术语不一致 | S3 | medium | flaky → 千层酥皮（flaky pastry 同步改为 千层酥皮） |
| 20 | duchesse | 公爵马铃薯（duchesse） | 术语不一致 | S3 | high | duchesse → 公爵式（duchesse），或新增组合 Potatoes, duchesse → 公爵马铃薯（duchesse） |
| 21 | Chard | 瑞士甜菜 | 术语不一致 | S3 | high | 新增组合 Chard, Swiss → 瑞士甜菜（或将 Chard 改为 莙荙菜） |
| 22 | Creme egg | 奶油蛋（Creme egg） | 误译 | S3 | medium | 奶油夹心巧克力蛋（Creme egg） |
| 23 | coated in crumbs | 裹碎屑 | 术语不一致 | S3 | medium | 裹面包屑 |
| 24 | cheese topping | 奶酪顶层 | 术语不一致 | S3 | medium | 奶酪顶料（chicken topped、fish topped 同步统一为顶料） |
| 25 | commerical | 商业生产 | 疑似源文缺陷 | S3 | high | 源文 en 更正为 commercial（zh 无需改动） |
| 26 | `roast' in corn oil | 用玉米油“烤” | 疑似源文缺陷 | S3 | high | 源文 en 更正为 'roast' in corn oil（zh 无需改动） |
| 27 | Canteloupe-type | 罗马甜瓜型 | 疑似源文缺陷 | S3 | high | 源文 en 更正为 Cantaloupe-type（zh 无需改动） |
