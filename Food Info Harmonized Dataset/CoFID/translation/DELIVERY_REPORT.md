# CoFID 简体中文翻译交付报告

## 1. 交付文件

| 文件 | 大小 | 说明 |
| --- | --- | --- |
| `foods_zh.csv` | 298,183 B | 2,886 行，源顺序，保留 `food_name_en` 与全部元数据列 |
| `food_nutrients_zh.csv` | 5,192,115 B | 95,549 行，营养素与单位经术语表映射，数值逐行复制 |
| `data/terminology_food.tsv` | 115,021 B | 2,069 条食物术语（组合 486 / 短语 900 / 单词 682 / 审查锁定 1） |
| `data/terminology_nutrient.tsv` | 1,446 B | 36 个营养素 |
| `data/terminology_unit.tsv` | 54 B | 5 个单位 |
| `data/terminology_overrides.tsv` | 3,747 B | 47 条覆盖记录（含原因） |
| `chunks/foods_001..006.zh.tsv` | — | 译文真源；交付物由它们重建 |
| `backfill_audit.py` | 14,531 B | 独立审计修复回填脚本（167 行，幂等） |
| `audit/AUDIT_REPORT.md` | 36,851 B | 独立语义审计报告（A1–A6、B1a/B1b、B2、B3，2026-12-16） |

源文件 `CoFID/foods.csv`、`CoFID/food_nutrients.csv` 只读，SHA-256 与 `data/source_checksums.txt` 一致（测试已验证）。

## 2. 范围与覆盖

| 项 | 值 |
| --- | --- |
| 待译列 | `food_name`（2,886 个不同值）、`nutrient_name`（36）、`unit`（5） |
| 切片 | 500 条/块 → 6 块（5×500 + 386），见 `chunks/MANIFEST.tsv` |
| 目标语言 | 简体中文（`zh`） |
| 未映射营养素/单位 | 0 / 0 |

## 3. 质量等级分布

| 块 | 行数 | Q1 | Q2 | Q3 |
| --- | --- | --- | --- | --- |
| 001 | 500 | 445 | 55 | 0 |
| 002 | 500 | 472 | 28 | 0 |
| 003 | 500 | 421 | 79 | 0 |
| 004 | 500 | 482 | 18 | 0 |
| 005 | 500 | 500 | 0 | 0 |
| 006 | 386 | 373 | 13 | 0 |
| **合计** | **2,886** | **2,693（93.3%）** | **193（6.7%）** | **0** |

等级分布已冻结在 `test_merge_output.py` 的 `EXPECTED_GRADES`，任何降级都会让测试失败。
独立审计后 2 行（9013315 Patra leaves、9013588 Matoki）由 Q1 调整为 Q2 并补 note，
`EXPECTED_GRADES` 同步更新为 `{"Q1": 2693, "Q2": 193}`。

## 4. 验证证据

| 门禁 | 结果 |
| --- | --- |
| 逐块结构校验 `verify_chunks.py` | 6/6 PASS（2,886 行；行数、id 顺序、4 列、无空译文、等级合法、无 BOM/CRLF、无半角逗号；Q1=2,693 / Q2=193 / Q3=0） |
| 术语合规审计 `check_terminology_compliance.py` | 6 块扫描，7,777 次术语匹配 / 1,825 个术语，**0 违规** |
| 跨块短语审计 `check_cross_chunk.py` | 6,020 组片段配对，2 个分歧片段（`whole`、`kofta`，均为语境依赖，见第 6 节）；同名英文不同中文 0 组 |
| 头部词扫描 `check_head_words.py` | 104 组差异，逐组复核结论见 `audit/AUDIT_REPORT.md` 第 6 节（相对审计前 102 组：16 组变化、2 组新增、86 组不变，均为品类/品种/语境差异，无物种错配） |
| 同名唯一性 `check_same_en.py` | 0 组（单复数折叠后仍为 0） |
| 重复名分类 `review_duplicates.py` | A 术语碰撞 0 组 / B 单复数 0 组 / C 源数据同名 2 组 4 行；Q3 待精修 0 行 |
| 不变量测试 `run_tests.py` | **19/19 PASS**（含逐行数值比对、等级分布冻结、源文件校验和） |
| 可复现性 `verify_reproducible.py` | 2/2 交付物重新合并后逐字节一致（`foods_zh.csv` 前 16 位 SHA-256 `1a07262edcf0f0bf`；`food_nutrients_zh.csv` 前 16 位 `87bde03ba3a7211d`） |
| 审计覆盖校验 `audit/check_audit_coverage.py` | findings 归属与格式校验通过；source checksums verified；problems 0 |

