---
name: food-db-translation
description: Translates large food-composition / nutrient databases (USDA FoodData Central, CoFID, Ciqual, AUSNUT and similar long-format nutrient CSVs) into another language by locking a terminology layer first, splitting the name column into fixed-size chunks translated by sub-agents, then merging back onto the untouched source table with invariant tests. Use when a dataset has thousands of food or nutrient names to translate and ids, numeric values and dates must survive byte-for-byte, or when translation work must be chunked, reviewed per chunk, and audited for duplicate or colliding translations.
agent_created: true
---

# Food Database Translation

## Purpose

Translate the textual layers of a food-composition database (food names, nutrient names,
unit codes) while leaving every identifier, numeric value and date untouched. The method
exists because a single pass over 10,000+ names produces uneven quality and no audit trail;
chunking with a locked terminology layer plus layered verification produces both.

Use this skill when:
- A nutrient CSV has thousands of distinct `food_name` / `nutrient_name` values to translate.
- The output must be a language-annotated CSV that joins back onto the original table.
- Multiple source databases (USDA, CoFID, Ciqual, AUSNUT) share one schema and need consistent wording.
- Reviewers must see what was translated, how confidently, and what still needs work.

Do not use the rule-engine approach (term substitution + longest-match assembly) for the
name layer. It was tried first on 13,658 USDA names and abandoned: compositional assembly
produces unreadable output on real food names, which are full of brands, grades and
preparation clauses. Semantic translation must be done by a model; scripts handle only
structure, terminology lookup and verification.

## Workflow

### 1. Quantify scope before planning anything

Parse the CSV with Python's `csv` module — never with `awk`, `cut` or naive `split(',')`.
Food names contain quoted commas and unbalanced quotes; shell parsing silently produces
wrong counts. Report distinct counts per translatable column, plus row totals.
Record SHA-256 of both source CSVs before any work; the delivery test must prove they are
unchanged.

### 2. Lock the terminology layer (main agent, before any chunk is dispatched)

Produce three TSVs under `data/`:

| File | Columns | Coverage |
| --- | --- | --- |
| `terminology_nutrient.tsv` | `en, zh, note` | every distinct nutrient name (e.g. 251) |
| `terminology_unit.tsv` | `en, zh` | every distinct unit code (e.g. 8) |
| `terminology_food.tsv` | `en, zh, category, match_type` | high-frequency food terms (~900) |

Build the food table from **part files** (`_terms_head.tsv`, `_terms_mod.tsv`,
`_terms_extra.tsv`, `_terms_extra2.tsv` …) through a `build_terminology.py`, not by hand-editing
the merged table. When a worker reports an uncovered term between chunks, append it to a new
part file, rebuild, patch the already-finished rows that use the old wording, and freeze the
result **before dispatching the next chunk**. A build script is the only way to prove the
terminology layer can be reconstructed.

Reuse the nutrient and unit tables from a sibling database verbatim when the schema is
harmonised — this is the main cross-database consistency lever. Filter them down to the
names actually present, and explicitly add the few missing entries. Food terms are **not**
safe to copy wholesale: regional meaning can invert (`Biscuit` = 比司吉 in USDA/US but
饼干 in AUSNUT/AU). Document every deliberate override in the design document.

Settle these at terminology time, never mid-run:
- one English concept maps to exactly one target string;
- near-pairs stay distinct (`Cookie`/`Crackers`, `corn chips`/`tortilla chips`,
  `Collards`/`Kale`, `grated`/`shredded`, `low fat`/`reduced fat`, `Muesli`/`Granola`);
- source wording variants of the same concept map to one string
  (`no fat added` = `no added fat`; `Couscous` = `Cous cous`);
- cuts and species that look interchangeable are not (`scotch fillet` is rib eye, never
  "Scottish tenderloin"; `Ostrich` is not `Emu`).

### 3. Chunk the name column

Run `scripts/chunk_names.py` after editing its CONFIG block. It writes
`chunks/foods_001.tsv … foods_NNN.tsv` (id + name, no header) plus `chunks/MANIFEST.tsv`
recording each chunk's row count so the merge step can detect losses.

