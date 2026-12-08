"""Inequalities - two 30-item mocks.

The set this replaces cycled one shape: solve a quadratic inequality, report the
largest integer, repeat. What Indore rewards instead is reading an inequality
for its *structure* - where the boundary sits, which side is wanted, whether the
ends are included, and whether the question is even finite. So each shape here
makes a different one of those the hard part, and every stem has an answer that
is finite and exactly derivable. Nothing asks "how many integers are greater
than 3", because that question has no answer.

The counted versions carry most of the paper, because that is how the real paper
turns an inequality into an exact answer: not "x < 5" but "how many integers
satisfy it". The rest are modulus, strictness, rational sign analysis, and the
discriminant condition for an inequality to hold for every real x.
"""
from __future__ import annotations

import math
from fractions import Fraction

from kit import Builder, pick

TOPIC = "Algebra — Inequalities"


def between_open(lo, hi):
    """Integers strictly inside (lo, hi)."""
    return max(0, math.ceil(hi - 1e-12) - math.floor(lo + 1e-12) - 1)


def between_closed(lo, hi):
    """Integers inside [lo, hi]."""
    return max(0, math.floor(hi + 1e-12) - math.ceil(lo - 1e-12) + 1)


def count_wrongs(n: int, lo: int, hi: int) -> list[int]:
    """Three named errors for a "how many integers" question.

    Every count in this set has the same three ways to slip: include the
    endpoints, exclude one of them, or answer the width of the interval instead
    of the number of integers in it. These are the errors, not arbitrary
    neighbours of n, so each one can be named in the trap line.
    """
    return [n + 2, n + 1, hi - lo]


