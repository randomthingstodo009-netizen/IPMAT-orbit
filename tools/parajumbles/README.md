# Paragraph jumbles — how IPMAT Indore actually asks them

Calibration source: the worked solutions to **IPMAT Indore 2026, Verbal Ability,
Q86–Q90** (`/tmp/va2026.txt`, from
`google_drive/IPMAT_Indore_2026_VA_Solutions.pdf`), cross-checked against the
fourteen "Para Jumbles" practice documents in Drive
(`English/Para Jumbles/Para Jumbles 1..14`).

## What the paper does

The 2026 paper prints the five jumbles under the heading *"In the test these
five are type-in: enter only the digits of the correct order (for example
3412). The options are shown here for reference."* Three consequences:

1. **No options on screen.** The candidate types a digit string. The printed
   (a)–(d) choices are a solution-document artefact, not exam furniture.
2. **No negative marking.** The VARC section is 40 MCQs at +4/−1 followed by
   5 typed jumbles at +4/0. A guess costs nothing, which is why the ordering
   has to be *determined* rather than merely plausible.
3. **Block position.** The jumbles are the last five questions of the section,
   after RC (46–57), vocabulary (58–64), error correction (65–69), paragraph
   completion (70–73), multi-blank (74–79) and conversation analysis (80–85).

## The four-digit answer, measured

| Q | options printed | key | rival the official note flags |
|---|---|---|---|
| 86 | 3124 / 4321 / 2341 / 1243 | **3124** | 2341 |
| 87 | 3124 / 4321 / 2341 / 2413 | **2413** | — |
| 88 | 3124 / 4132 / 2341 / 2413 | **4132** | — |
| 89 | 3421 / 4132 / 2341 / 2413 | **3421** | — |
| 90 | 1432 / 4132 / 2341 / 2413 | **1432** | 4132 (the document calls this "a close call") |

Two observations that shaped the authoring:

* The **distractor bank is recycled**: `2341` and `2413` appear as options in
  four of the five items, and `3124` in three. A candidate who notices the
  pattern gets nothing, because the key uses each of them at most once.
* **Q90 is explicitly not unique.** The document records 4132 as the strongest
  rival and tells the reader to verify against the official paper. Real
  Indore items are sometimes genuinely close, so a set that made every item
  unambiguous would be easier than the paper.

## The mechanism the keys actually use

Every one of the five official explanations rests on the same three devices,
in this order of usefulness:

1. **A mandatory pair (adjacency lock).** Q86: `3 → 1`, because "increasing and
   becoming more devastating" in 1 must attach to "more often and more deadly"
   in 3. Q89: `3 → 4`, because "to boost *it*" needs the birth rate named in 3.
   Q90: `3 → 2` and `4 → 3`, both fixed.
2. **A sentence that cannot open.** Q87: "But …" and "Look closer …" need prior
   context. Q88: "At the same time …" and "New lands …" (no antecedent) cannot
   start. This usually kills two of the four printed options outright.
3. **A pronoun or demonstrative with exactly one owner.** "its death rate"
   (Q89), "this question" (Q90), "these helpers" (Drive set 1).

Note what is *not* on the list: topic. Sorting by subject matter does not
produce the key in any of the five. That is the single biggest difference
between an Indore jumble and a school-level one.

## Correction pass: what the first version got wrong

The first draft passed every structural check and was still not exam-standard.
Measuring it against the paper found four faults, each of which a candidate
would have felt even though no key was wrong.

**1. One connective formula, used almost everywhere.** The five official items
contain *"This is why"* zero times and *"therefore"* zero times. The first draft
used them 67 and 86 times, one or both in almost every item — sentence three
opening "This is why", sentence four carrying "therefore". That is a machine
signature, and it makes the answer derivable from the shape of the item rather
than from its content. All 100 items were rewritten. The paper links sentences
with content instead: *"At the same time"*, *"Despite"*, *"also"*, apposition,
colon elaboration, and bare juxtaposition. `probe_parajumbles.py` now caps the
formulaic connectives instead of merely discouraging them.

**2. Sentences of uniform weight.** Measured on the paper, sentences run 63–213
characters and the per-item spread is 47, 66, 84, 101, 105 — median 84. Four
sentences of equal length let a candidate find the opener by shape. The rewrite
gives most items one distinctively short sentence, which is the device the paper
uses ("Nine to five is still alive. Sort of."). Current spread: median 50, 79 of
100 items at 40+.

