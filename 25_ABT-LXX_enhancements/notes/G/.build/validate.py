import json, re, os, sys
G = "/home/eliran/dev/LXX-Rahlfs-1935/25_ABT-LXX_enhancements/notes/G"
ok = True
for book in ("18", "20"):
    with open(f"{G}/en/{book}.json") as f: doc = json.load(f)
    auth = {t["wid"]: (t["c"], t["v"], t["lemma"]) for t in json.load(open(f"{G}/auth/{book}.json"))["terms"]}
    seen = set()
    errs = []
    if doc["book"] != int(book): errs.append("book field")
    for n in doc["notes"]:
        w = n["wid"]
        if w not in auth: errs.append(f"wid {w} not in packet"); continue
        c, v, lemma = auth[w]
        for k in ("c","v","wid"):
            if not isinstance(n[k], int): errs.append(f"{w}: {k} not int")
        if (n["c"], n["v"]) != (c, v): errs.append(f"{lemma} {w}: c/v mismatch vs packet")
        if n.get("id") != "G1": errs.append(f"{lemma} {w}: id")
        note = n.get("note", "")
        if not re.fullmatch(r"\s*<p>(?:(?!</p>).)*</p>\s*", note, re.S): errs.append(f"{lemma} {w}: not single <p>")
        if re.search(r"<(/?)(?!/?p>)(?!/?b>)(?!/?i>)\w", note): errs.append(f"{lemma} {w}: bad markup")
        if w in seen: errs.append(f"{lemma} {w}: duplicate wid")
        seen.add(w)
    missing = set(auth) - seen
    if missing: errs.append(f"missing {len(missing)}: {sorted(missing)}")
    # length and Latin checks
    for n in doc["notes"]:
        words = len(re.sub(r"<[^>]+>", " ", n["note"]).split())
        if words < 20 or words > 95: errs.append(f"{n['wid']}: word count {words}")
        if "hapax" not in n["note"].lower() and "times" not in n["note"].lower():
            errs.append(f"{n['wid']}: check found-n-times wording or length")
    print(f"book {book}: notes={len(doc['notes'])} errors={len(errs)}")
    for e in errs[:20]: print("  ", e)
    ok = ok and not errs
print("ALL PASS" if ok else "FAILURES")
