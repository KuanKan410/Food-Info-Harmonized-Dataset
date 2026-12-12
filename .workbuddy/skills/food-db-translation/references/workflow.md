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
      _terms_head.tsv, _terms_mod.tsv, _terms_extra*.tsv   # part files, not hand-edited
      duplicate_names.csv
      cross_chunk_divergences.tsv
      head_word_divergences.tsv
      source_checksums.txt
    chunks/
      MANIFEST.tsv
      foods_001.tsv ... foods_028.tsv        # id + name, no header
      foods_001.zh.tsv ... foods_028.zh.tsv  # output, 4 columns + header
    foods_zh.csv
    food_nutrients_zh.csv
    build_terminology.py
    chunk_names.py
    verify_chunks.py
    check_cross_chunk.py
    check_head_words.py
    merge_chunks.py
    gen_review_lists.py
    test_merge_output.py
    DELIVERY_REPORT.md
    REVIEW_LISTS.md
```

Run the scripts from the `translation/` directory (either copy them there or invoke them by
absolute path). They resolve `chunks/` and `data/` relative to the current directory when a
`chunks/MANIFEST.tsv` is present there, so the same script works both from a skill checkout
and from a per-database translation folder.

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

### Building the food terminology from part files

Do not edit the merged table directly. Keep `_terms_head.tsv` (head nouns),
`_terms_mod.tsv` (descriptors), and numbered `_terms_extra*.tsv` files (terms learned from
each finished chunk). A `build_terminology.py` concatenates the parts, rejects empty `zh`
and conflicting duplicates, derives the nutrient/unit tables from a sibling database plus
explicit additions, and asserts 100% coverage of the current corpus. Run it after every
terminology change; the command output is the provenance record.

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

Also confirm no BOM: `open(p+'.zh.tsv','rb').read(6) == b'food_i'` and no `b'\r\n'`.

Use `scripts/verify_chunks.py` rather than re-typing this snippet. Its chunk filter accepts
`1`, `001` and `foods_001`; it prints `chunks checked` and exits non-zero when the filter
matches nothing. Without that guard, `python verify_chunks.py 1` silently checks zero chunks
and reports a false PASS.

## 5a. Cross-chunk audit (before merging)

```bash
python scripts/check_cross_chunk.py
```

It pairs source segments with translated segments by comma position (only when counts
match), then lists each English segment with its Chinese variants and example ids. Triage:

- real drift (`full strength` 全强度/全浓度, `hemp` 大麻籽/火麻籽, `added meat`,
  `made from dry mix`) → patch all affected **chunk** files, add the winning wording to a
  terminology part file, re-run `build_terminology.py`, re-verify the touched chunks;
- context-dependent (`rice` 米饭/米, `chicken` 鸡肉/鸡蛋, `sparkling` 起泡/气泡) → keep and
  list in the delivery report.

Do not skip this on a short corpus: AUSNUT had 8 chunks and still produced four real drift
groups. Note that some apparent divergences are alignment artefacts from parentheticals;
judge with the ids, never from the counts alone.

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

## 6a. Head-word scan and duplicate analysis (after merging)

```bash
python scripts/check_head_words.py     # source head -> Chinese first segment
python scripts/gen_review_lists.py     # duplicate target strings, three classes
```

The head-word scan groups rows by the source name's first segment and reports departures
from that head's usual Chinese first segment. It finds copy/paste errors that duplicate
analysis cannot see: `Ostrich, meat, cooked` rendered with the Chinese word for emu, or
`Wine, white` rendered as tea. Fix these in the chunk file and re-run the merge; never edit
`foods_zh.csv` directly.

Duplicate analysis remains necessary but may legitimately return zero groups on a fully
distinct corpus (AUSNUT: 3,735 distinct names → 0 groups). A zero result does not mean the
translation is clean — the head-word scan is the screen that still works in that case.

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
5. Corrections table: problem → fix → rows affected; distinguish applied fixes from
   suggestions that were only recorded.
6. Known issues: duplicate classification, cross-chunk divergences judged as
   context-dependent, outliers, source defects.
7. Cross-database inheritance: which terms came from a sibling database and which
   regional overrides were deliberate.
8. Reproduction commands, verbatim.

## Reusing on a sibling database

The three sibling databases share the schema, so the same run applies with these changes:
re-measure scope (counts differ), reuse `terminology_nutrient.tsv` and
`terminology_unit.tsv` verbatim (the nutrient vocabulary is harmonised across providers),
extend `terminology_food.tsv` with the new corpus's top terms, then run the full pipeline
including the cross-chunk audit and head-word scan. Keep each database's translation inside
its own directory so the provenance stays intact.

Before reusing the food terminology, check regional meaning: `Biscuit` is the US quick bread
in USDA but a cookie in AUSNUT, and terms such as `Capsicum`, `Choko`, `Cordial`, `Sultana`
and `Muesli` have Australian senses that must not inherit the US wording. Record each
override with its frequency in the new design document.
