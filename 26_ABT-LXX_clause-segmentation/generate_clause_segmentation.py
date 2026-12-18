#!/usr/bin/env python3
"""
Generate clause-segmented TSV files for the ABT-LXX translations, the
Septuagint counterpart of the ABT OT/NT pipeline:

  1. <script dir>/tagged_translationsLXX.sqlite (morphology table;
     build it with build_tagged_translationsLXX.py)
  2. ../21_new_lxx_updates/ABT-LXX*.bible tagged translation editions
     (word tags: <en id="wlWORDID">)

Produces:
  - Option_A/<Translation>.tsv  (1 row per ClauseID; non-contiguous
    clause spans inside a verse joined with ' ... '; clause spans in
    further verses prefixed with '[v<Verse>] ')
  - Option_B/<Translation>.tsv  (sequential clause-boundary splitting
    in surface reading order)
  - clauses/<Translation>.clause  (sqlite copy of the Option_A rows,
    the same format as the AccordBible `clauses` dataset: a single
    table `clauses` (ClauseID, Book, Chapter, Verse, Translation)
    with (Book, ClauseID) and (Book, Chapter, Verse) indexes)

TSV columns for both: ClauseID, Book, Chapter, Verse, Translation.
The clause numbers are the global LXX ClauseIDs (0..83,519) from the
morphology DB.
"""

import argparse
import csv
import glob
import os
import re
import sqlite3
from collections import defaultdict

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
DEFAULT_MORPH_DB = os.path.join(SCRIPT_DIR, "tagged_translationsLXX.sqlite")
DEFAULT_TAGGED_BIBLES_DIR = os.path.normpath(
    os.path.join(SCRIPT_DIR, "..", "21_new_lxx_updates"))
DEFAULT_OUT_DIR = SCRIPT_DIR

# word tags in the ABT-LXX editions: <en id="wlWORDID">…</en>
TAG_RE = re.compile(r'(<en\b[^>]*\bid="wl(\d+)"[^>]*>(?:(?!</en>).)*</en>)')
WRAPPED_GAP_RE = re.compile(r"<([a-z0-9]+)>([^<]*)</\1>")
STRIP_TAGS_RE = re.compile(r"<[^>]+>")

CLOSING_PUNCT = set(".,;:!?\"'”’)]}—–-。，、；：？！）」』）】〕〉》")
OPENING_PUNCT = set("\"'“‘([{「『（【〔〈《")


def load_word_to_clause(db_path):
    """WordID -> global ClauseID (single testament: the whole LXX)."""
    conn = sqlite3.connect("file:%s?mode=ro" % db_path, uri=True)
    cur = conn.cursor()
    words = {}
    for wid, cid in cur.execute("SELECT WordID, ClauseID FROM morphology"):
        if cid is not None:
            words[int(wid)] = int(cid)
    conn.close()
    return words


def split_gap(gap):
    """
    Split an untagged gap between two adjacent ClauseIDs into
    (left_part, right_part).
    """
    if not gap:
        return "", ""

    # Whitespace outside XML tags: split at the first whitespace run.
    in_tag = False
    ws_start = None
    ws_end = None
    for i, ch in enumerate(gap):
        if ch == "<":
            in_tag = True
        elif ch == ">":
            in_tag = False
        elif not in_tag and ch.isspace():
            if ws_start is None:
                ws_start = i
        else:
            if ws_start is not None:
                ws_end = i
                break

    if ws_start is not None:
        left = gap[:ws_start]
        right = gap[ws_end:] if ws_end is not None else ""
        return left, right

    # No whitespace (CJK: e.g. '<en>：</en>' or a bare '，').
    plain = STRIP_TAGS_RE.sub("", gap)
    if plain and all(c in CLOSING_PUNCT for c in plain):
        return gap, ""
    if plain and all(c in OPENING_PUNCT for c in plain):
        return "", gap

    # Mixed closing + opening punctuation inside one wrapped tag
    # (e.g. '<en>：「</en>'): split at the closing→opening boundary.
    m = WRAPPED_GAP_RE.fullmatch(gap)
    if m:
        inner = m.group(2)
        split_idx = 0
        while split_idx < len(inner) and inner[split_idx] in CLOSING_PUNCT:
            split_idx += 1
        left_inner = inner[:split_idx]
        right_inner = inner[split_idx:]
        left = "<%s>%s</%s>" % (m.group(1), left_inner, m.group(1)) \
            if left_inner else ""
        right = "<%s>%s</%s>" % (m.group(1), right_inner, m.group(1)) \
            if right_inner else ""
        return left, right

    # Default: a run of leading closing punctuation stays on the left.
    split_idx = 0
    while split_idx < len(gap) and gap[split_idx] in CLOSING_PUNCT:
        split_idx += 1
    return gap[:split_idx], gap[split_idx:]


