#!/usr/bin/env python3
"""Apply section-summary notes (and the N->T note-ID rename) to ABT-LXX .bible files.

Actions per .bible file (idempotent — safe to re-run):
  1. Backup the file to <file>.bak-<timestamp> before writing.
  2. Rename Notes.ID prefix N -> T (translators' notes) and rewrite the
     corresponding bn(..., "N...") refs in the text tables.
  3. Insert one summary Note per editorial heading, ID prefix S (numbered
     S1, S2... per verse), and make the heading itself the clickable target:
         <ref onclick='bn(B, C, V, "S1")'><u><b>Heading</b></u></ref><br><br>
  4. Update Details.Information to document the T / S note types.
  5. Verify: no leftover N refs; no orphan T/S refs; S-note count == heading count.

Dual-edition books (Joshua/Judges/Daniel/Tobit MT vs A/Th/S texts live in the
other .bible file under the same Book/Chapter numbers) are disambiguated by
matching heading text plus the verse of the first <vid> after the heading;
leftover same-chapter sections belong to the other edition.

Usage:
  convert_tc_to_sc.py        # (separate script) TC summaries -> SC via opencc
  build_summaries.py check   # dry run: match headings read-only, print report
  build_summaries.py apply   # perform the changes
Summaries come from <edition's summaries dir>/<book>.json; heading sections
from sections/<book>.json (produced by extract_sections.py).
"""
import functools
import html
import json
import os
import re
import shutil
import sqlite3
import subprocess
import sys
import time

BASE = "/home/eliran/dev/LXX-Rahlfs-1935/25_ABT-LXX_enhancements"
SS = f"{BASE}/section_summaries"
SECTIONS_DIR = f"{SS}/sections"
SUMMARIES_DIR = f"{SS}/summaries"
SUMMARIES_TC_DIR = f"{SS}/summaries_tc"
SUMMARIES_SC_DIR = f"{SS}/summaries_sc"


@functools.lru_cache(maxsize=None)
def sc(text):
    """Traditional -> Simplified via opencc t2s, fixpoint + known overrides.

    Mirrors convert_tc_to_sc.py so heading matching uses identical transforms.
    """
    cur = text
    for _ in range(5):
        new = subprocess.run(["opencc", "-c", "t2s"], input=cur,
                             capture_output=True, text=True, check=True).stdout
        new = new.replace("茵𫈟", "茵陈")
        if new == cur:
            break
        cur = new
    return cur


# Each edition: path, morphology source stream, summaries dir, and how the
# section's heading is matched against the file's heading text.
# match fields:
#   "en"  -> section["heading"]          (English editions)
#   "tc"  -> section["heading_tc"]       (Traditional Chinese editions)
#   "sc"  -> sc(section["heading_tc"])   (Simplified editions)
EDITIONS = [
    (f"{BASE}/ABT-LXX.bible", "main", SUMMARIES_DIR, "en"),
    (f"{BASE}/ABT-LXX-a.bible", "alternate", SUMMARIES_DIR, "en"),
    (f"{BASE}/ABT-LXX-TC.bible", "main", SUMMARIES_TC_DIR, "tc"),
    (f"{BASE}/ABT-LXX-TC-a.bible", "alternate", SUMMARIES_TC_DIR, "tc"),
    (f"{BASE}/ABT-LXX-SC.bible", "main", SUMMARIES_SC_DIR, "sc"),
    (f"{BASE}/ABT-LXX-SC-a.bible", "alternate", SUMMARIES_SC_DIR, "sc"),
]

DETAIL_LINES = {
    "en": ("<p><b>Note types:</b> <b>T</b> — translators' notes (⊕); "
           "<b>S</b> — section summaries (click an editorial heading).</p>"),
    "tc": ("<p><b>註釋類型：</b><b>T</b>——譯者註（⊕）；"
           "<b>S</b>——段落撮要（點擊每段標題查看）。</p>"),
    "sc": ("<p><b>注释类型：</b><b>T</b>——译者注（⊕）；"
           "<b>S</b>——段落撮要（点击每段标题查看）。</p>"),
}

BN_N_RE = re.compile(r'bn\((\d+,\s*\d+,\s*\d+,\s*)"N')
# <u><b>Heading</b></u> — every occurrence in the Bible table is an editorial
# heading (originally followed by "<br><br>"; after wrapping, by "</ref><br><br>")
BN_HEAD_RE = re.compile(r"<u><b>(.*?)</b></u>")
BN_S_RE = re.compile(r'bn\(\d+,\s*\d+,\s*\d+,\s*"S\d+"')
BN_ANCHOR_ANY_RE = re.compile(r'bn\(\d+,\s*\d+,\s*\d+,\s*"([TS]\d+)"')
VID_RE = re.compile(r'<vid id="v\d+\.(\d+)\.(\d+)"')


