# IPMAT Indore — previous-year paper analysis, 2019 to 2026

Every number here is computed from the eight Indore previous-year papers held in
`src/mock-data.js` (`indore-py-2019` … `indore-py-2026`), **Indore only** — no Rohtak,
JIPMAT, IIM-B or IIM-K paper contributes to any figure. Reproduce with
`python3 tools/indore_pyq_analysis.py`.

## 1. Paper shape, year by year

| Paper | Questions | QA (SA) | QA (MCQ) | VARC | Minutes |
|---|---|---|---|---|---|
| indore-py-2019 | 100 | 21 | 39 | 40 | 120 |
| indore-py-2020 | 60 | 10 | 20 | 30 | 90 |
| indore-py-2021 | 60 | 10 | 20 | 30 | 90 |
| indore-py-2022 | 90 | 15 | 30 | 45 | 120 |
| indore-py-2023 | 90 | 15 | 30 | 45 | 120 |
| indore-py-2024 | 90 | 15 | 30 | 45 | 120 |
| indore-py-2025 | 90 | 15 | 30 | 45 | 120 |
| indore-py-2026 | 90 | 15 | 30 | 45 | 120 |

Two regimes, and they are not interchangeable. 2019 set 100 questions in 120
minutes; 2020 and 2021 set 60 in 90; **2022 onwards has been stable at 90 in 120**
— 15 short answers, 30 MCQs, 45 VARC. A mock built to the 2019 shape is not a
rehearsal for the paper a candidate will sit.

Marking is uniform across all eight: **+4 correct, −1 wrong on MCQ, 0 negative on
short answer** (`DATA.patterns.indore`).

## 2. Where the marks actually are — question counts by subject

Pooled over the five papers in the current shape (2022-2026, 225 QA questions).

| Subject | 2022-2026 | Share | 2019-2026 | Share |
|---|---|---|---|---|
| Arithmetic | 32 | 14.2% | 46 | 13.3% |
| Number System | 18 | 8.0% | 32 | 9.3% |
| Algebra | 67 | 29.8% | 102 | 29.6% |
| Geometry | 38 | 16.9% | 61 | 17.7% |
| Modern Maths | 70 | 31.1% | 104 | 30.1% |

**This is the finding that contradicts what the sectional generator assumed.** That
docstring says "arithmetic carries the most weight … then number system, then
algebra, then modern maths and geometry". Measured, arithmetic is the *smallest* of
the five, at 14%, and modern maths and algebra together are 61% of the QA section.
The real paper is an algebra-and-counting paper that happens to contain some
arithmetic, not an arithmetic paper.

## 3. The same mix, at the level the paper actually labels topics

The table above folds labels into five bank families. What the papers themselves
name, pooled 2019-2026:

| Topic as labelled | Count | Share |
|---|---|---|
| Data Interpretation | 38 | 11.0% |
| Number System | 28 | 8.1% |
| Coordinate Geometry | 23 | 6.7% |
| Logarithms | 22 | 6.4% |
| Geometry | 20 | 5.8% |
| Sequences & Series | 18 | 5.2% |
| Permutation & Combination | 16 | 4.6% |
| Sets | 14 | 4.1% |
| Matrices & Determinants | 13 | 3.8% |
| Functions | 12 | 3.5% |
| Probability | 12 | 3.5% |
| Ratio & Proportion | 11 | 3.2% |
| Trigonometry | 9 | 2.6% |
| Quadratic Equations | 9 | 2.6% |

Data interpretation is the single largest labelled topic at 11%, and it is the
only one above 11%; logarithms, coordinate geometry and geometry each hold about
6%. No single device can carry a paper.

## 4. How hard the real questions are

`rigor()` counts rate/change terms, distinct quantities and separate conditions —
it does not count the length of the worked solution, which would measure the
author rather than the question. `hard` is the same threshold `rohtak_standard.py`
audits the full mocks with.

