# ABT-LXX v1.1 — Lexical & Tag-Alignment Audit Report

**Release:** `v1.1` (`2026-12-26`)  
**Scope:** Full-corpus lexical and word-tag audit of **ABT-LXX** (`ABT-LXX.bible`, `ABT-LXX-a.bible`) and its underlying Greek morphology table (`morphologyLXX.sqlite`, 623,693 word rows across 54 Septuagint books + 6 alternate texts), cross-checked directly against **BDAG** and **LSJ** lexicons and harmonized with the sibling Traditional Chinese edition (**ABT-LXX-TC v1.1**).

---

## 1. Executive Summary

An independent automated lexicon audit scanned all **623,693** Greek-to-English word mappings in `morphologyLXX.sqlite` (`RefinedTranslation`) against **BDAG** (Bauer–Danker–Arndt–Gingrich) and **LSJ** (Liddell–Scott–Jones) lexicon entries, flagging **272** candidate rows. Every candidate was then manually verified against the raw BDAG and LSJ entries, the Rahlfs 1935 Greek context, the Hebrew Masoretic Text (where applicable, to detect MT bleed), and the sibling `ABT-LXX-TC` translation:

| Category | Flagged | Verified Outcome | Action Taken in v1.1 |
|---|---:|---|---|
| **Duplicate-word export artifact** (`duplicate_word_glitch`) | 245 (90.1%) | **0** real consecutive word duplicates in `ABT-LXX.bible` plain text (caused solely by split `<en id="wl…">` spans concatenated in a single morphology cell, e.g., `to … to` or `and … and`) | No verse text changes required |
| **Group EN-A** — Substantive lexical / syntax / MT-bleed fixes | 15 | Clear BDAG/LSJ lexical wins; eliminates Hebrew MT bleed or broken syntax; aligns with `ABT-LXX-TC` | **15/15 applied** (`13` in `ABT-LXX.bible`, `2` in `ABT-LXX-a.bible`) |
| **Group EN-B** — Word-tag / morphology cell alignment fixes | 5 | Split-span leakage or shifted glosses between adjacent Greek words | **5/5 applied** (`3` in `ABT-LXX.bible`, `1` in `ABT-LXX-a.bible`, `1` morphology-only in `2 Sam 16:6`) |
| **Group EN-C** — Stylistic & lexical precision polish | 7 | Already-readable renderings tightened to match explicit BDAG/LSJ senses | **7/7 applied** (`6` in `ABT-LXX.bible`, `1` in `ABT-LXX-a.bible`) |
| **Cross-edition alignment** (`Gen 8:11`, surfaced by TC audit) | +1 | `κάρφος` (`wl4126`) is a noun (*twig/sprig*), not a participle (*torn* from MT `טָרָף`) | **Applied** in `ABT-LXX.bible` (`a torn olive leaf` → `an olive leaf sprig`) alongside `ABT-LXX-TC` |
| **Total English updates** | **28 items** | **26 verses** updated in `.bible` files (`22` in `ABT-LXX.bible`, `4` in `ABT-LXX-a.bible`) + `1` morphology-only cell (`2 Sam 16:6`); `Esth 8:12` received 2 fixes in one verse | **100% applied & verified** |

---

## 2. Audit Methodology & Verification Gates

1. **Direct Lexicon Verification:** Every substantive candidate was checked directly against the project's BDAG and LSJ lexicon tables—paying special attention to entries that explicitly cite the exact Septuagint verse (e.g., `LSJ4052` citing `LXX Job 20:26`, `BDAG5964`/`LSJ99617` citing `Prov 21:18`, `BDAG1666` citing `3 Macc 5:17`, `LSJ113117` citing `LXX Judg 10:8 (cod. A)`).
2. **Septuagint-First Principle:** Where an earlier rendering had inadvertently imported a Hebrew Masoretic Text (MT) nuance not present in Rahlfs' Greek (e.g., `Gen 8:11`, `Gen 20:16`, `Gen 31:39`, `2 Chr 34:11`, `2 Esdr 4:11`, `Job 20:26`), the English was restored to the exact Septuagint Greek sense.
3. **Cross-Language Synchronization:** Four high-impact LXX fixes (`Gen 8:11`, `Job 20:26`, `Prov 21:18`, `3 Macc 5:17`) were synchronized simultaneously across **ABT-LXX v1.1** and **ABT-LXX-TC v1.1**.
4. **Database & Study-Note Preservation:** All updates were applied across `Verses`, `VersesPlain`, and `Bible` (chapter HTML) tables while preserving every inline `<sup><ref onclick='bn(...)'>` study-note anchor (`17,587` notes in `ABT-LXX.bible`, `204` notes in `ABT-LXX-a.bible`). Every updated SQLite database passed `PRAGMA integrity_check = ok` and exact tag-stripping verification.

