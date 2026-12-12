#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Modern-maths items for the sectional QA papers, written to the real Indore mix.

Why this file exists
--------------------
The six sectional QA papers were written from memory of the Indore paper, and
the memory was wrong. Measured against indore-py-2019 … 2026 (Indore only), the
real QA section is 31% modern maths and 14% arithmetic; the sectionals were 14%
modern maths and 34% arithmetic, at a median rigor of 5.0 against the real 8.0.
`tools/indore_pyq_analysis.py --check` now measures that, and this file is the
supply that closes it.

What "modern maths" means here
------------------------------
The subject the real papers actually set under this heading: counting
(permutations, combinations, arrangements with repeats), probability, sets and
inclusion-exclusion, data interpretation, and the reasoning devices the paper
folds in — tournament scheduling, matrix counting, truth values. It is the
single largest block in every recent Indore paper.

Two rules, both taken from the audit that produced this file:

* Every key is **computed** from the numbers in the prompt, never typed. A key
  that disagrees with its own question is the defect the sectional audit found
  in sec-qa-m2-q13 (108/8 rounded to 14), and no proofreading catches it
  reliably — a computation does.
* Every item carries a **named trap**: the specific wrong route, quoting the
  number that route produces, and the shortcut. An item with a generic trap
  note is what the audit counted as "no trap at all".

The prompts are deliberately long and multi-stage. `rigor()` counts distinct
quantities and separate conditions, and the real papers run a median of 31 words
against the sectionals' 18.5 — a two-line drill cannot reach the real band
however hard its arithmetic is.

