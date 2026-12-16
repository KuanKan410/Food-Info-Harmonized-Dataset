# CoFID 第 005 块语义审计报告（audit_005）

## 一、覆盖声明

- 覆盖声明：本次审计覆盖第 005 块全部 500 行（`chunks/foods_005.tsv` 与 `chunks/foods_005.zh.tsv`，food_id 9017741–9018550），**全量 500/500 行，非抽样**。逐行核对源文与译文（含 quality_grade、note），未跳读、未按关键词抽样。
- 原文结构：`chunks/foods_005.tsv` 无表头、2 列（food_id、英文名），用 `csv.reader(delimiter="\t")` 解析，得 500 行；译文 `chunks/foods_005.zh.tsv` 表头为 `food_id / food_name_zh / quality_grade / note`，得 500 行；两侧 food_id 一一对齐，无缺失、无错位、无重复。首行 9017741，末行 9018550。
- 质量级现状：Q1 = 500、Q2 = 0、Q3 = 0；空 note 478 行，非空 note 22 行（collar 括注 9 行、escalope 括注 2 行，品牌/音译/专名 11 行：Lucozade、Creme egg、Bounty、Guinness、chevda、coconut ice、goulash、guacamole、mulligatawny、Build up、sev/ganthia）。22 条 note 均与译文括注或保留源词对应。
- 审计性质：全程只读。仅新建 `audit/findings_005.tsv` 与 `audit/audit_005.md` 两个文件；未改动任何既有文件；未执行 git add/commit/checkout/reset/stash 等写操作；未运行会写出文件的脚本（如 `check_terminology_compliance.py`，其会写 `data/terminology_violations.tsv`），未生成临时脚本文件（全部检查以 WSL 内 Python 内存脚本只读完成）。
- 结果摘要：共 **9 条 findings，涉及 9 行（占 1.8%）**；其中 **S1 0 条、S2 5 条、S3 4 条**；置信度 high 4 条、medium 5 条、low 0 条。未发现达到 S1 标准（食物身份或营养语义实质错误）的问题；未挑战 `cross_chunk_divergences.tsv`、`head_word_divergences.tsv`、`REVIEW_LISTS.md`、`DELIVERY_REPORT.md`、`DESIGN.md` 中的既有合理判定。

## 二、覆盖范围（每 100 行一批，共 5 批）

| 批次 | 源文件行号 | 译文文件行号 | food_id 范围 | 首/末 food_id | 行数 | 内容主题 | 本批 findings |
|---|---|---|---|---|---|---|---|
| 批 1 | 1–100 | 2–101 | 9017741–9017844 | 9017741 / 9017844 | 100 | 果汁饮料/squash、拉格/苦啤/葡萄酒/苹果酒/香蒂啤酒/预调酒、酱汁与家庭自制酱（面包酱、奶酪酱、白酱、苹果酱、柠檬酱）、冲调饮品（Horlicks、Ovaltine、热巧克力）、糖果巧克力与甜食（Bounty、Guinness、sweets、Fruit pastilles 等）、印度小吃与蘸酱（chevda、sev/ganthia、raita） | 3（9017754、9017756、9017824） |
| 批 2 | 101–200 | 102–201 | 9017845–9018104 | 9017845 / 9018104 | 100 | 黑醋栗/果汁饮料与高果汁饮料等饮料、咸味小食、干制汤、素食百果馅；牛肉按部位与做法（瘦肉/脂肪/extra trimmed、brisket、flank、fore-rib、rump steak、sirloin、stewing steak 等）；小牛肉（veal mince）；羊肉开头（脂肪、best end neck cutlets） | 1（9017845） |
| 批 3 | 201–300 | 202–301 | 9018105–9018300 | 9018105 / 9018300 | 100 | 羊肉各部位与做法（best end neck cutlets、chump chops、leg、loin chops、neck fillet、shoulder、stewing、New Zealand 系列），猪皮脆（crackling），禽肉开头（鸡深色肉/白肉、部位与做法） | 1（9018164） |
| 批 4 | 301–400 | 302–401 | 9018301–9018405 | 9018301 / 9018405 | 100 | 禽肉与野味：鸡（corn-fed、leg/wing quarter、breast、drumsticks、thighs、whole、skin、portions 等）、童子鸡（Poussin）、火鸡、鸭、鹅、雉鸡、兔、鹿肉；内脏开头（羊脑、鸡杂/火鸡杂、心、腰） | 2（9018302、9018373） |
| 批 5 | 401–500 | 402–501 | 9018406–9018550 | 9018406 / 9018550 | 100 | 内脏（心、腰、肝、舌、胸腺、牛肚、猪蹄和猪尾）与猪皮；牛肉、羊肉、鸭肉补列条目（含源文重复行 9018470 Beef, mince, stewed）；外卖炸鸡；猪肉各部位与做法（trotters and tails、fillet medallions、loin steaks/chops、diced kebabs、shoulder chops/joint (collar)） | 2（9018495、9018531） |

