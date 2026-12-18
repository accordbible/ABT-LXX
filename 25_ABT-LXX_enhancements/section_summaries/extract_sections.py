#!/usr/bin/env python3
"""Extract editorial-heading sections from morphologyLXX.sqlite into per-book JSON.

A section starts at the verse carrying a non-empty HeadingEN_refined and ends at
the verse of the last word row before the next heading in the same book AND the
same edition (morphology.Source: 'main' or 'alternate').

Output: sections/<book>.json with:
  {book, book_name, book_code, sections: [{wid, src, b, c, v1, v2, heading, text}]}
The heading row's WordID (`wid`) is the stable key used by the builder.
"""
import json
import sqlite3

MORPH_DB = "/home/eliran/dev/LXX-Rahlfs-1935/21_new_lxx_updates/morphologyLXX.sqlite"
OUT_DIR = "/home/eliran/dev/LXX-Rahlfs-1935/25_ABT-LXX_enhancements/section_summaries/sections"


def main():
    con = sqlite3.connect(f"file:{MORPH_DB}?mode=ro", uri=True)

    names = {}
    for b, n, code in con.execute(
        "SELECT DISTINCT Book, BookName, BookCode FROM morphology"
    ):
        names[b] = (n or "", code or "")

    # (source, book, chapter, verse) keys in document order within each
    # (book, source) stream, with the words of each verse joined in RowID order.
    streams = {}      # (b, src) -> {"order": [ (c, v), ...], "text": { (c,v): [words] }}
    heading_rows = [row[:6] for row in con.execute(
        "SELECT Source, Book, Chapter, Verse, WordID, HeadingEN_refined "
        "FROM morphology WHERE HeadingEN_refined != '' ORDER BY Book, RowID"
    ).fetchall()]
    # TC headings live on adjacent word rows, not on the EN heading rows; pair
    # them positionally within each (Book, Source) stream and sanity-check the
    # verse numbers.
    tc_rows = [row for row in con.execute(
        "SELECT Source, Book, Chapter, Verse, HeadingTC "
        "FROM morphology WHERE HeadingTC != '' ORDER BY Book, RowID"
    ).fetchall()]
    tc_by_stream = {}
    for src, b, c, v, htc in tc_rows:
        tc_by_stream.setdefault((b, src), []).append((c, v, htc))
    merged = []
    i = 0
    while i < len(heading_rows):
        src, b, c, v, wid, heading = heading_rows[i]
        # consume all consecutive heading rows of this (book, src) stream
        j = i
        stream_pairs = tc_by_stream.get((b, src), [])
        pos = len([1 for r in merged if r[0] == b and r[1] == src])
        while j < len(heading_rows) and heading_rows[j][0] == src and heading_rows[j][1] == b:
            k = pos + (j - i)  # index within this stream's heading list
            htc = stream_pairs[k][2] if k < len(stream_pairs) else None
            merged.append((src, b, heading_rows[j][2], heading_rows[j][3],
                           heading_rows[j][4], heading_rows[j][5], htc))
            if htc is None:
                print(f"WARNING: no TC heading for book {b} {src} "
                      f"{heading_rows[j][2]}:{heading_rows[j][3]} "
                      f"{heading_rows[j][5]!r}")
            j += 1
        i = j
    heading_rows = merged
    word_rows = con.execute(
        "SELECT Source, Book, Chapter, Verse, RefinedTranslation "
        "FROM morphology ORDER BY Book, RowID"
    ).fetchall()

    for src, b, c, v, txt in word_rows:
        key = (b, src)
        st = streams.setdefault(key, {"order": [], "text": {}})
        vkey = (c, v)
        if vkey not in st["text"]:
            st["text"][vkey] = []
            st["order"].append(vkey)
        t = (txt or "").strip()
        if t:
            st["text"][vkey].append(t)

    sections_by_book = {}
    for i, (src, b, c, v, wid, heading, heading_tc) in enumerate(heading_rows):
        st = streams[(b, src)]
        # section end verse: verse immediately before the next heading's verse
        # within the same (book, source) stream; the last heading of a stream
        # runs to the stream's last verse.
        end_key = None
        if i + 1 < len(heading_rows):
            n_src, nb, nc, nv = (heading_rows[i + 1][0], heading_rows[i + 1][1],
                                 heading_rows[i + 1][2], heading_rows[i + 1][3])
            if (n_src, nb) == (src, b):
                # walk stream order to the verse just before (nc, nv)
                order = st["order"]
                for j in range(len(order) - 1, -1, -1):
                    if order[j] == (nc, nv):
                        if j > 0:
                            end_key = order[j - 1]
                        break
        if end_key is None:
            end_key = st["order"][-1]

        start_i = st["order"].index((c, v))
        end_i = st["order"].index(end_key)
        if end_i < start_i:  # next heading inside the same verse
            end_i = start_i

        sect = {
            "wid": int(wid),
            "src": src,
            "b": int(b),
            "c": int(c),
            "v1": int(v),
            "v2": int(end_key[1]),
            "heading": heading,
            "heading_tc": heading_tc if heading_tc is not None else "",
        }
        text_parts = []
        for vkey in st["order"][start_i:end_i + 1]:
            line = " ".join(st["text"][vkey]).strip()
            if line:
                text_parts.append(f"{vkey[0]}:{vkey[1]} {line}")
        sect["text"] = "\n".join(text_parts)
        sections_by_book.setdefault(b, []).append(sect)

    for b, sections in sections_by_book.items():
        name, code = names.get(b, ("", ""))
        payload = {"book": int(b), "book_name": name, "book_code": code,
                   "sections": sections}
        path = f"{OUT_DIR}/{b}.json"
        with open(path, "w", encoding="utf-8") as f:
            json.dump(payload, f, ensure_ascii=False, indent=1)
        n_main = sum(1 for s in sections if s["src"] == "main")
        n_alt = sum(1 for s in sections if s["src"] == "alternate")
        print(f"{b:>4}  {name:<28}  main={n_main:>3}  alt={n_alt:>3}  total={len(sections):>4}")

    total = sum(len(s) for s in sections_by_book.values())
    print(f"TOTAL: {total} sections across {len(sections_by_book)} books")


if __name__ == "__main__":
    main()
