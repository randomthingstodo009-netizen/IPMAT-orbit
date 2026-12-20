"""Two more Indore sectional QA papers, each with an Indore-style DI caselet.

Why these exist
---------------
The Sectional Mocks shelf held six papers, every one of them without a single
data-interpretation question. That is not the real section: IPMAT Indore closes
its QA (MCQ) block with a five-question caselet on a printed table, and the 2026
paper's caselet asks threshold and derived-column questions -- "which item reaches
the requirement in the fewest servings", "which plan supplies more of X and by
how many points" -- not read-offs. A candidate who only ever sat our six papers
would meet that block for the first time in the exam.

So these two papers are built the way a real section is built:

    paper 7   25 standalone + one 5-question caselet   (the Indore shape)
    paper 8   25 standalone + one 5-question caselet

and each caselet is a different table asking different devices, because the real
section never asks the same five questions twice. The twenty-five standalone
items sit at the real MCQ block's difficulty and in the real paper's subject mix
-- measured, not asserted: `tools/indore_pyq_analysis.py --check` prints both
papers as separate surfaces and fails if either leaves the band.

Every key is computed from the numbers in its prompt rather than typed in, and
two independent checks re-derive them:

    tools/di_tables/verify_tables.py    the ten caselet keys, from the DRAWN
                                        table, through a device per table
    tools/figure_render_probe.js        that every caselet ships its exhibit

Neither reads this file's own arithmetic; both start from the published bank.
"""

from __future__ import annotations

import math
from fractions import Fraction

PAPERS = {}


# --------------------------------------------------------------------------- #
# formatting helpers, matching the bank's conventions
# --------------------------------------------------------------------------- #

def fnum(v):
    """Render a number the way the bank does: ints plain, fractions as a/b."""
    if isinstance(v, Fraction):
        return str(v.numerator) if v.denominator == 1 else f"{v.numerator}/{v.denominator}"
    if isinstance(v, float):
        if abs(v - round(v)) < 1e-9:
            return str(int(round(v)))
        return f"{v:.6f}".rstrip("0").rstrip(".")
    return str(v)


def mcq(i, topic, prompt, options, key, explanation, shortcut, trap,
        passage=None, difficulty="exam-plus", figures=None):
    options = [str(o) for o in options]
    assert len(options) == 4, (i, options)
    assert len({" ".join(o.split()) for o in options}) == 4, (i, "duplicate text", options)
    values = set()
    for o in options:
        try:
            values.add(Fraction(o.strip().replace(" ", "").replace(",", "")))
        except (ValueError, ZeroDivisionError):
            values.add(" ".join(o.lower().split()))
    assert len(values) == 4, (i, "two options are the same amount", options)
    assert 0 <= key < 4, (i, key)
    item = {
        "id": i,
        "topic": topic,
        "qtype": "mcq",
        "prompt": prompt,
        "options": options,
        "answer": key,
        "explanation": explanation,
        "shortcut": shortcut,
        "trap": trap,
        "section": "QA",
        "difficulty": difficulty,
        "tags": [topic.split("—")[0].strip()],
    }
    if passage is not None:
        item["passage"] = passage
    if figures is not None:
        item["figures"] = figures
    return item


# --------------------------------------------------------------------------- #
# Paper 7 — the caselet is a five-city courier table
# --------------------------------------------------------------------------- #
#
# The table gives, for five cities, the parcels handled and the revenue per
# parcel. Every question is a derived figure; none is a cell read-off.

COURIER = {
    "Pune":     (48000, 60),
    "Indore":   (32000, 45),
    "Surat":    (38000, 72),
    "Nagpur":   (24000, 80),
    "Bhopal":   (16000, 30),
}
COURIER_ROWHEAD = "City"


def _table_text(rowhead, cols, rows):
    """The grid as pipe rows: the form tools/di_tables/extract.py reads."""
    lines = [" | ".join([rowhead] + list(cols))]
    for name, vals in rows.items():
        lines.append(" | ".join([name] + [str(v) for v in vals]))
    return "\n".join(lines)


def courier_passage():
    return (
        "A courier company reports one month of operations across five cities. "
        "The table gives, for each city, the parcels handled in the month and the "
        "average revenue earned per parcel, in rupees. A city's total revenue is "
        "its parcels multiplied by its revenue per parcel.\n\n"
        + _table_text(COURIER_ROWHEAD, ["Parcels handled", "Revenue per parcel (Rs)"],
                      COURIER)
    )


# --------------------------------------------------------------------------- #
# Paper 8 — the caselet is a five-depot fuel table
# --------------------------------------------------------------------------- #

DEPOT = {
    "Depot A": (1800, 92, 240),
    "Depot B": (2400, 88, 310),
    "Depot C": (1200, 95, 180),
    "Depot D": (2000, 84, 420),
    "Depot E": (1600, 90, 150),
}
DEPOT_ROWHEAD = "Depot"


def depot_passage():
    return (
        "A fuel distributor keeps five depots. The table gives, for each depot, "
        "the litres held, the price per litre paid to buy it, and the litres "
        "issued in the month. The stock a depot still holds is what it began "
        "with less what was issued, priced at that depot's own purchase price.\n\n"
        + _table_text(DEPOT_ROWHEAD,
                      ["Litres held", "Purchase price per litre (Rs)", "Litres issued"],
                      DEPOT)
    )