说明：各批边界 food_id 已程序化核对（源文与译文两侧一致）：批 1 首行 9017741、末行 9017844；批 2 首行 9017845、末行 9018104；批 3 首行 9018105、末行 9018300；批 4 首行 9018301、末行 9018405；批 5 首行 9018406、末行 9018550。与 `chunks/MANIFEST.tsv` 记录 `foods_005.tsv	500	9017741	9018550` 及下一块 `foods_006.tsv` 起于 9018551 一致。

## 三、检查方法与脚本口径

1. **分批逐行通读**：分 5 批（每批 100 行）读取源文与译文，逐行核对 10 项清单：全部英语实词是否都有对应（无漏译/增译/误译）；修饰语（raw、cooked、各类烹调法、lean/lean only/lean and fat、skin、bone、weighed with…、trimmed、frozen/chilled、corn-fed、origin 等）；物种与部位（brisket、sirloin、best end neck cutlets、loin chops、leg、shoulder、collar、wing quarter、fillet medallions、spare ribs、心/肝/腰/舌/牛肚/胸腺/猪蹄和猪尾）；英式食品语义（squash、cider、black/white pudding、chicken chasseur、gammon、bacon、offal、crackling、silverside、chump chops/steaks、braising/stewing steak 等）；术语一致性；数字与符号；残留英语；格式；质量级与 note 适当性；证据与既有判定排除。
2. **术语层只读重放**：未运行 `check_terminology_compliance.py`，改为在内存中复刻其算法（按逗号切段、小写、最长 n-gram 优先、组合>短语>单词、MAX_RUN=6、判断 `term_zh in zh`）对 500 行逐行重放 `data/terminology_food.tsv`（2,042 条）。结果：**正式算法口径下违规 0 行**。另将「按最长匹配顺序拼接术语」的确定性结果与译文逐字比对：**498/500 行完全一致**；仅 9018373、9018495 两行多出「连」字（连皮与骨），即本报告 S3 条目之一。
3. **格式与符号自动扫描（结果均为通过）**：无 ASCII 逗号/ASCII 圆括号/ASCII 双引号（括号均全角且配对）；无首尾空格、无词内多余空格；数字仅 9017748「5%」（源文 >5% ABV）与 9017760「50%」（源文 50% lager），均与源文一致；无「%」外数字遗漏或多加；段落由术语拼接生成，组合条目按源文相邻段合并，逐行核对未发现无故增删段落或段序错乱。
4. **残留英语与括注**：拉丁字符串仅出现在 22 条有 note 的行（品牌/专名括注，如 Guinness、Lucozade、Creme egg、Bounty、Build up、goulash、guacamole、mulligatawny、chevda、sev/ganthia、escalope、collar）及锁定术语自带括注（如鸡块（部位））。全数有术语表来源或 note 支撑，未发现违规残留英语。
5. **质量级与 note 审查**：Q1 500 行、Q2 0 行、Q3 0 行与本块设计一致；22 条 note 全部对应括注/保留源词；全库口径核查显示 Q2 均带 note、Q1 带 note 或 Q1 带拉丁括注无 note 在交付表 `foods_zh.csv` 中均有先例（如 Q1+note 88 行、Q1 拉丁括注无 note 80 行），故本块全 Q1 + 22 note 不构成「质量级不当」；未发现应降级行，9017824 的术语修订建议若保留英文括注才涉及分级调整（已在 suggested_fix 注明同步 EXPECTED_GRADES）。
6. **跨块与兄弟库一致性核对（只读）**：查询 `foods_zh.csv`（2,886 行）核对同源片段译法：`Fruit juice drink/squash`→果汁饮料/浓缩果汁、`Blackcurrant juice drink/squash`（9017737/9017845 两行）、`dry`→干、`sweet`→甜味、`medium`→中（3 行以「，中」结尾）、`烤瘦肉`（仅 9018531）、`含片糖`（仅 9017824）、`连皮与骨`（仅 9018373/9018495）、`仅皮`（仅 9018302）、`鸡皮`（9018292/9018316）、`连脂肪连骨称重`/`带皮带骨称重`/`连皮与蒂称重` 等；核对 `data/terminology_food.tsv` 及部件文件 `_terms_food.tsv`、`_terms_mod.tsv`、`_terms_extra5/6/7/11.tsv` 的条目原文与行号；对照兄弟库术语表（AUSNUT/USDA/Ciqual）收录情况判断英式词条归属。
7. **营养数据核验（只读 `../food_nutrients.csv`）**：对关键候选查原始数值。9018302（Chicken, corn-fed, raw, skin only）能量 2120 kJ、蛋白质 10.1 g/100 g，与 9018292（Chicken, skin, raw，1953 kJ、9.7 g）同属鸡皮水平，而本块带肉鸡行约 803–904 kJ、18–23 g（9018293、9018295、9018297、9018314），证实其为鸡皮而非鸡肉；另抽查 squash 饮料糖类等行，未发现与译文冲突的数值线索。
8. **外部资料核验**：对英式食品词与标准术语查公开资料：squash（英式需兑水浓缩果汁饮品，Robinsons 等）；Rowntree’s Fruit Pastilles（1881 年英国水果橡皮软糖，中文称能得利/果汁软糖，中文维基「黑嘉丽」条目）；葡萄酒甜度分级（GB 15037：干型/半干型/半甜型/甜型；medium-dry = 半干；Sherry Medium = 半甜/中甜）；silverside 中文常见译名（银边三叉/牛后腿外侧肉/牛臀肉等）。
9. **既有判定比对**：通读 `DESIGN.md`（extra11/12/13 及回填说明）、`DELIVERY_REPORT.md`（质量级冻结、跨块分歧、源数据缺陷、跨库继承）、`REVIEW_LISTS.md`（仅 2 组源文重复）、`data/cross_chunk_divergences.tsv`（仅 whole 9 行）、`data/head_word_divergences.tsv`（102 组，本块相关组逐一核对）、`data/_context_dependent.tsv`、`data/terminology_overrides.tsv`；另检查既有 `audit/findings_001.tsv`、`findings_002.tsv`、`findings_003.tsv` 等均无 9017741–9018550 区段 food_id，确认无重复上报。

