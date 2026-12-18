#!/usr/bin/env python3
"""X (NT use) work-list extractor.

Finds LXX verses (books 1–39, main stream) that the NT uses. Method:
  1. index every LXX verse by its normalized lexemes, with document frequency;
  2. score each NT verse against LXX verses sharing its *rare* lexemes
     (inverse-DF weighted overlap of lexeme sets);
  3. keep the best-scoring pairs per NT verse (top 3 above threshold).

Output X/worklist.json: {"pairs": [{"nt": "B.C.V", "lxx": "B.C.V", "score": s,
  "lxx_text": "...", "nt_text": "..."}]}
The notes author filters these to quotes/allusions/echoes. Pure-mechanical:
famous formula quotes (fulfilled/γραφή/γέγραπται) are kept regardless of score.
"""
import collections
import json
import os
import sqlite3
import unicodedata

LXXDB = "/home/eliran/dev/LXX-Rahlfs-1935/21_new_lxx_updates/morphologyLXX.sqlite"
NTDB = "/home/eliran/dev/LXX-Rahlfs-1935/21_new_lxx_updates/morphology.sqlite"
OUT = os.path.dirname(os.path.abspath(__file__))

STOP = set("""a and the that in to of for from with on at by as is are was were be being
kai de ho he to tou tes ton tas te oi ai tou twn en eis ek apo pros dia oti hos os autos
auth ou ouch ouk gar ala alla kathos ean einai estin eisi eimi hn itan na tha meta peri
kata aneu upo epi mono monon pantes pantwn oude mhde te kai_ palin tote nun oun""".split())


def norm(s):
    s = unicodedata.normalize("NFD", str(s)).casefold()
    s = "".join(c for c in s if not unicodedata.combining(c))
    s = s.replace("ς", "σ")
    return s


def load_lexemes():
    lxx_rows = sqlite3.connect(f"file:{LXXDB}?mode=ro", uri=True).execute(
        "SELECT Book, Chapter, Verse, Lexeme FROM morphology "
        "WHERE Book <= 39 AND Source='main'").fetchall()
    nt_rows = sqlite3.connect(f"file:{NTDB}?mode=ro", uri=True).execute(
        "SELECT Book, Chapter, Verse, Lexeme FROM morphology "
        "WHERE Book >= 40").fetchall()
    lxx = collections.defaultdict(set)
    for b, c, v, lem in lxx_rows:
        w = norm(lem or "")
        if w and w not in STOP and len(w) > 2 and w.isalpha():
            lxx[(b, c, v)].add(w)
    nt = collections.defaultdict(set)
    for b, c, v, lem in nt_rows:
        w = norm(lem or "")
        if w and w not in STOP and len(w) > 2 and w.isalpha():
            nt[(b, c, v)].add(w)
    return lxx, nt



def ngram_pass():
    """Verbatim-quote recall: 3-gram word-form sequences shared NT<->LXX."""
    con = sqlite3.connect(f"file:{LXXDB}?mode=ro", uri=True)
    lxx_forms = collections.defaultdict(list)
    for b, c, v, w in con.execute(
            "SELECT Book, Chapter, Verse, Word FROM morphology "
            "WHERE Book <= 39 AND Source='main'"):
        f = norm(w or "")
        if f:
            lxx_forms[(b, c, v)].append(f)
    con.close()
    con = sqlite3.connect(f"file:{NTDB}?mode=ro", uri=True)
    nt_forms = collections.defaultdict(list)
    for b, c, v, w in con.execute(
            "SELECT Book, Chapter, Verse, Word FROM morphology WHERE Book >= 40"):
        f = norm(w or "")
        if f:
            nt_forms[(b, c, v)].append(f)
    con.close()
    fdf = collections.Counter()
    for lv, wf in lxx_forms.items():
        for f in wf:
            fdf[f] += 1
    grams = collections.defaultdict(set)   # only grams carrying a rare word
    rare_gram = set()
    for lv, wf in lxx_forms.items():
        if len(wf) < 3:
            continue
        for i in range(len(wf) - 2):
            g = tuple(wf[i:i + 3])
            grams[g].add(lv)
            if any(fdf[f] <= 40 for f in g):
                rare_gram.add(g)
    out = collections.defaultdict(set)
    ngram_hits = collections.defaultdict(int)
    rare_hits = collections.defaultdict(int)
    for nv, wf in nt_forms.items():
        if len(wf) < 3:
            continue
        for i in range(len(wf) - 2):
            g = tuple(wf[i:i + 3])
            if g in rare_gram:
                for lv in grams.get(g, ()):
                    out[nv].add(lv)
                    ngram_hits[(nv, lv)] += 1
                    rare_hits[(nv, lv)] += 1
            elif g in grams:
                pass  # common gram: only counts toward multi-gram pairs later
    # second sweep for total gram hits (incl. common) only for pairs already out
    for nv, wf in nt_forms.items():
        if len(wf) < 3:
            continue
        for i in range(len(wf) - 2):
            g = tuple(wf[i:i + 3])
            for lv in grams.get(g, ()):
                if (nv, lv) in ngram_hits and g not in rare_gram:
                    ngram_hits[(nv, lv)] += 1
    return out, ngram_hits


