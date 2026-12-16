# CoFID 第 001 块翻译语义审计报告（audit_001）

## 1. 覆盖声明与结论摘要

- 覆盖声明：本次审计覆盖第 001 块全部 500 行（`chunks/foods_001.tsv` 与 `chunks/foods_001.zh.tsv`，food_id 9011001–9013076），**全量 500/500 行**逐行核对，**非抽样**。
- 审计性质：只读审计。仅新建 `audit/findings_001.tsv` 与 `audit/audit_001.md` 两个文件；未改动任何现有文件；未执行任何 git 写操作；未运行会写文件的脚本（`check_terminology_compliance.py`、`check_cross_chunk.py`、`check_head_words.py`、`check_same_en.py` 等）。
- 结果：共 10 条 findings，涉及 10 行（占 2.0%）；其中 **S1 4 条、S2 5 条、S3 1 条**；置信度 high 2 条、medium 8 条、low 0 条。其余 490 行未发现达到上报标准的问题。
- 分级口径：S1 = 影响食品身份或营养语义、必须修正；S2 = 措辞/一致性/术语层问题、建议修正；S3 = 外观性/可选项。置信度 high/medium/low。

## 2. 覆盖范围（每 100 行一批）

| 批次 | 源文件行号 | 译文文件行号 | food_id 范围 | 行数 | 主题 | 本批 findings |
|---|---|---|---|---|---|---|
| 批 1 | 1–100 | 2–101 | 9011001–9011821 | 100 | 谷物与淀粉（竹芋、大麦、荞麦、玉米糁、小米/米粉、西米、木薯）、亚洲糕点、外卖蛋炒饭、意面与面条、恰巴提、麦芽水果面包、冷冻蛋糕、饼干/曲奇/谷物棒/薄脆 | 0 |
| 批 2 | 101–200 | 102–201 | 9011822–9011941 | 100 | 脆饼、燕麦饼、奶酪酥条、面包棒、司康、糖霜面包、水果蛋糕、瑞士卷、果酱挞、米饭菜肴、小麦/全麦/恰巴提/黑麦/大豆/加里面粉、早餐谷物、面包干 | 4（9011886、9011892、9011893、9011895） |
| 批 3 | 201–300 | 202–301 | 9011942–9012367 | 100 | 鸡蛋细面/粗面、种子面包、醋栗面包、班诺克、姜饼、通心粉奶酪、各式三明治、家庭烘焙（蛋糕/司康/煎饼/约克郡布丁/酥皮/面团子/crumble）、披萨、牛奶（含人乳三条）、奶油、奶酪（布里、卡芒贝尔、切达、埃丹、高达、山羊奶酪、马苏里拉、斯蒂尔顿等） | 5（9011948、9011962、9011994、9012038、9012039） |
| 批 4 | 301–400 | 302–401 | 9012368–9012554 | 100 | 奶酪（白奶酪、切达半脂、蓝纹、丹麦蓝、伊丹、高达、山羊奶酪、马苏里拉、斯蒂尔顿等）、Fromage frais、Lassi、酸奶、冰淇淋/冰棒/雪葩、派与甜点、奶油（含 crème fraîche、凝脂奶油）、涂抹奶酪、冰淇淋蛋筒、烘焙脂肪/人造黄油、奶精粉、UHT 稀奶油 | 0 |
| 批 5 | 401–500 | 402–501 | 9012555–9013076 | 100 | 希腊式酸奶、香蕉船、牛奶冻、派与芝士布丁、芝士蛋糕、可可/Complan 冲调、焦糖蛋奶冻、卡仕达、冰淇淋蛋筒/威化、蛋白霜、奶昔粉、蜜桃梅尔巴、Raita、Trifle、Welsh rarebit、Knickerbocker glory、Kulfi、米布丁、巴氏杀菌全脂奶、蛋类（鸭蛋/鹌鹑蛋/火鸡蛋/鸡蛋各部位与做法、蛋饼、舒芙蕾、干蛋）、薯条/炸薯丸、豆类（红豆、balor 豆、黑吉豆 urad、黑眼豆、蚕豆、黄油豆、鹰嘴豆） | 1（9012962） |

