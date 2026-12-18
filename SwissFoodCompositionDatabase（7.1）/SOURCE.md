# SwissFoodCompositionDatabase（7.1） - Switzerland (CH)

This directory is built directly from the Swiss Food Composition Database
V 7.1 (01.07.2026), published by the Federal Food Safety and Veterinary
Office (FSVO), Switzerland. It is not one of the four national subsets of
*Food Info Harmonized Food Composition Dataset (v1)*. Values are per 100 g of
edible portion; nutrient names and units are harmonized to the Food Info
vocabulary.

| Item | Value |
|---|---|
| National database | Swiss Food Composition Database V 7.1 (01.07.2026) |
| Country | Switzerland (CH) |
| Publisher | Federal Food Safety and Veterinary Office (FSVO), Switzerland |
| Source licence | terms_by — Open use. Must provide the source |
| Official source | https://naehrwertdaten.ch/en/ |
| Download page | https://naehrwertdaten.ch/en/downloads/ |
| Foods in this directory | 1,246 (Generic 1,216 + Branded 30) |
| Nutrient values in this directory | 54,603 (Generic 53,575 + Branded 1,028) |
| Distinct nutrient (name, unit) pairs | 45 |

## Required attribution

Swiss Food Composition Database, Federal Food Safety and Veterinary Office (FSVO), naehrwertdaten.ch, Version 7.1 (01.07.2026)

## Metadata notes

- `food_id = 756-FSVO-G<ID>` (Generic Foods) or `756-FSVO-B<ID>` (Branded
  foods): ISO 3166-1 numeric 756 + dataset code FSVO + sheet marker (`G`/`B`)
  + the workbook `ID` column, stored as a string. Examples:
  `756-FSVO-G10533` (Agar Agar), `756-FSVO-B1253` (Amaro Ramazzotti
  (30 vol%)). Generic rows keep source order (1,216) and are followed by
  Branded rows in source order (30): 1,246 unique IDs.
- `source_database=FSVO (Switzerland)`, `countries=CH`, `name_language=en`.
- `publication_date=2026-07-01` (source version date 01.07.2026) in both `foods.csv` and `translation/foods_zh.csv`.
- `food_category_id` is empty (the source `Category` column is an English
  folder path, not a harmonized Food Info category ID).
- `nutrient_count` is recomputed from `food_nutrients.csv`: 8–45
  (mean 43.82); Generic 8–45 (mean 44.06), Branded 10–41 (mean 34.27).
- The source is the English-language workbook
  `sources/CH/Swiss_food_composition_database.xlsx` (SHA-256
  `323bae2eecd639d2c3b3bf3797d30b1426ccb0253fb62810f522778b38089196`).

## Source workbook structure

- Four sheets: `Generic Foods` (1,216 data rows; header on Excel row 3, data
  from row 4; trailing blank rows skipped by non-empty `ID`), `Branded foods`
  (30 data rows: 26 mineral waters and 4 alcoholic beverages), `Sources`
  (296 source records referenced by the per-nutrient `Source` column) and
  `Nutrient codes`.
- 144 columns per sheet, of which 45 are nutrient columns (source columns
  8–140 in steps of 3). Each nutrient column is followed by
  `Derivation of value` and `Source`; metadata columns are `ID`, `ID V 4.0`,
  `ID SwissFIR`, `Name`, `Synonyms`, `Category`, `Density`, `Matrix unit`,
  `Record has changed`.
- `Matrix unit` is `per 100g edible portion` for 1,245 rows; only
  `756-FSVO-G1539` (Pizza with four cheeses, baked) has a blank `Matrix unit`
  and is treated as per 100 g edible portion. No ml → g conversion is applied
  from the `Density` column.

## Parsing rules

- All amounts are per 100 g of edible portion; no portion or density
  conversions are applied.
- `tr.` (trace) and `<x` (below limit of detection, e.g. `<0.5`) → `0`.
- `n.d.`, blank cells and `-` → missing (no row emitted).
- Numeric cells are parsed exactly and canonicalised: Excel float noise and
  scientific notation are normalised (e.g. `74.099999999999994` → `74.1`,
  `17.899999999999999` → `17.9`, `7.0000000000000007E-2` → `0.07`,
  `1E-3` → `0.001`).
- Source units `kJ`, `kcal`, `g`, `mg`, `µg` map to target units `kJ`,
  `KCAL`, `G`, `MG`, `UG` with `identity` conversion (no unit scaling).
- Cell statistics over 1,246 × 45 = 56,070 source cells: numeric 53,664,
  `tr.` 486, `<x` 453, missing 1,467 (Generic 52,658 / 484 / 433 / 1,145;
  Branded 1,006 / 2 / 20 / 322). Output rows = 56,070 − 1,467 = 54,603.

## Derivation / Source columns (explicitly omitted)

