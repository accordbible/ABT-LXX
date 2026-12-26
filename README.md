# ABT-LXX

**Accord Bible Translation — Septuagint (Rahlfs 1935), English** (Chinese: **同心聖經七十士譯本** / **同心圣经七十士译本**). A complete English translation
of the entire Septuagint — all 54 books of Alfred Rahlfs' standard 1935 edition, *including* the
deuterocanonical books — with word-level Greek alignment, 13 types of study notes (17,587 notes),
section headings, paragraph and poetic lineation, published as BibleMate `.bible` files for the
[AccordBible](https://accordbible.org) / [BibleMate AI](https://github.com/eliranwong/biblemate)
ecosystem.

**Editions:**
- English: <https://github.com/accordbible/ABT-LXX> *(this repository)*
- Traditional Chinese (繁體中文 · 同心聖經七十士譯本): <https://github.com/accordbible/ABT-LXX-TC>
- Simplified Chinese (简体中文 · 同心圣经七十士译本): <https://github.com/accordbible/ABT-LXX-SC>

**Version 1.1 · 2026-12-26**
**Translation:** Eliran Wong; assisted by multiple AI models
**Source project:** <https://github.com/accordbible/greek-septuagint> (enhancement features of the
Greek text — morphology, lexicon, transliteration, pronunciation, versification layers — live there)

---

## Downloads

| File | What it is | Books / verses | Notes |
| --- | --- | --- | --- |
| [`ABT-LXX.bible`](ABT-LXX.bible) | **The study edition** (recommended): modern English, refined for reading, with all 13 note types | 54 books · 28,861 verses | 17,587 |
| [`ABT-LXX-a.bible`](ABT-LXX-a.bible) | The alternate Greek text as its own book set: Joshua A, Judges A, Tobit S, Daniel (Theodotion), Susanna (Th), Bel (Th) | 6 texts · 1,475 verses | 204 |
| [`ABT-LXX-literal.bible`](ABT-LXX-literal.bible) | The literal register: the same translation in its plainer, closer-to-the-wording form, plain translator notes only | 54 books · 28,861 verses | 2,720 |
| [`ABT-LXX-literal-a.bible`](ABT-LXX-literal-a.bible) | Literal register of the alternate text | 6 texts · 1,475 verses | 110 |