说明：各批行号已与 `chunks/MANIFEST.tsv` 核对（块 001 = 500 行，food_id 9011001–9013076；下一块从 9013077 起）。批 1 首行 9011001、末行 9011821；批 2 首行 9011822、末行 9011941；批 3 首行 9011942、末行 9012367；批 4 首行 9012368、末行 9012554；批 5 首行 9012555、末行 9013076。

## 3. 审计方法

1. **逐行通读**：分批读取全部 500 行源文（`chunks/foods_001.tsv`）与译文（`chunks/foods_001.zh.tsv`，含 quality_grade、note），逐行核对段序、段数、实词与修饰语（raw/boiled/steamed/fried/baked/canned/frozen/dried/salted/drained/reheated/UHT/fortified/whole/brown/semi-skimmed/skimmed/lean 等）、物种与部位、英式食品词读法、数字与符号、残留英语、质量级与 note。
2. **术语层只读重放**：用只读 Python 按「组合 → 短语 → 单词（最长优先，大小写不敏感）」重放 `data/terminology_food.tsv` 对 500 行源文的匹配，逐行输出每个片段的命中条目（含 source 文件）与未命中片段（MISS）；未命中片段由人工逐条判断译法是否成立。未运行会写出 `data/terminology_violations.tsv` 的合规脚本。
3. **格式自动检查**：扫描全部 500 行译文，检查 ASCII 逗号、ASCII 圆括号、ASCII 双引号、词内多余空格/首尾空格、全角括号与全角引号配对；并比对源译中出现的全部数字与百分比（24%、85%、26–39%、41–62%、62–75%、75–90%、30%、1% 等）。结果：格式项全部通过，未发现格式或数字/符号问题；唯一 ASCII 撇号出现在品牌名 `Kellogg's`（9011754），属保留品牌名。
4. **残留拉丁字符清单**：逐条确认拉丁字符串属品牌、专名、缩写或术语表规定的括注（tagliatelle、ravioli、Jaffa cakes、Ricicles、Kellogg's、Cheerios、Weetabix、Shredded Wheat、Nestle、Arborio、bulgur、polenta、seviyan、tortilla、crumpet、crumble、quark、UHT、brie、camembert、edam、gouda、trifle、St Paulin、ghee、Cornetto、Coffeemate、Complan、Dream Topping、balor 等）。除锁定译名自带的括注（如「薄饼（tortilla）」「夸克奶酪（quark）」）外，其余保留专名均伴有 Q2 note 注明源词，未发现违规残留英语。
5. **质量级与 note 检查**：本块 Q1 445 行、Q2 55 行、Q3 0 行；55 条 Q2 全部有非空 note，且 note 与实际保留/音译的源词对应；Q1 未发现明显需降级的行；个别保守降级与括注 note 执行差异记入「不确定项」，不列为 findings。
6. **语义事实核验**：对疑似误译查询 `CoFID/food_nutrients.csv` 原始数值（棕色粉 vs 全麦粉 vs 白面粉膳食纤维；咸鸭蛋钠；面团子营养构成；葡萄干面包碳水/糖）并参考词典/百科（brown flour 定义、剑桥词典 currant buns 译法、crumble 甜点定义、狗尾粟学名别名、plain flour 定义）作为证据。
7. **既有清单比对**：通读 `data/cross_chunk_divergences.tsv`（仅 `whole` 9 处，判为语境变体）、`data/head_word_divergences.tsv`（102 组）、`REVIEW_LISTS.md`、`DELIVERY_REPORT.md`、`DESIGN.md`、`data/_context_dependent.tsv`、`data/terminology_overrides.tsv`。已判定为合理变体的内容未重复上报；唯一对既有判定的挑战是「brown 面粉 → 全麦面粉」术语（9011892/9011893/9011895），按约定以 S1 上报并给出理由（见 4.1 与 findings evidence）。

## 4. 发现明细

### 4.1 按严重度与类型统计

| 维度 | 分类 | 条数 | food_id |
|---|---|---|---|
| 严重度 | S1 | 4 | 9011892、9011893、9011895、9012962 |
| 严重度 | S2 | 5 | 9011948、9011962、9011994、9012038、9012039 |
| 严重度 | S3 | 1 | 9011886 |
| 问题类型 | 误译 | 6 | 9011886、9011892、9011893、9011895、9011962、9012962 |
| 问题类型 | 漏译 | 2 | 9012038、9012039 |
| 问题类型 | 术语表错误 | 2 | 9011948、9011994 |
| 问题类型 | 增译 / 修饰语缺失 / 物种部位错配 / 术语不一致 / 数字符号错误 / 残留英语 / 标点格式 / 质量级不当 / note 不当 / 疑似源文缺陷 | 0 | — |
| 置信度 | high | 2 | 9011994、9012962 |
| 置信度 | medium | 8 | 其余 8 条 |
| 置信度 | low | 0 | — |

