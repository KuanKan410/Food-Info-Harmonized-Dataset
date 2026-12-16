# 第 003 块语义审计报告（CoFID 简体中文翻译）

- 审计对象：`chunks/foods_003.tsv`（英文源文，无表头）与 `chunks/foods_003.zh.tsv`（译文 + 质量级 + note），共 500 行，food_id 9014220–9016036。
- 交付文件：`audit/findings_003.tsv`（27 条发现）、`audit/audit_003.md`（本文件）。
- 只读声明：本次审计仅新建上述两个文件；未修改任何现有文件；未执行任何 git 写操作（无 add / commit / checkout / reset / stash 等）。审计过程中运行过的脚本均为只读读取或向 WSL 临时 stdout 输出，不落盘。

## 一、覆盖声明

**全量 500/500 行，非抽样。** 逐行对照英文源文与中文译名（含 quality_grade 与 note），无跳过、无抽样、无分批抽样复核。

| 批次 | 数据行号（zh 文件第 2–501 行） | food_id 范围 | 行数 | 主题 | 首行 → 末行 |
| --- | --- | --- | --- | --- | --- |
| 批次 1 | 1–100 | 9014220–9014367 | 100 | 生鲜水果、水果干与果汁：李子/桃/油桃/苹果/梨/柑橘类/甜瓜/西瓜/菠萝/香蕉/葡萄/柿子/石榴/无花果/西梅等，含生食、炖煮、干制与称重修饰语 | Plums, Victoria, flesh and skin, raw → Pears, average, stewed with sugar |
| 批次 2 | 101–200 | 9014368–9015190 | 100 | 梨/橙汁/猕猴桃/热带水果/干果/坚果与种子/椰奶/茄子/巴吉（bhaji）/咖喱/千层面/海藻食品 | Pears, average, stewed without sugar → Laverbread |
| 批次 3 | 201–300 | 9015198–9015689 | 100 | 小扁豆与坚果烤糕/素炸排/沙拉/萨莫萨（samosa）/巴吉/咖喱/达尔多卡里/多萨/基奇迪/寿司/帕科拉/萨格/凉拌卷心菜/砂锅菜/辣味炖菜（chilli）/豆糕/豆汉堡/天贝 | Lentil roast, homemade → Bhaji, potato and green pepper, homemade |
| 批次 4 | 301–400 | 9015690–9015796 | 100 | 巴吉/西兰花/泡泡吱吱/卷心菜/卡拉卢/卡纳洛尼/花椰菜奶酪/砂锅菜/辣味炖菜/酥粒烤盘（crumble）/咖喱/穆萨卡/帕科拉/薄饼/馅饼（pasty）/派/皮拉夫饭/皮劳饭/椒类/青酱/土豆饼/蛋奶派（flan） | Bhaji, potato and onion, homemade → Flan, cheese and mushroom, homemade |
| 批次 5 | 401–500 | 9015797–9016036 | 100 | 蛋奶派/富富（fu-fu）/卡迪/卡蒂尤/韭葱/小扁豆派与炸排/苋菜/葡萄叶/秋葵/帕科拉/希腊千层面/馅饼/派/皮劳饭/公爵马铃薯/椒类/红芸豆糕/复炸豆/米饭配豆/烩饭/素煎炸饼/菠菜卷/沙拉/酱汁/牧羊人派/红薯洋葱层/塔布勒沙拉/天贝/豆腐/酿番茄/咖喱饭/鱼类（艾尔鱼、贝勒鱼、博阿尔鱼、孟买鸭鱼干、海鲷、鲶鱼、奇塔尔鱼、中式咸鱼、鳕鱼、康吉鳗） | Flan, cheese and mushroom, wholemeal, homemade → Eel, conger, flesh only, grilled |

## 二、检查方法

1. **数据装载与对应核对**：读取 `chunks/foods_003.tsv`（fieldnames = food_id、food_name_en）与 `chunks/foods_003.zh.tsv`，核对 500 行 food_id 与顺序一一对应，所有 ID 落在块 003 区间 9014220–9016036。
2. **逐行 8 项清单**：按任务书 8 项（语义 / 修饰语 / 物种部位与英式语义 / 术语一致性 / 数字符号品牌 / 残留英语 / 格式 / 质量级与 note）逐行人工通读英文与中文，分 5 批 × 100 行完成。
3. **术语层机械比对 + 人工判定**：将每行英文对 `data/terminology_food.tsv`（2,042 条冻结术语）及其组件文件（`_terms_food.tsv`、`_terms_mod.tsv`、`_terms_phrase.tsv`、`_terms_extra1..13.tsv`、`_terms_override_uk.tsv`）做最长优先、大小写不敏感的匹配，列出未命中条目逐条人工判断；同时查阅 `data/terminology_overrides.tsv`（47 条）与 `data/_context_dependent.tsv`。
4. **跨块一致性横向对照**：对块内重复出现的头部词与短语（curry、bhaji、flan、pie、salad、sauce、rice、potato、green bean、avocado、melon、plums、subji 等）在全部 6 块译文中检索对照；重点核对块 002 的 `Beans, green → 四季豆`、`Avocado, Fuerte → 富尔特鳄梨` 等已冻结用法，以及 `terminology_overrides.tsv` 的决定。
5. **营养语义验证**：对疑似物种/配料/身份错配的行（Coco fritters、Red pea loaf、Laverbread、Roulade、Rissoles、Kofta、Nut cutlets、duchesse、Cho cho/Coco 对照、Coconut 对照等），从 `foods.csv` 与 `food_nutrients.csv` 取同一 food_id 的每 100 g 数值（Water、Energy、Protein、Total lipid (fat)、Carbohydrate by difference、Fiber、Total Sugars、Starch、Na、K、Ca、Fe、Cholesterol、Chloride 等）作为佐证；例如 9015722 与 9014816（Coconut, flesh only, fresh）的淀粉/糖/纤维/脂肪对照。
6. **外部依据检索**：对区域英语义与食品名（加勒比 coco、red peas、laverbread、duchesse、bhindi subji、honeydew、pineapple top 等）检索公开词典/百科/食谱资料（见文末「参考来源」）。
7. **格式与残留检查**：正则检查译名中半角逗号、ASCII 括号与引号、连续空格、全角括号配对；检查英文残留是否属品牌/专名/拉丁名或带括号原词注释；检查数字、单位、品牌（Quorn 等）是否保留。
8. **质量级与 note 审计**：核对 Q2 是否均有 note、note 与译文保留词是否一致、Q1 是否有明显误标（未译普通词、猜测名标 Q1）；统计 Q1 带拉丁括注而无 note 的体例现象（列入「不确定项」，不作质量级不当上报，等级分布已被测试冻结）。
9. **既有判定对照**：通读 `REVIEW_LISTS.md`、`DELIVERY_REPORT.md`、`DESIGN.md`、`data/cross_chunk_divergences.tsv`、`data/head_word_divergences.tsv`，不重复上报已判定为「合理变体 / 已修正」的事项；对本报告 8 行与既有头部词复核相交的「头部词重复」发现，在 evidence 中明确说明其与既有结论（品种差异）的分工与区别。
10. **输出自检**：`findings_003.tsv` 用 Python `csv` 模块写入（`encoding="utf-8"`、`delimiter="\t"`、`lineterminator="\n"`，`newline=""`），写入后校验：无 BOM、无 CR、表头 8 列、每行 8 列、枚举合法、无重复 (food_id, issue_type)、evidence 非空、S1/S2 的 suggested_fix 非空；随后只读运行 `audit/check_audit_coverage.py` 核对块 003 相关校验。

