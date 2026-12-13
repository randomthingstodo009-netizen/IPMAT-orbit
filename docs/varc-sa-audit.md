# VARC short answers — audit against the IIM Indore papers

The typed questions in the fourteen VARC sectionals are para-jumbles: 70 of
them, five per paper. They were audited against the real Indore papers in
`src/mock-data.js` and measured with `tools/varc_sa_audit.js`, which takes every
one of its thresholds from those papers at run time rather than from a number
written into the tool.

The finding is not that the items were badly written. It is that all 70 asked
for something the Indore paper does not ask for, in six separate ways, and that
none of the five structural probes in the repository could see any of them.

## What was wrong

| Measure | Real Indore 2024–26 | These 70, before | What was done |
|---|---|---|---|
| Sentence count | **4 ×11, 5 ×4** (nothing longer) | 4 ×17, 5 ×16, **6 ×37** | All 37 six-sentence stacks merged to four or five |
| Sentence length | median 143, p75 180, min 63 | median 101, p75 118, min 42 | Now median 138, p75 162, min 88 |
| Item length | median 106 words | median 95 words | Now median 106 words |
| Answer format | **digit string** (`32415`) | **letter string** (`EDABC`, `AFCBED`) | All 70 renumbered and re-keyed as digits |
| Explanation depth | floor 242, median 278 | floor 421, median 662 | Now floor 325, median 399 — rewritten to walk the order by number, not to pad |
| Shortcut line | 100% of items | 14% (10 of 70) | Now 100% |

Two of these were not merely untidy. The **answer format** difference is the one
a candidate would hit first: the paper numbers its sentences and takes the digits
of that numbering, and these items lettered them and asked for letters. And the
**explanations narrated the stack by letter in an order that was not the key** —
`vx2-j1` answered `EDABC` while its solution argued `A, then B, then C, then D,
then E`. The key was right and the explanation taught a different answer; a
candidate who read the solution and then typed what it described was marked wrong.

## Why the bar is 2024–26 rather than the whole bank

The Indore jumbles doubled in length after 2023. Measured per paper, the median
sentence runs 93–111 characters in 2019–23 and 130–168 in 2024–26, and the item
grows from about 70 words to about 106. A bar pooled across both eras sets a
target the paper has already left behind, so the gate compares against the three
most recent papers and reports the pooled figures beside it.

| Corpus | Jumbles | Sentence median | Words / item |
|---|---|---|---|
| Indore 2019–23 | 19 | 99 | 72 |
| Indore 2024–26 (the bar) | 15 | 143 | 106 |
| These 70, before | 70 | 101 | 95 |
| These 70, after | 70 | 138 | 106 |
| 2025–26 sectionals (the shelf standard) | 10 | 133 | 121 |

## What the gate now checks

`tools/varc_sa_audit.js`, twelve checks over the fourteen papers. Each threshold
is computed from the real jumbles of 2024–26:

1. every item numbers its sentences and answers in digits;
2. no stack is deeper than the recent papers go;
3. no stack is shallower than the recent papers go;
4. the median sentence reaches the recent median;
5. as many items carry a long sentence as in the recent papers, because the
   spread between a short pinning sentence and a long developing one is what
   makes the order derivable rather than guessable;
6. items still carry that short pinning sentence;
7. item length in words reaches the recent papers;
8. no sentence is shorter than the shortest the recent papers print;
9. every explanation reaches the recent floor;
10. the shortcut line is at least as common as in the recent papers;
11. every key is a permutation of its own stack, in the stack's own labels;
12. no explanation states an order other than the key.

Mutation-tested both ways: against the pre-audit content the gate fails 6 of 12
checks and passes 12 of 12 after. A gate that caused itself to pass would have
shown the same result on both.

## How the items were rebuilt


Every item was rewritten from the paper outward, not patched:
sentences were written in **reading order** in a spec file, the printed scramble
and the digit key were derived from that order by `tools/apply_sa_rewrite.js`, and
the explanation was renumbered from reading order to printed order by the same
tool — so a solution can no longer describe a sentence that is not where it says
it is. The tool refuses to write anything unless the key is a genuine permutation,
no trap equals the key, and every sentence is at least as long as the shortest
the real bank prints.

The difficulty comes from the same places the paper uses: a mandatory pair held
together by a definite article, a connective that constrains its predecessor, and
a closing sentence that cannot be moved because its subject would have nothing to
refer to. No item was made harder by adding a rarer word or another clause.

## The sectionals were marking these as quant short answers


A digit-keyed item with `qtype: 'sa'` renders as a number pad asking for
"a number", because that is what every quant short answer is. Once these items
answer in digits they have to declare `pj`, which is what the real bank uses and
what the renderer's jumble path keys off: a text field capped at one digit per
sentence, the pad below it, and the paper's own instruction. All 70 were changed,
and the four probes that assumed a lettered key were corrected to the form the
paper actually prints.

## Where the numbers come from

`node tools/varc_sa_audit.js` — the gate. `node tools/varc_sa_audit.js --table` —
the per-paper table. `node tools/apply_sa_rewrite.js <spec>` — the rewriting tool,
kept in the repository because the next round of items should be built the same
way rather than typed by hand.

Nothing in this note is a claim about difficulty. Difficulty is not measurable
here, and a jumble that matches the paper's form can still be an easy question.
What is measurable is that no item now asks for a form, a depth, a register or an
explanation that the Indore paper does not ask for.