---

## 3. Case-by-Case Review & Final Changes

### Group EN-A — Substantive Lexical, Syntax & MT-Bleed Fixes (15 Cases)

#### 1. Genesis 20:16 (`WordID 10623` · `ABT-LXX.bible`)
- **Greek:** `ἀλήθευσον` (`ἀληθεύω`, `V.AAD2S`)
- **Lexicon Evidence:** **BDAG328** explicitly cites Gen 20:16; **LSJ5386** *speak the truth*. The v1.0 rendering (`you are vindicated`) reflected Hebrew MT `וְנֹכָחַת` rather than the LXX Greek imperative.
- **v1.0:** `...This will be your honor in the eyes of all who are with you, and you are vindicated in everything."`
- **v1.1:** `...This will be your honor in the eyes of all who are with you, and tell the truth in everything."`
- **Cross-Edition:** Aligns with `ABT-LXX-TC` (`都要說實話`).

#### 2. Genesis 31:39 (`WordID 19296` · `ABT-LXX.bible`)
- **Greek:** `κλέμματα` (`κλέμμα`, `N.APN`)
- **Lexicon Evidence:** **BDAG4372 / LSJ70197** *stolen goods, theft*. The v1.0 clause `You demanded payment` was imported from Hebrew MT (`מִיָּדִי תְּבַקְשֶׁנָּה`), which has no corresponding verb in Rahlfs' Greek.
- **v1.0:** `I never brought you an animal torn by a wild beast. I paid for it myself. You demanded payment for what was stolen by day and for what was stolen by night.`
- **v1.1:** `I never brought you an animal torn by a wild beast. I paid for it myself—for what was stolen by day and for what was stolen by night.`
- **Cross-Edition:** Aligns with `ABT-LXX-TC` (`被偷的`).

#### 3. Judges (Codex A) 3:24 (`WordID 158113` · `ABT-LXX-a.bible`)
- **Greek:** `ἀποχωρήσει` (`ἀποχώρησις`, `N.DSF`)
- **Lexicon Evidence:** **LSJ17242 II** *voidance; latrine, privy* (Koine, `PMich. i 38.31`). Captures the concrete Koine euphemism in Codex A rather than abstract `privacy`.
- **v1.0:** `...and they said, "Perhaps he is sitting at the chairs in the privacy of the chamber."`
- **v1.1:** `...and they said, "Perhaps he is sitting at the chairs in the privy of the chamber."`

#### 4. Judges (Codex A) 10:8 (`WordID 163756` · `ABT-LXX-a.bible`)
- **Greek:** `ἐσάθρωσαν` (`σαθρόω`, `V.AAI3P`)
- **Lexicon Evidence:** **LSJ113117** explicitly cites `LXX Judg 10:8 (cod. A)` *make unsound or feeble, weaken*. Replaces MT-influenced `battered`.
- **v1.0:** `They battered and crushed the people of Israel in that year—for eighteen years...`
- **v1.1:** `They weakened and crushed the people of Israel in that year—for eighteen years...`