## 四、发现计数

### 4.1 按严重度

| 严重度 | 条数 | food_id |
|---|---|---|
| S1（影响食物身份或营养语义，必须修） | 0 | — |
| S2（措辞/一致性/术语层问题，建议修） | 5 | 9017754、9017756、9017824、9017845、9018302 |
| S3（观感性/可选修） | 4 | 9018164、9018373、9018495、9018531 |
| 合计 | 9 | — |

### 4.2 按 issue_type

| issue_type | 条数 | food_id | 严重度分布 |
|---|---|---|---|
| 术语不一致 | 5 | 9017754、9017756、9018302、9018373、9018495 | S2 3、S3 2 |
| 术语表错误 | 1 | 9017824 | S2 1 |
| 漏译 | 1 | 9017845 | S2 1 |
| 疑似源文缺陷 | 2 | 9018164、9018531 | S3 2 |
| 误译 / 增译 / 修饰语缺失 / 物种部位错配 / 数字符号错误 / 残留英语 / 标点格式 / 质量级不当 / note 不当 | 0 | — | — |

### 4.3 按置信度

| 置信度 | 条数 | food_id |
|---|---|---|
| high | 4 | 9017845、9018164、9018302、9018531 |
| medium | 5 | 9017754、9017756、9017824、9018373、9018495 |
| low | 0 | — |

