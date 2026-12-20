# Exam Mock 10 — `indore-exam-12`

The eighth full Indore mock, and the second built to a level above the real
paper rather than level with it. This note records what was built, what it
measures, and — in section 4 — the one place where the design brief and the
gates disagreed and how that was settled.

## 1. The frame

| section | questions | marks | minutes |
| --- | --- | --- | --- |
| QA short answer | 15 | 60 | 40 |
| QA multiple choice | 30 | 120 | 40 |
| Verbal ability & RC | 45 | 180 | 40 |
| **total** | **90** | **360** | **120** |

Marking is +4 and −1 on the MCQs and no negative marking on the short answers,
which is the 2022–2026 regime. The three sections are locked and run in the
order the paper prints them.

The MCQ block ends in a five-question caselet on one printed table. The
short-answer section carries a three-question linked set on a single courier
depot, the construction the 2026 paper opened with.

Measured area spreads, read off the built items rather than typed:

- **SA**: Arithmetic 6, Algebra 3, Geometry 1, Number System 2, Modern Math 3.
- **MCQ**: Arithmetic 4, Algebra 7, Geometry 3, Number System 4, Modern Math 7,
  Data Interpretation 5.

Both sit inside the bands `tools/exam_standard.py` holds the mocks to, which is
itself derived from the published papers.

## 2. What "a bit tougher" means here, with numbers

`tools/indore_rigor_gate.py` scores each quant item on the same scale for real
papers and for mocks, and compares the two most recent real papers (2025 and
2026) against each mock. Measured on the caselet-free denominator the gate uses:

| paper | median | hard | share |
| --- | --- | --- | --- |
| indore-py-2026 | 7.5 | 9/40 | 22% |
| indore-py-2025 | 8.0 | 13/37 | 35% |
| indore-exam-11 (Mock 09) | 9.0 | 12/40 | 30% |
| **indore-exam-12 (this paper)** | **8.0** | **12/40** | **30%** |

So the paper sits at the two recent papers' **median** and one point above their
**average hard share**, which is the notch: it is not a wall of hard items, and
the section caps are unchanged, so a candidate still meets easy and moderate
questions and the paper still looks like the exam.

The per-section split is the other half of "a bit", and it was the harder of the
two targets to hit honestly:

| section | Easy | Moderate | Hard | band (min H, max H, min E, max E) |
| --- | --- | --- | --- | --- |
| QA (SA) | 40% | 27% | 33% | 10 / 35 / 40 / 70 |
| QA (MCQ) | 17% | 33% | 50% | 22 / 55 / 15 / 45 |
| VARC | 16% | 67% | 18% | 6 / 25 / 10 / 40 |

The 40% easy floor in the short-answer section is not decoration. A mock whose
first section is fifteen hard items teaches a candidate to attempt nothing,
and the first section is where the attempt strategy is set for the rest of the
paper. Six of the fifteen are therefore genuinely easy — a mean, a percentage,
a two-intercept area, a discount, a coin, a prime count — and they were checked
against the measure, not labelled by eye.

## 3. Where the difficulty actually comes from

Not from longer stems and not from larger numbers. `docs/indore-pyq-analysis.md`
measures the shift the other way: median QA rigor moved from 6.0–7.0 in 2022–23
to 8.0 by 2024, and the hard share from 9–13% to 31–36%. What rose was the
number of things a candidate has to notice *before* arithmetic can start, which
is the thesis of the Notion analysis note:

> at Indore, difficulty is almost never arithmetic. It is a rule you have to
> find before any arithmetic can start.

Four shapes carry that rule, and every hard item in this paper is one of them.

**Shape 1 — count the values, then de-duplicate.** SA 11 asks how many divisor
counts `d(n)` are produced by exactly one integer in 60–90. The answer is 3 and
it cannot be reached without building the histogram; the number you compute
first, 8 (the distinct values), is the trap. SA 12 is the same idea with two
restrictions stacked.

**Shape 2 — one constraint buried in the wording.** SA 14 asks for a gap between
a van's own rate and the depot rate "in hundredths", where the tempting answer,
300, is the van's rate rather than the gap. MCQ 19 conditions on an even total,
so the sample space is 18 rather than 36; the trap option is the unconditional
answer. MCQ 9 restricts `x` to negative integers *and* to the open interval,
which removes both endpoints and zero.

**Shape 3 — a linked set that costs more than one mark.** SA 13, 14 and 15 share
one depot table: km per 1000 parcels (weighted rate), the widest departure from
that rate, and the stop count. The third is deliberately the easiest of the
three, because the set's cost is that missing the table loses three marks, not
that each of the three is hard.

**Shape 4 — a caselet whose table carries a column no question uses.** The five
MCQs turn on revenue and orders. The returns column is there because one option
in question 29 is built precisely from subtracting it, and because the obvious
wrong move on a table is to use every column.

## 4. Where the brief and the gates disagreed

This is the part worth recording, because it is the only place the paper was
changed for a reason other than quality.

The level gate requires at least 40% Easy in the short-answer section. The real
2026 paper prints **7%** Easy there; 2025 prints 0%. So the floor is not a
description of the exam — it is a strategy claim about what a *mock* should do,
and an above-standard mock could reasonably argue against it.

Two things followed.

First, this paper is written **to** the floor. That is a deliberate choice: the
first section is where a candidate decides how to spend forty locked minutes,
and a wall there is worse training than a hard last ten minutes. The earlier
draft of this paper failed the gate at 20% Easy, and rather than relabel it or
argue, six genuinely easy items were designed and measured in.

