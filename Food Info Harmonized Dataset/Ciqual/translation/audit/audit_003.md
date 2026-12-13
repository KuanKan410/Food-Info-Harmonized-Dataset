# 块 003 语义审计报告（audit-003）

- 审计对象：`chunks/foods_003.tsv`（法语源，500 行）↔ `chunks/foods_003.zh.tsv`（译文，500 行 + 表头）
- 产出：`audit/findings_003.tsv`（19 条）、本文件
- 全程只读交付文件，仅在 `audit/` 下新建文件；未执行任何 git 写命令。

## 一、覆盖声明

**全量 500/500 行，非抽样。** 逐行对照法语原文与中文译文，按每 100 行一批阅读：

| 批次 | 源块行号 | food_id 范围 | 行数 |
| --- | --- | --- | --- |
| 1 | 1–100 | 20013149 – 20013564 | 100 |
| 2 | 101–200 | 20013583 – 20016080 | 100 |
| 3 | 201–300 | 20016110 – 20018045 | 100 |
| 4 | 301–400 | 20018046 – 20019027 | 100 |
| 5 | 401–500 | 20019033 – 20019659 | 100 |

机器校验（只读脚本）：源块 500 行、译文块 500 行，`food_id` 序列逐行相同，译文块恒为 4 列，无空译文，质量级仅 Q1/Q2，译文无半角逗号、无半角括号、无连续空格。

## 二、检查方法

1. **逐行语义对照**：对每一行把法语实词、修饰语、物种/部位、数字符号逐项与中文比对，重点看 cru/cuit、sans peau/sans noyau/égoutté/appertisé、sans sel/allégé/enrichi、préemballé/rayon、产地（Martinique/Réunion）、百分比与比较符号。
2. **术语表核对**：把译文逐行与 `data/terminology_food.tsv` 锁定值比对，冲突单列。
3. **块内一致性**：同一法语片段在块内出现多种译法者逐一判定（多数为已知合理变体）。
4. **跨块核对**：对疑似问题词用 Grep 检索 `chunks/*.zh.tsv`，确认是否与其它块冲突（pamplemousse / pomélo、lait 1er âge、coulis、émondé）。
5. **外部核实**：对拿不准的法语食品词用 WebSearch 核实并在 `evidence` 注明来源（moubin=Spondias mombin、mandarine macaque）。
6. **排除重复上报**：已读 `DELIVERY_REPORT.md`、`REVIEW_LISTS.md`、`data/cross_chunk_divergences.tsv`、`data/head_word_divergences.tsv`，其中已判定为合理变体的条目不再作为 S1/S2 上报。

## 三、计数表

### 按 severity

| severity | 数量 |
| --- | --- |
| S1 | 3 |
| S2 | 6 |
| S3 | 10 |
| 合计 | 19 |

### 按 issue_type

| issue_type | 数量 |
| --- | --- |
| 误译 | 6 |
| 增译 | 3 |
| 术语不一致 | 2 |
| 术语表错误 | 2 |
| note 不当 | 2 |
| 疑似源文缺陷 | 2 |
| 标点格式 | 1 |
| 质量级不当 | 1 |
| 漏译 / 修饰语缺失 / 物种部位错配 / 数字符号错误 / 残留法语 | 0 |

### 按 confidence

| confidence | 数量 |
| --- | --- |
| high | 8 |
| medium | 11 |
| low | 0 |

## 四、详细发现（S1 / S2）

### S1-1 `20015041` 误译 —— émondée ≠ 去壳（confidence high）

- 法语：`Amande, émondée, sans sel ajouté`
- 译文：`杏仁，去壳的，无添加盐`
- 错点：法语 émondée 在杏仁语境指**去皮/焯烫去皮**（blanched almond），去掉的是杏仁外层褐色种皮。杏仁作为食品本身就是去壳后的果仁，「去壳」是无效修饰语，未传达源文信息，且与同块 `20015000`「杏仁，带皮的」无法形成正确对照。该修饰语直接影响膳食纤维等营养语义。
- 建议：`杏仁，去皮的，无添加盐`