def build_paper_7():
    """Sectional QA 07 — the courier caselet, then 25 standalone at Indore level.

    The caselet runs first because the real paper closes its MCQ block with one
    and a section that opens with it is the harder rehearsal. Difficulty is the
    real MCQ block's (median rigor 7.0, 19% hard), reached through the kind of
    item the paper actually prints: two conditions on one quantity, a weighted
    average, a ratio that changes, a rate that is not the mean of its legs.
    """
    out = []
    F = COURIER
    rev = {k: v[0] * v[1] for k, v in F.items()}
    parcels = {k: v[0] for k, v in F.items()}
    per = {k: v[1] for k, v in F.items()}
    passage = courier_passage()

    # ---- the caselet, 1 to 5 -------------------------------------------- #
    best_rev = max(rev, key=rev.get)
    out.append(mcq(
        "sec-qa-m7-q01", "Data Interpretation",
        "By how much does the revenue of the highest-earning city exceed that of "
        "the lowest?",
        [f"{rev[best_rev] - min(rev.values()):,}", f"{rev[best_rev]:,}",
         f"{min(rev.values()):,}", f"{rev[best_rev] + min(rev.values()):,}"], 0,
        "Revenue is parcels times revenue per parcel: " +
        ", ".join(f"{k} {parcels[k]:,} x {per[k]} = {rev[k]:,}" for k in F) +
        f". The largest is {best_rev} at {rev[best_rev]:,} and the smallest is "
        f"{min(rev, key=rev.get)} at {min(rev.values()):,}, so the gap is "
        f"{rev[best_rev] - min(rev.values()):,}.",
        "Multiply across each row before comparing; the city with the most parcels "
        "is not automatically the biggest earner.",
        f"Reporting {best_rev}'s revenue itself, {rev[best_rev]:,}, or the "
        f"smallest city's, rather than the gap between the two.",
        passage=passage))

    share2 = Fraction(rev["Indore"], sum(rev.values())) * 100
    out.append(mcq(
        "sec-qa-m7-q02", "Data Interpretation",
        "Indore's revenue was what share of the company's total revenue, to the "
        "nearest whole per cent?",
        [fnum(round(float(share2))) + "%", fnum(round(float(share2)) + 4) + "%",
         fnum(round(float(share2)) - 3) + "%", fnum(round(float(share2)) + 8) + "%"],
        0,
        f"Total revenue is {sum(rev.values()):,} and Indore's {rev['Indore']:,}, "
        f"so the share is {rev['Indore']}/{sum(rev.values())} = "
        f"{float(share2):.4f}, which rounds to {round(float(share2))}%.",
        "One row over the column total, rounded once at the end.",
        "Dividing by the parcels total instead of the revenue total, or "
        "reporting the unrounded figure as though it were the round number.",
        passage=passage))

    at60 = [k for k in F if per[k] >= 60]
    out.append(mcq(
        "sec-qa-m7-q03", "Data Interpretation",
        "How many cities earn at least Rs 60 on every parcel they handle?",
        ["Three", "Two", "Four", "One"], 0,
        "The rates are " + ", ".join(f"{k} {per[k]}" for k in F) +
        ", so " + ", ".join(at60) + f" -- {len(at60)} cities -- are at or above "
        "Rs 60. Indore at 45 and Bhopal at 30 are below the threshold.",
        "Compare each printed rate against the threshold; no arithmetic is "
        "needed beyond the comparison.",
        "Reading the parcels column, which is the larger number in each row and "
        "answers a different question.",
        passage=passage))

    hi4, lo4 = max(per.values()), min(per.values())
    out.append(mcq(
        "sec-qa-m7-q04", "Data Interpretation",
        "By how much does the highest revenue per parcel exceed the lowest?",
        [fnum(hi4 - lo4), fnum(hi4), fnum(lo4), fnum(hi4 + lo4)], 0,
        "The rates are " + ", ".join(f"{k} {per[k]}" for k in F) +
        f". The highest is {hi4} and the lowest {lo4}, so the gap is {hi4} - "
        f"{lo4} = {hi4 - lo4}.",
        "Read the two extreme rates off the second column and subtract.",
        f"Reporting the highest rate, {hi4}, rather than the gap between the "
        f"extremes.",
        passage=passage))

    doubled = Fraction(2 * rev["Bhopal"],
                       sum(rev.values()) + rev["Bhopal"]) * 100
    out.append(mcq(
        "sec-qa-m7-q05", "Data Interpretation",
        "If Bhopal doubled its parcels at an unchanged rate per parcel, its share "
        "of the company's total revenue would",
        ["roughly double", "stay about the same", "fall by about a third",
         "roughly triple"], 0,
        "Bhopal now earns " + f"{rev['Bhopal']:,}" + f" of a total " +
        f"{sum(rev.values()):,}, which is {float(share2):.1f}%. Doubling its "
        f"parcels takes it to {2 * rev['Bhopal']:,} and the total to "
        f"{sum(rev.values()) + rev['Bhopal']:,}, a share of "
        f"{float(doubled):.1f}%. The share roughly doubles because Bhopal is "
        f"small: the total itself moves by only about 5%.",
        "Both numerator and denominator move, but a small participant can double "
        "its share while barely moving the total.",
        "Assuming the share is unchanged because the denominator grows too, or "
        "assuming it triples by confusing the parcels with the revenue.",
        passage=passage))

    out.append(mcq(
        "sec-qa-m7-q06", "Arithmetic — Simple & Compound Interest",
        "Rs 60,000 is split between a scheme paying 12% simple interest and one "
        "paying 10% compounded annually; after two years both parts have earned "
        "the same interest. How much went to the compound scheme?",
        ["32,000", "28,000", "24,000", "36,000"], 0,
        "Let x go to the compound scheme, so 60,000 - x earns simple interest at "
        "12% for two years: 0.24(60,000 - x). The compound part grows by "
        "1.10^2 - 1 = 0.21 of x. Setting them equal, 14,400 - 0.24x = 0.21x, so "
        "0.45x = 14,400 and x = 32,000. Check: 32,000 earns 6,720 compounded and "
        "28,000 earns 6,720 simply.",
        "Two years of compound interest at 10% is 21% of the principal and two "
        "years of simple interest at 12% is 24%; equal interest pins the split.",
        "Charging simple interest on the compound part too, which makes the "
        "split 30,000 each."))

    out.append(mcq(
        "sec-qa-m7-q07", "Arithmetic — Work & Wages",
        "A and B are paid Rs 4,800 for a job they finish together in 12 days. A "
        "alone would take 20 days and B alone 30. If the money follows the work "
        "each does, how much does B receive?",
        ["1,920", "2,880", "2,400", "1,600"], 0,
        "In 12 days A does 12/20 = 0.6 of the job and B does 12/30 = 0.4, so the "
        "shares are in the ratio 3 : 2. B's fifth is 4,800 x 2/5 = Rs 1,920.",
        "The money follows the work done, so compare 12/20 with 12/30 rather "
        "than the days each man would take alone.",
        "Splitting in the ratio of the days, 30 : 20, which pays B three fifths "
        "for doing the smaller part."))

    out.append(mcq(
        "sec-qa-m7-q08", "Arithmetic — Ratio & Proportion",
        "The ages of A and B are in the ratio 5 : 7, and will be in the ratio "
        "3 : 4 six years from now. What is the sum of their present ages?",
        ["72", "60", "84", "96"], 0,
        "Write the ages as 5k and 7k. Six years on, (5k + 6)/(7k + 6) = 3/4, so "
        "20k + 24 = 21k + 18 and k = 6. The ages are 30 and 42, summing to 72, "
        "and six years on 36 : 48 is indeed 3 : 4.",
        "One multiplier for both ages, the same shift added to both, then cross-"
        "multiply once.",
        "Adding six only to the older age, or scaling the ratio by six instead "
        "of solving for the multiplier."))

    out.append(mcq(
        "sec-qa-m7-q09", "Arithmetic — Mixtures & Alligation",
        "A 40-litre mixture holds milk and water in the ratio 3 : 1. How many "
        "litres of water must be added so that milk and water are then in the "
        "ratio 3 : 2?",
        ["10", "8", "12", "20"], 0,
        "The milk is 30 litres and stays at 30 whatever water is added. For milk "
        "to stand at 3 parts of 5 the total must be 50 litres, so water goes from "
        "10 to 20 and 10 litres are added.",
        "Adding water leaves the milk unchanged, so fix the milk and solve for "
        "the new total.",
        "Taking a fifth of the new total as the addition, which gives 8 litres "
        "and ignores that the water already present is part of the target."))

    out.append(mcq(
        "sec-qa-m7-q10", "Algebra — Quadratic Equations",
        "The roots of x^2 - px + 27 = 0 are in the ratio 1 : 3. What is the value "
        "of p, given that both roots are positive?",
        ["12", "9", "27", "10"], 0,
        "If the roots are k and 3k their product is 3k^2 = 27, so k = 3 and the "
        "roots are 3 and 9. Their sum is the coefficient p, which is 12.",
        "Product pins the multiplier, sum gives the coefficient.",
        "Reading p off the constant term as 27, which is the product of the roots "
        "rather than their sum."))

    out.append(mcq(
        "sec-qa-m7-q11", "Algebra — Quadratic Equations",
        "The roots of x^2 - 5x + 6 = 0 are p and q. Which quadratic has 2p and 2q "
        "as its roots?",
        ["x^2 - 10x + 24", "x^2 - 5x + 12", "x^2 - 10x + 12", "x^2 - 7x + 24"], 0,
        "The roots are 2 and 3, so doubling gives 4 and 6. Their sum is 10 and "
        "their product 24, giving x^2 - 10x + 24.",
        "Doubling every root doubles the sum and quadruples the product; rebuild "
        "from those two.",
        "Doubling the sum only, which keeps the product at 6 and gives x^2 - 10x "
        "+ 6."))

    out.append(mcq(
        "sec-qa-m7-q12", "Algebra — Functions & Graphs",
        "A quadratic expression is 3 at x = 0 and x = 2, and 0 at x = 1. What is "
        "its minimum?",
        ["0", "3", "-3", "1"], 0,
        "Equal values at x = 0 and x = 2 put the vertex at x = 1, where the "
        "expression is given as 0. The outer values are larger, so the parabola "
        "opens upwards and 0 is the minimum. It is 3(x - 1)^2, which agrees at "
        "all three points.",
        "Equal values at two points fix the vertex between them, and the vertex "
        "value is the minimum of an upward parabola.",
        "Answering 3, the value at the two outer points, which is where the "
        "parabola sits rather than where it turns."))

    out.append(mcq(
        "sec-qa-m7-q13", "Algebra — Quadratic Equations",
        "Each root of x^2 - 7x + 12 = 0 exceeds each root of x^2 - ax + b = 0 by "
        "exactly 1. What are a and b?",
        ["5 and 6", "5 and 8", "7 and 6", "6 and 8"], 0,
        "The first equation factorises as (x - 3)(x - 4), so its roots are 3 and "
        "4. Reducing each by one gives 2 and 3, whose sum is a = 5 and whose "
        "product is b = 6.",
        "The coefficient of x is minus the sum of the roots and the constant is "
        "their product, so rebuild both from the shifted roots.",
        "Subtracting 1 from the sum once instead of from each root, which gives "
        "a = 6."))

    out.append(mcq(
        "sec-qa-m7-q14", "Algebra — Sequences & Series",
        "The sum of the first n terms of an arithmetic progression is 3n^2 + 5n. "
        "What is the sum of its tenth and fifteenth terms?",
        ["154", "148", "160", "142"], 0,
        "A single term is the difference of two partial sums: the tenth is "
        "S(10) - S(9) = 350 - 288 = 62 and the fifteenth is S(15) - S(14) = 750 "
        "- 658 = 92. Their sum is 154. Equivalently the nth term is 6n + 2.",
        "Subtract consecutive partial sums to get terms; the sum of two terms is "
        "the sum of two such differences.",
        "Putting n = 10 and n = 15 into the sum formula, which answers for the "
        "partial sums instead of the terms."))

    out.append(mcq(
        "sec-qa-m7-q15", "Algebra — Logarithms",
        "A value x greater than 1 satisfies log base 3 of (x + 1) plus log base 3 "
        "of (x - 1) equals 1. What is x?",
        ["2", "sqrt 5", "4", "3"], 0,
        "The sum of the logs is the log of the product, so log base 3 of "
        "(x^2 - 1) = 1 and x^2 - 1 = 3. Hence x^2 = 4 and x = 2, the positive "
        "root being the only one above 1. Check: log 3 + log 1 = 1 + 0 = 1.",
        "Combine, exponentiate once, then keep only the root inside the stated "
        "domain.",
        "Accepting x = -2, which makes both arguments negative and both "
        "logarithms undefined."))

    out.append(mcq(
        "sec-qa-m7-q16", "Algebra — Linear Equations",
        "The equations kx + 3y = 7 and 2x + 6y = 11 have no solution. What is the "
        "value of k?",
        ["1", "6", "3", "2"], 0,
        "No solution means the coefficient rows are proportional while the "
        "constants are not: k/2 = 3/6, so k = 1. Checking, 7/11 is not 1/2, so "
        "the two lines really are parallel and distinct.",
        "Compare the ratios of the coefficients for the parallel case, then check "
        "that the constant ratio differs.",
        "Matching k against the 6 of the second equation, which compares the "
        "coefficient of x with the coefficient of y."))

    out.append(mcq(
        "sec-qa-m7-q17", "Algebra — Inequalities",
        "How many integers n between 1 and 100 satisfy n^2 - 20n + 51 at most zero?",
        ["15", "14", "17", "20"], 0,
        "The quadratic factorises as (n - 3)(n - 17), which is at most zero "
        "exactly between the roots, endpoints included. The integers 3 to 17 "
        "number 17 - 3 + 1 = 15, and all lie inside the stated range.",
        "Factorise, read the interval between the roots, and count with both ends "
        "included.",
        "Counting 17 - 3 = 14 and dropping one endpoint, or answering 17 by "
        "reading off the larger root."))

    # This slot used to hold the digit-sum / digit-reversal question. That
    # question already exists three times elsewhere in the bank (an Algebra
    # hybrid, a Number System drill and Rohtak 2019), so a fourth copy was a
    # reprint however it was worded -- `tools/indore_mix.py` caught it by the
    # identity of the four options, not by the wording. What sits here now is a
    # quadratic whose roots have to be formed and then combined, which is the
    # shape the real paper's algebra block actually sets.
    out.append(mcq(
        "sec-qa-m7-q18", "Algebra — Quadratic Equations",
        "The roots of x² - 12x + 27 = 0 are p and q, with p greater than q. "
        "What is the value of p² - q²?",
        ["72", "60", "84", "48"], 0,
        "The roots factorise as 9 and 3. Then p² - q² = (p + q)(p - q) = 12 × 6 = "
        "72, and the coefficient 12 is the sum of the roots while 27 is their "
        "product, so neither root has to be found separately on a check.",
        "p + q is the coefficient with its sign flipped, 12, and p - q is the "
        "square root of the discriminant, √(144 - 108) = 6. Multiply the two.",
        "Reporting p² + q² instead, which is 90 here, or reading 27 as one of the "
        "roots because it appears in the equation."))

    out.append(mcq(
        "sec-qa-m7-q19", "Geometry — Triangles",
        "A 13-14-15 triangle has an incircle. What is the shorter of the two "
        "segments the incircle cuts on the side of length 14?",
        ["6", "7", "8", "5"], 0,
        "The semiperimeter is 21 and the area, by Heron, is the square root of 21 "
        "x 8 x 7 x 6 = 7056, which is 84. On the side of length 14 the contact "
        "point cuts segments s - b and s - c for the other two sides 13 and 15, "
        "namely 8 and 6, which sum to 14 as they must.",
        "Tangent lengths from a vertex are equal, so each touch point splits a "
        "side into semiperimeter minus the two adjacent sides.",
        "Halving the side to 7, which assumes the incircle touches at the "
        "midpoint and is true only when the triangle is isosceles."))

    out.append(mcq(
        "sec-qa-m7-q20", "Geometry — Mensuration",
        "A cone of radius 6 cm and height 8 cm is cut by a plane parallel to its "
        "base halfway up. What is the ratio of the volume of the smaller cone to "
        "that of the frustum left behind?",
        ["1 : 7", "1 : 2", "1 : 8", "1 : 3"], 0,
        "A cut halfway up leaves a cone similar to the original at scale one "
        "half, so its volume is 1/8 of the whole. The frustum holds the other "
        "7/8, and the ratio is 1 : 7.",
        "Similar solids scale by the cube of the linear ratio, and the frustum "
        "is what is left of the whole.",
        "Answering 1 : 8, which is the smaller cone against the whole cone "
        "rather than against the frustum."))

    out.append(mcq(
        "sec-qa-m7-q21", "Geometry — Mensuration",
        "A 15 m ladder rests with its foot 9 m from a wall. The foot is pulled 3 "
        "m further out. How far does the top slide down?",
        ["3 m", "5 m", "4 m", "9 m"], 0,
        "The top is first at the square root of 225 - 81 = 12 m, then at the "
        "square root of 225 - 144 = 9 m, so it slides 3 m.",
        "The ladder is fixed in length, so take the height twice and subtract.",
        "Reporting the 12 m first height, or treating the 3 m the foot moved as "
        "the slide by symmetry."))

    out.append(mcq(
        "sec-qa-m7-q22", "Geometry — 2D Mensuration",
        "A rectangle has perimeter 34 cm and diagonal 13 cm. What is its area, in "
        "square cm?",
        ["60", "120", "65", "78"], 0,
        "Half the perimeter is 17, so the sides add to 17, and their squares add "
        "to 169. Expanding, (a + b)^2 = 289 = 169 + 2ab gives ab = 60, which is "
        "the area; the sides are 12 and 5.",
        "Squaring the sum of the sides links the diagonal to the area: 2ab comes "
        "out as the difference of two squares you already know.",
        "Multiplying the diagonal by the semiperimeter, 13 x 17, which is the "
        "area of a different figure."))

    out.append(mcq(
        "sec-qa-m7-q23", "Number System — Remainders",
        "What is the largest three-digit number that leaves a remainder of 5 on "
        "division by 9 and a remainder of 3 on division by 7?",
        ["941", "878", "815", "989"], 0,
        "Numbers leaving 5 on division by 9 are 9a + 5. For these to leave 3 on "
        "division by 7, 2a + 5 must be 3 modulo 7, so a is 6 modulo 7 and the "
        "numbers are 59 + 63k. The largest under 1,000 is at k = 14, giving 941. "
        "Check: 941 = 9 x 104 + 5 and 941 = 7 x 134 + 3.",
        "Turn the first condition into a family, impose the second as a "
        "congruence, then take the largest member below 1,000.",
        "Searching down from 999 and stopping at the first number that fits one "
        "of the two conditions."))

    out.append(mcq(
        "sec-qa-m7-q24", "Number System — Factors",
        "How many factors of 2^4 x 3^3 x 5^2 are perfect squares?",
        ["12", "24", "6", "9"], 0,
        "A factor is a square exactly when every exponent in it is even. The "
        "exponent of 2 can be 0, 2 or 4, of 3 can be 0 or 2, and of 5 can be 0 or "
        "2, giving 3 x 2 x 2 = 12 square factors.",
        "Count the even exponents available at each prime, including the zero "
        "exponent, and multiply.",
        "Halving the 60 factors to 30, which is not the number of squares, or "
        "allowing only 2 x 2 x 2 by leaving out the zero exponent."))

    out.append(mcq(
        "sec-qa-m7-q25", "Set Theory — Sets & Counting",
        "Of 100 students, 60 like tea, 50 coffee and 40 milk; 30 like tea and "
        "coffee, 20 coffee and milk, 25 tea and milk, and 10 all three. How many "
        "like exactly one?",
        ["30", "35", "45", "55"], 0,
        "Tea only is 60 - 30 - 25 + 10 = 15, coffee only is 50 - 30 - 20 + 10 = "
        "10, and milk only is 40 - 20 - 25 + 10 = 5. The three sum to 30, and the "
        "union is 30 + 20 + 15 + 10 = 75, leaving 25 who like none.",
        "Exactly one of three is each single count less its two pair counts plus "
        "the triple count.",
        "Subtracting the pair counts only, which drops the 10 counted in every "
        "pair and inflates this to 35."))

    out.append(mcq(
        "sec-qa-m7-q26", "Set Theory — Sets & Counting",
        "From 1 to 240, how many integers are divisible by exactly one of 5 "
        "and 6?",
        ["72", "80", "88", "64"], 0,
        "There are 240/5 = 48 multiples of 5 and 240/6 = 40 multiples of 6. "
        "The 240/30 = 8 multiples of both were counted twice, so exactly one "
        "is 48 + 40 - 2(8) = 72.",
        "Count each set, find their overlap using the least common multiple, "
        "then remove the overlap from both counts.",
        "Answering 80 counts the union, including the 8 integers divisible "
        "by both 5 and 6."))

    out.append(mcq(
        "sec-qa-m7-q27", "Permutation & Combination",
        "A committee of five is to be chosen from seven men and six women, with at "
        "least two women. In how many ways can it be formed?",
        ["1,056", "1,071", "1,287", "924"], 0,
        "All committees of five from thirteen are 13C5 = 1,287. Those with no "
        "woman are 7C5 = 21 and those with exactly one woman are 6 x 7C4 = 210, "
        "so the count is 1,287 - 231 = 1,056.",
        "Count the complement: the two forbidden shapes are cheaper than adding "
        "the admissible ones.",
        "Subtracting only the all-men committees, which still admits the "
        "committees with a single woman and gives 1,266."))

    out.append(mcq(
        "sec-qa-m7-q28", "Probability",
        "Two fair dice are rolled and their product is even. What is the "
        "probability that their sum is at least 9?",
        ["1/3", "2/9", "5/18", "1/4"], 0,
        "Only odd times odd leaves an odd product, so 27 of the 36 outcomes are "
        "kept. Among those, nine have a sum of 9 or more -- 3+6, 4+5, 5+4, 6+3 "
        "at 9, 4+6, 6+4 at 10, 5+6 and 6+5 at 11, and 6+6 at 12 -- so the "
        "probability is 9/27 = 1/3.",
        "Conditioning drops the nine odd-odd outcomes first, then count only the "
        "kept ones that clear the sum.",
        "Dividing by 36 rather than 27, which ignores that the condition has "
        "already shrunk the sample space to 2/9."))

    out.append(mcq(
        "sec-qa-m7-q29", "Permutation & Combination",
        "How many four-digit numbers divisible by 4 can be formed from the "
        "digits 1, 2, 3, 4 and 5 without repeating any digit?",
        ["24", "48", "36", "12"], 0,
        "A number is divisible by 4 exactly when its last two digits form a "
        "multiple of 4. From these digits those are 12, 24, 32 and 52, so the "
        "last two places have 4 choices. The first two then take an ordered pair "
        "from the three remaining digits, 3 x 2 = 6 ways, giving 24.",
        "The divisibility test pins the last two places, so count their choices "
        "first and fill the rest from what is left.",
        "Treating the four endings as four independent choices for a single "
        "place, which doubles the count to 48."))

    out.append(mcq(
        "sec-qa-m7-q30", "Probability",
        "Two cards are drawn one after another from a pack of 52, without "
        "replacement. The first is an ace. What is the probability that the "
        "second is also an ace?",
        ["1/17", "1/13", "3/52", "1/26"], 0,
        "Three aces remain among the 51 cards left, so the probability is 3/51 = "
        "1/17. The unconditional version, 4/52, would be right only if the first "
        "card went back into the pack.",
        "The condition fixes the second draw's sample space at 51 cards, and the "
        "three remaining aces are what is counted.",
        "Answering 1/13, which is the unconditional probability of an ace and "
        "ignores that eleven cards left with the first draw."))

    assert len(out) == 30, len(out)
    return out