### 4.4 如实报告为 0 的检查维度

- 语义完整性与误译/增译：逐行核对未发现达到 S1/S2 的实词误译、增译、修饰语缺失或物种/部位错配（9018302 属头部+部位拼接冲突，已归入 S2「术语不一致」）。
- 数字符号、残留英语、标点格式：三项机械扫描全部通过，0 条。
- 质量级不当、note 不当：0 条（依据见第三节第 5 点）。
- 跨块真实漂移：未发现新的真实漂移；`whole` 9 行中本块的 8 行 Lamb New Zealand（9018188、9018189、9018190、9018191、9018192、9018193、9018199、9018200）译「整只」符合 `_context_dependent.tsv` 规则，且已在 `cross_chunk_divergences.tsv` 判定，不重复上报。

## 五、详细发现

### 5.1 S1（0 条）

无。

### 5.2 S2（5 条）

**1）9017754（第 13 行）Wine, rose, medium → 桃红葡萄酒，中｜术语不一致｜S2｜medium**

- 理由：源文 `medium` 在葡萄酒语境指甜度类型 medium-dry（微甜/半干）。译文按 USDA 描述类条目 `medium`→「中」（`data/terminology_food.tsv` 第 950 行，`_terms_corpus.tsv` 标注来源 USDA）逐段拼接为「桃红葡萄酒，中」，「中」单独成词语义残断。中文葡萄酒按 GB 15037 按含糖量分为干型/半干型/半甜型/甜型，无「中」这一档；同表 `dry`→干（9017755 白葡萄酒，干；9017222 苹果酒，干）、`sweet`→甜味（9017233 白葡萄酒，甜味；9017224 苹果酒，甜味），本行不成体系。全表以「，中」结尾仅 3 行：9017754、9017756、9017236（Sherry, medium→雪莉酒，中），属同一条目跨上下文套用。
- 建议：新增组合条目 `Wine, rose, medium`→桃红葡萄酒，半干；本行改为「桃红葡萄酒，半干」；同步为 9017756 与 9017236（Sherry, medium，中文常作半甜/中甜）增补组合条目。

**2）9017756（第 15 行）Wine, white, medium → 白葡萄酒，中｜术语不一致｜S2｜medium**

- 理由：同 9017754。源文 wine medium 指半干型（medium-dry）葡萄酒，`medium`→中（USDA 描述类）逐段拼接得「白葡萄酒，中」；与同组 9017755「Wine, white, dry」→「白葡萄酒，干」、9017233「Wine, white, sweet」→「白葡萄酒，甜味」不成体系，且「中」在中文葡萄酒标签（GB 15037 干型/半干型/半甜型/甜型）中无对应等级。
- 建议：新增组合条目 `Wine, white, medium`→白葡萄酒，半干；本行改为「白葡萄酒，半干」。

**3）9017824（第 83 行）Fruit pastilles → 水果含片糖｜术语表错误｜S2｜medium**

- 理由：源文指英国水果味凝胶/橡皮软糖（代表产品 Rowntree’s Fruit Pastilles，1881 年推出；中文资料称「能得利水果软糖/果汁软糖」，口感有嚼劲；中文维基「黑嘉丽」条目称其为「制成锭剂形状的水果软糖」）。术语表短语条目 `Fruit pastilles`→「水果含片糖」（`data/_terms_extra7.tsv` 第 16 行，`terminology_food.tsv` 第 796 行）取 pastille 的词典义「含片；糖锭」，而中文「含片」指含服润喉药片/糖锭，与普通橡皮软糖形态不符；全表仅本行使用「含片糖」。
- 建议：术语条目改为「水果软糖」（或「水果软糖（pastilles）」）；本行改为「水果软糖」；若保留英文括注则改定 Q2 并在 note 填 `Fruit pastilles`，同时更新 `test_merge_output.py` 的 EXPECTED_GRADES。

**4）9017845（第 101 行）Blackcurrant juice drink/squash, diluted → 黑醋栗果汁饮料，稀释｜漏译｜S2｜high**

