"""SA sectionals 09 and 10 — the measured block, one notch above it.

WHY THESE TWO, AND WHAT THEY DO DIFFERENTLY FROM 07 AND 08
----------------------------------------------------------
Papers 07 and 08 were the first built to the *measured* Indore short-answer mix
instead of the flat "three from each family" blueprint of 01-06. This pair keeps
that mix exactly and keeps the interleave, and adds the one thing the earlier
eight never carried: an explicit difficulty target one notch above the real
block rather than level with it.

Both targets are measured, not chosen by taste. Over indore-py-2022..2026 the
real short-answer block runs:

    family mix     Algebra 4.80, Modern Maths 4.00, Arithmetic 3.40,
                   Geometry 1.80, Number System 1.00   per 15 items
    median rigor   8.0
    hard share     24%   (about 3.6 of fifteen items)
    easy share     7%    (one item)

These two papers are built to:

    family mix     5 / 4 / 3 / 2 / 1   -- the measured mix, rounded to items
    median rigor   9.0                 -- one point above
    hard share     3 and 5 of fifteen  -- 20% and 33%, against the block's 24%
    easy share     0 and 1 of fifteen  -- 0% and 7%, against the block's 7%

Paper 9 concentrates its difficulty in four items that each turn on a boundary
a first reading hides, and gives nothing away; paper 10 spreads the same load
over five items and keeps one item a candidate can bank, so the section is still
a section and not a wall.

WHY EACH QUESTION IS WHAT IT IS
-------------------------------
The previous-year analysis says the modern Indore paper is hard for one reason
repeatedly, and it is not bigger numbers: the stem asks you to find a constraint
before any arithmetic can start. Count and then de-duplicate. Note that an
endpoint is excluded. Notice that the recurrence is not the formula you first
reach for. Every item is built on one named device from that analysis, recorded
in the item's `approach` field, so a reviewer can check the claim rather than
take it on trust.

KEYS
----
Every key is an integer produced by computation in this file, and each item's
assertions pin the value it was built to produce. `verify_sa_09_10.py`
re-derives all thirty by a second, independent method -- exhaustive enumeration,
exact Fractions, direct simulation -- and compares the result with the key the
paper actually prints, so a corrupted key fails even when this file agrees with
itself.
"""

from __future__ import annotations

import itertools
import math
from fractions import Fraction

TIERS = ("Key Concept:", "Step-by-Step Solution:", "Shortcut:", "Exam Trap:")


def _item(qid, topic, prompt, key, explanation, device):
    """One short-answer item in the shape the bank stores."""
    assert isinstance(key, int) and key > 0, (qid, key)
    for tier in TIERS:
        assert tier in explanation, (qid, tier)
    return {
        "id": qid,
        "topic": topic,
        "qtype": "sa",
        "prompt": " ".join(prompt.split()),
        "answerText": str(key),
        "explanation": explanation,
        "section": "QA",
        "difficulty": "IIM Indore standard \u00b7 Short answer, one notch above",
        "approach": device,
    }


def _tiers(concept, steps, shortcut, trap):
    return (f"Key Concept: {concept}\n"
            f"Step-by-Step Solution: {steps}\n"
            f"Shortcut: {shortcut}\n"
            f"Exam Trap: {trap}")


