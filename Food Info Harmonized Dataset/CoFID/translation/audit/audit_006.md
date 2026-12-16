# CoFID 第 006 块翻译语义审计报告（audit_006）

## 1. 覆盖声明与结论摘要

- 覆盖声明：本次审计覆盖第 006 块全部 386 行（`chunks/foods_006.tsv` 与 `chunks/foods_006.zh.tsv`，food_id 9018551–9501173），**全量 386/386 行，非抽样**，逐行核对源文与译文（含 quality_grade、note）。
- 审计性质：只读审计。仅新建 `audit/findings_006.tsv` 与 `audit/audit_006.md` 两个文件；未改动任何现有文件；未执行任何 git 写操作；未运行会写文件的脚本（`check_terminology_compliance.py`、`check_cross_chunk.py`、`check_head_words.py`、`check_same_en.py`、`build_terminology.py`、`merge_translations.py`、`verify_reproducible.py` 等）。
- 结果：共 21 条 findings，涉及 21 行（占 386 行的 5.4%）；其中 **S1 2 条、S2 16 条、S3 3 条**；置信度 high 9 条、medium 11 条、low 1 条。其余 365 行未发现达到上报标准的问题。
- 分级口径：S1 = 影响食品身份或营养语义、必须修正；S2 = 措辞/一致性/术语层问题、建议修正；S3 = 外观性或可选项。置信度 high/medium/low。
- 主要问题集中在三类：（1）英式菜肴名/食材名的身份性误译（hot pot、carbonnade、dumplings、toad in the hole、flan case）；（2）锁定术语层自身缺陷或同词异译（crumble、currant buns、vindaloo、black bean sauce、meat spread、meat samosas、short pastry、Whopper），其中 3 个术语与块 001 A1 已上报问题同根（findings_001 F4/F5/F6），本块受波及行在此补齐；（3）少量格式类截断（stuffed with beef, rice and vegetables）。

## 2. 覆盖范围（100/100/100/86 四批）

四批 food_id 范围均已与 `chunks/MANIFEST.tsv` 核对（该行登记：`foods_006.tsv	386	9018551	9501173`，即 386 行，首行 9018551，末行 9501173，下一块自 9501174 之后起）。源文与译文的 food_id 逐行对齐（386/386），无缺行、无错位。

| 批次 | 源文件行号 | 译文 data 行号 | food_id 范围 | 行数 | 主题概述 | 本批 findings |
|---|---|---|---|---|---|---|
| 批 1 | 1–100 | 2–101 | 9018551–9019508 | 100 | 猪肉各部位（肩肉排、腹肉、前腿、里脊、肋排、肉末、猪脂肪）、培根/火腿/火腿肠、香肠与肉制品（肝香肠、黑布丁、brawn、罐头咸牛肉、faggots、haggis、午餐肉、肉酱、萨拉米）、烤肉串、外卖菜肴（tikka masala、咕噜肉、炒面、沙爹、春卷、炒牛柳）、康沃尔馅饼、猪肉派、香肠卷、砂锅、炖菜、咖喱、千层面、汉堡（含 Quarter Pounder、Big Mac、98-99% 牛肉汉堡）、培根、肉酱涂抹、穆萨卡、萨拉米零食 | 4（9019326、9019460、9019506、9019514） |
| 批 2 | 101–200 | 102–201 | 9019509–9019612 | 100 | 香肠、汉堡（Whopper、hamburger、cheeseburger、自制牛肉汉堡）、苏格兰蛋、chorizo/salami、烤肉店肉类、外卖炒菜/咖喱/焗饭、烤肉串配皮塔饼、热锅（hot pot）、千层面、意面、辣酱、砂锅、鸡肉菜肴（chasseur、fricassee、白汁、korma、vindaloo、炒鸡）、牛肉菜肴（bourguignonne、stroganoff、Wellington、carbonnade、beef olives、beef steak pudding、liver and bacon）、康沃尔馅饼、爱尔兰炖菜、goulash、穆萨卡、羊心砂锅、兰开夏 hotpot、kheema、kofta、samosas、rogan josh、vindaloo、野味、肉末菜 | 6（9019522、9019558、9019567、9019568、9019570、9019590） |
| 批 3 | 201–300 | 202–301 | 9019613–9111047 | 100 | 肉丸、炒面、烤肉串、砂锅、牧羊人派、千层面、牛排腰子派、腰子布丁、卷心菜叶/甜椒酿馅、toad in the hole、肚与洋葱、火鸡、wiener schnitzel、kofta、香肠卷、培根与香肠系列（含 reduced fat、premium、tendersweet）、鸡翼、chasseur、猪排、咕噜肉、排骨、牛尾、肚、鳟鱼、薯条（chips）、填料、面包与吐司、水果蛋糕、面包卷、水果派、currant buns、酥皮（wholemeal/shortcrust）、披萨与披萨底、早餐麦片、crumble、罐头海绵布丁、圣诞布丁、虾片、苹果派、tart bakewell、香蕉面包、bannock、饼干、brandy snaps、bread and butter pudding、面包布丁、胡萝卜蛋糕、Chelsea buns、樱桃蛋糕、玉米粉、巧克力蛋糕 | 6（9019632、9019635、9019636、9019643、9111009、9111020） |
| 批 4 | 301–386 | 302–387 | 9111048–9501173 | 86 | 酥皮（choux/shortcrust/flaky）、泡芙面包、圣诞布丁、椰丝蛋糕、crumble、蛋奶挞、燕麦巧克力饼干、闪电泡芙、夏娃布丁、flan case（pastry/sponge）、蛋奶派（flan）、燕麦方饼、水果蛋糕、水果派系列、姜饼、gulab jamun、hot cross buns、果酱挞、jellabi、猪油蛋糕、牛奶面包、肉馅饼、巧克力玛芬、麦麸玛芬、炒面、布丁女王、燕麦饼、pakora、咸煎饼、paratha、pinni、粥、岩石蛋糕、rum baba、司康、苏格兰煎饼、苏打面包、海绵蛋糕与海绵布丁、斑点迪克、草莓挞、板油布丁、瑞士卷、treacle tart、布朗尼、巧克力燕麦块、煮意面、华夫饼、威尔士饼、威尔士芝士蛋糕、全麦饼干、约克郡布丁、面包、卡仕达粉、煎饼、番茄酱 | 5（9111055、9111056、9111057、9111066、9111067） |
| 合计 | 1–386 | 2–387 | 9018551–9501173 | 386 | — | 21 |

各批边界行核对：批 1 首行 9018551、末行 9019508；批 2 首行 9019509、末行 9019612；批 3 首行 9019613、末行 9111047；批 4 首行 9111048、末行 9501173（386/386）。注：块内 food_id 并非连续整数（如 9019615 之后为 9019623，9019673 之后为 9050494；批 4 为 9111048–9111146 与 9501173），与 MANIFEST 的起止范围及 386 行计数一致。

## 3. 审计方法与只读脚本口径

