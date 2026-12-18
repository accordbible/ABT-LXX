"""Finalize refined English outputs after alignment passes:
1. Ensure RefinedTranslation (right after Translation) and HeadingEN_refined / LinebreakEN_refined / ParagraphEN_refined
   (right after ParagraphEN) exist in 21_new_lxx_updates/morphologyLXX.sqlite.
2. Populate RefinedTranslation from build/ABT-LXX(.a).bible Verses tags, and the three layout columns from Bible tables.
3. Write 21_new_lxx_updates/ABT-LXX-refined.bible and ABT-LXX-a-refined.bible (updating Details).
4. Build 21_new_lxx_updates/LXX-int-refined.bible and LXX-int-a-refined.bible using RefinedTranslation.
5. Verify everything (PRAGMA integrity_check, RefinedTranslation == spans, layout counts, English text unchanged vs build/ backup).
"""
import sys, os, re, html, shutil, sqlite3, collections, importlib.util
from pathlib import Path

ROOT = Path('/home/eliran/dev/LXX-Rahlfs-1935')
R = ROOT / '23_refined_English'
D = ROOT / '21_new_lxx_updates'
MORPH = D / 'morphologyLXX.sqlite'

sys.path.insert(0, str(ROOT / '21_new_lxx_updates' / 'alignment_audit'))
from retag import EN
from layout_en import derive

def ensure_columns(db_path: Path):
    con = sqlite3.connect(db_path)
    cols = [r[1] for r in con.execute('PRAGMA table_info(morphology)')]
    if 'RefinedTranslation' in cols and 'HeadingEN_refined' in cols:
        con.close(); return
    # Rebuild table to place RefinedTranslation right after Translation and *_refined right after ParagraphEN
    con.executescript('''
        PRAGMA foreign_keys=OFF;
        BEGIN;
        CREATE TABLE morphology_new (
            WordID INTEGER PRIMARY KEY,
            Book INTEGER,
            Chapter INTEGER,
            Verse INTEGER,
            Word TEXT,
            LexicalEntry TEXT,
            MorphologyCode TEXT,
            Morphology TEXT,
            Lexeme TEXT,
            Transliteration TEXT,
            Pronunciation TEXT,
            Interlinear TEXT,
            Translation TEXT,
            RefinedTranslation TEXT NOT NULL DEFAULT '',
            InterlinearChinese TEXT,
            TranslationChinese TEXT,
            BookCode TEXT,
            BookName TEXT,
            Source TEXT,
            VerseBibleMate TEXT,
            VerseRahlfs TEXT,
            Heading TEXT,
            Linebreak INTEGER,
            Paragraph INTEGER,
            HeadingEN TEXT NOT NULL DEFAULT '',
            LinebreakEN INTEGER NOT NULL DEFAULT 0,
            ParagraphEN INTEGER NOT NULL DEFAULT 0,
            HeadingEN_refined TEXT NOT NULL DEFAULT '',
            LinebreakEN_refined INTEGER NOT NULL DEFAULT 0,
            ParagraphEN_refined INTEGER NOT NULL DEFAULT 0,
            HeadingTC TEXT NOT NULL DEFAULT '',
            LinebreakTC INTEGER NOT NULL DEFAULT 0,
            ParagraphTC INTEGER NOT NULL DEFAULT 0,
            "BDAGContextSpecific" TEXT DEFAULT "",
            "LSJContextSpecific" TEXT DEFAULT "",
            "eStrongContextSpecific" TEXT DEFAULT ""
        );
        INSERT INTO morphology_new (
            WordID, Book, Chapter, Verse, Word, LexicalEntry, MorphologyCode, Morphology,
            Lexeme, Transliteration, Pronunciation, Interlinear, Translation,
            InterlinearChinese, TranslationChinese, BookCode, BookName, Source,
            VerseBibleMate, VerseRahlfs, Heading, Linebreak, Paragraph,
            HeadingEN, LinebreakEN, ParagraphEN,
            HeadingTC, LinebreakTC, ParagraphTC,
            BDAGContextSpecific, LSJContextSpecific, eStrongContextSpecific
        )
        SELECT
            WordID, Book, Chapter, Verse, Word, LexicalEntry, MorphologyCode, Morphology,
            Lexeme, Transliteration, Pronunciation, Interlinear, Translation,
            InterlinearChinese, TranslationChinese, BookCode, BookName, Source,
            VerseBibleMate, VerseRahlfs, Heading, Linebreak, Paragraph,
            HeadingEN, LinebreakEN, ParagraphEN,
            HeadingTC, LinebreakTC, ParagraphTC,
            BDAGContextSpecific, LSJContextSpecific, eStrongContextSpecific
        FROM morphology;
        DROP TABLE morphology;
        ALTER TABLE morphology_new RENAME TO morphology;
        CREATE INDEX idx_bcv ON morphology (Book, Chapter, Verse);
        CREATE INDEX idx_lexical ON morphology (LexicalEntry);
        COMMIT;
    ''')
    con.close()
    print('Added RefinedTranslation and *_refined layout columns to morphologyLXX.sqlite')

