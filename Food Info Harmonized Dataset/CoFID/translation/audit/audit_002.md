# CoFID 第 002 块语义审计报告

审计员：第 002 块独立语义审计（子代理）
审计对象：`chunks/foods_002.tsv`（源文，500 行，`food_id` 9013077–9014212）与 `chunks/foods_002.zh.tsv`（译文，表头 + 500 行，列：`food_id`、`food_name_zh`、`quality_grade`、`note`）
交叉核对：`foods_zh.csv`（交付表，2,886 行）、`data/terminology_food.tsv`（2,042 条锁定术语）、`data/_terms_*.tsv`、`data/terminology_overrides.tsv`、`data/_context_dependent.tsv`、`data/cross_chunk_divergences.tsv`、`data/head_word_divergences.tsv`、`DESIGN.md`、`DELIVERY_REPORT.md`、`REVIEW_LISTS.md`；兄弟库 AUSNUT、USDA 的 `translation/foods_zh.csv` 与术语表。
只读声明：全程未修改任何既有文件，未执行任何 git 写操作；仅新建 `audit/findings_002.tsv`（11 条）与本报告 `audit/audit_002.md`。所有扫描均通过 WSL 下的 `python3` 只读脚本完成。

---

## 一、覆盖声明

**本块审计为全量 500/500 行，非抽样。** 逐行人工对照源文与译文两列，按每 100 行一批分 5 批完成，每批 100/100 行；程序化复扫（术语回放、格式、重复段、残留英语、数字、质量级与 note、交付表交叉核对）同样覆盖全部 500 行。

| 批次 | 行号 | `food_id` 范围（首–尾） | 主题 |
| --- | --- | --- | --- |
| 1 | 1–100 | 9013077–9013295 | 干豆与豆制品（Chick peas、Haricot、Lentils、Mung、Papri、Pigeon peas、Pinto、Red kidney、Runner、Soya、Sword、Tempeh）、豌豆（mange-tout、sugar-snap、干豌豆）、叶菜（Agar、Amaranth、Arrowhead 等）、洋蓟、竹笋、甜菜根、木薯、瓜类（Gourd 7 行）、蘑菇（8 行）等 |
| 2 | 101–200 | 9013297–9013521 | 叶菜与茎菜（Mustard and cress、Chicory、Endive、Fennel、Spinach 等）、洋葱、马铃薯与薯条（Potato chips）、胡萝卜、Squash 类（Acorn、Butternut、Spaghetti 等）、辣椒/甜椒、番茄、海藻（4 行）、芋头、山药、西兰花、卷心菜、蘑菇等 |
| 3 | 201–300 | 9013522–9013632 | 马铃薯与薯制品（12+5 行）、薯条（8 行）、豌豆（7 行）、洋葱（6 行）、焗豆（Baked beans 4 行）、卷心菜、西葫芦（Courgette）、甜玉米、菠菜、番茄、甜椒、茄子、韭葱、欧防风、萝卜等 |
| 4 | 301–400 | 9013633–9013893 | 第 301–338 行（9013633–9013798）：甜菜根、豆类、甘薯、芦笋、小扁豆、甜椒、芹菜、甜玉米、豌豆等；第 339–400 行（9013801–9013893）：香草与香辛料（Allspice、Anise seeds、Asafoetida、Basil、Cardamom、Cloves、Coriander、Cumin、Curry、Dill、Fennel seeds、Fenugreek、Garam masala、Garlic powder、Ginger、Mace、Marjoram、Nutmeg、Oregano、Paprika、Parsley、Pepper、Rosemary、Saffron、Sage、Tarragon、Thyme、Turmeric 等） |
| 5 | 401–500 | 9014001–9014212 | 水果与果干类：Amla、杏、鳄梨、黑莓、黑醋栗、樱桃、大枣/椰枣、无花果、醋栗、鹅莓、葡萄柚、番石榴、莲雾、枣、金橘、柠檬、青柠、罗甘莓、龙眼、枇杷、荔枝、曼密苹果、蜜橘、山竹、欧楂、加利亚甜瓜、桑葚、油桃、橙、奥坦尼克柑橘、百香果、桃、梨、纳西梨、灯笼果、菠萝等（含生、炖煮、干制、罐装等状态） |