- 理由：源文含 `squash`（英式需兑水的浓缩果汁饮料），但术语表短语条目 `Blackcurrant juice drink/squash`→黑醋栗果汁饮料（`_terms_food.tsv` 第 89 行，`terminology_food.tsv` 第 527 行）漏掉 `/squash`，本行按最长匹配输出「黑醋栗果汁饮料，稀释」。对照同块 9017741/9017846/9017847：`Fruit juice drink/squash`→「果汁饮料/浓缩果汁」（`_terms_food.tsv` 第 87 行；9017846「果汁饮料/浓缩果汁，未添加糖，稀释」）；跨块 9017737「Blackcurrant juice drink/squash, undiluted」→「黑醋栗果汁饮料，未稀释」，同一缺陷共影响 2 行。squash 与稀释/未稀释状态直接相关（另见 9017741「果汁饮料/浓缩果汁，即饮」），漏译使产品形态信息缺失。
- 建议：术语条目改为「黑醋栗果汁饮料/浓缩果汁」；本行改为「黑醋栗果汁饮料/浓缩果汁，稀释」；同步修正 9017737 为「黑醋栗果汁饮料/浓缩果汁，未稀释」。

**5）9018302（第 302 行）Chicken, corn-fed, raw, skin only → 鸡肉，玉米饲养，生的，仅皮｜术语不一致｜S2｜high**

- 理由：源文主词 Chicken、部位限定 skin only（仅皮），译文头部却作「鸡肉」，与「仅皮」自相矛盾。项目在 extra11 已为 `Chicken, skin` 设组合条目→鸡皮（`data/_terms_extra11.tsv` 第 2 行；`DESIGN.md` 第 116–118 行），本块 9018292「Chicken, skin, raw」→「鸡皮，生的」、9018316「Chicken, skin, casseroled」→「鸡皮，砂锅炖制」；但 `Chicken, corn-fed, raw, skin only` 无组合条目，`Chicken`→鸡肉 与 `skin only`→仅皮（`_terms_extra7.tsv` 第 36 行）逐段拼接成「鸡肉，玉米饲养，生的，仅皮」。营养数据证实本行为鸡皮：能量 2120 kJ、蛋白质 10.1 g/100 g，接近 9018292 鸡皮（1953 kJ、9.7 g），而本块带肉鸡行约 803–904 kJ、18–23 g（9018293、9018295、9018297、9018314）。
- 建议：本行改为「鸡皮，玉米饲养，生的」（与 9018292 体例一致；如需保留原限定可作「鸡皮，玉米饲养，生的，仅皮」）；新增组合条目 `Chicken, corn-fed, raw, skin only`→鸡皮，玉米饲养，生的（或让 `Chicken` 与 `skin only` 跨过 corn-fed/raw 修饰合成「鸡皮」）。

### 5.3 S3（4 条）

**6）9018164（第 252 行）Lamb, neck fillet, strips, stir-fried  in corn oil, lean → 羊肉，颈肉里脊，条，用玉米油炒，瘦｜疑似源文缺陷｜S3｜high**

- 理由：源文逗号段 `stir-fried  in corn oil` 中 stir-fried 与 in 之间为两个连续空格，全块 500 行仅此 1 处（同块 9018165 及 9018052、9018053、9018326 等均单空格）。术语表 `_terms_extra7.tsv` 第 42 行按含双空格的字符串锁定 `stir-fried  in corn oil`→用玉米油炒，而 `terminology_food.tsv` 第 1196 行（来源 `_terms_mod.tsv`）已有单空格条目 `stir-fried in corn oil`→用玉米油炒。译文语义正确，双空格属源文排版瑕疵，`DELIVERY_REPORT.md` 第 7 节源数据缺陷清单未列。
- 建议：译文不改；若上游可改源，将源文双空格改为单空格并删除 `_terms_extra7.tsv` 中依赖双空格的重复条目（保留 `_terms_mod.tsv` 单空格条目）；否则将该处登记进交付报告源文缺陷清单。

**7）9018373（第 371 行）Duck, roasted, meat only, weighed with fat, skin and bone → 鸭肉，烘烤，仅肉，连脂肪称重，连皮与骨｜术语不一致｜S3｜medium**

