# Apocrypha Extension (Books 70–91) — Shared Brief for All Note Types

This extension brings the existing note types to the fifteen non-canonical LXX books present in the six editions. Everything that applies per type in its own AUTHORING_BRIEF.md applies here too — same schema, same tags, same hard rules, same NO-TRIM rule, same DB-verbatim Greek verification, same EN↔TC parity discipline at translation time.

## The books (Marvel/ABT numbers)
| # | Book | Chapters |
|---|------|----------|
| 70 | Baruch (incl. Epistle appended as chs 6-8 if the text does so) | 5 |
| 73 | Bel and the Dragon | 1 |
| 75 | Susanna | 1 |
| 77 | 1 Esdras | 9 |
| 79 | Epistle of Jeremiah | 1 |
| 80 | Judith | 16 |
| 81 | 1 Maccabees (Greek text) | 16 |
| 82 | 2 Maccabees | 15 |
| 83 | 3 Maccabees | 7 |
| 84 | 4 Maccabees | 18 |
| 87 | Sirach (incl. the Greek translator's prologue as ch 0/ch 51 ordering per the edition) | 51 |
| 88 | Tobit | 14 |
| 89 | Wisdom of Solomon | 18 |
| 90 | Psalms of Solomon | 18 |
| 91 | Odes (Exod 15 song first; the edition's LXX odes collection) | 14 |

**Verify before authoring:** chapter/verse spans per book straight from the DB (`SELECT MIN(Chapter), MAX(Chapter), COUNT(*) FROM Bible WHERE Book=?` in an ABT-LXX edition, or from `morphologyLXX.sqlite`) — the table above is orientation, not authority.

## Anchoring and text
- Greek text: `21_new_lxx_updates/morphologyLXX.sqlite`, table `morphology`, `Source='main'` for these books. Books 73, 75, 88 also have `Source='alternate'` rows (Theodotion-style / Alpha-style texts) — do NOT quote those; quote `Source='main'` only, exactly as for books 1-39.
- An anchor verse must exist in the edition's Bible table (display authority `ABT-LXX.bible`).
- No TC/SC guessing in EN stage.

## Type-specific guidance for these books
- **B ⌂ background** — richest territory in the corpus: Achaemenid and Ptolemaic court procedure (1 Esdras, Esther-era echoes), Hellenistic warfare and provincial politics (1-3 Macc), the Antiochene persecution from a near-contemporary witness (2 Macc), Diaspora synagogue life and tax farming (3 Macc), Egyptian Jewish identity (Wisdom, Letter of Aristeas parallels for Sirach's prologue), Babylonian exile setting (Baruch, Epistle of Jeremiah). Dating guidelines per the B deepening standard: present main scholarly options as named streams with their evidence (e.g. the date of 1 Maccabees' composition; the Hasmonaean timeline of 167-160 BC events; the date of 3 Maccabees under Ptolemy IV vs III debate).
- **E ✎ explanation / ⊕ G word study** — Hellenistic Greek is on display: Wisdom's personified Sophia vocabulary (σοφία, λογικός, ἀτμὶς), Sirach's translator techniques vs Hebrew (where the Hebrew of 2/3 of the book survives), 1 Macc's calque-heavy translation Greek, 4 Macc's philosophical argument vocabulary (ἐγκράτεια, σωφρονισμός).
- **H ✧ theology** — Wisdom's Logos and Sophia christology-adjacent material; 2 Macc's resurrection theology; 4 Macc's martyr-torah rationalism; Tobit's angel/demon anthropology; Psalms of Solomon's Messiah.
- **☦ P** — patristic engagement: Augustine and Origen on Wisdom; Cyprian (Testimonia) on 2 Macc 7; Gregory of Nazianzus/Chrysostom on Maccabean martyrs (their August feast sermons); Jerome's prologues placing these books ("ecclesiastical, not canonical") and his Sirach prologue; Ephrem on Tobit; the citation of Psalms of Solomon in early Christian material.
- **✚ X** — NT dependence and echoes: Wis 2:12-20 ↔ Matt 27:43 (the taunt), Wis 3:7 ↔ post-resurrection imagery, Sir 24's Sophia echoes in John/Colossians language, Heb 11:35's "women received back their dead / others were tortured" = 2 Macc 7, Jude's citation practice, Rev's Baal/Dragon world for Bel.
- **V ⧖ / D ⇄** — selective: Tobit's Aramaic/Hebrew Qumran fragments (4QTob) vs the Greek forms; Sirach Hebrew (Masada/Qumran) vs translator's Greek; Susanna's Theodotion vs Old Greek narrative differences (note them but anchor to main).
