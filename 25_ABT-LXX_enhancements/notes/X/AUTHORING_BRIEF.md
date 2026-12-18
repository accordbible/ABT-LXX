# X-note authoring brief (NT use / quote / echo of the LXX)

## What you produce
For each candidate LXX verse listed in your input packet, decide whether the
New Testament really uses that passage. If yes, write ONE note attached to the
LXX verse. If the evidence is a false positive (lexeme noise), skip it.

## Inputs
`auth/<book>.json` — entries:
{"lxx": "B.C.V", "mt": "<MT verse or ''>", "text": "<Greek LXX verse (Marvel/Rahlfs text, main stream)>",
 "nts": [{"nt": "B.C.V", "text": "<Greek NT verse>", "score": <float|null>}]}
The `nts` list is a candidate list from mechanical matching; it may also be
incomplete — you may add NT references you know are correct and attached to the
same LXX verse (only famous ones, cite exact NT verse).

## Bible references
- LXX refs are theMarvel numbering used in this project (Genesis=1 ... Malachi=39;
  Psalms=19 — note LXX Psalm numbering: e.g. Greek Psalm 117 = Hebrew Psalm 118).
- NT book codes: 40 Matt, 41 Mark, 42 Luke, 43 John, 44 Acts, 45 Rom, 46 1Cor,
  47 2Cor, 48 Gal, 49 Eph, 50 Phil, 51 Col, 52 1Th, 53 2Th, 54 1Tim, 55 2Tim,
  56 Tit, 57 Phlm, 58 Heb, 59 Jas, 60 1Pet, 61 2Pet, 62 1Jn, 63 2Jn, 64 3Jn,
  65 Jude, 66 Rev. Present them as "Matt 1:23" style names, not codes.
- If a note describes a difference between the NT reading and the Hebrew
  (MT) reading, use the `mt` ref for the Hebrew side, and be factual:
  "the NT follows the LXX rendering" / "the NT renders directly from the Hebrew".

## Note body rules
- Inside `note`, exactly one paragraph: wrap in <p>...</p>. No other HTML, no
  quotes entities, no <ref>/<ref>/bn() — plain prose allowed with <b> <i>.
- Structure: [NT refs] + [kind: direct quotation / allusion / verbal echo] +
  [one factual line: wording relationship to the LXX, or LXX vs MT reading,
  or a small significance note]. Keep Greek words brief (untranslated
  transliteration or Greek term) and explain them inline.
- Length: 25-70 words. English editions: English. Traditional Chinese
  editions: <p>...</p> in 繁體中文, keeping the Greek terms untranslated in
  Latin or Greek letters; NT/LXX book names in Chinese convention (太/可/路/約/
  徒/羅/林前/林後/加/弗/腓/西/帖前/帖後/提前/提後/多/門/來/雅/彼前/彼後/
  約壹/約貳/約三/猶/啟; 申/賽/耶/哀/結/但/何/珥/摩/拿/鴻/哈/番/該/亞/拉基;
  創/出/未/民/申/書/士/得/撒上/撒下/王上/王下/代上/代下/拉/尼/斯/伯/詩/箴/傳/歌).
- Use "LXX" for the Septuagint, avoid asserting manuscript provenance you
  cannot support.

## Output
EN authors -> `en/<book>.json`:
{"book": N, "notes": [{"c": <int>, "v": <int>, "id": "X1", "note": "<p>...</p>"}]}
- `id` is always "X1" (one note per verse).
- Only verses with a genuine NT connection. Skip the rest.
- Verse is the Marvel book's own numbering (use the packet's c/v as-is).

TC translators -> read `en/<book>.json`, translate faithfully into
`tc/<book>.json`, same schema, keep "太 1:23"-style book names, Greek terms
untranslated, 3 short sentences max, no Latin abbreviations other than "LXX"
(write 七十士譯本 instead).

## Quality gates (validate your own output before writing)
- Every note's c/v exists in the packet (or famous + verifiable).
- Coverage: process every verse in your packet, skip non-candidates consciously.
- JSON loads; ids unique; notes contain only <b>/<i> inside <p>.


## NO-TRIM RULE (user directive 2026-12-14 — overrides everything above)
NEVER trim, compress, or shorten a note to fit a word cap. Word bands are soft guides for DRAFTING only; if a note runs long, keep it long. TC translations must carry EVERY content point of the EN original even if longer. B, H, E notes must be comprehensive with no caps at all. Content loss is a defect; overlength is not.