def tokenize_verse(verse_text, clause_map):
    """Split one Verse-row Scripture string into (ClauseID, text) runs."""
    matches = list(TAG_RE.finditer(verse_text))
    if not matches:
        return []

    # Raw segments: alternating (is_tag, text, cid)
    raw = []
    pos = 0
    for m in matches:
        if m.start() > pos:
            raw.append((False, verse_text[pos:m.start()], None))
        wid = int(m.group(2))
        cid = clause_map.get(wid)
        if cid is None:
            raise SystemExit(
                "WordID %d not in morphology table (tag: %s)"
                % (wid, m.group(1)[:60]))
        raw.append((True, m.group(1), cid))
        pos = m.end()
    if pos < len(verse_text):
        raw.append((False, verse_text[pos:], None))

    tagged_indices = [i for i, item in enumerate(raw) if item[0]]
    if not tagged_indices:
        return []

    runs = []  # list of [cid, list_of_strings]

    # Leading untagged text before the first tagged word
    first_idx = tagged_indices[0]
    first_cid = raw[first_idx][2]
    leading = "".join(item[1] for item in raw[:first_idx]).lstrip()
    runs.append([first_cid,
                 [leading, raw[first_idx][1]] if leading
                 else [raw[first_idx][1]]])

    for k in range(len(tagged_indices) - 1):
        i1 = tagged_indices[k]
        i2 = tagged_indices[k + 1]
        cid1 = raw[i1][2]
        cid2 = raw[i2][2]
        gap = "".join(item[1] for item in raw[i1 + 1:i2])

        if cid1 == cid2:
            if gap:
                runs[-1][1].append(gap)
            runs[-1][1].append(raw[i2][1])
        else:
            left_gap, right_gap = split_gap(gap)
            if left_gap:
                runs[-1][1].append(left_gap)
            new_parts = []
            if right_gap:
                new_parts.append(right_gap)
            new_parts.append(raw[i2][1])
            runs.append([cid2, new_parts])

    # Trailing untagged text after the last tagged word
    last_idx = tagged_indices[-1]
    trailing = "".join(item[1] for item in raw[last_idx + 1:]).rstrip()
    if trailing:
        runs[-1][1].append(trailing)

    return [(cid, "".join(parts).strip())
            for cid, parts in runs if "".join(parts).strip()]


