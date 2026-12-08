"""Inequalities - two 30-item mocks.

These sets used to be the clearest example of the defect the whole rewrite
exists to remove: "How many integers satisfy x^2 - 8x + 12 < 0?" and twenty-nine
more like it. Every one was a single substitution, its median stem was seven
words, and the real algebra questions in this bank run to a median of twenty-
five and a quarter that pass forty. The maths was right and the level was wrong:
a candidate could do all sixty without once meeting an inequality inside a
question that had to be read.

What replaces them keeps the same skills - bounds, strictness, counting inside
an interval, the modulus, the discriminant - but each one now arrives inside a
situation where the inequality is the reasoning rather than the entire question:
a batting index that goes negative for a stretch of overs, a test with negative
marking where the answer is the fewest correct answers that earn a target, a
lift rated by weight, a machine's inspection tolerance, a depot sited between two
outlets. The arithmetic is still exact and still whole-numbered, so every answer
is checkable by hand and nothing depends on a decimal rendering.

Stems are written the way the real paper writes them - the scenario first, the
quantity wanted last, and the numbers inside the scenario rather than handed
over as an equation to solve. Nothing here is copied from a previous-year paper.
"""
from __future__ import annotations

import math
from fractions import Fraction

from kit import Builder, pick

TOPIC = "Algebra — Inequalities"


