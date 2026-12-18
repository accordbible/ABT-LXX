# Translation Approach: Accord Bible Translation — LXX (Refined)

**Accord Bible Translation — LXX (Rahlfs-1935) [Refined]** (`ABT-LXX-refined` and `ABT-LXX-a-refined`) is a contemporary English reading edition of Alfred Rahlfs' Septuagint (1935). It sits alongside the literal study edition (`ABT-LXX-literal` and `ABT-LXX-literal-a`) as a separate, word-mapped layer.

Readers often ask where a translation sits on the spectrum between **word-for-word (formal equivalence)** and **thought-for-thought (dynamic equivalence, such as the NLT)**. The Refined edition is **neither**. It is a **moderately refined, Greek-faithful reading translation**: natural and clear enough to read aloud without stumbling, yet bound to the wording, structure, and theological details of the Septuagint Greek.

---

## 1. Where It Sits on the Translation Spectrum

| Dimension | Literal Edition (`ABT-LXX-literal`) | **Refined Edition (`ABT-LXX-refined`)** | Free / Dynamic (e.g., NLT) |
|---|---|---|---|
| **Source text** | Rahlfs' 1935 Greek LXX | **Rahlfs' 1935 Greek LXX** (same) | Usually Hebrew MT (for OT) |
| **Word order & syntax** | Follows Greek clause order closely | **Natural English word order**; breaks long Greek periods into shorter sentences | Freely restructured around English discourse |
| **Greek idioms** | Often kept word-for-word ("for the age", "came to be") | **Naturalized when purely stylistic** ("forever", "there was"), **kept when theological or distinct** | Replaced with modern cultural equivalents |
| **Lists, numbers, measures** | All kept | **All kept** (no summarizing; cubits/talents/stadia kept in text) | Often rounded, converted, or summarized |
| **Metaphors & figures** | Literal ("your rod and your staff, they comforted me") | **Kept** ("Your rod and your staff comforted me") | Often unpacked into plain non-figurative prose |
| **Verse boundaries** | Strict 1-to-1 per verse | **Strict 1-to-1 per verse** (never merged or reordered) | Often merges verses into ranges |
| **Word-level Greek link** | Every English word tagged to its `WordID` (`LiteralTranslation`) | **Every English word tagged to its `WordID` (`RefinedTranslation`)** | Not word-mapped to the Greek |

In short: **change the English packaging so it reads cleanly, never change what the Greek actually says.**

---

## 2. Core Principles

### 2.1 Translate This Greek — Never "Correct" Toward the Hebrew
Where the Septuagint differs from the Masoretic Hebrew text, the Refined edition follows the Septuagint:
- **Genesis 1:2** reads *"The earth was unseen and unformed"* (`ἀόρατος καὶ ἀκατασκεύαστος`), not the Hebrew *"formless and void."*
- **Proverbs 3:7** reads *"Do not be prudent by yourself"* (`μὴ ἴσθι φρόνιμος παρὰ σεαυτῷ`), rather than importing the familiar Hebrew-based *"wise in your own eyes."*
- **Isaiah 53:5** reads *"he has been weakened because of our sins"* (`μεμαλάκισται`), following the Greek verb rather than the Hebrew *"crushed."*

### 2.2 No Borrowed Wording
Published English translations (NLT, NIV, NRSV, NETS, ESV, KJV) were not used as sources of wording. Every refined verse was drafted directly from the Greek and the literal ABT-LXX text.

### 2.3 Moderate Refinement: What May Change
To make the English natural for modern readers without loosening the Greek, the following adjustments are made:
1. **Sentence length and clause order:** Long Greek periodic sentences are broken into clear English sentences, and awkward Greek word order is normalized.
   - *Literal (2 Macc 7:1):* *"It happened also that seven brothers were taken with their mother and compelled by the king to touch the unlawful swine flesh, while they were tortured with scourges and sinew-cords."*
   - *Refined (2 Macc 7:1):* *"Seven brothers were also arrested with their mother, and the king was forcing them to touch unlawful pork while they were tortured with scourges and sinew-cords."*
2. **Greek narrative formulas:** Redundant openers such as *"And it happened..."* (`καὶ ἐγένετο`), repeated sentence-initial *"And..."* (`καί`), and doubled speech formulas (*"he answered and said, saying"*) are streamlined (*"Then..."*, *"He said"*).
3. **Purely stylistic idioms:**
   - *"Let light come to be, and light came to be"* → *"Let there be light, and there was light"* (Gen 1:3)
   - *"darkness was above the abyss, and a spirit of God was being carried above the water"* → *"Darkness lay over the abyss, and a spirit of God moved over the water"* (Gen 1:2)
   - *"our lawlessnesses"* → *"our lawless acts"* (Isa 53:5)
   - *"did many alms"* → *"did many acts of charity"* (Tob 1:3)
4. **Resumptive pronouns and awkward plurals:** *"Your rod and your staff, they comforted me"* → *"Your rod and your staff comforted me"* (Ps 22:4).
5. **Direct-speech naturalness:** Contractions (such as *don't*, *I'll*) are permitted inside direct speech when natural, while narration avoids them.

