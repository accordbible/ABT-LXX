#!/usr/bin/env python3
"""Merge translated TC note bodies (strings only) with the en structure.
Usage: python3 -I merge_tc_strings.py <book> <strings.json>
strings.json = {"note": b, "notes": ["<p>...</p>", ...]} in the same order and
count as the en notes array. c/v/wid/id come ONLY from the en file.
"""
import json
import re
import sys

BASE = "/home/eliran/dev/LXX-Rahlfs-1935/25_ABT-LXX_enhancements/notes/G"

ALLOWED_RE = re.compile(r"<p>|</p>|<b>|</b>|<i>|</i>")


def check_body(body):
    if not isinstance(body, str):
        raise ValueError("note body is not a string")
    if not body.startswith("<p>") or not body.endswith("</p>"):
        raise ValueError("body must be a single <p>...</p>")
    if body.count("<p>") != 1 or body.count("</p>") != 1:
        raise ValueError("more than one <p>")
    inner = body[3:-4]
    inner = inner.replace("<b>", "").replace("</b>", "").replace("<i>", "").replace("</i>", "")
    if "<" in inner or ">" in inner:
        raise ValueError(f"disallowed markup in body: {inner[:200]!r}")
    if "hapax" in inner:
        raise ValueError("no Latin 'hapax' in TC")


def main():
    if len(sys.argv) != 3:
        print("usage: merge_tc_strings.py <book> <strings.json>")
        sys.exit(2)
    book = int(sys.argv[1])
    spath = sys.argv[2]
    with open(f"{BASE}/en/{book}.json", encoding="utf-8") as f:
        en = json.load(f)
    with open(spath, encoding="utf-8") as f:
        strings = json.load(f)
    if strings.get("note") != book:
        raise ValueError(f"strings note field {strings.get('note')} != {book}")
    bodies = strings["notes"]
    en_notes = en["notes"]
    if len(bodies) != len(en_notes):
        raise ValueError(f"len {len(bodies)} != en count {len(en_notes)}")
    for i, body in enumerate(bodies):
        try:
            check_body(body)
        except ValueError as e:
            raise ValueError(f"note index {i} (c={en_notes[i]['c']},v={en_notes[i]['v']}): {e}") from e
    out = {"book": book, "notes": []}
    for en_note, body in zip(en_notes, bodies):
        out["notes"].append({
            "c": en_note["c"],
            "v": en_note["v"],
            "wid": en_note["wid"],
            "id": en_note["id"],
            "note": body,
        })
    with open(f"{BASE}/tc/{book}.json", "w", encoding="utf-8") as f:
        json.dump(out, f, ensure_ascii=False, indent=2)
    print(f"book {book}: wrote {len(out['notes'])} notes to tc/{book}.json")


if __name__ == "__main__":
    main()