def unescape(s):
    return html.unescape(s or "").strip()


def load_json_dir(folder):
    per_book = {}
    for fn in sorted(os.listdir(folder)):
        if not fn.endswith(".json"):
            continue
        with open(os.path.join(folder, fn), encoding="utf-8") as f:
            data = json.load(f)
        per_book[int(data["book"])] = data
    return per_book


def rename_notes(con):
    n = con.execute("SELECT COUNT(*) FROM Notes WHERE ID LIKE 'N%'").fetchone()[0]
    if n == 0:
        print("  rename: no N-prefixed notes (already renamed)")
        return
    t = con.execute("SELECT COUNT(*) FROM Notes WHERE ID LIKE 'T%'").fetchone()[0]
    if t:
        raise RuntimeError("Notes contains T- and N-prefixed IDs together; refusing to rename.")
    con.execute("UPDATE Notes SET ID = 'T' || substr(ID, 2) WHERE ID LIKE 'N%'")
    rows = 0
    for table in ("Bible", "Verses", "VersesPlain"):
        for rid, text in con.execute(f"SELECT rowid, Scripture FROM {table}").fetchall():
            new = BN_N_RE.sub(lambda m: f'bn({m.group(1)}"T', text)
            if new != text:
                con.execute(f"UPDATE {table} SET Scripture = ? WHERE rowid = ?", (new, rid))
                rows += 1
    print(f"  rename: {n} Notes IDs N->T, {rows} text rows updated")


def prepare_row(b, c, text, book_secs, sums_by_wid, problems, file_label,
                require_summary=True):
    """Match every heading in one chapter's text to a morphology section.

    Returns {"inserts": [(pos, str), ...], "notes": [(b, c, v, sid, html), ...],
    "wids": [...] }. The editorial heading itself becomes the clickable
    summary target: <ref onclick='bn(B, C, V, "S1")'><u><b>Heading</b></u></ref>
    """
    matches = list(BN_HEAD_RE.finditer(text))
    if not matches:
        return {"inserts": [], "notes": [], "wids": []}
    chap_secs = [s for s in book_secs if int(s["c"]) == c]
    consumed = set()
    plan = {"inserts": [], "notes": [], "wids": []}
    verse_count = {}
    for m in matches:
        head_text = unescape(m.group(1))
        vid = VID_RE.search(text[m.end():m.end() + 250])
        v_after = int(vid.group(2)) if vid else None

        cands = [(i, s) for i, s in enumerate(chap_secs)
                 if i not in consumed and unescape(s["match_heading"]) == head_text]
        if not cands:
            problems.append(f"{file_label} {b}:{c}: no unclaimed section for "
                            f"heading {head_text!r} (verse after={v_after})")
            continue
        chosen_i, chosen = None, None
        for i, s in cands:
            if v_after is not None and int(s["v1"]) == v_after:
                chosen_i, chosen = i, s
                break
        if chosen is None:
            chosen_i, chosen = cands[0]
            if v_after is not None and int(chosen["v1"]) not in (None, v_after):
                # verse anchor disagrees: only fatal if another edition's
                # section fits better (i.e. candidates exist)
                pass
        consumed.add(chosen_i)

        v_tag = v_after if v_after is not None else int(chosen["v1"])
        n = verse_count.get(v_tag, 0) + 1
        verse_count[v_tag] = n
        sid = f"S{n}"
        summary = sums_by_wid.get(int(chosen["wid"]))
        if not summary and require_summary:
            problems.append(f"{file_label} {b}:{c}: no summary for wid {chosen['wid']} "
                            f"(heading {head_text!r})")
            continue
        note = (b, c, v_tag, sid, f"<p>{summary}</p>")
        # the heading itself carries the ref: wrap <u><b>...</b></u> in the ref
        # (with BN_HEAD_RE, m.end() is exactly the end of </u>)
        plan["inserts"].append((m.start(),
                                f"<ref onclick='bn({b}, {c}, {v_tag}, \"{sid}\")'>"))
        plan["inserts"].append((m.end(), "</ref>"))
        plan["notes"].append(note)
        plan["wids"].append(int(chosen["wid"]))
    return plan