1. **逐行通读**：分四批逐行对照 `chunks/foods_006.tsv`（无表头，两列，`csv.reader(fh, delimiter="\t")` 解析，food_id + 英文名）与 `chunks/foods_006.zh.tsv`（表头 `food_id / food_name_zh / quality_grade / note`），核对段序与段数、实词与修饰语（raw、grilled、fried、roasted、boiled、baked、stewed、frozen、canned、dried、reduced fat、whole/semi-skimmed/skimmed milk、lean、lean and fat、weighed with bone、reheated、homemade、retail、takeaway、toasted 等）、物种与部位、英式菜肴与食品读法（pudding、pie、pasty、tart、scone、gateau、sponge、treacle、biscuits、chips、curry、hotpot、crumble、flan、toad in the hole 等）、数字与符号、残留英语、质量级与 note。
2. **结构与一致性核对**：源文 386 行、译文 386 行，food_id 逐行对齐；译文表头正确；质量级 Q1 373 行、Q2 13 行、Q3 0 行；13 条 Q2 全部有非空 note；译文含拉丁字母的 45 行全部有 note（0 行无 note）；Q1 但带 note 的 46 行，其 note 均与保留的拉丁词（品牌、专名、音译/意译源词）对应，未发现 note 缺失、错配或不当。
3. **术语层只读重放**：按 `check_terminology_compliance.py` 的同一规则，在内存中只读重放 `data/terminology_food.tsv` 对块 006 的匹配（词表按 `en` 逗号段序列、最长优先、MAX_RUN=6、大小写不敏感；命中后要求对应中文串出现在该行译文中）。结果：命中检查 1071 次、命中不同术语 366 个、**违规 0 行**（即每一个被锁定的术语，其锁定中文均出现在相应译文内）。未命中任何锁定条目的片段共 32 个（Banana bread、Brandy snaps、Bread pudding、Chelsea buns、Choux buns、Eve's pudding、Hot cross buns、Jellabi、Milk bread、Pakoras、Pinni、Prawn crackers、Queen of Puddings、Rock cakes、Rum baba、Swiss roll、Tartlets、Treacle tart、bread and butter、fried with spring onions、half coated、lardy、made with beremeal、made with milk and water、made with semi skimmed milk、made with white flour、multigrain hoops、soda、spotted dick、with dried fruit、with jam or treacle、with topping），均已人工逐条核对译法（其中 Treacle tart→黑糖蜜挞 记入不确定项第 5 条）。未运行会写出 `data/terminology_violations.tsv` 的合规脚本。
4. **格式与数字自动检查**：扫描全部 386 行译文，检查 ASCII 逗号、ASCII 圆括号、ASCII 双引号、词内多余空格/首尾空格；核对源译中出现的全部数字与百分比。结果：无 ASCII 逗号/圆括号/双引号，无空格问题；全角括注 53 行（45 行为保留拉丁源词并带 note；8 行为纯中文释义括注、Q1 无 note：猪前腿（手部）4 行 9018601–9018604、黑布丁（血肠）2 行 9019113–9019114、博洛尼亚肉酱（含肉）2 行 9019475–9019476，属全角中文括注，不构成残留英语）；唯一 ASCII 撇号出现在 9111065 夏娃布丁（Eve's pudding），为保留源词括注（Q2，note 一致）；含数字的 5 行（9019490–9019492 为 98-99%；9019546、9019651 为 62-85%）数字全部与源文一致。
5. **修饰语启发式扫描**：以常见修饰语的源文-译文对照表对 386 行做存在性扫描（missing-modifier 启发式），共触发 6 行，逐条人工复核均为词面重叠导致的误报（如 whole milk→全脂牛奶、minced→绞碎、lean→瘦 等同义表达），未发现真正的修饰语缺失；否定词与连字符扫描未发现漏译/增译风险。
6. **语义事实核验**：对疑似误译或术语错误的行查询 `CoFID/food_nutrients.csv` 的每 100 g 原始数值（Water、Energy kcal/kJ、Protein、Total lipid (fat)、Carbohydrate、Total Sugars、Starch、Sodium 等）作为类别判据；对英式菜肴名与食材名参考通用词典/百科（剑桥词典、柯林斯/网易、iciba、有道、百度百科、维基百科等，见第 10 节）；同义/同类词频统计基于交付表 `foods_zh.csv`（审计时点 2,886 行快照），并参考 AUSNUT/USDA/Ciqual 同源术语表。
7. **既有清单比对**：通读 `DESIGN.md`、`DELIVERY_REPORT.md`、`REVIEW_LISTS.md`、`data/terminology_overrides.tsv`、`data/_context_dependent.tsv`、`data/cross_chunk_divergences.tsv`、`data/head_word_divergences.tsv`（102 组）及 `audit/audit_001.md`、`audit/findings_002.tsv`、`audit/audit_002.md`、`audit/audit_003.md`、`audit/findings_003.tsv`。对既有判定清单中已判为合理变体的组（burger、pudding、casserole、tarts、samosas、pastry 等）不重复上报；对块 001 A1 已上报、同样波及本块行的术语问题（F4 dumplings、F5 Crumble、F6 Currant buns），按本块受影响行以「术语表错误」S2 补齐并注明同根关系。未发现需要以 S1 挑战既有判定的条目。
8. **质量级与 note 复核**：13 条 Q2 的 note 均与释义需要相符（beremeal、brandy snap、Chelsea bun、choux bun、Eve's pudding、hot cross bun、jellabi、Queen of Puddings、pakora、pinni、rock cake、rum baba、spotted dick）；Q1 带 note 的 46 行 note 均对应保留源词；未发现应降级而未降级或 note 明显不当的行。音译菜名括注与降级口径的执行差异记入不确定项（第 6 条），不按行单列。

## 4. 发现统计

### 4.1 按严重度

| 严重度 | 条数 | food_id |
|---|---|---|
| S1 | 2 | 9019522、9019558 |
| S2 | 16 | 9019326、9019460、9019506、9019567、9019568、9019570、9019590、9019635、9019636、9111009、9111020、9111055、9111056、9111057、9111066、9111067 |
| S3 | 3 | 9019514、9019632、9019643 |
| 合计 | 21 | — |

### 4.2 按问题类型

| issue_type | 条数 | food_id |
|---|---|---|
| 误译 | 5 | 9019522、9019558、9019590、9111067、9019632 |
| 术语表错误 | 9 | 9019635、9019636、9111009、9111020、9111055、9111056、9111057、9111066、9019643 |
| 术语不一致 | 7 | 9019326、9019460、9019506、9019567、9019568、9019570、9019514 |
| 合计 | 21 | — |

### 4.3 按置信度

| 置信度 | 条数 | food_id |
|---|---|---|
| high | 9 | 9019558、9019326、9019506、9019567、9019568、9111020、9111055、9111056、9111057 |
| medium | 11 | 9019522、9019460、9019570、9019590、9019635、9019636、9111009、9111066、9111067、9019632、9019643 |
| low | 1 | 9019514 |

### 4.4 总览表

