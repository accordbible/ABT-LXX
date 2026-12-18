# D — LXX↔MT Difference Notes (authoring brief)

D notes flag a **substantive difference between the Greek LXX text and the Hebrew MT** at this verse: added/omitted material, a different subject or object, changed numbers, a different verb frame, a translational expansion, or a well-known content divergence. Do NOT flag mere word-order or synonym variation — translation Greek always differs from Hebrew wording; only flag where **meaning/content** differs.

## Packet format
`auth/<book>.json`: `{"book": B, "verses": [{"verse": "b:c:v", "mt": "b:c:v"|null, "sim": float, "g_gap": int, "h_gap": int, "text": "<Greek LXX verse>", "mt_text": "<Hebrew MT verse>"|null}]}`
- `mt` null = this LXX verse has no MT counterpart at all (addition or re-location).
- `sim` low = verses align poorly. `g_gap` = Greek-only words, `h_gap` = Hebrew-only words, from the alignment DB.

## What to do
For each packet verse: compare the Greek `text` and Hebrew `mt_text` (use interlinear/parallel reading; you may consult the alignment at `21_new_lxx_updates/word_mapping/stage2_alignments.sqlite` if useful). Classify:
- KEEP if content differs in meaning (omission/addition of an action, name, number, or clause; different referent; notable rewording that changes sense).
- SKIP if it is mere style (e.g. δέ added, pronoun for suffix, καί parataxis, generic lexical substitution) — most low-sim verses in legal/liturgical material are style.
- SKIP if MT numbering differs only because of versification (that is F's job, ✧⧉), unless there is also a content difference.

Write KEEP verdicts to `en/<book>.json`:
```json
{"book": B, "notes": [{"c": C, "v": V, "id": "D1", "note": "<p>...</p>"}]}
```
- id "D1" for the first note in a verse (two differences in one verse: also "D2").
- 25–70 words, ONE `<p>`, only `<b>`/`<i>` inside.
- Pattern (EN): "<i>MT</i>: <short Hebrew MT description>. <p>LXX: <what the Greek says>. Difference: <the substantive point, e.g. 'The LXX shortens/omits…' / 'The Greek reads "…", i.e. …' / 'The LXX adds …, reflecting a different Hebrew Vorlage'>."

Example note:
`<p>MT reads “from the man on whom I will see”. LXX: “from the man who sees me” (ὁ … μένων). The Greek translator apparently read/moved the verb, narrowing the verse to the “face of YHWH” idiom of Gen 16:13.</p>`

## Whole-book/section differences to INCLUDE (auto-famous, verify refs against `auth/` data or the Marvel DB first)
- Gen 4:8 (LXX adds “Let us go out to the field”); Gen 47:31 (ἔκλινον ἐπὶ τὴν κορύπην staff vs bed);
- Exod 2 (relevance); Deut 32:43 (double extra line “Heaven…” / “Sons of God…”); Deut 31:1 (ἐτέλεια vs “went”);
- Job: LXX Job ~1/6 shorter (note once at book start? no — job notes: e.g. Job 41:1-8 absent); Job 47?? skip;
- Jer: LXX ~1/8 shorter; nations oracles reordered (already covered by F); add content notes where a verse in 1–25 has visible omission; Jer 29:21 (LXX lacks);
- Esther: ch1 merges; add note at 1:1? F covers arrangement — D only where wording differs;
- Dan Th: additions are separate books (no D notes needed);
- Ps 13 (LXX merges Ps 13:1-3 = MT 14:1-3 numbering → skip, F).

## TC translation (second stage)
Same rules as X brief: Traditional Chinese note, keep Greek in Greek script, Hebrew MT in Hebrew script, 25-70 字, output `tc/<book>.json`. 說明「MT 與 LXX 內容差異」用語:「希伯來原文作……」;「七十士譯本作……」。

## Volume guidance
Expect roughly 20-40 KEEP verses per book (fewer in Psalms/Proverbs whose low-sim verses are mostly poetic style; more in narrative books). Quality over quantity — a wrong D note is worse than a missing one.


## NO-TRIM RULE (user directive 2026-12-14 — overrides everything above)
NEVER trim, compress, or shorten a note to fit a word cap. Word bands are soft guides for DRAFTING only; if a note runs long, keep it long. TC translations must carry EVERY content point of the EN original even if longer. B, H, E notes must be comprehensive with no caps at all. Content loss is a defect; overlength is not.