def ceil_div(a: int, b: int) -> int:
    return -(-a // b)


def count_ints(lo, hi, strict_lo=True, strict_hi=True) -> int:
    """Integers in an interval, with the endpoints optionally excluded."""
    lo_i = math.floor(lo) + 1 if strict_lo else math.ceil(lo)
    hi_i = math.ceil(hi) - 1 if strict_hi else math.floor(hi)
    return max(0, hi_i - lo_i + 1)


def build(paper: int):
    b = Builder("alg-ineq-m%d" % paper, TOPIC, seed=7700 + paper, sa_style="q")
    o = paper - 1

    # ---- 1. a quadratic that goes negative for a stretch ------------------ #
    r1, r2 = [(2, 7), (3, 7)][o]
    S, P = r1 + r2, r1 * r2
    slump = r2 - r1 - 1
    b.mcq(
        f"A batsman's strike-rate index, read after each completed over of an innings, is modelled by "
        f"n^2 - {S}n + {P}, where n is the number of overs bowled so far. The team analyst marks the "
        f"innings as a slump for exactly those whole-number values of n at which the index is negative. "
        f"For how many overs is the innings in a slump?",
        slump,
        pick(slump, slump + 2, slump + 1, r2 - r1, S, r2),
        "The index is a monic quadratic, so it dips below zero strictly between its two roots.",
        f"The index factors as (n - {r1})(n - {r2}), so it is negative for {r1} < n < {r2}. The whole "
        f"numbers there are {', '.join(str(v) for v in range(r1 + 1, r2))}, which is {slump} overs.",
        "Factor, then count only the integers strictly inside - the roots give zero, not a negative index.",
        f"Counting both roots as slumps gives {slump + 2}; the index is exactly zero at each of them.",
    )

    # ---- 2. negative marking, fewest correct answers --------------------- #
    N, T = [(40, 100), (50, 120)][o]
    need = ceil_div(T + N, 5)
    b.mcq(
        f"An entrance test has {N} questions. A correct answer earns 4 marks, a wrong answer costs 1 "
        f"mark, and every question has to be attempted. If a candidate answers x questions correctly and "
        f"the rest wrongly, what is the least value of x that still earns at least {T} marks?",
        need,
        pick(need, need + 1, need - 1, T // 4, N - need, N),
        "Turn the marking scheme into one inequality in x, remembering that the wrong answers number "
        "N - x.",
        f"4x - ({N} - x) >= {T} becomes 5x - {N} >= {T}, so x >= {T + N}/5 = {need}.",
        "Every wrong answer costs a mark that a right answer would have earned, so each swap is worth "
        "five marks, not four.",
        f"{T // 4} comes from ignoring the penalty and is {need - T // 4} short of what is needed.",
    )

    # ---- 3. least whole width of a plot ---------------------------------- #
    d, A = [(3, 88), (4, 140)][o]
    w = 1
    while w * (w + d) < A:
        w += 1
    b.mcq(
        f"A rectangular vegetable plot is {d} metres longer than it is wide, and its area has to be at "
        f"least {A} square metres. What is the least whole-number width the plot can have, in metres?",
        w,
        pick(w, w - 1, w + 1, A // (w + d), d, int(A ** 0.5)),
        "Write the area as w(w + d) and find the first whole number where it clears the target.",
        f"w(w + {d}) = w^2 + {d}w must reach {A}. At w = {w - 1} the area is {(w - 1) * (w - 1 + d)}, "
        f"short of {A}; at w = {w} it is {w * (w + d)}, which clears it.",
        "Try the square root of the area as a first guess, then step up until the width clears it.",
        f"w = {w - 1} gives {(w - 1) * (w - 1 + d)} square metres, which is below the {A} required.",
    )

    # ---- 4. inspection tolerance ----------------------------------------- #
    Lg, tol = [(50, 3), (80, 5)][o]
    accepted = 2 * tol - 1
    b.mcq(
        f"A machine is set to cut metal rods to {Lg} mm. A rod passes inspection when its length differs "
        f"from {Lg} mm by strictly less than {tol} mm. How many whole-number lengths, in millimetres, "
        f"pass inspection?",
        accepted,
        pick(accepted, accepted + 2, 2 * tol, tol, accepted + 1, Lg),
        "A tolerance band is a modulus inequality, and 'strictly less' leaves both edges outside it.",
        f"The accepted lengths are those with |L - {Lg}| < {tol}, so {Lg - tol} < L < {Lg + tol}. The "
        f"whole numbers there run from {Lg - tol + 1} to {Lg + tol - 1}, which is {accepted} lengths.",
        "The band is twice the tolerance wide, but both edges fail the strict inequality.",
        f"Counting the two edges as well gives {accepted + 2}, the non-strict answer.",
    )

    # ---- 5. least whole speed -------------------------------------------- #
    D, H = [(300, 4), (450, 5)][o]
    v = D // H + 1
    b.mcq(
        f"A goods train has to cover {D} km in less than {H} hours to make its connection. What is the "
        f"least whole-number average speed, in kilometres per hour, that makes this possible?",
        v,
        pick(v, v - 1, D // H, 2 * v, H),
        "Speed is distance over time, and 'less than H hours' turns into 'more than D over H'.",
        f"The speed must exceed {D}/{H} = {Fraction(D, H)} km/h, and the least whole number above that "
        f"is {v}.",
        "Take the quotient and step up one, because the time bound is strict.",
        f"{D // H} km/h takes exactly {H} hours, which is not less than {H}.",
    )

    # ---- 6. greatest number of coffee packets ---------------------------- #
    B, p, q, k = [(500, 40, 60, 3), (800, 50, 70, 4)][o]
    coffee = (B - k * p) // q
    b.mcq(
        f"A caterer sets aside Rs {B} for supplies. Packets of tea cost Rs {p} each and packets of "
        f"coffee cost Rs {q} each. She has promised at least {k} packets of tea at the next event. If she "
        f"buys exactly {k} packets of tea, what is the largest number of coffee packets she can afford?",
        coffee,
        pick(coffee, coffee + 1, B // q, (B - k * p) // p, k, coffee + 2),
        "Spend the tea money first, then divide what is left by the price of coffee and round down.",
        f"The tea costs {k} x {p} = {k * p} rupees, leaving {B - k * p}. At Rs {q} a packet that buys "
        f"{coffee} whole packets, with {B - k * p - coffee * q} rupees spare.",
        "Round down at the end - part of a packet cannot be bought.",
        f"{coffee + 1} packets would cost {q * (coffee + 1)} rupees and overrun the {B - k * p} left "
        f"over.",
    )

    # ---- 7. where a ratio goes negative ---------------------------------- #
    a7, b7 = [(3, 9), (4, 11)][o]
    flagged = b7 - a7 - 1
    b.mcq(
        f"A plant's cost-efficiency ratio, when n machines are running, is (n - {a7})/(n - {b7}). The "
        f"plant is flagged as inefficient for exactly those whole-number values of n at which this ratio "
        f"is negative. For how many values of n is the plant flagged?",
        flagged,
        pick(flagged, flagged + 2, b7 - a7, a7, b7, flagged + 1),
        "A ratio changes sign at its zero and at its pole, and between them it keeps one sign.",
        f"The numerator vanishes at n = {a7} and the denominator at n = {b7}, so the ratio is negative "
        f"strictly between them. The whole numbers there number {flagged}.",
        "Find the two sign-change points and count strictly between them; neither endpoint belongs.",
        f"Counting the endpoints gives {flagged + 2}, but the ratio is zero at one and undefined at the "
        f"other.",
    )

    # ---- 8. least daily travel for a depot ------------------------------- #
    a8, b8 = [(4, 11), (6, 15)][o]
    b.mcq(
        f"A depot is to be built on a straight highway at kilometre mark x, to supply two outlets that "
        f"stand at kilometre marks {a8} and {b8}. The daily travel from the depot is |x - {a8}| + "
        f"|x - {b8}| kilometres. What is the least possible daily travel, in kilometres?",
        b8 - a8,
        pick(b8 - a8, 0, b8 + a8, 2 * (b8 - a8), a8, (b8 - a8) // 2),
        "A sum of two distances to fixed points is smallest anywhere between them, and its least value "
        "is the gap between them.",
        f"For any depot between kilometre {a8} and kilometre {b8} the two legs add to the gap, "
        f"{b8} - {a8} = {b8 - a8} km. Outside that stretch the total grows.",
        "The minimum is the distance between the outlets, however far along the stretch the depot sits.",
        "Zero would need the depot to be at both outlets at once.",
    )

    # ---- 9. least k for a non-negative quadratic ------------------------- #
    bc = [8, 10][o]
    k9 = ceil_div(bc * bc, 4)
    b.mcq(
        f"The expression x^2 - {bc}x + k takes a value that is never negative, whatever real number x "
        f"is substituted. What is the least whole number k for which this holds?",
        k9,
        pick(k9, k9 - 1, bc, bc * bc, k9 + 1, 2 * bc),
        "A monic quadratic stays non-negative exactly when its discriminant is at most zero.",
        f"The discriminant is {bc * bc} - 4k, so {bc * bc} <= 4k and k >= {bc * bc}/4 = "
        f"{Fraction(bc * bc, 4)}. The least whole number is {k9}.",
        "Set the discriminant to zero rather than to a strict inequality - touching the axis is allowed.",
        f"k = {k9 - 1} leaves the discriminant positive, so the expression dips below zero.",
    )

    # ---- 10. how many whole temperatures -------------------------------- #
    lo, c, hi = [(5, 3, 25), (7, 5, 31)][o]
    t_lo = Fraction(lo + c, 2)
    t_hi = Fraction(hi + c, 2)
    temps = count_ints(t_lo, t_hi)
    b.mcq(
        f"A reaction proceeds only while the temperature T degrees satisfies {lo} < 2T - {c} < {hi}. "
        f"How many whole-number temperatures allow the reaction to proceed?",
        temps,
        pick(temps, temps + 2, temps - 1, hi - lo, hi, lo),
        "A double inequality is two inequalities at once: add the same number to all three parts, then "
        "divide by the coefficient.",
        f"Adding {c} gives {lo + c} < 2T < {hi + c}, so {t_lo} < T < {t_hi}. The whole numbers "
        f"strictly between are {', '.join(str(v) for v in range(math.floor(t_lo) + 1, math.ceil(t_hi)))}, "
        f"which is {temps}.",
        "Add first, divide second, and keep both ends strict throughout.",
        f"Counting the boundary temperatures too gives {temps + 2}, which the strict bounds rule out.",
    )

    # ---- 11. least whole side of a square ------------------------------- #
    seats = [200, 350][o]
    side = math.ceil(math.sqrt(seats))
    b.mcq(
        f"A community hall lays its chairs out in a square of s rows with s chairs in each row, so it "
        f"seats s^2 people. The hall must be able to seat at least {seats} people. What is the least "
        f"whole-number value of s that does this?",
        side,
        pick(side, side - 1, seats // 2, 2 * side, side + 1),
        "The seating is a square, so find the first whole number whose square clears the requirement.",
        f"{side - 1}^2 = {(side - 1) ** 2} is short of {seats}, while {side}^2 = {side * side} clears "
        f"it, so s = {side}.",
        "Take the square root and round up, never down - a square that is too small seats too few.",
        f"s = {side - 1} seats {(side - 1) ** 2} people, which is below the {seats} required.",
    )

    # ---- 12. greatest whole weight per crate ---------------------------- #
    W, n, drv = [(500, 6, 80), (750, 8, 70)][o]
    per = (W - drv) // n
    b.mcq(
        f"A lift is rated to carry at most {W} kg. A delivery of {n} identical crates is loaded into it "
        f"along with a driver who weighs {drv} kg. What is the greatest whole-number weight, in "
        f"kilograms, that each crate can have?",
        per,
        pick(per, per + 1, W // n, (W - drv) // (n + 1), per - 1, drv),
        "The driver takes his weight off the limit first, and what remains is shared between the crates.",
        f"{W} - {drv} = {W - drv} kg is available for the crates, and {W - drv}/{n} = "
        f"{Fraction(W - drv, n)}, so each crate may weigh {per} kg.",
        "Round down: one kilogram more per crate breaks the rating.",
        f"{per + 1} kg per crate comes to {n * (per + 1) + drv} kg, which is over the {W} kg rating.",
    )

    # ---- 13. a cubic sign over a stated range --------------------------- #
    a13, b13, c13, lim = [(2, 5, 9, 12), (3, 6, 10, 14)][o]
    positive = sum(1 for x in range(0, lim + 1) if (x - a13) * (x - b13) * (x - c13) > 0)
    b.mcq(
        f"A quality score is calculated as (x - {a13})(x - {b13})(x - {c13}), where x is a whole number "
        f"from 0 to {lim} inclusive. For how many of those values of x is the score positive?",
        positive,
        pick(positive, positive + 2, lim + 1, c13 - a13, positive + 1),
        "Three factors change sign at three roots and split the number line into four regions. The "
        "leftmost is negative because all three factors are negative there, and the sign flips at every "
        "root, so the regions alternate.",
        f"The roots are {a13}, {b13} and {c13}, so the sign pattern from left to right is negative, "
        f"positive, negative, positive. With x from 0 to {lim} that is the region below {a13} and the one "
        f"above {c13}, containing {positive} values in all.",
        "Start from the far left, where all three factors are negative, and alternate at each root.",
        f"{lim + 1} is every value in the range, which ignores the sign altogether.",
    )

    # ---- 14. first reading outside a tolerance band --------------------- #
    cen, band = [(20, 6), (30, 8)][o]
    first = cen + band + 1
    b.mcq(
        f"A sensor reports a normal reading while |x - {cen}| <= {band}, and raises an alarm for any "
        f"reading outside that band. What is the smallest whole-number reading greater than {cen} that "
        f"raises the alarm?",
        first,
        pick(first, first - 1, cen + band, cen - band, 2 * band, first + 1),
        "Outside the band means the strict complement, so the first alarm value sits one past the edge.",
        f"The band runs from {cen - band} to {cen + band}. Readings above it satisfy x > {cen + band}, "
        f"so the smallest whole number there is {first}.",
        "Step one past the edge, because the edge itself is still normal.",
        f"{cen + band} gives |x - {cen}| exactly {band}, which is still inside the normal band.",
    )

    # ---- 15. largest value of a quadratic over whole numbers ------------- #
    lo15, hi15 = [(1, 9), (2, 10)][o]
    best15 = max(x * x - 4 * x for x in range(lo15, hi15 + 1))
    b.mcq(
        f"For a class project the whole numbers from {lo15} to {hi15} are each substituted into "
        f"x^2 - 4x, and the largest result is recorded. What is that largest result?",
        best15,
        pick(best15, hi15 * hi15 - 4 * hi15, lo15 * lo15 - 4 * lo15, -4, hi15 * hi15, 0),
        "A convex quadratic reaches its largest value over an interval at an endpoint, so compare the "
        "two ends and the vertex.",
        f"The vertex sits at x = 2. At the ends, x = {lo15} gives {lo15 * lo15 - 4 * lo15} and x = "
        f"{hi15} gives {hi15 * hi15 - 4 * hi15}; the vertex gives -4, which is the smallest. The largest "
        f"is therefore {best15}.",
        "Check the vertex as well as the two ends - a convex curve is lowest at the vertex, not highest.",
        f"{hi15 * hi15 - 4 * hi15} is the value at the top end only; a lower end can be further from "
        f"the vertex.",
    )

    # ---- 16. a shipping window ------------------------------------------ #
    i1, i2 = [(11, 30), (14, 36)][o]
    inwin = i2 - i1 - 1
    b.mcq(
        f"A consignment is accepted only if it arrives after day {i1} and before day {i2}, with no "
        f"delivery possible on a part day. How many whole-number arrival days lie inside the accepted "
        f"window?",
        inwin,
        pick(inwin, inwin + 2, i2 - i1, i2 - i1 + 1, i1),
        "Two open conditions intersect into one open interval, and both ends fall outside it.",
        f"The window is the whole numbers strictly between {i1} and {i2}, which run from {i1 + 1} to "
        f"{i2 - 1}: {inwin} days.",
        "Open at both ends, so the span is one more than the count.",
        f"Counting both boundary days gives {inwin + 2}, but neither is accepted.",
    )

    # ---- 17. three consecutive whole numbers ---------------------------- #
    cap = [(30, 24), (27, 21)][o]
    greatest = (cap[0] + 3) // 3
    b.mcq(
        f"Three consecutive whole numbers are written down, and their sum is at most {cap[0]}. What is "
        f"the largest value the greatest of the three numbers can take?",
        greatest,
        pick(greatest, greatest + 1, cap[0] - 2, cap[0] // 2, greatest - 2),
        "Three consecutive whole numbers average to the middle one, so the sum is three times the middle, "
        "which is one less than the greatest.",
        f"If the greatest is g the sum is (g - 2) + (g - 1) + g = 3g - 3, and 3g - 3 <= {cap[0]} gives "
        f"g <= {Fraction(cap[0] + 3, 3)}, so the largest whole number is {greatest}.",
        "Work from the middle number: three copies of it must fit inside the cap.",
        f"g = {greatest + 1} makes the three numbers sum to {3 * (greatest + 1) - 3}, past the {cap[0]} "
        f"allowed.",
    )

    # ---- 18. mixture with a minimum ratio ------------------------------- #
    parts_w, parts_s, need_w = [(3, 2, 20), (4, 3, 24)][o]
    whole = math.ceil(need_w / parts_w)
    total18 = whole * (parts_w + parts_s)
    b.mcq(
        f"A cleaning fluid is mixed with {parts_w} parts water to {parts_s} parts concentrate, and the "
        f"ratio can only be made up in whole batches. At least {need_w} parts of water have to go into "
        f"the drum. What is the smallest total number of parts the drum can then contain?",
        total18,
        pick(total18, need_w + parts_s, total18 + parts_w + parts_s, need_w, whole, total18 - 1),
        "Round the number of whole batches up, then multiply by the parts in one batch.",
        f"Each batch carries {parts_w} parts of water, so {need_w}/{parts_w} = "
        f"{Fraction(need_w, parts_w)} needs {whole} whole batches. Each batch is {parts_w + parts_s} "
        f"parts, so the drum holds {whole} x {parts_w + parts_s} = {total18} parts.",
        "The water shortfall is made good by a whole extra batch, not by a fraction of one.",
        f"{need_w + parts_s} adds the concentrate to the water without scaling it to whole batches.",
    )

    # ---- 19. greatest whole number of items under a budget -------------- #
    price, budget, fixed = [(120, 2000, 350), (150, 2600, 400)][o]
    items19 = (budget - fixed) // price
    b.mcq(
        f"A stallholder pays a fixed {fixed} rupees for a pitch and then {price} rupees for each item "
        f"she displays, and she cannot spend more than {budget} rupees in all. What is the greatest "
        f"number of items she can display?",
        items19,
        pick(items19, items19 + 1, budget // price, (budget - fixed) // (price + 1), items19 - 1, fixed),
        "Take the fixed cost off the budget first, then divide what is left by the price of one item.",
        f"{budget} - {fixed} = {budget - fixed} rupees remain, and {budget - fixed}/{price} = "
        f"{Fraction(budget - fixed, price)}, so she can display {items19} items.",
        "Round down, and only after the fixed cost has been removed.",
        f"{budget // price} ignores the pitch fee, which is what makes it too large.",
    )

    # ---- 20. two conditions on the same quantity ------------------------ #
    a20, b20 = [(6, 17), (8, 23)][o]
    both20 = count_ints(a20, b20)
    b.mcq(
        f"A machine's operating range is listed as more than {a20} units and fewer than {b20} units, and "
        f"the setting can only be a whole number of units. How many settings does that leave?",
        both20,
        pick(both20, both20 + 2, b20 - a20, b20 - a20 + 1, a20),
        "Two strict bounds of the same kind leave one open interval between them.",
        f"The whole numbers strictly between {a20} and {b20} are {a20 + 1} to {b20 - 1}, which is "
        f"{both20} settings.",
        "Open at both ends, so the count is one less than the difference minus one.",
        f"{b20 - a20 + 1} counts both limits, but neither is allowed.",
    )

    # ---- 21. average of a set with one unknown -------------------------- #
    k21, avg21, known21 = [(5, 40, 150), (6, 35, 160)][o]
    need21 = k21 * avg21 - known21
    b.mcq(
        f"A candidate has already scored {known21} marks across {k21 - 1} tests. There is one test left, "
        f"and the final average over all {k21} tests must be at least {avg21}. What is the lowest whole "
        f"number of marks the last test has to yield?",
        need21,
        pick(need21, need21 + 1, avg21, known21 // (k21 - 1), need21 - 1, k21 * avg21),
        "The total needed is the number of tests times the target average; what is already scored comes "
        "off that total.",
        f"{k21} tests at {avg21} each need {k21 * avg21} marks in all, and {known21} are already banked, "
        f"so the last test must give {need21}.",
        "Work from the total, not from the current average - the current average is not what is being "
        "asked for.",
        f"{avg21} is the target average per test, not the marks needed on the last one.",
    )

    # ---- 22. a two-leg journey with a time limit ------------------------ #
    d1, s1, d2, hours = [(120, 60, 90, 4), (150, 75, 120, 5)][o]
    remain22 = Fraction(hours) - Fraction(d1, s1)
    s2 = math.floor(Fraction(d2) / remain22) + 1
    b.mcq(
        f"A courier rides {d1} km at a steady {s1} km/h, and then has to cover a further {d2} km, "
        f"wanting the whole journey to take less than {hours} hours. What is the least whole-number "
        f"speed, in kilometres per hour, for the second leg?",
        s2,
        pick(s2, s2 - 1, d2 // hours, s1, d1 // hours + d2 // hours, s2 + 1),
        "Take the time already spent off the limit; what is left is the time available for the second "
        "leg, and speed is distance over that time.",
        f"The first leg takes {d1}/{s1} = {Fraction(d1, s1)} hours, leaving {remain22} hours. The second "
        f"leg needs {d2}/{remain22} = {Fraction(d2) / remain22} km/h, so the least whole number is {s2}.",
        "Convert the leftover time to a speed directly rather than averaging the two speeds.",
        f"{d2 // hours} shares the whole time limit between both legs and ignores the first one.",
    )

    # ---- 23. greatest whole number of tickets --------------------------- #
    adult, child, budget23, minad = [(250, 150, 3000, 6), (300, 200, 3800, 5)][o]
    after23 = budget23 - minad * adult
    kids23 = after23 // child
    b.mcq(
        f"A school group is buying tickets for a trip. Adult tickets cost {adult} rupees and child "
        f"tickets {child} rupees, and the group must include at least {minad} adults. The total budget "
        f"is {budget23} rupees. Taking exactly {minad} adults, what is the greatest number of children "
        f"the group can take?",
        kids23,
        pick(kids23, kids23 + 1, budget23 // child, after23 // adult, minad, kids23 - 1),
        "Pay for the adults the group must have, then see how many children the remainder covers.",
        f"{minad} adult tickets cost {minad * adult} rupees, leaving {after23}. At {child} rupees a "
        f"child ticket that is {kids23} children, with {after23 - kids23 * child} rupees over.",
        "Round down after the mandatory adults are paid for.",
        f"{kids23 + 1} children would cost {child * (kids23 + 1)} rupees, past the {after23} left.",
    )

    # ---- 24. least whole number of workers ------------------------------ #
    per_worker, target, fixed24 = [(18, 400, 40), (22, 520, 60)][o]
    workers = ceil_div(target - fixed24, per_worker)
    b.mcq(
        f"A workshop completes {fixed24} units a day before anyone is hired. Each worker adds {per_worker} "
        f"units a day, and the owner needs at least {target} units a day in all. What is the least number "
        f"of workers who achieve that?",
        workers,
        pick(workers, workers + 1, target // per_worker, workers - 1, fixed24, target),
        "Take the output that happens anyway off the target, then divide by what one worker adds and "
        "round up.",
        f"{target} - {fixed24} = {target - fixed24} units have to come from workers, and "
        f"{target - fixed24}/{per_worker} = {Fraction(target - fixed24, per_worker)}, so {workers} "
        f"workers are needed.",
        "Round up here rather than down - too few workers miss the target.",
        f"{workers - 1} workers add only {(workers - 1) * per_worker} units, for "
        f"{(workers - 1) * per_worker + fixed24} in all.",
    )

    # ---- 25. counting where a quadratic is positive --------------------- #
    lo25, hi25 = [-6, 6][0:1] + [6] if paper == 1 else [-8, 8][0:1] + [8]
    pos25 = sum(1 for x in range(lo25, hi25 + 1) if x * x - S * x + P > 0)
    b.mcq(
        f"Every whole number from {lo25} to {hi25} is substituted into x^2 - {S}x + {P}. For how many of "
        f"them is the result positive?",
        pos25,
        pick(pos25, pos25 + (r2 - r1 + 1), hi25 - lo25 + 1, pos25 - 2, r2 - r1 - 1),
        "The quadratic is positive everywhere except between its two roots, where it is at most zero.",
        f"It factors as (x - {r1})(x - {r2}), so it is zero at {r1} and {r2} and negative between them. "
        f"Of the {hi25 - lo25 + 1} values from {lo25} to {hi25}, the {r2 - r1 + 1} in [{r1}, {r2}] are "
        f"excluded, leaving {pos25}.",
        "Count the excluded block of consecutive values and subtract it from the size of the range.",
        f"The roots give zero rather than a negative result, so they are excluded too.",
    )

    # ======================= short answers ================================ #
    s1a, s2a = [(2, 8), (3, 9)][o]
    b.sa(
        f"A trader's daily profit in hundreds of rupees is modelled as x^2 - {s1a + s2a}x + {s1a * s2a}, "
        f"where x is the number of hours the shop stays open. For how many whole-number opening hours is "
        f"the profit negative?",
        s2a - s1a - 1,
        "The profit is a monic quadratic, so it is negative strictly between its roots.",
        f"The roots are {s1a} and {s2a}, and the whole numbers strictly between them number "
        f"{s2a - s1a - 1}.",
        "Factor, then count only the hours strictly inside.",
        f"Including both roots adds two, but the profit is zero at each of them.",
    )
    b.sa(
        f"A scooter travels {D} km and has to arrive in less than {H} hours. What is the least "
        f"whole-number speed in kilometres per hour that achieves this?",
        v,
        "The speed must exceed the distance divided by the time allowed.",
        f"{D}/{H} = {Fraction(D, H)}, so the least whole number above it is {v}.",
        "Divide, then round up, because the time bound is strict.",
        f"{D // H} km/h takes exactly {H} hours, which is not less than {H}.",
    )
    b.sa(
        f"A storage room holds at most {W} kg. It already contains equipment weighing {drv} kg, and "
        f"{n} identical boxes are to be added. What is the greatest whole-number weight, in kilograms, "
        f"that each box can have?",
        per,
        "Take the equipment off the limit, then share what is left equally and round down.",
        f"{W} - {drv} = {W - drv} kg, and {W - drv}/{n} = {Fraction(W - drv, n)}, so each box may weigh "
        f"{per} kg.",
        "Round down, because a fraction of a kilogram over the limit is still over it.",
        f"{per + 1} kg per box gives {n * (per + 1) + drv} kg, over the {W} kg limit.",
    )
    b.sa(
        f"A thermometer is accurate to within {band} degrees of the true reading x, meaning "
        f"|x - {cen}| <= {band}. What is the smallest whole-number reading above {cen} that the "
        f"thermometer cannot register?",
        first,
        "Readings outside the tolerance band are the strict complement, so the first one sits past the "
        "edge.",
        f"The band ends at {cen + band}, and the smallest whole number above that is {first}.",
        "Step one past the edge of the band.",
        f"{cen + band} is still inside the band, exactly at its edge.",
    )
    b.sa(
        f"Two consecutive whole numbers are multiplied together and the product has to be at most "
        f"{(greatest) * (greatest + 1)}. What is the largest whole number the smaller of the two can be?",
        greatest,
        "Write the product as n(n + 1) and find the largest n that stays within the limit.",
        f"n(n + 1) at n = {greatest} is {greatest * (greatest + 1)}, and at n = {greatest + 1} it is "
        f"{(greatest + 1) * (greatest + 2)}, which is too big.",
        "Step up until the product crosses the limit, then step back one.",
        f"{greatest + 1} overshoots the stated product.",
    )

    return b.items, b


def mock01():
    return build(1)


def mock02():
    return build(2)
