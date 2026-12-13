# Ciqual 食品数据库中文翻译 — 设计文档

- **状态**：方向已确认（用户选择「法语→中文」+「串行逐块 + 每块审批」+「新建 ciqual-translation 分支」）
- **输入**：`Ciqual/foods.csv`（3,442 行）、`Ciqual/food_nutrients.csv`（103,283 行）、`Ciqual/SOURCE.md`
- **方法来源**：Skill `food-db-translation`（量化 → 冻结术语 → 切块 → 子 agent 逐块 → 合并 → 审计 → 不变量测试）
- **术语一致性来源**：Skill `gb-standard-translation` 的 `terminology.md` 与 `GB_28050-2025.translation.md`（营养素中文命名的国标依据）
- **工程纪律来源**：Skill `superpowers`（先规格后计划、TDD、证据优于声称、完成前验证）

## 1. 目标与边界

### 1.1 目标

在不改动原始 CSV 的前提下，为 Ciqual 子集产出简体中文视图：

1. `foods_zh.csv` — 3,442 行：`food_id` + 中文名 + 法语原名 + 质量级 + 备注 + 原始元数据列；
2. `food_nutrients_zh.csv` — 103,283 行：中文营养素名 + 法语/英语列名 + 中文单位 + 原数值；
3. 冻结术语层（法语食物词 / 39 营养素 / 5 单位）；
4. 跨块分歧清单、头部词分歧清单、重复译名分类清单；
5. 不变量测试套件与交付报告 + 复现命令。

### 1.2 明确不翻译（数据保全边界）

| 字段 | 处理 | 理由 |
| --- | --- | --- |
| `food_id` | 原样保留 | 主键，与营养表连接键 |
| `amount_per_100g` | 原样保留 | 数值；重新格式化即失去科学含义 |
| `nutrient_count` / `food_category_id` / `publication_date` | 原样保留 | 数值/编码/日期 |
| `source_database`（`Ciqual (France)`） | 原样保留 | 数据库专名 |
| 单位代码 `G/MG/UG/KCAL/kJ` | 原样保留代码，另加 `unit_zh` 释义列 | 代码属数据字典 |
| 营养素英文名 | `nutrient_name_en` 列原样保留 | 检索与跨库合并需要 |

### 1.3 关键前提

| 编号 | 前提 | 依据 |
| --- | --- | --- |
| A1 | 目标语言为**简体中文** | 工作区中文语境，与三个兄弟库交付一致 |
| A2 | 交付形态为**中文 CSV 双文件**，原语言列并列保留 | 与 USDA/AUSNUT/CoFID 交付同构，便于四库合并 |
| A3 | 食物名由子 agent **语义翻译**，不使用规则引擎拼装 | Skill 明令：组合式拼装在真实食物名上不可读（USDA 已证伪） |
| A4 | 营养素名与单位由脚本套用术语表 | 封闭词表，模型翻译会产生跨块漂移 |
| A5 | **源语言为法语**，非英语 | 实测 3,442 个 `food_name` 全为法语，见样本 `Pastis`、`Eau de vie de fruits`、`Saucisse de volaille type knack (contenant du soja), préemballée` |

## 2. 数据画像（实测，均以 Python `csv` 模块解析）

| 层 | 规模 | 说明 |
| --- | --- | --- |
| 食物名 | 3,442 行，distinct 3,442 | 无重复、无空值 |
| 营养素名 | 39 个 distinct | 103,283 行营养值共用 |
| 单位代码 | 5 个（`G`/`MG`/`UG`/`KCAL`/`kJ`） | 无大小写变体 |
| 命名结构 | 逗号分隔限定语；1 段 609 条、2 段 1,531 条、3 段 817 条，最多 9 段 | 头部词 2,196 个不同值 |
| 词汇覆盖 | 2,291 个不同词；top 100 覆盖 58.2%，top 500 覆盖 84.1%，top 700 覆盖 88.4% | term-driven 语料，适合术语层引导 |
| 元数据空列 | `name_language` / `countries` / `food_category_id` / `publication_date` 全空 | 分类名称表未随数据发布 |
| 源文件 SHA-256 | 见 `data/source_checksums.txt` | 交付测试必须证明未改动 |

### 2.1 Ciqual 特有数据结构缺陷：内嵌换行

| 现象 | 数量 | 处理 |
| --- | --- | --- |
| `food_name` 字段内含 `\n`（如 `…au soja,\npréemballée`） | **866**（25.2%） | 在**切块工作文件**中把 `\n` 规范化为单个空格；源 CSV 不动 |
| 字段内含双引号 `"` | 27 | `csv.writer` 按 `QUOTE_MINIMAL` 正确转义，无需特判 |
| 字段内含 `\t` | 0 | 无制表符冲突 |
| 字段内含 `\r` | 0 | 无 CRLF 冲突 |

