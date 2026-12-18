# How the ABT-LXX Bible files were made

This note records how `ABT-LXX.bible` and `ABT-LXX-a.bible` were built from the finished English in `14_English_translation`. The builder is `build_abt_lxx.py` in this folder. The English itself was not rewritten for this step. Chapter numbers, verse numbers, and the wording of each verse stayed as they are in `LXX_final_main.csv` and `LXX_final_alternate.csv`.

`NETn.bible` and `tagged_translations.sqlite` in `references_HebrewOT_GreekNT_tagging` were the pattern for the sqlite shape and for the HTML that BibleMate reads. They were not the source of the wording, the sub-headings, or the paragraph breaks. NET is a translation of a different text and it numbers some passages differently. Copying a NET title, or a NET decision about where a paragraph starts, would have attached a Hebrew-text outline to this Greek. That was refused.

## The two files

| File | Title | Abbreviation | Verses | Notes | Chapters |
| --- | --- | --- | --- | --- | --- |
| `ABT-LXX.bible` | Ark Bible Translation - LXX (Rahlfs-1935) | ABT-LXX | 28,861 | 2,720 | 1,136 |
| `ABT-LXX-a.bible` | Ark Bible Translation - LXX (Rahlfs-1935) - alternate text | ABT-LXX-a | 1,475 | 110 | 52 |

The alternate file is Joshua A, Judges A, Tobit S, Daniel Th, Susanna Th, and Bel Th. It is its own text. It shares Marvel book numbers with the matching main books, and it is not stored as footnotes on those books.

Each file has the five BibleMate tables.

`Details` holds the title, the abbreviation, and the preface in `Information`. That preface is structured markdown, the text of `information.md` in this folder, with a short opening that says which of the two files is open. The other columns are version 1, Old Testament on, New Testament off, Apocrypha on, and Strong's numbers off.

`VersesPlain` is the English with one leading space, the way NET stores a plain verse. One row per verse.

`Verses` is the same English with each rendered span wrapped as `<en id="wlWORDID">...</en>`.

`Notes` holds the book-by-book notes and the verse notes. See below.

`Bible` holds one HTML chapter per row: sub-headings, paragraph gaps, poetic line breaks, the verse number, the note markers, and the tagged verse text.

## Tagging the English to this Greek

The WordIDs come from `13_morphology_table/morphology_LXX_revised.sqlite`. NET uses the prefix `wh` because its WordIDs belong to a Hebrew Old Testament and a Greek New Testament. These files use `wl` because the WordIDs belong to this Septuagint. A WordID is unique across the main text and the alternate text, so one `Translation` column covers both files.

A tag can hold more than one English word when those words render one Greek word. The same WordID can appear twice in a verse when the English for that Greek word is split, as with "Let" and "come to be" for one verb. Punctuation stays outside the tags, except a mark that sits between two words owned by the same Greek word. Quotes are escaped as `&quot;`. A Greek word that the English does not render has an empty `Translation` and no tag. The article that Greek uses and English omits is the usual case.

The alignment is done verse by verse. It does not copy the `Gloss` column, and it does not trust `Interlinear` when that cell has been swapped with a neighbor. The order of assignment is:

1. A multiword gloss that actually occurs in the verse is locked as a phrase, such as "three hundred" or "lay down". Numerals use the lexicon gloss rather than `Interlinear`, because the interlinear pass had split numbers onto the wrong neighbors. A hyphen between two number words is a separator, so "sixty-five" can belong to two Greek words.
2. Remaining content words are locked left to right by the best match against the interlinear gloss and the first lexicon sense. An exact closed word such as "the" or "and" scores nothing, so a noun whose interlinear cell says "the" cannot steal the article. A tie keeps the leftmost English word inside a small window, so a repeated word such as "light" stays in order, while a one-word inversion such as "God made" can still fit.
3. An interlinear hit is dropped when a different Greek word within four tokens has that English word as a lexicon sense. That is the swap check.
4. Leftover content words are paired in order with leftover Greek words. English already reserved for an article, a preposition, a conjunction, or a particle is not taken in this pass.
5. An article takes the "the" immediately before the noun it governs.
6. A preposition looks back a few tokens, skipping articles already assigned, for its own English word.
7. Conjunctions and particles take "and", "but", "or", "for", "therefore", and the like in the local gap. καί is handled before δέ.
8. A form of "be" or "become" takes a copula next to its predicate, then a near free copula if that fails.
9. A supplied "a", "an", "the", "O", or "of" joins the following noun. Helpers and an infinitive "to" join an adjacent verb. "Let", "shall", and "will" look forward to the next verb, so "Let light come to be" does not attach "Let" to "said".
10. Anything still free joins the nearest word that already has an owner. A leftover copula joins the previous word when the next word is not a verb, which keeps "darkness was" together and leaves "above" on the preposition.

After the tags are written, stripping them and unescaping the punctuation must rebuild the source English. The write refuses to save the files if any verse fails that check. The last full write had no such failure: 28,861 main verses and 1,475 alternate verses. That check proves the English is complete and in order. It does not by itself prove that every Greek word owns the English that translates it. Where `Interlinear` has swapped two neighboring senses, a long English span can still sit on the wrong WordID. The `Translation` cell is then the text inside the `wl` tags for that WordID, including punctuation that fell inside the span, with discontinuous pieces joined by a space. Empty cells remain for Greek that has no English. On the last count, 522,297 of 623,693 morphology rows had a translation.

## Notes

Verse notes come from `14_English_translation/translators_notes/notes.tsv`. Book notes come from the markdown files in `14_English_translation/book-by-book_notes`. `README.md` in that folder is the index, not a note.

A book note is stored on the first verse that this file actually contains, which is not always 1:1. Lamentations begins at chapter 0. The Epistle of Jeremiah, Sirach, and the Odes begin at verse 0. Susanna in the main file begins at 1:6. Joshua A begins at 15:21. If that same verse also has a translators' note, the two stay as two rows. They are not merged.

Note ids start again at `N1` in every chapter, in verse order. They are not numbered through the whole book. On a shared verse the book note comes first, so Genesis 1:1 is `N1` for the book note and `N2` for the verse note. Psalm 3, which has two notes, is `N1` on verse 1 and `N2` on verse 4. In the chapter HTML the markers sit at the beginning of the verse, after the verse number: `<sup><ref onclick='bn(BOOK, CHAPTER, VERSE, "N1")'>&oplus;</ref></sup>`.

Five notes describe verses the Greek does not contain: Exodus 25:6, 32:9, 35:8, 35:15, and 40:7. They are kept in `Notes` under those verse numbers. There is no verse row, so the chapter HTML has nowhere to hang a marker. Each of those notes says that the verse is not in the text.

Alternate notes are the rows whose text begins "This note is for ", plus the six alternate book files (`6-joshua-a.md`, `7-judges-a.md`, `27-daniel-th.md`, `73-bel-th.md`, `75-susanna-th.md`, `88-tobit-s.md`). The main file takes the rest. A book note is turned into HTML from the markdown: a heading line becomes a bold paragraph, other paragraphs become `<p>` elements, and backticks are removed. A verse note is one escaped paragraph.

The main file has 2,720 notes: 54 book notes and 2,666 verse notes, the five gap notes included. The alternate file has 110 notes: 6 book notes and 104 verse notes.

## Sub-headings

A sub-heading is a short editorial title for a stretch of the chapter. It is not the first line of the translation pasted above the verse. The first attempt did that, one heading at the start of every chapter, and it was rejected. The headings now in the `Bible` table are a second pass. They were generated from this English and written into the chapter HTML without running the word alignment again.