| # | food_id | 源文 | 现行译文 | issue_type | 严重度 | 置信度 | 建议核心修改 |
|---|---|---|---|---|---|---|---|
| 1 | 9019522 | Hot pot, lamb/beef with potatoes, retail, reheated | 火锅，羊肉/牛肉配马铃薯，零售，重新加热 | 误译 | S1 | medium | 术语 Hot pot→罐焖烧肉（hotpot）；译文「罐焖烧肉（hotpot），羊肉/牛肉配马铃薯，零售，重新加热」 |
| 2 | 9019558 | Carbonnade of Beef, homemade | 碳烤牛肉（carbonnade），家庭自制 | 误译 | S1 | high | 术语→啤酒炖牛肉（carbonnade）；译文「啤酒炖牛肉（carbonnade），家庭自制」 |
| 3 | 9019326 | Meat samosas, takeaway | 肉馅三角饺，外卖 | 术语不一致 | S2 | high | 术语 Meat samosas→肉馅咖喱角；译文「肉馅咖喱角，外卖」 |
| 4 | 9019460 | Stir-fry beef with green peppers and blackbean sauce, takeaway | 青椒黑豆酱炒牛肉，外卖 | 术语不一致 | S2 | medium | 术语→青椒豆豉酱炒牛肉；译文「青椒豆豉酱炒牛肉，外卖」 |
| 5 | 9019506 | Meat spread | 肉酱涂抹 | 术语不一致 | S2 | high | 术语 Meat spread→肉涂抹酱；译文「肉涂抹酱」 |
| 6 | 9019567 | Curry, chicken vindaloo, homemade | 咖喱，葡式辣鸡，家庭自制 | 术语不一致 | S2 | high | 术语 chicken vindaloo→鸡肉文达卢（vindaloo）；译文「咖喱，鸡肉文达卢（vindaloo），家庭自制」，note vindaloo |
| 7 | 9019568 | Curry, chicken vindaloo, reduced fat, homemade | 咖喱，葡式辣鸡，减脂，家庭自制 | 术语不一致 | S2 | high | 同上；译文「咖喱，鸡肉文达卢（vindaloo），减脂，家庭自制」，note vindaloo |
| 8 | 9019570 | Chicken, stir-fried with peppers in black bean sauce, homemade | 鸡肉，配辣椒黑豆酱炒制，家庭自制 | 术语不一致 | S2 | medium | 术语→配辣椒豆豉酱炒制；译文「鸡肉，配辣椒豆豉酱炒制，家庭自制」 |
| 9 | 9019590 | Stew, beef, with dumplings, homemade | 牛肉炖菜，配饺子，家庭自制 | 误译 | S2 | medium | 术语 with dumplings→配面团子（dumpling）；译文「牛肉炖菜，配面团子（dumpling），家庭自制」 |
| 10 | 9019635 | Toad in the hole, homemade | 洞中蟾蜍，家庭自制 | 术语表错误 | S2 | medium | 术语 Toad in the hole→面糊烤香肠（toad in the hole）；译文「面糊烤香肠（toad in the hole），家庭自制」，note toad in the hole（可定 Q2） |
| 11 | 9019636 | Toad in the hole, made with skimmed milk and reduced fat sausages, homemade | 洞中蟾蜍，用脱脂牛奶与减脂香肠制作，家庭自制 | 术语表错误 | S2 | medium | 同上；译文「面糊烤香肠（toad in the hole），用脱脂牛奶与减脂香肠制作，家庭自制」 |
| 12 | 9111009 | Currant buns, retail | 醋栗面包，零售 | 术语表错误 | S2 | medium | 术语 Currant buns→葡萄干小圆面包；译文「葡萄干小圆面包，零售」（与 9011948 一并修正） |
| 13 | 9111020 | Crumble, fruit, retail | 酥粒烤盘（crumble），水果，零售 | 术语表错误 | S2 | high | 术语 Crumble→酥粒甜点（crumble）；译文「酥粒甜点（crumble），水果，零售」；同步更新 terminology_overrides.tsv |
| 14 | 9111055 | Crumble, apple, homemade | 酥粒烤盘（crumble），苹果，家庭自制 | 术语表错误 | S2 | high | 同上；译文「酥粒甜点（crumble），苹果，家庭自制」 |
| 15 | 9111056 | Crumble, fruit, homemade | 酥粒烤盘（crumble），水果，家庭自制 | 术语表错误 | S2 | high | 同上；译文「酥粒甜点（crumble），水果，家庭自制」 |
| 16 | 9111057 | Crumble, with pie filling, homemade | 酥粒烤盘（crumble），含派馅，家庭自制 | 术语表错误 | S2 | high | 同上；译文「酥粒甜点（crumble），含派馅，家庭自制」 |
| 17 | 9111066 | Flan case, pastry, homemade | 蛋奶派皮，酥皮点心，家庭自制 | 术语表错误 | S2 | medium | 术语 Flan case→挞壳（flan case）；译文「酥皮挞壳，家庭自制」 |
| 18 | 9111067 | Flan case, sponge, homemade | 蛋奶派皮，海绵蛋糕，家庭自制 | 误译 | S2 | medium | 新增组合 Flan case, sponge→海绵蛋糕挞壳；译文「海绵蛋糕挞壳，家庭自制」 |
| 19 | 9019514 | Burger, Whopper, takeaway | 汉堡，华堡，外卖 | 术语不一致 | S3 | low | 术语 Whopper→皇堡（Whopper）；译文「汉堡，皇堡，外卖」（或保留华堡并注明） |
| 20 | 9019632 | Peppers, stuffed with beef, rice and vegetables, homemade | 甜椒，以牛肉为馅，米饭与蔬菜，家庭自制 | 误译 | S3 | medium | 新增组合 stuffed with beef, rice and vegetables→以牛肉、米饭与蔬菜为馅；译文「甜椒，以牛肉、米饭与蔬菜为馅，家庭自制」 |
| 21 | 9019643 | Sausage rolls, short pastry, homemade | 香肠卷，短酥皮，家庭自制 | 术语表错误 | S3 | medium | 术语 short pastry→酥皮（shortcrust）；译文「香肠卷，酥皮，家庭自制」 |

## 5. 发现明细

### 5.1 S1（影响食品身份/营养语义，必须修正）

#### 5.1.1 9019522　Hot pot, lamb/beef with potatoes, retail, reheated → 火锅，羊肉/牛肉配马铃薯，零售，重新加热

- 类型/严重度/置信度：误译 / S1 / medium。
- 问题：把英式 hotpot 当成中式「火锅」，食品身份改变（炖/烘的肉与马铃薯菜肴被读作涮煮火锅）。
- 证据：源文 Hot pot, lamb/beef with potatoes, retail, reheated 译「火锅，羊肉/牛肉配马铃薯，零售，重新加热」。英国 hotpot 是肉与马铃薯在带盖容器中慢炖或烘烤的菜肴（剑桥词典 hotpot 释为「罐焖（土豆）烧肉」，英文释义为 meat and potatoes cooked slowly in a covered dish in the oven）；营养值水分 74.4 g、能量 108 kcal、蛋白质 7.2 g、淀粉 9.6 g，与同块 9019601 Lancashire hotpot（译文「兰开夏炖锅（hotpot），家庭自制」，水分 77.2 g、119 kcal、淀粉 5.8 g）相近，印证为同类炖菜而非汤底涮锅。锁定条目 Hot pot→火锅（`_terms_extra8.tsv`）为错误根源，并与 9019601 的「炖锅（hotpot）」自相矛盾。
- 建议修改：术语改为 Hot pot→罐焖烧肉（hotpot）（或炖锅（hotpot））；本行改为「罐焖烧肉（hotpot），羊肉/牛肉配马铃薯，零售，重新加热」，并保留 note hotpot（现译文无 note，需补）。
- 说明：与 9019601 锁定短语 Lancashire hotpot→兰开夏炖锅（hotpot）对齐可消除块内冲突。

#### 5.1.2 9019558　Carbonnade of Beef, homemade → 碳烤牛肉（carbonnade），家庭自制

- 类型/严重度/置信度：误译 / S1 / high。
- 问题：把啤酒炖牛肉误作「碳烤牛肉」（疑由 carbon- 误读为炭烤），烹饪方式与食品身份均错。
- 证据：源文 Carbonnade of Beef, homemade 译「碳烤牛肉（carbonnade），家庭自制」。carbonnade（carbonnade flamande）是比利时及法国北部的洋葱啤酒炖牛肉，并非炭火烧烤（词典多译「啤酒炖牛肉」「啤酒洋葱炖牛肉」，百度百科有「啤酒炖肉」条目）。该行每 100 g 水分 72.6 g、能量 560 kJ、蛋白质 12.7 g、脂肪 6.5 g、碳水 5.2 g、淀粉 1.8 g，符合带汁炖牛肉而非干烤牛肉。锁定条目 Carbonnade of Beef→碳烤牛肉（carbonnade）（`_terms_extra8.tsv`）为错误根源。
- 建议修改：术语改为 Carbonnade of Beef→啤酒炖牛肉（carbonnade）（或洋葱啤酒炖牛肉（carbonnade））；本行改为「啤酒炖牛肉（carbonnade），家庭自制」，note 保留 carbonnade。

