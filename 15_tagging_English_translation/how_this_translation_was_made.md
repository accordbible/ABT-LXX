# How this translation was made: the full journey

This is the story of the **Ark Bible Translation of the Septuagint (ABT-LXX)**: how the English was produced from Rahlfs' Greek, how every English word was tied back to the Greek word it translates, how the BibleMate files were built, and how the work was audited and repaired afterwards. It is written for readers and users who want to know what they are holding, how far to trust it, and where its known limits are.

Short version: a Greek text with a complete morphology was translated into modern English with AI assistance under human direction; the English was then **tagged word by word to the Greek** and packaged for BibleMate; and in December 2026 the whole mapping, the interlinear glosses and the personal and place names were **audited three times over and corrected**, because the first automatic mapping turned out to be wrong in most verses.

Contents

1. [What this translation is](#1-what-this-translation-is)
2. [The Greek and its data](#2-the-greek-and-its-data)
3. [Translating the English](#3-translating-the-english)
4. [Tying English words to Greek words (the mapping)](#4-tying-english-words-to-greek-words-the-mapping)
5. [Building the BibleMate files](#5-building-the-biblemate-files)
6. [Notes, headings and poetic lines](#6-notes-headings-and-poetic-lines)
7. [Audit 1: names that were still Greek](#7-audit-1-names-that-were-still-greek)
8. [Audit 2: interlinear glosses on the wrong word](#8-audit-2-interlinear-glosses-on-the-wrong-word)
9. [Audit 3: the full alignment audit](#9-audit-3-the-full-alignment-audit)
10. [What was changed, and where](#10-what-was-changed-and-where)
11. [How reliable it is now, and known limits](#11-how-reliable-it-is-now-and-known-limits)
12. [Lessons](#12-lessons)

---

## 1. What this translation is

- It translates **this Greek edition**, Alfred Rahlfs' Septuagint (1935), including the places where it differs from the Hebrew. It does not correct the Septuagint toward a Hebrew reading and does not copy the wording of another published translation.
- It is modern English. Well-known people and places use the English form readers know (David, Joseph, Jerusalem, Joshua son of Nun). A name with no established English form, or a word kept because it carries a pun, stays close to the Greek.
- **28,861 verses** in the main file and **1,475 verses** in the alternate file (Joshua A, Judges A, Tobit S, Daniel and Susanna and Bel in Theodotion). Book numbers follow the Marvel numbering (Genesis 1, Joshua 6, the Odes 91). No verse was invented to fill a gap in the Greek and none present in the Greek was dropped.
- **Who did what.** Eliran Wong directed the work and integrated the Greek, morphology, lexicon and other layers of this repository (from 2017). The English was produced with the assistance of multiple AI models under that direction. The alignment audit in December 2026 was carried out by an AI coding agent (Antigravity) under Eliran's instruction, using a language model for the word-by-word review. Nobody has hand-read all 764,000 English words against the Greek; the quality statements below say what was and was not verified.

## 2. The Greek and its data

The English sits on top of a stack of data built in the numbered folders of this repository:

| Layer | Folder | What it gives |
|---|---|---|
| Greek words | `01_wordlist_unicode` | The Greek in Unicode, aligned to the Open Scriptures Septuagint word count of **623,693 words**. Each word has a permanent `WordID`. |
| Lexemes, morphology | `02`, `03a`, `03b` | Lemma and parsing for every word (Packard / CCAT codes with patches from James Tauber's work). |
| Transliteration, pronunciation, Strong's | `04`, `05`, `07` | SBL transliteration, modern pronunciation, Strong's numbers. |
| Short English gloss | `06_English_gloss` | A **hint** only. The translation does not follow it when the sentence needs another sense. |
| Lexicon | `09a`, `09b` | An analytical lexicon and a bridge to the SBL Greek New Testament. |
| Morphology table | `13_morphology_table`, later `21_new_lxx_updates/morphologyLXX.sqlite` | One row per Greek word with lexeme, parsing, `Interlinear` (the English sense of this word in this sentence) and `Translation` (the English span that renders it). |

Everything downstream hangs on the **`WordID`**: it is the key that lets a click on an English word in BibleMate land on the Greek word it translates.

## 3. Translating the English

The translation principles are written out in `14_English_translation/translation_principles.md`. The key choices:

1. **Translate this Greek.** Where the Septuagint says something other than the Hebrew, the English says what the Greek says. (Genesis 1:2 in this edition says the earth was "invisible and unformed", and so does the English.)
2. **Do not borrow another translation.** Published English translations were not a source of wording.
3. **Accuracy means the reader can see what the Greek said**: articles, negatives, tenses and odd word order are kept when the oddity is the point. κύριος is "the Lord" when it names God; "a god" stays "a god" when the Greek has no article; οὐ μή is "shall not", not a softened "may not"; ἰδού is "Look".
4. **Direct and indirect speech** follow fixed rules (quotation marks only after a verb of speaking; an infinitive after "said" is indirect, ὅτι with a third person is indirect, and so on).
5. **Names** use the modern form, with explicit exceptions (Belteshazzar for Daniel's Babylonian name versus Belshazzar the king; Judas in the Maccabees; the writing on the wall kept as the Greek μανη, φαρες, θεκελ; the pun-trees in Susanna kept close to the Greek).
6. **A glossary was fixed early** so the same Greek word gets the same English word (sanctuary / temple / holy place, mercy / alms, sword / dagger, and so on).

How it was done in practice: the Greek was translated **book by book** into two tab-separated files (`14_English_translation/LXX_final_main.csv` and `LXX_final_alternate.csv`). Short lexicon glosses were a hint; when a gloss was the wrong sense for the sentence, the sentence won and a translator's note recorded it. Each book got a book-level note, and verse-level notes (`translators_notes/notes.tsv`, about 2,770 lines) explain choices where the Greek is unusual. The text was finished before any tagging began.

A consequence worth knowing: because the plain English was finished first and the tagging, headings and names were **repairs applied afterwards**, the project learned several things the hard way. Those are the subject of the rest of this document.

## 4. Tying English words to Greek words (the mapping)

BibleMate shows the Greek word when you tap an English word, so each English word must belong to exactly one Greek `WordID`. This ownership is recorded as tags in the English text: `<en id="wl134555">went</en>` means "this English word belongs to Greek word 134555".

**Rules of ownership** (the tagging conventions):

- Every English word belongs to exactly one Greek word. A Greek word may own several English words, also non-adjacent ones ("Let ... come to be" for one verb). A Greek word may own nothing (an article the English does not render).
- Greek articles own the English "the" that belongs to their noun. Prepositions own their English preposition. καί, δέ, γάρ own "and", "but", "for".
- Supplied English words ("is", "of", "a") join the Greek word they support. "Let / shall / will" belong to the verb they modify.
- Punctuation stays outside the tags.

**The first mapping** was produced by an automatic English aligner (a rule-based program) that walked each verse: lock multi-word glosses, match content words to the interlinear gloss and first lexicon sense, give articles the "the" before their noun, prepositions their words, conjunctions their "and", and so on. A built-in check guaranteed that stripping the tags rebuilt the original English exactly, so no English word was lost or reordered. But that check proves only that the English is complete and in order. **It does not prove that the right Greek word owns each English word.** That gap is what the 2026 audit found.

Two derived columns of the morphology table come from this mapping:

- **`Translation`** is exactly the text inside a word's tags (pieces of a split span are joined by a space).
- **`Interlinear`** is a one-word English sense for the Greek word in that sentence, derived from the mapping and the lexicon.

## 5. Building the BibleMate files

The English plus the mapping were packaged into two SQLite files in the BibleMate format, modelled on NET's `NETn.bible`:

- `ABT-LXX.bible` (main) and `ABT-LXX-a.bible` (alternate).
- Each has the five BibleMate tables: `Details` (title, abbreviation, preface), `VersesPlain` (plain English), `Verses` (English with `<en id="wlWORDID">` tags), `Notes`, and `Bible` (one HTML chapter per row, with headings, verse numbers, note markers and the tagged text).
- Interlinear editions of the Greek (`LXX-int.bible`, `LXX-int-a.bible`) show each Greek word with its English `Translation` (and, in the chapter HTML, its `Interlinear` gloss).

## 6. Notes, headings and poetic lines

These display features were added as separate layers after the text and mapping, and several were revised after the first attempt did not work in the reader:

- **Notes.** 2,720 notes in the main file (54 book notes, 2,666 verse notes) and 110 in the alternate. Note ids restart at N1 in each chapter (the first numbering ran through the whole Bible, so Psalm 3 showed N1368).
- **Sub-headings.** The first headings were just each chapter's opening sentence, which was rejected. They were regenerated as short section titles from the English, several per chapter where the subject changes (1,608 headings in the main file, 94 in the alternate).
- **Poetic lines.** Line breaks were first placed between verses, which BibleMate drops; they were moved inside each `<verse>` and indented. The break rule is: after `.` `?` `!` `;` outside quotation marks.
- **A break inside a word tag** pushed words to the wrong side of the line (for example Psalm 3:8 "God."). 555 such cases, mostly in Job and the Psalms, were fixed by closing the tag before the break and reopening it with the same `WordID` on the next line.

## 7. Audit 1: names that were still Greek

In December 2026 a reader noticed `Iouda` where `Judah` belongs. That prompted a systematic name audit of both Bible files.

**How the problem names were found**

1. The plain verse text of both files was extracted from the SQLite tables and every capitalised word that is not at the start of a sentence was counted (about 4,900 distinct strings).
2. The list was read by hand, by frequency. Names already in the modern form were set aside. Names left in Greek transliteration for which a standard English form exists were selected (`Elias`→Elijah, `Esaias`→Isaiah, `Hierosolyma`→Jerusalem, `Baithel`→Bethel, `Demetrios`→Demetrius, `Nikanor`→Nicanor, and so on).
3. A dictionary of about 190 known Greek-form / English-form pairs was checked against the text, keeping only forms that occur.
4. Uncertain items were dropped (for example forms that could be several people).
5. A second pass used the **morphology table as a cross-check**: Greek words tagged as proper nouns (capitalised lexeme with a noun or adjective code) are names wherever they stand in a sentence, so their English glosses reveal name forms the first scan missed (it had skipped names that only ever appear at the start of a sentence). That added `Koile Syria`→Coele-Syria, `Hosee`→Hoshea, `Iermias`→Jeremiah, `Kointos`→Quintus and others.

**Result:** 113 pairs in `ABT-LXX_name_issues.tsv`, applied by `apply_name_fixes.py` with whole-word, case-sensitive replacement that skips HTML tags, to the Bible files, the interlinear Bible files, the lexicon glosses and the morphology columns. `Iouda` itself turned out to be already fixed; only `Ioudaismos` and `Ioudaisti` remained.

Full detail: `name_issues_report.md`.

## 8. Audit 2: interlinear glosses on the wrong word

Looking at the interlinear column showed glosses sitting on a neighbouring word: in Joshua 18:8, ἐπορεύθησαν ("went") carried "jesus" and Ἰησοῦς carried "going".

A first, statistical repair was made: for each Greek word, how often does each English gloss occur for that lexeme across the whole text? A gloss that never occurs elsewhere for that word, but fits a neighbouring word perfectly, is swapped. This produced **545 swaps** (1,090 rows), 12 capitalisation fixes and a handful of manual corrections. It changed only `Interlinear`, and it was clear it was treating a symptom: the same misplacement existed in the `Translation` column and the `<en>` tags.

## 9. Audit 3: the full alignment audit

### 9.1 Finding out how bad it was

A pilot on 12 suspicious verses showed that the original English-to-Greek mapping was wrong in whole stretches of many verses, not just in a few words. A simple statistical flag (an English span none of whose words is ever used for that Greek word elsewhere) marked 7,596 verses (25%). When those were reviewed, 7,474 of them (98%) needed fixes. A first review of unflagged verses showed 83% needed fixes too. **The problem was corpus-wide.** Typical errors: shifted words after word-order differences, swapped neighbours, and long verses where most words were assigned to the wrong Greek word.

### 9.2 The method

For each verse, a task was built: the Greek words (number, form, lexeme, morphology code) and the English words, each shown with its current Greek owner. A language model reviewed batches of verses (about 600 English words per batch) and returned **only the English words whose owner had to change**, as `[word number, new Greek word number]`. The prompt carried the project's ownership rules (section 4) and told the reviewer to change a word only when sure. A pilot comparing a smaller and a larger model gave 159 identical changes out of 164, so the smaller model was used for the bulk.

Every proposed change was **validated by code** (numbers in range) and merged into a state file; every change is logged. Then:

1. The English was **re-tagged** by `retag.py`. This rewrites the `<en>` tags without ever altering the English text, in both the `Verses` table and the chapter HTML in the `Bible` table.
2. `Translation` was recomputed for every word of a re-aligned verse (exactly the text inside its tags).
3. `Interlinear` was repaired where the old gloss was unique to that word and not in the new span.
4. The English layout columns `HeadingEN`, `LinebreakEN` and `ParagraphEN` (a title or break is stored on the Greek word that owns the English word it sits on) were re-derived from the corrected tags, because 692 titles, 2,593 line breaks and 270 paragraph flags had moved owner. The derivation was first checked against the pre-audit table and reproduced it exactly.
5. The `LXX-int` files were regenerated from the corrected data using the original builder script.
6. A **verification script** checked all of this (section 9.4).

### 9.3 Passes and convergence

| Step | Scope | What it found |
|---|---|---|
| Pass 1 | All 30,336 verses (flagged ones first) | 27,569 verses needed at least one fix; **215,782 English words** moved to the right Greek word |
| Pass 2 (sample) | 750 random verses, 600 of them already corrected | 10.9% of verses, **0.6%** of words still moved |
| Pass 2 (full) | All verses | about 10% of verses, **0.48%** of words moved |
| Pass 3 (sample) | 750 random verses | 6.5% of verses, **0.32%** of words moved |
| Pass 3 (full) | All other 29,586 verses | 4.4% of verses, **0.21%** of words moved |

Each pass changed a smaller share of words (about 28% in pass 1, then 0.48%, then 0.21%), and what is left is mostly choices between near-equivalent options. A further pass would move perhaps 0.1–0.2% of words, so the audit was stopped here. Counting all passes, 27,850 verses were re-aligned in total.

Practical notes: the review model has a usage quota that ran out several times during the work; the process was built to be resumable (each batch result saved, finished batches skipped), so it finished after the quota reset and after the plan was upgraded.

### 9.4 Verification

After each application, `verify.py` checks:

- the **English text is unchanged** in every verse (compared with the backup taken before the work);
- every tag id is a valid Greek `WordID`;
- the tags in the chapter display (`Bible` table) match the tags in the `Verses` table, verse by verse;
- `Translation` equals the text inside the word's tags, for all 623,693 words;
- `PRAGMA integrity_check` is `ok` on all five databases.

All of these pass. One verse (Psalm 39:18) had a tag spanning a sentence boundary ("are. You are") that differed between the two tables; it was split to match.

A cautionary detail found during the work: even before the audit, 531 chapter-display verses already had tag ids that differed from the verse table. The audit's rewrite brought that to zero.

### 9.5 A note on the model used

The alignment judgements were made by a language model, not by a human reading each verse. The checks above prove consistency and that no English was changed; they do **not** prove each judgement is right. That is why the audit was repeated and measured on random samples rather than trusted after one pass.

## 10. What was changed, and where

All paths relative to the repository root.

| File | Changes |
|---|---|
| `15_tagging_English_translation/ABT-LXX.bible`, `ABT-LXX-a.bible` | Name fixes; word-ownership re-tagging in `Verses` and `Bible` |
| `21_new_lxx_updates/ABT-LXX.bible`, `ABT-LXX-a.bible` | Identical copies of the above |
| `21_new_lxx_updates/LXX-int.bible`, `LXX-int-a.bible` | Name fixes; regenerated from the corrected morphology table |
| `21_new_lxx_updates/MorphologyLXX.lexicon` | Name fixes in English glosses only |
| `21_new_lxx_updates/morphologyLXX.sqlite` | Name fixes; `Interlinear` repairs; `Translation` re-aligned and synced to the ABT tags |

The **current master** morphology table is `21_new_lxx_updates/morphologyLXX.sqlite`. Older tables (`13_morphology_table/morphology_LXX_revised.sqlite`, `morphology_LXX.sqlite`, `21_new_lxx_updates/morphology.sqlite`) are superseded and contain the old, misaligned English columns.

Created for the work: `ABT-LXX_name_issues.tsv`, `apply_name_fixes.py` and `name_issues_report.md` (this folder); `fix_interlinear_shift.py`, `interlinear_shift_fixes.tsv`, `interlinear_capitalization_fixes.tsv` and the whole `alignment_audit/` folder (scripts, `README.md`, change logs, per-batch results, and a backup of the files from before the alignment work in `alignment_audit/work/backup/`) in `21_new_lxx_updates/`.

**`build_abt_lxx.py` was deleted.** It was the program that originally generated the ABT files and the first mapping; rebuilding with it would have restored the old, wrong mapping and the old Greek-spelling name patterns. The corrected `.bible` files are now the master copies, not a build product. `tagging_and_formatting.md` still describes how the first build worked; read it as history.

## 11. How reliable it is now, and known limits

- **Estimated residual error: about 0.2% of English words (roughly 1,500 of 764,000) may still sit on the wrong Greek word**, chiefly near-synonym or function-word choices. This is an estimate from random samples, not an exhaustive human check.
- The English text itself was not edited by the audit. It was translated before the audit and is as reliable as the translation was; the audit concerns the mapping, the glosses and name spellings.
- `Interlinear` is a one-word sense gloss, not always a word inside the verse's English (for pronouns it is often a lexicon form like "he" where the English says "his"). The audit only repaired glosses that were clearly on the wrong word.
- Names were normalised against a reviewed list. Names that occur only as a verse's first word were covered in the second name pass through the morphology table, but obscure names with no standard English form were left alone on purpose.
- For six Daniel words, `Translation` said "Belshazzar" while the ABT text says "Belteshazzar"; the table was synchronised to the ABT text. If the other spelling is intended, correct the ABT text first and then the table.
- A rebuild from the old formatter would undo the audit. Do not rebuild; edit the files and re-run `alignment_audit/verify.py`.

## 12. Lessons

1. **Translate and tag in separate layers**, and review the mapping as its own deliverable. The text can be perfect while the word mapping is wrong in most verses.
2. **A check that the English is complete proves nothing about the mapping.** Add a check that is about ownership: statistical flags, independent review, and random-sample measurement.
3. **Audit at the data layer, not only by string replacement.** A global find-and-replace fixed names but could not fix word ownership; and it can silently rewrite notes that explain the old spelling.
4. **Measure convergence.** Three passes took the error from about 28% of words to about 0.2%; the decreasing change rate is what justified stopping.
5. **Keep backups inside the project, not in a temporary folder** (a restart once wiped the temporary backups).
6. **Make long batch jobs resumable.** Per-batch result files, a state file and an idempotent write-back let the work survive quota limits and restarts.
7. **Document every file touched.** The list in section 10 is the answer to "what changed?".

For the technical detail of the alignment audit see `21_new_lxx_updates/alignment_audit/README.md`; for the first tagging build see `tagging_and_formatting.md`; for the name audit see `name_issues_report.md`.