`NETn.bible` was read to see what kind of thing a sub-heading is, and where the HTML puts it. A NET heading is a few words naming the subject, such as "The Creation of the World" or "The Death of Abraham", set as `<u><b>TITLE</b></u><br><br>` before the verse number. A later heading in the same chapter is preceded by a blank line. That markup is what these files use. The words, and the verse at which a heading starts, were worked out here.

A heading starts at the first verse of the chapter, and again where the English changes subject. The cues are formulas in this translation:

- A strong break may start a section even close to the previous one: "these are the generations", "this is the book of", "the word of the Lord", "a vision" or "the vision", "the burden", "it happened after", "after these things", and "this is the law" (or covenant, blessing, prayer, or song).
- A medium break needs at least five verses since the last heading: "it happened", "in those days", "the Lord spoke to", "God said to", "Moses spoke", "the angel of the Lord", "these are the names", "these are the sons", and "these are the years".
- In Leviticus, Numbers, and Deuteronomy, a new case that begins "If his", "If a man", "If you", and the like can start a section after four verses.
- Genesis 1 is special only in that each `And God said, "Let` is a new act. That rule is not applied to any other chapter.
- A section is not opened on the last verse of a chapter unless the gap is at least three verses.
- Psalms, the Psalms of Solomon, the Odes, and the poetic chapters of Job stay one poem unless a strong formula appears. Job 1, 2, and 42 are prose and may break like other prose.

The title is then a name for that stretch, not a clipping of its first sentence. The generator looks for a pattern and turns the verb into a noun where it can: "God made the sky and the earth" becomes "The Making of the Sky and the Earth"; "God tested Abraam" becomes "The Testing of Abraam"; "Abraam died" becomes "The Death of Abraam"; "these are the generations of Ismael" becomes "The Generations of Ismael". A repeated refrain in a poem can become the title, which is how Psalm 23 is "The King of Glory". A list of place names becomes "The Cities". "Let there be light" becomes "The Light". The names are the names of this translation, so the heading says Abraam, Chettoura, and Ismael.

The main file has 1,608 headings across 1,136 chapters. 288 chapters have more than one. The alternate file has 94 headings across 52 chapters, and 23 of those chapters have more than one.

Genesis 1 is the clearest example. NET gives that chapter a single heading. This file gives it nine, because the Greek narration marks six days of speech:

- verse 1, The Making of the Sky and the Earth
- verse 3, The Light
- verse 6, A Dome
- verse 9, The Dry Land
- verse 11, The Pasture Grass
- verse 14, The Lights
- verse 20, The Creeping Creatures of Living Lives
- verse 24, A Living Life
- verse 26, The Human

Genesis 25 is five sections of this text, not NET's outline: The Sons of Chettoura at verse 1, The Death of Abraam at verse 7, The Generations of Ismael at verse 12, The Years of Ismael at verse 17, and Esau and Jacob at verse 19. NET opens the same chapter number with "The Death of Abraham" at verse 1, because its Hebrew text and its outline are different. The resemblance of "The Death of Abraam" to a familiar title comes from the subject of the section, not from copying NET's heading list.

Some titles are still thin, because the rule had little to name: "Hallelujah" where that is the verse, "Hear, Israel" where the verse opens that way, "Of Solomon" on a psalm superscription. Some stay close to the wording of this translation on purpose. "A Living Life" and "The Creeping Creatures of Living Lives" are the Septuagint's phrases for the animals, turned into titles, rather than a Hebrew-text label such as "Land Animals". A heading can share content words with its verse. "The Making of the Sky and the Earth" shares words with Genesis 1:1. It is a title because it names the act. It is not the sentence.

## Paragraphs and poetic lines

Paragraph breaks were also taken from this English, not from a list of NET verse numbers.

In prose, a new paragraph opens when the verse begins a scene: "it happened", "after these things", "in those days", "these are the names", "the word of the Lord", "a vision", and the same family of openings. A new paragraph also opens when the verse begins “And God said”, “the Lord said”, “Moseus said”, or “Jesus said”, unless the previous verse already ended on a colon that introduces that speech. The gap is `<br><br>`, which is a blank line in BibleMate. Verses that continue the same speech or the same scene stay in one paragraph, separated only by the verse number.

