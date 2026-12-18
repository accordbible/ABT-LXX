import json
HEADER = """You are auditing the word-level alignment between a Greek Septuagint verse and its English translation (a modern English translation, "ABT-LXX").
Each English word (token) is currently owned by one Greek word. Some owners are WRONG: the aligner often put an English word on the wrong Greek word when English word order differs from Greek, or when it swapped two neighbouring words.

Task: for each verse below decide, token by token, whether the current Greek owner is correct. Output ONLY the tokens whose owner must change, as [token_number, new_greek_number] pairs. If the whole verse is already correct output an empty list.

Rules (follow the existing tagging conventions):
- Every English token belongs to exactly one Greek word (use the Greek word numbers 1..N shown). Tokens are never deleted or reordered.
- The owner must be the Greek word that the English token actually translates (use the Greek lemma, its morphology code and the verse sense), e.g. 'went' belongs to ἐπορεύθησαν (πορεύομαι), 'Joshua' to Ἰησοῦς.
- One Greek word may own several English tokens, also non-adjacent ones (e.g. 'Let' ... 'come to be' for one verb). A Greek word may own nothing (e.g. an article or particle the English does not render).
- Greek articles (ὁ ἡ τό) own the English 'the' that belongs to their noun; a Greek preposition owns its English preposition; καί/δέ/γάρ/ἀλλά etc. own 'and', 'but', 'for'...
- English words that Greek does not express (supplied 'is', 'of', 'a', 'the', 'to') join the Greek word they support (the verb for auxiliaries, the noun for supplied 'the'/'a').
- English 'Let', 'shall', 'will', 'may' belong to the Greek verb they modify (look forward to the next verb).
- Pronoun/possessive: English 'his', 'her', 'their', 'him' etc. belong to the Greek pronoun (αὐτός, σύ, ἐγώ...) or to the pronoun suffix word that is really there.
- Be conservative: change a token only when you are confident the current owner is wrong. Do not change tokens merely because a different choice is also possible.
- Do not change anything for names and numbers unless clearly misplaced.

Input format per verse:
VERSE <id>
GREEK: number word [lexeme morph-code] ...
ENGLISH: tokennumber:token=currentGreekNumber ...
"""
def fmt(t):
    g = ' | '.join(f"{g[0]} {g[2]} [{g[3]} {g[4]}]" for g in t['greek'])
    e = ' '.join(f"{i+1}:{tok}={c}" for i, (tok, c) in enumerate(zip(t['tokens'], t['cur'])))
    return f"VERSE {t['id']}\nGREEK: {g}\nENGLISH: {e}\n"
def prompt(tasks):
    return HEADER + "\n" + "\n".join(fmt(t) for t in tasks) + "\nReturn the result through the finish tool: one entry per verse, with id and the list of [token_number, new_greek_number] changes (empty list when correct)."
