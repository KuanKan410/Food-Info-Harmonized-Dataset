# Data dictionary

The dataset is two linked CSV files, joined on `food_id`.

## foods.csv — one row per food

| Column | Type | Description |
|---|---|---|
| `food_id` | text | Stable string identifier: `<ISO 3166-1 numeric 3-digit>-<dataset code>-<source food id>`, e.g. `840-USDA-167512`, `392-MEXT-1001`, `410-RDA-1`. Primary key; join key to `food_nutrients.csv`. See `dataset_registry.csv` and `food_id_map.csv` for dataset codes and legacy-ID migration. |
| `source_database` | text | The national database this food comes from: `USDA FoodData Central`, `CoFID (UK)`, `Ciqual (France)`, `AUSNUT (Australia)`, `MEXT (Japan)`, or `RDA (Korea)`. |
| `countries` | text | ISO 3166-1 alpha-2 country code(s) the food is relevant to, semicolon-separated (reference foods carry one, e.g. `GB`). |
| `name_language` | text | ISO 639-1 language of `food_name` (`en`, `fr`, `ja`, `ko`). Reference sources are deterministic (USDA/CoFID/AUSNUT = `en`, Ciqual = `fr`, MEXT = `ja`, RDA = `ko`). |
| `food_name` | text | The food description as published by the source database, verbatim. |
| `food_category_id` | integer | Food Info food-category identifier (nullable). |
| `nutrient_count` | integer | Number of nutrients with a non-null value for this food (all rows here are >= 8, the "complete label" threshold). |
| `publication_date` | date | Source publication date where the upstream database provides one (nullable). |

## food_nutrients.csv — one row per (food, nutrient)

Long format. To build a wide table (one row per food, one column per nutrient), pivot on `nutrient_name`.

| Column | Type | Description |
|---|---|---|
| `food_id` | text | Foreign key to `foods.csv`. |
| `nutrient_name` | text | Nutrient name as harmonized by Food Info (e.g. `Energy`, `Protein`, `Total lipid (fat)`, `Carbohydrate`, `Fiber`, `Sodium`, `Vitamin C`). |
| `unit` | text | Unit of `amount_per_100g` (`kcal`, `g`, `mg`, `µg`, `IU`, …). |
| `amount_per_100g` | numeric | Nutrient amount per 100 g of the edible portion of the food. |

## Notes for users

- **All amounts are per 100 g of edible portion.** Portion/household-measure conversions are not included in this release.
- **Nutrient coverage varies by source.** Every food carries the core macros; micronutrient coverage is denser in USDA/CoFID than in some others. Absence of a `(food_id, nutrient_name)` row means the source database did not report that nutrient for that food — treat as missing, not zero.
- **Nutrient naming is harmonized across sources** to a common vocabulary; the original per-source nutrient identifiers are not carried in this release.
- **Excluded from this dataset:** Open Food Facts (ODbL share-alike, incompatible with CC-BY redistribution) and FDC Branded (crowdsourced product labels, out of scope for a reference dataset).
- **Japanese source (`日本食品標準成分表（八訂）`, `MEXT (Japan)`):** the main table (本表; 53 nutrient columns, `REFUSE` excluded) plus the per-100 g amino-acid, fatty-acid and carbohydrate component tables are joined on 食品番号 (`_04`, `_09`, `_13`, `_14`, `_15`), giving 253,360 rows and 171 distinct `(nutrient_name, unit)` pairs. `food_category_id` and `publication_date` are empty. Tables expressed per g reference nitrogen or per g protein (`_05`–`_07`) and per 100 g fatty acids or per g lipid (`_10`–`_11`) are excluded. Of the 171 pairs, 119 are shared with the four upstream sources and 52 are JP-only (22 confirmed standard names, 30 provisional pending upstream vocabulary merge); see `SOURCE.md` and the local QA report §11.
- **Korean source (`국가표준식품성분표（10.4）`, `RDA (Korea)`):** the main sheet `국가표준식품성분 Database 10.4` has 3,366 foods and 131 nutrient columns (columns 5–135, including `식염상당량` mapped to `Salt equivalent||G`; `폐기율` = `Refuse`, column 136, excluded), giving 307,785 rows and 131 distinct `(nutrient_name, unit)` pairs (114 shared with the four upstream sources, 7 JP-only reuse, 10 KR-only: 5 confirmed and 5 provisional). `food_id = 410-RDA-<DB10.4 색인>` (e.g. `410-RDA-1`); `food_category_id` and `publication_date` are empty; `nutrient_count` is recomputed from `food_nutrients.csv` (6–131, mean 91.44). Source values keep parenthesised imputed values as numbers, treat `Tr`/`(Tr)` as 0, drop `-` as missing, strip thousands commas, and canonicalise float noise; amino acids and individual fatty acids are converted `mg → g` exactly. KR-only names are reviewed in `translation/audit/VOCAB_REVIEW.csv` and listed in `SOURCE.md`.
- **Translation files (`translation/foods_zh.csv`, `translation/food_nutrients_zh.csv`):** add the Chinese names (`food_name_zh`, `nutrient_name_zh`, `unit_zh`) and translation QA columns (`quality_grade`, `note`). The source-language name column is `food_name_<lang>` (e.g. `food_name_ja` for the Japanese source, `food_name_ko` for the Korean source) alongside `food_id` and the metadata columns.
- **Q2/Q3 review lists (`translation/Q2_Q3_REVIEW.csv`):** one file per library listing all rows with `quality_grade` `Q2` or `Q3` (all libraries currently have Q3 = 0). Columns: `food_id`, `source_database`, `name_language`, `food_name_original` (the source-language food name), `food_name_zh` (current Chinese translation), `quality_grade`, `note`. Files are UTF-8 BOM + CRLF.
- **Identifier registry and legacy map:** `dataset_registry.csv` registers every dataset code with its ISO 3166-1 numeric code, source database, official name/URL and code basis; `food_id_map.csv` maps the legacy integer `food_id` values of the six existing libraries to their new ISO/dataset-code string IDs (`source_database,old_food_id,new_food_id,source_food_id`, UTF-8 without BOM + CRLF).
