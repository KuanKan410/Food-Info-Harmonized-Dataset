# USDA 食品数据库中文翻译 — 交付报告

> 生成时间：2026-12-11
> 数据源：`Food Info Harmonized Dataset/USDA/`（foods.csv / food_nutrients.csv）
> 目标语言：简体中文
> 交付形态：中文 CSV（原始英文 CSV 未改动）

---

## 一、交付文件

| 文件 | 内容 | 规模 |
| --- | --- | --- |
| `translation/foods_zh.csv` | 中文食物名 + 英文原名 + 质量级 + 备注 + 原始元数据 | 13,658 行，2.1 MB |
| `translation/food_nutrients_zh.csv` | 中文营养素名 + 中文单位 + 英文原名 + 原数值 | 1,010,670 行，55.7 MB |
| `translation/REVIEW_LISTS.md` | 人工复核清单（重复名三类 + Q3 待精修） | 37 KB |
| `translation/data/duplicate_names.csv` | 重复名明细，便于表格软件筛选 | 474 行明细 |
| `translation/data/fix_audit.tsv` + `fix_audit_log.tsv` | 第八节深度审查修复的规则表与逐行日志 | 75 条规则 / 397 行 |
| `translation/data/fix_dups.tsv` + `fix_dups_log.tsv` | 第九节同名多译统一的规则表与日志 | 93 条规则 / 123 行 |
| `translation/data/fix_dups2.tsv` + `fix_dups2_log.tsv` | Egg, white 系列补齐 | 1 条规则 / 4 行 |
| `translation/data/cross_chunk_divergences.tsv` | 跨块异译明细（暂缓项，见第十节） | — |
| `translation/data/head_word_divergences.tsv` | 首词异译明细（暂缓项，见第十节） | — |
| `translation/DELIVERY_REPORT.md` | 本报告 | — |
| `translation/FIX_SUMMARY.md` | 修复批次、门禁结果与暂缓项的一页总结 | — |

### 列结构

`foods_zh.csv`
```
food_id, food_name_zh, food_name_en, quality_grade, note,
source_database, countries, name_language, food_category_id, nutrient_count, publication_date
```
`food_nutrients_zh.csv`
```
food_id, nutrient_name_zh, nutrient_name_en, unit, unit_zh, amount_per_100g
```

**原样保留、未做任何改动的字段**：`food_id`、`amount_per_100g`、`publication_date`、
`food_category_id`、`nutrient_count`、`source_database`、`countries`、`name_language`、`unit`。

---

## 二、翻译范围与结果

| 文本层 | 条目数 | 处理方式 | 结果 |
| --- | --- | --- | --- |
| 食物名 | 13,658 | 28 块 × 子 agent 逐块翻译 | 100% 有中文译名 |
| 营养素名 | 251（distinct） | 术语表锁定，脚本套用 | 100% 覆盖 |
| 单位代码 | 8（distinct） | 保留原代码 + 新增中文释义列 | 100% 覆盖 |

单位代码 `G / MG / UG / KCAL / kJ / IU / mg / SP_GR` 保留原文，
中文释义映射为：克 / 毫克 / 微克 / 千卡 / 千焦 / 国际单位 / 毫克 / 比重
（`MG` 与 `mg` 同义，均译为「毫克」，故中文释义共 7 个不同值）。

---

## 三、质量分级

| 等级 | 条数 | 占比 | 定义 |
| --- | --- | --- | --- |
| Q1 | 11,883 | 87.0% | 全部实词有确定译法 |
| Q2 | 1,775 | 13.0% | 主体译出，少数专名音译并附英文原词 |
| Q3 | 0 | 0% | 生僻/区域性食物名 —— 已全部精修为 Q2（见第六节） |

Q3 的 26 条集中在极端个案（Abiyuch、Rowal、Nance、Eppaw、Poi、Cupu assu、
Glug、Barfi、Licuado 等），逐条列于 `REVIEW_LISTS.md` 第五节，
可定向精修后替换 `food_name_zh` 并改质量级。

---

## 四、验证证据

不变量测试 `translation/test_merge_output.py`，**19 项全部通过**（本环境未装 pytest，
由 `run_tests.py` shim 驱动）：

