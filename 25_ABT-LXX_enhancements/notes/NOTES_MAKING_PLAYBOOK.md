# NOTES MAKING PLAYBOOK — how the ABT-LXX study-note layers are built

Master runbook for authoring, translating, verifying and applying the typed study-note system on
the six ABT-LXX .bible editions. Written 2026-12-15 after the C 🏛 lane landed. Read this before
any future expansion wave; per-type briefs (§2) carry the type-specific checklists, and
`NOTES_FEATURE_PLAN.md` is the chronicle of what was already done.

---

## 1. What exists today (post C-lane, per main edition)

| Type | Marker | Dir | EN notes | Anchored | One-line description |
|---|---|---|---|---|---|
| G | ⊕ `&#x2731;` | `notes/G/` | 8,080 | 8,007 word | Greek word study (meaning, LXX usage, Hebrew counterpart) |
| T | ✱ `&#x2731;`-family | — | 2,720 EN / 4,295 TC | — | translators' notes (why the rendering reads the way it does) |
| S | — (headings) | `section_summaries/` | 1,608 | — | section summaries attached to editorial headings |
| E | ✎ `&#x270E;` | `notes/E/` | 944 | — | grammar/syntax/idiom/translation-technique explanations |
| I | ❦ `&#x2766;` | `notes/I/` | 1,082 | word | imagery & figures (source world of every metaphor + modern parallel in 2nd ¶) |
| B | ⌂ `&#x2302;` | `notes/B/` | 575 | — | historical/geographical/archaeological backstory |
| H | ✧ | `notes/H/` | 477 | — | theological themes of the passage |
| D | ⇄ | `notes/D/` | 483 | — | concrete LXX–MT differences |
| C | 🏛 `&#x1F3DB;` | `notes/C/` | 663 | 658 word | customs & culture (ANE / Second-Temple / Greco-Roman) |
| P | ☦ `&#x2626;` | `notes/P/` | 275 | — | patristic reception (icon changed from ⛪ 2026-12-15) |
| V | ⧖ | `notes/V/` | 190 | — | Greek textual variants + Hebrew evidence behind the LXX |
| X | ✚ | `notes/X/` | 289 | — | NT use of the passage (LXX or MT) |
| U | ⚖ | `notes/U/` | 182 | — | units & measures with modern equivalents |
| F | ⧉ | `notes/F/` | 19 | — | LXX↔MT versification differences |

