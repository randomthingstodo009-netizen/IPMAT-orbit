# VARC sectionals — MCQ audit against the 2025-26 standard

Papers `sec-varc-latest-01` and `sec-varc-latest-02` were used as the bar. Where an
MCQ in the twelve older papers fell below it, the item was rewritten or replaced,
and every replacement is listed in section 4. The figures below are reproducible with
`node tools/varc_mcq_audit.js`.

## 1. The bar, measured

Two properties separate an exam-level MCQ from a giveaway, and a structural check
sees neither. All 560 MCQs already had four distinct options, a unique key, a Key
Concept and an Exam Trap before this audit. The defects were in how the options were
written and how far the explanation went.

**Length cueing.** Write the key as a full qualifying clause and the distractors as
two-word stubs, and a candidate who knows nothing picks the longest option. Measured
as the key’s length over the mean length of the other three options.

| Corpus | Items | ≤ 1.35 | > 1.6 | > 2.5 | Mean ratio |
|---|---|---|---|---|---|
| Real IIM Indore bank, 2022-26 | 291 | 94% | 2% | 0% | 1.03 |
| Papers 07-08, the bar | 80 | 56% | 16% | 0% | 1.26 |
| Twelve older papers, before | 480 | 48% | 40% | 7% | 1.53 |
| Twelve older papers, after | 480 | 100% | 0% | 0% | 1.06 |

The two new papers sit above the real bank rather than on it, which is the correct
direction for a teaching paper: the real bank has 291 items and includes many
straightforward ones, while these 80 are the hardest end of the shelf.

**Explanation depth.** The 07-08 explanations run 274 to 385 characters and do three
things: name the concept, quote the line that decides the question, and say which
distractor is the trap *and why it fails*. The older papers named the trap and
stopped. Seventy-six explanations were under 274 characters, the shortest at 176.

All 560 clear it now.

## 2. What was done

**Option rewrites, 216 items.** Where the key was sound and the distractors were
stubs, the distractors were rewritten as substantive near-misses drawn from the same
passage and brought to the key’s grammatical shape. Keys were not shortened:
trimming a key makes it vague, and vague is not exam-level. Answer positions were
preserved throughout; where a paper’s spread drifted past the 34% cap that
`tools/varc_sectional_probe.js` enforces, options were permuted rather than edited.

**Item replacements, 33 items.** Where the item type is one the recent paper does not
use, the item was replaced rather than repaired. That is the whole of the vocabulary
finding: the recent real bank tests vocabulary *in context* — a sentence with a
blank, or a usage to judge — and 22 of its 23 vocabulary items carry no passage at
all. Bare glosses of the form “the word X most nearly means”, and idiom glosses of
the form “to bite the bullet means to”, do not appear in it. Sixteen vocabulary
items became in-context items, thirteen idiom and three phrasal-verb items became
in-context items, and two critical-reasoning items were rewritten to the forms the
recent paper uses.

The twelve papers are **not** retuned to the 2025-26 composition. Their section shape
is the previous pattern by design, and they must not be presented as current-pattern
papers. What changed is the craftsmanship of individual items.

## 3. Per paper

| Paper | MCQs | > 1.35 before | after | Shortest explanation before | after |
|---|---|---|---|---|---|
| sec-varc-indore-02 | 40 | 15 | 0 | 379 | 452 |
| sec-varc-indore-03 | 40 | 18 | 0 | 367 | 367 |
| sec-varc-indore-04 | 40 | 17 | 0 | 394 | 394 |
| sec-varc-indore-05 | 40 | 17 | 0 | 316 | 316 |
| sec-varc-indore-06 | 40 | 18 | 0 | 358 | 358 |
| sec-varc-indore-a1 | 40 | 15 | 0 | 241 | 280 |
| sec-varc-mock-01 | 40 | 22 | 0 | 250 | 300 |
| sec-varc-mock-02 | 40 | 23 | 0 | 200 | 294 |
| sec-varc-mock-03 | 40 | 23 | 0 | 201 | 278 |
| sec-varc-mock-04 | 40 | 27 | 0 | 180 | 275 |
| sec-varc-mock-05 | 40 | 26 | 0 | 176 | 289 |
| sec-varc-mock-06 | 40 | 27 | 0 | 197 | 278 |
| sec-varc-latest-01 | 40 | 16 | 16 | 385 | 385 |
| sec-varc-latest-02 | 40 | 19 | 19 | 274 | 274 |

## 4. Every replacement

