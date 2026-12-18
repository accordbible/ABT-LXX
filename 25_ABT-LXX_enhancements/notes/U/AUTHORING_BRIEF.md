# U — Units, Money & Measures (⚖) — Authoring Brief

## Purpose
Make the concrete scale of the biblical world available to a modern reader without altering the translation. Scripture stays faithful to the Greek; U notes carry the modern equivalents.

## What qualifies
Any verse containing a measurement of weight, length, capacity, distance, area, money or time-span-as-quantity: cubit, span, finger, fathom, stadion, mile, shekel, mina, talent, drachma, didrachma, stater, lepton, ephah, omer, bath, kor, hin, log, seah, saton, choenix, medimnos, homer, acreage terms, yoke/ox-days, or large sums ("ten thousand talents"). Also indirect scales: "a land flowing with milk and honey" is NOT U (no unit); "three thousand talents of gold" IS.

## Content pattern (each note, 1-3 <p> paragraphs)
1. **Original term & value**: <b>πολύς</b>/<b>τάλαντον</b> Greek term (verbatim from the DB), the ancient range of the unit (standards varied by era and place — say so, e.g. "the Aeginetic vs Attic-Euboean drachma differed ~27%").
2. **Modern equivalent**: kg / metres / litres / walking-days / modern-wage comparison. Give a range when uncertain (cubit ≈ 44–52 cm; talent ≈ 26–40 kg). Money gets TWO anchors: weight-of-silver/gold value AND labour equivalence ("a denarius = a day labourer's wage", cf. Matt 20:2; "a talent ≈ 6,000 drachmas ≈ ~20 years of a labourer's income"). Use relative-to-wage language (`×` daily wages) as primary modern anchor — currency-name conversions age badly.
3. **Why the scale matters here**: what the equivalence reveals in *this* verse (e.g. 2 Macc 8:10's 8,800 talents of tribute ≈ what two entire provinces paid annually — why Lysias' force's silver-armour claim reads as propaganda).

## Hard rules
- Greek quoted in Greek script verbatim from `21_new_lxx_updates/morphologyLXX.sqlite` (table `morphology`, `Source='main'`, that book) — extract programmatically with unaccented anchors; never hand-type.
- Verse-anchored by default (`wid` allowed only when a specific measure word deserves a word anchor and the word exists in the edition's `<en id="wl…">` alignment — when unsure, use verse anchor).
- id `<prefix><int>` unique per (c,v); schema `{"book": B, "notes": [{"c": int, "v": int, "id": "U1", "note": "<p>…</p>", ["wid": …]}]}`.
- Tags `<p><b><i>` only, balanced; no HTML entities, no `&`, no Cyrillic, no `<ref>`/`bn(`/`onclick`/`<sup>` in note text.
- **NO TRIM** — completeness beats brevity; notes may be long.
- Ranges and hedges must be explicit ("≈", "roughly", "standards varied"); never fake decimal precision.
- NO-TRIM also applies to TC stage later: TC must carry every point.
- Marvel book numbering (1–39 protocanonical; apocrypha 70–91) and Display authority = `ABT-LXX.bible` Bible table.

## Overlap discipline
D/V/E notes own textual and grammatical issues; ⌂ owns event history. U owns quantities and their conversion. If a B note already explains the practice (e.g. tribute) fully, U still adds the quantity conversion — cross-reference, don't duplicate.