Load a `.bible` file in the AccordBible app or a BibleMate-compatible reader. Chinese editions
(Traditional / Simplified) live in the sibling repositories
[ABT-LXX-TC](https://github.com/accordbible/ABT-LXX-TC) and
[ABT-LXX-SC](https://github.com/accordbible/ABT-LXX-SC) — documentation in Chinese there:
`README-TC.md` (繁體中文) and `README-SC.md` (简体中文).

## What makes this edition different

**Complete, and honest about it.** Genesis through 4 Maccabees, Psalms of Solomon and the Odes —
28,861 verses in the main text, 1,475 verses of alternate Greek readings beside them in their own
file, not as footnotes. No verse of the Greek was dropped, and no verse was invented. The five
verses absent from the source (Exod 25:6, 32:9, 35:8, 35:15, 40:7) are marked with notes explaining
why.

**Word-level alignment, verified.** Every English span carries a `<en id="wl…">` tag linking it to
the exact Greek word it renders (623,693 morphology rows). Tap a word in AccordBible and you are at
the Greek word itself — its form, lexeme and English sense-per-occurrence.

**A Septuagint reading stays a Septuagint reading.** Three fixed choices governed the whole
translation: (1) *this Greek* — a stiff sentence stays when the stiffness is the Greek (Genesis 1:2
says "the earth was invisible and unformed", because Rahlfs' Greek says so); (2) *one glossary* —
ψυχή stays *life*, distinct from ζωή *living*; ναός, ἱερόν and ἁγίασμα stay three words; the four
ἀκούω-family verbs stay four English verbs; (3) *the alternate text is its own text*.

**Claims, checked (as of 15 Dec 2026).** We state these carefully and welcome correction:

- We believe this is **the first complete, freely-licensed English translation of the Septuagint
  released as an open digital edition with word-level alignment and comprehensive study notes.**
  Earlier complete English LXX translations exist — Charles Thomson (1808) and Sir Lancelot Brenton
  (1851), both public domain but in dated English — and the *New English Translation of the
  Septuagint* (2007) is a valuable scholarly work whose electronic edition is copyrighted and not
  redistributable.
- We believe this project's Chinese editions ([ABT-LXX-TC](https://github.com/accordbible/ABT-LXX-TC),
  [ABT-LXX-SC](https://github.com/accordbible/ABT-LXX-SC)) are **the first complete Traditional and
  Simplified Chinese translations of the full Septuagint, made directly from the Greek text.**
  As of December 2026 the nearest comparable project (彭國瑋譯本, <https://bible.ptpnm.org>) has
  published seven LXX books and is ongoing; other online Chinese LXX material is a Chinese rendering
  of Brenton's English or covers only parts of the corpus.
- We believe it is **the first Septuagint edition in any language carrying a comparable
  categorized study-note system** (17,587 notes in one edition).

## The base text comes first

The translation rests on a deliberately deep scholarly layer, built since 2017:

- **Greek base:** Alfred Rahlfs' *Septuaginta* (1935), in the CATSS/CCAT computer form
  (TLG-derived, verified by CATSS towards the Göttingen editions), with morphology corrections by
  James Tauber and David Troidl.
- **One word, one row.** 623,693 morphology rows — form, lemma, parse, transliteration,
  pronunciation, English gloss and English sense-in-context (`Interlinear`) for every word of the
  main text and the alternate texts together.
- **Corrected morphology sources.** The word-level data shipped in these editions comes from the
  project's corrected tables (Marvel/BibleMate review), not from raw pipeline output.

## How the translation was made

- Sentence-parallel: a sentence in the Greek is a sentence in the English; καί opens with "And".
- Modern register: no thee, no thou, no unto; lists stay lists; quoted speech is marked out to
  three levels of nesting and required to come out even across every chapter.
- Names: modern English forms readers know (David, Moses, Joshua son of Nun), with the Greek puns
  kept where the Greek makes a pun (mane, phares, thekel).
- Poetry keeps its lineation: each verse indented, further lines breaking at sentence
  punctuation of this English.
- Machine-assisted, not machine-translated: the Greek was translated book by book under fixed
  written principles, then packaged through the project's verification pipeline (verse inventory
  keys checked before and after; headwords, tags, line breaks and note ids each their own record).

## How words are mapped to the Greek

Every rendered English span is wrapped as `<en id="wlWORDID">…</en>`. The number is a WordID from
the project's morphology table — 623,693 rows covering the main text and the alternate texts — and
the *same* number fills that word's `Translation` column in the table, so one mapping exists and
one place corrects it. (`wl` is this Septuagint's id scheme, deliberately not Strong's.)

Rules you will see in the text:

- One tag may hold several English words rendering one Greek word. A single WordID may also appear
  twice in a verse when its English is split around other words ("Let" … "come to be" for one verb);
  a poetry line break re-opens the tag on the same WordID, so the mapping survives.
- Greek the English does not render — normally the article — gets no tag and an empty
  `Translation` cell. Punctuation sits outside the tags except a mark between two words owned by
  the same Greek word.
- The assignment was done verse by verse against the interlinear senses and the lexicon glosses,
  with a fixed order of work: multiword phrases locked first; content words matched left to right;
  a swap check drops any hit whose English word is also another nearby Greek word's sense;
  then articles, prepositions, conjunctions (καί before δέ), copulas and helpers ("Let", "shall",
  "will") take their own words; leftovers join the nearest owned word.
- Check that governs the write: **stripping the tags must rebuild the English verse exactly**.
  The builder refuses to save if any of the 28,861 main or 1,475 alternate verses fails. On the
  final build, 522,297 morphology rows carry a translation; the empty rows are by design
  (the article).

## How the headings, paragraphs and poetry lines were made

All three are editorial, made from *this translation's own English* — and in the Chinese editions
from the corresponding Chinese. Outlines from Hebrew-based Bibles were deliberately refused: they
attach a different text's subject to a different verse.

**Headings** (1,608 across 1,136 chapters; 288 chapters have more than one): a second pass that
opens a new section at the subject-change formulas of this translation — "these are the
generations", "the word of the Lord", "it happened", a new "If…" case in the law books, and each
"And God said, Let" in Genesis 1. Genesis 1 therefore has **nine** headings, one per act of speech.
Titles name the act, not the sentence: "God made the sky and the earth" → "The Making of the Sky
and the Earth"; "Abraam died" → "The Death of Abraam"; the refrain of Psalm 23 → "The King of
Glory". The alternate text carries 94 headings over its 52 chapters.

**Paragraphs**: a new paragraph opens at the scene-change formulas of this English
(`<br><br>`); continuing speech stays in one paragraph.

**Poetry** (Job, Psalms, Proverbs, the Song, Lamentations, Sirach, Wisdom, Psalms of Solomon, the
Odes): each verse starts an indented line, and a further line begins after `. ? ! ;` of this
English when the mark sits outside quotation marks. The line breaks are placed *inside* the
`<verse>` element — where a reader's app draws them — with `&emsp;&emsp;` indentation. The 555
breaks that originally sat inside a word tag were repaired by closing the tag before the break and
re-opening it on the next line with the same WordID, so the word-to-Greek mapping is unchanged
everywhere. Psalm superscriptions stay on the verse-number line.

## The 13 note types (Study edition, ABT-LXX.bible)

| | Type | Notes |
| --- | --- | --- |
| ⊕ | G — Greek word study (word-level, tap the word) | 8,080 |
| ✱ | T — translators' notes | 2,720 |
| ❦ | I — imagery & figures of speech, with a modern parallel | 1,082 |
| ✎ | E — grammar, syntax, idiom & translation technique | 944 |
| 🏛 | C — customs & culture (ANE · Second-Temple · Greco-Roman), with modern parallels | 663 |
| ⌂ | B — historical, geographical & archaeological backstory | 575 |
| ⇄ | D — LXX ↔ Hebrew (MT) textual differences | 483 |
| ✧ | H — theological themes | 477 |
| ☦ | P — patristic & early Jewish reception | 275 |
| ✚ | X — New Testament use of this passage | 289 |
| ⧖ | V — Greek textual variants & Hebrew readings behind the LXX | 190 |
| ⚖ | U — units, measures & money, with modern equivalents | 182 |
| ⧉ | F — LXX ↔ HB versification differences | 19 |
| — | S — section summaries (tap a section heading) | 1,608 |

The icon legend is built into each file (Details ▸ Information), so the same notes read correctly
in every app that shows them.

## Studying with the Hebrew

- The **G ⊕ word-study notes** quote the Hebrew counterpart of the Greek word, byte-exact.
- The **D ⇄ notes** report LXX ↔ MT differences verse by verse — additions, omissions, word
  order, and the alternative Hebrew vorlage the Septuagint appears to reflect.
- The **V ⧖ notes** bring Dead Sea Scrolls and ancient-version readings behind the Greek.
- The **X ✚ notes** show how the New Testament cites each passage — and whether it follows the
  Septuagint or the Hebrew.
- Via [BibleMate AI](https://github.com/eliranwong/biblemate) the word tags connect to parallel
  Greek-morphology, Hebrew and lexicon data for cross-language study.

## The road here — built, audited, refined

This edition did not appear in one pass. Here is every stage, with what was checked at each.

**1 · The data foundation (2017–2026).** The Septuagint's 623,693 Greek words were given a
permanent `WordID` each, then lexeme and parsing (CCAT codes with James Tauber's patches),
SBL transliteration, pronunciation, gloss and lexicon — one morphology table the whole project
runs on.

**2 · The literal translation.** The Greek was translated **book by book** under three fixed
choices and an early glossary; ~2,770 verse-level translators' notes were written alongside. The
plain text was finished *before* any tagging began.

**3 · Packaging and word tagging.** Every English word was tied to its Greek `WordID`
(`<en id="wl…">`), headings and poetry lineation generated from this English (see the section
above), each recorded as its own dataset.

**4 · Audit 1 — names (December 2026).** A reader spotted `Iouda` where `Judah` belongs; a
systematic sweep of ~4,900 capitalised strings plus a morphology cross-check produced **113
Greek-form → English-form name fixes** (Elias→Elijah, Hierosolyma→Jerusalem, Iermias→Jeremiah…)
applied across the files and glosses.

**5 · Audit 2 — interlinear senses.** Statistical comparison found glosses sitting on neighbouring
words; **545 swaps** corrected — and the same defect was traced into the word tags, which
triggered Audit 3.

**6 · Audit 3 — the full alignment audit (December 2026).** A simple statistical flag marked
7,596 verses (25%) as suspect; 98% of flagged verses confirmed wrong, so a corpus-wide re-review
was run: a language model reviewed every verse batch by batch, every change validated by code and
logged. **Pass 1 moved 215,782 English words to their correct Greek word across 27,569 verses;
Pass 2 and Pass 3 moved progressively less (0.48%, then 0.21%) until samples converged.** After
each pass an independent verifier proved the English text unchanged, every tag id valid, the
display tags identical to the verse-table tags, `Translation` equal to the tag spans, and SQLite
integrity `ok`. Honest limit: this proves consistency and unchanged text, not human-verified
correctness of each judgement — which is why the work was measured on random samples and stopped
only when a further pass would move ~0.1%. The original build script was then **deleted** so the
first, wrong mapping can never be rebuilt; the audited files are the master.

**7 · The refined edition.** A reading edition was layered on: a pilot of 8 passages (219 verses)
signed off before scaling; all 30,336 verses smoothed (1,108 unchanged / 23,197 light / 6,031
heavy) under a style guide that never touches what the Greek says; an independent drift review of
1,090 high-risk verses caught 42 issues; readability improved (Flesch-Kincaid grade 7.82 → 6.98;
all lists, measures and numbers kept); the word mapping was re-verified for the refined text and
the residual mismatch in a 752-verse sample was **0.26%** — then applied. Every verification ran
to **zero differences**.

**8 · The study-note program.** The 13 typed note lanes above (17,587 notes in this file) were
authored wave by wave, each wave passing a verification battery — note ids, tag sequences,
original-language runs byte-verified against the morphology table, verse anchors proven to exist
in every edition, hygiene rules — before anything shipped.

**9 · The Chinese editions.** The Traditional Chinese edition was translated directly from the
Greek with the same fixed principles; all 19,162 notes were mirrored into Chinese under the same
verification batteries; the Simplified edition was produced by a standardised, repeatedly
verified conversion (not a blind code-point flip).

**10 · Audit 4 — BDAG/LSJ lexical & tag-alignment audit (v1.1, December 2026).** An automated
lexicon audit scanned all 623,693 Greek-to-English mappings against **BDAG** and **LSJ**,
flagging 272 candidates. Direct lexicon verification proved 245 (90.1%) were harmless split-span
export artifacts (0 actual consecutive duplicates in plain text) and confirmed **27 English
lexical/alignment improvements** plus **1 cross-edition alignment** (`Gen 8:11` `κάρφος` →
*olive leaf sprig*, surfaced alongside the Traditional Chinese audit) — **28 English updates
across 26 verses** (`22` in `ABT-LXX.bible`, `4` in `ABT-LXX-a.bible`) plus `1` morphology-only
gloss (`2 Sam 16:6`), removing residual Hebrew MT bleed, fixing voice/syntax, and harmonizing
with `ABT-LXX-TC v1.1`. Full case-by-case review and before/after diffs:
[`LEXICAL_AUDIT_v1.1.md`](LEXICAL_AUDIT_v1.1.md).

## License

You may freely distribute this edition **digitally** with proper credit and attribution under the license below. For **printed publishing** (or commercial use), please contact Eliran Wong at <support@gospelchurch.org> for permission.

<a href="https://github.com/accordbible/ABT-LXX">Accord Bible Translation - Septuagint</a> © 2026 by <a href="https://github.com/accordbible">Eliran Wong</a> is licensed under <a href="https://creativecommons.org/licenses/by-nc-sa/4.0/">Creative Commons Attribution-NonCommercial-ShareAlike 4.0 International</a><img src="https://mirrors.creativecommons.org/presskit/icons/cc.svg" alt="" style="max-width: 1em;max-height:1em;margin-left: .2em;"><img src="https://mirrors.creativecommons.org/presskit/icons/by.svg" alt="" style="max-width: 1em;max-height:1em;margin-left: .2em;"><img src="https://mirrors.creativecommons.org/presskit/icons/nc.svg" alt="" style="max-width: 1em;max-height:1em;margin-left: .2em;"><img src="https://mirrors.creativecommons.org/presskit/icons/sa.svg" alt="" style="max-width: 1em;max-height:1em;margin-left: .2em;">

See [LICENSE.md](LICENSE.md) for full details.

Base text acknowledgment: CATSS/CCAT Septuagint morphology (TLG · CATSS, Robert Kraft's team),
with corrections by James Tauber and David Troidl (Open Scriptures). See the full credits in
each file's Details ▸ Information.

## How to cite

Eliran Wong, *Accord Bible Translation — LXX (Rahlfs 1935)*, ABT-LXX, version 1.1,
<https://github.com/accordbible/ABT-LXX> (source: <https://github.com/accordbible/greek-septuagint>).
For the alternate text name the recension: Joshua A, Judges A, Tobit S, Daniel Th, Susanna Th, Bel Th.
