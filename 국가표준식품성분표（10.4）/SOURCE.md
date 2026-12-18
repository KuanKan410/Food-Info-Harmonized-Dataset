# 국가표준식품성분표（10.4） - Korea (KR)

This directory is built directly from the Rural Development Administration
(RDA) National Standard Food Composition Database 10.4 (국가표준식품성분 DB
10.4, 3,366 foods, up to 130 nutrients plus salt equivalent). It is not one
of the four national subsets of *Food Info Harmonized Food Composition
Dataset (v1)*. Values are per 100 g of edible portion; nutrient names and
units are harmonized to the Food Info vocabulary.

| Item | Value |
|---|---|
| National database | 국가표준식품성분 DB 10.4 (Korean Food Composition Database 10.4) |
| Country | South Korea (KR) |
| Publisher | 농촌진흥청 (Rural Development Administration, RDA) / 국립식량과학원 (NICS) |
| Source licence | 공공누리 제1유형 (KOGL Type 1, 출처표시) |
| Official source | https://www.nics.go.kr/food/kfi/fct/fctIntro/list?menuId=PS03562 ; https://koreanfood.rda.go.kr |
| Foods in this directory | 3,366 |
| Nutrient values in this directory | 307,785 |
| Distinct nutrient (name, unit) pairs | 131 |

## Required attribution

농촌진흥청, 2026. 국가표준식품성분 DB 10.4. https://koreanfood.rda.go.kr

Rural Development Administration, 2026. Korean Food Composition Database 10.4. https://koreanfood.rda.go.kr

## Metadata notes

- `food_id = 410-RDA-<DB10.4 색인>` (ISO 3166-1 numeric 410 + dataset code + source `DB10.4 색인` column A, 1–3613,
  non-consecutive; 3,366 unique values; last row `410-RDA-3270`; max `food_id`
  `410-RDA-3613`).
- `source_database=RDA (Korea)`, `countries=KR`, `name_language=ko`.
- `food_category_id` and `publication_date` are empty (the source does not
  provide harmonized category IDs or a single publication date).
- `nutrient_count` is recomputed from `food_nutrients.csv` (6–131, mean 91.44).
- `폐기율` (Refuse, column 136 / `REFUSE` in 부록3) is not included as a
  nutrient. The 131 nutrient columns are main-sheet columns 5–135:
  130 nutrients plus `식염상당량`, which is included as
  `Salt equivalent||G` (食盐当量, JP-only vocabulary pair).
- Source cell parsing: parenthesised values keep the numeric value (source
  imputed/calculated values, e.g. `(95.0)` → `95`, `(6,229)` → `6229` or
  `(1,100)` → `1100`); `Tr` / `tr` / `(Tr)` → `0`; `-` → missing (no row
  emitted); Excel float noise is canonicalised (e.g.
  `9.8800000000000008` → `9.88`, `7.6999999999999999E-2` → `0.077`).
- Unit handling: source units `kcal/g/mg/μg` map to `KCAL/G/MG/UG`. Where
  the harmonized vocabulary only uses `G` for a nutrient class (amino acids
  and individual fatty acids, source `mg/100 g`), amounts are converted
  exactly `mg → g` (÷1000); no other conversions are needed.
- Chinese translations (`translation/foods_zh.csv`,
  `translation/food_nutrients_zh.csv`) keep the source names alongside the
  translated names and add the translation QA columns `quality_grade` /
  `note`. Food-name grading: Q1 2,675 / Q2 691 / Q3 0 (Q2 entries retain
  Korean cultivar/cut/species names in original where no standard Chinese
  name exists; review details in the local `translation/audit/` directory).

## Files in this directory

- `foods.csv` - one row per food (harmonized schema, 3,366 rows).
- `food_nutrients.csv` - long format, one row per (food, nutrient) (307,785 rows).
- `translation/foods_zh.csv` - Chinese food-name translation (3,366 rows).
- `translation/food_nutrients_zh.csv` - Chinese nutrient-name and unit translation (307,785 rows).
- `SOURCE.md` - this attribution note.
- `LICENSE` - licence and terms of use summary.

## KR-only nutrient names

The final dataset has 131 distinct (nutrient, unit) pairs: 114 use names
shared with USDA, AUSNUT, Ciqual or CoFID, 7 reuse JP-only names, and 10 are
KR-only (5 confirmed standard chemical/nutrient names and 5 provisional
aggregate names pending upstream vocabulary merge). Review details are in
`translation/audit/VOCAB_REVIEW.csv` (local) and
`translation/audit/qa_report.md` §7.

| Nutrient name (EN) | Unit | Chinese name | Status |
|---|---|---|---|
| Nicotinic acid | MG | 烟酸（尼克酸） | confirmed |
| Nicotinamide | MG | 烟酰胺 | confirmed |
| Pyridoxine | MG | 吡哆醇 | confirmed |
| Vitamin E, total | MG | 维生素E（总量） | provisional |
| Vitamin K | UG | 维生素K | provisional |
| Vitamin K2 | UG | 维生素K2 | confirmed |
| Amino acids, essential, total | G | 必需氨基酸总量 | provisional |
| Taurine | MG | 牛磺酸 | confirmed |
| Fatty acids, total essential | G | 脂肪酸（总必需） | provisional |
| Fatty acids, total unsaturated | G | 脂肪酸（总不饱和） | provisional |