### S1-2 `20013179` 术语不一致 —— Pomelo 主词译反（confidence medium）

- 法语：`Pomelo (dit Pamplemousse) jaune, chair sans peau, sans pépins, cru`
- 译文：`柚子（即葡萄柚），黄色，果肉去皮，无籽，生的`
- 错点：术语表锁定 `Pamplemousse→西柚`、`pomélo→柚子`。块002 完全同结构的 `20013040`（`Pomelo (dit Pamplemousse), chair sans peau, sans pépins, cru`）译文为「西柚（又称柚子），果肉去皮，无籽，生的」。本行把主词译成「柚子」（柚，Citrus maxima），而源文所指为葡萄柚/西柚（Citrus paradisi），译名主次颠倒，跨块直接矛盾。
- 建议：`西柚（又称柚子），黄色，果肉去皮，无籽，生的`

### S1-3 `20013180` 术语表错误 —— `pomélo→柚子` 锁定值本身有误（confidence medium）

- 法语：`Pomelo (dit Pamplemousse) rose, chair sans peau, sans pépins, cru`
- 译文：`柚子（即葡萄柚），粉色，果肉去皮，无籽，生的`
- 错点：根因在术语表。法语 pomélo 指 Citrus paradisi（中文西柚/葡萄柚），真正的柚（Citrus maxima）法语称 pamplemousse chinois。Ciqual 全库用法可佐证：`20002015`「Jus de pamplemousse (pomélo)」、`20013040`「Pomelo (dit Pamplemousse)」指同一种水果。锁定值 `pomélo→柚子` 导致块003 把两行主词译成「柚子」，与块001/002 的「西柚」体系冲突。
- 建议：术语表 `pomélo` 改为「西柚（葡萄柚）」，并同步复核 20013179/20013180 主词。

### S2-1 `20013420` 术语不一致 —— pamplemousse 未用锁定译法（confidence high）

- 法语：`Jus de pamplemousse (variété locale), pur jus, prélevé à la Martinique`
- 译文：`葡萄柚汁（当地品种），纯果汁，采自马提尼克`
- 错点：术语表锁定 `Pamplemousse→西柚`；块001（20002015/20002025/20002027）与块002（20013040）均用「西柚」。「葡萄柚」与「西柚」中文同义，**非语义错误**，但与冻结术语层冲突。
- 建议：`西柚汁（当地品种），纯果汁，采自马提尼克`

### S2-2 / S2-3 / S2-4 `20019013` / `20019014` / `20019015` 增译 —— 即饮液态配方被译成「奶粉」（confidence high）

- 法语：`Lait 1er âge, prêt à consommer (préparation pour nourrissons)` / `Lait 2e âge, prêt à consommer (préparation de suite)` / `Lait infantile pour prématurés, prêt à consommer`
- 译文：`一段奶粉，即饮型（婴儿配方）` / `二段奶粉，即饮型（较大婴儿配方）` / `早产儿婴儿奶粉，即饮型`
- 错点：源文为 prêt à consommer 的即饮液态配方，不含「粉」。块001 对应的粉状行 `20003000`「Lait 1er âge, poudre soluble」→「一段奶粉，可溶性粉」才是奶粉。「粉」为源文所无的增译，且与同行「即饮型」自相矛盾，会使读者按奶粉的浓缩营养密度理解每 100g 数值。
- 建议：`一段婴儿配方乳，即饮型（婴儿配方）` / `二段婴儿配方乳，即饮型（较大婴儿配方）` / `早产儿婴儿配方乳，即饮型`
- 备注：曾考虑判 S1（营养语义），因同行已含「即饮型」故保留为 S2，建议主代理裁决。

### S2-5 `20013419` note 不当 —— 「无通用中文名」判断不成立（confidence medium）

