#!/usr/bin/env python3
"""Generate F (versification) notes — en/ + tc/ JSON, one file per book.

Every note was derived from stage1b_verse_pairs verse_links (cross-checked
against the morphologyLXX Greek text itself); numbers below are observed
correspondences, not handbook guesses.
"""
import json
import os

OUT = os.path.dirname(os.path.abspath(__file__))
EN = f"{OUT}/en"
TC = f"{OUT}/tc"

# (book, chapter, verse, EN, TC)
NOTES = [
    (1, 32, 1,
     "Greek Genesis 32:1 corresponds to the last verse of Hebrew chapter 31 "
     "(Heb 31:55); Greek 32:2 resumes the Hebrew numbering at 32:1. The "
     "chapter boundary therefore sits one verse earlier in the Greek.",
     "希臘文《創世記》32:1 對應希伯來經文第 31 章的最後一節（希 31:55）；"
     "自希臘文 32:2 起恢復希伯來編號（32:1）。此處章界在希臘文中早了一節。"),
    (2, 36, 8,
     "The Greek rearranges the tabernacle chapters: immediately after the tent "
     "coverings (Greek 36:1–7 = Heb 36:1–7) comes the report of the priestly "
     "vestments (Greek 36:8–38 ≈ Heb 39:1–31); the sanctuary furniture follows "
     "in Greek 37–38 (≈ Heb 36:8–38:23), the bronze altar and inventory in "
     "Greek 39:1–9 (≈ Heb 38:24–31), and the two accounts meet again at "
     "Greek 40 = Heb 40.",
     "希臘文重排了會幕諸章：緊接帳幕的罩棚（希臘文 36:1–7 = 希 36:1–7）之後，"
     "先記祭司聖服（希臘文 36:8–38 ≈ 希 39:1–31）；聖所器皿見希臘文 37–38"
     "（≈ 希 36:8–38:23），銅壇與核點材料見希臘文 39:1–9（≈ 希 38:24–31），"
     "至希臘文第 40 章 = 希 40 又復會合。"),
    (3, 5, 20,
     "The burnt-offering instruction of Hebrew Leviticus 6:1–7 is kept at the "
     "end of Greek chapter 5: Greek 5:20–26 = Heb 6:1–7. Consequently Greek "
     "6:1–7 = Heb 6:8–13, and from Greek 6:1 the chapter numbers rejoin the "
     "Hebrew.",
     "希臘文將希伯來《利未記》6:1–7 的燔祭指示保留在第 5 章末：希臘文 5:20–26 "
     "= 希 6:1–7。因此希臘文 6:1–7 = 希 6:8–13，且自希臘文 6:1 起章數與希伯來"
     "重新對齊。"),
    (12, 12, 1,
     "Greek 4 Kingdoms 12:1 corresponds to Hebrew 11:21–12:1 taken together "
     "(the seven-year-old Jehoash's accession), so Greek chapter 12 opens one "
     "verse earlier than the Hebrew chapter.",
     "希臘文《列王紀四》12:1 把希伯來經 11:21–12:1 合為一節（七歲的約哈斯—"
     "約阿施即位），故希臘文第 12 章比希伯來早一節開章。"),
    (17, 1, 1,
     "Greek Esther opens differently from the Hebrew: chapter 1 fuses the "
     "Greek-only dream of Mordecai and the conspiracy narrative with the "
     "expanded royal-feast account, so Hebrew Esther 1:1–8 has no distinct "
     "numbered verses here. From Greek 2:1 onward the chapters align with the "
     "Hebrew (Greek 2 = Heb 2 … Greek 10 = Heb 10, with additions expanding "
     "individual verses, e.g. the decree copies in Greek 3:13–14).",
     "希臘文《以斯帖記》開卷不同於希伯來經文：第 1 章融合了僅見於希臘文的"
     "「末底改之夢」與太監謀逆的敘述，並擴寫宮宴場面，故希伯來以斯帖 1:1–8 "
     "在此沒有獨立編號。自希臘文 2:1 起章數與希伯來對齊（希臘文第 2 章 = 希 2，"
     "以至第 10 章 = 希 10；個別經文因增補而加長，如希臘文 3:13–14 的諭旨抄本）。"),
    (18, 41, 1,
     "The Greek keeps only part of the Leviathan-poem: Greek 41:1–9 ≈ Heb "
     "41:9–17, and Hebrew 41:1–8 has no Greek counterpart (Hebrew 41:26 "
     "material included in Greek 41:9–10). The Behemoth passage (Heb 40:15–"
     "24) does stand in Greek 40.",
     "希臘文只保留了利維坦詩的一部分：希臘文 41:1–9 ≈ 希 41:9–17，希伯來 "
     "41:1–8 在希臘文中沒有對應（希 41:26 的內容併入希臘文 41:9–10）。河馬"
     "（比希摩）一段（希 40:15–24）仍在希臘文第 40 章。"),
    (19, 10, 1,
     "Greek Psalm 9 combines Hebrew Psalms 9 and 10 (the two halves of one "
     "alphabetic psalm). From this point to Greek Psalm 112 the Greek numbering "
     "runs one behind the Hebrew: Greek 10 = Heb 11 … Greek 112 = Heb 113.",
     "希臘文《詩篇》第 9 篇把希伯來詩篇 9 篇與 10 篇併為一篇（原為一首字母"
     "離合詩的上下兩半）。由此至希臘文第 112 篇，希臘文編號比希伯來少一："
     "希臘 10 = 希 11 …… 希臘 112 = 希 113。"),
    (19, 113, 1,
     "Here the counts realign by division and merging: Greek 113 combines "
     "Hebrew Psalms 114–115 (LXX 113:1–8 = Heb 114; LXX 113:9–26 = Heb 115); "
     "Greek 114 and 115 divide Hebrew Psalm 116 between them; Greek 116 and 117 "
     "= Hebrew Psalms 117 and 118. From Greek 118 = Heb 119 the one-behind "
     "numbering resumes (Greek 118–145 = Heb 119–146).",
     "此處篇數以合併與分拆重新對齊：希臘 113 篇併合希伯來 114–115 篇"
     "（希臘 113:1–8 = 希 114；113:9–26 = 希 115）；希臘 114 與 115 兩篇合為"
     "希伯來第 116 篇；希臘 116、117 = 希 117、118。自希臘 118 = 希 119 起，"
     "「少一」的編號再復（希臘 118–145 = 希 119–146）。"),
    (19, 146, 1,
     "Hebrew Psalm 147 divides here into two Greek psalms: Greek 146 = Heb "
     "147:1–11 and Greek 147 = Heb 147:12–20. Greek 148–150 = Hebrew "
     "148–150.",
     "希伯來詩篇 147 篇在此分為兩篇希臘詩篇：希臘 146 = 希 147:1–11，"
     "希臘 147 = 希 147:12–20。希臘 148–150 = 希 148–150。"),
    (24, 26, 2,
     "The Greek rearrangement of Jeremiah begins with the nations oracles: "
     "Hebrew chapters 46–51 stand here in Greek 26–31, re-ordered "
     "(26 = He 46 Egypt; 29 = He 47 Philistines; 31 = He 48 Moab; 27–28 = the "
     "Babylon material He 50–51), and Greek 32 takes the cup-of-wrath oracle "
     "of Hebrew 25:15–38.",
     "希臘文《耶利米書》的大重排由列國神諭開始：希伯來第 46–51 章列於"
     "希臘文 26–31，次序重編（26 = 希 46 埃及；29 = 希 47 非利士；31 = 希 48 "
     "摩押；27–28 = 巴比倫材料希 50–51），而希臘文第 32 章收錄希伯來 "
     "25:15–38 的忿怒之杯神諭。"),
    (24, 33, 1,
     "From here the Greek returns to the Hebrew sequence: Greek 33 = Heb 26, "
     "Greek 34 = Heb 27 … and the whole Hebrew 26–45 runs to Greek 51 "
     "(Greek 52 = Heb 52). Hence Greek chapter numbers differ from the Hebrew "
     "by as much as seven between Greek 33 and 51.",
     "自此希臘文回復希伯來的次序：希臘 33 = 希 26，希臘 34 = 希 27 …… "
     "希伯來 26–45 全部見於希臘文至 51 篇（希臘 52 = 希 52）。故希臘文 33–51 章"
     "的章數與希伯來相差最多七章。"),
    (27, 6, 1,
     "Greek Daniel 6:1 = Hebrew 5:31 (the fall of Belshazzar closes the Greek "
     "chapter 5 a verse earlier than the Hebrew). The Aramaic narrative "
     "numbering then runs one verse ahead through the chapter: Greek 6:29 = "
     "Heb 6:28.",
     "希臘文《但以理書》6:1 = 希 5:31（伯沙撒傾覆一節在希臘文第 5 章之末），"
     "本章亞蘭文敘事的節數因此較希伯來多一：希臘 6:29 = 希 6:28。"),
    (28, 2, 1,
     "Greek 2:1–2 corresponds to Hebrew 1:10–11, and from Greek 2:3 the Greek "
     "second chapter carries Hebrew 2:1 onward (Greek 2:25 = Heb 2:23). Greek "
     "3–14 = Hebrew 3–14.",
     "希臘文《何西阿書》2:1–2 對應希伯來 1:10–11；自希臘文 2:3 起，希臘文"
     "第 2 章承接希伯來 2:1 以下（希臘 2:25 = 希 2:23）。希臘 3–14 = 希 3–14。"),
    (29, 3, 1,
     "The Greek makes the day-of-the-LORD oracle a chapter of its own: Greek "
     "3:1–5 = Hebrew 2:28–32. The Greek book accordingly has four chapters "
     "while the Hebrew has three.",
     "希臘文把「耶和華日子」的神諭獨立成章：希臘文 3:1–5 = 希 2:28–32。"
     "故全書希臘文有四章，希伯來僅三章。"),
    (29, 4, 1,
     "Here Greek numbering meets the Hebrew again: Greek chapter 4 = Hebrew "
     "Joel 3 in full (Greek 4:1 = Heb 3:1 … Greek 4:21 = Heb 3:21).",
     "希臘文編號在此再與希伯來相接：希臘文第 4 章 = 希伯來《約珥書》第 3 章"
     "（希臘 4:1 = 希 3:1 …… 希臘 4:21 = 希 3:21）。"),
    (32, 2, 1,
     "The Jonah psalm opens Greek chapter 2 one verse earlier: Greek 2:1 = "
     "Hebrew 1:17, and Greek 2:2–10 = Hebrew 2:1–9. From Greek 3:1 the "
     "numbering matches the Hebrew.",
     "約拿的詩歌使希臘文第 2 章提早一節開章：希臘文 2:1 = 希 1:17，希臘 2:2–10 "
     "= 希 2:1–9。自希臘 3:1 起編號與希伯來一致。"),
    (34, 2, 1,
     "Greek Nahum 2:1 = Hebrew 1:15, and Greek 2:2 = Hebrew 2:1: the second "
     "chapter opens one Hebrew verse early.",
     "希臘文《那鴻書》2:1 = 希 1:15，希臘 2:2 = 希 2:1：希臘文第 2 章比希伯來"
     "早一節開章。"),
    (38, 2, 1,
     "Greek chapter 2 opens with the four-horn vision (Greek 2:1 = Heb 1:18), "
     "four Hebrew verses earlier than the Hebrew chapter 2; Hebrew 2:1 "
     "(the measuring line) follows within Greek 2, so verse numbers inside "
     "Greek 2 run ahead of the Hebrew to the end of the chapter.",
     "希臘文《撒迦利亞書》第 2 章以四角異象開章（希臘 2:1 = 希 1:18），比"
     "希伯來第 2 章早四節；希伯來 2:1（準繩異象）隨後見於希臘文第 2 章內，"
     "故本章的節號較希伯來全章領先。"),
    (39, 3, 19,
     "The Greek book has no chapter 4: the Hebrew Malachi 4:1–6 stands at "
     "Greek 3:19–24, so the last section of the Greek chapter 3 closes the "
     "book.",
     "希臘文《瑪拉基書》沒有第 4 章：希伯來 4:1–6 置於希臘文 3:19–24，"
     "希臘文第 3 章最後一段便是全書的結束。"),
]


def main():
    os.makedirs(EN, exist_ok=True)
    os.makedirs(TC, exist_ok=True)
    en_books, tc_books = {}, {}
    for b, c, v, en, tc in NOTES:
        en_books.setdefault(b, []).append({"c": c, "v": v, "id": "F1",
                                           "stream": "main", "note": f"<p>{en}</p>"})
        tc_books.setdefault(b, []).append({"c": c, "v": v, "id": "F1",
                                           "stream": "main", "note": f"<p>{tc}</p>"})
    for b, notes in en_books.items():
        with open(f"{EN}/{b}.json", "w", encoding="utf-8") as f:
            json.dump({"book": b, "notes": notes}, f, ensure_ascii=False, indent=1)
    for b, notes in tc_books.items():
        with open(f"{TC}/{b}.json", "w", encoding="utf-8") as f:
            json.dump({"book": b, "notes": notes}, f, ensure_ascii=False, indent=1)
    print("books:", sorted(en_books), "notes:", sum(len(x) for x in en_books.values()))


if __name__ == "__main__":
    main()
