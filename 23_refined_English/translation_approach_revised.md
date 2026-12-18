# ABT-LXX: Accord Bible Translation of the Septuagint

**AccordBible** ([accordbible.org](https://accordbible.org) · [github.com/accordbible](https://github.com/accordbible)) publishes the **ABT-LXX family** — the Accord Bible Translation of the Septuagint, made from Alfred Rahlfs' 1935 Greek text of the Old Testament in Greek — as three editions on one Greek spine:

- **`ABT-LXX` / `ABT-LXX-a`** — the **signature editions, and they *are* the refined edition.** When you encounter the name ABT-LXX with no edition suffix — as on the cover, the downloads page, or `accordbible.org` — that name denotes the **refined (reading) edition**: `ABT-LXX` = `ABT-LXX-refined`, and `ABT-LXX-a` = `ABT-LXX-refined-a`. The shorter name is not a different or generic text; it is AccordBible's signature translation of the Septuagint, the reading edition this document describes.
- **`ABT-LXX-refined` / `ABT-LXX-refined-a`** — the same refined edition, named in full.
- **`ABT-LXX-literal` / `ABT-LXX-literal-a`** — the literal study edition, which stands beside the refined edition word for word (§5.1, §7).
- **`LXX-int` / `LXX-int-a`** — the interlinear edition, at the transparency end of the same design (§2).

> **Naming convention.** The suffix **`-a` always comes last** and always means the **alternate text**: Joshua A, Judges A, Tobit S, and Daniel–Susanna–Bel in Theodotion (§3.1). So the family reads `ABT-LXX[-refined|-literal][-a]` alongside `LXX-int[-a]` — read left to right: translation, edition, text stream.

Everything in ABT-LXX, in every edition, rests on one deliberate design that can be stated in a single sentence — and the rest of this document explains that sentence, defends it, and shows how you can hold it to account for yourself.

> **It is a word-anchored, sentence-natural translation: its unit of fidelity is the word, and its unit of freedom is the syntax.**

---

## 1. What "word-anchored, sentence-natural" means

### 1.1 The unit of fidelity is the word

Every English word in ABT-LXX is linked to the specific Greek word it renders. Not most words, not "essentially": every word. In the project's morphology database (`morphologyLXX.sqlite`, 623,693 rows — one for each Greek word of the main text and the alternate text) each Greek word carries both its `LiteralTranslation` and its `RefinedTranslation`; in the tagged files, every English token is tagged to a Greek `WordID`.

This anchor is what separates ABT-LXX from every translation that offers only prose. With an ordinary translation, the reader must take the translator's word for it that a smooth clause is also a faithful clause — the smoothness and the faithfulness are both invisible, inside the translator's judgment. With ABT-LXX, no interpretive filler can hide, because every English word has a named Greek owner (`WordID`), and any word *without* an owner would be exposed immediately in an audit. Fidelity here is not a claim the reader must believe; it is a mechanism the reader can inspect.

### 1.2 The unit of freedom is the syntax

The Septuagint frequently writes in long, strung-together Greek periods ("and…and…having said…saying…"), with word orders that mirror Hebrew constructions, and with formulas that were natural in Greek long-form narrative but trip a modern reader. ABT-LXX keeps **words**; it adjusts **packaging**:

- Long Greek sentences are broken into clear English sentences.
- Awkward Greek clause order is normalized to natural English.
- Narrative formulas such as *"And it happened…"* and *"he answered and said, saying"* are streamlined (*"Then…"*, *"He said"*).
- Doubled resumptive pronouns (*"your rod and your staff, they comforted me"*) lose only the doubling (*"Your rod and your staff comforted me"* — Ps 22:4).

A worked example, 2 Maccabees 7:1:

- **Literal edition:** *"It happened also that seven brothers were taken with their mother and compelled by the king to touch the unlawful swine flesh, while they were tortured with scourges and sinew-cords."*
- **Refined edition:** *"Seven brothers were also arrested with their mother, and the king was forcing them to touch unlawful pork while they were tortured with scourges and sinew-cords."*

Compare the two sentences word by word: *seven brothers*, *taken/arrested*, *with their mother*, *compelled by the king / the king was forcing them*, *touch unlawful swine flesh / unlawful pork*, *tortured with scourges and sinew-cords*. The same set of English renderings of the same Greek words. What changed is only the English packaging — one Greek period became two English clauses, and *"It happened also that"* became natural subject-first order. That is the whole design: nothing gained in readability was paid for in content.

And the design's other half ships with it: because the same Greek words underlie both editions, ABT-LXX also publishes the **literal edition**, which shows the syntax the refined edition freely repackages. The two are companions by construction, not alternatives — read one, check the other, and every difference between them is itself a pointer into the Greek (§7).

---

## 2. Where it sits on the translation spectrum

Translation theory ranks editions along a spectrum, usually drawn in five steps. It helps to know what each step trades:

| Point on the spectrum | One familiar example | What it does | What you gain | What you give up |
|---|---|---|---|---|
| **Interlinear** | Greek–English interlinears; AccordBible's `LXX-int` | One gloss per Greek word, Greek word order | Perfect transparency to the Greek | Not readable English at all |
| **Formal** | NASB, ESV | Mirrors Greek syntax wherever English allows | Syntax is visible; little interpretation | Stiff, sometimes misleading English |
| **Modified formal** | NIV | Natural English syntax, but sentence- or clause-level interpretation enters silently | Readable and mostly faithful | You cannot see where interpretation entered |
| **Dynamic** | NLT | Reproduces the *effect* on the modern reader; freely restructures content | Very readable | Content, structure, and detail may be reformulated; detail is rounded or unpacked |
| **Paraphrase** | The Message | Retells the meaning in the translator's own terms | Smooth reading | Only a distant relation to the source wording |

### 2.1 The spectrum in familiar translations

Where the well-known English Bibles fall on this spectrum, with the reasoning behind each placement. These are reference points for *style*, chosen because readers already know what they feel like — not endorsements as competitors:

| Translation | Category | Notes |
|---|---|---|
| KJV, RSV, NASB, ESV | Formal | NASB/ESV are the strict readable end; they still quietly normalize word order where English collapses |
| NIV | Modified formal | The textbook example of the category — natural English syntax, sentence-level interpretation, but content governed conservatively |
| NRSV | Formal / modified formal boundary | Debated; most place it just on the formal side |
| NET | Modified formal | Plus extensive translational notes — closest in spirit to showing your work |
| CSB | Modified formal (leaning dynamic) | Self-labels "optimal equivalence"; in practice a bit freer and more idiomatic than NIV (e.g., more aggressive gender-inclusive rendering of generic terms) |
| CEB | Modified formal → dynamic boundary | Several openly functional choices ("the Human One"); usually classed on the dynamic side of the middle |
| NLT | Dynamic / functional | Reproduces reader-effect; content freely restructured |
| The Message, Living Bible | Paraphrase | Retelling |

ABT-LXX-refined sits in the NIV/CSB band in style — with the published members of that band's key limitation removed (see below).

The generic problem of the middle of the spectrum — modified formal and dynamic — is that **smoothness and faithfulness trade places invisibly**. The reader cannot tell a normalized sentence from an altered claim.

ABT-LXX takes a position that a normal spectrum drawing cannot show. In surface style, the refined edition sits where a "modified formal" translation sits: natural English syntax, natural idioms, readable sentences. But it adds the safeguard that normally exists **only at the interlinear end**: a word-level anchor that holds every English word to a specific Greek word. That is what "**modified formal, on the strict side**" means here:

- It exercises mid-spectrum freedom **only in packaging** — clause order, sentence breaks, idiom surface.
- It declines mid-spectrum freedom **in content** — words, facts, negations, questions, measures, and verse boundaries are governed by the same strictness a formal edition uses.
- And thanks to the `WordID` mapping, the boundary between the two is **inspectable**, not merely asserted.

Put in the most familiar terms available: readers who know the NIV will recognize the *style* of the refined edition's English, and readers who know the formal end of the market will recognize its *content discipline*. That mid-spectrum band is where most general readers experience their Bible — and it is precisely the band where published translations cannot show their work, because interpretation enters at sentence level and stays invisible. ABT-LXX-refined offers the readability of that band with something none of its members can provide: a word-level anchor that makes every stylistic freedom visible and reversible, since every English word points back to its Greek owner. These comparisons name a *style band*, not an endorsement of any other translation — the point is what ABT-LXX adds at the place where the familiar translations stop.

If you want the fully formal end of the same design, it already exists: `ABT-LXX-literal` follows Greek clause order closely and keeps Greek idioms word for word — stricter than the strict published translations, which quietly normalize word order when it becomes ungainly. In precise terms it is **formal equivalence on the interlinear side of formal**: real English sentences, not a gloss-by-gloss interlinear, yet syntax so lightly touched that it reads like a readable interlinear.

And the design reaches both ends of the spectrum in one family. For readers who want the full transparency of the interlinear end — Greek word order, one gloss per word — AccordBible publishes `LXX-int` / `LXX-int-a`. Together the family covers the spectrum on a single Greek spine, every edition sharing the same `WordID` system:

**`LXX-int`** (interlinear) → **`ABT-LXX-literal`** (formal) → **`ABT-LXX-refined`** (modified formal; published under the signature name `ABT-LXX`)

You choose how much surface freedom you want; you never have to change projects, Greek text, or anchoring system to get it (see §7 on using the editions as companions).

---

## 3. Why you can trust it

Trust in a translation should rest on the source text, on the method, and on verification. Each is stated here in a form you can check.

### 3.1 The source text is fixed and stated

ABT-LXX translates **Alfred Rahlfs' 1935 Septuagint** — the manually revised standard hand edition of the Greek Old Testament — not a moving target of eclectic reconstructions. Its two streams follow Rahlfs' own text divisions:

- **The main text** (28,861 verses): the standard Rahlfs text.
- **The alternate text** (`ABT-LXX-a` — the `-a` stream of the refined edition, i.e. `ABT-LXX-refined-a`; an `ABT-LXX-literal-a` counterpart exists as well; 1,475 verses): Rahlfs' alternate-text books in their own translation, not as footnotes — Joshua A and Judges A (the Old Greek alongside the later revisions), Tobit S (the longer Sinaiticus form), and Daniel, Susanna, and Bel in Theodotion. These are the historically significant different textual forms the Septuagint tradition actually preserved, and the alternate-text editions give them their own English voice instead of hiding them in brackets.

Together: **30,336 verses.** No verse was invented to fill a gap in the Greek, and no verse present in the Greek was dropped.

### 3.2 It translates the Greek — never "corrects" toward the Hebrew

The Septuagint is a document of Greek-speaking Judaism and early Christianity, with its own wording, sometimes differing from the later Masoretic Hebrew. Many translations quietly harmonize the Greek toward familiar Hebrew-based English phrasing. ABT-LXX does the opposite, which is what "reliable resource for studying the LXX" has to mean — the reader is studying *the LXX as it is*:

- **Genesis 1:2:** *"The earth was unseen and unformed"* (`ἀόρατος καὶ ἀκατασκεύαστος`), not the Hebrew-based *"formless and void."*
- **Proverbs 3:7:** *"Do not be prudent by yourself"* (`μὴ ἴσθι φρόνιμος παρὰ σεαυτῷ`), not the imported *"wise in your own eyes."*
- **Isaiah 53:5:** *"he has been weakened because of our sins"* (`μεμαλάκισται`), following the Greek verb, not the Hebrew *"crushed."*

Where the Greek is difficult or obscure, it is rendered clearly **within what the Greek words allow** — never replaced by a familiar Hebrew-based paraphrase — and the decision is flagged in a short translator note (3,425 notes in `refined_notes.tsv`). Difficulties are documented, not smoothed away silently.

### 3.3 No borrowed wording

Published English translations (NLT, NIV, NRSV, NETS, ESV, KJV) were not used as sources of wording. Every verse was drafted directly from the Greek against the literal ABT-LXX layer. Whatever familiarity you sense in the English comes from the Greek, not from another press's choices.

### 3.4 There is an accuracy contract, and it is enforced

A strict set of rules keeps "smoothness" from turning into paraphrase — the known failure mode of mid-spectrum translations. In the refined edition the following can **never** change:

1. **Facts, numbers, measures, names, list items.** Lists of nations, offerings, measurements, and genealogies are never summarized as "various officials" or "and so on." Ancient measures (cubit, talent, stadion) stay in the text; modern equivalents belong in notes only.
2. **Prohibitions.** Greek `οὐ` + future (and `οὐ μή`) used as a command is rendered *"You must not…"* / *"Do not…"*, never weakened to *"You will not…"* (Exod 20:5: *"You must not bow down to them or serve them."*)
3. **Exact actions and concrete nouns.** *"Touch"* is never traded for *"taste"*; *"scourges and sinew-cords"* is never modernized into *"whips and rawhide cords."*
4. **Negations, questions, conditions, wishes, oaths.** None may be dropped or inverted.
5. **Speech boundaries.** Speaker, addressee, and quotation nesting follow the Greek — direct vs. indirect speech, double quotes for primary speech, single quotes for nested speech, with **zero quotation-mark parity errors across all 1,188 chapters**.
6. **Verse boundaries.** Strict 1-to-1 with the Greek; verses are never merged, reordered, or moved across verse numbers.
7. **Metaphors.** Figures of speech are kept as figures — the imagery itself is content (*"Your rod and your staff comforted me"*, not an unpacked essay about shepherding).

### 3.5 The changes that *are* made are listed

An edition you cannot predict is an edition you cannot trust, so the refined edition's permitted editorial moves are published as a closed list (detailed in §1.2 above and in §4): sentence division, clause-order normalization, streamlined narrative formulas, naturalized purely stylistic idioms (*"darkness was above the abyss, and a spirit of God was being carried above the water"* → *"Darkness lay over the abyss, and a spirit of God moved over the water"*, Gen 1:2), resumptive-pronoun cleanup, and natural contractions inside direct speech. Everything outside the list is governed by §3.4. The grammar of what may change is known before you read, not discovered after.

---

## 4. Verified, not merely claimed

The refined edition was measured and audited across the **entire corpus** — not sampled into plausibility:

- **Coverage:** 30,336 verses in 1,188 chapters. `0` missing verses; `0` quotation-mark parity discrepancies; `0` discrepancies between the verse database and the published files.
- **Word-level mapping audit:** every refined verse was mapped back to Greek `WordID`s and verified on a 752-verse convergence sample with a residual token movement of **0.26%**.
- **Independent drift review:** 1,090 high-risk and randomly sampled verses (including *all* automated flags for dropped numbers, lost negations, and weakened prohibitions, plus 600 random verses ranging from light to heavy) were audited against both the Greek and the literal English. **42 verses (3.8%) needed corrections** — and the corrections were applied. Note what this means: the audit had real teeth. It was not a pass/fail stamp that happened to pass; it found genuine errors, corrected them, and the process is repeatable.
- **Readability, all 30,336 verses:**

  | | ABT-LXX-literal | ABT-LXX-refined |
  |---|---|---|
  | Words | 810,347 | 754,390 |
  | Words per sentence | 20.77 | 17.82 |
  | Flesch–Kincaid grade | 7.82 | 6.98 |

  The refined edition is a genuinely lighter read by mechanical measure, not by self-description.

### 4.1 Why these numbers describe the design and not vanity

The audits in §4 are exactly the audits that §1's design demands: if the unit of fidelity is the word, the checkable claim is word-level mapping; if the unit of freedom is syntax, the checkable claim is structure plus content (verses, quotes, negations, numbers). Every checkable promise this document makes was checked, and the failure rate it surfaced was both published and repaired. That is the level of accountability the `WordID` anchor was chosen to make possible.

---

## 5. Why the word anchor matters in study

The word-level anchor is not a packaging detail; it is the resource's main research value. Because every English word maps to a Greek `WordID`:

- **English-to-Greek concordance from the reading edition:** click or query any refined English word and land on the exact Greek word — its lexeme, morphology, and gloss — without leaving the verse.
- **Both editions share the same Greek spine.** In `morphologyLXX.sqlite`, the very same Greek word carries `LiteralTranslation` and `RefinedTranslation` side by side. Disagree with a refined rendering? The literal rendering of the same word is one glance away, and the Greek itself is the referee.
- **Search behaves like the Greek, not like the translator.** A word search finds what the Greek word says wherever the English packaging differs, because the anchor is stable across both editions.
- **Layout follows the Greek.** Each edition carries its own heading, line-break, and paragraph columns (`HeadingEN`/`LinebreakEN`/`ParagraphEN` and `HeadingEN_refined`/`LinebreakEN_refined`/`ParagraphEN_refined`), so the English page you see is built on the Greek structure, aligned book by book.

This is the practical payoff of the design in one sentence: **the refined edition reads; the literal edition checks; the Greek word rules both.** The rest of this section explains why the two editions belong together; §7 gives the concrete reading practice.

### 5.1 The companion principle

The single most distinctive thing about ABT-LXX is not either edition taken alone — it is that both exist, word-aligned on the same Greek words, published side by side. One edition, once, can be misread; two calibrated editions of the same text, differing only in surface freedom, are far harder to misread together. Wherever the refined edition made a packaging choice, the literal edition still shows the untouched syntax — so the reader in you gets smooth English, while the student in you keeps a standing reference to what the Greek actually does. The practice of the whole design is therefore: **read for understanding in the refined edition; verify anything that matters in the literal edition; resolve anything the two seem to disagree about in the Greek itself.**

---

## 6. Editorial policies you can know in advance

These decisions are published so the reader is never surprised mid-verse:

| Feature | Policy in the refined edition |
|---|---|
| **Divine name (`κύριος`)** | *"the Lord"* — never small-caps *"LORD"*, never *"Yahweh"*, because the Greek says `κύριος`. |
| **`θεός`** | *"God"* for Israel's God with the article; *"a god"* where the Greek omits the article and the distinction matters. |
| **`ἰδού`** | Omitted when purely transitional (*"Suddenly"*, *"Then"*, *"See"*); kept as *"Look"* when it points at something visible. |
| **Inclusive language** | Generic Greek (`ἄνθρωπος`, `υἱοὶ Ἰσραήλ`) is rendered inclusively (*"people"*, *"anyone"*) when it refers to people in general; literal male references are kept. |
| **Poetry** | Parallelism preserved; poetic lines never merged; line breaks re-derived from refined punctuation. |
| **Names** | Modern English forms with Greek-form exceptions preserved where meaning demands (Belteshazzar vs. Belshazzar; Judas in Maccabees; the pun-trees of Susanna). |

---

## 7. Using the editions together

`ABT-LXX-refined` and `ABT-LXX-literal` are **companion editions**, not a main translation plus its footnote apparatus or two competing choices. They are two calibrated views of the *same* Greek words: the refined edition spends its freedom on the sentence, the literal edition spends none and shows the syntax instead. Because every English word in both points at the same `WordID`, moving between them is a step of a single word, not a jump between separate translations.

A practical way to use them:

| You want to… | Use | Why this edition serves that purpose |
|---|---|---|
| Read steadily — devotion, preparation, or the flow of a book | **Refined** | Natural English at grade ~7, all 30,336 verses, without losing a fact (§3.4) |
| Check a phrase that caught your attention | **Refined → Literal** | The literal edition shows the same words' untouched clause order and idiom; any difference between the two is a visible pointer into the Greek |
| Do word study or exegesis | **Literal + `WordID`** | Click or query from either edition to reach lexeme, morphology, and gloss of the exact Greek word |
| Ask whether a rendering is *interpretation* or *packaging* | **Literal** | In the literal edition there is packaging to compare against: if the words agree, they differ only in syntax |
| Teach or lead a study group | **Both, side by side** | The refined edition carries the reading aloud; the literal edition answers the room's "but what does the Greek say?" instantly |
| Explore the tradition's textual variety | **`ABT-LXX-refined-a`** / **`ABT-LXX-literal-a`** (and `LXX-int-a`) | Joshua A, Judges A, Tobit S, and Daniel–Susanna–Bel in Theodotion as real translations of real texts, not as footnotes |

The rhythm most users settle into is a two-step habit: **read the refined text; when a phrase matters — step to the literal text, and if it still matters, through the `WordID` to the Greek word itself.** The design guarantees that step is always meaningful, because both English editions live on the same Greek words.

Nothing gets lost in the pairing: the refined edition never relies on the reader's memory of a Greek idiom it smoothed, because the unsmoothed form is present in the companion edition; and the literal edition never strands a reader in Greek syntax with no way out, because the refined rendering of the same words is one glance away. Trust grows in that pairing: what the refined edition is allowed to change is small, published, and always visible against the literal text (§3.4–§3.5).

---

## 8. Checking our work yourself

Everything asserted above is inspectable in the project's files: the verse corpora and their tab-separated texts, the tagged Bible files in which every English token carries its Greek `WordID`, the morphology database with both translation columns, and the translator notes for difficult passages. AccordBible publishes its data so that trust builds from evidence rather than reputation: [accordbible.org](https://accordbible.org) · [github.com/accordbible](https://github.com/accordbible).

**In one final sentence:** ABT-LXX gives you English you can read aloud and Greek you can stand on — the sentence may bend, but the word holds.
