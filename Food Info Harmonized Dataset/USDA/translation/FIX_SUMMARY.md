# USDA 译文修复与校验总结

> 范围：`Food Info Harmonized Dataset/USDA/translation/`
> 结论：修复全部经 chunk 落盘并重新合并，四道门禁全绿；剩余问题均为已量化的暂缓项。
> 详细逐条记录见 `DELIVERY_REPORT.md` 第六、八、九、十节。

---

## 一、修复批次与提交

| 提交 | 批次 | 规则表 | 改动行数 | 质量级变动 |
| --- | --- | --- | --- | --- |
| `ca8ba46` | 历史 49 处修复回灌到 chunk（修复规则 12 违规） | `fix_known_issues.py` + `backport_to_chunks.py` | 101 个字段值 / 17 个 chunk | Q3 26 → 0 |
| `98738f6` | 深度审查：误译与未译 | `data/fix_audit.tsv`（75 条） | 397 | 0 |
| `df4a184` | 同名多译统一（71 组 → 0） | `data/fix_dups.tsv`（93 条） | 123 | 0 |
| `55ebeed` | Egg, white 系列补齐 + 术语层同步 | `data/fix_dups2.tsv`（1 条） | 4 | 0 |
| `82076bf` | 交付报告补齐、暂缓项明细与审计脚本入库 | — | 0 | 0 |

397 行审查修复的构成：物种/品种与菜品错译 176、未翻译（英文残留）157、
术语统一与跨块异译 53、部位错译（猪排/火腿排）11。

术语层同步（防止重新翻译时回归）：`data/make_food_terms.py` 新增 69 条审查锁定条目，
修正 `junior`（58 行未译的根因）、`egg white`、`scallop`，925 → 994 条。

## 二、校验结果

| 门禁 | 命令 | 结果 |
| --- | --- | --- |
| 可复现 | `verify_reproducible.py` | 2/2：交付物可由 chunk 逐字节重建（foods `db581e3e8615ec9d`、nutrients `6c605b9630b38677`） |
| 逐块结构 | `verify_chunks.py` | 28/28 块 PASS，13,658 行 |
| 修复后校验 | `verify_fix.py` | 16/16 |
| 同名多译 | `check_same_en.py` | 0 组（修复前 71 组）；单复数折叠后 17 组，属 B 类 |
| 不变量测试 | `run_tests.py` | 19/19 |
| 合并 | `merge_translations.py` | problems = 0 |

质量分布：Q1 11,883（87.0%）、Q2 1,775（13.0%）、Q3 0。
源 CSV 未改动（测试内含 SHA-256 基线比对）。

## 三、纪律补记

`fix_known_issues.py` 曾直接改写 `foods_zh.csv`，违反「译文真源是 chunk」。
已用 `backport_to_chunks.py` 回灌（逐行以未改动的 `../foods.csv` 英文名做护栏），
重新合并后与修复版逐字节一致；`verify_reproducible.py` 自此作为交付门禁。

## 四、暂缓项（留待四库合并统一口径）

| 暂缓项 | 规模 | 明细 |
| --- | --- | --- |
| 品牌 / 专名保留拉丁字母 | 1,613 行含拉丁字母，9 行完全无汉字 | 纯品牌名（McDONALD'S、Whopper、Pocky 等） |
| 跨块片段异译 | 400 组 | `data/cross_chunk_divergences.tsv` |
| 首词异译 | 88 组 | `data/head_word_divergences.tsv` |
| `reduced fat` 两种译法 | 低脂 100 / 减脂 18（均为 2% 乳脂奶制品） | 行业惯用「减脂（2%）」 |
| `Egg white` / `Egg, white` 拼写差异 | 蛋白 18 / 蛋清 12 | 英文写法不同，非同名多译 |
| 单复数折叠后同名多译 | 17 组 | `Nectarine` / `Nectarines` |
| 源数据拼写错误 | 2 处 | `Bluberries`、`Turrnip greens`（源文件未改） |

## 五、复现

```bash
cd "Food Info Harmonized Dataset/USDA/translation"

python merge_translations.py        # 合并 28 块 → 两份中文 CSV
python verify_reproducible.py       # 门禁：交付物可由 chunk 逐字节重建
python verify_fix.py                # 16 项修复后校验
python check_same_en.py             # 门禁：同名多译必须为 0
python run_tests.py                 # 19 项不变量测试（pytest shim）
python gen_review_lists.py          # 复核清单
python check_cross_chunk.py         # 暂缓项：跨块片段分歧
python check_head_words.py          # 暂缓项：首词分歧

# 新增修复的标准流程：先看影响面，再落盘
python apply_fixes.py data/<规则表>.tsv --dry-run
python data/make_food_terms.py      # 术语层改动后必须重建
```