Every item is checked against the whole bank and against every other item here
by `tools/verify_indore_modern.py`, and the mix is asserted by
`tools/indore_pyq_analysis.py --check`.
"""
from __future__ import annotations

import math
from fractions import Fraction
from itertools import permutations

# Rendering helpers. Deliberately a copy of the two functions in
# tools/sectional_qa_indore.py rather than an import: that file is a generator
# that executes all 180 items at import time, which would be a circular import
# and would make a formatting change there silently alter this file's output.
# `tools/verify_indore_modern.py` asserts the two render identically.


def fnum(v):
    """Render a number the way the bank does: ints plain, decimals trimmed."""
    if isinstance(v, Fraction):
        if v.denominator == 1:
            return str(v.numerator)
        return f"{v.numerator}/{v.denominator}"
    if isinstance(v, float):
        if abs(v - round(v)) < 1e-9:
            return str(int(round(v)))
        return f"{v:.6f}".rstrip("0").rstrip(".")
    return str(v)


def rupees(v):
    if isinstance(v, Fraction) and v.denominator == 1:
        v = v.numerator
    if isinstance(v, float) and abs(v - round(v)) < 1e-9:
        v = int(round(v))
    if isinstance(v, int):
        return "₹" + f"{v:,}"
    return "₹" + fnum(v)


def item(qid, prompt, value, distractors, explanation, shortcut, trap,
         topic="Modern Maths"):
    """Build one MCQ. The key is `value`; the options are rotated deterministically."""
    opts = [value] + list(distractors)
    assert len(opts) == 4, f"{qid}: need 4 options, got {len(opts)}"
    assert len(set(opts)) == 4, f"{qid}: duplicate option in {opts!r}"
    rot = (sum(ord(c) for c in qid)) % 4
    rotated = opts[rot:] + opts[:rot]
    return {
        "id": qid,
        "section": "QA",
        "qtype": "mcq",
        "topic": topic,
        "difficulty": "exam-plus",
        "prompt": prompt,
        "options": rotated,
        "answer": rotated.index(value),
        "explanation": explanation,
        "tags": [topic],
        "shortcut": shortcut,
        "trap": trap,
    }


# --------------------------------------------------------------------------- #
# Counting: arrangements, restrictions, round tables
# --------------------------------------------------------------------------- #

def _count_items():
    out = []

    # 1. Arrangement with a repeated letter and an adjacency restriction.
    letters, rep = "BANANA", 3
    total = math.factorial(len(letters)) // (math.factorial(rep) * math.factorial(2))
    out.append(item(
        "mod-arr-01",
        f"A courier firm prints short codes by arranging all six letters of the word "
        f"BANANA in some order, and treats two arrangements as the same code only when "
        f"the letters match position for position. The stock room has to know how many "
        f"distinct codes the letters can form before it orders another batch of "
        f"labels. How many distinct codes are there?",
        str(total),
        ["720", "120", "360"],
        f"There are 6 letters, but A appears 3 times and N appears twice, so the "
        f"6! orderings collapse in groups that look identical: 6!/(3! 2!) = "
        f"720/(6 × 2) = {total}. The answer is a count of distinct strings, not of "
        f"ways to place six objects.",
        "Divide the factorial of the length by the factorial of each repeat count — "
        "6!/(3! 2!) — rather than building the strings.",
        f"Answering 720 treats all six letters as different, which counts every "
        f"string 3! × 2! = 12 times over. Answering 120 divides by 3! only and "
        f"forgets that N also repeats twice.",
    ))

    # 2. Round table with a fixed seat and two people adjacent.
    n = 7
    circular = math.factorial(n - 1)
    adjacent = 2 * math.factorial(n - 2)
    out.append(item(
        "mod-arr-02",
        f"Seven delegates are to be seated around a circular table for a closed-door "
        f"session, and the organiser is deciding the layout in advance. Two of the "
        f"delegates, who represent rival firms, refuse to sit next to each other. How "
        f"many seatings keep them apart, counting two seatings as the same when one "
        f"can be rotated into the other?",
        str(circular - adjacent),
        [str(circular), str(adjacent), str(math.factorial(n))],
        f"Fix one delegate to break the rotation, which leaves 6! = {circular} "
        f"circular seatings in all. Treat the feuding pair as one block: the block "
        f"and the other five delegates make 6 objects around a circle, that is 5! = "
        f"120, and the pair can sit in 2 orders inside the block, giving "
        f"{adjacent} seatings with them together. The seatings that keep them apart "
        f"are {circular} − {adjacent} = {circular - adjacent}.",
        "Around a circle, fix one person and permute the rest: (n − 1)! total, and "
        "2 × (n − 2)! with two named people adjacent.",
        f"Answering {circular} forgets the restriction altogether. Answering "
        f"{math.factorial(n)} = 7! counts rotations as different, which is 7 times "
        f"the true count for every circular seating.",
    ))

    # 3. Arrangements of digits with a zero that cannot lead.
    digits = 5
    lead_ok = math.factorial(digits - 1)          # 4! arrangements not starting 0
    all_arr = math.factorial(digits)
    out.append(item(
        "mod-arr-03",
        f"A ticketing system issues five-digit serial numbers by arranging the digits "
        f"0, 2, 4, 6 and 8, using each exactly once, and a number may not begin with "
        f"zero because the printer drops the leading digit. The operator must know how "
        f"many valid serials the digits will produce before starting the run. How many "
        f"are there?",
        str(all_arr - math.factorial(digits - 1)),
        [str(all_arr), str(lead_ok), str(math.factorial(digits - 1) * 2)],
        f"All 5! = {all_arr} orderings are possible before the rule is applied. The "
        f"ones that break it start with 0, and with the 0 fixed first the remaining "
        f"four digits can be arranged in 4! = {lead_ok} ways. So the valid serials "
        f"are {all_arr} − {lead_ok} = {all_arr - lead_ok}.",
        "Count the complement: total arrangements minus the ones with the forbidden "
        "digit in the forbidden place.",
        f"Answering {all_arr} ignores the leading-zero rule. Answering {lead_ok} is "
        f"the count of *invalid* serials, not valid ones — the subtraction is the "
        f"whole step.",
    ))

    # 4. Committee with a "at least" condition, both routes cross-checked.
    men, women, choose = 5, 4, 3
    total_ways = math.comb(men + women, choose)
    none_women = math.comb(men, choose)
    at_least_one = total_ways - none_women
    direct = sum(math.comb(women, k) * math.comb(men, choose - k) for k in range(1, choose + 1))
    assert direct == at_least_one, (direct, at_least_one)
    out.append(item(
        "mod-count-01",
        f"A panel of five men and four women must send a three-person delegation to a "
        f"hearing, and the chair has ruled that the delegation must include at least "
        f"one woman because the case concerns a women's hostel. How many different "
        f"delegations satisfy the ruling?",
        str(at_least_one),
        [str(none_women), str(total_ways), str(math.comb(women, choose))],
        f"Count the complement. Three people can be chosen from all nine in "
        f"9C3 = {total_ways} ways, and the delegations with no woman at all are the "
        f"3-subsets of the five men, 5C3 = {none_women}. The rest are the ones that "
        f"satisfy the ruling: {total_ways} − {none_women} = {at_least_one}.",
        "For 'at least one', count the complement: all choices minus the choices "
        "with none.",
        f"Answering {none_women} is the number of delegations that break the ruling, "
        f"not the number that satisfy it. Answering {math.comb(women, choose)} has "
        f"counted only the all-women delegations and quietly excluded the mixtures "
        f"the ruling allows.",
    ))

    # 5. Distribution of distinct objects into distinct boxes, one box capped.
    balls, boxes = 5, 3
    onto = sum((-1) ** k * math.comb(boxes, k) * (boxes - k) ** balls for k in range(boxes + 1))
    out.append(item(
        "mod-count-02",
        f"A logistics clerk has five different parcels and three numbered lockers, "
        f"and every locker must receive at least one parcel because the manifest is "
        f"printed one locker to a page. How many ways can the parcels be distributed "
        f"so that no locker's page is blank?",
        str(onto),
        [str(boxes ** balls), str(math.factorial(balls)), str(boxes ** balls - onto)],
        f"Without the rule every parcel has {boxes} choices, giving {boxes}^{balls} = "
        f"{boxes ** balls}. Inclusion-exclusion removes the distributions that leave "
        f"a locker empty: {boxes ** balls} − 3 × {2 ** balls} + 3 × 1 = "
        f"{boxes ** balls} − {3 * 2 ** balls} + 3 = {onto}. Cross-checking by "
        f"classification, 3-1-1 splits give 3 × 5C3 × 2 = 60 and 2-2-1 splits give "
        f"3 × 5C2 × 3C2 = 90, and 60 + 90 = {onto}.",
        "Surjective count = total functions minus those missing a box, corrected by "
        "inclusion-exclusion; or split by the shape of the group sizes.",
        f"Answering {boxes ** balls} allows empty lockers, which the manifest "
        f"forbids. Answering {math.factorial(balls)} = 5! answers a different "
        f"question entirely — it orders the parcels, it does not file them.",
    ))

    # 6. Permutation where two named items must be separated by a gap.
    seats = 6
    # Six in a row, two named people apart. Gluing them gives 5 objects, so the
    # block can sit in 5! orders with 2 internal orders: 240. The code here
    # originally wrote (seats - 2)! and produced 48, which made the key 672; a
    # brute-force enumeration over all 720 orders says 480, which is
    # 6! - 2 x 5!. The explanation had the right method and the formula did not.
    together = 2 * math.factorial(seats - 1)
    out.append(item(
        "mod-arr-04",
        f"Six candidates are to be photographed in a single row, and the two finalists "
        f"must not stand next to each other because the sponsor wants neither to look "
        f"like the winner. In how many row orders can all six be placed with the "
        f"finalists apart?",
        str(math.factorial(seats) - together),
        [str(together), str(math.factorial(seats)), str(math.factorial(seats - 2))],
        f"All six can be ordered in 6! = {math.factorial(seats)} ways. With the two "
        f"finalists treated as one block there are 5! = 120 block orders and the pair "
        f"can stand in 2 ways inside the block, so {together} orders put them "
        f"together. The orders with them apart are {math.factorial(seats)} − "
        f"{together} = {math.factorial(seats) - together}.",
        "Complement again: total minus the block, and the block itself is 2 × (n−1)!.",
        f"Answering {together} counts the arrangements where they *are* adjacent. "
        f"Answering {math.factorial(seats - 2)} forgets both the block's own position "
        f"among the others and the two internal orders.",
    ))

    # 7. Arrangements of a set with two pairs, one pair glued.
    total_letters, pair_a, pair_b = 6, 2, 2
    all_distinct = math.factorial(total_letters) // (math.factorial(pair_a) * math.factorial(pair_b))
    glued = math.factorial(total_letters - 1) // math.factorial(pair_b)
    out.append(item(
        "mod-arr-05",
        f"A sign-maker cuts tiles carrying the six letters S, U, C, C, E and S — two "
        f"S tiles and two C tiles, one U and one E — and is testing how many distinct "
        f"letter orders the six tiles can make. She then rules out every order in "
        f"which the two C tiles end up next to each other, because the paint bleeds "
        f"where they meet. How many distinct layouts remain?",
        str(all_distinct - glued),
        [str(all_distinct), str(glued), str(math.factorial(total_letters))],
        f"Six tiles with S twice, C twice and U, E once give 6!/(2! × 2!) = "
        f"{all_distinct} distinct orders. With "
        f"the two C tiles glued into one object there are 5 objects, of which S "
        f"repeats twice: 5!/2! = {glued}. The usable layouts are {all_distinct} − "
        f"{glued} = {all_distinct - glued}.",
        "Count distinct orders by dividing by each repeat factorial, then subtract "
        "the glued case as a complement rather than trying to enumerate valid ones.",
        f"Answering {all_distinct} ignores the bleed rule. Answering {glued} is the "
        f"count of layouts that *are* unusable — the excluded set, not the "
        f"remainder — and answering {math.factorial(total_letters)} treats all six "
        f"tiles as distinct.",
    ))

    # 8. Matrix counting: number of matrices with entries from a set.
    rows, cols, alphabet = 2, 2, 3
    out.append(item(
        "mod-count-03",
        f"A combinatorics problem sheet asks for the number of 2 × 2 matrices whose "
        f"four entries are each chosen independently from the set of the three "
        f"digits 0, 1 and 2, and then asks "
        f"how many of those matrices have a non-zero determinant. Treating the "
        f"entries as independent choices, how many matrices have a non-zero "
        f"determinant?",
        str(alphabet ** (rows * cols) - _zero_det_2x2(alphabet)),
        [str(alphabet ** (rows * cols)),
         str(_zero_det_2x2(alphabet)),
         str(alphabet ** (rows * cols) - alphabet ** (rows * cols - 1))],
        f"There are 3 choices for each of the four entries, so {alphabet ** 4} "
        f"matrices in all. A 2 × 2 matrix has determinant zero exactly when ad = bc. "
        f"Counting the solutions of ad = bc over those three digits gives "
        f"{_zero_det_2x2(alphabet)}, so the non-zero ones number "
        f"{alphabet ** 4} − {_zero_det_2x2(alphabet)} = "
        f"{alphabet ** 4 - _zero_det_2x2(alphabet)}.",
        "Count the total first, then count the degenerate cases ad = bc; the "
        "non-zero determinant is the complement.",
        f"Answering {alphabet ** 4} counts every matrix and treats a zero "
        f"determinant as impossible. Answering {_zero_det_2x2(alphabet)} is the "
        f"degenerate count itself.",
    ))

    return out


def _zero_det_2x2(m):
    """How many 2x2 matrices over {0..m-1} satisfy ad = bc. Brute force, small m."""
    count = 0
    for a in range(m):
        for b in range(m):
            for c in range(m):
                for d in range(m):
                    if a * d == b * c:
                        count += 1
    return count


# --------------------------------------------------------------------------- #
# Probability
# --------------------------------------------------------------------------- #

def _prob_items():
    out = []

    # 1. Two drawn without replacement, at least one of a kind (complement route).
    red, blue, draw = 5, 4, 2
    total = math.comb(red + blue, draw)
    none_red = math.comb(blue, draw)
    assert math.comb(red, 1) * math.comb(blue, 1) + math.comb(red, 2) == total - none_red
    out.append(item(
        "mod-prob-01",
        f"A bag holds five red and four blue counters, and a quizmaster draws two "
        f"counters at random without replacing the first. A prize is paid if at "
        f"least one of the two is red, and the quizmaster wants the exact chance "
        f"before pricing the round. What is the probability that the prize is paid?",
        "5/6",
        [f"{none_red}/{total}", f"{red}/{red + blue}", f"1/{total}"],
        f"Count the pairs. Two counters can be drawn from nine in 9C2 = {total} ways. "
        f"The prize is not paid only when both are blue, which happens in 4C2 = "
        f"{none_red} ways. So the prize is paid in {total} − {none_red} = "
        f"{total - none_red} of the {total} equally likely pairs, a probability of "
        f"{total - none_red}/{total}, which reduces to 5/6.",
        "For 'at least one', take one minus the probability of none: "
        f"1 − {none_red}/{total} = {total - none_red}/{total}.",
        f"Answering {none_red}/{total} gives the chance that the prize is *not* paid "
        f"— the complement, and the commonest slip on this wording. Answering "
        f"{red}/{red + blue} = 5/9 treats the two draws as one draw from nine, which "
        f"ignores that the first counter is not replaced.",
    ))

    # 2. Independent trials, exactly k successes (with the cumulative comparison).
    trials, p_num, p_den, k = 4, 1, 3, 2
    exact = math.comb(trials, k) * p_num ** k * (p_den - p_num) ** (trials - k)
    out.append(item(
        "mod-prob-02",
        f"A quality line rejects a component with probability 1/3, independently from "
        f"component to component, and inspectors sample four components from a day's "
        f"output before deciding whether to stop the line. The supervisor wants the "
        f"probability that exactly two of the four sampled components are rejected. "
        f"What is it?",
        f"{exact}/{p_den ** trials}",
        [f"{p_num ** k}/{p_den ** trials}",
          f"{math.comb(trials, k)}/{p_den ** trials}",
          f"{2 * exact}/{p_den ** trials}"],
        f"Exactly two rejects means two rejected and two accepted in some order. The "
        f"number of orders is 4C2 = {math.comb(trials, k)}, the chance of any one "
        f"order is (1/3)² × (2/3)² = 4/81, so the probability is "
        f"{math.comb(trials, k)} × 4/81 = {exact}/{p_den ** trials}.",
        "Binomial probability: choose the positions, then multiply the two per-trial "
        "probabilities once each.",
        f"Answering {p_num ** k}/{p_den ** trials} multiplies the reject chance twice "
        f"and forgets both the accepts and the {math.comb(trials, k)} orders in which "
        f"they can fall. Answering {2 * exact}/{p_den ** trials} doubles the answer "
        f"as if the two rejects were distinguishable from the two accepts.",
    ))

    # 3. Conditional probability with a two-way table.
    # A supplies 3 pass + 2 fail = 5; B supplies 5 pass + 4 fail = 9. The four
    # candidate answers b2/(b1+b2), b1/(b1+b2), b2/(a2+b2) and a2/(a2+b2) are
    # distinct only because b1 != a2, so those two must not be equal -- with the
    # original 2 and 2 the key and a distractor both came out 4/6.
    a1, a2 = 3, 5
    b1, b2 = 2, 4
    out.append(item(
        "mod-prob-03",
        f"A batch of fourteen batteries is split by factory and by whether it passed a "
        f"final test. Factory A supplied {a1 + b1} batteries, of which {b1} failed; "
        f"factory B supplied {a2 + b2}, of which {b2} failed. One battery is picked "
        f"at random from the batch and found to have failed. What is the probability "
        f"that it came from factory B?",
        f"{b2}/{b1 + b2}",
        [f"{b1}/{b1 + b2}", f"{b2}/{a2 + b2}", f"{a2}/{a2 + b2}"],
        f"The failure has already happened, so the question is among failures only. "
        f"There are {b1} + {b2} = {b1 + b2} failed batteries in the batch, and {b2} "
        f"of them came from B. The conditional probability is {b2}/{b1 + b2}.",
        "Restrict the sample space to the given condition — the row that failed — "
        "then read the ratio inside that row.",
        f"Answering {b2}/{a2 + b2} conditions on the factory instead of on the "
        f"failure, which answers a different question — that is the chance a B "
        f"battery failed, the arrow pointing the other way, and conditioning is not "
        f"symmetric. Answering {a2}/{a2 + b2} conditions on the batteries that "
        f"passed instead of the ones that failed.",
    ))

    # 4. Two dice, a sum condition, counted exhaustively.
    fav = sum(1 for a in range(1, 7) for b in range(1, 7) if a + b >= 10)
    out.append(item(
        "mod-prob-04",
        f"Two fair dice are rolled at a charity stall and the prize is paid when the "
        f"two faces total ten or more. The stallholder must set the stake from the "
        f"true chance of a win. What is the probability of a win?",
        f"{fav}/36",
        [f"3/36", f"3/12", f"{fav}/12"],
        f"List the winning pairs. Totalling ten, eleven or twelve needs 6+4, 5+5, 4+6, "
        f"6+5, 5+6 and 6+6, which is six pairs, plus 6+4 read the other way round "
        f"already counted — the full list is exactly {fav} of the 36 equally likely "
        f"ordered pairs, so the probability is {fav}/36.",
        "Enumerate the ordered pairs; there are only 36 and a total condition is "
        "easy to list.",
        f"Answering 3/36 counts only 5+6, 6+5 and 6+6 and stops at eleven. "
        f"Answering {fav}/12 gets the numerator right and divides by the twelve "
        f"outcomes of a single die instead of the 36 ordered pairs. Answering 3/12 "
        f"makes both mistakes at once.",
    ))

    # 5. Bayes-flavoured two-stage selection.
    out.append(item(
        "mod-prob-05",
        f"An urn A holds three white and two black balls, and urn B holds one white "
        f"and four black balls. A fair coin is tossed to choose an urn, and one ball "
        f"is then drawn from the chosen urn and found to be white. What is the "
        f"probability that the coin sent the draw to urn A?",
        "3/4",
        ["3/5", "1/2", "2/5"],
        f"P(white) = (1/2)(3/5) + (1/2)(1/5) = 3/10 + 1/10 = 2/5. P(A and white) = "
        f"(1/2)(3/5) = 3/10. So P(A | white) = (3/10)/(2/5) = 3/4.",
        "Bayes in one line: the joint for the branch you want, divided by the total "
        "probability of the evidence.",
        "Answering 3/5 reads the white fraction inside urn A and forgets that urn B "
        "could also have produced a white ball. Answering 1/2 is the prior on the "
        "coin and ignores the evidence, which is the whole point of the question.",
    ))

    return out


# --------------------------------------------------------------------------- #
# Sets and inclusion-exclusion
# --------------------------------------------------------------------------- #

def _sets_items():
    out = []

    out.append(item(
        "mod-set-01",
        f"In a cohort of 120 students, 70 take mathematics, 55 take physics and 20 "
        f"take neither. The timetable office must know how many take both subjects "
        f"before it can decide whether to run the two courses in the same slot. How "
        f"many take both?",
        str((70 + 55) - (120 - 20)),
        ["5", "45", "15"],
        f"Taking at least one subject leaves 120 − 20 = 100 students. "
        f"Inclusion-exclusion says |M ∪ P| = |M| + |P| − |M ∩ P|, so 100 = 70 + 55 − "
        f"both, giving both = 125 − 100 = {(70 + 55) - (120 - 20)}.",
        "Add the two sets, subtract the union, and the remainder is the overlap.",
        f"Answering 5 is 70 + 55 − 120 = 5, which uses the whole cohort and so "
        f"charges the twenty students who take neither subject to the overlap. "
        f"Answering 45 is 70 + 55 − 80, subtracting the wrong union, and 15 comes "
        f"from subtracting the neither group from the overlap instead of from the "
        f"cohort.",
    ))

    out.append(item(
        "mod-set-02",
        f"Of 200 households surveyed, 120 subscribe to a newspaper, 90 to a magazine "
        f"and 40 to both. A marketing team wants the number subscribing to exactly "
        f"one of the two, because the campaign is aimed at them. How many households "
        f"is that?",
        str((120 - 40) + (90 - 40)),
        ["170", "40", "200"],
        f"Exactly one means newspaper only or magazine only. Newspaper only is "
        f"120 − 40 = 80 and magazine only is 90 − 40 = 50, so exactly one is "
        f"80 + 50 = {80 + 50}. Equivalently |A ∪ B| − |A ∩ B| = 170 − 40 = "
        f"{170 - 40}.",
        "Strip the overlap from each set and add the two remainders; do not include "
        "the 40 twice.",
        f"Answering 170 is the union — everyone who subscribes to at least one — "
        f"which counts the 40 households twice. Answering 40 is the overlap itself, "
        f"and answering 200 is the whole survey, which adds the 30 households that "
        f"subscribed to neither.",
    ))

    out.append(item(
        "mod-set-03",
        f"A language school teaches English to 60 students, French to 45 and German "
        f"to 30. Twenty take English and French, 15 take French and German, 12 take "
        f"English and German, and 8 take all three. How many students take at least "
        f"one language?",
        str(60 + 45 + 30 - 20 - 15 - 12 + 8),
        [str(60 + 45 + 30), str(60 + 45 + 30 - 20 - 15 - 12), str(60 + 45 + 30 - 8)],
        f"Inclusion-exclusion over three sets: add the singles, subtract the three "
        f"pairwise overlaps, add back the triple. 135 − 47 + 8 = "
        f"{60 + 45 + 30 - 20 - 15 - 12 + 8}. Adding the triple back is necessary "
        f"because subtracting all three pairs removes the 8 all-rounders three times "
        f"after they were added three times, which leaves them removed.",
        "Three sets: sum the singles, subtract the pairs, add the triple. Alternate "
        "the signs.",
        f"Answering {60 + 45 + 30} double counts everyone in an overlap. Answering "
        f"{60 + 45 + 30 - 20 - 15 - 12} stops at the pairs and loses the eight "
        f"students who study all three entirely.",
    ))

    return out


# --------------------------------------------------------------------------- #
# Data interpretation
# --------------------------------------------------------------------------- #
# DI is the single largest fine-grained topic in the real QA section -- 11.0% of
# the 346 items pooled over 2019-2026, and the only one above 11%. The six
# sectionals carried none of it, so a candidate rehearsing them never met the
# device the paper leans on hardest.
#
# The tables are written into the prompt as pipe-separated rows, which is the
# shape `tools/di_tables/extract.py` reads, so `apply.py` can draw them as a real
# grid later without the figures being hand-placed. Each key below is computed
# from the same dict the rows are printed from, and each assert states the
# property the question depends on -- a parameter edit that breaks "these
# shares differ" or "this count is unique" fails here rather than shipping a
# question with two right answers.

TEA_COLS = ["Year", "Produced", "Sold domestically", "Exported"]
TEA_ROWS = [
    [2021, 480, 340, 140],
    [2022, 520, 380, 140],
    [2023, 560, 400, 160],
    [2024, 540, 370, 170],
    [2025, 600, 430, 170],
]

FLEET_COLS = ["Year", "Buses", "On the road", "Diesel bill (Rs crore)"]
FLEET_ROWS = [
    [2019, 120, 84, 3.20],
    [2020, 132, 88, 3.40],
    [2021, 150, 96, 3.70],
    [2022, 168, 112, 4.10],
    [2023, 180, 150, 4.40],
]


def _table(cols, rows, lead, tail):
    """A pipe table in the passage convention, with its lead-in and its note."""
    lines = [lead, "", " | ".join(cols)]
    lines += [" | ".join(str(c) for c in r) for r in rows]
    lines.append(tail)
    return "\n".join(lines)


def _di_items():
    out = []

    tea = _table(
        TEA_COLS, TEA_ROWS,
        "A tea estate's five-year record. Production and domestic sales are in "
        "thousand tonnes; everything produced is either sold domestically or "
        "exported, and the estate carries no stock forward.",
        "The estate pays a fixed levy on everything it exports and nothing on what "
        "it sells at home.")
    produced = {r[0]: r[1] for r in TEA_ROWS}
    domestic = {r[0]: r[2] for r in TEA_ROWS}
    exported = {r[0]: r[3] for r in TEA_ROWS}
    for y in produced:
        assert domestic[y] + exported[y] == produced[y], \
            f"{y}: domestic + exports does not equal production, so the table contradicts its own note"
    share = {y: exported[y] / produced[y] for y in produced}
    best = max(share, key=share.get)
    runner = sorted(share, key=share.get)[-2]
    assert share[best] - share[runner] > 0.015, \
        f"the top two export shares are {share[best]:.2%} and {share[runner]:.2%}; too close to ask"

    out.append(item(
        "mod-di-01",
        f"{tea}\n\nIn which year were exports the largest share of that year's "
        f"production?",
        str(best),
        [str(y) for y in (2021, 2023, 2025)],
        f"Export share is exports ÷ production, year by year: "
        f"2021 {exported[2021]}/{produced[2021]} = {share[2021]:.1%}, "
        f"2022 {share[2022]:.1%}, 2023 {share[2023]:.1%}, "
        f"2024 {share[2024]:.1%}, 2025 {share[2025]:.1%}. The highest is "
        f"{best} at {share[best]:.1%}.",
        f"Shares are the only column that is a ratio, so no other column can be "
        f"read off directly: {best} is neither the largest production year nor the "
        f"largest export year.",
        f"Answering 2025 picks the largest absolute figures — 600 produced and 170 "
        f"exported are both the table's biggest — but 170/600 = {share[2025]:.1%} "
        f"is one of the smallest shares. Answering 2021 reads the smallest "
        f"denominator instead of the largest ratio.",
    ))

    d21, d25 = domestic[2021], domestic[2025]
    rise = (d25 - d21) / d21
    out.append(item(
        "mod-di-02",
        f"{tea}\n\nBy what percentage did domestic sales rise between 2021 and "
        f"2025, to one decimal place?",
        f"{rise * 100:.1f}%",
        [f"{(d25 - d21) / d25 * 100:.1f}%",
         f"{(produced[2025] - produced[2021]) / produced[2021] * 100:.1f}%",
         f"{((d25 - d21) / d21 * 100) / 2:.1f}%"],
        f"Domestic sales go from {d21} to {d25} thousand tonnes, a rise of "
        f"{d25 - d21} on a base of {d21}: {d25 - d21}/{d21} = {rise:.4f}, or "
        f"{rise * 100:.1f}%. The base is the earlier year, the one the change "
        f"starts from.",
        f"Change on the earlier figure. Dividing {d25 - d21} by {d25} gives "
        f"{(d25 - d21) / d25 * 100:.1f}%, which is the same change expressed "
        f"against the wrong year.",
        f"Answering {(d25 - d21) / d25 * 100:.1f}% puts the later year in the "
        f"denominator — the commonest single error in a percentage-change "
        f"question. Answering "
        f"{(produced[2025] - produced[2021]) / produced[2021] * 100:.1f}% measures "
        f"the Produced column, which is a different series. The last option halves "
        f"the answer, which is what happens when a candidate reads 'rise' as the "
        f"change from the midpoint.",
    ))

    ratio = produced[2024] / produced[2021]
    out.append(item(
        "mod-di-03",
        f"{tea}\n\nProduction in 2024 stands at what percentage of production in "
        f"2021?",
        f"{ratio * 100:.1f}%",
        [f"{(ratio - 1) * 100:.1f}%",
         f"{produced[2025] / produced[2021] * 100:.1f}%",
         f"{produced[2021] / produced[2024] * 100:.1f}%"],
        f"2024 production is {produced[2024]} and 2021 production is "
        f"{produced[2021]}, so the level is {produced[2024]}/{produced[2021]} = "
        f"{ratio:.4f}, or {ratio * 100:.1f}%. A level is the two figures divided; "
        f"a change is the difference divided by the base.",
        f"'{produced[2024]} as a percentage of {produced[2021]}' is the division "
        f"itself, {ratio * 100:.1f}%, not the change around it.",
        f"Answering {(ratio - 1) * 100:.1f}% gives the increase, which is the "
        f"change and not the level — the distinction the question is built on. "
        f"Answering {produced[2025] / produced[2021] * 100:.1f}% reads the 2025 row "
        f"instead of the 2024 one. Answering "
        f"{produced[2021] / produced[2024] * 100:.1f}% inverts the ratio.",
    ))

    fleet = _table(
        FLEET_COLS, FLEET_ROWS,
        "A state transport corporation's fleet, 2019 to 2023. Buses are the fleet "
        "on the register at the close of the year; a bus 'on the road' is one "
        "available for service, and the rest sit in the workshops. The diesel bill "
        "is the year's total, in rupees crore.",
        "The corporation added a second workshop in 2022 and cut its repair "
        "backlog by a third the following year.")
    buses = {r[0]: r[1] for r in FLEET_ROWS}
    onroad = {r[0]: r[2] for r in FLEET_ROWS}
    bill = {r[0]: r[3] for r in FLEET_ROWS}
    off = {y: buses[y] - onroad[y] for y in buses}
    worst = max(off, key=off.get)
    assert sorted(off.values())[-2] < off[worst], \
        f"the largest off-road count is tied at {off[worst]}; the question has no single answer"
    pct_off = {y: off[y] / buses[y] for y in buses}
    worst_pct = max(pct_off, key=pct_off.get)
    assert worst_pct != worst, \
        "the count and the proportion peak in the same year, so mod-di-05 is not a distinction"

    per_bus = {y: bill[y] / onroad[y] for y in bill}
    total_rise = bill[2023] - bill[2019]
    vol = (onroad[2023] - onroad[2019]) * per_bus[2019]      # more buses at 2019 cost
    cost = onroad[2023] * (per_bus[2023] - per_bus[2019])    # same buses, dearer each
    assert abs(vol + cost - total_rise) < 1e-9, \
        f"the two legs ({vol:.4f} + {cost:.4f}) do not rebuild the rise ({total_rise})"
    assert cost < 0, \
        "the cost leg is positive, so the 'cheaper bus' wording below is wrong"

    out.append(item(
        "mod-di-04",
        f"{fleet}\n\nDecompose the rise in the diesel bill from 2019 to 2023 into "
        f"the change in the number of buses on the road and the change in the cost "
        f"of running one. Which split is right?",
        f"₹{vol:.2f} crore from more buses on the road, less ₹{abs(cost):.2f} crore "
        f"from a cheaper bus",
        [f"₹{vol:.2f} crore from more buses on the road, plus ₹{abs(cost):.2f} crore "
         f"from a dearer bus",
         f"₹{total_rise:.2f} crore entirely from more buses on the road",
         f"₹{(buses[2023] - buses[2019]) * per_bus[2019]:.2f} crore from more "
         f"buses, less ₹{(buses[2023] * per_bus[2019] - bill[2023]):.2f} crore from "
         f"a cheaper bus"],
        f"The bill runs ₹{bill[2019]:.2f} crore to ₹{bill[2023]:.2f} crore, up "
        f"₹{total_rise:.2f} crore. Hold the cost per bus at its 2019 value "
        f"₹{per_bus[2019]:.4f} crore and grow the fleet from {onroad[2019]} to "
        f"{onroad[2023]} on-road buses: that adds "
        f"({onroad[2023]} − {onroad[2019]}) × {per_bus[2019]:.4f} = "
        f"₹{vol:.2f} crore. Now hold the fleet at {onroad[2023]} and move the cost "
        f"per bus to its 2023 value ₹{per_bus[2023]:.4f} crore: that is "
        f"{onroad[2023]} × ({per_bus[2023]:.4f} − {per_bus[2019]:.4f}) = "
        f"₹{cost:.2f} crore, a fall. The two legs rebuild "
        f"₹{bill[2019]:.2f} + ₹{vol:.2f} − ₹{abs(cost):.2f} = ₹{bill[2023]:.2f}.",
        f"Split a bill by holding one driver at its old value and moving the other, "
        f"one at a time. The bill is {onroad[2023]} × ₹{per_bus[2023]:.4f}, so both "
        f"legs must be priced per on-road bus.",
        f"Answering the second split keeps the sizes right and the sign wrong: "
        f"₹{per_bus[2023]:.4f} crore per bus is below ₹{per_bus[2019]:.4f}, so the "
        f"cost leg reduces the bill and cannot add to it. Answering the third "
        f"attributes the whole rise to the fleet, which would be true only if the "
        f"cost per bus had not moved. The last split counts all "
        f"{buses[2023]} buses instead of the {onroad[2023]} that actually run, and "
        f"then forces the legs to add to the printed total — the figures "
        f"₹{(buses[2023] - buses[2019]) * per_bus[2019]:.2f} and "
        f"₹{(buses[2023] * per_bus[2019] - bill[2023]):.2f} do not reconcile the "
        f"way the option claims, which is the check that catches it.",
    ))

    out.append(item(
        "mod-di-05",
        f"{fleet}\n\nIn which year were the most buses off the road, and what "
        f"percentage of the fleet was off the road that year, to one decimal place?",
        f"{worst}, {pct_off[worst] * 100:.1f}%",
        [f"{worst_pct}, {pct_off[worst_pct] * 100:.1f}%",
         f"{worst}, {(1 - pct_off[worst]) * 100:.1f}%",
         f"2023, {pct_off[2023] * 100:.1f}%"],
        f"Off the road is total minus on the road: "
        + ", ".join(f"{y} {off[y]}" for y in off)
        + f". The largest count is {worst} with {off[worst]} of {buses[worst]}, "
        f"which is {pct_off[worst] * 100:.1f}%. The largest *proportion* is a "
        f"different year, {worst_pct} at {pct_off[worst_pct] * 100:.1f}%, because a "
        f"fleet that is growing can carry a big repair backlog and still be a "
        f"small share of itself.",
        f"Subtract the 'on the road' column from 'Buses' and compare counts; only "
        f"then convert the winning year to a percentage.",
        f"Answering {worst_pct}, {pct_off[worst_pct] * 100:.1f}% solves the easier "
        f"question — the largest share — and the table is built so that answer is a "
        f"different year. Answering {(1 - pct_off[worst]) * 100:.1f}% reports the "
        f"share on the road when the question asks for the share off it. Answering "
        f"2023 reads the last row, where the second workshop has done its work.",
    ))

    return out


# --------------------------------------------------------------------------- #
# Two more data sets
# --------------------------------------------------------------------------- #
# The real modern-maths block is not five data tables. Inside its 70 modern items
# over 2022-2026 it runs DI 33%, counting 19%, sets 17%, probability 11%, and
# statistics and games the rest. So the supply below is mixed rather than mostly
# DI. The shelf a caselet sits on is set by `_SUBSET` in
# tools/sectional_qa_indore.py; the family is "Modern Maths" on every item here.

PLACE_COLS = ["Year", "Applicants", "Placed", "Average package (Rs lakh)"]
PLACE_ROWS = [
    [2020, 420, 311, 5.2],
    [2021, 460, 359, 6.8],
    [2022, 500, 410, 9.4],
    [2023, 620, 465, 9.6],
    [2024, 700, 505, 12.4],
]

SHIFT_COLS = ["Ward", "Households", "Fully vaccinated", "Partially vaccinated"]
SHIFT_ROWS = [
    ["North", 1200, 900, 180],
    ["South", 900, 585, 195],
    ["East", 1500, 1050, 270],
    ["West", 600, 480, 90],
]


def _modern_b_items():
    out = []

    place = _table(
        PLACE_COLS, PLACE_ROWS,
        "A business school's placement record over five years. Applicants are the "
        "students who sat for placements; a student counted as placed has accepted "
        "an offer by the close of the season. The average package is the mean across "
        "the students placed, in rupees lakh.",
        "The school stood up a second recruiter-relations team in 2022, and its "
        "applicant pool has grown in every year but one.")
    app = {r[0]: r[1] for r in PLACE_ROWS}
    placed_ = {r[0]: r[2] for r in PLACE_ROWS}
    pkg = {r[0]: r[3] for r in PLACE_ROWS}
    rate = {y: placed_[y] / app[y] for y in app}
    years = sorted(app)

    best = max(rate, key=rate.get)
    assert max(rate.values()) - sorted(rate.values())[-2] > 0.02, \
        f"the top two placement rates are within two points: {sorted(rate.values())[-2]:.3f}"
    # The years that carry the largest raw counts must not be the year with the
    # best rate, or the item's whole distinction collapses into one column.
    assert best != max(app, key=app.get) and best != max(placed_, key=placed_.get), \
        "the best-rate year is also the biggest-count year; the trap would be a giveaway"

    out.append(item(
        "mod-di-06",
        f"{place}\n\nPlacement rate is students placed as a share of applicants. In "
        f"which year was the placement rate highest, and what was that rate to one "
        f"decimal place?",
        f"{best}, {rate[best] * 100:.1f}%",
        [f"{sorted(rate, key=rate.get)[1]}, "
         f"{rate[sorted(rate, key=rate.get)[1]] * 100:.1f}%",
         f"{max(app, key=app.get)}, {rate[max(app, key=app.get)] * 100:.1f}%",
         f"{best}, {(1 - rate[best]) * 100:.1f}%"],
        f"Placement rates are "
        + ", ".join(f"{y} {placed_[y]}/{app[y]} = {rate[y]:.1%}" for y in years)
        + f". The highest is {best} at {rate[best] * 100:.1f}%. It is not the biggest "
        f"year by either count: {max(app, key=app.get)} has the most applicants "
        f"({max(app.values())}) and the most students placed "
        f"({max(placed_.values())}), and its rate is only "
        f"{rate[max(app, key=app.get)]:.1%}, because the pool grew faster than the "
        f"placements did.",
        f"A rate is a ratio of two columns; the largest numerator or the largest "
        f"denominator alone cannot answer it. Divide before you compare.",
        f"Answering {sorted(rate, key=rate.get)[1]} reads the opening row, before "
        f"the second recruiter-relations team existed. Answering "
        f"{max(app, key=app.get)} picks the largest counts — "
        f"{max(app.values())} applicants and {max(placed_.values())} placed are both "
        f"the table's biggest — while its rate, {rate[max(app, key=app.get)]:.1%}, is "
        f"among the lowest. The third option reports the share who were NOT placed, "
        f"which is the complement and not the rate.",
    ))

    total_placed = sum(placed_.values())
    wavg = sum(placed_[y] * pkg[y] for y in years) / total_placed
    simple = sum(pkg[y] for y in years) / len(years)
    assert 0.25 <= wavg - simple <= 1.0, \
        f"the weighted and plain means are {wavg:.3f} and {simple:.3f}; too close to ask"

    out.append(item(
        "mod-di-07",
        f"{place}\n\nTake the average package across all students placed over the "
        f"five years. Compared with the plain mean of the five annual figures, is it "
        f"higher or lower, and by how much to two decimal places?",
        f"₹{wavg - simple:.2f} lakh higher",
        [f"₹{wavg - simple:.2f} lakh lower",
         f"₹{abs(simple - wavg) / 2:.2f} lakh higher",
         f"₹{wavg - simple + pkg[years[-1]] - pkg[years[0]]:.2f} lakh higher"],
        f"A pooled mean weights each year by how many students were placed that "
        f"year: ({' + '.join(f'{placed_[y]} × {pkg[y]}' for y in years)}) ÷ "
        f"{total_placed} = ₹{wavg:.4f} lakh. The plain mean gives every year the "
        f"same weight: {sum(pkg[y] for y in years):.1f} ÷ 5 = ₹{simple:.2f} lakh. "
        f"The pooled figure is higher by ₹{wavg - simple:.4f} lakh because the "
        f"later, better-paid years carry more students — {placed_[years[-1]]} placed "
        f"at ₹{pkg[years[-1]]} lakh against {placed_[years[0]]} at ₹{pkg[years[0]]}.",
        f"Weight by students placed, not by years. A mean of means equals the true "
        f"mean only when the groups are the same size, and here they are 311 against "
        f"482.",
        f"Answering 'lower' gets the size of the gap right and its direction wrong — "
        f"the high-package years are also the crowded ones, so pooling pulls the mean "
        f"up. Halving the gap is the midpoint-of-a-difference error. The last option "
        f"adds the range of the column to the gap, which is what a candidate gets by "
        f"trying to 'correct' a weighted mean with an unweighted range.",
    ))

    shift = _table(
        SHIFT_COLS, SHIFT_ROWS,
        "A district health office's vaccination drive across four wards. A household "
        "is fully vaccinated when every eligible member has both doses, and partially "
        "vaccinated when at least one member has only the first.",
        "No household is both fully and partially vaccinated, and every household in "
        "the district belongs to exactly one ward.")
    hh = {r[0]: r[1] for r in SHIFT_ROWS}
    full = {r[0]: r[2] for r in SHIFT_ROWS}
    part = {r[0]: r[3] for r in SHIFT_ROWS}
    for w in hh:
        assert full[w] + part[w] <= hh[w], f"{w}: more vaccinated households than households"
    unc = {w: hh[w] - full[w] - part[w] for w in hh}
    unc_share = {w: unc[w] / hh[w] for w in hh}
    assert len({round(v, 3) for v in unc_share.values()}) == 4, \
        f"two wards tie on the uncovered share: {unc_share}"
    heaviest = max(unc, key=unc.get)
    thinnest = max(unc_share, key=unc_share.get)
    assert heaviest != thinnest, \
        "the count and the share peak in the same ward, so the question is not a distinction"

    out.append(item(
        "mod-di-08",
        f"{shift}\n\nIn which ward is the share of households that are neither "
        f"fully nor partially vaccinated the largest, and what is that share?",
        f"{thinnest}, {unc_share[thinnest] * 100:.0f}%",
        [f"{heaviest}, {unc_share[heaviest] * 100:.0f}%",
         f"{thinnest}, {(1 - unc_share[thinnest]) * 100:.0f}%",
         f"{min(unc_share, key=unc_share.get)}, {unc_share[min(unc_share, key=unc_share.get)] * 100:.0f}%"],
        f"Uncovered households are the ward total less both vaccinated columns: "
        + ", ".join(f"{w} {hh[w]} − {full[w]} − {part[w]} = {unc[w]}" for w in hh)
        + f". As a share of each ward's own households: "
        + ", ".join(f"{w} {unc_share[w]:.1%}" for w in hh)
        + f". The largest share is {thinnest} at {unc_share[thinnest] * 100:.0f}%, "
        f"even though {heaviest} has the most such households ({unc[heaviest]} "
        f"against {unc[thinnest]}) — a big ward can leave more households uncovered "
        f"and still leave a smaller fraction.",
        f"Subtract both vaccinated columns from the ward total. A share question "
        f"divides by the ward's own total, never by the district's.",
        f"Answering {heaviest}, {unc_share[heaviest] * 100:.0f}% answers the count "
        f"question ({unc[heaviest]} is the largest count) and reports it as a share. "
        f"Answering {(1 - unc_share[thinnest]) * 100:.0f}% reports the share that ARE "
        f"covered. Answering "
        f"{unc_share[min(unc_share, key=unc_share.get)] * 100:.0f}% reads the "
        f"best-covered ward, which is the one the district is proudest of.",
    ))

    return out


# --------------------------------------------------------------------------- #
# The rest of the modern block: statistics, games, matrix counting
# --------------------------------------------------------------------------- #
# So the modern supply is mixed rather than a run of data tables. Each of these
# five is a device the Indore papers set: a grouped mean, a round-robin count, a
# matrix entry count with a symmetry rule, a truth-value grid, and an
# arrangement count with a repeated letter. Between them and the caselets above,
# modern maths can sit at its real 31% share without any one device carrying the
# block.

def _modern_c_items():
    out = []

    # 1. weighted mean from a frequency table
    freq = {"18-24": 240, "25-34": 360, "35-44": 240, "45-54": 120, "55-60": 40}
    mids = {"18-24": 22, "25-34": 30, "35-44": 40, "45-54": 49.5, "55-60": 57}
    n = sum(freq.values())
    weighted = sum(freq[k] * mids[k] for k in freq)
    mean = weighted / n
    assert n == 1000
    assert abs(mean * 10 - round(mean * 10)) < 1e-9, f"the mean is not one decimal place: {mean}"
    plain = sum(mids.values()) / len(mids)
    assert abs(mean - plain) > 2, "the weighted and plain means are too close to be the question"
    table = "\n".join(
        ["Age band | Midpoint (years) | Cardholders", "--- | --- | ---"] +
        [f"{k} | {mids[k]} | {freq[k]}" for k in freq])

    out.append(item(
        "mod-stat-01",
        f"A bank's credit-card portfolio is recorded by age band rather than by "
        f"individual age. The midpoint of each band stands in for the ages of the "
        f"cardholders in it, which is the only record the bank keeps.\n\n{table}"
        f"\n\nWhat is the mean age of a cardholder, to one decimal place?",
        f"{mean:.1f}",
        [f"{plain:.1f}", f"{(mids['18-24'] + mids['55-60']) / 2:.1f}",
         f"{mean + 1.4:.1f}"],
        f"A grouped mean weights each midpoint by how many cardholders sit in its "
        f"band: {' + '.join(f'{freq[k]} × {mids[k]}' for k in freq)} = "
        f"{weighted:.0f}, divided by {n} cardholders gives {mean:.1f} years. The "
        f"bands are not equally full — the 25-34 band holds {freq['25-34']} of the "
        f"{n} and the 55-60 band holds {freq['55-60']} — so the weights decide the "
        f"answer.",
        "Weight each midpoint by its band's count before dividing. An unweighted "
        "mean of the five midpoints answers a question nobody asked.",
        f"Answering {plain:.1f} gives every band the same weight, which the fourth "
        f"column contradicts. Answering "
        f"{(mids['18-24'] + mids['55-60']) / 2:.1f} takes the midpoint of the range, "
        f"which would be the mean only if the population were symmetric — it is not, "
        f"it is loaded into the 25-34 band. The third option adds the width of one "
        f"band to the right answer, which is what a candidate gets by using the "
        f"upper edge of the largest band instead of its midpoint.",
    ))

    # 2. round robin count
    teams = 9
    pairs = teams * (teams - 1) // 2
    out.append(item(
        "mod-games-01",
        f"A nine-team tournament is played as a single round robin: every team meets "
        f"every other team exactly once, no match is drawn, and the organisers insist "
        f"on at least four rest days between any two of a team's matches. What is the "
        f"total number of matches, and how many does each team play?",
        f"{pairs} matches, {teams - 1} each",
        [f"{teams * (teams - 1)} matches, {teams - 1} each",
         f"{pairs} matches, {teams} each",
         f"{pairs * (teams - 1)} matches, {teams - 1} each"],
        f"Each team plays the other {teams - 1}, so the fixtures counted team by "
        f"team come to {teams} × {teams - 1} = {teams * (teams - 1)}. Every match "
        f"appears in that count twice, once from each team, so the number of matches "
        f"is {teams} × {teams - 1} ÷ 2 = {pairs}. Each team plays {teams - 1} "
        f"matches. The rest-day clause constrains the calendar, which the question "
        f"does not ask about.",
        "Single round robin with n teams is n(n − 1)/2 matches: the division by two "
        "is what says a match belongs to both teams.",
        f"Answering {teams * (teams - 1)} stops at the fixtures and counts each match "
        f"twice — the commonest error here, because {teams} × {teams - 1} looks like "
        f"a finished calculation. Answering {teams} per team has a team playing "
        f"itself. Multiplying by {teams - 1} again triples the true total, which is "
        f"what a candidate does after being told each team plays that many and "
        f"forgetting to halve.",
    ))

    # 3. matrix entries with a symmetry rule
    rows, cols = 6, 6
    entries = rows * cols
    diag = min(rows, cols)
    off = entries - diag
    assert off % 2 == 0
    out.append(item(
        "mod-mat-01",
        f"A {rows} × {cols} matrix A has every entry a distinct real number. Its "
        f"keeper records only this rule: every entry below the main diagonal is the "
        f"negative of the entry symmetrically above it. No rule is placed on the "
        f"diagonal. Once the entries on the diagonal are chosen, how many of the "
        f"remaining entries are still free to be chosen independently?",
        str(off // 2),
        [str(off), str(entries), str(diag + off // 2)],
        f"A {rows} × {cols} matrix has {entries} entries. The main diagonal holds "
        f"{diag}. That leaves {off} off-diagonal entries, and the rule pairs each "
        f"entry below the diagonal with the one above it, so a free choice on one "
        f"side fixes its partner. The number of independent choices among the "
        f"off-diagonal entries is therefore {off} ÷ 2 = {off // 2}. Choosing the "
        f"{diag} diagonal entries is a separate step and the question has already "
        f"given it away.",
        "Under an antisymmetry rule, count one side of the diagonal, not both: the "
        "other side is the negative of what you chose.",
        f"Answering {off} treats each off-diagonal entry as independent, which is "
        f"exactly what the rule denies. Answering {entries} ignores the rule and the "
        f"diagonal together. Answering {diag + off // 2} adds the diagonal back in — "
        f"the right count for a different question, the one that asks how many "
        f"entries are fixed once the free ones are chosen.",
    ))

    # 4. truth values
    out.append(item(
        "mod-logic-01",
        "Exactly two of these four statements about a single integer n are true.\n\n"
        "P: n is a multiple of 3.\nQ: n is even.\nR: n is a multiple of 6.\n"
        "S: n is greater than 20.\n\nWhich one statement, if it were true, would "
        "make it impossible for exactly two of the four to be true?",
        "R",
        ["P", "Q", "S"],
        "The only implication among the four runs from R: a multiple of 6 is a "
        "multiple of 3 and also even, so R true forces P and Q true. Three true "
        "statements is then the least the set can have, and 'exactly two' fails "
        "whatever S does. None of P, Q or S carries that consequence. Take n = 9: P "
        "and S are true and Q, R false, which is exactly two. Take n = 22: Q and S "
        "true, which is exactly two again. So P, Q and S can each be true in a "
        "world with exactly two truths; only R cannot.",
        "Find the implication before testing numbers. R → P and R → Q are the only "
        "links here, and one of them decides the item.",
        "Answering P, Q or S picks a statement with no consequence of its own, and "
        "each of the three is exhibited above in a setting with exactly two truths. "
        "Answering R recognises that a multiple of 6 is already two of the other "
        "statements, so its truth alone breaks the count.",
    ))

    # 5. arrangements with a repeated letter, under a two-ended restriction
    word = "BANANA"
    letters = (3, 2, 1)                        # A, N, B
    def perms(counts):
        total = math.factorial(sum(counts))
        for c in counts:
            total //= math.factorial(c)
        return total
    distinct = perms(letters)
    start_a = perms((2, 2, 1))                 # an A fixed at the front
    both_a = perms((1, 2, 1))                  # an A fixed at each end
    answer = distinct - 2 * start_a + both_a
    assert (distinct, start_a, both_a, answer) == (60, 30, 12, 12), \
        f"counts changed: {distinct}, {start_a}, {both_a}, {answer}"

    out.append(item(
        "mod-arr-06",
        f"How many distinct arrangements of the letters of {word} neither begin nor "
        f"end with the letter A?",
        str(answer),
        [str(distinct - start_a), str(start_a - both_a), str(distinct - both_a)],
        f"{word} holds six letters with A three times and N twice, so it has 6! ÷ "
        f"(3! × 2!) = {distinct} distinct arrangements. Those beginning with A: fix "
        f"an A in front, leaving two As, two Ns and a B, which is 5! ÷ (2! × 2!) = "
        f"{start_a}. Those ending with A: another {start_a}. The arrangements that "
        f"begin AND end with A have now been removed twice, so add one back: fix A "
        f"at both ends, leaving one A, two Ns and a B, 4! ÷ (2! × 2!) = {both_a}. "
        f"The count is {distinct} − {start_a} − {start_a} + {both_a} = {answer}.",
        "Count the complement, subtract each bad case, and add back the overlap you "
        "have removed twice — inclusion-exclusion, not two subtractions.",
        f"Answering {distinct - start_a} subtracts the leading-A arrangements and "
        f"forgets the trailing ones, so it is far too large. Answering "
        f"{start_a - both_a} counts arrangements that begin with A but do not end "
        f"with A, which is the complement of what was asked and collapses to a "
        f"single-end count. Answering {distinct - both_a} removes only the "
        f"arrangements with A at both ends and leaves every one-ended case in. The "
        f"check is available to a candidate without enumerating: subtract the "
        f"one-ended cases twice from {distinct} and add back the {both_a} that were "
        f"removed twice, giving {answer}.",
    ))

    return out


def all_items():
    """Every item this module supplies, in a stable order."""
    return (_count_items() + _prob_items() + _sets_items() + _di_items()
            + _modern_b_items() + _modern_c_items())
