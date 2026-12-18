#!/usr/bin/env python3
"""F (versification) work-list extractor.

Reads stage1b_verse_pairs{,_alternate}.sqlite verse_links and classifies every
non-identity LXX<->MT mapping into:

  chapter_shift   sustained chapter-offset blocks (true F-note ranges)
  chapter_start   single-chapter +N/-N at a chapter start (inserts in LXX,
                  e.g. LXX Jonah 2:1 = MT 1:17)
  verse_spill     one-verse off-by-one at chapter/chapter boundaries caused by
                  content spill (-> NOT F; logged to F/spill_pairs.json for D)
  same_ref_diff   same-numbering but text differs (-> NOT F; D territory)
  mt_only / greek_only  verse missing on one side

Only chapter_shift / chapter_start reach F/worklist.json; everything else is
counted per book so the authorer can add book-level arrangement notes where a
pattern justifies one (Esther additions, Daniel arrangement, Jeremiah length).

Output: F/worklist.json  {"books": {book: {"blocks": [...], "counts": {...}}}}
        F/spill_pairs.json
"""
import json
import os
import sqlite3
import collections

WM = "/home/eliran/dev/LXX-Rahlfs-1935/21_new_lxx_updates/word_mapping"
OUT = os.path.dirname(os.path.abspath(__file__))


def load_pairs(db_path, stream):
    db = sqlite3.connect(f"file:{db_path}?mode=ro", uri=True)
    pairs = []
    for href, grref, link in db.execute(
            "SELECT HeRef, GrRef, Link FROM verse_links WHERE Link != 'identity'"):
        pairs.append((href, grref, link))
    db.close()
    return pairs


def ref3(r):
    b, c, v = r.split(":")
    return int(b), int(c), int(v)


def blocks_for_book(pairs, bnum, greek_chapters, mt_chapters):
    """Cluster exception pairs of one book into numbering blocks."""
    # LXX chapter -> {MT chapter: count} from exception links
    gc2m = collections.defaultdict(collections.Counter)
    spill, same_ref = [], []
    for href, grref, link in pairs:
        hb, hc, hv = ref3(href)
        gb, gc, gv = ref3(grref)
        if grref and hb == gb and hc == gc:
            same_ref.append((href, grref))
            continue
        if not grref:
            continue
        gc2m[gc][hc] += 1
    # classify each LXX chapter by its dominant MT chapter offset
    off = {}  # gc -> dominant hc - gc
    for gc, ctr in sorted(gc2m.items()):
        (hc, _n) = ctr.most_common(1)[0]
        off[gc] = hc - gc
    # contiguous runs of same non-zero offset
    runs = []
    for gc in sorted(off):
        d = off[gc]
        if runs and runs[-1]["d"] == d and gc == runs[-1]["end_gc"] + 1:
            runs[-1]["end_gc"] = gc
            runs[-1]["chapters"].append(gc)
        else:
            runs.append({"d": d, "start_gc": gc, "end_gc": gc, "chapters": [gc]})
    blocks = []
    for r in runs:
        d = r["d"]
        nchapters = len(r["chapters"])
        kind = "chapter_shift" if nchapters >= 2 else "chapter_start"
        first_gc = r["chapters"][0]
        # first LXX verse of the run + its MT counterpart
        first_h = None
        for href, grref, _ in pairs:
            gb, gc, gv = ref3(grref) if grref else (None, None, None)
            if gb == bnum and gc == first_gc:
                hb, hc, hv = ref3(href)
                if first_h is None or (hc, hv) < first_h:
                    first_h = (hc, hv, href, grref)
        blocks.append({
            "kind": kind, "d": d, "gc": r["chapters"], "n": nchapters,
            "first_lxx": grref if first_h else None,
            "first_mt": first_h[2] if first_h else None,
        })
    return blocks, spill, same_ref


def main():
    result = {}
    spills = {}
    all_same = collections.Counter()
    for stream, dbn in (("main", f"{WM}/stage1b_verse_pairs.sqlite"),
                        ("alternate", f"{WM}/stage1b_verse_pairs_alternate.sqlite")):
        pairs = load_pairs(dbn, stream)
        bybook = collections.defaultdict(list)
        mt_only = collections.Counter()
        greek_only = collections.Counter()
        for href, grref, link in pairs:
            if not href:
                greek_only[0] += 1
                continue
            b = int(href.split(":")[0])
            if link == "nothing" or not grref:
                if link == "nothing":
                    mt_only[b] += 1
                continue
            bybook[b].append((href, grref, link))
            if not grref:
                greek_only[b] += 1
        for b in sorted(bybook):
            blocks, spill, same = blocks_for_book(bybook[b], b, None, None)
            counts = {
                "exception": len(bybook[b]),
                "same_ref_diff": len(same),
                "spill": len(bybook[b]) - len(same),
                "mt_only": mt_only[b],
            }
            all_same[b] += len(same)
            result.setdefault(str(b), {"counts": {}, "blocks": {}})
            result[str(b)]["counts"][stream] = counts
            for blk in blocks:
                result[str(b)]["blocks"].setdefault(stream, []).append(blk)
            spills[b] = {
                "same_ref": same[:200],
                "note": f"{len(same)} same-numbering pairs (D territory)",
            }
    with open(f"{OUT}/worklist.json", "w", encoding="utf-8") as f:
        json.dump(result, f, ensure_ascii=False, indent=1)
    with open(f"{OUT}/spill_pairs.json", "w", encoding="utf-8") as f:
        json.dump({str(k): v["same_ref"] for k, v in spills.items()},
                  f, ensure_ascii=False)
    # readable survey
    print(f"{'bk':>3} {'stream':<10} {'shifts':>6}  example block")
    for b in sorted(result, key=int):
        d = result[b]
        for stream in ("main", "alternate"):
            blocks = d["blocks"].get(stream, [])
            shifts = [x for x in blocks if x["kind"] == "chapter_shift"]
            starts = [x for x in blocks if x["kind"] == "chapter_start"]
            if not blocks:
                continue
            ex = f"LXX{shifts[0]['first_lxx']}<-MT{shifts[0]['first_mt']} d={shifts[0]['d']}" if shifts else f"{len(starts)} start-blocks"
            print(f"{b:>3} {stream:<10} {len(shifts):>6}  {ex}")


if __name__ == "__main__":
    main()