def build_new_text(text, inserts):
    if not inserts:
        return text
    parts = []
    last = 0
    for pos, tag in inserts:
        parts.append(text[last:pos])
        parts.append(tag)
        last = pos
    parts.append(text[last:])
    return "".join(parts)


def check_file(path):
    con = sqlite3.connect(f"file:{path}?mode=ro", uri=True)
    try:
        notes = {(b, c, v, i) for b, c, v, i in
                 con.execute("SELECT Book, Chapter, Verse, ID FROM Notes")}
        leftover_n = 0
        orphans = 0
        for table in ("Bible", "Verses", "VersesPlain"):
            for text in con.execute(f"SELECT Scripture FROM {table}"):
                text = text[0]
                leftover_n += len(BN_N_RE.findall(text))
                for m in BN_ANCHOR_ANY_RE.finditer(text):
                    mm = re.search(r'bn\((\d+),\s*(\d+),\s*(\d+),\s*"([TS]\d+)"',
                                   text[m.start():m.start() + 100])
                    key = (int(mm.group(1)), int(mm.group(2)), int(mm.group(3)), mm.group(4))
                    if key not in notes:
                        orphans += 1
        n_s = sum(1 for _, _, _, i in notes if i.startswith("S"))
        n_t = sum(1 for _, _, _, i in notes if i.startswith("T"))
        n_head = sum(len(BN_HEAD_RE.findall(text)) for (text,) in
                     con.execute("SELECT Scripture FROM Bible"))
        n_tag = sum(len(BN_S_RE.findall(text)) for (text,) in
                    con.execute("SELECT Scripture FROM Bible"))
        ok = (not leftover_n) and (not orphans) and (n_head == n_tag)
        print(f"  verify: Notes T={n_t} S={n_s}; Bible headings={n_head} "
              f"S-tags={n_tag}; leftover-N={leftover_n}; orphans={orphans} "
              f"-> {'OK' if ok else 'FAILED'}")
        if not ok:
            raise SystemExit("verification FAILED")
    finally:
        con.close()


def heading_of(section, kind):
    """Heading text to match against the .bible file's heading for this edition."""
    if kind == "en":
        return section["heading"]
    if kind == "tc":
        return section["heading_tc"]
    return sc(section["heading_tc"])


def edition_secs(sec_books, src, kind):
    """Sections of one morphology stream, with the edition's match heading."""
    out = {}
    for b, data in sec_books.items():
        sections = []
        for s in data["sections"]:
            if s["src"] != src:
                continue
            s2 = dict(s)
            s2["match_heading"] = heading_of(s, kind)
            sections.append(s2)
        out[b] = {"book_name": data["book_name"], "sections": sections}
    return out


def missing_sums(sec_books_view, sums_books):
    missing = []
    for b, data in sec_books_view.items():
        wids = {int(s["wid"]) for s in data["sections"]}
        sb = sums_books.get(b, {"sections": []})
        have = {int(s["wid"]) for s in sb["sections"] if s["summary"].strip()}
        missing.extend((b, wid) for wid in sorted(wids - have))
    return missing


def main():
    mode = (sys.argv[1] if len(sys.argv) > 1 else "check").lower()
    if mode not in ("check", "apply"):
        sys.exit("usage: build_summaries.py [check|apply]")
    sec_books = load_json_dir(SECTIONS_DIR)
    all_secs = {int(s["wid"]) for data in sec_books.values()
                for s in data["sections"]}

    if mode == "apply":
        return apply_all(sec_books)

    # check mode across all editions, read-only
    problems = {}
    matched = {}
    for path, src, sums_dir, kind in EDITIONS:
        print(f"== {os.path.basename(path)} (check, source={src}, kind={kind}) ==")
        sums_books = load_json_dir(sums_dir) if os.path.isdir(sums_dir) else {}
        view = edition_secs(sec_books, src, kind)
        miss = missing_sums(view, sums_books)
        n_secs = sum(len(d["sections"]) for d in view.values())
        print(f"  sections: {n_secs}, missing summaries: {len(miss)}")
        plist = problems.setdefault(path, [])
        wids_here = set()
        con = sqlite3.connect(f"file:{path}?mode=ro", uri=True)
        try:
            for b, c, text in con.execute(
                    "SELECT Book, Chapter, Scripture FROM Bible "
                    "ORDER BY Book, Chapter"):
                if BN_S_RE.search(text):
                    plist.append(f"{b}:{c}: already carries summary tags")
                    continue
                data = view.get(b)
                if not data:
                    plist.append(f"no sections for book {b} in edition {kind}/{src}")
                    continue
                sums_by_wid = {}
                if b in sums_books:
                    sums_by_wid = {int(s["wid"]): s["summary"].strip()
                                   for s in sums_books[b]["sections"]}
                plan = prepare_row(b, c, text, data["sections"], sums_by_wid,
                                   plist, os.path.basename(path),
                                   require_summary=False)
                wids_here |= set(plan["wids"])
        finally:
            con.close()
        matched[path] = wids_here
        print(f"  matched {len(wids_here)} sections")
    matched_set = set()
    for wids in matched.values():
        matched_set |= wids
    print("\n== summary ==")
    print(f"total sections: {len(all_secs)}; matched: {len(matched_set)}; "
          f"unmatched: {len(all_secs - matched_set)}")
    if all_secs - matched_set:
        print("unmatched sections:")
        for b, data in sec_books.items():
            for s in data["sections"]:
                if int(s["wid"]) in (all_secs - matched_set):
                    print(f'  {data["book_name"]} {s["c"]}:{s["v1"]} '
                          f'{s["heading"]!r} (wid {s["wid"]})')
    for path, plist in problems.items():
        if plist:
            print(f"problems in {os.path.basename(path)}: {len(plist)}")
            for p in plist[:15]:
                print("   ", p)