## 5. 修正表

### 5.1 翻译阶段修正（85 行）

| 问题 | 修复 | 影响行数 |
| --- | --- | --- |
| 头部词 + 品种回退造成重复（`奶酪，格吕耶尔奶酪`） | 新增组合条目，品种名吸收头部词 | 38（001）+ 11（002）+ 4（004） |
| 单词条目在特定语境误用（`ash`=灰分、`bottle`=瓶、`oyster`=牡蛎、`West Indian`=西印度式） | 新增组合条目锁定语境义（译文原本已正确，仅补锁） | 0 |
| 头部词 `Chilli` 在 CoFID 指辣味炖菜而非辣椒 | 新增 3 条组合条目 | 3 |
| `Sugar apple` 与 USDA `sweetsop` 同物种不同中文名 | 统一为「释迦果」 | 1 |
| 兄弟库术语更新后 `Watercress` 继承值变化 | 回填为「西洋菜」 | 1 |
| `made with water` 与 `made up with water` 混用 | 锁定为「用水制作」 | 2 |
| `chump chops` 与 `chump steaks` 同译「臀肉排」 | chops 改为「臀肉带骨排」 | 6 |
| `Chicken, skin` / `Turkey, skin` / `Brain, lamb` / `Chicken, portions` 回退成两段 | 新增组合条目（鸡皮/火鸡皮/羊脑/鸡块（部位）） | 10 |
| `Horlicks, powder` / `Ovaltine, powder` 短语跨两个源片段，审计误报 | 补成组合条目（译文不变） | 0 |
| `98-99% beef` 与 `62-85% beef` 风格不一致 | 统一为「牛肉含量 X%」 | 3 |
| `minced` 带「的」，违反 AUSNUT 动词风格 | 改为「绞碎」 | 1 |
| `Lamb stir-fried with vegetables` 与通用条目风格不一致 | 统一为「与蔬菜同炒」 | 1 |
| `Bacon rashers, middle` 缺组合条目 | 新增「中段培根片」 | 3 |
| 术语表 50 组大小写重复（含 `Cottage` 取到 AUSNUT 的「农家型」） | 构建时按 override_uk > 手工部件 > AUSNUT > USDA 折叠 | 0（译文不变） |
| `Gajjeralla` 无法考证，曾音译并标 Q3 | 用户确认为印度胡萝卜布丁（gajar halwa），锁定术语并改为 Q1 | 1 |
| **翻译阶段合计回填** | | **85 行** |

所有修正都落在块文件或部件文件上，再重建交付物；从未直接修改 `foods_zh.csv`。

### 5.2 独立审计修复（2026-12-16，167 行）

审计发现 165 条（S1 14 / S2 95 / S3 56），经主代理复核后除 B2 营养素命名 15 条暂缓（四库同步）
与 B3 元审计 8 条分别处置外，142 条语义/术语发现全部确认并合并实施：修改 10 个术语部件文件
共 74 处条目，新建 `data/_terms_extra14.tsv`（27 条），更新 `data/_context_dependent.tsv`
的 brown 规则，并通过 `backfill_audit.py` 回填 167 行（165 行改译文 + 2 行仅调整等级）。

