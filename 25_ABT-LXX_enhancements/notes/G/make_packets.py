#!/usr/bin/env python3
"""Build G (Greek study) per-book authoring packets.

From G/worklist.json (term frequencies + occurrences) + morphology verse text:
  - every lemma occurring <=3x, anchored at its FIRST occurrence (wid, verse,
    full verse text), plus all its occurrence verses listed;
  - curated CORE terms (properly accented from the DB) with up to 3 anchor
    verses each;
  - Hebrew correspondences from word_mapping where available.

Output auth/<book>.json: {"book": N, "terms": [{"lemma", "n", "wid", "c", "v",
"text", "occurs": [...], "heb": "..."}]}
"""
import collections
import json
import os
import sqlite3

LXXDB = "/home/eliran/dev/LXX-Rahlfs-1935/21_new_lxx_updates/morphologyLXX.sqlite"
WM = "/home/eliran/dev/LXX-Rahlfs-1935/21_new_lxx_updates/word_mapping"
OUT = os.path.dirname(os.path.abspath(__file__))
MAX_PER_BOOK = 170

# curated translation-technique terms (exact DB lemma spellings verified at
# build time; missing ones are skipped silently)
CORE = ["θεός", "κύριος", "ἄγγελος", "πνεῦμα", "ψυχή", "σάρξ", "δόξα", "δοξάζω",
        "Σαβαώθ", "παντοκράτωρ", "ἐξιλάσκομαι", "ἱλασμός", "διαβολος", "διάβολος",
        "ἐκκλησία", "γίνομαι", "σοφία", "σωτήρ", "σωτηρία", "δικαιοσύνη", "ἔλεος",
        "ἀλήθεια", "λατρεύω", "θεοσέβεια", "ὑπόδειγμα", "κίνησις", "θεοσοβέω",
        "ἐξομολογέω", "προσκυνέω"]


def main():
    wl = json.load(open(f"{OUT}/worklist.json"))
    # find occurrence lists: the extractor only stored first 8 for rare; we
    # need full occurrence wids — recompute from DB for reliability
    con = sqlite3.connect(f"file:{LXXDB}?mode=ro", uri=True)
    occur = collections.defaultdict(list)
    book_of = {}
    for b, c, v, wid, lem in con.execute(
            "SELECT Book, Chapter, Verse, WordID, Lexeme FROM morphology "
            "WHERE Book <= 39 AND Source='main'"):
        lam = (lem or "").strip()
        if lam:
            occur[lam].append((int(b), int(c), int(v), int(wid)))
            book_of.setdefault((int(b), int(c), int(v)), [])
    vtexts = {}
    # verse texts per book
    def vtext(b, c, v):
        key = (b, c, v)
        if key not in vtexts:
            rows = con.execute("SELECT Word FROM morphology WHERE Book=? AND "
                               "Chapter=? AND Verse=? AND Source='main' ORDER BY WordID",
                               (b, c, v)).fetchall()
            vtexts[key] = " ".join(r[0] for r in rows)
        return vtexts[key]
    freq = {}
    for lam, occ in occur.items():
        freq[lam] = len(occ)
    heb = {}
    if os.path.exists(f"{OUT}/worklist.json"):
        heb = wl.get("heb_for_greek", {})
    heb_g = {}
    hm = sqlite3.connect(f"file:{WM}/hebrew_to_greek.sqlite?mode=ro", uri=True)
    for hw, gw, conf in hm.execute("SELECT HebrewWord, GreekWord, Conf FROM mapping WHERE Conf>=72"):
        gw2 = (gw or "").strip()
        if gw2:
            heb_g.setdefault(gw2, collections.Counter())[hw] += 1
    hm.close()
    hmap = {k: v.most_common(2) for k, v in heb_g.items()}
    sel = {}
    for b in range(1, 40):
        terms = []
        lem_book = collections.defaultdict(list)
        for lam, occ in occur.items():
            for (bb, c, v, wid) in occ:
                if bb == b:
                    lem_book[lam].append((c, v, wid))
        for lam, occs in lem_book.items():
            n = freq[lam]
            if n <= 3:
                (c, v, wid) = (occs[0][0], occs[0][1], occs[0][2])
                terms.append({"lemma": lam, "n": n, "wid": wid, "c": c, "v": v,
                              "text": vtext(b, c, v),
                              "occurs": [f"{c}:{x[0]}" for x in occs],
                              "heb": hmap.get(lam, "") or None})
        for lam in CORE:
            occs = [o for o in occur.get(lam, []) if o[0] == b]
            if not occs:
                continue
            use = occs if len(occs) <= 3 else occs[:: len(occs) // 3][:3]
            for (c, v, wid) in [(x[1], x[2], x[3]) for x in use]:
                terms.append({"lemma": lam, "n": freq[lam], "wid": wid, "c": c,
                              "v": v, "text": vtext(b, c, v), "core": True,
                              "occurs": None, "heb": hmap.get(lam, "") or None})
        # per-book cap keeps the largest anchors first? keep insertion order but
        # ensure rare terms first, then core anchors
        sel[b] = terms[:MAX_PER_BOOK]
    total = sum(len(x) for x in sel.values())
    os.makedirs(f"{OUT}/auth", exist_ok=True)
    for b, terms in sel.items():
        json.dump({"book": b, "terms": terms},
                  open(f"{OUT}/auth/{b}.json", "w"), ensure_ascii=False, indent=1)
    print("terms total:", total, "per book:", {b: len(t) for b, t in sorted(sel.items())[:8]}, "...")


if __name__ == "__main__":
    main()