| Paper | Item | Form before | Form now |
|---|---|---|---|
| sec-varc-indore-a1 | `vx1-s02` | Select the option closest in meaning to the italicised word: "His objection was not… | The report was ______: it set out the evidence for the scheme, gave the figures for… |
| sec-varc-indore-02 | `vx2-p01` | The inquiry had barely begun to collect evidence when the ministry let it be known… | The committee ______ the list of candidates to three before the interviews, having… |
| sec-varc-indore-02 | `vx2-i01` | The minister’s assurance that no jobs would be lost was __________: the closure… | Asked whether the minister had known about the transfer before it was announced,… |
| sec-varc-indore-03 | `vx3-i01` | The department’s new guidance is so loosely drafted that in practice it is ____:… | The rule requiring two signatures on every payment is ______: it has been waived… |
| sec-varc-indore-04 | `vx4-i04` | The chairman’s remarks were ____: he praised the report’s ambition and said nothing… | The review called the book “ambitious”, “wide-ranging” and “brave in its choice of… |
| sec-varc-indore-05 | `vx5-i03` | The committee’s report was a ____: it recommended that the current arrangement… | The committee’s report was a ______: it was asked to examine whether the… |
| sec-varc-mock-01 | `va1-s06` | One word for “a person who pretends to have beliefs or abilities they do not possess”: | The consultant claimed a decade of experience in a field that had existed for six… |
| sec-varc-mock-02 | `va2-s05` | In “his apology was merely a sop to the committee”, SOP means: | The minister’s apology to the committee was a ______: it cost him nothing, asked… |
| sec-varc-mock-02 | `va2-s09` | In “the committee buried its head in the sand”, the writer suggests the committee: | For eighteen months the committee had ______: the auditors had flagged the same… |
| sec-varc-mock-02 | `va2-s10` | The expression “to cut corners” most nearly means to: | The inspection found that the builder had ______: the roof had been laid with half… |
| sec-varc-mock-03 | `va3-s01` | Choose the word closest in meaning to PERFUNCTORY: | The review was ______: it repeated the plot for two pages, called the book… |
| sec-varc-mock-03 | `va3-s16` | The negotiations ___ because neither side would move on the inspection clause. | The negotiations ______ because neither side would move on the inspection clause,… |
| sec-varc-mock-04 | `va4-s01` | Choose the word closest in meaning to EQUIVOCAL: | The ministry’s reply was ______: it neither confirmed nor denied the order, and… |
| sec-varc-mock-04 | `va4-s02` | Choose the word closest in meaning to VITIATE: | The discovery of the undisclosed payment ______ the inquiry’s findings: a report… |
| sec-varc-mock-04 | `va4-s05` | In “the claim is not merely tendentious but false”, TENDENTIOUS means: | The claim was not merely ______ but false: it was written to advance a case, and it… |
| sec-varc-mock-04 | `va4-s07` | The word DESULTORY most nearly means: | His reading was ______: he began three books a week, finished none, and moved… |
| sec-varc-mock-04 | `va4-s08` | “To call a spade a spade” means to: | Asked whether the delay had cost the project its funding, the director did not… |
| sec-varc-mock-04 | `va4-s11` | “To bury the lede” means to: | The press release was headed with the chairman’s honorary degree; the plant closure… |
| sec-varc-mock-05 | `va5-s01` | Choose the word closest in meaning to RECONDITE: | Its contents were ______: three hundred letters on points of theology, cited by… |
| sec-varc-mock-05 | `va5-s07` | The word PARSIMONIOUS most nearly means: | The director was ______ to the point of refusing to replace a broken chair: the… |
| sec-varc-mock-05 | `va5-s08` | “To play devil’s advocate” means to: | The finance director put the case for delaying the launch, although she had voted… |
| sec-varc-mock-05 | `va5-s11` | “A Pyrrhic victory” is one that: | The company won the contract, but its bid was so far below cost that the litigation… |
| sec-varc-mock-05 | `va5-s15` | Her argument ___ on the assumption that the data are complete. | The report’s conclusion ______: it holds only if the data are complete, and the… |
| sec-varc-mock-06 | `va6-s01` | Choose the word closest in meaning to OBFUSCATE: | Asked to describe the funding formula, the official gave an answer so ______ that… |
| sec-varc-mock-06 | `va6-s02` | Choose the word closest in meaning to INEXORABLE: | The committee’s ruling was ______: once it had been issued, no appeal and no… |
| sec-varc-mock-06 | `va6-s04` | A SOPORIFIC speech is one that is: | The lecture was ______ rather than instructive: the slides were well made, the… |
| sec-varc-mock-06 | `va6-s05` | In “a nugatory objection”, the objection is: | The objection was not merely weak but ______: it turned on a document the… |
| sec-varc-mock-06 | `va6-s07` | The word ASSIDUOUS most nearly means: | Her research was ______ rather than brilliant: nothing in it was original, and yet… |
| sec-varc-mock-06 | `va6-s08` | “To bite the bullet” means to: | The ministry had spent two years denying that the levy would rise. When the… |
| sec-varc-mock-06 | `va6-s09` | In “the proposal was dead in the water”, it: | By the time the third review reported, the proposal was ______: two ministries had… |
| sec-varc-mock-06 | `va6-s11` | “To give someone a wide berth” means to: | The new auditor was competent, but the partners gave her a ______ for the first… |
| sec-varc-mock-06 | `va6-s21` | A hospital’s infection rate fell after it introduced a hand-washing campaign. It… | A hospital’s infection rate fell sharply in the year after it introduced a… |
| sec-varc-mock-06 | `va6-s22` | The argument: “We should not teach grammar because students who never learned it… | “We should stop teaching grammar. Students who were never taught it write just as… |

Each replacement keeps its original id, so slot count, ordering and marking are
unchanged and no result already recorded against these papers moves. The prompts and
explanations are new writing; the explanations of the rewritten items were extended,
not replaced.