## 三、计数表

共 **27 条**发现，涉及 27 个不同 food_id（每行 1 条，无重复 (food_id, issue_type)）。按严重度：**S1 1 条、S2 25 条、S3 1 条**。

### 3.1 按严重度

| severity | 条数 | 占全部发现 |
| --- | --- | --- |
| S1（影响食物身份或营养语义，须修） | 1 | 3.7% |
| S2（措辞或一致性，建议修） | 25 | 92.6% |
| S3（观感，可不修） | 1 | 3.7% |
| 合计 | 27 | 100% |

### 3.2 按 issue_type

| issue_type | 条数 | 其中 S1 | 其中 S2 | 其中 S3 |
| --- | --- | --- | --- | --- |
| 误译 | 5 | 0 | 4 | 1 |
| 增译 | 10 | 0 | 10 | 0 |
| 术语不一致 | 11 | 0 | 11 | 0 |
| 物种部位错配 | 1 | 1 | 0 | 0 |
| 漏译 | 0 | 0 | 0 | 0 |
| 修饰语缺失 | 0 | 0 | 0 | 0 |
| 数字符号错误 | 0 | 0 | 0 | 0 |
| 残留英语 | 0 | 0 | 0 | 0 |
| 标点格式 | 0 | 0 | 0 | 0 |
| 质量级不当 | 0 | 0 | 0 | 0 |
| note 不当 | 0 | 0 | 0 | 0 |
| 疑似源文缺陷 | 0 | 0 | 0 | 0 |
| 术语表错误 | 0 | 0 | 0 | 0 |
| 合计 | 27 | 1 | 25 | 1 |

说明：多条发现的直接根源在冻结术语表（`_terms_extra5.tsv`、`_terms_food.tsv`、`_terms_phrase.tsv` 的个别条目），但按规定 findings 的 food_id 必须属于块 003，故 issue_type 按译名本身的问题归类（误译 / 增译 / 术语不一致 / 物种部位错配），并在 evidence 与 suggested_fix 中注明需通过新建 `_terms_extra*.tsv` + `build_terminology.py` + 回填来修；未单列「术语表错误」行。

### 3.3 按 confidence

| confidence | 条数 | 说明 |
| --- | --- | --- |
| high | 11 | 9015212；Rissoles 8 行（9015279–9015282、9015865–9015868）；9015024、9015755 |
| medium | 16 | 其余 S1/S2/S3 行 |
| low | 0 | 低置信疑点未写入 findings，全部见「六、不确定项」 |
| 合计 | 27 |  |

按严重度 × 置信度：S1 = medium 1；S2 = high 11 + medium 14；S3 = medium 1。

## 四、详细发现

> 每条在 `audit/findings_003.tsv` 中有对应的 evidence（含英文源文、中文译文与具体错点）与 suggested_fix，本节省略重复字段，按族归并说明。

### 4.1 S1（1 条）

**9015722 — `Coco fritters, fried in rapeseed oil, homemade` → 「椰子煎饼，用菜籽油煎炸，家庭自制」**
- issue_type：物种部位错配；confidence：medium。
- 错点：把加勒比（牙买加）英语 **coco**（芋头类块茎 taro/cocoyam，Colocasia esculenta）误作 **coconut**（椰子），「椰子煎饼」与源文食品身份不符，属物种错配。
- 证据：① 区域语义：牙买加英语 coco / coco yam 即芋头（HubPages：「Taro is a root vegetable that is otherwise known as cocoyam, coco yam or coco」，牙买加主要种植 minty coco、ju coco、dasheen；Cambridge 词典 dasheen = 芋头，同义 taro）；② 块内上下文：同段落 9015721 `Cho cho fritters`（佛手瓜煎饼）、9015723 `Coo-coo`（库库）、9015706 `Callaloo` 均为加勒比菜；③ 营养语义：本行水 42.6 g、淀粉 25.8 g、糖 0.9 g、纤维 1.9 g、脂肪 22.5 g、钾 292 mg、钠 213 mg、胆固醇 74.9 mg（鸡蛋面糊煎炸特征），而本库 `Coconut, flesh only, fresh`（9014816）为淀粉 0 g、糖 3.7 g、纤维 7.3 g、脂肪 36 g、钾 370 mg、钠 17 mg、胆固醇 0，明显不符；④ 术语层 `_terms_extra5.tsv` 的 `Coco fritters → 椰子煎饼` 同错（连带动词条）。
- 建议：译文改为「芋头煎饼（coco fritters），用菜籽油煎炸，家庭自制」；经新建 `_terms_extra*.tsv` 把 `Coco fritters` 改为「芋头煎饼（coco fritters）」，运行 `build_terminology.py` 并回填。

