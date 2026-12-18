# Style guide for the refined (smooth reading) translation

Status: frozen for the pilot, to be signed off by Eliran before the full run. Decisions already made by the project owner: **moderate refinement**, **inclusive wording where the Greek clearly refers to people in general**, **pilot first**, **separate refined layout columns**.

## Purpose
A smooth, natural, contemporary English reading text of the same Greek as the literal ABT-LXX. The literal text stays as the study text. The refined text must say everything the Greek says and nothing the Greek does not say, in English a modern reader can read aloud without stumbling.

## Target
- Clear contemporary English at a general-reader level (aim: roughly grade 6–8 by Flesch-Kincaid; report per book).
- Short and medium sentences; break long Greek periods into several English sentences when that helps, without losing any clause.
- Everyday words. Keep necessary theological and technical terms, but never an obscure word where a common word is exact.
- Do not copy wording from any published translation (NLT, NIV, NRSV, NETS, KJV, ESV and others). Follow the *method* (natural English), not anyone's sentences.

## Moderate refinement: what may change
- Word order and sentence structure into natural English.
- Greek idioms into English idioms with the same meaning ("for the age" → "forever"; "it happened" → often dropped or "then"; "to take thought for" → "to care for").
- Resumptive pronouns, repeated "and", redundant "look", doubled words that are only Greek style.
- Passive/active and noun/verb forms, when meaning is unchanged.
- Vocative "O" is added only when natural.
- Contractions: allowed in direct speech when natural (don't, I'll); not in narration.

## What must never change (accuracy gate)
- Facts: who, what, when, where, how many, how much. Every number, measure, name, place, genealogy link and list item stays (lists are not summarised).
- Negation, questions, commands, conditions, wishes, oaths, and the distinction of tense/aspect where it carries meaning.
- Speaker and addressee, and where speech starts and ends (quotation marks as the literal text: double quotes; quote inside quote single; nested again double).
- The Greek reading of this edition, including where it differs from the Hebrew. Do not "correct" toward the Hebrew or toward a well-known version.
- Key terms stay consistent with the project glossary (`14_English_translation/translators_notes/glossary.md`) unless this guide says otherwise.
- Verse boundaries: every verse stays in its own verse. Do not move content across verses and do not merge or drop verses. (A thought that runs over several verses stays split at the same points.)

## Fixed choices
| Greek | Refined English |
|---|---|
| κύριος for God | "the Lord" (not LORD, not Yahweh) |
| θεός with article / Israel's God | "God"; without article only when it matters: "a god" |
| ἰδού | Usually omitted or "Suddenly", "Then", "See". Use "Look" only for something pointed at. |
| εἶπεν ... λέγων | "said" (drop doubled "saying") |
| καὶ ἐγένετο | Often dropped. Use "Then" / "After this" / "When" as the sentence needs. |
| ἄνθρωπος generic | "person" / "people" / "anyone", or "man" when the Greek means a male |
| υἱοὶ Ἰσραήλ | "the people of Israel" (the Israelites), "sons" when literal sons |
| υἱοί / ἀδελφοί in address to a mixed group | "children" / "brothers and sisters" only where the context clearly includes women; otherwise keep "brothers" |
| γένεσις / γενεά | "generation" / "family line" as context needs |
| εἰς τὸν αἰῶνα | "forever" |
| ὁλοκαύτωμα | "burnt offering" |
| ἁμαρτία | "sin" (not "lawlessness" for ἀνομία: "wrongdoing" / "lawless acts") |
| ἔλεος | "mercy" / "faithful love" in poetry, consistently per passage |
| ἀνομία | "lawlessness" or "wrongdoing" |
| ψυχή | "life", "person", "soul", "self" as the sentence needs |
| numbers, measures | keep the Greek measure (cubit, talent, stadion); a modern equivalent only in a note |
| names | modern English forms exactly as in the literal text and the names table; never change a name |

## Poetry and wisdom
Keep poetic lines and parallelism recognisable. Natural English rhythm, but do not merge parallel lines or drop the repetition that is the point of a psalm.

## Notes
Where smoothing hides a Greek feature a reader might want (a pun, a Hebrew–Greek difference, an ambiguous word), give a one-line note in a `refined_notes` file. Notes are written without quotation marks, as in the literal project.

## Per-verse flag
Each refined verse is flagged: `same` (essentially unchanged), `light` (word order, small wording), `heavy` (sentence restructured). Heavy verses get an extra drift check.

## Layout
Titles, paragraphs and poetic line breaks are re-derived for the refined text from its own punctuation, with the same rule as the literal text (break after . ? ! ; outside quotation marks). The refined layout is stored in separate columns.

## Additions after the pilot review (to apply in the full run)
- **Prohibitions and commands.** Greek οὐ + future (and οὐ μή) used as a command is a prohibition: write "You must not ..." or "Do not ...", never the weak "You will not ...". Greek future used as an instruction ("you shall do") is "You must ...". Predictions stay "will".
- **Do not import Hebrew or familiar-version idioms.** If the Greek says "prudent by yourself" (Prov 3:7), do not write the Hebrew-based "wise in your own eyes". Keep what the Greek says in natural words.
- **Keep the Greek verb.** Do not swap a verb for a smoother one that changes the act ("touch" must not become "taste", "scourges and sinew-cords" must not become "whips and rawhide cords") unless the Greek word itself means that.
- **Hard passages stay faithful.** Where the Greek is obscure (for example Isa 53:3), prefer a clear English sentence that stays within the Greek words rather than a familiar interpretation; add a one-line note.
- **Gender.** Use generic wording for generic Greek (ἄνθρωπος "a person ... their/his own" -> "everyone ... their own way"); keep "he/his" for a particular male.