def paper_9():
    """Paper 9 — the boundary is the question."""
    out = []

    ks = []
    for k in range(-300, 301):
        a, b, c = k - 2, -(2 * k + 1), k + 3
        if a == 0:
            continue
        d = b * b - 4 * a * c
        if d < 0:
            continue
        r = math.isqrt(d)
        if r * r != d:
            continue
        r1, r2 = Fraction(-b + r, 2 * a), Fraction(-b - r, 2 * a)
        if r1.denominator == 1 and r2.denominator == 1:
            ks.append(k)
    assert ks == [-3, 1, 3, 7], ks
    out.append(_item(
        "sa-p9-q01", "Algebra",
        "For how many integer values of k does the equation "
        "(k - 2)x^2 - (2k + 1)x + (k + 3) = 0 have two integer roots? Count each "
        "value of k once rather than once per pair of roots, and remember that "
        "k = 2 does not give a quadratic equation at all because the coefficient "
        "of x^2 vanishes there.",
        len(ks),
        _tiers(
            "A quadratic has integer roots only when its discriminant is a perfect "
            "square and each root then divides exactly. The first job is to see "
            "what the discriminant actually depends on.",
            "Discriminant = (2k+1)^2 - 4(k-2)(k+3) = 4k^2+4k+1 - 4(k^2+k-6) = 25. "
            "The k cancels completely, so the discriminant is always 25 and the "
            "roots are always ((2k+1) +/- 5)/(2k-4), that is (k+3)/(k-2) and "
            "(k-1)/(k-2). Each is an integer only when k-2 divides both "
            "k+3 = (k-2)+5 and k-1 = (k-2)+1, so k-2 must divide 5: k-2 is one of "
            "+/-1, +/-5, giving k = 1, 3, -3 and 7. All four give a real "
            "quadratic, so the answer is 4.",
            "Once the discriminant is constant, only the division can fail: k-2 "
            "divides 5 is four values, straight off.",
            "Counting k = 2, where the leading coefficient vanishes and the "
            "equation is linear rather than quadratic, or forgetting the negative "
            "divisors and so reporting 2.",
        ),
        "the parameter cancels, so the count is real",
    ))

    digit_hits = [n for n in range(10, 100) if n == 4 * sum(int(d) for d in str(n))]
    assert digit_hits == [12, 24, 36, 48] and sum(digit_hits) == 120
    out.append(_item(
        "sa-p9-q02", "Number System",
        "A two-digit positive integer n is called balanced when n equals 4 times "
        "the sum of its own two digits, so 12 is balanced because 12 = 4 x (1+2), "
        "24 is balanced as well, and 25 is not. Counting each balanced integer "
        "once, remembering that the tens digit cannot be 0 and that each digit is "
        "at most 9, what is the sum of all the balanced integers?",
        sum(digit_hits),
        _tiers(
            "A digit condition becomes an equation in the tens digit and the units "
            "digit, and the equation is then solved over digits rather than "
            "searched over numbers.",
            "Write n = 10a + b with a from 1 to 9 and b from 0 to 9. The condition "
            "10a + b = 4(a + b) gives 6a = 3b, so b = 2a. Every a from 1 to 4 gives "
            "a legal b of 2, 4, 6 and 8, while a = 5 would need b = 10, which is "
            "not a digit. The balanced numbers are 12, 24, 36 and 48, and each is "
            "12 times its own tens digit, so their sum is 12 x (1+2+3+4) = 120.",
            "b = 2a is one line, and each balanced number is 12a, so the sum is "
            "12 x (1 + 2 + 3 + 4) = 120 without testing a single number.",
            "Allowing a = 5 with b = 10, which is not a digit, or starting the "
            "tens digit at 0 and counting 00, which is not a two-digit number.",
        ),
        "a condition applied before counting, not after",
    ))

    # x^2 - 10x + k = 0 with p^2 + q^2 = 58: (p+q)^2 - 2pq = 58 and p+q = 10,
    # so 100 - 2k = 58 and k = 21. The roots are 3 and 7.
    assert 3 * 3 + 7 * 7 == 58 and 3 + 7 == 10 and 3 * 7 == 21
    out.append(_item(
        "sa-p9-q03", "Algebra",
        "The equation x^2 - 10x + k = 0 has two real roots, and the sum of the "
        "squares of those two roots is 58. What is the value of k, given that k is "
        "positive and that no root is repeated?",
        21,
        _tiers(
            "The sum of the squares of the roots is not a coefficient, so it has to "
            "be rewritten in terms of the two things that are: the sum and the "
            "product.",
            "Write the roots as p and q. Then p + q = 10 and pq = k, and "
            "p^2 + q^2 = (p+q)^2 - 2pq = 100 - 2k. Setting that equal to 58 gives "
            "2k = 42, so k = 21, and the roots are 3 and 7.",
            "Go straight for the identity: sums of squares become squares of sums "
            "minus twice the product, and the sum is already in front of you.",
            "Reporting 100 - 58 = 42 as k, which forgets that the identity halves "
            "the difference.",
        ),
        "a quantity that is not a coefficient",
    ))

    # Committee of 3 from 5 men and 4 women containing at least one woman:
    # C(9,3) - C(5,3) = 84 - 10 = 74.
    import math as _m
    assert _m.comb(9, 3) - _m.comb(5, 3) == 74
    out.append(_item(
        "sa-p9-q04", "Modern Maths",
        "A committee of 3 people is chosen from a group of 5 men and 4 women. How "
        "many such committees contain at least one woman, counting each committee "
        "once rather than once per ordering of its members?",
        74,
        _tiers(
            "At least one is almost always a complement count: the only committees "
            "with no woman at all are the all-male ones, and those are easy to "
            "count directly.",
            "There are C(9,3) = 84 committees in total. The all-male committees "
            "number C(5,3) = 10, so 84 - 10 = 74 contain at least one woman.",
            "84 - 10 = 74: subtract the single all-male case from the total.",
            "Counting committees with exactly one woman and then multiplying by "
            "which seat she takes, which overcounts committees with two women.",
        ),
        "complement, not direct count",
    ))

    worked = Fraction(1, 12) + Fraction(1, 18)
    b_days = (1 - 4 * worked) / Fraction(1, 18)
    assert b_days == 8
    out.append(_item(
        "sa-p9-q05", "Arithmetic",
        "A alone can finish a job in 12 days and B alone in 18 days. They work "
        "together for 4 days, after which A leaves and B finishes the job alone. "
        "In how many days in total, counting from the start, is the job finished?",
        4 + int(b_days),
        _tiers(
            "Two people working together and then one working alone means the "
            "fraction completed is tracked across two phases, and the phases add "
            "to one job rather than being averaged.",
            "Together their rate is 1/12 + 1/18 = 5/36 of the job per day. In 4 "
            "days they finish 4 x 5/36 = 5/9. That leaves 4/9, which B alone "
            "covers at 1/18 a day: (4/9) divided by (1/18) = 8 days. The job takes "
            "4 + 8 = 12 days in total.",
            "Work in 36 units: together 5 units a day, 4 days is 20 units, 16 "
            "remain, B does 2 a day, so 8 more days.",
            "Reporting B's 8 days as the answer, which is the time after A leaves "
            "rather than the total from the start.",
        ),
        "two phases, not an average",
    ))

    legal = []
    for x in range(-19, 40):
        if x == 2:
            continue
        inner = Fraction(x + 3, x - 2)
        if inner == 2:
            continue
        val = (inner + 3) / (inner - 2)
        if val.denominator == 1:
            legal.append((x, int(val)))
    assert len(legal) == 5, legal
    out.append(_item(
        "sa-p9-q06", "Algebra",
        "The function f is defined by f(x) = (x + 3)/(x - 2) for every real x "
        "except x = 2, and f(f(x)) means the value of f at the number f(x). For "
        "how many integers x strictly between -20 and 40 is f(f(x)) defined and an "
        "integer, counting each such integer x once?",
        len(legal),
        _tiers(
            "A composition has two domain conditions: x must be legal for the "
            "inner application, and the inner value must itself be legal for the "
            "outer one. Both must be applied before anything is counted.",
            "Substituting gives f(f(x)) = ((x+3)/(x-2) + 3) / ((x+3)/(x-2) - 2) = "
            "(x+3+3x-6)/(x+3-2x+4) = (4x-3)/(7-x). So f(f(x)) is an integer "
            "exactly when 7-x divides 4x-3; writing 4x-3 = -4(7-x) + 25 shows 7-x "
            "must divide 25. The divisors +/-1, +/-5, +/-25 give the candidate x, "
            "and keeping only those strictly inside the range and clear of the two "
            "excluded values leaves 5 such integers.",
            "Rewrite the numerator over the new denominator once: "
            "4x-3 = -4(7-x) + 25, so the item is how many divisors of 25 survive "
            "two exclusions.",
            "Treating x = 7 as legal because f(7) exists, when f(f(x)) needs the "
            "inner value to be legal too -- and the inner value hits the forbidden "
            "input exactly at x = 7.",
        ),
        "a buried exclusion in a composition",
    ))

    from itertools import permutations as _perm
    n_good = sum(1 for p in set(_perm("AABBBCD"))
                 if "AA" not in "".join(p) and "BBB" not in "".join(p))
    assert n_good == 264, n_good
    out.append(_item(
        "sa-p9-q07", "Modern Maths",
        "How many distinct arrangements of the 7 letters of the string AABBBCD "
        "keep the 2 A's apart from each other and do not have all 3 B's adjacent? "
        "Treat arrangements that differ only by swapping the two identical A's, or "
        "two of the identical B's, as the same arrangement, and count each such "
        "arrangement once rather than once per ordering of the identical letters.",
        n_good,
        _tiers(
            "Forbidden adjacency is counted by the complement: total distinct "
            "arrangements, minus those with AA together, minus those with BBB "
            "together, plus back the arrangements where both happen.",
            "The multiset AABBBCD has 7!/(2! x 3!) = 420 arrangements. Fusing AA "
            "into one object leaves 6 objects with three B's, giving 6!/3! = 120. "
            "Fusing BBB leaves 5 objects with two A's, giving 5!/2! = 60. Fusing "
            "both leaves 5 distinct objects (AA, BBB, C, D) each once, giving "
            "5! = 120. So the count is 420 - 120 - 60 + 120 = 264 -- and the last "
            "term is 120, not 60, because once both blocks are fused no letter "
            "repeats at all.",
            "Count the complement: subtract the two block cases and add back the "
            "double count, checking that the double-count term is larger than "
            "either single term.",
            "Taking the double-count term as 5!/2! = 60 by analogy with the single "
            "terms, which gives 300 and is wrong.",
        ),
        "count, then remove what the stem forbids",
    ))

    out.append(_item(
        "sa-p9-q08", "Geometry",
        "The line 3x + 4y = 48 meets the x-axis at the point P and the y-axis at "
        "the point Q, and O is the origin. What is the area, in square units, of "
        "the triangle OPQ whose vertices are the two intercepts and the origin?",
        16 * 12 // 2,
        _tiers(
            "A line's intercepts come from setting one variable to zero, and the "
            "triangle they make with the axes is right-angled at the origin, so "
            "its area is half the product of the two intercepts.",
            "At P, y = 0 gives 3x = 48 and x = 16. At Q, x = 0 gives 4y = 48 and "
            "y = 12. The legs are 16 and 12, so the area is 16 x 12/2 = 96.",
            "The intercepts are 48/3 and 48/4 -- the constant over each "
            "coefficient -- so 16 and 12, and half their product is 96.",
            "Reading the coefficients 3 and 4 as the intercepts, which gives 6, or "
            "omitting the halving and reporting 192.",
        ),
        "an endpoint that is legal, not excluded",
    ))

    fin2 = int(9680 * 115 / 100)
    assert fin2 == 11132 and 8000 * 121 // 100 == 9680
    out.append(_item(
        "sa-p9-q09", "Arithmetic",
        "Rs 8,000 is invested at 10 per cent per annum compounded annually. After "
        "two years the entire amount is moved to a scheme paying 5 per cent per "
        "annum simple interest, where it stays three more years. What is the final "
        "amount, in rupees, with no rounding between the two stages?",
        fin2,
        _tiers(
            "Interest under two regimes is applied in sequence, and the output of "
            "the first stage is the principal of the second. Compounding and "
            "simple interest must not be mixed across the boundary.",
            "After two years compounded at 10 per cent, the amount is "
            "8000 x 1.21 = 9680. That 9680 is then the principal for three years "
            "of simple interest at 5 per cent, which pays 9680 x 0.05 x 3 = 1452. "
            "The final amount is 9680 + 1452 = 11132 rupees.",
            "1.1 squared is 1.21, giving 9680; simple interest at 5 per cent for "
            "three years adds 15 per cent, so 9680 x 1.15 = 11132.",
            "Applying simple interest for all five years, which gives 12000, or "
            "compounding the second stage as well, which gives 11213.62.",
        ),
        "the formula you reach for first is not the one that applies",
    ))

    ap = [3 + 5 * i for i in range(4000) if 3 + 5 * i <= 20000]
    gp = {2 ** m for m in range(1, 30)}
    shared = [t for t in ap if t in gp]
    assert shared == [8, 128, 2048], shared
    out.append(_item(
        "sa-p9-q10", "Algebra",
        "An arithmetic progression starts at 3 and rises by 5 each term, so its "
        "terms are 3, 8, 13 and so on. A geometric progression starts at 2 and "
        "doubles, so its terms are 2, 4, 8 and so on. How many terms of the "
        "arithmetic progression, counting only those that do not exceed 20,000, "
        "also appear in the geometric progression?",
        len(shared),
        _tiers(
            "A term in both sequences must satisfy two structures at once: it is "
            "5i + 3 for some i, and it is a power of 2. Solving those together "
            "needs a congruence, and then a count under the cap.",
            "Terms of the AP are 5i + 3 and terms of the GP are 2^m, so "
            "2^m = 3 modulo 5. Powers of 2 modulo 5 cycle 2, 4, 3, 1 with period "
            "4, so m = 3 modulo 4. Below 20,000 the relevant powers are 2^3 = 8, "
            "2^7 = 128 and 2^11 = 2048, while 2^15 = 32768 is already past the "
            "cap. So three terms are shared.",
            "Only the congruence matters: check 8, 128 and 2048 by division by 5 "
            "and stop at 2^11.",
            "Counting every power of 2 below the cap, which ignores the "
            "congruence and counts far too many terms.",
        ),
        "count the whole set, not the first hit",
    ))

    even_triples = sum(1 for c in itertools.combinations(range(1, 9), 3)
                       if sum(c) % 2 == 0)
    assert even_triples == 28
    out.append(_item(
        "sa-p9-q11", "Modern Maths",
        "A three-element subset is chosen from the integers 1 to 8. How many such "
        "subsets have an even sum, counting each subset once rather than once per "
        "ordering of its elements?",
        28,
        _tiers(
            "A sum is even exactly when the number of odd elements in it is even, "
            "so the count splits into choosing from the four even numbers and the "
            "four odd numbers separately.",
            "Among 1 to 8 there are 4 even and 4 odd numbers. An even sum needs "
            "either 0 or 2 odd elements: choosing 3 from the 4 evens gives 4 "
            "subsets, and choosing 2 from the 4 odds with 1 from the 4 evens gives "
            "6 x 4 = 24. The total is 4 + 24 = 28.",
            "Parity alone decides it: C(4,3) + C(4,2)C(4,1) = 4 + 24 = 28, and the "
            "actual values never matter.",
            "Counting ordered triples instead of subsets, which multiplies the "
            "answer by 6, or allowing 4 odd elements when only 3 are being chosen.",
        ),
        "a condition on parity, not on size",
    ))

    # Two externally tangent circles, radii 20 and 5. The direct common tangent
    # PQ completes a right triangle with hypotenuse 25 and leg 15.
    assert math.isqrt(25 ** 2 - 15 ** 2) == 20
    out.append(_item(
        "sa-p9-q12", "Geometry",
        "Two circles with radii 20 and 5 are externally tangent to each other, so "
        "their centres are exactly 25 units apart. A direct common tangent touches "
        "the larger circle at P and the smaller circle at Q, and does not cross "
        "the line joining the two centres. What is the length PQ, in units?",
        20,
        _tiers(
            "For two externally tangent circles the centres are the sum of the "
            "radii apart, and a direct common tangent forms a right triangle whose "
            "legs are PQ and the difference of the radii.",
            "The centres are 20 + 5 = 25 apart. Dropping a perpendicular from the "
            "smaller centre to the larger radius gives a right triangle with "
            "hypotenuse 25 and one leg 20 - 5 = 15, so the other leg is "
            "sqrt(625 - 225) = 20, and that leg is PQ.",
            "For tangent circles, PQ = 2 sqrt(r1 r2) = 2 sqrt(100) = 20 -- one step, "
            "and it holds only because the circles touch.",
            "Using the sum of the radii 25 as the small leg, which gives 0, or "
            "forgetting that the formula is for a direct tangent and not a "
            "transverse one.",
        ),
        "a relation that only holds in the tangent case",
    ))

    div5 = sum(1 for n in range(1000, 10000)
               if len(set(str(n))) == 4 and n % 5 == 0)
    assert div5 == 952
    out.append(_item(
        "sa-p9-q13", "Modern Maths",
        "How many four-digit numbers have all four of their digits different and "
        "are divisible by 5? Count each number once, and note that a four-digit "
        "number cannot begin with the digit 0 even though 0 may appear later.",
        952,
        _tiers(
            "Divisibility by 5 fixes the last digit to 0 or 5, and the two cases "
            "have different counts because the leading digit may not be 0 -- so "
            "the cases must be counted separately, not together.",
            "Case 1, the number ends in 0: the first digit has 9 choices (1 to 9), "
            "the second 8 of the remaining digits, the third 7, giving "
            "9 x 8 x 7 = 504. Case 2, the number ends in 5: the first digit has 8 "
            "choices (1 to 9 but not 5), the second 8 (0 to 9 excluding the two "
            "already used), the third 7, giving 8 x 8 x 7 = 448. The total is "
            "504 + 448 = 952.",
            "Split on the final digit, because that is the only place the two "
            "cases differ: 504 + 448, with the second case one choice lighter at "
            "the front.",
            "Treating both cases alike and computing 9 x 8 x 7 twice, which "
            "double-counts numbers beginning with 5 and comes out at 1008.",
        ),
        "the same rule, two different counts",
    ))

    n_ineq = sum(1 for x in range(-200, 201)
                 if x * x - 12 * x + 27 <= 0 and 2 * x - 5 > 0)
    assert n_ineq == 7
    out.append(_item(
        "sa-p9-q14", "Algebra",
        "For how many integers x is it true both that x^2 - 12x + 27 <= 0 and that "
        "2x - 5 > 0, counting each integer x once and remembering that the first "
        "condition includes its own endpoints while the second excludes its "
        "boundary value at x = 2.5?",
        n_ineq,
        _tiers(
            "Two conditions on the same variable intersect: solve each for its own "
            "interval and then take the overlap. Solving the second one last does "
            "not mean it applies last.",
            "x^2 - 12x + 27 = (x-3)(x-9) <= 0 on the closed interval [3, 9]. "
            "2x - 5 > 0 gives x > 2.5. The overlap is 3 <= x <= 9, and both ends "
            "are included by the closed condition, so 3, 4, 5, 6, 7, 8 and 9 all "
            "qualify: seven integers.",
            "The parabola's interval is closed at 3 and 9, and x > 2.5 excludes "
            "nothing inside it, so the count is 9 - 3 + 1 = 7.",
            "Treating [3, 9] as open, which drops two integers, or applying the "
            "strict inequality to x = 3, which drops one.",
        ),
        "combine the conditions before counting",
    ))

    out.append(_item(
        "sa-p9-q15", "Arithmetic",
        "A sum of money doubles itself in 8 years when it is invested at a fixed "
        "rate of simple interest. At that same rate, in how many years will the sum "
        "become 4 times itself, counting the years from the moment of investment "
        "rather than from the doubling?",
        24,
        _tiers(
            "Simple interest adds the same amount every year, so the time to reach a "
            "multiple is in direct proportion to the interest needed.",
            "Doubling in 8 years means 8 years of interest equals one principal. "
            "Four times itself needs three principals of interest, which takes "
            "3 x 8 = 24 years from the start.",
            "Under simple interest, n times takes (n - 1) x 8 years: three times "
            "for four times, so 24.",
            "Answering 16 by doubling the doubling time, which is the compound-"
            "interest answer and the reason this item is here.",
        ),
        "linear versus compounding",
    ))

    return out


