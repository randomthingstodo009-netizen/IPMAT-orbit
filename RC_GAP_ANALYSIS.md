# RC gap analysis — Practice → Verbal Ability

Written before authoring any RC questions, as requested: the analysis first, the
questions after. Everything below is measured from the files in this repo or read
off the reference material; nothing here is an estimate.

Sources used
- `EXAM_PATTERN_INDORE.md` §4 and the Notion mirror ("How IPMAT Indore actually
  asks questions — analysis from the 2026 paper + IMS mock"), VARC table.
- `501 RC.pdf` (LearningExpress, 3rd ed.) — structure reference only.
- `IMS Mock Test – pdf` — **QA only** (Section 1 SA 15, Section 2 MCQ 30, DI Q26–30).
  It carries **no RC and no verbal section**, so it cannot calibrate an RC paper.
  The Notion page cites it for QA only, which is consistent.
- The bank (`src/mock-data.js`), `src/varc-sectionals.js`, `src/daily-varc-data.js`.

---

## 1. What the exam actually asks

VARC is **45 questions in 40 minutes**, MCQ, +4 / −1:

| Block | Count | Shape |
| --- | --- | --- |
| Reading comprehension | **12** | **Two passages of six**, ~500 words, non-fiction argument, thesis **plus a concession** |
| Vocabulary & idiom | 7 | In context, near-miss sets, never definitional |
| Error correction | 5 | Faulty sentence + four rewritten alternatives, no "No error" key (the 2019, 2023–2026 form) |
| Paragraph completion | 4 | One blank; the sentence after the blank decides it |
| Sentence completion | 6 | Two or three blanks joined by a colon or a "far from X, Y" frame; labelled as the source papers label it |
| Conversation analysis | 6 | One exchange, six questions |
| Para jumbles | 5 | 5-digit string answer |

The RC question types named by the analysis: **purpose, inference, "why mention X",
EXCEPT, weaken, tone** — six types across 12 questions.

So the unit of RC is **6 questions per passage**. `12 RC` = **two passages in the
paper**, i.e. **one 12-question set = one complete RC block of the section.**

## 2. What the app actually has

| Surface | Passages | Questions | Words/passage | Q per passage | Reachable? |
| --- | --- | --- | --- | --- | --- |
| `drill-rc` (Practice, Reading comprehension) | 1 | 10 | 298 | 10 | yes |
| `topic-varc-rc-maple` | 1 | 6 | 235 | 6 | yes |
| `topic-varc-rc-anchor` | 1 | 6 | 215 | 6 | yes |
| VARC sectionals (12 papers) | 30 | 180 | **avg 352** (242–535) | 6 | yes |
| Daily VARC days 1–60 | 60 | 300 | **avg 435** (381–497) | 5 | yes |
| Rest of main bank (unreferenced) | 43 | 261 | 219 | 4 or 6 | **no** |

**Total RC in the product: ~545 questions.** RC is not thin by volume. It is thin by
**standalone practice**, and thin in **type coverage and passage length**.

### Gap A — Practice has almost no RC
The Practice → Verbal Ability → Reading comprehension shelf offers **22 questions**,
one of which is a 10-question drill on a single 298-word passage. The 180 sectional
RC questions are buried inside 45-question, 40-minute sectionals. **There is no
"one RC block, 12 questions, 20 minutes" object in the product at all.**

### Gap B — Passages are ~30% too short
Exam passage: **~500 words**, two per section. Longest thing in the app is 535
(daily VARC, max); the practice RC sits at **215–235 words**, and sectionals average
**352**. A 220-word passage cannot carry an "EXCEPT" or a "weaken" item across four
competing option-clusters the way a 500-word argument can — it does not have enough
load-bearing sentences. This is the single biggest calibration difference.

### Gap C — The type mix is wrong, and one type is missing entirely
Counted by the prompt text of every RC item:

| Type | Practice RC (22) | Sectional RC (180) |
| --- | --- | --- |
| purpose / primary | 2 | 5 |
| inference | 0 | 16 |
| why mention X | 0 | 7 |
| **EXCEPT** | **0** | **0** |
| weaken | 1 | 5 |
| tone / attitude | 1 | 9 |
| other (detail / stated-claim / would-accept) | 18 | 138 |

Two findings:
1. **EXCEPT does not exist anywhere in the RC bank.** `EXCEPT` appears 4 times in
   the whole of `mock-data.js` and **0 times** in `varc-sectionals.js` and
   `daily-varc-data.js`. The analysis lists it as one of the six types Indore uses.
2. Sectional RC is **77% "other"** — mostly stated-detail and "the author says X
   because". That is a comprehension test, not a discrimination test. Real Indore RC
   is decided by options that are each defensible until one clause is re-read.

### Gap D — No per-practice answer-position control
The repo checklist requires answer positions balanced across A/B/C/D. There is no
RC-level gate for it, and no RC-level duplicate gate (duplicates are checked on the
normalised *prompt*, and `topic-varc-rc-*` items carry no variant metadata).

## 3. What the 501 RC book is, and is not

It is a **skills book, not an exam simulator**: Section 1 Vocabulary, 2 Analogies,
3 Main Ideas/Themes, 4 Topic Sentences, 5 Short Passages, 6 Non-fiction and
Information, 7 Charts/Graphs/Directions, 8 Analyzing Poems, 9 Philosophy and
Literature, 10 Longer Passages. Answers at the back, fully explained.

Useful as a **type taxonomy** — main idea, topic sentence, inference, tone, detail,
and the *question wording* used to test each. Its passages and questions are
copyrighted and US-test oriented (analogies, poems, directions), so:

- **Do not copy a passage or a question.** Original prose and original items only.
- **Do not import the analogy / poem / directions sections** — none of them appear at
  Indore.
- Do use it to keep the *stem variety* honest, and to keep every explanation
  naming the line that decides the answer.

## 4. What "5 sets × 12 questions" should be

I read "12 RC came" as 12 RC **in the paper**. The exam builds that from **two
6-question passages**, so a 12-question set is one whole RC block. **5 sets = 60
questions = 10 passages.** That is a coherent target and it is what I recommend,
but three of its parameters are genuinely ambiguous, and guessing wrong wastes the
whole build — see §5.

Proposed set shape (once confirmed), per set:

| | |
| --- | --- |
| Passages | **2**, one ~500 words, one ~450–500 |
| Questions | **6 + 6 = 12** |
| Type mix per passage | purpose 1, inference 2, why-mention 1, EXCEPT 1, weaken **or** tone 1 |
| Duration | **20 minutes** (12 Q at Indore pace is ~13 min; 20 is the honest practice bound) |
| Marking | VARC: **4 options, +4 / −1** |
| Difficulty | thesis + concession, one buried constraint per passage, every distractor traceable to a specific misreading |

The five sets should be built **one at a time**, reviewed, then appended — not all
five in one pass.

## 5. Open questions — answer these before I write

1. **Set size.** Confirm **5 sets × 12 Q = 60** (10 passages of six), or do you want
   each set to be a full 45-question VARC section (in which case RC is 12 of the 45
   and the other 33 are verbal)?

2. **Five sets, or three + revision?** 60 RC questions at 500 words each is ~10 new
   passages. I would rather ship **3 excellent sets (6 passages)** than 5 rushed
   ones. Your call.

3. **Where does it live?** Two options, and both are additive-only:
   - **(a)** new items in the existing `Reading comprehension` group, appended
     **below** `topic-varc-rc-anchor` — no new section, no reordering;
   - **(b)** a new group `Reading comprehension — 12-question exam blocks` placed
     **below** the existing four VARC groups.
   I recommend **(b)** something like it, because a 12-question / 20-minute block
   is a different object from the 6-question topic mocks and the user should be able
   to find it as one.

4. **Set naming.** `RC Set 01 · Exam Standard` … `RC Set 05`? Or a theme name per set
   (the existing mocks use themes: "Households & Aggregates", "Evidence & Frameworks")?

5. **EXCEPT + weaken.** These two are the missing types. Include them as a fixed 2
   of every 12? A 12-question set with no EXCEPT would repeat the current gap.

6. **`indore-exam-02` has 18 items whose passage is literally `"p1"`, `"p2"`, `"conv"`**
   (all of `fl2-va-*`). Those render an RC block with no text. This is a pre-existing
   authoring placeholder, not something I created, and fixing it is outside "add RC
   below". Do you want me to (a) leave it, (b) also fill those 18 passages in this
   work, or (c) flag it as a separate fix?

## 5a. Decisions taken, and what is now built

Confirmed: **5 sets × 12 = 60 questions**, keys balanced, **EXCEPT and weaken in every
set with the rest of the mix varying**, and the new shelf goes **on top**.

Shipped: five sets on the shelf, ten passages, 60 questions.

| Set | Passages | Words | Thesis / concession |
| --- | --- | --- | --- |
| 01 | Reference ranges · Best practice | 486 / 470 | Statistical authority misread as clinical · the surface travels, the mechanism does not |
| 02 | Transparency · The permanent collection | 496 / 495 | Publication substitutes criteria for judgement · which promise a sale breaks |
| 03 | Lost languages · Birth order | 480 / 488 | An archive is not a succession of speakers · a real effect, wrongly explained |
| 04 | Prediction · The double-blind trial | 466 / 473 | A forecast is not evidence about a cause · the trial controls bias without hiding |
| 05 | Photography · Screening | 468 / 510 | A medium invents a category of subject · accuracy is not a programme's value |

Key spread across the 60: **A 18, B 17, C 14, D 11**. `tools/rc_sets_probe.js`
runs 413 checks and is wired into CI.

## 5b. Removal and rework — outstanding

Agreed, in this order, and **not yet done**:

1. **Remove the old Reading comprehension shelf** (`drill-rc`, `topic-varc-rc-maple`,
   `topic-varc-rc-anchor` — 22 questions, passages 215–278 words). The reason to wait
   is that this shelf *is* the VARC "Reading comprehension" area in the Practice chart;
   deleting it before a replacement exists would leave three areas where there were four.
2. **Rework the sectional and Daily RC lengths.** Sectionals average 352 words across 30
   passages; Daily averages 435 across 60. Both are under the exam's ~500. This rewrites
   content across 12 papers and 60 days and needs its own generator change, because
   `src/daily-varc-data.js` is checked for reproducibility against
   `tools/daily_rc/assemble.py`.

**Blocker recorded for step 1:** 10 of those 22 items are also used by full papers —
`iimb-ug-02` carries 6 of them, `iimb-ug-03` carries 4, each declaring a 15-question VARC
section. Deleting the bank items outright would break both papers' declared counts.
Deleting only the three Practice cards is safe and leaves the papers intact.

## 6. Recommended order of work

1. You answer §5 items 1–5 (6 can wait).
2. I build **Set 01** only: 2 passages, 12 questions, every key script-verified,
   answer positions balanced, each explanation naming the deciding line.
3. You read it. If the difficulty is right, I build 02–05 on the same template.
4. Gates before it ships: `audit_bank.py` stays 360/360 and 0 mismatches,
   `duplicate_gate.py` clean, full probe suite green, `verify` = success.
5. Grammar (single-blank, 2-blank, 3-blank, paragraph fill-in) is a **later** pass,
   on the same append-below discipline.
