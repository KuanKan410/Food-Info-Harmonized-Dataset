# 块 005 语义审计报告（audit-005）

- 审计对象：`chunks/foods_005.tsv`（源，法语）× `chunks/foods_005.zh.tsv`（译文）
- 审计员：audit-005（独立于翻译执行者）
- 产出：`audit/findings_005.tsv`（32 条）、本文件
- 全程只读：未修改任何既有文件，仅在 `audit/` 下新建上述两个文件；未执行任何 git 写命令

## 一、覆盖声明

**全量 500/500 行，非抽样。** 逐行对照阅读源块与译文块，无跳过、无抽检。

| 批次 | 源块记录号 | food_id 范围 | 行数 |
| --- | --- | --- | --- |
| 批次 1 | 1–100 | 20022505 – 20023851 | 100 |
| 批次 2 | 101–200 | 20023852 – 20024686 | 100 |
| 批次 3 | 201–300 | 20024687 – 20025216 | 100 |
| 批次 4 | 301–400 | 20025217 – 20025542 | 100 |
| 批次 5 | 401–500 | 20025543 – 20025663 | 100 |
| 合计 | 1–500 | 20022505 – 20025663 | **500** |

译文块为 501 行（含表头），逐行与源块同序对应，ID 序列完全一致，无缺行、无错序（已用脚本断言）。

## 二、检查方法

1. **人工逐行精读**：按 100 行一批，把法语原名与中文译文并排阅读，逐条比对下列维度——语义（每个法语实词是否有中文对应；误译/增译/漏译）、修饰语（cru/cuit、烹调方式、sans/égoutté/appertisé/surgelé/préfrit、allégé/enrichi/édulcorant/sans gluten/sans soja、产地）、物种与部位（鱼种、禽畜部位、奶酪、糕点品种、豆类）、数字与符号、残留法语、标点格式、质量级与 note。
2. **脚本辅助的机械层复核**（只读，不改任何文件），用于兜住人工注意力衰减：
   - 格式扫描：译文列无半角逗号、无 ASCII 引号、无首尾/连续空格、括号全部配对、无拉丁字母残留（0 行命中）；
   - 关键片段扫描：`%`、`MG`、`blé dur`、`allégé`、`aux fruits`、`aux amandes`、`fruits à coque`、`saveur`、`parfum`、`goût`、`aromatis*`、`escalope`、`coulis`、`pot-au-feu`、`kebab`、`lardons`、`merguez`，并全量列出译文含「味」字的 44 行；
   - 术语表命中复核：对本块出现的 60 余条锁定术语逐条比对（`Biscuit sec`、`préemballé`、`appertisé`、`aliment moyen`、`pâte brisée/feuilletée/sablée`、`crème pâtissière`、`quiche lorraine`、`pot-au-feu`、`tortilla espagnole`、`tarte flambée`、`pain de mie complet`、`pain polaire`、`pain viennois`、`taboulé`、`paëlla`、`gnocchi`、`spéculoos`、`palmier`、`mille-feuille`、`financier`、`muffin`、`macaron`、`brownie`、`bavarois`、`canelé`、`madeleine`、`blinis`、`pancake`、`beignet`、`donut`、`gaufre`、`gaufrette`、`chorizo`、`merguez`、`kebab`、`galette`、`escalope`、`Crudités`、`Pâté`、`sans gluten`、`sans sucres ajoutés`、`enrichi`、`édulcorants`、`fait maison`、`rayon frais/ambiant`、`surgelé`、`égoutté`、`sans soja` 等）；
   - note 一致性扫描：note 中引用的法语片段是否能在对应源文行找到（仅 2 条「未命中」，均已人工确认合规：`crème pâtissière` 是源文 `pâtissière` 的完整还原；`cannellonis` 是源文拼写 `canellonis` 的正字法参照）；
   - 质量级扫描：Q1 299 / Q2 201 / Q3 0；无「Q2 却无 note」的行。
3. **外部核实**：对 `colin`、`pâte de fruits` 用 WebSearch 查证，依据来源已写入 findings 的 `evidence` 字段。`osso buco`、`pan bagnat`、`navarin`、`œufs à la cuillère` 依据法语菜名通行认知与本行 note 的自相矛盾作出判断，未另行联网。
4. **既有结论比对**：查阅 `REVIEW_LISTS.md`、`DELIVERY_REPORT.md`、`data/cross_chunk_divergences.tsv`、`data/head_word_divergences.tsv` 以及 `audit/audit_001–004.md`，已被判定为「合理变体」的条目不重复上报（见第五节）。

## 三、计数表

