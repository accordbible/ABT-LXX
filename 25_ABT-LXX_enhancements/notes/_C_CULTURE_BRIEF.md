# C 🏛 Customs & Culture notes — AUTHORING BRIEF

Approved by user 2026-12-15: new type **C (🏛 `&#x1F3DB;`)**, ~600–900 notes corpus-wide
across all 54 books (39 canon + 15 apocrypha), **word-anchored at the culturally rich word**.

## Purpose

Open a culturally rich word — levirate obligation, the sandal ceremony of Ruth 4, wailing
mourners, symposium reclining, covenant-ratification rites, adoption, patronage, phylacteries,
festival procedure, city-gate justice, salt covenant, threshold custom — and the 🏛 marker sits
right at the word; the note explains **how the practice actually worked**.

## Note anatomy (in order, `<p>` per element, no-trim — write fully)

1. **What the custom/institution was** — step by step if procedural. Name its world:
   Ancient Near Eastern (Mesopotamian • Ugaritic • Egyptian), Second-Temple Jewish,
   or Greco-Roman — say which, and when relevant, where the LXX context sits between them.
2. **Who attests it** — named evidence streams (same standard as B notes): Hebrew Bible
   parallels, ANE law codes & steles (LH, MA, Eshnunna, Hittite treaties), Ugaritic texts,
   Herodotus/Thucydides/Demosthenes/Cicero/Plutarch, Mishnah/Talmud, papyri
   (e.g. BGU, P.Oxy.), archaeology/epigraphy. One line per stream; do not vague-hand-wave.
3. **How the LXX wording reflects or adjusts it** — quote the Greek **byte-verbatim** from
   the morphology DB; note any LXX-only wording choice that touches the custom
   (e.g. Greek terms chosen for Hebrew institutions). If the Hebrew underlies it, cite the
   Hebrew **byte-verbatim** with its meaning.
4. **Modern parallel** — mandatory (one crisp analogy that makes it land for a modern reader).

Keep ⊙ G lane division of labor: G notes own *lexical* depth (meaning, LXX-wide usage,
count claims). C notes own *the practice*. Where a G note exists on the same word, complement
it, don't repeat its lexical statistics; you may say "cf. the ⊕ note here".

## Anchoring (critical)

- **Primary = word-anchored at the culturally loaded word**: `"wid": <WordID>`.
- WordIDs (wid) come from `21_new_lxx_updates/morphologyLXX.sqlite`, table `morphology`,
  `WHERE Book=? AND Chapter=? AND Verse=?` (Marvel book numbers: 1=Gen … 27=Dan OG, 70=Bar,
  73=Bel, 75=Sus, 77=1Esd, 79=EpJer, 80=Judith, 81–84=Macc 1–4, 87=Sir, 88=Tobit, 89=Wis,
  90=PsSol, 91=Odes). `wid` = the DB WordID **directly** (no offset math).
- **MANDATORY verify**: the wid must be wrapped in the display of ALL THREE main editions.
  Run this snippet for each candidate wid before writing it (replace WID/BOOK/CH):
  ```python
  import sqlite3, re
  BASE="25_ABT-LXX_enhancements"
  def wrapped(book,ch,v,wid):
      out={}
      for ed in ("ABT-LXX.bible","ABT-LXX-TC.bible","ABT-LXX-SC.bible"):
          con=sqlite3.connect(f"file:{BASE}/{ed}?mode=ro",uri=True)
          t=con.execute("SELECT Scripture FROM Bible WHERE Book=? AND Chapter=?",(book,ch)).fetchone()[0]
          ms=list(re.finditer(r'<vid id="%d\.%d\.(\d+)"'%(book,ch),t))
          for i,m in enumerate(ms):
              if int(m.group(1))!=v: continue
              end=ms[i+1].start() if i+1<len(ms) else len(t)
              out[ed]=wid in [int(x) for x in re.findall(r'<en id="wl(\d+)">',t[m.start():end])]
              break
      return out
  print(wrapped(BOOK,CH,VERSE,WID))  # all three must be True, else drop the wid
  ```
  If any edition returns False → **omit wid entirely** (`{"c":…,"v":…,"id":"C1","note":…}` —
  verse-anchored). Do NOT substitute a different wid.
- ≤1 C note per (chapter,verse) by default, id `C1`. Only where **two or more genuinely
  distinct rich customs** share one verse: `C1`, `C2` (max `C3`). Never two notes on the same word.

## File format (exact)

Per book: `notes/C/en/<book>.json` (or `notes/C/tc/<book>.json` for TC mirror agents):
```json
{"book": 4,
 "notes": [
  {"c": 25, "v": 5, "id": "C1", "wid": 94121, "note": "<p>…</p><p>…</p>"},
  {"c": 25, "v": 8, "id": "C1", "note": "<p>…</p>"}
 ]}
```
- 1-space indent, **no trailing newline**. UTF-8, `ensure_ascii=False`.
- No "stream" key (default main). Existing file → APPEND notes to the `notes` array; if the
  file pre-exists with other content, preserve notes bytes you don't touch.

## Hygiene rules (violations = rework)

- NO-TRIM (user directive): never shorten content to hit targets; targets are floors/guides.
- TC lane: Traditional Chinese only — the accepted character variants whitelist applies
  (準 台 吃 群 床 只 念 布 托 里 征 才 扎 核 注 峰 干 唇 游 系 家 伙 回 克 刮 困 弦 …); no simplified chars otherwise.
- No raw `&` (use `&amp;`); no `<ref`, `<sup`, `<script`, `onclick`, no `bn(`; no CRLF, no tabs, no BOM.
- **No Cyrillic; no Arabic characters** — when typing Greek, copy bytes from the DB
  (Word/FormattedWord columns). Never retype accented Greek from memory, and never let any
  Arabic-script character stand for a Greek/Hebrew letter. Hebrew: copy byte-verbatim from
  `21_new_lxx_updates/morphology.sqlite` (MT numbering there — mind LXX↔MT shifts) or use
  no Hebrew if you cannot verify.
- EN lane: no CJK characters.
- Greek/Hebrew quotes are **byte-verified**: verifier will diff them against the DBs.

## Target distribution (EN wave; TC mirrors follow)

Per-group per-book targets are in each group's dispatch brief; corpus target ~700 EN notes
(±15%). A book with no culture-dense verse may get 0 notes for that group — honest zeros.
