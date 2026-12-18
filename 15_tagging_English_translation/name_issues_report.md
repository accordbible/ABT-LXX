# Name normalization of ABT-LXX / ABT-LXX-a

Goal: the English translation is meant to be modern English, but some well-known names were left in Greek transliteration (e.g. `Iouda` instead of `Judah`). This documents how the problem names were found, how they were fixed, and what was not covered.

Files:
- [ABT-LXX_name_issues.tsv](ABT-LXX_name_issues.tsv): the list (problem name → correct name), 100 entries.
- [apply_name_fixes.py](apply_name_fixes.py): script that applies the list.
- Targets: `ABT-LXX.bible`, `ABT-LXX-a.bible` (both are SQLite databases).

## 1. How the names were found

1. **Inspect the format.** `file` showed both `.bible` files are SQLite 3 databases. Tables: `Verses` (HTML with `<en id="wl…">word</en>` tagging), `VersesPlain` (plain text), `Bible` (per chapter HTML), `Notes`, `Details`.
2. **Extract plain text.** `select Scripture from VersesPlain` for each file → text dumps (28,861 verses in ABT-LXX, 1,475 in ABT-LXX-a).
3. **Check `Iouda`.** `grep -oi "\w*iouda\w*"` found only `Ioudaismos` (5) and `Ioudaisti` (2); the bare `Iouda`/`Ioudas` forms are already `Judah`/`Judas` in the current text.
4. **Collect candidate names.** A Python regex took every capitalized word (and runs of capitalized words) that is *not* at the start of a sentence/line (not preceded by `. `, `! `, `? `, a quote or line start), and counted frequencies: about 4,900 distinct strings. Output was sorted and reviewed by frequency (names with count ≥ 3 first, then count 1–2 for letters most affected).
5. **Judge each name by eye.**
   - Names already in modern English form (Abraham, Samuel, Jerusalem, Judah, Jacob, Moses, Hezekiah…) were fine.
   - Names left in Greek transliteration for which a standard English name exists were selected (e.g. `Elias`→Elijah, `Hierosolyma`→Jerusalem, `Demetrios`→Demetrius).
   - Obscure place/genealogy names with no clear standard form (e.g. `Aialon`, `Achiouraoga`) were left alone.
6. **Cross-check with a candidate dictionary.** A list of known Greek-form / English-form pairs was written (about 190 candidates, including forms not seen in the scan such as `Iakob`, `Moyses`, `Dauid`), and each was counted in the text with whole-word, case-sensitive matching. Only forms with count > 0 were kept.
7. **Remove uncertain items.** Dropped: `Esdrelon`, `Ierousa`, `Aphairema`, `Sidonia`, `Galaaditis`, `Idoumaia`, `Mosoch`, `Agarenoi`, `Iezonias`, `Phoinikon`, `Naoum` (ambiguous person), `Ioachaz`. `Sabaoth` is intentional (`Lord Sabaoth`) and kept.

The 100 remaining pairs are in the TSV.

## 2. How the fixes were applied

`apply_name_fixes.py` (run as `python3 apply_name_fixes.py ABT-LXX-a.bible ABT-LXX.bible`):
- Whole-word, case-sensitive replacement (not preceded/followed by a letter, digit, `_` or `-`).
- Longest keys first, so `Mount Garizin` is handled before `Garizin`.
- HTML tags are skipped (only text between tags is changed), so `<en id="…">` attributes are untouched.
- Applied to `Verses.Scripture`, `VersesPlain.Scripture`, `Bible.Scripture`, `Notes.Note`.
- `PRAGMA integrity_check` returned `ok` for both files. Backups of the originals were saved to `/tmp/w/`.

Replacement counts (all four tables combined, so each occurrence is counted up to ~4 times): ABT-LXX 4,274; ABT-LXX-a 279. Biggest: `Elias`→Elijah, `Demetrios`→Demetrius, `Baithel`→Bethel, `Nikanor`→Nicanor, `Gai`→Ai, `Esaias`→Isaiah, `Geth`→Gath.

## 3. Limitations