Chunk size: 500 names. Below ~200 the dispatch overhead dominates; above ~600 a worker
starts truncating or summarising instead of translating.

### 4. Translate chunk by chunk with sub-agents

Dispatch one worker per chunk with `scripts/worker_prompt.md` as the prompt template.
Serialize the chunks unless the user asks otherwise: a fresh worker per chunk keeps context
clean, and serial execution lets the main agent verify each chunk before the next starts.
Reusing one long-lived worker saves reload cost but tends to ignore follow-up messages once
idle — if a worker goes idle after reporting, either send a message beginning with
`NEW TASK:` or spawn a fresh worker.

**Read the last completed `.zh.tsv` before writing the next dispatch prompt.** If your
instructions disagree with wording already on disk, the disk wins and the conflict must be
reported and resolved before dispatch. Two AUSNUT chunks were corrected this way
(`whole` for eggs → 整只; `full strength` → 全浓度).

Verify every chunk independently before dispatching the next: row count equals the manifest,
`food_id` order equals the source chunk, four columns, no empty translation, grade in
`{Q1,Q2,Q3}`, no BOM/CRLF, no raw ASCII comma in the translated name. Use
`scripts/verify_chunks.py` and **confirm its `chunks checked` count is greater than zero** —
a filter that matches nothing otherwise reports a false PASS.

If the user wants approval between chunks, every report ends in a waiting state. A framework
completion notification is not approval.

### 5. Audit the chunks before merging

Run `scripts/check_cross_chunk.py`. Per-chunk verification proves structure; it cannot see
that chunk 001 used one Chinese phrase and chunk 007 another for the same English phrase.
The script pairs source and translated segments by comma position (only when segment counts
match), then reports every English segment mapped to more than one Chinese string, with ids.

Triage the result into:
- **real drift** — same concept, different target string: patch all affected rows, add the
  winning wording to the terminology, re-verify the touched chunks;
- **context-dependent** — `rice` 米饭/米, `chicken` 鸡肉/鸡蛋, `sparkling` 起泡/气泡:
  keep, but list every group in the delivery report so a future four-database merge can
  decide a single policy.

Do not skip this step on a small corpus; AUSNUT (3,735 names, 8 chunks) still had four real
drift groups.

### 6. Merge

Run `scripts/merge_chunks.py`. It joins translations onto the source table by id, keeps
source order, and writes the translated CSV with both the target-language column and the
original text column retained for traceability. Nutrient rows are mapped through
`terminology_nutrient.tsv` / `terminology_unit.tsv`, and any unmapped name is reported
rather than passed through silently.

### 7. Scan the merged table, then analyse duplicates

First run `scripts/check_head_words.py`: group rows by the source name's first segment and
report rows whose Chinese first segment departs from the group's established wording. This
catches copy/paste errors that duplicate detection misses — `Ostrich, meat, cooked` translated
as 鸸鹋肉, `Wine, white` as 茶. Fix in the **chunk** file and re-merge, never by editing the
deliverable alone.

Then run `scripts/review_duplicates.py`. Raw duplicate counts overstate the problem: most
groups are source-data duplicates (same English name from different provider databases) or
singular/plural variants. The script classifies every group as
`A term collision` (different English, same translation — the only class needing
judgement), `B singular/plural`, or `C source duplicate`, and flags which A groups genuinely
need distinct wording. A fully distinct corpus legitimately yields zero groups — when that
happens, the head-word scan is the only remaining semantic screen, so do not omit it.

### 8. Prove the output with invariant tests

Write `test_merge_output.py` before trusting the merge, and keep it in the delivery. Assert:
row count equals source; id order equals source; ids unique; no empty translation; original
text backfilled exactly; every metadata column byte-identical; grade distribution equals the
translation stage's counts (this blocks silent downgrades); numeric values compared row by
row — not sampled; source SHA-256 matches the pre-run baseline. Template in
`references/checklist.md`.

### 9. Report

Delivery report must contain: files and sizes, scope/coverage table, grade distribution,
verification evidence, a **corrections table** (problem → fix → rows affected), cross-chunk
divergences classified into real fixes vs context-dependent, duplicate classification, source
defects, cross-database inheritance decisions, and reproduction commands.