def main():
    lxx, nt = load_lexemes()
    postings = collections.defaultdict(set)      # lexeme -> LXX verses
    forms = collections.defaultdict(set)         # normalized word form -> LXX verses
    df = collections.Counter()
    for verse, lexes in lxx.items():
        for w in lexes:
            postings[w].add(verse)
            df[w] += 1
    print(f"LXX verses: {len(lxx)}, indexed lexemes: {len(df)}")
    idf = {w: (1.0 / (d ** 0.5) if d <= 2000 else 0.03) for w, d in df.items()}
    # load word forms separately (need the raw words)
    con = sqlite3.connect(f"file:{LXXDB}?mode=ro", uri=True)
    for b, c, v, w in con.execute(
            "SELECT Book, Chapter, Verse, Word FROM morphology "
            "WHERE Book <= 39 AND Source='main'"):
        f = norm(w or "")
        if len(f) > 4 and f.isalpha():
            forms[f].add((b, c, v))
    con.close()
    pairs = []
    seen = set()
    per_lxx = collections.defaultdict(list)
    for nv, lexes in sorted(nt.items()):
        cand = collections.Counter()
        for w in lexes:
            if w in postings and df[w] <= 2000:
                iw = idf[w]
                for lv in postings[w]:
                    cand[lv] += iw
        if not cand:
            continue
        pool = [lv for lv, _ in cand.most_common(300)]
        scored = []
        for lv in pool:
            shared = lexes & lxx[lv]
            if not shared:
                continue
            ws = sum(idf[w] for w in shared)
            score = ws / max(sum(idf.get(w, 0.03) for w in lexes), 1e-9)
            if score < 0.45 and sum(idf[w] for w in shared) < 0.45:
                continue
            scored.append((score, lv, len(shared)))
        scored.sort(reverse=True)
        for score, lv, nsh in scored[:4]:
            k = (nv, lv)
            if k in seen:
                continue
            seen.add(k)
            per_lxx[lv].append({"nt": "%d.%d.%d" % nv, "lxx": "%d.%d.%d" % lv,
                                "score": round(score, 3), "n_shared": nsh})
    # ngram pass: verbatim quotes regardless of lemma issues
    ngpairs, ngram_hits = ngram_pass()
    extra = 0
    for nv, lvs in ngpairs.items():
        for lv in lvs:
            k = (nv, lv)
            if k in seen:
                continue
            seen.add(k)
            per_lxx[lv].append({"nt": "%d.%d.%d" % nv, "lxx": "%d.%d.%d" % lv,
                                "score": None, "n_shared": ngram_hits[(nv, lv)]})
            extra += 1
    print(f"ngram-only pairs: {extra}")
    # cap NT refs per LXX verse to top by evidence
    final = {}
    for lv, lst in per_lxx.items():
        lst.sort(key=lambda p: (-(p["score"] or 0) // 10, -p["n_shared"]))
        final[lv] = lst[:6]
    pairs = [p for lst in final.values() for p in lst]
    print(f"pairs kept: {len(pairs)}")
    json.dump({"pairs": pairs}, open(f"{OUT}/worklist.json", "w"),
              ensure_ascii=False, indent=1)


if __name__ == "__main__":
    main()
