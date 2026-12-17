# Data dictionary

The dataset is two linked CSV files, joined on `food_id`.

## foods.csv — one row per food

| Column | Type | Description |
|---|---|---|
| `food_id` | integer | Stable Food Info identifier. Primary key; the join key to `food_nutrients.csv`. |
| `source_database` | text | The national database this food comes from: `USDA FoodData Central`, `CoFID (UK)`, `Ciqual (France)`, `AUSNUT (Australia)`, or `MEXT (Japan)`. |
| `countries` | text | ISO 3166-1 alpha-2 country code(s) the food is relevant to, semicolon-separated (reference foods carry one, e.g. `GB`). |
| `name_language` | text | ISO 639-1 language of `food_name` (`en`, `fr`, `ja`). Reference sources are deterministic (USDA/CoFID/AUSNUT = `en`, Ciqual = `fr`, MEXT = `ja`). |
| `food_name` | text | The food description as published by the source database, verbatim. |
| `food_category_id` | integer | Food Info food-category identifier (nullable). |
| `nutrient_count` | integer | Number of nutrients with a non-null value for this food (all rows here are >= 8, the "complete label" threshold). |
| `publication_date` | date | Source publication date where the upstream database provides one (nullable). |

## food_nutrients.csv — one row per (food, nutrient)

Long format. To build a wide table (one row per food, one column per nutrient), pivot on `nutrient_name`.

| Column | Type | Description |
|---|---|---|
| `food_id` | integer | Foreign key to `foods.csv`. |
| `nutrient_name` | text | Nutrient name as harmonized by Food Info (e.g. `Energy`, `Protein`, `Total lipid (fat)`, `Carbohydrate`, `Fiber`, `Sodium`, `Vitamin C`). |
| `unit` | text | Unit of `amount_per_100g` (`kcal`, `g`, `mg`, `µg`, `IU`, …). |
| `amount_per_100g` | numeric | Nutrient amount per 100 g of the edible portion of the food. |

## Notes for users

- **All amounts are per 100 g of edible portion.** Portion/household-measure conversions are not included in this release.
- **Nutrient coverage varies by source.** Every food carries the core macros; micronutrient coverage is denser in USDA/CoFID than in some others. Absence of a `(food_id, nutrient_name)` row means the source database did not report that nutrient for that food — treat as missing, not zero.
- **Nutrient naming is harmonized across sources** to a common vocabulary; the original per-source nutrient identifiers are not carried in this release.
- **Excluded from this dataset:** Open Food Facts (ODbL share-alike, incompatible with CC-BY redistribution) and FDC Branded (crowdsourced product labels, out of scope for a reference dataset).
- **Japanese source (`日本食品標準成分表（八訂）`, `MEXT (Japan)`):** the main table (本表; 53 nutrient columns, `REFUSE` excluded) plus the per-100 g amino-acid, fatty-acid and carbohydrate component tables are joined on 食品番号 (`_04`, `_09`, `_13`, `_14`, `_15`), giving 253,360 rows and 171 distinct `(nutrient_name, unit)` pairs. `food_category_id` and `publication_date` are empty. Tables expressed per g reference nitrogen or per g protein (`_05`–`_07`) and per 100 g fatty acids or per g lipid (`_10`–`_11`) are excluded. Of the 171 pairs, 119 are shared with the four upstream sources and 52 are JP-only (22 confirmed standard names, 30 provisional pending upstream vocabulary merge); see `SOURCE.md` and the local QA report §11.
- **Translation files (`translation/foods_zh.csv`, `translation/food_nutrients_zh.csv`):** add the Chinese names (`food_name_zh`, `nutrient_name_zh`, `unit_zh`) and translation QA columns (`quality_grade`, `note`). The source-language name column is `food_name_<lang>` (e.g. `food_name_ja` for the Japanese source) alongside `food_id` and the metadata columns.