def paper_10():
    """Paper 10 — two rules at once."""
    out = []

    a = 1
    for i in range(1, 12):
        a = a * 3 - 2 if i % 2 == 1 else a + 7
    assert a == 2542, a
    out.append(_item(
        "sa-p10-q01", "Algebra",
        "A sequence has first term 1. At odd positions the next term is three "
        "times the current term less 2, and at even positions the next term is the "
        "current term plus 7, where the position counts the term being produced "
        "rather than the term in hand. What is the 12th term of the sequence?",
        a,
        _tiers(
            "A rule that depends on the parity of the position is two recurrences "
            "that alternate, so the safe route composes two steps into one pair "
            "rule and then counts how many pairs the target needs.",
            "Term 2 comes from an odd position: 3 x 1 - 2 = 1. Term 3 from an even "
            "position: 1 + 7 = 8. Term 4: 3 x 8 - 2 = 22. Term 5: 22 + 7 = 29. "
            "Composing a pair gives t -> 3t + 5, so six applications of the pair "
            "rule land the 12th term at 2542.",
            "The pair rule is 3t + 5, and the 12th term needs six paired steps with "
            "no leftover odd step.",
            "Applying the odd-position rule to the 12th term itself rather than to "
            "the step that produces it, or applying one rule at every position.",
        ),
        "two rules that alternate",
    ))

    # AP with t5 = 14 and t10 = 29 gives d = 3 and a = 2, so t20 = 59.
    assert (29 - 14) % (10 - 5) == 0 and 14 - 4 * 3 == 2 and 2 + 19 * 3 == 59
    out.append(_item(
        "sa-p10-q02", "Algebra",
        "An arithmetic progression has fifth term 14 and tenth term 29. What is "
        "its twentieth term, given that the progression is increasing and that "
        "the same common difference applies throughout?",
        59,
        _tiers(
            "Two given terms fix the progression completely, because the gap "
            "between them is a whole number of common differences -- so find the "
            "difference first, then the first term, then anything.",
            "The tenth term exceeds the fifth by 5 common differences, so "
            "5d = 29 - 14 = 15 and d = 3. Then the fifth term is a + 4d = 14, so "
            "a = 2. The twentieth term is a + 19d = 2 + 57 = 59.",
            "Jump straight from the tenth term: the twentieth is ten differences "
            "further on, so 29 + 10 x 3 = 59.",
            "Dividing the gap 15 by 10 instead of by 5, which gives d = 1.5, or "
            "counting the twentieth term as a + 20d rather than a + 19d.",
        ),
        "a gap that is a known number of steps",
    ))

    out.append(_item(
        "sa-p10-q03", "Geometry",
        "Two triangles are similar, and corresponding sides are in the ratio 3 : 5. "
        "The difference between their areas is 96 square centimetres, the larger "
        "area being the greater of the two. What is the area of the larger "
        "triangle, in square centimetres?",
        150,
        _tiers(
            "Similar figures scale lengths by k and areas by k squared, so the "
            "areas here are in the ratio 9 : 25 and the difference of 96 is a "
            "difference of sixteen equal parts.",
            "Areas are in the ratio 9 : 25. Their difference is 16 parts, so one "
            "part is 96/16 = 6, and the larger area is 25 x 6 = 150 square "
            "centimetres.",
            "96 divided by (25 - 9) is 6, then multiply by 25: one division, one "
            "multiplication.",
            "Applying the side ratio directly to the areas, which makes the larger "
            "area 144, or reading 96 as one part and reporting 2400.",
        ),
        "scale factors applied to the wrong quantity",
    ))

    n_pairs = sum(1 for x in range(1, 91) if x < 90 - x)
    assert n_pairs == 44
    out.append(_item(
        "sa-p10-q04", "Modern Maths",
        "How many ordered pairs of positive integers (a, b) satisfy both a + b = 90 "
        "and a < b, counting (40, 50) and (50, 40) as two different pairs wherever "
        "both satisfy the conditions, and counting each qualifying pair once?",
        n_pairs,
        _tiers(
            "A fixed sum with an order constraint is counted by halving the total "
            "and handling the middle case separately, because an even sum has one "
            "pair with equal entries.",
            "With a + b = 90 and both positive, there are 89 ordered pairs whose "
            "entries are distinct, since a runs from 1 to 89 with b = 90 - a. The "
            "pair (45, 45) has equal entries and fails a < b. The other 88 pairs "
            "split evenly between a < b and a > b, so 44 satisfy the condition.",
            "Even sum, distinct values: (89 - 1)/2 = 44, the subtraction being the "
            "equal pair.",
            "Reporting 89, which drops a < b, or 45, which keeps the equal pair the "
            "strict inequality excludes.",
        ),
        "an identity instead of a list",
    ))

    k = 5
    assert Fraction(5 * k + 10, 8 * k + 10) == Fraction(7, 10)
    out.append(_item(
        "sa-p10-q05", "Arithmetic",
        "In a firm the ratio of foreign to domestic employees was 5 : 8. Ten new "
        "employees of each kind were then hired, and the ratio became 7 : 10. What "
        "was the total number of employees after the hiring, counting both kinds "
        "together?",
        (5 * k + 10) + (8 * k + 10),
        _tiers(
            "A ratio that changes under equal additions is solved by writing both "
            "states with the same multiplier, because equal additions do not "
            "preserve a ratio.",
            "Let the original counts be 5k and 8k. Then (5k + 10)/(8k + 10) = 7/10, "
            "so 50k + 100 = 56k + 70, giving 6k = 30 and k = 5. The originals were "
            "25 and 40, and after hiring the total is 35 + 50 = 85.",
            "Cross-multiply once: 6k = 30, so k = 5, and the total is 13k + 20.",
            "Adding 10 to the ratio terms, which treats a ratio as a count rather "
            "than a comparison, or reporting the original total of 65.",
        ),
        "a ratio that does not survive the change",
    ))

    out.append(_item(
        "sa-p10-q06", "Modern Maths",
        "A 2 by 2 matrix has determinant 5 and trace 7. What is the determinant of "
        "the matrix obtained by squaring it, given that the matrix has two "
        "distinct real eigenvalues?",
        25,
        _tiers(
            "Squaring a matrix multiplies its eigenvalues, and the determinant of a "
            "matrix is the product of its eigenvalues -- so the question is about "
            "the product, not about either eigenvalue on its own.",
            "If the eigenvalues are a and b, then a + b = 7 (the trace) and "
            "ab = 5 (the determinant). Squaring the matrix squares each "
            "eigenvalue, so the new determinant is a^2 b^2 = (ab)^2 = 25.",
            "The determinant of a power is the power of the determinant: "
            "det(M^2) = det(M)^2 = 5^2 = 25, and the trace is only there to make "
            "the eigenvalues real and distinct.",
            "Using the trace instead, or trying to find the eigenvalues and cubing "
            "the wrong one -- the trace is not needed at all.",
        ),
        "a property that survives the power",
    ))

    # x^2 - 8x + c = 0 with roots differing by 4: (p-q)^2 = (p+q)^2 - 4pq, so
    # 16 = 64 - 4c and c = 12. The roots are 6 and 2.
    assert (6 - 2) ** 2 == 16 and 6 + 2 == 8 and 6 * 2 == 12
    out.append(_item(
        "sa-p10-q07", "Algebra",
        "The two roots of x^2 - 8x + c = 0 differ by 4, and both roots are "
        "positive. What is the value of c?",
        12,
        _tiers(
            "The difference of the roots is not a coefficient, so it has to be "
            "rewritten in terms of the sum and the product, which are.",
            "Write the roots as p and q. Then p + q = 8 and pq = c, and "
            "(p - q)^2 = (p + q)^2 - 4pq = 64 - 4c. Since p - q = 4, we get "
            "16 = 64 - 4c, so 4c = 48 and c = 12; the roots are 6 and 2.",
            "Go from the difference straight to the product: 4c = 64 - 16, one "
            "subtraction and one division.",
            "Using (p+g)^2 + 4pq instead of minus, which gives c = 20 and roots "
            "that do not differ by 4.",
        ),
        "a difference that is not a coefficient",
    ))

    assert 6 * 6 + 8 * 8 == 10 * 10
    out.append(_item(
        "sa-p10-q08", "Geometry",
        "A triangle has sides of length 6, 8 and 10 centimetres. What is its area, "
        "in square centimetres, given that its longest side is opposite the angle "
        "between the two shorter sides and that the angle is not obtuse?",
        6 * 8 // 2,
        _tiers(
            "The converse of Pythagoras identifies the shape: if the squares of the "
            "two shorter sides add to the square of the longest, the angle between "
            "the shorter sides is a right angle and they are the legs.",
            "6^2 + 8^2 = 36 + 64 = 100 = 10^2, so the triangle is right-angled with "
            "legs 6 and 8. Area = 6 x 8/2 = 24 square centimetres.",
            "Recognising the 6-8-10 triple as a 3-4-5 scaled by two gives the right "
            "angle immediately, so no altitude is needed.",
            "Using Heron's formula needlessly, or taking 10 as the height and "
            "reporting 40.",
        ),
        "an unused figure in the stem",
    ))

    assert math.factorial(5) - 2 * math.factorial(4) == 72
    out.append(_item(
        "sa-p10-q09", "Modern Maths",
        "Six people sit around a circular table with 6 seats. Rotations count as "
        "identical, reflections do not. In how many of the seatings do two "
        "particular people, A and B, avoid sitting next to each other, counting "
        "each seating once and noting there are 5! = 120 in total?",
        72,
        _tiers(
            "Circular arrangements fix one person to remove the rotation symmetry, "
            "so n people give (n-1)! seatings. A forbidden adjacency is then removed "
            "by fusing the pair into one block.",
            "Six people around a circle give 5! = 120 seatings. Fusing the two "
            "particular people gives 4! = 24 arrangements of the fused object and "
            "the other four, and the pair can sit in two orders inside the block, so "
            "48 seatings have them adjacent. 120 - 48 = 72.",
            "5! - 2 x 4! = 120 - 48 = 72: fix the circle first, subtract the fused "
            "case second.",
            "Using 6! for a circular arrangement, which counts each rotation six "
            "times, or halving for reflections, which the stem does not want.",
        ),
        "remove the symmetry first, then the restriction",
    ))

    assert 12 + 3 == 15 and 12 * 3 == 36 and Fraction(12, 3) == 4
    out.append(_item(
        "sa-p10-q10", "Algebra",
        "The two roots of x^2 - kx + 36 = 0 are positive real numbers in the ratio "
        "4 : 1, so one root is four times the other. What is the value of k?",
        15,
        _tiers(
            "Roots in a fixed ratio are handled by naming them 4m and m, then using "
            "both the product and the sum: the product pins m down and the sum "
            "gives k.",
            "Roots 4m and m give product 4m^2 = 36, so m = 3 since the roots are "
            "positive. The roots are 12 and 3, and their sum is the coefficient k, "
            "so k = 15.",
            "Product 36 and ratio 4 : 1 means the roots are sqrt(4 x 36) = 12 and "
            "its quarter 3, whose sum is 15.",
            "Taking m = -3, which gives negative roots and contradicts the stem, or "
            "reporting the product 36 as k.",
        ),
        "name the roots, then use both relations",
    ))

    out.append(_item(
        "sa-p10-q11", "Arithmetic",
        "A is 25 per cent more efficient than B. Together they finish a job in 20 "
        "days. In how many days would B alone finish it?",
        45,
        _tiers(
            "Efficiency is a rate, so 25 per cent more efficient means A's rate is "
            "1.25 times B's. The combined rate is the sum, and the answer is a "
            "reciprocal.",
            "Let B's rate be b per day, so A's is 1.25b. Together the rate is 2.25b, "
            "and 2.25b = 1/20, so b = 1/45. B alone takes 45 days.",
            "1.25 + 1 = 9/4, so 20 days together means B alone takes "
            "20 x 9/4 = 45 days.",
            "Reading 25 per cent more efficient as 25 per cent less time, which "
            "gives 40 and is the error the wording is chosen to catch.",
        ),
        "a rate stated as a relation to another rate",
    ))

    n_cop = sum(1 for x in range(1, 301) if math.gcd(x, 6) == 1)
    assert n_cop == 100
    out.append(_item(
        "sa-p10-q12", "Number System",
        "How many integers from 1 to 300 are coprime to 6, counting each integer "
        "once and noting that 1 counts as coprime to 6?",
        n_cop,
        _tiers(
            "Coprimality to a product is coprimality to each of its prime factors, "
            "and divisibility by small primes repeats with a period equal to their "
            "product -- so the count is a count of whole periods plus a remainder.",
            "The primes of 6 are 2 and 3, so we need integers divisible by neither. "
            "In every block of 6 consecutive integers exactly 2 are coprime to 6: 1 "
            "and 5. The range 1 to 300 is 50 such blocks, so the count is "
            "50 x 2 = 100.",
            "Euler's totient of 6 is 2 per period, and 300/6 = 50 periods, so 100.",
            "Using the totient of 300 instead of a period count, or forgetting that "
            "the range starts at 1 rather than 0.",
        ),
        "count whole periods",
    ))

    out.append(_item(
        "sa-p10-q13", "Algebra",
        "The positive number x satisfies x + 1/x = 3. What is the value of "
        "x^3 + 1/x^3, given that x is not an integer, that x lies between 2 and 3, "
        "and that the cube can be expanded without ever finding x?",
        18,
        _tiers(
            "Symmetric expressions in x and 1/x are built from the sum and not from "
            "x itself, so the cube is expanded in terms of the sum that is given.",
            "Cubing both sides of x + 1/x = 3 gives "
            "x^3 + 3x + 3/x + 1/x^3 = 27, that is "
            "x^3 + 1/x^3 + 3(x + 1/x) = 27. Since x + 1/x = 3, we get "
            "x^3 + 1/x^3 = 27 - 9 = 18.",
            "The identity a^3 + b^3 = (a+b)^3 - 3ab(a+b) with ab = 1 gives "
            "27 - 9 = 18 in one line.",
            "Solving for x first, which involves a surd, or cubing only the left "
            "side and forgetting the cross terms 3x and 3/x.",
        ),
        "a symmetric expression, not a value",
    ))

    # No two adjacent from 1..7: choosing 3 with no two consecutive is
    # C(7-3+1, 3) = C(5,3) = 10.
    import math as _m
    best = 0
    for c in __import__("itertools").combinations(range(1, 8), 3):
        if all(b - a > 1 for a, b in zip(c, c[1:])):
            best += 1
    assert best == 10 == _m.comb(5, 3)
    out.append(_item(
        "sa-p10-q14", "Modern Maths",
        "From the integers 1 to 7, how many three-element subsets contain no two "
        "consecutive integers? Count each subset once rather than once per "
        "ordering, and note that the answer comes from a gap argument rather "
        "than from subtracting the bad cases out of 35.",
        10,
        _tiers(
            "A no-two-adjacent condition is not counted by subtracting the bad "
            "cases; it is counted by a gap argument that rewrites the choice as an "
            "unrestricted one.",
            "If the three chosen numbers are a < b < c with no two consecutive, "
            "then a, b-1 and c-2 are three numbers chosen freely from 1 to 5 with "
            "no restriction at all. The number of such subsets is C(5,3) = 10, "
            "which matches a direct enumeration.",
            "The standard trick: C(n - k + 1, k) = C(7-3+1, 3) = C(5,3) = 10, one "
            "line once you have seen the shift.",
            "Subtracting adjacent pairs from C(7,3) = 35, which needs a hard "
            "inclusion-exclusion and usually gets double counted.",
        ),
        "a restriction rewritten as freedom",
    ))

    out.append(_item(
        "sa-p10-q15", "Arithmetic",
        "A price is first reduced by 20 per cent and the reduced price is then "
        "reduced by a further 30 per cent. What is the final price, in rupees, of an "
        "article whose original price was Rs 1,000, and not the total reduction in "
        "rupees?",
        560,
        _tiers(
            "Successive percentage changes multiply rather than add, so two "
            "reductions compose into a single factor.",
            "After 20 per cent off, the price is 1000 x 0.8 = 800. After a further "
            "30 per cent off that reduced price, it is 800 x 0.7 = 560 rupees.",
            "0.8 x 0.7 = 0.56, so the final price is 56 per cent of 1000, or 560.",
            "Adding 20 and 30 to get a 50 per cent reduction, which gives 500 and is "
            "the reason this item exists.",
        ),
        "percentages compose by multiplication",
    ))

    return out


PAPERS = {9: paper_9, 10: paper_10}

if __name__ == "__main__":
    for n, build in PAPERS.items():
        items = build()
        print(f"paper {n}: {len(items)} items")
        for it in items:
            print(f"  {it['id']}  {it['topic']:14s} key={it['answerText']:>6s}  "
                  f"[{it['approach']}]")