### 按 severity

| severity | 计数 |
| --- | --- |
| S1（须修） | 2 |
| S2（建议修） | 25 |
| S3（观感） | 5 |
| 合计 | **32** |

### 按 issue_type

| issue_type | S1 | S2 | S3 | 小计 |
| --- | --- | --- | --- | --- |
| 误译 | 1 | 22 | 0 | 23 |
| 物种部位错配 | 1 | 1 | 0 | 2 |
| 术语不一致 | 0 | 1 | 1 | 2 |
| 术语表错误 | 0 | 1 | 0 | 1 |
| 漏译 | 0 | 0 | 1 | 1 |
| 增译 | 0 | 0 | 1 | 1 |
| 质量级不当 | 0 | 0 | 1 | 1 |
| 疑似源文缺陷 | 0 | 0 | 1 | 1 |
| 修饰语缺失 / 数字符号错误 / 残留法语 / 标点格式 / note 不当 | 0 | 0 | 0 | 0 |

## 四、详细发现

### S1-1 　`Osso buco de veau` 误译为「小牛肉骨髓」（20025164）

- 法语原文：`Osso buco de veau à la milanaise (jarret de porc , légumes, vin blanc)`
- 中文译文：`米兰式小牛肉骨髓（猪肘、蔬菜、白葡萄酒）`
- 错在哪：osso buco 是「炖带骨牛小腿（腱）」这道菜，`de veau` 指小牛肉；译文把整道菜误解为「骨髓」，食物主体由带骨腱肉变成骨髓，直接改变食物身份与营养语义。**本行 note 自己写的是「osso buco（意式炖牛腱）」，与译名「骨髓」互相矛盾**，属可自证的笔误级误译。
- 建议：`米兰式炖小牛腱（猪肘、蔬菜、白葡萄酒）`。置信度 high。

### S1-2 　`colin` 物种错配（20025242）

- 法语原文：`Paëlla (poulet fruit de mer, chorizo, colin), fait maison`
- 中文译文：`西班牙海鲜饭（鸡肉、海鲜、西班牙辣香肠、鳕鱼），自制`
- 错在哪：法语 `colin` 是青鳕/绿青鳕（`lieu jaune` / `lieu noir`）的商品名，而术语表已把 `Cabillaud` 锁定为「鳕鱼」。本行把 colin 也译成「鳕鱼」，使同一中文名对应两个不同物种；note 还照抄「colin（鳕鱼）」，把错误固化。
- 依据：Facaros & Pauls 法语食物词典「Colin is a commercial name for frozen pollack」；中文物种名见「青鳕 Pollachius pollachius」「绿青鳕 Pollachius virens」。
- 建议：`西班牙海鲜饭（鸡肉、海鲜、西班牙辣香肠、青鳕），自制`，note 改为 `colin（青鳕/绿青鳕）`。置信度 medium。

### S2-1 　`au/aux + 配料` 系统性误译为「X 味」（14 行）

- 涉及 ID：20023852、20023951、20023952、20024050、20024054、20024615、20024656、20024675、20024687、20025187、20025188、20025189、20025233、20025234
- 错在哪：`au/aux + 名词` 在 Ciqual 命名中表示**含该配料**，译作「X 味」后变成风味描述。其中 20024687「巧克力豆和椰子味」连中文都读不通（巧克力豆本身是配料名词）；20023951「水果味（蓝莓等）」自相矛盾。
- 块内自证（同一法语片段在块内的正确译法）：`aux fruits` → 20024320「水果馅」、20023909「水果蛋糕」、20024057「水果馅」；`aux amandes` → 20024614「杏仁酥脆饼干」、20024664「杏仁蛋糕」；`au chocolat` → 20024012「巧克力酥脆饼干」、20023585「巧克力蛋糕」；`aux légumes` → 20025472「蔬菜披萨」；`aux fruits de mer` → 20025463「海鲜披萨」；`aux fromages` → 20025198「奶酪酱意面」；`au fromage`（同系列）→ 20025595「大豆奶酪饼」。
- 建议：统一改为「含 X」。置信度 medium。

### S2-2 　`allégé en sucres` 误译为「低糖」（20024035）

- 法语原文：`Biscuit sec pour petit déjeuner, allégé en sucres`
- 中文译文：`早餐酥脆饼干，低糖`
- 错在哪：`allégé en sucres` = 减糖（相对参考食品的降幅声称），GB 28050 中「低糖」是另一档绝对含量声称。本块同类 `allégé en matière grasse` 三行（20024008 / 20024031 / 20025043）均正确译「减脂」，本行口径不一致。
- 建议：`早餐酥脆饼干，减糖`。置信度 medium。

