# 块 002 语义审计报告（audit-002）

## 一、覆盖声明

**全量 500/500 行，非抽样。** 源块 `chunks/foods_002.tsv`（500 行，无表头）与译文块 `chunks/foods_002.zh.tsv`（表头 + 500 行）逐行对照阅读，全部 500 行均经人工逐行判读。

| 批次 | 源块行号 | food_id 范围 |
| --- | --- | --- |
| 批次 1 | 1–100 | 20009532 – 20010089 |
| 批次 2 | 101–200 | 20010099 – 20011114 |
| 批次 3 | 201–300 | 20011115 – 20012039 |
| 批次 4 | 301–400 | 20012040 – 20012807 |
| 批次 5 | 401–500 | 20012810 – 20013148 |

行数与 `chunks/MANIFEST.tsv` 的块 002 = 500 行一致；Q1 314 / Q2 186 / Q3 0 与 `DELIVERY_REPORT.md` §4.1 记录一致。

## 二、检查方法

1. **逐行语义判读**（主方法）：按每 100 行一批，把 `food_id / 法语原名 / 中文译名 / quality_grade / note` 并排打印后逐条阅读，按 AUDIT_PLAN §三 的 8 项清单逐条核对（语义、修饰语完整性、物种与部位、术语一致性、数字与符号、残留法语、标点格式、质量级与 note）。
2. **脚本辅助复核**（仅作兜底，不替代人工判读）：
   - 译名中残留拉丁字母扫描 → 9 行，全部为合规保留（T85/T130 面粉型号、拉丁学名、mg 单位、IGP、品种名、Ktipiti）。
   - 标点格式扫描（半角逗号 / ASCII 引号 / 括号配对 / 半角括号 / 多余空格）→ `food_name_zh` 零命中；`note` 字段 1 行命中（20011214）。
   - 数字一致性比对（法语与中文的数字序列逐行相等）→ 500/500 全等，零差异。
   - 术语表锁定值覆盖扫描（`data/terminology_food.tsv` 逐条回查）→ 剔除颜色词、冠词、子串等假阳性后，真实冲突 2 类 3 行。
   - 修饰语完整性扫描（cru/cuit/sans peau/égoutté/appertisé/allégé/enrichi/surgelé/préemballé/sans sel/sans gluten/sans noyau/réfrigéré/élevage/sauvage/pasteurisé 等 30 组关键修饰语）→ 唯一命中 20011073 为假阳性（`allégé en sucres` 为减糖非减脂）。
   - 全库横向比对（`foods_zh.csv` 3,442 行）：用于判定块内分歧是否属全库性漂移。
3. **外部核实**：对 5 个拿不准的法语词做了 WebSearch（`sel ignigène`、`crème de camembert`、`spécialité fromagère fondante`、`chérimole`、`Dattier` 葡萄品种），依据来源写入对应条目的 `evidence`。

## 三、计数表

### 按 severity

| severity | 条数 |
| --- | --- |
| S1 | 1 |
| S2 | 7 |
| S3 | 9 |
| 合计 | 17 |

### 按 issue_type

| issue_type | S1 | S2 | S3 | 合计 |
| --- | --- | --- | --- | --- |
| 误译 | 0 | 3 | 4 | 7 |
| 术语不一致 | 0 | 3 | 0 | 3 |
| note 不当 | 0 | 0 | 4 | 4 |
| 漏译 | 1 | 0 | 0 | 1 |
| 物种部位错配 | 0 | 1 | 0 | 1 |
| 标点格式 | 0 | 0 | 1 | 1 |
| 增译 / 修饰语缺失 / 数字符号错误 / 残留法语 / 质量级不当 / 疑似源文缺陷 / 术语表错误 | 0 | 0 | 0 | 0 |

### 按 confidence

| confidence | 条数 |
| --- | --- |
| high | 6 |
| medium | 8 |
| low | 3 |

## 四、详细发现

### S1（1 条）

