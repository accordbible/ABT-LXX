#!/usr/bin/env python3
"""D (LXX-MT difference) work-list extractor.

Ranks verses where the Greek reading departs substantively from the Hebrew:
  - verse_links Sim below 1.0 (stage1b similarity),
  - Greek-only (G-side) and Hebrew-only (H-side) alignment gaps per verse,
  - low-Score alignment pairs.

Output D/worklist.json: {book: [{"verse", "sim", "g_gap", "h_gap", "pairs",
"score_lo", "score"}...]} sorted by score, thresholded.
"""
import collections
import json
import os
import sqlite3

WM = "/home/eliran/dev/LXX-Rahlfs-1935/21_new_lxx_updates/word_mapping"
OUT = os.path.dirname(os.path.abspath(__file__))


def main():
    s1 = sqlite3.connect(f"file:{WM}/stage1b_verse_pairs.sqlite?mode=ro", uri=True)
    s2 = sqlite3.connect(f"file:{WM}/stage2_alignments.sqlite?mode=ro", uri=True)
    sim = {}
    for h, g, s in s1.execute("SELECT HeRef, GrRef, Sim FROM verse_links"):
        if g and g in sim:
            continue  # keep the first (identity/strongest) mapping
        sim[g] = float(s) if s is not None else None
    gref_of = {}
    for (grpid,) in s1.execute("SELECT GroupId FROM groups"):
        gref_of[str(grpid)] = str(grpid)
    ev = collections.defaultdict(lambda: {"g_gap": 0, "h_gap": 0, "pairs": 0,
                                          "score_lo": 0})
    for side, grpid in s2.execute("SELECT Side, GroupId FROM gaps"):
        gv = gref_of.get(str(grpid))
        if gv:
            ev[gv]["g_gap" if side == "G" else "h_gap"] += 1
    for grpid, score in s2.execute("SELECT GroupId, Score FROM pairs"):
        gv = gref_of.get(str(grpid))
        if gv:
            ev[gv]["pairs"] += 1
            if isinstance(score, (int, float)) and score < 40:
                ev[gv]["score_lo"] += 1
    result = {}
    for gv, d in ev.items():
        b, c, v = gv.split(":")
        d["verse"] = gv
        d["sim"] = sim.get(gv)
        sc = 0.0
        if d["sim"] is not None:
            sc += max(0.0, 1.0 - d["sim"]) * 80
        sc += min(d["g_gap"], 25) * 1.2 + min(d["h_gap"], 25) * 1.0
        if d["pairs"]:
            sc += min(d["score_lo"], 25) * 0.4
        d["score"] = round(sc, 2)
        result.setdefault(int(b), []).append(d)
    n = 0
    for b in result:
        result[b].sort(key=lambda x: -x["score"])
        result[b] = [x for x in result[b] if x["score"] >= 15]
        n += len(result[b])
    json.dump(result, open(f"{OUT}/worklist.json", "w"), ensure_ascii=False, indent=1)
    print(f"candidate verses with evidence: {n} across {len(result)} books")
    for b in sorted(result):
        print(f"  book {b}: {len(result[b])}")


if __name__ == "__main__":
    main()