### S2-3 　`à teneur réduite en sel` 误译为「低盐含量」+ 术语表同族条目错误（20024004）

- 法语原文：`Biscuit sec aux fruits, hyposodé ou à teneur réduite en sel`
- 中文译文：`水果酥脆饼干，低钠或低盐含量`
- 错在哪：`à teneur réduite en sel` = 减盐；「低盐」在 GB 28050 中门槛不同。`data/cross_chunk_divergences.tsv` 已登记该片段为 `低盐(3) | 低盐含量(1)`，本行即那 1 条。
- 关联：术语表条目 `à teneur réduite en sucres → 低糖`（`_terms_extra3.tsv`）属同族错误，已单独以 `issue_type=术语表错误` 上报，建议整体复核而非单行回填。置信度 medium。

### S2-4 　`pâte de fruits` 误译为「果酱」（20024037）

- 法语原文：`Biscuit sec fourré à la pâte ou purée de fruits (ex : figue)`
- 中文译文：`酥脆饼干，果泥或果酱馅（如：无花果）`
- 错在哪：源文并列 `pâte de fruits` 与 `purée de fruits`；译文把前者落到「果酱」。但 `pâte de fruits` 是法式果糕/果丹皮类糖果，而「果酱」在术语表中已锁定给 `Confiture`。
- 依据：Great British Chefs「a type of traditional French confectionery made of a set fruit paste」；中文维基「法式软糖（Pâte de fruits）…别称乾果泥」。
- 建议：`酥脆饼干，果糕或果泥馅（如：无花果）`。置信度 medium。

### S2-5 　`œufs à la cuillère` 专名被拆解误译（20024430）

- 法语原文：`Biscuit sec aux oeufs à la cuillère (cuiller) ou boudoir`
- 中文译文：`鸡蛋酥脆饼干，勺形（匙形）或手指饼干`
- 错在哪：`œufs à la cuillère` 是法式手指饼干的专名（与 `boudoir` 同物异名），不是「含鸡蛋的酥脆饼干」。译文按字面拆成「鸡蛋酥脆饼干，勺形」，食物主体被误解。
- 建议：`手指饼干（法式勺形蛋糕饼干 œufs à la cuillère），即 boudoir`。置信度 medium。

### S2-6 　`navarin d'agneau` 自加部位「羊排」（20025124）

- 法语原文：`Navarin d'agneau aux légumes`
- 中文译文：`蔬菜炖羊排`
- 错在哪：`navarin` 是法式炖羊肉，原料通常为羊颈/羊肩块，源文未指定「排」这一部位；本行 note 自己写的是 `navarin（法式炖羊肉）`。
- 建议：`蔬菜炖羊肉`。置信度 medium。

### S2-7 　`rôtie/cuite au four` 回填未落盘（20025213）

- 法语原文：`Paupiette de veau, préemballée, rôtie/cuite au four`
- 中文译文：`小牛肉卷，预包装食品，烤制/烤箱熟制`
- 错在哪：`DELIVERY_REPORT.md` 第五节称「块 5 一处『烤制/烤箱熟制』已回填为『烤制/熟制（烤箱）』」，但磁盘上 `chunks/foods_005.zh.tsv` 与交付表 `foods_zh.csv` 的 20025213 仍是「烤制/烤箱熟制」，`data/cross_chunk_divergences.tsv` 也仍把它列为 16:1 中的唯一异类。**交付报告的修复声明与磁盘状态不符**，建议主代理优先复核。置信度 high。

### S2-8 　植物基 nugget 译文引入「鸡」（20025225 / 20025226 / 20025227）

- 法语原文：`Nuggets ou croquette panée de blé (sans soja), préemballé` 等 3 行
- 中文译文：`小麦裹炸鸡块或炸丸子（不含大豆），预包装食品` 等
- 错在哪：三行均属 Ciqual 植物基系列（20025223–20025234），源文只给出小麦/大豆裹粉，未提鸡肉；译文「鸡块」凭空引入鸡。20025227 更标注「适合纯素食者」，与「鸡」直接冲突。同块 20025512 `Nuggets ou croquette panée de volaille` 译「禽肉裹炸鸡块」时明确写出禽肉，可反证无肉产品不应出现「鸡」。
- 建议：`小麦裹炸块或炸丸子（不含大豆）`、`大豆小麦裹炸块或炸丸子（不适合纯素食者）`、`大豆小麦裹炸块或炸丸子（适合纯素食者）`。置信度 medium。