def build(paper: int):
    b = Builder("alg-ineq-m%d" % paper, TOPIC, seed=7700 + paper, sa_style="q")

    # Integer roots throughout, so every boundary is exact and the counts are
    # computed rather than counted by hand.
    R = [(2, 6), (3, 8), (1, 5), (4, 7)] if paper == 1 else [(4, 9), (2, 7), (3, 10), (5, 8)]
    r1, r2 = R[0]
    S, P = r1 + r2, r1 * r2

    # ---- 1. open interval, strict ----------------------------------------- #
    b.mcq(
        f"How many integers satisfy x^2 - {S}x + {P} < 0?",
        between_open(r1, r2),
        pick(between_open(r1, r2), between_closed(r1, r2), between_open(r1, r2) - 1, S, r2 - r1),
        "A monic quadratic is negative strictly between its roots.",
        f"The roots are {r1} and {r2}, so the inequality holds for {r1} < x < {r2}. The integers there are "
        f"{', '.join(str(v) for v in range(r1 + 1, r2))}, so there are {between_open(r1, r2)}.",
        "Factor, then count only what lies strictly inside - the roots make the expression zero, not negative.",
        f"Counting the endpoints gives {between_closed(r1, r2)}, which is the answer to the non-strict version.",
    )

    # ---- 2. closed interval, positive only -------------------------------- #
    c1, c2 = R[2]
    b.mcq(
        f"How many positive integers satisfy x^2 - {c1 + c2}x + {c1 * c2} <= 0?",
        len([v for v in range(c1, c2 + 1) if v > 0]),
        pick(len([v for v in range(c1, c2 + 1) if v > 0]), between_closed(c1, c2), c2, c2 - 1, c1, c2 + 1),
        "A non-strict inequality includes both roots; the word positive then trims the interval.",
        f"x lies in [{c1}, {c2}], and the positive integers in that range number "
        f"{len([v for v in range(c1, c2 + 1) if v > 0])}.",
        "Non-strict keeps the roots; positive drops anything at or below zero.",
        f"Counting the whole closed interval gives {between_closed(c1, c2)}, which ignores the word positive.",
    )

    # ---- 3. a linear bound, counted --------------------------------------- #
    la, lb, lc = (3, 7, 25) if paper == 1 else (4, 9, 30)
    lin_count = len([v for v in range(1, 200) if la * v - lb < lc])
    b.mcq(
        f"How many positive integers satisfy {la}x - {lb} < {lc}?",
        lin_count,
        pick(lin_count, lin_count + 1, lc, lc - la, lin_count + 2),
        "Rearrange to a bound on x, then count the positive integers below it.",
        f"{la}x < {lc + lb}, so x < {Fraction(lc + lb, la)}. The positive integers are 1 to "
        f"{lin_count}, giving {lin_count}.",
        "Divide by the coefficient and keep the strict inequality.",
        "Including the value at the boundary adds exactly one.",
    )

    # ---- 4. modulus, open -------------------------------------------------- #
    ca, cb = (3, 5) if paper == 1 else (4, 6)
    b.mcq(
        f"How many integers satisfy |x - {ca}| < {cb}?",
        between_open(ca - cb, ca + cb),
        pick(between_open(ca - cb, ca + cb), between_closed(ca - cb, ca + cb), 2 * cb, 2 * cb + 1, cb),
        "The modulus strips to the open interval between the two boundary points.",
        f"The inequality means {ca - cb} < x < {ca + cb}, which holds for "
        f"{between_open(ca - cb, ca + cb)} integers.",
        "The span is twice the right-hand side, but both ends are excluded.",
        f"Using the closed interval gives {between_closed(ca - cb, ca + cb)}, larger by the two ends.",
    )

    # ---- 5. modulus with a coefficient ------------------------------------ #
    da, db = (2, 9) if paper == 1 else (5, 8)
    centre = 2 * da + 1
    mod_count = len([v for v in range(-200, 200) if abs(2 * v - centre) <= db])
    b.mcq(
        f"How many integers satisfy |2x - {centre}| <= {db}?",
        mod_count,
        pick(mod_count, mod_count + 1, 2 * db, db, mod_count + 2),
        "A modulus inequality with a coefficient still reduces to one closed interval.",
        f"-{db} <= 2x - {centre} <= {db}, so {Fraction(centre - db, 2)} <= x <= "
        f"{Fraction(centre + db, 2)}. That holds {mod_count} integers.",
        "Solve the double inequality; splitting the modulus into two cases is slower.",
        f"Reporting {db} treats the right-hand side as the count.",
    )

    # ---- 6. square bound, closed ------------------------------------------ #
    kk = 6 + paper
    b.mcq(
        f"How many integers satisfy x^2 <= {kk * kk}?",
        between_closed(-kk, kk),
        pick(between_closed(-kk, kk), 2 * kk, 2 * kk - 1, kk, 2 * kk + 1),
        "A square is bounded by the modulus of its root.",
        f"|x| <= {kk}, so x runs from -{kk} to {kk} and there are {between_closed(-kk, kk)} integers.",
        "A non-strict square bound includes both ends and zero.",
        f"Counting the nonzero values only gives {2 * kk}.",
    )

    # ---- 7. largest integer, strict --------------------------------------- #
    ea, eb = (4, 13) if paper == 1 else (5, 17)
    boundary = Fraction(ea * 6 + eb - eb, ea)
    b.mcq(
        f"What is the largest integer satisfying {ea}x + {eb} < {ea * 6 + eb}?",
        5,
        pick(5, 6, 4, boundary + 6, 7),
        "Solve for the boundary, then step below it because the inequality is strict.",
        f"{ea}x < {ea * 6}, so x < {boundary}. The largest integer below that is 5.",
        "A strict inequality excludes its boundary, so subtract one.",
        "The boundary itself is offered; it makes the two sides equal, not less than.",
    )

    # ---- 8. rational inequality ------------------------------------------- #
    ra, rb = (1, 5) if paper == 1 else (2, 7)
    b.mcq(
        f"How many integers satisfy (x - {ra})/(x - {rb}) < 0?",
        between_open(ra, rb),
        pick(between_open(ra, rb), between_closed(ra, rb), rb - ra, ra, rb),
        "A ratio is negative exactly between the points where its sign changes, and the pole is never included.",
        f"The sign changes at {ra} and {rb}, so the ratio is negative on ({ra}, {rb}), which holds "
        f"{between_open(ra, rb)} integers.",
        "Find the sign-change points and take the interval between them.",
        f"The pole at x = {rb} is excluded, so a closed count is wrong.",
    )

    # ---- 9. minimum of a sum of two distances ----------------------------- #
    ma, mb = (2, 8) if paper == 1 else (3, 9)
    b.mcq(
        f"What is the smallest value of |x - {ma}| + |x - {mb}| over all real x?",
        mb - ma,
        pick(mb - ma, 0, mb + ma, 2 * (mb - ma), ma),
        "A sum of two distances is least anywhere between the two points, where it equals the gap.",
        f"For any x in [{ma}, {mb}] the sum is {mb} - {ma} = {mb - ma}, and outside that range it grows.",
        "The minimum is the gap between the two points, nothing smaller.",
        "Zero is possible only if the two points coincide.",
    )

    # ---- 10. where the minimum is attained -------------------------------- #
    b.mcq(
        f"How many integers x satisfy |x - {ma}| + |x - {mb}| = {mb - ma}?",
        between_closed(ma, mb),
        pick(between_closed(ma, mb), 2, mb - ma, mb - ma - 1, mb - ma + 2),
        "The sum equals the gap exactly on the closed interval between the points.",
        f"Equality holds for every x in [{ma}, {mb}], which contains {between_closed(ma, mb)} integers.",
        "Both endpoints count, so add one to the gap.",
        "Two is the count of endpoints only, which is the answer to a different question.",
    )

    # ---- 11. intersection of two open conditions -------------------------- #
    i1, i2 = r1 - 1, r2 + 2
    b.mcq(
        f"How many integers satisfy both x > {i1} and x < {i2}?",
        between_open(i1, i2),
        pick(between_open(i1, i2), between_closed(i1, i2), i2 - i1, i2 - i1 + 1, i1),
        "Two open conditions intersect into one open interval.",
        f"The interval is ({i1}, {i2}), giving {between_open(i1, i2)} integers.",
        "Open at both ends, so subtract one from the span.",
        f"A closed count gives {between_closed(i1, i2)}, which includes both ends.",
    )

    # ---- 12. double inequality -------------------------------------------- #
    fa, fb2, fc = (4, 7, 30) if paper == 1 else (5, 8, 40)
    upper = fa + 2 * fc
    dvals = [v for v in range(-500, 500) if fa < fb2 * v - fc < upper]
    b.mcq(
        f"How many integers v satisfy {fa} < {fb2}v - {fc} < {upper}?",
        len(dvals),
        pick(len(dvals), len(dvals) + 1, fc, upper, len(dvals) + 2),
        "A double inequality is two inequalities at once; solve both and intersect.",
        f"{fa + fc} < {fb2}v < {upper + fc}, so {Fraction(fa + fc, fb2)} < v < {Fraction(upper + fc, fb2)}. "
        f"The integers there are {len(dvals)} in number.",
        "Add the same constant to all three parts, then divide by the coefficient.",
        "Solving only the upper inequality doubles the count.",
    )

    # ---- 13. sign of a product -------------------------------------------- #
    pa, pb2, pc = (1, 3, 6) if paper == 1 else (2, 5, 8)
    pvals = [v for v in range(-500, 500) if (v - pa) * (v - pb2) * (v - pc) > 0]
    b.mcq(
        f"Over the integers from -20 to 20, for how many values is (x - {pa})(x - {pb2})(x - {pc}) > 0?",
        len([v for v in range(-20, 21) if (v - pa) * (v - pb2) * (v - pc) > 0]),
        [len([v for v in range(-20, 21) if (v - pa) * (v - pb2) * (v - pc) > 0]) + 2,
         pc - pa, 41, 21],
        "A product of linear factors is positive where an even number of them are negative.",
        f"The factors change sign at {pa}, {pb2} and {pc}. Testing one point in each region, the product is "
        f"positive on ({pa}, {pb2}) and on ({pc}, infinity). Within -20 to 20 that gives "
        f"{len([v for v in range(-20, 21) if (v - pa) * (v - pb2) * (v - pc) > 0])} values.",
        "Read the sign pattern off the roots; expanding the cubic loses it.",
        "41 is every integer in the range, which ignores the sign entirely.",
    )

    # ---- 14. the word positive and what it costs -------------------------- #
    qa, qb = (2, 9) if paper == 1 else (3, 8)
    b.mcq(
        f"How many positive integers satisfy (x - {qa})(x - {qb}) < 0?",
        len([v for v in range(qa + 1, qb) if v > 0]),
        pick(len([v for v in range(qa + 1, qb) if v > 0]), between_closed(qa, qb), len([v for v in range(qa + 1, qb) if v > 0]) + 1, qa, qb - qa, between_open(qa, qb)),
        "The product is negative between the roots; the word positive trims the interval further.",
        f"The product is negative on ({qa}, {qb}), and the positive integers in there number "
        f"{len([v for v in range(qa + 1, qb) if v > 0])}.",
        "Count inside the interval first, then apply the positivity condition.",
        f"Ignoring the word positive gives {between_open(qa, qb)}, which includes the smaller root's side.",
    )

    # ---- 15. discriminant: always positive -------------------------------- #
    b.mcq(
        f"What is the smallest integer k for which x^2 - {2 * kk}x + k > 0 for every real x?",
        kk * kk + 1,
        pick(kk * kk + 1, kk * kk, kk, 2 * kk, kk * kk + 2),
        "A monic quadratic is positive for all x exactly when its discriminant is negative.",
        f"The discriminant is {4 * kk * kk} - 4k and must be below zero, so k > {kk * kk}. "
        f"The smallest integer above that is {kk * kk + 1}.",
        "Set the discriminant strictly negative, then round up.",
        f"Taking k = {kk * kk} gives a zero discriminant, a repeated root and a value of zero.",
    )

    # ---- 16. discriminant: always non-negative ---------------------------- #
    b.mcq(
        f"What is the smallest integer k for which x^2 - {2 * kk}x + k >= 0 for every real x?",
        kk * kk,
        pick(kk * kk, kk * kk - 1, kk, 2 * kk, kk * kk + 1),
        "A monic quadratic is never negative exactly when its discriminant is at most zero.",
        f"{4 * kk * kk} - 4k <= 0 gives k >= {kk * kk}, so the smallest such integer is {kk * kk}.",
        "Read the direction: at most zero, so the boundary is included.",
        "Subtracting one excludes the value where the quadratic touches zero, which is still non-negative.",
    )

    # ---- 17. a quadratic over the integers in an interval ----------------- #
    b.mcq(
        f"The inequality x^2 - {S}x + {P} <= 0 holds for which integers. "
        "Over exactly those, what is the largest value of x^2 - 4x?",
        max(v * v - 4 * v for v in range(r1, r2 + 1)),
        pick(max(v * v - 4 * v for v in range(r1, r2 + 1)), r2 * r2 - 4 * r2, r1 * r1 - 4 * r1, r2 * r2, 0, (r2 + 1) ** 2 - 4 * (r2 + 1), 4),
        "Over a closed interval a quadratic's extreme is at the vertex if it lies inside, otherwise at an endpoint.",
        f"The condition holds for x in [{r1}, {r2}]. The vertex of x^2 - 4x is at x = 2, and the endpoints "
        f"give {r1 * r1 - 4 * r1} and {r2 * r2 - 4 * r2}, so the largest value is "
        f"{max(v * v - 4 * v for v in range(r1, r2 + 1))}.",
        "Compare the two endpoints against the vertex value; take the largest.",
        "Evaluating only at the upper root can miss a lower endpoint further from the vertex.",
    )

    # ---- 18. smallest integer at least a boundary ------------------------- #
    ga, gb, gc = (3, 5, 40) if paper == 1 else (4, 7, 50)
    gb_bound = Fraction(gc + gb, ga)
    b.mcq(
        f"What is the smallest integer satisfying {ga}x - {gb} >= {gc}?",
        math.ceil(gb_bound),
        pick(math.ceil(gb_bound), math.floor(gb_bound), gb + gc, math.ceil(gb_bound) + 1, gc - gb, ga + gb, math.floor(gb_bound) - 1),
        "A 'smallest integer at least' question is a ceiling of the boundary.",
        f"x >= {gb_bound}, so the smallest integer is {math.ceil(gb_bound)}.",
        "Ceiling, not floor: rounding down gives a value that fails the inequality.",
        f"Rounding down gives {math.floor(gb_bound)}, which sits below the boundary.",
    )

    # ---- 19. a bound on an expression, not on x --------------------------- #
    ha, hb = (3, 7) if paper == 1 else (4, 9)
    b.mcq(
        f"If {ha} <= x <= {hb}, what is the largest possible value of x^2 - 2x?",
        hb * hb - 2 * hb,
        pick(hb * hb - 2 * hb, ha * ha - 2 * ha, hb * hb, hb * hb - 2 * ha, hb),
        "For a convex quadratic the maximum over an interval is at an endpoint, and it is the one further from the vertex.",
        f"The vertex is at x = 1, so x^2 - 2x increases across [{ha}, {hb}]. The largest value is therefore "
        f"at x = {hb}, giving {hb * hb - 2 * hb}.",
        "A convex function peaks at an endpoint; pick the endpoint further from the vertex.",
        f"Using x = {hb - 1} assumes the vertex sits inside the interval, which it does not.",
    )

    # ---- 20. an inequality with both sides a quadratic -------------------- #
    b.mcq(
        f"How many integers satisfy x^2 < {r2 * r2}?",
        2 * abs(r2) - 1,
        pick(2 * abs(r2) - 1, 2 * abs(r2) + 1, 2 * abs(r2), r2 * r2, abs(r2)),
        "A strict square bound gives an open modulus interval.",
        f"|x| < {abs(r2)}, so x runs from {-abs(r2) + 1} to {abs(r2) - 1}, giving {2 * abs(r2) - 1} integers.",
        "Strict, so both ends are out and zero is in.",
        f"Counting both ends gives {2 * abs(r2) + 1}, which is the non-strict answer.",
    )

    # ---- 21. closed product inequality ----------------------------------- #
    b.mcq(
        f"How many integers satisfy (x - {r1})(x - {r2}) <= 0?",
        between_closed(r1, r2),
        pick(between_closed(r1, r2), between_open(r1, r2), r2 - r1, r2 - r1 + 1, r1, r2 + 1),
        "A product of two linear factors is negative strictly between its roots and zero at them.",
        f"The product is at most zero on [{r1}, {r2}], which holds {between_closed(r1, r2)} integers.",
        "Non-strict keeps both roots.",
        f"The open count gives {between_open(r1, r2)}, which drops the two roots.",
    )

    # ---- 22. smallest integer outside a modulus band --------------------- #
    nb = 4 + paper
    b.mcq(
        f"What is the smallest positive integer satisfying |x - {ca}| > {nb}?",
        ca + nb + 1,
        pick(ca + nb + 1, ca + nb, ca - nb, ca - nb - 1),
        "A strict modulus inequality is the complement of a closed band, so the first integer outside it is one past the edge.",
        f"|x - {ca}| > {nb} means x < {ca - nb} or x > {ca + nb}. Restricting to positive x leaves x > {ca + nb}, "
        f"so the smallest positive integer is {ca + nb + 1}.",
        "Step one past the band edge, because the inequality is strict.",
        f"The edge itself, {ca + nb}, gives |x - {ca}| = {nb}, which is not a strict inequality.",
    )

    # ---- 23. real-root condition over a finite range of k ---------------- #
    mcoef = (4 + paper) ** 2
    kmax = 3 * (4 + paper)
    b.mcq(
        f"For how many integers k with 0 <= k <= {kmax} does x^2 + kx + {mcoef} = 0 have real roots?",
        len([k for k in range(0, kmax + 1) if k * k - 4 * mcoef >= 0]),
        pick(len([k for k in range(0, kmax + 1) if k * k - 4 * mcoef >= 0]),
             len([k for k in range(0, kmax + 1) if k * k - 4 * mcoef > 0]),
             kmax + 1, mcoef),
        "Real roots need k^2 >= 4 times the constant, so k itself is bounded below in magnitude.",
        f"k^2 >= {4 * mcoef}, so k >= {2 * (4 + paper)}. Within 0 to {kmax} that is "
        f"{len([k for k in range(0, kmax + 1) if k * k - 4 * mcoef >= 0])} values.",
        "Take the square root of the discriminant condition, do not solve for x.",
        f"Using a strict inequality drops the value where the discriminant is exactly zero, which still gives real roots.",
    )

    # ---- 24. largest integer inside a strict modulus band ---------------- #
    b.mcq(
        f"What is the largest integer satisfying |x - {ca}| < {nb}?",
        ca + nb - 1,
        pick(ca + nb - 1, ca + nb, ca - nb, ca + nb + 1),
        "A strict modulus band excludes both edges, so the largest inside is one below the upper edge.",
        f"The band is {ca - nb} < x < {ca + nb}, so the largest integer inside is {ca + nb - 1}.",
        "Strict, so subtract one from the upper edge.",
        f"The edge {ca + nb} sits on the boundary and fails the strict inequality.",
    )

    # ---- 25. counting a quadratic above zero over a stated range --------- #
    lo_r, hi_r = -10, 10
    b.mcq(
        f"Over the integers from {lo_r} to {hi_r}, for how many values is x^2 - {S}x + {P} > 0?",
        len([v for v in range(lo_r, hi_r + 1) if v * v - S * v + P > 0]),
        pick(len([v for v in range(lo_r, hi_r + 1) if v * v - S * v + P > 0]),
             len([v for v in range(lo_r, hi_r + 1) if v * v - S * v + P >= 0]),
             hi_r - lo_r + 1, between_open(r1, r2)),
        "Outside the roots a monic quadratic is positive; inside it is negative.",
        f"The quadratic is positive except on [{r1}, {r2}], where it is at most zero. Within {lo_r} to {hi_r} "
        f"that leaves {len([v for v in range(lo_r, hi_r + 1) if v * v - S * v + P > 0])} values.",
        f"Count the excluded block and subtract it from {hi_r - lo_r + 1}.",
        "The roots themselves give zero, so they are excluded by a strict inequality but not by a non-strict one.",
    )

    # ------------------------------------------------------------------ #
    # short answers
    # ------------------------------------------------------------------ #
    s1, s2 = R[1]
    b.sa(
        f"How many integers satisfy x^2 - {s1 + s2}x + {s1 * s2} < 0?",
        between_open(s1, s2),
        "A monic quadratic is negative strictly between its roots.",
        f"The roots are {s1} and {s2}, so the integers strictly between them number {between_open(s1, s2)}.",
        "Factor and count inside the open interval.",
        "Including the roots adds two.",
    )
    b.sa(
        f"How many non-negative integers satisfy {la}x - {lb} < {lc}?",
        len([v for v in range(0, 10000) if la * v - lb < lc]),
        "Rearrange and count; non-negative means zero is included and the negatives are not.",
        f"{la}x < {lc + lb}, so x < {Fraction(lc + lb, la)}. Starting from zero instead of one adds exactly "
        f"one, giving {len([v for v in range(0, 10000) if la * v - lb < lc])}.",
        "Non-negative is one more than positive whenever zero satisfies the inequality.",
        "Reusing the positive count misses zero.",
    )
    b.sa(
        f"How many negative integers satisfy |x + {ca}| < {cb}?",
        len([v for v in range(-500, 0) if abs(v + ca) < cb]),
        "The modulus gives an open interval; the word negative then restricts it.",
        f"The inequality means {-(ca + cb)} < x < {cb - ca}, and the negative integers there number "
        f"{len([v for v in range(-500, 0) if abs(v + ca) < cb])}.",
        "Solve the interval first, then count only the negatives.",
        "Counting the whole interval includes zero and the positives.",
    )
    b.sa(
        f"How many integers satisfy x^2 <= {r1 * r1}?",
        between_closed(-r1, r1),
        "A square bound gives a modulus interval, closed when the inequality is non-strict.",
        f"|x| <= {r1}, so x runs from {-r1} to {r1}, giving {between_closed(-r1, r1)} integers.",
        "Both ends and zero are included.",
        f"Counting only the nonzero values gives {2 * r1}.",
    )
    b.sa(
        f"What is the largest integer satisfying {ea}x + {eb} <= {ea * 6 + eb}?",
        6,
        "A non-strict inequality includes its boundary.",
        f"{ea}x <= {ea * 6}, so x <= 6 and the largest integer is 6.",
        "Non-strict keeps the boundary; strict would drop it.",
        "Subtracting one answers the strict version instead.",
    )

    return b.items, b


def mock01():
    return build(1)


def mock02():
    return build(2)