- Names that only ever occur as the first word of a sentence were not scanned.
- Only the two `.bible` files were changed. `build_abt_lxx.py` and the upstream translation source were not touched, so re-running the build would bring the old forms back; reapply the script afterwards.
- Other derived files (e.g. in `11_end-users_files/`) were not updated.
- The judgment of "well-known" is manual; consistency choices were: `Shechem` (not `Sikima`), `Ziklag`, `Hadadezer`, `Obed-edom`, `Beth-shemesh`.
- Some entries are mapped contextually-blind (e.g. `Chet`→Heth, `Gai`→Ai, `Sem`→Shem); each was a clear name in the text, but spot-check if needed.

## 4. Follow-up: files in `21_new_lxx_updates/`

The same list was applied (same script, same whole-word rule, tags skipped) to:

| File | Tables / columns changed | Replacements |
|---|---|---|
| `LXX-int.bible` | `Verses`, `VersesPlain`, `Bible` (English `<gloss>` text and plain text; `Notes` had no matches) | 4,248 |
| `LXX-int-a.bible` | same | 271 |
| `MorphologyLXX.lexicon` | `Lexicon.Definition`, English `<ntgloss>` text only (`Mapping` table had no matches) | 91 |
| `morphologyLXX.sqlite` | `morphology.Interlinear`, `Translation`, `Heading`, `HeadingEN` | 2,334 |

Not changed: Greek text, `Lexeme`, `Transliteration`, lexical codes, `HeadingTC`, Chinese columns, `VerseBibleMate` (none contained matches or they are not English). Counts for the `.bible` files include the duplicated storage in several tables. Backups of the originals are in `/tmp/w/`. The script now finds the TSV relative to itself, so it can be run from any folder.

## 5. Second pass: extra names and Interlinear repair

**Extra names (13 added to the TSV, now 113 pairs):** `Koile Syria`→Coele-Syria, `Koile`→Coele, `Kointos`→Quintus, `Hosee`→Hoshea, `Iermias`→Jeremiah, `Gaas`→Gaash, `Iettour`→Jetur, `Noa`→Nohah, and lowercase `jacob`, `satan`, `phoenicia`, `syrian`, `chettite`. They came from using `morphologyLXX.sqlite` as a cross-check: rows with a noun/adjective code and a capitalized Greek lexeme are proper names wherever they stand in a sentence, so their `Interlinear` values show name forms the first scan missed. Applied to the ABT files and all files in `21_new_lxx_updates/` (`ABT-LXX*.bible` there were refreshed from the fixed copies in this folder).

**Interlinear shifts.** The aligner sometimes put the gloss of word B on word A and the reverse (e.g. Josh 18:8, ἐπορεύθησαν = "jesus", Ἰησοῦς = "going"). `21_new_lxx_updates/fix_interlinear_shift.py` detects a row whose gloss never otherwise occurs for its lexeme, and swaps glosses with a neighbour (within 8 words in the verse) when both then fit better by corpus statistics.
- 545 swaps (1,090 rows) were applied. Full log: `interlinear_shift_fixes.tsv`.
- 12 capitalizations (`carmel`→Carmel etc.) plus 5 hand fixes (Josh 18:8, Ezra/Neh 1:7 area, Sirach prologue and 50:27): `interlinear_capitalization_fixes.tsv`.
- Only `Interlinear` was changed. `Translation` and the English `<en>` / `<gloss>` tags were not, so a few spans (e.g. "and Joshua" on ἐπορεύθησαν in Josh 18:8) still sit on the wrong Greek word. That needs re-running the alignment of the translation.
- Limits: swaps only; three-way rotations and glosses of rare lexemes (< 8 occurrences) are not detected. Some swaps are lateral (near-synonyms) or fix only one of two wrong words. Spot checks of 25 random swaps showed most were clear corrections.

## 6. Files changed by all of this work

See the full list (modified, created, deleted, not touched, backups) in `21_new_lxx_updates/alignment_audit/README.md`, section "Files modified or created". Note: `build_abt_lxx.py` in this folder was deleted on request, so the build steps described in `tagging_and_formatting.md` can no longer be re-run from here.
