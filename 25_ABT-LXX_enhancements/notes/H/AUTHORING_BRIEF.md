# H — Theological Notes (authoring brief)

H notes (✧) draw out the **theological themes** of a passage: divine providence, covenant, law, wisdom, messianic reading, eschatology, divine names (κύριος/θεός), the passage's significance within the book and the wider canon, and specific theological weight carried by the LXX wording itself where relevant.

## Quality bar
Choose the passages where the book's theology genuinely concentrates (key speeches, visions, covenant texts, programmatic verses). Do NOT pad with generic observations. Verify any Greek wording you quote verbatim against `21_new_lxx_updates/morphologyLXX.sqlite` (table `morphology`, Source='main', Marvel numbering).

## Output
`en/<book>.json`:
```json
{"book": B, "notes": [{"c": C, "v": V, "id": "H1", "note": "<p>...</p>"}]}
```
- ids H1… unique per (c, v). Verse-anchored only (no wid).
- One or more `<p>`; only `<b>`/`<i>` inside; no refs/entities.
- Notes MUST be COMPREHENSIVE: develop the theme fully, including connections forward/backward in the canon and NT resonance where directly relevant. There is NO length cap.

## NO-TRIM RULE (user directive 2026-12-14 — overrides everything above)
NEVER trim, compress, or shorten a note to fit a word cap. If a note runs long, keep it long. TC translations must carry EVERY content point of the EN original even if longer. Content loss is a defect; overlength is not.

## TC translation (second stage)
Traditional Chinese; every content point of the EN must be carried, even if the TC runs longer. Full-width CJK punctuation (verse refs like `3:36` stay half-width). Output `tc/<book>.json`, same ids/count/order as EN.
