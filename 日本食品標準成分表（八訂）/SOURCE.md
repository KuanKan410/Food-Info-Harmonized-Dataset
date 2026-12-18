# 日本食品標準成分表（八訂） - Japan (JP)

This directory is built directly from the MEXT Standard Tables of Food
Composition in Japan 2020, 8th revised edition, 2023 supplement (本表, main
table, plus the per-100 g amino-acid, fatty-acid and carbohydrate component
tables); it is not one of the four national subsets of *Food Info Harmonized
Food Composition Dataset (v1)*. Values are per 100 g of edible portion;
nutrient names and units are harmonized to the Food Info vocabulary.

| Item | Value |
|---|---|
| National database | 日本食品標準成分表2020年版（八訂）増補2023年 |
| Country | Japan (JP) |
| Publisher | 文部科学省 (MEXT) |
| Source licence | 政府標準利用規約（第2.0版） (Government Standard Terms of Use, version 2.0; CC BY 4.0 compatible) |
| Official source | https://www.mext.go.jp/a_menu/syokuhinseibun/mext_00001.html |
| Foods in this directory | 2,538 |
| Nutrient values in this directory | 253,360 |
| Distinct nutrient (name, unit) pairs | 171 |

## Required attribution

文部科学省「日本食品標準成分表2020年版（八訂）増補2023年」

## Metadata notes

- `food_id = 392-MEXT-<食品番号>` (ISO 3166-1 numeric 392 + dataset code + source food number; e.g. `392-MEXT-1001`).
- `source_database=MEXT (Japan)`, `countries=JP`, `name_language=ja`.
- `food_category_id` and `publication_date` are empty (the source does not
  provide harmonized category IDs or a single publication date).
- `nutrient_count` is recomputed from `food_nutrients.csv` (20–151, mean 99.83).
- `REFUSE` (廃棄率) is not included as a nutrient.
- Chinese translations (`translation/foods_zh.csv`,
  `translation/food_nutrients_zh.csv`) keep the source names alongside the
  translated names and add the translation QA columns `quality_grade` / `note`.

## Files in this directory

- `foods.csv` - one row per food (harmonized schema).
- `food_nutrients.csv` - long format, one row per (food, nutrient).
- `translation/foods_zh.csv` - Chinese food-name translation.
- `translation/food_nutrients_zh.csv` - Chinese nutrient-name and unit translation.
- `SOURCE.md` - this attribution note.
- `LICENSE` - licence and terms of use summary.

## Component tables

Included component tables (per 100 g of edible portion), joined on 食品番号:

- `_04` アミノ酸成分表 第1表 (amino acids, mg/100 g converted to G) — 44,186 rows.
- `_09` 脂肪酸成分表 第1表 (fatty acids, mg/100 g converted to G; totals kept as G) — 80,703 rows.
- `_13` 炭水化物成分表 本表 (available carbohydrates and sugar alcohols, G) — 7,737 rows.
- `_14` 炭水化物成分表 別表1 (dietary fibre, G) — 3,427 rows.
- `_15` 炭水化物成分表 別表2 (organic acids, converted to MG) — 1,446 rows.

Not included, because they are not per 100 g of edible portion:

- `_05` アミノ酸成分表 第2表 (per 1 g reference nitrogen), `_06` 第3表
  (per 1 g protein, amino acid composition) and `_07` 第4表 (per 1 g protein,
  reference-nitrogen basis) — not comparable to per-100 g amounts.
- `_10` 脂肪酸成分表 第2表 (fatty-acid composition per 100 g fatty acids) and
  `_11` 第3表 (composition per 1 g lipid) — composition profiles, not per-100 g
  amounts of the food.

Component-table columns that duplicate a main-table nutrient (`WATER`,
`PROTCAA`, `PROT-`, `FATNLEA`, `FAT-`, `CHOAVLM`, `CHOAVL`, `FIBTG`, `OA`)
are not duplicated; the main-table value is kept. Three foods present only in
the amino-acid table (`05038`, `05039`, `09048`) are skipped because they are
not in `foods.csv`.

## Provisional JP-only nutrient names

The final dataset has 171 distinct (nutrient, unit) pairs: 119 use names
shared with USDA, AUSNUT, Ciqual or CoFID, and 52 are JP-only (22 confirmed
standard chemical/nutrient names and 30 provisional names pending upstream
vocabulary merge). Review details are in `translation/audit/VOCAB_REVIEW.csv`
(local) and `translation/audit/qa_report.md` §11.

