# 块 004 语义审计报告（audit-004）

- 审计对象：`chunks/foods_004.tsv`（源，法语）× `chunks/foods_004.zh.tsv`（译文）
- 审计员：audit-004（独立于翻译执行者）
- 产出：`audit/findings_004.tsv`（35 条）、本文件
- 全程只读：未修改任何既有文件，仅在 `audit/` 下新建上述两个文件

## 一、覆盖声明

**全量 500/500 行，非抽样。** 逐行对照阅读源块与译文块，无跳过、无抽检。

| 批次 | 源块记录号 | food_id 范围 | 行数 |
| --- | --- | --- | --- |
| 批次 1 | 1–100 | 20019660 – 20020044 | 100 |
| 批次 2 | 101–200 | 20020045 – 20020192 | 100 |
| 批次 3 | 201–300 | 20020194 – 20020313 | 100 |
| 批次 4 | 301–400 | 20020314 – 20020816 | 100 |
| 批次 5 | 401–500 | 20020817 – 20022502 | 100 |
| 合计 | 1–500 | 20019660 – 20022502 | **500** |

译文块为 501 行（含表头），逐行与源块同序对应，ID 序列完全一致，已核对无缺行、无错序。

## 二、检查方法

1. **人工逐行精读**：按 100 行一批，把法语原名与中文译文并排阅读，逐条比对下列维度——
   语义（每个法语实词是否有中文对应；误译/增译/漏译）、修饰语（cru/cuit、烹调方式、sans peau/égoutté/appertisé/surgelé/blanchi、sans sel/allégé/enrichi/édulcorants、产地 Martinique/Réunion）、物种与部位（鱼种、禽畜部位、奶酪、热带作物、豆类品种）、数字与符号（百分比、MG 含量、学名、品牌名）、残留法语、标点格式、质量级与 note。
2. **脚本辅助的机械层复核**（只读、不改文件），用于兜住人工注意力衰减：
   - 格式扫描：无 BOM、无 CRLF、恒 4 列、无半角逗号、括号配对、无首尾/连续空格、质量级合法 → 仅 3 行命中「ASCII 引号残留」，其余全清。
   - 修饰语覆盖扫描：对 30 类修饰语（sans peau / cru / cuit / appertisé / égoutté / surgelé / enrichi / blanchi / déshydraté / pelé / râpé / haché / fumé / sans sel / allégé / vapeur / étouffée / grillé / poêlé / four / braisé / maigre / Martinique / Réunion …）做「源文有→译文须有对应词」检查，33 条命中全部人工复核为**假阳性**（蒸制/焖制/炒蔬菜等已承载烹调语义）。
   - 数字与括号保留扫描：源文全部数字、百分比（如 `7-8%`、`11%`、`4/6`）在译文中 100% 保留，零丢失；括号差异全部来自译文新增的「（水煮）」「（烤箱）」说明括号，非缺陷。
   - 残留法语扫描：译文含拉丁字母的 37 行逐条查看，Q1 行中出现的只有「维生素D」，无未译普通词；其余为学名、品种名、源文引号，属合规保留且均已记 note。
   - note 与源文对应性扫描：note 中引用的法语词均能在对应源文行找到，无误填、无张冠李戴。
3. **外部核实**：对拿不准的 4 个法语词（haricot beurre、haricot plat、maigre、sucrine、pois cassés）用 WebSearch 查证，依据来源已写入 findings 的 `evidence` 字段。
4. **既有结论比对**：查阅 `REVIEW_LISTS.md`、`DELIVERY_REPORT.md`、`data/cross_chunk_divergences.tsv`、`data/head_word_divergences.tsv`，对已被判定为「合理变体」的条目不再重复上报（见第四节）。

## 三、计数表

### 按 severity

| severity | 计数 |
| --- | --- |
| S1（须修） | 6 |
| S2（建议修） | 19 |
| S3（观感） | 10 |
| 合计 | **35** |

### 按 issue_type