EN unique authored notes ≈ **17.6k** (13,240 typed per the USER_GUIDE total — that figure
excludes F's 19; everything incl. F + T 2,720 + S 1,608 = 13,259 + 4,328 ≈ 17.6k). Each main
edition also carries the type legends in Details. NET has 65k+ notes; the gap is the expansion
space (§11).

## 2. The two pipeline files — READ-ONLY for agents

- `notes/notes_lib.py` — type registry (`TYPES`: icon entity, legend per language, kinds) +
  `EDITIONS` (six .bible paths: `ABT-LXX[-TC|-SC][-a].bible` in `25_ABT-LXX_enhancements/`) +
  `books_for(kind=…)`, `sc()` (opencc t2s, only importable under `/usr/bin/python3`).
- `notes/build_notes.py` — CLI: `python3 build_notes.py <TYPE> check` then `<TYPE> apply`.
  Subagents **never** edit these files or any `.sqlite`/`.bible`; DB queries are read-only.
- Per-type briefs: `notes/P/AUTHORING_BRIEF.md`, `notes/_C_CULTURE_BRIEF.md`,
  `notes/_G_SATURATION_BRIEF.md`, `notes/_APOCRYPHA_BRIEF.md`, `notes/G/en/_TC_TRANSLATOR_BRIEF.md`.
  Write a new brief before authoring a new type (see §10 checklist).

## 3. Note JSON file format (every lane obeys this)

Path: `notes/<TYPE>/{en,tc}/<BOOK>.json`, BOOK = LXX book number as an ASCII filename.

```json
{
 "book": 18,
 "notes": [
  {"c": 31, "v": 1, "id": "C1", "wid": 448529, "note": "<p>…</p><p>…</p>…"}
 ]
```

Rules:
- `json.dumps(obj, ensure_ascii=False, indent=1)`, **no trailing newline**, UTF-8 no BOM.
- One note per (c, v); extra customs may use `C2`/`C3` style ids (distinct custom, never same word).
- `wid` omitted → verse-anchored. `wid` = morphologyLXX.sqlite main-stream WordID **directly**.
- Note body runs HTML: `<p>…</p>` paragraphs; `<i>` for Greek/Hebrew/translit/English-gloss;
  `<b>` for G-note headword. Greek and Hebrew script runs are **byte-verbatim from the DB** —
  copy, never retype (see §5).
- Hygiene bans (whole corpus): raw `&` (use `&amp;`), `<ref`/`<sup`/`<script`/`onclick(`/`bn(`,
  Cyrillic, Arabic-class look-alikes, tabs/CRLF/BOM, ASCII `"` in TC prose (fullwidth ，。；：「」 only),
  CJK inside script runs; EN prose no CJK/Cyrillic/Arabic.
- **NO-TRIM standing rule** (user directive): caps are drafting guides; comprehensive notes are
  never shortened — not B/H/E, not anything.

## 4. The `.bible` editions and where markers go

- Six editions: EN/TC/SC mains + `-a` alternates. `.bible` = MyBible-format sqlite with tables
  `Bible(Book,Chapter,Scripture)`, `VersesPlain`, `Verses`, `Notes(Book,Chapter,Verse,ID,Note)`, `Details`.
- Scripture carries verse markers `<vid id="vBOOK.CH.VV"…` (note the `v` prefix in the id — a
  regex trap) and word wrappers `<grk id="wlWID">` / `<heb …>` / `<en id="wlWID">` depending on
  edition (the current generation uses `grk`/`heb`/`en` classes; older builds used `.bible`
  variants — **always verify against the actual edition file**, not memory).
- Applied marker shape in Scripture:
  `<sup><ref onclick='bn(B, C, V, "C1")'>&#x1F3DB;</ref></sup>` — icon entity, then the id.
  Notes keys are (Book, Chapter, Verse, ID). ID is the `"C1"`-style string, **not** globally unique.
- `-a` editions: separate/disjoint wl-id space and **by design carry no typed-note lanes**
  (G/E/B/… apply 0 there) — they only carry legends + F/T-type material where relevant.

## 5. Databases, ids and mapping conventions (memorize before authoring)

- **Greek**: `21_new_lxx_updates/morphologyLXX.sqlite`, table `morphology(Book, Chapter, Verse,
  WordID, Word, FormattedWord, Lexeme, ...)`, filter `Source='main'` (586,991 rows; 'alternate'
  is the separate -a stream, do not mix). Order by `WordID` **within Book** (book first:
  `ORDER BY Book, WordID`; WordID is not unique across books). Join words with single spaces for
  quote-span checks.
- **Hebrew**: `21_new_lxx_updates/morphology.sqlite`, tables `morphology(Book, Chapter, Verse,
  Word, FormattedWord, Lexeme, …)` and `original(Book, Chapter, Verse, Scripture)` with
  `<heb>…</heb>` full-verse text — quote Hebrew spans from `original`, MT book/chapter/verse numbering.
- **Wid rule**: `.bible` `wl` ids == morphologyLXX main-stream WordIDs (verified, e.g. Dan 2:1
  WordID 601049+). Anchors must verify **wrapped in all three main editions** (display differs
  per edition → "display-gap" wids exist: the wid exists in the DB but is not wrapped in one
  edition). Verification snippet (paste into scripts):

  ```python
  # wrapped_in_all_three(b, ch, wid) -> bool
  for con in EDS:  # connections to the three main .bible files
      t = con.execute("SELECT Scripture FROM Bible WHERE Book=? AND Chapter=?", (b, ch)).fetchone()[0]
      if f'id="wl{wid}"' not in t:
          return False
  return True
  ```
  If a wid fails → re-anchor to a same-lexeme/phrase word that IS wrapped in all three, else
  omit `wid` (verse-anchor) with a one-line reason in the plan log.
- **Marvel/LXX book map** (morphologyLXX Book numbers): 1–17 canonical order (6=Josh, 11=1Kgs,
  13=1Chr, 15=Ezra, 16=Neh, 17=Esther), 18=Job, 19=Psalms, 20=Prov, 21=Qoh, 22=Song, 23=Isaiah,
  24=JerLXX, 25=Lam, 26=Ezek, 27=Dan OG, 28–39=The Twelve (32=Jonah, 34=Nahum, 39=Malachi),
  70=Bar, 73=Bel, 75=Sus, 77=1Esd, 79=EpJer, 80=Judith, 81–84=Macc 1–4, 87=Sir, 88=Tobit,
  89=Wis, 90=PsSol, 91=Odes.
- **MT mapping** (Hebrew DB Book numbers = MT order): LXX↔MT chapter/verse shifts are
  verse-specific facts; verify per note from the verse text, never by arithmetic. Known:
  Jonah 2:1=MT 1:17; Nah 2:1=MT 1:15; LXX Mal ch3 spans MT 3:19–4:6; JerLXX prose carries
  LXX→MT mapping (34→MT27, 36→MT29, 38→MT31, 39→MT32, 42→MT35, 43→MT36, 45→MT38, 51→MT44);
  Psalms Book 19 chapters = MT − 1 (Rahlfs); MT Eccl 5:2 sits behind LXX Qoh 5:1.
- **Psalms anchors**: validate verse-scoped, not chapter-scoped.

## 6. Script-run quoting conventions

- Hebrew: inside `{"…"}` braces (ASCII braces, braces are KEEP tokens); Greek: `<i>…</i>` runs.
  A quote run must be a **contiguous substring** of the DB verse text (no internal skips;
  starting mid-word also sloppy — fix). Non-contiguous or mangled runs are the #1 authoring
  defect class; see §9.
- The `– “"…"” –` intro around the LXX quote is an accepted corpus-wide pattern (do not
  "normalize" it away).
- Transliterations stay Latin (`mishteh`, `keshitah`); italic English glosses inside `<i>` are
  translated in TC for the newer lanes (C), kept byte-inline in the 25–31 group — both allowed;
  never mix conventions inside one note.
- Latin prose in EN notes (Herodotus, Plutarch, m./b. tractates) is fine; TC uses
  和合本-style refs (伯 31:17), Chinese names, fullwidth punctuation, ASCII digits.
- Legacy-lane quirk (do not "fix" wholesale): G/D/B/H/I TC runs may localize punctuation
  inside Greek runs (EN `φωνὴν, αὐτοῦ,` vs TC `，`). The strict run-equality battery (§8) is
  mandatory for NEW lanes; for legacy lanes compare normalized (strip punctuation from runs).

## 7. Applying — the pipeline

```
cd 25_ABT-LXX_enhancements/notes && /usr/bin/python3 build_notes.py <TYPE> check   # validates both lanes + anchors in all six editions
/usr/bin/python3 build_notes.py <TYPE> apply    # inserts markers + Notes rows; SC auto-derived via sc(); -a get 0
```

- check fails "en books != tc books" while a lane is empty — expected at wave start; do an
  EN-side standalone dry-run (anchors + validator) instead and proceed once TC mirrors land.
- apply writes `.bak-<TYPE>-<ts>` backups; prints per-edition counts + verify (refs vs rows,
  orphans). Post-apply verification: markers==rows per (Book,Chapter,Verse), per-book parity
  EN==TC==SC, SC == sc(TC) row-for-row.
- **Idempotency caveat (bit us twice)**: apply skips refreshing a Notes row when the marker
  already exists in Scripture. So: repairs made AFTER an apply must be mirrored directly into
  the edition Notes rows (UPDATE … WHERE key), not expected to flow through a re-apply.
- Legends in Details Information are the per-type one-liners from `TYPES` — when you change an
  icon or legend text, UPDATE Details across all six editions too (see the ☦ patch for the pattern).

## 8. The verification battery (run before check, after any edit)

Per note, compare EN↔TC elementwise:
1. keys `(c, v, id, wid)` (wid presence/absence included);
2. `<p>/<i>/<b>` tag-token sequence (regex `</?p>|<i>|</i>|<b>|</b>`);
3. ordered Greek `<i>`-runs (regex `<i>([^<]*[Ͱ-Ͽἀ-῿][^<]*)</i>`) — byte-equal for new lanes;
4. ordered braced-Hebrew runs `\{"([^{}"]*)\}` — byte-equal;
5. canonical bytes: `raw == json.dumps(json.load(f), ensure_ascii=False, indent=1)` and no trailing newline;
6. hygiene: the §3 bans; anchor battery: every wid wrapped in all three main editions;
   every touched Greek run is a byte-substring of the DB verse text; every touched Hebrew
   run byte-in `original` for the correctly mapped MT verse;
7. corpus-wide defect scan: `<i>…?…—…</i>` hedge fragments, `??`, ` ? —`, `{T` placeholders,
   Cyrillic/Arabic-class chars — italic runs that are quoted rhetorical questions are LEGAL
   (quoted speech); only hedge fragments are defects.

## 9. Defect taxonomy (found in the 2026 waves — grep patterns, fix pattern)

| Defect | Pattern | Fix |
|---|---|---|
| Unresolved template placeholder | `{T2}` `{T3}` | rewrite the English clause (DB-verified where Greek is named) |
| Mangled translit hedge | `<i>garbled? — better-latin</i>` | DB-verify the actual word; replace with byte-verbatim run + literal gloss |
| Broken citation hedge | `5:31? —`, `Chullin 44:4?` | verify (or fetch-source) → drop only `?` if right; drop cite, KEEP content if unverifiable (no-trim) |
| Non-contiguous quote | run skips DB words | re-quote as one contiguous span, or two runs joined with "—"; never allow internal skips |
| Space/marks inside Hebrew words | `לִ פְנֵי` | rebuild from `original` table bytes |
| Prose spliced inside a Greek run | TC `（參看…）。希臘文` inside `<i>` | rebuild: TC prose outside the runs, positions matching EN tag sequence |
| Wrong MT verse behind quote | quote absent from `original` | find the true MT verse by text; rebuild |
| apply-refresh gap | fixed Note ≠ edition row | direct UPDATE on edition Notes rows (see §7) |

Repair protocol: read the FULL note; DB-verify every replacement byte-for-byte before writing;
patch BOTH lanes identically (same runs; TC prose stays as-is around runs); recanonicalize;
re-run the battery for the touched books; log per-instance old→new→source.

## 10. Dispatching an authoring wave (the working pattern)

1. Register the type in `notes_lib.py` TYPES (icon entity `&#x…;`, legend en/tc/sc, kinds) — main
   session only (subagents are read-only on pipeline files).
2. Write the brief (`notes/_<X>_<NAME>_BRIEF.md`): note anatomy (4 fixed ¶), evidence streams by
   name, wid verification snippet (with the `v`-prefixed `<vid id>` gotcha), ids, hygiene, targets.
3. EN authoring: ≤6 concurrent agents, books grouped to balance load (Gen–Deut / Josh–2Chr /
   Ezra–Job / Ps–Jer / Lam–Oba / apocrypha / Twelve worked for C). Each agent: reads the brief +
   exemplar JSONs, queries DBs read-only, writes `notes/<TYPE>/en/*.json`, self-validates, reports
   per-book table + defect log. Scratch in /tmp only, nothing committed (25_ABT-LXX_enhancements/**
   is gitignored; NEVER commit).
4. Caller verification (you, the orchestrator): §8 battery + anchor battery → repair agents or
   inline fixes for any residue.
5. TC mirrors: one group per EN group; the brief includes the KEEP-token splicing design
   (tags + script runs byte-identical, translators only write Chinese between tokens), opencc
   s2t scan with the accepted-variant whitelist (準 台 吃 群 床 只 念 布 托 里 征 才 扎 核 注 峰 干 唇
   游 系 家 伙 回 克 刮 困 弦 纔 幹 臺 牀 喫 脣 羣 樁 僱 佔 …), no-ASCII-quotes rule, no-trim density
   floor (≥0.45× EN word-count in CJK chars).
6. `check` → `apply` → §7 post-apply verifications → USER_GUIDE row/detail + plan-log entry.
7. If the type needs an icon/legend change later: §7 legend pattern, §9-style in-prose sweep.

## 11. Expansion space (where the remaining ~48k could go)

Current gap vs NET 65k+: 13.2k typed per main edition. **The full expansion plan for the
Hebrew-OT + Greek-NT translation (ABT) lives at
`22_Translation_HebrewOT_GreekNT/NOTES_PLAN.md`** — it ports this system onto that edition and
adds the W ✡ / J 🕍 / R 🦅 / K 🔑 / A ∥ / M 🗺 / Y ⌖ lanes. Beyond that, proven high-yield
directions here, in the
order that has paid off:

1. **G ⊕ deepening (biggest headroom)**: currently ~150/book; `_G_SATURATION_BRIEF.md` targets
   content-word saturation — a second+third pass per book on every remaining lemma/word that
   carries the passage's weight (targeting +1.5–2× is realistic without noise).
2. **B ⌂ / H ✧ / E ✎ deepening**: currently 11/9/18 per book; every book has whole chapters these
   cover thinly (prose sections, visions, genealogies, cultic chapters).
3. **D ⇄ / V ⧖ widening**: 9/3.5 per book; the extractor-packet method (D) and the variants
   survey (V) can scale to fuller per-book coverage.
4. **New types still absent**: e.g. R rhetoric/style, N onomastics (names), G-eography notes,
   X-quotes corpus (inner-biblical quotation/allusion), L liturgy, ⌖ chronology — each needs the
   §10 launch (icon + legend + brief + wave). Suggest before launching; user approves scale (~600–900
   per type was the C decision).
5. **S summaries**: currently 1,608 section summaries; a finer-grained pass (per-paragraph
   headings) is possible but changes edition structure — bigger operation, ask first.

Wave economics observed: C = 7 EN agents (~120 notes each) + 6 TC mirror agents + 4 repair
agents; ~1.5M subagent tokens end-to-end. Budget similarly per ~650-note wave.

## 12. Golden rules (learned the hard way)

- Byte-verbatim script runs, verified against the DB, every time; nothing typed from memory.
- Both lanes always patched together; edition Notes rows updated directly for post-apply fixes.
- The `-a` editions are a different wl-id universe; never author typed-note lanes there.
- Never commit; everything under 25_ABT-LXX_enhancements is gitignored by design.
- Subagents: read-only on pipeline files and .sqlite/.bible, ≤6 concurrent, scratch in /tmp.
- NO-TRIM. Comprehensive beats capped, always (user directive, standing).
- opencc only via `/usr/bin/python3`; t2s fixpoint + skeleton check on every .bible conversion.