**1. 20010033 `Crevette bouquet, sauvage, cuite` → 野生虾，熟制（漏译，medium）**

法语 `crevette bouquet` 是明确的虾种限定（Palaemon serratus，长臂虾/褐虾，法语零售通用名），不是可省略的修饰语。译文完全丢弃 `bouquet`，note 自承「bouquet（虾的品种，未译）」。结果是本行与 20010100 `Crevette sauvage, cuite → 野生虾，熟制` 中文名逐字相同。

`REVIEW_LISTS.md` 第 2 节把这两行列为「A 术语碰撞 / 可保留 / different wording, same concept」。**该既有判定有误**：两个法语名的差异恰恰是一个物种限定词，不是措辞变体，属两种不同食物。按 AUDIT_PLAN §5.3「若认为既有判定有误，须按 S1 上报」处理。建议译作「褐虾（长臂虾），野生，熟制」。

### S2（7 条）

**2–3. 20009610 / 20009681（术语不一致，high）**

`blé dur` 在术语表中锁定为「硬粒小麦」。全库含 `blé dur` 的 8 行中 6 行（20009060/20009080/20009081/20009082/20051510/20051511）译作「硬粒小麦」，仅本块这两行译作「硬质小麦」。「硬粒小麦」是 Triticum durum 的中文标准名，「硬质小麦」不是。建议改为「硬粒小麦粗粒粉」「库斯库斯籽（预煮硬粒小麦粗粒粉）」。

**4. 20011109 `Sauce vinaigrette allégée en matière grasse (25 à 50% d'huile), préemballée` → 油醋汁，低脂（含油25%至50%），预包装食品（术语不一致，high）**

术语表锁定 `allégée en matière grasse`→减脂。全库含该短语且属「减脂/低脂」语义的 20 行中 19 行用「减脂」，仅 20011109 与 20011198 用「低脂」；本块内另有 10 行（20012004/20012035/20012069/20012305/20012342/20012705/20012721/20012741/20012760/20012813）一律用「减脂」。

**这是既有分歧清单的漏检项**：`data/cross_chunk_divergences.tsv` 只收录了 20011198，因为本行的该片段后接括号百分比，逗号切分脚本未能切出纯片段 `allégée en matière grasse`，故未进入分歧统计。20011198 已在既有清单中并被判为「合理变体」，本报告不重复上报，仅在此说明其与本行同源。

**5. 20012311 `Crème de camembert` → 卡芒贝尔奶酪霜（误译，medium）**

`crème de camembert` 指卡芒贝尔奶酪（去皮）与奶油共同融化制成的可涂抹奶酪制品，不是甜点裱花用的「奶酪霜」（cream cheese frosting）。依据：italki 法语问答「du fromage de camembert fondu avec de la crème (sans la croûte)」、Open Food Facts 法国在售产品「Crème de fromage au Camembert」（成分：camembert 50% + 水 + 黄油 + 奶粉 + 熔融盐）。术语表亦锁定 `Crème`→奶油，译文改用「霜」偏离锁定值。建议「卡芒贝尔奶油奶酪（可涂抹）」。

**6. 20012355 `Spécialité fromagère fondante au fromage blanc et aux noix` → 再制奶酪特色食品，白奶酪和核桃（误译，low）**

法语 `fondante`（易融的）与 `fondue`（融化的/再制的）是两个不同词。本块 20012325 Cancoillotte 的「spécialité fromagère fondue」译作「再制奶酪特色食品」正确，本行照搬同一译法属推断而非翻译，丢失 `fondante` 这一质地属性。未检索到可确证的中文法规对应词，故置信度 low，建议主代理裁决：或改「易融奶酪特色食品」，或维持现译并补 note。

**7. 20013044 `Raisin blanc, à gros grain (type Italia ou Dattier), cru` → 白葡萄，大粒（意大利型或椰枣型），生的（误译，low）**

