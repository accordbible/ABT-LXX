# EN G-notes for book 3 (Leviticus): second pass — patches over the prior draft
# PATCH: (c,v) -> [(old_substring, new_substring)] applied to the picked draft note
PATCH = {
(1,9): [("<b>τὰ ἐγκοίλια</b>", "<b>ἐγκοίλια</b>")],
(6,20): [("<b>ἀφ’ οὗ ἐὰν ἐπιρραντισθῇ … καὶ ὃ ἐὰν ῥαντισθῇ</b>",
          "<b>ᾧ ἐὰν ἐπιρραντισθῇ</b> … <b>ὃ ἐὰν ῥαντισθῇ</b>")],
(11,16): [("<b>γλάυαν</b>", "<b>γλαῦκα</b>")],
(13,23): [("<b>ἐὰν κατὰ χώραν μείνῃ τὸ τηλαύγημα</b>",
           "<b>ἐὰν δὲ κατὰ χώραν μείνῃ τὸ τηλαύγημα</b>")],
(16,8): [("<b>κλῆρον ἕνα κυρίῳ καὶ κλῆρον ἕνα τῷ ἀποπομπαίῳ</b>",
          "<b>κλῆρον ἕνα τῷ κυρίῳ καὶ κλῆρον ἕνα τῷ ἀποπομπαίῳ</b>")],
(19,26): [("<b>οὔτ’ οἰωνιεῖσθε οὐδὲ ὀρνιθοσκοπήσεσθε</b>",
           "<b>οὐκ οἰωνιεῖσθε οὐδὲ ὀρνιθοσκοπήσεσθε</b>")],
(20,19): [("<b>ἡ οἰκειότης</b>", "<b>τὴν γὰρ οἰκειότητα</b>")],
(25,30): [("<b>κυρωθήσεται ἡ οἰκία … βεβαίως</b>", "<b>κυρωθήσεται ἡ οἰκία</b>")],
}
# REPLACE: full new notes (fold-merge of all verse terms)
REPLACE = {
(18,23): "<p><b>τὴν κοίτην σου εἰς σπερματισμὸν ἐκμιανθῆναι</b> — σπερματισμός, “seeding, emission of seed”, hapax (n=1), a rare medical noun: one shall give no beast one’s bed “for seed-emission to be defiled by it”. Folded verse-mates: βιβάζω, printed βιβασθῆναι, “mount, be ridden” (n=2), and μυσερός, “loathsome, unclean” (printed μυσερὸν γάρ ἐστιν, n=1). The holiness code’s boundary kept in three terms: seed, mounting, loathing.</p>",
(19,19): "<p><b>οὐ κατοχεύσεις ἑτεροζύγῳ</b> — κατοχεύω, “breed, mate-with”, hapax (n=1), with folded adjective ἑτερόζυγος, “different-yoked” (n=1); the vineyard “not to be sown (κατασπερεῖς, from κατασπείρω, n=3) with mixed seed (διάφορον, from διάφορος, ‘assorted, different’, n=3)”; and the two-stuff woven cloth κίβδηλον, from κίβδηλος, “spurious, adulterated” (n=2). Three mixture-laws — animals, seed, fabric — wear three rare Greek words; κίβδηλος belongs to coinage-fraud, so mixed cloth is counterfeit.</p>",
}
# APPEND: text added to the end of the picked draft note
APPEND = {
(19,20): " Bounded by the manumission-verb of its last clause: ἀπηλευθερώθη, from ἀπελευθερόω, “set free as a freedman”, hapax (n=1) — the girl “was not freed”, and freedom’s own law-word indicts the trespass.</p>",
}
