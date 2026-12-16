# USDA FoodData Central - United States (US)

Subset extracted from the *Food Info Harmonized Food Composition Dataset (v1)*
(DOI: https://doi.org/10.5281/zenodo.21527348). Values are per 100 g of edible
portion; nutrient names and units are harmonized by Food Info.

| Item | Value |
|---|---|
| National database | USDA FoodData Central |
| Country | United States (US) |
| Publisher | U.S. Department of Agriculture, Agricultural Research Service. FoodData Central (SR Legacy, Foundation, FNDDS). |
| Source licence | Public domain (U.S. Government work). No restrictions on commercial use. |
| Official source | https://fdc.nal.usda.gov |
| Food Info documentation | https://food-info.org/data-sources |
| Foods in this directory | 13,658 |
| Nutrient values in this directory | 1,010,670 |

## Required attribution

U.S. Department of Agriculture, Agricultural Research Service, FoodData Central.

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
