# audit_B4 — 专项审计：「X 味」究竟是「含 X」还是「X 味」

审计员：audit-B4（独立专项判定）
数据源：`foods_zh.csv`（UTF-8 BOM，CSV 解析）
输出：`audit/findings_B4.tsv`
只读约束：本审计未修改任何现有文件；仅新建 `audit/findings_B4.tsv`、`audit/audit_B4.md`，辅助脚本 `audit/b4_scan.py`、`audit/b4_scan2.py`、`audit/b4_gen.py`，中间产物 `audit/b4_wei_rows.tsv`、`audit/b4_judge.tsv`、`audit/b4_reverse.tsv`、`audit/b4_nectar.tsv`。

---

## 1. 覆盖声明

| 项 | 数值 |
|---|---|
| `foods_zh.csv` 数据行总数（CSV 解析，food_id 唯一，已校验无重复） | **3442** |
| 译名（`food_name_zh`）含「味」字的行 | **305** |
| 其中按规则排除（非配料义「味」） | **188** |
| **实际逐行判定行数** | **117** |
| 判定后确认正确、不上报 | **21** |
| **上报条数（findings_B4.tsv）** | **96** |

说明：团队负责人普查口径为「含『味』字 179 行」，本次以 CSV 解析全量复扫得到 305 行（差异来自负责人按换行文本计数 vs. 记录级计数；本库 `food_name_fr` 存在字段内换行，物理行 4370 ≠ 记录 3442）。本次判定以记录级为唯一口径，305 行全部逐条处置，无抽样。

## 2. 扫描方法

1. `audit/b4_scan.py`：CSV 解析全表，抽取 `food_name_zh` 含「味」的记录 → `audit/b4_wei_rows.tsv`。
2. `audit/b4_scan2.py`：
   - 用「非配料义」词表剥离后再检测剩余「味」，把 305 行切成 **排除 188 / 待判 117**；
   - 反向扫描：法语含 `parfum/saveur/goût/aromatisé` 而中文无「味」的行（42 行）→ `audit/b4_reverse.tsv`；
   - 抽取全部 `Nectar` 行（19 行）→ `audit/b4_nectar.tsv`。
3. 人工逐行对照法语原名判定，机器仅负责定位与计数，**结论均为逐行人工判定**。
4. `audit/b4_gen.py`：按判定结果生成 TSV，并对每条上报做断言校验（法语依据短语必须在原名中真实存在）。

## 3. 判定规则

| 法语依据 | 语义 | 中文应作 |
|---|---|---|
| `au / aux / à la / à l' + 名词` | **含该配料** | 含 X / X 制 / 加 X |
| `de + 名词`（Nectar de fraise） | 以该原料制成 | X 果蜜 / X 制 |
| `parfum X` / `saveur X` / `goût X` / `aromatisé(e) à/au X` | **风味** | X 味 |
| `nature` / `doux` / `salé` / `édulcorant` / `assaisonné` / `gibier` / `miso` / `vermouth` / `bitter` | 非配料义 | 原味 / 淡味 / 咸味 / 甜味剂 / 调味 / 野味 / 味噌 / 味美思 / 苦味 |

特殊固定搭配按语义判定，不机械套规则：
- `fruits de mer` = 海鲜（配料）→ 20025188「海鲜味」判误译；
- `fruits à coque` = 坚果（配料）→ 20032033/20032034/20032108/20032111 判误译；
- `aux cinq baies` = 五种胡椒/浆果混合香料（配料，非「五味」）→ 20025992 判术语不一致；
- `ou` 句式（如 `aromatisé ou aux fruits`、`au lait, au chocolat ou non`）拆开判定，见第 5 节。

反向检查：法语 `parfum/saveur/goût/aromatisé` 却译成「含 X」的行 → **0 条**（详见第 6 节）。

## 4. 计数

| 维度 | 计数 |
|---|---|
| **S1**（配料与风味混淆，改变产品身份） | **91** |
| **S2**（措辞 / 术语不一致） | **5** |
| **S3**（观感） | **0** |
| issue_type = 误译 | 91 |
| issue_type = 术语不一致 | 5 |
| issue_type = 漏译 | 0（20031100 的 `ou non`→「无味」已并入该行误译条目） |

confidence：high 90 / medium 6（20002064、20009232、20031081、20031094、20031122、20025992 为 medium）。

## 5. 详细发现

### 5.1 S1 — `au/aux/à la + 配料` 被译成「X 味」（65 条）