| issue_type | S1 | S2 | S3 | 小计 |
| --- | --- | --- | --- | --- |
| 误译 | 1 | 15 | 1 | 17 |
| 物种部位错配 | 5 | 0 | 1 | 6 |
| 术语不一致 | 0 | 3 | 4 | 7 |
| 标点格式 | 0 | 0 | 3 | 3 |
| 术语表错误 | 0 | 1 | 0 | 1 |
| 增译 | 0 | 0 | 1 | 1 |
| 漏译 / 修饰语缺失 / 数字符号错误 / 残留法语 / 质量级不当 / note 不当 / 疑似源文缺陷 | 0 | 0 | 0 | 0 |

## 四、详细发现（S1 / S2 逐条展开）

### S1-1 　`haricot beurre` 物种错配（4 行：20020063 / 20020195 / 20020203 / 20020318）

- 法语原文：`Haricot beurre, appertisé, égoutté` 等 4 行
- 中文译文：`黄油豆，罐藏的，沥干的` 等
- 错在哪：`haricot beurre` 是**豆荚天然呈黄色的四季豆变种**（wax bean / yellow bean），不是「黄油 + 豆」，也不是利马豆。译文按字面造出「黄油豆」，note 还并列给出「利马豆」，指向了错误物种。
- 依据：Collins 法英词典 `haricots beurre = wax beans / yellow beans`；Reverso 法语释义「variété de haricot vert dont les gousses sont jaunes」；Open Food Facts 法国在售产品说明「une variété de haricot qui prend naturellement cette couleur jaune clair」；法语蔬菜词汇表给出中译「黄刀豆」。反向佐证：本块 20020529 另把利马豆单列为 `Haricot de Lima ou pois savon ou pois du Cap ou pois souche`，说明 Ciqual 并未把 haricot beurre 当作利马豆。
- 建议：`黄荚四季豆（蜡豆）`，note 改为 `haricot beurre（黄荚四季豆/蜡豆）`。置信度 high。

### S1-2 　`haricot plat` 物种/类别错配（20020269）

- 法语原文：`Haricot plat, cru`
- 中文译文：`扁豆，生的`
- 错在哪：`haricot plat` 是豆荚扁平宽大的菜豆（Phaseolus vulgaris 的 flat bean / romano bean / helda），属**带荚蔬菜**。中文「扁豆」通常指扁豆属（Lablab）荚果，且在本块中已被 `lentille`（小扁豆）占用 8 行（20020359、20020360、20020510、20020521、20020585–20020589），同一中文名因此对应两种完全不同的食物，破坏检索与合并语义。
- 依据：PlantNet 常见名表列法语 `haricot plat / haricot sabre` = flat runner bean；Wikipedia「Flat bean」条目；fruits-legumes.org「Haricot plat, large gousse verte et lisse」。
- 建议：`扁平四季豆（宽扁豆/罗马诺豆），生的`。置信度 medium（中文「扁豆」地域用法存在分歧，但与 lentille 撞名这一点是硬伤）。

### S1-3 　`maigre` 脂含量档位误译（20019801）

- 法语原文：`Lait fermenté à boire ou lait ribot, nature, maigre`
- 中文译文：`饮用型发酵乳或酪乳，原味，低脂`
- 错在哪：乳品语境下 `maigre` 指**脱脂**（0% 脂肪），与同族行 20019805 `au lait entier`（译作「全脂乳制」）构成对立档位。译作「低脂」把 0% 脂产品降格为低脂产品，直接改变营养语义；术语表本身也把 `allégé`（低脂的）与 `écrémé`（脱脂）分开锁定。
- 依据：Reverso 法俄 `lait maigre` = обезжиренное молоко（脱脂奶），法语释义「lait dont on a enlevé une partie des matières grasses」。
- 建议：`饮用型发酵乳或酪乳，原味，脱脂`。置信度 medium。

### S2-1 　`aux fruits` / `aux amandes` 系统性误译为「X 味」（15 行）

