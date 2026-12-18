#!/usr/bin/env python3
import html, json, re, sys
from collections import Counter

BASE = "/home/eliran/dev/LXX-Rahlfs-1935/25_ABT-LXX_enhancements/notes/G"
FRAGS = {
    1: ["notes1_a.py", "notes1_b.py", "notes1_c.py", "notes1_d.py"],
    2: ["notes2_a.py", "notes2_b.py", "notes2_c.py"],
}
ALLOWED = re.compile(r"^(<p>.*</p>)$")
TAG_RE = re.compile(r"</?([a-zA-Z]+)[ >/]")


def strip_tags(s):
    return re.sub(r"</?[a-zA-Z]+>", "", s)


def load_note_dicts(book):
    ns = {}
    for fn in FRAGS[book]:
        scope = {}
        code = open(f"{BASE}/en/{fn}", encoding="utf-8").read()
        exec(compile(code, fn, "exec"), scope)
        for k, v in scope["NOTES"].items():
            if k in ns:
                print(f"ERROR book{book}: duplicate wid in fragments: {k}")
                sys.exit(1)
            ns[k] = v
    return ns


def process(book):
    auth = json.load(open(f"{BASE}/auth/{book}.json", encoding="utf-8"))
    terms = auth["terms"]
    by_wid = {t["wid"]: t for t in terms}
    nd = load_note_dicts(book)

    notes, skips, errors, warns = [], [], [], []
    used_verses = {}
    for wid, raw in sorted(nd.items()):
        if wid not in by_wid:
            errors.append(f"wid {wid} not in packet")
            continue
        t = by_wid[wid]
        note = html.unescape(raw).strip()
        # structural checks
        if not ALLOWED.match(note):
            errors.append(f"wid {wid}: not a single <p>...</p>")
        for m in TAG_RE.finditer(note):
            if m.group(1) not in ("p", "b", "i"):
                errors.append(f"wid {wid}: bad tag <{m.group(1)}>")
        # fix stray non-p tag usage
        if "υἱοὶ" not in note and re.search(r"[Ͱ-Ͽα-ω][a-z]{1,4}[Ͱ-Ͽα-ω]", strip_tags(note)):
            m = re.search(r"[Ͱ-Ͽα-ω][a-z]{1,4}[Ͱ-Ͽα-ω]", strip_tags(note))
            errors.append(f"wid {wid}: ASCII letters inside Greek: {m.group(0)!r}")
        if re.search(r"ἰ?ί?υ?ὸ?ς|ίυοὶ|no &mdash;|hapax\?", note):
            if re.search(r"ίυοὶ|no &mdash;|hapax\?", note):
                errors.append(f"wid {wid}: drafting artifact remains: {note[:80]!r}")
        if "\t" in note or "\n" in note:
            errors.append(f"wid {wid}: newline/tab in note body")
        # verse uniqueness
        key = (t["c"], t["v"])
        if key in used_verses:
            skips.append((t, f"duplicate verse {t['c']}:{t['v']} — covered by note on wid {used_verses[key]}"))
            continue
        used_verses[key] = wid
        note = note.replace("ίυοὶ", "υἱοὶ")
        notes.append({
            "c": int(t["c"]), "v": int(t["v"]), "wid": int(t["wid"]),
            "id": "G1", "note": note,
        })
        words = len(strip_tags(note).split())
        if not (25 <= words <= 85):
            warns.append(f"wid {wid}: word count {words}")
        if t["c"] != t["c"] or t["v"] is None:
            pass

    # terms skipped (no note at all)
    noted = {n["wid"] for n in notes}
    for t in terms:
        if t["wid"] not in noted and t["wid"] in nd:
            pass  # handled above as skip
        if t["wid"] not in noted:
            skips.append((t, "no note assigned — covered in passing in the same verse's note" if (t["c"], t["v"]) in used_verses else "UNCOVERED"))

    out = {"book": book, "notes": notes}
    with open(f"{BASE}/en/{book}.json", "w", encoding="utf-8") as fh:
        json.dump(out, fh, ensure_ascii=False, indent=1)
    print(f"== book {book}: {len(notes)} notes, {len(skips)} skipped terms, {len(errors)} errors ==")
    for e in errors:
        print("ERROR:", e)
    for w in warns:
        print("WARN:", w)
    print("uncovered:", [ (t['wid'], t['lemma'], f"{t['c']}:{t['v']}") for t,_ in skips if "UNCOVERED" in _ ])
    return notes, skips, errors


r1 = process(1)
r2 = process(2)
open(f"{BASE}/en/skip_report.txt", "w", encoding="utf-8").write(
    "book1 skips: %d\nbook2 skips: %d\n" % (len(r1[1]), len(r2[1]))
)
print("written en/1.json en/2.json")
