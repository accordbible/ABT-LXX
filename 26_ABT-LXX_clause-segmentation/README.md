# ABT-LXX Clause Segmentation

Clause-segmented TSV datasets for the ABT-LXX translations — the
Septuagint counterpart of the `biblematedata-clause-segmentation`
pipeline (`Option_A` = one row per clause, `Option_B` = sequential
clause-boundary splitting in surface reading order).

## Pipeline

1. `build_tagged_translationsLXX.py` — reads the authoritative
   morphology database `../21_new_lxx_updates/morphologyLXX.sqlite`
   and recreates `tagged_translationsLXX.sqlite` here: table
   `morphology`, one row per word, rows in `Book, Chapter, Verse,
   WordID` order, with the word-level translation columns used by the
   ABT-LXX editions (Interlinear, LiteralTranslation,
   RefinedTranslation, InterlinearChinese, TranslationChinese, plus
   the lexicon context columns) and the global `ClauseID` for every
   WordID (83,520 clauses, ids 0..83,519, continuous across the whole
   edition; also across the alternate-text stream, whose rows are
   marked in the `Source` column).
2. `generate_clause_segmentation.py` — for every tagged edition
   matching `../21_new_lxx_updates/ABT-LXX*.bible`, tokenizes each
   verse row (word tags `<en id="wlWORDID">…</en>`), resolves the
   ClauseID of every tagged word from
   `tagged_translationsLXX.sqlite`, assigns untagged gaps between
   adjacent clause words to the left/right clause (whitespace,
   closing/opening punctuation and CJK punctuation aware), and writes:

   - `Option_A/<edition>.tsv` — one row per ClauseID; non-contiguous
     clause spans inside a verse joined with ` ... `, spans placed by
     word order differences, spans continued in later verses prefixed
     with `[v<Verse>] `
   - `Option_B/<edition>.tsv` — one row per contiguous clause run in
     reading order (an edition whose word order strays from the Greek
     fragments a clause into several rows; `Option_A` re-joins them)
   - `clauses/<edition>.clause` — a SQLite copy of the `Option_A`
     rows, in the same format as the AccordBible `.clause` files
     (single `clauses` table plus `(Book, ClauseID)` and
     `(Book, Chapter, Verse)` indexes)

   TSV columns: `ClauseID, Book, Chapter, Verse, Translation`, with
   the word tags kept inside the `Translation` text (same format as
   the ABT OT/NT datasets).

## Usage

```sh
python3 -I build_tagged_translationsLXX.py
python3 -I generate_clause_segmentation.py
```

Both scripts are idempotent; `build_tagged_translationsLXX.py`
recreates the SQLite file from source on every run (atomic via a
`.tmp` file), and `generate_clause_segmentation.py` re-reads the ABT
editions each time, so refreshed Greek text, clause numbers or
translations flow through by re-running both.
