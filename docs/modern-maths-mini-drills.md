# Modern Maths: seven 3-question warm-up drills

These seven short original drills remain on **Practice → QA → Modern Maths** as
warm-ups alongside the three full sets per topic documented in
`docs/modern-maths-topic-sets.md`.
Each has two MCQs and one typed-answer question, with an 8-minute target, +4/−1
for MCQs and no penalty for the typed response. The answer explanations show the
key idea, a worked derivation, a shortcut, and the likely trap.

## Why these topics and formats

The checked-in Indore analysis pools five papers from 2022–2026: Modern Maths is
70 of 225 QA questions (31.1%). The 2019–2026 topic table identifies Data
Interpretation (38), Permutation & Combination (16), Sets (14), Matrices &
Determinants (13), and Probability (12) among its most frequent labels. These
drills cover those five and add Statistics/Averages, a recurring mean-based
reasoning family in both the Indore and available CAT QA records. A seventh
Functions/Logs/Series drill matches the site's existing Modern Maths practice
shelf; the Indore topic audit classifies functions and logarithms under Algebra,
so it is not counted as an Indore Modern Maths frequency claim. Sources and the
reproducible Indore counts are in `docs/indore-pyq-analysis.md` and
`tools/indore_pyq_analysis.py`.

CAT calibration uses the scored CAT QA records checked into Orbit for 2020,
2021, 2023, and 2024: restricted counting, multi-condition reasoning, weighted
means, and precision about the relevant denominator/sample space. The CAT audit
explicitly marks 2025 records partial and unscored and notes remaining source
limitations; no 2025 answer key or unverified frequency claim is used here.
See `CAT_PYQ_AUDIT_STATUS.md` and `src/cat-pyq-data.js`.

All 21 items are newly authored, not copied or presented as PYQs. The DI drill
uses a fully specified synthetic table shared across its three questions. The
seven drill builders and integration checks are in
`tools/new_topics/mm_mini_sets.py` and `tools/new_topics/add_mm_mini_sets.py`.

Rebuild/check the content with:

```sh
python3 tools/new_topics/add_mm_mini_sets.py --check
```