- 理由：源文 `weighed with fat, skin and bone` 为单一称重限定语（连脂肪、皮与骨称重）。术语表只有 `weighed with fat`→连脂肪称重（`_terms_mod.tsv` 第 31 行）、`weighed with fat and bone(s)`→连脂肪连骨称重（`_terms_mod.tsv` 第 29–30 行）、`weighed with skin and bones`→带皮带骨称重（`_terms_extra6.tsv` 第 43 行），无含 `fat, skin and bone` 的条目，逐段拼接成「连脂肪称重，连皮与骨」；「连皮与骨」前补「连」而省「称重」，与全表「连脂肪连骨称重」「带皮带骨称重」「连皮与蒂称重」（`_terms_extra5.tsv`）不平行，并把一个称重条件拆成两段。9018495 同源同译。
- 建议：新增组合/短语条目 `weighed with fat, skin and bone`→连脂肪、皮与骨称重；本行改为「鸭肉，烘烤，仅肉，连脂肪、皮与骨称重」；9018495 改为「鸭肉，生的，仅肉，连脂肪、皮与骨称重」。

**8）9018495（第 447 行）Duck, raw, meat only, weighed with fat, skin and bone → 鸭肉，生的，仅肉，连脂肪称重，连皮与骨｜术语不一致｜S3｜medium**

- 理由：同 9018373。其余成分（生的、仅肉）对应正确，问题在 `weighed with fat, skin and bone` 被拆成「连脂肪称重」+「连皮与骨」两段，与全表同类称重限定语体例不一致；全表仅 9018373、9018495 两行出现「连皮与骨」。
- 建议：新增条目 `weighed with fat, skin and bone`→连脂肪、皮与骨称重；本行改为「鸭肉，生的，仅肉，连脂肪、皮与骨称重」（与 9018373 一并处理）。

**9）9018531（第 481 行）Pork, fillet medallions, grilled lean → 猪肉，里脊圆排，烤瘦肉｜疑似源文缺陷｜S3｜high**

- 理由：源文 grilled 与 lean 之间缺逗号（对照同块 9018532「Pork, fillet medallions, grilled, lean and fat」→「猪肉，里脊圆排，烧烤，瘦肉与脂肪」；同体例见 9018020「Beef, fillet steak, grilled, lean」→「牛肉，里脊牛排，烧烤，瘦」、9018107、9018524），疑为源文漏逗号。术语表据此在 `_terms_extra7.tsv` 第 39 行新增短语 `grilled lean`→烤瘦肉（全表仅匹配本行），译文「猪肉，里脊圆排，烤瘦肉」是本块唯一「烤瘦肉」，与其他「…，烧烤，瘦」行不一致，且「烤瘦肉」易与“烤瘦肉（原料）”混读。
- 建议：本行改为「猪肉，里脊圆排，烧烤，瘦」，删除短语条目 `grilled lean`→烤瘦肉（或改为 `grilled, lean`→烧烤，瘦）；若上游可改源，将源文补为「Pork, fillet medallions, grilled, lean」。

## 六、已排除疑点及理由