Poetry is Job outside chapters 1, 2, and 42, Psalms, Proverbs, the Song of Songs, Lamentations, Sirach, Wisdom, the Psalms of Solomon, and the Odes. BibleMate draws a line break only when the `<br>` sits inside the `<verse>` element. A break placed between `</verse>` and the next `<verse>` is dropped, and the poem is painted as one paragraph. The breaks are therefore inside the verse, and each poetic line is indented with `&emsp;&emsp;`, which is the same markup NET uses to make a line show as poetry.

Where the line falls is taken from this English, not from NET's Hebrew lineation. Each verse begins on its own indented line. Inside the verse, a new line begins after `.` `?` `!` or `;` when that mark is outside quotation marks. The break is never left inside an `<en>` tag. When one Greek word covers the end of a sentence and the start of the next, the tag is closed before the break and opened again on the next line with the same WordID. A break left inside the tag does not start a new line: the word is pushed across the row, which is what happened to "God" in Psalm 3:8 and "remember" in Psalm 24:7 before this was corrected. A psalm title that fills the start of a verse ("A psalm for Dauid", "For the end", "Hallelujah") stays on the verse-number line, and the poem under it begins after a blank line. "An interlude" stays at the end of the line it closes, and the next verse begins after a blank line. Those books do not also take the prose paragraph rule. A new sub-heading inside them is still set off with a blank line.

The chapter HTML for the first verse is `<verse>`, then the heading, then the verse number, then any note markers, then the tagged text. A later heading is `<verse><br><br>`, then the heading, then the verse number. A prose paragraph without a new heading is a blank line and then the verse. A later line of a poem is `<br>&emsp;&emsp;` inside the same verse, and the next verse opens with `<br>&emsp;&emsp;` before its verse number.

## Formatting issues and how they were handled

The chapter HTML was rewritten three times after the first save. Each pass fixed a display problem that the previous pass had left. The English verses, the `wl` alignment, and the morphology `Interlinear` column were not redone. Only `Bible.Scripture` changed in the last two passes, and `Notes.ID` changed when the note numbers were restarted. `Verses` and `VersesPlain` were left as they were.

### Sub-headings were the opening sentence

The first `Bible` table put one heading at the start of every chapter, and the heading was the opening line of the translation. Psalm 3 was titled with the first words of its own superscription, and a chapter that changes subject had no later heading. That is not a sub-heading. A sub-heading is a short name for a stretch of the chapter, and a chapter can have several.

`NETn.bible` was opened only to see the kind of title BibleMate expects, and the HTML it uses: `<u><b>TITLE</b></u><br><br>` before the verse number, and a blank line before a later title. NET's words and NET's verse numbers were not copied. NET translates a different text. Genesis 1 in NET is one heading, "The Creation of the World". This file has nine, one for each act of speech in the Greek. Genesis 25 in NET opens with "The Death of Abraham" at verse 1. This file puts "The Sons of Chettoura" at verse 1 and "The Death of Abraam" at verse 7, because that is where this Greek changes subject. The names are this translation's names.

The headings were generated from this English. A new one starts at a formula that changes the subject ("these are the generations", "the word of the Lord", "it happened", a new "If…" case in the law books, and each "And God said, Let" in Genesis 1). The title names the act: "God made the sky and the earth" becomes "The Making of the Sky and the Earth". The main file now has 1,608 headings, and 288 chapters have more than one. The alternate file has 94 headings, and 23 chapters have more than one.

### Note numbers ran through the whole Bible

