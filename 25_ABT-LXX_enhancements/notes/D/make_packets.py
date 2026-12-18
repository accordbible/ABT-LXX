#!/usr/bin/env python3
"""Build D (LXX-MT difference) per-book authoring packets.

Per book: top verses by extractor score (cap 40), with:
  - Greek LXX verse text (Marvel main),
  - Hebrew MT verse text + its HeRef (word_mapping verse_links),
  - gap evidence (g_gap/h_gap counts).

Also a whole-book/section famous list is injected separately in the authoring
prompt (Jer length, Esther openings, Deut 32:43, Job 41, etc.).
"""
import collections
import json
import os
import sqlite3

WM = "/home/eliran/dev/LXX-Rahlfs-1935/21_new_lxx_updates/word_mapping"
OUT = os.path.dirname(os.path.abspath(__file__))
LXXDB = "/home/eliran/dev/LXX-Rahlfs-1935/21_new_lxx_updates/morphologyLXX.sqlite"
HEBDB = "/home/eliran/dev/LXX-Rahlfs-1935/21_new_lxx_updates/morphology.sqlite"
CAP = 80


def main():
    wl = json.load(open(f"{OUT}/worklist.json"))
    s1 = sqlite3.connect(f"file:{WM}/stage1b_verse_pairs.sqlite?mode=ro", uri=True)
    mt_of = {}
    for h, g in s1.execute("SELECT HeRef, GrRef FROM verse_links WHERE GrRef!='' AND HeRef!=''"):
        mt_of.setdefault(g, h)
    sim = {}
    for h, g, s in s1.execute("SELECT HeRef, GrRef, Sim FROM verse_links"):
        sim.setdefault(g, s)
    lxx = sqlite3.connect(f"file:{LXXDB}?mode=ro", uri=True)
    heb = sqlite3.connect(f"file:{HEBDB}?mode=ro", uri=True)

    def lxtext(b, c, v):
        rows = lxx.execute("SELECT Word FROM morphology WHERE Book=? AND Chapter=? "
                           "AND Verse=? AND Source='main' ORDER BY WordID", (b, c, v)).fetchall()
        return " ".join(r[0] for r in rows)

    def htext(b, c, v):
        rows = heb.execute("SELECT Word FROM morphology WHERE Book=? AND Chapter=? "
                           "AND Verse=? ORDER BY WordID", (b, c, v)).fetchall()
        return " ".join(r[0] for r in rows)

    os.makedirs(f"{OUT}/auth", exist_ok=True)
    counts = {}
    for b, verses in sorted((int(k), v) for k, v in wl.items()):
        items = []
        for rec in verses[:CAP]:
            gv = rec["verse"]
            bb, c, v = gv.split(":")
            h = mt_of.get(gv, "")
            hb, hc, hv = h.split(":") if h else ("", "", "")
            items.append({
                "verse": gv, "mt": h or None, "sim": rec["sim"],
                "g_gap": rec["g_gap"], "h_gap": rec["h_gap"],
                "text": lxtext(int(bb), int(c), int(v)),
                "mt_text": htext(int(hb) if hb else 0, int(hc) if hc else 0,
                                 int(hv) if hv else 0) if h else None})
        counts[b] = len(items)
        json.dump({"book": b, "verses": items},
                  open(f"{OUT}/auth/{b}.json", "w"), ensure_ascii=False, indent=1)
    print("books:", len(counts), "verses total:", sum(counts.values()))


if __name__ == "__main__":
    main()
