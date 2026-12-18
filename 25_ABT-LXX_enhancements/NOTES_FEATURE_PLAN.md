# ABT-LXX Feature Notes Plan (all nine note types)

A roadmap for adding new note types to the six ABT-LXX `.bible` editions
(`ABT-LXX[-a].bible`, `ABT-LXX-TC[-a].bible`, `ABT-LXX-SC[-a].bible`).
This plan is written for future implementation — nothing here is applied yet.

The already-completed features it builds on:
- `T` — translators' notes (renamed from `N`), anchored with ⊕ superscripts
- `S` — section summaries, one per editorial heading; the heading itself is the
  clickable target: `<ref onclick='bn(B, C, V, "S1")'><u><b>…</b></u></ref>`
- `section_summaries/` pipeline (extract → author → convert t2s → check →
  apply) and its agent fan-out + validation patterns
- **Hebrew↔Greek word mapping** (`../word_mapping/deliverables/`, validated
  v2-gold 69/73): per-word MT↔LXX pairs with confidence flags, verse-link
  table with per-book versification diffs, alignment gaps tables, plus full
  `_alternate` variants for Joshua A / Judges A / Daniel Th
- **New morphology-DB columns:** `FormattedWord` + `Punctuation` (Swete-backed
  sentence marks, divine-name/verse-initial capitals) and `ClauseID` (82,325
  clause units with punctuation-anchored boundaries) in
  `../21_new_lxx_updates/morphologyLXX.sqlite`
- **GNT data in-house:** `../21_new_lxx_updates/morphology.sqlite` books 40–66
  (OGNT lineage) + apparatus documentation in `~/dev/greek-new-testament/`
  (`＝`/`＊`/`＋BHP/＋BYZ` signs with OGNT Mvar alternates)

---

## 1. Common infrastructure (build once, reuse for every type)

### 1.1 Note storage
- Same `Notes` table (key: Book, Chapter, Verse, ID). One letter prefix per
  type: e.g. `G1`, `V1`, `X1`, `D1`, `B1`, `H1`, `E1`, `P1`.
- Multiple notes of different types on the same verse are allowed (unique ID),
  but **only one superscript marker position per note** — see 1.2.
- Note body: single `<p>…</p>`, no HTML except inline tags Accord understands
  in existing notes (no markup beyond what we use today).

### 1.2 Anchor strategies (three levels)
1. **Verse-anchored** (default): superscript marker after the verse number,
   `<sup><ref onclick='bn(B, C, V, "G3")'>icon</ref></sup>`, same position and
   pattern as the existing ⊕ notes.
2. **Heading-anchored** (only for types that naturally belong to a section):
   either as part of the section-note (`S`) content or a second `ref` beside
   the heading — avoids marker clutter.
3. **Word-anchored** (unique capability of this project): the text is already
   word-tagged — `<en id="wl258871">…</en>` — so a note can attach after a
   specific word:
   `<en id="wl258871">word</en><sup><ref onclick='bn(B, C, V, "G12")'>icon</ref></sup>`.
   Requires the `V` in `bn(B, C, V, ID)` to remain the containing verse;
   verified during implementation.
4. **Clause-anchored** (new, for `E`): `ClauseID` in morphologyLXX.sqlite gives
   a verified clause unit (v2: punctuation-anchored, 82,325 clauses). Rendered
   as a word anchor on the *last word* of the clause span, or verse-level when
   the clause ≈ the verse; keeps `E`'s "difficult clause" notes pointing at the
   actual clause instead of the whole verse.

### 1.3 Icons and markers
One distinct icon per type, agreed before production so the marker alphabet is
not confusing at a glance. Initial proposal:

| type | prefix | icon | anchor level |
|---|---|---|---|
| Greek study / lexical | `G` | ① **confirmed 2026-12-14** | word + verse |
| Textual variants | `V` | ⧖ or 𝕍 TBD | verse |
| NT use/quote/echo | `X` | ✚ **confirmed 2026-12-14** | verse + heading |
| LXX–MT difference | `D` | ⇄ TBD | verse |
| Background / culture / history | `B` | ⌂ TBD | verse |
| Theology / theological vocabulary | `H` | ✧ TBD | verse |
| Exegetical (difficult clause) | `E` | ✎ TBD | verse |
| Patristic / reception | `P` | ☦ TBD | verse |
| Versification / order | `F` | ⧉ **confirmed 2026-12-14** | verse |

(Rejected 2026-12-14: reusing ⊕ for all superscript types.)

### 1.4 Edition coverage and language
- Every type applies to all six editions. As with summaries: author in
  English first, translate to Traditional Chinese, derive Simplified via the
  proven opencc fixpoint + overrides + skeleton-check converter.
