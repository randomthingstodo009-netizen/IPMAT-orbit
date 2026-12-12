# The standard these Indore mocks are built to

Four papers, 90 questions each, 360 marks, 120 minutes, in the order IIM Indore
runs them: QA (Short Answer) → QA (MCQ) → Verbal Ability, 40 minutes a section,
locked.

This document records **why** the mock looks the way it does, so that a later
change can be judged against the paper rather than against the last version.

## The pattern changed, and the mocks follow the newest one

| Years | Questions | Minutes | Shape |
|---|---|---|---|
| 2019 | 100 | 120 | 21 QA-SA, 39 QA-MCQ (34 standalone + 5 on one data caselet), 40 VA |
| 2020–2021 | 60 | 90 | 10 QA-SA, 20 QA-MCQ, 30 VA |
| 2022–2026 | 90 | 120 | 15 QA-SA, 30 QA-MCQ, 45 VA |

Only the last five papers are the paper a candidate actually sits. The four
mocks are built to the **2026** shape, not to an average of the eight.

Marking: +4 correct; −1 for a wrong MCQ; **no penalty** for a wrong short
answer. That last point matters for strategy and the mocks score it correctly.

## Verbal is where the marks are

Verbal is 180 of 360 marks. IIM Indore's own Aptitude Test Score weights the
sections QA-MCQ 25, QA-SA 25, **VA 50**. A candidate who is weak in verbal
cannot rescue it in quant, and a mock that treats verbal as the light section
trains the wrong instinct.

## The 2026 verbal split

| Block | 2026 |
|---|---|
| Reading comprehension | 12 (two passages of six) |
| Sentence completion | 7 |
| Vocabulary (3 phrasal verbs + 3 idioms) | 6 |
| **Conversation analysis** | **6** |
| Sentence correction | 5 |
| Para jumbles (typed) | 5 |
| Para completion | 4 |
| **Total** | **45** |

Some analyses list this as "RC 18" because they count the conversation
transcript as a third passage. It is the same paper: RC 12 + conversation 6.

**Conversation analysis** is six questions on one shared academic dialogue,
asking what each speaker is *doing* — conceding, redirecting, attacking a
premise. It ran in both 2025 and 2026 and is 12 questions across the eight
papers. It is the most distinctive item type the paper has introduced recently.

## The 2026 quant shape

Short answers open with a **three-question mean-and-median set** on one data
set, then one item each from percentages, logarithms, SI/CI, matrices, modulus
and inequality, counting, mensuration, quadratics, number system, ratio and
functions, plus a three-question logic set.

The MCQ block carries a **five-question data caselet** at the end, a
**games-and-tournaments** item, and linear/quadratic/inequality, AP/GP,
logarithms, functions and maxima-minima, number system, geometry, arithmetic
and set theory around them. Coordinate geometry ran long in 2026 — five
questions in one analysis.

## "A notch above" is a number, not a claim

Every post-exam analysis since 2022 grades the sections the same way: short
answers easy-to-moderate, MCQ moderate-to-difficult, verbal easy-to-moderate.
So "above exam level" cannot mean "all hard" — that would rehearse a paper IIM
Indore does not set and would train a candidate to skip items meant to be
banked.

| Section | Easy | Moderate | Hard | Real paper |
|---|---|---|---|---|
| QA (SA) | 53% | 27% | **20%** | easy to moderate |
| QA (MCQ) | 23% | 50% | **27%** | moderate to difficult |
| Verbal | 16% | 71% | **13%** | easy to moderate |

The shape of the real paper is kept; a slice of each section is moved up one
grade. The hard items are placed where the post-exam reports say candidates
struggled — the last two questions of a passage, the conversation questions
about a speaker's intent, the second half of the para-completions — rather than
scattered at random.

`tools/indore_level_gate.py` enforces a floor *and* a ceiling on each, so the
set can neither sink to the paper's level nor drift into a harder paper than
the one being examined.

## What is checked, and how

Sixteen gates run twice on every build. Three of them exist because a class of
defect shipped once and no existing gate could see it:

- `indore_stem_gate.py` — a stem carrying a preamble its question ignores; the
  same question asked twice in one paper with different numbers; a key that
  reappears among the distractors.
- `indore_meta_gate.py` — the paper's description of itself (topic split,
  difficulty mix, section pattern, quoted counts) is re-derived from the items
  and compared. These sentences were previously typed by hand and had drifted
  in four places.
- `indore_level_gate.py` — the difficulty bands above.

Every gate in this repository has been proven by injecting the defect it is
meant to catch and confirming it fails. A gate that has never failed is not
evidence.

## Honest limits

- The paper is not published by IIM Indore. The counts above come from
  post-exam analyses and question-by-question taggings, which disagree with
  each other in places (RC 12 vs 18 being the clearest). Where they disagree,
  the mock follows the tagged figure and the disagreement is recorded here.
- Difficulty labels are judgements. The gates bound them; they do not make them
  objective.
- Conversation analysis is a young block with only twelve real questions
  across two years. Three written transcripts is a reasonable rehearsal, not a
  reconstruction of a settled format.