### S2-9 　`Pan bagnat` 地域归属与 note 矛盾（20025513）

- 法语原文：`Pan bagnat`
- 中文译文：`普罗旺斯油浸面包三明治`
- 错在哪：pan bagnat 是尼斯（Nice）特色三明治，本行 note 自己写 `pan bagnat（尼斯油浸面包三明治）`，正文却译成「普罗旺斯」。
- 建议：`尼斯油浸面包三明治`。置信度 medium。

### S3 　5 条观感项

| ID | 事项 |
| --- | --- |
| 20023120 | `pruneaux` 漏「干」（note 写西梅干，正文写西梅） |
| 20024009 | Q2 但译文未保留任何原文，分级口径与同块 18 条「Q1 + 解释性 note」不一致（本条为系统性现象代表行） |
| 20025009 | `hachis parmentier` 增译「砂锅」 |
| 20025242 | 源文 `poulet fruit de mer` 缺逗号，note 未记录（与 20025043 / 20025164 的做法不一致） |
| 20025535 | `merguez` 译「梅尔盖兹」，术语表锁定「迈尔盖兹」 |

## 五、已排除的疑点及理由

1. **`sans matière grasse → 无脂肪`**（20022505、20023430）：语义为「未用油脂烹制」，`audit_004.md` 排除项 13 已判定可接受，`cross_chunk_divergences.tsv` 亦已登记为 `无脂肪(2) | 不加油脂(1)`，不重复上报。
2. **`lardons → 培根丁`**（20022507、20025057、20025137、20025220、20025468、20025550、20025570、20025649）：块内 8 行完全一致，属通行译法；与 20025645 `bacon → 培根` 并存时靠「丁」字可区分，不构成物种错配。
3. **`kebab → 烤肉卷`**（20025428、20025429）：术语表锁定 `kebab → 烤肉串`，但此处 `sandwich grec ou kebab` 是三明治语境，「烤肉卷」更准确。问题在术语表条目过窄而非本行有误，故不作为本块 finding，仅提示主代理。
4. **`fruits à coque → 坚果 / 坚果仁`**（20023031、20023938 译「坚果」；20024312、20024676 译「坚果仁」）：两种中文均正确，差异属中文行文偏好，不报。
5. **`pain de mie complet → 全麦吐司面包`**（11 行）：术语表锁定 `pain de mie complet → 全麦吐司`、`pain de mie → 吐司面包`，译文是二者的自然合并，可读性更好，不报。
6. **`sauce tomate → 番茄酱`**（20025019 等）：跨块变体已登记在 `cross_chunk_divergences.tsv`（`番茄酱汁(2) | 番茄酱(1)`），块内 4 行一致，不重复上报。
7. **`beignet de viande / de légumes → 炸肉丸 / 炸蔬菜丸`**（20025551、20025556）：`beignet` 在咸味语境指炸饼/炸丸，形状词属中文行文偏好，不报。
8. **`Quatre-quarts → 磅蛋糕`**（20023080、20023081）：法式四分之一蛋糕与英式 pound cake 配方等价，通行译法正确。
9. **`Chouquette → 糖粒小泡芙`、`Gougère → 奶酪泡芙`、`Blinis → 布利尼小薄饼`、`Macaron sec → 硬质马卡龙`**：均为正确专名处理，note 到位。
10. **`Biscuit de Savoie → 萨瓦海绵蛋糕`、`Far breton → 布列塔尼西梅布丁蛋糕`、`Kouign amann → 布列塔尼黄油酥饼`、`Corne de gazelle → 羚羊角点心`**：逐一核对为正确专名。
11. **`noix de Saint-Jacques → 扇贝贝柱`**（20025564、20025572）：`noix` 为语境词，`_context_dependent.tsv` 明确扇贝语境译「贝柱」，处理正确。
12. **`Cassoulet au porc / au canard ou oie → 白豆炖猪肉 / 白豆炖鸭肉或鹅肉`**（20025098、20025099）：术语表锁定 `cassoulet → 法式白豆炖肉`，此处按主体食材改写，属合理组合，不算冲突。
13. **`Bouchée à la reine → 女王酥皮小盅`**（20025412、20025503、20025580）：块内 3 行一致，note 解释到位。
14. **`Quenelle → 肉丸`**（20025412）：quenelle 为法式鱼肉/鸡肉丸状熟食，译法可接受。
15. **`parfum / saveur / goût → 味`**（20024224–20024240、20024616、20023885）：源文确为风味描述词，译「X 味」正确，与 S2-1 的 `au/aux` 配料用法严格区分。
16. **`tous parfums → 各种口味`**（20024041）：正确。
17. **源文 5 行含 ASCII 双引号（20024224–20024240）**：译文已正确剥离引号并保留「（三明治式）」语义，`DELIVERY_REPORT` 提到块 3 有 11 行保留 ASCII 引号，本块 0 行命中，不报。
18. **`Taboulé`、`Pissaladière`、`Flammenkueche`、`Pastilla`、`Yakitori`、`Tajine`、`Meloukhia`、`Osso buco` 以外的专名**：逐条核对，未发现错配。
19. **Q1 行带 note（18 行）**：note 仅作已译专名的中文释义（macaron、brownie、meringue、guacamole 等），不构成「Q1 却保留原文」，不报。