#### 5. 1/3 Kingdoms (1 Kings) 15:13 (`WordID 226092` · `ABT-LXX.bible`)
- **Greek:** `καταδύσεις` (`κατάδυσις`, `N.APF`)
- **Lexicon Evidence:** **LSJ65500 II** *hiding-place, retreat, hole*. Fits the physical actions (*cut down* and *burned with fire*) far better than `underground places`.
- **v1.0:** `...Asa cut down her underground places and burned them with fire in the Kidron stream.`
- **v1.1:** `...Asa cut down her hiding places and burned them with fire in the Kidron stream.`
- **Cross-Edition:** Aligns with `ABT-LXX-TC` (`隱密處`).

#### 6. 2/4 Kingdoms (2 Kings) 9:20 (`WordID 239535` · `ABT-LXX.bible`)
- **Greek:** `παραλλαγῇ` (`παραλλαγή`, `N.DSF`)
- **Lexicon Evidence:** **LSJ95866 IV** explicitly defines LXX `ἐν παραλλαγῇ` as *frenzy, madness*.
- **v1.0:** `...And the driver was leading Jehu son of Namessias, for he was moving erratically."`
- **v1.1:** `...And the driver was leading Jehu son of Namessias, for he was moving in madness."`
- **Cross-Edition:** Aligns with `ABT-LXX-TC` (`狂亂`).

#### 7. 2 Chronicles 34:11 (`WordID 287037` · `ABT-LXX.bible`)
- **Greek:** `τετραπέδους` (`τετράπεδος`, `A.APM`)
- **Lexicon Evidence:** **LSJ125654** *with four surfaces or sides, squared* (modifying `λίθοι`, stones). Replaces generic MT-influenced `cut`.
- **v1.0:** `They gave it to the carpenters and builders to buy cut stones and wood for beams...`
- **v1.1:** `They gave it to the carpenters and builders to buy squared stones and wood for beams...`
- **Cross-Edition:** Aligns with `ABT-LXX-TC` (`鑿方的`).

#### 8. 2 Esdras (Ezra) 4:11 (`WordID 299949` · `ABT-LXX.bible`)
- **Greek:** `διαταγὴ` (`διαταγή`, `N.NSF`)
- **Lexicon Evidence:** **BDAG1966** and **LSJ32018** both explicitly cite `2 Esdr 4:11` *command, ordinance*. Replaces Aramaic-MT-influenced `text` (`copy`).
- **v1.0:** `This is the text of the letter that they sent to him, to King Arthasastha: "Your servants, the men beyond the river.`
- **v1.1:** `This is the ordinance of the letter that they sent to him, to King Arthasastha: "Your servants, the men beyond the river.`

#### 9. Job 20:26 (`WordID 445816` · `ABT-LXX.bible`)
- **Greek:** `ἄκαυστον` (`ἄκαυστος`, `A.NSN`)
- **Lexicon Evidence:** **LSJ4052** explicitly cites `πῦρ ἄκαυστον` in `LXX Job 20:26` as *unquenchable* (variant for `ἄσβεστος`). Eliminates the self-contradictory v1.0 phrasing *"An unlit fire will consume him"* (which reflected MT `לֹא־נֻפָּח`).
- **v1.0:** `May complete darkness wait for him. An unlit fire will consume him, and may an intruder harm his house.`
- **v1.1:** `May complete darkness wait for him. An unquenchable fire will consume him, and may an intruder harm his house.`
- **Cross-Edition:** Synchronized with `ABT-LXX-TC v1.1` (`無人點燃的` → `無法撲滅的`).

#### 10. Proverbs 18:8 (`WordID 427883` · `ABT-LXX.bible`)
- **Greek:** `ἀνδρογύνων` (`ἀνδρόγυνος`, `A.GPM`)
- **Lexicon Evidence:** **LSJ10082 sense 2** explicitly cites `LXX Prov 18:8` *womanish man, effeminate person* (cf. NETS, Brenton).
- **v1.0:** `Fear brings down the lazy, and cowards will go hungry.`
- **v1.1:** `Fear brings down the lazy, and the effeminate will go hungry.`
- **Cross-Edition:** Aligns with `ABT-LXX-TC` (`陰柔之人的`).