| 修复类别 | 要点（代表 ID） | 影响行数 |
| --- | --- | --- |
| 英式菜品/食品误译 | Carbonnade of Beef→啤酒炖牛肉（carbonnade）（9019558）；Hot pot→炖锅（hot pot）（9019522）；Corned beef hash→咸牛肉炒土豆丁（hash）（9019572）；Laverbread→威尔士海藻酱（laverbread）（9015190）；Fruit pastilles→水果软糖（9017824）；Creme egg→奶油夹心巧克力蛋（Creme egg）（9017763）；Butteroil→无水黄油（butteroil）（9017001）；Dripping, beef→牛脂（dripping）（9017487）及 fried in beef dripping→用牛脂煎炸（9013613）；Beans, cluster→瓜尔豆（9013080）；Buckwheat, groats→荞麦米（9011006） | 11 |
| 虾/鱼/种属与地方食品 | Scampi 系列→裹面包屑海螯虾（scampi）（9016409、9016442、9016443）；Gourd, karela→苦瓜（9013252）；Fennel, Florence→球茎茴香（佛罗伦萨茴香）（9013241、9013542）；Currants→无核小葡萄干（9014074）；Currant buns→葡萄干小圆面包（2 行）；Coco fritters→芋头煎饼（coco）（9015722）；Red pea loaf→红芸豆烤糕（9015853） | Scampi 3 行；其余 1–2 行 |
| 汤/酱/菜名与称谓 | Pesto, red/green→红香蒜酱（red pesto）/青酱（pesto）（9017623、9017622）；Soup, minestrone→意式杂菜汤（9017711、9017810）；Chicken soup, cream of→奶油鸡汤（9017697）；Soup, instant, dried, as purchased→速溶汤，干制，按采购状态（9017653）；Blackcurrant juice drink/squash→黑醋栗果汁饮料/浓缩果汁（9017737、9017845）；chicken vindaloo→鸡肉文达卢（vindaloo）（9019567、9019568）；Whopper→皇堡（9019514）；咖喱秋葵（bhindi subji）（9015627） | 各 1–2 行 |
| 品种组合与头部词重复 | 棕色面粉口径（4 行：棕色面粉 2、棕色恰巴提面粉 1、普通白面粉 1）；哈斯鳄梨 2、维多利亚李 4、纳西梨 2、蜜瓜 2、瑞士甜菜 2、玉米笋 2、小黄瓜 2、四季豆 2、公爵夫人马铃薯 1、菠菜卷 1、坚果排 3、酥皮/海绵蛋糕挞壳 2 等 | 30+ 行 |
| 修饰语与称重短语 | with vegetable oil→加植物油（15）；in crumbs / coated in crumbs / coated with breadcrumbs / Whiting, in crumbs 等→裹面包屑（15 行含该词）；Crumble→酥粒（crumble）（9）；Rissoles→煎炸饼（rissole）（8）；Pakora/bhajia→帕科拉/巴吉（pakora/bhajia）（8）；Toad in the hole→面糊烤香肠（toad in the hole）（2）；cheese/fish/chicken/meat topped→奶酪/鱼/鸡肉/肉顶料（5）；oven ready→烤箱用（免油炸）（2）；flaky→千层酥皮（3 行含该词）；weighed with skin and top→连皮与冠芽称重；weighed with fat, skin and bone→连脂肪、皮与骨称重（2）；weighed with skin and bones→连骨连皮称重（5 行含该词）；made with lean lamb/pork→用瘦羊肉/瘦猪肉制作；with water→用水冲调；mashed with reduced fat spread→加减脂涂抹酱捣碎；fried, without fat→无油煎；grilled lean→烧烤，瘦 | 计入 165 行改译文 |
| 酒类/乳类/其他术语 | Milk, human, colostrum/transitional→人初乳/过渡期母乳（2）；Sherry, medium→雪莉酒，半甜（1）；Wine, rose/white, medium→半干（2）；40% volume→酒精度 40%（体积分数）（1）；Passion fruit juice→百香果汁；Tea, Chinese, leaves→中式散叶茶；Chicken, corn-fed, raw, skin only→鸡皮，玉米饲养，生的；stuffed with beef, rice and vegetables→以牛肉、米饭与蔬菜为馅；Meat samosas→肉馅咖喱角；Meat spread→肉涂抹酱；Stir-fry beef with green peppers and blackbean sauce→青椒豆豉酱炒牛肉；stir-fried with peppers in black bean sauce→配甜椒豆豉酱炒制；Bacon loin steaks→培根里脊排（bacon loin steaks） | 各 1–2 行 |
| 等级与 note 修正 | 9013315 Patra leaves、9013588 Matoki：Q1→Q2 并写 note；5 行 Q1 新增 note（9019522 hot pot、9019567/9019568 vindaloo、9019635/9019636 toad in the hole） | 2 行等级调整；5 行 note |
| **本轮合计** | 165 行改译文 + 2 行仅等级调整；术语层 74 处修订 + 新增 `_terms_extra14.tsv` 27 条 + brown 语境规则更新 | **167 行**（累计 85 + 167 = 252 行） |