**为何必须规范化**：技能自带的 `verify_chunks.py` / `check_cross_chunk.py` 用
`[line.rstrip('\n').split('\t') for line in …]` 逐行读取源块；若块文件保留内嵌换行，一个逻辑行会
跨成两个物理行，导致行数/ID 顺序校验假失败。规范化只作用于 `chunks/foods_00N.tsv`（翻译工作
文件的输入），`foods_zh.csv` 的 `food_name_fr` 列仍由 `merge_chunks.py` 从源 CSV 逐字复制，
原换行完整保留在交付物中。此决策记入交付报告「修正表」。

### 2.2 法语命名风险（不得沿用兄弟库英语译法）

| 法语词/短语 | 建议中文 | 风险说明 |
| --- | --- | --- |
| `Biscuit` | 饼干 | 法语 biscuit 即英语 cookie，非美式 quick bread；不得沿用 USDA「比司吉」 |
| `Crème` | 奶油/酸奶（按语境） | `crème glacée` 冰淇淋、`crème de cassis` 黑加仑利口酒、`crème dessert` 甜品布丁 |
| `Eau de vie` | 生命之水（蒸馏酒） | 法国蒸馏酒专名，非「生活用水」 |
| `Fromage blanc` | 白奶酪 | 与 `spécialité laitière` 乳制品 variants 区分 |
| `Préemballé(e)` | 预包装食品 | 高频（480 条含词形），统一译法 |
| `Appertisé(e)` | 罐藏（热处理） | 法语专有工艺词，非「罐装」简单等同 |
| `Viande / Chair` | 肉 / 果肉 | `chair` 在水果语境指果肉 |
| `Peau` | 皮 | 果蔬皮 vs 禽畜皮，按语境 |
| `Sec / sèche` | 干 / 干的 | `pâtes sèches` 干意面、`lait sec` 奶粉 |
| `Lait fermenté` | 发酵乳 | 与 `yaourt` 酸奶区分或合并，需冻结 |
| `Moyen(ne)` | 中 | `de moyenne teneur` 中等含量 |
| 品牌/产区专名（`St-Géron`、`Marsala`、`Sangria`、`Martinique`） | 原样保留 + 备注 | 音译或保留，Q2 |

## 3. 术语层

### 3.1 营养素（39 条）—— 跨库继承 + 国标依据

38/39 营养素名与 5/5 单位直承 `USDA/translation/data/terminology_*.tsv`（同一套 Food Info
harmonized 英文词表）。唯一新增：

| 英文 | 中文 | 决策依据 |
| --- | --- | --- |
| `Chlorine, Cl` | 氯（Cl） | USDA/AUSNUT/CoFID 三库均无此条；CoFID 设计已判定为「氯（Cl）」，沿用保持四库一致 |

营养素中文命名遵循 `gb-standard-translation` 的国标依据：能量、蛋白质、脂肪/脂肪酸、
碳水化合物（差值法）、糖、钠、膳食纤维等译法与 GB 28050-2025 定义一致
（见 `GB_28050-2025.translation.md` 的 G28050-0035/0040/0044/0046 等条目）。

### 3.2 单位（5 条）

`G`→克、`MG`→毫克、`UG`→微克、`KCAL`→千卡、`kJ`→千焦，全部继承 USDA 既有译法。

### 3.3 食物术语层（法语→中文）

| 文件 | 列 | 说明 |
| --- | --- | --- |
| `data/terminology_food.tsv` | `en, zh, category, match_type` | 合并表；`en` 列名沿用 schema 以兼容通用脚本，实际存**法语**词 |
| `data/_terms_head.tsv` | 同上 | 头部食物名词（主体） |
| `data/_terms_mod.tsv` | 同上 | 修饰语（生/熟/包装/脂含量等） |
| `data/_terms_phrase.tsv` | 同上 | 多词短语与逗号组合 |
| `data/_terms_extra*.tsv` | 同上 | 逐块新增术语（追加，不手改合并表） |

**构建优先级**：手工部件（`_terms_head` + `_terms_mod` + `_terms_phrase` + `_terms_extra*`）
→ 冲突检测 → 合并为 `terminology_food.tsv`。同一法语 `en` 译法冲突 → 构建失败。

**覆盖门禁**：出现次数 ≥ 5 的法语片段必须全部有条目，或在 `data/_context_dependent.tsv`
显式排除；`build_terminology.py` 打印 coverage PASS 方可派第 1 块。