#### 11. Proverbs 21:18 (`WordID 428835` · `ABT-LXX.bible`)
- **Greek:** `περικάθαρμα` (`περικάθαρμα`, `N.NSN`)
- **Lexicon Evidence:** **BDAG5964** and **LSJ99617** both explicitly cite `Prov 21:18` as *propitiatory offering, expiation, ransom* (rendering Heb. `כֹּפֶר`), distinct from the later NT sense in 1 Cor 4:13 (*offscouring, refuse*).
- **v1.0:** `And a lawless person is a castoff for a just person.`
- **v1.1:** `And a lawless person is a ransom for a just person.`
- **Cross-Edition:** Synchronized with `ABT-LXX-TC v1.1` (`渣滓` → `贖價`).

#### 12. Proverbs 24:22 (`WordID 430139` · `ABT-LXX.bible`)
- **Greek:** `ἄβρωτα` (`ἄβρωτος`, `A.NPN`)
- **Lexicon Evidence:** **LSJ353** *uneatable, inedible, not good for food*. Also fixes the split morphology cell (`cannot eaten`) and tightens the clause to match the Greek predicate adjective.
- **v1.0:** `...and burns them up like a flame, so that they cannot be eaten by young eagles.`
- **v1.1:** `...and burns them up like a flame, so that they are inedible for young eagles.`
- **Cross-Edition:** Aligns with `ABT-LXX-TC` (`無法食用`).

#### 13. 3 Maccabees 5:17 (`WordID 372529` · `ABT-LXX.bible`)
- **Greek:** `γεραιρομένους` (`γεραίρω`, `V.PMPAPM`)
- **Lexicon Evidence:** **BDAG1666** explicitly cites `3 Macc 5:17` *offer material exhibition of esteem, honor* (**LSJ26994**). Because `γεραιρομένους` is a present passive participle modifying the guests, the v1.0 active phrasing (`enjoying … to the full`) reversed voice and sense.
- **v1.0:** `When this was done, he urged them to give themselves over to the feast and, enjoying the present banquet to the full for a long time, to make it an occasion for celebration.`
- **v1.1:** `When this was done, he urged them to give themselves over to the feast and being honored at the present banquet for a long time, to make it an occasion for celebration.`
- **Cross-Edition:** Synchronized with `ABT-LXX-TC v1.1` (`長久地尊崇眼前的宴飲` → `在眼前的宴飲中長久地受到禮遇`).

#### 14. 4 Maccabees 5:25 (`WordID 377012` · `ABT-LXX.bible`)
- **Greek:** `συμπαθεῖ` (`συμπαθέω`, `V.PAI3S`)
- **Lexicon Evidence:** **BDAG7110 / LSJ119911** *have/show sympathy with, sympathize with* (cf. NETS, NRSV).
- **v1.0:** `...we know that the Creator of the world acts in harmony with our nature when he makes the law.`
- **v1.1:** `...we know that the Creator of the world sympathizes with us in accord with our nature when he makes the law.`
- **Cross-Edition:** Aligns with `ABT-LXX-TC` (`體恤`).

#### 15. 4 Maccabees 7:13 (`WordID 377896` · `ABT-LXX.bible`)
- **Greek:** `τόνων` (`τόνος`, `N.GPM`)
- **Lexicon Evidence:** **LSJ126650 sense 2** *sinews or tendons* (`λελυμένων … τῶν τόνων`), matching the anatomical triad alongside *flesh* and *sinews*.
- **v1.0:** `...with the strength of his body already loosened, his flesh slackened, and his sinews worn out—he renewed his youth`
- **v1.1:** `...with the tendons of his body already loosened, his flesh slackened, and his sinews worn out—he renewed his youth`

---

### Group EN-B — Word-Tag & Morphology Cell Alignment Fixes (5 Cases)

#### 16. 2 Kingdoms (2 Samuel) 16:6 (`WordID 205065` · `morphologyLXX.sqlite` only)
- **Greek:** `λιθάζων` (`λιθάζω`, `V.PAPNSM`)
- **Lexicon Evidence:** **BDAG4684 / LSJ77213** *stone, fling stones* (cites 2 Kgdms 16:6).
- **Result:** In `ABT-LXX.bible`, the verse already accurately renders `λιθάζων ἐν λίθοις` as `<en id="wl205065">throwing</en> <en id="wl205067">stones</en> <en id="wl205065">at</en>` (with `stones` owned by `λίθοις`, `wl205067`), so no `.bible` verse change was needed; `morphologyLXX.sqlite.RefinedTranslation` for `WordID 205065` was cleaned from `throwing at` → `stoning`.