### 5.2 S2（措辞/一致性/术语层问题，建议修正）

#### 5.2.1 9019326　Meat samosas, takeaway → 肉馅三角饺，外卖

- 类型/严重度/置信度：术语不一致 / S2 / high。
- 问题：同一 samosas 概念在本块与项目内统一译「咖喱角」，唯本行作「三角饺」，「饺」易被读作水饺，且与同块羊肉咖喱角不平行。
- 证据：源文 Meat samosas, takeaway 译「肉馅三角饺，外卖」。同块 9019596、9019597 Samosas, lamb→「羊肉咖喱角」，块 005 的 9015305 Samosas, vegetable→「蔬菜咖喱角」；单词条目 Samosas→咖喱角（samosa）（`_terms_food.tsv`）亦为「咖喱角」；只有锁定组合条目 Meat samosas→肉馅三角饺（`_terms_extra8.tsv`）另作「三角饺」。营养值（脂肪 17.3 g、淀粉 16.8 g、能量 1136 kJ）与 9019596 羊肉咖喱角（脂肪 17.5 g、淀粉 20.8 g）同类，均为酥皮包馅炸/烤点心。
- 建议修改：术语改为 Meat samosas→肉馅咖喱角；本行改为「肉馅咖喱角，外卖」。

#### 5.2.2 9019460　Stir-fry beef with green peppers and blackbean sauce, takeaway → 青椒黑豆酱炒牛肉，外卖

- 类型/严重度/置信度：术语不一致 / S2 / medium。
- 问题：同块 black bean sauce 统一作「豆豉酱」，本行作「黑豆酱」，同词异译；且「豆豉酱」是发酵黑豆中式酱料的通行名称。
- 证据：源文 Stir-fry beef with green peppers and blackbean sauce, takeaway 译「青椒黑豆酱炒牛肉，外卖」。同块 9019672、9019673 Pork, spare ribs, in black bean sauce 译「豆豉酱」，锁定修饰条目 in black bean sauce→豆豉酱（`_terms_mod.tsv`）；本条根源为 extra8 条目 Stir-fry beef with green peppers and blackbean sauce→青椒黑豆酱炒牛肉（`_terms_extra8.tsv`）。另源文 blackbean 连写疑为 black bean 的拼写变体，译文对应无误。
- 建议修改：术语改为 Stir-fry beef with green peppers and blackbean sauce→青椒豆豉酱炒牛肉；本行改为「青椒豆豉酱炒牛肉，外卖」。

#### 5.2.3 9019506　Meat spread → 肉酱涂抹

- 类型/严重度/置信度：术语不一致 / S2 / high。
- 问题：项目内涂抹酱类产品统一作「X涂抹酱」，唯本行作「肉酱涂抹」，「涂抹」置于词尾作名词像动词短语，语序与其他涂抹酱产品不一致。
- 证据：源文 Meat spread 译「肉酱涂抹」；锁定条目 Meat spread→肉酱涂抹（`_terms_extra8.tsv`）。同类产品在项目中统一作「X涂抹酱」：Fat spread→脂肪涂抹酱、Cheese spread→奶酪涂抹酱、Tofu spread→豆腐涂抹酱、Chocolate spread→巧克力涂抹酱（交付表 `foods_zh.csv` 中「涂抹酱」13 行，AUSNUT 亦作 Spread→涂抹酱）；只有本行为「肉酱涂抹」。该行每 100 g 蛋白质 15.7 g、脂肪 13.4 g、碳水 2.3 g、能量 800 kJ，为可涂抹肉酱制品。
- 建议修改：术语改为 Meat spread→肉涂抹酱（或肉类涂抹酱）；本行改为「肉涂抹酱」。

#### 5.2.4 9019567　Curry, chicken vindaloo, homemade → 咖喱，葡式辣鸡，家庭自制

- 类型/严重度/置信度：术语不一致 / S2 / high。
- 问题：同一 vindaloo 在同一块内一处作「葡式辣鸡」、一处音译「文达卢（vindaloo）」并加注；「葡式辣鸡」丢掉了 vindaloo 这一菜名标识，且「葡式」并不准确（vindaloo 源自印度果阿，经葡萄牙影响，非葡式菜）。
- 证据：源文 Curry, chicken vindaloo, homemade 译「咖喱，葡式辣鸡，家庭自制」；同块 9019599 Curry, lamb vindaloo, homemade 译「咖喱，羊肉文达卢（vindaloo），家庭自制」（Q1，note vindaloo）。锁定条目 chicken vindaloo→葡式辣鸡（`_terms_food.tsv`）与 lamb vindaloo→羊肉文达卢（vindaloo）（`_terms_extra10.tsv`）互相冲突。该行营养（水分 62.7 g、蛋白质 18.5 g、脂肪 12.5 g、能量 192 kcal）与 9019599（水分 59.4 g、蛋白质 19.8 g、脂肪 12.9 g、199 kcal）同类。
- 建议修改：术语改为 chicken vindaloo→鸡肉文达卢（vindaloo）；本行改为「咖喱，鸡肉文达卢（vindaloo），家庭自制」，并对齐 9019599 加 note vindaloo。

#### 5.2.5 9019568　Curry, chicken vindaloo, reduced fat, homemade → 咖喱，葡式辣鸡，减脂，家庭自制

- 类型/严重度/置信度：术语不一致 / S2 / high。
- 问题：同 9019567，同词异译；「减脂」对应 reduced fat 无误。
- 证据：源文 Curry, chicken vindaloo, reduced fat, homemade 译「咖喱，葡式辣鸡，减脂，家庭自制」，与同块 9019599 的「羊肉文达卢（vindaloo）」同词异译；该行营养（蛋白质 19.6 g、脂肪 4.1 g、能量 121 kcal）符合减脂鸡肉咖喱；根源为锁定条目 chicken vindaloo→葡式辣鸡（`_terms_food.tsv`）。
- 建议修改：术语改为 chicken vindaloo→鸡肉文达卢（vindaloo）；本行改为「咖喱，鸡肉文达卢（vindaloo），减脂，家庭自制」，并加 note vindaloo。

#### 5.2.6 9019570　Chicken, stir-fried with peppers in black bean sauce, homemade → 鸡肉，配辣椒黑豆酱炒制，家庭自制

- 类型/严重度/置信度：术语不一致 / S2 / medium。
- 问题：同 9019460，「黑豆酱」与项目统一的「豆豉酱」不一致。
- 证据：源文 Chicken, stir-fried with peppers in black bean sauce, homemade 译「鸡肉，配辣椒黑豆酱炒制，家庭自制」；同块 9019672、9019673 Pork, spare ribs, in black bean sauce 译「豆豉酱」，锁定修饰条目 in black bean sauce→豆豉酱（`_terms_mod.tsv`）亦为「豆豉酱」；本条根源为 extra8 短语条目 stir-fried with peppers in black bean sauce→配辣椒黑豆酱炒制（`_terms_extra8.tsv`）。
- 建议修改：术语改为 stir-fried with peppers in black bean sauce→配辣椒豆豉酱炒制；本行改为「鸡肉，配辣椒豆豉酱炒制，家庭自制」。

