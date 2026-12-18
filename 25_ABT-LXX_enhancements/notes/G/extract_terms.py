#!/usr/bin/env python3
"""G (Greek study / lexical) work-list extractor.

From morphologyLXX.sqlite (books 1-39, main stream):
  - lemma frequency table,
  - hapax-like terms (<=30 occurrences) with per-occurrence verse refs,
  - the fixed core translation-technique list,
  - Hebrew-correspondence summary per lemma from word_mapping hebrew_to_greek
    (top MT lexemes mapping to each Greek lemma, with confidence).

Output G/worklist.json: {"freq": {...}, "rare": [...{"b","c","v","lemma"}...],
                         "core": [...]}.
"""
import collections
import json
import os
import sqlite3
import unicodedata

LXXDB = "/home/eliran/dev/LXX-Rahlfs-1935/21_new_lxx_updates/morphologyLXX.sqlite"
WM = "/home/eliran/dev/LXX-Rahlfs-1935/21_new_lxx_updates/word_mapping"
OUT = os.path.dirname(os.path.abspath(__file__))

CORE = """κύριος θεός ἄγγελος πνεῦμα ψυχή σάρκα σάρξ σπλάγχνον ἱλασμός ίλασμός ἱλαστήριον
ἐξιλάσκομαι δόξα δοξάζω ὑπόδειγμα κίνησις σαββατοκοινωνία Σαβαώθ παντοκράτωρ
ἐκκλησία ἐπίσκοπος διάβολος πειράζω ἐπιθυμία φθόνος καύχημα λιθόστρωτος μάννα
ἐξομολογέω προσκυνέω γίνομαι γνώσις φρονίμος μωρός σοφός σοφία σωτήρ σωτηρία
ἐλευθερία δίκαιος δικαιοσύνη ἀδικία ἀγάπη ἀγαπάω ἔλεος ἐλεέω χάρις χαρά μεράκι
περισσεία ἁμαρτία ἀνομα ἀνομός θεοσέβεια θεοσέβης""".split()


def main():
    con = sqlite3.connect(f"file:{LXXDB}?mode=ro", uri=True)
    freq = collections.Counter()
    occur = collections.defaultdict(list)
    for b, c, v, wid, lem in con.execute(
            "SELECT Book, Chapter, Verse, WordID, Lexeme FROM morphology "
            "WHERE Book <= 39 AND Source='main'"):
        lam = (lem or "").strip()
        if not lam:
            continue
        freq[lam] += 1
        occur[lam].append((int(b), int(c), int(v), int(wid)))
    rare = {lem: occ[:8] for lem, occ in occur.items() if 1 <= freq[lem] <= 30}
    print(f"lemmas: {len(freq)}, rare (<=30x): {len(rare)}")
    # Hebrew correspondences
    hm = sqlite3.connect(f"file:{WM}/hebrew_to_greek.sqlite?mode=ro", uri=True)
    hcnt = {}
    for hw, gw, conf in hm.execute(
            "SELECT HebrewWord, GreekWord, Conf FROM mapping WHERE Conf>=69"):
        gw2 = (gw or "").strip()
        if gw2:
            if gw2 not in hcnt:
                hcnt[gw2] = collections.Counter()
            hcnt[gw2][hw] += 1
    core_info = {}
    for lem in CORE:
        if lem in freq:
            core_info[lem] = {"n": freq[lem]}
    json.dump({"freq": dict(freq.most_common(4000)),
               "rare": {k: v for k, v in rare.items()},
               "core": core_info,
               "heb_for_greek": {k: v.most_common(3) for k, v in sorted(hcnt.items(), key=lambda kv: -sum(kv[1].values()))[:1200]}},
              open(f"{OUT}/worklist.json", "w"), ensure_ascii=False)
    print("core lemmas present:", len(core_info))


if __name__ == "__main__":
    main()
