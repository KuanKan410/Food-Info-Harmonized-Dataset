# Pitfalls Found in Practice

Every item below was hit during the USDA run (13,658 food names, 1,010,670 nutrient rows,
28 chunks, English → Simplified Chinese). Each entry gives the symptom, the cause and the
correction, so the mistake is recognisable in a new run.

## Data parsing

**1. Shell CSV parsing produces wrong counts.**
Symptom: distinct nutrient names reported as 200+ garbage fragments; units appearing as
`mg"` or lone letters. Cause: `awk -F','` splits inside quoted names such as
`Fatty acids, total saturated`. Correction: always parse with Python's `csv.DictReader`
and set `csv.field_size_limit(10**7)`; re-derive every count used in planning from that
parse.

**2. Unbalanced quotes exist in real source data.**
Symptom: naive line-based parsing merges two rows or drops fields. Cause: provider CSVs
occasionally contain a stray quote. Correction: trust `csv` module output, and compare
`len(rows)` against `wc -l` minus header as a sanity check — a mismatch means quoting
damage, not a parsing bug in your script.

## Encoding

**3. A BOM silently breaks the first column key.**
Symptom: `KeyError: 'en'` while the file visibly starts with `en`. Cause: the write tool
adds a UTF-8 BOM on Windows, so the key is `'\ufeffen'`. Correction: read every TSV/CSV
with `encoding="utf-8-sig"`, and when writing machine-read files go through Python's `csv`
module with `encoding="utf-8"` and `lineterminator="\n"`.

**4. Verify the bytes, not the report.**
Symptom: a worker claims "UTF-8, no BOM" while the file still starts with `\xef\xbb\xbf`.
Correction: check `open(path,'rb').read(6)` — it must equal `b'food_i'` (or the first six
bytes of the real header). Do this in the verification script, not by eye.

**5. Excel-facing and machine-facing encodings differ.**
Deliverable CSVs for end users should be `utf-8-sig` so double-clicking in Excel renders
Chinese correctly; intermediate chunk files should be plain `utf-8`. Mixing the two
intentionally is fine — document which is which in the delivery report.

## Terminology

**6. Rules introduced mid-run leave outliers.**
Symptom: exactly one row of a 140-row term family uses a different wording. Cause: the
`Crackers → 咸味饼干` disambiguation rule was added at chunk 23, so chunks 1–22 had already
used `饼干`. Correction: freeze every disambiguation decision before chunk 1. If a rule
must be added later, backfill the whole corpus in one scripted pass and re-run the
duplicate analysis.

**7. Merging two English concepts into one translation is invisible until review.**
Symptom: 219 duplicate target strings, of which only 37 are real collisions. Cause: the
terminology TSV mapped `Cookie` and `Crackers`, `corn chips` and `tortilla chips`,
`Collards` and `Kale` to the same string. Correction: at terminology time, list near-pairs
explicitly and decide each. After merge, always run the three-class duplicate analysis
rather than reporting a raw duplicate count.

**8. Plural normalisation must strip punctuation first.**
Symptom: duplicate analysis reported 44 collision groups when the true number was 37.
Cause: in `"Figs, raw"` the last token is `figs,` — the trailing comma prevented the
plural `s` from being stripped, so singular and plural forms were judged different.
Correction: replace `[,;()/]` with spaces, collapse whitespace, then singularise
(`ies→y`, `ches/shes/ses/xes/zes/oes→` stem, else drop trailing `s`, never for `ss`).

**9. Nutrient and unit translation belongs to a script, not a worker.**
251 nutrient names and 8 unit codes are a closed vocabulary with exact spellings
(`SFA 16:0`, `PUFA 18:2`, `25-hydroxy...`). Mapping them by model risks silent drift
across chunks. Correction: lock them in a TSV and apply with `dict` lookup at merge time;
report unmapped values instead of passing them through.

## Sub-agent orchestration

**10. An idle worker can ignore a follow-up message.**
Symptom: a chunk is dispatched but no file appears; the worker replies about the previous
chunk instead. Cause: the worker had already reported and gone idle, and a plain
instruction reads as commentary. Correction: spawn a fresh worker per chunk, or begin the
message with `NEW TASK:` and name the exact chunk file plus expected output path.

**11. Ambiguous wording can cause re-work of a finished chunk.**
Symptom: the worker re-reports chunk N-1 and never starts chunk N. Cause: the message
mentioned the previous chunk's name. Correction: one chunk per message, imperative first
line (`Translate chunk 023 now`), and no mention of completed chunks.

**12. Team lifetime ends when the worker completes.**
Symptom: a message to a completed teammate produces no file. Correction: treat each
completed worker as gone; create a new agent for the next chunk, carrying the accumulated
conventions in the prompt.

**13. Predicted chunk content is often wrong.**
Symptom: instructions about salad dressings issued for a chunk that is mostly coffee, tea,
soft drinks and cocktails. Cause: chunk boundaries follow row order, not semantic
categories. Correction: read the first and last ten rows of a chunk before writing
chunk-specific guidance, and never assume a category.

**14. Workers truncate when a chunk is too large.**
Symptom: row count short, or names collapsed into a summary. Correction: keep chunks at
500 rows; require an explicit row-count assertion in the worker's own verification step.

## Approach and process

