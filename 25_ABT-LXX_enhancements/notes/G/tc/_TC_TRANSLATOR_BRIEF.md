# TC translator brief — G-notes (Greek study) → Traditional Chinese

You translate one book's EN G-notes to TC for the ABT-LXX Accord Bible product.

## File contract
- Source: `en/<b>.json`  — `{"book": N, "notes":[{"c","v","wid","id","note"}...]}`
- Output: `tc/<b>.json`  — EXACTLY the same structure.
  - Same `book`; notes in the SAME ORDER as the EN file.
  - Copy `c`, `v`, `wid`, `id` character-for-character from the EN note. The `id`
    values ("G1", sometimes "G2"/"G3") may repeat — copy them verbatim, never
    renumber or deduplicate. Only the `note` field is translated.
- Each `note`: one single `<p>...</p>` body. Allowed inner tags: `<b>` `<i>` only.
  Keep the EN's `<b>`/`<i>` markup pattern (same words emphasized), translating
  the text inside the tags. No other tags, no ASCII double quotes `"` inside the
  note text.

## Language rules
- Traditional Chinese; 「」 for quotations; full-width punctuation （，。；：、？！——）。
- Every Greek headword and every quoted Greek form stays in Greek script,
  exactly as printed in the EN note. Do not transliterate Greek into Chinese
  characters; do not Latinize it.
- Hebrew words/phrases stay in Hebrew script (copy them exactly from the EN).
- No English words anywhere in the output. No Latin jargon:
  - "hapax" → 僅此一次
  - "found n times (in the LXX)" → 全書僅見 n 次 (also accept "n=2" in EN → 全書僅見 2 次)
  - "Septuagintalism" → describe it: 七十士譯本的獨特譯法
  - "LXX" → 七十士譯本; "MT (Masoretic Text)" → 希伯來文經文（馬所拉本文本可作「希伯來原文字詞」上下文處理）→ 常用「希伯來經文作…」
- Grammar/technical vocabulary in standard Chinese: 不定過去式、完成時態、現在時態、
  分詞、不定式、虛擬語氣/祈使語氣、中間語態（關身）、被動語態、主動語態、單數/複數/雙數、
  陰性/陽性/中性、複合字/複合詞、縮合形式、重疊、後綴、專有名詞、同源詞、古風用語、
  詩歌體用語、自然哲學色彩、法律用語、醫學用語、行政用語。
- Names: 和合本-style renderings (創世記、出埃及記、利未記、民數記、申命記、約書亞記、
  士師記、撒母耳記上/下、列王紀上/下、以賽亞書、傑里邁亞書 → 耶利米書、以西結書、
  何西阿書、約珥書、阿摩司書、俄巴底亞書、約拿書、彌迦書、那鴻書、哈巴谷書、西番雅書、
  哈該書、撒迦利亞書、瑪拉基書、詩篇、箴言、約伯記、雅歌、路得記、耶利米哀歌、
  傳道書、以斯帖記、但以理書、以斯拉記、尼希米記、歷代志上/下、巴比倫、埃及、
  亞述、摩西、亞倫、大衛、所羅門、耶路撒冷、錫安…)。 Gen/Exod/Lev/Num/Deut 縮寫
  (e.g. "Gen 1:9") → 創 1:9, 出, 利, 民, 申, 書, 士, 撒上/撒下, 王上/王下, 賽, 耶, 結,
  詩, 箴, 伯 等 — keep the chapter:verse digits as ASCII digits.
  "LXX 1–39" → 七十士譯本首三十九卷 (or 七十士譯本一至三十九卷).
- Glosses/meanings inside quotes: translate the meaning 意譯 naturally
  （如 "unseen, invisible" → 「肉眼不能見、隱而不顯」）；the quoted form stays
  「…」 in Chinese, the Greek form stays in Greek script.
- Name-gloss notes: keep "who/what it refers to + Hebrew original" structure,
  short.

## Length
25–80 words per note, roughly matching the EN length. Aim: Chinese character
count ≈ 1.1–1.3 × (EN word count − Greek tokens), e.g. an EN note of 55 words
with ~8 Greek tokens → 約 60–75 中文字; Greek script itself is not counted.
Do not pad; do not drastically shorten — keep every distinct point of the EN
(gloss + what the Hebrew says + the "why distinctive" point + occurrence info).

## How to write the file
1. Read the EN file (`en/<b>.json`) fully (Read tool, or Read in parts).
2. Compose the TC file directly with the Write tool as a .json file — you are
   writing text with unescaped Chinese inside, which is valid JSON; just make
   sure there are no ASCII `"` or `\` characters inside `note` strings.
3. Then self-validate via Bash (python3 -I), loading BOTH files and asserting:
   - both `json.load` cleanly;
   - same `book`; same number of notes;
   - elementwise c/v/wid/id identical to the EN;
   - every tc `note` matches `^<p>.*</p>$` with exactly one `<p>` at the start
     and one `</p>` at the end (no inner `<p>`);
   - no inner tags other than `<b>` `</b>` `<i>` `</i>`;
   - no ASCII `"` or English letters inside note bodies (Greek allowed).
   If anything fails, fix and re-validate before finishing.
4. Do not modify anything under `en/`; do not touch other books' files.

Validation snippet you can run (replace b):
```python
import json,re
b=<B>
en=json.load(open('25_ABT-LXX_enhancements/notes/G/en/%d.json'%b))
tc=json.load(open('25_ABT-LXX_enhancements/notes/G/tc/%d.json'%b))
assert tc['book']==en['book'] and len(tc['notes'])==len(en['notes'])
for a,c in zip(en['notes'],tc['notes']):
    assert (a['c'],a['v'],a['wid'],a['id'])==(c['c'],c['v'],c['wid'],c['id'])
    n=c['note']
    assert n.startswith('<p>') and n.endswith('</p>') and n.count('<p>')==1
    tags=re.findall(r'</?([a-zA-Z]+)[^>]*>',n)
    assert set(tags)<= {'b','i','p'},(tags,)
    body=re.sub(r'</?[bi]>','',n[3:-4])
    assert '"' not in body and '\\' not in body
    cjk=len(re.findall(r'[一-鿿]',body))
    lat=len(re.findall(r'[A-Za-z]+',body))
    # crude English-length proxy: CJK chars/1.3 + any residual Latin words
    # (Greek words are NOT counted here; they stay fully in Greek script)
    assert 25 <= round(cjk/1.3)+lat <= 80,(a['c'],a['v'],cjk)
print('OK',len(tc['notes']))
```

Your final report: book number, note count, and any notes that were problematic
(too long/short, uncertain gloss) — plus, if you had to deviate from length
targets, list only the (c,v) pairs.
