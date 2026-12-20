# Full-length mocks against the Indore papers

The fourteen VARC sectionals were audited against the previous-year IIM Indore
papers, then the sixty typed short answers, and the analyses are in
`docs/varc-mcq-audit.md` and `docs/varc-sa-audit.md`. This is the third pass, on
the six **full-length mocks** — `indore-exam-05` to `indore-exam-10` (a seventh,
`indore-exam-11`, postdates this audit and is written above paper standard; see
`docs/indore-mock-09.md`) — which is
the last authored corpus on the site that had not been measured against the real
papers.

The question asked of them is the same one the earlier audits asked: **would a
candidate who cannot answer this item still get it right?** For the sectionals
the answer was yes, mostly through option length. For the full mocks it was a
stronger yes, and the repair turned out to be large.

Everything below is measured, not asserted. Every number comes from a file in
`tools/` that CI runs.

---

## 1. What was measured, and what was deliberately not

The cueing measure is the ratio of the key's length to the mean length of the
other three options. It is crude on purpose: it needs nothing but the printed
options, it does not depend on a theory of what makes an item hard, and on the
real papers it comes out at 1.03–1.05 — in other words, the real Indore papers
are already balanced on it, which is what makes it a bar rather than a taste.

Three candidate measures were **dropped** after measurement, because the mocks
already passed them or the real papers did not:

| Candidate bar | Real 2024/25/26 | Mocks 05–10 | Verdict |
|---|---|---|---|
| Share of distractors with no vocabulary overlap with the stimulus | 72 / 76 / 72% | 67–84% | not discriminating |
| Explanation names a distractor verbatim | 1 / 0 / 0 of 45 | 0–16 of 45 | not discriminating |
| Stem echoes a distractor | 4 / 5 / 4 of 45 | 4–12 of 45 | not discriminating |
| `trap` field present | 0 of 45 | 45 of 45 | mocks stricter than the paper |

The `trap` row is worth a note. Every mock item carries an exam-trap line and no
real item does. That is a deliberate product difference (the review screen shows
it) and not a defect, so it is not gated — but it did become a defect in a way
nobody had looked for, see §4.

What the audit does gate, all measured at run time against the three most recent
papers by `tools/mock_varc_audit.js`:

1. **Cueing, upper tail.** Mean ratio, and the count of items over 1.35.
2. **Cueing, lower tail.** The key is *strictly the shortest* option in 6–7 of 40
   items in the real papers. Pushing distractors past the key repairs the first
   measure and installs the mirror of the same cue — pick the shortest and win —
   so both tails are gated. See §3.
3. **Positional references.** An explanation that says "B" or "the second option"
   is stale the moment `balance_positions` rotates the list.
4. **Passages printed.** Every reading question and every conversation question
   must carry its text; a question with nothing above it is unanswerable.

---

## 2. The finding

At the start of this pass, measured on the six papers as they stood:

| Paper | cueing mean | items over 1.35 | worst item |
|---|---|---|---|
| indore-py-2024 | 1.05 | 2 | 1.83 |
| indore-py-2025 | 1.03 | 4 | 1.51 |
| indore-py-2026 | 1.04 | 2 | 1.42 |
| **indore-exam-05** | **1.18** | **10** | 2.53 |
| **indore-exam-06** | **1.22** | **10** | 1.95 |
| **indore-exam-07** | **1.22** | **14** | 1.81 |
| **indore-exam-08** | **1.26** | **15** | 1.94 |
| **indore-exam-09** | **1.43** | **19** | 2.66 |
| **indore-exam-10** | **1.27** | **14** | 2.29 |

82 items above the bar, and **244 distractors materially shorter than their key**.
207 of those distractors were below key ÷ 1.35, which is the point at which the
length cue alone decides the item.

The single worst item was `ind1-varc-05`:

> The author's attitude towards the committee room can best be described as
> A. indifferent (11) B. nostalgic (9) C. contemptuous (12) **D. critical but not dismissive (27)**

A candidate who reads none of the passage can answer that. Nothing about it
requires the passage; the key is the only option long enough to be a description.

The distribution of the defect was not uniform. It clustered where the verbal
sets were written by a template rather than authored whole — 39 of the 82 items
were reading-comprehension questions sharing two passages, and 26 were
conversation-analysis questions on one transcript — and it was worst in the two
papers whose passages were written last.

---

## 3. What was changed, and the rule that governed it

**The key was never touched.** That is the whole of the method. Shortening a key
lowers the ratio and damages the item, because the key's length is the length of
the correct statement; padding a distractor with words that carry no claim would
satisfy the ratio and fail the exam. Both are the "random tough question" failure
the brief rules out.

