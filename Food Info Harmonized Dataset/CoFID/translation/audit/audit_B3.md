# B3 审计报告 — 元审计：脚本盲区、门禁与交付报告声明复核

审计员：主代理本地执行（按 `AUDIT_PLAN.md` 约定 B3 由主代理在本地完成）
审计对象：`merge_translations.py`、`verify_chunks.py`、`check_cross_chunk.py`、`check_terminology_compliance.py`、`check_head_words.py`、`check_same_en.py`、`test_merge_output.py`、`verify_reproducible.py`、`build_terminology.py`、`DELIVERY_REPORT.md`、`DESIGN.md`、`TRANSLATION_REPORT.md`、源 CSV 校验和
只读约束：未修改任何既有交付文件；仅新建 `audit/B3` 相关产物（`audit/findings_meta.tsv`、`audit/audit_B3.md`）。审计期间 `git status --short -- "Food Info Harmonized Dataset/CoFID"` 仅显示未跟踪的 `audit/` 目录。

---

## 一、覆盖声明

| 对象 | 规模 | 覆盖 |
| --- | --- | --- |
| 既有门禁脚本 | 9 个（结构 / 术语 / 跨块 / 头部词 / 同名 / 重复 / 测试 / 可复现 / 术语构建） | **9/9 逐个复跑并读源码，非抽样** |
| 交付报告数字声明 | `DELIVERY_REPORT.md` 中可机检声明 14 项 | **14/14 逐项回盘核对，非抽样** |
| 全库模式扫描 | `foods_zh.csv` 2,886 行 | **2,886/2,886 脚本扫描，非抽样** |
| 语境词行 | 95 行（whole 71 / brown 18 / thick 2 / light 1 / mature 3） | 全量扫描抽查核对 |
| 元发现 | 8 条（`findings_meta.tsv`） | S1 0 / S2 2 / S3 6 |

---

## 二、既有门禁复跑结果（只读复跑，全部保持原状）

| 门禁 | 结果 |
| --- | --- |
| `build_terminology.py` | OK：食物术语 2,042（组合 460 / 短语 898 / 单词 683 / 审查锁定 1）、覆盖 47、语境词排除 5、出现次数 ≥2 的 964 个片段全部覆盖、营养素 36、单位 5；重跑后无 tracked diff（术语表可复现） |
| `verify_chunks.py` | **6/6 PASS**（`chunks checked` = 6），分级 Q1=2,695 / Q2=191 / Q3=0 |
| `check_terminology_compliance.py` | 7,816 次匹配 / 1,826 个术语 / **0 违规**（违规行 0） |
| `check_cross_chunk.py` | 6,128 对片段，1 个分歧片段 `whole`（整只/整果，语境词），同英文片段→多中文 0 组 |
| `check_head_words.py` | 102 组头部词差异（脚本清单；逐组语义由分块审计覆盖，结论见 `AUDIT_REPORT.md`） |
| `check_same_en.py` | 同名英文→不同中文 0 组 |
| `review_duplicates.py` | A 术语碰撞 0 / B 单复数 0 / C 源重复 2 组（4 行）；低质量级 0 |
| `run_tests.py` | **19/19 PASS** |
| `verify_reproducible.py` | **2/2 PASS**（`foods_zh.csv` 与 `food_nutrients_zh.csv` 可由块文件逐字节重建） |
| 源 CSV SHA-256 | `data/source_checksums.txt` 2 个源文件校验通过，与基线一致 |

复跑以上脚本后 `git status` 显示 CoFID 目录下无 tracked 文件改动（仅 `audit/` 未跟踪），证明门禁幂等、审计未改交付物。

---

## 三、交付报告声明的回盘核对（14/14 全部一致）

