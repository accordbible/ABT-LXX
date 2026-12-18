# G-note authoring brief (Greek study / lexical notes)

## What you produce
Word-anchored study notes on distinctive LXX Greek: one note per qualifying
GLOSS-TERM occurrence, anchored to the exact word (wid) inside a verse.

## Inputs
`auth/<book>.json` — entries:
{"lemma", "n" (occurrence count in the LXX 1–39), "wid" (morphology WordID),
 "c", "v", "text" (Greek verse), "occurs" (chapter:verse list or null),
 "heb" (top MT correspondences from word_mapping, or null), "core" (present =
curated translation-technique term)}

## Note body rules
- One <p>...</p> paragraph. Allowed inner markup: <b> <i> only.
- Structure: [the Greek word as printed] + [gloss / meaning] + [why the LXX's
  choice is distinctive: what the Hebrew says (use `heb` if present), what a
  Greek reader would hear, or a Septuagintalism] + [where else it appears in
  the LXX, from `occurs`]. For rare terms, say "hapax"/"found n times".
- Proper names: gloss = who/what the name refers to + Hebrew original. Keep it
  short (one clause of significance max).
- Length: 25-70 words. No invented philology: when unsure of the Hebrew or the
  nuance, stay descriptive (meaning + rarity + where).
- Do NOT discuss NT usage (the ✚ X-notes own that); you may mention a NT word
  at most passingly.

## Output
`en/<book>.json`:
{"book": N, "notes": [{"c": int, "v": int, "wid": int, "id": "G1",
                       "note": "<p>...</p>"}]}
- one note per packet term; keep the packet's wid/c/v EXACTLY.
- id is always "G1"; uniqueness is per (c,v) — one word-anchor per verse.

TC translators: translate en/<book>.json to tc/<book>.json — Greek terms stay
in Greek, glosses in Chinese, MT words stay in Hebrew script; no Latin
"hapax" — write 僅此一次 / 全書僅見 n 次.

## Gates
- JSON loads; every note has c/v/wid ints; single <p>; ids "G1".
- Cover the packet: each term either gets a note or is skipped consciously
  (in your report). Skip nothing silently.


## NO-TRIM RULE (user directive 2026-12-14 — overrides everything above)
NEVER trim, compress, or shorten a note to fit a word cap. Word bands are soft guides for DRAFTING only; if a note runs long, keep it long. TC translations must carry EVERY content point of the EN original even if longer. B, H, E notes must be comprehensive with no caps at all. Content loss is a defect; overlength is not.