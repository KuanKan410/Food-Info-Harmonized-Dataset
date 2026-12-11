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
chunking with a locked terminology layer plus per-chunk verification produces both.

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

### 2. Lock the terminology layer (main agent, before any chunk is dispatched)

Produce three TSVs under `data/`:

| File | Columns | Coverage |
| --- | --- | --- |
| `terminology_nutrient.tsv` | `en, zh, note` | every distinct nutrient name (e.g. 251) |
| `terminology_unit.tsv` | `en, zh` | every distinct unit code (e.g. 8) |
| `terminology_food.tsv` | `en, zh, category, match_type` | high-frequency food terms (~900) |

Terminology files are the single source of truth for every chunk. Nutrients and units are
applied by script, never by a sub-agent. **Finish all disambiguation rules here** — see the
rule below on why rules must not be introduced mid-run.

Rule that must be settled at this stage: one English concept maps to exactly one target
string, and two different English concepts must not map to the same target string without a
deliberate decision. Decide explicitly for near-pairs such as `Cookie`/`Crackers`,
`corn chips`/`tortilla chips`, `Collards`/`Kale`, `grated`/`shredded`, `low fat`/`reduced fat`.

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

Verify every chunk independently before dispatching the next: row count equals the manifest,
`food_id` order equals the source chunk, four columns, no empty translation, grade in
`{Q1,Q2,Q3}`. Use `scripts/verify_chunks.py`.

### 5. Merge

Run `scripts/merge_chunks.py`. It joins translations onto the source table by id, keeps
source order, and writes the translated CSV with both the target-language column and the
original text column retained for traceability. Nutrient rows are mapped through
`terminology_nutrient.tsv` / `terminology_unit.tsv`, and any unmapped name is reported
rather than passed through silently.

### 6. Analyse duplicate target strings

Run `scripts/review_duplicates.py`. Raw duplicate counts overstate the problem: most groups
are source-data duplicates (same English name from different provider databases) or
singular/plural variants. The script classifies every group as
`A term collision` (different English, same translation — the only class needing
judgement), `B singular/plural`, or `C source duplicate`, and flags which A groups genuinely
need distinct wording.

### 7. Prove the output with invariant tests

Write `test_merge_output.py` before trusting the merge, and keep it in the delivery. Assert:
row count equals source; id order equals source; ids unique; no empty translation; original
text backfilled exactly; every metadata column byte-identical; grade distribution equals the
translation stage's counts (this blocks silent downgrades); numeric values compared row by
row — not sampled. Template in `references/checklist.md`.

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
   applied to chunks 1–22 and left exactly one outlier in a 140-row term family.
6. **The main agent verifies; the worker only reports.** A worker's self-check is a claim,
   not evidence.
7. **Sample a chunk's actual content before tailoring its instructions.** Predicted themes
   were wrong twice (a "salad dressing" chunk was mostly coffee, tea and cocktails); the
   workers translated correctly anyway, but the briefing wasted instructions.
8. **Self-assessed grades are data.** Persist `Q1/Q2/Q3` per row, publish the distribution,
   and assert it in tests so a degraded run cannot be reported as clean.
9. **Report what remains.** Duplicate groups, outliers and source typos belong in the
   delivery report, not in a footnote.

## Supporting files

| File | Load when |
| --- | --- |
| `references/workflow.md` | Need exact commands, chunk/manifest formats, verification snippets |
| `references/pitfalls.md` | Something looks wrong, or preparing a retrospective |
| `references/checklist.md` | Before dispatch and before delivery |
| `scripts/chunk_names.py` | Splitting a name column into chunks |
| `scripts/verify_chunks.py` | Verifying chunk outputs |
| `scripts/merge_chunks.py` | Merging translations onto the source table |
| `scripts/review_duplicates.py` | Classifying duplicate target strings |
| `scripts/worker_prompt.md` | Prompt template for a translation worker |

## Quality gates

| Gate | Pass condition |
| --- | --- |
| Scope | Distinct counts reported per column, parsed with the `csv` module |
| Terminology | Every distinct nutrient/unit covered; no empty `zh`; no unintended collisions |
| Chunks | Manifest row total equals source row total |
| Each chunk | Rows / id order / column count / non-empty / grade valid |
| Merge | Zero unmapped nutrient or unit names; no id lost or duplicated |
| Tests | All invariants green, including row-by-row numeric comparison |
| Report | Grade distribution, duplicate classification, known outliers, reproduction commands |