**严重度说明（供主代理复核）**：9015853（Red pea loaf → 红豆糕，物种 + 食品类别双重误导）与 8 行 Rissoles「肉饼」（素食主料却增译「肉」）虽按「措辞 / 一致性」归 S2，但实质上涉及食物身份与配料语义，主代理若从严可按 S1 处理；本报告为保持「S1 = 必须修的身份/营养语义错配」的窄口径，仅将最明确的 coco→椰子 列为 S1。

### 4.2 S2（25 条）

#### A. 误译（4 条）

**9015853 — `Red pea loaf` → 「红豆糕」**（S2，medium）
- 错点：加勒比（牙买加）英语 **red peas** 即 red kidney bean（红芸豆；Wikipedia Kidney bean：「In Jamaica, they are referred to as red peas」），不是中文「红豆（赤豆）」；中文「红豆糕」通常指甜味红豆点心，与本行咸味高蛋白豆糕的营养语义（蛋白质 9.2 g、纤维 6.0 g、糖 0.9 g、淀粉 13.0 g、钠 28 mg、能量 539 kJ/100 g）不符。本块 `Rice and red kidney beans → 米饭红芸豆`（9015859/9015860）已统一用「红芸豆」。
- 术语层：`_terms_extra5.tsv` 的 `Red pea loaf → 红豆糕` 同错。
- 建议：「红芸豆糕（red pea loaf）」；术语层同步改为「红芸豆糕（red pea loaf）」并回填。

**9014377 — `Pineapple, flesh only, raw, weighed with skin and top` → 「菠萝，仅肉，生的，连皮与蒂称重」**（S2，medium）
- 错点：菠萝的 **top** 指顶部叶冠（冠芽 / 顶叶，crown），不是果蒂（蒂是基部果柄）；译文把称重所连部位换成「蒂」，与源文不符。
- 术语层：`_terms_extra5.tsv` 的 `weighed with skin and top → 连皮与蒂称重` 同错。
- 建议：「菠萝，仅肉，生的，连皮与冠芽称重」；术语层改为 `weighed with skin and top → 连皮与冠芽称重` 并回填（本行若需保留旧词条可加别称）。

**9015212 — `Nut cutlets, retail, grilled` → 「坚果炸排，零售，烧烤」**（S2，high）
- 错点：「炸排」指油炸（deep-fried），与同行「烧烤」（grilled）直接矛盾；`_terms_food.tsv` 的 `Nut cutlets → 坚果炸排` 只符合同组 9015210（fried in sunflower oil）/9015211（fried in vegetable oil），不适用于本行 grilled。
- 建议：「坚果排（nut cutlets），零售，烧烤」；术语改为 `Nut cutlets → 坚果排（nut cutlets）`，9015210/9015211 相应改为「坚果排，零售，用…煎炸」以免「炸排 + 煎炸」语义重复。

**9015190 — `Laverbread` → 「海藻面包（laverbread）」**（S2，medium）
- 错点：laverbread 是威尔士传统食品，用紫菜（laver，Porphyra umbilicalis）长时间熬煮成泥/酱（Wikipedia Laverbread：boils down to a dark green pulp，soft purée-like product），并非面包（bread）；本行碳水仅 1.6 g、淀粉 1.6 g、水 87.7 g、能量 217 kJ、铁 3.5 mg、钠 560 mg、氯 820 mg，与面包（碳水约 45–50 g/100 g）明显不符。「海藻面包」会被读作海藻风味面包，误导食品类别。
- 术语层：`_terms_extra5.tsv` 的 `Laverbread → 海藻面包（laverbread）` 同错。
- 建议：「紫菜泥（laverbread）」；术语层同步修正并回填。

#### B. 增译（10 条）

**Rissoles 8 行（9015279–9015282、9015865–9015868）— `Rissoles, …, fried in … oil` → 「煎炸肉饼（rissole），…，用…煎炸」**（S2，high）
- 共享错点：源文无「肉」。CoFID 全库 8 行 Rissoles 主料为小扁豆 / 糙米 / 鹰嘴豆 / 蔬菜，均为素食馅，「肉饼」之「肉」为增译且与同行主料自相矛盾（蔬菜行 9015868 蛋白质仅 1.5 g/100 g）；增译来源为 `_terms_food.tsv` 的 `Rissoles → 煎炸肉饼（rissole）`（Rissoles 本泛指煎炸小饼，肉、鱼、素馅皆可）。另外「煎炸」与「用…油煎炸」语义重复。

| food_id | 源文 | 现译 |
| --- | --- | --- |
| 9015279 | Rissoles, lentil, fried in sunflower oil | 煎炸肉饼（rissole），小扁豆，用葵花籽油煎炸 |
| 9015280 | Rissoles, lentil, fried in vegetable oil | 煎炸肉饼（rissole），小扁豆，用植物油煎炸 |
| 9015281 | Rissoles, brown rice, fried in sunflower oil | 煎炸肉饼（rissole），糙米，用葵花籽油煎炸 |
| 9015282 | Rissoles, brown rice, fried in vegetable oil | 煎炸肉饼（rissole），糙米，用植物油煎炸 |
| 9015865 | Rissoles, chick pea, fried in sunflower oil | 煎炸肉饼（rissole），鹰嘴豆，用葵花籽油煎炸 |
| 9015866 | Rissoles, chick pea, fried in vegetable oil | 煎炸肉饼（rissole），鹰嘴豆，用植物油煎炸 |
| 9015867 | Rissoles, vegetable, fried in sunflower oil | 煎炸肉饼（rissole），蔬菜，用葵花籽油煎炸 |
| 9015868 | Rissoles, vegetable, fried in vegetable oil | 煎炸肉饼（rissole），蔬菜，用植物油煎炸 |

