# ABT-LXX Section Summaries

Adds a summary note for each editorial heading in all six ABT-LXX `.bible`
editions (English, Traditional Chinese, Simplified Chinese, each in `main` and
`alternate`), and renames the translators'-notes prefix from `N` to `T`.

Note types in the `Notes` table (key: Book, Chapter, Verse, ID):
- **T** — translators' notes (anchor icon ⊕), renamed from `N` by this pipeline
- **S** — section summaries, one per editorial heading
  (`HeadingEN_refined` in `../../21_new_lxx_updates/morphologyLXX.sqlite`),
  numbered `S1`, `S2`, … per verse

The editorial headings themselves are the clickable summary targets in the
`Bible` table (no extra marker is shown):
`<ref onclick='bn(B, C, V, "S1")'><u><b>Heading</b></u></ref><br><br>`

## Pipeline (rerunnable)

1. `extract_sections.py` — reads `morphologyLXX.sqlite` (columns
   `HeadingEN_refined` / `HeadingTC` / `Source`) and writes one section per
   heading to `sections/<book>.json`:
   `{wid, src, b, c, v1, v2, heading, heading_tc, text}`. `wid`
   (morphology WordID) is the stable key; `src` is the edition stream
   (`main` ↔ ABT-LXX[.bible/-TC/-SC], `alternate` ↔ `-a` files). Dual-edition
   books (Joshua A, Judges A, Daniel Th, Tobit S, Susanna, Bel) have separate
   heading sets per stream under the same Book/Chapter numbers. EN and TC
   heading rows are paired positionally per (Book, Source) stream, so
   `heading_tc` is populated for all 1,702 sections.
2. `summaries/<book>.json` — approved English summaries, one entry per section:
   `{"book": N, "sections": [{"wid": <int>, "summary": "<3-5 sentences, with notable Greek wording notes>"}]}`.
   Edit a summary here and re-run steps 3–4 to apply (EN editions).
3. For Chinese editions the approved source of truth is the **Traditional**
   text, authored in `summaries_tc/<book>.json` (translations of `summaries/`,
   same schema, same `wid` order; 和合本-style names, 「」 quotes, LXX-specific
   Latin-script terms kept).
4. `convert_tc_to_sc.py` — derives `summaries_sc/<book>.json` from
   `summaries_tc/` via `opencc -c t2s` (fixpoint pass, max 5 iterations) with
   overrides for the project's own conventions: `茵𫈟→茵陈`, `𨅬→躏`
   (opencc maps 躝 to a Plane-2 char; the SC bible uses 蹂躏), `䍁→繸`
   (opencc maps 繸; the SC bible keeps 繸). A skeleton check (all characters
   outside the unified-ideograph blocks must be unchanged) fails the run on
   any punctuation/Latin-alphabet damage.
5. `build_summaries.py check` — dry run over all six editions: matches every
   heading (EN text / TC text as in files / `opencc.t2s(heading_tc)` for SC)
   by heading text + verse anchor, reports coverage and problems; writes
   nothing.
6. `build_summaries.py apply` — backs up each file to `<file>.bak-<timestamp>`,
   renames `Notes` IDs `N*` → `T*` and all `bn(..., "N…")` refs, inserts the
   `S` notes + heading-ref tags, documents the note types in
   `Details.Information` (English / 繁體 / 简体 wording), then verifies (no
   leftover `N` refs, no orphan `T`/`S` refs, heading-ref count == heading
   count, `S` note count == heading count). On any error it rolls back and
   restores the backup. Re-running is safe: chapters already carrying tags
   are skipped.

## Current state (2026-12-13)

All six editions fully applied and verified:

| edition | sections | `T` notes | `S` notes | status |
|---|---|---|---|---|
| ABT-LXX.bible (en, main) | 1,608 | 2,720 | 1,608 | OK |
| ABT-LXX-a.bible (en, alt) | 94 | 110 | 94 | OK |
| ABT-LXX-TC.bible (tc, main) | 1,608 | 4,295 | 1,608 | OK |
| ABT-LXX-TC-a.bible (tc, alt) | 94 | 234 | 94 | OK |
| ABT-LXX-SC.bible (sc, main) | 1,608 | 4,295 | 1,608 | OK |
| ABT-LXX-SC-a.bible (sc, alt) | 94 | 234 | 94 | OK |

- `summaries/`, `summaries_tc/`, `summaries_sc/` all complete: 54 books,
  1,702 sections (wid lists and order verified identical across the three
  languages; sentence counts 3–5; no HTML; punctuation normalized).
- Pre-pipeline backups for the EN editions:
  `ABT-LXX.bible.bak-20261213-160453`,
  `ABT-LXX-a.bible.bak-20261213-160457`.
- Pre-pipeline backups for the Chinese editions:
  `ABT-LXX-TC.bible.bak-20261213-170612`,
  `ABT-LXX-TC-a.bible.bak-20261213-170614`,
  `ABT-LXX-SC.bible.bak-20261213-170622`,
  `ABT-LXX-SC-a.bible.bak-20261213-170624`.
- Older EN backup pairs (`*.bak-20261213-0916*`, `*.bak-20261213-1558*`, and
  the 170612 EN backups, which reproduce the already-applied state) can be
  deleted once the current state is confirmed.