合计 10 条，涉及 10 个不同 food_id，无重复 (food_id, issue_type) 组合。

### 4.2 逐条说明

**F1 棕色小麦粉误作全麦粉（9011892、9011893、9011895；S1 误译，medium）**

- 9011892 `Flour, wheat, brown` → 「全麦面粉」；9011893 `Flour, wheat, brown, bread/strong` → 「全麦面粉，面包用/高筋」；9011895 `Flour, chapati, brown` → 「全麦恰巴提面粉」。
- 英国 `brown flour` 是中等出粉率的棕色小麦粉，并非全麦粉（wholemeal）；`wholemeal` 在本块另有 3 行（9011889「面粉，小麦，全麦」、9011890「面粉，小麦，全麦，面包用/高筋」、9011891「面粉，小麦，全麦，自发」），把 brown 译成「全麦」会使两类粉同名、品种区分丢失。
- 数值佐证（CoFID 每 100 g 膳食纤维）：白面粉 9011886 = 3.4 g，brown 9011892 = 6.9 g，brown 高筋 9011893 = 4.0 g，全麦 9011889 = 8.8 g；恰巴提白 9011894 = 3.4 g，恰巴提 brown 9011895 = 7.3 g。
- 根源为术语层锁定条目 `Flour, wheat, brown → 全麦面粉`（`_terms_phrase.tsv`）、`Flour, chapati, brown → 全麦恰巴提面粉`（`_terms_extra1.tsv`）以及 `data/_context_dependent.tsv` 的 brown 规则（「Flour, wheat, brown→全麦面粉；Flour, chapati, brown→全麦恰巴提面粉」）。该规则把 brown 与全麦合并，属既有判定有误，按 S1 上报。
- 建议：改为「棕色面粉」「棕色面粉，面包用/高筋」「棕色恰巴提面粉」（或「褐色…」），并同步修正上述术语条目、`terminology_overrides.tsv` 记录与 `_context_dependent.tsv` 规则。

**F2 「无油煎」误译为「油炸，无脂肪」（9012962；S1 误译，high）**

- `Eggs, chicken, whole, fried, without fat` → 「鸡蛋，整只，油炸，无脂肪」。
- `fried, without fat` 指不加油脂煎制（干煎/无油煎）；「油炸」是深油炸，与 without fat 矛盾；「无脂肪」可被误读为产品脱脂，而该行每 100 g 含脂肪 11.4 g、蛋白质 16 g、钠 195 mg（脂肪来自蛋黄本身）。
- 同块 9012944 `fried in sunflower oil` → 「用葵花籽油煎炸」，说明本行是逐词套用单词条目 `fried → 油炸`（AUSNUT）且 `without fat` 未命中任何条目（MISS）所致。
- 建议：改为「鸡蛋，整只，无油煎」（或「鸡蛋，整只，干煎，不加油」）；新增组合条目 `fried, without fat → 无油煎`。

**F3 人乳的种属限定词漏译（9012038、9012039；S2 漏译，medium）**

- 9012038 `Milk, human, colostrum` → 「初乳」；9012039 `Milk, human, transitional` → 「过渡乳」。
- 两行都漏译限定词 human（人）；中文「初乳」「过渡乳」通常默认指牛等畜乳，人乳与牛初乳成分差异大，食品身份不明确。
- 术语层已有 `Milk, human → 人乳`（`_terms_phrase.tsv`），同组 9012536 `Milk, human, mature` → 「成熟期母乳」保留了「母乳」；本两行套用 `_terms_extra1.tsv` 的组合条目 `Milk, human, colostrum → 初乳`、`Milk, human, transitional → 过渡乳`，导致同组三条构词不一致。
- 建议：改为「人初乳」「过渡期母乳」（或采用「人乳，初乳」「人乳，过渡乳」段式），同步修正两条术语条目。该行在 `head_word_divergences.tsv` 中作为 Milk 头部词的变体列出，但该清单只是差异记录、无逐组理由；此处按语义漏译上报为 S2。