- 建议：术语改为 `Rissoles → 煎炸饼（rissole）`，8 行回填为「煎炸饼（rissole），小扁豆 / 糙米 / 鹰嘴豆 / 蔬菜，用葵花籽油煎炸 / 用植物油煎炸」。

**9015774 — `Curry, dudhi, kofta, homemade` → 「咖喱，瓠瓜（dudhi），科夫塔肉丸，家庭自制」**（S2，medium）
- 错点：dudhi kofta（瓠瓜科夫塔）是印度素食菜，kofta 用瓠瓜丝拌鹰嘴豆粉等制成，不含肉；本行蛋白质仅 2.6 g/100 g、能量 466 kJ、钠 4 mg，与肉丸不符。「肉」来自 `_terms_food.tsv` 的 `Kofta → 科夫塔肉丸`，该词条只适用于块 006 的 `Kofta, lamb`（9019594）/ `Kofta, beef`（9019642）等含肉行。
- 建议：「咖喱，瓠瓜（dudhi），科夫塔丸，家庭自制」；新增组合条目 `Curry, dudhi, kofta → 咖喱，瓠瓜（dudhi），科夫塔丸`。

**9015869 — `Roulade, spinach` → 「肉卷（roulade），菠菜」**（S2，medium）
- 错点：源文只有菠菜与 roulade，无肉；该行位于全素段落（9015863–9015871 为烩饭、素煎炸饼、沙拉），营养值蛋白质 10.1 g、脂肪 13.3 g、碳水 4.5 g、能量 758 kJ/100 g，符合菠菜蛋/奶酪卷，不是肉卷。「肉」来自 `_terms_extra5.tsv` 的 `Roulade → 肉卷（roulade）`。
- 建议：「菠菜卷（roulade）」；新增组合条目 `Roulade, spinach → 菠菜卷（roulade）`（通用词条可改为 `Roulade → 卷（roulade）`）。

#### C. 术语不一致（11 条）

**C-1 头部词重复（8 行）**（S2，medium）

| food_id | 源文 | 现译 | 说明 |
| --- | --- | --- | --- |
| 9014386 | Avocado, Hass, flesh only | 牛油果，哈斯鳄梨，仅肉 | 行内重复：Hass → 哈斯鳄梨 已含「鳄梨」 |
| 9014387 | Avocado, Hass, flesh only, weighed with skin and stone | 牛油果，哈斯鳄梨，仅肉，连皮连核称重 | 同上 |
| 9014220 | Plums, Victoria, flesh and skin, raw | 李子，维多利亚李，肉与皮，生的 | 行内重复：Victoria → 维多利亚李 已含「李」 |
| 9014221 | Plums, Victoria, flesh and skin, raw, weighed with stones | 李子，维多利亚李，肉与皮，生的，连核称重 | 同上 |
| 9014222 | Plums, Victoria, stewed without sugar | 李子，维多利亚李，无糖炖煮 | 同上 |
| 9014223 | Plums, Victoria, stewed without sugar, weighed with stones | 李子，维多利亚李，无糖炖煮，连核称重 | 同上 |
| 9014357 | Melon, Honeydew, flesh only, weighed whole | 甜瓜，蜜瓜，仅肉，整只称重 | 行内重复：蜜瓜本即甜瓜的一种 |
| 9014358 | Melon, Honeydew, flesh only, weighed with skin | 甜瓜，蜜瓜，仅肉，连皮称重 | 同上 |

- 依据：块 002 同结构 `Avocado, Fuerte`（9014039/9014040）经 `_terms_extra4.tsv` 组合条目 `Avocado, Fuerte → 富尔特鳄梨` 译为「富尔特鳄梨，仅肉」；`Melon, Galia` 由「甜瓜，加利亚甜瓜」修为「加利亚甜瓜」（`_terms_extra4.tsv`、DESIGN.md §6）；DELIVERY_REPORT.md §8 明确「物种限定词遵循『移除重复头部名词』：Cheese, Gruyere → 格吕耶尔奶酪」。`_terms_food.tsv` 已有 `Hass → 哈斯鳄梨`、`Victoria → 维多利亚李`、`Honeydew → 蜜瓜`，但缺少对应 `Avocado, Hass`、`Plums, Victoria`、`Melon, Honeydew` 组合条目。
- 与既有复核的关系：`data/head_word_divergences.tsv` 的 avocado（富尔特鳄梨(2) | 牛油果(2)）与 melon（甜瓜(8) | 加利亚甜瓜(3) | 西瓜(2) | 黄肉甜瓜(1)）两组复核判定的是**首段变体**属品类/品种差异（无物种错配）；本报告不否定首段用词（如 Hass 行首段「牛油果」），指出的是**同一行内**「头部词 + 含头部词的品种名」重复，以及同族行体例不统一（Fuerte 行已吸收头部、Hass 行未吸收）。Plums, Victoria 4 行不在 `head_word_divergences.tsv` 的头部词差异组中（所有李子行首段均为「李子」），属额外发现。
- 建议：新增组合条目 `Avocado, Hass → 哈斯鳄梨`、`Plums, Victoria → 维多利亚李`、`Melon, Honeydew → 蜜瓜` 并回填，得到「哈斯鳄梨，仅肉」「哈斯鳄梨，仅肉，连皮连核称重」「维多利亚李，肉与皮，生的」等。

**C-2 duchesse 命名与头部词重复（1 行）**

