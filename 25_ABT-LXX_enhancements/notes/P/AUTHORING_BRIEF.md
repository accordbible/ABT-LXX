# P — Patristic Notes (authoring brief)

P notes (☦) record how **early Jewish and Christian interpreters** — Philo, Josephus, the Qumran pesherists, the Septuagint-interpreting fathers (Irenaeus, Origen, Eusebius, Athanasius, the Cappadocians, Jerome, Augustine, Chrysostom, Cyril, Ephrem for Syriac) — read and cited this passage. Only attested interpretations: name the writer and the work where possible, and say WHAT they took the passage to mean. Do not invent patristic readings; if unsure a father commented here, skip. NT citations of the passage belong to X notes, not P.

## Quality bar
Famous patristic readings first (e.g. Gen 1:26 triadic "let us make"; the LXX readings the fathers cite AGAINST the Hebrew — Gen 4:8, Deut 32:43, Isa 7:14 παρθένος, Isa 9:6; Jonah's great fish; the Septuagint's role in patristic polemic against "the Hebrew truth" of Jerome). Verify any Greek wording you quote verbatim against `21_new_lxx_updates/morphologyLXX.sqlite` (table `morphology`, Source='main', Marvel numbering). Do NOT pad.

## Output
`en/<book>.json`:
```json
{"book": B, "notes": [{"c": C, "v": V, "id": "P1", "note": "<p>...</p>"}]}
```
- ids P1… unique per (c, v). Verse or word anchor (`"wid"` optional, as with E).
- One or more `<p>`; only `<b>`/`<i>` inside; no refs/entities.
- Notes MUST be COMPREHENSIVE: include every well-attested early interpretation you know, with names, works, and the Greek wording the fathers saw. There is NO length cap.

## NO-TRIM RULE (user directive 2026-12-14 — overrides everything above)
NEVER trim, compress, or shorten a note to fit a word cap. If a note runs long, keep it long. TC translations must carry EVERY content point of the EN original even if longer. Content loss is a defect; overlength is not.

## TC translation (second stage)
Traditional Chinese; writer and work names transliterated in Chinese with the accepted forms (斐洛/Philo, 約瑟夫/Josephus, 奧利金/Origen, 居普良/Cyprian, 屈梭多模/Chrysostom, 奧古斯丁/Augustine, 耶柔米/Jerome, 愛任紐/Irenaeus, 亞他拿修/Athanasius...). Keep Greek in Greek script, Hebrew in Hebrew script. Every content point of the EN must be carried. Full-width CJK punctuation (verse refs like `3:36` stay half-width). Output `tc/<book>.json`, same ids/count/order as EN.