- 涉及 ID：20019671、20019672、20019675、20019676、20019677、20019682、20019691、20019692、20019695、20019696、20019719、20019720、20019727、20020923、20020926
- 错在哪：`aux fruits` 指**含水果（果块/果料）**，是配料信息；译作「水果味」后变成风味描述，与同一行的 `aromatisé`（加香料）并列时尤其容易被读成「香精调味」。`20019696 aux amandes`→`杏仁味` 同理。
- 块内自证：同一批次 20019699 `Tiramisu aux fruits` 正确译作「水果提拉米苏」，同一法语片段在本块内出现两种译法。
- 说明：`data/cross_chunk_divergences.tsv` 已登记 `aux fruits → 水果味(20) | 水果馅(1)`，但那只是**措辞分歧**登记，未指出语义问题；本条为新增的语义层发现。
- 建议：统一改为「含水果」「含杏仁」。置信度 medium（宽松译法可读，但不准确）。

### S2-2 　`pois cassé` 译作自造词「劈豌豆」（20020506、20020515）

- 错在哪：`pois cassé(s)` = split pea，中文通行「去皮豌豆 / 干豌豆瓣」；术语表已锁定 `pois cassés → 干豌豆`。「劈豌豆」不是中文既有词。
- 依据：中文维基「去皮豌豆（split pea）是去了种皮的干豌豆瓣」；柯林斯英汉「干豌豆瓣」；剑桥英汉「去皮裂开的干豌豆」。
- 建议：`去皮干豌豆（豌豆瓣）`。置信度 medium（源文为单数形 `pois cassé`，严格说未命中锁定条目，属源文拼写变体）。

### S2-3 　`Oeuf, en poudre` 与术语表冲突（20022013）

- 错在哪：术语表锁定 `oeuf en poudre → 蛋粉`，译文按字面作「蛋，粉末」。同块 20022003 / 20022004（「蛋黄…粉末」「蛋白…粉末」）语义可懂，只报 S3。
- 建议：`蛋粉`。置信度 medium。

### S2-4 　术语表条目 `coulis → 浆果泥` 本身有误（关联行 20020260）

- 错在哪：`coulis` 泛指果蔬打成的泥/酱汁（`coulis de tomates`、`coulis de légumes` 均常见），锁定为「浆果泥」既过窄又与番茄语境冲突。**译者本行处理正确**（改译「番茄泥」并记 note），问题在术语表条目本身。
- 建议：将 `coulis` 改为「泥/酱汁（按语境）」并移入语境词表。置信度 medium。

## 五、已排除的疑点及理由

以下条目我逐一查证后判定**不算问题**，未列入 findings：