Three of the changes were mechanical and are in the build:

- **`tools/indore_mocks/varc_cueing.py`** — 82 audited items, each with three
  replacement distractors written against that item's own passage, plus a
  rewritten explanation and trap that describe the new options. `paper` scopes
  each entry so one paper can be rebuilt alone; the prompt keys it so a renumber
  cannot land a repair on the wrong item; the key's text is asserted unchanged.
- **`name_options_instead_of_letters`** — now repairs explanations *and* traps,
  and its quote repair runs on both code paths. Two structural bugs were fixed
  in it, both of which had shipped:
  - the letter alternation had no trailing `\b`, so `A fit` matched the opening
    of "A fitter works from ...". Mock 06 printed a passage quote with an option
    injected into the middle of it: *"A designer works from assumptions … «fitters
    are better educated» fitter works from what the machine actually did."*
  - base and plural verb forms in the predicate list made every sentence opening
    "A reading of …" look like a reference to option A. The `and`-lookahead
    already handles the two-item list those forms were added for.
- **Traps.** `trap` texts named options by letter too, and the audit had never
  read them because it read only `explanation`. Sixty-four traps in these six
  papers pointed at whichever option landed in that slot after rotation.

The rest is authored prose. Two examples of what "a near miss of the same kind"
means, because the difference from padding is the point:

> **`ind1-varc-05`, key `critical but not dismissive`** — the three distractors
> became *"indifferent to what the committee room achieved"*, *"nostalgic for the
> accountability it kept"*, *"contemptuous of the defects it tolerated"*: the
> same adjectival frame, the same length, and each one wrong for a reason the
> passage supplies (it does value the forum; it refuses to romanticise; its
> accountability was 'narrow').

> **`ind7-varc-21`, key `easier to satisfy without the underlying work changing`**
> — the old distractors were *"more precise"* (13 characters), *"public for the
> first time"*, *"available to the press"*. The replacements keep the syntactic
> shape of the key and stay wrong for stated reasons: *"more precise about which
> failures were counted at all"*, *"published for the first time, so it could be
> compared"*, *"made available to the press, so it could be reported"*.

Where a key is a fixed expression the replacement cannot be a clause at all, and
neither can the key — so the replacements are the same *kind* of expression,
which is exactly what the 2024 paper does ("beneath / under / outside / beside
the weather"):

> **`ind6-varc-18`, key `at cross purposes`** → *at loggerheads*, *at sixes and
> sevens*, *at the eleventh hour*.
> **`ind2-varc-14`, key `get together with`** → *get along with*, *get level
> with*, *get through with*.

---

## 4. The overshoot, and why the second tail is gated

The first rebuild passed the cueing bar and **failed the exam**. Mean ratio fell
to 0.84–0.97 against the real 1.03–1.05, because the first-pass replacements were
full clauses written to argue a point and they ran longer than their keys. The
real papers' keys are *strictly shortest* in 6–7 of 40 items; the repaired mocks
were at 14–22 of 40. A candidate who picked the shortest option would have beaten
one who read the passage.

The fix was the second pass: shape-matched lengths rather than clause-length
prose, and the audit grew the symmetric bar so this cannot recur silently. The
final numbers:

| Paper | cueing mean | over 1.35 | key strictly shortest | under 0.74 | positional refs |
|---|---|---|---|---|---|
| indore-py-2024 | 1.05 | 2 | 7 | 1 | 0 |
| indore-py-2025 | 1.03 | 4 | 6 | 2 | 0 |
| indore-py-2026 | 1.04 | 2 | 6 | 1 | 0 |
| indore-exam-05 | 1.06 | 2 | 7 | 1 | 0 |
| indore-exam-06 | 1.08 | 0 | 7 | 2 | 0 |
| indore-exam-07 | 1.06 | 0 | 8 | 3 | 0 |
| indore-exam-08 | 1.08 | 1 | 4 | 1 | 0 |
| indore-exam-09 | 1.06 | 5 | 9 | 0 | 0 |
| indore-exam-10 | 1.09 | 1 | 6 | 0 | 0 |

Every mock is now inside the real papers' range on both tails of the cueing
distribution and on positional references. The means sit a shade above the
papers' (1.06–1.09 against 1.03–1.05) rather than a shade below, because the
first attempt at this repair landed at 0.84–0.97 by lengthening every distractor
without also lengthening the ones that were already close.

The option-length distribution moved with it: median option length 14 to 18
across the six, against 17 to 24 in the papers. The papers' median is pulled up
by long quant stems; the mocks' is held down by their twelve word items (idioms
and phrasal verbs), which are short in both corpora and are outside what the
cueing measure is about — a one-word option cannot cue anything.

