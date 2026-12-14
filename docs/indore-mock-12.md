# Exam Mock 12 — `indore-exam-14`

The tenth full Indore mock, and the first one graded **at** the real exam rather
than above it. Mocks 09, 10 and 11 were each built a notch up, on purpose, and
each says so in its own design note. This note records why that choice was
reversed for this paper, what the paper measures, and the three defects the
gates could not see and `tools/verify_mock12.py` could.

## 1. The frame

| section | questions | marks | minutes |
| --- | --- | --- | --- |
| QA short answer | 15 | 60 | 40 |
| QA multiple choice | 30 | 120 | 40 |
| Verbal ability & RC | 45 | 180 | 40 |
| **total** | **90** | **360** | **120** |

First-section order is locked, marking is +4/−1 on MCQ and +4/0 on the typed
answers, and the five-digit para-jumbles carry no penalty — the 2022–2026
regime, unchanged. The 90-in-120 shape has been identical in every paper in the
bank since 2022, so nothing in the frame needed a judgement call.

Measured area spreads, read off the built items:

- **SA**: Arithmetic 4, Algebra 4, Geometry 1, Number System 1, Modern Math 5.
- **MCQ**: Arithmetic 5, Algebra 7, Geometry 4, Number System 2, Modern Math 7,
  Data Interpretation 5.

Every one of those sits inside `tools/exam_standard.py`'s bands, which are
derived from the papers rather than from opinion.

## 2. Why "at" and not "above"

The three previous papers were built above the real paper because the repo's
authoring bar was stated that way, and the design notes for Mock 09–11 argue it
at length. The measurement does not support carrying it further:

| paper | median | hard | share |
| --- | --- | --- | --- |
| indore-py-2025 | 8.0 | 13/37 | 35% |
| indore-py-2026 | 7.5 | 9/40 | 22% |
| **target the gate compares against** | **7.8** | — | **29%** |
| indore-exam-12 (Mock 10) | 9.0 | 15/40 | 38% |
| indore-exam-13 (Mock 11) | 8.0 | 14/40 | 35% |
| **indore-exam-14 (this paper)** | **8.0** | **12/40** | **30%** |

Measured on the caselet-free denominator `tools/indore_rigor_gate.py` uses. The
paper sits exactly on the 2025 paper's median, one point above the pair's
average median (7.8), and one point above their average hard share (29%). It is
the closest of the ten mocks to the two papers it rehearses on both figures at
once, and it is the first that can be described without a comparative.

That matters for a practical reason rather than a doctrinal one. A candidate
uses a mock to choose an attempt strategy — how long to spend on the first
section, when to leave an item, whether to gamble on a five-option-or-four
question under −1. A paper harder than the real one teaches a strategy that
does not survive contact with the paper, and every gate in this repo would have
gone on reporting it green: `indore_rigor_gate` only has a floor, deliberately,
because a floor is what "above paper standard" means.

## 3. What the paper is made of

Every design idea below is taken from `docs/indore-pyq-analysis.md`, which is
computed from the eight Indore papers in this bank.

**The short-answer section opens with a set.** 2026 opens with three questions
on one grid — a mean, a median, and a count — and this paper does the same:
five retail outlets, the mean, the median, and *how many were strictly above the
mean*. The third question is the one worth the mark: one of the five outlets
sits exactly on the mean, and "strictly" is the difference between 2 and 3. That
is the boundary construction the analysis names as the commonest way the paper
separates candidates, used once here rather than as the paper's whole theme.

**The caselet is a rate table.** `indore-exam-14`'s five-question caselet is
four water-treatment plants with capacity, output, power and staff. One of the
five questions turns on the distinction between a pooled rate and the average of
four rates, and the distractor 77.5% is what a candidate gets by averaging the
four utilisation percentages instead of dividing the pooled totals. It is on the
sheet because it is the mistake the item exists to catch, not because it is
plausible arithmetic.

**The verbal half is set L**, written whole. Block split is the 2026 one: RC 12
in two passages of six, sentence completion 7, vocabulary 6 (3 phrasal verbs and
3 idioms), conversation analysis 6 on one transcript, error correction 5,
paragraph completion 4, typed para-jumbles 5. The two passages argue against
positions a candidate is likely to hold — that a skill's real content is the
part that cannot be written down, and that a library is a store of books — which
is what makes a reading question cost more than locating a line. Set L's subject
matter is disjoint from sets D to K.

## 4. Where the brief and the gates pulled against each other

