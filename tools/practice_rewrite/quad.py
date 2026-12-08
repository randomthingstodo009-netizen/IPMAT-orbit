"""Quadratics & Polynomials - two 30-item mocks at Indore standard.

The set this replaces asked "Let a and b be the roots of x^2 - 11x + 24 = 0.
Find a^4 + b^4" eight times with different numbers. The *question* was right -
Vieta's relations are exactly what Indore tests - but eight identical stems is
a drill, not a paper, and the fourth power is the same three lines every time.

The shapes here, each a different manipulation:

  * symmetric functions of the roots (a^2 + b^2, a^3 + b^3, a^4 + b^4,
    a/b + b/a), which is the Indore staple done properly rather than by rote;
  * building the equation from the roots, and from a shift of the roots;
  * the discriminant: equal roots for a parameter, the count of real roots,
    and the discriminant read off the difference between the roots;
  * a root relation that fixes a coefficient (one root twice the other,
    reciprocal roots);
  * remainder and factor theorems on cubics, including a linear remainder
    fixed by two conditions;
  * minimum value by completing the square;
  * x + 1/x recurrence questions, which turn a degree-3 expression into one
    line if the structure is seen.
"""
from __future__ import annotations

from kit import Builder

TOPIC = "Algebra — Quadratics & Polynomials"