`Dattier` 是葡萄品种名（Dattier de Beyrouth，同义名 Afus Ali / Rosaki / Regina / Bolgar），UC Davis National Grape Registry 与 VIVC 均登记为鲜食白葡萄品种，与椰枣（datte）无实物关系。译作「椰枣型」会让中文读者误读为椰枣；且同一括号内 `Italia` 采取音译「意大利型」，两种品种名处理方式不一致。中文未见 Dattier 通行译名，置信度 low。

**8. 20013056 `Anone ou chérimole, chair sans peau, crue` → 番荔枝或糖苹果，果肉去皮，生的（物种部位错配，medium）**

`chérimole` = chérimoya（Annona cherimola），中文通行名「秘鲁番荔枝」；中文「糖苹果」是 sugar apple / sweetsop（Annona squamosa）的译名，与「番荔枝」同指 A. squamosa。译文使 `anone` 与 `chérimole` 两个来源名都落到同一物种上，物种区分丢失。依据：fruitlore.com「Sugar Apple vs Cherimoya」逐项对比、agrifood.life「秘鲁番荔枝（Cherimoya，学名 Annona cherimola）」。

因 Ciqual 原文以 `ou` 并列、且法语 `anone` 本身可泛指番荔枝属果实，源文是否要求区分物种存疑，故定为 S2 而非 S1。

### S3（9 条）

**9–11. 20011017 / 20011058 / 20011096（误译，medium）**

`(marin, ignigène ou gemme)` → （海盐、火成盐或矿盐）。法语 `sel ignigène` 指泵取地下卤水、经加热蒸发再精制所得的盐（educalingo 法语词典 ignigène 释义：「sel obtenu par évaporation, sous l'action de la chaleur, d'une saumure extraite par pompage」）。「火成盐」是 ignigène（ignis＋gène）的字面直译，不是中文盐类通用名；GB/T 5461 食用盐分类中对应的是「井矿盐」。另 `sel gemme` 通行译名为「岩盐/石盐」，现译「矿盐」偏宽。因该词位于括号内的盐源枚举、不改变营养语义，且字面直译仍可传达「加热制得」，故列 S3。20011096 的数值 25 mg/100 g 与符号保留均正确。

**12. 20009614 note 不当（high）**

note 写「Polenta、semoule；polenta无锁定词条」，但最终冻结的 `data/terminology_food.tsv` 第 463 行确有 `polenta→玉米糊`（cereal，_terms_extra2.tsv）。note 的「无锁定词条」陈述与术语表现状不符（应为翻译当时术语层尚未收录、现已回填）。

**13. 20010000 note 不当（medium）**

note 写「Bigorneau（海螺类，无通用中文名）」，但译文已给出通用中文名「滨螺」，且术语表第 159 行已锁定 `bigorneau→滨螺`。note 与译文自相矛盾，且无原文保留，Q2 的降级理由不成立。

**14. 20010012 note 不当（medium）**

note 写「Langoustine（海螯虾，无通用中文名）」，但「海螯虾」是 langoustine（Nephrops norvegicus）的通用中文名且已锁定于术语表第 371 行。同上，note 声称无通用中文名却已译出。

**15. 20011214 标点格式（high）**

note 字段值为 `"原文含转义双引号""""crème de soja""""，按意图翻译"`：整条 note 首尾被 ASCII 双引号包裹、内部出现连续 4 个双引号，既非源文转义原貌也难以阅读。译文本身未残留 ASCII 引号（合规），问题仅在 note 字段。

**16. 20011210 `Sauce pesto rosso, préemballée` → 红青酱，预包装食品（误译，low）**

`pesto rosso` 是以番茄/干番茄为基料的红青酱；中文「青酱」特指罗勒青酱，「红青酱」字面自相矛盾。note 已注明「红香蒜酱」，译文可懂，故列 S3。

**17. 20013121 note 不当（medium）**

note 写「Granny Smith（苹果品种，无通用中文名）」，但译文已给出通行中文名「澳洲青苹」。同块 20013086 `Pomme Golden`→金冠苹果、20013085 `Pomme Canada`→加拿大苹果 均按品种名直译且标 Q1，处理不一致。本行保留原文 Granny Smith 作括注属合规，但「无通用中文名」的陈述不成立。