## Hard rules

1. **Never modify the source CSV.** Translation lives in a sibling directory
   (`<dataset>/translation/`), so the dataset stays byte-identical and re-translatable.
2. **Numbers, dates, ids and unit codes are copied, never regenerated.** Compare them row by
   row in tests; one reformatted float invalidates the delivery.
3. **Write machine-read TSV/CSV with Python's `csv` module at `encoding="utf-8"`** (no BOM).
   Use `utf-8-sig` only for files a human will open in Excel. The file-write tool inserts a
   BOM on Windows; strip it or write through Python.
4. **Read with `utf-8-sig`** so a BOM never contaminates the first key (`\ufefffood_id`).
5. **Terminology rules are frozen before chunk 1.** Rules added at chunk 23 were never
   applied to chunks 1–22 and left exactly one outlier in a 140-row term family. Later
   additions are allowed only through part files + rebuild + backfill of affected rows,
   completed before the next chunk is dispatched.
6. **The main agent verifies; the worker only reports.** A worker's self-check is a claim,
   not evidence. Equally, a worker may correct the main agent — when that happens, trust the
   disk and the source data, not the dispatch prompt (happened three times in AUSNUT:
   `scotch fillet`, `rice bran`, egg `whole`).
7. **Sample a chunk's actual content before tailoring its instructions.** Predicted themes
   were wrong twice (a "salad dressing" chunk was mostly coffee, tea and cocktails). Also
   sample the previous chunk's translation: prompt/disk conflicts cause cross-block drift.
8. **Self-assessed grades are data.** Persist `Q1/Q2/Q3` per row, publish the distribution,
   and assert it in tests so a degraded run cannot be reported as clean.
9. **Report what remains.** Duplicate groups, context-dependent divergences, outliers and
   source typos belong in the delivery report, not in a footnote.
10. **A verifier must prove it checked something.** Normalise chunk filters so `1`, `001`
    and `foods_001` all work; print `chunks checked`; fail if a filter matches zero chunks.
11. **Audit at three levels, not one.** Per-chunk structure, cross-chunk phrase audit, and
    post-merge head-word scan each catch errors the others cannot.
12. **Fix in the chunk, regenerate the deliverable.** Never patch `foods_zh.csv` directly;
    the chunk files are the source of truth for translation and must stay reproducible.

## Supporting files

| File | Load when |
| --- | --- |
| `references/workflow.md` | Need exact commands, chunk/manifest formats, verification snippets |
| `references/pitfalls.md` | Something looks wrong, or preparing a retrospective |
| `references/checklist.md` | Before dispatch, between chunks and before delivery |
| `scripts/chunk_names.py` | Splitting a name column into chunks |
| `scripts/verify_chunks.py` | Verifying chunk outputs (filter-normalised, checks nothing skipped) |
| `scripts/check_cross_chunk.py` | Auditing one English phrase → several target strings across chunks |
| `scripts/check_head_words.py` | Post-merge scan for head-noun/copy-paste errors |
| `scripts/merge_chunks.py` | Merging translations onto the source table |
| `scripts/review_duplicates.py` | Classifying duplicate target strings |
| `scripts/worker_prompt.md` | Prompt template for a translation worker |

## Quality gates

| Gate | Pass condition |
| --- | --- |
| Scope | Distinct counts reported per column, parsed with the `csv` module; source hashes recorded |
| Terminology | Every distinct nutrient/unit covered; no empty `zh`; no unintended collisions; part files rebuild to the merged table |
| Chunks | Manifest row total equals source row total |
| Each chunk | Rows / id order / column count / non-empty / grade valid / no BOM or CRLF / no raw ASCII comma |
| Cross-chunk audit | Real drifts patched; remaining divergences classified and listed |
| Merge | Zero unmapped nutrient or unit names; no id lost or duplicated |
| Head-word scan | No species/category copy-paste error; fixes applied in chunk files and re-merged |
| Tests | All invariants green, including row-by-row numeric comparison and source checksums |
| Report | Corrections table, grade distribution, duplicate classification, divergences, reproduction commands |
