# Checklist

## Before dispatch

- [ ] Scope measured with the `csv` module: distinct food names, distinct nutrient names,
      distinct units, total nutrient rows.
- [ ] SHA-256 of both source CSVs recorded as a pre-run baseline.
- [ ] Nutrient/unit tables inherited from a sibling database where the schema is harmonised;
      every missing entry explicitly decided; regional overrides of food terms documented.
- [ ] Translation mechanism agreed with the user (model translation of names; scripts for
      nutrients, units and structure) — no rule engine for the name layer.
- [ ] Delivery format agreed: target-language CSV, column order, whether the original text
      stays as a parallel column.
- [ ] Chunk size and execution mode agreed (serial vs parallel, approval between chunks).
- [ ] `terminology_nutrient.tsv` covers every distinct nutrient name; no empty `zh`.
- [ ] `terminology_unit.tsv` covers every distinct unit code.
- [ ] `terminology_food.tsv` covers the top ~500 tokens of the corpus.
- [ ] All near-pair disambiguations decided **now** (`Cookie`/`Crackers`,
      `corn chips`/`tortilla chips`, `Collards`/`Kale`, `grated`/`shredded`,
      `low fat`/`reduced fat`, `sugarless`/`sugar free`, `Muesli`/`Granola`).
- [ ] Source wording variants mapped to one string (`no fat added` = `no added fat`;
      `Couscous` = `Cous cous`); species/cut confusables settled (`scotch fillet`, Ostrich/Emu).
- [ ] Food terminology built from part TSVs by a reproducible `build_terminology.py`.
- [ ] Chunks written with `MANIFEST.tsv`; sum of counts equals source row count.
- [ ] Output of one sample chunk exists (10 rows) and has been read back to confirm style.

## During the run

- [ ] First and last ten rows of each chunk read before writing chunk-specific guidance.
- [ ] A sample of the last completed `.zh.tsv` read before each dispatch; prompt/disk
      conflicts resolved in favour of the disk.
- [ ] Each worker receives: terminology paths, chunk path, output path, exact header,
      grade definitions, preservation rules, verification requirement, and the instruction
      to report every term it had to translate without a terminology entry.
- [ ] Each worker writes via Python `csv` (`delimiter='\t'`, `encoding='utf-8'`,
      `lineterminator='\n'`), header copied verbatim from the previous chunk.
- [ ] Each chunk verified independently: rows, id order, four columns, non-empty, valid
      grade, no BOM/CRLF, no raw ASCII comma, no repeated head-noun word.
- [ ] Verifier's `chunks checked` count confirmed > 0; a filter matching nothing fails.
- [ ] New terms from a worker appended to a part file, terminology rebuilt, affected earlier
      rows patched, and the new wording frozen — all before the next chunk is dispatched.
- [ ] Progress recorded (chunks done, rows done, grade totals) after every chunk.
- [ ] After any 429 or transport error, disk state re-checked before resuming.
- [ ] If the user requires approval between chunks: report, then stop. Framework
      completion notices are not approval.

## Before delivery

- [ ] Cross-chunk phrase audit run on all completed chunks; real drifts patched in chunk
      files and re-verified; remaining divergences classified as context-dependent.
- [ ] Merge run; zero unmapped nutrient or unit names.
- [ ] Head-word scan run on the merged table; species/category errors fixed in chunk files
      and the deliverable regenerated (never edited in place).
- [ ] Duplicate analysis run and classified into term collision / singular-plural / source
      duplicate, with the term-collision groups judged. A zero-group result is acceptable
      only after the head-word scan has been completed.
- [ ] Invariant test suite green.
- [ ] Grade distribution matches the translation stage (no silent downgrade).
- [ ] Source CSVs untouched (compare mtime or checksum against the pre-run value).
- [ ] Delivery report written with reproduction commands and a corrections table
      (problem → fix → rows affected), including fixes that were only *suggested* and not
      applied — do not present a suggestion as a completed correction.
- [ ] Outliers, cross-chunk divergences and source defects listed explicitly.

## Invariant test template

```python
import csv, collections, pytest
from pathlib import Path

HERE = Path(__file__).resolve().parent
USDA = HERE.parent
csv.field_size_limit(10**7)

def read(p, enc='utf-8'):
    with open(p, newline='', encoding=enc) as f:
        return list(csv.DictReader(f))

@pytest.fixture(scope='module')
def src_foods():     return read(USDA / 'foods.csv')
@pytest.fixture(scope='module')
def out_foods():     return read(HERE / 'foods_zh.csv', 'utf-8-sig')
@pytest.fixture(scope='module')
def src_nutrients(): return read(USDA / 'food_nutrients.csv')
@pytest.fixture(scope='module')
def out_nutrients(): return read(HERE / 'food_nutrients_zh.csv', 'utf-8-sig')

def test_row_count(src_foods, out_foods):
    assert len(out_foods) == len(src_foods)

def test_id_order(src_foods, out_foods):
    assert [r['food_id'] for r in out_foods] == [r['food_id'] for r in src_foods]

def test_id_unique(out_foods):
    ids = [r['food_id'] for r in out_foods]
    assert len(ids) == len(set(ids))

def test_translation_not_empty(out_foods):
    assert [r['food_id'] for r in out_foods if not r['food_name_zh'].strip()] == []

def test_original_text_backfilled(src_foods, out_foods):
    for s, o in zip(src_foods, out_foods):
        assert o['food_name_en'] == s['food_name']

@pytest.mark.parametrize('col', ['source_database', 'countries', 'name_language',
                                 'food_category_id', 'nutrient_count', 'publication_date'])
def test_metadata_untouched(src_foods, out_foods, col):
    for s, o in zip(src_foods, out_foods):
        assert o[col] == s[col], f'{col} changed at {s["food_id"]}'

def test_grade_distribution_frozen(out_foods):
    g = collections.Counter(r['quality_grade'] for r in out_foods)
    total = sum(g.values())
    # Replace with the real counts after the translation stage; this assertion is the
    # guard against a later run silently degrading quality.
    assert g['Q1'] + g['Q2'] + g['Q3'] == total

def test_nutrient_values_row_by_row(src_nutrients, out_nutrients):
    for s, o in zip(src_nutrients, out_nutrients):
        assert o['food_id'] == s['food_id']
        assert o['amount_per_100g'] == s['amount_per_100g']

def test_nutrient_names_all_translated(out_nutrients):
    assert {r['nutrient_name_en'] for r in out_nutrients if not r['nutrient_name_zh'].strip()} == set()

def test_units_all_translated(out_nutrients):
    assert {r['unit'] for r in out_nutrients if not r['unit_zh'].strip()} == set()
```

Run:

```bash
python -m pytest translation/test_merge_output.py -q
```

Expect roughly 40–50 s for a corpus of ~1M nutrient rows, because the numeric comparison
is row by row rather than sampled. Do not shorten it.