1. **`whole` → 整只（9 行中本块 8 行）**：9018188–9018193、9018199、9018200 为 Lamb New Zealand 羊肉行，译「整只」符合 `data/_context_dependent.tsv` 禽畜→整只规则；`data/cross_chunk_divergences.tsv` 已列并判定为语境变体，不重复上报。
2. **`collar` 保留英文 + note（9 行）**：`shoulder chops (collar)`→「肩排（collar）」、`shoulder joint (collar)`→「肩肉整块（collar）」（9018542–9018550），为术语表锁定条目（`_terms_*` 规定括注保留 collar）且均带 note「collar」，符合残留英语括注规范，不报。
3. **`Pork, spare ribs` → 猪肉，猪肋排（9018499）**：锁定术语 `spare ribs`→猪肋排，与全表「牛肉，牛腩」等「物种+部位」重复头部体例一致；`head_word_divergences.tsv` 已收录，判为体例统一，不报。
4. **`Pork, crackling, cooked` → 猪皮脆，熟的（9018216）**：锁定术语 `crackling`→猪皮脆（`_terms_mod.tsv`；`head_word_divergences.tsv` 收录 猪皮脆1），语序略生硬但可理解，列不确定项不列 finding。
5. **全块 Q1、无 Q2/Q3、22 条 note**：与 `DELIVERY_REPORT.md` 冻结的 EXPECTED_GRADES 一致；全库存在 Q1+note 与 Q1 拉丁括注无 note 先例，且 22 条 note 全部与括注/保留词对应，不构成「质量级不当」。
6. **源文重复行 9018470 `Beef, mince, stewed`（与 9019607 重复）**：`REVIEW_LISTS.md` 与 `DELIVERY_REPORT.md` 第 7 节已判定为源数据重复、无需处理，不报。
7. **`Gajjeralla` 相关历史问题**：源文 Gajjeralla 位于第 001 块（9011913），最新提交 `64f4953` 已按用户确认译为印度胡萝卜布丁并清 Q3，本块不涉及。
8. **`squash` → 浓缩果汁（如 9017741、9017846、9017847）**：英式 squash 为需兑水的浓缩果汁饮料（公开资料：Robinsons 等品牌 squash 即浓缩果汁/果汁浓缩液），锁定短语 `Fruit juice drink/squash`→果汁饮料/浓缩果汁可成立；仅在 9017845 漏掉 `/squash` 处上报漏译，其余不报（见不确定项）。
9. **`Chicken portions` → 鸡块（部位）（9018327/9018328/9018500）**：extra7 锁定组合条目，括注「（部位）」区分部位鸡块与一般鸡块（`head_word_divergences.tsv` 已列），不报。
10. **`medium-rare` → 五分熟、`well done` → 全熟、`barbecued` → 炭烤、`pot-roasted` → 锅烤、`casseroled` → 砂锅炖制**：锁定术语且语义对应，不报。
11. **`Poussin` → 童子鸡、`drumsticks` → 琵琶腿、`Smoothies` → 冰沙、`Lemon curd` → 柠檬酱、`Creme egg` → 奶油蛋（Creme egg）、`Build up` → 增肌营养粉（Build up）等**：均为锁定术语/品牌注记，可理解，不报。

## 七、不确定项（未作为 findings 上报，供统筹裁决）

1. **wine/sherry `medium` → 中（跨块）**：本报告仅将本块 9017754、9017756 列为 S2（半干）。同源条目 9017236「Sherry, medium」→「雪莉酒，中」（第 004 块）受同一 USDA 条目影响，建议一并改为「雪莉酒，半甜/中甜」；9011724「Noodles, egg, medium」→「鸡蛋中粗面」用法正确，不宜全局改 `medium`，应增补组合条目。Sherry Medium 的中文对应（半甜/中甜）有资料差异，建议主代理按 GB 15037 或雪莉酒通行译名裁决。
2. **`squash` 译「浓缩果汁」**：对 `ready to drink`（9017741 即饮）与 `diluted`（9017846、9017847 稀释）行，「果汁饮料/浓缩果汁，即饮/稀释」字面略有张力（浓缩果汁通常需稀释），但该短语为锁定跨库术语且另有「果汁饮料」兜底，未列为 finding。
3. **`wing quarter` → 翅腿四分之一（9018295、9018296、9018320、9018321、9018322、9018339、9018340，共 7 行）**：英国肉鸡分割 `wing quarter` 指前四分之一（含翅与部分胸肉）还是翅+腿组合，中文无标准对应；术语已锁定，未改。
4. **`rack of` → 整排（9018166–9018169，共 4 行）**：中文未出现「肋排」，字面可解但略泛，锁定短语措辞问题。
5. **英式分割词译法**：`braising steak`/`stewing steak`→焖煮用牛排/炖煮用牛排、`silverside`→银边肉（中文资料另有银边三叉、牛后腿外侧肉、黄瓜条）、`fore-rib/rib-roast`→前肋/肋烤、`best end neck cutlets`→颈背肉排、`half knuckle`→半肘、`chump chops`→臀肉带骨排（extra11 已裁决）、`fillet medallions`→里脊圆排、`dressed`（Tripe, dressed→已整理牛肚）等英式分割与加工词译法：多属术语层既有锁定或 extra11/12 已审项，可理解，未作为 finding；如需统一可另行术语评审。
6. **`meat, average` →「肉，平均」、`Pork, spare ribs` →「猪肉，猪肋排」以及「鸡肉，肉，平均」「鹅肉，肉，…」等重复**：直译但体例一致，不构成语义错误。
7. **火鸡/禽类 `drumsticks` → 琵琶腿**：「琵琶腿」本多指鸡小腿，用于火鸡（9018364–9018366）略宽泛，锁定术语，未改。
8. **`Chicken, wing quarter`、`Chicken, leg quarter` 中文语序**：「鸡肉，后腿四分之一，生的，肉与皮」直译但可解；`head_word_divergences.tsv` 已收录 lamb 的「羊腿/羊肩肉」与 chicken 的「鸡块（部位）」，不重复挑战。
9. **组合称重语（除已列 S3 外）**：本块仅 9018373、9018495 两行出现 `weighed with fat, skin and bone` 组合；其余如 `weighed with fat and bone`→连脂肪连骨称重、`weighed with bone`→连骨称重 等均已有条目且译文一致。跨块 `medium` 问题见第 1 条。