**9015850 — `Potatoes, duchesse` → 「马铃薯，公爵马铃薯（duchesse）」**（S2，medium）
- 错点：① 头部词重复「马铃薯，…马铃薯」，按 DESIGN.md §6 与 `_terms_extra4.tsv` 体例应吸收头部；② duchesse 指法式「公爵夫人式」马铃薯（pommes duchesse，中文通行名「公爵夫人马铃薯」；中文虽偶见「公爵土豆」别称，但「公爵马铃薯」遗漏「夫人」且非通行写法）。`_terms_extra5.tsv` 的 `duchesse → 公爵马铃薯（duchesse）` 与上述两点均不符。
- 建议：「公爵夫人马铃薯（duchesse）」；术语层同步改为「公爵夫人马铃薯（duchesse）」并回填。

**C-3 green bean 译名冲突（2 行）**（S2，high）

**9015024 — `Bhaji, green bean` → 「菜豆巴吉」**
**9015755 — `Curry, green bean, masala, homemade` → 「咖喱，菜豆，玛莎拉，家庭自制」**
- 错点：同一蔬菜在冻结术语层存在两套译名。`terminology_overrides.tsv` 已决定 `Green beans → 四季豆`（理由：「与组合短语 Beans, green→四季豆 统一」），块 002 的 9013514/9013515 `Beans, green → 四季豆`、9013608 `Green beans, dried → 四季豆` 已执行；但 `_terms_food.tsv` 的 `green bean → 菜豆` 与 `_terms_phrase.tsv` 的 `Bhaji, green bean → 菜豆巴吉` 仍沿用「菜豆」，导致本块两行与冻结决定冲突（同一食材跨块两套名称）。green bean 即菜豆/四季豆（Phaseolus vulgaris），CoFID 语境下与「Beans, green」同物。
- 与既有复核的关系：`head_word_divergences.tsv` 的 bhaji 组（41 行，变体 巴吉（bhaji）(31) | 蔬菜巴吉(4) | 秋葵巴吉(3) | 苦瓜巴吉(2) | 菜豆巴吉(1)）复核的是头部词「巴吉」的变体合理性，不涉及 green bean 的蔬菜名分歧；本报告不否定 bhaji 头部词处理。
- 建议：新建 `_terms_extra*.tsv` 统一 `green bean → 四季豆`，并把 `Bhaji, green bean` 改为「四季豆巴吉」；译文改为「四季豆巴吉」「咖喱，四季豆，玛莎拉，家庭自制」，运行 `build_terminology.py` 并回填（本块 2 行；其他块若命中同一词条也需一并回填）。

### 4.3 S3（1 条）

| food_id | food_name_en | food_name_zh | 问题 | 建议 | confidence |
| --- | --- | --- | --- | --- | --- |
| 9015627 | Curry, bhindi subji, homemade | 咖喱，秋葵咖喱（bhindi subji），家庭自制 | 「咖喱」重复出现两次：头部 Curry 译「咖喱」，bhindi subji 又译「秋葵咖喱」（`_terms_extra5.tsv` 锁定 `bhindi subji → 秋葵咖喱（bhindi subji）`）；subji（sabzi）泛指蔬菜菜肴，不一定含咖喱 | 「咖喱，秋葵（bhindi subji），家庭自制」（可新增组合条目 `Curry, bhindi subji → 咖喱，秋葵（bhindi subji）`） | medium |

## 五、已排除疑点及理由