| 校验项 | 结果 |
| --- | --- |
| 食物行数与源表一致（13,658） | 通过 |
| `food_id` 顺序与源表逐行一致 | 通过 |
| `food_id` 全局唯一（无重复、无遗漏） | 通过 |
| 中文译名无空值 | 通过 |
| 英文原名逐行回填正确 | 通过 |
| 6 个元数据列逐行未被改动 | 通过 |
| 质量级仅 Q1/Q2/Q3 | 通过 |
| 质量分布与翻译阶段统计一致（防静默降级） | 通过 |
| 营养值行数与源表一致（1,010,670） | 通过 |
| `amount_per_100g` 与 `food_id` 逐行比对 | 通过 |
| 营养素名 / 单位英文原值保留 | 通过 |
| 251 个营养素名全部有译名 | 通过 |
| 8 个单位全部有中文释义 | 通过 |

交付前门禁（全部通过）：

| 门禁 | 命令 | 结果 |
| --- | --- | --- |
| 可复现 | `verify_reproducible.py` | 2/2：两份交付物可由 chunk 逐字节重建 |
| 修复后校验 | `verify_fix.py` | 16/16 |
| 同名多译 | `check_same_en.py` | 0 组（修复前 71 组） |
| 不变量 | `run_tests.py` | 19/19 |

翻译阶段另做了逐块校验：28 块每块的行数、ID 顺序、4 列结构、
空译文、质量级合法性均独立核对通过。

---

## 五、已知问题与建议（均已修复，详见第六、八、九节；暂缓项见第十节）

### 1. 重复中文名：260 组 / 568 行（4.2%）

按方案 A 保留现有译文，另出清单（`REVIEW_LISTS.md`，脚本生成）。当前分布：

| 类别 | 组数 | 条目数 | 性质 | 处理 |
| --- | --- | --- | --- | --- |
| A 术语碰撞 | 17 | 34 | 英文不同、中文相同 | 20 组已在第六节 6.1 消歧，余 17 组为同义表述，可保留 |
| B 单复数差异 | 29 | 60 | Nectarine / Nectarines | 无需处理 |
| C 源数据同名 | 214 | 474 | 不同来源库同名条目 | 无需处理（同名不同译已在第九节统一） |

### 2. 一处跨块译名不一致（1 行）→ 已修复

`2708293 Cracker chips` 原译「咸味饼干片」→ 已修正「饼干片」。

### 3. 源数据拼写错误（2 处）

`Bluberries`（应为 Blueberries）、`Turrnip greens`（应为 Turnip greens）。
译文按正确语义处理，原拼写保留在 `note` 列，源文件未改动。

### 4. 块内内容预判偏差（流程教训，不影响结果）

执行过程中主 agent 两次据 USDA 分类习惯预判块内容（如认定块 027 以沙拉酱为主），
实际内容为饮料、咖啡、酒精饮品等。子 agent 均按实际内容翻译，未套用错误假设；
后续块已改为先抽样核对再派发。

---

## 六、已知问题修复（2026-12-12）

修复脚本 `fix_known_issues.py`，共 **49 处修改**，仅改 `food_name_zh`（及质量级/备注列），
不影响 `food_id`、`amount_per_100g` 或任何元数据列。

> **补丁纪律补记（2026-12-13）**：该脚本直接写了 `foods_zh.csv`，违反"译文真源是
> chunk"的原则。已用 `backport_to_chunks.py` 把 49 处修改回灌到 17 个 chunk 文件
> （101 个字段值，逐行以未改动的 `../foods.csv` 英文名做护栏），重新合并后交付物与
> 修复版逐字节一致；`verify_reproducible.py` 自此成为门禁。

### 6.1 术语碰撞消歧（20 组 / 22 行）

| 碰撞 | 原译 | 修正 | food_id |
|---|---|---|---|
| Collards vs Kale | 均译「羽衣甘蓝」 | Collards → 芥蓝 | 170406, 2709576, 168523, 170407, 2709577, 2709578, 2709579 |
| Parmesan grated vs shredded | 均译「磨碎」 | shredded → 切丝 | 173431 |
| Watercress vs Cress | 均译「水田芥」 | Cress → 豆瓣菜 | 2709586, 2709587 |
| Quesadilla vs Enchilada | 均译「奶酪玉米卷饼」 | enchilada → 辣酱玉米卷 | 169854, 169855 |
| Cookie vs Crackers (婴幼儿) | 均译「婴幼儿饼干」 | crackers → 婴幼儿脆饼干 | 2708190 |
| Ham minced vs ground | 均译「绞碎」 | ground → 粗绞 | 2705881 |
| Corn chips vs Tortilla chips | 均译「玉米片」 | tortilla → 墨西哥玉米片 | 2708202, 2708204, 2708212 |
| Rice crackers vs Rice cake | 均译「米饼」 | rice cake → 米制膨化饼 | 2708162 |
| Cookie vs Crackers (NFS/燕麦) | 均译「饼干」 | crackers → 脆饼干 | 2708132, 2708136 |
| Anise vs Fennel | 均译「茴香籽」 | anise → 茴芹籽；fennel → 小茴香籽 | 171316, 171323 |

