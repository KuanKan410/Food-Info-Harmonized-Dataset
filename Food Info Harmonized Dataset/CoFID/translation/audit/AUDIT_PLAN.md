# CoFID 中文翻译 — 分块语义审计计划

> 分支：`cofid-audit`（从 `main` / `64f4953` 切出）。
> 审计对象：`foods_zh.csv`（2,886 条食物名）、`food_nutrients_zh.csv`（95,549 行）、
> 术语层（食物 2,042 条 + 营养素 36 条 + 单位 5 条）、合并/校验脚本与既有审计清单。
> 既有门禁（`verify_chunks.py` 6/6、`run_tests.py` 19/19、`verify_reproducible.py` 2/2、
> `check_terminology_compliance.py` 0 违规）只能证明结构与术语合规，不能证明语义正确；
> 本轮补齐语义层面的独立审计。

## 一、审计目标

1. 逐行语义正确性（误译 / 漏译 / 增译）
2. 修饰语完整性（生/熟、烹调方式、去皮/沥干/罐装、无盐/减脂/强化、称重方式等）
3. 物种与部位匹配（鱼种、禽畜部位、奶酪品种、蔬菜水果物种）
4. 英式食品名语义（courgette / swede / mince / chips / biscuit / pudding 等）
5. 术语表条目本身的专业准确性（2,042 条）
6. 营养素中文名与国标通用名的吻合度（36 + 5）
7. 质量级与 note 的恰当性（Q1 / Q2 / Q3）
8. 残留英语普通词、数字与符号保留、标点格式
9. 合并脚本、不变量测试与既有清单的盲区（元审计）
10. 全库模式化扫描（脚本兜底）：数字、括号、拉丁残留、术语合规重放

## 二、代理分工（3 波）

| 波次 | 代理 | 对象 | 规模 |
| --- | --- | --- | --- |
| 1 | A1–A3 | 块 001–003：源块与译文块逐行对照 | 500 × 3 |
| 2 | A4–A6 | 块 004–006 | 500 / 500 / 386 |
| 3 | B1a / B1b | `data/terminology_food.tsv` 条目审计（按 `en` 排序对半） | 1,021 × 2 |
| 3 | B2 | 营养素 36 + 单位 5，对照 GB 28050 / 通用名；复核映射覆盖 | 41 |
| 3 | B3 | 合并/校验脚本盲区、既有清单与交付报告声明复核（主代理本地完成） | — |
| — | 主代理 | 全库模式扫描、findings 复核、`AUDIT_REPORT.md` | 2,886 行 |

## 三、逐行检查清单

1. **语义**：每个英文实词是否有对应中文；有无误译、增译、漏译。
2. **修饰语**：生/熟、烹调方式、去皮/沥干/罐藏、无盐/减脂/强化、称重方式、产地是否完整。
3. **物种与部位**：鱼种、禽畜部位、奶酪品种、蔬菜水果物种、品种名是否错配。
4. **术语一致性**：与冻结术语表冲突（含组合条目最长匹配）；块内同一英文片段出现不同译法。
5. **数字与符号**：百分比、含量、规格、编号、品牌名保留是否正确。
6. **残留英语**：普通词未翻译（专名、品牌名、拉丁学名保留合规，须有 note 或约定依据）。
7. **格式**：半角逗号、ASCII 括号/引号、多余空格、全角括号配对。
8. **质量级与 note**：Q1/Q2/Q3 判定是否恰当；Q2 是否带 note；note 是否对应。

## 四、输出契约（代理只允许写 `translation/audit/`）

`audit/findings_00N.tsv`（或 `findings_B1a.tsv` 等），UTF-8 无 BOM，Tab 分隔，`\n` 换行，
字段内不得含 Tab 或换行，表头精确为：

```
food_id	food_name_en	food_name_zh	issue_type	severity	evidence	suggested_fix	confidence
```

- 术语表审计（B1a/B1b）无 `food_id`，首列用 `term_en`，第二列用 `term_zh`，其余列规格相同：
  `term_en	term_zh	issue_type	severity	evidence	suggested_fix	confidence`（7 列）。
- `issue_type`：误译 / 漏译 / 增译 / 修饰语缺失 / 物种部位错配 / 术语不一致 /
  数字符号错误 / 残留英语 / 标点格式 / 质量级不当 / note 不当 / 疑似源文缺陷 / 术语表错误
- `severity`：**S1** 影响食物身份或营养语义（须修）；**S2** 措辞或一致性（建议修）；
  **S3** 观感（可不修）
