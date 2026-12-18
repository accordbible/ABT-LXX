#!/usr/bin/env python3
"""Shared library for applying typed notes (F, X, G, V, D, E, H, B, P) to the
six ABT-LXX .bible editions. Mirrors section_summaries/build_summaries.py
mechanics: backs up, inserts markers into Bible.Scripture, inserts Notes rows,
extends Details.Information legend, verifies, rolls back on any error.

Anchor kinds:
  verse -> <sup><ref onclick='bn(B, C, V, "F1")'>ICON</ref></sup> right after
           the verse's <vid> tag (same position as the T-note ⊕ anchors)
  word  -> <sup><ref ...></sup> right after the </en> of <en id="wlWID">
           (the bn() call still uses the containing verse)

Per-type data dirs hold authored note files, one per book:
  en/<book>.json   English (source of truth)
  tc/<book>.json   Traditional Chinese
SC editions derive their text via opencc t2s at build time (same machinery as
section_summaries). File schema:
{"book": N, "notes": [{"c": 23, "v": 14, "id": "F1", "note": "...",
                       "wid": <int, word-anchored only, optional>,
                       "stream": "main"|"alternate" (default main)}]}
IDs are <prefix><number>, unique per (book, chapter, verse).
A note with stream "main" is applied only when the edition's morphology
source stream is "main"; "alternate" notes only to the -a editions.
"""
import json
import os
import re
import shutil
import sqlite3
import subprocess
import functools
import time

BASE = "/home/eliran/dev/LXX-Rahlfs-1935/25_ABT-LXX_enhancements"
NOTES = f"{BASE}/notes"