### 6.2 跨块不一致（1 行）

`2708293 Cracker chips` 原译「咸味饼干片」→ 修正「饼干片」，与全库其余 140 条 cracker 条目一致。

### 6.3 Q3 精修（26 条 → Q2）

全部 26 条 Q3 条目精修为 Q2，译文附英文原词与中文释义：

| food_id | 原译 | 精修后 |
|---|---|---|
| 167782 | Abiyuch，生的 | 非洲山药（Abiyuch），生的 |
| 167783 | Rowal，生的 | 非洲山药（Rowal），生的 |
| 167788 | Nance，罐装，糖浆，沥干的 | 南美酸浆（Nance），罐装，糖浆，沥干的 |
| 167789 | Nance，冷冻，未加糖的 | 南美酸浆（Nance），冷冻，未加糖的 |
| 168106 | Papad | 印度薄脆饼（Papad） |
| 168418 | Pepeao，干的 | 佩佩奥蘑菇（Pepeao），干的 |
| 170078 | Eppaw，生的 | 埃帕乌山药（Eppaw），生的 |
| 170431 | 波伊 | 波伊（夏威夷芋泥） |
| 170849 | 奶酪，port de salut | 奶酪，波尔萨吕（Port de Salut） |
| 170852 | 奶酪，提尔西特 | 奶酪，提尔西特（Tilsit） |
| 171240 | 奶酪，gjetost | 奶酪，棕奶酪（Gjetost） |
| 171246 | 奶酪，neufchatel | 奶酪，纽夏特（Neufchatel） |
| 172176 | 奶酪，brick | 奶酪，砖形奶酪（Brick） |
| 173563 | 油，cupu assu | 油，古普阿苏脂（Cupu assu） |
| 173570 | 油，ucuhuba 脂 | 油，乌库哈巴脂（Ucuhuba） |
| 334720 | 餐厅，拉丁，pupusas con frijoles（豆馅 pupusas） | 餐厅，拉丁，豆馅玉米饼（pupusas con frijoles） |
| 335428 | 豆类，干，Flor de Mayo（0%水分） | 豆类，干，弗洛尔·德·五月豆（0%水分） |
| 335433 | 豆类，干，Carioca（0%水分） | 豆类，干，卡里奥卡豆（0%水分） |
| 747432 | 同 335428 | 同 335428 |
| 747436 | 同 335433 | 同 335433 |
| 2705512 | 利夸多或巴蒂多 | 利夸多或巴蒂多（拉美奶昔） |
| 2705700 | 巴菲或布尔菲，印度甜点 | 巴菲或布尔菲（印度甜点） |
| 2708506 | 弗里托玉米片派 | 弗里托玉米片派（Frito pie） |
| 2708717 | 炸鳕鱼饼，波多黎各风味 | 炸鳕鱼饼（Bacalaitos fritos），波多黎各风味 |
| 2708718 | 阿亚卡斯玉米粽，波多黎各风味 | 阿亚卡斯玉米粽（Hayacas），波多黎各风味 |
| 2710698 | 格鲁格（热啤酒饮） | 格鲁格（Glug，热啤酒饮） |

### 6.4 修复后质量分布

| 等级 | 修复前 | 修复后 | 变化 |
|---|---|---|---|
| Q1 | 11,883 (87.0%) | 11,883 (87.0%) | — |
| Q2 | 1,749 (12.8%) | 1,775 (13.0%) | +26（Q3 精修） |
| Q3 | 26 (0.19%) | 0 (0%) | −26（全部精修） |

### 6.5 验证

`python verify_fix.py`：**16 项全部通过**（行数、ID 顺序/唯一性、英文名保留、
6 列元数据逐行比对、质量级合法、质量分布、无半角逗号）。