**3. Stale answer keys.** Rewriting prose silently invalidated explanations that
quoted the old wording — twelve of them attributed a quotation to a sentence
that no longer contained it. The probe now verifies every `'phrase' in n`
against the rendered sentence. This is the defect that would have reached a
candidate's hands unnoticed.

**4. Sentences that repeated their neighbours.** Sentence-level replacement
twice created an item where two of the four sentences said the same thing
(set 3 q2, 8 q1, 8 q5, 9 q4, 10 q8, 10 q9, 2 q3). The probe now rejects any
repeated sentence and any sentence wrapped in stray quotation marks.

**5. Faults the gates could not see.** A second pass read all hundred items as a
candidate would. It found three classes of break that no structural check covers,
because each item was still internally consistent — just ambiguous about order.

- *A sentence that restated its neighbour.* (7 q10, 8 q6, 8 q9, 9 q8, 10 q1,
  7 q7, 10 q7, 2 q1) had two sentences making the same claim in different words,
  which leaves the order genuinely undecidable. All eight were rebuilt around a
  new fourth sentence that concludes rather than repeats.
- *A reference with nothing to refer to.* Set 5 q1 opened "The silence in an
  archive is data" twice, and "Hence the ratio" in 2 q10 named a ratio the
  paragraph never introduced.
- *The paper's own devices missing.* The register gate caught this one: the 2026
  items use "At the same time" five times and "Despite" twice, and the rewritten
  bank used each zero times. Both were restored where the sentence already had
  the concessive shape to carry them.

Two gates were added or re-based as a result. Section 6bii (quoted attribution)
now runs on every `'phrase' in n`, and the opener-outlier ceiling moved from 10
to 12 because it counts both "opener is longest" and "opener is shortest", so a
bank that satisfies the spread gate drifts over 10 by construction.

Two consequences for the tooling. The authoring files are now generated by
`serialize_sets.py` rather than hand-edited — string-substituting prose inside
Python literals broke the file three times. And `locks.py` is derived from the
explanations by `derive_locks.py`, so an explanation and the lock it tests
cannot drift apart.

## What was authored

Ten sets of ten, `tools/parajumbles/sets_01_05.py` and `sets_06_10.py`, built
by `build_sets.py` into `output/`.

| Set | Theme | Focus |
|---|---|---|
| 1 | Science and evidence | replication, peer review, pre-registration, citation |
| 2 | Economics and incentives | Goodhart, subsidies, platforms, insurance, hours |
| 3 | Language and meaning | dictionaries, translation, jargon, euphemism, dialect |
| 4 | Technology and society | automation, algorithms, privacy, encryption, infrastructure |
| 5 | History and institutions | archives, constitutions, bureaucracy, monuments, census |
| 6 | Cities and space | rent as access, zoning, commuting, public space, road design |
| 7 | Medicine and evidence | screening, placebo, antibiotics, diagnosis, outcome measures |
| 8 | Law and responsibility | confession, deterrence, corporate intent, juries, precedent |
| 9 | Ecology and the commons | carbon price, reserves, invasive species, flooding, extinction |
| 10 | Schooling and learning | marks, syllabus, textbooks, class size, league tables |

Themes in 6–10 are deliberately disjoint from 1–5 and from the shipped RC
banks, so no candidate meets the same argument twice.

Design rules, all enforced by `probe_parajumbles.py`:

* **Four sentences, no more.** The 2026 paper uses four, not five or six.
* **Key derived, never typed.** Each item stores the sentences in correct order
  plus a scramble permutation `p`; the key is `p.index(c)+1` for `c` in 0..3.
  The one error that is invisible on proofreading — a key that is a valid
  permutation but the wrong one — is made impossible.
* **Explanations use the same tokens.** `why_tokens.py` writes `{0}..{3}`
  against the correct order and the builder maps them to displayed numbers, so
  an explanation cannot drift out of step with its scramble.
* **Every item carries at least one adjacency lock** and at least one sentence
  that cannot open, so the order is determined rather than guessed.
* **Original prose.** No sentence is taken from any paper, mock or Drive
  document; a 12-word shingle scan against the whole `src/` bank returns zero.
* **No same-theme overlap with the Advanced RC shelf or the Daily RC track**,
  so a candidate who has done those sets meets new arguments, not new wording
  of old ones.

## Files