TYPES = {
    "G": {
        "icon": "&oplus;",  # ⊕ (swapped with old T icon 2026-12-14; T now uses ✱ &#x2731;)
        "legend": {
            "en": "<p><b>G</b> — Greek study notes (⊕): word-level lexical notes on the Greek itself — meaning, LXX usage and Hebrew correspondence.</p>",
            "tc": "<p><b>G</b>——希臘文研究註（⊕）：針對詞語本身的詞級註釋——意義、七十士譯本用法及希伯來文對應。</p>",
            "sc": "<p><b>G</b>——希腊文研究注（⊕）：针对词语本身的词级注释——意义、七十士译本用法及希伯来文对应。</p>",
        },
        "kinds": ["verse", "word"],
    },
    "F": {
        "icon": "&#x29C9;",  # ⧉
        "legend": {
            "en": "<p><b>F</b> — versification notes (⧉): where LXX chapter/verse numbering or book arrangement differs from the Hebrew Bible.</p>",
            "tc": "<p><b>F</b>——編排註（⧉）：七十士譯本與希伯來聖經的章節編號或編排次序差異。</p>",
            "sc": "<p><b>F</b>——编排注（⧉）：七十士译本与希伯来圣经的章节编号或编排次序差异。</p>",
        },
        "kinds": ["verse"],
    },
    "X": {
        "icon": "&#x271A;",  # ✚
        "legend": {
            "en": "<p><b>X</b> — New Testament use notes (✚): quotations, allusions or echoes of this passage in the NT, and whether the NT follows the LXX or Hebrew reading.</p>",
            "tc": "<p><b>X</b>——新約引用註（✚）：新約對本段經文的引用、呼應或迴響，以及所述是跟從七十士譯本還是希伯來文本。</p>",
            "sc": "<p><b>X</b>——新约引用注（✚）：新约对本段经文的引用、呼应或回响，以及所述是跟从七十士译本还是希伯来文本。</p>",
        },
        "kinds": ["verse"],
    },
    "D": {
        "icon": "&#x21C4;",  # ⇄
        "legend": {
            "en": "<p><b>D</b> — LXX↔MT difference notes (⇄): where the Greek translation differs markedly from the Hebrew Masoretic text — expansions, omissions, reordering, or a Hebrew Vorlage the LXX seems to reflect.</p>",
            "tc": "<p><b>D</b>——七十士譯本與馬索拉文本差異註（⇄）：希臘文譯本與希伯來馬索拉文本明顯不同之處——增補、省略、語序不同，或七十士譯本所反映的另一種希伯來底本。</p>",
            "sc": "<p><b>D</b>——七十士译本与马索拉文本差异注（⇄）：希腊文译本与希伯来马索拉文本明显不同之处——增补、省略、语序不同，或七十士译本所反映的另一种希伯来底本。</p>",
        },
        "kinds": ["verse"],
    },
    "V": {
        "icon": "&#x29D6;",  # ⧖
        "legend": {
            "en": "<p><b>V</b> — textual variant notes (⧖): notable variant readings within the Greek textual tradition, and Hebrew readings attested by the Dead Sea Scrolls or ancient versions that lie behind the Septuagint.</p>",
            "tc": "<p><b>V</b>——文本異文註（⧖）：希臘文文本傳統中值得注意的異文讀法，以及死海古卷或古代譯本所見、位於七十士譯本背後的希伯來讀法。</p>",
            "sc": "<p><b>V</b>——文本异文注（⧖）：希腊文文本传统中值得注意的异文读法，以及死海古卷或古代译本所见、位于七十士译本背后的希伯来读法。</p>",
        },
        "kinds": ["verse"],
    },
    "E": {
        "icon": "&#x270E;",  # ✎
        "legend": {
            "en": "<p><b>E</b> — exegetical notes (✎): explanation of difficult clauses — grammar, syntax, idiom, translation technique, and interpretive options.</p>",
            "tc": "<p><b>E</b>——釋義註（✎）：解釋難解的語句——語法、句法、慣用語、翻譯技巧及各種詮釋取向。</p>",
            "sc": "<p><b>E</b>——释义注（✎）：解释难解的语句——语法、句法、惯用语、翻译技巧及各种诠释取向。</p>",
        },
        "kinds": ["verse", "word"],
    },
    "H": {
        "icon": "&#x2727;",  # ✧
        "legend": {
            "en": "<p><b>H</b> — theological notes (✧): theological themes, motifs and significance of the passage within the book and the wider canon.</p>",
            "tc": "<p><b>H</b>——神學註（✧）：本段經文在該卷書及整體正典中的神學主題、母題與意義。</p>",
            "sc": "<p><b>H</b>——神学注（✧）：本段经文在该卷书及整体正典中的神学主题、母题与意义。</p>",
        },
        "kinds": ["verse"],
    },
    "B": {
        "icon": "&#x2302;",  # ⌂
        "legend": {
            "en": "<p><b>B</b> — background notes (⌂): historical, geographical, cultural and archaeological background of the passage.</p>",
            "tc": "<p><b>B</b>——背景註（⌂）：本段經文的歷史、地理、文化及考古背景。</p>",
            "sc": "<p><b>B</b>——背景注（⌂）：本段经文的历史、地理、文化及考古背景。</p>",
        },
        "kinds": ["verse"],
    },
    "P": {
        "icon": "&#x2626;",  # ☦
        "legend": {
            "en": "<p><b>P</b> — patristic notes (☦): how early Jewish and Christian writers — Septuagint interpreters, church fathers — read and cited this passage.</p>",
            "tc": "<p><b>P</b>——教父註（☦）：早期猶太及基督教作家——七十士譯本詮釋者、教父——如何解讀和引用本段經文。</p>",
            "sc": "<p><b>P</b>——教父注（☦）：早期犹太及基督教作家——七十士译本诠释者、教父——如何解读和引用本段经文。</p>",
        },
        "kinds": ["verse", "word"],
    },
    "U": {
        "icon": "&#x2696;",  # ⚖
        "legend": {
            "en": "<p><b>U</b> — units & measures notes (⚖): weights, lengths, capacities, money and distances of the ancient world, with their modern equivalents (kg, cm, litres, currency-scale comparisons) so the scale of a passage becomes concrete.</p>",
            "tc": "<p><b>U</b>——度量衡與錢幣註（⚖）：古代世界的重量、長度、容量、錢幣與距離，附現代當量（公斤、公分、公升及現代薪資規模的對照），使經文的規模變得具體可感。</p>",
            "sc": "<p><b>U</b>——度量衡与钱币注（⚖）：古代世界的重量、长度、容量、钱币与距离，附现代当量（公斤、公分、公升及现代薪资规模的对照），使经文的规模变得具体可感。</p>",
        },
        "kinds": ["verse", "word"],
    },
    "I": {
        "icon": "&#x2766;",  # ❦
        "legend": {
            "en": "<p><b>I</b> — imagery & figures notes (❦): the source world of a metaphor or image (rock, shepherd, vineyard…), how the figure works, what insight it carries, and a modern parallel that makes it land.</p>",
            "tc": "<p><b>I</b>——意象與修辭註（❦）：比喻或意象的來源世界（磐石、牧人、葡萄園……）、意象如何運作、它承載的洞見，並附一個現代對比使讀者能領會。</p>",
            "sc": "<p><b>I</b>——意象与修辞注（❦）：比喻或意象的来源世界（磐石、牧人、葡萄园……）、意象如何运作、它承载的洞见，并附一个现代对比使读者能领会。</p>",
        },
        "kinds": ["verse"],
    },
    "C": {
        "icon": "&#x1F3DB;",  # 🏛
        "legend": {
            "en": "<p><b>C</b> — customs & culture notes (🏛): the ancient custom or institution behind the text — Ancient Near Eastern practice, Second-Temple Jewish life, Greco-Roman society — how it worked, who attests it, and how the LXX wording reflects it.</p>",
            "tc": "<p><b>C</b>——文化習俗註（🏛）：經文背後的古代習俗或制度——古代近東習俗、第二聖殿時期猶太生活、希臘羅馬社會——習俗如何運作、有何佐證，七十士譯本措辭如何反映。</p>",
            "sc": "<p><b>C</b>——文化习俗注（🏛）：经文背后的古代习俗或制度——古代近东习俗、第二圣殿时期犹太生活、希腊罗马社会——习俗如何运作、有何佐证，七十士译本措辞如何反映。</p>",
        },
        "kinds": ["verse", "word"],
    },
}

