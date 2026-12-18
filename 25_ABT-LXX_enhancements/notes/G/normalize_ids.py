#!/usr/bin/env python3
"""Normalize G note ids: ids must be unique per (c, v).

Multiple notes in the SAME verse (several anchor terms per verse) get
G1, G2, ... in file order. Verses with a single note keep G1.
Run after EN authoring and again after TC translation; report only, no
content changes.
"""
import json
import sys
from collections import Counter

DIR = "/home/eliran/dev/LXX-Rahlfs-1935/25_ABT-LXX_enhancements/notes/G"


def fix(stage, write=True):
    total = changed = 0
    for b in range(1, 40):
        path = f"{DIR}/{stage}/{b}.json"
        try:
            d = json.load(open(path))
        except FileNotFoundError:
            continue
        ch = 0
        for v in d["notes"]:
            total += 1
        # per (c,v) renumber in order
        seen = Counter()
        for v in d["notes"]:
            n = seen[(v["c"], v["v"])] + 1
            seen[(v["c"], v["v"])] = n
            want = f"G{n}"
            if v["id"] != want:
                v["id"] = want
                ch += 1
        if ch and write:
            json.dump(d, open(path, "w"), ensure_ascii=False, indent=1)
        changed += ch
    # verify no residual dupes
    dup = 0
    for b in range(1, 40):
        try:
            d = json.load(open(f"{DIR}/{stage}/{b}.json"))
        except FileNotFoundError:
            continue
        seen = Counter()
        for v in d["notes"]:
            seen[(v["c"], v["v"], v["id"])] += 1
        dup += sum(1 for k, c in seen.items() if c > 1)
    print(f"[{stage}] notes={total} renames={changed} residual_dupes={dup}")


if __name__ == "__main__":
    write = "--check" not in sys.argv
    fix("en", write)
    fix("tc", write)