| # | 疑点 | 涉及范围 / 示例 | 排除理由 |
| --- | --- | --- | --- |
| 1 | `commerical` 等源文拼写 | 块内若干行 | DELIVERY_REPORT.md §7 已记录为源文缺陷；译文按「商业 / 商业生产」正确处理，不重复上报 |
| 2 | `weighed whole → 整只称重` 与 `weighed as whole fruit → 按整果称重` 并存 | `cross_chunk_divergences.tsv` 的 `whole` 9 行（含 9014128、9018188–9018200） | 已判定为合理变体且 `_context_dependent.tsv` 有记录；本块 `weighed whole`（如 9014352/9014357）用法正确，无新问题 |
| 3 | `Pomelo → 柚子` / `Grapefruit → 西柚` | 9014228/9014229；9014384/9014385（及 9014275 西柚汁） | 两物种在译名中已区分（柚子 / 西柚），非错译 |
| 4 | 单字颜色词：`Plums, yellow → 李子，黄`；`Grapes, green → 葡萄，绿`；`Olives, green → 橄榄，绿`；`Peppers, green → 青椒` | 块内多行 | 锁定词表（`yellow → 黄` 等）且块内一致，语义可解，属既有体例，不报 |
| 5 | bhaji 头部词 5 种变体（巴吉（bhaji）/ 蔬菜巴吉 / 秋葵巴吉 / 苦瓜巴吉 / 菜豆巴吉） | 41 行（9015016、9015021、9015022、9015024、9015025、9015026、9015040、9015047、9015048、9015397、9015669–9015679 等） | `head_word_divergences.tsv` 与 DELIVERY_REPORT.md §8 已逐组复核为合理变体；本报告仅在 9015024 就 green bean 译名另报，不涉头部词「巴吉」 |
| 6 | `Pakora/bhajia → 帕科拉` 省略 bhajia | 9015829、9015830（Q2，note = `pakora/bhajia`） | 源文为两个同义名并列，译文取通用名并在 note 保留原词，Q2 处理合规，不报 |
| 7 | 音译 / 意译 + 括号原词的一大批菜名与专名（Coo-coo→库库（coo-coo）、Fu-fu→富富（fufu，源文 Fu-fu 为规范化拼写）、Khadhi→卡迪（khadhi）、Khatiyu→卡蒂尤（khatiyu）、Mchicha→姆奇查（mchicha）、Dal Dhokari→达尔多卡里（dal dhokari）、Khichadi→基奇迪豆饭（khichadi）、Dosa→多萨饼（dosa）、Moussaka→穆萨卡（moussaka）、Tabouleh→塔布勒沙拉（tabouleh）、Falafel→法拉费（falafel）、Waldorf→华尔道夫（Waldorf）、Saag→萨格（saag）、Tinda subji→印度圆瓜咖喱（tinda subji）、Tori ki subji→丝瓜咖喱（tori ki subji）、Methi aloo→葫芦巴叶马铃薯（methi aloo）、Quorn→阔恩（Quorn）、Quorn korma→阔恩科尔马（Quorn korma）） | 相应行 | 均为音译/意译 + 原词注释，Q2 note 与译文保留词一致；`Tori ki subji`/`Tinda subji`/`Methi aloo` 等已由 `_terms_extra5.tsv` 锁定；无可判定的语义错误 |
| 8 | Sharon fruit → 柿子（sharon fruit） | 9014259 | Sharon fruit 即柿子（persimmon）品种；本行营养值糖 18.6 g、碳水 18.6 g、维 A 160、维 C 19 与柿子吻合，非错译 |
| 9 | Bombay duck → 孟买鸭鱼干（bombay duck） | 9016005 | Bombay duck 是干制鱼（龙头鱼），非鸭；译文以「鱼干」正确标明，营养值蛋白质 61.7 g、钙 1390 mg、铁 19.1 mg 亦为干鱼，处理得当（Q1 带括注的体例问题见不确定项） |
| 10 | 鱼名音译：Ayr / Bele / Boal / Chital → 艾尔鱼 / 贝勒鱼 / 博阿尔鱼 / 奇塔尔鱼（Q2 带 note）；Bream, Sea→海鲷、Eel, conger→康吉鳗、Catfish→鲶鱼、Cod→鳕鱼、Salted fish, Chinese, bones removed→中式咸鱼，去骨 | 9016001–9016036 相关行 | 区域鱼名音译 + 类名「鱼」可识别，note 保留原词；其余常见鱼名物种正确；「Salted fish, Chinese, bones removed」按 `_terms_extra1.tsv` 锁定条目译出 |
| 11 | 修饰语冻结条目：not coated→未裹层（9015642）、in crumbs→裹碎屑（9015657）、poached in milk→牛奶水波煮（9016015/9016016）、in sweet sauce→甜酱汁（9015752/9015790）、with butter ghee→加酥油（ghee）（9015025、9015528、9015672、9015684、9015692、9015746 等）、with rapeseed oil→加菜籽油、with vegetable oil→用植物油、re-fried beans→复炸豆、whole/masoor→整粒/红扁豆 | 多行（如 9015642、9015657、9015752、9015790、9016015/9016016、9015746 等；`coated in breadcrumbs` 词条本块未命中） | 均为 `_terms_mod.tsv` / `_terms_food.tsv` / `_terms_extra5.tsv` 冻结条目，语义可解、无错译；「加 / 用」介词不统一属术语层历史写法，非本块译文新增问题，留给术语层审计（B1）统一，不上报 |
| 12 | Bubble and squeak → 泡泡吱吱；Blackberry and apple → 黑莓苹果 | 9015703、9015704；9014349、9014364 | 前者为英式菜名音译（`_terms_food.tsv` 锁定），后者为复合食材名（`_terms_mod.tsv` 锁定），均属既有约定；不报（英语 and 省略的更大范围现象见不确定项） |
| 13 | 描述性译名 + 原词注释：Flan→蛋奶派（flan）、Crumble→酥粒烤盘（crumble）、Pasty→馅饼（pasty）、Pastichio→希腊千层面（pastichio）、Ratatouille→普罗旺斯炖菜（ratatouille）、Pesto sauce→青酱（pesto）、Marzipan→杏仁糖膏、Pilaf→皮拉夫饭、Pilau→皮劳饭 | 相应行 | 均为可解的描述性译名或锁定条目（Pasty 已由 `terminology_overrides.tsv` 说明与 Cornish pasty 的区分）；Pastichio 即希腊千层面 pastitsio，译名可接受；Pilaf / Pilau 拼写差异随英文，属音译变体（列不确定项第 5 条） |
| 14 | 其他物种 / 音译食材：Sapodilla→人心果、Tamarillos→树番茄、Tamarind→罗望子、Quinces→榅桲、Rambutan→红毛丹、Sultanas→无核葡萄干、Prickly pears→仙人掌果、Pomegranate, flesh and pips→石榴，果肉与籽、Breadnut seeds→面包坚果籽（breadnut）、Trail mix→什锦果仁（trail mix）、Barcelona nuts→巴塞罗那坚果、Karela→苦瓜 | 相应行 | 物种名正确或为常见音译；Barcelona nuts 属榛子类（本库 9014804 营养接近榛子），字面译名可接受（列不确定项第 6 条）；Karela 即苦瓜，正确 |
| 15 | 「去皮却连皮带果心称重」等看似矛盾的组合（如 9014366 `Pears, raw, flesh only, peeled, weighed with skin and core` → 梨，生的，仅肉，去皮，连皮连果心称重） | 水果称重类若干行 | 属 CoFID 源文固定表述（称重修饰语按原样保留，说明称重时实际连带部位），译文逐段忠实译出，不属误译或源文缺陷，不报 |
| 16 | 格式、数字符号与残留英语 | 全 500 行 | 未发现半角逗号、ASCII 括号/引号、多余空格、全角括号不配对；未见数字、单位或品牌（Quorn 等）遗漏/改错；保留的英文均为品牌、专名、拉丁名或带括号原词注释，无普通英文词残留 |
| 17 | 质量级与 note | 全 500 行 | Q2 共 79 行，全部有 note 且 note 与译文保留/音译词一致（含 `fufu` 对应源文 `Fu-fu` 的规范化拼写，非错误）；Q3 0 行；未发现「未译普通词却标 Q1」的明显误标；Q1 中仅 9015839 带 note（`Quorn`），属允许情形。Q1 带拉丁括注而无 note 的体例不统一列入不确定项第 2 条，不作质量级不当上报 |
| 18 | 源文重复组（REVIEW_LISTS C 类：Beef, mince, stewed 9018470/9019607；Red snapper 9016127/9016128） | 不在块 003 | 不涉及本块 |

