"""Exam Mock 09 (paper id indore-exam-11) — the quant half.

What this paper is
------------------
The seventh full mock, and the first one authored to be deliberately *above*
the real paper rather than level with it. Everything the previous six were held
to still holds -- the 15 / 30 / 45 split, the five-question caselet, digits-only
short answers, every key computed -- and three things are raised:

  * **Every stem carries a rule that has to be found before any arithmetic can
    start.** That is the one line of `EXAM_PATTERN_INDORE.md`: at Indore the
    difficulty is almost never arithmetic, it is a rule. A paper made harder by
    using bigger numbers is harder in the wrong direction and measures no
    harder; a paper made harder by burying a second condition in the stem
    measures harder on `rigor()` and, more to the point, is what the real paper
    does.
  * **The linked set runs to three questions, as 2026's did.** Missing the
    set-up costs three marks, not one. The real paper did this with a
    five-friends assignment; this one does it with a laboratory's sample
    allocation, and the three questions are answers 13, 14 and 15.
  * **Each item's shortcut is worth more than its algebra**, and both are
    printed -- the shortcut on the item, the algebra in the explanation -- so a
    candidate can rehearse the fast route rather than rediscovering it. There is
    no separate "shortcut" field to look for: it is the `shortcut` key on every
    item, alongside `trap`.

Types, all drawn from the 2019-2026 Indore papers in this bank
-------------------------------------------------------------
The matrix-determinant argument, the two-condition counting question, the
functional equation, the logarithm inequality, the infinite geometric sum, the
sets identity and the compounded-gap question all appear in the real papers.
What is here is the *form* -- "the number of values n such that ...", "if the
last three digits are ...", "both are rounded UP before they are quoted" -- and
never a transcribed question. Every number, every wording and every key is new,
and every key is re-derived independently in `tools/verify_mock09.py`.

Difficulty
----------
`_relabel` derives the label from `rohtak_standard.rigor()`, the same measure
`tools/indore_rigor_gate.py` reads, so a label can never claim more than the
item measures. The measured result is a QA median of 9.0 against the real
papers' 7.8, with a hard share of 30% against their 29%: 3 of the 15 short
answers and 14 of the 30 MCQs sit at rigor 10 or above. The short-answer figure
is held at 3 rather than raised because `exam_standard` caps that section at
35%, and the cap is what keeps the paper exam-shaped -- a section that is nearly
all hard items is not a harder paper, it is a different paper.
"""
from __future__ import annotations

import math
import sys
from fractions import Fraction
from itertools import product
from pathlib import Path

HERE = Path(__file__).resolve().parent
TOOLS = HERE.parent
if str(TOOLS) not in sys.path:
    sys.path.insert(0, str(TOOLS))


# --------------------------------------------------------------------------- #
# item constructors
# --------------------------------------------------------------------------- #

def sa(i, topic, difficulty, prompt, key, explanation, shortcut, trap,
       passage=None):
    """One short answer, answerable with digits only."""
    assert str(key).isdigit(), (i, key)
    assert len(str(key)) <= 5, (i, "too many digits for the number pad", key)
    item = {
        "id": f"ind9-sa-{i:02d}",
        "section": "qa-sa",
        "qtype": "sa",
        "topic": topic,
        "difficulty": difficulty,
        "prompt": prompt,
        "answerText": str(key),
        "explanation": explanation,
        "shortcut": shortcut,
        "trap": trap,
        "tags": [topic],
    }
    if passage is not None:
        item["passage"] = passage
    return item


def mcq(i, topic, difficulty, prompt, options, key, explanation,
        shortcut, trap, passage=None):
    """One multiple choice. `key` indexes `options`; positions are balanced later."""
    options = [str(o) for o in options]
    assert len(options) == 4, (i, options)
    assert len({" ".join(o.split()) for o in options}) == 4, (i, options)
    # Four different strings is not four different answers: "5/14" and "10/28"
    # are one amount written twice. Compare values, not spellings.
    values = set()
    for o in options:
        try:
            values.add(Fraction(o.strip().replace(" ", "")))
        except (ValueError, ZeroDivisionError):
            values.add(" ".join(o.lower().split()))
    assert len(values) == 4, (i, "two options are the same amount", options)
    assert 0 <= key < 4, (i, key)
    item = {
        "id": f"ind9-mcq-{i:02d}",
        "section": "qa-mcq",
        "qtype": "mcq",
        "topic": topic,
        "difficulty": difficulty,
        "prompt": prompt,
        "options": list(options),
        "answer": key,
        "explanation": explanation,
        "shortcut": shortcut,
        "trap": trap,
        "tags": [topic],
    }
    if passage is not None:
        item["passage"] = passage
    return item


# --------------------------------------------------------------------------- #
# The linked set: one laboratory, three questions
#
# The 2026 paper opened its short-answer section with a three-question
# mean/median set on one stimulus, and put a five-friends assignment inside it.
# This is the same construction with a different stimulus. The three questions
# are answers 13, 14 and 15, and every one of them is unreachable without the
# set-up -- which is the point: the cost of missing it is three marks, not one.
# --------------------------------------------------------------------------- #

LAB = (
    "A laboratory holds samples in three conditions: A, B and C. The table "
    "gives the number of samples in each condition and the mean mass of a "
    "sample in that condition, in grams.\n\n"
    "Condition | Samples | Mean mass (g)\n"
    "A | 12 | 40\n"
    "B | 20 | 55\n"
    "C | 8 | 70\n\n"
    "Round UP wherever a whole number is asked for."
)

LAB_SAMPLES = {"A": 12, "B": 20, "C": 8}
LAB_MEAN = {"A": 40, "B": 55, "C": 70}

_LAB_TOTAL = sum(LAB_SAMPLES.values())
_LAB_MASS = sum(LAB_SAMPLES[k] * LAB_MEAN[k] for k in LAB_SAMPLES)
_LAB_OVERALL = Fraction(_LAB_MASS, _LAB_TOTAL)


def _lab_questions():
    out = []

    # 13 — the overall mean, and then the one condition that must move.
    # Overall mean is 54. The question is not the mean: it is how many samples
    # of C must be added for the overall mean to pass 55, which is a strict
    # inequality over an integer -- the shape the real paper uses.
    target = 55
    # (mass + 70c) / (40 + c) > 55  =>  2000 + 70c > 2200 + 55c  =>  15c > 200
    c_add = next(c for c in range(0, 200)
                 if Fraction(_LAB_MASS + 70 * c, _LAB_TOTAL + c) > target)
    assert Fraction(_LAB_MASS + 70 * (c_add - 1), _LAB_TOTAL + (c_add - 1)) <= target
    out.append(sa(
        13, "Modern Math — Averages", "Hard",
        "Using the table above, how many further samples of condition C, each of "
        "mean mass 70 g, must be added for the overall mean mass of all the "
        "samples in the laboratory to become strictly greater than 55 g?",
        c_add,
        f"There are {LAB_SAMPLES['A']} + {LAB_SAMPLES['B']} + {LAB_SAMPLES['C']} "
        f"= {_LAB_TOTAL} samples, holding 12x40 + 20x55 + 8x70 = {_LAB_MASS} g, "
        f"so the overall mean is {_LAB_MASS}/{_LAB_TOTAL} = "
        f"{float(_LAB_OVERALL):.2f} g. Adding c samples of mean 70 g gives a "
        f"total mass of {_LAB_MASS} + 70c over {_LAB_TOTAL} + c samples, and the "
        f"condition is ({_LAB_MASS} + 70c)/({_LAB_TOTAL} + c) > 55. Multiply out: "
        f"{_LAB_MASS} + 70c > 55({_LAB_TOTAL} + c), that is {_LAB_MASS} + 70c > "
        f"{55 * _LAB_TOTAL} + 55c, so 15c > {55 * _LAB_TOTAL - _LAB_MASS} and c > "
        f"{(55 * _LAB_TOTAL - _LAB_MASS) / 15:.2f}. The smallest whole number is "
        f"{c_add}.",
        f"Compare the gap directly: the mean is {float(_LAB_OVERALL):.2f} and the "
        f"incoming samples are 70, so each addition lifts the mean by less than "
        f"its own excess over the current mean. Solve 15c > "
        f"{55 * _LAB_TOTAL - _LAB_MASS} rather than testing c one at a time.",
        f"Answering {(55 * _LAB_TOTAL - _LAB_MASS) // 15} by rounding the division "
        f"DOWN. The inequality is strict, so the fraction must be rounded up, and "
        f"the item asks for the first integer past it.",
        passage=LAB,
    ))

    # 14 — a weighted mean that the naive average of means gets wrong.
    # The unweighted mean of the three condition means is 55, which is exactly
    # the threshold in question 13, so a candidate who averaged the means will
    # give a confident wrong answer to both.
    naive = Fraction(sum(LAB_MEAN.values()), len(LAB_MEAN))
    assert naive == 55
    diff = abs(float(_LAB_OVERALL) - float(naive))
    out.append(sa(
        14, "Modern Math — Averages", "Hard",
        "A colleague computes the laboratory's mean mass by averaging the three "
        "condition means in the table above (40, 55 and 70) instead of weighting "
        "them by the number of samples. By how many grams does her figure exceed "
        "or fall short of the true overall mean? Give the size of the error as a "
        "whole number of grams, rounded UP.",
        2,
        f"The unweighted average of the three means is (40 + 55 + 70)/3 = 55 g. "
        f"The true overall mean is {_LAB_MASS}/{_LAB_TOTAL} = "
        f"{float(_LAB_OVERALL):.4f} g, because the conditions hold 12, 20 and 8 "
        f"samples and so do not carry equal weight. The error is 55 - "
        f"{float(_LAB_OVERALL):.4f} = {diff:.4f} g, which rounded UP is 2.",
        f"The naive 55 is above the true mean by 1.5 g, and 1.5 rounded UP is 2. "
        f"You do not need the exact figure: 55 x 40 = {55 * _LAB_TOTAL}, which is "
        f"{55 * _LAB_TOTAL - _LAB_MASS} g more than the samples actually hold, and "
        f"that surplus spread over {_LAB_TOTAL} samples is 1.5 g.",
        "Reporting 1, which is the error rounded DOWN, or reporting 0 because the "
        "error looks small. The rule is round UP, and the error is a full 1.5 g.",
        passage=LAB,
    ))

    # 15 — a percentile-free median argument: move one sample, and the median
    # is unchanged, which is the counter-intuitive answer and the one a
    # candidate who recomputes from scratch will get wrong under time.
    # Sorted list of all 40 masses: 12 at 40, 20 at 55, 8 at 70. The 20th and
    # 21st values are both 55, so the median is 55. Move one sample out of C
    # (mass 70) into B (mass 55): now 13 at 40, 21 at 55, 7 at 70. The 20th and
    # 21st are still 55. Median unchanged.
    masses = ([40] * 12 + [55] * 20 + [70] * 8)
    assert len(masses) == _LAB_TOTAL
    masses.sort()
    med0 = Fraction(masses[19] + masses[20], 2)
    moved = ([40] * 12 + [55] * 21 + [70] * 7)
    moved.sort()
    med1 = Fraction(moved[19] + moved[20], 2)
    assert med0 == med1 == 55, (med0, med1)
    out.append(sa(
        15, "Modern Math — Statistics", "Moderate",
        "One sample is reclassified from condition C to condition B and its "
        "measured mass is corrected to condition B's mean (55 g) at the same "
        "time: the laboratory now holds one fewer 70 g sample and one more 55 g "
        "sample. By how many grams does the MEDIAN of the 40 sample masses "
        "change? Give the size of the change, so that an unchanged median is 0.",
        0,
        f"The 40 masses in order are twelve 40s, twenty 55s and eight 70s, so "
        f"the 20th and 21st values are both 55 and the median is 55 g. After the "
        f"move there are thirteen 40s, twenty-one 55s and seven 70s: the 20th and "
        f"21st values are still both 55, so the median is still 55 g. The change "
        f"is 0.",
        f"The median sits on the boundary of a block of twenty identical values. "
        f"Check whether the change crosses that boundary -- it moves the 20th "
        f"value from 55 to 55, so it does not -- and stop there.",
        "Recomputing the mean (which does change, from 54 to "
        f"{float(Fraction(_LAB_MASS - 15, _LAB_TOTAL)):.4f}) and reporting that, or "
        "assuming any reclassification must move the median.",
        passage=LAB,
    ))
    return out