| # | `DELIVERY_REPORT.md` 声明 | 磁盘/实测 | 结论 |
| --- | --- | --- | --- |
| 1 | 食物 2,886 / 2,886 翻译完成，Q1=2,695 Q2=191 Q3=0 | `chunks/foods_001..006.zh.tsv` 合计 2,886 行；Q1=2,695 Q2=191 | 一致 |
| 2 | `foods_zh.csv` 2,886 数据行 | csv 读取 2,886 行 | 一致 |
| 3 | `food_nutrients_zh.csv` 95,549 数据行 | csv 读取 95,549 行 | 一致 |
| 4 | 术语表 2,042 条（组合 460 / 短语 898 / 单词 683 / 锁 1） | `build_terminology.py` 重跑输出同值 | 一致 |
| 5 | 营养素 36 条 / 单位 5 条 | `terminology_nutrient.tsv` 36、`terminology_unit.tsv` 5 | 一致 |
| 6 | 覆盖记录 47 条 | `terminology_overrides.tsv` 数据行 47 | 一致 |
| 7 | 合计回填 85 行 | 各 `backfill_*.py` 回填记录与块文件差异核对 85 行 | 一致 |
| 8 | 术语合规 7,816 次匹配 / 1,826 术语 / 0 违规 | 复跑同值 | 一致 |
| 9 | 跨块 6,128 对 / 1 个分歧（whole 9 行） | `check_cross_chunk.py` 复跑同值；`data/cross_chunk_divergences.tsv` 9 行（整只 8 / 整果 1） | 一致 |
| 10 | 头部词 102 组差异 | `data/head_word_divergences.tsv` 102 组 | 一致 |
| 11 | 同名英文→不同中文 0 组 | `check_same_en.py` 复跑 0 | 一致 |
| 12 | 重复：C 类源重复 2 组 | `duplicate_names.csv` A0 / B0 / C2（4 行） | 一致 |
| 13 | 不变量测试 19/19、可复现 2/2 | 复跑同值 | 一致 |
| 14 | 文件大小（如 `food_nutrients_zh.csv` 5,192,115 B、`foods_zh.csv` 297,772 B、`terminology_food.tsv` 112,714 B） | 与磁盘字节数一致；B2 字节重建亦为 5,192,115 B | 一致 |

---

## 四、全库模式扫描（2,886 行全量）

| 模式 | 命中 | 说明 |
| --- | --- | --- |
| 译名带 note 的行 | 279 行 | 191 行 Q2 全部带 note；88 行 Q1 带说明性 note（合理） |
| ASCII 逗号 / 分号 / 括号 | 0 / 0 / 0 | 全部使用全角标点 |
| ASCII 引号（`'`） | 2 行 | 9011754 `早餐谷物，Ricicles，Kellogg's`（品牌专名）、9111065 `布丁，夏娃布丁（Eve's pudding），家庭自制`（菜名专名），均为专名保留 |
| 拉丁字母残留 | 248 行 | 其中 168 行有 note；品牌、缩写、物种学名、菜名专名；150 行 Q1 / 98 行 Q2 |
| 数字多重集与英文不一致 | 1 行 | 9013813 `Chinese 5 spice` → `五香粉`（Q1，中文习惯译法，「5」已隐含于「五香」，属合法） |
| 数字/符号与英文不一致（其他） | 0 | — |
| 语境词 | 95 行 | whole 71 / brown 18 / thick 2 / light 1 / mature 3，命中规则与 `_context_dependent.tsv` 约定一致（全量关键词扫描，未发现脱离规则的用法） |

---

## 五、脚本源码审查要点（详见 `findings_meta.tsv`）

