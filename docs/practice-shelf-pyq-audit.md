# Practice-shelf audit against Indore and CAT previous-year papers

## Scope and method

This audit follows every question ID reachable from the three `practice` streams in
`src/mock-data.js`; it does not count exercise records as questions. The coverage
check in `tools/practice_shelf_audit.py` walks the whole shelf and verifies that
every referenced ID resolves in the bank. It then applies the same mechanical
rigor measure (`rohtak_standard.rigor`) separately by stream and against the
available real-paper banks. That measure is a screening aid, not a claim that
word-count/constraint signals prove an item's difficulty. In particular, a typed
para-jumble has a different shape from an RC/MCQ and is not well represented by
the verbal score.

The exam baselines are deliberately **not blended**:

- **IPMAT Indore QA and VARC:** the eight checked-in Indore papers from 2019–2026
  are the local source. The current paper shape is 2022–2026; the most recent
  verbal shift is described in `docs/indore-pyq-analysis.md` (2025–2026 has 12 RC
  questions and five typed para-jumbles, with much less standalone vocabulary
  than the earlier papers). Indore has no LRDI section, so it is not used as an
  LRDI baseline.
- **CAT QA, VARC and DILR:** the scored items available from the CAT 2020, 2021,
  2023 and 2024 imports are measured separately. This is a partial source sample,
  not four complete official papers. The supplied 2025 extracts are partial and
  unscored, and the 2018–2019 extracts are QA fragments; they are not used as a
  scored baseline. `CAT_PYQ_AUDIT_STATUS.md` records the source/key limitations
  and secondary-source provenance. No official response sheets were available.

For QA, the main practice target is Indore, while the CAT sample provides a
separate upper reference. VARC is compared against both exams without treating
their question mixes as interchangeable. LRDI is measured against CAT only.

## Coverage and calibration

Current inventory, verified by the gate:

| Stream | Exercise records | Unique question IDs | Shelf references |
|---|---:|---:|---:|
| QA | 110 | 2,821 | 2,821 |
| VARC | 30 | 367 | 381 |
| LRDI | 7 | 62 | 62 |
| **Total** | **147** | **3,250** | **3,264** |

VARC has 14 intentional repeated references across a drill and its topic set;
they resolve to the same bank items and are counted once in the 3,250 unique
questions. The gate reports both counts so this cannot masquerade as extra
coverage.

The gate currently reports the following score distributions. The unit is a
question, not an exercise set:

| Stream / baseline | n | Median rigor | Easy share | Hard share |
|---|---:|---:|---:|---:|
| QA practice shelf | 2,821 | 8.0 | 18% | 25% |
| Indore QA PYQs (2019–2026) | 345 | 7.0 | 20% | 21% |
| CAT QA available scored items (2020/21/23/24) | 90 | 8.0 | 12% | 33% |
| VARC practice shelf | 381 references | 0.0 | 75% | 21% |
| Indore VARC PYQs (2019–2026) | 325 | 0.0 | 69% | 4% |
| CAT VARC available scored items (2020/21/23/24) | 95 | 2.0 | 31% | 27% |
| LRDI practice shelf | 62 | 8.0 | 6% | 71% |
| CAT DILR available scored items (2020/21/23/24) | 85 | 12.0 | 0% | 91% |

These figures are comparisons, not a pooled target. VARC's mechanical Easy
share is especially format-sensitive: many shelf items are typed jumbles or
standalone critical-reasoning drills, while recent Indore and CAT tests organize
verbal work differently. The question-form review and PYQ set structures matter
alongside the numeric score.

One separate QA warning remains visible: `tools/level_gate.py` reports 10 of its
45 selected algebra/geometry exercise sets below the set-median word-length bar
(geometry median 24–29 words versus a 30-word PYQ median); it reports **zero
individual questions** below its 55% item floor. The shortest sets contain a
repeated boilerplate sentence about exact data, so that word-count gate is not
proof of exam-level complexity. This audit does not hide that mismatch by adding
more prose. The upgraded Number System items address the clearest one-step
recall, but the ten geometry sets still warrant a dedicated problem-level rewrite
rather than cosmetic lengthening.

## Weak items upgraded

Only items that were plainly one-step recall, isolated trivia, or too small a
reasoning set were changed. Their existing IDs and shelf positions were kept;
no extra random questions were inserted.

- **QA — Number System (14 items):** rote base conversions and prime lookups
  were replaced with digit-restriction counts, base relationships, divisor
  counts, factorial/divisor structure, and modular arithmetic. These stay within
  the same number-system topics and use the kind of constraints and operations
  represented in the Indore/CAT QA PYQs. The gate independently enumerates the
  key counts and modular result and checks the divisor questions.
- **VARC — contextual Vocabulary & Idioms (4 items):** isolated antonym/idiom
  prompts were rewritten as contextual sentence-completion or inference items,
  a closer fit to the contextual language work and recent Indore sentence-item
  style. The idiom set remains clearly labelled as practice; this does not claim
  that standalone idiom questions dominate the current paper.
- **LRDI — circular arrangement (8 items):** a six-person, four-clue placement
  lookup was replaced with an eight-person circular caselet containing six
  interacting conditions and two valid arrangements. The questions now test
  what must/can follow, number of feasible layouts, a seat possibility, and a
  conditional placement. The CI gate exhaustively enumerates all seatings and
  verifies the two valid arrangements and keyed answers. This is compared to CAT
  set-based DILR, not to an invented Indore LRDI section.

## Reproduce

```sh
python3 tools/practice_shelf_audit.py
```

The gate fails if a shelf ID is missing, a unique-item count changes unexpectedly,
a replacement key/explanation is missing, or any independently enumerated
replacement answer disagrees. It prints each exam baseline separately and does
not assert that every practice question should be “Hard”: the real papers include
bankable questions as well as multi-step ones.
