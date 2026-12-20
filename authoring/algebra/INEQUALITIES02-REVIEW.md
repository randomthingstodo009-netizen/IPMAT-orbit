# Inequalities & Modulus — Practice 02

Twenty MCQs and five short answers; original practice, not an official paper. The chosen candidate IDs are in `inequalities02-provisional-map.json`. `build_provisional_inequalities02.py` balances correct-answer positions and never publishes.

## Review and limits

- `check_inequalities_wave02.py` and `check_interwoven_candidates.py` screen the supplied keys by finite enumeration, fractions, substitutions and boundary tests. Explanations were examined for domains, strict endpoints, equality cases, unattained suprema and proof of completeness of the integer counts. These tests are not independent certification.
- The digit-masked local screen is a shortlist, not an exhaustive similarity test. Draft 25 was omitted because local `sec-qa-m9-q28` also counts integers subject to two quadratic inequalities, including one with the same polynomial. Draft 28 was omitted because its competing quadratic envelope is closely related to the first set's max-of-quadratics item and the live CAT min-of-functions item. Draft 08 was replaced by 27, which asks a more involved ratio under the same product constraint; both were not selected. Drafts 04 and 17 both test rational sign charts, so only 17 is selected. Draft 26's local `nsx-lcm-m1-q12` match concerns fixed-product/gcd pairs, whereas 26 counts pairs under a product interval and difference constraint.
- Compared targeted topics against the first Inequalities set and the live CAT inequalities, quadratic and surds/logs prompts. Draft 30 solves a modulus-of-quadratic inequality for total length, unlike CAT's question about exactly three roots of a modulus equation. The selected pair-count questions 20 and 26 use linear versus product constraints. Draft 11 and `weave-ineq-01` both discuss unattained bounds, but respectively use strict ordering with a sum and a two-variable sum-plus-product identity. Some techniques necessarily repeat. Comparisons are not an exhaustive semantic originality guarantee.
- The text-only rigor proxy was low (median around 4 and 2/25 at its score-10 threshold before the last replacements). This is a material calibration limitation: the heuristic underweights compact notation, but no independent examiner has verified that the set meets Indore difficulty. Do not interpret the proxy or this review as such certification.
- `test_inequalities02_ui.cjs` passed a mocked catalog/full sitting with all 25 supplied keys and 100-point scoring. The shared B2 UI/loader probes were run during Quadratics 02 review. A mocked sitting tests integration, not independent answer correctness, and no real signed-in production sitting has been performed.

Publication and live verification, if completed, are recorded separately below.

## Publication and verification

Published and registered as `b2-alg-inequalities-exam-02`, asset `site-assets/sha256-90368716baad2beb011bfdd072a0ad71a64c589fcf7ade077d0f3867ba086f5c.json`. Trusted publishing returned HTTP 200 for 17,564 bytes; the public proxy returned HTTP 200 with the matching SHA-256 and 25 questions (20 MCQ, 5 SA). An `anon` role database query returned one matching catalog entry; this was not a separate anonymous REST/browser test. The exact asset passed a mocked full sitting, not a real signed-in production sitting.
