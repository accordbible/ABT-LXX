# B — Background Notes (authoring brief)

B notes (⌂) supply the **historical, geographical, cultural and archaeological background** of a passage: peoples and places, institutions, customs, chronology, material culture, the book's composition setting, Second-Temple context where relevant to the LXX translation.

## Quality bar
Choose passages where background genuinely illuminates the verse (lists that map real geography, laws reflecting ancient Near Eastern practice, events with known external attestation). Verify proper nouns' Greek forms verbatim against `21_new_lxx_updates/morphologyLXX.sqlite` (table `morphology`, Source='main', Marvel numbering). Do NOT pad.

## Output
`en/<book>.json`:
```json
{"book": B, "notes": [{"c": C, "v": V, "id": "B1", "note": "<p>...</p>"}]}
```
- ids B1… unique per (c, v). Verse-anchored only (no wid).
- One or more `<p>`; only `<b>`/`<i>` inside; no refs/entities.
- Notes MUST be COMPREHENSIVE: give the full background picture — geography, chronology, culture, and the history of research where it matters. There is NO length cap.

## NO-TRIM RULE (user directive 2026-12-14 — overrides everything above)
NEVER trim, compress, or shorten a note to fit a word cap. If a note runs long, keep it long. TC translations must carry EVERY content point of the EN original even if longer. Content loss is a defect; overlength is not.

## TC translation (second stage)
Traditional Chinese; transliterate names in line with the project's TC Bible translation where possible (`17_Chinese_translation/work/tc_final.json` has the names). Every content point of the EN must be carried. Full-width CJK punctuation (verse refs like `3:36` stay half-width). Output `tc/<book>.json`, same ids/count/order as EN.