Second, **Mock 09 (`indore-exam-11`) is outside the gate and always was.** Its
`MOCKS` tuple stopped at `indore-exam-10`, so the gate has never checked it. When
the list was extended for this paper, Mock 09 failed immediately: 0% easy short
answers against a 40% floor, 3% easy MCQs against 15%. That is not a new defect;
it is the deviation its own design note argues for (§2 of
`docs/indore-mock-09.md`), and rebuilding a shipped paper to satisfy a floor its
author consciously traded away is a decision for the author, not for a build.

The resolution is that the exemption is now **explicit and visible**:
`UNBANDED` in `tools/indore_level_gate.py` names the paper and the reason, and
`report()` prints its row with the deviation on screen every run. It cannot be
hidden again by an abbreviated tuple, which is how it was hidden the first time.

## 5. `verify_mock10.py`

The gates check shape — four options, a valid key index, a difficulty spread, an
area band, a cueing ratio. **None of them does arithmetic.** Mock 09 shipped four
items whose stem, options and explanation disagreed with each other and every
gate passed them, because a gate that checks shape will pass a false key
forever.

`tools/verify_mock10.py` is the companion. It shares no code with
`mock10_qa.py`: it reads the numbers out of the prompt text that actually ships
in `src/mock-data.js`, solves all 45 quant items in plain arithmetic with
`Fraction` and `math`, and compares against the stored key — including, for
MCQs, checking that the computed value is the *text* of the option the key points
at. It also asserts the frame (90 items, 15/30/45), that every reading and
caselet question carries its stimulus, and that no short-answer key is zero,
since the number pad cannot distinguish a zero from an unanswered item.

It was tested against deliberate corruption at three positions — a short answer,
an MCQ key index, and a zero key — and caught all three. Three bugs found during
that process were in the harness, not the paper: SA 1 and 2 had their expected
values swapped, and the MCQ 9 interval wrongly admitted `0`, which is not a
negative integer. Each is recorded in a comment at the site.

## 6. Verbal set H

Forty-five items in `tools/indore_mocks/varc_set_h.py` on the 2026 block split:
two passages of six (a queue read as an allocation mechanism; automated decisions
whose decisive choice precedes the model), a six-question conversation with a
cartographer, 7 sentence completions, 3 phrasal verbs, 3 idioms, 5 error
corrections, 5 typed para-jumbles and 4 paragraph completions.

The 2026 weight shift is respected: word items are 13% of the section, not the
45–60% they were through 2024. Both passages argue against a position a
candidate is likely to hold — that abolishing a queue removes the loss, that
explaining a model fixes it — which is what makes an RC question cost more than
location. Every reading question carries its passage through the loop at the foot
of the file, the omission that made Mock 06 print twelve bare questions with no
passage above them.

The para-jumbles needed a second pass, and it found two faults rather than one.

`exam_standard` measures how many sentences already sit in their final place in
the printed order. Two of the five were partly pre-solved: the archive jumble
printed two sentences where they belonged and the fleet-safety jumble printed
three. Both keys were right; the numbering gave the answer away. Relabelling the
printed sentences and rotating the key (`32415` → `41253`, `21345` → `25413`)
keeps the same five sentences and the same reasoning while leaving every position
wrong at the start.

Behind that measurement sat a worse fault. The jumble block had been written with
an escaped `\n` where a newline was meant, so all five sentences printed on one
line and `pj_site_probe.js` reported the prompt as unnumbered. Unescaping it
exposed what the corruption had been hiding: jumble 35 was a **verbatim copy of
Mock 09's jumble 35**, same five sentences, same key `24513`. The escaped
backslash made the two prompts not byte-identical, so `duplicate_gate` and
`mock_clone_gate` both passed a straight reprint. It is now a fresh paragraph — a
hospital waiting list read as a measure of whom the request reached — keyed
`21453`. No other item in the bank carries a literal backslash-n.

Two lessons, both about checking tools rather than content. A shape gate that
normalises whitespace can be blinded by whitespace; and a prompt that fails to
print its sentences in the right shape should be treated as a possible duplicate,
not only as a rendering bug.

Twenty-four prompts were rewritten during the build: four because they collided
verbatim with Mock 09 (the two "main purpose" stems, one paragraph completion
and one error correction), and the rest because they did not measure hard enough
or because the whole stem had to grow to carry a second decision.

## 7. Rebuild

```
cd tools/indore_mocks && python3 build_papers.py --paper 10 --replace
cd ../.. && python3 tools/di_tables/apply.py --paper indore-exam-12
python3 build.py
python3 tools/build_daily_qa.py
```

Then, in order: `indore_level_gate`, `indore_meta_gate`, `indore_rigor_gate`,
`indore_stem_gate`, `indore_subtitle_gate`, `mock_clone_gate`,
`mock_content_faults`, `cloze_gate`, `duplicate_gate`, `level_gate`,
`mock_answerable`, `paper_duplicate_gate`, `standard_gate`, `bank_standard`,
`exam_standard`, `node tools/mock_varc_audit.js` and
`node tools/parajumbles/pj_site_probe.js`. All pass, together with
`tools/verify_mock10.py`.

## 8. One gate repair

`tools/mock_content_faults.py` reported `ind9-mcq-16` as a stale explanation: the
item keys `16/3` and its explanation says the answer is `16/3`, but the check
captured only the numerator `16`, compared it against the four option *values*
(5.33, 1.07, 2.67, 0.36), found no match and reported a fault. The item was
correct and the gate was wrong. Both `CONCLUDES` patterns now capture a whole
numeric token including a fraction, and the token is parsed with the same
`value_of` the options use. This is the second time a checking tool has been the
defect rather than the paper, and it is the reason section 5 exists.
