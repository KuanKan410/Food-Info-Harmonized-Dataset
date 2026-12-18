# Data dictionary

The dataset is two linked CSV files, joined on `food_id`.

## foods.csv — one row per food

| Column | Type | Description |
|---|---|---|
| `food_id` | text | Stable string identifier: `<ISO 3166-1 numeric 3-digit>-<dataset code>-<source food id>`, e.g. `840-USDA-167512`, `392-MEXT-1001`, `410-RDA-1`. Primary key; join key to `food_nutrients.csv`. See `dataset_registry.csv` and `food_id_map.csv` for dataset codes and legacy-ID migration. |
| `source_database` | text | The national database this food comes from: `USDA FoodData Central`, `CoFID (UK)`, `Ciqual (France)`, `AUSNUT (Australia)`, `MEXT (Japan)`, `RDA (Korea)`, or `FSVO (Switzerland)`. |
| `countries` | text | ISO 3166-1 alpha-2 country code(s) the food is relevant to, semicolon-separated (reference foods carry one, e.g. `GB`). |
| `name_language` | text | ISO 639-1 language of `food_name` (`en`, `fr`, `ja`, `ko`). Reference sources are deterministic (USDA/CoFID/AUSNUT = `en`, Ciqual = `fr`, MEXT = `ja`, RDA = `ko`, FSVO = `en`). |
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
- **Swiss source (`SwissFoodCompositionDatabase（7.1）`, `FSVO (Switzerland)`):** the Swiss Food Composition Database V 7.1 (01.07.2026) workbook contributes 1,246 foods (Generic Foods 1,216 + Branded foods 30: 26 mineral waters and 4 alcoholic beverages) and 54,603 nutrient rows (Generic 53,575 + Branded 1,028) across 45 distinct `(nutrient_name, unit)` pairs. `food_id = 756-FSVO-G<ID>` (Generic) or `756-FSVO-B<ID>` (Branded), kept as string IDs; `source_database=FSVO (Switzerland)`, `countries=CH`, `name_language=en`, `publication_date=2026-07-01`, `food_category_id` empty; `nutrient_count` is recomputed from `food_nutrients.csv` (8–45, mean 43.82). Parsing: values are per 100 g of edible portion; `tr.` (486 cells) and `<x` (453 cells) become `0`; `n.d.`/blank/`-` (1,467 cells) are missing and emit no row; Excel float noise and scientific notation are canonicalised (e.g. `74.099999999999994` → `74.1`); no `Density`/ml conversion. The source `Derivation of value` and `Source` columns are omitted from the harmonized schema, but estimated and calculated values are kept as numbers and not dropped (`Estimation` 7,983, `Automated calculation` 9,334, `Calculation on the basis of ingredients` 21,338, `-` 15,948; blank derivation = the 1,467 missing cells). The blank `Matrix unit` of `756-FSVO-G1539` (Pizza with four cheeses, baked) is treated as per 100 g edible portion. Nutrient vocabulary: 39 shared with the four upstream sources, 4 JP-only reuse, 2 CH-only new names (`Chloride||MG` confirmed, `Vitamin A, RE||UG` provisional); see `SOURCE.md` and the local QA report §7–§8. Chinese food-name translation has Q1 1,131 / Q2 115 / Q3 0; the 115 Q2 rows are in `translation/Q2_Q3_REVIEW.csv`.
- **Translation files (`translation/foods_zh.csv`, `translation/food_nutrients_zh.csv`):** add the Chinese names (`food_name_zh`, `nutrient_name_zh`, `unit_zh`) and translation QA columns (`quality_grade`, `note`). The source-language name column is `food_name_<lang>` (e.g. `food_name_ja` for the Japanese source, `food_name_ko` for the Korean source, `food_name_en` for the Swiss English source) alongside `food_id` and the metadata columns.
- **Q2/Q3 review lists (`translation/Q2_Q3_REVIEW.csv`):** one file per library listing all rows with `quality_grade` `Q2` or `Q3` (all libraries currently have Q3 = 0). Columns: `food_id`, `source_database`, `name_language`, `food_name_original` (the source-language food name), `food_name_zh` (current Chinese translation), `quality_grade`, `note`. Files are UTF-8 BOM + CRLF. The Swiss list `SwissFoodCompositionDatabase（7.1）/translation/Q2_Q3_REVIEW.csv` contains 115 Q2 rows and 0 Q3 rows.
- **Identifier registry and legacy map:** `dataset_registry.csv` registers every dataset code with its ISO 3166-1 numeric code, source database, official name/URL and code basis; `food_id_map.csv` maps the legacy integer `food_id` values of the six earlier libraries (29,625 rows; `source_database,old_food_id,new_food_id,source_food_id`, UTF-8 without BOM + CRLF) to their new ISO/dataset-code string IDs. The Swiss library was created directly with string IDs and has no legacy integer IDs, so it is not in `food_id_map.csv`.
