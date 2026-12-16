# Food Info Harmonized Food Composition Dataset (v1)

A harmonized food-composition dataset that merges four national reference
databases into a single common schema, with per-100 g nutrient values and
source attribution. Published by Food Info (DCPNET LTD).

Most published food-composition tables are national and siloed, each with its own
schema, nutrient vocabulary, units, and file format. This dataset's contribution is
the **harmonization**: four official databases brought into one consistent schema
and nutrient vocabulary, per 100 g, so a researcher can query across countries
without re-deriving the merge themselves.

This first release (v1) covers the four databases whose licences unambiguously
permit third-party redistribution. Further national databases (e.g. Denmark,
Canada, Finland) are planned for later versions under the same concept DOI.

## Sources

| Database | Country | Foods | Source licence |
|---|---|---|---|
| USDA FoodData Central (SR Legacy, Foundation, FNDDS) | United States | 13,658 | Public domain (U.S. Government work) |
| CoFID — McCance & Widdowson's Composition of Foods Integrated Dataset | United Kingdom | 2,886 | Open Government Licence v3.0 |
| Ciqual — ANSES French food composition table | France | 3,442 | Licence Ouverte 2.0 |
| AUSNUT — FSANZ | Australia | 3,735 | CC-BY 3.0 AU |

**23,721 foods** in total (reference foods carrying at least 8 reported nutrients).

Open Food Facts (ODbL share-alike) and FDC Branded (crowdsourced product labels)
are intentionally excluded. Denmark's Frida, Canada's CNF and Finland's Fineli are
held for a later version — Frida's permission does not clearly extend to
third-party redistribution under CC-BY, and CNF/Fineli are not yet part of this
release.

## What's in it

Two linked CSV files (see `DATA_DICTIONARY.md`):

- `foods.csv` — one row per food: id, source database, country, name language, name, completeness.
- `food_nutrients.csv` — long format, one row per (food, nutrient): id, nutrient, unit, amount per 100 g.

Scope: reference-database foods carrying a complete label (at least 8 reported
nutrients) — 23,721 foods and 1,343,962 nutrient values across the four databases
(see the Sources table for the per-database breakdown).

## Method

1. Each national database is ingested with its native identifiers, units, and
   nutrient definitions preserved.
2. Nutrients are mapped to a common vocabulary and units are normalized so a value
   means the same thing across sources.
3. All values are expressed **per 100 g of edible portion**.
4. Foods below the 8-nutrient completeness threshold are excluded so the release is
   usable rather than sparse.

No nutrient values are altered from their source; only the schema, nutrient names,
and units are harmonized.

## Licence

The **harmonized compilation** (this dataset's structure, nutrient mapping, and
selection) is released under **Creative Commons Attribution 4.0 (CC-BY 4.0)**.

Each underlying value remains governed by its **source database's own licence**
(table above). All source licences permit redistribution with attribution. Users
must retain attribution to the original national databases, not only to Food Info.

Full licence texts for each source database are in the `LICENSE` file within each
database directory.

## How to cite

> Carter, P. (2026). *Food Info Harmonized Food Composition Dataset
> (v1): four national databases in a common schema.* Zenodo.
> https://doi.org/10.5281/zenodo.21527348

Please also cite the underlying national databases where appropriate for your work.

## Provenance

Compiled from the Food Info database (https://food-info.org), which aggregates the
above sources. Full source attribution and licences: https://food-info.org/data-sources

---

## Chinese Translation

Each database directory contains a `translation/` subdirectory with Simplified
Chinese translations of food names and nutrient names:

- `foods_zh.csv` — Chinese food names (`food_name_zh`), quality grade, and notes
- `food_nutrients_zh.csv` — Chinese nutrient names (`nutrient_name_zh`) and unit names (`unit_zh`)

| Database | Translated foods | Translated nutrient values | Quality (Q1/Q2/Q3) |
|---|---|---|---|
| USDA | 13,658 | 1,010,670 | 87.0% / 13.0% / 0% |
| AUSNUT | 3,735 | 134,460 | 94.2% / 5.8% / 0% |
| Ciqual | 3,442 | 103,283 | 63.0% / 37.0% / 0% |
| CoFID | 1,000 (partial) | 31,849 | — |

The Chinese translations are released under the same CC-BY 4.0 licence as the
harmonized compilation. Underlying data values remain governed by their source
database's own licence.