#### 5.2.7 9019590　Stew, beef, with dumplings, homemade → 牛肉炖菜，配饺子，家庭自制

- 类型/严重度/置信度：误译 / S2 / medium。
- 问题：英国 CoFID 的 dumplings 是板油（suet）与面粉制成的面团子，与炖菜同煮、不包馅；「饺子」专指包馅水饺，食品身份不符，且可能误导过敏原/食材预期。
- 证据：源文 Stew, beef, with dumplings, homemade 译「牛肉炖菜，配饺子，家庭自制」。该行每 100 g 碳水 16.2 g、淀粉 14.4 g、能量 190 kcal，显著高于纯牛肉炖菜 9019550（碳水 4.8 g、淀粉 2.5 g、93 kcal），符合加入面团子后的营养构成。块 001 `findings_001.tsv` F4 已就 9011962 Dumplings, homemade 上报同一误译并点名本行受锁定条目 with dumplings→配饺子（`_terms_extra10.tsv`）影响；本行作为块 006 受影响行补齐。
- 建议修改：术语改为 with dumplings→配面团子（dumpling）（或配英式面团子）；本行改为「牛肉炖菜，配面团子（dumpling），家庭自制」，并加 note dumpling。

#### 5.2.8 9019635　Toad in the hole, homemade → 洞中蟾蜍，家庭自制

- 类型/严重度/置信度：术语表错误 / S2 / medium。
- 问题：锁定条目把英国菜 toad in the hole 直译为「洞中蟾蜍」，Q1 且无 note，字面不含任何食材信息，读者会误以为食材含蟾蜍；锁定条目本身为错误根源。
- 证据：源文 Toad in the hole, homemade 译「洞中蟾蜍，家庭自制」。toad in the hole 是香肠裹面糊烘烤的英国菜（词典译「裹面糊烤香肠」「面拖烤香肠」「面裹烤香肠」，释义为 sausages cooked in batter）。该行每 100 g 水分 47.3 g、能量 285 kcal（1190 kJ）、蛋白质 12 g、脂肪 17.9 g、碳水 20.2 g、淀粉 16.9 g，符合香肠面糊烘烤。锁定条目 Toad in the hole→洞中蟾蜍（`_terms_food.tsv`）为错误根源。
- 建议修改：术语改为 Toad in the hole→面糊烤香肠（toad in the hole）；本行改为「面糊烤香肠（toad in the hole），家庭自制」，加 note toad in the hole（可定 Q2）。

#### 5.2.9 9019636　Toad in the hole, made with skimmed milk and reduced fat sausages, homemade → 洞中蟾蜍，用脱脂牛奶与减脂香肠制作，家庭自制

- 类型/严重度/置信度：术语表错误 / S2 / medium。
- 问题：同 9019635；且本行后半已明示「减脂香肠」，前半仍作「洞中蟾蜍」并标 Q1 无 note，自相矛盾更明显。
- 证据：源文 Toad in the hole, made with skimmed milk and reduced fat sausages, homemade 译「洞中蟾蜍，用脱脂牛奶与减脂香肠制作，家庭自制」；营养（水分 59.8 g、蛋白质 13.6 g、脂肪 5.2 g、碳水 19.7 g、淀粉 15.9 g、能量 175 kcal）符合香肠面糊烘烤；同根锁定条目 Toad in the hole→洞中蟾蜍（`_terms_food.tsv`）。
- 建议修改：术语改为 Toad in the hole→面糊烤香肠（toad in the hole）；本行改为「面糊烤香肠（toad in the hole），用脱脂牛奶与减脂香肠制作，家庭自制」，加 note toad in the hole（可定 Q2）。

#### 5.2.10 9111009　Currant buns, retail → 醋栗面包，零售

- 类型/严重度/置信度：术语表错误 / S2 / medium。
- 问题：英国 currant buns 使用无核小葡萄干（dried currants），不是醋栗（gooseberry/茶藨子鲜果）；把食材译成「醋栗」属事实错误，锁定条目为错误根源。
- 证据：源文 Currant buns, retail 译「醋栗面包，零售」。剑桥词典 currant buns 译「葡萄干小圆面包」，指明含葡萄干而非醋栗；该行每 100 g 碳水 52.6 g、糖 16.0 g、淀粉 36.6 g、能量 1185 kJ，符合加葡萄干的甜圆面包。锁定短语 Currant buns→醋栗面包（`_terms_extra1.tsv`）为错误根源，与块 001 `findings_001.tsv` 已上报的 9011948（Currant buns, toasted）属同一术语问题，本行为块 006 波及行；块 002 追加的 Currants→无核小葡萄干（`findings_002.tsv`）亦同向。
- 建议修改：术语改为 Currant buns→葡萄干小圆面包；本行改为「葡萄干小圆面包，零售」，与 9011948 一并修正。

#### 5.2.11 9111020　Crumble, fruit, retail → 酥粒烤盘（crumble），水果，零售

- 类型/严重度/置信度：术语表错误 / S2 / high。
- 问题：锁定条目把甜点名 crumble 译成烘焙器具「烤盘」，译文「酥粒烤盘（crumble），水果，零售」不是食品名，食品身份错误；锁定表覆盖了 AUSNUT 旧译「水果酥」，改成了器具义。
- 证据：源文 Crumble, fruit, retail 译「酥粒烤盘（crumble），水果，零售」。crumble 是水果底铺面粉黄油酥粒烘烤的英式甜点（常见译名苹果酥粒、奶酥、水果酥粒），并非烤盘。锁定条目 Crumble→酥粒烤盘（crumble）（`_terms_food.tsv`；`terminology_overrides.tsv` 记录其覆盖 AUSNUT 旧译「水果酥」，reason 为 curated part _terms_food.tsv）为错误根源。块 001 `findings_001.tsv` F5 已就 9011994 上报同一术语错误并点名本行（9111020）受影响。
- 建议修改：术语改为 Crumble→酥粒甜点（crumble）（或酥粒烤果（crumble））；本行改为「酥粒甜点（crumble），水果，零售」；同步更新 `terminology_overrides.tsv` 与术语源文件（由维护者执行）。

#### 5.2.12 9111055　Crumble, apple, homemade → 酥粒烤盘（crumble），苹果，家庭自制

- 类型/严重度/置信度：术语表错误 / S2 / high。
- 问题与证据：同 9111020。源文 Crumble, apple, homemade 译「酥粒烤盘（crumble），苹果，家庭自制」；锁定条目 Crumble→酥粒烤盘（crumble）（`_terms_food.tsv`）把甜点名译成器具「烤盘」；块 001 F5 已点名本行受影响。常见译名为苹果酥粒、烤苹果奶酥。
- 建议修改：术语改为 Crumble→酥粒甜点（crumble）；本行改为「酥粒甜点（crumble），苹果，家庭自制」；同步更新 `terminology_overrides.tsv`。

#### 5.2.13 9111056　Crumble, fruit, homemade → 酥粒烤盘（crumble），水果，家庭自制

- 类型/严重度/置信度：术语表错误 / S2 / high。
- 问题与证据：同 9111020。源文 Crumble, fruit, homemade 译「酥粒烤盘（crumble），水果，家庭自制」；锁定条目 Crumble→酥粒烤盘（crumble）（`_terms_food.tsv`）为错误根源；块 001 F5 已点名本行受影响。
- 建议修改：术语改为 Crumble→酥粒甜点（crumble）；本行改为「酥粒甜点（crumble），水果，家庭自制」；同步更新 `terminology_overrides.tsv`。