#### 17. Esther 8:12 (`WordID 316187` · `ABT-LXX.bible`)
- **Greek:** `ἐπιεικεστέρας` (`ἐπιεικής`, `A.GSF`)
- **Lexicon Evidence:** **BDAG3025 / LSJ47370** *fair, equitable, lenient*. Previously `fairness` had shifted onto the following noun `ἀπαντήσεως` (`316188`), leaving `ἐπιεικεστέρας` glossed simply as `greater`.
- **v1.0:** `...making changes as needed and always judging what comes before our eyes with greater fairness.`
- **v1.1:** `...making changes as needed and always judging what comes before our eyes with more equitable treatment.`
- **Cross-Edition:** Aligns with `ABT-LXX-TC` (`更公允的`).

#### 18. Job 10:16 (`WordID 442870` · `ABT-LXX.bible`, tag-only fix)
- **Greek:** `ὀλέκεις` (`ὀλέκω`, `V.PAI2S`)
- **Lexicon Evidence:** **LSJ89354** *ruin, destroy*. Plain text was already clean (`and again you change and destroy me terribly,`), but the conjunction `and` had leaked inside `<en id="wl442870">and destroy</en>`.
- **v1.0 tags:** `<en id="wl442870">you</en> <en id="wl442867">change</en> <en id="wl442870">and destroy</en>`
- **v1.1 tags:** `<en id="wl442870">you</en> <en id="wl442867">change</en> and <en id="wl442870">destroy</en>` *(0 plain-text change)*

#### 19. 2 Maccabees 15:39 (`WordID 369582` · `ABT-LXX.bible`)
- **Greek:** `ἀποτελεῖ` (`ἀποτελέω`, `V.PAI3S`)
- **Lexicon Evidence:** **LSJ16898 sense 2** *produce, bring about*. Removes dangling article `a` from the verb cell (`gives a` → `produces`).
- **v1.0:** `...whereas wine mixed with water is sweet and gives a delightful charm...`
- **v1.1:** `...whereas wine mixed with water is sweet and produces a delightful charm...`
- **Cross-Edition:** Aligns with `ABT-LXX-TC` (`產生`).

#### 20. Tobit (Sinaiticus) 10:12 (`WordID 337272` · `ABT-LXX-a.bible`)
- **Greek:** `ἀπασπασάμενος` (`ἀπασπάζομαι`, `V.AMPNSM`)
- **Lexicon Evidence:** **BDAG821** explicitly cites `Tob 10:12 S` *take leave of, say farewell to*. Removes stray `"Then "` from the participle cell and restores participial syntax.
- **v1.0:** `...Then he said goodbye and sent them on their way.`
- **v1.1:** `...And after saying goodbye, he sent them on their way.`

---

### Group EN-C — Stylistic & Lexical Precision Polish (7 Cases)

#### 21. Genesis 33:14 (`WordID 20649` · `ABT-LXX.bible`)
- **Greek:** `σχολὴν` (`σχολή`, `N.ASF`) — **BDAG7360 / LSJ123777** *leisure, ease*.
- **v1.0:** `...going easily at the pace of the journey before me and at the pace of the children...`
- **v1.1:** `...going easily at the leisurely pace of the journey before me and at the pace of the children...`

#### 22. 1/3 Kingdoms (1 Kings) 18:28 (`WordID 228829` · `ABT-LXX.bible`)
- **Greek:** `ἐκχύσεως` (`ἔκχυσις`, `N.GSF`) — **BDAG2521** cites 3 Kgdms 18:28; **LSJ40502** *pouring out, shedding*.
- **v1.0:** `...as was their custom, until blood poured over them.`
- **v1.1:** `...as was their custom, until the outpouring of blood over them.`

