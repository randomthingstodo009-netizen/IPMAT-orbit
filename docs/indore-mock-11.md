# Exam Mock 11 — `indore-exam-13`

The ninth full Indore mock, and the third built to a level above the real paper
rather than level with it. This note records what was built, what it measures,
and — in section 4 — the two places where the design brief and the gates pulled
against each other and how each was settled.

## 1. The frame

| section | questions | marks | minutes |
| --- | --- | --- | --- |
| QA short answer | 15 | 60 | 40 |
| QA multiple choice | 30 | 120 | 40 |
| Verbal ability & RC | 45 | 180 | 40 |
| **total** | **90** | **360** | **120** |

Marking is +4 and −1 on the MCQs and no negative marking on the short answers,
which is the 2022–2026 regime. The three sections are locked and run in the order
the paper prints them.

The MCQ block ends in a five-question caselet on one printed table. The
short-answer section carries a three-question linked set on four days of shop
takings, the construction the 2026 paper opened with.

Measured area spreads, read off the built items rather than typed:

- **SA**: Arithmetic 5, Algebra 3, Geometry 2, Number System 1, Modern Math 4.
- **MCQ**: Arithmetic 4, Algebra 8, Geometry 4, Number System 4, Modern Math 5,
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
| indore-exam-12 (Mock 10) | 9.0 | 15/40 | 38% |
| **indore-exam-13 (this paper)** | **8.0** | **14/40** | **35%** |