- `confidence`：high / medium / low

`audit/audit_00N.md`：覆盖声明（必须写明「全量 N/N 行，非抽样」并按 100 行一批记录 ID 范围）、
检查方法、按 severity / issue_type 的计数、详细发现、**已排除疑点及理由**、不确定项、局限。

## 五、硬性约束

1. **只读**：代理禁止修改任何现有文件；禁止 `git add / commit / checkout / reset / stash`；
   只允许在 `audit/` 下新建 findings 与 audit 报告文件。
2. **全量覆盖**：不得抽样；行数须与 `chunks/MANIFEST.tsv` 一致（B1 两半合计 2,042 条）。
3. **排除清单**：`data/cross_chunk_divergences.tsv`、`data/head_word_divergences.tsv`、
   `REVIEW_LISTS.md`、`DELIVERY_REPORT.md`、`DESIGN.md` 中已判定为「合理变体 / 已修正」的条目
   不重复上报；若认为既有判定有误，须按 S1 上报并给出理由。
4. **证据要求**：每条 S1/S2 必须同时给出英文原文、中文译文、具体错点，三者缺一不予受理。
5. **纯风格偏好**不得作为 S1/S2 上报；仅当现有译法有误或与术语表冲突时才提出替换。

## 六、主代理职责

1. 每波结束后逐条读磁盘复核：S1/S2 全量复核，S3 抽查；判定为 **确认 / 驳回（附理由）/ 待裁决**。
2. 运行 `audit/check_audit_coverage.py`：findings 中每个 `food_id` 必须存在于 `foods_zh.csv`
   且归属对应块；每块覆盖声明行数 = MANIFEST；`severity` / `issue_type` 取值合法；无重复记录。
3. 用 `git status` 证明审计全程未改动交付文件（源 CSV SHA-256 与基线一致）。
4. 产出 `audit/AUDIT_REPORT.md`：按块 / 类型 / 严重度统计、驳回清单、建议修复清单、审计局限。
5. 若本轮直接执行修复：沿用既有纪律——改 `chunks/*.zh.tsv`（经 backfill 脚本）→
   `merge_translations.py` → `verify_chunks.py` → `run_tests.py` → `verify_reproducible.py` →
   同步术语层部件与 `build_terminology.py` → 提交；修复明细写入交付报告。

## 七、Git 策略

- 分支 `cofid-audit`；每波完成提交一次审计产物；不改写历史。
- 另一会话未提交的 `.workbuddy/`、`.qoder/`、Ciqual/AUSNUT 审计脚本等保持未跟踪/未暂存，
  本分支只提交 `Food Info Harmonized Dataset/CoFID/translation/` 下的路径。

## 八、已知局限

- 子代理的英语食品专业词判断可能出错，低置信度条目单列，不直接进入修复清单。
- 500 行/代理的全量阅读存在注意力衰减，以「分批 + 覆盖声明」缓解。
- 审计结论为「代理判断 + 主代理复核」，不等同于英国食品标准局级人工审校；
  建议对 S1 清单做人工终审。
- 无法访问 CoFID 原始发布机构页面逐条比对，物种/术语依据以公开词典、百科与本地 GB 文本为主。

## 九、进度

| 阶段 | 状态 |
| --- | --- |
| 建分支 + 计划落盘 | 已完成 |
| 波 1：块 001–003 | 已完成（A1 10 条 / A2 12 条 / A3 27 条） |
| 波 2：块 004–006 | 已完成（A4 12 条 / A5 9 条 / A6 21 条） |
| 波 3：术语表 / 营养素 / 元审计 / 模式扫描 | 已完成（B1a 27 条、B1b 24 条、B2 15 条、B3/meta 8 条） |
| 主代理复核、统一修复与 `AUDIT_REPORT.md` | 已完成：见 `audit/AUDIT_REPORT.md`；142 条语义/术语发现确认并合并实施（74 处术语部件修订 + `_terms_extra14.tsv` 27 条 + 167 行回填 + 2 行等级调整），修复后全部门禁通过 |

审计快照（`audit_00N.md`、`audit_B*.md`、`findings_*.tsv`）记录审计执行时的状态（食物术语 2,042 条、
Q1 2,695 / Q2 191、翻译阶段回填 85 行）；修复后的最终状态为食物术语 2,069 条、Q1 2,693 / Q2 193、
累计回填 252 行，最终数字以 `audit/AUDIT_REPORT.md`、`DELIVERY_REPORT.md` 与磁盘交付物为准。
