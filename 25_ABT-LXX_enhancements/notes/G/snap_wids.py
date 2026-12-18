#!/usr/bin/env python3
"""Snap G note word anchors that the .bible build dropped to the nearest
present neighbor WordID within the same verse; -a editions only checked for
dual-text books (6,7,27,73,75,88)."""
import json
import sqlite3

BASE = "/home/eliran/dev/LXX-Rahlfs-1935/25_ABT-LXX_enhancements/"
DUAL = {6, 7, 27, 73, 75, 88}
MAIN_EDITIONS = ["ABT-LXX", "ABT-LXX-TC", "ABT-LXX-SC"]
ALT_EDITIONS = ["ABT-LXX-a", "ABT-LXX-TC-a", "ABT-LXX-SC-a"]
LXXDB = "/home/eliran/dev/LXX-Rahlfs-1935/21_new_lxx_updates/morphologyLXX.sqlite"

mor = {}
con = sqlite3.connect(f"file:{LXXDB}?mode=ro", uri=True)
for b, c, v, wid in con.execute(
    "SELECT Book, Chapter, Verse, WordID FROM morphology WHERE Source='main'"):
    mor[(b, c, wid)] = v

chap = {}
for ed in MAIN_EDITIONS + ALT_EDITIONS:
    con = sqlite3.connect(f"file:{BASE}{ed}.bible?mode=ro", uri=True)
    chap[ed] = {(r[0], r[1]): r[2] for r in con.execute("SELECT Book, Chapter, Scripture FROM Bible")}


def snap(wid, b, c, v, misses):
    for delta in (0, 1, -1, 2, -2, 3, -3, 4, -4, 5, -5, 8, -8, 12, -12):
        cand = wid + delta
        if (b, c, cand) not in mor or mor[(b, c, cand)] != v:
            continue
        if all(f'wl{cand}"' in chap[ed][b, c] for ed in misses):
            return cand
    return None


report, fails = [], 0
for stage in ("en", "tc"):
    for b in range(1, 40):
        path = f"G/{stage}/{b}.json"
        d = json.load(open(path))
        changed = 0
        for n in d["notes"]:
            wid, c, v = n["wid"], n["c"], n["v"]
            eds = MAIN_EDITIONS  # G notes are stream=main; -a editions carry alternate ids
            misses = [ed for ed in eds if (b, c) in chap[ed]
                      and f'wl{wid}"' not in chap[ed][b, c]]
            if not misses:
                continue
            rep = snap(wid, b, c, v, misses)
            if rep:
                report.append((stage, b, c, v, wid, rep))
                n["wid"] = rep
                changed += 1
            else:
                fails += 1
                report.append((stage, b, c, v, wid, "FAIL"))
        if changed:
            json.dump(d, open(path, "w"), ensure_ascii=False, indent=1)

print(f"snapped: {sum(1 for r in report if r[5] != 'FAIL')}  fails: {fails}")
for r in report:
    print(r)