- 法语：`Jus de moubin, pur jus, prélevé à la Martinique`
- 译文：`moubin汁，纯果汁，采自马提尼克`
- 错点：note 称「moubin（马提尼克当地水果，无通用中文名）」。经 WebSearch 核实 moubin 即 Spondias mombin，中文有通用名**黄酸枣 / 猪李 / 黄槟榔青**（来源：台湾野生植物资料库 tbd.tbn.org.tw/botanic-taxon/13997；kplant.atfr.org.tw「黃酸棗」；百度百科「黄槟榔青」）。保留原文本身合规，但 note 理由错误。
- 建议：`黄酸枣（moubin）汁，纯果汁，采自马提尼克`，note 改为「moubin=Spondias mombin，中文名黄酸枣/猪李/黄槟榔青」

### S2-6 `20018151` 误译 —— café crème 译成「咖啡奶油」（confidence medium）

- 法语：`Café au lait, café crème ou cappuccino, instantané ou non, sans sucres ajoutés, prêt à boire`
- 译文：`牛奶咖啡、咖啡奶油或卡布奇诺，速溶或非速溶，无添加糖，即饮型`
- 错点：café crème 是「加奶/加奶油咖啡」的**饮品名**，译作「咖啡奶油」会被读成一种奶油制品，把饮品名译成了配料名。全库仅此一处，无既有判定可依。
- 建议：`牛奶咖啡、奶咖（café crème）或卡布奇诺，速溶或非速溶，无添加糖，即饮型`

## 五、S3 条目（观感，可不修）

| food_id | issue_type | 要点 |
| --- | --- | --- |
| 20013149 | 误译 | 「白肉」单列易读作禽鱼白肉，建议「白色果肉」 |
| 20013159 | 疑似源文缺陷 | 源文 `4/6mois` 缺空格，译文正确但未记 note |
| 20013171 | 疑似源文缺陷 | 源文 `lactées` 性数不一致，未记 note（对比 20013172 已记 diner） |
| 20013418 | 误译 | 「猕猴橘」为自造词，易与「猕猴桃」混淆 |
| 20016080 | 标点格式 | 「用于油炸或煎炸油脂」断句歧义 |
| 20016401 | 误译 | 「黄油油」不通行，通行名「无水黄油」 |
| 20017020 | 误译 | 「杏核仁油」为生造词，通行名「杏核油」 |
| 20017800 | 质量级不当 | 全词已译出（亚麻荠），按 DESIGN.md 应为 Q1 |
| 20018046 | note 不当 | note 缺「（应为embouteillée）」，与 20018045 不一致 |
| 20019638 | 术语表错误 | 锁定 `coulis→浆果泥` 过窄（块004 已按语境译「番茄泥」） |

## 六、已排除的疑点及理由