说明：源块按类目组织，`food_id` 存在跳号（如批次 4 内 9013798 之后直接为 9013801、块尾 9013893 之后为 9014001），非缺行；源文与译文 `food_id` 逐行一一对应，500/500 对齐，无错位。质量级分布：Q1 = 474、Q2 = 26、Q3 = 0。26 条 Q2 均带 note 且译文与 note 对应；另有 5 条 Q1 带 note（9013248、9013249、9013255、9013293、9013574）。

---

## 二、检查方法

1. **逐行对照通读**：对 500 行逐条核对——每个英文内容词与中文对应（无漏译、无增译）；修饰语（raw、boiled/steamed/grilled/roasted/fried/baked/stewed、canned、frozen、dried、pickled、drained、re-heated、salted/unsalted water、whole/split、flesh only/only、weighed with core/skin/peel and pips/stones、as purchased、whole contents 等）是否齐全准确；物种、部位、品种与英式含义（courgette 西葫芦、swede 芜菁甘蓝、mange-tout 荷兰豆、sweetcorn 甜玉米、spring onion 小葱、rocket 芝麻菜、aubergine 茄子、beetroot 甜菜根、swede、marrow、gherkin、marrowfat 等）。
2. **术语回放**：按 `data/terminology_food.tsv` 的最长匹配规则（MAX_RUN=6，组合 → 短语 → 单词）重放全部 500 行：1,257 次锁定术语命中，**违规 0**，未覆盖源段 0。
3. **程序化扫描（只读）**：
   - 标点格式：半角逗号、ASCII 括号、ASCII 引号、多余空格、全角括号配对——问题 0。中文名中出现的拉丁字母全部位于全角括号内（papri、kantola、tinda、tannia、parwal 同类、marrowfat、Quorn、garam masala、mammea、ortanique），且全部带 note。
   - 同段重叠扫描：中文各段互为子串的命中仅 9013223/9013224（瑞士甜菜/瑞士）、9014205/9014206（梨/纳西梨），以及 9013485、9013612–9013614 的「薯条」含于「来自外卖炸鱼薯条店」（正常，非重复）。
   - 数字/符号：源文唯一数字为 9013813 `Chinese 5 spice` 的 5（见 §五 第 4 条）。
   - 质量级与 note：Q2 共 26 条，note 与译文一一对应；Q1 带 note 5 条均合理。
   - 交付表交叉核对：对 `foods_zh.csv` 全库统计「涂抹脂/涂抹酱」「酸黄瓜/小黄瓜」「簇豆/瓜尔豆」「瑞士甜菜」「纳西梨」「马托基」「帕特拉」「瓠瓜/苦瓜」等词频与分布，定位术语层一致性证据。
   - 既有清单复核：`data/cross_chunk_divergences.tsv` 仅 `whole` 整只/整果（已判语境依赖，本块 9014160 `weighed whole`→整只称重 与语境表一致）；`data/head_word_divergences.tsv` 102 组已复核为品类/品种差异，本块发现 1 处应属例外（9013252，见 §四）。
4. **兄弟库交叉核对**：AUSNUT 术语表 `gherkin`→小黄瓜、交付表 `Gherkin, pickled, drained`→小黄瓜，腌渍，沥干、`Pear, nashi, unpeeled, raw`→梨，沙梨（nashi），带皮，生的；USDA 交付表 bitter gourd→苦瓜、`Chard, swiss, raw`→莙荙菜，瑞士，生的。
5. **外部检索**：cluster bean 中文通用名（瓜尔豆，又名穗豆）；gherkin 词义（腌渍用小黄瓜）；jambu（马来语 Syzygium 属泛称）；Florence fennel、anise 与 fennel 的中文名。
6. **产物契约自检**：按 `audit/check_audit_coverage.py` 的口径核对 `findings_002.tsv`（表头 8 列、UTF-8 无 BOM、无 CRLF、`food_id` 属于块 002、枚举合法、无重复 `(food_id, issue_type)`、S1/S2 均有 suggested_fix）与本报告的覆盖声明。

---

## 三、发现计数

### 3.1 按 severity

| severity | 条数 |
| --- | --- |
| S1 | 1 |
| S2 | 8 |
| S3 | 2 |
| **合计** | **11** |