## 六、不确定项

以下疑点均有可疑之处，但依据不足以定为 S1/S2（或属冻结术语表层面的系统性问题），按任务书要求不写入 findings，列此供主代理裁决。

1. **英文「and」并列未在中文译名中译出（50 行，全部与冻结术语表锁定值逐字一致，不构成违规）**
   - 现象：`_terms_mod.tsv` / `_terms_food.tsv` / `_terms_phrase.tsv` 中大量「X and Y」词条译为直接并置（无「与 / 和 / 及 / 加」），如 `potato and pea → 马铃薯豌豆`、`cabbage and potato → 卷心菜马铃薯`、`cauliflower and potato → 花椰菜马铃薯`、`potato and cauliflower → 马铃薯花椰菜`、`cabbage and pea → 卷心菜豌豆`、`spinach and potato → 菠菜马铃薯`、`egg and potato → 蛋马铃薯`、`cheese and mushroom → 奶酪蘑菇`、`onion and potato → 洋葱马铃薯`、`lentil and tomato → 小扁豆番茄`、`tomato and onion → 番茄洋葱`、`tomato and mushroom → 番茄蘑菇酱`、`Rice and black-eye beans → 米饭黑眼豆`、`Rice and pigeon peas → 米饭木豆`、`Rice and red kidney beans → 米饭红芸豆`、`Rice and split peas → 米饭分瓣豌豆`、`Pilau, egg and potato → 蛋马铃薯皮劳饭`、`Okra with tomatoes and onion → 秋葵番茄洋葱`、`Lentil and nut roast → 小扁豆坚果烤糕`、`Lentil and rice roast → 小扁豆米饭烤糕`、`Nut and rice roast → 坚果米饭烤糕`、`Nut and seed roast → 坚果籽粒烤糕`、`Nut and vegetable roast → 坚果蔬菜烤糕`、`Nut, mushroom and rice roast → 坚果蘑菇米饭烤糕`、`Curry, red kidney and mung bean, whole → 红芸豆绿豆咖喱，整粒` 等；而块内自由翻译或同表其他条目则用「与」（如 9015776 `Curry, pea and potato → 咖喱，豌豆与马铃薯` 对照 9015781 `Curry, potato and pea → 咖喱，马铃薯豌豆`；9015688 `Bhaji, potato and fenugreek leaves → 巴吉（bhaji），马铃薯与葫芦巴叶，家庭自制`；9015816 `Pie, lentil and cheese → 派，小扁豆与奶酪`；9015817 `小扁豆与马铃薯派`；同一行 9015217/9015218 的「混合坚果与葵花籽」用「与」而「坚果籽粒烤糕」不用）。
   - 受影响 50 行：9015021、9015022、9015200、9015201、9015215、9015216、9015217、9015218、9015219、9015220、9015221、9015397、9015670、9015672、9015673、9015674、9015675、9015676、9015677、9015679、9015695、9015741、9015750、9015781、9015784、9015787、9015796、9015797、9015798、9015799、9015800、9015801、9015818、9015819、9015824、9015825、9015829、9015844、9015845、9015855、9015856、9015857、9015858、9015859、9015860、9015861、9015862、9015876、9015881、9015882。
   - 已排除的同类形式：`weighed with X and Y` 9 行（如 9014229、9014348、9014360、9014363、9014366、9014379、9014385、9014387、9014397，以「连皮连籽 / 连皮连果心 / 连皮连核」正确表达并列，结构不同）；9014349/9014364「黑莓苹果」（复合食材名）、9015703/9015704「泡泡吱吱」（专名音译）为锁定词条且不宜加「与」。
   - 判断：译文与冻结表一致，按规则不得作为 S1/S2 上报；但同一术语层内「与 / 并置」并存确属体例不统一。建议在 B1 术语层审计中统一决策：若决定补「与」，需新建 `_terms_extra*.tsv` 覆盖相关词条、运行 `build_terminology.py` 并回填这 50 行（以及其他块命中的行）。

2. **Q1 / Q2 分级与「带拉丁括注是否须标 Q2 + note」的体例不统一**
   - 事实：Q2 79 行全部有 note；Q1 421 行中 42 行译文带拉丁原词括注却无 note，例如 9014259、9014849、9014895、9015025、9015190、9015279–9015282、9015625、9015627、9015628、9015646、9015659、9015684、9015721、9015727–9015730、9015746、9015796–9015805（10 行蛋奶派）、9015835、9015836、9015838、9015850、9015865–9015869、9016005；其中 9015839 为 Q1 却带 note（`Quorn`）。
   - 对照：大量同类「音译 / 保留原词」的行标为 Q2 并写 note，如 9015626（Tinda subji，note `tinda subji`）、9015620（Pakora，note `pakora`）、9015723（Coo-coo，note `coo-coo`）、9015806/9015807（Fu-fu，note `fufu`）、9015809（Khadhi）、9015511（Dal Dhokari）、9015528/9015529（Khichadi）、9015513（Dosa）、9015652/9015734（Moussaka）、9015885（Tabouleh）、9015795（Falafel）、9015878（Waldorf）、9015629（Saag）、9014220–9014223（Victoria）、9014386/9014387（Hass）、9016001/9016003/9016004/9016011（鱼名）；bhaji 41 行中「巴吉（bhaji）」31 行为 Q2 + note `bhaji`，而「蔬菜巴吉 / 秋葵巴吉 / 苦瓜巴吉 / 菜豆巴吉」为 Q1 无 note。
   - 判断：这更像分级口径问题（拉丁括注 / 保留原词是否一律视为 Q2 判据）而非单行误标；且块 003 等级分布（Q1 421 / Q2 79 / Q3 0）已被测试冻结。不建议逐行改级，是否统一口径及是否重定 Q2 数量由主代理裁决。