1. **`7-8% MG` → `7-8%脂肪`**：`MG` = matière grasse（术语表 `Matière grasse → 脂肪`），全块统一，无误。
2. **`Fenouil → 茴香`**（20020028/20020118/20020317/20020356）：术语表锁定值；虽中文「茴香」与莳萝（`aneth`，术语表已单列）可能混淆，但两者在本库中已可区分，不构成错配。
3. **`cresson alénois → 独行菜`**（20020199）：`Lepidium sativum`，note 中附带的「水芹」为参考别名，不影响正文。
4. **`crème de marrons → 栗子奶油慕斯`**（20019852）：术语表锁定 `crème de marrons → 栗子酱`，本行主词为 `Mousse`，组合译名可接受，仅列 S3。
5. **`Champignon noir, séché → 黑蘑菇，干燥的`**（20020202）：法语原名本身未指明物种（可能指干香菇或黑木耳），无更确定译法，保持现状并记 Q2。
6. **`Piperade basquaise → 巴斯克炖菜`**（20020240）：巴斯克甜椒番茄炖菜，note 已补充「巴斯克甜椒炖菜」，Q2 合理。
7. **`côte découverte → 羊露肋肉`**（20021525）：法式分割部位，中文无对应专名，直译 + note 属合规处理。
8. **`Crosne → 草石蚕`、`Tétragone cornue → 新西兰菠菜`、`Salsifis noir/scorsonère → 黑婆罗门参`、`Salicorne → 海蓬子`、`Criste marine → 海茴香`、`oronge vraie → 橙盖鹅膏`、`rosé des prés → 田野蘑菇`、`cèpe → 牛肝菌`、`chanterelle/girolle → 鸡油菌`、`pleurote → 平菇`、`morille → 羊肚菌`**：逐一核对，均为正确物种。
9. **`Liégeois ou viennois → 列日式或维也纳式甜点`**（20019681）：两者均为法式奶油类甜点专名，note 已说明，Q2 合理。
10. **`Mesclun … mélange de jeunes pousses`**（20020272）：只报 S3 冗余，不涉语义错误。
11. **块内 `熟制/熟的`、`罐藏的/罐藏`、`沥干的/沥干`、`加香料/加香料的`、`干燥的/干的`、`无脂肪/不加油脂` 等语序变体**：`DELIVERY_REPORT.md` §4.4 已判定为合理的语法/语境变体；本块内部各自的用法其实是一致或互补的（`aliment moyen` 行用「熟的」，`bouilli/cuit à l'eau` 行用「熟制」），不重复上报。
12. **`Courge, crue → 南瓜，生的`（20020139）与 `Potiron, cru → 南瓜，生的`（20020044）撞名**：`REVIEW_LISTS.md` A 类「术语碰撞」已明确判定为「可保留（different wording, same concept）」，不重复上报。
13. **`sans matière grasse → 无脂肪`**（20020125）：语义正确（未添加油脂），不涉及营养数据失真。
14. **`Fromage frais type petit suisse` → `小瑞士奶酪型新鲜奶酪`**：Petit-suisse 为法国鲜奶酪商品名，音译 + note 合规。
15. **Q1/Q2 分布（243/257）**：逐行复核后未发现「Q1 却大段保留原文」或「Q2 却没有需要说明的专名」的错级；学名、品种名保留行均为 Q2 且 note 到位，无 quality_grade 不当。
16. **`Chou chinois pak choï ou pak choy` note 称「拼写变体，已合并」**（20020339/20020340）：源文其实是用 `ou` 并列的两个拼写变体（异名）而非笔误；note 措辞略不精确，但不影响译文，不值得单列。

## 六、不确定项（confidence = low / medium 且需人工终审）

| ID | 事项 | 原因 |
| --- | --- | --- |
| 20020272 | 「嫩芽混合物」冗余 | 属中文行文偏好，是否值得改由主代理裁量 |
| 20019852 | 「栗子奶油慕斯」 | 组合译名是否需改取决于团队对 `crème de marrons` 的统一口径 |
| 20020269 | `haricot plat` 译法 | 中文「扁豆」地域用法分歧；但与 `lentille → 扁豆` 撞名是硬伤，建议保留 S1 |
| 20019801 | `maigre → 脱脂` | 乳品行规术语（0% 脂）把握度较高，但仍建议法语母语者确认 Ciqual 该行的实际脂肪含量 |
| 20020506 / 20020515 | `pois cassé` | 源文为单数形，是否视为术语表 `pois cassés` 的命中需主代理裁决 |
| 20022013 / 20022003 / 20022004 | 「粉末」vs「粉」 | 是否按术语表回填由主代理统一决定 |

## 七、本次审计的局限

1. 审计员非法语母语者；专业词判断依赖术语表与 WebSearch 交叉验证，仍存在误判可能，S1 清单建议人工终审。
2. 无法访问 Ciqual 原始营养数值做「译文脂肪档位 vs 实际脂肪值」的闭环校验，`maigre` 一条的严重度判定因此停在 medium。
3. 500 行全量阅读在批次 4–5 存在注意力衰减风险，已用 30 类修饰语脚本扫描 + 数字/括号/残留法语脚本扫描兜底，但脚本只能覆盖机械层，无法覆盖语义层的注意力缺口。
4. 审计范围严格限于块 004；跨块一致性问题（如 `head_word_divergences.tsv` 中 `yaourt au lait de brebis → 酸奶(3) | 绵羊乳酸奶(1)` 显示块 3 有 3 行漏译「绵羊乳」）**未纳入本次 findings**，仅在此处提示主代理另派核查。
5. 只读约束下未运行 `merge_chunks.py` 或任何写操作；findings 未做「改后重跑测试」验证。
