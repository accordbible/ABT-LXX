import json, re, sys, importlib, unicodedata as ud
sys.path.insert(0, "/home/eliran/dev/LXX-Rahlfs-1935/25_ABT-LXX_enhancements/notes/G/en")

BASE = "/home/eliran/dev/LXX-Rahlfs-1935/25_ABT-LXX_enhancements/notes/G"

def strip_acc(x):
    return "".join(ch for ch in ud.normalize("NFD", x) if ud.category(ch) != "Mn").lower().replace(" ", "")

def build(book, mods):
    packet = json.load(open(f"{BASE}/auth/{book}.json"))
    terms = packet["terms"]
    first = {}
    for t in terms:
        key = (t["c"], t["v"])
        if key not in first:
            first[key] = t
    notes = []
    seen = set()
    for m in mods:
        mod = importlib.import_module(m)
        dicts = {}
        for name in dir(mod):
            if name.startswith("__"):
                continue
            val = getattr(mod, name)
            if isinstance(val, dict) and val and all(isinstance(k, tuple) and len(k) == 2 for k in val):
                dicts[name] = val
        for dname in sorted(dicts):
            for key, text in dicts[dname].items():
                if key in seen:
                    raise SystemExit(f"duplicate (c,v) {key}")
                seen.add(key)
                if key not in first:
                    raise SystemExit(f"key {key} not in packet")
                t = first[key]
                wid, c, v = t["wid"], t["c"], t["v"]
                body = text.strip()
                if not re.fullmatch(r"<p>.+</p>", body, re.S):
                    raise SystemExit(f"{book} {key}: body not a single <p>")
                inner = body[3:-4]
                tags = re.findall(r"</?[^>]+>", inner)
                if any(tg not in ("<b>", "</b>", "<i>", "</i>") for tg in tags):
                    raise SystemExit(f"{book} {key}: disallowed tag(s): {tags}")
                plain = re.sub(r"<[^>]+>", "", inner)
                wc = len(plain.split())
                if not (25 <= wc <= 70):
                    raise SystemExit(f"{book} {key}: {wc} words: {plain[:100]}")
                verse = strip_acc(t["text"])
                bolds = re.findall(r"<b>(.*?)</b>", inner)
                ok = False
                for b in bolds:
                    bb = strip_acc(re.sub(r"<[^>]*>", "", b))
                    for cand in (bb, bb[:-1], bb[1:]):
                        if cand and cand in verse:
                            ok = True
                            break
                    if ok:
                        break
                if not ok:
                    print(f"WARN {book} {key}: bolded form not found in verse text: {bolds}")
                notes.append({"c": c, "v": v, "wid": wid, "id": "G1", "note": body})
    missing = [k for k in first if k not in seen]
    if missing:
        print(f"MISSING verses ({len(missing)}):", sorted(missing))
    else:
        print(f"FULL coverage: {len(notes)} notes for book {book}")
    json.dump({"book": book, "notes": notes}, open(f"{BASE}/en/{book}.json", "w"), ensure_ascii=False)
    print(f"wrote {BASE}/en/{book}.json with {len(notes)} notes")

if __name__ == "__main__":
    build(int(sys.argv[1]), sys.argv[2:])