### 3.2 按 issue_type

| issue_type | S1 | S2 | S3 | 合计 | 涉及 food_id |
| --- | --- | --- | --- | --- | --- |
| 物种部位错配 | 1 | 0 | 0 | 1 | 9013252 |
| 术语不一致 | 0 | 5 | 0 | 5 | 9013223、9013224、9013554、9014205、9014206 |
| 误译 | 0 | 2 | 0 | 2 | 9013080、9013245 |
| 质量级不当 | 0 | 1 | 1 | 2 | 9013588（S2）、9013315（S3） |
| 疑似源文缺陷 | 0 | 0 | 1 | 1 | 9013329 |
| 漏译 | — | — | — | 0 | — |
| 增译 | — | — | — | 0 | — |
| 修饰语缺失 | — | — | — | 0 | — |
| 数字符号错误 | — | — | — | 0 | — |
| 残留英语 | — | — | — | 0 | — |
| 标点格式 | — | — | — | 0 | — |
| note 不当 | — | — | — | 0 | — |
| 术语表错误 | — | — | — | 0 | 见下方说明 |
| **合计** | **1** | **8** | **2** | **11** | |

说明：`术语表错误` 按行级统计为 0。其中 3 条行级发现（9013080、9013245、9013554）的根因在术语条目本身（`_terms_extra3` 组合/短语、`_terms_food` 单词），2 条（9013223、9013224、9014205、9014206）的根因是缺少组合条目；因本次只允许新建两个产物文件，术语条目的具体增补/修订建议写入对应 findings 的 `suggested_fix` 与 §四，未另设术语表级记录。

### 3.3 如实报告为 0 的检查维度

漏译 0；增译 0；修饰语缺失 0（生/煮/蒸/烤/炸/炖/罐装/冷冻/干制/腌渍/沥干/复热/加盐/无盐水/整粒/分瓣/仅肉/连皮/连核/连果心/整只称重/整果/连皮连籽称重等全部对应）；数字符号错误 0；残留英语 0（拉丁字母仅见于全角括号注释且均带 note）；标点格式 0；note 不当 0（26 条 Q2 的 note 全部与译文相符）。

---

## 四、详细发现

### S1（1 条）

#### 1. 9013252 `Gourd, karela, raw` → `瓠瓜，苦瓜，生的`｜物种部位错配｜high

- **问题**：源文指苦瓜（karela，Momordica charantia）。术语层仅有单词 `Gourd`→瓠瓜、`karela`→苦瓜，无组合条目 `Gourd, karela`，机械拼接后主名成为「瓠瓜」（bottle gourd，Lagenaria siceraria，葫芦科葫芦属），与苦瓜为不同物种；一名并列两个物种名且主名错误，属食物身份级错误。
- **旁证**：同块其余 6 行 Gourd 均以组合条目替换/吸收头部词（9013248 ash→冬瓜、9013249 bottle→葫芦、9013250 kantola→康托拉瓜（kantola）、9013254 ridge→棱角丝瓜、9013255 snake→蛇瓜、9013256 tinda→印度圆瓜（tinda））；兄弟库 USDA 将 bitter gourd 译为「苦瓜」；全交付表他处 karela 均译苦瓜（9015025、9015026 苦瓜巴吉；9015756 咖喱，苦瓜）；全库仅 9013252 与 9015774（咖喱，瓠瓜（dudhi），dudhi 确为 bottle gourd）含「瓠瓜」。
- **对既有判定的异议**：`data/head_word_divergences.tsv` 将 gourd 组（7 行 7 变体，含本行「瓠瓜」）整体复核为「品类/品种差异、无物种错配」。本行头部词瓠瓜并非泛称，而是与 karela 并列的具体异种瓜名，应为例外；按审计约定「既有判定有误按 S1 上报」处理。
- **建议修复**：增补组合条目 `Gourd, karela`→苦瓜，本行改为「苦瓜，生的」；另建议复核单词条目 `Gourd`→瓠瓜（以具体物种名充当泛称，宜改为「葫芦」或「瓜类」）。

### S2（8 条）

#### 2. 9013223 `Chard, Swiss, raw` → `瑞士甜菜，瑞士，生的`｜术语不一致｜high