## 六、不确定项

| ID | 事项 | 原因 |
| --- | --- | --- |
| 20024009（质量级） | Q2/Q1 口径 | 本块 201 条 Q2 行**全部**为「已完整译出 + 解释性 note」，无一行保留法语原文。若按 DESIGN.md 决策 5 的字面标准，全部应升为 Q1；但这会改变交付报告冻结的质量分布（299/201），需主代理裁决，故 confidence=low 且只报一条代表行 |
| 20025242 | `colin` 严重度 | 中法水产品贸易中 colin 确常以「鳕鱼」名义销售；本条按数据库内部物种唯一性判定为 S1，建议人工终审 |
| 20024037 | `pâte de fruits` | 饼干夹心语境下 `pâte de fruits` 偶有泛指「果泥」的口语用法；按标准义判定为误译 |
| 20024430 | `œufs à la cuillère` | 未联网取证，依据专名通行认知与同物异名结构判断 |
| 20025124 | `navarin` 部位 | 部分法式食谱确用羊排；源文未指定，判为自加部位 |
| 20025225–20025227 | 「鸡块」 | 「鸡块」在中文已是 nugget 的习惯译法，属借词化；但在明确标注纯素的行内仍属误导，判为 S2 而非 S1 |

## 七、已知系统性模式在本块的排查结论

| 模式 | 本块命中 |
| --- | --- |
| `aux fruits` / `aux amandes` → 「水果味」「杏仁味」 | **命中 3 行**：20023951、20024054（aux fruits → 水果味）、20024615（aux amandes → 杏仁味）。同族扩展 `au/aux + 配料 → X 味` 另有 11 行，合计 14 行（见 S2-1） |
| `allégé en matière grasse` → 「低脂」 | **未命中**：3 行（20024008 / 20024031 / 20025043）全部正确译「减脂」。但同族 `allégé en sucres` 误译「低糖」1 行（20024035）、`à teneur réduite en sel` 误译「低盐含量」1 行（20024004） |
| `N% MG` 未译 | **未命中**：本块源文不含任何 `%` 或 `MG` |
| `blé dur` → 「硬质小麦」 | **未命中**：本块源文不含 `blé dur` |
| 残留 ASCII 引号 | **未命中**：源文 5 行含引号（20024224–20024240），译文 0 行残留 |
| 与术语表锁定值冲突 | **命中 2 行**：20025535（`mergez` 迈/梅尔盖兹，S3）、20025213（`rôtie/cuite au four` 写法与全库主流不一致，S2）。`escalope`→肉排、`pot-au-feu`→法式蔬菜牛肉汤 本块均正确 |
| 中文同名对应两种不同食物 | **未命中**：本块「扁豆」2 行（20025010、20025591）均对应 `lentille`，无 `haricot plat` |

## 八、本次审计的局限

1. 审计员非法语母语者；专业词判断依赖术语表与 WebSearch 交叉验证，S1 清单建议人工终审。
2. 无法访问 Ciqual 原始营养数值做「译文营养声称 vs 实际含量」的闭环校验，`allégé en sucres` / `à teneur réduite en sel` 两条的严重度因此停在 medium。
3. 500 行全量阅读在批次 4–5 存在注意力衰减风险，已用关键片段脚本扫描 + 译文「味」字全量列举兜底，但脚本只能覆盖机械层与已想到的模式，无法覆盖语义层的注意力缺口。
4. 审计范围严格限于块 005；跨块问题（如 `kebab` 术语表过窄、`sauce tomate` 跨块分歧、`rôtie/cuite au four` 的 16:1 分歧）仅在报告中提示，未写入 findings。
5. 只读约束下未运行 `merge_chunks.py` 或任何写操作；findings 未做「改后重跑测试」验证。
6. S2-1 的 14 行若统一回填为「含 X」，会改变中文行文风格，需主代理确认口径后再批量执行。
