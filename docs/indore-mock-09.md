# Exam Mock 09 — built to a target above the real paper

`indore-exam-11` is the seventh full-length Indore paper in the bank. It is not
the first to measure hard — mocks 05 to 07 all reach the same median rigor of
9.0, and 06 to 08 carry a *larger* hard share than this paper does — but it is
the first built to a target stated in advance as a notch above the real papers,
and the first whose difficulty claims are re-derived from the finished items
instead of typed beside them. That is a different job, and it needed a
different set of checks.

Nothing here is a re-deal. The clone gate (`mock_clone_gate`) rejects a stem
that already exists anywhere in the bank, including inside the other six mocks
and the eight previous-year papers, so all ninety items are new text.

``` 
python3 tools/indore_mocks/build_papers.py --paper 9 --replace
python3 tools/di_tables/apply.py --paper indore-exam-11
python3 build.py
node tools/mock_varc_audit.js
```

---

## 1. Shape: unchanged, on purpose

| section | items | marks | minutes |
| --- | --- | --- | --- |
| QA — short answer | 15 | 60 | 40 |
| QA — MCQ | 30 | 120 | 40 |
| VARC | 45 | 180 | 40 |
| **total** | **90** | **360** | **120** |

The MCQ block ends in a five-question caselet on one printed table, the way the
2026 paper does, and the short-answer section ends in a three-question linked
set on one laboratory stimulus — the same construction the 2026 paper opens
with. Both are printed from `src/mock-data.js` by `tools/di_tables/apply.py`.

Area spreads, measured from the built items rather than typed:

- SA: Arithmetic 4, Algebra 3, Geometry 1, Number System 2, Modern Math 5.
- MCQ: Arithmetic 5, Algebra 8, Geometry 4, Number System 3, Modern Math 5,
  DI 5.

Every one of those sits inside the band `tools/exam_standard.py` holds the
mocks to, which is itself derived from the published papers.

## 2. "A bit tougher" — with a number attached

`tools/indore_rigor_gate.py` scores each quant item on the same scale for real
papers and mocks. Against the two most recent real papers (median rigor 7.8,
hard share 29%):

| paper | median | vs real | hard | share |
| --- | --- | --- | --- | --- |
| indore-py-2025 | 8.0 | — | 13/37 | 35% |
| indore-py-2026 | 7.5 | — | 9/40 | 22% |
| indore-exam-10 (previous mock) | 8.5 | +0.8 | 13/40 | 32% |
| **indore-exam-11** | **9.0** | **+1.2** | **12/40** | **30%** |

So it **ties** the highest median rigor in the bank — mocks 05, 06 and 07 also
score 9.0 — and its hard share of 30% sits one point above the real papers'
29%, though below mocks 06 to 08. It is *not* a wall of hard items: the section
caps are unchanged (`qa-sa` 35%, `qa-mcq` 55%, `varc` 25%), so a candidate still
meets easy and moderate items and the paper still looks like the exam.

The difficulty comes from four levers, documented in `mock09_qa.py` and
`varc_set_g.py`:

1. **A rule has to be found before the arithmetic starts.** The ball-bounce item
   asks for the total travel *and* how many rebounds clear 1 m; the train item
   gives two platform crossings instead of a speed.
2. **Two-part answers.** 14 of the 40 quant items outside the caselet ask for
   two quantities, so a right first half with a wrong second half scores
   nothing.
3. **Linked sets.** Three short answers share one laboratory table; missing the
   table costs three marks, not one.
4. **Verbal blocks that argue against the likely position.** The forecast
   passage defends checking the *process* rather than the number; the
   standardisation passage ends on who writes the standard, not whether to have
   one.

## 3. Why `verify_mock09.py` exists

The most expensive class of defect in this paper was not a wrong word, it was an
item whose **stem, options and explanation disagreed with each other** — left
behind by earlier in-place prompt edits. Nine of them survived every existing
gate, because the gates check shape (four options, a valid index, a difficulty
spread, a band, a cueing ratio) and none of them does arithmetic.

`tools/verify_mock09.py` re-derives all 40 quant answers from the numbers as
they are *printed in the stem*, in plain arithmetic, and compares. It found
real errors, not formatting:

- a conditional-probability item whose sample space contained no 5 at all, as
  written;
- a mixture item keyed 35 where `30/(40 + w) = 2/3` gives 5;
- a "thousandths of a per cent" answer that was off by a factor of 100;
- two items that asked for one quantity and keyed two.

Each was fixed at the source and the harness now asserts the printed check
clauses too (that `b - a > 20`, that the quoted 2-year interest gap is 60).

A comment in `varc_set_g.py` records the same lesson for the verbal half: read
the built page, not the generator's `assert`s.

## 4. Verbal set G

Forty-five items in `tools/indore_mocks/varc_set_g.py`: two passages of six
(standardisation and measurement; forecast auditing), a six-question
conversation on an archive-and-indexing interview, then phrasal verbs 3, idioms
3, error correction 5, paragraph completion 4, sentence completion 7 (six
multi-blank plus one filler), and five para jumbles keyed by typed five-digit
order.

The jumbles are the part that keeps failing a different gate: `exam_standard`
rejects a jumble whose printed order already puts more than one sentence in its
final place, because such an item is partly pre-solved. Three of the five
originally did. They were renumbered against a new printed order, and the keys
and explanations were rewritten to match — the explanation now states only the
final chain, never a rejected order on the way to it.

Option cueing, measured by `tools/mock_varc_audit.js` against a bar drawn from
the three most recent real papers. Both tails are barred: a key that is
consistently the *longest* option rewards reading length, and a key that is
consistently the *shortest* rewards it just as surely once distractors are
stretched to hide the first cue.

| paper | cueing mean | over 1.35 | worst | shortest key | under 0.74 | positional |
| --- | --- | --- | --- | --- | --- | --- |
| bar (a ceiling on each) | ≤ 1.14 | ≤ 2 | — | ≤ 9 | ≤ 4 | ≤ 5% |
| indore-exam-11 | 1.07 | 1 | 1.36 | 2 | 1 | 0% |

On the tails, 15 of the 70 verbal MCQs have a key that is strictly the longest
option (21%, against the 2026 paper's 17%) and 3 have one that is strictly the
shortest (4%, against that paper's 9%) — so reading length is a worse strategy
here than on the real paper, in the direction that punishes it.

## 5. What this paper does not claim

It is not a prediction of the 2027 paper, and it is not "harder than the exam"
in the sense of being unfair: no item needs a technique outside the published
syllabus, and the paper's own notes say plainly that it runs above paper
standard. The subtitle and the `difficulty` label carry that sentence, so a
candidate is never told a paper this steep is the exam itself.

**The quant keys are checked twice; the verbal keys are not.** All 40 quant
answers are re-derived from the printed stems by `tools/verify_mock09.py`, but
there is no equivalent independent check for the 45 verbal keys — they rest on
the generator's own assertions plus a read of the built page. That gap is
recorded as debt in the issue tracker rather than papered over here, and it is
the largest remaining risk in this paper.