EDITIONS = [
    (f"{BASE}/ABT-LXX.bible", "en", "main"),
    (f"{BASE}/ABT-LXX-a.bible", "en", "alternate"),
    (f"{BASE}/ABT-LXX-TC.bible", "tc", "main"),
    (f"{BASE}/ABT-LXX-TC-a.bible", "tc", "alternate"),
    (f"{BASE}/ABT-LXX-SC.bible", "sc", "main"),
    (f"{BASE}/ABT-LXX-SC-a.bible", "sc", "alternate"),
]


@functools.lru_cache(maxsize=None)
def sc(text):
    """Traditional -> Simplified via opencc t2s, fixpoint + project overrides."""
    cur = text
    for _ in range(5):
        new = subprocess.run(["opencc", "-c", "t2s"], input=cur,
                             capture_output=True, text=True, check=True).stdout
        new = new.replace("茵𫈟", "茵陈")
        if new == cur:
            break
        cur = new
    return cur


def load_book_json(folder):
    per_book = {}
    if not os.path.isdir(folder):
        return per_book
    for fn in sorted(os.listdir(folder)):
        if not fn.endswith(".json"):
            continue
        with open(os.path.join(folder, fn), encoding="utf-8") as f:
            data = json.load(f)
        per_book[int(data["book"])] = data["notes"]
    return per_book


ALLOWED_TAGS = re.compile(r"^</?(p|b|i|u)>$")


def validate_notes(book, notes, prefix, kinds, problems, label):
    seen = set()
    for n in notes:
        nid = n.get("id", "")
        if nid in seen:
            problems.append(f"{label} book {book} c{n['c']} v{n['v']}: duplicate id {nid}")
        seen.add((n["c"], n["v"], nid))
        if not nid.startswith(prefix) or not nid[len(prefix):].isdigit():
            problems.append(f"{label} book {book}: bad id {nid!r}")
        if not isinstance(n.get("v"), int) or not isinstance(n.get("c"), int):
            problems.append(f"{label} book {book} {nid}: c/v must be ints")
        if "wid" in n and n["wid"] is not None and "word" not in kinds:
            problems.append(f"{label} book {book} c{n['c']} v{n['v']}: "
                            f"word anchor not allowed for {prefix}")
        note = n.get("note", "")
        # note = one or more <p>…</p> paragraphs; inside only <b> <i> <u>
        for tag in re.findall(r"</?([a-zA-Z]+)[^>]*>", note):
            if not ALLOWED_TAGS.match("</%s>" % tag):
                problems.append(f"{label} book {book} {nid}: unexpected tag <{tag}>")
        if "bn(" in note or "<ref" in note or "&quot;" in note:
            problems.append(f"{label} book {book} {nid}: no refs/entities inside note body")
        if "Greek" in note or "Hebrew" in note:
            pass  # informational, fine


