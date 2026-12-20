# Quadratics & Polynomials — Practice 02

Twenty MCQs and five short answers, original practice and not an official paper. The selected candidate IDs are in `quadratics02-provisional-map.json`; the deterministic builder balances the four answer positions and never publishes. The exact paper is `content/algebra/b2-alg-quadratics-exam-02.json`.

## Review

- The calculation script `check_quadratics_wave02.py` screens the drafts using substitutions, enumeration and algebraic identities. The explanations were reviewed for distinct roots, positivity, attainment, integer enumeration and endpoint exclusions. Finite tests are screens rather than standalone proofs.
- Replaced draft 06 (reciprocal equation), 07 (composition), 23 (composition) and 24 (remainder) with 28–31 to reduce recurrent techniques. The only selected composition is the quadratic identity in SA 27. Draft 10 is omitted as largely number theory; draft 26 is omitted because it overlaps the arithmetic-progression roots of Quadratics 01 Q24. Selected drafts 13 and 31 both use symmetric identities but ask different cubic-product and quadratic-fraction tasks. The integer-root selection 30 and root-count selection 19 use different parameter constraints, although both involve integer quadratic coefficients.
- The digit-masked text shortlist compares against 6,004 local prompts and is not proof of novelty. Targeted manual comparison included the eight published Algebra sets and the 16 prompts in the hash-verified live CAT Quadratic Equations asset, as well as the live CAT inequalities and surds/logs prompts. CAT's reflection-root sum differs from draft 05's coefficient-determination problem; CAT's reciprocal equation differs from the omitted draft 06. CAT's common-negative-root system uses three quadratics, while 28 uses a factored parameter equation and asks for all real parameter values. Draft 25 and the CAT surd problem both exploit difference of squares but use different radicands and target quantities. These comparisons are targeted, not an exhaustive semantic originality guarantee against every published prompt.
- The text-only rigor proxy reports median 7 and 5/25 scoring at least 10. Compact mathematical notation can be underrated and the proxy cannot certify exam difficulty. No independent examiner has certified difficulty or originality.
- `test_quadratics02_ui.cjs` passed a mocked full sitting with the exact paper bytes; the shared B2 practice, loader and Linear Challenge regression probes also passed. The mock enters the supplied keys; it is not an independent answer-key certification. No real signed-in production sitting has been performed.

Publication and live verification, if completed, are recorded separately below.

## Publication and verification

Published and registered as `b2-alg-quadratics-exam-02`, with asset `site-assets/sha256-db5fde13dbfdc4daa67af0a26f8e5496f376a27a679235de2ee6bdcfef244716.json`. Trusted publishing returned HTTP 200 and 19,265 bytes. The public proxy returned HTTP 200 with the same SHA-256, 25 questions, 20 MCQs and 5 short answers. An `anon` database role query found exactly one matching catalog row; this is not a separate anonymous REST/browser test. The exact asset passed the mocked sitting; no real signed-in production sitting or independent examiner certification was performed.
