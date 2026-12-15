# VARC 11–12 — authoring source and review tools

These files are the reviewable source for Sectionals 11 and 12. Correct MCQ
choices are placed first during authoring, then `stage_papers.py` deterministically
shuffles them to 10 per column per paper. After editing, run
`python3 tools/varc_drafts/build_sectionals.py` and `python3 build.py`.

The papers use original material, not previous-year questions. A lexical
comparison against the existing verbal bank and each other is available through
`repetition_review.py`; it is a review aid and cannot prove semantic novelty.
`verify_all_drafts.py` checks item counts and typed permutations, not question
quality. Keep editorial review of every key, alternative and explanation as a
separate step, especially if these files are changed.

The two target distributions are recorded in `tools/verify_varc_latest.py`.
The Notion analysis initially described typed verbal questions as penalty-free,
then explicitly corrected that statement in its later audit section: the site's
VARC section scores them +4/−1, unlike the quant short-answer section. The
2025 Career Launcher exam analysis also explicitly reports negative marking for
verbal TITA para-jumbles: https://www.careerlauncher.com/ipm/ipmat-indore/exam-analysis/index.jsp
The repo's existing engine follows +4/−1 for typed VARC.

`python3 tools/varc_drafts/verify_rc_draft.py` checks lengths, option count and
whether quoted evidence appears in the passages for the six reading and dialogue sets. It is
not a question-quality or difficulty test.