**F4 英国面团子误译为「饺子」（9011962；S2 误译，medium）**

- `Dumplings, homemade` → 「饺子，家庭自制」。
- 英国 CoFID 的 dumplings 是板油（suet）/面粉面团子，与炖菜同煮、不包馅；中文「饺子」专指包馅水饺。CoFID 该行每 100 g 蛋白质仅 2.7 g、脂肪 11.7 g、碳水 25.4 g、钠 138 mg，符合板油面团子（肉馅水饺蛋白质与钠应显著更高）。
- 术语层 `with dumplings → 配饺子`（`_terms_extra10.tsv`，用于 9019590 `Stew, beef, with dumplings, homemade`）为同一误译，需一并处理（该行不在本块，仅提示）。
- 建议：改为「面团子（dumpling），家庭自制」或「英式面团子，家庭自制」，并同步修改 `with dumplings` 条目。

**F5 crumble 误译为「酥粒烤盘」（9011994；S2 术语表错误，high）**

- `Crumble, fruit, wholemeal, homemade` → 「酥粒烤盘（crumble），水果，全麦，家庭自制」。
- 锁定条目 `Crumble → 酥粒烤盘（crumble）`（`_terms_food.tsv`，覆盖旧的 AUSNUT 译法「水果酥」）中「烤盘」是烘焙器具而非食品名，整行读作「酥粒烤盘，水果…」。
- crumble 是英式水果甜点（水果底上铺面粉黄油酥粒烘烤）；apple crumble 常译「苹果酥粒」「烤苹果奶酥」等，没有「烤盘」的译法。
- 影响范围：同一词条还用于 003 块 9015727–9015730 与 006 块 9111020、9111055–9111057（不在本块审计范围，仅提示）。
- 建议：术语条目改为「酥粒甜点（crumble）」（或「酥粒烤果（crumble）」），本行改为「酥粒甜点（crumble），水果，全麦，家庭自制」；同步更新 `terminology_food.tsv` 与 `terminology_overrides.tsv`。

**F6 currant buns 误译为「醋栗面包」（9011948；S2 术语表错误，medium）**

- `Currant buns, toasted` → 「醋栗面包，烘烤」。
- 英国 currant buns 用的是无核小葡萄干（dried currants；剑桥英汉词典 currant buns 条即译「葡萄干小圆面包」），不是醋栗（gooseberry / 茶藨子鲜果）。「醋栗面包」会被理解为醋栗果面包。
- 锁定短语 `Currant buns → 醋栗面包`（`_terms_extra1.tsv`）是机械套用单词条目 `Currants → 醋栗`（`_terms_extra3.tsv`）的结果。CoFID 该行每 100 g 碳水 58.4 g、糖 17.8 g，符合甜面团加葡萄干。
- 建议：将 `Currant buns` 改为「葡萄干小圆面包」（或「加仑子面包」），本行改为「葡萄干小圆面包，烘烤」；`Currants` 单词条按语境区分「葡萄干」与「醋栗」。

**F7 plain flour 译「原味」语义错位（9011886；S3 误译，medium）**

- `Flour, wheat, white, plain, soft` → 「面粉，小麦，白，原味，软质」。
- 此处 plain 指不加膨松剂的普通面粉（plain flour，约相当于中筋面粉），与同块 9011888 `self raising`（「面粉，小麦，白，自发」）相对，不是风味「原味」。译文逐词套用风味类单词条目 `plain → 原味`（`_terms_mod.tsv`），在面粉语境属语义错位；同行已有「白」「软质」，整体仍可理解，故列为 S3。
- 建议：改为「面粉，小麦，白，普通（中筋），软质」，或新增组合条目 `Flour, wheat, white, plain → 普通白面粉`。

## 5. 已排除疑点及理由

以下项目在逐行审计中曾列为疑点，经核查后排除，不计入 findings：

