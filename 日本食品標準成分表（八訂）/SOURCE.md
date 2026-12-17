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

- `food_id = 7000000 + 食品番号` (source food number, zero-padded 5 digits).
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

- `_05` アミノ酸組成表 (per g nitrogen) and `_06` (per g protein), `_07`
  (per g protein) — not comparable to per-100 g amounts.
- `_10` 脂肪酸組成表 (per 100 g lipid) and `_11` (per g total fatty acids)
  — fatty-acid composition profiles, not per-100 g amounts.

Component-table columns that duplicate a main-table nutrient (`WATER`,
`PROTCAA`, `PROT-`, `FATNLEA`, `FAT-`, `CHOAVLM`, `CHOAVL`, `FIBTG`, `OA`)
are not duplicated; the main-table value is kept. Three foods present only in
the amino-acid table (`05038`, `05039`, `09048`) are skipped because they are
not in `foods.csv`.

## Provisional JP-only nutrient names

Systematic names introduced for JP-only nutrients (not shared with USDA,
AUSNUT, Ciqual or CoFID) are provisional until merged into the upstream
vocabulary. See `translation/audit/VOCAB_REVIEW.csv` (local) and
`translation/audit/qa_report.md` §11 for the full list and review status.