def ref_tag(b, c, v, nid, icon):
    return f"<sup><ref onclick='bn({b}, {c}, {v}, \"{nid}\")'>{icon}</ref></sup>"


def plan_chapter(text, book, chapter, cnotes, problems, label, icon):
    """Return (inserts, notes_rows). Verse notes insert after the vid tag;
    word notes insert right after the closing </en> of <en id="wlWID">."""
    inserts, rows = [], []
    for n in cnotes:
        if n.get("wid") is None:
            m = re.search(r'(<vid id="v%d\.%d\.%d"[^>]*>\d+</vid>)' % (book, chapter, n["v"]),
                          text)
            if not m:
                problems.append(f"{label} {book}:{chapter} verse {n['v']}: vid tag not found")
                continue
            pos = m.end()
        else:
            m = re.search(r'<en id="wl%d">(?:[^<]*|\S)</en>' % n["wid"], text)
            if not m:
                problems.append(f"{label} {book}:{chapter} verse {n['v']}: wid {n['wid']} not found")
                continue
            pos = m.end()
        tag = ref_tag(book, chapter, n["v"], n["id"], icon)
        inserts.append((pos, tag))
        rows.append((book, chapter, n["v"], n["id"], n["note"]))
    inserts.sort(key=lambda t: t[0])
    return inserts, rows


def build_new_text(text, inserts):
    parts, last = [], 0
    for pos, tag in inserts:
        if pos < last:
            raise RuntimeError("overlapping insert positions")
        parts.append(text[last:pos])
        parts.append(tag)
        last = pos
    parts.append(text[last:])
    return "".join(parts)


def books_for(kind, src, en_books, tc_books):
    """Per-edition note view: language text + stream filter."""
    if kind == "en":
        raw = en_books
    elif kind == "tc":
        raw = tc_books
    else:
        raw = {b: [dict(n, note=sc(n["note"])) for n in notes]
               for b, notes in tc_books.items()}
    return {b: [n for n in notes if n.get("stream", "main") == src]
            for b, notes in raw.items()}


