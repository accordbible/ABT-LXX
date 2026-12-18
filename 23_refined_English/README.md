# Refined (Smooth-Reading) English Translation — ABT-LXX-refined

A smooth, contemporary English reading edition of Alfred Rahlfs' Septuagint (1935), built as a separate layer alongside the literal ABT-LXX study text.

## What was produced

| Deliverable | Path | Description |
|---|---|---|
| Morphology column | `21_new_lxx_updates/morphologyLXX.sqlite` (`RefinedTranslation`) | Placed right after `Translation`; stores the refined English span for each of the 623,693 Greek words. Existing `Translation`, `Interlinear`, and literal layout columns are untouched. |
| Refined layout columns | `21_new_lxx_updates/morphologyLXX.sqlite` (`HeadingEN_refined`, `LinebreakEN_refined`, `ParagraphEN_refined`) | Placed right after `ParagraphEN`; 1,702 titles, 9,392 line breaks, 1,108 paragraphs derived from the refined chapter HTML. |
| Refined Bible (main) | `21_new_lxx_updates/ABT-LXX-refined.bible` | 28,861 verses with `<en id="wlWORDID">` word-level tags, `VersesPlain`, `Bible`, `Notes`, `Details`. |
| Refined Bible (alt) | `21_new_lxx_updates/ABT-LXX-a-refined.bible` | 1,475 verses (Joshua A, Judges A, Tobit S, Daniel Th, Susanna Th, Bel Th). |
| Refined Interlinear (main) | `21_new_lxx_updates/LXX-int-refined.bible` | 1,136 chapters, 28,861 verses; built from `LXX.bible` + `RefinedTranslation`. |
| Refined Interlinear (alt) | `21_new_lxx_updates/LXX-int-a-refined.bible` | 52 chapters, 1,475 verses; built from `LXX-a.bible` + `RefinedTranslation`. |
| Style guide | `23_refined_English/style_guide.md` | Moderate refinement, inclusive generic wording, Greek-faithful accuracy gates, fixed vocabulary choices. |
| Translator notes | `23_refined_English/refined_notes.tsv` | 3,425 verse-level notes where smoothing hides a Greek feature. |

## Process and quality

1. **Pilot & sign-off.** 8 passages (219 verses across narrative, law, psalms, wisdom, prophecy, Maccabees, Tobit) were drafted and reviewed side-by-side (`pilot/pilot_review.md`). Lessons (stronger prohibitions, no imported Hebrew idioms, keeping exact Greek verbs) were added to `style_guide.md`.
2. **Full refinement.** All 30,336 verses (1,747 chapter-scoped batches with preceding/following verse context) were refined: 1,108 `same`, 23,197 `light`, 6,031 `heavy`.
3. **Automatic checks & quote repair.** `checks.py` verified 0 missing verses, 0 markup/control-char leaks, and repaired 16 quote-parity / idiom verses so all 1,188 chapters have 0 quotation-mark parity mismatches.
4. **Independent drift review.** `workflow_drift.py` reviewed 1,090 high-risk and sampled verses (all `prohibition`, `negation lost`, `numbers dropped` flags + 400 random `heavy` + 200 random `light`) against the Greek and literal English; 42 genuine issues (3.8% of the high-risk set) were caught and corrected.
5. **Readability (full 30,336-verse corpus):**
   - Literal ABT-LXX: 810,347 words, 20.77 words/sentence, Flesch-Kincaid grade **7.82**, reading ease 76.00.
   - Refined ABT-LXX: 754,390 words, 17.82 words/sentence, Flesch-Kincaid grade **6.98**, reading ease 76.77.
6. **Word-level Greek mapping.** Refined text was seeded from the audited literal `<en id="wl...">` alignment via `difflib` token matching (`build_refined_bible.py`), then reviewed by `align/workflow_align.py` (Pass 1 across all 30,336 verses: 26,337 verses updated, 139,073 tokens moved). A 752-verse Pass 2 convergence sample found only 50 of 18,874 tokens (**0.26%**) still needing movement (45 verses, 6.0%), which were applied.
7. **Verification.** `PRAGMA integrity_check` = `ok` on all 5 databases; 0 differences between `Verses` plain text, `VersesPlain`, and `refined_final.json`; 0 differences between `Bible` and `Verses` tag IDs; 0 differences between `RefinedTranslation` and `<en>` tag spans; 0 differences in the existing literal columns vs pre-update backup (`work/backup_morphologyLXX.sqlite`).