| Nutrient name (EN) | Unit | Chinese name | Status |
|---|---|---|---|
| Acetic acid | MG | 乙酸 | confirmed |
| Amino acids, aromatic, total | G | 芳香族氨基酸（总量） | provisional |
| Amino acids, sulfur, total | G | 含硫氨基酸（总量） | provisional |
| Amino acids, total | G | 氨基酸总量 | provisional |
| Ammonia, residual | G | 残余氨 | provisional |
| Ammonia | G | 氨 | provisional |
| Caffeic acid | MG | 咖啡酸 | confirmed |
| Carbohydrate, available, by difference | G | 可利用碳水化合物（差值法） | provisional |
| Carbohydrate, available, by mass | G | 可利用碳水化合物（质量计） | provisional |
| Carbohydrate, available, monosaccharide equivalents | G | 可利用碳水化合物（单糖当量） | provisional |
| Carotene, beta equivalent | UG | β-胡萝卜素当量 | provisional |
| Chlorogenic acid | MG | 绿原酸 | confirmed |
| Chromium, Cr | UG | 铬（Cr） | confirmed |
| Fatty acid, total | G | 脂肪酸总量 | provisional |
| Fatty acid, unknown | G | 未知脂肪酸 | provisional |
| Fatty acids, total n-3 polyunsaturated | G | 总n-3多不饱和脂肪酸 | provisional |
| Fatty acids, total n-6 polyunsaturated | G | 总n-6多不饱和脂肪酸 | provisional |
| Ferulic acid | MG | 阿魏酸 | confirmed |
| Fiber, insoluble (AOAC 2011.25) | G | 不溶性膳食纤维（AOAC 2011.25） | provisional |
| Fiber, soluble, high molecular weight (AOAC 2011.25) | G | 高分子量水溶性膳食纤维（AOAC 2011.25） | provisional |
| Formic acid | MG | 甲酸 | confirmed |
| Fumaric acid | MG | 富马酸 | confirmed |
| Gluconic acid | MG | 葡萄糖酸 | confirmed |
| Glycolic acid | MG | 乙醇酸 | confirmed |
| Lactic acid | MG | 乳酸 | confirmed |
| MUFA 10:1 | G | 单不饱和脂肪酸 10:1 | provisional |
| MUFA 18:1 n-7 c | G | 单不饱和脂肪酸 18:1 n-7 c | provisional |
| Malonic acid | MG | 丙二酸 | confirmed |
| Mannitol | G | 甘露糖醇 | confirmed |
| Niacin equivalent | MG | 烟酸当量 | provisional |
| Organic acids | G | 有机酸 | provisional |
| Orotic acid | MG | 乳清酸 | confirmed |
| PUFA 16:2 | G | 多不饱和脂肪酸 16:2 | provisional |
| PUFA 16:3 | G | 多不饱和脂肪酸 16:3 | provisional |
| PUFA 16:4 | G | 多不饱和脂肪酸 16:4 | provisional |
| PUFA 20:4 n-3 | G | 多不饱和脂肪酸 20:4 n-3 | provisional |
| PUFA 22:5 n-6 | G | 多不饱和脂肪酸 22:5 n-6 | provisional |
| Propionic acid | MG | 丙酸 | confirmed |
| Protein, from amino acid composition | G | 蛋白质（氨基酸组成） | provisional |
| Pyroglutamic acid | MG | 焦谷氨酸 | confirmed |
| SFA 15:0 anteiso | G | 饱和脂肪酸 15:0 反异 | provisional |
| SFA 16:0 iso | G | 饱和脂肪酸 16:0 异 | provisional |
| SFA 17:0 anteiso | G | 饱和脂肪酸 17:0 反异 | provisional |
| Salicylic acid | MG | 水杨酸 | confirmed |
| Salt equivalent | G | 食盐当量 | provisional |
| Sorbitol | G | 山梨糖醇 | confirmed |
| Succinic acid | MG | 琥珀酸 | confirmed |
| Sugar alcohol | G | 糖醇 | provisional |
| Tartaric acid | MG | 酒石酸 | confirmed |
| Trehalose | G | 海藻糖 | confirmed |
| alpha-Ketoglutaric acid | MG | α-酮戊二酸 | confirmed |
| p-Coumaric acid | MG | 对香豆酸 | confirmed |