- For **`G`** the authoring unit differs (Greek term centred) — TC/SC notes
  keep the Greek term untranslated and add the Chinese gloss.

### 1.5 Pipeline per type (mirrors `section_summaries`)
1. `extract_<type>.py` — build per-book work lists from
   `sections/<book>.json`, morphology DB, and .bible verse text (selectors per
   type, e.g. only verses cited by NT for `X`).
2. Agent fan-out to author `notes_<type>/<book>.json`:
   `{"book": N, "notes": [{"v": "B.C.V", "wid": <optional>, "id": "<type>1",
   "note": "…"}]}` — with the same validation gates as summaries
   (schema, coverage vs work list, length caps, no HTML, punctuation rules).
3. `convert_<type>_tc_to_sc.py` — same opencc machinery.
4. `build_<type>.py check|apply` — generalize `build_summaries.py`:
   edition table, idempotency ("already carries …"), backup/rollback, verify
   (marker count == Notes-row count, no orphan refs, type-specific gates).

### 1.6 Cross-type coordination rules
- One note type never duplicates another's content; the authoring prompts cite
  which other types already cover what (e.g. "do not restate MT/LXX
  differences; those are `D`'s domain").
- Ordering of multiple markers in one verse: note-position = order of
  insertion; same anchor-position types sort by ID letter then number.
- The `Details.Information` legend gains one line per applied type per edition
  (EN / 繁體 / 简体 wording, as done for `T`/`S`).

---

## 2. The nine types — scope, content, sources, volume

### 2.1 `G` — Greek study / lexical notes  ★ distinctive
- **Goal:** word/phrase-level notes on the actual Greek used by the LXX.
- **Content:** the Greek term (untranslated in TC/SC notes), gloss, why this
  rendering / what it would mean to a Greek reader, key parallels inside the
  LXX itself (Septuagintalisms), occasional NT tie-in (one line, cross-ref to
  `X` if a fuller note exists there).
- **Anchors:** word-level via `<en id="wl…">` for selected terms; verse-level
  for phrase-level notes.
- **Selection rule (per book):** (a) translation-technique terms in a fixed
  core list (e.g. Sabaoth, mercy-seat vocabulary, κύριος/ἄγγελος ranges,
  ὑπόδειγμα, κίνησις…), (b) rare hapax-like terms (≤ ~30× in the LXX),
  (c) phrases where the LXX's Greek is unusual. Target ≈ 2,000–4,000 notes
  total, not for every word row of the 623k.
- **Sources:** morphology DB (lemma + frequency); `hebrew_to_greek.mapping`
  now supplies which Hebrew term the Greek represents (with `Conf`), so
  translation-technique notes can state the MT↔LXX correspondence precisely;
  summaries already flag many LXX-idiom spots.

### 2.2 `V` — textual variant notes  ★ distinctive
- **Goal:** "the Greek here differs between witnesses" — ms. groups, Lucianic
  vs non-Lucianic, hexaplaric markers, agreements with DSS, and the two
  edition streams (Joshua A/Judges A, Tobit S, Daniel Th) which this project
  uniquely displays side by side.
- **Content:** Rahlfs main reading (what the file prints) vs alternatives;
  DSS/Hebrew-revising-VG agreements; one or two sentences, no Greek-only
  strings (translate readings into the note language when short).
- **Anchors:** verse-level, plus cross-edition notes in the -a files.
- **Volume:** focus on verses where variants are known to matter — estimate
  800–1,500.

### 2.3 `X` — NT use / quote / echo notes  ★ distinctive
- **Goal:** "NT cites/alludes to LXX here" — with the key detail: whether the
  NT follows the LXX reading against the MT.
- **Content:** NT reference + citation form (direct quote / allusion / echo /
  formula), whether Greek text = MT or = LXX, one line on significance.
- **Anchors:** verse-level; section-heading level for chapters that function
  as NT backbones (Isa 53, Ps 22, Lev 18 "love your neighbour").
- **Volume:** ~400–600 notes; verifiable against standard NT-quotation
  datasets, so quality-check is largely mechanical.
- **New leverage:** the GNT now lives in `../21_new_lxx_updates/morphology.sqlite`
  (books 40–66, OGNT lineage, Lexeme/MorphologyCode columns), and the OGNT
  critical-sign convention (＝ orthography, ＊ reading differs, ＋BHP/＋BYZ) is
  documented in `~/dev/greek-new-testament/`. Quote detection can be run
  lexeme-to-lexeme (strong-number overlap between the NT verse and LXX verse
  via `LexicalEntry`), and NT-vs-MT-vs-LXX reading comparisons reuse the same
  mapping tables — `X` extraction is close to mechanical.
- **Note:** for `G` notes that also mention NT usage, the `G` text must defer
  to `X` (one sentence + "see the ✚ note on this verse" style pointer in
  prose, no cross-ref tags).

### 2.4 `D` — LXX–MT difference notes
- **Goal:** verse-level "Greek represents X where the Hebrew has Y" for
  substantive, readable differences — additions, omissions, shifts, different
  numbers/names/lists.
- **Boundary with `S`:** summaries describe them per *section*; `D` is per
  *verse* where the difference matters for reading the LXX alone.
- **Dependency:** **ready.** D work lists are now direct SQL against the
  mapping deliverables:
  - `stage2_alignments.sqlite.gaps` Side='G' (100,670 Greek words with no MT
    counterpart in their alignment group) → *addition / insertion* candidates;
  - `gaps` Side='H' (45,593 Hebrew words the LXX left unrendered) →
    *omission* candidates;
  - low-`Conf` bands in `hebrew_to_greek.mapping` (~23k rows below Conf 48)
    → *rendering shift* candidates;
  - verse-pair similarity in `stage1b_verse_pairs.verse_links` filters whole
    verses whose Greek departs from the MT.
  The extraction script ranks these into a human/agent-reviewed short list —
  the substantive-difference judgement stays editorial, the discovery is
  mechanical.
- **Volume:** estimate 1,000–2,000; do the majors first (Genesis–4 Kingdoms,
  Isaiah, Jeremiah, Minor Prophets, Daniel/Esther/Job).

### 2.5 `B` — background / culture / history
- **Goal:** ANE + Hellenistic world behind the text: peoples, empires,
  customs, geography, measurements/currency, festivals, city institutions,
  dating systems (Seleucid era, archons), food, clothing, warfare.
- **Selection:** proper nouns and practices a modern reader cannot be assumed
  to know; avoid restating information already in translators' notes or
  summaries.
- **Volume:** largest single pass — 3,000–6,000; authoring prompt needs a
  strict "only when genuinely unobvious" gate to avoid trivia.

### 2.6 `H` — theology / theological vocabulary
- **Goal:** the LXX as a theological document: translation technique for
  divine names (kyrios, theos, Sabaoth, theosebeia…), covenant and mercy-seat
  vocabulary, spirit/soul/flesh ranges, wisdom vocabulary, angelology,
  "the nations" and eschatology in the Prophets.
- **Form:** mostly recurring-key notes (one polished note per key term, linked
  textually where it recurs) + passage-level theology notes on milestone
  verses. Recurring terms should be written once and re-used verbatim so the
  TC/SC translations stay consistent.
- **Volume:** few hundred distinct notes, hundreds of anchor points.

### 2.7 `E` — exegetical notes on difficult clauses
- **Goal:** parsing / structure / alternate rendering for genuinely hard
  clauses (Hebraisms in the Greek, doublets, obscure constructions — much of
  the LXX!) with a plain-reading restatement.
- **Selection:** flagged by morphology (unusual syntax) + author-agent
  judgement; a "difficult clauses" work list is extractable before writing.
- **Volume:** 1,500–3,000.

### 2.8 `P` — patristic / reception notes
- **Goal:** how early Jewish and Christian readers used the LXX text here
  (church lectionary, cited by fathers, theological reception, DSS/Hecataeus/
  Philo/Flavius Josephus usage where apt).
- **Selection:** milestone passages only; strictly accurate attributions;
  short quotes with author + work.
- **Volume:** 500–1,000 anchors reusing ~300 written notes.

### 2.9 `F` — versification / order notes
- **Goal:** LXX vs MT verse/chapter numbering and book-order differences
  (Esther additions, Daniel Th arrangement, Job/Jeremiah shorter, Ps 9-10/
  114-115, 1 Kgdms ch. 16-18 doublets, 4 Kingdoms numbering).
- **Form:** short, mechanical, factual — largely derivable from tables; strong
  candidate for **script-generated** notes + light agent polishing rather than
  free authoring.
- **Data ready:** `stage1b_verse_pairs.sqlite.verse_links` (23,464 links:
  18,188 LXX↔MT identity pairs, 4,947 exception pairs = numbering/order
  shifts, 329 MT-without-LXX) plus `greek_only` (215 verses) is the per-book
  versification map itself; the exception verses cluster by book and give
  exactly the `F`-note targets (Ps 9/10, 4 Kingdoms numbering, Jeremiah
  contraction, Esther additions, Job/Jeremiah shorter). Alternate-stream books
  (Joshua A, Judges A, Daniel Th) have their own `verse_links` variant.
  `../11_end-users_files/MyBible/ezra_nehemiah_esdras_versification.md` covers
  the Ezra-Nehemiah/Esdras case. `F` notes can be generated: per book, if any
  exception/greek_only links exist → one note per differing range.
- **Volume:** a few hundred; cheap.

---

## 3. Proposed rollout order

| phase | types | why first |
|---|---|---|
| 0 | — | ~~mapping verification~~ **done** (`../word_mapping/`, §4); only the `F` versification summary export remains |
| 1 | `F`, `X` | cheap + independently verifiable; proves per-type pipeline end-to-end; `F` runs straight off `verse_links`, `X` off the in-house GNT data |
| 2 | `G` | flagship differentiator (word-anchored); needs morphology-based work lists |
| 3 | `V` | builds on the completed mapping + edition awareness |
| 4 | `D` | extraction is now a ranking query over `gaps` + `Conf` (§2.4) |
| 5 | `E`, `H` | authoring-heavy; biggest token cost, best done with fixed core lists |
| 6 | `B` | largest volume; run last (or in chunks per book) once patterns stabilise |
| 7 | `P` | smallest audience; reuse the polished terminology from earlier phases |

Each phase: author EN → validate → translate TC → convert SC → `check` →
`apply` → verify → update README tables — the complete `section_summaries`
recipe, re-run per type.

## 4. Prerequisite foundation work (before `D`/`G`/`V`) — COMPLETE

The verification pass the original plan anticipated has been done
(`../word_mapping/`, gold-validated v2 at 69/73 books, published as
[accordbible/mapping-hebrew-bible-greek-septuagint](https://github.com/accordbible/mapping-hebrew-bible-greek-septuagint)).
Available deliverables, all with `_alternate` variants for Joshua A / Judges A
/ Daniel Th:

| table | rows | what it gives |
|---|---|---|
| `hebrew_to_greek.sqlite` `mapping` | 450,418 | MT word → LXX word, `Conf` per pair |
| `greek_to_hebrew.sqlite` `mapping` | 482,791 | reverse direction |
| `stage2_alignments.sqlite` `pairs` | 405,059 | best-aligned pairs, `MoveType`, `Score` |
| `stage2_alignments.sqlite` `gaps` | 146,263 | G-side 100,670 (Greek-only) / H-side 45,593 (unrendered MT) |
| `stage1b_verse_pairs.sqlite` `verse_links` | 23,464 | LXX↔MT verse map: 18,188 identity / 4,947 exception / 329 MT-only |

Residual tasks (small, absorbed into phase 1 rather than blocking):
- export a **per-book versification summary** from `verse_links` (the `F`
  generator consumes it);
- define the `D` ranking query over gaps+Conf (phase-start of `D`);
- one-off check that book numbering in the mapping tables (Marvel codes) joins
  cleanly to the `.bible` book numbering used by note anchors.

## 5. Decisions (settled 2026-12-14 unless noted)

1. **Marker icons** — settled: one distinct icon per type per §1.3. Exact
   glyph for each type is confirmed at that type's phase start (`F`/`X` first).
2. **Word-anchored markers for `G`** — settled: **adopt** word anchors via
   `<en id="wl…">`; containing-verse `bn()` behaviour verified during
   implementation; phrase-level `G` notes fall back to verse-level.
3. **Cross-edition content in `-a` files** — settled: **yes**, `V`/`F`/`D`
   notes there cite the alternate streams using the `_alternate` mapping
   deliverables.
4. **Volume caps per type** — settled (2026-12-14): **no hard limit**; every
   genuinely-qualifying verse/word gets a note regardless of count. Real list
   sizes are still shown before authoring so the totals stay transparent.
5. **Enrich existing `T` notes later?** — settled (2026-12-14): **yes**, go
   back and update/augment the old `T` notes once later phases produce
   knowledge relevant to them (especially after `D`), at the timing judged
   appropriate.
6. **Git strategy** — settled: **one commit per phase/type**.

## 6. Risks / known constraints

- **Note density vs readability:** with 4 types live on one verse, the
  superscript chain grows; mitigation per 1.3 (word anchors for `G`, heading
  anchors for `X`, and an agreed icon alphabet).
- **Renderer support:** all tags/behaviours must stay within what Accord and
  the MyBible-side exports already demonstrate working (bn()/luV()/vid/en).
- **Consistency across 9 types × 6 editions:** a shared terminology sheet
  (term → approved EN/TC/SC renderings) is maintained per phase and reused
  (exactly how summaries_tc/summaries_sc stays in sync).
- **Idempotency/backups:** every apply backs up all six DBs; check mode must
  show "already carries" rather than double-insert when re-run.
- 2026-12-15: Master runbook written — `notes/NOTES_MAKING_PLAYBOOK.md`. Future expansion waves start there.