#### 23. 2 Esdras (Nehemiah) 9:25 (`WordID 308908` · `ABT-LXX.bible`)
- **Greek:** `βρώσιμον` (`βρώσιμος`, `A.ASN`) — **BDAG1596** cites 2 Esdr 19:25 *eatable* (**LSJ25913**).
- **v1.0:** `...vineyards, olive groves, and every kind of fruit tree in abundance.`
- **v1.1:** `...vineyards, olive groves, and every kind of tree for food in abundance.`

#### 24. Esther 3:13 (`WordID 313476` · `ABT-LXX.bible`)
- **Greek:** `διαγωγὴν` (`διαγωγή`, `N.ASF`) — **LSJ30542 II** *way or course of life*.
- **v1.0:** `...follows a strange and different set of laws, is hostile to our affairs...`
- **v1.1:** `...follows a strange and different way of life of laws, is hostile to our affairs...`

#### 25. Esther 8:12 (`WordID 316460` · `ABT-LXX.bible`)
- **Greek:** `σύνολον` (`σύνολος`, `A.ASN`) — **BDAG7271** adverbial `τὸ σύνολον` = *at all, whatsoever*.
- **v1.0:** `Every city or territory anywhere that does not do according to these orders...`
- **v1.1:** `Every city or territory whatsoever that does not do according to these orders...`

#### 26. Psalm 143:14 (MT 144:14) (`WordID 416356` · `ABT-LXX.bible`)
- **Greek:** `κατάπτωμα` (`κατάπτωμα`, `N.NSN`) — **LSJ66594** cites `LXX Ps 143:14` *downfall, collapse*.
- **v1.0:** `Their oxen are fat. There is no broken fence, no way through, and no outcry in their streets.`
- **v1.1:** `Their oxen are fat. There is no collapse of a fence, no way through, and no outcry in their streets.`

#### 27. Daniel (Theodotion) 11:13 (`WordID 620700` · `ABT-LXX-a.bible`)
- **Greek:** `εἰσόδια` (`εἰσόδιον`, `N.NPN`) — **LSJ38436** cites Thd. Dan 11:13 *going/coming in, entry* (Greek cognate rendering of Heb. inf. abs. `בֹּא`).
- **v1.0:** `...At the end of those years, he will advance in a campaign with great power and abundant supplies.`
- **v1.1:** `...At the end of those years, he will advance making an entry with great power and abundant supplies.`

---

### Cross-Edition Alignment — Surfaced by the Traditional Chinese Audit (1 Case)

#### 28. Genesis 8:11 (`WordID 4126` · `ABT-LXX.bible`)
- **Greek:** `κάρφος` (`κάρφος`, `N.ASN`)
- **Lexicon Evidence:** **BDAG4041** (cites Gen 8:11) & **LSJ65013** *dry stalk, twig, sprig, chip*. `κάρφος` is a noun (*sprig/twig*), not a participle (*torn*, which had bled in from Hebrew MT `טָרָף`).
- **v1.0:** `The dove returned to him toward evening, and she had a torn olive leaf in her mouth. So Noah knew that the water had gone down from the earth.`
- **v1.1:** `The dove returned to him toward evening, and she had an olive leaf sprig in her mouth. So Noah knew that the water had gone down from the earth.`
- **Cross-Edition:** Synchronized with `ABT-LXX-TC v1.1` (`折下來的橄欖葉` → `橄欖葉小枝`).

---

## 4. Verification Summary

| File | Verses Updated | Plain-Text Diffs | Tag-Only Diffs | Notes Preserved | SQLite Integrity |
|---|---:|---:|---:|---:|---|
| `ABT-LXX.bible` | 22 | 21 | 1 (`Job 10:16`) | 17,587 | `ok` |
| `ABT-LXX-a.bible` | 4 | 4 | 0 | 204 | `ok` |
| `ABT-LXX-literal.bible` | 0 *(unchanged)* | 0 | 0 | 2,720 | `ok` |
| `ABT-LXX-literal-a.bible` | 0 *(unchanged)* | 0 | 0 | 110 | `ok` |