- **问题**：`Chard`→瑞士甜菜（单词，_terms_food）、`Swiss`→瑞士（单词，_terms_mod，产地类），无组合条目 `Chard, Swiss`；逐段拼接使「瑞士」在「瑞士甜菜」之后重复，语义冗余。
- **先例**：extra4 已修正同类头部重叠（如 甜瓜，加利亚甜瓜→加利亚甜瓜）。
- **建议修复**：增补组合条目 `Chard, Swiss`→瑞士甜菜；本行改为「瑞士甜菜，生的」。（分类说明：源文确有 Swiss 一段，问题源于缺组合条目，故归「术语不一致」而非「增译」。）

#### 3. 9013224 `Chard, Swiss, boiled in unsalted water` → `瑞士甜菜，瑞士，无盐水煮`｜术语不一致｜high

- **问题**：同 9013223，头部「瑞士」重复；修饰语「无盐水煮」对应正确。
- **建议修复**：增补组合条目 `Chard, Swiss`→瑞士甜菜；本行改为「瑞士甜菜，无盐水煮」。

#### 4. 9013245 `Gherkins, raw` → `酸黄瓜，生的`｜误译｜medium

- **问题**：单词 `Gherkins`→酸黄瓜（_terms_food）。gherkin 指腌渍用小型黄瓜（Cucumis sativus 品种），中文「酸黄瓜」专指醋渍/腌渍黄瓜，与源文限定 `raw`（生的）自相矛盾；本块另有 9013246 `Gherkins, pickled, drained`→「酸黄瓜，腌渍，沥干」，两行同名导致「生」与「腌渍」不分。
- **旁证**：兄弟库 AUSNUT 术语表 `gherkin`→小黄瓜；其交付表 `Gherkin, pickled, drained`→「小黄瓜，腌渍，沥干」；交付表全库「小黄瓜」0 行、「酸黄瓜」仅 2 行（即本块两行）。
- **建议修复**：将 `Gherkins` 改为「小黄瓜（腌渍用小黄瓜）」或「小黄瓜」；本行改为「小黄瓜，生的」；9013246 相应改为「小黄瓜，腌渍，沥干」。

#### 5. 9013554 `Potatoes, old, mashed with reduced fat spread` → `老马铃薯，加减脂涂抹脂捣碎`｜术语不一致｜medium

- **问题**：短语条目（_terms_extra3）`mashed with reduced fat spread`→「加减脂涂抹脂捣碎」，其中 spread 译「涂抹脂」；而锁定术语 `Fat spread`→脂肪涂抹酱（_terms_food）、`Cheese spread`→奶酪涂抹酱（AUSNUT）、`Tofu spread`→豆腐涂抹酱（_terms_extra5）均为「涂抹酱」。交付表全库「涂抹酱」13 行，「涂抹脂」仅本行 1 行，同词异译，破坏涂抹酱类术语一致性。其余成分 `Potatoes, old`→老马铃薯、`reduced fat`→减脂 对应无误。
- **建议修复**：将短语条目 `mashed with reduced fat spread` 改为「加减脂涂抹酱捣碎」；本行改为「老马铃薯，加减脂涂抹酱捣碎」。

#### 6. 9013588 `Matoki, boiled in unsalted water` → `马托基芭蕉，无盐水煮`｜质量级不当｜high

- **问题**：本行定级 Q1 且无 note；同块 9013279 `Matoki, raw`→「马托基芭蕉，生的」定级 Q2 且 note 为「Matoki」。同一音译术语在同一块内两种分级口径，且生僻音译名按口径须带 note。
- **建议修复**：本行改为 Q2，note 填「Matoki」（与 9013279 一致）；同步更新 `test_merge_output.py` 的 `EXPECTED_GRADES`（Q1 2695→2694、Q2 191→192）。

#### 7. 9014205 `Pears, Nashi, flesh and skin, raw` → `梨，纳西梨，肉与皮，生的`｜术语不一致｜high

