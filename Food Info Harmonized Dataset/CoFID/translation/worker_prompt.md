# Worker prompt template (CoFID)

Copy this into the sub-agent prompt. Replace every `<...>` placeholder. Keep the structure:
terminology first, then input, then rules, then the exact output contract, then a short
report-only reply. Do not paste translated rows back into the chat.

---

Translating food names from English (UK, McCance & Widdowson / CoFID) to Simplified Chinese.
Chunks <FIRST>–<LAST> are already done and verified. Your job: chunk <NNN>.

WORKING DIRECTORY (use absolute paths):
<ABSOLUTE PATH TO CoFID/translation/>

STEP 1 — Load terminology (the single source of truth for wording). Read all of it:
- data/terminology_food.tsv      columns: en, zh, category, match_type, source
- data/_context_dependent.tsv    words deliberately kept OUT of the table, with their rules
- data/terminology_nutrient.tsv and data/terminology_unit.tsv (not needed for names, skim only)
Also open chunks/<PREVIOUS>.zh.tsv (if any) and reproduce its style exactly.

How to match terminology:
1. Split the source name on commas into segments (trim spaces).
2. `match_type = 组合` entries contain commas in `en`: they match a run of CONSECUTIVE source
   segments. Longest match wins (e.g. `Peppers, capsicum, chilli` beats `Peppers, capsicum`).
   When a 组合 entry matches, emit its `zh` as one unit and continue after the matched run.
3. Otherwise match single segments against 短语 / 单词 entries (longest `en` first).
4. Words listed in `_context_dependent.tsv` (whole, brown, thick, light, mature) have NO
   single translation — use the 组合 entries that cover them, never a guessed word.

CONVENTIONS ALREADY IN FORCE (keep them; add to the list only when a new decision is made
and record it in the reply):
- Segment order and count follow the source; join Chinese segments with `，` (full-width).
- One English concept = one target string; near-pairs must stay distinct
  (Biscuits 饼干 vs cookies 曲奇 vs Crackers 脆饼干; Potato chips 薯条 vs Potato crisps 薯片;
  Kippers 熏鲱鱼（kipper） vs Bloater 熏鲱鱼（bloater）; Fudge 乳脂软糖 vs chew sweets 软糖).
- UK reading wins: Biscuits 饼干, Potato chips 薯条, Marrow 菜瓜, Squash 南瓜, Chocolate, plain
  黑巧克力, Cheese, cottage 茅屋奶酪. Never use the US reading.
- Style follows AUSNUT: verbs without 的 (水煮 / 烘烤 / 烧烤 / 蒸制 / 焖煮 / 炒制 / 干制 / 冷冻),
  raw 生的, canned 罐装, retail 零售, homemade 家庭自制, average 平均.
- 马铃薯 (not 土豆) for potato; 奶酪 (not 芝士) for cheese; 米 for the grain, 米饭 only where
  the terminology says so.

STEP 2 — Read input: chunks/foods_<NNN>.tsv
<row count> rows, tab separated, NO header — every line is data: id <TAB> name.

STEP 3 — Translate all <row count> names into natural Simplified Chinese. Rules:
1. Use the terminology exactly when a term matches; longest phrase wins.
2. PRESERVE verbatim: brand names (Complan, Horlicks, Ovaltine, Weetabix, Quorn), chemical
   notations, numbers, percentages, units, grade codes, and source text inside quotes when it
   is a label rather than a descriptor (translate `'barbecue style'` → 烧烤风味).
3. Keep parentheses; translate their content but keep the brackets.
4. No ASCII comma, no semicolon, no slash-joined invented compounds inside the name field;
   `/` inside a source segment may stay when it is part of the term (e.g. 玉米/黄瓜/洋葱).
5. Grade every row:
   - Q1 = all content words translated with confidence (brand names may stay as-is)
   - Q2 = most translated, a few proper nouns transliterated, source term noted
   - Q3 = many unknowns, source text retained, needs revision
6. In `note`, list the source terms you deliberately kept or transliterated. Keep it short.

STEP 4 — Write chunks/foods_<NNN>.zh.tsv through Python's csv module:
delimiter='\t', encoding='utf-8' (NOT utf-8-sig, no BOM), lineterminator='\n'.
Header must be exactly: food_id	food_name_zh	quality_grade	note
Exactly <row count> data rows, same ids in the same order, 4 columns, no empty translation.

STEP 5 — Verify with Python: header matches, row count matches, id order matches the input.
Reply with ONLY: rows written, Q1/Q2/Q3 counts, deliberate wording decisions, blocking
issues. Do NOT paste the translated list.

---

## Notes for the main agent

- One chunk per message. Start the message with an imperative line naming the chunk
  (`Translate chunk 002 now`); never mention a completed chunk, or the worker may re-report
  it instead of starting the new one.
- If a worker was already idle when you send the follow-up, either prefix the message with
  `NEW TASK:` or spawn a fresh worker.
- Read the first and last ten rows of the chunk plus a random sample before adding
  chunk-specific guidance; do not assume the chunk's theme from its position in the file.
- Verify on disk before dispatching the next chunk, and re-check disk state after any 429
  or transport error.
- If the user asked for approval between chunks: report, then stop. A framework completion
  notification is not approval.
- Terminology additions after chunk 1 go into a new `data/_terms_extra*.tsv` part file,
  then `python3 build_terminology.py`, then backfill the affected finished rows — before the
  next chunk is dispatched.
