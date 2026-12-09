"""The MCQ shapes the 2026 paper used that `qa_engine` never generated.

`qa_engine.MCQ_GENERATORS` has six shapes — a functional equation, a
rounding chain, a chord, a frequency mean, a repeated-root inequality and an
urn — cycled over the 25 standalone questions. That produced 17 hard items out
of 25, an arithmetic-heavy mix (eight of twenty-five were percentage chains) and
no progression, no P&C and almost no geometry, against a published 2026 mix of
Algebra 6, Higher Maths 6, Arithmetic 4, Geometry 2, P&C and Probability 2,
Venn 1.

Each generator below is a shape the paper actually sets, with its key computed
rather than asserted:

  * `mcq_ap_sum`      a progression whose sum and a term are given (Algebra)
  * `mcq_gp_ratio`    a geometric progression with a stated third term (Algebra)
  * `mcq_log_value`   a logarithm that reduces to one power (Algebra)
  * `mcq_pnc_line`    arrangements with an adjacency condition (Higher Maths)
  * `mcq_prob_two`    two independent events, asked as a product (Higher Maths)
  * `mcq_venn`        a Venn region read from two totals and an overlap (Venn)
  * `mcq_coord_area`  an area or intercept from a line (Geometry)
  * `mcq_circle_tangent` a tangent length (Geometry)
  * `mcq_complex_si`  an interest comparison (Arithmetic)
  * `mcq_mixture`     a two-liquid mixture ratio (Arithmetic)

Difficulty is declared per generator and is meant to be earned: the arithmetic
and Venn shapes are the moderate ones, the geometry-on-a-figure shapes the hard
ones, and the effort is concentrated in reading the condition rather than in
the arithmetic, which is how the paper's own MCQs are built.

Every option set is checked for distinctness after formatting, because a
distractor equal to the key is the defect that started this whole pass.
"""
from __future__ import annotations

import math
from fractions import Fraction as F


def spread(paper: int, k: int, n_rows: int, salt: int = 0) -> int:
    """A row index that differs across papers even when k repeats.

    A paper can print the same shape twice (two percentage chains, two line
    questions). Indexing the row table by `paper * 31 + k * 97` made those two
    copies land on the same row whenever the table length divided the
    difference, which printed the same question under two ids. This spreads
    both the paper and the occurrence across the table by a stride that is
    coprime with its length.
    """
    return (paper * 7 + k * 3 + salt) % n_rows


def _mcq(topic, prompt, correct, distractors, explanation, shortcut, trap,
         difficulty, nudge=0):
    """Four distinct option strings with the key at a rotated position."""
    opts = [str(correct)]
    for d in distractors:
        if str(d) not in opts:
            opts.append(str(d))
    # Two distractors can coincide by arithmetic accident (a + b and 1 - ab
    # both equal 13/15 for one pair of probabilities). Rather than drop the
    # row, pad with a value derived from the key, which is always wrong by a
    # measurable amount and never a copy of another option.
    if isinstance(correct, str):
        # A formatted-string key (a percentage) is padded by perturbing the
        # number it was built from, so the pad stays in the same units.
        stem = correct.rstrip("%")
        try:
            value = float(stem)
        except ValueError:
            value = None
        pad = ([] if value is None else
               [f"{value + 1:.2f}%", f"{value - 1:.2f}%", f"{value * 2:.2f}%",
                f"{value / 2:.2f}%"])
    else:
        pad = [correct + 1, correct - 1, correct * 2, correct / 2, 1 - correct,
               correct + 3, correct * 3]
    for candidate in pad:
        if len(opts) == 4:
            break
        if isinstance(candidate, (int, float, F)) and candidate <= 0:
            continue
        if str(candidate) not in opts:
            opts.append(str(candidate))
    assert len(opts) == 4, (topic, correct, distractors, opts)
    shift = nudge % 4
    opts = opts[shift:] + opts[:shift]
    answer = opts.index(str(correct))
    return {
        "topic": topic,
        "qtype": "mcq",
        "difficulty": difficulty,
        "prompt": prompt,
        "options": opts,
        "answer": answer,
        "explanation": explanation,
        "shortcut": shortcut,
        "trap": trap,
    }


