# CoFID 简体中文翻译交付报告

## 1. 交付文件

| 文件 | 大小 | 说明 |
| --- | --- | --- |
| `foods_zh.csv` | 297,772 B | 2,886 行，源顺序，保留 `food_name_en` 与全部元数据列 |
| `food_nutrients_zh.csv` | 5,192,115 B | 95,549 行，营养素与单位经术语表映射，数值逐行复制 |
| `data/terminology_food.tsv` | 112,714 B | 2,042 条食物术语（组合 460 / 短语 898 / 单词 683 / 审查锁定 1） |
| `data/terminology_nutrient.tsv` | 1,446 B | 36 个营养素 |
| `data/terminology_unit.tsv` | 54 B | 5 个单位 |
| `data/terminology_overrides.tsv` | 3,753 B | 47 条覆盖记录（含原因） |
| `chunks/foods_001..006.zh.tsv` | — | 译文真源；交付物由它们重建 |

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
| 002 | 500 | 474 | 26 | 0 |
| 003 | 500 | 421 | 79 | 0 |
| 004 | 500 | 482 | 18 | 0 |
| 005 | 500 | 500 | 0 | 0 |
| 006 | 386 | 373 | 13 | 0 |
| **合计** | **2,886** | **2,695（93.4%）** | **191（6.6%）** | **0** |

等级分布已冻结在 `test_merge_output.py` 的 `EXPECTED_GRADES`，任何降级都会让测试失败。

## 4. 验证证据

| 门禁 | 结果 |
| --- | --- |
| 逐块结构校验 `verify_chunks.py` | 6/6 PASS（行数、id 顺序、4 列、无空译文、等级合法、无 BOM/CRLF、无半角逗号） |
| 术语合规审计 `check_terminology_compliance.py` | 7,816 次术语匹配 / 1,826 个术语，**0 违规** |
| 跨块短语审计 `check_cross_chunk.py` | 6,128 组片段配对，1 组分歧（语境词，见第 6 节）；同名英文不同中文 0 组 |
| 头部词扫描 `check_head_words.py` | 102 组差异，逐组复核，均为品类/品种差异，无物种错配 |
| 同名唯一性 `check_same_en.py` | 0 组（单复数折叠后仍为 0） |
| 重复名分类 `review_duplicates.py` | A 术语碰撞 0 组 / B 单复数 0 组 / C 源数据同名 2 组 4 行；Q3 待精修 0 行 |
| 不变量测试 `run_tests.py` | **19/19 PASS**（含逐行数值比对、等级分布冻结、源文件校验和） |
| 可复现性 `verify_reproducible.py` | 2/2 交付物重新合并后逐字节一致 |

## 5. 修正表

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
| **合计回填** | | **85 行** |

所有修正都落在块文件或部件文件上，再重建交付物；从未直接修改 `foods_zh.csv`。

## 6. 跨块分歧分类

| 英文片段 | 出现 | 中文变体 | 判定 |
| --- | --- | --- | --- |
| `whole` | 9 | 整只(8) / 整果(1) | **语境相关**，符合 `data/_context_dependent.tsv` 的规则（禽畜→整只、柠檬→整果），保留 |

真实漂移 0 组。

## 7. 源数据缺陷

- `9011913 Gajjeralla`：源词无法从公开资料考证，已由用户确认为印度胡萝卜布丁（gajar halwa），锁定为术语并定为 Q1。
- `Apple juice concentrate, unsweetened, commerical`：`commerical` 为源拼写错误，按「商业生产」处理。
- `Raddiccio`（radicchio 的误拼）：按「红菊苣」处理。
- 2 组源数据同名重复（`Beef, mince, stewed`、`Red snapper, flesh only, fried in blended oil, weighed with bones and skin`），各 2 行，属源数据重复，无需处理。

## 8. 跨库继承决策

- 优先级：AUSNUT 继承 < USDA 继承 < 手工部件 < `_terms_override_uk`；共 47 条覆盖记录。
- 英式语义覆盖 35 条：Biscuits 饼干、Potato chips 薯条、Marrow 菜瓜、Squash 南瓜、Courgette 西葫芦 等。
- 番荔枝属按物种区分：`Custard apple/Bullock's heart` → 牛心果，`Sugar apple` → 释迦果（对齐 USDA `sweetsop`）。
- 营养素 36 个：30 个继承 AUSNUT、5 个继承 USDA、`Chlorine, Cl` 为 CoFID 新增（氯（Cl））；5 个单位全部继承。
- 物种限定词遵循「移除重复头部名词」：`Cheese, Gruyere` → 格吕耶尔奶酪；`Pork, loin steaks` → 腰肉排（不译牛排）；`Chicken breast/steak` → 鸡胸肉排。

## 9. 复现命令

```bash
cd "Food Info Harmonized Dataset/CoFID/translation"
python3 build_terminology.py              # 由部件文件重建术语层（含覆盖门禁）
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
```

本环境无 Windows Python，命令通过 `wsl -e bash -lc '...'` 执行。

## 10. 未决事项

1. 工作区存在另一会话的未提交改动（`.workbuddy/`、Ciqual 审计脚本等）；本次提交只包含 CoFID 文件，未触碰这些改动。
2. `main` 分支仍停在初始化提交，四条分支尚未合并。
