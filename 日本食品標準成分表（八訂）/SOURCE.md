# 日本食品標準成分表（八訂） - Japan (JP)

This directory is built directly from the MEXT Standard Tables of Food
Composition in Japan 2020, 8th revised edition, 2023 supplement (本表, main
table); it is not one of the four national subsets of *Food Info Harmonized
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
| Nutrient values in this directory | 115,861 |

## Required attribution

文部科学省「日本食品標準成分表2020年版（八訂）増補2023年」

## Metadata notes

- `food_id = 7000000 + 食品番号` (source food number, zero-padded 5 digits).
- `source_database=MEXT (Japan)`, `countries=JP`, `name_language=ja`.
- `food_category_id` and `publication_date` are empty (the source does not
  provide harmonized category IDs or a single publication date).
- `nutrient_count` is recomputed from `food_nutrients.csv`.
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

This release contains the main table (本表) only. Amino-acid, fatty-acid and
carbohydrate component tables are not joined yet; joining them by 食品番号 is
future work. Tables expressed per g of nitrogen or protein, or per g of
lipid, are not comparable to per-100 g values.
