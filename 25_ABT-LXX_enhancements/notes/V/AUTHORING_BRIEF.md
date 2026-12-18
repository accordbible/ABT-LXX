# V — Textual Variant Notes (authoring brief)

V notes flag a **notable variant reading** at this verse, anchored to the verse:
(i) a variant within the **Greek textual tradition** (Rahlfs vs major uncials Papyrus/Codex witnesses, the kaige/Theodotion recension, Lucianic/Hexaplaric readings), or
(ii) a **Hebrew reading different from the MT that is actually attested by a witness** — the Dead Sea Scrolls, a reworked Hebrew text, or an ancient version — which better explains the Septuagint.
V is NOT the same as D: D describes a translation-vs-MT difference at face value; V names specific **variant readings** with their witnesses. If the verse already carries a D note that says the same thing and adding a variant discussion adds nothing new, SKIP.

## What to do
You have full scholarly discretion. From your knowledge of the textual criticism of the Septuagint (Rahlfs, Swete, the Göttingen editions, Wevers/Zeigler commentaries, DSS parallels), pick verses in this book where a well-attested variant is genuinely noteworthy. Do NOT invent, guess, or pad: if you are not certain the variant is real and well documented, SKIP the verse. A wrong V note is worse than none.

To quote the Greek or Hebrew **verbatim**, verify against the databases:
- Greek: `13_morphology_table/morphologyLXX.sqlite`, table `morphology` (Book, Chapter, Verse, WordID, Word …, Source='main') — run `sqlite3 -I` queries.
- Hebrew MT: `21_new_lxx_updates/morphology.sqlite` (no Source column).
Marvel chapter/verse numbering is LXX (Rahlfs) numbering.

## Output
`en/<book>.json`:
```json
{"book": B, "notes": [{"c": C, "v": V, "id": "V1", "note": "<p>...</p>"}]}
```
- `id` is "V1" (first note in a verse; a second distinct variant in the same verse gets "V2"), unique per (c, v).
- ONE or more `<p>`; only `<b>`/`<i>` tags inside; NO refs, no `bn(`, no `&quot;`.
- Structure (EN): name the reading the LXX has, name the variant and its witness/source, then give the significance (a sentence or two).
- Pattern: "Some Greek witnesses (Codex A/B, or P967, or kaige recension) read …  Rahlfs text reads …  The difference affects …. A DSS Hebrew witness (4Qxxx) reads '…', matching the LXX against MT '…'."
- You MAY write several paragraphs if the variant story is rich (hexaplaric + DSS + recension).

## NO-TRIM RULE (user directive 2026-12-14 — overrides everything above)
NEVER trim, compress, or shorten a note to fit a word cap. Word bands are soft guides for DRAFTING only; if a note runs long, keep it long. TC translations must carry EVERY content point of the EN original even if longer. Content loss is a defect; overlength is not.

## TC translation (second stage)
Same rules as D brief TC stage: Traditional Chinese, Greek kept in Greek script, Hebrew kept in Hebrew script, witnesses named in Chinese + abbreviations (死海古卷, 四號Q滾卷 4Qxxx, 亞歷山大抄本 Codex A, 梵蒂岡抄本 Codex B, 卡伊格修訂本, 路西安修訂本, 六欄經行). Full-width punctuation. Output `tc/<book>.json`, same ids/count/order as EN.
