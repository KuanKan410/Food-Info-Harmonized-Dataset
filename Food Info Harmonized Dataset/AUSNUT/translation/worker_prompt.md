# Worker prompt template

Copy this into the sub-agent prompt. Replace every `<...>` placeholder. Keep the structure:
terminology first, then input, then rules, then the exact output contract, then a short
report-only reply. Do not paste translated rows back into the chat.

---

Translating food names from <SOURCE LANGUAGE> to <TARGET LANGUAGE>. Chunks
<FIRST>–<LAST> are already done and verified. Your job: chunk <NNN>.

WORKING DIRECTORY (use absolute paths):
<ABSOLUTE PATH TO translation/>

STEP 1 — Load terminology (the single source of truth for wording):
- data/terminology_food.tsv  (columns: en, zh, category, match_type)
- data/terminology_nutrient.tsv
- data/terminology_unit.tsv
Read all three fully. Also open chunks/<PREVIOUS>.zh.tsv to learn the established style and
reproduce it exactly.

CONVENTIONS ALREADY IN FORCE (keep them; add to the list only when a new decision is made
and record it in the reply):
- <NFS → 未进一步说明>
- <NS as to ... → ...未指定>
- <cooked → 熟的, raw → 生的, canned → 罐装, frozen → 冷冻>
- <one English concept = one target string; near-pairs must stay distinct>

STEP 2 — Read input: chunks/foods_<NNN>.tsv
<row count> rows, tab separated, NO header — every line is data: id <TAB> name.

STEP 3 — Translate all <row count> names into natural <TARGET LANGUAGE>. Rules:
1. Use the terminology exactly when a term matches; longest phrase wins.
2. PRESERVE verbatim: brand names, chemical notations (SFA 16:0, PUFA 18:2, DHA, EPA),
   numbers, units, grade codes (NF / NFS / NS).
3. Keep parentheses; translate their content but keep the brackets.
4. Join descriptor segments with target-language commas; no semicolons, no ASCII commas
   inside the name field.
5. Grade every row:
   - Q1 = all content words translated with confidence (brand names may stay as-is)
   - Q2 = most translated, a few proper nouns transliterated, source term noted
   - Q3 = many unknowns, source text retained, needs revision
6. In `note`, list the source terms you deliberately kept or transliterated. Keep it short.

STEP 4 — Write chunks/foods_<NNN>.zh.tsv through Python's csv module:
delimiter='\t', encoding='utf-8' (NOT utf-8-sig, no BOM), lineterminator='\n'.
Header must be exactly the first line of chunks/<PREVIOUS>.zh.tsv.
Exactly <row count> data rows, same ids in the same order, 4 columns, no empty translation.

STEP 5 — Verify with Python: header matches, row count matches, id order matches the input.
Reply with ONLY: rows written, Q1/Q2/Q3 counts, deliberate wording decisions, blocking
issues. Do NOT paste the translated list.

---

## Notes for the main agent

- One chunk per message. Start the message with an imperative line naming the chunk
  (`Translate chunk 023 now`); never mention a completed chunk, or the worker may re-report
  it instead of starting the new one.
- If a worker was already idle when you send the follow-up, either prefix the message with
  `NEW TASK:` or spawn a fresh worker.
- Read the first and last ten rows of the chunk before adding chunk-specific guidance; do
  not assume the chunk's theme from its position in the file.
- Verify on disk before dispatching the next chunk, and re-check disk state after any 429
  or transport error.
- If the user asked for approval between chunks: report, then stop. A framework completion
  notification is not approval.