集中配料（按建议译名统计）：**水果 38 > 巧克力 13 > 奶酪 5 > 焦糖 4 = 蜂蜜 4 > 杏仁 2 = 蔬菜 2 = 坚果 2**，其余海鲜/番茄/虾/大蒜/香草/洋葱/椰子/蔓越莓各 1 条。

- **水果 / 巧克力 / 奶酪 / 坚果（酸奶、甜点、饼干、谷物类）**：如 20019587 `Yaourt ou lait fermenté, aux fruits` → 「水果味」应为「含水果」；20023952 `Muffin, au chocolat` → 「巧克力味」应为「含巧克力」；20025189 `Risotto, aux fromages` → 「奶酪味」应为「含奶酪」。同库已有正确范例（20019580 `aux copeaux de chocolat`→「含巧克力碎」、20031069 `aux fruits`→「含水果」），说明这是跨块系统性误译而非术语选择。
- **焦糖 / 蜂蜜**：20009232 `au caramel`、20031081/20031094/20031122 `au caramel`、20032000/20032040/20032142/20032143 `au miel ou caramel`、20032037/20032038 `au chocolat et caramel`。
- **`fruits de mer`（20025188）**：`aux fruits de mer` 为配料「海鲜」，「海鲜味意式烩饭」与「海鲜意式烩饭」不是同一产品，判 S1。
- **`fruits à coque`**：20032033/20032034/20032108/20032111「水果或坚果味」「水果味」，其中坚果为配料。
- **其他配料**：20026242 `à la tomate`→「番茄味」；20038104 `à la crevette`→「虾味脆片」；20038500 `à l'ail, aux fines herbes ou aux oignons`→「大蒜、香草或洋葱味」；20038501 `au fromage`→「奶酪味」；20024615/20019696 `aux amandes`→「杏仁味」；20024687 `aux pépites de chocolat et à la noix de coco`；20024656 `aux cranberries et au chocolat blanc`；20025187/20025234 `aux légumes`；20025233 `au fromage`；20023852 `au chocolat`；20023951 `aux fruits (myrtilles et autres)`；20024050/20024054；20031101/20031102；20032008；20032109/20032112。

### 5.2 S1 — `Nectar de X` 被译成「X 果味饮料」（19 条）

`Nectar` 是果汁含量 25–50% 的果汁饮料（果蜜），中文「果味饮料」在国标语境下指加香型饮料，**产品身份不同**。涉及 20002009/20002010/20002022/20002043/20002045/20002054/20002060/20002061/20002062/20002063/20002064/20002076/20002365/20002366/20002367/20002370/20002371/20002374/20002375。建议统一改为「X 果蜜饮料」。20002064 法语仅 `Nectar` 无水果名，判 medium。

### 5.3 S1 — `ou` 句式拆判（7 条）

- **`aromatisé ou aux fruits`（6 条：20019671/20019672/20019675/20019676/20019677/20019682）**：前半 `aromatisé` 译「加香料」**正确**，后半 `aux fruits` 译「水果味」**错误**。建议「加香料或含水果」。
- **`au lait, au chocolat ou non`（20031100）**：中文「牛奶味、巧克力味或无味」。`au lait`/`au chocolat` 是配料；`ou non` 是「或不含（巧克力）」，译成「无味」属漏译。建议「牛奶制，含巧克力或不含巧克力」。

### 5.4 S2 — 术语 / 措辞不一致（5 条）

- **20004004 / 20004037 / 20004038 / 20004050** `Chips de pommes de terre nature ou aromatisées` → 「原味或加香料味」。「加香料味」不成词；全库其余 `aromatisé` 行统一译「加香料 / 加香料的」（60+3+2 行）。建议「原味或加香料的」。
- **20025992** `Saumon fumé, aux cinq baies` → 「烟熏三文鱼，五味莓」。`cinq baies` 是黑胡椒/白胡椒/绿胡椒/粉红胡椒/多香果的混合香料（配料），「五味莓」非既有中文术语且易误读为「五种味道」。建议「含五色胡椒（五种胡椒混合香料）」。

## 6. 已排除项及理由汇总（188 行，按类别统计）