| 疑点 | 判定 | 理由 |
| --- | --- | --- |
| 译文保留 ASCII 双引号（11 行：20013153、20013187、20013210、20013214、20013421–20013424、20018057、20018059、20019591） | 不报 | `DELIVERY_REPORT.md` 第十节已登记为已知排印项。复核 `foods_zh.csv`，合并后引号已正确还原为单个 `"`，交付物无污染。 |
| `20016713` note 写「源文件含转义引号」但译文无引号 | 不报 | note 描述的是源文含转义引号，译文未保留引号属正确处理。 |
| `Pamplemousse chinois`→`中国柚`（20013614）偏离 `Pamplemousse→西柚` 锁定值 | 不报 | 植物学上 pamplemousse chinois 即柚（Citrus maxima），译「中国柚」正确；锁定值是单词映射，不适用于该复合词。 |
| `cuit`/`cuite`→熟制/熟的、`appertisé`→罐藏的/罐藏、`égoutté`→沥干的/沥干 等块内变体 | 不报 | `cross_chunk_divergences.tsv` 与交付报告已判定为合理语境/语法变体。 |
| `séchée`→干的（20013178/20013183）vs 干燥的（20015005/20015047/20015064） | 不报 | 已在跨块分歧清单中登记为合理变体。 |
| `aromatisée`→加香料的（20015057）vs 加香料（其余） | 不报 | 同上，跨块清单已列 20015057。 |
| `Gala`→嘎啦苹果、`Golden`→金冠苹果 标 Q1 且带 note | 不报 | 品种已有通用中文名，Q1 正确，note 属补充说明，不构成降级矛盾。 |
| `Petit pot fruit`→「小罐水果泥」 | 不报 | 法语 petit pot fruit 即婴幼儿果泥小罐，「水果泥」是语境内含义的正确表达，非增译。 |
| `Petit pot`→小罐（术语表锁定） | 不报 | 译文「婴幼儿小罐水果泥」保留了小罐，语序调整不改变语义。 |
| `léger`→清淡、`allégé en sucres`→低糖、`à teneur réduite en matières grasses`→减脂 | 不报 | 三者在法语中确为不同概念，译法区分正确。 |
| `0% MG`→0%脂肪、`MG`→脂肪、`1,2%`→`1.2%` | 不报 | 小数逗号改点已由交付报告 §六 记录为既定决策。 |
| `<= 41%`→`≤41%`、`> 62%`→`>62%` | 不报 | 符号语义（闭/开区间）完整保留，`<` 与 `≤` 区分正确。 |
| `moubin`、`chouchou`、`Diabolo`、`Faisselle`、`petit suisse`、`di bufala` 保留原文 | 不报 | 专名保留原文并记 note，符合 DESIGN.md 规则（moubin 的 note 措辞问题另按 S2 上报）。 |
| `Poire Williams`→「威廉姆斯梨」而 `Poire Conférence`→「梨（Conférence品种）」 | 不报 | Williams 有通用中文名，Conférence 无，差异有据。 |
| `20013426` `Mango bassignac` 源文拼写 | 不报 | note 已记录「源文拼写Mango」。 |
| `20018045/20018046` `embouteilée` 拼写 | 不报 | note 已记录，仅 20018046 措辞不一致按 S3 上报。 |
| `Chevreuil`→狍肉、`Cerf`→鹿肉、`Sanglier`→野猪肉、`Lièvre`→野兔肉 | 不报 | 物种对应正确，狍（roe deer）与鹿（red deer）区分无误。 |
| `Yaourt à la grecque`→希腊酸奶、`Mascarpone`→马斯卡彭奶酪、`Ricotta`→里科塔奶酪 | 不报 | 与术语表一致。 |
| `Dinde`→火鸡肉、`Canard`→鸭肉等物种 | 不报 | 块003 内无「肉和皮」变体，无冲突。 |
| `Lait de coco`→椰奶 vs `Eau de coco`→椰子水 vs `Boisson à la noix de coco`→椰子饮料 | 不报 | 三者为不同产品，译名区分正确。 |
| `Boisson au soja`→豆奶饮料 | 不报 | 术语表锁定值。 |

## 七、不确定项（confidence = low）

无 confidence=low 条目。以下 11 条 confidence=medium 的判断依赖专业词义或跨库用法，建议主代理人工终审：

- `20013179`/`20013180`（S1）：pomélo/pamplemousse 的中文对应依赖植物学与法语日常用法的取舍，属判断性问题。
- `20013418`（S3）：未检索到 mandarine macaque 的通用中文名。
- `20013419`（S2）：moubin 在马提尼克的具体物种归属未逐字核实，按 Spondias mombin 处理。
- `20016080`、`20016401`、`20017020`、`20018151`（S3/S2）：均为措辞层面，通行译名存在多种选择。
- `20017800`、`20019638`（S3）：质量级与术语表收紧程度属规则解释问题。
- `20013149`（S3）：中文歧义程度为判断。

## 八、本次审计的局限

1. **非母语审校**：审计者为语言模型，法语食品专业词与马提尼克/留尼汪地方品种的判断未经法语母语者复核；S1 清单建议人工终审。
2. **未做营养值交叉验证**：未读取 `food_nutrients_zh.csv` 验证译文与营养数据的一致性，仅凭名称语义判断。
3. **跨块核对为抽样式检索**：仅对疑似问题词做了全库 Grep，未对 500 行逐词做全库比对；跨块一致性问题可能存在漏检。
4. **术语表整体未审计**：`terminology_food.tsv` 596 条的整体质量不在本块范围，仅上报了本块实际触发的 2 条错误。
5. **注意力衰减**：500 行分 5 批阅读，细微修饰语（如性数、冠词省略）的遗漏风险仍存在。