- The final schema follows the FIHD `foods.csv` + `food_nutrients.csv` layout
  and does **not** add `Derivation` or `Source` columns. Provenance remains
  traceable in the source workbook (`Derivation of value` and `Source` per
  nutrient column, with the `Sources` sheet).
- Estimated and calculated values are kept as numeric values and are **not**
  dropped. Counts over the same 56,070 source cells (all 54,603 emitted
  values are non-missing cells):
  - `-` (no derivation stated): 15,948
  - `Automated calculation`: 9,334
  - `Calculation on the basis of ingredients`: 21,338
  - `Estimation`: 7,983
  - blank: 1,467 (exactly the missing cells; no row emitted)
- Full per-column statistics are in `translation/audit/join_stats.json`
  (local) and summarised in `translation/audit/qa_report.md` §7.

## Branded foods

The 30 `Branded foods` entries (26 mineral waters and 4 alcoholic beverages:
Amaro Ramazzotti, Malibu Coconut, Pastis 51 de Marseille, Suze) are included
as `756-FSVO-B<ID>` rows. They contribute 1,028 nutrient rows and 10–41
nutrients per food (mean 34.27). Brand and product names remain the property
of their respective owners.

## Nutrient vocabulary (45 pairs)

Of the 45 distinct `(nutrient_name, unit)` pairs: 39 use names shared with the
four upstream FIHD sources, 4 reuse JP-only names (`Carbohydrate, available,
by difference||G`, `Salt equivalent||G`, `Carotene, beta equivalent||UG`,
`Niacin equivalent||MG`), and 2 are CH-only (`ch_new`). Mapping status counts:
39 `shared` / 4 `jp` / 2 `ch_new`; conversion is `identity` for all 45.

| Nutrient name (EN) | Unit | Chinese name | Status |
|---|---|---|---|
| Chloride | MG | 氯（Cl） | confirmed |
| Vitamin A, RE | UG | 维生素A（视黄醇当量 RE） | provisional (pending upstream vocabulary merge) |

Mapping details: `scripts/ch/maps/ch_nutrients.csv`; review:
`translation/audit/VOCAB_REVIEW.csv` (local) and `qa_report.md` §8.

## Files in this directory

- `foods.csv` - one row per food (1,246 rows).
- `food_nutrients.csv` - long format, one row per (food, nutrient) (54,603 rows).
- `translation/foods_zh.csv` - Chinese food-name translation (1,246 rows).
- `translation/food_nutrients_zh.csv` - Chinese nutrient-name and unit translation (54,603 rows).
- `translation/Q2_Q3_REVIEW.csv` - Q2/Q3 review list (115 Q2 rows, 0 Q3).
- `SOURCE.md` - this attribution note.
- `LICENSE` - licence and terms of use summary.

## Registry and legacy ID map

- `repo/dataset_registry.csv` registers `FSVO` / ISO numeric `756` /
  `FSVO (Switzerland)` / `Swiss Food Composition Database 7.1` with status
  `active`.
- `repo/food_id_map.csv` still maps only the six earlier libraries that used
  legacy integer IDs (29,625 rows). The Swiss dataset was created directly with
  string IDs (`756-FSVO-G<ID>` / `756-FSVO-B<ID>`) and has no legacy integer
  food_id, so no Swiss rows are added to `food_id_map.csv`.

## Chinese translations and QA

- Food names: 1,246 rows translated from the English workbook in 3 chunks
  (416 + 415 + 415), merged and audited; unchanged columns remain
  byte-identical to the merged chunks. Quality grades: Q1 = 1,131 (90.8%),
  Q2 = 115 (9.2%, all 30 Branded foods plus 85 Generic foods), Q3 = 0;
  duplicate `food_name_zh` groups = 0.
- Q2 review: 139 initial Q2 entries → 24 `promote_Q1` + 1
  `fix_translation_promote_Q1` = 25 promoted to Q1, 6 retranslated; plus 1
  extra Q1→Q2 consistency fix (Nutella) now recorded in
  `Q2_REVIEW_RESOLVED.csv` as `reclassify_Q2` (140 resolved rows total
  covering all final Q2/Q3 entries), giving final Q1 1,131 / Q2 115 /
  Q3 0. Details are in `translation/audit/Q2_REVIEW.csv`,
  `Q2_REVIEW_RESOLVED.csv`, `phrase_consistency.csv` and `qa_report.md`
  (local, not committed).
- Nutrient names/units: 45 pairs mapped to the Food Info vocabulary and Chinese
  names; `translation/food_nutrients_zh.csv` has 54,603 rows aligned with
  `food_nutrients.csv` (UTF-8 BOM + CRLF).
- The 2 CH-only nutrient names are reviewed in
  `translation/audit/VOCAB_REVIEW.csv` (local); the full licence and required
  attribution are in `LICENSE` and the root `NOTICE`.
