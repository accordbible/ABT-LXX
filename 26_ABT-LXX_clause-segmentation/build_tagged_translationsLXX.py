#!/usr/bin/env python3
"""Build `tagged_translationsLXX.sqlite`, the LXX counterpart of
`/home/eliran/biblemate/data/tagged_translations.sqlite`.

Source: `../21_new_lxx_updates/morphologyLXX.sqlite` (table `morphology`,
WordID-unique and ClauseID-continuous as produced by the clause
segmentation pipeline). The generated `morphology` table carries the
word-level translations the ABT-LXX editions and the clause
segmentation TSVs are built from:

    WordID, ClauseID, Book, Chapter, Verse, Word,
    LexicalEntry, MorphologyCode, Morphology, Lexeme,
    Transliteration, Pronunciation,
    Interlinear, LiteralTranslation, RefinedTranslation,
    InterlinearChinese, TranslationChinese,
    BDAGContextSpecific, LSJContextSpecific, eStrongContextSpecific,
    Source            ('main' | 'alternate' text stream)

Rows are written in Book, Chapter, Verse, WordID order. The build is
idempotent: the database file is recreated on every run.

Run:    python3 -I build_tagged_translationsLXX.py
"""

import os
import shutil
import sqlite3
import sys

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
MORPH_DB = os.path.normpath(
    os.path.join(SCRIPT_DIR, "..", "21_new_lxx_updates", "morphologyLXX.sqlite"))
OUT_DB = os.path.join(SCRIPT_DIR, "tagged_translationsLXX.sqlite")

COLUMNS = [
    "WordID", "ClauseID", "Book", "Chapter", "Verse", "Word",
    "LexicalEntry", "MorphologyCode", "Morphology", "Lexeme",
    "Transliteration", "Pronunciation",
    "Interlinear", "LiteralTranslation", "RefinedTranslation",
    "InterlinearChinese", "TranslationChinese",
    "BDAGContextSpecific", "LSJContextSpecific", "eStrongContextSpecific",
    "Source",
]


def build():
    if not os.path.exists(MORPH_DB):
        raise SystemExit("source morphology DB missing: %s" % MORPH_DB)
    src = sqlite3.connect("file:%s?mode=ro" % MORPH_DB, uri=True)
    src_rowcount = src.execute("SELECT COUNT(*) FROM morphology").fetchone()[0]

    # recreate from a scratch copy so a failed build never clobbers the
    # previous output
    tmp = OUT_DB + ".tmp"
    if os.path.exists(tmp):
        os.remove(tmp)
    dst = sqlite3.connect(tmp)
    dst.execute(
        "CREATE TABLE morphology (%s)" % ", ".join(
            "%s %s" % (c, "INTEGER PRIMARY KEY" if c == "WordID" else "TEXT")
            for c in COLUMNS))
    cols = ", ".join(COLUMNS)
    n = 0
    for row in src.execute(
            "SELECT %s FROM morphology "
            "ORDER BY Book, Chapter, Verse, WordID" % cols):
        dst.execute("INSERT INTO morphology VALUES (%s)"
                    % (",".join("?" * len(COLUMNS))), row)
        n += 1
    src.close()

    dst.commit()
    check = dst.execute("SELECT COUNT(*) FROM morphology").fetchone()[0]
    # sanity: WordID must be unique, ClauseID must have no NULLs
    dup = dst.execute(
        "SELECT COUNT(*) FROM (SELECT WordID FROM morphology "
        "GROUP BY WordID HAVING COUNT(*) > 1)").fetchone()[0]
    nulls = dst.execute(
        "SELECT COUNT(*) FROM morphology WHERE ClauseID IS NULL").fetchone()[0]
    dst.close()
    if (n, dup, nulls) != (src_rowcount, 0, 0):
        os.remove(tmp)
        raise SystemExit(
            "build mismatch: rows=%d/%d duplicate WordIDs=%d NULL ClauseIDs=%d"
            % (n, src_rowcount, dup, nulls))
    os.replace(tmp, OUT_DB)
    print("wrote %s: %d rows, columns=%d"
          % (OUT_DB, n, len(COLUMNS)))


if __name__ == "__main__":
    sys.exit(build())
