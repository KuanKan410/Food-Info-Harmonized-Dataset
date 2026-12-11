# Workflow Reference

Concrete commands and file formats for the seven-step process. Replace `USDA` with the
target database directory (for example `CoFID`, `Ciqual`, `AUSNUT`).

## 0. Directory layout

```
<dataset>/                      # untouched source, never modified
  foods.csv
  food_nutrients.csv
  SOURCE.md
  translation/                  # everything created here
    data/
      terminology_nutrient.tsv
      terminology_unit.tsv
      terminology_food.tsv
      duplicate_names.csv
    chunks/
      MANIFEST.tsv
      foods_001.tsv ... foods_028.tsv        # id + name, no header
      foods_001.zh.tsv ... foods_028.zh.tsv  # output, 4 columns + header
    foods_zh.csv
    food_nutrients_zh.csv
    chunk_names.py
    verify_chunks.py
    merge_chunks.py
    rewrite_duplicates.py
    test_merge_output.py
    DELIVERY_REPORT.md
    REVIEW_LISTS.md
```

## 1. Scope measurement

```python
import csv, collections
csv.field_size_limit(10**7)
with open('foods.csv', newline='', encoding='utf-8-sig') as f:
    foods = list(csv.DictReader(f))
with open('food_nutrients.csv', newline='', encoding='utf-8-sig') as f:
    nutr = list(csv.DictReader(f))

print(len(foods), 'foods;', len(nutr), 'nutrient rows')
print('distinct food_name  :', len({r['food_name'] for r in foods}))
print('distinct nutrient   :', len({r['nutrient_name'] for r in nutr}))
print('distinct units      :', len({r['unit'] for r in nutr}))
print('distinct name|unit  :', len({(r['nutrient_name'], r['unit']) for r in nutr}))
```

Compositionality check (tells you whether the corpus is term-driven or free text):

```python
import re, collections
tok = collections.Counter()
for r in foods:
    for w in re.findall(r"[A-Za-z][A-Za-z'+.\-]*", r['food_name']):
        tok[w.lower()] += 1
total, cum = sum(tok.values()), 0
for i, (w, c) in enumerate(tok.most_common(), 1):
    cum += c
    if i in (100, 200, 300, 500, 800):
        print(f'top {i}: {cum/total*100:.1f}% coverage')
```

## 2. Terminology files

`data/terminology_nutrient.tsv` — one row per distinct nutrient name, in first-appearance
order:

```
en	zh	note
Water	水	
Energy	能量	kJ 与 KCAL 同名，用 unit 列区分
Fatty acids, total saturated	总饱和脂肪酸	SFA
```

`data/terminology_unit.tsv`:

```
en	zh
G	克
MG	毫克
UG	微克
KCAL	千卡
kJ	千焦
IU	国际单位
mg	毫克
SP_GR	比重
```

`data/terminology_food.tsv` — high-frequency food vocabulary:

```
en	zh	category	match_type
cooked	熟的	preparation	exact
separable lean only	可分离纯瘦肉	meat	exact
Alaska Native	阿拉斯加原住民	origin	exact
```

Verification that coverage is complete (run before dispatching any chunk):

```python
import csv
with open('data/terminology_nutrient.tsv', encoding='utf-8-sig') as f:
    rows = list(csv.DictReader(f, delimiter='\t'))
src = {r['nutrient_name'] for r in nutr}
got = {r['en'] for r in rows}
assert not src - got, f'missing: {sorted(src - got)}'
assert not [r for r in rows if not r['zh'].strip()], 'empty translation'
dupes = [z for z, c in collections.Counter(r['zh'] for r in rows).items() if c > 1]
print('shared zh strings (check intentional):', dupes)
```

## 3. Chunk format

`chunks/foods_001.tsv` — tab separated, **no header**, two columns:

```
167512	Pillsbury Golden Layer Buttermilk Biscuits, Artificial Flavor, refrigerated dough
167513	Pillsbury, Cinnamon Rolls with Icing, refrigerated dough
```

`chunks/MANIFEST.tsv` — tab separated with header:

```
chunk	count	first_id	last_id
foods_001.tsv	500	167512	168011
...
foods_028.tsv	158	2710735	2747676
```

Total of `count` must equal the source row count. Assert it:

```python
import csv
mf = list(csv.DictReader(open('chunks/MANIFEST.tsv', encoding='utf-8-sig'), delimiter='\t'))
assert sum(int(e['count']) for e in mf) == len(foods)
```

## 4. Chunk output format

`chunks/foods_001.zh.tsv` — tab separated, **with header**, four columns:

```
food_id	food_name_zh	quality_grade	note
167512	Pillsbury 金层酪乳比司吉，人工香料，冷藏面团	Q1	Pillsbury
```

Grade semantics:

| Grade | Meaning |
| --- | --- |
| `Q1` | all content words translated with confidence; brand names may remain in the original script |
| `Q2` | main content translated, a few proper nouns transliterated with the original in `note` |
| `Q3` | many unknowns, significant source text retained, needs targeted revision |

## 5. Per-chunk verification

```python
import csv, collections
def verify(n):
    p = f'chunks/foods_{n:03d}'
    src = [l.rstrip('\n').split('\t') for l in open(p+'.tsv', encoding='utf-8') if l.strip()]
    rows = list(csv.reader(open(p+'.zh.tsv', encoding='utf-8-sig'), delimiter='\t'))
    hdr, d = rows[0], rows[1:]
    ok = (len(d) == len(src)
          and [r[0] for r in d] == [s[0] for s in src]
          and all(len(r) == 4 for r in d)
          and all(r[1].strip() for r in d)
          and hdr == ['food_id', 'food_name_zh', 'quality_grade', 'note'])
    print(n, 'pass' if ok else 'FAIL', dict(collections.Counter(r[2] for r in d)))
    return ok
```

Also confirm no BOM: `open(p+'.zh.tsv','rb').read(6) == b'food_i'`.

## 6. Merge

Merge joins on id, never on row position, and keeps source order:

```python
for src_row in foods:                       # source order is authoritative
    t = merged.get(src_row['food_id'])
    out_row = dict(src_row)                 # every original column kept as-is
    out_row['food_name_zh'] = t['food_name_zh']
    out_row['food_name_en'] = src_row['food_name']
    out_row['quality_grade'] = t['quality_grade']
    out_row['note'] = t['note']
```

Report rather than absorb problems: missing ids, extra ids, duplicate ids, unmapped
nutrient names, unmapped units, invalid grades.

## 7. Invariant tests

See `references/checklist.md` for the full template. The essential ones:

- row count and id order equal the source,
- metadata columns byte-identical,
- numeric column compared row by row (`zip(src, out)`),
- grade distribution equals the translated chunks' counts,
- every distinct nutrient name and unit has a translation.

## 8. Delivery report sections

1. Files and column structures, with sizes.
2. Scope table: layer, count, method, coverage.
3. Grade distribution with definitions.
4. Verification evidence: test names and pass counts, plus row counts compared.
5. Known issues: duplicate classification, outliers, source defects.
6. Reproduction commands, verbatim.

## Reusing on a sibling database

The three sibling databases share the schema, so the same run applies with these changes:
re-measure scope (counts differ), reuse `terminology_nutrient.tsv` and
`terminology_unit.tsv` verbatim (the nutrient vocabulary is harmonised across providers),
extend `terminology_food.tsv` with the new corpus's top terms, then repeat steps 3–8. Keep
each database's translation inside its own directory so the provenance stays intact.