**15. A rule-engine translation architecture is a dead end for names.**
Symptom: 925 curated terms and a longest-match assembly engine still produce unreadable
name strings. Cause: food names are dominated by brands, USDA grades, cut names and
preparation clauses that do not compose. Correction: decide the translation mechanism
(model translation vs rule assembly) with the user before building any engine; scripts do
structure and verification only.

**16. Tests written for an abandoned architecture become dead weight.**
Symptom: 9 tests fail permanently because they target a module that will never exist.
Correction: when the architecture changes, rewrite the suite against the real deliverables
(row counts, id order, byte-identical metadata, grade distribution) instead of keeping
stale red tests as a monument.

**17. Rate limiting interrupts long serial runs.**
Symptom: HTTP 429 mid-loop, chunk silently not dispatched. Correction: after any 429,
verify on disk which chunk files exist before resuming; never assume the last dispatch
succeeded.

**18. Per-chunk approval is a state machine, and it must be honoured.**
When the user asks for approval between chunks, every report must end in an explicit
waiting state, and no dispatch may happen in the same turn as a report unless approval was
already given. Framework completion notifications are not approval.

**19. Source typos must be translated by intent, not copied.**
Symptom: `Bluberries`, `Turrnip greens` in the source. Correction: translate the intended
food, record the original spelling in the note column, and never silently edit the source
CSV.

**20. Duplicate counts need classification before they are reported.**
Reporting "474 duplicate rows" alarmed the user; the true actionable subset was 79 rows
(0.6%), and only 20 groups needed a decision. Always split into
term collision / singular-plural / source duplicate before presenting numbers.

## Found in the AUSNUT run (3,735 names, 8 chunks)

**21. Per-chunk verification cannot see cross-chunk wording drift.**
Symptom: chunk 001 said 全强度, chunk 007 said 全浓度 for `full strength`; similar drift for
`hemp` (大麻籽/火麻籽), `made from dry mix` and `added meat`. Every chunk passed its own
structural check. Cause: workers only see terminology plus one previous chunk, never the
whole corpus. Correction: run `scripts/check_cross_chunk.py` on all completed chunks before
merging; patch every affected row and freeze the winning term in the part files.

**22. A dispatch prompt can contradict established on-disk wording.**
Symptom: the prompt for chunk 003 said egg `whole` → 全蛋, while chunk 002 had already used
整只 and been accepted. Symptom 2: the chunk 007 prompt said `full strength` → 全浓度 while
chunk 001 had 全强度. Cause: prompts were written from the English source, not re-checked
against accepted translations. Correction: always sample the previous `.zh.tsv` before
writing a prompt; if prompt and disk disagree, disk wins and the conflict is reported. Do
not silently override accepted work.

**23. A chunk filter can silently check zero chunks.**
Symptom: `python verify_chunks.py 1` printed "chunks failed: 0" while checking nothing,
because the script compared `1` against `001`. Correction: normalise filters (`1`, `001`,
`foods_001`), print `chunks checked`, and exit non-zero when a filter matches nothing.
A verifier that checks nothing is worse than no verifier.

**24. Terminology written by the main agent can itself be wrong.**
Symptom: `rice bran` was registered as 米糠油 while the corpus row meant the bran itself;
`scotch fillet` was first translated as 苏格兰菲力 ("Scottish tenderloin") although it is rib
eye. Cause: lookups done from English knowledge without checking every source context.
Correction: check all occurrences of a term before freezing it; when a worker flags a
contradiction, verify against the source and correct the term plus every affected row. Three
AUSNUT corrections came from workers, not from the main agent.

**25. Duplicate analysis returning zero is not proof that translation is clean.**
A fully distinct corpus (AUSNUT: 3,735 distinct names) produced zero duplicate groups, so the
usual semantic screen had nothing to catch. Correction: always follow with
`scripts/check_head_words.py`, which groups by source head noun and surfaces rows whose
Chinese first segment departs from that head's established wording.

**26. Species and category copy-paste errors hide in plain sight.**
Symptom: `Ostrich, meat, cooked` → 鸸鹋肉 (emu); `Wine, white, de-alcoholised` → 茶，红茶，脱醇
(tea). Neither creates a duplicate name. Correction: the head-word scan above found both;
fix in the chunk file and re-merge, never by editing the deliverable CSV alone.

**27. "Freeze before chunk 1" does not mean "never extend".**
New vocabulary always appears after chunk 1. Correction: append to a numbered part TSV
(`_terms_extra.tsv`, `_terms_extra2.tsv` …), rebuild the merged terminology with a script,
patch any already-finished rows using the old wording, and complete this before the next
chunk is dispatched. AUSNUT grew from 635 to 878 food terms this way; without part files the
final table could not be reproduced.

**28. Source wording variants of one concept need an explicit decision.**
Symptom: `no fat added` (2 rows) alongside `no added fat` (104 rows); `Couscous` alongside
`Cous cous`. Without a decision they become two Chinese strings. Correction: list all known
variants at terminology time and map each to one zh; record the variant in `note`.

**29. Cross-database inheritance has deliberate exceptions.**
Reusing the USDA terminology table gave AUSNUT correct nutrient names (35/36) and units
(4/4), but `Biscuit` in USDA means the US quick bread (比司吉) while AUSNUT means a sweet or
savoury cookie (饼干). Correction: inherit the closed vocabularies; separately review the
food-term table for regional meaning and write every override into the design document with
its frequency, so a future four-database merge does not "fix" it back.