| 排除类别 | 行数 | 理由 |
|---|---|---|
| 原味（`nature` / `au naturel`） | 87 | 「味」为「未加配料/未调味」义，非配料风味 |
| 甜味剂（`édulcorant` / `aspartame` / `saccharine` / `stévia`） | 54 | 「甜味剂」为食品添加剂名词 |
| 淡味（`doux`） | 17 | 黄油/涂抹脂的「淡味（无盐）」义 |
| 咸味（`salé`） | 8 | `Cake salé`/`Beurre salé`/`Tarte salée` 等「咸味」义 |
| 风味（`à l'asiatique` / `méditerranéenne` / `marocaine` / `à l'orientale`） | 8 | 地域菜式义，非配料 |
| 调味（`assaisonné` / `assaisonnement`） | 4 | 动词义 |
| 口味（`tous parfums` / `tout parfum` / `parfum pêche Melba`） | 3 | 泛指口味义 |
| 野味（`gibier`） | 2 | 野味肉 |
| 味噌（`miso`） | 2 | 味噌为名词 |
| 味美思（`vermouth`） | 1 | 酒名音译 |
| 烟熏味（`goût fumé`） | 1 | 法语确为 `goût`，风味义正确 |
| 苦味（`bitter`） | 1 | 酒类名 |

判定后确认正确、**不上报**的 21 行（均在 117 行判定集内）：

| 类别 | 行数 | food_id |
|---|---|---|
| `aromatisé(e) à/au X` → 「X 味」 | 6 | 20019114、20019116、20019117、20019118、20019119、20019127 |
| `aromatisé` + 具名风味 | 2 | 20005022（`Cidre aromatisé aux fruits`）、20019572（`aromatisé chocolat`） |
| `parfum X` → 「X 味」 | 5 | 20024224、20024225、20024230、20024231、20024240 |
| `saveur X` → 「X 味」 | 2 | 20024616、20026046 |
| `goût X` → 「X 味」 | 5 | 20023885、20038106、20038404、20038419、20038421 |
| `à la menthe`（夹心为薄荷味，非含薄荷叶） | 1 | 20031072 |

## 7. 反向检查结果（漏译风味语义）

扫描全部 3442 行中法语含 `parfum/saveur/goût/aromatisé` 的记录：

- 法语含具名风味（`parfum X` / `saveur X` / `goût X` / `aromatisé à X`）却被译成「含 X」的行：**0 条**。
- 法语仅 `aromatisé`（无具名风味）统一译「加香料 / 加香料的 / 加香」，共 65 行，语义正确，不构成漏译。
- `20005029 Bière sans alcool, sucrée, aromatisée ou au jus de fruits` → 「加香料或加果汁」，`ou` 两侧拆分**正确**。

## 8. 不确定项

- **20002064**（`Nectar, avec édulcorants, allégé en sucres`）：法语无水果名，「果味饮料」为译者自加风味义，判 medium。
- **20009232 / 20031081 / 20031094 / 20031122**（`au caramel`，均判 medium）：焦糖既可作配料也常被中文习惯性称「焦糖味」；但法语 `au caramel` 明确为配料介词，按规则判误译，confidence = medium。
- **20031072**（`Chocolat noir fourrage confiseur à la menthe`）：法语 `à la menthe` 修饰夹心（fourrage），实际产品为薄荷味夹心而非含薄荷叶，判「薄荷味」正确，不上报。

## 9. 局限

1. 判定依据仅为 `foods_zh.csv` 中的 `food_name_fr`，未查 Ciqual 原始条目注释；`20025188 fruits de mer` 等条目的实际配方未核。
2. 未对「含 X」类行的其它方向（如 `avec X`、`sans X`）做专项审计，属其它审计员范围。
3. `food_name_fr` 存在字段内换行，按物理行计数会与记录数不一致；本报告一律采用记录级计数。
4. 块边界按 `chunks/MANIFEST.tsv` 归类；发现分布为 001:24 / 003:17 / 004:15 / 005:14 / 006:2 / 007:24，块 002 为 0。

## 10. 误译集中块与配料

| 块 | 上报数 | 主要问题 |
|---|---|---|
| 001 | 24 | Nectar「果味饮料」（19）+ Chips 术语不一致（4）+ 爆米花 `au caramel`（1） |
| 003 | 17 | 酸奶/白奶酪 `aux fruits`→「水果味」 |
| 004 | 15 | 酸奶/大豆甜点 `aux fruits`、`aux amandes`→「X 味」 |
| 005 | 14 | 饼干/华夫/玛芬/曲奇/烩饭 `au chocolat`、`aux fruits`、`aux légumes`、`aux fromages`、`aux fruits de mer` |
| 006 | 2 | 金枪鱼 `à la tomate`、三文鱼 `aux cinq baies` |
| 007 | 24 | 糖果/谷物棒/早餐谷物/穆斯利/开胃饼干/面包丁 `au caramel`、`au chocolat`、`aux fruits`、`au miel`、`au fromage` |
| 002 | 0 | — |