---

## 5. Positional references

Real paper convention, all three years: a parenthesised label plus a quoted
snippet — `… so (b)`, `That is the implied claim in option (d)`. The papers do it
29 to 80 times each. That convention is safe in a printed paper, where the option
order never changes.

The mocks cannot use it as it stands. `balance_positions` rotates each option list
to spread the keys across A–D, and it runs *after* the explanation is written, so
a bare letter in a generated explanation is stale the moment the paper is built.
That is not hypothetical: eleven items in Mock 06 shipped naming the wrong option
this way, and Mock 07 called its key "the second option" when the key was D. The
mocks had 11, 15, 11, 20, 14 and 6 positional references of 40.

The rewrite quotes the option's own text instead, before rotation, so a reference
cannot drift. Final count of positional references: **0 in all six papers**.

The checker had to be tightened twice to say that honestly. A bare `/([A-D])/`
matches the article in "A fitter works from …" and every variable in
`n(A or B)`, which is how it first reported six defects in Mock 08 that were all
sentence-initial articles and maths. It now requires a predicate about the option
to follow the letter, using the same list the rewrite uses, so the check and the
repair agree about what a reference is.

---

## 6. Things the audit found that were not cueing

- **A corrupted passage quote.** Mock 06's `ind6-varc-02` printed text that does
  not appear in its passage, because the letter rewrite's alternation lacked a
  `\b`. Caught by checking every quoted fragment in every explanation against the
  passage: 0 unmatched fragments in all six papers after the fix.
- **A missing caselet exhibit.** Rebuilding a paper drops the `data-table`
  exhibit that `tools/di_tables/apply.py` writes, so `verify_mock07.py` failed on
  the rebuilt paper with "the table is not on the page". The exhibit is a
  post-build step and must be re-applied after any rebuild; the gate that caught
  it is doing its job.
- **A doubled full stop.** The `_short_ref` cut writes `"the terms of ..."` and
  the sentence's own full stop then followed it. Collapsed to one.
- **`"...» 's 'bland'"`.** Quoting option B's words in place of `B's 'bland'`
  produced a possessive on a closing quote. Rewritten to `the 'bland' in
  "Controversial ... bland"`.
- **Two entries in the repair table that could never apply.** A `varc_cueing.py`
  entry lists the three distractors, because the key is carried by the item it
  belongs to and must not be edited. Two of the late edits passed all four
  options instead, including the key. Nothing caught it for two rebuilds: the
  builder raises `SystemExit` on a four-option entry, but only for entries whose
  prompt it actually finds, and the rebuilds in between were of other papers.
  The output was also being piped through `tail -1`, which showed the trailing
  "wrote 90 items" line and hid the refusal. `validate_cueing_table` now checks
  every entry in the table up front, whether or not this run is building that
  paper, and rejects anything that is not exactly three distinct distractors.
  Two habits sat behind that bug and are easy to repeat here: silencing a build's
  output, and patching a data table by prompt without asserting that the write
  landed. Rewrites into `varc_cueing.py` should assert on the inserted string.

---

## 7. Reproduction

```
python3 tools/indore_mocks/build_papers.py --paper N --replace   # N = 1,2,3,6,7,8,9,10,11,12
python3 tools/di_tables/apply.py --paper indore-exam-XX          # matching paper ID
node tools/mock_varc_audit.js                                    # the audit, exit 1 on any finding
```

The builder rejects unsupported indices 4 and 5 with a clear list of supported
indices. The table step is scoped to the rebuilt paper so an unrelated malformed
caselet elsewhere in the bank cannot block its exhibits.

Gates that must stay green after a rebuild, all run in CI: `exam_standard`,
`indore_rigor_gate`, `indore_subtitle_gate`, `paper_standard`, `mock_clone_gate`,
`mock_content_faults`, `mock_answerable`, `verify_mock07`, `verify_mock08`,
`verify_mock09`, `verify_indore_modern`, `di_tables/gate`, `verify_figures`,
`raise_standard --check`, and `mock_varc_audit`.

`indore_subtitle_gate` exists because the subtitle is the one piece of prose
about a paper that a student reads *before* opening it, and it was the only one
no gate read. Exam Mock 09 shipped with three wrong numbers in it — a hard share
of 32% where the rigor gate measures 30%, "thirteen" two-part items where there
are fourteen, and a claim to be the hardest of the seven mocks when three tie at
9.0 — and `indore_meta_gate` could not see any of them because it checks the
`blueprint` prose only. The gate parses each numeric claim back out of the
subtitle and re-derives it from the bank. It also refuses a claim of being the
hardest paper, which no paper can truthfully make while 05, 06 and 07 tie.
