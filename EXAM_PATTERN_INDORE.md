# How IPMAT Indore actually asks questions

Reference analysis for anyone writing or reviewing an Indore paper in this repo.
Derived from the worked solutions to IPMAT Indore 2026 (QA and VA) and from a hard
all-India IMS mock. Mirrored in Notion: "How IPMAT Indore actually asks questions".

**One line:** at Indore, difficulty is almost never arithmetic. It is a rule you have
to find before any arithmetic can start.

## 1. The frame

- 90 questions, 360 marks, 120 minutes. Three sections of 40 minutes, locked and
  sequential — no returning to a section once you leave it.
- Fixed order: QA Short Answer (15) → QA Multiple Choice (25 standalone + 5 DI) → VARC (45).
- +4 correct, −1 wrong on MCQs; no negative marking on short answers.
- Every short answer is a small integer typed on a number pad: no options, no
  fractions, no negatives, no units. If the working gives a ratio, the key is the
  numerator or the count it implies.

## 2. QA Short Answer — the four recurring shapes

1. **Count the values.** "First term 132 or 158, even common difference below 10, nth
   term 174 — how many distinct n?" Enumerate (a, d) pairs, then de-duplicate n. Two
   pairs can give the same n; the pair count is the wrong answer.
2. **Count the complement.** "Three distinct integers from 1..9 whose product is
   divisible by 4" — count failures by power of 2 and subtract.
3. **Find the rule, apply it once.** Cycle lengths for remainders, scalar-multiple
   checks for matrices, nested radicals set equal to themselves.
4. **One set-up, several questions.** In 2026, Q2 / Q8 / Q9 share one five-friends
   assignment. Missing the set-up costs three questions, not one.

Wording that hides the constraint: "p% higher than" = ×(1 + p/100); "at least one
common root" is a case split; a repeated factor that zeroes an expression must be
removed from a strict inequality.

## 3. QA Multiple Choice

Options are the outputs of specific wrong first moves, not random numbers. When two
options are the same expression written differently (c + 2√k versus √(c² + 4k)), the
question is testing whether you squared it out.

| Topic | What 2026 / IMS asked | Hidden rule |
| --- | --- | --- |
| Functions | f(x+y)=f(x)f(y) given f(5); find f(−10) | Exponential — negatives give reciprocals, not sign flips |
| Matrices | tr series in A(BC)ⁿ/2ⁿ to infinity | Compute BC; if it is λI the series is geometric |
| Geometry | Circles inscribed forever; sum the areas | Area ratio 1/4 per generation, then a/(1−r) |
| Number theory | 13^(2A) − 4^A; last three digits of 7¹⁰⁰ − 3¹⁰⁰ | u^A − v^A divisible by u−v; CRT on 1000 = 8×125 |
| Probability | Biased die, told 1 or 2 came up | Conditioning renormalises |
| Speed | Rabbit changes speed at the 300 m mark | Split at the change point, then relative speed |
| Coordinate | Circle meets axes, point on chord | Intercept form of the chord |
| Statistics | Mean given, two missing frequencies | Frequencies sum to N; weighted sum = mean×N |

Modelling trap: the DI caselet is the **last five** MCQs, sharing the same 40 minutes,
and is table read-offs with one rounding rule — easier than the standalone questions.
Do not build it as the hardest part of the paper.

## 4. VARC — the exact 2026 split

| Block | Count | How it is asked |
| --- | --- | --- |
| Reading comprehension | 12 | Two passages of six, ~500-word non-fiction argument with thesis + concession |
| Vocabulary & idiom | 7 | In context, near-miss sets (gregarious / garrulous / egregious) |
| Error correction | 5 | A faulty sentence with four rewritten alternatives and no "No error" option: seven of the eight papers 2019–2026 do it this way (2019 6/6, 2023 5/5, 2024 5/5, 2025 5/5, 2026 5/5). Only the 2021 paper printed part labels with "(e) No error". |
| Paragraph completion | 4 | The sentence after the blank decides it |
| Sentence completion | 6 | Prints as "Sentence completion", two or three blanks linked by a colon or "far from X, Y" — check the relation before the fit. The real 2019–2026 papers label every
  blanked sentence this way; there is no "multi-blank" topic in the source papers. |
