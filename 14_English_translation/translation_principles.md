# How this English Septuagint was made

This note is for a reader of `LXX_final_main.csv` and `LXX_final_alternate.csv`. It records the principles that governed the work, the method verse by verse, the glossary habits that are not identical in every book, and the checks that closed the files.

The English is the work of Eliran Wong, assisted by multiple AI models. The Greek is Alfred Rahlfs’ edition in its CATSS / CCAT computer form. Eliran did not produce that text. From 2017 he integrated it with the morphology, the lexicon, and the other layers of this corpus, to a depth that no other open-source Septuagint project has yet matched, and he directed the translation. The Greek was translated book by book under those directions, with the assistance of multiple AI models, from Genesis through the alternate file. The opening books and the later books are this one translation. A few surface habits are not the same from the first book to the last. Those habits are described below. They are a difference of wording, not a ranking of the books. The main file now has 28,861 verses. The alternate file has 1,475 verses. Both files still have four fields on every line: book, chapter, verse, and text. Only the text field was replaced. No verse was invented to fill a gap in the Greek, and no verse that is present in the Greek was dropped.

## The three choices that never moved

Three choices were fixed before the book-by-book work, and they still describe both files. They are written out in `translators_notes/three_choices.md`.

1. Translate this Greek, including the places where the Septuagint does not say what the Hebrew says. Genesis 1:2 in this file says the earth was invisible and unformed, and a spirit of God was being carried above the water. That is the English. The translation does not correct the Greek toward a Hebrew reading, and it does not smooth a Septuagint oddity into a familiar English Bible phrase.

2. Hold one glossary for the whole corpus, so that a technical word is not quietly replaced by a near synonym the next time it appears. The early list is `translators_notes/glossary.md`. How that list was kept, and where a book uses a different surface habit, is described below. A reader who needs the verse-level remark goes to `translators_notes/notes.tsv`.

3. Translate the alternate file as its own text. Joshua A, Judges A, Tobit S, Daniel in Theodotion, Susanna in Theodotion, and Bel in Theodotion are not footnotes on the main books that share their numbers. Where a note would otherwise collide with a note already written for the main book, the alternate note begins by naming its text: “This note is for Joshua A,” “This note is for Daniel Th,” and so on.

Modern standard English means current wording, complete sentences where the Greek gives a sentence, and no imitation of a particular published translation. Thee, thou, and unto were not the target. The work also refused to borrow the phrasing of NETS, the NRSV, or the NIV.

## What a verse is in these files

Each line is one verse in the numbering of this edition. A heading that the file numbers as verse 0 stays verse 0. A chapter that the file does not contain is not supplied. Joshua A begins at 15:21 and has no chapters 16 and 17. Tobit S lacks 4:8–18, 9:4, 13:8–10, and 14:9. Those absences are in the Greek file. Filling them would have been a different book.

The Greek that was translated is the tagged text in `11_end-users_files/MyBible/Bibles/`. Each Greek word carries a lexicon number. The lexicon is `11_end-users_files/MyBible/Lexicon/Lexicon_MyBilbe.csv`. The filename is spelled that way in the project. A lookup is the letter G plus the digits of that number. The short English gloss is the last field of the lexicon row. The lemma is the field four places from the end.

That machinery matters because the gloss is a hint, not a sentence. When the short gloss is the wrong sense for the sentence, the English follows the sentence and the note records the number. When the file’s own tag and the shape of the word disagree, the tag decides, unless following the tag would reverse the sentence. Then the sentence wins, and the note says what the tag called the word. Examples from the later books: a form tagged “bind” when the sentence is beseeching; a form tagged “weight” when the sentence is the citadel of Susa; “crag” when the sentence is frost in a list of weather; “skiff” when the sentence is a trough. The note is there so a reader can see the disagreement instead of having it hidden inside a smooth sentence.

Personal and place names use the modern English form readers know: David, Joseph, Abraham, Moses, Joshua son of Nun, Nebuchadnezzar, Jehoiakim, Judea. The Greek often spells these differently. The English uses the known name anyway. Where one Greek spelling covers two people that English usually distinguishes, the English distinguishes them. Daniel’s Babylonian name is Belteshazzar, and the king in Daniel 5 is Belshazzar, though the Greek writes both with the same letters. Judas in the books of the Maccabees stays Judas. Jesus Christ in the Odes, and Jesus son of Sirach, stay Jesus. A name with no established English form stays close to the Greek, and so does a word kept because it carries a pun. Ausitis is Job’s country. Eddekel, Ophaz, maozin, and ephadano stay close to the letters when an English gloss would hide the reading. The writing on the wall stays mane, phares, thekel. In Susanna, Theodotion, the mastich is split and the holm oak is sawn, because the Greek puns on those words.

## Accuracy

Accuracy here means the English can be set beside this Greek and the reader can see what the Greek said, including its articles, its negatives, and its odd word order when the oddity is the point.

