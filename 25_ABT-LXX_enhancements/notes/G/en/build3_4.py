import json, re, sys, unicodedata as ud
sys.path.insert(0, "/home/eliran/dev/LXX-Rahlfs-1935/25_ABT-LXX_enhancements/notes/G/en")

BASE = "/home/eliran/dev/LXX-Rahlfs-1935/25_ABT-LXX_enhancements/notes/G"


def na(s):
    return "".join(ch for ch in ud.normalize("NFD", s) if ud.category(ch) != "Mn").lower().replace(" ", "")


PRINTED = {}

def load_printed(book):
    import sqlite3
    con = sqlite3.connect(
        "file:/home/eliran/dev/LXX-Rahlfs-1935/21_new_lxx_updates/morphologyLXX.sqlite?mode=ro",
        uri=True)
    rows = con.execute(
        "SELECT WordID, Word FROM morphology WHERE Book=? AND Source='main'", (book,)).fetchall()
    PRINTED.update({w: t for w, t in rows})


def stem(l):
    return l if len(l) <= 4 else (l[:-3] if len(l) > 6 else l[:-2])


def mentioned(nb, lemma, wid=None):
    cands = [na(lemma)]
    p = PRINTED.get(wid, "")
    pc = na(p)
    if pc:
        cands.append(pc)
    cands += [stem(c) for c in list(cands)]
    return any(c and c in nb for c in cands)


def check_note(book, key, body, verse, lim):
    body = body.strip()
    if not re.fullmatch(r"<p>.+</p>", body, re.S):
        # tolerate the drafts' missing closer
        if re.fullmatch(r"<p>.+", body, re.S) and "</p>" not in body:
            body += "</p>"
        else:
            raise SystemExit(f"{book} {key}: bad <p> structure: {body[:80]}")
    inner = body[3:-4]
    tags = re.findall(r"</?[^>]+>", inner)
    if any(tg not in ("<b>", "</b>", "<i>", "</i>") for tg in tags):
        raise SystemExit(f"{book} {key}: disallowed tags {tags}")
    plain = re.sub(r"<[^>]+>", "", inner)
    wc = len(plain.split())
    if not (25 <= wc <= lim):
        raise SystemExit(f"{book} {key}: {wc} words (lim {lim}): {plain[:120]}")
    bolds = re.findall(r"<b>(.*?)</b>", inner)
    v = na(verse)
    ok = False
    for b in bolds:
        bb = na(re.sub(r"<[^>]*>", "", b))
        for cand in (bb, bb[:-1], bb[1:]):
            if cand and cand in v:
                ok = True
                break
        if ok:
            break
    if not ok:
        print(f"WARN {book} {key}: bolded form not in verse: {bolds}")
    tags_ok = bool(bolds)
    return body, wc