- **问题**：`Pears`→梨（短语，USDA）、`Nashi`→纳西梨（单词，_terms_food），无组合条目 `Pears, Nashi`；拼接得「梨，纳西梨」，「梨」在「纳西梨」中重复。项目有同类头部去重先例：extra4 将 `Melon, Galia` 由「甜瓜，加利亚甜瓜」改为「加利亚甜瓜」。Q2 note「Nashi」保留不变。
- **建议修复**：增补组合条目 `Pears, Nashi`→纳西梨；本行改为「纳西梨，肉与皮，生的」。

#### 8. 9014206 `Pears, Nashi, flesh and skin, raw, weighed with core` → `梨，纳西梨，肉与皮，生的，连果心称重`｜术语不一致｜high

- **问题**：同 9014205，头部「梨」重复；其余成分（肉与皮、生的、连果心称重）对应无误。
- **建议修复**：增补组合条目 `Pears, Nashi`→纳西梨；本行改为「纳西梨，肉与皮，生的，连果心称重」。

#### 9. 9013080 `Beans, cluster, raw` → `簇豆，生的`｜误译｜medium

- **问题**：`Beans, cluster` 指 cluster bean（Cyamopsis tetragonoloba），中文植物学与食品资料通用名为「瓜尔豆」（又名穗豆）。术语表组合条目（_terms_extra3）直译为「簇豆」，非通用名，中文读者难以对应到实际物种；交付表全库「簇豆」1 行（本行）、「瓜尔豆」0 行。
- **建议修复**：将术语条目 `Beans, cluster` 改为「瓜尔豆」（可作 瓜尔豆（cluster bean）并标 Q2）；本行改为「瓜尔豆，生的」。

### S3（2 条）

#### 10. 9013315 `Patra leaves, raw` → `帕特拉叶，生的`｜质量级不当｜low

- **问题**：Patra 为印地语/古吉拉特语名称（用于包制帕特拉叶卷的芋叶类），术语表 extra3 定短语 `Patra leaves`→帕特拉叶，属生僻音译名；本行 Q1 且无 note，而同块同类音译/音译加注条目（9013100 papri、9013250 kantola、9013256 tinda、9013277 parwal、9013279 Matoki、9013375 tannia、9013562 marrowfat）均为 Q2 且带 note，分级口径不一致。
- **建议修复**：降为 Q2 并加 note「Patra leaves」（或改译「芋叶（patra）」后重定分级）；若调整分级需同步更新 `EXPECTED_GRADES`。

#### 11. 9013329 `Raddiccio, raw` → `红菊苣，生的`｜疑似源文缺陷｜high

- **问题**：源文 `Raddiccio` 系 radicchio（红菊苣/结球红菊苣）的拼写错误（多一个 d）；译文按正确物种名译「红菊苣，生的」无误。`DELIVERY_REPORT.md` 第 88 行已记录该源文误拼；源文件只读。
- **建议修复**：译文保持「红菊苣，生的」；交付报告保留源文误拼说明（已有）；若上游可改源，将 Raddiccio 更正为 Radicchio。

---

## 五、已排除疑点及理由