An article is information. “The Lord” is κύριος when the word names God. A human addressed as κύριε is “lord,” without a capital and without an added “O,” when the speaker is talking to a king, to the interpreting messenger, or to the angel before he is known as God. “A god” stays “a god” when the Greek has no article, even when the speaker means the God of Israel. “His god,” with the article, is still lowercase when the god is Nebuchadnezzar’s. Idol gods with the article stay “the gods.” The early glossary already said that a human master is “master” or “lord” from the context. The later books applied that rule sentence by sentence, and recorded the doubtful cases.

A negative is information. οὐ μή is “shall not” or “will not,” not a softened “may not.” A future that the Greek states as a future stays future, even inside a vision. A present that the Greek uses for a past scene stays present when that present is the vivid tense of the vision. Daniel “falls” upon his face in Daniel 8 because the Greek verb is present.

An infinitive after “said” is indirect. “He said to bring a scroll” is not put in quotation marks. ὅτι with a third person is indirect and is not quoted. ὅτι with a first or second person can be the mark of direct speech, and then it is quoted. ὅτι that means “because” or “that” inside a speech that is already quoted is not turned into a second set of quotation marks. An oath introduced by εἰ is quoted as the oath. An oath told with ὅτι and a third-person verb is reported, not quoted again.

Speech is wrapped in double quotation marks. A speech inside a speech uses single quotation marks. A third nesting returns to double marks. A speech that opens in one verse and closes in a later verse is left open across those verses. The count of quotation marks is required to be even inside a chapter, not inside every verse. A chapter that simply continues a speech from the previous chapter, with no new verb of speaking, is not wrapped again. Daniel 11 is that kind of chapter: the messenger is still speaking, so the chapter is not put in quotation marks as if someone had begun again. Daniel 12:1–4 continues the same way. A new verb of speaking later in Daniel 12 opens a new quotation.

The song, the prayer, and the letter are not all treated alike. Words introduced by a verb of speaking are quoted. A prayer the speaker simply prays, a bare command, and a song with no verb of speaking are not wrapped as if they were a citation. A letter that is the whole chapter is not wrapped as one quotation. Speeches inside that letter are quoted. A letter introduced by “he wrote” is quoted.

“Look” renders ἰδού. At the start of a sentence it is “Look.” After “and” in the middle of a sentence it is “and look.” “See” renders the direct command ἰδέ or ἴδετε, and it stays “See” even in the middle of a speech. Ordinary seeing, and the future “you shall see,” are not written “See.” βλέπω is the other verb of seeing, kept distinct from ὁράω. Looking in, looking up, looking on, and seeing clearly stay separate verbs when the Greek uses separate verbs.

## Consistency, and where the files do not match

Consistency was the hard requirement, and it is also the place where a reader will find a real seam in the finished work.

The early glossary, written for the opening books and kept in `translators_notes/glossary.md`, fixes a set of choices that the main file still shows:

- οὐρανός is “sky.” “Heaven” is reserved for God’s dwelling rather than the sky overhead. Genesis says God made the sky and the earth, and called the dome Sky.
- στερέωμα is “dome.”
- παράδεισος is “garden.” The garden of Genesis 2–3 is “the garden of delight.”
- ψυχή moves among “life,” “living creature,” and “person,” according to the sentence.
- Ἰησοῦς son of Ναυη is “Joshua son of Nun.”
- A sacrifice σωτηρίου is “a sacrifice of deliverance.”
- Familiar English possessives and the word “forever” are used in the opening books. Genesis alone has three verses with “forever” and a large number of ordinary English apostrophes.

Some of those habits are not the same in every book. The counts below describe the difference. They do not rank the books:

- Apostrophes of the ordinary English kind (`'s`, `n't`, `O'`) are common in Genesis (166 verses), Exodus (61), Leviticus (35), Numbers (21), and Deuteronomy (30). They fall off through the Kingdoms and are absent from 2 Kings onward in most books. The alternate file has none.
- “Forever” clusters in Genesis, Exodus, Deuteronomy, the Kingdoms, Chronicles, and the Psalms. From Ezra through the prophets it is almost entirely gone. The phrase “for the age” does not occur in the main file. It is a mark of the alternate file, where εἰς τὸν αἰῶνα and its cousins are “for the age,” “for the ages,” “until the age,” “from the age,” and “for the age of the ages,” and are never rendered “forever” or “never.”
- “Unto” survives in a handful of main-file verses, mostly in 4 Maccabees, with scattered cases in Judges B, the Psalms, and 2 and 3 Maccabees. The alternate file has none. In the later work, ἕως of space or extent is “as far as,” and ἕως of time is “until.”
- The alternate file says “the heaven” where the main file’s opening books would have said “the sky,” and Susanna, Theodotion, says “paradise” where the early glossary says “garden.”

Both wordings belong to this translation. Rewriting Genesis so that “sky” became “heaven,” or rewriting Daniel, Theodotion, so that “for the age” became “forever,” would have erased a real difference of habit. A reader comparing a verse in Genesis with a verse in the alternate Daniel should expect those habits to differ. The later file is not a better translation of its Greek.