The first numbering gave every note in the file one running id. Psalm 3 then showed N1368 and N1369. BibleMate numbers the notes of each chapter from N1, as NET does: Psalm 2 starts at N1, and Psalm 3 starts at N1 again. The ids in both ABT files were rewritten that way, in verse order inside the chapter. A book note on the same verse stays first, so Genesis 1:1 is N1 for the book note and N2 for the verse note. Psalm 3 is N1 on verse 1 and N2 on verse 4. The marker in the chapter still sits after the verse number.

### Poetic lines did not display

The first poetic layout put the line break between verses: `</verse><br><verse>`. BibleMate drops anything between those two tags and paints the chapter from the inside of each `<verse>`. Psalm 3 therefore appeared as one paragraph, even though the file contained breaks.

A second mistake made that worse. The only break placed inside a verse was a split on a semicolon, and only when the verse had exactly one. This English uses the semicolon rarely, and the Psalms use it not at all, so no psalm verse had an internal break.

The layout was changed to the pattern that BibleMate actually draws, taken from the shape of a NET psalm and not from its lineation. The `<br>` is inside the `<verse>`. Each poetic line is indented with `&emsp;&emsp;`. The next verse of a poem begins `<verse><br>&emsp;&emsp;<vid…>`. A later line of the same verse is `<br>&emsp;&emsp;` before that line.

Where the line falls comes from this English. Each verse starts a line. Inside the verse, a new line starts after `.` `?` `!` or `;` when the mark is outside quotation marks. Psalm 3:2 therefore breaks after "become many?" because the English has a question mark there, not because NET breaks the Hebrew at that point. A psalm title ("A psalm for Dauid", "For the end", "Hallelujah") stays on the verse-number line, and the poem under it starts after a blank line. "An interlude" stays at the end of the line it closes, and the next verse starts after a blank line. Job 1, 2, and 42 stay prose. The other poetic books are Psalms, Proverbs, the Song of Songs, Lamentations, Sirach, Wisdom, the Psalms of Solomon, the Odes, and the rest of Job.

### A break inside a word tag shoved the word across the line

After the lines were moved inside the verse, a random check of Psalm 3 and Psalm 24 still showed a broken line. In Psalm 3:8, "God." sat alone on the right, and "Save me, my" shared a row with "For you struck…". In Psalm 24:7, "remember." sat on the right of "do not", and "According to your mercy…" did not start a clean line. Psalm 24 here is this edition's Psalm 24.

The cause was the same in both verses. One Greek word had been given an English span that includes the period and the first word of the next sentence. Psalm 3:8 has `wl382929` covering "God. For". Psalm 24:7 has `wl387477` covering "remember. According". The line break was cut at the period, but the cut was left inside the tag:

```html
<en id="wl382929">God.<br>&emsp;&emsp; For</en>
```

BibleMate draws an `<en>` tag as one unit. A `<br>` inside it does not start a line. The `&emsp;&emsp;` only pushes the word to the right. A count of the chapter HTML found 555 breaks in that position, mostly in Job and the Psalms.

The break is now outside the tag. The tag is closed on the first line and opened again on the next line with the same WordID, so the mapping is unchanged:

```html
<en id="wl382929">God.</en><br>&emsp;&emsp; <en id="wl382929">For</en>
```

```html
<en id="wl387477">remember.</en><br>&emsp;&emsp; <en id="wl387477">According</en>
```

After that rewrite, both files were scanned again. No `<br>` remains inside an `<en>` tag, and in every chapter the number of `<en>` openings matches the number of closings.

## What was checked

Stripping the `wl` tags rebuilds every verse of both English files. The `Translation` column matches the text inside those tags. Genesis 1:1 still has the book note before the verse note, both after the verse number, and both numbers are N1 and N2 of that chapter. Genesis 1 has the nine headings above, and a mid-chapter heading such as "A Dome" is preceded by a blank line. Psalm 3 shows a line inside the verse, indented, with N1 and N2, and the break in verse 8 falls between two tags rather than inside one. The other tables were left in place when the `Bible` column was rewritten. The morphology `Interlinear` column was not touched.