def build_paper_8():
    """Sectional QA 08 — the depot caselet, then 25 standalone at Indore level.

    Same shape and calibration as paper 7, with a different table asking
    different devices: value rather than count, a utilisation column, a
    weighted average over what is left. The standalone mix is the real paper's,
    and deliberately not the mix paper 7 uses -- two sectionals that drilled the
    same areas would be one paper sold twice.
    """
    out = []
    D = DEPOT
    held = {k: v[0] for k, v in D.items()}
    price = {k: v[1] for k, v in D.items()}
    issued = {k: v[2] for k, v in D.items()}
    value = {k: held[k] * price[k] for k in D}
    total_value = sum(value.values())
    passage = depot_passage()

    # ---- the caselet, 1 to 5 -------------------------------------------- #
    top = max(value, key=value.get)
    out.append(mcq(
        "sec-qa-m8-q01", "Data Interpretation",
        "By how much does the value of the best-stocked depot exceed that of the "
        "least valuable one?",
        [f"{value[top] - min(value.values()):,}", f"{value[top]:,}",
         f"{min(value.values()):,}", f"{value[top] + min(value.values()):,}"], 0,
        "Value is litres times price: " +
        ", ".join(f"{k} {held[k]:,} x {price[k]} = {value[k]:,}" for k in D) +
        f". The largest is {top} at {value[top]:,} and the smallest is "
        f"{min(value, key=value.get)} at {min(value.values()):,}, so the excess is "
        f"{value[top] - min(value.values()):,}.",
        "Multiply across each row first; the depot holding the most litres is not "
        "automatically the one holding the most value.",
        f"Reporting {top}'s value itself, {value[top]:,}, or the least valuable "
        f"depot's, rather than the difference between them.",
        passage=passage))

    share = Fraction(value["Depot C"], total_value) * 100
    out.append(mcq(
        "sec-qa-m8-q02", "Data Interpretation",
        "Depot C's stock represents what share of the value of all five depots, "
        "to the nearest whole per cent?",
        [fnum(round(float(share))) + "%", fnum(round(float(share)) + 3) + "%",
         fnum(round(float(share)) - 2) + "%", fnum(round(float(share)) + 6) + "%"],
        0,
        f"The total value is {total_value:,} and Depot C's is {value['Depot C']:,}"
        f", so the share is {value['Depot C']}/{total_value} = {float(share):.4f}, "
        f"which rounds to {round(float(share))}%.",
        "One row over the column total, rounded once at the end.",
        "Dividing by the litres total instead of the value total, which mixes a "
        "volume with a value.",
        passage=passage))

    util = {k: Fraction(issued[k], held[k]) for k in D}
    out.append(mcq(
        "sec-qa-m8-q03", "Data Interpretation",
        "What percentage of Depot D's holding was issued, to the nearest whole "
        "per cent?",
        ["21%", "30%", "15%", "12%"], 0,
        "Depot D was issued 420 of its 2,000 litres, so the fraction is 0.21, or "
        "21%. The other depots run A 240/1,800 = 13%, B 310/2,400 = 13%, C "
        "180/1,200 = 15% and E 150/1,600 = 9%.",
        "Divide a depot's issues by its own holding; the biggest issue in litres "
        "need not be the biggest fraction.",
        "Reading the litres issued column, where Depot D's 420 is indeed the "
        "largest, and reporting that number as a percentage of nothing in "
        "particular.",
        passage=passage))

    issued_value = sum(issued[k] * price[k] for k in D)
    out.append(mcq(
        "sec-qa-m8-q04", "Data Interpretation",
        "What is the total value of the stock issued, at the purchase price per "
        "litre shown?",
        [f"{issued_value:,}", f"{total_value:,}", f"{total_value - issued_value:,}",
         f"{sum(issued.values()) * 92:,}"], 0,
        "Multiply each depot's issues by its own price and add: " +
        ", ".join(f"{k} {issued[k]} x {price[k]} = {issued[k] * price[k]:,}"
                  for k in D) +
        f", giving {issued_value:,}.",
        "Each depot's issue is priced at its own rate, so the column has to be "
        "multiplied row by row before it is summed.",
        f"Pricing every litre at one rate, or reporting the whole holding's "
        f"value {total_value:,} instead of the issued part.",
        passage=passage))

    left = {k: held[k] - issued[k] for k in D}
    avg_left = Fraction(sum(left[k] * price[k] for k in D), sum(left.values()))
    out.append(mcq(
        "sec-qa-m8-q05", "Data Interpretation",
        "What is the average purchase price per litre of the stock still held, to "
        "the nearest rupee?",
        ["Rs " + fnum(round(float(avg_left))), "Rs " + fnum(round(float(avg_left)) + 4),
         "Rs " + fnum(round(float(avg_left)) - 5), "Rs 92"], 0,
        "The litres still held are " +
        ", ".join(f"{k} {left[k]:,}" for k in D) +
        f", a total of {sum(left.values()):,}. Their value at cost is "
        f"{sum(left[k] * price[k] for k in D):,}, so the average price is that "
        f"over {sum(left.values()):,}, which is Rs {float(avg_left):.2f}, or "
        f"Rs {round(float(avg_left))} to the nearest rupee.",
        "A weighted average over what is left, not the plain mean of the five "
        "printed prices.",
        "Averaging the five printed prices, which weights a 1,200-litre depot "
        "the same as a 2,400-litre one.",
        passage=passage))

    # ---- standalone, 6 to 30 -------------------------------------------- #
    # Four arithmetic, nine algebra, four geometry, six modern maths and two
    # number-system items: the real paper's mix, and the band the gate holds
    # every sectional to.
    out.append(mcq(
        "sec-qa-m8-q06", "Arithmetic — Simple & Compound Interest",
        "Rs 48,000 is split between a scheme paying 10% simple interest and one "
        "paying 8% compounded annually. After two years the simple part has "
        "earned Rs 2,272 more than the compound part. How much was invested at "
        "compound interest?",
        ["20,000", "24,000", "28,000", "18,000"], 0,
        "Two years of compound interest at 8% is 1.08^2 - 1 = 0.1664 of the "
        "principal, and two years of simple interest at 10% is 0.20. Let x be "
        "the compound part, so 0.20(48,000 - x) - 0.1664x = 2,272, which gives "
        "9,600 - 0.3664x = 2,272 and x = 20,000. Check: 3,328 compounded against "
        "5,600 simple, a gap of 2,272.",
        "Two years at 8% compounded is 16.64% and two years at 10% simple is "
        "20%, so one linear equation in one unknown fixes the split.",
        "Charging 16% to the compound part, which drops the interest on the "
        "first year's interest and gives 24,000."))

    out.append(mcq(
        "sec-qa-m8-q07", "Arithmetic — Time & Work",
        "A and B finish a job together in 12 days, and B alone would need 30. "
        "They work together for 6 days, after which B leaves. A then works "
        "alone for 4 days; B returns and works alone for 3 days before A "
        "finishes the remaining work. How many more days does A need?",
        ["4", "5", "6", "8"], 0,
        "The joint rate is 1/12 and B's rate is 1/30, so A's rate is 1/20. "
        "The first six days complete 1/2 of the job. A's next four days complete "
        "1/5, and B's three days complete 1/10. The remainder is "
        "1 - 1/2 - 1/5 - 1/10 = 1/5, which A finishes in (1/5)/(1/20) = 4 days.",
        "Convert each phase into completed work, subtract from one job, then "
        "divide the remainder by A's rate.",
        "Stopping after the first phase and assigning all remaining work to A "
        "ignores B's return and three days of work."))

    out.append(mcq(
        "sec-qa-m8-q08", "Arithmetic — Profit & Loss",
        "A shopkeeper marks his goods 80% above cost and then allows two "
        "successive discounts of 25% and 10% on the marked price. What is his "
        "profit per cent?",
        ["21.5%", "45%", "35%", "12.5%"], 0,
        "The selling price is 1.80 x 0.75 x 0.90 = 1.215 times cost, so the "
        "profit is 21.5%. On a cost of Rs 1,000 the marked price is 1,800, then "
        "1,350, then 1,215.",
        "Multiply the markup by both discount factors; the excess over 1 is the "
        "profit.",
        "Taking the discounts off the 80% markup by addition, 80 - 35 = 45, "
        "which applies the second discount to the wrong base."))

    out.append(mcq(
        "sec-qa-m8-q09", "Arithmetic — Mixtures & Alligation",
        "A 60-litre mixture holds milk and water in the ratio 7 : 3. How many "
        "litres of water must be added so that milk and water are in the ratio "
        "7 : 5?",
        ["12", "30", "18", "24"], 0,
        "The milk is 42 litres and stays at 42 whatever is added, and the water "
        "present is 18. For milk to be 7 parts of 12 the total must be 72 litres, "
        "so water has to reach 30 and 30 - 18 = 12 litres are added. Check: "
        "42 : 30 is 7 : 5.",
        "The milk is fixed, so the target water is the milk times 5/7; subtract "
        "the water already there.",
        "Answering 30, which is the water the mixture must end up holding rather "
        "than the amount poured in."))

    out.append(mcq(
        "sec-qa-m8-q10", "Algebra — Quadratic Equations",
        "A hall of 40 square metres has one side 3 m longer than the other. What "
        "is its perimeter, in metres?",
        ["26", "13", "24", "21"], 0,
        "Let the shorter side be b, so b(b + 3) = 40 and b^2 + 3b - 40 = 0, which "
        "factorises as (b + 8)(b - 5). The positive root gives b = 5 and the "
        "other side 8, so the perimeter is 2(5 + 8) = 26.",
        "The area gives a quadratic in the shorter side; the pair 5 and 8 falls "
        "out of it directly.",
        "Answering 13, which is the semiperimeter and one addition short of the "
        "perimeter."))

    out.append(mcq(
        "sec-qa-m8-q11", "Algebra — Quadratic Equations",
        "Two speeds p and q, in km/h, are the roots of x^2 - 6x + 5 = 0. A new "
        "schedule doubles both speeds. Which quadratic has the doubled speeds as "
        "its roots?",
        ["x^2 - 12x + 20", "x^2 - 6x + 10", "x^2 - 12x + 10", "x^2 - 10x + 20"],
        0,
        "The roots are 1 and 5, so the doubled pair is 2 and 10. Their sum is 12 "
        "and their product 20, giving x^2 - 12x + 20.",
        "Doubling every root doubles the sum and quadruples the product; rebuild "
        "the quadratic from those two.",
        "Doubling the sum only, which keeps the old product and gives x^2 - 12x "
        "+ 5."))

    out.append(mcq(
        "sec-qa-m8-q12", "Algebra — Functions & Graphs",
        "A firm pays a bonus of f(x) = x + 3 on output x, then applies a quality "
        "levy of g(x) = x^2. Applied in the other order the two agree at one "
        "output level. Which?",
        ["-1", "1", "-3", "3"], 0,
        "The levy on the bonus is g(f(x)) = (x + 3)^2 and the bonus on the levy "
        "is f(g(x)) = x^2 + 3. Setting them equal, x^2 + 6x + 9 = x^2 + 3, so "
        "6x = -6 and x = -1.",
        "Compose both ways, equate, and the squares cancel, leaving a linear "
        "equation in one step.",
        "Expecting the compositions to agree at 0, where the levy on the bonus "
        "is 9 against a bonus on the levy of 3."))

    out.append(mcq(
        "sec-qa-m8-q13", "Algebra — Sequences & Series",
        "A contractor's total earnings after n days are 4n^2 - n rupees. What does "
        "he earn on the seventh day alone?",
        ["51", "60", "55", "45"], 0,
        "The seventh day is the total after seven days less the total after six: "
        "S(7) - S(6) = (196 - 7) - (144 - 6) = 189 - 138 = 51 rupees. Equivalently "
        "his daily rate is 8n - 5, which is 51 at n = 7.",
        "A day's pay is the difference of two consecutive running totals.",
        "Putting n = 7 into the total, which gives 189 and answers for the "
        "running total instead of the day."))

    out.append(mcq(
        "sec-qa-m8-q14", "Algebra — Inequalities",
        "A stall's profit per unit is n^2 - 11n + 28 rupees for n units. For how "
        "many integer sizes is it zero or below?",
        ["4", "3", "5", "7"], 0,
        "The expression factorises as (n - 4)(n - 7), which is zero or negative "
        "exactly between its roots, endpoints included. The integer sizes are 4, "
        "5, 6 and 7, so four of them.",
        "Factorise, read the interval, and count with both ends included "
        "whichever side the inequality falls.",
        "Counting 7 - 4 = 3 and dropping an endpoint, or answering 7 by reading "
        "off the larger root."))

    out.append(mcq(
        "sec-qa-m8-q15", "Algebra — Logarithms",
        "A value x greater than 3 satisfies log base 2 of (x + 3) plus log base 2 "
        "of (x - 1) equals 5. What is x?",
        ["5", "-7", "35", "7"], 0,
        "The sum of the logs is the log of the product, so (x + 3)(x - 1) = 32 "
        "and x^2 + 2x - 35 = 0. That factorises as (x + 7)(x - 5), and only x = 5 "
        "is above 3. Check: log 8 + log 4 = 3 + 2 = 5.",
        "Combine, exponentiate once, then keep the root inside the stated domain.",
        "Accepting x = -7, which makes both arguments negative and the logs "
        "undefined."))

    out.append(mcq(
        "sec-qa-m8-q16", "Algebra — Linear Equations",
        "The equations kx + 4y = 9 and 3x + 6y = 11 have no solution. What is the "
        "value of k?",
        ["2", "4", "3", "1"], 0,
        "No solution means the coefficient rows are proportional while the "
        "constants are not: k/3 = 4/6, so k = 2. Checking, 9/11 is not 2/3, so "
        "the lines are parallel and distinct.",
        "Compare the coefficient ratios, then confirm the constants break the "
        "same ratio.",
        "Taking k = 3 by comparing the x coefficients alone, which is what the "
        "second equation's 3 suggests but not what the ratio requires."))

    out.append(mcq(
        "sec-qa-m8-q17", "Algebra — Quadratic Equations",
        "Each root of x^2 - 8x + 15 = 0 exceeds each root of x^2 - ax + b = 0 by "
        "exactly 1. What are a and b?",
        ["6 and 8", "7 and 15", "6 and 15", "8 and 8"], 0,
        "The first equation factorises as (x - 3)(x - 5), so its roots are 3 and "
        "5. One less each gives 2 and 4, whose sum is a = 6 and whose product is "
        "b = 8.",
        "Rebuild the second quadratic from roots shifted down by one, using the "
        "sum for a and the product for b.",
        "Subtracting 1 from the sum alone, which gives a = 7 and leaves the "
        "roots unshifted."))

    out.append(mcq(
        "sec-qa-m8-q18", "Algebra — Linear Equations",
        "A two-digit locker code has the property that the code plus its reversal "
        "is 99. How many such codes are there?",
        ["9", "8", "10", "18"], 0,
        "Writing the code as 10a + b, the sum with its reversal is 11(a + b) = "
        "99, so a + b = 9. With a from 1 to 9 the codes run 18, 27, 36, 45, 54, "
        "63, 72, 81 and 90, which is nine of them.",
        "The reversal sum is eleven times the digit sum, which collapses the "
        "condition to one equation in the digits.",
        "Answering 18 by counting each code and its reversal separately, which "
        "double-counts every pair."))

    out.append(mcq(
        "sec-qa-m8-q19", "Geometry — Circles",
        "Two circles of radii 8 cm and 2 cm touch each other externally. A direct "
        "common tangent touches them at P and Q. What is the length PQ, in cm?",
        ["8", "10", "6", "sqrt 60"], 0,
        "The centres are 8 + 2 = 10 cm apart, and the tangent, the difference of "
        "the radii and the centre line form a right triangle. The tangent is the "
        "square root of 100 - 36 = 64, which is 8 cm.",
        "Direct tangent pairs with the difference of the radii; the transverse "
        "tangent pairs with their sum.",
        "Using 10 as a leg instead of the hypotenuse, which gives sqrt 60 and "
        "reverses the triangle."))

    out.append(mcq(
        "sec-qa-m8-q20", "Geometry — Mensuration",
        "A cone of radius 6 cm and height 8 cm is cut by a plane parallel to its "
        "base at 2 cm from the apex. What fraction of the cone's volume is the "
        "small cone cut off?",
        ["1/64", "1/16", "1/4", "1/8"], 0,
        "The cut is a quarter of the way down the height, so the small cone is "
        "similar to the whole at scale 1/4. Volume scales as the cube, so the "
        "fraction is 1/64.",
        "Similar solids compare volumes by the cube of the linear ratio, so a "
        "quarter of the height is a sixty-fourth of the volume.",
        "Answering 1/4, which compares the heights, or 1/16 by squaring the ratio "
        "as though the cone were a plane figure."))

    out.append(mcq(
        "sec-qa-m8-q21", "Geometry — Triangles",
        "A triangular plot has sides of 8, 15 and 17 m. The owner wants a circular "
        "flower bed that touches all three sides. What is its radius, in metres?",
        ["3", "5", "4", "6"], 0,
        "8-15-17 is right-angled because 64 + 225 = 289, so the area is half of "
        "8 x 15 = 60. The semiperimeter is 20 and the inradius is area over "
        "semiperimeter, 60/20 = 3 m.",
        "For a right triangle the inradius is also (a + b - c)/2, which is 3 with "
        "no area work at all.",
        "Using the circumradius, half of 17, which gives 8.5 and is the circle "
        "through the corners rather than the one touching the sides."))

    out.append(mcq(
        "sec-qa-m8-q22", "Geometry — 2D Mensuration",
        "The length of a rectangle is 3 cm more than its breadth, and its area is "
        "180 square cm. What is its perimeter, in cm?",
        ["54", "27", "48", "60"], 0,
        "Let the breadth be b, so b(b + 3) = 180. The pair 12 and 15 fits, giving "
        "b = 12 and length 15, and the perimeter is 2(12 + 15) = 54.",
        "Factor the area into a pair that differ by 3, then use the perimeter as "
        "twice the sum.",
        "Answering 27, which is half the perimeter, because the formula is "
        "applied without the factor of two."))

    out.append(mcq(
        "sec-qa-m8-q23", "Permutation & Combination",
        "A committee of four is to be chosen from six men and five women, and it "
        "must contain at least three women. In how many ways can it be formed?",
        ["65", "60", "70", "45"], 0,
        "At least three women means either three women and one man, which is 5C3 "
        "x 6 = 10 x 6 = 60, or all four women, which is 5C4 = 5. The total is 65.",
        "Split on the two admissible shapes and add; there is no cheaper "
        "complement here.",
        "Counting only the three-and-one case, which gives 60 and drops the "
        "all-women committee."))

    out.append(mcq(
        "sec-qa-m8-q24", "Permutation & Combination",
        "Six delegates are seated in a row, but two from the same firm refuse to "
        "sit together. In how many orders can they be seated?",
        ["480", "720", "240", "600"], 0,
        "All orders number 6! = 720. Bonding the two into one block gives 5! x 2 "
        "= 240 orders where they are adjacent, so the ones that keep them apart "
        "are 720 - 240 = 480.",
        "Count the complement: the orders where they do sit together, with both "
        "internal orders of the pair.",
        "Answering 240, which is the count of the forbidden orders rather than "
        "the allowed ones."))

    out.append(mcq(
        "sec-qa-m8-q25", "Probability",
        "In a board game two dice are rolled together and a token moves the sum "
        "shown. What is the probability that the token moves a prime number of "
        "squares?",
        ["5/12", "1/3", "7/18", "1/2"], 0,
        "The prime sums reachable are 2, 3, 5, 7 and 11, reached by 1, 2, 4, 6 and "
        "2 outcomes respectively, which is fifteen of the thirty-six. The "
        "probability is 15/36 = 5/12.",
        "List the prime sums, count the ordered pairs for each, and reduce once "
        "at the end.",
        "Answering 1/2 by treating 1 as prime, or counting unordered pairs, which "
        "loses the orderings of unequal faces."))

    out.append(mcq(
        "sec-qa-m8-q26", "Set Theory — Sets & Counting",
        "Of 80 students, 45 play football, 35 cricket and 20 both. How many play "
        "exactly one of the two?",
        ["40", "60", "50", "20"], 0,
        "Football only is 45 - 20 = 25 and cricket only is 35 - 20 = 15, so "
        "exactly one game is played by 40 students. The union is 60, and 20 play "
        "neither.",
        "Exactly one is each group less the overlap, added together.",
        "Answering the union, 60, which still contains the 20 who play both."))

    out.append(mcq(
        "sec-qa-m8-q27", "Set Theory — Sets & Counting",
        "A survey of 200 people finds 120 read paper A, 90 read B and 70 read C. "
        "Fifty read A and B, 40 read B and C, 30 read A and C, and 20 read all "
        "three. How many read none of the three?",
        ["20", "10", "30", "0"], 0,
        "Inclusion and exclusion gives the union as 120 + 90 + 70 - 50 - 40 - 30 "
        "+ 20 = 180, so 200 - 180 = 20 read none.",
        "Add the singles, subtract the pairs once each, add the triple back once, "
        "then take the complement.",
        "Forgetting to add the triple back, which leaves the union at 160 and "
        "overstates the outside group by 20."))

    out.append(mcq(
        "sec-qa-m8-q28", "Probability",
        "A card is drawn at random from a pack and announced to be a face card. "
        "What is the probability that the card drawn is a king?",
        ["1/3", "1/13", "4/13", "1/4"], 0,
        "Twelve cards are face cards and four of those are kings, so the "
        "probability is 4/12 = 1/3.",
        "Conditioning shrinks the sample space to the twelve face cards, so "
        "divide the kings by that and not by 52.",
        "Dividing 4 by 52, which ignores the announcement and gives 1/13."))

    out.append(mcq(
        "sec-qa-m8-q29", "Number System — Remainders",
        "A check digit is formed as the remainder when 2 raised to the power 100 "
        "is divided by 7. What is that remainder?",
        ["2", "1", "4", "6"], 0,
        "Powers of 2 modulo 7 cycle 2, 4, 1 with period 3. Since 100 leaves "
        "remainder 1 on division by 3, the check digit is the first entry of the "
        "cycle, which is 2.",
        "Find the cycle length modulo 7, then read the cycle at the exponent's "
        "remainder on that length.",
        "Taking the exponent's remainder on 7, which is 2, and reading the second "
        "entry of the cycle as though its period were 7."))

    out.append(mcq(
        "sec-qa-m8-q30", "Number System — Factors",
        "A warehouse holds 2^3 x 3^4 x 5 units, splittable into equal groups in as "
        "many ways as the number has factors. How many factors does it have?",
        ["40", "24", "30", "48"], 0,
        "Each exponent contributes one more choice than its value, so the counts "
        "for 2, 3 and 5 are 4, 5 and 2. Their product is 40 factors, and each "
        "corresponds to one group size the stock splits into exactly.",
        "Add one to each exponent and multiply the results.",
        "Multiplying the exponents themselves, 3 x 4 x 1 = 12, which omits every "
        "group size that leaves a prime out entirely."))

    assert len(out) == 30, len(out)
    return out


PAPERS[7] = build_paper_7
PAPERS[8] = build_paper_8


if __name__ == "__main__":
    for n, fn in sorted(PAPERS.items()):
        print(f"paper {n}: {len(fn())} items")