1. **9012814 `Eggs, duck, boiled and salted` → 「鸭蛋，水煮加盐」**：CoFID 钠 1690 mg/100 g（对照生鸭蛋 9012920 为 120 mg）说明是咸鸭蛋；但译文按源文三段直译（煮 + 加盐），语义无增删，习惯名「咸鸭蛋」属可选优化，非错误。
2. **9012592 `Cream, fresh, clotted` → 「奶油，新鲜，凝脂」**：「凝脂」是对 clotted 的直译，单看略简，但与「奶油」段合读指向 clotted cream，段序对应成立。
3. **9011016 `Flour, millet, foxtail` → 「面粉，狗尾粟」**：查证「狗尾粟」是 Setaria italica 的中文规范别名之一（又名谷子、粟、小米），并非生造词。
4. **9011718/9011723 `Pasta, wholewheat, spaghetti` → 「意面，全麦，意大利面」**：「意面…意大利面」字面重复源自源文类名 Pasta + 品种 spaghetti 的并列，译文按段对应，未增删。
5. **9011879 源文内嵌双引号 `"Rice, white, Italian ""Arborio"" risotto, ..."`**：译文「意大利阿尔博里奥（Arborio）意式烩饭」处理正确；源文引号是源数据缺陷（已在 DELIVERY_REPORT 记录），非译文问题。
6. **9011719/9011724 `Noodles, egg` / `Noodles, egg, medium` → 「鸡蛋面」「鸡蛋中粗面」**：与锁定组合条目一致；9011724 的「中粗面」对应 medium，与 9011941「鸡蛋细面」、9011942「鸡蛋粗面」形成同组一致序列。
7. **9012937–9012963 蛋类「整只」（whole）**：与 `_context_dependent.tsv` 的 whole 规则（蛋类→整只）一致；「鸡蛋，整只，炒蛋，不含牛奶」（9012963）中「整只」与「炒蛋」的张力来自源文 whole + scrambled 并列，译文忠实于源文。
8. **9012950 `Egg fu yung` → 「芙蓉蛋」**：即英式 egg foo young（芙蓉蛋），译法正确；9012952–9012955 Quiche Lorraine 等按段译「洛林…」亦合规。
9. **9011912 `Mooli paratha` → 「萝卜印度千层饼」**：mooli = 白萝卜，paratha = 印度千层饼，合理意译；9011904 bulgur → 「布格麦（bulgur）」、9011905 Polenta → 「意式玉米糊（polenta）」、9011915 Sevyian → 「印度细面（seviyan）」均为音译加括注且 Q2 注明源词，合规。
10. **9012556 香蕉船、9012557 牛奶冻、9012605 尼克博克圣代、9012606 库尔菲冰淇淋、9012905 酸奶太妃糖味、9012546 「Coffeemate，奶精粉」**：均为常见译名或保留品牌，符合 DESIGN 约定。
11. **9011940 `Rusks` → 「面包干」、9011916 `Cake rusks` → 「蛋糕面包干」**：段义完整，非漏译。
12. **9013038 `Potato croquettes` → 「马铃薯炸丸」**：croquette 常译「可乐饼/炸丸子」，「炸丸」可理解且与「油炸」语义一致，未上报。
13. **括注英文的 Q1 行（如 9011925 薄饼（tortilla）、9012174 夸克奶酪（quark）、9012344 布里奶酪（brie）、9012345 卡芒贝尔奶酪（camembert）、9012355 埃丹奶酪（edam）、9012358 高达奶酪（gouda）、9012409/9012600/9012601 英式分层甜点（trifle）、9012492 波特萨吕奶酪（St Paulin 型）、9012502 酥油（ghee）、9011994 酥粒烤盘（crumble））**：括注英文是锁定译名的一部分，源词在译名内可见，不视为残留英语；质量级执行差异见下节「不确定项」。

## 6. 不确定项（未达 findings 上报标准）