3. **`soft/easy peelers` 中 soft 未单独译出**（9014326、9014348）
   - 源文 `Citrus fruit, soft/easy peelers, flesh only` → 「柑橘，易剥皮品种，仅肉」/「…，连皮连籽称重」。`_terms_extra5.tsv` 有组合条目 `Citrus fruit, soft/easy peelers → 柑橘，易剥皮品种`，遮蔽了 `_terms_mod.tsv` 的 `soft/easy peelers → 易剥皮柑橘`。soft 与 easy 在此为并列同义描述（易剥皮），未译出「软」不造成营养/身份信息损失，置信度低，未上报。

4. **`Melon, Canteloupe-type` 3 行的头部词重复**（9014339、9014352、9014353：`甜瓜，罗马甜瓜型…`）
   - 与 Honeydew 同属「Melon, + 品种/类型」结构，若按 `Melon, Galia → 加利亚甜瓜` 移除头部，会得到「罗马甜瓜型，仅肉，整只称重」，因 Canteloupe-type 是类型描述而非独立品种名，读来较生硬，是否为遗留重复（应否保留头部「甜瓜」）不确定，未写入 findings。若主代理对 Honeydew 采纳去头部方案，建议一并决定这 3 行的处理。

5. **`Pilaf → 皮拉夫饭` 与 `Pilau → 皮劳饭`**（9015842、9015843 与 9015844–9015846）
   - 同一菜名（pilaf / pilau 为拼写变体）出现两种音译（皮拉夫 / 皮劳），分别跟随英文拼写；`head_word_divergences.tsv` 的 pilau 组已复核为头部词变体。属音译用字不统一（非错译），是否在术语层统一用字由主代理裁决。

6. **`Barcelona nuts → 巴塞罗那坚果`**（9014804、9014805）
   - Barcelona nuts 是榛子（hazelnut）的产地别名（本库营养值能量 2637 kJ、脂肪 64 g、钾 940 mg 与榛子 9014874 接近，属榛子型）；译文按字面音译「巴塞罗那坚果」，读者无法得知是榛子。因英文本身即以产地名命名、字面直译不算错误，列为不确定（低置信），未上报。

7. **`Curry, bhindi subji` 与同族 subji 命名**（9015625、9015626、9015627）
   - 9015627 已按 S3 上报（「咖喱，秋葵咖喱」重复）。9015625 `Tori ki subji → 丝瓜咖喱（tori ki subji）`、9015626 `Tinda subji → 印度圆瓜咖喱（tinda subji）` 无头部 Curry 冲突，但同样把 subji 译为「咖喱」；subji 实为蔬菜菜式。属术语层用词取舍，S3 以下，不另报。

8. **`weighed with top` 类表述的复核范围**（9014377）
   - 已按 S2 上报（蒂 vs 冠芽）。若主代理认为 `weighed with skin and top → 连皮与蒂称重` 的「蒂」在中文口语可泛指顶部，可降为 S3 或驳回；本报告依据菠萝「top = 叶冠（crown）」的植物学结构与英文用词维持 S2、medium。

## 七、局限

1. 本次为只读审计，未接触 CoFID 原始机构页面或 McCance & Widdowson 纸质版说明；语义依据来自公开词典/百科/食谱资料、项目内营养数据（`food_nutrients.csv`）与冻结术语文件，外部资料可能有个别条目表述差异。
2. 物种/食品名判定依赖公开来源与译者/审计者常识，对极冷门区域菜名（如孟买鸭鱼干、Barcelona nuts、tinda、dudhi 等）以「可解 + 有原词注释」为通过标准，未逐一到原产地语料核实。
3. 术语表本身仅审计了在本块实际触发的条目，未对 `data/terminology_food.tsv` 全部 2,042 条做整体重构审计（B1 类术语层问题如「and 省略」「green bean 双译名」仅在此范围内发现）。
4. 跨块一致性检查以块内触发词为线索做定向检索（如 green bean、avocado、melon、kofta、Nut cutlets、Rissoles 等），未对全部 6 块做系统性的逐词频率统计。
5. 长文档审计存在注意力衰减风险，已通过 5 批 × 100 行分段通读、机械匹配脚本与营养值复核缓解；但仍有少量细微措辞差异可能未纳入。
6. 所有修复建议（含术语层新增 `_terms_extra*.tsv`、`build_terminology.py`、回填、重定等级等）均未执行，需主代理确认后另行实施；本报告不构成对任何现有文件或 git 状态的修改。

## 参考来源（外部检索）

- Wikipedia, Kidney bean（「In Jamaica, they are referred to as red peas」）：https://en.wikipedia.org/wiki/Kidney_bean
- HubPages, What Is Taro Root? Cocoyam, Eddo, Dasheen（牙买加 coco / coco yam 即芋头）：https://discover.hubpages.com/food/What-Is-Taro-Otherwise-Known-as-Coco-Yam-Or-Cocoyam
- Cambridge Dictionary, dasheen（芋头，同义 taro）：https://dictionary.cambridge.org/dictionary/english-chinese-traditional/dasheen
- Wikipedia, Laverbread（laver 熬煮成 dark green pulp / soft purée-like product）：https://en.wikipedia.org/wiki/Laverbread
- 百度百科, 公爵夫人土豆（pommes duchesse；另见「公爵土豆」别称）：https://baike.baidu.com/item/%E5%85%AC%E7%88%B5%E5%A4%AB%E4%BA%BA%E5%9C%9F%E8%B1%86/2583741
- Serious Eats, Pommes Duchesse (Duchess Potatoes)：https://www.seriouseats.com/potato-recipes-for-dinner-7479982
