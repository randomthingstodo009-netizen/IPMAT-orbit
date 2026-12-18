# Linear Equations & Systems — Practice 01 review

The assembled paper contains 20 MCQs and 5 short answers. Its stems and explanations are original practice, not attributed PYQs. The exact source-to-paper ID map is in `linear01-provisional-map.json`; the content-addressed publication bytes are `content/algebra/b2-alg-linear-exam-01.json`.

## Checks performed

- All 25 answer keys were independently recomputed in `check_linear_candidates.py`, `check_linear_advanced.py`, `check_interwoven_candidates.py`, `check_linear_review.py` and `check_linear_completion.py`; the selected solutions and domain/boundary cases were reviewed, including both signs and the infinitely-many-solution boundaries in the modulus item, nonzero reciprocal denominators, the positive triangle, and attainability for the floor and optimization items.
- `inventory.py` and `review_plan.py` verify distinct draft IDs and 20/5 section membership. The repository's mechanical rigor heuristic gives a median of 10 and 13/25 at or above its hard threshold of 10; it is only a rough secondary signal, not proof of exam level.
- Textual screening against 6,004 local prompts, plus a TF-IDF shortlist in `linear01-word-shortlist.txt`, was manually inspected. The flagged linear Diophantine item `lin-draft-02` has signed variables and a diamond constraint, unlike the challenge's positive-integer count; coefficient-parameter and functional-equation items use different systems or transformations from the flagged local questions. Some mathematical techniques recur; superficial duplication cannot be ruled out by automated screening alone.
- Fifteen existing B2 mock assets (360 questions) were fetched through the catalogued proxy and content-hash verified. A targeted read of published work, parcel, integer and price-related questions was compared against the selected drafts. This is a targeted review, not a formal proof that no paraphrase exists anywhere in the 6,364-question corpus.
- `test_linear_ui.cjs` exercises the exact assembled bytes through a mocked catalog and the built site, selecting the correct response on all 25 questions and checking a 100-point result. `tools/b2_practice_sitting_probe.cjs` separately checks shared practice behavior, sign-in gate, resume, scoring, review and offline preservation with fixtures. Neither is a real signed-in production sitting.

Publication still requires the trusted publisher, a catalog row, and verified live proxy and anonymous discovery. The existing embedded Linear Challenge Q03 fix is separate and still requires deployment.