Inside each layer, the consistency that was protected is the refusal to collapse two Greek words into one English word. The later books, and especially the alternate file, keep pairs such as these apart:

- life (ψυχή) and living (ζωή); a living thing (ζῷον)
- mercy (ἔλεος) and alms (ἐλεημοσύνη)
- sanctuary (ναός), temple (ἱερόν), and holy place (ἁγίασμα)
- book (βίβλος) and scroll (βιβλίον)
- a seven (ἑβδομάς) and the number seven (ἑπτά); a seven is not called a week
- year (ἔτος) and cycle (ἐνιαυτός); time (χρόνος) and season (καιρός); hour (ὥρα)
- save (σώζω), salvation (σωτηρία), and the saving (σωτήριον); deliver (ῥύομαι); ransom (λυτρόω)
- slave (δοῦλος, δουλεύω) and serve (λατρεύω)
- hear (ἀκούω), heed (εἰσακούω), listen (ἐπακούω), and listen to (ὑπακούω)
- sword (ῥομφαία) and dagger (μάχαιρα)
- know (γινώσκω), be aware (οἶδα), and be well aware (ἐπίσταμαι)
- remember (μιμνήσκομαι) and be mindful (μνημονεύω)

When a lexicon gloss offered a synonym that would erase one of these pairs, the sentence kept the pair and the note named the gloss. Salvation stays “salvation” even when a gloss says “safety.” Alms stay “alms” even when a gloss says “mercy.”

## Fluency

Fluency was the sentence, not a smoother book. The English is modern. It begins a sentence with “And” when the Greek begins with καί, because that is how this Greek joins its narrative. It does not aim at the cadence of the King James Version, and it does not aim at the cadence of a contemporary dynamic translation.

A stiff sentence was accepted when the stiffness is the Greek. “A pressure, a pressure such as has not happened” repeats because the Greek repeats the noun. “You grown old of bad days” keeps a vocative that has no ὦ and therefore gets no added “O.” “Rightness,” “a lawsuit,” “a filling up,” and “a filling again” are kept distinct because the Greek words are distinct, even when a more fluent English would have said “righteousness,” “court,” and “fulfillment” for all of them.

Fluency was allowed to choose the English order of a clause, the placement of a name, and the decision to say “he” when the Greek leaves the subject to the verb. It was not allowed to choose a different event, a different speaker, or a different tense. Lists of offices, spices, stones, and nations stay lists. They are not summarized as “various officials” or “all kinds of nations.”

Proper style for a speech was a fluency decision that also served accuracy. The speaker’s own prayer is not put in quotation marks merely because it is elevated language. A command inside a narrative of command stays a command. Nested speech, as when Daniel quotes the Lord while he is already speaking, is marked so the reader can hear the change of voice.

## Notes

`translators_notes/notes.tsv` has a header and about 2,770 notes. The columns are book, chapter, verse, and note. The ordinary aim in the later books was two notes in a chapter, on verses that exist and that did not already have a note. The note tells the reader which Greek word produced an unusual English word, where the article is missing, where a name is shared, or where the file’s tag and the sentence disagree. Notes do not use quotation marks. A speech inside a note is retold without them. The later notes also avoid apostrophes, so a possessive is “of my father” rather than “my father’s.”

The notes are not a commentary. They do not explain the history behind a prophecy, and they do not tell the reader what the Hebrew says instead. They explain the English that was chosen for this Greek.

## What was checked before a chapter was kept

For each block of verses that was written into the alternate file, the write itself was refused if any of the following failed:

- The file still had 1,475 lines, and every line still had three tab characters.
- Every verse of that chapter in the Greek was present in the replacement, and no extra verse had been created.
- The chapter’s double quotation marks were even, and its single quotation marks were even.
- The text contained no `'s`, `n't`, or `O'`.
- The text contained no whole word “unto,” “never,” or “forever.”
- A note was appended only when that book, chapter, and verse did not already have a note.

The same line-count and field check was the close of the whole project. The main file has 28,861 lines and no remaining Greek tags. The alternate file has 1,475 lines and no remaining Greek tags. Both still have four fields on every line.

## What this translation is not

It is not a revision of the Hebrew, and it is not a harmony of the main Greek with the alternate Greek. A reader who wants the Old Greek Daniel and the Theodotion Daniel must read both files. The same is true of Joshua, Judges, Tobit, Susanna, and Bel.

It is not one frozen dialect from the first verse of Genesis to the last verse of Susanna. The opening books show the first glossary, including “sky,” “dome,” “forever,” and ordinary apostrophes. The later main books drop most of the apostrophes and most of the “forever.” The alternate file uses age-language, “the heaven,” no “unto,” and no apostrophe of possession. The book-by-book notes in `book-by-book_notes` say what each book asked of that method. None of these layers is a correction of another.

The early glossary and the later pair-list are both this translation. Where a word differs, the verse shows the choice that book uses, and this note is the explanation.