#### 5.2.14 9111057　Crumble, with pie filling, homemade → 酥粒烤盘（crumble），含派馅，家庭自制

- 类型/严重度/置信度：术语表错误 / S2 / high。
- 问题与证据：同 9111020。源文 Crumble, with pie filling, homemade 译「酥粒烤盘（crumble），含派馅，家庭自制」；锁定条目 Crumble→酥粒烤盘（crumble）（`_terms_food.tsv`）把甜点名译成器具「烤盘」；块 001 F5 已点名本行受影响；其余段「含派馅」对应 with pie filling 无误。
- 建议修改：术语改为 Crumble→酥粒甜点（crumble）；本行改为「酥粒甜点（crumble），含派馅，家庭自制」；同步更新 `terminology_overrides.tsv`。

#### 5.2.15 9111066　Flan case, pastry, homemade → 蛋奶派皮，酥皮点心，家庭自制

- 类型/严重度/置信度：术语表错误 / S2 / medium。
- 问题：flan case 是盛放水果或馅料的壳体（挞壳/派壳），可由酥皮或海绵蛋糕制成；锁定条目译作「蛋奶派皮」，其中「蛋奶」并非 case 的含义，使读者以为壳体本身是蛋奶馅；且后半「酥皮点心」与之语义重复。
- 证据：源文 Flan case, pastry, homemade 译「蛋奶派皮，酥皮点心，家庭自制」。锁定条目 Flan case→蛋奶派皮（`_terms_food.tsv`）为错误根源。该行每 100 g 水分 4.5 g、脂肪 30.9 g、淀粉 47 g、能量 2205 kJ，证实为酥皮壳体而非蛋奶馅。
- 建议修改：术语改为 Flan case→挞壳（flan case）（或派壳）；本行改为「酥皮挞壳，家庭自制」（或「酥皮挞壳（flan case），家庭自制」）。
- 说明：置信度 medium；若术语层认为在锁定 Flan→蛋奶派（flan）体系下「蛋奶派皮」可接受，可降为风格建议（见不确定项第 7 条）。

#### 5.2.16 9111067　Flan case, sponge, homemade → 蛋奶派皮，海绵蛋糕，家庭自制

- 类型/严重度/置信度：误译 / S2 / medium。
- 问题：本行为海绵蛋糕底的挞壳，译文却以「蛋奶派皮」称之，与同行「海绵蛋糕」自相矛盾（「皮」对「蛋糕」），食品形态表述错误。
- 证据：源文 Flan case, sponge, homemade 译「蛋奶派皮，海绵蛋糕，家庭自制」。flan case 指盛放水果或馅料的壳体（柯林斯词典：flan 的底与边可由酥皮或海绵蛋糕制成），本行为海绵蛋糕底；营养值水分 31.8 g、脂肪 5.6 g、糖 34.6 g、淀粉 19.8 g、能量 1241 kJ，符合海绵蛋糕，对照酥皮壳体 9111066 脂肪 30.9 g、水分 4.5 g。
- 建议修改：新增组合条目 Flan case, sponge→海绵蛋糕挞壳（或海绵挞底），术语 Flan case 改挞壳（flan case）；本行改为「海绵蛋糕挞壳，家庭自制」。

### 5.3 S3（外观性/可选项）

#### 5.3.1 9019514　Burger, Whopper, takeaway → 汉堡，华堡，外卖

- 类型/严重度/置信度：术语不一致 / S3 / low。
- 问题：Whopper 在中国大陆汉堡王官方名为「皇堡」，「华堡」为香港、台湾译名；项目同类品牌均取大陆通行名，唯此条取港台译名。
- 证据：源文 Burger, Whopper, takeaway 译「汉堡，华堡，外卖」（Q1，note Whopper）。项目同类品牌（Big Mac→巨无霸、Quarter Pounder with cheese→足尊牛肉堡配奶酪）均取大陆通行名；百度百科「汉堡王中国」及中文维基「華堡」条目显示大陆官方名「皇堡」、港台作「華堡」。锁定条目 Whopper→华堡（`_terms_extra8.tsv`）与大陆简体语境不一致；因「华堡」亦为官方中文名、不造成语义误解，仅列 S3、置信度 low。
- 建议修改：术语改为 Whopper→皇堡（Whopper）；本行改为「汉堡，皇堡，外卖」（或保留「华堡」并在 note 注明 Whopper）。若项目定位为港台用语可维持现状。

#### 5.3.2 9019632　Peppers, stuffed with beef, rice and vegetables, homemade → 甜椒，以牛肉为馅，米饭与蔬菜，家庭自制

- 类型/严重度/置信度：误译 / S3 / medium。
- 问题：源文指甜椒的馅料含牛肉、米饭与蔬菜；译文受锁定短语 stuffed with beef→以牛肉为馅截断，逗号使「米饭与蔬菜」脱离馅料，易读作配菜；与同块 9019631 的平行结构不一致。
- 证据：源文 Peppers, stuffed with beef, rice and vegetables, homemade 译「甜椒，以牛肉为馅，米饭与蔬菜，家庭自制」。锁定短语 stuffed with beef→以牛肉为馅（`_terms_extra10.tsv`）导致截断。对照同块 9019631 Cabbage leaves, stuffed with lamb and rice→「卷心菜叶，以羊肉与米饭为馅，家庭自制」，结构不平行；两行营养相近（淀粉 6.5 g 对 6.4 g、碳水 9.2 g 对 8.3 g、能量 415 kJ 对 418 kJ），为同类酿馅菜肴。因馅料成分仍可推知，列 S3。
- 建议修改：增补组合条目 stuffed with beef, rice and vegetables→以牛肉、米饭与蔬菜为馅（或至少 stuffed with beef, rice→以牛肉与米饭为馅）；本行改为「甜椒，以牛肉、米饭与蔬菜为馅，家庭自制」。

#### 5.3.3 9019643　Sausage rolls, short pastry, homemade → 香肠卷，短酥皮，家庭自制

- 类型/严重度/置信度：术语表错误 / S3 / medium。
- 问题：short pastry 即 shortcrust pastry（油酥皮/酥皮），short 指酥松质地而非长短的「短」；「短酥皮」不是通行食品名，且项目对同一酥皮统一作「酥皮」，唯此行为「短酥皮」。
- 证据：源文 Sausage rolls, short pastry, homemade 译「香肠卷，短酥皮，家庭自制」，来自锁定条目 short pastry→短酥皮（`_terms_extra10.tsv`）。项目对 shortcrust 锁定为「酥皮」（shortcrust→酥皮，`_terms_mod.tsv`；Pastry, shortcrust→酥皮，`_terms_phrase.tsv`；见 9111017「酥皮，未烹制，家庭自制」、9111052「酥皮，熟的，家庭自制」），同块 9019468 Sausage roll, flaky pastry, ready-to-eat, retail 亦译「香肠卷，酥皮，即食，零售」；交付表 `foods_zh.csv` 中「短酥皮」仅此 1 行。因语义尚可推测为油酥皮，列 S3。
- 建议修改：术语改为 short pastry→酥皮（shortcrust）；本行改为「香肠卷，酥皮，家庭自制」。

## 6. 已排查并排除的疑点（不列为 findings，附理由）

