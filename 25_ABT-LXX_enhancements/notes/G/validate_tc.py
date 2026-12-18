#!/usr/bin/env python3
"""Validate tc G-notes against en for books 14-33 (or listed args)."""
import json
import re
import sys
import unicodedata

BASE = "/home/eliran/dev/LXX-Rahlfs-1935/25_ABT-LXX_enhancements/notes/G"


def cjk(ch):
    return unicodedata.category(ch).startswith(("Lo", "So")) or "一" <= ch <= "鿿" or \
        "㐀" <= ch <= "䶿" or "぀" <= ch <= "㆏" or "가" <= ch <= "힯"


def word_count(text):
    # CJK chars each count as one word; contiguous non-space non-CJK runs count as one
    inner = text[3:-4]
    inner = inner.replace("<b>", "").replace("</b>", "").replace("<i>", "").replace("</i>", "")
    n = 0
    run = False
    for ch in inner:
        if ch.isspace() or ch in "、，。；：？！「」『』（）〈〉《》…—·-—,.;:?!()[]<>":
            run = False
            continue
        if cjk(ch):
            n += 1
            run = False
        else:
            if not run:
                n += 1
                run = True
    return n


def validate(book):
    issues = []
    with open(f"{BASE}/en/{book}.json", encoding="utf-8") as f:
        en = json.load(f)
    with open(f"{BASE}/tc/{book}.json", encoding="utf-8") as f:
        tc = json.load(f)
    if tc.get("book") != book:
        issues.append(f"book field = {tc.get('book')!r}")
    if len(tc["notes"]) != len(en["notes"]):
        issues.append(f"count {len(tc['notes'])} != en {len(en['notes'])}")
        return issues, len(tc["notes"]), []
    short = 0
    for i, (e, t) in enumerate(zip(en["notes"], tc["notes"])):
        if set(t.keys()) != {"c", "v", "wid", "id", "note"}:
            issues.append(f"idx{i}: keys {sorted(t.keys())}")
        for k in ("c", "v", "wid", "id"):
            if e[k] != t[k]:
                issues.append(f"idx{i} {k}: {t[k]!r} != en {e[k]!r}")
        note = t["note"]
        if not isinstance(note, str) or not note.startswith("<p>") or not note.endswith("</p>"):
            issues.append(f"idx{i}: not single <p> body")
            continue
        inner = note[3:-4]
        stripped = inner.replace("<b>", "").replace("</b>", "").replace("<i>", "").replace("</i>", "")
        if "<" in stripped or ">" in stripped:
            issues.append(f"idx{i}: disallowed markup")
        if re.search(r"\bhapax\b", stripped):
            issues.append(f"idx{i}: contains 'hapax'")
        wc = word_count(note)
        if wc < 25:
            issues.append(f"idx{i} (c={t['c']},v={t['v']}) short: {wc} words")
            short += 1
        if wc > 85:
            issues.append(f"idx{i} (c={t['c']},v={t['v']}) long: {wc} words")
    return issues, len(tc["notes"]), [len(tc["notes"]) - short - 0]


def main():
    books = [int(a) for a in sys.argv[1:]] or list(range(14, 34))
    total = 0
    for b in books:
        try:
            issues, n, _ = validate(b)
        except FileNotFoundError as e:
            print(f"book {b}: MISSING ({e})")
            continue
        total += n
        if issues:
            print(f"book {b} ({n} notes): {len(issues)} issue(s)")
            for msg in issues:
                print(f"  - {msg}")
        else:
            print(f"book {b}: OK ({n} notes)")
    print(f"total notes: {total}")


if __name__ == "__main__":
    main()
