# G ⊕ word-study SATURATION brief (wave F, EN authoring)

GOAL (user directive: expand volume well past NET; approved target ~20-24k notes/edition): second-pass
word-level saturation of G notes toward a corpus target of ~8,000+ G notes (from 4,927). This wave
authors **EN** notes only for the canonical books 1-39; TC mirrors are a later pass.

## Books & targets +N (second-pass; counts on top of what exists)
Group assignments are given in each agent's prompt. Per-book minimum targets:
- Large books (already >130): Genesis 1, Exodus 2, Lev 3, Num 4, Deut 5, Jos 6, Jdg 7, 1Sam 9, 2Sam 10-14,
  Ezra-Neh 15-17, Job 18, Psalms 19 (Rahlfs chapters = MT-1), Isa 22, Jer 23 (LXX 52 chapters), Ezek 26,
  Prov 20, Qoh 21, Song 22: target **+80 to +120** per book.
- Medium books (60-130): 8 Ruth, 15-17, 21, 25 Lam, 27 Dan (Old Greek; DB chapter 5 = 0-30 numbering),
  30-33, 38: target **+50 to +70**.
- Small books (8-35): Obadiah, Joel, Jonah, Micah, Nahum, Hab, Zeph, Haggai, Zech, Malachi etc.: target
  **+30 to +45**.
When a book is genuinely saturated (every candidate term covered), stop early and say so honestly.

## HARD RULES
1. **One G note per (chapter,verse) maximum** — the note id is always the literal string "G1";
   uniqueness is keyed by (c,v). Before authoring, load the book's existing en file and EXCLUDE
   every (c,v) already present.
2. APPEND-ONLY: never modify, reorder or re-sort existing entries. New notes go at the array end.
   Write the file with `json.dump(..., ensure_ascii=False, indent=2)` + trailing newline, preserving
   all existing entries byte-stable.
3. Every quoted Greek run (inside <b>…</b> or <i>…</i>) must be a literal substring (whitespace-
   normalized) of the morphologyLXX.sqlite token stream for its cited verse
   (`21_new_lxx_updates/morphologyLXX.sqlite`, table morphology, Source='main',
   tokens = Word+Punctuation in WordID order). Cross-verse same-chapter and cross-book quotes allowed
   but must be annotated (e.g. "cf. 撒下 2:4" / "cf. 2 Sam 2:4" / book numbers per Marvel LXX map:
   9=1Sam 10=2Sam 11=1Kgs 12=2Kgs 13=1Chr 14=2Chr 19=Psalms 20=Prov 24=JerLXX 27=Daniel-OG 28-39=Hosea…Malachi).
4. Wid anchors (word-level): the wid must resolve at (Book,Chapter,Verse,WordID) with Source='main'.
   Verse anchors (wid omitted) insert after the vid tag — fine when the note is about the whole verse.
5. No-trim (user directive): write FULL notes — meaning, formation, LXX usage, Hebrew correspondence,
   n= frequency claims machine-checked against Lexeme counts across the full main stream, an LXX-vs-NT
   or LXX-vs-Hebrew observation where apt. No word caps.
6. Hygiene: EN notes contain NO Chinese, no Cyrillic, no `&`, `<ref`, `<sup`, `<script`, `onclick`,
   `bn(`, tabs or raw newlines inside strings.
7. Validate before reporting: JSON parses; (c,v) unique including against pre-existing entries;
   every quoted run in-DB; every wid resolves; frequency claims correct. Iterate to zero problems.

## Style reference
Existing notes in each book file are the style canon — match their register exactly
(e.g. notes/G/en/1.json). Schema: {"book": N, "notes": [{"c": int, "v": int, "id": "G1",
"note": "<p>…</p>", "wid": 12345 (optional, word-anchored only)}]}.