So the paper sits at the two recent papers' **median** and at the top of their
**hard-share range**, one point above the hardest recent paper and six above the
average. (Mock 10 is re-quoted here at 9.0/38% rather than 8.0/30%: the gate's
`drawn_back()` repair in §5 changed how two of these papers are measured, and the
2025 paper — which opens its short-answer section with a printed grid, as this
one does — is unchanged at 8.0/35% only because its own grid was already being
counted. Both figures are the gate's own, not typed.) Like Mock 10 it is not a wall of hard items; the section caps are
unchanged, so a candidate still meets easy and moderate questions and the paper
still looks like the exam. The per-section split is the other half of "a bit":

| section | Easy | Moderate | Hard | band (min H, max H, min E, max E) |
| --- | --- | --- | --- | --- |
| QA (SA) | 40% | 27% | 33% | 10 / 35 / 40 / 70 |
| QA (MCQ) | 17% | 37% | 47% | 22 / 55 / 15 / 45 |
| VARC | 16% | 67% | 18% | 6 / 25 / 10 / 40 |

Six of the fifteen short answers are genuinely easy — a mean, a median, a day
count, a triangle area, a profit, a logarithm, an inequality, a simple-interest
doubling, a percentage — and they were checked against the measure, not labelled
by eye. The 40% floor is a strategy claim, not a description of the exam; see §4.

## 3. Where the difficulty actually comes from

Not from longer stems and not from larger numbers. `docs/indore-pyq-analysis.md`
measures the shift the other way: median QA rigor moved from 6.0–7.0 in 2022–23
to 8.0 by 2024, and the hard share from 9–13% to 31–36%. What rose was the
number of things a candidate has to notice *before* arithmetic can start, which
is the thesis of the Notion analysis note:

> at Indore, difficulty is almost never arithmetic. It is a rule you have to
> find before any arithmetic can start.

Four shapes carry that rule, and every hard item in this paper is one of them.

**Shape 1 — a rule that has to be found, where the first rule you find is
wrong.** SA 12 gives roots differing by 5 with product 24 and asks for the
positive `p`; the pair is (3, 8), so `p = 11`, and the tempting pair (4, 6) —
difference 2 — is what a candidate reaches for first. MCQ 05 asks how many `k`
below 20 give integer roots of `x² − 8x + k`; the unordered-root condition means
(4, 4) counts, which separates 4 from 3. SA 15 counts integers below 60 with
exactly six divisors, which needs both shapes `p⁵` and `p²q`; stopping at `p²q`
gives 8 rather than 9.

**Shape 2 — one constraint buried in the wording.** SA 03 asks for days strictly
above the mean, and the day that sits *at* the mean does not count — "exceed" is
strict. SA 10 counts lattice points *strictly* between two given points, which
excludes both endpoints. MCQ 09 includes the endpoints because the inequality is
`≤`, and MCQ 24 turns on a median of eleven observations being unmoved by a
change to the smallest value.

**Shape 3 — a linked set that costs more than one mark.** SA 01, 02 and 03 share
one printed table of four days' takings: the mean, the median, and a count above
the mean. Each is a single step, but all three are lost together if the table is
misread, and the median requires noticing that four days have no middle day.

**Shape 4 — a caselet whose table carries a column no question needs.** The five
MCQs turn on issues, members and renewals. Renewals are used by exactly one
question — the final ranking, where they do not change the order — and that is
the point: the obvious wrong move on a table is to use every column.

## 4. Where the brief and the gates disagreed

Two constraints in this build pulled in opposite directions, and both are worth
recording because both were settled by changing the paper rather than the gate.

**The easy floor and the stem floor.** `indore_level_gate` requires at least 40%
Easy in the short-answer section: six of fifteen. `exam_standard` requires the
section's median stem to sit in the printed paper's range, 24–55 words.
`rohtak_standard.rigor` computes the easy/hard label from the stem, so these are
not independent: shortening a stem to bring it down to Easy also pulls the
median below 24 words, and lengthening a stem to fix the median pushes it back
up to Moderate.

The first draft was at 33% Easy with an 18-word median, and four successive
edits moved each constraint only by breaking the other. What resolved it was
choosing *which* items to move rather than how far to move them. An item already
long can lose a relation or a quantity and stay long; a short item cannot be
lengthened cheaply, because every added clause is another clause the measure
counts. So the linked set's three prompts were grown into the 30–35 word range
(they print their figures in a shared stimulus, so the length is explanation
rather than extra work, and the measure reads them at 10 rather than 11), and
the easy items were kept short and single-step. Result: 40% Easy, median 31
words, both gates green and no label hand-assigned.

**The cueing ratio and the keys.** `mock_varc_audit.js` measures option-length
cueing: a key written as a full qualifying clause with distractors as two-word
stubs lets a candidate who knows nothing pick the longest option. The first
verbal draft scored 1.51 against the real papers' 1.04 — 24 of 40 MCQs below the
bar. The ratios were fixed by lengthening the distractors and levelling the
options, which brought the section to 1.05.

That fix exposed a fault no gate could see. `build_papers.balance_positions`
rotates each item's option list to spread the keys across A/B/C/D, and a rotation
moves the options without moving the key index. Five keys ended up pointing at a
distractor — the clearest being an item whose key read "dismissive" while its own
explanation argued "approval plus a limit" — and two explanations quoted the
correct answer as though it were the wrong one. The cueing audit was green
throughout, and so were all fifteen gates. §5 is the response.

## 5. `verify_mock11.py`

The gates check shape — four options, a valid key index, a difficulty spread, an
area band, a cueing ratio. **None of them does arithmetic.** Mock 09 shipped four
items whose stem, options and explanation disagreed with each other and every
gate passed them, because a gate that checks shape will pass a false key forever.

`tools/verify_mock11.py` is the companion, and for this paper it does two jobs.

*The quant half.* It shares no code with `mock11_qa.py`: it reads the numbers out
of the text that actually ships in `src/mock-data.js`, solves all 45 quant items
in plain arithmetic with `Fraction` and `math`, and compares against the stored
key — including, for MCQs, checking that the computed value is the *text* of the
option the key points at. Where a stimulus is shared it parses the stimulus
rather than restating it, so a figure edited in one place cannot pass unnoticed.

*The verbal keys.* It reads each verbal key back against the working that is
meant to justify it, and fails an item whose explanation rejects its own key **in
the sentence that quotes it**. The sentence restriction matters: the first
version of the check looked past the full stop and failed a correct item, because
a later sentence criticising a *different* option was read as evidence against
the key.

It also asserts the frame (90 items, 15/30/45), that every reading and caselet
question carries its stimulus, and that no short-answer key is zero.

It was tested against deliberate corruption at two positions — a quant key
changed from 210 to 420, and a verbal key rotated back onto its distractor — and
caught both.

## 5a. The grid, and the gate that measures what the bank stores

The gate CI runs that this paper kept failing was `tools/di_tables/gate.py`: a
caselet whose questions call themselves Data Interpretation has to be set with an
exhibit, and the short-answer linked set printed its four takings as one sentence
of numbers. So the stimulus was rewritten as a real pipe grid, four rows a
candidate can read a mean and a median off — which is also how the 2025 paper
prints its own opening set — and `di_tables/apply.py` duly moved that grid out of
the passage and into a `figures` spec, because that is how the site renders it.

That is correct for the paper and wrong for the measurement.
`rohtak_standard.rigor()` reads the *passage and the prompt*, so the moment the
numbers moved into a figure the
three linked items scored as though they carried no numbers at all: the rigor
gate dropped this paper from 8.0/35% to 7.0/28% without a word changing in any
question. The gate's own docstring excludes the caselet for exactly this reason —
"a caselet's numbers live in a drawn table that `rigor()` cannot see, so leaving
it in compares a table on one side with a paragraph on the other" — and the same
artefact had reappeared one level down, on a non-DI item.

The fix is `drawn_back()` in `tools/indore_rigor_gate.py`: before scoring, each
item's passage is rewritten to include the numbers its own `figures` render,
read back out of the spec the bank already holds. Nothing is invented and an item
with no figures is unchanged. The honest consequence is that **the old numbers
were understated for every paper that prints a grid outside the caselet** — Mock
10's depot table at SA 13–15 among them, which is why Mock 10 now reads 9.0/38%
rather than 8.0/30%. This paper's own figures (8.0/35%) were unchanged by the
repair, because they were taken *before* the grid was introduced.

So the ordering matters when reading the two mocks' tables: the gate compares
like with like now, and the earlier figures in §2's row for Mock 10 are the old
measurement, re-quoted from the repaired gate.

## 6. Verbal set K

Forty-five items in `tools/indore_mocks/varc_set_k.py` on the 2026 block split:
two passages of six (precision read as rigour; institutional memory as a record
of conclusions), a six-question conversation between a historian and a
statistician about margins of error, 7 sentence completions, 3 phrasal verbs, 3
idioms, 5 error corrections, 5 typed para-jumbles and 4 paragraph completions.

The 2026 weight shift is respected: word items are 13% of the section, not the
45–60% they were through 2024. Both passages argue against a position a
candidate is likely to hold — that a precise figure is a rigorous one, and that
an organisation's bad decisions are simply forgotten — which is what makes an RC
question cost more than location. Every reading question carries its passage
through the loop at the foot of the file.

Two structural faults were found in the set file itself, both from patching it in
stages. `RC_K2` and `CONVERSATION_K` had each been appended twice, so the file
held two definitions of six of its twelve blocks; the later definition silently
won, and the assertions at the foot of the file ran against whichever copy the
interpreter saw last. The duplicates were byte-identical, so nothing broke, but a
future edit to one copy would have been invisible. The stale copies are gone and
the file now defines each block exactly once.

## 7. Rebuild

```
cd tools/indore_mocks && python3 build_papers.py --paper 11 --replace
cd ../.. && python3 tools/di_tables/apply.py
python3 build.py
python3 tools/build_daily_qa.py
```

Then, in order: `indore_rigor_gate`, `indore_level_gate`, `indore_meta_gate`,
`indore_stem_gate`, `indore_subtitle_gate`, `exam_standard`, `mock_clone_gate`,
`mock_content_faults`, `cloze_gate`, `duplicate_gate`, `level_gate`,
`mock_answerable`, `paper_duplicate_gate`, `standard_gate`, `bank_standard`,
`node tools/mock_varc_audit.js`, `node tools/parajumbles/pj_site_probe.js` and
`tools/verify_mock11.py`. All pass.