def process_bible(bible_path, clause_map):
    name = os.path.splitext(os.path.basename(bible_path))[0]

    conn = sqlite3.connect("file:%s?mode=ro" % bible_path, uri=True)
    rows = conn.execute(
        "SELECT Book, Chapter, Verse, Scripture FROM Verses "
        "ORDER BY Book, Chapter, Verse").fetchall()
    conn.close()

    option_b_rows = []
    option_a_groups = defaultdict(list)

    for book, ch, v, scripture in rows:
        if not scripture:
            continue
        for cid, text in tokenize_verse(scripture, clause_map):
            option_b_rows.append((cid, book, ch, v, text))
            option_a_groups[cid].append((book, ch, v, text))

    # Option A rows: one per ClauseID; non-contiguous spans inside a
    # verse joined with ' ... '; spans in further verses prefixed
    # with '[v<Verse>] '
    option_a_rows = []
    for cid, spans in sorted(option_a_groups.items()):
        start_book, start_ch, start_v, _ = spans[0]
        by_verse = []
        for b, c, v, txt in spans:
            if not by_verse or by_verse[-1][0] != (b, c, v):
                by_verse.append(((b, c, v), [txt]))
            else:
                by_verse[-1][1].append(txt)

        verse_chunks = []
        for idx, ((b, c, v), parts) in enumerate(by_verse):
            joined = " ... ".join(parts)
            if idx == 0:
                verse_chunks.append(joined)
            else:
                verse_chunks.append("[v%d] %s" % (v, joined))

        option_a_rows.append(
            (cid, start_book, start_ch, start_v, " ".join(verse_chunks)))

    return name, option_a_rows, option_b_rows


def write_tsv(path, rows):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as f:
        writer = csv.writer(f, delimiter="\t", lineterminator="\n")
        writer.writerow(["ClauseID", "Book", "Chapter", "Verse",
                         "Translation"])
        for row in rows:
            writer.writerow(row)


def write_clause_file(path, rows):
    """Write the Option_A rows as a .clause sqlite file (atomic, idempotent),
    same schema as the AccordBible `clauses` dataset."""
    tmp = path + ".tmp"
    os.makedirs(os.path.dirname(path), exist_ok=True)
    if os.path.exists(tmp):
        os.remove(tmp)
    con = sqlite3.connect(tmp)
    con.execute(
        "CREATE TABLE clauses ("
        " ClauseID INTEGER NOT NULL,"
        " Book INTEGER NOT NULL,"
        " Chapter INTEGER NOT NULL,"
        " Verse INTEGER NOT NULL,"
        " Translation TEXT NOT NULL)")
    con.executemany("INSERT INTO clauses VALUES (?,?,?,?,?)", rows)
    con.execute(
        "CREATE INDEX idx_clauses_book_clause ON clauses (Book, ClauseID)")
    con.execute(
        "CREATE INDEX idx_clauses_bcv ON clauses (Book, Chapter, Verse)")
    con.commit()
    con.close()
    os.replace(tmp, path)


def main():
    parser = argparse.ArgumentParser(
        description="Generate clause-segmented TSV files for the "
                    "ABT-LXX translations.")
    parser.add_argument(
        "--morph-db", default=DEFAULT_MORPH_DB,
        help="Path to tagged_translationsLXX.sqlite")
    parser.add_argument(
        "--tagged-bibles-dir", default=DEFAULT_TAGGED_BIBLES_DIR,
        help="Directory containing the ABT-LXX*.bible files")
    parser.add_argument(
        "--out-dir", default=DEFAULT_OUT_DIR,
        help="Output directory for Option_A and Option_B")
    args = parser.parse_args()

    clause_map = load_word_to_clause(args.morph_db)
    bible_files = sorted(glob.glob(
        os.path.join(args.tagged_bibles_dir, "ABT-LXX*.bible")))
    print("WordID->ClauseID entries: %d; .bible files: %d"
          % (len(clause_map), len(bible_files)))
    for bf in bible_files:
        name, opt_a, opt_b = process_bible(bf, clause_map)
        write_tsv(os.path.join(args.out_dir, "Option_A", "%s.tsv" % name),
                  opt_a)
        write_tsv(os.path.join(args.out_dir, "Option_B", "%s.tsv" % name),
                  opt_b)
        write_clause_file(
            os.path.join(args.out_dir, "clauses", "%s.clause" % name), opt_a)
        print("  %s: Option_A=%d rows, Option_B=%d rows"
              % (name, len(opt_a), len(opt_b)))


if __name__ == "__main__":
    main()