---

## 八、深度审查修复：397 行误译与未译（2026-12-13）

规则表 `data/fix_audit.tsv`（75 条规则），日志 `data/fix_audit_log.tsv`（397 行）。
全部经 `apply_fixes.py` 写入 chunk 再合并，**质量级一律不动**（397 行 grade 无变化）。

| 类别 | 行数 | 说明 |
| --- | --- | --- |
| 物种/品种与菜品错译 | 176 | 把原料当成品、把近缘种当同种 |
| 未翻译（英文残留） | 157 | 阶段词、部位词、饼底/辣度/配方等级等整段未译 |
| 术语统一 / 跨块异译 | 53 | 同一英文在全库有两种写法，统一为多数写法 |
| 部位错译 | 11 | 猪肉 steak 误作牛排、火腿 steak 误作牛排 |

代表性修正：

| 英文 | 原译 | 修正 | 行数 |
| --- | --- | --- | --- |
| Broilers or fryers | 肉鸡或炸鸡 | 肉鸡或炸用仔鸡 | 122 |
| 婴儿食品 … junior | Junior（未译） | 较大婴儿 | 58 |
| Chicken, stewing / roasting | 炖鸡 / 烤鸡 | 炖用鸡 / 烤用鸡 | 12 / 11 |
| Pork … steak | （牛排） | （猪排） | 10 |
| English muffin | 英式玛芬 | 英式松饼 | 9 |
| Hot pocket 类 | 口袋 | 口袋饼 | 9 |
| Egg roll | 蛋卷 | 春卷 | 5 |
| Cornish game hen | 康尼什斗鸡 | 科尼什童子鸡 | 4 |
| Soursop / Guanabana | 释迦果 | 刺果番荔枝 | 3 |
| Watercress / Garden cress | 水田芥 | 西洋菜 / 豆瓣菜 | 3 / 3 |
| Pork, cured, ham, steak | 火腿，牛排 | 火腿，火腿排 | 1 |
| Horned melon (Kiwano) | 角瓜 | 火参果（Kiwano） | 1 |
| Java-plum | 爪哇蒲桃 | 爪哇蒲桃（嘉宝果） | 1 |
| Jew's ear (pepeao) | 犹太耳 | 木耳（pepeao） | 1 |
| Pili nut | 巴西坚果 | 披利果 | 1 |
| Croaker | 黄鳍棘鲷 | 石首鱼 | 1 |
| Hush puppies | 玉米饼 | 玉米面炸丸子 | 1 |
| proof（酒度） | 86 度 | 86 标准酒度 | 6 |

---

## 九、同名多译统一与术语层同步（2026-12-13）

### 9.1 同名多译：71 组 → 0 组

同一条英文名来自不同来源库，中文却有两种写法 —— 这类不一致不需要上下文判断，
一律统一。规则表 `data/fix_dups.tsv`（93 条）+ `data/fix_dups2.tsv`（1 条），
日志 `data/fix_dups_log.tsv`（123 行）、`data/fix_dups2_log.tsv`（4 行）。

| 来源 | 行数 |
| --- | --- |
| 71 组同名条目逐行统一 | 77 |
| 检查这些组时发现的家族级词形 | 46 |
| Egg, white 系列补齐 | 4 |

判定依据是**语料主词频**而非主观偏好，逐条理由写在规则表 `reason` 列：

| 英文概念 | 语料分布 | 采用 |
| --- | --- | --- |
| Beef, round | 腿部 156 : 后腿 5 | 腿部 |
| Beef, short loin | 短腰 45 : 前腰 5 | 短腰 |
| Top loin / lip-on | 上里脊 67 : 上腰 18；带脂边 47 : 带唇边 5 | 上里脊 / 带脂边 |
| toasted | 烘烤的 64 : 烤的 14 | 烘烤的 |
| dried | 干的 79 : 干 10 | 干的 |
| with added vitamin | 添加维生素 33 : 含添加 13 | 添加维生素 |
| Egg 词首 | 蛋 31 : 鸡蛋 24 | 蛋 |
| Beans, snap | 四季豆 24 : 豆类 1 | 四季豆 |
| Collards | 芥蓝 8 : 羽衣甘蓝 9（后者与 kale 撞名） | 芥蓝 |
| porterhouse | 丁字牛排 18（与 t-bone 撞名） | 红屋牛排 |