### 3.4 规则冻结声明

核心判决在**第 1 块派发前**写入术语层；其后每块新增术语在下一块派发前经
「追加 part 文件 → 重建 → 回填已完成块 → 重跑门禁」冻结。禁止直接改合并表或 `foods_zh.csv`。

## 4. 目录与产物

```
Ciqual/
├── foods.csv, food_nutrients.csv, SOURCE.md          # 只读
└── translation/
    ├── DESIGN.md / PLAN.md / DELIVERY_REPORT.md
    ├── build_terminology.py       # 术语层重建（含覆盖门禁）
    ├── chunk_foods.py             # 切块（含 \n→空格 规范化）
    ├── merge_chunks.py            # 合并为中文 CSV
    ├── verify_chunks.py           # 逐块结构校验
    ├── check_cross_chunk.py       # 跨块短语分歧审计
    ├── check_head_words.py        # 头部词分歧扫描
    ├── test_merge_output.py       # 不变量测试
    ├── data/
    │   ├── source_checksums.txt
    │   ├── terminology_{food,nutrient,unit}.tsv
    │   ├── _terms_*.tsv / _context_dependent.tsv
    │   ├── cross_chunk_divergences.tsv / head_word_divergences.tsv
    │   └── duplicate_names.csv
    └── chunks/
        ├── MANIFEST.tsv
        ├── foods_001.tsv … foods_007.tsv
        └── foods_001.zh.tsv … foods_007.zh.tsv
```

## 5. 关键决策

### 决策 1：法语直译中文（用户已选）

不生成中间英语层。代价：无法复用兄弟库的英语食物术语表；收益：避免二次语义漂移。
营养素/单位层因是 harmonized 英文词表，仍可继承。

### 决策 2：串行逐块 + 每块审批（用户已选）

每块派一个全新子 agent，主 agent 独立校验磁盘产出后才报告并停下等批准。
理由：术语漂移在串行下可即时发现；并行会放大跨块不一致（Skill 硬规则 6）。

### 决策 3：内嵌换行在块文件中规范化

`\n` → 单个空格，仅作用于 `chunks/*.tsv`；交付 CSV 的 `food_name_fr` 保留原文。
理由见 §2.1。

### 决策 4：不改写原始 CSV

所有产物写入 `translation/`，源文件字节不变，测试中以逐行比对与 SHA-256 证明。

### 决策 5：质量级自评 + 冻结断言

`Q1` 全部实词确定 / `Q2` 主体译出、专名保留原文 / `Q3` 多处不确定。
分布写入测试，阻止后续静默降级。

### 决策 6：隔离分支

新建 `ciqual-translation` 分支（从 `cofid-translation` HEAD），与其余三库的提交历史隔离；
`.qoder/` 为既有未跟踪缓存，不动、不提交。

## 6. 验收标准

1. `foods_zh.csv` 行数 = 3,442，`food_id` 顺序与源表逐行一致，ID 唯一；
2. `food_nutrients_zh.csv` 行数 = 103,283，`amount_per_100g` 逐行与原值字节一致；
3. 中文译名无空值；质量级仅 `Q1/Q2/Q3`；元数据列逐行未改动；
4. 39 个营养素名与 5 个单位 100% 有中文释义，零未映射项；
5. 7 块逐块校验通过（行数 / ID 顺序 / 4 列 / 空译文 / 质量级 / 无 BOM / 无半角逗号）；
6. 跨块审计的真实漂移已修复并留痕；头部词扫描的物种/类别错译已修复；
7. `python -m pytest test_merge_output.py -q` 全绿；
8. 交付报告披露质量分布、重复名三类计数、源数据缺陷、换行修正表与复现命令。

## 7. superpowers 纪律落实

| 纪律 | 落实 | 偏离 |
| --- | --- | --- |
| 先规格后计划 | 本文件 → `PLAN.md` → 执行 | 无 |
| 隔离工作区 | git 分支 `ciqual-translation` + `translation/` 目录隔离，源 CSV 只读 | 未用 worktree（用户选分支） |
| TDD | 先写 `test_merge_output.py` 并跑出 RED（产物不存在）→ 实施 → GREEN | 测试针对交付产物而非单元函数，因本任务是数据管线 |
| YAGNI | 只建 3 张术语表 + 7 块 + 2 份 CSV + 审计清单，不建通用框架 | 无 |
| 每任务可验证 | PLAN 每任务附验证命令 | 无 |
| 证据优于声称 | 子 agent 自检视为「声称」；主 agent 独立复验磁盘文件 | 无 |
