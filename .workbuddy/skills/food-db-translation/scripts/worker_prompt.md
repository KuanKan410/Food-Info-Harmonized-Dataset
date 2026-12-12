# Worker prompt template

Copy this into the sub-agent prompt. Replace every `<...>` placeholder. Keep the structure:
terminology first, then a sample of established output, then input, then rules, then the exact
output contract, then a short report-only reply. Do not paste translated rows back into the
chat.

---

Translating food names from <SOURCE LANGUAGE> to <TARGET LANGUAGE>. Chunks
<FIRST>–<LAST> are already done and verified. Your job: chunk <NNN>.

WORKING DIRECTORY (use absolute paths):
<ABSOLUTE PATH TO translation/>

STEP 1 — Load terminology (the single source of truth for wording):
- data/terminology_food.tsv  (columns: en, zh, category, match_type)
- data/terminology_nutrient.tsv
- data/terminology_unit.tsv
Read all three fully.

STEP 1b — Read the established style from disk:
Open chunks/<PREVIOUS>.zh.tsv, read its first 40 and last 40 lines, and reproduce the layout
exactly (head noun first, target-language commas between qualifiers, full-width brackets for
parentheticals). **If these instructions conflict with wording already on disk, follow the
disk and report the conflict in your reply.** This rule exists because dispatch prompts have
twice disagreed with already-accepted chunks and caused cross-block drift.

CONVENTIONS ALREADY IN FORCE (keep them; add to the list only when a new decision is made
and record it in the reply):
- <NFS → 未进一步说明>
- <no fat added = no added fat → 未添加油脂>
- <cooked → 熟的, raw → 生的, canned → 罐装, frozen → 冷冻>
- <one English concept = one target string; near-pairs must stay distinct>
- <regional overrides, e.g. AU Biscuit → 饼干, not the US sense>

STEP 2 — Read input: chunks/foods_<NNN>.tsv
<row count> rows, tab separated, NO header — every line is data: id <TAB> name.
Do not modify this file. Sample the first and last ten rows before applying chunk-specific
guidance; chunk boundaries follow row order, not topic.

STEP 3 — Translate all <row count> names into natural <TARGET LANGUAGE>. Rules:
1. Use the terminology exactly when a term matches; longest phrase wins.
2. PRESERVE verbatim: brand names, chemical notations (SFA 16:0, PUFA 18:2, DHA, EPA),
   numbers, percentages, comparison signs (>, <, ~), units, grade codes (NF / NFS / NS).
3. Keep parentheses; translate their content but keep the brackets.
4. Join descriptor segments with target-language commas; no semicolons, no raw ASCII commas
   inside the name field. Use "、" inside coordinate lists.
5. SOURCE WORDING VARIANTS of one concept must map to one target string; record the variant
   in `note`, do not create a second translation.
6. Do not repeat a head-noun word in qualifier position ("鸡肉，鸡肉" is forbidden). If the
   qualifier duplicates the head noun's own meat/vegetable, drop it and record why.
7. Keep brand names and Latin proper nouns verbatim when there is no established Chinese
   name; put the Latin string in `note` and grade the row Q2.
8. Translate source spelling errors by intent; put the original spelling in `note`; never
   edit the source file.
9. Grade every row:
   - Q1 = all content words translated with confidence (brand names may stay as-is)
   - Q2 = most translated, a few proper nouns transliterated, source term noted
   - Q3 = many unknowns, source text retained, needs revision
10. In `note`, list the source terms you deliberately kept or transliterated. Keep it short.

STEP 4 — Write chunks/foods_<NNN>.zh.tsv through Python's csv module:
delimiter='\t', encoding='utf-8' (NOT utf-8-sig, no BOM), lineterminator='\n',
quoting=csv.QUOTE_MINIMAL.
Header must be exactly the first line of chunks/<PREVIOUS>.zh.tsv:
food_id<TAB>food_name_zh<TAB>quality_grade<TAB>note
Exactly <row count> data rows, same ids in the same order, 4 columns, no empty translation.

STEP 5 — Verify with Python before reporting:
- header matches; row count matches; ids identical and in the same order as the input;
- 4 fields on every row; zero empty translations;
- no BOM (`raw[:3] != b'\xef\xbb\xbf'`) and no `b'\r\n'`;
- zero raw ASCII ',' inside food_name_zh;
- zero rows with an immediately repeated meat/vegetable word.
Fix and re-verify anything that fails.

REPLY WITH ONLY: rows written; Q1/Q2/Q3 counts; every English term you translated WITHOUT a
terminology entry (max 25, terms only — the main agent decides whether to add them to the
global table); deliberate wording decisions; instructions/disk conflicts; blocking issues.
Do NOT paste the translated list.

---

## Notes for the main agent

- One chunk per message. Start the message with an imperative line naming the chunk
  (`Translate chunk 023 now`); never mention a completed chunk, or the worker may re-report
  it instead of starting the new one.
- If a worker was already idle when you send the follow-up, either prefix the message with
  `NEW TASK:` or spawn a fresh worker.
- Before writing each dispatch prompt, read the first and last ten rows of the new chunk AND
  a sample of the last completed `.zh.tsv`; never assume a theme from chunk position, and
  never contradict accepted on-disk wording.
- Treat a worker's report as a claim. Verify on disk before dispatching the next chunk, and
  re-check disk state after any 429 or transport error.
- When a worker corrects your terminology or your prompt, check the source data and the disk
  and adopt the correction if it is right; then backfill all affected rows and freeze the
  term before the next dispatch.
- If the user asked for approval between chunks: report, then stop. A framework completion
  notification is not approval.