门禁 `check_same_en.py`：同名多译 **71 组 → 0 组**；单复数折叠后仍余 17 组，
属 B 类（`Nectarine`/`Nectarines`），不需要处理。

### 9.2 术语层同步

`data/make_food_terms.py` 新增 `AUDIT_TERMS`（69 条，优先级高于 PHRASES/WORDS），
并修正三条与审查结论冲突的旧条目：

| 条目 | 原值 | 现值 | 说明 |
| --- | --- | --- | --- |
| junior | ` Junior` | 较大婴儿 | 未译遗留，正是 58 行未译的根因 |
| egg white | 蛋白 | 蛋清 | Egg, white 系列统一 |
| scallop | 扇贝 | 扇贝形 | scallop squash 非贝类 |

重建后 `terminology_food.tsv` 925 → 994 条。构建脚本同时新增重复键检查：
53 个重复键、其中 9 个取值冲突（dried / dehydrated / frozen / canned / flavored /
chocolate / fiber / fresh），此前靠"最后一次赋值"静默生效，现在构建时打印。

---

## 十、暂缓项（已量化，留待四库合并时统一决策）

以下几类**不是错误**，但需要在 USDA / AUSNUT / CoFID / Ciqual 四库合并前定一个统一口径。
逐条明细见 `data/cross_chunk_divergences.tsv`（400 组）与
`data/head_word_divergences.tsv`（88 组），均由脚本生成、可随时重跑。

| 暂缓项 | 规模 | 说明与建议 |
| --- | --- | --- |
| 品牌 / 专名保留拉丁字母 | 1,613 行含拉丁字母，其中 9 行完全无汉字 | 9 行为纯品牌名（McDONALD'S、Whopper、Pocky 等），强行音译反而不可检索；建议保留 |
| 跨块片段异译 | 400 组（出现 ≥3 次的英文片段对应 ≥2 种中文） | 多数为上下文依赖（`rice` 米饭/米、`white` 白/白米/白色）；逐组明细已落盘 |
| 首词异译 | 88 组 | 同上；已逐组排查，无物种/品类串行错误（第六、八节已修完） |
| `reduced fat` 两种译法 | 低脂 100 行 / 减脂 18 行 | 18 行全部是 2% 乳脂牛奶及其制品，「减脂（2%）」为行业惯用写法；建议合并时按品类定口径 |
| `Egg white` / `Egg, white` 拼写差异 | 蛋白 18 行（连写）/ 蛋清 12 行（带逗号） | 英文写法不同而非同名多译，`check_same_en.py` 不计；统一需先决定「蛋白」作为配料名的用法 |
| 单复数折叠后仍同名多译 | 17 组 | 全部属 B 类（`Nectarine`/`Nectarines`），中文相同属正常 |
| 源数据拼写错误 | 2 处 | `Bluberries`、`Turrnip greens`：译文按正确语义处理，原拼写保留在 `note` 列，源文件未改 |

---

## 十一、复现方式

```bash
cd "Food Info Harmonized Dataset/USDA/translation"

python merge_translations.py          # 合并 28 块译文 → 两份中文 CSV
python verify_reproducible.py        # 门禁：交付物必须能由 chunk 逐字节重建
python verify_fix.py                 # 16 项修复后校验
python check_same_en.py              # 门禁：同名多译必须为 0
python run_tests.py                  # 19 项不变量测试（本环境未装 pytest，用 shim 运行）
python gen_review_lists.py           # 生成复核清单

# 审查修复的补丁流程（先看影响面，再落盘）
python apply_fixes.py data/fix_audit.tsv --dry-run
python apply_fixes.py data/fix_dups.tsv --dry-run
python apply_fixes.py data/fix_dups2.tsv --dry-run
python data/make_food_terms.py       # 重建术语层

# 暂缓项明细（第十节）
python check_cross_chunk.py          # → data/cross_chunk_divergences.tsv
python check_head_words.py           # → data/head_word_divergences.tsv
```

术语层文件位于 `data/`：`terminology_food.tsv`（994 条）、
`terminology_nutrient.tsv`（251 条）、`terminology_unit.tsv`（8 条）。
逐块译文位于 `chunks/foods_001.zh.tsv` … `foods_028.zh.tsv`。

> AI生成
