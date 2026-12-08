"""Linear Equations in Two and Three Variables - two 30-item mocks.

Both papers are built the same way: one block per skill, and the numbers are
different between papers so the second paper is a fresh attempt rather than a
memory test. Within a paper no stem shape appears more than twice, which is the
whole point of the rewrite.

Shapes covered:

  * elimination where only x + y or x - y is asked, so the system is read
    structurally instead of solved;
  * the symmetric pair (sum, sum of squares) and (difference, product), which
    are the two identities Indore returns to;
  * the consistency conditions - one k for no solution, one k for infinitely
    many - which are always separated by whether the constants match;
  * lattice points on a line, counted by residue rather than by listing;
  * three-variable elimination, including the case where the third equation
    gives a difference instead of a sum;
  * word problems that must be modelled: ages, mixtures, simple interest,
    boats against a current, and two mechanical rate problems.

Design constraints worth stating, because they were violated in an earlier
draft: no parameter set may be degenerate (a mixture whose two strengths are
equal, two "parallel" lines that are actually the same line, a boat whose
journey implies a negative speed), and no answer is ever written as a literal.
Every answer below is computed from the parameters, and `verify.py` re-derives
each one from the printed stem.
"""
from __future__ import annotations

from fractions import Fraction

from kit import Builder

TOPIC = "Algebra — Linear Equations"