1. **9019572 Corned beef hash, homemade →「咸牛肉薯泥，家庭自制」**：hash 在此指咸牛肉与马铃薯切碎同煎的菜肴（词典译「咸牛肉马铃薯泥」「牛肉马铃薯饼」等）；该行水分 68.7 g、能量 592 kJ、蛋白质 10.5 g、淀粉 10.4 g、碳水约 14 g 符合含马铃薯的杂切煎制菜；「薯泥」虽偏描述性，但未改变食品身份，排除。
2. **既有 head-word divergence 组（不重复上报）**：
   - burger 组：9019545「汉堡，奶酪汉堡」（锁定 cheeseburger→奶酪汉堡，override_uk）等，词序为项目既有判定，不重复上报；9019514 仅就品牌译名另列 S3。
   - pudding 组：9111022/9111051「布丁，圣诞」、9111037「布丁，黄油面包」、9111065「布丁，夏娃布丁（Eve's pudding）」、9111097「布丁，布丁女王（Queen of Puddings）」、9111124「布丁，板油」——均为既有 head-word 组，语义可辨，排除。
   - casserole 组：9019600「羊心砂锅」（锁定短语）、9019623「砂锅菜，兔肉」等，既有组，排除。
   - tart 组：9111028「挞，贝克韦尔（bakewell）」（带源词 note）与块 001 的 9011845「贝克韦尔挞，抹糖霜」均已接受（单数组合缺失仅记不确定项），排除。
   - samosas 组：9019596、9019597「羊肉咖喱角」与 9015305「蔬菜咖喱角」一致；9019326 仅因其偏离该组而列 S2（见 5.2.1）。
   - peppers 组：head 译「甜椒」已接受，不重复上报；9019632 仅就馅料截断列 S3。
   - pastry 组：9111048/9111049「酥皮点心，泡芙酥皮」与块 001 A1 排除项第 5 条同类，不重复上报。
3. **9019465 Curry, chicken, Thai green, takeaway and restaurant →「咖喱，鸡肉，泰式青咖喱，外卖与餐厅」**：源文「Curry, chicken, Thai green」本身语义重复（green 即 green curry），译文以「泰式青咖喱」补全可理解，信息无失真，排除。
4. **9019524 Spaghetti bolognese, retail, reheated, with spaghetti →「博洛尼亚肉酱意面，零售，重新加热，配意面」**：源文自身重复 spaghetti（菜名一部分 + 独立段 with spaghetti），译文照译保留重复，属源文冗余而非译文错误，排除。
5. **9019546 Burger, beef, 62-85%, beef, grilled →「牛肉汉堡，牛肉含量 62-85%，烧烤」**：源文重复出现「beef」且中间段仅有百分比，疑为源数据缺陷；译文合并重复段、保留数字并增补「含量」使语义通顺（对比同类的 9019651 亦保留 62-85%），处理合理，排除（不列「疑似源文缺陷」）。
6. **9019494 Pie, Cottage/Shepherd's, reheated →「茅屋/牧羊人派，重新加热」**：Cottage pie/Shepherd's pie 通译牧羊人派/农舍派，源文二名并列，译文以斜线并列保留，可辨，排除。
7. **9019131 Faggots in gravy, retail, reheated →「肉丸配肉汁（faggots），零售，重新加热」**：faggots 为英式肉丸/内脏肉丸，描述性译法加源词括注与 note faggots（Q1+note），忠实可辨，排除。
8. **9019319 Saveloy, unbattered, takeaway →「萨韦洛伊香肠，无面糊，外卖」**：saveloy 为腌制煮香肠，unbattered→无面糊对应准确，Q1+note saveloy，排除。
9. **9019304 Sweet and sour pork, battered, takeaway →「糖醋猪肉，裹面糊，外卖」**：battered→裹面糊准确（对比 9019319 的 unbattered→无面糊，句式一致），排除。
10. **9019113/9019114 Black pudding →「黑布丁（血肠）」**：中文括注「血肠」说明成分类别，避免误读为甜布丁，属有益中文括注（Q1 无 note 但无拉丁残留），排除。
11. **9111069/9111070 Flan →「蛋奶派（flan）」**：与块 003 A3 已排除的 Flan→蛋奶派（flan）一致（锁定条目带源词括注），仅 flan case（壳体）两行另列（见 5.2.15、5.2.16），排除。
12. **A1 的 brown flour 规则（brown flour→全麦面粉）**：经检索块 006 无 brown flour/brown 面粉相关行（9111135、9111146 为 Yorkshire pudding，9111136 为 Bread, brown, toasted 译「棕色面包，烤制」），不适用。
13. **其他核对通过项**：9019466/9019573 Cornish pasty→「康沃尔馅饼」（Q1+note Cornish pasty）；9019487/9019493 品牌汉堡→「足尊牛肉堡配奶酪」「巨无霸」（Q1+note）；9019480/9019587/9019593 Kheema→「印度肉末」（Q1+note kheema）；9019589 Beef steak pudding→「牛肉布丁（steak pudding）」；9019594/9019642 Kofta→「科夫塔肉丸」（Q1+note kofta）；9019630 Steak and kidney pudding→「牛排腰子布丁」；9111024–9111027 苹果派系列、9111073–9111078 水果派系列结构完整；9111135/9111146 约克郡布丁（脱脂/全脂牛奶）、9111141–9111143 煎饼系列奶类修饰语与源文一致。

## 7. 不确定项（未列为 findings，建议复核）

1. **9019577 Sauce, duck a l'orange →「酱汁，橙汁鸭」**：该行每 100 g 水分 86.8 g、能量 277 kJ、蛋白质 0.5 g、脂肪 3.7 g、碳水 7.1 g、淀粉 5.3 g、钠 399 mg，证实为酱汁而非鸭肉；锁定条目 Duck a l'orange→橙汁鸭（`_terms_food.tsv`）是菜名，导致「酱汁，橙汁鸭」易被读作「酱汁＋一道鸭菜」。因首段已译「酱汁」且「橙汁鸭」为锁定菜名，信息未严重失真，未按行上报；建议术语层评估是否改为「橙香鸭酱汁」「橙汁鸭风味酱汁」，或对该行作语境化改写。
2. **9019501 Bacon rashers, back, grilled crispy →「背部培根片，脆皮烧烤」**：锁定条目 grilled crispy→脆皮烧烤（`_terms_extra8.tsv`）。此处 back bacon 无皮，「脆皮」与「烧烤」搭配易被理解为带皮烤；实际语义为「烤至酥脆」。因系锁定修饰条目、语义大体可辨，未按行上报；建议术语层评估改为「烤至酥脆」「烤脆」。
3. **9019585/9019668「用瘦肉羊肉制作」「用瘦肉猪肉制作」vs 9019548/9019550「用瘦牛肉制作」**：锁定条目 made with lean lamb/pork→用瘦肉羊肉/用瘦肉猪肉制作（`_terms_extra10.tsv`）与 made with lean beef→用瘦牛肉制作（`_terms_mod.tsv`）结构不一致（「用瘦肉 X 制作」对「用瘦 X 制作」）。建议统一为「用瘦羊肉制作」「用瘦猪肉制作」（并同步术语表）；属全块性措辞统一，不逐行开 finding。
4. **9111028 Tart, bakewell →「挞，贝克韦尔（bakewell）」vs 9011845 Tarts, bakewell, iced →「贝克韦尔挞，抹糖霜」**：锁定表仅有复数组合 Tarts, bakewell→贝克韦尔挞，缺单数组合 Tart, bakewell，故单数行按段直译并加注源词（Q1，note bakewell），语义可辨。可选用统一：新增组合 Tart, bakewell→贝克韦尔挞 并把本行改为「贝克韦尔挞，家庭自制」（保留 note bakewell）。
5. **9111126 Treacle tart →「黑糖蜜挞」**：英式 treacle tart 传统上以 golden syrup（浅色糖蜜/金黄糖浆）制作，而「黑糖蜜」对应黑糖蜜（black treacle，味苦色深）；锁定条目 Treacle→黑糖蜜、Treacle, black→黑糖蜜（`_terms_food.tsv` / `_terms_phrase.tsv`），而 Treacle tart 未锁定为组合（属 32 个未命中片段之一），本行按单词条目组合为「黑糖蜜挞」。因受锁定条目支配，未按行上报；建议术语层复核 Treacle 的映射或为 Treacle tart 另设译名（如「糖蜜挞」「金黄糖浆挞」）。
6. **质量级/括注口径**：Q1 且无 note 的音译/意译菜名 9019296「咖喱，鸡肉蒂卡马萨拉」（tikka masala）、9019449「咖喱，鸡肉巴尔蒂」（balti）、9019540「咖喱，坦都里鸡」（tandoori）、9019565「咖喱，鸡肉科尔马」（korma）未括注源词；而 9019595「罗根乔什（rogan josh）」、9019599「羊肉文达卢（vindaloo）」、9019551「俄式牛肉（stroganoff）」等同类行括注源词并加 note。是否要求全部音译/意译菜名括注源词或降级为 Q2，属降级口径问题；与 A1/A3 做法一致，不逐行上报，建议块级统一。
7. **9111066/9111067（Flan case）**：置信度 medium。若术语层维持 Flan→蛋奶派（flan）并认为「蛋奶派皮」可接受，则 9111066 可降为风格建议、9111067 仍存在「皮」与「海绵蛋糕」的矛盾（建议至少改为「海绵蛋糕挞底」）。
8. **9019514（Whopper→华堡）**：置信度 low，S3。若项目定位包含港台用语或尊重锁定品牌译名，可维持现状，仅在 note 保留 Whopper。
9. **9019635/9019636（Toad in the hole）**：置信度 medium。若术语层暂不改名，另一可行路径是保留字面名「洞中蟾蜍」但降为 Q2 并加 note toad in the hole 说明为香肠裹面糊烘烤菜肴；本报告推荐直接修改术语。