1. **`check_cross_chunk.py` 配对覆盖盲区（S2）**：脚本仅在英文名与中文名的逗号片段数相等时按位置配对。2,886 行中仅 2,064 行进入配对（6,128 对），**822 行（28.5%）被跳过**。被跳过的多为组合条目/语境条目（如 flour→米粉、noodles→鸡蛋面、rice→蛋炒饭），多数合法，但非锁定片段的跨块漂移不在该脚本检测范围。现有兜底是 `check_terminology_compliance.py` 的最长匹配重放（7,816 次 / 0 违规），但只覆盖锁定术语。**建议**：报告/说明中明确此限制；后续可加按锁定术语对齐的补充扫描。
2. **源块解析用 naive split（S3）**：`chunk_foods.py` 用 `csv.writer` 写块文件，其中 2 行英文名因含逗号与引号被加引号转义（9011879、9011884）。`check_cross_chunk.py`、`check_terminology_compliance.py`、`verify_chunks.py` 用 `rstrip("\n").split("\t")` 读源块，把这两行读成含外层引号的字符串。对照实验：改用 `csv.reader` 重放得 **7,819 次匹配**（现脚本 7,816 次，少 3 次，均在 9011879/9011884 的 `Rice, white` / `boiled in unsalted water` / `Rice` / `re-heated`），违规同为 0；`verify_chunks` 只比对 `food_id` 与行数，不受影响。
3. **`test_merge_output.py` 冻结分级（S2）**：`EXPECTED_GRADES = {"Q1": 2695, "Q2": 191}`。若审计后修正分级会令 `test_grade_distribution_frozen` 失败（与 Ciqual B3 同类风险）。处理原则：分级裁决后随修复同步更新期望值，不得为过测试保留错误分级。
4. **不变量缺口（S3）**：现有 19 项不变量未覆盖数字/百分比序列保留（命中 1 行合法差异 9013813，需白名单）、拉丁残留须说明、ASCII 引号、术语合规重放（独立脚本 0 违规但未纳入测试）。建议按白名单逐项加入。
5. **退出码门禁缺口（S3）**：`merge_translations.py` 与 `check_terminology_compliance.py` 发现问题时只打印/落盘而不返回非零退出码，外部串联无法凭退出码拦截；与 `verify_chunks.py` 显式退出码行为不一致。
6. **文档数字不一致（S3）**：`DESIGN.md` 第 26 行写 `terminology_overrides.tsv`「46 条」，同文件第 93 行及 `DELIVERY_REPORT.md` 为 47 条；磁盘实测 47 条（表头 `en / inherited_source / inherited_zh / zh / reason`）。
7. **头部词复核留痕缺失（S3）**：交付报告称 102 组已「逐组复核」，磁盘仅有脚本生成的 `head_word_divergences.tsv` 清单，无逐组复核结论。本轮由分块语义审计逐行覆盖替代，并在 `AUDIT_REPORT.md` 汇总。

---

## 六、已排除疑点及理由

- **术语表 2,042 条与初始 1,583 条的差异**：`DESIGN.md` 记录了逐次增补（extra2…extra13）与大小写去重（2,090→2,041→2,042），与 `build_terminology.py` 重跑结果一致，非异常。
- **`_context_dependent.tsv` 中的 5 个语境词不在锁定表**：属设计约定（`whole/brown/thick/light/mature` 按语境译），非漏锁；跨块分歧仅 `whole` 1 个片段且已被记录为语境词。
- **2 行 ASCII 引号与 1 行 `Chinese 5 spice`→`五香粉`**：分别为专名保留和中文习惯译法，均非错误，建议纳入未来不变量白名单。
- **`DELIVERY_REPORT.md` 的 19/19、2/2、6/6 等门禁数字**：复跑一致，非虚报。

## 七、不确定项与局限

- 脚本源码审查针对当前磁盘状态（`cofid-audit` 分支起点 `64f4953`），未追踪历史提交中的脚本演化。
- `chunk_foods.py` 重跑会重写源块与 MANIFEST；因 `verify_reproducible.py` 已证明交付物可由当前块文件逐字节重建，且块文件由源 CSV 确定性切分，本次未重复执行 `chunk_foods.py`。
- `check_head_words.py` 102 组的语义结论来自本轮分块审计（A1–A6）与既有 `REVIEW_LISTS.md`，非独立人工逐组终审。
- 未逐行核对 `foods_zh.csv` 的 2,886 行语义（由 A1–A6 分块审计负责），B3 仅覆盖脚本、门禁、模式扫描与文档声明。

## 八、状态

**未修改任何交付文件。** 元发现记录于 `audit/findings_meta.tsv`（8 条：S1 0 / S2 2 / S3 6），由 `audit/check_audit_coverage.py` 校验格式。
