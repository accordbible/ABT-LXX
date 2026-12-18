# E — Exegetical Notes (authoring brief)

E notes (✎) explain **difficult clauses** of the Greek text — grammar, syntax, idiom, translation technique (e.g. a Hebrew idiom rendered literally or domesticated), ambiguous referents, textual obscurities — and the interpretive options. Anchor type: verse (or word via `wid` where the note is about ONE specific word — allowed for E).

## Quality bar
Only write an E note where a reader of this Greek text would genuinely stumble or where the interpretive question is real. Do NOT pad. Verify Greek wording verbatim against `21_new_lxx_updates/morphologyLXX.sqlite` (table `morphology`, Source='main', Marvel numbering) before quoting. A wrong or trivial E note is worse than none.

## Output
`en/<book>.json`:
```json
{"book": B, "notes": [{"c": C, "v": V, "id": "E1", "note": "<p>...</p>"}]}
```
- ids E1, E2… unique per (c, v). Optional `"wid": <WordID>` anchors the marker after that word's `</en>` tag (use only when the note is about that specific word; omit for verse-anchored).
- One or more `<p>`; only `<b>`/`<i>` inside; no refs/entities.
- Notes MUST be COMPREHENSIVE: when the exegetical question has multiple interpretations, lay them all out (grammar + syntax + history-of-interpretation). There is NO length cap.

## NO-TRIM RULE (user directive 2026-12-14 — overrides everything above)
NEVER trim, compress, or shorten a note to fit a word cap. If a note runs long, keep it long. TC translations must carry EVERY content point of the EN original even if longer. Content loss is a defect; overlength is not.

## TC translation (second stage)
Traditional Chinese, Greek kept in Greek script, Hebrew kept in Hebrew script; every content point of the EN must be carried, even if the TC runs longer than the EN. Full-width CJK punctuation (verse refs like `3:36` stay half-width). Output `tc/<book>.json`, same ids/count/order as EN.