| Conversation analysis | 6 | One exchange, six questions on concessions and assumptions |
| Para jumbles | 5 | Typed as a 5-digit string; locate the sentence that must be last |

## 5. Checklist before any paper ships

- [ ] Every SA key is digits-only and small enough to type.
- [ ] Every key computed by script first (four keys in Paper 03 were wrong on first draft).
- [ ] Answer positions balanced across A/B/C/D.
- [ ] Difficulty is graded the way the paper grades it: Easy to Moderate in the short
      answers (the real section is the easiest of the three), harder in the MCQs. An
      all-hard short-answer section rehearses a paper nobody sits.
- [ ] The block split matches the published one: 18 reading (three passages of six),
      12 word items (6 fillers, 3 phrasal verbs, 3 idioms), 5 error correction,
      5 completion, 5 jumbles; a three-question arrangement set inside the short
      answers; a five-question caselet at the end of the MCQs.
- [ ] No prompt appears twice anywhere in the bank, including between two mocks.
- [ ] `python3 tools/exam_standard.py` passes: every mock checked against the published
      paper, not against our own opinion.
- [ ] No two options are the same number after reduction (10/32 ≡ 5/16).
- [ ] "Exam standard" only if the paper survives this page item by item.

## 6. Where each paper stands

- **Exam Mocks 03, 04, 05 and 06 (`indore-exam-05/06/07/08`)** — the four shipped
  papers. All built by `tools/indore_mocks/build_papers.py` from `qa_engine.py`,
  `varc_engine.py`, `sa_shapes.py`, `qa_mcq_extra.py`, `varc_words.py`,
  `varc_rc_extra.py` and `varc_set_d.py`, and all passing `tools/exam_standard.py`.
  Mock 06 is the fourth paper and the one built on verbal set D; its three
  predecessors were rebuilt from source afterwards and diffed against the bank, and
  all 270 of their item records came out byte-identical.
- **Withdrawn: Exam Mock 01 and 02 (`indore-exam-03/04`)** — they were built from the
  hand-written modules under `tools/fl_indore/`. Their verbal section was the same 45
  items as Mock 03 and Mock 04 (three complete verbal sets exist, and five papers need
  five), and every one of their other 45 items appeared in no other paper. Rather than
  ship two mocks whose verbal half a candidate has already sat, both are retired, and
  their items are gone from the bank with them.
- **Withdrawn: Starters 01–02 (`indore-exam-01/02`)** — single-step items, below the real
  paper. Nothing was salvageable at exam level.
- **Withdrawn: Foundation 01–04 (`indore-01` … `indore-mixed-01`)** — original generation,
  written before the real papers were read item by item; ran sections in a different
  order, carried no data-interpretation caselet and no typed jumbles.

The four exam mocks are the whole of the Indore pattern shelf, and the shelf is
generated rather than hand-assembled: change a builder, run the builder, run the gate.
A fifth mock needs a fifth written verbal set of 45 items, not another copy of one of
these four.

Three traps a fourth paper walked into, worth knowing before a fifth:

1. **The duplicate check has to see the bank.** The engine shifted its seed on a
   repeated stem, but only against stems from the current run, so it could never
   avoid the committed bank; and `qa_engine._norm_prompt` stripped punctuation
   differently from `build_papers.norm`, so an avoid-list would not have matched
   anyway. `build_qa`/`build_items` now take `avoid=`.
2. **`(paper - 1) % len(table)` is not an address.** It re-points every paper when
   the table grows, and it wrapped a fourth paper back onto the first paper's row.
   Appending rows is only safe with an explicit paper-to-row map. The seating
   question is worse: its index is `2 * paper + 1`, so no table length makes a
   modulo work.
3. **A gate that names its papers certifies nothing about a new one.**
   `indore_level_gate.py` listed three mocks, so paper 08 would have passed every
   gate by not being looked at.