1. **9011725 `Noodles, rice, fine, dried, boiled in unsalted water` → 「面条，米，细，干制，无盐水煮」**：术语层无 `Noodles, rice` 组合条目，译文按「Noodles→面条 + Rice→米 + fine→细」逐词回退；中文习惯名「细米粉」更自然，且独立的「米」段可能被误读为配料。因段序对应、语义可解，未列为 finding；建议补组合条目 `Noodles, rice` / `Noodles, rice, fine`。
2. **9011526 `Gateau, chocolate based, frozen` → 「奶油蛋糕，巧克力基，冷冻」**：「巧克力基」措辞生硬（宜「巧克力基底」或「以巧克力为主」），语义方向无误，属措辞层面。
3. **9011966 `Sandwich, white bread, egg mayonnaise` → 「三明治，白面包，蛋蛋黄酱」**：「蛋蛋黄酱」连读拗口（习惯作「鸡蛋蛋黄酱」或「鸡蛋沙拉酱」），语义无损。
4. **9011989 `Crumpets, toasted` → 「烤松饼（crumpet），烘烤」**：名称中「烤」与 toasted 的「烘烤」重复；crumpet 译「松饼」为常见借译，可接受。
5. **9011992 `Pastry, cheese, shortcrust, homemade` → 「酥皮点心，奶酪，酥皮，家庭自制」**：「酥皮点心」与「酥皮」重复，系源文 Pastry（类名）+ shortcrust（品种）段序对应所致，无语义错误。
6. **质量级执行差异（未按「质量级不当」上报）**：
   - 括注英文的 Q1 行未写 note（见 5.13 清单），而 9011727、9011736、9011739、9011899、9011904、9011905、9011915、9011989、9013049 等同类带括注行标 Q2 并写 note；两套做法并存，建议统一（Q1 括注是否需 note）。
   - 部分 Q2 行实际全部译出、note 仅复述源词（如 9011805 `Fig Rolls`→「无花果卷」、9011837 `Shortcake, caramel`→「酥饼，焦糖」、9011916 `Cake rusks`→「蛋糕面包干」、9011977 `farmhouse or split tin`→「农舍型或开口吐司」、9012337 `extra thick (24% fat)`→「特浓稠（24% 脂肪）」、9012531 `thick and creamy with fruit`→「浓稠绵滑含水果」）；按定义可升 Q1，但属保守降级，不改变语义，且 Q2 均有对应 note，故未列为 finding，仅记录供质量级复核。
7. **9011948 醋栗面包的另一种可能处理**：如项目希望保留部分词典对 currant = 「醋栗」的宽泛借译，可将 F6 降为 S3 并在 note 注明「dried currant（小葡萄干）」；本审计依据剑桥词典 currant buns 译法与烘焙语境，仍按 S2 上报。
8. **9011886 的 `plain → 原味` 属全表通用单词条目**：本块仅本行受影响；其他块若存在 `plain` 修饰面粉/淀粉类行，建议一并复核（未在本块外核查）。

## 7. 局限性与未做事项

1. **依据范围**：语义判断依据源文、译文、术语层、`DESIGN.md` 约定、`CoFID/food_nutrients.csv` 数值与公开词典/百科；未查阅 CoFID 原始采样说明与食品分类表（`CoFID/foods.csv` 的 `food_category_id` 未填充），dumplings、crumble、currant buns 等的食品类别依据英国饮食常识与营养构成推断（因此 F4、F6 置信度为 medium，F5 因「烤盘」非食品名而为 high）。
2. **未运行会写文件的脚本**：未运行 `check_terminology_compliance.py`、`check_cross_chunk.py`、`check_head_words.py`、`check_same_en.py`、`build_terminology.py`、`merge_translations.py`、`verify_reproducible.py`；术语合规以只读重放结果为准。
3. **未运行 `audit/check_audit_coverage.py`**：该脚本校验全部 6 块审计文件，其余块审计文件尚未产出，运行结果会混入其他块缺失项；已用只读 Python 按同等规则校验本块 `findings_001.tsv`（表头精确、8 列、无 BOM、无 CR、food_id 属块 001、枚举合法、S1/S2 evidence/suggested_fix 非空、无重复 (food_id, issue_type)）。
4. **跨块术语问题**：F5（Crumble）、F4（with dumplings）、F1（brown 面粉规则）在其他 chunk 的影响仅按术语表与既有记录提示，未逐行核验本块以外的译文。
5. **上游文件完整性**：本次仅读取未改动源 CSV 与译文 CSV；源文件 SHA-256 未在本轮重算（未运行校验脚本），本轮无任何写入行为，可视为未变。
6. **既有判定处理**：除棕色面粉术语（F1，按 S1 上报并给出理由）外，未重复上报 `cross_chunk_divergences.tsv`、`head_word_divergences.tsv`、`REVIEW_LISTS.md`、`DELIVERY_REPORT.md`、`DESIGN.md` 中已判定为合理变体的内容。

## 8. 交付文件

- `audit/findings_001.tsv`：UTF-8 无 BOM、Tab 分隔、`\n` 换行，表头 1 行 + 数据 10 行，共 11 行；列 `food_id / food_name_en / food_name_zh / issue_type / severity / evidence / suggested_fix / confidence`。
- `audit/audit_001.md`：本报告。
