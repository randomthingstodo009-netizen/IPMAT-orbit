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
| Error correction | 5 | (a)–(d) plus (e) No error; "no error" genuinely correct ~2 in 5 |
| Paragraph completion | 4 | The sentence after the blank decides it |
| Sentence completion | 6 | Prints as "Sentence completion", two or three blanks linked by a colon or "far from X, Y" — check the relation before the fit. The real 2019–2026 papers label every
  blanked sentence this way; there is no "multi-blank" topic in the source papers. |
| Conversation analysis | 6 | One exchange, six questions on concessions and assumptions |
| Para jumbles | 5 | Typed as a 5-digit string; locate the sentence that must be last |

## 5. Checklist before any paper ships

- [ ] Every SA key is digits-only and small enough to type.
- [ ] Every key computed by script first (four keys in Paper 03 were wrong on first draft).
- [ ] Answer positions balanced across A/B/C/D.
- [ ] At least half the standalone MCQs and most SAs are hard, each naming the rule it tests.
- [ ] No two options are the same number after reduction (10/32 ≡ 5/16).
- [ ] "Exam standard" only if the paper survives this page item by item.

## 6. Where each paper stands

- **Exam Mock 02 (`indore-exam-04`)** — the second paper built to this standard. Same
  block split, six keys corrected against an independent script before shipping.
- **Exam Mock 01 (`indore-exam-03`)** — the first paper built from this analysis.
- **Withdrawn: Starters 01–02 (`indore-exam-01/02`)** — single-step items, below the real
  paper. Nothing was salvageable at exam level, so both papers are gone from the library,
  along with their printable copies.
- **Withdrawn: Foundation 01–04 (`indore-01` … `indore-mixed-01`)** — original generation,
  written before the real papers were read item by item; ran sections in a different
  order, carried no data-interpretation caselet and no typed jumbles. Removed rather than
  reworked.

The two exam mocks are the whole of the Indore pattern shelf. A paper is added back only
by passing the house rules in `tools/fl_indore/rebuild.py`, which are the measured shape
of the real papers rather than a matter of taste.