| Paper | QA questions | Median rigor | Hard | Hard share | Median words |
|---|---|---|---|---|---|
| indore-py-2019 | 60 | 6.0 | 10 | 17% | 28 |
| indore-py-2020 | 30 | 8.0 | 6 | 20% | 36 |
| indore-py-2021 | 30 | 7.5 | 3 | 10% | 28 |
| indore-py-2022 | 45 | 6.0 | 4 | 9% | 26 |
| indore-py-2023 | 45 | 7.0 | 6 | 13% | 30 |
| indore-py-2024 | 45 | 8.0 | 15 | 33% | 32 |
| indore-py-2025 | 45 | 8.0 | 16 | 36% | 28 |
| indore-py-2026 | 45 | 8.0 | 14 | 31% | 35 |

Difficulty has **risen sharply since 2023**. Median rigor sat at 6.0-7.0 through
2022 and has been 8.0 for each of 2024, 2025 and 2026; the hard share went from 9%
(2022) to 31-36% (2024-2026). A mock calibrated to the 2019-2021 papers would be
about a third as hard at the top end as the paper candidates now sit.

Pooled 2022-2026: **median rigor 8.0, hard share 24% of 225 questions**.

## 5. Where our QA sectionals stand against that

| Measure | Real 2022-2026 | Our sectionals | Verdict |
|---|---|---|---|
| Arithmetic share | 14% | 13% | close |
| Number System share | 8% | 8% | close |
| Algebra share | 30% | 29% | close |
| Geometry share | 17% | 17% | close |
| Modern Maths share | 31% | 34% | close |
| Median rigor | 8.0 | 8.0 | at or above |
| Hard share | 24.4% | 24.7% | at or above |

Each QA sectional is also checked on its own: its median rigor must be at least the real MCQ median, and its hard share must exceed the recent real MCQ block by about four percentage points, allowing half an item for rounding. The drawn caselet is excluded from this text-based difficulty comparison and remains separately checked against its table.

No gap is open: every subject share is inside ±12% of the real mix and the
difficulty remains within the stated tolerances of the real papers. The hard-share
verdict above uses unrounded figures; `--check` fails if a figure moves out of band --
so the table, this paragraph and the gate are one statement, not three.

The papers are built to these figures rather than edited towards them. `tools/indore_mix.py`
allocates each of the six across the measured rigor histogram and writes `tools/sectional_qa_indore.json`;
`tools/indore_modern.py` supplies the modern-maths items the old papers were short of; and a
reproducibility gate in verify.yml fails if the committed payload stops matching the builder.

## 6. The VARC section, year by year

Counted with `varc_canon()`. A topic label that is not in `VARC_SUB` raises
rather than folding into an unmapped bucket, because the first version of this
measurement used the QA canon -- in which no verbal label exists -- and printed
0% for every paper and every mock. Both sides of that comparison were zero, so
it reported agreement.

| Paper | VARC questions | Vocabulary | Reading | Jumbles | Grammar |
|---|---|---|---|---|---|
| indore-py-2019 | 40 | 45% | 10 | 3 | 0 |
| indore-py-2020 | 30 | 57% | 5 | 3 | 0 |
| indore-py-2021 | 30 | 60% | 4 | 3 | 0 |
| indore-py-2022 | 45 | 47% | 11 | 5 | 0 |
| indore-py-2023 | 45 | 40% | 12 | 5 | 1 |
| indore-py-2024 | 45 | 44% | 11 | 5 | 0 |
| indore-py-2025 | 45 | 13% | 12 | 5 | 0 |
| indore-py-2026 | 45 | 16% | 12 | 5 | 0 |

**The verbal section changed shape in 2025.** Through 2024 the papers put
40-60% of VARC on vocabulary and idioms; from 2025 it is 13-16%, with the
difference moved into paragraph completion, sentence completion and the
conversation-analysis block. A mock built to the 2019-2024 weighting is not
wrong for 2019-2024, but it is a rehearsal for a paper that is no longer set.
`--check` gates this one-sidedly: a paper may sit anywhere between the newest
and the oldest regime, and may not exceed the oldest.

Pooled 2022-2026: 225 VARC questions, vocabulary 32%, reading 26%.

## 7. What this does *not* establish

- Section **durations** in the sectional tab (30 questions, 40 minutes) are ours, not
  copied from a real section; Indore does not publish per-section timing.
- The eight papers are the ones held in this repository. If a paper is added, the
  figures above move and this document should be regenerated, not edited.
- MCQ and short-answer items are pooled. The two sub-sections differ (a short
  answer cannot be guessed), and splitting them further gives 15-30 items a year,
  which is too few to support a share.