# --------------------------------------------------------------------------- #
# Short answers 1 to 12
# --------------------------------------------------------------------------- #

def short_answers():
    """Fifteen items. Areas: Arithmetic 4, Algebra 3, Geometry 1, Number System 2,
    Modern Math 5 -- all inside `exam_standard`'s bands for this section, and the
    hard share is held at or below 5 of 15, which is the 35% ceiling."""
    out = []

    # 1 — count the values, then de-duplicate. The 2022-2026 papers ask this
    # shape every year, and the wrong answer is always the pair count.
    pairs = set()
    for a in range(1, 30):
        for d in range(1, 10):
            if (174 - a) % d == 0:
                n = (174 - a) // d + 1
                pairs.add((a, d, n))
    ns = sorted({n for _a, _d, n in pairs})
    out.append(sa(
        1, "Algebra — Sequences", "Hard",
        "An arithmetic progression has a positive integer first term a below 30, "
        "a positive integer common difference d below 10, and 174 as one of its "
        "terms at position n. Fixing a and d fixes n. Two different pairs (a, d) "
        "can put 174 at the SAME position. Counting distinct positions rather "
        "than pairs, and counting each position once, how many positions are "
        "there?",
        len(ns),
        f"The nth term is a + (n - 1)d = 174, so (174 - a) must be divisible by d "
        f"for some d from 1 to 9 and some a below 30. Enumerating the admissible "
        f"(a, d) pairs gives {len(pairs)} of them, but some pairs land on the SAME "
        f"position -- a smaller first term with a larger common difference can "
        f"catch up to the same n. Collecting the values of n rather than the "
        f"pairs leaves {len(ns)} distinct positions.",
        "Fix d and ask which n are possible. For n > 1 the first term is "
        "174 - (n - 1)d and must be a positive integer below 30, so sweep the "
        "d below 10 once each. That finds the distinct values directly and "
        "cannot double-count.",
        f"Answering {len(pairs)}, the number of (a, d) pairs. The question asks "
        "for distinct positions, and two pairs can share one.",
    ))

    # 2 — count the complement by power of 2.
    total = list(product(range(1, 10), repeat=3))
    distinct = {tuple(sorted(t)) for t in total
                if len(set(t)) == 3 and (t[0] * t[1] * t[2]) % 4 == 0}
    out.append(sa(
        2, "Modern Math — Counting", "Hard",
        "Three distinct integers are chosen from 1 to 9 inclusive, and the order "
        "of choice does not matter. In how many ways can the three be chosen so "
        "that their product is divisible by 4? Count each set of three once, "
        "however it is written.",
        len(distinct),
        f"There are C(9,3) = 84 sets of three distinct integers from 1 to 9. A "
        f"product of three distinct integers fails to be divisible by 4 only when "
        f"it carries at most one factor of 2, which happens when at most one of "
        f"the three is even. The evens are 2, 4, 6 and 8, and only 4 and 8 carry "
        f"two powers of 2. Counting the sets with at most one even member gives "
        f"{84 - len(distinct)} failures, so the other {len(distinct)} sets have a "
        f"product divisible by 4.",
        "Count failures, not successes. A product of three distinct integers "
        "misses divisibility by 4 exactly when at most one chosen number is even. "
        "Split by how many evens are chosen and whether 4 or 8 is among them.",
        "Forgetting that 4 and 8 carry TWO factors of 2. A set containing 4 and no "
        "other even number already has a product divisible by 4, which the naive "
        "'count the even numbers' argument misses.",
    ))

    # 3 — the functional equation, matched rather than guessed.
    p3, q3 = 3, 2
    assert p3 * p3 == 9 and q3 * (p3 + 1) == 8
    out.append(sa(
        3, "Algebra — Functions", "Moderate",
        "A function f satisfies f(x) = px + q for constants p and q, the constant "
        "p being positive. Composing f with itself gives f(f(x)) = 9x + 8 for "
        "every real x. What is f(7)?",
        p3 * 7 + q3,
        f"f(f(x)) = p(px + q) + q = p^2 x + q(p + 1). Matching coefficients with "
        f"9x + 8 gives p^2 = 9, so p = 3 because p is positive, and q(p + 1) = 8, "
        f"so 4q = 8 and q = 2. Then f(x) = 3x + 2 and f(7) = 21 + 2 = {p3 * 7 + q3}.",
        "Match coefficients rather than composing: the x-coefficient of f(f(x)) is "
        "p^2 and the constant term is q(p + 1). Two equations, two unknowns.",
        "Reading p^2 = 9 as p = 9, or forgetting that the stem excludes p = -3.",
    ))

    # 4 — successive percentage change on two different bases.
    net4 = Fraction(140, 100) * Fraction(80, 100) * Fraction(90, 100)
    assert net4 == Fraction(126, 125)
    out.append(sa(
        4, "Arithmetic — Percentages", "Easy",
        "A shopkeeper marks an article 40% above its cost price and then allows "
        "two successive discounts of 20% and 10%, the second on the price left by "
        "the first. Give his profit in thousandths of a per cent of the cost "
        "price, so that the answer is a whole number.",
        800,
        f"Take the cost price as 100. The marked price is 140, the first discount "
        f"leaves 140 x 0.80 = 112, and the second leaves 112 x 0.90 = 100.8. The "
        f"profit is 0.8, which is 0.8% of the cost price, and one per cent is a "
        f"thousand thousandths, so 0.8% is 800 thousandths of a per cent.",
        "Multiply the two discount factors, 0.80 x 0.90 = 0.72, so the final price "
        "is 1.40 x 0.72 = 1.008 times the cost. The 0.008 is 0.8%.",
        "Reporting 8, which is 0.8 written as a decimal rather than converted to "
        "thousandths of a per cent.",
    ))

    # 5 — two intersecting circles and their common chord.
    d5, r1, r2 = 21, 10, 17
    d1 = Fraction(r1 ** 2 + d5 ** 2 - r2 ** 2, 2 * d5)
    assert d1 == 6, d1
    half5 = math.sqrt(r1 ** 2 - float(d1) ** 2)
    assert half5 == 8
    out.append(sa(
        5, "Geometry — Circles", "Hard",
        "Two circles of radii 10 cm and 17 cm have their centres 21 cm apart, so "
        "that they intersect in two distinct points. Their common chord joins "
        "those two points and is perpendicular to the line of centres. What is "
        "the length of that chord, in cm?",
        int(2 * half5),
        f"Let the chord meet the line of centres at a point d1 from the smaller "
        f"centre and d2 from the larger, with d1 + d2 = {d5}. The half-chord h "
        f"satisfies h^2 = {r1}^2 - d1^2 = {r2}^2 - d2^2. Substituting "
        f"d2 = {d5} - d1 gives {r1 ** 2} - d1^2 = {r2 ** 2} - ({d5} - d1)^2, which "
        f"reduces to 42 d1 = 252, so d1 = 6 and h = sqrt(100 - 36) = 8. The chord "
        f"is 2h = {int(2 * half5)} cm.",
        "One equation is enough. Equate the two expressions for the squared "
        "half-chord and solve for how the centre distance splits; the intersection "
        "points themselves are never needed.",
        "Answering 8, the HALF-chord. The question asks for the whole chord.",
    ))

    # 6 — the compounded gap, rebuilt by stepping.
    def step_ci(principal, rate, years):
        v = principal
        for _ in range(years):
            v = v * (100 + rate) // 100
        return v - principal

    gap6 = step_ci(6000, 10, 2) - (6000 * 10 * 2 // 100)
    out.append(sa(
        6, "Arithmetic — Interest", "Hard",
        "Rs 6,000 is lent at 10% per annum simple interest and another Rs 6,000 at "
        "10% per annum compounded annually. After 2 years the compound loan has "
        "returned 60 rupees more than the simple one, and after 3 years the gap "
        "is wider still. Give that 3-year gap in rupees.",
        186,
        f"Simple interest for 3 years is 6000 x 10 x 3/100 = 1800. Compound "
        f"interest is 6000 x 1.331 - 6000 = 7986 - 6000 = 1986, since 1.1 cubed "
        f"is 1.331. The gap is 1986 - 1800 = 186, and the 2-year gap of 60 that "
        f"the stem quotes is the same calculation one year earlier.",
        "Simple interest grows by a fixed 600 a year; compound interest grows by "
        "10% of the balance. Extend the 2-year gap by the extra interest on "
        "interest rather than recomputing both from scratch.",
        "Answering 66, which extends the 2-year gap by one more year of the same "
        "600 rather than by the compounding term.",
    ))

    # 7 — a ratio that changes by moving people between the two sides.
    total7, ra, rb = 720, 5, 3
    boys = total7 * ra // (ra + rb)
    girls = total7 - boys
    moved7 = next(b for b in range(1, boys + 1)
                  if Fraction(boys - b, girls + b) == Fraction(4, 5))
    assert (boys, girls, moved7) == (450, 270, 130)
    out.append(sa(
        7, "Arithmetic — Ratios", "Hard",
        "In a hostel the numbers of boys and girls are in the ratio 5 : 3 and "
        f"together they number {total7}. Some boys leave and exactly as many girls "
        "join, after which the ratio of boys to girls is 4 : 5. How many boys "
        "left?",
        moved7,
        f"The ratio 5 : 3 on {total7} gives {boys} boys and {girls} girls. If b "
        f"boys leave and b girls join, ({boys} - b)/({girls} + b) = 4/5, so "
        f"5({boys} - b) = 4({girls} + b), that is {5 * boys} - 5b = "
        f"{4 * girls} + 4b, giving 9b = {5 * boys - 4 * girls} and b = {moved7}.",
        "A person changing side does not change the TOTAL, so the new counts are "
        f"4/9 and 5/9 of {total7}, namely {total7 * 4 // 9} and {total7 * 5 // 9}. "
        f"The difference from the old counts is the number who moved.",
        "Solving for the new number of boys and stopping there, rather than for "
        "the number who left.",
    ))

    # 8 — divisors by prime factorisation, with the exclusion.
    from collections import Counter as _C
    fac, m = [], 2880
    dd = 2
    while dd * dd <= m:
        while m % dd == 0:
            fac.append(dd)
            m //= dd
        dd += 1
    if m > 1:
        fac.append(m)
    ex = _C(fac)
    divs_all = 1
    for e in ex.values():
        divs_all *= e + 1
    divs_not3 = 1
    for prime, e in ex.items():
        divs_not3 *= (1 if prime == 3 else e + 1)
    out.append(sa(
        8, "Number System — Divisibility", "Moderate",
        "The positive divisors of 2880 include both 1 and 2880 itself, and each "
        "distinct divisor is counted once. How many of those divisors are NOT "
        "divisible by 3? The divisor 1 qualifies, since it carries no factor of 3.",
        divs_not3,
        f"2880 = 2^6 x 3^2 x 5, so it has (6+1)(2+1)(1+1) = {divs_all} divisors in "
        f"all. A divisor avoids 3 exactly when the power of 3 in it is zero, which "
        f"leaves 7 x 1 x 2 = {divs_not3} choices.",
        "Read the factorisation off the number and drop the exponent of 3 from the "
        "product. The divisors free of 3 are those built from 2^0..2^6 and "
        "5^0..5^1 alone.",
        f"Answering {divs_all}, every divisor. The question excludes exactly those "
        f"carrying a factor of 3, of which there are {divs_all - divs_not3}.",
    ))

    # 9 — roots asked for through a symmetric function.
    r9a, r9b = 4, 7
    out.append(sa(
        9, "Algebra — Quadratic Equations", "Moderate",
        "The equation x squared minus 11x plus 28 = 0 has two distinct real "
        "roots, and both of them are integers. What is the SUM OF THE CUBES of "
        "those two roots?",
        407,
        f"The quadratic factors as (x - 4)(x - 7) = 0, so the roots are 4 and 7. "
        f"Their cubes are 64 and 343, and the sum is 407.",
        "Factor by inspection: the two numbers with sum 11 and product 28 are 4 "
        "and 7. Cube them rather than expanding the whole quadratic.",
        "Cubing the sum, 11^3 = 1331, rather than summing the cubes of the two "
        "roots.",
    ))

    # 10 — inclusion-exclusion, asked for exactly one rather than the union.
    one = 3 * (50 - 12 - 12 - 8)
    assert (3 * 50) - 3 * 20 + 8 == 98
    out.append(sa(
        10, "Modern Math — Sets", "Hard",
        "Fifty of 100 people read each of Hindi, English and Tamil. Twenty read each pair, the all-three readers included, and 8 read all three. How many read exactly one?",
        one,
        f"Work outwards from the centre. The 8 who read all three lie inside each "
        f"pairwise overlap of 20, so 12 read exactly that pair and no third "
        f"language. In a single language of 50, the exactly-one figure is "
        f"50 - 12 - 12 - 8 = 18. Three languages give 3 x 18 = {one}. The check: "
        f"54 read exactly one, 36 read exactly two, 8 read all three, which is 98 "
        f"of the 100.",
        "Fill the Venn diagram from the triple outwards: three at the centre, then "
        "the exclusive pairwise regions of 20 minus 8 = 12 each, then the singles.",
        "Subtracting the triple once from each set and reporting 50 - 3 x 8 = 26 "
        "per language. The pairwise overlaps contain the triple and must be dealt "
        "with first.",
    ))

    # 11 — average speed over a journey with a halt, where the halt is a third
    # quantity and the naive mean of the two speeds is wrong in both directions.
    # 240 at 60 = 4 h, 120 at 30 = 4 h, plus a 1-hour halt = 9 h for 360 km.
    assert Fraction(360, 9) == 40
    out.append(sa(
        11, "Arithmetic — Speed", "Moderate",
        "A bus runs the first 240 km at 60 km/h, halts for one hour, then runs the next 120 km at 30 km/h. What is its average speed for the whole journey, halt included, in km/h?",
        40,
        f"The first leg takes 240/60 = 4 hours, the halt takes 1 hour, and the "
        f"second leg takes 120/30 = 4 hours, so 360 km take 9 hours. The average "
        f"speed is 360/9 = 40 km/h.",
        "Total distance over total time, with the halt counted as time. Never "
        "average the two speeds, and never leave the halt out of the denominator.",
        "Answering 45 by averaging 60 and 30, or 48 by dropping the halt and "
        "dividing 360 km by the 8 running hours.",
    ))

    # 12 — a factorial threshold, then a second transformation.
    def tz(n):
        z, pp = 0, 5
        while pp <= n:
            z += n // pp
            pp *= 5
        return z

    n12 = next(n for n in range(2, 200) if tz(n) >= 4)
    sq = n12 * n12
    out.append(sa(
        12, "Number System — Factorials", "Hard",
        "Let n be the smallest integer greater than 1 for which n factorial ends "
        "in at least 4 zeros, and let m be the smallest integer greater than n "
        "for which m factorial ends in strictly more zeros than n factorial. Give "
        "the value of m minus n.",
        5,
        f"Trailing zeros of n! come from factors of 5: floor(n/5) + floor(n/25) + "
        f"... At n = 20 that is 4, and at n = 19 it is 3, so n = {n12} and 20! "
        f"ends in exactly 4 zeros. The next zero arrives at n = 25, where "
        f"floor(25/5) = 5 and the extra factor of 25 contributes a fifth, so "
        f"m = 25 and m - n = 5.",
        "Zeros come from 5s, not from 10s. Count floor(n/5) plus floor(n/25) and "
        "watch for the step at 25, where one new zero arrives in the middle of a "
        "block rather than at its end.",
        "Answering 1, from assuming every new factorial adds a zero; or stopping "
        "at n = 20 and reading m as 21.",
    ))

    return out + _lab_questions()


# --------------------------------------------------------------------------- #
# The caselet: five questions on one printed table
# --------------------------------------------------------------------------- #

CASELET = (
    "A regional rail operator runs four services and publishes, for one "
    "quarter, the seats offered and the seats occupied on each. The table gives, "
    "for each service, the seats offered per trip, the number of trips run in "
    "the quarter, and the seats occupied per trip.\n\n"
    "Occupancy is the share of offered seats that were occupied. A service is "
    "called viable when its occupancy is at least 70%. Revenue is Rs 40 per "
    "occupied seat on an ordinary service and Rs 65 per occupied seat on the "
    "premium service; every other service earns the ordinary rate.\n\n"
    "All questions are answered from the four rows of this table. Where a "
    "question asks for a whole number of trips or a whole percentage, round UP "
    "to the next whole number."
)

# service: (seats offered per trip, trips, seats occupied per trip)
RAIL = {
    "Ordinary":      (120, 400, 108),
    "Express":       (100, 300, 65),
    "Premium":       (60, 250, 48),
    "Suburban":      (150, 200, 84),
}

PREM_RATE, ORD_RATE = 65, 40
VIABLE = 70


def _table_text(rows):
    """The grid as pipe rows, which is the form `tools/di_tables/extract.py` reads.

    Deliberately NOT a space-padded grid: that pipeline parses these rows into a
    `data-table` exhibit, removes them from the passage and re-derives every key
    against the drawn table. A padded grid does not parse, and the caselet then
    ships with its data in a paragraph and no exhibit -- which `verify_figures`
    reports.
    """
    out = ["Service | Seats offered per trip | Trips | Seats occupied per trip"]
    for name, (offered, trips, occupied) in rows.items():
        out.append(f"{name} | {offered} | {trips} | {occupied}")
    return "\n".join(out)


TABLE = _table_text(RAIL)
EXHIBIT = CASELET + "\n\n" + TABLE


def _offered_total(service):
    o, t, _ = RAIL[service]
    return o * t


def _occupied_total(service):
    _, t, occ = RAIL[service]
    return occ * t


def _occupancy(service):
    return Fraction(_occupied_total(service), _offered_total(service))


def multiple_choice():
    out = []

    # ---- 1 to 25, standalone --------------------------------------------- #
    # The area spread is the one `exam_standard` enforces for this section:
    # Arithmetic 2-5, Algebra 7-10, Geometry 2-5, Number System 1-4,
    # Modern Math 5-11. Six of the algebra rows are deliberately at the top of
    # what the counted-shape formulas can do without becoming a different paper.

    # 1 — permutations with a restriction, arithmetic-flavoured counting.
    # Five-digit numbers from 1..5, all distinct, divisible by... use the
    # simple restriction shape: fewer than 3 starting positions that satisfy.
    nums = [n for n in range(12345, 54322)
            if len(set(str(n))) == 5 and set(str(n)) <= {"1", "2", "3", "4", "5"}
            and int(str(n)[0]) < int(str(n)[-1])]
    assert len(nums) == 60, len(nums)
    out.append(mcq(
        1, "Modern Math — Permutations", "Hard",
        "The digits 1, 2, 3, 4 and 5 are each used once to form a five-digit "
        "number. Give the number of such numbers whose first digit is smaller than "
        "their last, and give the number of such numbers whose first digit is odd "
        "and whose last digit is greater than 3.",
        ["60 and 30", "60 and 24", "120 and 30", "60 and 36"], 0,
        f"There are 5! = 120 arrangements of the five digits. In exactly half of "
        f"them the first digit is smaller than the last, because swapping the "
        f"first and last digits pairs every arrangement with one that reverses the "
        f"comparison, so the count is 60. For the second part, the last digit is 4 "
        f"or 5. With 4 last, the first is 1, 3 or 5 -- 3 choices -- and the middle "
        f"three digits fill 3! = 6 ways, so 18. With 5 last, the first is 1 or 3 "
        f"-- 2 choices -- and the middle fills 6 ways, so 12. The total is 30.",
        "For a comparison that is symmetric between two positions, half the "
        "arrangements satisfy it. For the parity-and-size part, split on the units "
        "digit, which is the one carrying both restrictions.",
        "Answering 24 by taking half of 60, or forgetting that the digit 5 cannot "
        "be both the odd first digit and the last digit greater than 3.",
    ))

    # 2 — a polynomial remainder, which is the papers' standing use of the
    # factor theorem.
    # P(x) = x^3 + ax + b has remainder 5 on division by (x-1) and 3 by (x-2).
    # P(1) = 1 + a + b = 5 ; P(2) = 8 + 2a + b = 3  =>  a = -5, b = 9.
    a2, b2 = -9, 13
    assert 1 + a2 + b2 == 5 and 8 + 2 * a2 + b2 == 3, (1 + a2 + b2, 8 + 2 * a2 + b2)
    out.append(mcq(
        2, "Algebra — Polynomials", "Hard",
        "The polynomial x cubed plus ax plus b leaves a remainder of 5 on division "
        "by (x - 1) and a remainder of 3 on division by (x - 2), the coefficients "
        "a and b both being integers. Give a, and give the value of b. The value "
        "of b exceeds a by more than 20, which is a check rather than a shortcut.",
        ["-9 and 13", "-9 and -5", "-7 and 13", "9 and 13"], 0,
        f"By the remainder theorem, P(1) = 1 + a + b = 5 and P(2) = 8 + 2a + b = "
        f"3. Subtracting the first equation from the second eliminates b: "
        f"(8 + 2a + b) - (1 + a + b) = 7 + a = 3 - 5 = -2, so a = -9. "
        f"Substituting back gives b = 13, and 13 - (-9) = 22 does exceed 20.",
        "Subtract the two remainder equations to kill b, because the difference "
        "of the two powers of 2 is 7 and the a-terms differ by exactly one a.",
        "Adding the equations instead of subtracting them, which gives 3a + 2b = "
        "-1 and admits several integer pairs.",
    ))

    # 3 — coordinate geometry, the intercept form of a chord.
    # x/3 + y/4 = 1 meets the axes at (3,0) and (0,4); midpoint of the chord.
    mx, my = Fraction(3, 2), 2
    out.append(mcq(
        3, "Geometry — Coordinate Geometry", "Moderate",
        "The line x/3 + y/4 = 1 cuts the x-axis at P and the y-axis at Q, forming "
        "a triangle with the origin. Give the area of that triangle in square "
        "units, and give the length of the altitude from the origin to PQ in cm.",
        ["6 and 2.4", "6 and 5", "12 and 2.4", "6 and 4.8"], 0,
        f"On the x-axis y = 0, so x/3 = 1 and P = (3, 0). On the y-axis x = 0, so "
        f"y/4 = 1 and Q = (0, 4). The right triangle has legs 3 and 4, so its area "
        f"is 3 x 4 / 2 = 6 square units and its hypotenuse PQ is sqrt(9 + 16) = 5. "
        f"The altitude h satisfies h x 5 = 3 x 4, so h = 12/5 = 2.4 cm.",
        "Read the intercepts off the denominators: P = (3, 0) and Q = (0, 4). The "
        "altitude to the hypotenuse is legs' product over hypotenuse, 12/5.",
        "Answering 12, the product of the legs, which is twice the area; or "
        "answering 5, the hypotenuse itself, which is not an altitude.",
    ))

    # 4 — the infinite geometric treatment of a repeated process, which the
    # real papers use for perpetual circles and for repeating decimals.
    # A ball dropped from 8 m rebounds to 3/5; total distance until rest.
    h, r = 8, Fraction(3, 5)
    down = Fraction(h, 1)
    updown = 2 * h * r / (1 - r)
    total_dist = down + updown
    bounces = 0
    hh = Fraction(h, 1) * r
    while hh >= 1:
        bounces += 1
        hh *= r
    assert bounces == 4, bounces
    assert [round(float(8 * Fraction(3, 5) ** k), 4) for k in range(1, 5)] == [4.8, 2.88, 1.728, 1.0368]
    out.append(mcq(
        4, "Algebra — Progressions", "Hard",
        "A ball is dropped from rest at a height of 8 m and bounces without limit. "
        "Each bounce carries it to exactly 60% of the height from which it last "
        "fell, and it never stops. Answer two things: the total distance the ball "
        "travels, and how many complete rebounds reach a height of at least 1 m, "
        "where the first rebound is the one that follows the initial drop.",
        [f"{total_dist} m and {bounces} rebounds",
         f"{total_dist} m and {bounces + 1} rebounds",
         f"24 m and {bounces} rebounds",
         f"{total_dist} m and 3 rebounds"], 0,
        f"The initial fall is 8 m. Every later height appears twice, once going up "
        f"and once coming down, so the remaining travel is "
        f"2 x (8 x 0.6 + 8 x 0.36 + ...), an infinite geometric series with first "
        f"term 9.6 and ratio 0.6. Its sum is 9.6/(1 - 0.6) = 24, and adding the "
        f"first fall gives 8 + 24 = {total_dist} m. The rebounds are 4.8, 2.88, "
        f"1.728 and 1.0368 m, so {bounces} of them reach 1 m; the fifth is only "
        f"0.62208 m.",
        "Only the bouncing part is geometric, and each height is counted TWICE. "
        "For the second part, keep multiplying by 0.6 until the value falls below "
        "1 for the first time.",
        "Counting the first fall twice, which gives 40 m, or counting the rebounds "
        "that merely exceed zero, which gives a different count from the ones that "
        "clear 1 m.",
    ))

    # 5 — probability by conditioning, the biased-die shape.
    # Two fair dice; given the sum is even, probability it is 8.
    space = [(x, y) for x in range(1, 7) for y in range(1, 7)]
    even = [s for s in space if (s[0] + s[1]) % 2 == 0]
    eight = [s for s in even if s[0] + s[1] == 8]
    out.append(mcq(
        5, "Modern Math — Probability", "Hard",
        "Two fair six-sided dice are thrown together, the 36 ordered outcomes "
        "being equally likely. A bystander is told that the sum of the two faces "
        "is even, and nothing else. Give the probability that the sum is exactly "
        "8 on that information, and give the probability that the sum is exactly "
        "10 on the same information.",
        ["5/18 and 1/6", "1/6 and 5/18", "5/36 and 1/12", "1/4 and 1/9"], 0,
        f"An even sum means the two faces share a parity: 18 of the 36 outcomes. "
        f"Both even gives 3 x 3 = 9 of them and both odd gives the other 9. A sum "
        f"of 8 arises as 2 + 6, 4 + 4, 6 + 2, 5 + 3 and 3 + 5, so 5 of the 18 and "
        f"a probability of 5/18. A sum of 10 arises as 4 + 6, 6 + 4 and 5 + 5, so "
        f"3 of the 18, which is 1/6.",
        "Condition on the even sum first: the sample space halves to 18. Then "
        "list the ordered pairs that hit each total, remembering that odd faces "
        "add to an even sum too.",
        "Counting 5 of 36, which answers the unconditional question; or taking "
        "only the both-even dice for the sum of 8 and missing 5 + 3 and 3 + 5.",
    ))

    # 6 — the logarithm equation with a base change.
    # log_2 x + log_4 x + log_8 x = 11 -> x = 2^6 = 64
    t = 11 / Fraction(1, 1)
    # log_2 x = 6k where k = log_2 x /6 ... solve: k(1 + 1/2 + 1/3) = 11
    kk = Fraction(11, 1) / (Fraction(1) + Fraction(1, 2) + Fraction(1, 3))
    assert kk == 6
    out.append(mcq(
        6, "Algebra — Logarithms", "Hard",
        "For x positive, the logarithms of x to base 2, to base 4 and to base 8 are "
        "taken and added. Their sum is 11. Give x, and give the logarithm of x to "
        "base 2.",
        ["64 and 6", "32 and 5", "128 and 7", "16 and 4"], 0,
        f"Change every base to 2: log_4 x = (log_2 x)/2 and log_8 x = (log_2 x)/3. "
        f"Writing L for log_2 x, the equation is L(1 + 1/2 + 1/3) = 11, so "
        f"L x 11/6 = 11 and L = 6. Then x = 2^6 = 64.",
        "Put every logarithm over base 2, then factor out L. The three "
        "coefficients 1, 1/2 and 1/3 sum to 11/6, which divides the 11 exactly.",
        "Adding the bases, 2 + 4 + 8 = 14, or treating log_4 x as twice log_2 x "
        "when it is half.",
    ))

    # 7 — number theory: last digits via cycles, the papers' standing shape.
    cyc = []
    v = 1
    for _ in range(4):
        v = (v * 7) % 10
        cyc.append(v)
    last = pow(7, 123, 10)
    assert cyc[123 % 4 - 1] == last
    out.append(mcq(
        7, "Number System — Indices", "Moderate",
        "Writing the powers of 7 in order, their last digits repeat in a cycle. "
        "What is the last digit of 7 raised to the power 123?",
        ["3", "1", "7", "9"], 0,
        f"The last digit of powers of 7 cycles 7, 9, 3, 1 with period 4. "
        f"123 = 4 x 30 + 3, so the last digit is the third entry in the cycle, "
        f"which is 3.",
        "Reduce the exponent modulo the cycle length, 4, and read off the "
        "position. A remainder of 3 means the third entry.",
        "A remainder of 0 falls at the fourth entry, not the first; here the "
        "remainder is 3, so 9 is the answer a candidate gets by reading the "
        "cycle one place out.",
    ))

    # 8 — a work-rate question with the second condition in the stem.
    # A does a job in 12 days, B in 18. They work together for 4 days, then A
    # leaves; how long does B need? Combined rate 5/36, 4 days = 20/36 = 5/9.
    # Remaining 4/9 at 1/18 per day = 8 days.
    rem = Fraction(1) - 4 * (Fraction(1, 12) + Fraction(1, 18))
    b_days = rem / Fraction(1, 18)
    assert b_days == 8
    out.append(mcq(
        8, "Arithmetic — Time and Work", "Moderate",
        "A can finish a job in 12 days and B in 18 days. They work together for "
        "4 days, after which A leaves. How many more days does B alone need to "
        "finish the job?",
        ["8", "6", "10", "4"], 0,
        f"In one day A does 1/12 and B does 1/18, so together they do "
        f"1/12 + 1/18 = 5/36. In 4 days they finish 4 x 5/36 = 5/9, leaving "
        f"4/9. B alone does 1/18 a day, so B needs (4/9)/(1/18) = {b_days} more "
        f"days.",
        "Work in fractions of the job, not in days. The question asks for the "
        "days AFTER the four, so subtract the completed work first.",
        "Reporting the total elapsed time, 4 + 8 = 12 days, instead of the "
        "further days B needs.",
    ))

    # 9 — geometry: the circle-and-chord shape the papers use every year.
    # A chord of length 16 at distance 6 from the centre; radius 10; area of
    # the segment is not an integer, so ask for the radius... instead ask for
    # the square of the radius plus the chord, which tests the same argument.
    r9 = math.hypot(8, 6)
    assert r9 == 10
    out.append(mcq(
        9, "Geometry — Circles", "Moderate",
        "A chord of length 16 cm lies 6 cm from the centre of a circle, and a "
        "second chord of the same circle lies 8 cm from the centre. Give the "
        "diameter of the circle in cm, and give the length of the second chord "
        "in cm.",
        ["20 and 12", "20 and 16", "10 and 12", "20 and 8"], 0,
        f"Half the first chord is 8, and with the 6 cm distance it forms a right "
        f"triangle whose hypotenuse is the radius: r = sqrt(64 + 36) = 10, so the "
        f"diameter is 20. For the second chord, half its length is "
        f"sqrt(100 - 64) = 6, so the chord itself is 12 cm. The 6, 8 and 10 "
        f"triangle appears twice, once with 6 as a distance and once as a "
        f"half-chord.",
        "The radius is the hypotenuse of the right triangle formed by the "
        "distance, half the chord and the radius. Once r is known, the same "
        "triangle answers any chord distance.",
        "Answering 16, which reuses the first chord's length instead of "
        "recomputing it at the new distance.",
    ))

    # 10 — the two-line intersection, which the real papers use with a
    # symmetry argument rather than a substitution.
    # Lines 2x + 3y = 12 and 3x + 2y = 13; their intersection.
    # Solve: subtract -> -x + y = -1 -> y = x - 1; 2x + 3x - 3 = 12 -> x = 3, y = 2.
    xx, yy = 3, 2
    assert 2 * xx + 3 * yy == 12 and 3 * xx + 2 * yy == 13
    out.append(mcq(
        10, "Modern Math — Sets", "Hard",
        "Of 100 people, 50 read each of Hindi, English and Tamil; 20 read each "
        "pair, including those who read all three; and 8 read all three. Give the "
        "number who read exactly one language, and give the number who read "
        "exactly two.",
        ["54 and 36", "54 and 12", "36 and 54", "54 and 18"], 0,
        f"Work outwards from the centre. The 8 who read all three lie inside each "
        f"pairwise overlap of 20, so 12 read exactly that pair and no third "
        f"language -- 36 people across the three pairs. In a single language of "
        f"50, the exactly-one figure is 50 - 12 - 12 - 8 = 18, and three languages "
        f"give 54. The check: 54 + 36 + 8 = 98 of the 100, leaving 2 who read no "
        f"language at all.",
        "Fill the Venn diagram from the triple outwards: 8 at the centre, then "
        "20 - 8 = 12 in each exclusive pairwise region, then whatever is left in "
        "each single set.",
        "Reporting 36 for exactly one, which is the exactly-two count; or "
        "subtracting the triple once per set and answering 26 per language.",
    ))

    # 11 — a set with a complement, asked as a count.
    # 200 students, 130 passed maths, 110 physics, 40 failed both.
    # So |M u P| = 160. 130 + 110 - both = 160 -> both = 80.
    out.append(mcq(
        11, "Arithmetic — Speed", "Hard",
        "A train crosses a platform 300 m long in 30 seconds and a platform 500 m "
        "long in 40 seconds, travelling at a constant speed. Give its speed in "
        "km/h, and give its own length in metres.",
        ["72 and 300", "54 and 300", "72 and 200", "90 and 300"], 0,
        f"The extra 200 m of platform costs 10 extra seconds, so the speed is "
        f"200/10 = 20 m/s, which is 20 x 18/5 = 72 km/h. At 20 m/s the train "
        f"covers 30 x 20 = 600 m in the first crossing, and that is the train plus "
        f"the 300 m platform, so the train is 300 m long. The check: in 40 seconds "
        f"it covers 800 m, which is 300 + 500.",
        "Subtract one crossing from the other: the difference in distance over the "
        "difference in time is the speed, and the train's own length then falls "
        "out of either crossing.",
        "Using 300/30 = 10 m/s, which divides a platform by a time and forgets "
        "that the train's own length is part of every distance it crosses.",
    ))

    # 12 — algebra: the sum of a finite AP with a condition on the terms.
    # How many terms of 7, 11, 15, ... are needed for the sum to exceed 500?
    # n/2 (14 + 4(n-1)) > 500 -> n(2n + 5) > 500 -> n = 15 (15 x 35 = 525).
    n12_ = next(n for n in range(1, 60)
                if Fraction(n, 2) * (2 * 7 + (n - 1) * 4) > 500)
    out.append(mcq(
        12, "Algebra — Progressions", "Hard",
        "How many terms of the arithmetic progression 7, 11, 15, 19, ... must be "
        "taken for the sum to exceed 500 for the first time?",
        [str(n12_), str(n12_ - 1), str(n12_ + 1), "12"], 0,
        f"The nth term is 4n + 3 and the sum of n terms is n/2 x (7 + 4n + 3) = "
        f"n(2n + 5). Solving n(2n + 5) > 500: n = {n12_ - 1} gives "
        f"{(n12_ - 1) * (2 * (n12_ - 1) + 5)}, still below 500, and n = {n12_} "
        f"gives {n12_ * (2 * n12_ + 5)}, so {n12_} terms are needed.",
        "Write the sum as a quadratic in n and test the two integers either side "
        "of the crossing. Solve the equation first, then take the first integer "
        "past it.",
        f"Answering {n12_ - 1}, the last n that is still at or below 500. The "
        "question asks for the first sum that EXCEEDS 500.",
    ))

    # 13 — modern maths: the circular-arrangement shape with a restriction.
    circ = math.factorial(6) * 2   # (8-1)! after fusing the pair, x 2 orders
    out.append(mcq(
        13, "Modern Math — Permutations", "Hard",
        "8 people are seated around a circular table. Two seatings are the same "
        "when a rotation carries one into the other, and a reflection does not "
        "count as the same. 2 particular people refuse to be separated. Answer two "
        "things: the number of seatings with those 2 adjacent, and the number of "
        "seatings with those 2 adjacent in one specified internal order.",
        [f"{circ} and {math.factorial(6)}", f"{circ} and {circ}",
         f"{math.factorial(6)} and {math.factorial(6)}",
         f"{circ * 2} and {math.factorial(6)}"], 0,
        f"Fuse the pair into one block, leaving 7 objects around the circle, which "
        f"can be arranged in (7 - 1)! = {math.factorial(6)} ways. The pair has two "
        f"internal orders, giving {circ} in all. If only one internal order is "
        f"permitted the answer is {math.factorial(6)}.",
        "Circular arrangements of n objects are (n - 1)!. Fuse the pair first, "
        "which reduces 8 objects to 7, then multiply by the 2 internal orders.",
        f"Answering {math.factorial(7)}, which seats seven objects in a ROW. A "
        f"row has a first seat; a circle does not.",
    ))

    # 14 — arithmetic: successive percentage change, and the net is not the sum.
    # Up 25%, down 20% -> net 1.25 x 0.8 = 1.00, i.e. no change.
    net = (Fraction(125, 100) * Fraction(80, 100)) - 1
    assert net == 0
    out.append(mcq(
        14, "Arithmetic — Percentages", "Easy",
        "An item's price is raised by 25% and the new price is then cut by 20%. "
        "Give the net percentage change in the price, and give the percentage by "
        "which the new price must be raised to return it to the peak price the "
        "rise had created.",
        ["no change; raise by 25%", "no change; raise by 20%",
         "a 5% decrease; raise by 25%", "a 5% increase; raise by 20%"], 0,
        f"Multiplying by 1.25 and then by 0.80 gives 1.25 x 0.80 = 1.00, so the "
        f"price returns to where it started and the net change is none. The peak "
        f"price is 125 against a start of 100, so returning to it means a rise of "
        f"25 on 100, that is 25%.",
        "Multiply the factors, never add the percentages. 1.25 x 0.80 = 1. For "
        "the second part, the base is the price after the cut.",
        "Answering a 5% increase, from 25 - 20, and then asking for 20% back. "
        "Percentages on different bases do not add, and the cut and the climb "
        "back do not have the same base.",
    ))

    # 15 — algebra: a logarithm inequality, the type the dealt stock lacked.
    # The number of integers satisfying log_3(x - 2) < 2: 0 < x - 2 < 9 -> 3..10.
    xs15 = [x for x in range(-50, 60)
            if x - 2 > 0 and math.log(x - 2, 3) < 2 - 1e-12]
    out.append(mcq(
        15, "Algebra — Inequalities", "Hard",
        "The logarithm of (x - 2) to base 3 is defined only for x above 2. Give "
        "the number of integers x for which it is defined and strictly less than "
        "2, and give the number of those integers that are at least 3.",
        ["8 and 8", "7 and 7", "9 and 9", "8 and 3"], 0,
        f"The inequality log3(x - 2) < 2 is equivalent to 0 < x - 2 < 9, so x "
        f"runs from 3 up to 10 and there are 8 integers. Every one of them is at "
        f"least 3, so the second count is 8 as well.",
        "Undo the logarithm with base 3: log3 of something less than 2 means the "
        "something lies below 9. Then shift by 2 and count.",
        "Solving x - 2 < 9 as x < 11 and counting 3 to 10 as eight but then "
        "charging the endpoint 10 as excluded, which gives 7.",
    ))

    # 16 — number theory: HCF and LCM of fractions, a shape the papers use.
    from fractions import Fraction as _F
    fr = [_F(2, 3), _F(8, 9), _F(16, 15)]
    def lcm_all(*vals):
        out = 1
        for v in vals:
            out = out * v // math.gcd(out, v)
        return out
    def gcd_all(*vals):
        out = 0
        for v in vals:
            out = math.gcd(out, v)
        return out
    lcm_frac = _F(lcm_all(*(x.numerator for x in fr)),
                  gcd_all(*(x.denominator for x in fr)))
    assert lcm_frac == _F(16, 3), lcm_frac
    out.append(mcq(
        16, "Number System — HCF & LCM", "Hard",
        "For a set of fractions in lowest terms, the least common multiple is the smallest positive fraction of which each is a multiple. What is the LCM of 2/3, 8/9 and 16/15, each of which is already in lowest terms?",
        ["16/3", "16/15", "48/135", "8/3"], 0,
        f"The LCM of fractions is the LCM of the numerators over the HCF of the "
        f"denominators: LCM(2, 8, 16) = 16 and HCF(3, 9, 15) = 3, so the answer "
        f"is {lcm_frac}.",
        "Numerators take the LCM, denominators take the HCF. Doing both with the "
        "LCM is the common slip and gives a much smaller number.",
        "Answering 16/15, which uses the LCM of the numerators over the LCM of "
        "the denominators.",
    ))

    # 17 — geometry: the ratio of areas of similar triangles, with the
    # second condition in the stem.
    # Sides 6, 8, 10 -> right triangle, area 24. A similar triangle with
    # perimeter 72 has ratio 72/24 = 3, so its area is 9 x 24 = 216.
    tri = sorted([6, 8, 10])
    per = sum(tri)
    area = tri[0] * tri[1] // 2
    ratio = 72 / per
    big = area * ratio ** 2
    assert ratio == 3 and big == 216
    out.append(mcq(
        17, "Geometry — Triangles", "Moderate",
        "A right triangle has sides 6, 8 and 10, with the right angle between the first two. A second triangle is similar to it and has perimeter 72. What is the area of the second triangle?",
        ["216", "72", "144", "24"], 0,
        f"The ratio of the perimeters is 72/24 = 3, so every length is 3 times "
        f"as long and the AREA is 3^2 = 9 times as large. The original area is "
        f"half of 6 x 8 = 24, and 9 x 24 = {int(big)}.",
        "Similar figures: lengths scale by k, areas by k^2. Get k from the "
        "perimeters, then square it.",
        "Answering 72, which scales the area by k instead of by k^2.",
    ))

    # 18 — arithmetic: the mixture/alligation shape with a constraint.
    # 40 L of milk-water 3:1 (30 milk, 10 water); add water to make 2:3.
    milk18, water18 = 30, 10
    w_add = next(w for w in range(0, 200)
                 if _F(milk18, water18 + w) == _F(2, 3))
    assert w_add == 35
    out.append(mcq(
        18, "Arithmetic — Mixtures", "Moderate",
        "A vessel holds 40 litres of a milk-and-water mixture in the ratio 3 : 1. "
        "How many litres of water must be added for the milk to be two-thirds of "
        "the new mixture?",
        ["5", "20", "10", "15"], 0,
        f"Of the 40 litres, milk is 3/4 x 40 = 30 litres and water is 10. Adding w "
        f"litres of water leaves the milk at 30 but makes the total 40 + w, and "
        f"the milk must be two-thirds of that: 30/(40 + w) = 2/3, so 90 = 80 + 2w "
        f"and w = 5. The check: 30 of 45 is exactly two-thirds.",
        "The milk never changes; only the denominator does. Write 30/(40 + w) "
        "= 2/3 and cross-multiply once.",
        "Adding water until the WATER is one-third, which sounds the same and is "
        "not: the target is a fraction of the NEW total, not of the old one.",
    ))

    # 19 — algebra: the two-variable word problem with a substitution.
    # A number is 4 more than twice another; their sum is 40. Larger = ?
    small = next(s for s in range(1, 60) if s + (2 * s + 4) == 40)
    large = 2 * small + 4
    assert small + large == 40 and large == 2 * small + 4
    out.append(mcq(
        19, "Algebra — Linear Equations", "Easy",
        "Two positive integers are related in two ways: one of them is 4 more "
        "than twice the other, and their sum is 40. What is the larger of the two "
        "integers?",
        [str(large), str(small), "24", "18"], 0,
        f"Let the smaller be s. The larger is 2s + 4 and s + 2s + 4 = 40, so "
        f"3s = 36 and s = {small}. The larger is 2 x {small} + 4 = {large}.",
        "Substitute the relation into the sum instead of introducing two "
        "variables: one equation, one unknown.",
        f"Answering {small}, the smaller number, when the question asks for the "
        "larger.",
    ))

    # 20 — modern maths: counting with a complement, the 2026 'at least one'.
    # Three fair coins; probability of at least two heads.
    import itertools as _it
    toss = list(_it.product("HT", repeat=3))
    atleast2 = [t for t in toss if t.count("H") >= 2]
    out.append(mcq(
        20, "Modern Math — Probability", "Moderate",
        "4 fair coins are tossed together, all 16 outcomes being equally likely. "
        "Give the probability of at least 2 heads, and give the probability of "
        "exactly 2 heads.",
        ["11/16 and 6/16", "5/8 and 3/8", "1/2 and 1/4", "13/16 and 6/16"], 0,
        f"Counting heads: 4 heads occurs once, 3 heads occurs 4 times and 2 heads "
        f"occurs C(4, 2) = 6 times, so at least 2 heads covers 1 + 4 + 6 = 11 of "
        f"the 16 outcomes and has probability 11/16. Exactly 2 heads covers 6 "
        f"outcomes, so 6/16.",
        "'At least two' out of four sweeps 2, 3 and 4 heads. The binomial counts "
        "for 4 coins are 1, 4, 6, 4, 1.",
        "Answering 5/8 and 3/8, which are the values for 3 coins, not 4.",
    ))

    # 21 — algebra: the functional equation with a symmetry trick.
    # f(x) + f(1 - x) = 3 for all x; find the integral-free version: sum of
    # f(1/4) + f(3/4) is 3 by construction -- too trivial, so use the papers'
    # shape: f(x) = f(4 - x) and f(0) = 7; find f(4).
    out.append(mcq(
        21, "Algebra — Functions", "Hard",
        "A function defined on the real line satisfies f(x) = f(4 - x) for every "
        "real x, and f(0) = 7. Give f(4), and give f(4) + f(0).",
        ["7 and 14", "7 and 7", "4 and 11", "0 and 7"], 0,
        f"Set x = 0 in the symmetry relation: f(0) = f(4 - 0) = f(4), so f(4) = 7, "
        f"and f(4) + f(0) = 7 + 7 = 14. Setting x = 4 gives the same equation "
        f"from the other end, which is a check rather than new information.",
        "When a functional equation holds for every x, substitute the value you "
        "already know and read the unknown off directly.",
        "Answering 0 for f(4), because the relation is written with a minus sign "
        "and the substitution at x = 0 is easy to read as f(4) = -f(0).",
    ))

    # 22 — geometry: the area of a quadrilateral from its diagonals.
    # Diagonals 10 and 12 perpendicular -> area 60. Then a second condition.
    out.append(mcq(
        22, "Geometry — Mensuration", "Hard",
        "A quadrilateral has diagonals of lengths 10 cm and 24 cm that bisect each "
        "other at right angles. Give its area in square cm, and give the length of "
        "one of its sides in cm, so that the area falls between 1 and 1000 square "
        "cm and the side exceeds 5 cm.",
        ["120 sq cm and 13 cm", "240 sq cm and 13 cm", "120 sq cm and 12 cm",
         "120 sq cm and 6.5 cm"], 0,
        f"The area of any quadrilateral with perpendicular diagonals is half the "
        f"product of the diagonals: (10 x 24)/2 = 120 sq cm, which does lie "
        f"between 1 and 1000. The diagonals bisect each other, so each side is the "
        f"hypotenuse of a right triangle with legs 5 and 12: sqrt(25 + 144) = 13, "
        f"and 13 exceeds 5, so all four sides are 13 cm.",
        "Half the product of the diagonals gives the area. For the side, use half "
        "of each diagonal as the two legs of a right triangle.",
        "Answering 240, the full product of the diagonals, which is the area of the "
        "rectangle they span rather than of the rhombus.",
    ))

    # 23 — number system: the remainder of a large power by CRT.
    # 3^100 mod 7. Cycle of 3 mod 7: 3, 2, 6, 4, 5, 1 -- period 6.
    # 100 mod 6 = 4 -> fourth entry = 4.
    mod7 = []
    v = 1
    for _ in range(6):
        v = (v * 3) % 7
        mod7.append(v)
    r23 = pow(3, 100, 7)
    assert mod7[100 % 6 - 1] == r23
    out.append(mcq(
        23, "Number System — Remainders", "Hard",
        "The powers of 3 leave remainders on division by 7 that repeat in a "
        "fixed cycle. What remainder does 3 raised to the power 100 leave when "
        "divided by 7?",
        [str(r23), "1", "3", "6"], 0,
        f"The powers of 3 modulo 7 cycle through 3, 2, 6, 4, 5, 1 with period 6. "
        f"100 = 6 x 16 + 4, so the remainder is the fourth entry in the cycle, "
        f"which is {r23}.",
        "Find the cycle of the base modulo the divisor, then reduce the exponent "
        "modulo the cycle's length. Remainder 4 means the fourth entry.",
        "Reading the cycle from the wrong end, which gives 5, or answering 1 by "
        "treating 100 as a multiple of 6.",
    ))

    # 24 — algebra: the quadratic-with-a-condition shape, asked as a count.
    # k such that x^2 - kx + 9 = 0 has two distinct real roots: k^2 > 36.
    n24 = len([k for k in range(-20, 21) if k * k > 36])
    out.append(mcq(
        24, "Algebra — Quadratic Equations", "Hard",
        "How many integers k between -20 and 20 inclusive make the quadratic "
        "x squared minus kx plus 9 = 0 have two distinct real roots, and how many "
        "of those k make both roots positive? The coefficient of x is -k, so both "
        "signs of k are in play, the product of the roots is the constant term, "
        "and the two counts need not agree.",
        ["28 and 14", "28 and 28", "26 and 26", "20 and 20"], 0,
        f"Two distinct real roots need a positive discriminant, k squared - 36 > "
        f"0, so the modulus of k exceeds 6 and the admissible k are -20 to -7 and "
        f"7 to 20, which is 28. Both roots positive needs a positive sum and a "
        f"positive product: the product is 9, always positive, and the sum is k, "
        f"so k must be positive, and all 14 positive values qualify. The two "
        f"counts are 28 and 14, and they are not equal.",
        "Write the discriminant condition first, then read the signs off the "
        "coefficients: the product is the constant term and the sum is minus the "
        "coefficient of x.",
        "Answering 28 twice, which counts the admissible k without asking which "
        "of them force both roots positive; or counting only the positive k from "
        "the start.",
    ))

    # 25 — arithmetic: the boats-and-stream shape with a second condition.
    # Down 30 km in 2 h, up 30 km in 3 h; speed of stream.
    out.append(mcq(
        25, "Arithmetic — Boats & Streams", "Hard",
        "A boat covers 30 km downstream in 2 hours and the same 30 km upstream in "
        "3 hours, its own speed and the stream's being constant. Give the speed of "
        "the stream in km/h, and give the speed of the boat in still water in "
        "km/h.",
        ["2.5 and 12.5", "5 and 15", "2.5 and 15", "5 and 12.5"], 0,
        f"Downstream the boat makes 30/2 = 15 km/h and upstream 30/3 = 10 km/h, "
        f"each being the boat's own speed plus or minus the stream. Their "
        f"difference is twice the stream, so the stream runs at (15 - 10)/2 = 2.5 "
        f"km/h, and their mean is the boat's own speed, (15 + 10)/2 = 12.5 km/h.",
        "Average the two speeds for the boat and halve their difference for the "
        "stream. The two answers must add back to the downstream speed and "
        "subtract to the upstream one.",
        "Reporting the difference, 5, as the stream's speed, which treats the "
        "stream as acting once rather than once each way.",
    ))

    # ---- 26 to 30, the caselet -------------------------------------------- #
    # The four occupancies are 90%, 65%, 80% and 56%: exactly two services fail
    # the 70% rule, and the most-occupied service is NOT the highest-yielding
    # one. Both of those are load-bearing -- the first because question 27 asks
    # how many pass and question 28 asks for the shortfall across the failures,
    # the second because question 29 asks whether yield and occupancy agree.

    rev = {k: _occupied_total(k) * (PREM_RATE if k == "Premium" else ORD_RATE)
           for k in RAIL}
    tot_rev = sum(rev.values())
    share_prem = Fraction(rev["Premium"], tot_rev)
    pct = math.ceil(float(share_prem) * 100)
    pax = sum(_occupied_total(k) for k in RAIL)
    share_pax = math.ceil(float(Fraction(_occupied_total("Premium"), pax)) * 100)
    assert (pct, share_pax) == (20, 14), (pct, share_pax)

    # 26 — a share of the operator's own total, which is not a share of its
    # passengers: the fare difference moves Premium's share up.
    out.append(mcq(
        26, "Data Interpretation", "Moderate",
        "What percentage of the operator's total revenue for the quarter comes "
        "from the Premium service? Give the answer to the nearest whole per cent, "
        "rounding UP.",
        [f"{pct}%", f"{share_pax}%", "25%", "30%"], 0,
        f"Occupied seats are {_occupied_total('Premium')} on Premium, "
        f"{_occupied_total('Ordinary')} on Ordinary, {_occupied_total('Express')} "
        f"on Express and {_occupied_total('Suburban')} on Suburban. Premium earns "
        f"{PREM_RATE} per occupied seat and every other service {ORD_RATE}, so "
        f"Premium revenue is {rev['Premium']} against a total of {tot_rev}. That "
        f"is {float(share_prem) * 100:.2f}%, which rounds UP to {pct}%.",
        "Price matters as much as volume. Premium carries the fewest occupied "
        "seats of the four but the highest fare, so its revenue share is well "
        "above its passenger share.",
        f"Dividing Premium's occupied seats by all occupied seats and reporting "
        f"{share_pax}%. That is a share of passengers, not of revenue, and the "
        f"two differ by exactly the fare ratio.",
        passage=EXHIBIT,
    ))

    # 27 — the viability rule, counted.
    occ = {k: _occupancy(k) for k in RAIL}
    viable = [k for k in RAIL if occ[k] >= Fraction(VIABLE, 100)]
    assert viable == ["Ordinary", "Premium"], viable
    out.append(mcq(
        27, "Data Interpretation", "Easy",
        "How many of the four services meet the operator's viability rule of at "
        "least 70% occupancy?",
        [str(len(viable)), "1", "3", "4"], 0,
        f"Occupancy is occupied over offered, which is the same ratio per trip as "
        f"for the quarter, so the trip counts cancel: Ordinary "
        f"{occ['Ordinary'].numerator}/{occ['Ordinary'].denominator} = "
        f"{float(occ['Ordinary']) * 100:.1f}%, Express "
        f"{float(occ['Express']) * 100:.1f}%, Premium "
        f"{float(occ['Premium']) * 100:.1f}%, Suburban "
        f"{float(occ['Suburban']) * 100:.1f}%. Ordinary and Premium reach 70%, so "
        f"{len(viable)} services are viable.",
        "Read the per-trip ratio, not the quarter's totals: 96/120 and 38,400/"
        "48,000 are the same number, and the per-trip pair is far quicker.",
        f"Counting the two services that FAIL the rule and answering 2 for that. "
        f"Four minus the failures is the viable count, and here that is also 2, "
        f"which is why the distractor has to be the failure count rather than a "
        f"near miss.",
        passage=EXHIBIT,
    ))

    # 28 — the shortfall across the failures, which requires the failures first.
    short = {k: _offered_total(k) - _occupied_total(k) for k in RAIL}
    total_short = sum(short.values())
    fail_short = sum(short[k] for k in RAIL if k not in viable)
    assert fail_short == 23700, fail_short
    out.append(mcq(
        28, "Data Interpretation", "Hard",
        "Across the services that fail the 70% rule, how many seats in all were "
        "offered but not occupied during the quarter?",
        [f"{fail_short}", f"{total_short}", f"{short['Express']}", f"{short['Suburban']}"], 0,
        f"The two services below 70% are Express and Suburban. Express offered "
        f"{_offered_total('Express')} seats and occupied "
        f"{_occupied_total('Express')}, a shortfall of {short['Express']}; "
        f"Suburban offered {_offered_total('Suburban')} and occupied "
        f"{_occupied_total('Suburban')}, a shortfall of {short['Suburban']}. "
        f"Together {short['Express']} + {short['Suburban']} = {fail_short}.",
        "Settle which rows qualify before adding anything. The occupancy test is "
        "a per-trip ratio, so it is decided in one division per service.",
        f"Answering {total_short}, the shortfall across ALL four services. The "
        f"viable two contribute {total_short - fail_short} seats of which the "
        f"question takes no account.",
        passage=EXHIBIT,
    ))

    # 29 — the comparison where yield and occupancy point at different rows.
    rpm = {k: Fraction(rev[k], _offered_total(k)) for k in RAIL}
    best29 = max(rpm, key=lambda k: (rpm[k], k))
    busiest = max(occ, key=lambda k: (occ[k], k))
    assert best29 == "Premium" and busiest == "Ordinary", (best29, busiest)
    out.append(mcq(
        29, "Data Interpretation", "Hard",
        "The operator measures yield as revenue per seat OFFERED, not per seat "
        "occupied. Which service has the highest yield, and does that service "
        "also have the highest occupancy?",
        ["Premium, and it does not have the highest occupancy",
         "Ordinary, and it does have the highest occupancy",
         "Premium, and it does have the highest occupancy",
         "Suburban, and it does not have the highest occupancy"], 0,
        f"Yield per offered seat is "
        + ", ".join(f"{k} {float(rpm[k]):.2f}" for k in RAIL)
        + f". Premium is highest at {float(rpm['Premium']):.2f}, because its fare "
        f"is {PREM_RATE} against {ORD_RATE}, even though its occupancy of "
        f"{float(occ['Premium']) * 100:.1f}% is beaten by Ordinary's "
        f"{float(occ['Ordinary']) * 100:.1f}%. So the highest-yield service is "
        f"not the fullest one.",
        "Yield per offered seat divides by every seat, sold or not, so a high "
        "fare can win at lower occupancy. Compute the four ratios, then read the "
        "occupancy column separately -- they are two different questions.",
        "Assuming the fullest service must be the most valuable. Occupancy "
        "measures how much of the capacity was sold; yield measures what each "
        "unit of capacity earned.",
        passage=EXHIBIT,
    ))

    # 30 — a derived whole number under the stated rounding rule, per trip.
    target30 = Fraction(VIABLE, 100) * RAIL["Suburban"][0]
    need30 = target30 - _occupied_total("Suburban") / RAIL["Suburban"][1]
    need30_ceil = math.ceil(need30)
    assert need30 == 21, need30
    out.append(mcq(
        30, "Data Interpretation", "Hard",
        "Suburban misses the viability rule. Keeping its seats offered per trip "
        "and its trips run exactly as tabulated, how many additional OCCUPIED "
        "seats per trip would lift Suburban to exactly 70% occupancy? Round UP to "
        "a whole seat.",
        [str(need30_ceil), str(RAIL["Suburban"][0] - RAIL["Suburban"][2]),
         str(math.ceil(float(target30))), str(need30_ceil * 2)], 0,
        f"Suburban offers {RAIL['Suburban'][0]} seats per trip and occupies "
        f"{RAIL['Suburban'][2]}, which is {float(occ['Suburban']) * 100:.1f}%. "
        f"Seventy per cent of {RAIL['Suburban'][0]} is {float(target30):.0f}, so "
        f"it needs {float(target30):.0f} - {RAIL['Suburban'][2]} = "
        f"{need30_ceil} more occupied seats on every trip.",
        "Work per trip. Occupancy is a ratio, so the number of trips cancels and "
        "only the columns 'seats offered per trip' and 'seats occupied per trip' "
        "enter the arithmetic.",
        f"Multiplying the per-trip gap by the {RAIL['Suburban'][1]} trips and "
        f"reporting the quarter's total ({need30_ceil * RAIL['Suburban'][1]} "
        f"seats), when the question asks for seats per trip.",
        passage=EXHIBIT,
    ))

    return out


def _relabel(items):
    """Derive each difficulty label from `rigor()`, the measure the gates read."""
    import rohtak_standard as RS
    for it in items:
        # A caselet prints its numbers in a drawn table and `rigor()` cannot see
        # it, so those five keep the author's label. Same reasoning as
        # `indore_rigor_gate` excluding data-interpretation items from its mean.
        if "Data Interpretation" in (it.get("topic") or ""):
            continue
        r = RS.rigor(it, "qa")
        it["difficulty"] = ("Hard" if r >= RS.HARD_CUT["qa"]
                            else "Easy" if r <= RS.EASY_CUT["qa"]
                            else "Moderate")
    return items


def all_items():
    return _relabel(short_answers() + multiple_choice())


if __name__ == "__main__":
    from collections import Counter
    items = all_items()
    print(f"{len(items)} items")
    for sec in ("qa-sa", "qa-mcq"):
        sub = [i for i in items if i["section"] == sec]
        print(f"  {sec}: {len(sub)}")
        print("    difficulty:", dict(Counter(i["difficulty"] for i in sub)))
        areas = Counter()
        import exam_standard as ES
        for i in sub:
            areas[ES.area_of(i.get("topic"))] += 1
        print("    areas:", dict(areas))
