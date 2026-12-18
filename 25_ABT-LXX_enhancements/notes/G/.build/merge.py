import json, os, sys
G = "/home/eliran/dev/LXX-Rahlfs-1935/25_ABT-LXX_enhancements/notes/G"
book = sys.argv[1]
with open(f"{G}/.build/{book}_p1.json") as f: notes = json.load(f)
for i in range(2, 9):
    p = f"{G}/.build/{book}_p{i}.json"
    if os.path.exists(p):
        with open(p) as f: notes += json.load(f)

for n in notes:
    n["id"] = "G1"
    n["wid"] = int(n["wid"]); n["c"] = int(n["c"]); n["v"] = int(n["v"])
out = {"book": int(book), "notes": notes}
with open(f"{G}/en/{book}.json", "w") as f:
    json.dump(out, f, ensure_ascii=False, indent=1)

# coverage check
with open(f"{G}/auth/{book}.json") as f: auth = json.load(f)["terms"]
got = {n["wid"] for n in notes}
missing = [t for t in auth if t["wid"] not in got]
extra = [w for w in got if w not in {t["wid"] for t in auth}]
print(f"book {book}: terms={len(auth)} notes={len(notes)} missing={len(missing)} extra={len(extra)}")
for t in missing:
    print("  MISSING", t["lemma"], t["wid"], t["c"], t["v"])
for w in extra:
    print("  EXTRA wid", w)