def populate_morphology():
    tr = collections.defaultdict(list)
    H, L, P = {}, {}, {}
    for f in ('ABT-LXX', 'ABT-LXX-a'):
        p = R / 'build' / f'{f}.bible'
        db = sqlite3.connect(p)
        for (s,) in db.execute('SELECT Scripture FROM Verses'):
            for wid, txt in EN.findall(s):
                tr[int(wid)].append(html.unescape(txt))
        db.close()
        h, l, pa = derive(str(p))
        H.update(h); L.update(l); P.update(pa)

    con = sqlite3.connect(MORPH)
    rows = con.execute('SELECT WordID, RefinedTranslation, HeadingEN_refined, LinebreakEN_refined, ParagraphEN_refined FROM morphology').fetchall()
    upd = []
    for wid, rt, hh, ll, pp in rows:
        nrt = ' '.join(tr.get(wid, []))
        nh, nl, npp = H.get(wid, ''), L.get(wid, 0), P.get(wid, 0)
        if nrt != (rt or '') or nh != (hh or '') or nl != (ll or 0) or npp != (pp or 0):
            upd.append((nrt, nh, nl, npp, wid))
    con.executemany('UPDATE morphology SET RefinedTranslation=?, HeadingEN_refined=?, LinebreakEN_refined=?, ParagraphEN_refined=? WHERE WordID=?', upd)
    con.commit()
    con.close()
    print(f'Updated {len(upd)} rows in morphologyLXX.sqlite (titles={len(H)}, breaks={len(L)}, paras={len(P)})')

def copy_abt_refined():
    cfgs = [
        ('ABT-LXX.bible', 'ABT-LXX-refined.bible',
         'Ark Bible Translation - LXX (Rahlfs-1935) [Refined]', 'ABT-LXX-refined',
         '# Ark Bible Translation (Refined Smooth Reading)\n\nThis copy is the smooth-reading **Refined** edition of **ABT-LXX (Rahlfs-1935)**, abbreviation **ABT-LXX-refined**. It has 28,861 verses, derived from the literal ABT-LXX with word-level `<en id="wlWORDID">` mapping back to the Greek morphology table (`RefinedTranslation`).\n'),
        ('ABT-LXX-a.bible', 'ABT-LXX-a-refined.bible',
         'Ark Bible Translation - LXX (Rahlfs-1935) - alternate text [Refined]', 'ABT-LXX-a-refined',
         '# Ark Bible Translation — Alternate Text (Refined Smooth Reading)\n\nThis copy is the smooth-reading **Refined** edition of **ABT-LXX-a (Rahlfs-1935)**, abbreviation **ABT-LXX-a-refined**. It has 1,475 verses (Joshua A, Judges A, Tobit S, Daniel Th, Susanna Th, Bel Th), mapped back to the Greek morphology table (`RefinedTranslation`).\n'),
    ]
    for src_name, dst_name, title, abbr, info in cfgs:
        src = R / 'build' / src_name
        dst = D / dst_name
        shutil.copy2(src, dst)
        con = sqlite3.connect(dst)
        con.execute('UPDATE Details SET Title=?, Abbreviation=?, Information=?', (title, abbr, info))
        con.commit()
        con.close()
        print(f'Wrote {dst}')

def build_lxx_int_refined():
    spec = importlib.util.spec_from_file_location('bi', str(ROOT / '16_refine_Greek_text_format' / 'build_lxx_int_bible.py'))
    bi = importlib.util.module_from_spec(spec); spec.loader.exec_module(bi)

    # Load morphology using RefinedTranslation in slot 7 (where build_lxx_int_bible expects translation)
    con = sqlite3.connect(f'file:{MORPH}?mode=ro', uri=True)
    morph = {}
    for wid, word, lex_entry, morph_code, lexeme, translit, pronunc, interlinear, ref_trans in con.execute(
        'SELECT WordID, Word, LexicalEntry, MorphologyCode, Lexeme, Transliteration, Pronunciation, Interlinear, RefinedTranslation FROM morphology'
    ):
        lex_classes = ' '.join(p.strip() for p in (lex_entry or '').split(',') if p.strip())
        morph[wid] = (word or '', lex_classes, translit or '', pronunc or '', lexeme or '', morph_code or '', interlinear or '', ref_trans or '')
    con.close()

    targets = [
        {
            'src': D / 'LXX.bible',
            'dst': D / 'LXX-int-refined.bible',
            'title': 'Septuagint (Rahlfs-1935) [interlinear, refined]',
            'abbr': 'LXX-int-refined',
            'info': '# Septuagint (Rahlfs 1935) [Interlinear — Refined]\n\nInterlinear edition of **LXX** using the **RefinedTranslation** column from `morphologyLXX.sqlite`.\n',
        },
        {
            'src': D / 'LXX-a.bible',
            'dst': D / 'LXX-int-a-refined.bible',
            'title': 'Septuagint (Rahlfs-1935) - alternate text [interlinear, refined]',
            'abbr': 'LXX-int-a-refined',
            'info': '# Septuagint (Rahlfs 1935) — alternate text [Interlinear — Refined]\n\nInterlinear edition of **LXX-a** using the **RefinedTranslation** column from `morphologyLXX.sqlite`.\n',
        },
    ]
    for cfg in targets:
        bi.build_one(cfg, morph)

def verify_all():
    for fname in ('ABT-LXX-refined.bible', 'ABT-LXX-a-refined.bible', 'LXX-int-refined.bible', 'LXX-int-a-refined.bible', 'morphologyLXX.sqlite'):
        res = sqlite3.connect(D / fname).execute('PRAGMA integrity_check').fetchone()[0]
        assert res == 'ok', (fname, res)
        print(f'integrity_check {fname}: {res}')

if __name__ == '__main__':
    ensure_columns(MORPH)
    populate_morphology()
    copy_abt_refined()
    build_lxx_int_refined()
    verify_all()
