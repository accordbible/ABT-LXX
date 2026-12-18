I name the English translations of the LXX as:

* `Ark Bible Translation - LXX (Rahlfs-1935)` with an abbreviation `ABT-LXX`
* `Ark Bible Translation - LXX (Rahlfs-1935) - alternate text` with an abbreviation `ABT-LXX-a`

I want you to create two sqlite files `ABT-LXX.bible` and `ABT-LXX-a.bible` in '15_tagging_English_translation', that contains the English translation you have done in '14_English_translation/LXX_final_main.csv' and in '14_English_translation/LXX_final_alternate.csv'.

I want you to tag the English translation of the LXX and format it for use with BibleMate AI project, like the bibles in ~/biblemate/data/bibles.  For your convenience, I already place examples in '15_tagging_English_translation/references_HebrewOT_GreekNT_tagging/'

'15_tagging_English_translation/references_HebrewOT_GreekNT_tagging/NETn.bible'
'15_tagging_English_translation/references_HebrewOT_GreekNT_tagging/tagged_translations.sqlite'

The `NET` column in the `tagged_translations.sqlite` `morphology` table records the mapping of the translation to the source text Hebrew OT / Greek NT.

One difference: The bibles in ~/biblemate/data/bibles are currently tagged to map the Hebrew OT and Greek NT source.  I want you to tag the LXX English translation to map the LXX Greek source.

The NET word in the `NETn.bible` e.g. O.T. words are tagged like `<en id="wh2">the beginning</en>`, the `wh` numbers tag the mapped WordID numbers as in `tagged_translations.sqlite`.  For the `ABT-LXX` and `ABT-LXX-a`, I want you to tag the English words with `wl` prefix instead.  You fill in the `Translation` column in the morphology table of '13_morphology_table/morphology_LXX_revised.sqlite' to map your translations, aligning the taggings with `wl` numbers in the sqlite files `ABT-LXX.bible` and `ABT-LXX-a.bible`.

To align with the BibleMate sqlite bible file format, like the one in NETn.bible, there should be tables tables for each file of `ABT-LXX.bible` and `ABT-LXX-a.bible`.

`Details` - contains the information about the translation.
`VersesPlain` - contains the plain text of your translations.
`Verses` - contains the tagged verses of your translation.
`Notes` - contains notes, in the case of `ABT-LXX` and `ABT-LXX-a`, they should be the notes in '14_English_translation/book-by-book_notes' and in '14_English_translation/translators_notes/notes.tsv'.  The book notes should be regarded as the first verse note in the book, e.g. content of `1-genesis.md` should be note entry 1 1 1. In cases where there are also translators_notes in the same verse, the book note and the verse note should be in separate entries, instead of combining them.
`Bible` - contains formmated chapters that include titles like `The Creation of the World`, divisions of paragraphs, poetic linebreaks where applicable like Psalms, and notes marker and tags which links to the notes in the `Note` table.  In the case of `ABT-LXX` and `ABT-LXX-a`, the note markers should be placed in the beginning of the verses.  In cases where there are both book note and verse note in the same first verse of the book, place book note in front of the verse note.

Think how to implement it effectively step by step.  For example, it may make more sense to do the tagging and mapping Greek to translation first as you have already known how you youself translate from the Greek text.  You may do the table `Bible` later, as you need to work out the titles, paragraphs, poetic line breaks?  remember not to simply copy the titles or paragraph division, as the NETn was translated from a different source, not LXX.  so, work out those formatting issues based on the Greek text or your translation.

Do you understand what to do?