def apply_all(sec_books):
    for path, src, sums_dir, kind in EDITIONS:
        sums_books = load_json_dir(sums_dir)
        view = edition_secs(sec_books, src, kind)
        miss = missing_sums(view, sums_books)
        if miss:
            sys.exit(f"ERROR: {len(miss)} sections missing {kind}-summaries for "
                     f"{os.path.basename(path)}; e.g. {miss[:10]}")
        print(f"== {os.path.basename(path)} (source={src}, kind={kind}) ==")
        stamp = time.strftime('%Y%m%d-%H%M%S')
        backup = f"{path}.bak-{stamp}"
        shutil.copy2(path, backup)
        print(f"  backup -> {os.path.basename(backup)}")
        con = sqlite3.connect(path)
        try:
            rename_notes(con)
            total_tags = 0
            total_notes = 0
            for b, c, text in con.execute(
                    "SELECT Book, Chapter, Scripture FROM Bible "
                    "ORDER BY Book, Chapter"):
                data = view.get(b)
                if not data:
                    raise RuntimeError(f"no sections for book {b}")
                sums_book = sums_books.get(b) or {"sections": []}
                sums_by_wid = {int(s["wid"]): s["summary"].strip()
                               for s in sums_book["sections"]}
                existing = len(BN_S_RE.findall(text))
                if existing:
                    continue  # idempotent re-run: this chapter is done
                plist = []
                plan = prepare_row(b, c, text, data["sections"], sums_by_wid,
                                   plist, os.path.basename(path))
                if plist:
                    raise RuntimeError(f"matching problems in {b}:{c}: {plist}")
                new_text = build_new_text(text, plan["inserts"])
                if new_text != text:
                    con.execute("UPDATE Bible SET Scripture = ? WHERE Book = ? "
                                "AND Chapter = ?", (new_text, b, c))
                total_tags += len(plan["notes"])
                for note in plan["notes"]:
                    exists = con.execute(
                        "SELECT 1 FROM Notes WHERE Book=? AND Chapter=? "
                        "AND Verse=? AND ID=?", note[:-1]).fetchone()
                    if not exists:
                        con.execute("INSERT INTO Notes (Book, Chapter, Verse, ID, Note) "
                                    "VALUES (?, ?, ?, ?, ?)", note)
                        total_notes += 1
            print(f"  summaries: {total_tags} headings tagged, "
                  f"{total_notes} Notes rows added")
            update_details(con, kind)
            con.commit()
        except Exception:
            con.rollback()
            con.close()
            shutil.copy2(backup, path)
            print("  ROLLED BACK — restored from backup")
            raise
        else:
            con.close()
        check_file(path)


def update_details(con, kind):
    row = con.execute("SELECT rowid, Information FROM Details LIMIT 1").fetchone()
    info_line = DETAIL_LINES[kind]
    key = {"en": "translators' notes", "tc": "譯者註", "sc": "译者注"}[kind]
    if row and key not in row[1]:
        con.execute("UPDATE Details SET Information = ? WHERE rowid = ?",
                    (row[1] + info_line, row[0]))


if __name__ == "__main__":
    main()
