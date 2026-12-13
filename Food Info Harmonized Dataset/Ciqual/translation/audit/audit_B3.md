# B3 — 元审计：脚本、测试与既有清单（主代理执行）

> 原派发的 B3 子代理因 429 额度耗尽失败，未产出 findings 与 md，但留下了只读探测脚本 `audit/b3_check.py`。本项由主代理运行该脚本并逐项复核，不视为子代理自检。

## 覆盖声明

读取并复核：`merge_chunks.py`、`verify_chunks.py`、`test_merge_output.py`、`check_cross_chunk.py`、`check_head_words.py`、`review_duplicates.py`、`DELIVERY_REPORT.md`、`REVIEW_LISTS.md`、`data/cross_chunk_divergences.tsv`、`data/head_word_divergences.tsv`、`data/duplicate_names.csv`。

执行 `python audit/b3_check.py`，共 10 组复算，全部只读。

## 计数

S1 3 / S2 6 / S3 2，共 11 条。

## 核心结论

### 1. 脚本盲区

- **`check_cross_chunk.py` 丢弃 744/3,442 行（21.6%）**：按逗号切分后，法语片段数与中文片段数不等即跳过。这是 `20011109 allégée en matière grasse (25 à 50% d'huile)` 漏检的根因，也是「53 组分歧全部合理」这一结论可信度不足的原因。修复方向是规范化片段后再对齐，并把丢弃行单列。
- **缺少反向撞名检测**：脚本只查「同法语→不同中文」，不查「不同法语→相同中文」，`REVIEW_LISTS.md` 的 8 组撞名靠另一个脚本才被发现。
- **`check_head_words.py` 产物已过期**：磁盘 29 组，当前译名重算 28 组；失效组为 `plat légumes`（块 7 回填后不再分歧）。

### 2. 既有清单结论错误

`REVIEW_LISTS.md` 将 `20010033 Crevette bouquet, sauvage, cuite` 与 `20010100 Crevette sauvage, cuite` 判为「可保留的同义变体」。两行中文名逐字相同「野生虾，熟制」，而前者丢失了物种限定词 `bouquet`（Palaemon serratus，长臂虾/褐虾），note 自承未译。应改判为漏译。这是「按中文名是否相同来分类」的方法论缺陷：它只能发现撞名，不能发现限定词丢失。

### 3. 交付报告与磁盘不符

- 报告第 82–83 行声称块 6 的 9 行、块 5 的 1 行已回填为「烤制/熟制（烤箱）」；磁盘复跑仍有 9 行「烤制/烤箱烤制」+ 1 行「烤制/烤箱熟制」。
- 报告第 141 行只记录块 3 的 11 行 ASCII 引号；磁盘实际 14 行，另有块 4 的 3 行。
- 报告第 13 行写「38 次提交」，交付时实际 39 次。
- 报告引用的头部词 29 组为过期数字。

### 4. 测试断言问题

- `test_merge_output.py` 冻结质量分布（Q1 2168 / Q2 1274 / Q3 0），导致分级错误无法通过测试修正。块 001/005/007 均指出存在「译名完整、仅带解释性 note」却标 Q2 的行。**须先由用户裁决分级口径，再同步调整测试**，不得为过测试保留错误分级。
- 建议新增但当前缺失的不变量：法语数字/百分比序列保留（带白名单）、译名Latin字母与 note/Q2 的对应关系、反向撞名、ASCII 引号/BOM/CRLF、术语锁定值抽样。

### 5. 数值保真（正面结论）

B2 已独立证明 `food_nutrients_zh.csv` 103,283 行的 `food_id`、`nutrient_name_en`、`unit`、`amount_per_100g` 与源文件逐行一致，且字节级重建完全一致。B3 复核一致。此项无缺陷。

## 已排除的疑点

- `20001015 Marsala → Marsala` 虽译名等于原名，但有 Q2 + note 说明专名保留，符合规则。
- 5 行数字序列差异（`1er → 一段`、`4 saisons → 四季` 等）属中文习惯转换，不是数字漏译；若新增不变量必须配白名单。

## 局限

- 未逐行检查 6,190 组分歧的合理性，只验证了脚本的丢弃率与结论的充分性。
- 未对 `merge_chunks.py` 做注入式测试（只读约束下不生成测试数据）。