所有审计修复先改 `chunks/foods_00N.zh.tsv`（`backfill_audit.py`）与 `data/_terms_*.tsv` 部件，
再经 `build_terminology.py`、`merge_translations.py` 重建交付物；审计报告见 `audit/AUDIT_REPORT.md`。

## 6. 跨块分歧分类

| 英文片段 | 出现 | 中文变体 | 判定 |
| --- | --- | --- | --- |
| `whole` | 9 | 整只(8) / 整果(1) | **语境相关**，符合 `data/_context_dependent.tsv` 的规则（禽畜→整只、柠檬→整果），保留 |
| `kofta` | 3 | 科夫塔肉丸(2) / 科夫塔丸(1) | **语境相关**：9015774 dudhi kofta 素食行（咖喱，瓠瓜（dudhi），科夫塔丸）与肉丸行（9019594、9019642）区分，保留 |

真实漂移 0 组。`check_cross_chunk.py` 共配对 6,020 组片段；其只对英文/中文逗号片段数相等的行配对
（审计时 822 行 / 28.5% 未进入配对），该局限及锁定术语由 `check_terminology_compliance.py`
合规重放兜底的情况见 `audit/AUDIT_REPORT.md` 第 7 节。

## 7. 源数据缺陷

- `9011913 Gajjeralla`：源词无法从公开资料考证，已由用户确认为印度胡萝卜布丁（gajar halwa），锁定为术语并定为 Q1。
- `9014272 Apple juice concentrate, unsweetened, commerical`：`commerical` 为源拼写错误，按「商业生产」处理。
- `9013329 Raddiccio, raw`：`Raddiccio`（radicchio 的误拼），按「红菊苣」处理。
- ``9013619 Potatoes, new, frozen, `roast' in corn oil``：源引号不配对（反引号 + 单引号），译文「新马铃薯，冷冻，用玉米油“烤”」按语义处理。
- `9014339、9014352、9014353 Melon, Canteloupe-type, …`：`Canteloupe` 拼写错误（Cantaloupe），译文「甜瓜，罗马甜瓜型…」未改源文。
- `9018164 Lamb, neck fillet, strips, stir-fried  in corn oil, lean`：`stir-fried` 与 `in` 之间双空格。
- `9018531 Pork, fillet medallions, grilled lean`：缺逗号（`grilled` 与 `lean` 粘连），按「烧烤，瘦」处理。
- `9019460 Stir-fry beef with green peppers and blackbean sauce, takeaway`：`blackbean` 为 `black bean` 拼写变体。
- 2 组源数据同名重复（`Beef, mince, stewed`、`Red snapper, flesh only, fried in blended oil, weighed with bones and skin`），各 2 行，属源数据重复，无需处理。

## 8. 跨库继承决策

- 优先级：AUSNUT 继承 < USDA 继承 < 手工部件 < `_terms_override_uk`；共 47 条覆盖记录（本轮未增减）。
- 英式语义覆盖 35 条：Biscuits 饼干、Potato chips 薯条、Marrow 菜瓜、Squash 南瓜、Courgette 西葫芦 等。
- 番荔枝属按物种区分：`Custard apple/Bullock's heart` → 牛心果，`Sugar apple` → 释迦果（对齐 USDA `sweetsop`）。
- 营养素 36 个：30 个继承 AUSNUT、5 个继承 USDA、`Chlorine, Cl` 为 CoFID 新增（氯（Cl））；5 个单位全部继承。
- 物种限定词遵循「移除重复头部名词」：`Cheese, Gruyere` → 格吕耶尔奶酪；`Pork, loin steaks` → 腰肉排（不译牛排）；`Chicken breast/steak` → 鸡胸肉排。
- 本轮审计新增/修订的食物术语均落在 CoFID 本地手工部件（74 处修订 + `_terms_extra14.tsv` 27 条），未改 AUSNUT/USDA 共享源表；营养素与单位映射保持不变。B2 提出的 15 条营养素国标命名差异涉及四库共享术语，暂缓四库同步（见 `audit/AUDIT_REPORT.md` 第 3.2 节）。