1. **头部词保留型（`豆类，斑豆` 等）**：9013106、9013107（Beans, pinto）、9013112、9013654（Beans, runner）、9013666（Beans, cannellini）、9013667（Beans, edamame）保留泛称头部词「豆类」；同类还有「蘑菇，X」「卷心菜，X」「西兰花，绿/紫花」「番茄，X」「豌豆，荷兰豆」「芝麻菜」等。`data/head_word_divergences.tsv` 已将 beans（44 处 16 变体，豆类 7）、peas（17 处）等 102 组复核为品类/品种差异；此处「豆类」为安全泛称，不构成物种错配，按约定不重复上报。
2. **Gourd 组其余 6 行**：9013248 冬瓜、9013249 葫芦、9013250 康托拉瓜（kantola）、9013254 棱角丝瓜、9013255 蛇瓜、9013256 印度圆瓜（tinda）均以组合条目正确对应，Q1/Q2 与 note 合理；仅 9013252 为组内异种例外（已按 S1 上报并说明对既有判定的异议）。
3. **`whole` 跨块分歧**：`data/cross_chunk_divergences.tsv` 仅含 whole 整只/整果，已判语境依赖；本块 9014160 `weighed whole`→「整只称重」与 `data/_context_dependent.tsv` 规则一致（weighed whole→整只称重）；9014128、9014125 等整果→整果亦符合语境表。
4. **9013813 `Chinese 5 spice`→`五香粉`**：源文数字 5 为香辛料名称的组成部分，中文惯用名「五香粉」不保留数字，不属数量/规格信息丢失（数字扫描的唯一命中，排除）。
5. **9013329 `Raddiccio`**：源拼写误、译文正确，已作 S3 疑似源文缺陷留痕（见 §四 第 11 条），不重复计入其他类别。
6. **9014117 `Grenadillas, flesh and seeds`→`西番莲果，果肉与籽`**：grenadilla（Passiflora ligularis）为西番莲属，译文与百香果（9014178 Passion fruit）已作区分，可接受。
7. **9014121 `Jambu fruit, flesh only`→`莲雾，仅肉`**：jambu 为马来语 Syzygium 属泛称（rose apple/water apple 类），莲雾为常见对应译名，无确证错配。
8. **9014074 `Currants`→`醋栗`**：该行位于鲜果字母序段（9014073 Cranberries 与 9014075 Custard apple 之间），指鲜食醋栗（Ribes 属），非英式「Zante 小葡萄干」义；与同块 Blackcurrants→黑醋栗 体系一致。
9. **9014016 `Apples, eating, dried`→`苹果，食用，干制`**：`eating`→食用 已锁定；本块仅此 1 行，交付表同词用法一致，字面可通。
10. **9013562 `Peas, marrowfat, canned, re-heated, drained`→`髓粒豌豆（marrowfat），罐装，重新加热，沥干`**：音译偏字面，但 Q2 且 note「marrowfat」已留痕，限定词齐全，不算误译。
11. **9013606、9013623 `weighed with core`→`连果心称重`**：`weighed with core`→连果心称重 为 `_terms_mod` 锁定短语，语义（含芯称重）正确；玉米语境用词见不确定项。
12. **9013578 `Baked beans, canned in barbecue sauce`→`茄汁焗豆，烧烤酱罐装`**：`Baked beans`→茄汁焗豆 为 AUSNUT 继承的四库同值术语；该行与烧烤酱并存略不精确，记入不确定项，不列发现。
13. **9013574 `Quorn, pieces, as purchased`→`阔恩块（Quorn），按采购状态（含不可食部分）`**：Q1 带 note「Quorn」合规；`as purchased`→按采购状态（含不可食部分）为锁定术语（AUSNUT），非无端增译。
14. **Q1 带 note 的 4 个瓜/菇行**：9013248 ash gourd、9013249 bottle gourd、9013255 snake gourd、9013293 oyster mushroom，note 为英文品名（对应冬瓜、葫芦、蛇瓜、平菇的考订），Q1 带 note 合规。
15. **9013240 `Endive, raw`→`苦苣，生的`**：与菊苣（Chicory）已作区分，英式 endive 对应苦苣可接受。
16. **9013323/9013311/9013273 `green flesh`→`青肉`**、**9013634/9013635 `Sweetcorn, baby`→`嫩玉米`**：均为字面直译，语义（未成熟/幼嫩）可通，属措辞可读性问题（后者见不确定项）。
17. **9013086/9013087 `Beans, haricot, whole, dried`→`白芸豆，整粒，干制`**：haricot 对应白芸豆，`whole` 在豆类语境下译「整粒」符合 `_context_dependent.tsv` 规则（beans-lentils 整粒）。
18. **格式与残留英语**：500 行全部中文名无半角逗号、无 ASCII 括号/引号、无多余空格，全角括号成对；拉丁字母仅出现在全角括号内（papri、kantola、tinda、tannia、marrowfat、Quorn、garam masala、mammea、ortanique）且均带 note；无未译英文残留。

---

## 六、不确定项（未作为 S1/S2 上报，供统筹裁决）