## 五、已排除的疑点及理由

以下条目经核查后判定**不算问题**，不列入 findings：

| # | 条目 | 排除理由 |
| --- | --- | --- |
| 1 | 20011017/20011058/20011096 的 `sel gemme`→矿盐 | GB/T 5461 食用盐分类中「井矿盐」为一大类，「矿盐」虽偏宽但不构成错译，已在 S3 条目中一并提示 |
| 2 | 20009681/20009683/20009685/20009686 的 `graine de couscous`→库斯库斯籽 | 「籽」用词略生硬（谷粒更自然），但术语表锁定 `Graine`→籽/种子，译文遵循锁定值；全库 4 行一致，无漂移。属风格偏好，不报 |
| 3 | 20010003/20010004 `corail`→贝黄 | corail 是扇贝的生殖腺（橙黄色部分），「贝黄」为通行中文名，正确 |
| 4 | 20010019/20010020 `Bulot ou buccin`→峨螺或蛾螺 | 术语表锁定 buccin→峨螺；bulot（普通蛾螺）与 buccin 确为两种不同螺，译法正确 |
| 5 | 20010034 `Coque`→鸟蛤 | 法语 coque 在贝类语境指鸟蛤（cockle），非「带壳」；术语表 `coque`→带壳 是通用义项，此处按语境正确取义 |
| 6 | 20010035/20010036 `Huître creuse`/`plate`→凹形牡蛎/扁平牡蛎 | 分别为太平洋牡蛎与欧洲扁牡蛎，学名对应正确 |
| 7 | 20010042 `beurre persillé`→欧芹黄油酱 | persillé 本义为「带欧芹（蒜）碎的」，译文完整；「酱」为中文可读性增补，不算增译 |
| 8 | 20010061 `Crevette blanche ou crevette tropicale (rose)`→白虾或热带虾（粉红） | 括号内为品种/色泽注释，保留正确 |
| 9 | 20010086/20010088 `réfrigérées`→冷藏 | surgelé→冷冻、réfrigéré→冷藏，区分正确 |
| 10 | 20011017 等 3 行 `ignigène` 之外的盐源枚举 | 海盐/矿盐对应正确，见上 |
| 11 | 20011021 `Moutarde à l'ancienne`→古法芥末（粗粒） | 「古法」为 à l'ancienne 的通行译法，括注粗粒属可接受的补充说明 |
| 12 | 20011043 `Tapenade`→塔帕纳德橄榄酱 | 专名音译 + 类别说明，符合专名规则 |
| 13 | 20011049 `Paprika`→红甜椒粉 | paprika 为红甜椒（辣椒）粉，「红甜椒粉」比「辣椒粉」更准确 |
| 14 | 20011051 `Sauce tartare`→塔塔酱 | 通行中文名 |
| 15 | 20011082 `Fleur de sel`→盐花 | fleur de sel 的通行中文名即为「盐花/盐之花」 |
| 16 | 20011102 `Sauce béarnaise`→班尼士酱 | 通行音译名（贝阿恩酱/班尼士酱） |
| 17 | 20011143 `fond de veau`→小牛肉高汤 | fond 与 bouillon 在法餐中略有区别（fond 为酱汁基底高汤），译「高汤」可接受 |
| 18 | 20011194 `Sauce nuoc mâm ou sauce au poisson`→鱼露 | 两个法语名指向同一物，合并为「鱼露」正确 |
| 19 | 20011214 `type "crème de soja"`→豆浆奶油式 | 「crème de soja」是豆基奶油替代品，「豆浆奶油」为可接受的近似；无锁定词条，未发现更通行译名。译名本身未残留 ASCII 引号 |
| 20 | 20011222 `Ktipiti` 保留原文 | 希腊特色菜，无通用中文名，保留原文 + Q2 + note，完全符合专名规则 |
| 21 | 20012113 `Gruyère IGP France`→格鲁耶尔奶酪，法国IGP | IGP 为欧盟官方地理标志缩写，note 已给出中文释义「地理标志保护」，保留缩写属专名合规 |
| 22 | 20012051 `Mont d'or ou vacherin du Haut-Doubs (produit en France) ou vacherin-Mont d'Or (produit en Suisse)` 三个长专名 | 三个专名与两个产地括注全部完整保留，无压缩 |
| 23 | 20012054 `Spécialité fromagère non affinée en coque`→带壳 | 奶酪语境下「en coque」指带天然外皮/外壳，术语表锁定 coque→带壳，遵循锁定值 |
| 24 | 20012066 `Feta, au lait de brebis 70% minimum et lait de chèvre 30% maximum` | 两个百分比与 minimum/maximum 语义（至少/至多）均正确保留 |
| 25 | 20012100 `pâte pressée cuite`→压榨熟制 | 术语表锁定 `pâte pressée`→压榨；cuite 在奶酪语境指凝乳经加热，属正确直译 |
| 26 | 20012747/20012758/20012760/20012771/20012773 `tomme ou tome` 合并为「通姆」 | 两个拼写变体同义，note 已记录合并，符合既有决策 |
| 27 | 20012803/20012805/20012832/20012833/20012834 `crottin`→羊粪形 | crottin 本义即山羊粪，因奶酪外形得名；中文「羊粪奶酪」为既有译名。虽字面观感不佳但语义准确，非误译 |
| 28 | 20012820 `Fromage de chèvre à pâte molle et croûte fleurie (type camembert, cabécou)`→奶酪，软质花皮（…），山羊奶制 | 头部词「Fromage de chèvre」被后置为「山羊奶制」，语序调整但语义完整保留 |
| 29 | 20013020 `Groseille à maquereau`→鹅莓 | 醋栗的一种（gooseberry），正确按物种取义，未机械套用 `groseille`→醋栗 |
| 30 | 20013040 `Pomelo (dit Pamplemousse)`→西柚（又称柚子） | 术语表分别锁定 pamplemousse→西柚、pomelo→柚子；源文指明 pomelo 别称 Pamplemousse，译文语序调整为「西柚（又称柚子）」，物种指向正确 |
| 31 | 20013055 `Cerise acérola`→西印度樱桃 | acérola（Malpighia emarginata）通行中文名「西印度樱桃/针叶樱桃」，正确 |
| 32 | 20013067 `Citron vert ou lime`→青柠 | 正确按语境取义，未套用 `citron`→柠檬 |
| 33 | 20013071 `Mûre noire (du mûrier)`→桑葚 | 正确区分 mûre de ronce（黑莓）与 mûre du mûrier（桑葚），未套用 `Mûre`→黑莓 |
| 34 | 20013085 `Pomme Canada`→加拿大苹果 | 「Canada」是苹果品种名（Reinette du Canada），note 已标注「苹果品种」；中文无更通行品种名 |
| 35 | 20013121/20013122 `Pomme Granny Smith`→澳洲青苹（Granny Smith） | 品种名保留原文作括注，符合专名规则（note 措辞问题另报 S3） |
| 36 | 20013148 `Nectarine ou brugnon, jaune`→油桃或黄肉桃，黄色 | brugnon 术语表锁定为「黄肉桃」，与 nectarine 并列保留；jaune 译「黄色」为锁定值 |
| 37 | 20011307 `sans matière grasse`→不加油脂 | 已列入 `cross_chunk_divergences.tsv`（无脂肪(2) / 不加油脂(1)）并判为合理语境变体，不重复上报 |
| 38 | 20011198 `allégée en matière grasse`→低脂 | 已列入 `cross_chunk_divergences.tsv` 并判为合理变体，不重复上报（其同源漏检项 20011109 另报 S2） |
| 39 | 20012069 等 10 行 Q2 但译名无任何拉丁字母 | `DELIVERY_REPORT.md` §三 明确把「奶酪/酒类/热带作物等无通用中文名的专名」列为 Q2 的预期来源；音译专名按 Q2 记为项目既有约定，不逐行上报。本块 Q2 共 186 行，其中 180 行译名无拉丁字母，属同一系统性约定 |
| 40 | 20009621/20009640/20009641 `Son de`→麸皮 | son 为谷物麸皮；`Son de riz`→米糠为行业通行名，正确 |
| 41 | 20009900/20009902 `Vermicelles de riz/soja`→米粉/粉丝 | vermicelle 术语表锁定「米粉」，但 `Vermicelles de soja`（粉丝）按语境取义正确，note 已记录 |