## 八、局限

- 主机无 Python，全部检查经 WSL 调用 `python3` 只读完成；术语重放为按 `check_terminology_compliance.py` 逻辑在内存中复刻，可能与官方实现存在边缘差异（因此未运行官方脚本，避免写出 `terminology_violations.tsv`）。
- 未访问 CoFID 官方出版物逐条核对冷僻英式分割词（wing quarter、silverside、best end neck cutlets、chump chops、half knuckle 等）的权威定义与营养样本描述；判断依据为术语表、`food_nutrients.csv` 数值抽查、兄弟库术语与公开词典/百科。
- 营养数据仅对关键候选行（9018302 鸡皮 vs 带肉鸡、squash 饮料糖类等）做定向抽查，未对 500 行全部营养素逐项比对，可能漏掉译文未体现但需数值才能发现的语义问题（如 `dried`/`cooked` 与营养不符）。
- 判断以人工通读为主，批次间（尤其批 3–5 羊肉/禽肉/内脏大段相似行）存在视觉疲劳与锚定风险，已用术语重放、确定性拼接比对、子串/格式/数字/note 机械扫描交叉补强；对 transliteration/音译类术语（chevda、sev/ganthia、goulash、mulligatawny、guacamole 等）未逐一查证所有外来语拼写变体。
- 术语层为项目锁定资产，本审计只提增补/修订建议，不修改术语表；涉及分级或术语调整的建议（如 9017824 若保留英文括注改 Q2）需同步更新 `test_merge_output.py` 的 EXPECTED_GRADES，并可能影响跨库一致术语。
- 兄弟库核对为定向关键词检索（AUSNUT/USDA/Ciqual 术语表、`foods_zh.csv` 同片段译法），非全库系统比对。

## 九、产物与校验

- `audit/findings_005.tsv`：9 条发现，表头精确为 `food_id	food_name_en	food_name_zh	issue_type	severity	evidence	suggested_fix	confidence`；UTF-8 无 BOM（首 3 字节 `66 6f 6f`）、LF 换行（无 CR）、每行 8 列、无重复 `(food_id, issue_type)`、food_id 均在本块范围且 `food_name_en`/`food_name_zh` 与 `chunks/foods_005.tsv`、`chunks/foods_005.zh.tsv` 逐行一致、S1/S2 的 evidence 与 suggested_fix 均非空且给出具体中文译法；已用只读脚本校验通过。
- 本报告：含「全量 500/500 行，非抽样」覆盖声明、5 个 100 行批次的 food_id 范围（已与 `chunks/MANIFEST.tsv` 核对）、检查方法与脚本口径、按严重度/类型/置信度计数、逐条发现理由、已排除疑点、不确定项与局限。
- 只读证明：本轮仅新建 `audit/findings_005.tsv` 与 `audit/audit_005.md` 两个文件；`chunks/foods_005.tsv`、`chunks/foods_005.zh.tsv`、`foods_zh.csv`、`data/terminology_food.tsv` 及所有既有文件均未修改；未执行任何 git 写操作；未运行会写文件的脚本（`check_terminology_compliance.py`、`check_cross_chunk.py`、`check_head_words.py`、`check_same_en.py`、`merge_translations.py` 等）。