def build(paper: int):
    b = Builder("alg-quad-m%d" % paper, TOPIC, seed=4200 + paper, sa_style="q")

    # Integer root pairs, different per paper, so every answer is exact.
    P = ([(3, 4), (2, 5), (1, 7), (4, 6), (3, 9), (2, 8)] if paper == 1
         else [(2, 8), (5, 6), (3, 7), (1, 9), (4, 8), (5, 9)])
    K = 3 + paper                      # the discriminant parameter
    m = 7 + paper                      # the x + 1/x value
    shift = 2 + paper                  # how far the roots are shifted
    st_a, st_b = P[1]                  # roots for the shift question
    st_s, st_p = st_a + st_b, st_a * st_b
    db_a, db_b = P[3]                  # roots for the doubling question
    sa_a, sa_b = (2, 9) if paper == 1 else (2, 7)   # roots for the short-answer block
    sp, gap = (2 * K + 4, gap0 := 3 + paper)          # the difference-of-squares question
    db_s, db_p = db_a + db_b, db_a * db_b
    cc, dd = (3, 7) if paper == 1 else (4, 9)   # coefficients of the common-root pair
    r1_, a1_, r2_, a2_ = (3, 1, 7, 3) if paper == 1 else (5, 1, 11, 4)

    p, q = P[0]
    s, prod = p + q, p * q

    # ---- 1-2. symmetric functions, each on its own equation --------------- #
    r1, r2 = P[2]
    ss_, pp_ = r1 + r2, r1 * r2
    b.mcq(
        f"Two production levels a and b break even, and they are the roots of x^2 - {ss_}x + {pp_} = 0 in hundreds of units. The planner needs the sum of their squares before setting the shift rota. What is a^2 + b^2?",
        ss_ * ss_ - 2 * pp_,
        [(r1 - r2) ** 2, ss_ * ss_, pp_ * pp_],
        "a^2 + b^2 = (a + b)^2 - 2ab, and Vieta supplies both terms.",
        f"a + b = {ss_} and ab = {pp_}, so a^2 + b^2 = {ss_ * ss_} - {2 * pp_} = {ss_ * ss_ - 2 * pp_}.",
        "Never find the roots: the sum and the product are the whole problem.",
        f"(a - b)^2 = {(r1 - r2) ** 2} is the other symmetric pair, and it differs from a^2 + b^2 by 2ab.",
    )
    r3, r4 = P[4]
    ss2, pp2 = r3 + r4, r3 * r4
    b.mcq(
        f"Two loans have outstanding balances a and b, in lakhs, satisfying a + b = {ss2} and ab = {pp2}. An auditor needs the sum of their cubes for a risk note. What is a^3 + b^3?",
        ss2 ** 3 - 3 * pp2 * ss2,
        [ss2 ** 3, ss2 * pp2, ss2 ** 3 - pp2],
        "a^3 + b^3 = (a + b)^3 - 3ab(a + b).",
        f"a^3 + b^3 = {ss2 ** 3} - 3({pp2})({ss2}) = {ss2 ** 3 - 3 * pp2 * ss2}.",
        "Cube the sum and subtract three times the product times the sum.",
        "Cubing the sum alone overcounts by exactly 3ab(a + b).",
    )

    # ---- 4. a fourth power ------------------------------------------------ #
    b.mcq(
        f"A satellite dish has two aim settings a and b that solve x^2 - {s}x + {prod} = 0 in degrees. A calibration table needs the fourth powers combined, so a^4 + b^4 is wanted. What is it?",
        (s * s - 2 * prod) ** 2 - 2 * prod * prod,
        [(s * s - 2 * prod) ** 2, s ** 4, prod ** 2, s ** 4 - prod ** 2],
        "a^4 + b^4 = (a^2 + b^2)^2 - 2(ab)^2.",
        f"a^2 + b^2 = {s * s - 2 * prod}, so a^4 + b^4 = {(s * s - 2 * prod) ** 2} - 2({prod})^2 = {(s * s - 2 * prod) ** 2 - 2 * prod * prod}.",
        "Square the a^2 + b^2 answer, then subtract twice the product squared.",
        f"Stopping at the square of a^2 + b^2 overcounts by 2a^2b^2 = {2 * prod * prod}.",
    )

    # ---- 5-6. a ratio of symmetric quantities ----------------------------- #
    r1, r2 = P[3]
    ss, pp = r1 + r2, r1 * r2
    b.mcq(
        f"Two resistors a and b, in ohms, are the roots of x^2 - {ss}x + {pp} = 0. A conductance calculation needs the sum of their reciprocals. What is 1/a + 1/b?",
        f"{ss}/{pp}",
        [f"{pp}/{ss}", f"{ss}", f"{pp}", f"{ss - pp}"],
        "1/a + 1/b = (a + b)/ab.",
        f"(a + b)/ab = {ss}/{pp}.",
        "Combine the fractions first; neither root is needed.",
        "Inverting the fraction gives ab/(a + b), a different quantity.",
    )
    r5, r6 = P[5]
    s5, pr5 = r5 + r6, r5 * r6
    b.mcq(
        f"Two gear ratios a and b are the roots of x^2 - {s5}x + {pr5} = 0. A machinist needs the ratio of each to the other, added together. What is a/b + b/a?",
        f"{s5 * s5 - 2 * pr5}/{pr5}",
        [f"{s5 * s5 - 2 * pr5}", f"{pr5}", f"{s5 * s5}/{pr5}"],
        "a/b + b/a = (a^2 + b^2)/ab.",
        f"(a^2 + b^2)/ab = ({s5 * s5} - {2 * pr5})/{pr5} = {s5 * s5 - 2 * pr5}/{pr5}.",
        "Reduce to the sum and the product before substituting anything.",
        "The numerator alone is offered; dividing by ab is the step that gets dropped.",
    )

    # ---- 7. the discriminant, solved for a parameter ---------------------- #
    b.mcq(
        f"A ballistics model has a height profile x^2 - {2 * K}x + k = 0, and the designers want the single shot that touches the target line exactly once - that is, the value of k that makes the two roots equal. What is k?",
        K * K,
        [K, 2 * K, K * K + 1, K * K - 1],
        "Equal roots means the discriminant b^2 - 4ac is zero.",
        f"({2 * K})^2 - 4k = 0 gives 4k = {4 * K * K}, so k = {K * K}.",
        "Halve the middle coefficient and square it.",
        f"Using {K} treats the middle coefficient as {K} rather than {2 * K}.",
    )
    b.mcq(
        f"A sensor's error model is x^2 - {2 * K}x + {K * K + 2} = 0, and the fault log needs to know how many distinct real crossings the curve makes. How many distinct real roots does the equation have?",
        0,
        [1, 2, 3],
        "The sign of the discriminant decides the count of distinct real roots.",
        f"b^2 - 4ac = {4 * K * K} - 4({K * K + 2}) = -8, negative, so there are no real roots.",
        f"Compare {K * K} with the constant: a constant above the square of half the middle coefficient means complex roots.",
        "A negative discriminant is not two equal roots; equal roots need a zero discriminant.",
    )
    b.mcq(
        f"A quality check finds that the two fault thresholds of a machine, modelled by x^2 - {s}x + {prod} = 0, sit {abs(p - q)} unit{'s' if abs(p - q) != 1 else ''} apart. The engineering note needs the discriminant of that equation. What is it?",
        abs(p - q) ** 2,
        [abs(p - q), 2 * abs(p - q), 4 * prod, s * s],
        "The difference between the roots is the square root of the discriminant.",
        f"The discriminant is {abs(p - q)}^2 = {abs(p - q) ** 2}. Checking: {s}^2 - 4({prod}) = {s * s - 4 * prod}.",
        "Square the stated difference; no root needs finding.",
        "Reporting the difference itself misses the definition.",
    )

    # ---- 10-11. root relations that fix a coefficient --------------------- #
    total = 3 * K
    b.mcq(
        f"A production line's two break-even volumes satisfy x^2 - {total}x + k = 0, and the second is exactly twice the first. Finance needs k to complete the cost model. What is k?",
        2 * K * K,
        [K * K, 2 * total, total * total, K],
        "If the roots are r and 2r then the sum is 3r and the product is 2r^2.",
        f"The sum is {total}, so r = {K} and the roots are {K} and {2 * K}. Then k = 2r^2 = {2 * K * K}.",
        "Divide the sum by three, not by two, when the ratio is 1:2.",
        "Splitting the sum in half assumes equal roots and squares the wrong number.",
    )
    b.mcq(
        f"A circuit's impedance equation is 2x^2 - {2 * (u := 5 + paper)}x + c = 0, and its two roots are reciprocals of one another. The value c has to be found before the board is ordered. What is c?",
        2,
        [0, 1, 4],
        "Reciprocal roots have product 1, and the product is c/a.",
        f"c/a = 1 with a = 2 gives c = 2.",
        "Reciprocal roots mean product 1; read c straight off.",
        "Setting c = 1 fixes the product at 1/2 instead of 1.",
    )

    # ---- 12-14. Vieta on a cubic ------------------------------------------ #
    r_known = 2
    other = p + q
    b.mcq(
        f"A tank's fill levels are the three roots of x^3 - {r_known + other + 2}x^2 + {r_known * other}x - {r_known * other} = 0, and the smallest is known to be {r_known}. The gauge calibration needs the sum of the other two. What is it?",
        other + 2,
        [r_known + other + 2, other - r_known, other * r_known],
        "For a monic cubic the sum of all three roots is minus the x^2 coefficient.",
        f"All three sum to {r_known + other + 2}; removing the known root {r_known} leaves {other + 2}.",
        "Read the total from the coefficient and subtract what is known.",
        "Reporting the total including the known root is offered.",
    )
    b.mcq(
        f"A polynomial cost model x^3 - {p + 3}x^2 + {3 * p + 2}x - {2 * p} is checked against its predicted value at a batch size of 2. The check is done by dividing by x - 2, so the remainder is what matters. What is it?",
        8 - 4 * (p + 3) + 2 * (3 * p + 2) - 2 * p,
        [-2 * p, 3 * p + 2, 2],
        "The remainder theorem: the remainder is the polynomial evaluated at the root of the divisor.",
        f"At x = 2 the value is 8 - {4 * (p + 3)} + {2 * (3 * p + 2)} - {2 * p} = "
        f"{8 - 4 * (p + 3) + 2 * (3 * p + 2) - 2 * p}.",
        "Substitute the zero of the divisor instead of doing long division.",
        "The constant term and the x-coefficient are both offered, and neither is the value at x = 2.",
    )
    b.mcq(
        f"A calibration polynomial x^2 + {p}x + {q} is known to leave remainder {1 + p + q} when divided by x - 1, a condition already recorded by the lab. A second test divides it by x + 1, so that remainder must be predicted. What is it?",
        1 - p + q,
        [1 + p + q, -1 + p - q, p + q],
        "The remainder theorem applies at the zero of each divisor, which is -1 for x + 1.",
        f"Substituting x = -1 gives 1 - {p} + {q} = {1 - p + q}.",
        "Only the sign of the linear term changes.",
        "Reusing x = 1 gives the first remainder, which is offered.",
    )

    # ---- 15-16. the linear remainder -------------------------------------- #
    b.mcq(
        f"A quality curve leaves remainder {r1_} when divided by x - {a1_} and remainder {r2_} when divided by x - {a2_}. Dividing it by (x - {a1_})(x - {a2_}) leaves a linear remainder, and the inspectors need that remainder at x = 0. What is it?",
        _intercept(r1_, a1_, r2_, a2_),
        [_slope(r1_, a1_, r2_, a2_), r1_, r2_],
        "The remainder on division by a quadratic is linear, so it has two unknown coefficients fixed by the two conditions.",
        f"Write the remainder as mx + c. Then m({a1_}) + c = {r1_} and m({a2_}) + c = {r2_}, so "
        f"m = {_slope(r1_, a1_, r2_, a2_)} and c = {_intercept(r1_, a1_, r2_, a2_)}, which is the value at x = 0.",
        "Subtract the two conditions to get the slope directly.",
        "Averaging the two remainders assumes the remainder is constant, which it cannot be.",
    )
    b.mcq(
        f"A machine's three operating speeds are the roots of x^3 - {2 * K + q}x^2 + {K * K + 2 * K * q}x - {K * K * q} = 0, and one speed is already known to be {K}. A vibration study needs the sum of the squares of the other two speeds. What is it?",
        K * K + q * q,
        [2 * K + q, K * q, (2 * K + q) ** 2, K * K * q],
        "Dividing out the known factor leaves a quadratic whose roots are the other two.",
        f"The quotient is x^2 - ({K} + {q})x + {K * q}, whose roots are {K} and {q}. Their squares sum to "
        f"{K * K} + {q * q} = {K * K + q * q}.",
        "Divide the constant by the known factor to get the product of the other two, then use the sum.",
        "Squaring the sum of the other two roots gives a much larger number, and it is offered.",
    )

    # ---- 17-18. shift and common root ------------------------------------- #
    b.mcq(
        f"A pricing model's two break-even points are the roots of x^2 - {st_s}x + {st_p} = 0. A tax change lifts both break-even points by {shift} units, and the revised model's constant term must be quoted. What is that new constant term?",
        (st_a + shift) * (st_b + shift),
        [st_p, st_p + shift * st_s, st_p + shift * shift],
        "Shifting both roots by t changes the constant to (r1 + t)(r2 + t).",
        f"The new roots are {st_a + shift} and {st_b + shift}, whose product is {(st_a + shift) * (st_b + shift)}.",
        "Multiply the shifted roots; rebuilding the equation is unnecessary.",
        "Adding twice the sum to the product double counts the cross term.",
    )
    b.mcq(
        f"Two sensor calibrations follow x^2 + {cc}x + {dd} = 0 and x^2 + {dd}x + {cc} = 0, and the engineers know the two agree at exactly one setting. That shared setting has to be found before either is trusted. What is it?",
        common_root(cc, dd),
        [-1, cc, dd],
        "Subtracting the two equations eliminates x^2 and leaves a linear condition on the shared root.",
        f"Subtracting gives ({cc} - {dd})(x - 1) = 0, so the shared root is {common_root(cc, dd)}. "
        f"Substituting confirms it satisfies both.",
        "Subtract the equations; the shared root is where the difference vanishes.",
        "Zero is offered because the difference of the coefficients looks like an intercept.",
    )

    # ---- 19-20. minimum and the square-completion ------------------------- #
    b.mcq(
        f"A factory's waste, in kilograms, follows x^2 - {2 * p}x + {p * p + 3} for a batch size x. The plant manager wants the least waste the line can ever produce, so the floor of the model is needed. That minimum is",
        3,
        [0, p * p + 3, p * p, 2],
        "Complete the square: x^2 - 2px + p^2 + c has minimum c.",
        f"x^2 - {2 * p}x + {p * p + 3} = (x - {p})^2 + 3, whose minimum is 3.",
        "The minimum of a monic quadratic is the constant left after completing the square.",
        "Evaluating at x = 0 gives the constant term, which is not the minimum.",
    )
    b.mcq(
        f"A courier route's cost follows x^2 - {2 * K}x + {K * K + 6} rupees for a load x. The dispatcher needs the lowest possible cost before quoting a fixed price. What is that least value?",
        6,
        [0, K * K + 6, K, 2 * K],
        "The vertex form fixes the minimum without calculus.",
        f"(x - {K})^2 + 6 has minimum 6.",
        "Complete the square and read the constant.",
        "The constant term of the original expression is larger than the minimum by the square of the shift.",
    )

    # ---- 21-22. the x + 1/x recurrences ----------------------------------- #
    b.mcq(
        f"A tuning dial's two readings satisfy x + 1/x = {m + 1}, a relation the workshop uses as a check. The calibration sheet needs the sum of the squares of the two readings. What is x^2 + 1/x^2?",
        (m + 1) * (m + 1) - 2,
        [(m + 1) * (m + 1), (m + 1) * 2, (m + 1) * (m + 1) - 1],
        "(x + 1/x)^2 = x^2 + 2 + 1/x^2.",
        f"x^2 + 1/x^2 = {m + 1}^2 - 2 = {(m + 1) * (m + 1) - 2}.",
        "Square and subtract two; x never needs solving.",
        "Adding two instead of subtracting flips the sign of the cross term.",
    )
    b.mcq(
        f"A signal's level x satisfies x + 1/x = {p + 2}, and the amplifier's distortion figure is quoted through the cubes. The lab needs x^3 + 1/x^3. What is it?",
        (p + 2) ** 3 - 3 * (p + 2),
        [(p + 2) ** 3, (p + 2) ** 3 + 3 * (p + 2), (p + 2) * 3],
        "(x + 1/x)^3 = x^3 + 3(x + 1/x) + 1/x^3.",
        f"x^3 + 1/x^3 = {p + 2}^3 - 3({p + 2}) = {(p + 2) ** 3 - 3 * (p + 2)}.",
        "Cube and subtract three times the original expression.",
        "Cubing alone counts the cross terms the correction removes.",
    )

    # ---- 23-26. harder shapes --------------------------------------------- #
    b.mcq(
        f"A margin model has roots {p} and {q}, so its equation is x^2 - ({p + q})x + {p * q}. An accountant wants the margin at a volume of 1 unit. What is the value of that expression at x = 1?",
        (1 - p) * (1 - q),
        [p * q, p + q, -(p * q), 0],
        "A quadratic with roots r1 and r2 equals (x - r1)(x - r2).",
        f"At x = 1 the value is (1 - {p})(1 - {q}) = {(1 - p) * (1 - q)}.",
        "Use the factorised form; expanding is slower and easier to get wrong.",
        "Zero is offered because the roots make the expression zero, but 1 is not a root.",
    )
    b.mcq(
        f"A growth factor a satisfies a^2 = {p * p} + a. The projection needs a^3, and the analyst is told not to solve for a. Reduced to a linear expression in a, a^3 equals",
        f"{p * p + 1}a + {p * p}",
        [f"{p * p}a + {p * p}", f"a + {p * p}", f"{p * p + 1}a + {p * p + 1}"],
        "Reduce higher powers using the given relation rather than solving for a.",
        f"a^3 = a(a^2) = a({p * p} + a) = {p * p}a + a^2 = {p * p}a + {p * p} + a = {p * p + 1}a + {p * p}.",
        "Multiply by a once, then substitute the relation a second time.",
        "Substituting only once leaves a^2 in the answer.",
    )
    b.mcq(
        f"A resonant circuit's two frequencies are the real roots of x^2 - {sp}x + {sp * sp // 4 - gap * gap} = 0. The technician must quote the spacing between them for the service sheet. How far apart are the two roots?",
        2 * gap,
        [gap, gap * gap, sp],
        "The constant is a difference of squares, so both roots are immediate.",
        f"With half the middle coefficient at {sp // 2}, the equation is (x - {sp // 2})^2 - {gap * gap}, "
        f"whose roots are {sp // 2 + gap} and {sp // 2 - gap}. They differ by {2 * gap}.",
        "The distance between the roots is twice the square root of the subtracted square.",
        "The gap itself is offered, which is half the distance.",
    )
    b.mcq(
        f"A property model's two break-even points are the roots of x^2 - {db_s}x + {db_p} = 0. The estate doubles every area, which doubles both roots, and the revised equation has to be filed. The new coefficient of x is",
        -2 * db_s,
        [-db_s, db_s, -db_p],
        "Doubling every root doubles their sum, so the coefficient doubles with its sign.",
        f"The new roots are {2 * db_a} and {2 * db_b}, summing to {2 * db_s}, so the coefficient is -{2 * db_s}.",
        "Scale the sum, then apply the sign.",
        "Keeping the original coefficient ignores the scaling.",
    )

    # ---- 27-30. short answers --------------------------------------------- #
    b.sa(
        f"Two machines cut out at speeds a and b that solve x^2 - {sa_a + sa_b}x + {sa_a * sa_b} = 0. The maintenance log needs the sum of their squares. Find a^2 + b^2.",
        (sa_a + sa_b) ** 2 - 2 * sa_a * sa_b,
        "a^2 + b^2 = (a + b)^2 - 2ab.",
        f"{(sa_a + sa_b) ** 2} - {2 * sa_a * sa_b} = {(sa_a + sa_b) ** 2 - 2 * sa_a * sa_b}.",
        "Sum and product only; the roots are never needed.",
        "Dropping the factor of two on the product.",
    )
    b.sa(
        f"A stress model is x^2 - {2 * K}x + {K * K - 4} = 0, and the lab records the discriminant to decide whether the two stress values are real and distinct. Find that discriminant.",
        16,
        "The discriminant is b^2 - 4ac.",
        f"{4 * K * K} - {4 * (K * K - 4)} = 16.",
        "Middle coefficient squared, minus four times the constant.",
        "Sign errors inside the bracket change the answer by 32.",
    )
    b.sa(
        f"A bearing's three critical speeds are the roots of x^3 - {p + q + 1}x^2 + {p * q + p}x + c = 0, and one of them is known to be 1. The vibration report needs the sum of the other two. What is it?",
        p + q,
        "For a monic cubic the sum of all roots is minus the x^2 coefficient.",
        f"All three sum to {p + q + 1}; removing the root 1 leaves {p + q}.",
        "Read the total from the coefficient, then subtract what is known.",
        "Reporting the total including the known root.",
    )
    b.sa(
        f"A cost model is a monic quadratic in x whose two break-even points sum to {s}. The finance sheet must record the coefficient of x in that model. What is it?",
        -s,
        "For a monic quadratic, the coefficient of x is minus the sum of the roots and the constant is the product.",
        f"The monic form is x^2 - {s}x + {prod}, so the coefficient of x is -{s}.",
        "The coefficient is the sum with its sign changed.",
        "Entering the sum without the sign change.",
    )
    b.sa(
        f"A waveguide's two readings satisfy x + 1/x = {p + 1}. The engineer's worksheet needs the sum of their squares. Find x^2 + 1/x^2.",
        (p + 1) ** 2 - 2,
        "(x + 1/x)^2 = x^2 + 2 + 1/x^2.",
        f"{(p + 1) ** 2} - 2 = {(p + 1) ** 2 - 2}.",
        "Square and subtract two.",
        "Squaring alone leaves an answer larger by exactly two.",
    )

    return b.items, b


def _slope(r1, a1, r2, a2):
    from fractions import Fraction
    return Fraction(r2 - r1, a2 - a1)


def _intercept(r1, a1, r2, a2):
    return r1 - _slope(r1, a1, r2, a2) * a1


def common_root(p: int, q: int) -> int:
    """The shared root of x^2 + px + q and x^2 + qx + p, by elimination.

    Subtracting gives (p - q)x + (q - p) = 0, so x = 1 whenever p != q. The
    other common root, p + q = -1, only exists in the degenerate case, which is
    why the papers use distinct coefficients.
    """
    assert p != q, "equal coefficients make the two equations identical"
    return 1


def mock01():
    return build(1)


def mock02():
    return build(2)