```
sets_01_05.py         authoring record, sets 1-5: correct order + permutation
sets_06_10.py         authoring record, sets 6-10
why_tokens.py         all 100 explanations, {n} tokens against correct order
why_tokens_06_10.py   emptied; superseded when 1-10 were consolidated into why_tokens.py
locks.py              the declared mandatory adjacency in each of the 100 items
rebalance.py          assigns only p: 100 slots from 23 usable orders
build_sets.py         renders output/PARAGRAPH_JUMBLES_SET_0N.txt + the combined file
keys.json             machine-readable key sheet (set -> 10 keys)
probe_parajumbles.py  4093 independent checks: key round-trip, locks, openers,
                      overlap, register, text hygiene, quoted attribution
serialize_sets.py     writes sets_01_05.py / sets_06_10.py from loaded data
derive_locks.py       derives locks.py from the explanations; nothing stale survives
rebalance.py          must run after serialize_sets.py, before build_sets.py
tighten_register.py   SUPERSEDED one-shot pass, EDITS list stale -- do not run
tighten_length.py     SUPERSEDED one-shot pass, EDITS list stale -- do not run
output/               the ten sets, the combined document, generated — do not edit
```

## The 2026 items as a difficulty benchmark

A set is at level only if a strong candidate cannot finish it by topic feel.
The check that matters is whether the four sentences contain at least one
adjacency that is *forced* — one sentence whose subject cannot be identified
without the sentence before it. `locks.py` records that pair for every item and
the probe rejects the item if the anchor also occurs earlier or if the opening
sentence opens on a back-reference. A paragraph where every sentence could
begin anywhere is a school exercise however hard its vocabulary, and none of
the hundred here would pass that test.

`output/` is generated. Edit the authoring files and re-run `build_sets.py`.

## Where the ten sets are published

`English` is owned by another account and the connected Drive is read-only
across all 26 folders in that tree (`canAddChildren: false` on every one,
including the top-level "Medium Level"). Uploading into `English`, or into any
subfolder of it, is refused with a 403 on the parent.

The sets are therefore published in the connected account's own Drive:

    Para Jumbles — IPMAT Indore Sets (10 x 10)
    https://drive.google.com/drive/folders/1Y--5wYWkrv487Mpq0mZkuaqOx4BL3UAZ

Twelve documents:

| Document | id |
|---|---|
| How Indore asks a para jumble — format analysis (read first) | `1EdIN51nJVw5USIpRMHigLcQGkmWCaRRiK9DiX0aU-80` |
| Paragraph Jumbles — All 10 Sets (100 questions, with keys) | `1AhwWcUcz2HWFXdiJS43bFmj_fpUqTCDpuNASQkliQw0` |
| Set 1 — Science and evidence | `1Nt_Xj4BCsvZUwa4efxvffaNv-twLGGXJYcPlpMk5Wn8` |
| Set 2 — Economics and incentives | `1F_J_wmhmHelnS84R6Oji0V3--A4KvSGr-LbE2llOSBE` |
| Set 3 — Language and meaning | `1vuRsnYL0hNZqVBklDnuCpNGeEOegFAYgObG-8AFYwog` |
| Set 4 — Technology and society | `1_nTKnmZ8vTx2fMuKY0UtIhoJ5DxVlYszPK1Y_JHMod0` |
| Set 5 — History and institutions | `17xzwodLAEsDFmY5zw5u5iIqbGTHhFLasdy_eyFj6JGA` |
| Set 6 — Cities and space | `1kd6FBSkv0OJWAJhQXxwAgQNm_fSEgACpiTyOO964caU` |
| Set 7 — Medicine and evidence | `1yBmVq3f48PGEklVRcRfP-ZOiqr4nUbTQr1bpOVM7ycs` |
| Set 8 — Law and responsibility | `1YN4GjXtJLyJIqKQq2p9wJIMOQ1D81wNyul_lmZa5w1w` |
| Set 9 — Ecology and the commons | `1lsIPOwyDcrOzEnF2uu_tqAfi4aeLuIGfk4uAui6uBjc` |
| Set 10 — Schooling and learning | `1AqxbBKobNUBtZRfskK3_2Mw5N3brZvinbDC2_Va7MpU` |

Superseded ids are in the Drive trash, not deleted: re-upload rather than editing
in place, because `update_file_content` on a Docs target replaces the whole body
and cannot be given a workspace path.

The delivered text is pure ASCII. Uploads are converted to Docs, and an em dash
survived conversion as mojibake; the rendered files now use `-` in headers and
no non-ASCII characters anywhere.

To move them into `English`, either grant the connection write access there, or
open the folder above and drag the twelve files into `English` — they are
already Google Docs, so nothing needs converting.
