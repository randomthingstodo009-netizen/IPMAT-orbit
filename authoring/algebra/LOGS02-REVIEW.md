# Logs, Surds & Indices — Practice 02

Twenty MCQs and five short answers, original practice and not an official paper. The mapping to source candidates is in `logs02-provisional-map.json`; the builder balances answer positions and does not publish.

## Review and limitations

- `check_logs_wave02.py`, `check_logs_candidates.py` and `check_logs_wave.py` screen calculations with substitutions, exact arithmetic, finite enumeration and boundary checks. Reviewed the explanations for logarithm bases and arguments, valid roots after squaring, equality endpoints, and the integer-factor proofs. The checks are not independent examiner certification.
- The local digit-masked report is only a comparison queue. Omitted `logs-wave02-13` because its product of two same-argument logs at bases b and b² is a superficial variant of Logs 01 Q07 after a substitution. Omitted SA draft 22 because requiring both n+1 and n+3 to be powers of two is essentially the same argument as Logs 01 Q21. Omitted draft 08's earlier competing candidate 13; the selected draft 08 instead solves a distinct single-base polynomial. Draft 18 and SA `logs-cand-03` both compare log₂ and log₄ of shifted expressions, but one uses a cubic substitution for an equation and the other an integer inequality. Draft 20 counts three ordered exponents rather than merely changing the numbers in the two-power difference of Logs 01 Q24. Draft 21 requires two reversible squarings with an explicit sign restriction, unlike the first set's radical equation. Techniques recur and independent originality review remains valuable.
- Targeted comparisons included the earlier Algebra sets and the hash-checked live CAT Logarithms, Indices & Surds, Quadratic and Inequalities prompts. This is not an exhaustive semantic novelty search against all published assets or outside sources.
- The text-only rigor proxy reports median 4 and 0/25 at its score-10 threshold. It may underrate notation-heavy work, but this is a serious calibration limitation; no independent examiner has certified the paper's Indore difficulty. The paper mixes routine and multistep problems and should not be represented as externally certified.
- The exact bytes passed `test_logs02_ui.cjs`, a mocked 25-item, 100-point sitting. This validates delivery and scoring with the supplied keys, not independent key correctness. No real signed-in production sitting has been performed.

Publication and verification, if completed, are recorded below.

## Publication and verification

Published and registered as `b2-alg-logs-exam-02`, asset `site-assets/sha256-4f31998f912226e85d008736c6be44a91633c0eb8c11ef9a64817c9eacc43f0e.json`. Trusted publishing returned HTTP 200 for 16,999 bytes; the public proxy returned HTTP 200 with the matching SHA-256 and 25 questions (20 MCQ, 5 SA). An `anon` role database query returned one matching catalog entry; this was not a separate anonymous REST/browser test. The exact asset passed a mocked full sitting, not a real signed-in production sitting.