## 六、不确定项（confidence = low）

| food_id | 条目 | 不确定原因 |
| --- | --- | --- |
| 20012355 | `Spécialité fromagère fondante` → 再制 | 未检索到「spécialité fromagère fondante」的中文法规对应词；无法确证应译「易融」还是与 `fondue` 同类归为「再制」。若判定两者同类，现译可保留 |
| 20013044 | `Dattier`（葡萄品种）→ 椰枣型 | 未检索到 Dattier / Dattier de Beyrouth 的通行中文译名；无法判断「达蒂埃型」是否优于保留原文 |
| 20011210 | `Sauce pesto rosso` → 红青酱 | 「红青酱」是否已在中文食谱中成为约定俗成的译名未能确证；note 已给出「红香蒜酱」作补救 |

## 七、本次审计的局限

1. **非母语审校**：审计员非法语母语者，对法语食品专名（尤其奶酪品种、酱汁专名、热带作物）的判断依赖词典与 WebSearch，条目已逐条标注 confidence。建议对 S1 与 medium/low 条目做人工终审。
2. **外部词条检索覆盖有限**：仅对 5 个拿不准的词做了检索（`sel ignigène`、`crème de camembert`、`spécialité fromagère fondante`、`chérimole`、`Dattier`）。本块 186 行 Q2 中大量法国奶酪专名（Coulommiers、Chaource、Maroilles、Livarot、Époisses、Munster、Langres、Reblochon、Saint-Marcellin、Saint-Félicien、Boulette d'Avesne、Fourme de Montbrison、Fourme d'Ambert、Bleu des Causses 等）均按音译处理并记 note，审计只核对了「音译是否与法语发音相称、是否漏译限定语」，未逐一考证中文是否有既有通行译名。
3. **元审计未覆盖**：本轮只审块 002 的源块与译文块，未审 `merge_chunks.py` / `test_merge_output.py` 的盲区，也未复核 `data/cross_chunk_divergences.tsv`、`data/head_word_divergences.tsv` 中非本块条目的结论（按 AUDIT_PLAN 属 B3 代理职责）。不过本块确实发现 1 例既有分歧清单的漏检（20011109），说明该脚本的片段切分存在系统性盲区（片段后接括号时切不出纯片段）。
4. **注意力衰减**：500 行分 5 批阅读，批次末尾的判读可能略弱于批次开头。脚本辅助复核（修饰语完整性、数字一致性、标点格式、术语锁定值覆盖）已对这一风险做兜底，但脚本无法发现语义层面的错译。
5. **跨块影响未评估**：本报告的 S2/S3 建议若被采纳，可能与其它块的既有译法产生新的分歧（例如把「硬质小麦」改为「硬粒小麦」会影响块 001 的 6 行一致性判断），修复时应按既有纪律「改块文件 → 重新合并 → 重跑测试」统一处理。

## 八、产物

- `audit/findings_002.tsv` — 17 条记录，UTF-8 无 BOM，Tab 分隔，`\n` 换行，字段内无 Tab/换行；`food_id`、`food_name_fr`、`food_name_zh` 与块文件逐字一致（已用脚本校验）。
- `audit/audit_002.md` — 本文件。

审计全程只读，未修改任何既有交付文件；仅在 `audit/` 下新建上述两个文件。