### 2.4 Accuracy Gates: What Must Never Change
A strict set of rules prevents "smoothness" from turning into paraphrase:
1. **Every fact, number, measure, name, and list item stays:** Lists of nations, offerings, measurements, and genealogies are never summarized as *"various officials"* or *"and so on."* Ancient measures (cubit, talent, stadion) remain in the text; modern equivalents belong only in notes.
2. **Prohibitions stay prohibitions:** Greek `οὐ` + future (and `οὐ μή`) used as a command is rendered *"You must not..."* or *"Do not..."*, never weakened to *"You will not..."*
   - *Exodus 20:5:* *"You must not bow down to them or serve them."*
3. **Exact actions and concrete nouns stay:** Verbs and nouns are not swapped for smoother but different ones—for example, *"touch"* is not changed to *"taste"*, and *"scourges and sinew-cords"* is not modernized to *"whips and rawhide cords"* (2 Macc 7:1).
4. **Negations, questions, conditions, wishes, and oaths stay intact:** None may be dropped or inverted.
5. **Speaker, addressee, and quotation nesting:** Speech boundaries follow the Greek syntax (direct vs. indirect speech), with double quotes for primary speech, single quotes for nested speech, and zero quotation-mark parity errors across every chapter.
6. **Verse boundaries stay 1-to-1:** Content is never moved across verse numbers, and verses are never merged.

---

## 3. Specific Editorial Decisions

| Feature | Approach in the Refined Edition |
|---|---|
| **Divine name (`κύριος`)** | *"the Lord"* (never *"LORD"* in small caps, never *"Yahweh"*, matching the Greek `κύριος`). |
| **`θεός` (God / a god)** | *"God"* when referring to Israel's God with the article; *"a god"* when the Greek omits the article and the distinction matters. |
| **`ἰδού` ("Look")** | Omitted when purely transitional, or rendered *"Suddenly"*, *"Then"*, *"See"*; kept as *"Look"* when pointing to something visible. |
| **Inclusive language** | Generic Greek phrases (`ἄνθρωπος`, `υἱοὶ Ἰσραήλ`) are rendered inclusively (*"people"*, *"anyone"*, *"the people of Israel"*) when referring to people in general; male terms (*"son"*, *"father"*, *"he"*) are kept when the Greek refers to a specific male or literal sons. |
| **Poetry & parallelism** | Poetic lines and parallelism are preserved; lines are never merged, and line breaks are re-derived from the refined punctuation (`.`, `?`, `!`, `;` outside quotation marks). |
| **Names** | Modern English forms throughout (matching the normalized names list of the literal edition), with Greek-form exceptions preserved where needed (e.g., Belteshazzar vs. Belshazzar; Judas in Maccabees; pun-trees in Susanna). |
| **Difficult or obscure Greek** | Rendered clearly within what the Greek words allow—never replaced by a familiar Hebrew-based paraphrase—and flagged with a short translator note (`23_refined_English/refined_notes.tsv`, 3,425 notes). |

---

## 4. Measurable Results & Verification

Because readers care about both **readability** and **fidelity**, the Refined edition was measured and audited across all 30,336 verses:

- **Readability (full corpus):**
  - Literal (`ABT-LXX-literal`): 810,347 words, **20.77 words/sentence**, Flesch-Kincaid grade **7.82**.
  - Refined (`ABT-LXX-refined`): 754,390 words, **17.82 words/sentence**, Flesch-Kincaid grade **6.98**.
- **Independent drift review:** 1,090 high-risk and sampled verses (including all automated flags for dropped numbers, lost negations, and weakened prohibitions, plus 600 random `light`/`heavy` verses) were audited against both the Greek and the literal English. Only 42 verses (3.8% of the high-risk set) needed drift corrections, which were applied.
- **Word-level Greek mapping (`RefinedTranslation`):** Every refined verse was mapped back to the Greek `WordID`s in `morphologyLXX.sqlite`, audited across the full corpus, and verified on a 752-verse convergence sample (0.26% residual token movement).
- **Structural checks:** `0` missing verses, `0` chapter quotation-mark mismatches across all 1,188 chapters, `0` discrepancies between `RefinedTranslation` and the `<en id="wl...">` tags, and `0` discrepancies between `Verses` and `Bible` chapter HTML.

---

## 5. How to Use Both Editions Together

- **Use `ABT-LXX-refined` / `ABT-LXX-a-refined`** when you want smooth, clear, contemporary English for sustained reading, preaching, or devotional study—while still knowing every word is anchored to Rahlfs' Greek and clickable down to the exact Greek `WordID`.
- **Use `ABT-LXX-literal` / `ABT-LXX-a-literal`** when you want to see the Greek syntax, articles, tense forms, and word-for-word structure directly in English.
- **In `morphologyLXX.sqlite`**, every Greek word carries both `LiteralTranslation` and `RefinedTranslation` side by side, along with their matching layout columns (`HeadingEN`/`LinebreakEN`/`ParagraphEN` and `HeadingEN_refined`/`LinebreakEN_refined`/`ParagraphEN_refined`).