def check_type(prefix, en_dir, tc_dir, apply_mode=False):
    cfg = TYPES[prefix]
    icon, legend, kinds = cfg["icon"], cfg["legend"], cfg["kinds"]
    en_books = load_book_json(en_dir)
    tc_books = load_book_json(tc_dir)
    problems = []
    for b, notes in en_books.items():
        validate_notes(b, notes, prefix, kinds, problems, "en")
    for b, notes in tc_books.items():
        validate_notes(b, notes, prefix, kinds, problems, "tc")
    if set(en_books) != set(tc_books):
        problems.append(f"en books {sorted(en_books)} != tc books {sorted(tc_books)}")
    if problems:
        for p in problems[:40]:
            print("  VALIDATION:", p)
        raise SystemExit(f"{len(problems)} validation problems")
    if not apply_mode:
        # dry run: verify every anchor verse exists in the target texts
        missing = []
        for path, kind, src in EDITIONS:
            books = books_for(kind, src, en_books, tc_books)
            con = sqlite3.connect(f"file:{path}?mode=ro", uri=True)
            try:
                for b, c, text in con.execute(
                        "SELECT Book, Chapter, Scripture FROM Bible ORDER BY Book, Chapter"):
                    for n in books.get(b, []):
                        if n["c"] != c:
                            continue
                        if n.get("wid") is None:
                            if not re.search(r'<vid id="v%d\.%d\.%d"' % (b, c, n["v"]), text):
                                missing.append((os.path.basename(path), b, c, n["v"]))
                        else:
                            if not re.search(r'<en id="wl%d">' % n["wid"], text):
                                missing.append((os.path.basename(path), b, c, n["v"], n["wid"]))
            finally:
                con.close()
        if missing:
            for m in missing[:30]:
                print("  MISSING ANCHOR:", m)
            raise SystemExit(f"{len(missing)} anchors not found")
        print(f"check OK: {sum(len(x) for x in en_books.values())} {prefix} notes, "
              f"all verse/word anchors found in all six editions")
        return
    # apply
    applied = 0
    for path, kind, src in EDITIONS:
        books = books_for(kind, src, en_books, tc_books)
        print(f"== {os.path.basename(path)} ({kind}/{src}) ==")
        stamp = time.strftime("%Y%m%d-%H%M%S")
        backup = f"{path}.bak-{stamp}"
        shutil.copy2(path, backup)
        print(f"  backup -> {os.path.basename(backup)}")
        con = sqlite3.connect(path)
        try:
            total_tags = total_notes = 0
            chapters = con.execute(
                "SELECT Book, Chapter, Scripture FROM Bible ORDER BY Book, Chapter"
            ).fetchall()  # materialize: UPDATE below mutates the same table
            for b, c, text in chapters:
                cnotes = []
                for n in books.get(b, []):
                    if n["c"] != c:
                        continue
                    marker = 'bn(%d, %d, %d, "%s")' % (b, c, n["v"], n["id"])
                    if marker in text:
                        continue  # per-note idempotency: this marker already applied
                    cnotes.append({"v": n["v"], "wid": n.get("wid"), "id": n["id"],
                                   "note": n["note"]})
                if not cnotes:
                    continue
                plist = []
                inserts, rows = plan_chapter(text, b, c, cnotes, plist,
                                             os.path.basename(path), icon)
                if plist:
                    raise RuntimeError(f"matching problems in {b}:{c}: {plist}")
                new_text = build_new_text(text, inserts)
                if new_text != text:
                    con.execute("UPDATE Bible SET Scripture = ? WHERE Book = ? AND Chapter = ?",
                                (new_text, b, c))
                total_tags += len(inserts)
                for (bb, cc, vv, nid, body) in rows:
                    exists = con.execute(
                        "SELECT 1 FROM Notes WHERE Book=? AND Chapter=? AND Verse=? AND ID=?",
                        (bb, cc, vv, nid)).fetchone()
                    if not exists:
                        con.execute(
                            "INSERT INTO Notes (Book, Chapter, Verse, ID, Note) VALUES (?,?,?,?,?)",
                            (bb, cc, vv, nid, body))
                        total_notes += 1
            update_details(con, prefix, legend[kind])
            con.commit()
            print(f"  {prefix} notes: {total_tags} markers inserted, {total_notes} Notes rows added")
        except Exception:
            con.rollback()
            con.close()
            shutil.copy2(backup, path)
            print("  ROLLED BACK — restored from backup")
            raise
        else:
            con.close()
        verify_type(path, prefix)
        applied += total_tags
    print(f"applied {applied} {prefix} markers across all six editions")


def update_details(con, prefix, line):
    row = con.execute("SELECT rowid, Information FROM Details LIMIT 1").fetchone()
    if not row:
        return
    info = row[1] or ""
    if f"<b>{prefix}</b>" not in info:
        con.execute("UPDATE Details SET Information = ? WHERE rowid = ?",
                    (info + line, row[0]))


def verify_type(path, prefix):
    con = sqlite3.connect(f"file:{path}?mode=ro", uri=True)
    notes = {(b, c, v, i) for b, c, v, i in
             con.execute("SELECT Book, Chapter, Verse, ID FROM Notes")}
    refs = orphans = 0
    pat = re.compile(r'bn\((\d+),\s*(\d+),\s*(\d+),\s*"%s(\d+)"' % prefix)
    for (text,) in con.execute("SELECT Scripture FROM Bible"):
        for m in pat.finditer(text):
            refs += 1
            key = (int(m.group(1)), int(m.group(2)), int(m.group(3)),
                   f"{prefix}{m.group(4)}")
            if key not in notes:
                orphans += 1
    n_notes = sum(1 for _, _, _, i in notes if i.startswith(prefix))
    ok = (not orphans) and (refs == n_notes)
    print(f"  verify: {prefix} refs={refs} Notes rows={n_notes} orphans={orphans}"
          f" -> {'OK' if ok else 'FAILED'}")
    con.close()
    if not ok:
        raise SystemExit("verification FAILED")
