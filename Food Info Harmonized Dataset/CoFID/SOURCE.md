# CoFID (UK) - United Kingdom (GB)

Subset extracted from the *Food Info Harmonized Food Composition Dataset (v1)*
(DOI: https://doi.org/10.5281/zenodo.21527348). Values are per 100 g of edible
portion; nutrient names and units are harmonized by Food Info.

| Item | Value |
|---|---|
| National database | CoFID (UK) |
| Country | United Kingdom (GB) |
| Publisher | Office for Health Improvement and Disparities (OHID), formerly Public Health England. McCance & Widdowson's Composition of Foods Integrated Dataset (CoFID) 2021. |
| Source licence | Open Government Licence v3.0 |
| Official source | https://www.gov.uk/government/publications/composition-of-foods-integrated-dataset-cofid |
| Food Info documentation | https://food-info.org/data-sources |
| Foods in this directory | 2,886 |
| Nutrient values in this directory | 95,549 |

## Required attribution

Contains public sector information licensed under the Open Government Licence v3.0.

## How to cite

> Carter, P. (2026). *Food Info Harmonized Food Composition Dataset (v1): four
> national databases in a common schema.* Zenodo.
> https://doi.org/10.5281/zenodo.21527348

Please also cite the underlying national database where appropriate. Each
underlying value remains governed by its source database's own licence.

## Files in this directory

- `foods.csv` - one row per food (harmonized schema; rows from this source only).
- `food_nutrients.csv` - long format, one row per (food, nutrient), restricted to
  the food IDs in `foods.csv`.
- `SOURCE.md` - this attribution note.