**Easy items.** The brief is "at exam standard", and the gate's easy bands are
`qa-sa` 0–15% and `qa-mcq` 15–45%. A first draft with two easy MCQs failed
`indore_level_gate` at 7% easy. The resolution was not to relabel anything: the
gate's easy band comes from the papers' own measured 0–7% easy short answers,
widened upward, and the MCQ band is 15% because the 2026 paper prints 5 easy
MCQs out of 25. So the paper keeps a small easy block at the top of the MCQ
section — the four-slot permutation count, the dice probability — and the first
short-answer items are moderate. A candidate who wants something to bank in the
first forty minutes has the whole of it; a candidate who wants a warm-up within
the section has rather less, which is what the paper gives them too.

**Padding.** Three MCQs were, at first draft, one-step questions written out at
length to look demanding. `indore_rigor_gate` scores a stem partly on how many
distinct quantities it holds, so padding raised the score. The stems were
shortened instead and allowed to measure low, and the section was levelled by
adding items that genuinely cost three steps. Writing a question long and calling
it hard is the failure mode this paper was explicitly asked to avoid.

## 5. What the verifier found that the gates could not

`tools/verify_mock12.py` re-derives all 45 quant keys from the text that ships
in `src/mock-data.js`, reads the caselet out of the `figures` spec the bank
holds, and checks every verbal key against the sentence of its own explanation.
It shares no code with the authoring modules. Three defects were found by it
after every shape gate had passed:

1. **The fifth caselet question had two true options.** "Bagh and Kaveri use the
   same electricity per million litres" was factually right — both are at 60
   kWh/MLD — so the item had no single answer. The option now pairs that true
   half with a false one about relative volume, and the verifier asserts that
   exactly one of the four claims is true of the table.
2. **The alligation key was unreduced.** 20 : 10 was the answer the working
   produced; the key printed 2 : 1. Both are the ratio, only one is what the
   option list says.
3. **A distractor was nearly a second answer.** "Add up" was a live reading of
   the phrasal-verb stem until the stem was rewritten to make two *accounts* the
   subject, where only "hang together" fits.

The first is the class of defect no shape gate can see, and the second is the
class `verify_mock11.py` was written for after a rotation stranded five verbal
keys. Neither is possible to catch by inspection at this size.

## 6. The verbal cueing repair

`node tools/mock_varc_audit.js` measured this set's cueing ratio at 1.20 on the
first build — the key was systematically the longest option, 11 items over the
1.35 bar. That is the defect the audit exists for: a candidate who cannot read
the passage can still pick the longest option, and the real papers give them
almost nothing (1.03–1.05).

The repair was not to lengthen distractors into noise. Every rewritten distractor
is a full clause in the passage's own vocabulary that is wrong for a nameable
reason, and the key text was never touched. Two rounds brought the set to 1.08
with 4 items over the bar, inside the three most recent papers' range; the
second round also caught two items where a *distractor* had become the better
answer once it was fleshed out, which is why the stems were edited at the same
time. The full audit output is in CI.

## 7. Gates

All green on this paper, run in the order CI runs them:

```
exam_standard            standard_gate           indore_level_gate
indore_rigor_gate        indore_subtitle_gate    indore_meta_gate
indore_stem_gate         mock_clone_gate         mock_answerable
mock_content_faults      paper_duplicate_gate    paper_standard
di_tables/apply --check  di_tables/gate          verify_mock12
bank_standard            mock_varc_audit         check_site_claims
```

Six of those gates keep a literal tuple of paper ids, and adding a paper to
`build_papers.py` does not add it to them. Each was edited by hand in this
change; a paper that is missing from a tuple is silently skipped while the gate
still reports a pass, which is the failure mode this note exists to record.

## 8. Shelf counts

The bank moved from 35 full-length papers and 8,262 questions to **36 and
8,352**. Everything that quotes those numbers is derived rather than typed:
`build.py` writes the social description from `shelf_counts`, `tools/build_og_
image.py` draws the card from it, and `tools/check_site_claims.py` fails CI if a
published page disagrees. The README's audit block is the one figure written by
hand and it was updated in this change.

## 8. Post-publication content review

A further item-by-item review corrected explanations and traps that the original
key checks could not validate. In particular, the 13–14–15 triangle is acute
and its scaled area is 336; the replacement-age trap no longer names the correct
answer as a mistake; and the tea-and-coffee count has four non-negative options.
Other corrections cover the printed-row values, the strict-inequality shortcut,
several worked distractor calculations, and the caselet capacity comparison.
The special-pleading item now explicitly describes a double standard, and the
economics completion explicitly supplies evidence for its measurement claim.
The verbal cueing mean is 1.04, with one item over 1.35. Its remaining long
option is a natural idiom, rather than a reason to pad the other idioms.

`tools/verify_mock12.py` now includes targeted regression checks for these
specific faults, in addition to its key and structure checks. Such checks do not
replace editorial review of the wording and explanations.
