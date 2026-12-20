# Sequences & Series — Practice 02

Original practice, not an official paper: 20 MCQs and 5 short answers. Selected draft IDs are in `sequences02-provisional-map.json`. Proposed asset `content/algebra/b2-alg-sequences-exam-02.json`, SHA-256 `466604f781d6762426274371ec8b7ded0a85f791d993d697d2b9ffc42940b4a3`. The builder balances correct-option positions and does not publish.

## Review

- `check_sequences_wave02.py`, `check_continuation.py`, and `check_sequences_candidates.py` screen keys through exact fractions, direct enumeration and substitutions. The derivations were reviewed for positivity, term indexing, first/third/fourth ground contacts, convergence of the geometric probability series, integer-divisor necessity versus sufficiency, and interval or threshold endpoints. Computational tests do not replace those derivations.
- `sequences-wave02-similarity-review.txt` is a digit-masked text queue and `sequences02-word-shortlist.txt` is a local word shortlist; neither is an exhaustive semantic novelty test. Inspected the selected work against previous Algebra sets and targeted CAT QA sequence, counting, quadratic and harmonic-progression prompts. The live catalog's 18 CAT QA assets and 14 Arithmetic practice assets were fetched and hash checked during the preceding Linear 02 review. CAT QA prompts relevant to sequences and progressions were revisited; other live assets and paraphrases were not exhaustively checked.
- Avoided placing both `sequences-wave02-13` and `sequences-wave02-15` in this set because both reduce to summing a quadratic polynomial. Omitted `cont-seq-11` alongside the selected alternating-product sum and `cont-seq-10` alongside the selected telescoping-product threshold. Omitted `seq-cand-02`, whose 3, 6, 12 geometric progression overlaps the selected reciprocal-sum question. Omitted `sequences-wave02-01` to avoid a second common-terms sum alongside the selected AP/GP intersection. The selected quadratic recurrence/modular count, factorial-tail last digit, and permutation-of-residues sum use distinct mechanisms, but there is some shared modular arithmetic; independent editorial judgment of variety is warranted.
- Earlier Notion and IIM Indore/CAT paper analyses informed calibration. The text-only rigor heuristic gives median 9 and 8/25 at least 10; that is not a reliable difficulty certification. No independent examiner has certified each item's difficulty or originality.
- The exact provisional bytes passed `test_sequences02_ui.cjs`, a mocked catalog discovery and 25-question 100-point sitting. Shared B2 practice and loader probes also passed. An actual signed-in production sitting has not been performed; the separate Linear Challenge Q03 correction is still awaiting production deployment.

Publication is not implied by this review; record live publication and verification separately if completed.

## Publication and verification

Published and registered as `b2-alg-sequences-exam-02`, asset `site-assets/sha256-466604f781d6762426274371ec8b7ded0a85f791d993d697d2b9ffc42940b4a3.json`. Trusted publishing returned HTTP 200 for 19,665 bytes. The registered public proxy returned HTTP 200 with the matching SHA-256 and 25 questions (20 MCQ, 5 SA). Anonymous REST discovery returned HTTP 200 and exactly one matching entry. Exact bytes passed a mocked full sitting; no real signed-in production sitting was performed.