def build(book, key_by, mods, overrides_mod, drop, patch_mod=None):
    packet = json.load(open(f"{BASE}/auth/{book}.json"))
    terms = packet["terms"]
    load_printed(book)
    cv_terms = {}
    for t in terms:
        cv_terms.setdefault((t["c"], t["v"]), []).append(t)
    fixes = {}
    if overrides_mod:
        m = __import__(overrides_mod)
        fixes = getattr(m, "N3FIX", None)
    patch = replace = append = {}
    if patch_mod:
        m = __import__(patch_mod)
        patch = getattr(m, "PATCH", {})
        replace = getattr(m, "REPLACE", {})
        append = getattr(m, "APPEND", {})
    base_notes = {}
    for mod in mods:
        m = __import__(mod)
        for n in dir(m):
            if n.startswith("__"):
                continue
            val = getattr(m, n)
            if isinstance(val, dict) and val and all(isinstance(k, tuple) and len(k) == 2 for k in val):
                for k, t in val.items():
                    if k in base_notes:
                        raise SystemExit(f"{book}: duplicate (c,v) in mod files {k}")
                    base_notes[k] = t
    wid_notes = {}
    for mod in mods:
        m = __import__(mod)
        for n in dir(m):
            if n.startswith("__"):
                continue
            val = getattr(m, n)
            if isinstance(val, dict) and val and all(isinstance(k, int) for k in val):
                for k, t in val.items():
                    if k in wid_notes:
                        raise SystemExit(f"{book}: duplicate wid {k}")
                    wid_notes[k] = t
    notes = []
    used = set()
    for cv, xs in sorted(cv_terms.items()):
        if len(xs) > 1:
            lim = 90
        else:
            lim = 70
        if cv in replace:
            body = replace[cv]
            used.add(xs[0]["wid"])
        elif cv in fixes:
            body = fixes[cv]
            used.add(xs[0]["wid"])
        else:
            picked = None
            for x in xs:
                if x["wid"] in drop:
                    continue
                if key_by == "wid":
                    cand = wid_notes.get(x["wid"])
                else:
                    cand = base_notes.get(cv, base_notes.get((cv[0], -1)))
                if cand:
                    picked = (x, cand)
                    break
            if not picked:
                raise SystemExit(f"{book} {cv}: no note for verse, terms {[x['lemma'] for x in xs]}")
            x, body = picked
            used.add(x["wid"])
            for old, new in patch.get(cv, []):
                if old not in body:
                    raise SystemExit(f"{book} {cv}: PATCH target not found: {old}")
                body = body.replace(old, new)
            if cv in append:
                ap = append[cv]
                if body.rstrip().endswith("</p>"):
                    body = body.rstrip()[:-len("</p>")] + " " + ap.lstrip()
                else:
                    body = body.rstrip() + " " + ap.lstrip()
        body, wc = check_note(book, cv, body, xs[0]["text"], lim)
        # coverage of every term in this verse by the note text
        if len(xs) > 1:
            nb = na(re.sub(r"<[^>]+>", "", body))
            for x in xs:
                if not mentioned(nb, x["lemma"], x["wid"]):
                    print(f"WARN {book} {cv}: folded term {x['lemma']} not mentioned in note")
        notes.append({"c": xs[0]["c"], "v": xs[0]["v"], "wid": None, "id": "G1", "note": body, "_wid": used})
    # resolve anchors: find wid of term that appears anchored via the base we used
    rebuilt = []
    for n in notes:
        cv = (n["c"], n["v"])
        xs = cv_terms[cv]
        wid = None
        if cv in replace or cv in fixes:
            wid = xs[0]["wid"]
        else:
            for x in xs:
                if x["wid"] in drop:
                    continue
                if key_by == "wid":
                    if wid_notes.get(x["wid"]):
                        wid = x["wid"]
                        break
                else:
                    wid = x["wid"]
                    break
        assert wid is not None, n
        t = next(x for x in xs if x["wid"] == wid)
        rebuilt.append({"c": t["c"], "v": t["v"], "wid": t["wid"], "id": "G1", "note": n["note"]})
    dups = len(rebuilt) - len(set((r["c"], r["v"]) for r in rebuilt))
    assert dups == 0, dups
    covered = set()
    for t in terms:
        hit = False
        r = next((x for x in rebuilt if (x["c"], x["v"]) == (t["c"], t["v"])), None)
        if r:
            nb = na(re.sub(r"<[^>]+>", "", r["note"]))
            if r["wid"] == t["wid"] or mentioned(nb, t["lemma"], t["wid"]):
                hit = True
        if hit:
            covered.add(t["wid"])
    missing = [t for t in terms if t["wid"] not in covered]
    print(f"book {book}: notes={len(rebuilt)} verses={len(cv_terms)} terms={len(terms)} covered={len(covered)}")
    if missing:
        for t in missing:
            print("  MISSING term %d %s %d:%d" % (t["wid"], t["lemma"], t["c"], t["v"]))
    json.dump({"book": book, "notes": rebuilt}, open(f"{BASE}/en/{book}.json", "w"), ensure_ascii=False)
    print(f"wrote {BASE}/en/{book}.json with {len(rebuilt)} notes")


if __name__ == "__main__":
    which = sys.argv[1]
    if which == "3":
        # wid-keyed prior draft, plus fixes; drop = unusable stubs
        build(3, "wid", ["notes3_final"], "notes3_fixes",
              set(getattr(__import__("notes3_fixes"), "DROP3")), patch_mod="notes3_fixes2")
    else:
        build(4, "cv", ["notes4_a", "notes4_b", "notes4_c", "notes4_d", "notes4_e"], None, set())