## 9. 复现命令

```bash
cd "Food Info Harmonized Dataset/CoFID/translation"
python3 build_terminology.py              # 由部件文件重建术语层（含覆盖门禁）
python3 backfill_audit.py                 # 本轮审计修复回填 167 行到 chunks（幂等）
python3 chunk_foods.py                    # 生成 chunks/foods_00N.tsv 与 MANIFEST.tsv
python3 verify_chunks.py [NNN]            # 逐块结构校验
python3 check_terminology_compliance.py   # 术语合规审计
python3 check_cross_chunk.py              # 跨块短语审计
python3 merge_translations.py             # 生成交付 CSV
python3 check_head_words.py               # 头部词扫描
python3 check_same_en.py                  # 同名唯一性
python3 review_duplicates.py              # 重复名三分类
python3 run_tests.py                      # 19 项不变量测试（无 pytest 时的 shim）
python3 verify_reproducible.py            # 交付物逐字节可重建
python3 audit/check_audit_coverage.py     # 审计 findings 覆盖/格式与源校验和
```

本环境无 Windows Python，命令通过 `wsl -e bash -lc '...'` 执行。

## 10. 未决事项

1. **B2 营养素命名（15 条：S2 7 / S3 8）**：涉及四库共享营养素术语的国标命名建议，需四库同步裁决，本轮未改动 `food_nutrients_zh.csv` 与营养素/单位术语表；清单见 `audit/findings_B2.tsv` 与 `audit/AUDIT_REPORT.md` 第 3.2 节。
2. **B3 元审计 8 条**：DESIGN.md 46→47（已修）、`EXPECTED_GRADES` 同步（已修）、头部词复核留痕（已补，见 `audit/AUDIT_REPORT.md` 第 6 节）、跨块配对盲区与解析缺陷（已文档化）；脚本退出码门禁（`merge_translations.py`、`check_terminology_compliance.py`）与不变量测试补充（数字白名单、拉丁残留、ASCII 引号、合规重放纳入测试）为后续加固建议，尚未实施。
3. **审计观察项与不确定项**：Q1/Q2 判级口径、英文 `and` 并列 50 行体例、`Baked beans, canned in barbecue sauce`、`Build-up powder`、`Sauce, Chinese cook in`、`Pilau, prawn`、`Ling/Coley/Pollock`、`Treacle tart`、`Tart, bakewell`、`Sauce, duck a l'orange`、`grilled crispy`、`9013574 Quorn as purchased` 等均记录在各 `audit_*.md` 与 `audit/AUDIT_REPORT.md` 第 8 节，未在本轮改动。
4. 根层 `README.md` 仍写「CoFID / Ciqual 待译」，与本分支状态不符；不在 `CoFID/translation/` 提交范围，未修改，建议合并前更新。
5. 工作区存在另一会话的未提交改动（`.workbuddy/`、Ciqual 审计脚本等）；本次提交只包含 CoFID 文件，未触碰这些改动。
6. `main` 分支仍停在初始化提交，各分支尚未合并。