## 8. 局限性与未执行事项

1. **只读限制**：本次未运行任何会写入仓库的脚本，包括 `check_terminology_compliance.py`（写 `data/terminology_violations.tsv`）、`check_cross_chunk.py`、`check_head_words.py`、`check_same_en.py`、`build_terminology.py`、`merge_translations.py`、`verify_reproducible.py` 等；术语合规性通过只读内存复刻（仅块 006）核验。
2. **未运行 `audit/check_audit_coverage.py`**：审计进行时其他块报告尚未全部就绪；改用等效只读校验核对 `audit/findings_006.tsv`：表头精确为 8 列、无 BOM、无 CRLF、22 行（表头 + 21 条）、8 列齐整、food_id 均在块 006 且存在于 `foods_zh.csv`、源文/译文两字段与 `chunks/foods_006.tsv`/`chunks/foods_006.zh.tsv` 逐字一致、issue_type/severity/confidence 均为允许枚举、(food_id, issue_type) 无重复、S1/S2 的 suggested_fix 非空、evidence 均同时引用英文源文与中文译文原文。校验结果：0 个问题。
3. **词典/百科为通用参考**：所引剑桥、柯林斯/网易、iciba、有道、百度百科、维基百科等为通用释义与译名参考，不是 CoFID 官方文件；营养判据来自 `CoFID/food_nutrients.csv` 原始每 100 g 数值，仅用于类别一致性佐证。
4. **词频统计时点**：`foods_zh.csv`（2,886 行）与 `data/terminology_food.tsv`（2,042 条）为审计时点快照，修复后关键词计数可能变化。
5. **启发式检查边界**：修饰语存在性扫描、否定词/连字符扫描为启发式，已对全部触发项人工复核，但无法保证穷尽隐式修饰语；跨块同词一致性以关键词统计为辅、以人工审阅为主。
6. **质量级评估范围**：未对 Q2 13 行的降级必要性逐条提出异议，也未对 Q1 373 行重新打分（口径问题见第 7 节第 6 条）。
7. **同根问题跨块引用**：本块对 A1 findings_001 F4（dumplings）、F5（Crumble）、F6（Currant buns）仅补齐块 006 受影响行；修复时需与相应跨块术语一并处理。

## 9. 只读声明

本次审计仅新建 `audit/findings_006.tsv` 与 `audit/audit_006.md` 两个文件，均在 `Food Info Harmonized Dataset/CoFID/translation/audit/` 目录下；未修改、删除或移动任何既有文件；未执行 git add/commit/checkout/reset/stash 等任何 git 写操作；未运行写入 `data/`、`chunks/` 或其他目录的脚本。`findings_006.tsv` 使用 Python `csv` 模块以 `encoding="utf-8"`、`newline=""`、`delimiter="\t"`、`lineterminator="\n"` 写出（无 BOM、无 CRLF）；读取数据均用 `utf-8-sig`。

## 10. 参考来源（网页词典/百科）

- 剑桥词典 hotpot（罐焖（土豆）烧肉）：https://dictionary.cambridge.org/zhs/%E8%AF%8D%E5%85%B8/%E8%8B%B1%E8%AF%AD-%E6%B1%89%E8%AF%AD-%E7%AE%80%E4%BD%93/hotpot
- dict.cn HOTPOT：https://dict.cn/HOTPOT
- iciba「炖牛肉」（carbonnade）：https://www.iciba.com/word?w=%E7%82%96%E7%89%9B%E8%82%89
- 百度百科「啤酒炖肉」：https://baike.baidu.com/item/%E5%95%A4%E9%85%92%E7%82%96%E8%82%89/210670
- 抓鸟词典 carbonnade：https://dict.zhuaniao.com/en/carbonnade/
- Bing 词典 toad-in-the-hole：https://cn.bing.com/dict/toad-in-the-hole
- iciba toad-in-the-hole：https://www.iciba.com/word?w=toad-in-the-hole
- WordReference toad：https://www.wordreference.com/enzh/toad
- 蛋蛋词典 flan：https://m.dancihu.com/yinghan/f/flan157210.htm
- 百度百科 flan：https://baike.baidu.com/item/flan/51024318
- 网易有道/柯林斯 flan：http://dict.so.163.com/w/eng/flan/?spc=flan
- 有道词典 flans：http://dict.youdao.com/w/flans
- 有道词典「豆豉酱」：https://dict.youdao.com/m/%E8%B1%86%E8%B1%89%E9%85%B1/online.html
- 新都教育英汉 black bean sauce：http://ec.newdu.com/h112094.html
- weblio black bean sauce：https://ejje.weblio.jp/content/black+bean+sauce
- WordReference hash：https://www.wordreference.com/enzh/hash
- 有道词典 corned beef hash：https://dict.youdao.com/w/corned+beef+hash/
- 百度百科「汉堡王中国」（Whopper 皇堡）：https://baike.baidu.com/item/%E6%B1%89%E5%A0%A1%E7%8E%8B%E4%B8%AD%E5%9B%BD/68411835
- 中文维基百科「華堡」：https://zh.wikipedia.org/zh-hans/%E8%8F%AF%E5%A0%A1

说明：currant buns（剑桥词典译「葡萄干小圆面包」）、crumble 甜点释义、short pastry/shortcrust、samosas、stuffed peppers 等仅作通用词典释义参考，未逐一附链接；核心证据以 CoFID 自带营养数据与锁定术语表源文件为准。
