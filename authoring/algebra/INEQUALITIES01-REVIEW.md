# Inequalities & Modulus — Practice 01 review

Original practice, not an official paper: 20 MCQ and 5 SA. The source map is `inequalities01-provisional-map.json`. Exact asset: `content/algebra/b2-alg-inequalities-exam-01.json`, SHA-256 `2e1cb447423e6b2d55da78d7316d75e505ff9575a0276750cf9adb8873674368`. The builder balances correct-option positions and cannot publish.

## Checks and scope

- Recomputed keys with candidate screen scripts, particularly `check_inequality_wave.py`, and checked the solutions separately: strict inequalities and excluded denominators, nonnegative-side squaring, the isolated zero in the factored modulus inequality, disjoint interval lengths, log domains, finite integer/parameter counts, equality cases, positivity and nonattainment. Finite screens supplement rather than replace the proofs.
- Reviewed possible conceptual matches within the set: rational items include polynomial cancellation, a modulus denominator, and a two-interval length computation; weighted-modulus items distinguish an entire minimizing plateau from a direct strict comparison; positive-variable optimization includes separate product, constrained reciprocal, bounded-square and fixed-product problems. Techniques recur within this focused shelf but these are not intended as numerical variants. The lattice-point draft `ineq-wave-11` was not selected after comparing local `ind24-sa-11`, which also counts points in a diamond.
- The digit-masked local screen and `inequalities01-word-shortlist.txt` were checked against the local bank and Indore paper questions, and targeted live B2 inequality, modulus and extrema prompts were inspected, including all three Algebra sets. These checks are not exhaustive semantic-duplicate proofs; connected paper extraction and local text can also be imperfect.
- Used the existing Notion and 2019–2026 Indore analysis. This set includes distinct domain/case split, integer-count, equality/nonattainment, max-envelope, floor-function and AM–GM/Cauchy tasks. The existing text-based rigor heuristic reports a median of 5 and one score >=10; the compact symbolism makes this a weak proxy, and several real paper inequality items also score 2–5. This is not a difficulty proof or independent examiner certification.
- `test_inequalities_ui.cjs` exercises the exact bytes with a mocked catalog and checks all 25 questions and 100-point scoring. Shared practice and loader regression probes and every draft screen pass. No real signed-in production sitting has been run.

Publication verification, if performed, is recorded below. No existing content, student progress, sign-in gate or private-file system was altered.

## Publication and verification

Published and registered as `b2-alg-inequalities-exam-01`, B2 asset `site-assets/sha256-2e1cb447423e6b2d55da78d7316d75e505ff9575a0276750cf9adb8873674368.json`. The trusted publisher returned HTTP 200 for 19,580 bytes. The registered public proxy returned HTTP 200, the same SHA-256 and 25 questions (20 MCQ, 5 SA). Anonymous REST catalog discovery returned HTTP 200 and exactly one matching entry. The exact bytes passed the mocked full UI sitting; an actual signed-in production sitting remains untested.