1. **9013802 `Anise seeds`→`茴香籽` 与 9013827 `Fennel seeds`→`小茴香籽`**：中文「茴香」通常指 fennel，anise（Pimpinella anisum）规范名为茴芹/洋茴香，其籽为「茴芹籽」；现译可能使两类香辛料混淆，但两词均已锁定（extra3 等），且源文 anise/fennel 区分清晰，仅登记不改。
2. **9013241、9013542 `Fennel, Florence`→`茴香，佛罗伦萨，生的/无盐水煮`**：Florence fennel 中文规范名为「球茎茴香/意大利茴香」，现按锁定词直译「茴香，佛罗伦萨」，可读性一般，但同种（球茎茴香变种），非物种错配。
3. **9013288 `Mushrooms, Chinese, dried, raw`→`中式蘑菇，干制，生的`**：可能指中式干菇（香菇/冬菇类），源文未指明菌种，无法确证；字面译与源文一致，Q1 无 note 暂可接受。
4. **9013578 烧烤酱焗豆「茄汁焗豆，烧烤酱罐装」**：`Baked beans`→茄汁焗豆 自带「茄汁」，与「烧烤酱」并存语义略不精确；若术语层允许，可考虑增补组合 `Baked beans, canned in barbecue sauce`→烧烤酱焗豆，罐装（需四库同步评估）。
5. **9013606、9013623 `weighed with core`→`连果心称重`**：玉米的 core 中文更常说「玉米芯」，全套（含梨 9014206）统一用「连果心称重」系 `_terms_mod` 锁定，未报错。
6. **9013634、9013635 `Sweetcorn, baby`→`嫩玉米`**：规范名「玉米笋」，现译可理解为嫩玉米，语义尚通，未报错。
7. **9013315 Patra leaves 的 Q2/note 建议**（已列 S3、confidence=low）：若项目认为音译名带 note 即可保留 Q1，可驳回。
8. **9013080「簇豆」与 9013245「酸黄瓜」**（均已列 S2、confidence=medium）：均涉及术语条目（extra3 组合、_terms_food 单词）改动，需术语层负责人确认是否四库同步。
9. **9013252 的严重级别**：定为 S1 系对既有 gourd 组「无物种错配」判定的异议；若统筹认为「苦瓜」已在名称中、不影响识别，可降为 S2，但建议仍应修复。

---

## 七、局限

- 未访问 CoFID 官方出版物/发布页面逐条核对冷僻条目（Mushrooms, Chinese；Jambu fruit；Grenadillas；Patra leaves；Gourd, karela 等）的原始描述，判断依据为词典、百科、公开资料及兄弟库译法。
- 术语层为本项目预先锁定，本审计只能就锁定术语的拼接结果提出增补/修订建议，不能单方面修改术语表；部分术语建议（改良 `Gourd` 泛称、`Baked beans` 组合条目）涉及四库同值术语，需跨库裁决。
- 译法多样处（茴香籽、嫩玉米、佛罗伦萨茴香、连果心称重等）从宽不报，只登记不确定项，可能低估此类措辞层面问题。
- 500 行由同一审计员分 5 批通读并程序化复扫，仍属人工判断加规则校验，非形式化验证；批次 1–5 间存在感知疲劳风险，已用术语回放（0 违规）与子串/格式/note 机械扫描补强。
- 兄弟库交叉核对为针对关键词的定向命中（AUSNUT、USDA 交付表与术语表），非全库系统比对。

---

## 八、产物与校验

- `audit/findings_002.tsv`：11 条发现，表头精确为 `food_id	food_name_en	food_name_zh	issue_type	severity	evidence	suggested_fix	confidence`；UTF-8 无 BOM（首 3 字节 `66 6f 6f`）、LF 换行（无 CRLF）、每行 8 列、无重复 `(food_id, issue_type)`、S1/S2 均有 suggested_fix。
- 本报告：含覆盖声明「全量 500/500 行，非抽样」。
- 只读证明：本轮仅新建上述两个文件；`chunks/foods_002.tsv`、`chunks/foods_002.zh.tsv`、`foods_zh.csv`、`data/terminology_food.tsv` 及所有项目既有文件均未改动（源文件 SHA-256 见 `data/source_checksums.txt`）。

---

## 九、主代理复核补注（追加）

- 推翻「五、已排除疑点」第 8 条（9014074 `Currants`→`醋栗`）：该行营养数据（水分 15.7 g、能量 267 kcal、碳水 67.8 g）与 Dried mixed fruit 一致，属干制无核小葡萄干，不是鲜食醋栗。已在 `findings_002.tsv` 追加 1 条 finding（误译、S2、high），本块 findings 合计 **12 条**（S1 1 / S2 9 / S3 2）。