def pair_solutions(a: int, b: int, c: int) -> list[tuple[int, int]]:
    """Positive-integer solutions of ax + by = c."""
    out = []
    for y in range(1, c // b + 1):
        rem = c - b * y
        if rem > 0 and rem % a == 0:
            out.append((rem // a, y))
    return out


def _num(v):
    """Render an exact Fraction as the paper prints it."""
    f = Fraction(v)
    if f.denominator == 1:
        return f.numerator
    return round(float(f), 3)


def build(paper: int):
    b = Builder("alg-lin-m%d" % paper, TOPIC, seed=9100 + paper, sa_style="q")

    # ------------------------------------------------------------------ #
    # parameters. Two independent sets, nothing shared across papers.
    # ------------------------------------------------------------------ #
    if paper == 1:
        sums = [((3, 5, 2, 3), (2, 5)), ((4, 5, 2, 4), (4, 3))]      # (coeffs, (x, y))
        syms = [(5, 2), (6, 4)], [(5, 2), (9, 3)]
        nosol = (2, 5, 12, 6, 30)          # a, b1, c1, a2, c2  -> k_parallel
        inf = (5, 7, 17)
        latt = [(7, 11, 242), (5, 12, 300)]
        trip = (3, 4, 5)
        zsys = (3, 4, 5, "sum")
        age = (3, 4, 5, 2)
        mix = (20, 50, 60, 30)
        si = (6000, 8, 12, 560)
        boat = (60, 20, 4, 30, 50, 6)
        area = (3, 4, 12)
        isum = (4, 5, 20)
        par = (3, 3, 209)
        meet = (1, 2, 3, 8, 0, 2, 4, 10)
        kfail = (3, 5, 2, 1, 8)            # b, c, d, k+one, f
        shop = (5, 20, 12, 165)
        recip = (15, 3, 10)
        pipes = (12, 20, 30)
        dp = [(1, 12), (2, 15)]
        digit = (7, 9)
        ss = [(2, 7)] * 0
        sa_xy = (5, 8, 61, 3, 5, 38)
        sa_lat = (4, 9, 209)
        sa_ss = (9, 53)
        sa_z = (12, 26, 64)
    else:
        sums = [((3, 5, 2, 3), (3, 7)), ((4, 5, 2, 4), (5, 6))]
        syms = [(7, 3), (5, 3)], [(7, 3), (8, 4)]
        nosol = (2, 6, 14, 8, 40)
        inf = (3, 5, 11)
        latt = [(4, 9, 218), (6, 11, 200)]
        trip = (2, 6, 7)
        zsys = (2, 6, 7, "sum")
        age = (5, 3, 10, 2)
        mix = (20, 45, 60, 30)
        si = (9000, 6, 10, 700)
        boat = (48, 16, 4, 40, 25, 5)
        area = (6, 8, 48)
        isum = (5, 10, 50)
        par = (4, 3, 218)
        meet = (2, 3, 4, 11, 0, 1, 3, 10)
        kfail = (3, 5, 2, 2, 8)
        shop = (8, 25, 13, 206)
        recip = (12, 3, 8)
        pipes = (12, 18, 36)
        dp = [(8, 9), (3, 10)]
        digit = (8, 36)
        sa_xy = (5, 8, 89, 3, 5, 55)
        sa_lat = (6, 11, 200)
        sa_ss = (12, 74)
        sa_z = (15, 35, 89)

    # ------------------------------------------------------------------ #
    # 1-2. elimination, asked structurally
    # ------------------------------------------------------------------ #
    for (c, (xv, yv)) in sums:
        a1, b1, a2, b2 = c
        b.mcq(
            f"A hotel quotes two packages: {a1}x + {b1}y = {a1 * xv + b1 * yv} rupees for one booking "
            f"and {a2}x + {b2}y = {a2 * xv + b2 * yv} for a second, where x is the nightly rate and y the "
            f"meal charge. The accountant needs the two added together for the ledger. What is x + y?",
            xv + yv,
            [xv - yv, xv * yv, a1 * xv + b1 * yv],
            "The sum of the variables sits between the two equations; adding them is enough when the coefficients are close.",
            f"Eliminating gives x = {xv} and y = {yv}, so x + y = {xv + yv}.",
            f"With a determinant of {a1 * b2 - a2 * b1} the two variables come out as whole numbers, so solve and add.",
            "Stopping at x and entering that value instead of the sum.",
        )

    # ------------------------------------------------------------------ #
    # 3-4. the symmetric pair x - y
    # ------------------------------------------------------------------ #
    for (a1, b1), (xv, yv) in syms:
        b.mcq(
            f"A courier bills two routes at {a1}x + {b1}y = {a1 * xv + b1 * yv} hundred rupees and the "
            f"mirrored {b1}x + {a1}y = {b1 * xv + a1 * yv}, with x and y the fixed and the variable part. "
            f"The auditor only needs the gap between those two parts. What is x - y?",
            xv - yv,
            [yv - xv, xv + yv, xv * yv],
            "Subtracting the two equations gives (a - b)(x - y) directly, so neither variable needs to be found.",
            f"Subtracting: ({a1} - {b1})(x - y) = {a1 * xv + b1 * yv - (b1 * xv + a1 * yv)}, so x - y = {xv - yv}.",
            "In this symmetric shape subtract the equations rather than solving them.",
            "Reversing the subtraction gives the negative, which is offered.",
        )

    # ------------------------------------------------------------------ #
    # 5. sum and sum of squares -> product
    # ------------------------------------------------------------------ #
    p, q = (5, 2) if paper == 1 else (7, 1)
    s, t = p + q, p * p + q * q
    b.mcq(
        f"Two square floor tiles have sides adding to {s} and squares adding to {t} square units. The "
        f"tiler must cut a rectangle to the two side lengths, so the product of those lengths is needed. "
        f"What is their product?",
        p * q,
        [s * s - t, t - s * s if t > s * s else s * s - t + 1, t - s],
        "(x + y)^2 = x^2 + 2xy + y^2, so the cross term is recoverable from the other two.",
        f"2xy = {s}^2 - {t} = {s * s - t}, so xy = {p * q}.",
        "Square the sum, subtract the sum of squares, then halve.",
        f"{s * s} - {t} = {s * s - t} is 2xy, not xy: the halving is the step that gets dropped.",
    )

    # ------------------------------------------------------------------ #
    # 6-7. difference and product -> sum of squares
    # ------------------------------------------------------------------ #
    for d_, pr in dp:
        b.mcq(
            f"Two gear settings differ by {d_} and their product is fixed at {pr}. The vibration note "
            f"needs the sum of their squares to size the damper. What is the sum of their squares?",
            d_ * d_ + 2 * pr,
            [d_ * d_ + pr, d_ * d_, 2 * pr],
            "x^2 + y^2 = (x - y)^2 + 2xy.",
            f"x^2 + y^2 = {d_}^2 + 2({pr}) = {d_ * d_ + 2 * pr}.",
            "Use the difference form and add the cross term; the numbers themselves are not needed.",
            f"Using {(d_ * d_)} alone treats the cross term as zero.",
        )

    # ------------------------------------------------------------------ #
    # 8. no solution vs infinitely many
    # ------------------------------------------------------------------ #
    a, b1, c1, a2, c2 = nosol
    k_nosol = Fraction(a2 * b1, a)
    b.mcq(
        f"A planner works with the rules {a}x + {b1}y = {c1} and {a2}x + ky = {c2}, where k is a setting "
        f"still to be chosen. The board asks for the k that makes the two rules contradict each other, "
        f"so that no solution exists. For what value of k does the system have no solution?",
        k_nosol,
        [b1, a2, Fraction(a * b1, a2)],
        "No solution means the lines are parallel and distinct: the coefficients are proportional, the constants are not.",
        f"Proportionality needs {a}/{a2} = {b1}/k, so k = {_num(k_nosol)}. Then the constants are in ratio "
        f"{c1}:{c2}, which is not {a}:{a2}, so the lines are parallel and never meet.",
        "Match the coefficient ratio first, then check the constants do not carry the same ratio.",
        f"k = {b1} copies the y-coefficient instead of scaling it, which leaves a single intersection.",
    )
    pa, pb, pr_ = inf
    b.mcq(
        f"A worksheet lists {pa}x + {pb}y = {pr_} and a second rule {pa * 3}x + ky = {pr_ * 3}, with k "
        f"left as a blank. The instructor wants the blank filled so that the second rule says nothing "
        f"new and every solution of the first satisfies both. For what value of k do the equations have "
        f"infinitely many solutions?",
        pb * 3,
        [pb, pa * 3, pa + pb],
        "Infinitely many solutions means the second equation is a multiple of the first, constants included.",
        f"{pa * 3}/{pa} = 3 and {pr_ * 3}/{pr_} = 3 already agree, so k must carry the same ratio: k = {pb} x 3 = {pb * 3}.",
        "Divide the constant column first; if those ratios agree the coefficient ratio is forced.",
        f"k = {pb} leaves exactly one solution, which is the more familiar question.",
    )

    # ------------------------------------------------------------------ #
    # 9-10. lattice points
    # ------------------------------------------------------------------ #
    for a1, bb1, cc1 in latt:
        sols = pair_solutions(a1, bb1, cc1)
        n = len(sols)
        b.mcq(
            f"A till can only dispense notes of {a1} and {bb1} hundred rupees, and the manager has to pay "
            f"exactly {cc1} hundred with both kinds showing. Every split of the {cc1} into the two "
            f"denominations is one load the machine will accept. How many positive-integer ordered "
            f"pairs (x, y) satisfy {a1}x + {bb1}y = {cc1}?",
            n,
            [n + 1, n - 1, n + 2] if n > 2 else [n + 1, n + 2, n + 3],
            "One variable steps by the other's coefficient, so the count is the number of steps that keep both positive.",
            f"Modulo {bb1} the equation gives x = {sols[0][0]} mod {bb1}. The pairs are "
            + ", ".join(f"({u}, {v})" for u, v in sols) + f", so there are {n}.",
            f"Find one solution by inspection, then step x by {bb1} and y down by {a1} until a value reaches zero.",
            "Counting the pair whose second coordinate is 0 as positive adds exactly one.",
        )

    # ------------------------------------------------------------------ #
    # 11. three unknowns, asking for the sum of squares
    # ------------------------------------------------------------------ #
    x3, y3, z3 = trip
    b.mcq(
        f"A workshop's three lines are tied by the quotas x + y + z = {x3 + y3 + z3}, "
        f"x + 2y + 3z = {x3 + 2 * y3 + 3 * z3} and 2x - y + z = {2 * x3 - y3 + z3}, where x, y and z are "
        f"the line outputs. The bonus sheet needs the sum of the squares of those outputs. What is "
        f"x^2 + y^2 + z^2?",
        x3 ** 2 + y3 ** 2 + z3 ** 2,
        [(x3 + y3 + z3) ** 2, x3 ** 2 + y3 ** 2, 3 * (x3 + y3 + z3)],
        "Three equations in three unknowns: eliminate one variable at a time, there is no shortcut that skips it.",
        f"The solution is x = {x3}, y = {y3}, z = {z3}, so the sum of squares is "
        f"{x3 ** 2} + {y3 ** 2} + {z3 ** 2} = {x3 ** 2 + y3 ** 2 + z3 ** 2}.",
        "Combine the first two equations to kill z, which is the only variable with coefficient 3.",
        "Squaring the sum of the variables gives a much larger number than summing their squares.",
    )

    # ------------------------------------------------------------------ #
    # 12. three unknowns where two are given as differences
    # ------------------------------------------------------------------ #
    b.mcq(
        f"Three tanks hold x, y and z hundred litres, with x + y + z = {x3 + y3 + z3}. The gauges also "
        f"record that x - y = {x3 - y3} and y - z = {y3 - z3}. The delivery note is made out for the "
        f"third tank alone. What is z?",
        z3,
        [x3, y3, z3 + 1],
        "Substitute the two difference relations into the sum; the variable left over is the one with no equation of its own.",
        f"x = z + {x3 - z3} and y = z + {y3 - z3}, so (z + {x3 - z3}) + (z + {y3 - z3}) + z = "
        f"{x3 + y3 + z3}, giving z = {z3}.",
        "Express both other variables in terms of the target before substituting.",
        "x comes out of the substitution first and is offered because it arrives first.",
    )

    # ------------------------------------------------------------------ #
    # 13. ages
    # ------------------------------------------------------------------ #
    ap, ak, aq, al = age
    # f - ap = ak(s - ap) ; f + aq = al(s + aq)
    det = ak - al
    son = (ak * ap + al * aq - ap - aq) / det
    fat = ak * son - ak * ap + ap
    b.mcq(
        f"A personnel file records that {ap} years ago a father was {ak} times as old as his son, and "
        f"that in {aq} years he will be {al} times as old. The pension form needs the father's age today, "
        f"not the son's. What is the father's present age?",
        _num(round(fat)),
        [_num(round(son)), _num(round(fat + aq)), _num(round(fat - ap))],
        "Each time clause is its own equation; the pair is solved afterwards.",
        f"f - {ap} = {ak}(s - {ap}) and f + {aq} = {al}(s + {aq}). Eliminating f gives "
        f"s = {_num(round(son))} and f = {_num(round(fat))}.",
        "Subtract the two equations to remove f before expanding anything.",
        "The son's age falls out first and is offered because it is the number just computed.",
    )

    # ------------------------------------------------------------------ #
    # 14. mixtures
    # ------------------------------------------------------------------ #
    lp, hp, vol, tgt = mix
    litres = Fraction((tgt - lp) * vol, hp - lp)
    b.mcq(
        f"A plant blends {vol} litres at {tgt}% strength from two stock tanks, one at {lp}% and the other "
        f"at {hp}%. The batch record lists both volumes, and the stronger tank is the one being metered. "
        f"How many litres of the {hp}% solution are used?",
        _num(litres),
        [_num(vol - litres), Fraction(vol, 2), tgt - lp],
        "Two equations: the volumes add to the total, and the solute adds to the stated strength.",
        f"{lp}a + {hp}b = {tgt * vol} with a + b = {vol} gives ({hp - lp})b = {tgt * vol - lp * vol}, so b = {_num(litres)}.",
        f"The split is {tgt - lp} parts of the {lp}% to {hp - tgt} parts of the {hp}% - here {tgt - lp}:{hp - tgt}.",
        "The volume of the weaker solution is offered, and it is the complement rather than the answer.",
    )

    # ------------------------------------------------------------------ #
    # 15. simple interest split
    # ------------------------------------------------------------------ #
    principal, r1, r2, interest = si
    at_high = Fraction(interest * 100 - r1 * principal, r2 - r1)
    b.mcq(
        f"An investor places {principal} rupees across two fixed deposits paying {r1}% and {r2}% simple "
        f"interest, and the passbook shows {interest} rupees of interest for the year. The tax return "
        f"needs the amount in the better-paying deposit. How much is invested at {r2}%?",
        _num(at_high),
        [_num(principal - at_high), int(principal) // 2, interest * 100 // r2],
        "The two amounts add to the principal and their interest adds to the stated total.",
        f"{r1}a + {r2}b = {interest * 100} with a + b = {principal} gives ({r2} - {r1})b = "
        f"{interest * 100} - {r1 * principal}, so b = {_num(at_high)}.",
        f"Interest at {r1}% on the whole sum is the floor; each unit moved to {r2}% adds {r2 - r1} units of that floor.",
        "The amount at the lower rate is offered, and it is the complement rather than the answer.",
    )

    # ------------------------------------------------------------------ #
    # 16. boats
    # ------------------------------------------------------------------ #
    d1, u1, t1, d2, u2, t2 = boat
    det_b = d1 * u2 - d2 * u1
    invD = Fraction(t1 * u2 - t2 * u1, det_b)
    invU = Fraction(d1 * t2 - d2 * t1, det_b)
    still = (1 / invD + 1 / invU) / 2
    b.mcq(
        f"A ferry's log shows {d1} km downstream and {u1} km upstream covered in {t1} hours, and {d2} km "
        f"downstream with {u2} km upstream in {t2} hours on the same river. The harbour office needs the "
        f"ferry's own speed, with the current taken out. What is its speed in still water, in km/h?",
        _num(still),
        [_num(1 / invD), _num(1 / invU), _num(still * 2)],
        "Substitute u = 1/D and v = 1/U to turn the distance equations into linear ones in the reciprocals.",
        f"{d1}u + {u1}v = {t1} and {d2}u + {u2}v = {t2}. So D = {_num(1 / invD)} and U = {_num(1 / invU)}, "
        f"and still-water speed is (D + U)/2 = {_num(still)}.",
        "The current cancels in the average of the two speeds over ground.",
        "Downstream speed is boat plus current and is offered because it is the larger, easier number.",
    )

    # ------------------------------------------------------------------ #
    # 17-18. intercept geometry
    # ------------------------------------------------------------------ #
    aa, ab, ac = area
    b.mcq(
        f"A triangular plot has one edge along the line {aa}x + {ab}y = {ac}, which cuts the two survey "
        f"axes at A and B, and its third corner at the origin O. The valuer charges by area, so triangle "
        f"OAB has to be measured. What is its area?",
        _num(Fraction(ac * ac, 2 * aa * ab)),
        [aa * ab, aa + ab, 2 * (aa + ab)],
        "The intercepts are where the other variable is zero, so the triangle is right-angled at O.",
        f"The intercepts are {Fraction(ac, aa)} and {Fraction(ac, ab)}, so the area is half their product, "
        f"{_num(Fraction(ac * ac, 2 * aa * ab))}.",
        f"For Ax + By = C the area against the axes is C^2/(2AB).",
        "Dropping the half gives a rectangle rather than a triangle.",
    )
    ia, ib, ic = isum
    b.mcq(
        f"A fence line follows {ia}x + {ib}y = {ic} and meets the north and east boundaries of a site "
        f"at A and B. The boundary survey records the two intercepts added together as one figure. Find "
        f"the sum of the x-intercept and the y-intercept.",
        _num(Fraction(ic, ia) + Fraction(ic, ib)),
        [_num(Fraction(ic, ia) * Fraction(ic, ib)), _num(Fraction(ic, ia)), _num(Fraction(ic, ib))],
        "Each intercept is found by setting the other variable to zero.",
        f"The intercepts are {Fraction(ic, ia)} and {Fraction(ic, ib)}, whose sum is "
        f"{_num(Fraction(ic, ia) + Fraction(ic, ib))}.",
        "The intercept form x/p + y/q = 1 names both intercepts at once.",
        "Multiplying the intercepts answers the area question instead.",
    )

    # ------------------------------------------------------------------ #
    # 19. parallel lines, counted honestly
    # ------------------------------------------------------------------ #
    pa1, pb1, pc1 = par
    b.mcq(
        f"A surveyor plots two roads, {pa1}x + {pb1}y = {pc1} and {2 * pa1}x + {2 * pb1}y = "
        f"{2 * pc1 + 3}, and must say whether they meet before the junctions are drawn. How many points "
        f"of intersection do the two lines have in the plane?",
        0,
        [1, 2, 3],
        "Two lines meet exactly once unless their coefficients are proportional; then they are parallel or identical.",
        f"The coefficient ratios agree ({2 * pa1}/{pa1} = {2 * pb1}/{pb1} = 2) but the constants give "
        f"{2 * pc1 + 3}/{pc1}, which is not 2. The lines are therefore parallel and distinct: no intersection.",
        "Compare the constant ratio last; equal coefficients alone prove nothing.",
        "Proportional coefficients with a mismatched constant is the no-solution case, not the infinite one.",
    )

    # ------------------------------------------------------------------ #
    # 20. intersection of two lines given by points
    # ------------------------------------------------------------------ #
    x1, y1, x2, y2, x3, y3, x4, y4 = meet
    m1 = Fraction(y2 - y1, x2 - x1)
    m2_ = Fraction(y4 - y3, x4 - x3)
    xm = (y3 - y1 - m2_ * x3 + m1 * x1) / (m1 - m2_)
    ym = y1 + m1 * (xm - x1)
    b.mcq(
        f"A road runs straight through the survey points ({x1}, {y1}) and ({x2}, {y2}), and a second road "
        f"runs through ({x3}, {y3}) and ({x4}, {y4}). Their junction falls at (a, b), and the sign board is "
        f"ordered by the sum of its coordinates. What is a + b?",
        _num(xm + ym),
        [_num(xm - ym), _num(xm), _num(m1 + m2_)],
        "Two points fix a line; two lines fix their intersection.",
        f"The first line is y = {_num(m1)}x + {_num(y1 - m1 * x1)} and the second is y = {_num(m2_)}x + "
        f"{_num(y3 - m2_ * x3)}. Solving gives ({_num(xm)}, {_num(ym)}), so a + b = {_num(xm + ym)}.",
        "Equate the two slope-intercept forms; there is no need to build the general equations.",
        "The two slopes sum to something coincidental and small, which is offered.",
    )

    # ------------------------------------------------------------------ #
    # 21. two values of k that destroy uniqueness
    # ------------------------------------------------------------------ #
    kf_b, kf_c, kf_d, kf_one, kf_f = kfail
    b.mcq(
        f"A control panel sets a gain k in the rules kx + {kf_b}y = {kf_c} and {kf_d}x + (k + {kf_one})y = "
        f"{kf_f}. At two settings of that gain the pair stops pinning down a single operating point, and "
        f"the technician must quote the two settings as one figure. What is their sum?",
        -kf_one,
        [kf_one, kf_b * kf_d, -kf_b * kf_d],
        "Uniqueness fails exactly when the determinant vanishes; that gives a quadratic in k.",
        f"The determinant is k(k + {kf_one}) - {kf_b * kf_d} = 0, that is k^2 + {kf_one}k - {kf_b * kf_d} = 0. "
        f"The sum of its roots is -{kf_one}.",
        "The sum of the roots is minus the coefficient of k; the constant never needs factoring.",
        f"Reporting {kf_b * kf_d} gives the product of the roots, not their sum.",
    )

    # ------------------------------------------------------------------ #
    # 22. a shop problem, modelled
    # ------------------------------------------------------------------ #
    pen, note, nitems, paid = shop
    notebooks = Fraction(paid - pen * nitems, note - pen)
    b.mcq(
        f"A stationery shop sells pens at {pen} rupees each and notebooks at {note}, and a school order of "
        f"{nitems} items comes to {paid} rupees. The invoice has to list each kind separately, so the "
        f"notebooks must be counted. How many notebooks were bought?",
        _num(notebooks),
        [_num(nitems - notebooks), paid // note, _num(notebooks) - 1],
        "Two unknowns, one count equation and one money equation.",
        f"p + n = {nitems} and {pen}p + {note}n = {paid} give ({note} - {pen})n = {paid} - {pen * nitems}, "
        f"so n = {_num(notebooks)}.",
        "Subtract the cheap price from every item, then divide the excess by the price gap.",
        "The number of pens is offered, and it is the complement rather than the answer.",
    )

    # ------------------------------------------------------------------ #
    # 23. reciprocals
    # ------------------------------------------------------------------ #
    rs, rnum, rden = recip
    rprod = Fraction(rs, Fraction(rnum, rden))
    b.mcq(
        f"Two resistors in parallel combine by reciprocals: their values sum to {rs} and the sum of their "
        f"reciprocals is {rnum}/{rden}. The technician needs the product of the two values before fixing "
        f"the power rating. What is their product?",
        _num(rprod),
        [_num(rs), _num(Fraction(rs * rnum, rden)), _num(Fraction(rs, rden))],
        "1/a + 1/b = (a + b)/ab, so the product is the sum divided by the reciprocal sum.",
        f"({rs})/ab = {rnum}/{rden}, so ab = {rs} x {rden}/{rnum} = {_num(rprod)}.",
        "Rearrange before substituting; this is one step.",
        "Multiplying instead of dividing by the reciprocal sum is the usual slip.",
    )

    # ------------------------------------------------------------------ #
    # 24. pipes and a drain
    # ------------------------------------------------------------------ #
    pp1, pp2, pd = pipes
    rate = Fraction(1, pp1) + Fraction(1, pp2) - Fraction(1, pd)
    b.mcq(
        f"A reservoir is fed by two inlets that would each fill it alone in {pp1} and {pp2} minutes, and "
        f"drained by an outlet that would empty it in {pd} minutes. The shift engineer must report how "
        f"long the reservoir takes to fill with all three open at once. How long does it take?",
        _num(1 / rate),
        [_num(Fraction(pp1 * pp2, pp1 + pp2)), pp1, pd],
        "Rates add: each pipe contributes its own fraction of the tank per minute, and the drain subtracts.",
        f"Per minute the tank gains 1/{pp1} + 1/{pp2} - 1/{pd} = {_num(rate)}, so it fills in {_num(1 / rate)} minutes.",
        "Work in fractions of a tank per minute, never in minutes per tank.",
        "Ignoring the drain gives the two-pipe answer, which is offered.",
    )

    # ------------------------------------------------------------------ #
    # 25-30. short answers
    # ------------------------------------------------------------------ #
    qa1, qb1, qc1, qa2, qb2, qc2 = sa_xy
    det_sa = qa1 * qb2 - qb1 * qa2
    sa_x = Fraction(qc1 * qb2 - qb1 * qc2, det_sa)
    sa_y = Fraction(qa1 * qc2 - qc1 * qa2, det_sa)
    b.sa(
        f"A canteen's two takings satisfy {qa1}x + {qb1}y = {qc1} and {qa2}x + {qb2}y = {qc2}, where x "
        f"and y are the meal and drink prices in rupees. The owner wants the two prices added for the "
        f"board outside. Find x + y.",
        _num(sa_x + sa_y),
        "Eliminate one variable; the determinant here is small so the values are exact.",
        f"x = {_num(sa_x)} and y = {_num(sa_y)}, so x + y = {_num(sa_x + sa_y)}.",
        "Cross-multiply and divide by the determinant rather than substituting.",
        "Entering x alone instead of the sum.",
    )
    tk_cheap, tk_dear, tk_n, tk_total = (250, 400, 30, 9000) if paper == 1 else (150, 300, 40, 9600)
    b.sa(
        f"A benefit show sells two kinds of ticket, at {tk_cheap} and {tk_dear} rupees. The box office "
        f"records {tk_n} tickets and {tk_total} rupees for the evening. The organiser has to report the "
        f"premium seats sold. How many of the {tk_dear} tickets were sold?",
        Fraction(tk_total - tk_cheap * tk_n, tk_dear - tk_cheap),
        "Two unknowns, one count equation and one money equation.",
        f"c + d = {tk_n} and {tk_cheap}c + {tk_dear}d = {tk_total} give ({tk_dear} - {tk_cheap})d = "
        f"{tk_total - tk_cheap * tk_n}, so d = {Fraction(tk_total - tk_cheap * tk_n, tk_dear - tk_cheap)}.",
        "Charge the cheaper price for every ticket, then divide the excess by the price gap.",
        "Reporting the cheaper tickets gives the complement rather than the answer.",
    )
    ss_sum, ss_sq = sa_ss
    prod = Fraction(ss_sum * ss_sum - ss_sq, 2)
    dsquare = ss_sum * ss_sum - 4 * prod
    b.sa(
        f"A pair of survey readings has sum {ss_sum} and squares summing to {ss_sq}. The note must record "
        f"how far apart the two readings lie, as a positive difference. Find it.",
        _num(Fraction(int(dsquare ** Fraction(1, 2)), 1)),
        "(x - y)^2 = (x + y)^2 - 4xy, and xy follows from the sum and the sum of squares.",
        f"xy = ({ss_sum * ss_sum} - {ss_sq})/2 = {_num(prod)}. Then (x - y)^2 = {ss_sum * ss_sum} - "
        f"{4 * prod} = {_num(dsquare)}, so the difference is {_num(Fraction(int(dsquare ** Fraction(1, 2)), 1))}.",
        "Go straight to (x - y)^2 without finding either number.",
        "Reporting (x - y)^2 rather than its square root.",
    )
    zs_s, zs_t, zs_u = sa_z
    b.sa(
        f"Three machines' hourly rates x, y and z satisfy x + y + z = {zs_s}, x + 2y + 3z = {zs_t} and "
        f"x + 4y + 9z = {zs_u}. The cost sheet needs the third machine's rate on its own. Find z.",
        _num(solve_z(zs_s, zs_t, zs_u)),
        "The coefficients 1, 2, 3 and 1, 4, 9 make consecutive elimination clean.",
        f"Eliminating x gives y + 2z = {zs_t - zs_s} and 3y + 8z = {zs_u - zs_s}; three times the first "
        f"subtracted from the second leaves 2z = {2 * solve_z(zs_s, zs_t, zs_u)}, so z = {_num(solve_z(zs_s, zs_t, zs_u))}.",
        "Subtract the first equation from each of the others and work on the 2x2 that remains.",
        "Stopping once x or y is found answers a different question.",
    )
    dsum, ddiff = digit
    tens = Fraction(dsum + ddiff // 9, 2)
    units = dsum - tens
    b.sa(
        f"A licence plate carries a two-digit number whose digits sum to {dsum}, and the plate reads "
        f"{ddiff} more than the same two digits taken backwards. The clerk must write the number down. "
        f"Find the number.",
        _num(10 * tens + units),
        "A two-digit number is 10a + b and its reverse is 10b + a, so the difference is 9(a - b).",
        f"The digit difference is {ddiff // 9}, and the sum is {dsum}, so the digits are {_num(tens)} and "
        f"{_num(units)}. The number is {_num(10 * tens + units)}.",
        "The digit difference is the number difference divided by nine.",
        "Swapping tens and units reverses the answer.",
    )

    return b.items, b


def solve_z(s, t, u):
    """z from the three-equation pattern, by elimination."""
    from fractions import Fraction as F
    # rows: y + 2z = t - s ; 3y + 8z = u - s
    r1 = (F(1), F(2), F(t - s))
    r2 = (F(3), F(8), F(u - s))
    f = r2[0] / r1[0]
    zc = r2[2] - f * r1[2]
    zz = r2[1] - f * r1[1]
    return zc / zz


def mock01():
    return build(1)


def mock02():
    return build(2)
