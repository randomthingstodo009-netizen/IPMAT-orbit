# Algebra practice authoring (unfinished; do not publish)

The site currently has six Algebra subtopic shelves: Linear Equations & Systems; Quadratics & Polynomials; Inequalities & Modulus; Logs, Surds & Indices; Sequences & Series; Functions & Extrema. The request is for two new 25-question sets per shelf, each 20 MCQ and 5 short answer: 12 sets in all. Master Mocks is a mixed-topic shelf, not a seventh subtopic.

The new branch starts from a later base, which includes a separately added 15-question `src/algebra-linear-challenge.js`. The earlier untracked draft from the preceding session was not present in this checkout. Candidate counts change as authoring continues; use `python3 authoring/algebra/inventory.py` for the current number, including rejections and shelf breakdown. Linear 01, Sequences 01, Quadratics 01, Inequalities 01 and Functions 01 have been published and registered in B2. Seven additional sets still need to be assembled, reviewed and published.

`python3 authoring/algebra/check_linear_candidates.py` independently recomputes the 15 answer keys using enumeration or exact arithmetic and checks some consistency examples. This is **not** a full mathematical proof of every explanation, a difficulty certification, or a duplication guarantee. `python3 authoring/algebra/check_cross_topic_candidates.py` independently checks six more candidate keys. The drafts currently overrepresent integer counting, and need further diversity and exam-standard review; some may need to be replaced rather than shipped. Compare with local bank, the added challenge, prior-year papers and B2 content, including conceptual repeats, not merely exact text. Add sufficient independently checked items, construct the specified 20/5 papers, run the sitting tests, and only then publish content-addressed assets and register separate catalog entries. Preserve existing content and student progress.

Calibration reviewed in the prior session: Notion pages “How IPMAT Indore actually asks questions — analysis from the 2026 paper + IMS mock” and “IIM Indore — Mock 10: PYQ-driven design & difficulty analysis”, the connected Drive 2019 paper text and the repository paper transcriptions. Their useful guidance includes case splits, hidden constraints and counting distinct outputs, with recomputation from the finished stems. Repository rigor scores are heuristic and cannot replace content review. The connected 2026 PDF's text extraction returned watermarks rather than the question text.

## Existing data correction (in this branch)

`src/algebra-linear-challenge.js`, item `alg-lin-m3-q03`, asks for 2x + y when 3x − 2y = 7 and 5x + 4y = 1. Its explanation assigns y = +16/11 and the answer 46/11, but elimination gives x = 15/11 and y = −16/11, hence 2x + y = 14/11, which is absent from the four options. The user subsequently authorized correcting this item. Its third option now says 14/11 and the explanation gives y = −16/11. The answer index, paper and question IDs are unchanged to preserve saved data. `node tools/test_algebra_linear_challenge_fix.cjs` tests the source and built page. This correction requires deployment; it has not been verified in production. Existing completed scores are not retroactively recalculated.

Additional calibration: CAT 2023 slot 1 (https://online.2iim.com/CAT-question-paper/CAT-2023-Question-Paper-Slot-1-Quant/) and CAT 2022 slot 3 (https://online.2iim.com/CAT-question-paper/CAT-2022-Question-Paper-Slot-3-Quant/) were consulted for problem styles. Draft questions are original; do not label them verbatim CAT questions.

## Current review status

See `REVIEW.md` and `similarity-review.txt`: one logarithm draft duplicates a local bank question and is marked rejected, and several other candidates require replacement or closer difficulty/novelty review. Function draft checks are `check_functions_candidates.py` and `check_functions_advanced.py`. The first Linear set is published and registered; see `LINEAR01-REVIEW.md` for checks and limitations.

`python3 authoring/algebra/inventory.py` checks draft IDs, basic MCQ/SA structure and reports counts by shelf; this is not mathematical, difficulty or novelty approval. `check_depth_candidates.py` and `check_interwoven_candidates.py` add independent finite/exact screens for newer drafts.

Newer draft key screens: `check_linear_review.py`, `check_novelty_candidates.py` and `check_further_candidates.py`. They do not certify exam level or novelty. Targeted similarity results are in `similarity-review-new.txt` and `similarity-review-further.txt`.

The first Linear paper is published from `content/algebra/b2-alg-linear-exam-01.json` (20 MCQ/5 SA); `test_linear_ui.cjs` tests those exact bytes locally through a mocked catalog. Live proxy bytes and anonymous catalog discovery were verified; a real signed-in production sitting remains unverified.

A 20/5 Sequences 01 asset has been published, registered and checked; see `SEQUENCES01-REVIEW.md` for calibration, overlap caveats and publication status.

Quadratics 01 is published and verified; see `QUADRATICS01-REVIEW.md` for its checks and limitations.

Inequalities 01 is published and verified; see `INEQUALITIES01-REVIEW.md` for its checks and limitations.

Functions 01 is published and verified; see `FUNCTIONS01-REVIEW.md` for its checks and limitations.