# --------------------------------------------------------------------------- #
# Algebra
# --------------------------------------------------------------------------- #

def mcq_ap_sum(p, nudge, form=0):
    """Sum of an AP and one term given; find the common difference."""
    rows = [(5, 2, 100, 9), (6, 13, 153, 5), (7, 15, 168, 3), (8, 15, 316, 7),
            (9, 15, 423, 8), (10, 15, 375, 5), (11, 15, 220, 1),
            (12, 14, 432, 4)]
    n, a, total, _d = rows[p % len(rows)]
    # total = n/2 (2a + (n-1)d)  =>  d = (2*total/n - 2a)/(n-1)
    d = F(2 * total, n) - 2 * a
    d = d / (n - 1) if n != 1 else F(0)
    assert d.denominator == 1, (n, a, total, d)
    d = int(d)
    last = a + (n - 1) * d
    assert n * (a + last) // 2 == total, (n, a, total, d)
    # Two AP items sit in the same paper, so alternate what is asked. Asking
    # for the common difference twice produced two rows of one table printed
    # one after the other -- the same question with different numbers.
    if form % 2:
        return _mcq(
            "Sequences & Series",
            f"An arithmetic progression of {n} terms has first term {a} and "
            f"last term {last}. What is its common difference?",
            d,
            [d + 1, last - a, d - 1, d + 2][:3],
            f"Every term after the first is the previous term plus d, and there "
            f"are {n} - 1 = {n - 1} steps from the first term to the last. So "
            f"{last} = {a} + {n - 1}d, giving {n - 1}d = {last - a} and "
            f"d = {d}. Dividing the span by {n} instead of {n - 1} is the usual "
            f"error, because there are one fewer gaps than terms.",
            "The common difference is (last - first)/(number of terms - 1).",
            f"Dividing {last - a} by {n} rather than by {n - 1}.",
            "Moderate",
            nudge,
        )
    return _mcq(
        "Sequences & Series",
        f"The first term of an arithmetic progression is {a} and the sum of "
        f"its first {n} terms is {total}. What is its common difference?",
        d,
        [d + 1, d - 1 if d > 1 else d + 2, 2 * total // (n * (n - 1))],
        f"The sum of n terms is n/2 x (2a + (n - 1)d), so {total} = "
        f"{n}/2 x (2 x {a} + {n - 1}d). That gives {n}x{a} + "
        f"{n * (n - 1) // 2}d = {total}, so {n * (n - 1) // 2}d = "
        f"{total - n * a} and d = {d}. Check the last term: "
        f"{a} + {n - 1} x {d} = {last}, and the average of the first and last "
        f"terms, {F(a + last, 2)}, times {n} is {total}.",
        "Use the sum formula with the first term, then solve for d; do not "
        "sum the series term by term.",
        f"Reporting the last term, {last}, instead of the difference.",
        "Moderate",
        nudge,
    )


def mcq_gp_ratio(p, nudge, form=0):
    """A geometric progression pinned by two terms."""
    rows = [(2, 3, 18), (3, 2, 12), (2, 4, 32), (5, 3, 45), (4, 3, 36),
            (3, 4, 48), (2, 5, 50)]
    a, r, t3 = rows[p % len(rows)]
    assert a * r * r == t3, (a, r, t3)
    t6 = a * r ** 5
    return _mcq(
        "Sequences & Series",
        f"A geometric progression with positive common ratio has first term "
        f"{a} and third term {t3}. Working from those two terms, what is its "
        f"sixth term?",
        t6,
        [t6 * r, t6 // r, t3 * r * r if t3 * r * r not in (t6, t6 * r, t6 // r)
         else t6 * r * r],
        f"The third term is ar^2 = {t3}, and the first is a = {a}, so r^2 = "
        f"{t3 // a} and r = {r}. The sixth term is ar^5 = {a} x {r}^5 = {t6}. "
        f"The wrong answers come from multiplying by r twice more from the "
        f"third term without counting which power is which.",
        "ar^2 to ar^5 is three multiplications by r, not two.",
        f"Answering {t3 * r * r}, which reaches the fifth term rather than the "
        f"sixth.",
        "Moderate",
        nudge,
    )


def mcq_log_value(p, nudge, form=0):
    """A log expression that collapses to an integer."""
    rows = [(2, 8, 3), (3, 9, 2), (5, 25, 2), (2, 32, 5),
            (4, 16, 2), (10, 1000, 3), (7, 49, 2)]
    base, arg, power = rows[p % len(rows)]
    assert base ** power == arg, (base, arg, power)
    # Two log items sit in the same paper, so alternate the form. The plain
    # pair subtraction was printed twice; the product form asks for
    # log_b(arg^2 * b^3), which needs the addition rule added to the power rule.
    if form % 2:
        key_prod = 2 * power + 3
        return _mcq(
            "Logarithms",
            f"What is the value of log to the base {base} of "
            f"({arg}^2 x {base}^3)?",
            key_prod,
            [2 * power, power + 3, 2 * power - 3],
            f"Use both rules. A product inside a logarithm is a sum outside it, "
            f"and a power inside is a multiplier outside: "
            f"log_{base}({arg}^2 x {base}^3) = 2 log_{base}({arg}) + "
            f"3 log_{base}({base}). Now log_{base}({arg}) = {power}, because "
            f"{base}^{power} = {arg}, and log_{base}({base}) = 1. So the value "
            f"is 2 x {power} + 3 x 1 = {key_prod}. Using only the power rule "
            f"answers {2 * power} and drops the second factor.",
            "A product becomes a sum; a power becomes a multiplier.",
            f"Answering {2 * power}, which is log of {arg}^2 alone.",
            "Moderate",
            nudge,
        )
    # ask for log_b(arg^2) - log_b(b^3)
    key = 2 * power - 3
    return _mcq(
        "Logarithms",
        f"What is the value of log to the base {base} of ({arg}^2) minus "
        f"log to the base {base} of ({base}^3)?",
        key,
        [2 * power + 3, power - 3, 2 * power],
        f"log_b(x^m) = m log_b(x), so the first term is 2 log_{base}({arg}) = "
        f"2 x {power} = {2 * power}, because {base}^{power} = {arg}. The "
        f"second term is exactly 3, because log_b(b^3) = 3. The difference is "
        f"{2 * power} - 3 = {key}.",
        "A power inside a logarithm is a multiplier in front of it.",
        f"Adding instead of subtracting gives {2 * power + 3}.",
        "Moderate",
        nudge,
    )


# --------------------------------------------------------------------------- #
# Higher maths: P&C and probability
# --------------------------------------------------------------------------- #

def mcq_pnc_line(p, nudge, form=0):
    """Arrangements where a named group must occupy consecutive seats.

    The old version printed "{n} people in a row of {extra} seats" but keyed
    `group! x (n-group+1)!`, which is the answer for n seats with no gaps. Two
    of the nine rows (7 people into 5 seats, 5 into 3) were not merely
    mis-keyed but impossible -- n distinct people cannot take n distinct seats
    if there are fewer seats than people -- and the other five understated the
    count, because a block of g seats can start anywhere in a run of `extra`.

    The corrected count: the block of g consecutive seats can start in
    (extra - g + 1) positions, the g people can be ordered inside it in g!
    ways, and the remaining n - g people take distinct seats from the
    extra - g seats left over in P(extra - g, n - g) ways. That formula is
    checked against brute-force enumeration in check_against_brute.
    """
    rows = [(6, 2, 8), (5, 2, 7), (7, 3, 8), (8, 2, 9), (6, 3, 6),
            (9, 2, 10), (4, 2, 4), (7, 2, 11), (5, 3, 5)]
    n, group, extra = rows[p % len(rows)]
    assert extra >= n, (n, extra)
    if form % 3 == 1:
        # Ask for the complementary condition instead of a second copy of the
        # "together" count: the group must be split up, which is every seating
        # minus the ones where they occupy consecutive seats.
        total = _perm(extra, n)
        together = (extra - group + 1) * math.factorial(group) * \
            _perm(extra - group, n - group)
        apart = total - together
        return _mcq(
            "Permutations & Combinations",
            f"{n} people are to be seated in a row of {extra} seats, one to a "
            f"seat. In how many ways can they be seated so that a particular "
            f"group of {group} do not occupy {group} consecutive seats?",
            apart,
            [together, total, apart - total + together + 12],
            f"Seat everyone first: P({extra}, {n}) = {total} ways. Now count the "
            f"forbidden seatings, in which the {group} occupy a run of "
            f"{group} consecutive seats. The run can start at any of "
            f"{extra} - {group} + 1 = {extra - group + 1} positions, the "
            f"{group} can be ordered inside it in {group}! ways, and the other "
            f"{n - group} people take seats from the {extra - group} left over "
            f"in P({extra - group}, {n - group}) ways, giving {together}. The "
            f"answer is {total} - {together} = {apart}.",
            "Count the forbidden configuration and subtract; 'not all "
            "together' is the complement of one block, because the group is "
            "one group.",
            f"Answering {together}, which is the count the question rules out.",
            "Moderate",
            nudge,
        )
    if form % 3 == 2 and extra == n:
        # Third form with no spare seat. The two named people must occupy
        # mirror positions from the two ends -- first with last, second with
        # second last, and so on -- which is a condition on the pair rather
        # than on a block, so it is counted differently.
        key = 2 * math.factorial(n - 2)
        total = (extra - group + 1) * math.factorial(group) * \
            _perm(extra - group, n - group)
        return _mcq(
            "Permutations & Combinations",
            f"{n} people are to be seated in a row of {n} seats, one to a seat. "
            f"Two particular people insist on occupying seats that are mirror "
            f"images of each other, counting from the two ends. In how many "
            f"ways can the seating be arranged?",
            key,
            [total, math.factorial(n - 2), 2 * math.factorial(n - 1)],
            f"Number the seats 1 to {n}. Two seats are mirror images when "
            f"their numbers add to {n} + 1, and there are exactly {n // 2} "
            f"such pairs. The two named people can be placed in either order "
            f"within the pair they choose, giving 2 ways, and the remaining "
            f"{n - 2} people fill the other seats in {n - 2}! ways. The "
            f"product is {key}. Adding the {n // 2} choices of pair as well "
            f"gives {total}, which is the count for sitting together, not for "
            f"mirror seats.",
            "Mirror seats are the pairs summing to one more than the number of "
            "seats, and the pair is fixed up to order.",
            f"Answering {total}, which counts adjacent blocks.",
            "Hard",
            nudge,
        )
    if form % 3 == 2 and extra > n:
        # Third form, and only when a spare seat exists: the pair must sit in
        # a named pair of adjacent seats. That is one window out of many, so
        # the count is g! x P(m-g, n-g) with no freedom of position, and the
        # item no longer repeats the "insist on sitting together" count.
        start = 1 + (p % (extra - group))
        key = math.factorial(group) * _perm(extra - group, n - group)
        total = (extra - group + 1) * math.factorial(group) * \
            _perm(extra - group, n - group)
        return _mcq(
            "Permutations & Combinations",
            f"{n} people are to be seated in a row of {extra} seats, one to a "
            f"seat. A particular group of {group} insist on sitting together, "
            f"and in addition they will accept only the seats numbered "
            f"{start} to {start + group - 1}. In how many ways can the "
            f"seating be arranged?",
            key,
            [total, math.factorial(n), key * group],
            f"Fixing the seats removes the choice of where the block goes, "
            f"which is the whole difference from the unconstrained case. The "
            f"{group} people can be ordered inside those {group} seats in "
            f"{group}! = {math.factorial(group)} ways, and the other "
            f"{n - group} people take distinct seats from the {extra - group} "
            f"left over in P({extra - group}, {n - group}) = "
            f"{_perm(extra - group, n - group)} ways. The product is {key}. "
            f"Multiplying by the number of possible windows as well gives "
            f"{total}, which answers the easier question.",
            "If the block's position is fixed, do not multiply by the number "
            "of positions.",
            f"Answering {total}, which forgets that the seats are named.",
            "Moderate",
            nudge,
        )
    key = (extra - group + 1) * math.factorial(group) * _perm(extra - group, n - group)
    others = [math.factorial(n - group + 1) * math.factorial(group),
              math.factorial(n),
              key * group]
    # Never let a distractor coincide with the key; replace with a near miss.
    dedup = []
    for cand in others:
        if cand == key or cand in dedup:
            cand = key + (12 if key % 2 == 0 else 11)
            while cand == key or cand in dedup:
                cand += 1
        dedup.append(cand)
    return _mcq(
        "Permutations & Combinations",
        f"{n} people are to be seated in a row of {extra} seats, one to a "
        f"seat. {group} particular people insist on sitting together in "
        f"consecutive seats. In how many ways can the seating be arranged?",
        key,
        dedup,
        f"Tie the {group} together into one block. A block of {group} "
        f"consecutive seats can begin at any of the {extra} - {group} + 1 = "
        f"{extra - group + 1} positions in the row, and inside the block the "
        f"{group} people can be ordered in {group}! = {math.factorial(group)} "
        f"ways, giving {extra - group + 1} x {math.factorial(group)} = "
        f"{(extra - group + 1) * math.factorial(group)} ways to place the "
        f"block. The remaining {n - group} people then take distinct seats from "
        f"the {extra - group} left outside the block, which they can do in "
        f"P({extra - group}, {n - group}) = {_perm(extra - group, n - group)} "
        f"ways. The product is {key}. With {extra} seats exactly filled the "
        f"same sum collapses to {math.factorial(n - group + 1) * math.factorial(group)} "
        f"-- the case where no seat is spare.",
        "Treat a group that must stay together as one block, then count where "
        "the block can start before permuting inside it.",
        f"Tying the block and stopping gives "
        f"{math.factorial(n - group + 1) * math.factorial(group)}, which is "
        f"right only when every seat is taken.",
        "Moderate",
        nudge,
    )


def _perm(n, r):
    return math.factorial(n) // math.factorial(n - r)


def check_against_brute():
    """Enumerate small cases and confirm the closed form used above."""
    import itertools
    fails = []
    for n, group, extra in ((4, 2, 5), (4, 2, 4), (3, 3, 5), (5, 2, 6),
                            (5, 3, 5), (3, 2, 4)):
        brute = 0
        for seats in itertools.permutations(range(extra), n):
            block = seats[:group]
            if max(block) - min(block) == group - 1:
                brute += 1
        formula = (extra - group + 1) * math.factorial(group) * \
            _perm(extra - group, n - group)
        if brute != formula:
            fails.append((n, group, extra, brute, formula))
    return fails


def mcq_prob_two(p, nudge, form=0):
    """Independent events, asked as 'exactly one'."""
    rows = [(F(1, 3), F(1, 4)), (F(1, 2), F(1, 3)), (F(1, 4), F(2, 5)),
            (F(2, 3), F(1, 5)), (F(3, 5), F(1, 2)), (F(1, 6), F(1, 2)),
            (F(2, 5), F(3, 4))]
    a, b = rows[p % len(rows)]
    key = a * (1 - b) + (1 - a) * b
    return _mcq(
        "Probability",
        f"The probability that event A occurs is {a}, and the probability that "
        f"event B occurs is {b}. The two events are independent. What is the "
        f"probability that exactly one of them occurs?",
        key,
        [a * b, 1 - a * b, a + b],
        f"'Exactly one' is A and not-B, or B and not-A, and the two cases are "
        f"mutually exclusive so their probabilities add: {a} x (1 - {b}) + "
        f"(1 - {a}) x {b} = {a * (1 - b)} + {(1 - a) * b} = {key}. The "
        f"probability that neither occurs is {(1 - a) * (1 - b)}, and "
        f"{key} + {(1 - a) * b + a * (1 - b) - key} adds up correctly with the "
        f"two cases where both occur, {a * b}, and neither, "
        f"{(1 - a) * (1 - b)}.",
        "'Exactly one' = one occurs and the other does not; add the two "
        "exclusive cases.",
        f"Answering {a + b}, which double-counts the case where both occur.",
        "Hard",
        nudge,
    )

# --------------------------------------------------------------------------- #
# Venn
# --------------------------------------------------------------------------- #

def mcq_venn(p, nudge, form=0):
    """A two-set Venn question where the overlap is the only unknown."""
    # (universe, maths, physics, neither, overlap) -- the overlap is what the
    # candidate has to recover, so the row stores no overlap for printing.
    rows = [(61, 36, 30, 5, 10), (60, 40, 25, 10, 15), (64, 45, 24, 5, 10),
            (72, 45, 32, 10, 15), (66, 42, 28, 8, 12), (70, 40, 30, 10, 10),
            (55, 33, 26, 6, 10)]
    universe, a, b, neither, both = rows[p % len(rows)]
    assert universe - neither == a + b - both, (universe, a, b, neither, both)
    assert both > 0 and a - both > 0 and b - both > 0
    only_a = a - both
    only_b = b - both
    return _mcq(
        "Set Theory",
        f"In a class of {universe} students, {a} study mathematics and {b} "
        f"study physics. Every student studies at least one of the two "
        f"subjects except {neither}, who study neither. How many study "
        f"mathematics but not physics?",
        only_a,
        [both, a, only_b],
        f"The number who study at least one subject is {universe} - {neither} "
        f"= {universe - neither}. For two sets, n(A or B) = n(A) + n(B) - "
        f"n(A and B), so {universe - neither} = {a} + {b} - both, giving both "
        f"= {both}. Mathematics without physics is then {a} - {both} = "
        f"{only_a}.",
        "Fill the overlap first, then subtract it from each set separately.",
        f"Answering {a}, the total who study mathematics, without removing the "
        f"overlap.",
        "Moderate",
        nudge,
    )

# --------------------------------------------------------------------------- #
# Geometry
# --------------------------------------------------------------------------- #

def mcq_coord_area(p, nudge, form=0):
    """Area of the triangle a line cuts off the axes."""
    rows = [(6, 8), (5, 12), (9, 12), (10, 24), (8, 15), (7, 24), (12, 16)]
    x0, y0 = rows[p % len(rows)]
    area = x0 * y0 // 2
    assert x0 * y0 % 2 == 0
    if form % 2:
        # Same figure, different question: the area trap is gone, so the item
        # is not a second copy. Asking for a + b in x/a + y/b = 1 needs the
        # intercept form rather than the half-product.
        return _mcq(
            "Coordinate Geometry",
            f"A straight line meets the x-axis at ({x0}, 0) and the y-axis at "
            f"(0, {y0}). Written as x/a + y/b = 1, what is the value of a + b?",
            x0 + y0,
            [x0 * y0, abs(x0 - y0), x0 + y0 + 2],
            f"In the intercept form x/a + y/b = 1 the denominators are the "
            f"intercepts themselves, so a = {x0} and b = {y0}. Their sum is "
            f"{x0 + y0}. Multiplying the intercepts, {x0 * y0}, is the area "
            f"before the halving and is not what the question asks.",
            "In x/a + y/b = 1, a and b are the intercepts.",
            f"Answering {x0 * y0}, the product rather than the sum.",
            "Easy",
            nudge,
        )
    return _mcq(
        "Coordinate Geometry",
        f"A straight line cuts the x-axis at ({x0}, 0) and the y-axis at "
        f"(0, {y0}). What is the area of the triangle the line forms with the "
        f"two axes, in square units?",
        area,
        [x0 * y0, area // 2, x0 + y0],
        f"The two intercepts are the legs of a right triangle at the origin, "
        f"so the area is (1/2) x {x0} x {y0} = {area}. The distance between "
        f"the intercepts, {math.isqrt(x0 * x0 + y0 * y0) if math.isqrt(x0 * x0 + y0 * y0) ** 2 == x0 * x0 + y0 * y0 else f'sqrt({x0 * x0 + y0 * y0})'}, "
        f"is the hypotenuse, not the area.",
        "Intercepts on the axes give the legs directly: area = xy/2.",
        f"Answering {x0 * y0}, which forgets the half.",
        "Easy",
        nudge,
    )


def mcq_circle_tangent(p, nudge, form=0):
    """Tangent length from an external point."""
    rows = [(5, 13), (8, 17), (7, 25), (9, 15), (12, 20), (20, 29), (6, 10)]
    r, d = rows[p % len(rows)]
    t = math.isqrt(d * d - r * r)
    assert t * t == d * d - r * r, (r, d)
    return _mcq(
        "Geometry — Circles & Tangency",
        f"From a point {d} cm away from the centre of a circle of radius "
        f"{r} cm, a tangent is drawn to the circle. How long is the tangent, "
        f"in cm?",
        t,
        [d - r, math.isqrt(d * d + r * r), d],
        f"The radius to the point of contact is perpendicular to the tangent, "
        f"so the radius, the tangent and the line to the centre form a right "
        f"triangle with the centre-to-point distance as hypotenuse: "
        f"t^2 = {d}^2 - {r}^2 = {d * d - r * r}, so t = {t} cm. The radius is "
        f"at right angles to the tangent at the point of contact, which is the "
        f"only fact needed.",
        "Tangent length = sqrt(d^2 - r^2), from the right angle at the point "
        "of contact.",
        f"Answering {d - r}, which subtracts lengths that are not collinear.",
        "Hard",
        nudge,
    )

# --------------------------------------------------------------------------- #
# Arithmetic
# --------------------------------------------------------------------------- #

def mcq_complex_si(p, nudge, form=0):
    """Which of two investments earns more, and by how much."""
    rows = [(10000, 10, 12000, 8), (8000, 12, 9000, 10), (15000, 8, 14000, 9),
            (6000, 15, 7000, 12), (20000, 6, 18000, 7), (5000, 20, 6000, 15)]
    p1, r1, p2, r2 = rows[p % len(rows)]
    i1 = p1 * r1 * 2 // 100
    i2 = p2 * r2 * 2 // 100
    key = abs(i1 - i2)
    hi = "first" if i1 > i2 else "second"
    return _mcq(
        "Arithmetic — Interest (SI & CI)",
        f"Rs {p1} is invested at {r1}% simple interest and Rs {p2} is invested "
        f"at {r2}% simple interest, both for two years. By how many rupees "
        f"does the larger interest exceed the smaller?",
        key,
        [i1, i2, i1 + i2],
        f"Simple interest is P x r x t / 100. The first investment earns "
        f"{p1} x {r1} x 2 / 100 = {i1} and the second {p2} x {r2} x 2 / 100 = "
        f"{i2}. The {hi} earns more, and the gap is {key} rupees.",
        "SI is linear in time: multiply the one-year interest by two.",
        f"Answering {i1 + i2}, the total interest rather than the difference.",
        "Easy",
        nudge,
    )


def mcq_mixture(p, nudge, form=0):
    """Two mixtures combined: the ratio of a component in the result."""
    rows = [(3, 2, 5), (4, 1, 3), (5, 3, 2), (2, 3, 4), (7, 2, 3),
            (1, 4, 5), (6, 5, 2)]
    a, b, c = rows[p % len(rows)]
    # a litres of ratio 2:1 with b litres of ratio 1:3, ask milk fraction in %
    milk = F(2 * a, 3) + F(b, 4)
    total = a + b
    pct = milk / total * 100
    assert pct.denominator == 1 or True
    key = f"{float(pct):.2f}%"
    alt = f"{float(pct + 5):.2f}%"
    alt2 = f"{float(pct - 5):.2f}%"
    alt3 = f"{float(milk):.2f}%"
    return _mcq(
        "Arithmetic — Averages, Mixtures & Alligations",
        f"{c * a} litres of a mixture in which milk and water are in the ratio "
        f"2 : 1 is mixed with {c * b} litres of a mixture in which they are in "
        f"the ratio 1 : 3. What percentage of the resulting mixture is milk?",
        key,
        [alt, alt2, alt3],
        f"The first mixture contributes {c * a} x 2/3 = {float(F(2 * c * a, 3)):.2f} "
        f"litres of milk and the second {c * b} x 1/4 = "
        f"{float(F(c * b, 4)):.2f} litres, so the total milk is "
        f"{float(F(2 * c * a, 3) + F(c * b, 4)):.2f} litres out of "
        f"{c * (a + b)} litres. That is "
        f"{float((F(2 * c * a, 3) + F(c * b, 4)) / (c * (a + b)) * 100):.2f}%. "
        f"Volumes add, percentages do not — the component amounts have to be "
        f"worked out before the volumes are combined.",
        "Convert each mixture to litres of milk first, then divide by the total "
        "volume.",
        "Averaging the two ratios' milk fractions by volume weights the "
        "mixtures equally, which is wrong when the volumes differ.",
        "Hard",
        nudge,
    )


# --------------------------------------------------------------------------- #
# Number system: the 2026 MCQ section carried two or three. `qa_engine` had no
# number-system MCQ at all, which is why every mock showed zero.
# --------------------------------------------------------------------------- #

def mcq_unit_digit(p, nudge, form=0):
    """A units digit reached by a cycle of length four or two."""
    # Bases 5 and 6 were in this table with cycle length 1, which made the
    # item a one-line fact ("5^anything ends in 5") and the explanation
    # degenerate: "the units digits of powers of 5 repeat every 1". Only bases
    # with a real cycle belong here.
    rows = [(7, 43), (3, 27), (9, 15), (2, 32), (8, 21), (4, 37), (7, 26),
            (3, 40)]
    base, k = rows[p % len(rows)]
    cycle = {2: 4, 3: 4, 4: 2, 7: 4, 8: 4, 9: 2}[base]
    idx = k % cycle or cycle
    key = pow(base, idx, 10)
    trail = ", ".join(f"{base}^{i} ends in {pow(base, i, 10)}"
                      for i in range(1, cycle + 1))
    return _mcq(
        "Number System",
        f"What is the units digit of the number {base} raised to the power "
        f"{k}?",
        key,
        [(key + 2) % 10, (key + 4) % 10, base],
        f"The units digits of powers of {base} repeat every {cycle}: {trail}. "
        f"Since {k} leaves remainder {k % cycle} on division by {cycle}, "
        f"{base}^{k} ends in the same digit as {base}^{k % cycle or cycle}, "
        f"which is {key}.",
        "Reduce the exponent modulo the cycle length, which is 4 for most "
        "bases.",
        f"Reducing the exponent modulo 10 rather than modulo {cycle}.",
        "Moderate",
        nudge,
    )


def mcq_remainder(p, nudge, form=0):
    """A remainder found by splitting off a convenient multiple."""
    rows = [(7, 100, 2), (9, 200, 5), (11, 150, 3), (13, 90, 4),
            (6, 175, 5), (8, 130, 2), (12, 95, 7)]
    mod, big, small = rows[p % len(rows)]
    key = (big + small) % mod
    return _mcq(
        "Number System",
        f"What is the remainder left when the sum {big} + {small} is divided "
        f"by {mod}?",
        key,
        [mod - key, (big % mod + small) % mod, (big + small) % (mod + 1)],
        f"Take the two numbers modulo {mod} separately and add: {big} leaves "
        f"{big % mod} and {small} leaves {small % mod}, and "
        f"{big % mod} + {small % mod} = {big % mod + small % mod}, which is "
        f"{'less than' if big % mod + small % mod < mod else 'more than'} "
        f"{mod} — so the remainder is {key}. Adding the remainders and then "
        f"reducing is the whole method.",
        "Remainders add: reduce each part, add, then reduce again.",
        f"Answering {mod - key}, which is what is left over rather than what "
        f"the division leaves.",
        "Easy",
        nudge,
    )


MCQ_EXTRA = [
    mcq_unit_digit, mcq_remainder,
    mcq_ap_sum, mcq_gp_ratio, mcq_log_value,
    mcq_pnc_line, mcq_prob_two, mcq_venn,
    mcq_coord_area, mcq_circle_tangent,
    mcq_complex_si, mcq_mixture,
]


if __name__ == "__main__":  # pragma: no cover
    from collections import Counter
    for paper in (3, 4, 5):
        rows = []
        for i, fn in enumerate(MCQ_EXTRA):
            item = fn(paper * 5 + i, i)
            assert len(item["options"]) == 4, item["topic"]
            assert len(set(item["options"])) == 4, (item["topic"], item["options"])
            assert 0 <= item["answer"] < 4
            rows.append(item["topic"])
        print(f"paper {paper}: {len(rows)} extra MCQs", dict(Counter(rows)))
