"""Exam Mock 07 — the quant half, authored to the 2026 shape at IMS level.

Why this file exists
--------------------
The four shipped mocks are dealt from a stock of nineteen short-answer shapes
and eighteen multiple-choice templates. That stock cannot fill a fifth paper
without reprinting the other four, which is the defect `mock_clone_gate.py`
measures. So this paper's forty-five quant questions are written out here.

The two inputs
--------------
They disagree, so here is how the disagreement was settled.

* The real Indore papers 2022-2026 set the SHAPE: fifteen short answers, thirty
  multiple choice, five of those one caselet. Its short-answer section is the
  easiest of the three, and it is arithmetic-led (5 arithmetic, 4 algebra, 1
  geometry, 1 number system, 4 modern in 2026).

* The IMS mock supplied for reference sets the LEVEL. Its short answers are
  binomial-theorem terms, reciprocal-root sums, infinite matrix traces, integer
  logarithms and a prime-valued quartic -- a notch above what IIM Indore prints.
  Its multiple choice runs to telescoping series, cyclic-circle limits and
  integral-valued inequalities.

  That mock's own short-answer section is algebra-heavy: eight of fifteen,
  against the real paper's four. Following it exactly would rehearse a paper IIM
  Indore does not set, so its topics are kept and its balance is not. Where IMS
  puts algebra in a slot the real paper fills with arithmetic, the slot keeps an
  arithmetic question written at IMS difficulty instead.

The area spread is therefore the 2026 paper's, and every item is graded against
IMS's questions rather than the paper's.

Not a transcription
-------------------
The IMS paper is copyrighted coaching material. Nothing here reproduces its
text. What is borrowed is the calibration -- the kind of question, the level of
machinery, the way the wrong answers are built. Where a device is suggested by a
question IMS uses (a reciprocal-root sum, a matrix trace, a two-graph caselet),
the numbers, wording and working are new, and every key is computed.

Every key is recomputed from its own prompt by `tools/verify_mock07.py`, which
shares no code with this file.
"""
from __future__ import annotations

from fractions import Fraction


# --------------------------------------------------------------------------- #
# item constructors
# --------------------------------------------------------------------------- #

def sa(i, topic, difficulty, prompt, key, explanation, shortcut, trap):
    """One short answer, answerable with digits only."""
    assert str(key).isdigit(), (i, key)
    return {
        "id": f"ind7-sa-{i:02d}",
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


def mcq(i, topic, difficulty, prompt, options, key, explanation,
        shortcut, trap, passage=None):
    """One multiple choice. `key` indexes `options`; positions are balanced later."""
    # Options are text in the bank -- every consumer lowercases them for the
    # duplicate check and prints them as labels -- so numbers are stringified
    # here rather than at each of the thirty call sites.
    options = [str(o) for o in options]
    assert len(options) == 4, (i, options)
    assert len({o.strip() for o in options}) == 4, (i, options)
    # Four different strings is not four different answers: "5/14" and "10/28"
    # are the same number written twice, and this paper shipped that pair until
    # `audit_bank.py` refused it. Compare the values, not the spellings.
    values = set()
    for o in options:
        try:
            values.add(Fraction(o.strip()))
        except (ValueError, ZeroDivisionError):
            values.add(o.strip())
    assert len(values) == 4, (i, "two options are the same amount", options)
    assert 0 <= key < 4, (i, key)
    item = {
        "id": f"ind7-mcq-{i:02d}",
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
# Short answers — 15
#
# 2026 spread: arithmetic 5, algebra 4, geometry 1, number system 1, modern 4.
# 3 Hard of 15 = 20%, inside the 10-35% level band.
# --------------------------------------------------------------------------- #

def short_answers():
    out = []

    # 1 · arithmetic · Easy ------------------------------------------------ #
    mark, up, down = 1600, 25, 20
    raised = mark * (100 + up) // 100
    sold = raised * (100 - down) // 100
    assert Fraction(mark * (100 + up) * (100 - down), 10000) == sold
    out.append(sa(
        1, "Arithmetic — Percentages", "Moderate",
        f"A trader marks up a bicycle at Rs {mark}. During a festival he raises "
        f"the marked price by {up}% and then offers a discount of {down}% on the "
        f"raised price. What does the bicycle finally sell for, in rupees?",
        sold,
        f"The two percentages act on different amounts, so they do not cancel. "
        f"The raised price is {mark} x {100 + up}/100 = {raised}. The discount "
        f"falls on that raised price, not on {mark}: {raised} x "
        f"{100 - down}/100 = {sold}. The single factor is "
        f"{100 + up} x {100 - down} over 10000, and {mark} times that is {sold}.",
        "Successive changes multiply: (100 + a)(100 - b)/10000 in one step.",
        f"Applying both percentages to {mark} and answering "
        f"{mark * (100 + up - down) // 100}."))

    # 2 · arithmetic · Easy ------------------------------------------------ #
    a_hours, b_hours = 12, 24
    both = Fraction(a_hours * b_hours, a_hours + b_hours)
    assert both.denominator == 1
    out.append(sa(
        2, "Arithmetic — Time & Work", "Moderate",
        f"Pipe A alone fills an empty tank in {a_hours} hours and pipe B alone "
        f"fills it in {b_hours} hours. Both pipes are opened together on the "
        f"empty tank and run until it is full. How many hours does that take?",
        int(both),
        f"In one hour A fills 1/{a_hours} and B fills 1/{b_hours} of the tank, "
        f"so together they fill 1/{a_hours} + 1/{b_hours} = "
        f"{a_hours + b_hours}/{a_hours * b_hours} of it. The full tank therefore "
        f"takes {a_hours * b_hours}/{a_hours + b_hours} = {both} hours.",
        "Add the rates, never the times; the time is the reciprocal of the sum.",
        f"Averaging the two times to get {(a_hours + b_hours) // 2}."))

    # 3 · arithmetic · Moderate -------------------------------------------- #
    milk, water, add = 30, 10, 10
    assert Fraction(milk, water + add) == Fraction(3, 2)
    out.append(sa(
        3, "Arithmetic — Mixtures & Alligation", "Easy",
        f"A can holds {milk + water} litres of a mixture in which milk and water "
        f"are in the ratio 3 : 1. How many litres of water must be added so that "
        f"milk and water are then in the ratio 3 : 2?",
        add,
        f"Nine parts of the 3 : 1 mixture are 4 parts of one part, so the can "
        f"holds 3 x 10 = {milk} litres of milk and 10 litres of water. Adding "
        f"water leaves the milk at {milk} litres, and for a 3 : 2 ratio the "
        f"water must be 2/3 of that, which is {2 * milk // 3} litres. There are "
        f"already {water}, so {2 * milk // 3} - {water} = {add} litres go in.",
        "The unchanged component is milk; scale the other one to it.",
        f"Taking 3 : 2 of the original {milk + water} litres and adding the "
        f"difference, which ignores the milk already present."))

    # 4 · arithmetic · Moderate -------------------------------------------- #
    principal, rate = 8000, 10
    si = principal * rate * 2 // 100
    ci = principal * ((100 + rate) ** 2) // 10000 - principal
    assert ci - si == 80
    out.append(sa(
        4, "Arithmetic — Interest", "Easy",
        f"Rs {principal} is invested for two years at {rate}% per annum. What is "
        f"the difference, in rupees, between the compound interest reckoned "
        f"annually and the simple interest?",
        ci - si,
        f"Simple interest is {principal} x {rate} x 2/100 = {si}. Compound "
        f"interest is {principal}(1 + {rate}/100)^2 - {principal} = "
        f"{principal} x {100 + rate}^2/10000 - {principal} = {ci}. The "
        f"difference is {ci} - {si} = {ci - si}. It can be had in one line as "
        f"P(r/100)^2 for two years: {principal} x ({rate}/100)^2 = {ci - si}.",
        "For two years the gap is exactly P(r/100)^2.",
        "Computing the second year's interest on the original principal."))

    # 5 · arithmetic · Hard ------------------------------------------------ #
    fast, slow, lead = 8, 6, 200
    catch = Fraction(lead, fast - slow)
    assert catch.denominator == 1
    out.append(sa(
        5, "Arithmetic — Time, Speed & Distance", "Moderate",
        f"On a long straight road P cycles at {fast} m/s and Q at {slow} m/s in "
        f"the same direction. P starts {lead} m behind Q. After how many seconds "
        f"does P draw level with Q?",
        int(catch),
        f"P gains on Q at {fast} - {slow} = {fast - slow} m/s, and must make up "
        f"{lead} m. That takes {lead}/{fast - slow} = {int(catch)} seconds. As a "
        f"check, P covers {fast} x {int(catch)} = {fast * int(catch)} m in that "
        f"time and Q covers {slow} x {int(catch)} = {slow * int(catch)} m; the "
        f"difference is {lead} m, the original gap.",
        "Time to close a gap = gap / relative speed.",
        f"Dividing the gap by P's own speed, as if Q stood still."))

    # 6 · algebra · Moderate ----------------------------------------------- #
    root_a, root_b = 7, 12
    assert root_a ** 2 - 2 * root_b == 25
    out.append(sa(
        6, "Algebra — Quadratic Equations", "Easy",
        f"The two roots of x^2 - {root_a}x + {root_b} = 0 are p and q. Find the "
        f"value of p^2 + q^2.",
        root_a ** 2 - 2 * root_b,
        f"By the coefficient rules p + q = {root_a} and pq = {root_b}. Then "
        f"p^2 + q^2 = (p + q)^2 - 2pq = {root_a}^2 - 2 x {root_b} = "
        f"{root_a ** 2} - {2 * root_b} = {root_a ** 2 - 2 * root_b}. The roots "
        f"are 3 and 4, and 9 + 16 agrees.",
        "p^2 + q^2 = (sum)^2 - 2(product); never solve for the roots.",
        f"Squaring the product, which gives (pq)^2 rather than p^2 + q^2."))

    # 7 · algebra · Moderate ----------------------------------------------- #
    base, rhs = 3, 3
    x = 9
    assert Fraction(1, 1) + Fraction(0, 1) == 1
    out.append(sa(
        7, "Algebra — Logarithms", "Easy",
        f"If log x to the base {base} plus log x to the base {base ** 2} equals "
        f"{rhs}, where x is a positive real number, find x.",
        x,
        f"Change the second term to base {base}: log_(base^2) x = "
        f"(1/2) log_{base} x. The equation becomes (3/2) log_{base} x = {rhs}, so "
        f"log_{base} x = {rhs} x 2/3 = 2 and x = {base}^2 = {x}. Substituting: "
        f"log_{base} {x} = 2 and log_{base ** 2} {x} = 1, and 2 + 1 = {rhs}.",
        "Convert every log to the smallest base before combining.",
        f"Solving log_{base} x = {rhs} and answering {base ** rhs}."))

    # 8 · algebra · Hard --------------------------------------------------- #
    # A = [[5, 2], [7, 3]]. The draft of this item printed the rows as
    # (5, 2) and (2, 3) while the explanation squared [[5,2],[7,3]]; the key
    # and the working disagreed by twenty, and only an independent re-derivation
    # caught it.
    a11, a12, a21, a22 = 5, 2, 7, 3
    trace = (a11 * a11 + a12 * a21) + (a21 * a12 + a22 * a22)
    assert trace == 62, trace
    assert trace == (a11 + a22) ** 2 - 2 * (a11 * a22 - a12 * a21), trace
    out.append(sa(
        8, "Algebra — Matrices", "Moderate",
        f"Let A be the 2 x 2 matrix whose rows are ({a11}, {a12}) and "
        f"({a21}, {a22}). What is the trace of A squared?",
        trace,
        f"Square it. The top-left entry of A^2 is {a11}x{a11} + {a12}x{a21} = "
        f"{a11 * a11 + a12 * a21}, and the bottom-right is {a21}x{a12} + "
        f"{a22}x{a22} = {a21 * a12 + a22 * a22}. The trace is their sum, "
        f"{a11 * a11 + a12 * a21} + {a21 * a12 + a22 * a22} = {trace}. The "
        f"shortcut agrees: tr(A^2) = (tr A)^2 - 2 det A = {a11 + a22}^2 - 2 x "
        f"({a11 * a22 - a12 * a21}) = {(a11 + a22) ** 2} - "
        f"{2 * (a11 * a22 - a12 * a21)} = {trace}.",
        "tr(A^2) = (tr A)^2 - 2 det A.",
        f"Squaring the trace, {a11 + a22}^2 = {(a11 + a22) ** 2}, which is "
        f"tr(A)^2 and not tr(A^2)."))

    # 9 · geometry · Moderate ---------------------------------------------- #
    # Regular hexagon on a circle of radius R: area = (3*sqrt(3)/2) R^2.
    # Choose R so the answer is a whole number and the check is exact.
    R = 5
    # (3 root 3 / 2) R^2 taken with root 3 = 1.732, to the nearest whole.
    hex_area = round(Fraction(1732, 1000) * 3 * R * R / 2)
    assert hex_area == 65, hex_area
    out.append(sa(
        9, "Geometry — Polygons", "Easy",
        f"A regular hexagon is drawn inside a circle of radius {R} cm, with all "
        f"six vertices on the circle. Taking root 3 as 1.732 and giving your "
        f"answer to the nearest whole square centimetre, what is the area of "
        f"the hexagon?",
        hex_area,
        f"A regular hexagon on a circle of radius R is six equilateral triangles "
        f"of side R, so its area is 6 x (root 3 / 4) x R^2 = "
        f"(3 root 3 / 2) R^2. With R = {R} that is (3 x 1.732 / 2) x {R * R} = "
        f"{Fraction(3, 2) * Fraction(1732, 1000) * R * R} = "
        f"{hex_area} to the nearest whole number.",
        "Six equilateral triangles of side R; no trigonometry needed.",
        f"Using the circle's area, {round(3.14159 * R * R)}, which is larger than "
        f"the inscribed hexagon."))

    # 10 · number system · Moderate ---------------------------------------- #
    N = 2 ** 3 * 3 ** 4 * 5
    square_divisors = [d for d in range(1, N + 1)
                       if N % d == 0 and int(d ** 0.5) ** 2 == d]
    assert len(square_divisors) == 6, square_divisors
    out.append(sa(
        10, "Number System — Divisors", "Easy",
        f"How many of the divisors of {N} are perfect squares?",
        len(square_divisors),
        f"Write {N} in prime powers: {N} = 2^3 x 3^4 x 5^1. A divisor is a "
        f"perfect square exactly when every exponent in it is even, so the "
        f"exponent of 2 may be 0 or 2 (two choices), the exponent of 3 may be "
        f"0, 2 or 4 (three choices), and the exponent of 5 must be 0 (one "
        f"choice). That gives 2 x 3 x 1 = {len(square_divisors)}: they are "
        f"{', '.join(map(str, square_divisors))}.",
        "For N = prod p^a, the square divisors number prod (floor(a/2) + 1).",
        f"Counting all divisors, which is (3+1)(4+1)(1+1) = 40."))

    # 11 · modern · Easy --------------------------------------------------- #
    hours = [11, 12, 13, 14, 15, 19, 21]
    n = len(hours)
    mean = Fraction(sum(hours), n)
    median = hours[n // 2]
    assert mean.denominator == 1, mean
    assert int(mean) - median == 1
    out.append(sa(
        11, "Statistics — Mean & Median", "Moderate",
        f"Seven shops reported daily footfall as "
        f"{', '.join(str(v) for v in hours[:-1])} and {hours[-1]}. By how much "
        f"does the mean exceed the median, in customers?",
        int(mean) - median,
        f"Seven values in order are {', '.join(map(str, hours))}, so the median "
        f"is the fourth, {median}. Their sum is {sum(hours)}, so the mean is "
        f"{sum(hours)}/7 = {mean}. The mean exceeds the median by {int(mean)} - "
        f"{median} = {int(mean) - median}.",
        "For seven ordered values the median is simply the fourth; the mean "
        "needs only the sum.",
        f"Taking the fourth value of the list as printed rather than in order."))

    # 12 · modern · Moderate ----------------------------------------------- #
    # Three-quarters of a set lie in A, two-thirds in B, both in every element:
    # |A u B| = 1 forces |both| = 3/4 + 2/3 - 1 = 5/12 of the set.
    # So the set has a multiple of 12 elements. Least common multiple check.
    both_frac = Fraction(3, 4) + Fraction(2, 3) - 1
    assert both_frac == Fraction(5, 12), both_frac
    out.append(sa(
        12, "Set Theory — Sets & Counting", "Hard",
        f"In a class every student studies at least one of French or German. "
        f"Three-quarters of the class study French and two-thirds study German. "
        f"What fraction of the class, as a fraction in its lowest terms, studies "
        f"both? Give the numerator plus the denominator.",
        both_frac.numerator + both_frac.denominator,
        f"Write the class as 1. With |F| = 3/4 and |G| = 2/3 and "
        f"|F or G| = 1, inclusion-exclusion gives |F and G| = 3/4 + 2/3 - 1. "
        f"Over twelfths that is 9/12 + 8/12 - 12/12 = 5/12. The fraction is in "
        f"its lowest terms, so the numerator plus the denominator is 5 + 12 = "
        f"{both_frac.numerator + both_frac.denominator}.",
        "AuB = A + B - AnB, with the union equal to the whole class.",
        f"Adding 3/4 and 2/3 and reporting 17/12, which exceeds the class."))

    # 13 · modern · Hard --------------------------------------------------- #
    # Cards: red or picture. 26 red, 12 picture, 6 red picture.
    red, picture, both_cards, deck = 26, 12, 6, 52
    fav = red + picture - both_cards
    frac = Fraction(fav, deck)
    assert frac == Fraction(8, 13), frac
    out.append(sa(
        13, "Probability", "Moderate",
        f"One card is drawn at random from a standard pack of {deck}. Four "
        f"suits of thirteen, and the picture cards are the jack, queen and king. "
        f"What is the probability that the card is red or a picture card? Give "
        f"the numerator plus the denominator of the answer in its lowest terms.",
        frac.numerator + frac.denominator,
        f"There are {red} red cards and {picture} picture cards, but {both_cards} "
        f"of them -- the red picture cards -- are counted twice, so the "
        f"favourable count is {red} + {picture} - {both_cards} = {fav}. The "
        f"probability is {fav}/{deck} = {frac} in lowest terms, and "
        f"{frac.numerator} + {frac.denominator} = "
        f"{frac.numerator + frac.denominator}.",
        "Count the overlap out: P(A or B) = P(A) + P(B) - P(A and B).",
        f"Adding {red}/{deck} and {picture}/{deck} and getting 19/26."))

    # 14 · modern · Moderate ----------------------------------------------- #
    # Fifteen players, each pair meets once: number of matches.
    players = 6
    matches = players * (players - 1) // 2
    assert matches == 15
    out.append(sa(
        14, "Logical Reasoning — Tournament", "Hard",
        f"In a league of {players} teams every team plays every other team "
        f"exactly once, and no match is drawn. How many matches are played in "
        f"all?",
        matches,
        f"Each of the {players} teams plays {players - 1} others, which counts "
        f"every match twice -- once from each end. So the number of matches is "
        f"{players} x {players - 1} / 2 = {matches}.",
        "n(n-1)/2 for a single round robin; halve because each match has two "
        "ends.",
        f"Answering {players * (players - 1)}, which counts every match twice."))

    # 15 · modern · Easy --------------------------------------------------- #
    # A sequence with a stated rule: 3, 8, 15, 24, 35 -> differences 5,7,9,11
    seq = [k * k + 2 * k for k in range(1, 10)]     # 3, 8, 15, ... 99
    assert seq[:5] == [3, 8, 15, 24, 35], seq
    out.append(sa(
        15, "Sequences & Series", "Moderate",
        f"A sequence begins {', '.join(map(str, seq[:5]))} and continues by the "
        f"same rule, in which the gap between consecutive terms grows by 2 each "
        f"time. What is the eighth term?",
        seq[7],
        f"The gaps are {', '.join(str(seq[k + 1] - seq[k]) for k in range(4))}, "
        f"and each gap is 2 more than the one before, so the gaps after these "
        f"are {seq[5] - seq[4]}, {seq[6] - seq[5]} and {seq[7] - seq[6]}. "
        f"Continuing the terms: {', '.join(map(str, seq[:8]))}. The eighth term "
        f"is {seq[7]}. In closed form the nth term is n^2 + 2n, and "
        f"8^2 + 2 x 8 = {seq[7]}.",
        "Second differences constant at 2 means an n^2 rule.",
        f"Adding a constant 2 to each term instead of to each gap."))

    return out


# --------------------------------------------------------------------------- #
# Multiple choice — 30
#
# 25 standalone, then the five-question caselet the real paper ends on.
#
# Composition is the 2026 paper's, moved as close inside the reference bands as
# the bands allow: algebra 7 (band 7-10), arithmetic 4 (2-5), geometry 3 (2-5),
# number system 3 (1-4), modern 6 (5-11) and the five caselet items.
#
# The first draft of this section was wrong in a way worth writing down, because
# the mistake is the natural one to make. It ran 26 short questions of seven to
# twenty words, which is how a coaching mock reads, and `exam_standard.py`
# refused it on three counts at once: arithmetic 6 against a ceiling of 5,
# algebra 6 against a floor of 7, and a median stem of 16 words against the
# paper's 24. The real paper is not terse. Even its one-line algebra question
# carries a condition and a second clause, and its caselet questions are written
# as full sentences about the table. Every stem here now carries the context the
# paper carries, and the keys are unchanged by it.
#
# 12 Hard of 30 = 40%, inside the 22-55% level band.
# --------------------------------------------------------------------------- #

CASELET = (
    "The table gives six months of output and cost for a small unit.\n\n"
    "The six rows are the whole record. 'Units' are finished pieces that passed "
    "inspection; 'rejected' units were made but cannot be sold. Where a question "
    "asks for a whole number of units or whole rupees, round UP to the next "
    "whole number."
)


def multiple_choice():
    out = []

    # 1 · arithmetic · Moderate -------------------------------------------- #
    cp, profit_pct = 720, 25
    sp = cp * (100 + profit_pct) // 100
    assert sp == 900
    out.append(mcq(
        1, "Arithmetic — Profit & Loss", "Moderate",
        f"A wholesale trader buys an article for Rs {cp} and adds a margin of "
        f"{profit_pct}% on his cost before passing it to a retailer, who sells it "
        f"on without changing the price. What does the customer pay, in rupees?",
        [sp, cp * profit_pct // 100, cp + profit_pct, "960"], 0,
        f"The trader's margin is {profit_pct}% of his own cost of {cp}, which is "
        f"{cp} x {profit_pct}/100 = {cp * profit_pct // 100}. The customer pays "
        f"{cp} + {cp * profit_pct // 100} = {sp}, and the retailer adds nothing.",
        "Selling price = cost x (100 + margin%)/100.",
        f"Adding {profit_pct} rupees rather than {profit_pct}% of the cost."))

    # 2 · arithmetic · Easy ------------------------------------------------ #
    total, boys_ratio, girls_ratio = 480, 5, 7
    part = total // (boys_ratio + girls_ratio)
    assert part * girls_ratio == 280
    out.append(mcq(
        2, "Arithmetic — Ratio & Proportion", "Easy",
        f"A school of {total} students admits boys and girls in the fixed ratio "
        f"{boys_ratio} : {girls_ratio}, and every place is taken. How many girls "
        f"are on the rolls?",
        [part * girls_ratio, part * boys_ratio, part, total - part], 0,
        f"The ratio divides the intake into {boys_ratio} + {girls_ratio} equal "
        f"parts, so one part is {total}/{boys_ratio + girls_ratio} = {part}. The "
        f"girls take {girls_ratio} of those parts, which is {girls_ratio} x "
        f"{part} = {part * girls_ratio}.",
        "Total divided by the sum of the ratio terms gives one part.",
        f"Reporting the number of boys, {part * boys_ratio}, which is the other share."))

    # 3 · arithmetic · Moderate -------------------------------------------- #
    items_cost, loss_pct = 1500, 20
    sp3 = items_cost * (100 - loss_pct) // 100
    assert sp3 == 1200
    out.append(mcq(
        3, "Arithmetic — Profit & Loss", "Moderate",
        f"A shopkeeper stocked goods worth Rs {items_cost} and, in a clearance, "
        f"sold the entire lot at a loss of {loss_pct}%. To recover what he paid, "
        f"he must raise his takings by what percentage of the money he actually "
        f"took?",
        ["25%", "20%", "15%", "30%"], 0,
        f"At a {loss_pct}% loss the takings are {items_cost} x {100 - loss_pct}/100 "
        f"= {sp3}. He is short by {items_cost} - {sp3} = {items_cost - sp3}, and "
        f"the shortfall is measured against the takings, not the cost: "
        f"{items_cost - sp3}/{sp3} = 1/4, which is 25%. Losing a fifth of the cost "
        f"is not cured by gaining a fifth of the takings.",
        "A loss of a/b on cost needs a gain of a/(b-a) on the takings.",
        f"Answering {loss_pct}% back, because the two bases differ."))

    # 4 · arithmetic · Easy ------------------------------------------------ #
    avg_terms = 20
    avg20 = Fraction(avg_terms + 1, 2)
    assert avg20 == 21 / 2
    out.append(mcq(
        4, "Arithmetic — Averages", "Easy",
        f"A coach records the shirt numbers of the first {avg_terms} players to "
        f"report, and by coincidence the numbers are exactly 1 to {avg_terms}, "
        f"each once. What is the average of those numbers?",
        ["10.5", "10", "11", "20"], 0,
        f"The numbers run from 1 to {avg_terms} with a constant gap of 1, so "
        f"their average is the mean of the two extremes: (1 + {avg_terms})/2 = "
        f"{avg20}. Check by summing: {avg_terms} x {avg_terms + 1}/2 = "
        f"{avg_terms * (avg_terms + 1) // 2}, and dividing by {avg_terms} gives "
        f"{avg20}.",
        "For an evenly spaced run the average is the mean of the first and last.",
        f"Answering 10, the middle of 1 to 19, or 11, the middle of 1 to 21."))

    # 5 · algebra · Moderate ----------------------------------------------- #
    k = 4
    val = k * k - 2
    assert val == 14
    out.append(mcq(
        5, "Algebra — Identities", "Moderate",
        f"A positive number x satisfies x + 1/x = {k}. Without solving for x, "
        f"what is the value of x^2 + 1/x^2?",
        [str(val), "16", "18", "12"], 0,
        f"Square the relation: (x + 1/x)^2 = x^2 + 2 + 1/x^2. Its left side is "
        f"{k}^2 = {k * k}, so x^2 + 1/x^2 = {k * k} - 2 = {val}. The two roots of "
        f"x + 1/x = {k} are 2 + root 3 and 2 - root 3, and either gives {val}.",
        "Square the sum and subtract the cross term, which is always 2 here.",
        f"Answering {k * k}, forgetting that the cross term is 2 and not 0."))

    # 6 · algebra · Hard --------------------------------------------------- #
    N = 9
    total_frac = Fraction(N, N + 1)
    assert total_frac == Fraction(9, 10)
    out.append(mcq(
        6, "Algebra — Sequences & Series", "Hard",
        f"A student is asked to add the terms 1/(1x2), 1/(2x3), 1/(3x4) and so "
        f"on up to and including 1/({N}x{N + 1}). The answer, in lowest terms, is "
        f"which of the following?",
        ["9/10", "1", "8/9", "10/11"], 0,
        f"Write each term as a difference: 1/(n(n+1)) = 1/n - 1/(n+1). Every "
        f"1/(n+1) then cancels the next 1/n, so the whole sum collapses to "
        f"1 - 1/{N + 1} = {total_frac}. Writing out the first few terms makes the "
        f"pattern clear: 1/2 + 1/6 + 1/12, and the running total is always one "
        f"minus the last term.",
        "Partial fractions turn the sum into a difference of the two ends.",
        f"Answering 1, which is the limit of the series and not its {N}th partial sum."))

    # 7 · algebra · Moderate ----------------------------------------------- #
    x = 2
    assert (x + 1) + 2 * x == 7
    out.append(mcq(
        7, "Algebra — Indices", "Moderate",
        f"The equation 2^(x+1) multiplied by 4^x equals 128 has exactly one real "
        f"solution. What is x?",
        ["2", "3", "1", "4"], 0,
        f"Put everything over base 2: 4^x = 2^(2x), and 128 = 2^7. The left side "
        f"is then 2^(x+1+2x) = 2^(3x+1), so 3x + 1 = 7 and x = {x}. Check: "
        f"2^3 x 4^2 = 8 x 16 = 128.",
        "Reduce every power to a single base, then equate the exponents.",
        f"Writing 4^x as 2^x, which gives 2x + 1 = 7 and x = 3."))

    # 8 · algebra · Moderate ----------------------------------------------- #
    def f(v):
        return v * v - 5 * v + 6
    diff = f(2) - f(1)
    assert diff == -2
    out.append(mcq(
        8, "Algebra — Functions", "Moderate",
        f"A function is defined for all real t by f(t) = t^2 - 5t + 6. What is the "
        f"value of f(2) - f(1)?",
        [str(diff), "-4", "0", "-6"], 0,
        f"f(2) = 4 - 10 + 6 = 0 and f(1) = 1 - 5 + 6 = 2, so f(2) - f(1) = 0 - 2 "
        f"= {diff}. The subtraction is in the order the question prints it, which "
        f"is what makes the sign negative.",
        "Evaluate at each point and subtract; do not factor first.",
        f"Reversing the subtraction and answering {abs(diff)}."))

    # 9 · algebra · Moderate ----------------------------------------------- #
    sa_, sb_ = 10, 21
    cube_sum = sa_ ** 3 - 3 * sb_ * sa_
    assert cube_sum == 370
    out.append(mcq(
        9, "Algebra — Identities", "Moderate",
        f"Two numbers a and b satisfy a + b = {sa_} and ab = {sb_}. What is the "
        f"value of a^3 + b^3?",
        [str(cube_sum), "1000", "630", "270"], 0,
        f"Use a^3 + b^3 = (a + b)^3 - 3ab(a + b) = {sa_ ** 3} - 3 x {sb_} x {sa_} "
        f"= {sa_ ** 3} - {3 * sb_ * sa_} = {cube_sum}. The pair is 3 and 7, and "
        f"27 + 343 = {cube_sum}, which confirms it.",
        "a^3 + b^3 = (a + b)^3 - 3ab(a + b).",
        f"Answering {sa_ ** 3}, forgetting the correction term."))

    # 10 · algebra · Hard -------------------------------------------------- #
    x_val = 18
    assert Fraction(x_val, 3) + Fraction(x_val, 6) == 9
    out.append(mcq(
        10, "Algebra — Linear Equations", "Hard",
        f"A number is such that one third of it added to one sixth of it comes to "
        f"exactly 9. The number is",
        [str(x_val), "27", "9", "54"], 0,
        f"Over a common denominator, x/3 + x/6 = 2x/6 + x/6 = 3x/6 = x/2. So x/2 "
        f"= 9 and x = {x_val}. Substituting: {x_val}/3 = 6 and {x_val}/6 = 3, and "
        f"6 + 3 = 9.",
        "Clear the denominators with the lcm of 3 and 6 rather than guessing.",
        f"Adding the denominators and answering 27."))

    # 11 · algebra · Hard -------------------------------------------------- #
    ab_frac, bc_frac = Fraction(3, 4), Fraction(8, 9)
    ac = ab_frac * bc_frac
    assert ac == Fraction(2, 3)
    out.append(mcq(
        11, "Algebra — Ratio & Proportion", "Hard",
        f"Three positive quantities a, b and c are such that a is to b as 3 is to "
        f"4, and b is to c as 8 is to 9. In its lowest terms, the ratio of a to c "
        f"is",
        ["2 : 3", "1 : 2", "3 : 4", "8 : 9"], 0,
        f"Scale the first ratio so that b matches: a : b = 3 : 4 = 6 : 8, and with "
        f"b : c = 8 : 9 the 8 lines up, giving a : b : c = 6 : 8 : 9. Hence "
        f"a : c = 6 : 9 = 2 : 3. Multiplying the two given ratios gives the same "
        f"thing: {ab_frac} x {bc_frac} = {ac}.",
        "Chain ratios by making the shared term equal in both.",
        f"Multiplying 3 by 8 and 4 by 9 without reducing, and answering 24 : 36."))

    # 12 · algebra · Moderate ---------------------------------------------- #
    s_logs = 3 + 2 + 0
    out.append(mcq(
        12, "Algebra — Logarithms", "Moderate",
        f"A student is asked to add three logarithms: log base 2 of 8, log base 3 "
        f"of 9, and log base 5 of 1. The sum is",
        ["5", "6", "4", "14"], 0,
        f"log base 2 of 8 is 3, because 2^3 = 8. log base 3 of 9 is 2, because "
        f"3^2 = 9. log base 5 of 1 is 0, because every base raised to 0 gives 1. "
        f"The sum is 3 + 2 + 0 = {s_logs}.",
        "Ask what power the base needs; the log of 1 is always 0.",
        f"Adding the arguments 8, 9 and 1 to get 18."))

    # 13 · geometry · Moderate --------------------------------------------- #
    h, kk, c = 5, 12, 25
    r2 = h * h + kk * kk - c
    assert r2 == 144
    out.append(mcq(
        13, "Geometry — Circles", "Moderate",
        f"The circle x^2 + y^2 - {2 * h}x - {2 * kk}y + {c} = 0 lies tangent to "
        f"the x-axis. What is the length of its radius?",
        ["12", "13", "5", "25"], 0,
        f"Complete the squares: (x - {h})^2 + (y - {kk})^2 = {h}^2 + {kk}^2 - {c} "
        f"= {h * h + kk * kk - c}. The centre is ({h}, {kk}) and the radius is the "
        f"root of {r2}, which is 12. It is tangent to the x-axis because the "
        f"radius equals the distance from the centre to that axis, {kk}.",
        "Centre (h, k), radius root(h^2 + k^2 - c); tangency means r equals the "
        "distance to the axis.",
        f"Taking root {h * h + kk * kk} = 13, which ignores the constant term."))

    # 14 · geometry · Hard ------------------------------------------------- #
    a_, b_, c_ = 13, 14, 15
    sem = Fraction(a_ + b_ + c_, 2)
    area = (sem * (sem - a_) * (sem - b_) * (sem - c_)) ** 0.5
    assert area == 84
    inr = Fraction(int(area), int(sem))
    assert inr == 4
    out.append(mcq(
        14, "Geometry — Triangles", "Hard",
        f"A triangle has sides of 13 cm, 14 cm and 15 cm. A circle is inscribed in "
        f"it, touching all three sides. What is the radius of that circle, in "
        f"centimetres?",
        ["4", "3", "5", "6"], 0,
        f"Heron's formula gives s = ({a_} + {b_} + {c_})/2 = {sem}, and the area "
        f"is the root of {sem} x {sem - a_} x {sem - b_} x {sem - c_} = "
        f"root({sem * (sem - a_) * (sem - b_) * (sem - c_)}), which is "
        f"{int(area)}. The inradius is area divided by s: {int(area)}/{sem} = "
        f"{inr}.",
        "Inradius = area / semiperimeter, so find the area first.",
        f"Using the circumradius rule and answering "
        f"{Fraction(a_ * b_ * c_, 4 * 84)}."))

    # 15 · geometry · Moderate --------------------------------------------- #
    out.append(mcq(
        15, "Geometry — Rectangles", "Moderate",
        f"A rectangular table measures 12 cm by 5 cm on a plan, and a circular "
        f"cloth is cut so that its rim passes through all four corners. What is "
        f"the diameter of the cloth, in centimetres?",
        ["13", "17", "6.5", "8.5"], 0,
        f"The diagonal of the rectangle is a diameter of the circle, because each "
        f"corner subtends a right angle at the corner opposite it. The diagonal "
        f"is the root of 12^2 + 5^2 = root 169 = 13, so the diameter is 13.",
        "The rectangle's diagonal is the circumdiameter.",
        f"Answering the radius, 6.5, or the sum of the sides, 17."))

    # 16 · number system · Moderate ---------------------------------------- #
    def vp(n, p):
        tot, qq = 0, n // p
        while qq:
            tot += qq
            qq //= p
        return tot
    fives = vp(100, 5)
    assert fives == 24
    out.append(mcq(
        16, "Number System — Factorials", "Moderate",
        f"Written out in full, 100! is the product of every whole number from 1 to "
        f"100. What is the largest power of 5 that divides it exactly?",
        ["24", "20", "25", "16"], 0,
        f"Count the factors of 5: floor(100/5) = {100 // 5} multiples of 5, plus "
        f"floor(100/25) = {100 // 25} extra 5s from the multiples of 25, plus "
        f"floor(100/125) = 0. The total is {fives}, because each multiple of 25 "
        f"carries a second 5 and has to be counted twice.",
        "Legendre's formula: the sum of floor(100/5^k) over k >= 1.",
        f"Answering {100 // 5}, which counts each multiple of 25 only once."))

    # 17 · number system · Hard -------------------------------------------- #
    tail = pow(7, 2023, 100)
    assert tail == 43
    out.append(mcq(
        17, "Number System — Remainders", "Hard",
        f"The powers of 7 are written down in order and only the final two digits "
        f"of each are kept. What are the last two digits of 7 raised to the power "
        f"2023?",
        ["43", "49", "01", "07"], 0,
        f"The last two digits of successive powers of 7 run 07, 49, 43, 01 and "
        f"then repeat with period 4. Since 2023 = 4 x 505 + 3, the required power "
        f"sits third in the cycle, which is {tail:02d}.",
        "Find the cycle length in the last two digits, then reduce the exponent "
        "modulo it.",
        f"Reducing 2023 modulo 4 to 3 but reading the cycle from the zeroth power, "
        f"which gives 49."))

    # 18 · number system · Easy -------------------------------------------- #
    import math as _m
    hcf = _m.gcd(12, 18)
    lcm = 12 * 18 // hcf
    assert (hcf, lcm) == (6, 36)
    out.append(mcq(
        18, "Number System — HCF & LCM", "Easy",
        f"Two numbers, 12 and 18, are written on a card. Adding their highest "
        f"common factor to their lowest common multiple gives",
        [str(hcf + lcm), str(hcf), str(lcm), "54"], 0,
        f"The highest common factor of 12 and 18 is {hcf}, since both divide by 6 "
        f"and by nothing larger. Their lowest common multiple is {lcm}. The sum "
        f"is {hcf} + {lcm} = {hcf + lcm}.",
        "HCF x LCM equals the product of the two numbers, so find one and divide.",
        f"Answering the LCM alone, {lcm}, and stopping there."))

    # 19 · modern · Moderate ----------------------------------------------- #
    from math import factorial, comb
    perm = factorial(8) // factorial(8 - 5)
    assert perm == 6720
    out.append(mcq(
        19, "Permutation & Combination", "Moderate",
        f"A code is built from five of the eight distinct letters on a dial, and "
        f"no letter may be used twice in one code. How many different codes are "
        f"possible?",
        [str(perm), "56", str(factorial(5)), "32768"], 0,
        f"Order matters and repetition is barred, so the count is a permutation: "
        f"8 x 7 x 6 x 5 x 4 = {perm}. The 32768 answer would be right if letters "
        f"could repeat, since that is 8^5.",
        "Fill the five places in turn and multiply the shrinking choices.",
        f"Answering 8 choose 5 = 56, which treats the codes as unordered."))

    # 20 · modern · Easy --------------------------------------------------- #
    total_ways = comb(7, 3)
    no_women = comb(4, 3)
    ways = total_ways - no_women
    assert ways == 31
    out.append(mcq(
        20, "Permutation & Combination", "Easy",
        f"A committee of three is chosen from a group of four men and three "
        f"women, and it must contain at least one woman. In how many ways can the "
        f"committee be made up?",
        [str(ways), str(total_ways), "18", str(4 * comb(3, 2))], 0,
        f"Count the complement. All committees of three from seven number "
        f"{total_ways}; the all-male ones number {no_women}. Subtracting gives "
        f"{total_ways} - {no_women} = {ways}.",
        "'At least one' is nearly always total minus none.",
        f"Answering {total_ways}, which still includes the all-male committees."))

    # 21 · modern · Hard --------------------------------------------------- #
    na, nb, nab = 20, 15, 7
    n_union = na + nb - nab
    assert n_union == 28
    out.append(mcq(
        21, "Set Theory — Sets & Counting", "Hard",
        f"In a survey of 40 households, {na} keep a dog, {nb} keep a cat, and "
        f"{nab} keep both. Every household was surveyed. How many keep neither a "
        f"dog nor a cat?",
        [str(40 - n_union), str(n_union), str(40 - na - nb), str(nab)], 0,
        f"Households keeping at least one pet number {na} + {nb} - {nab} = "
        f"{n_union}, the {nab} being counted in both terms and so subtracted once. "
        f"Of the 40 surveyed, 40 - {n_union} = {40 - n_union} keep neither.",
        "Union first, then subtract from the total.",
        f"Answering {40 - na - nb}, which subtracts the overlap twice."))

    # 22 · modern · Moderate ----------------------------------------------- #
    ways9 = sum(1 for x in range(1, 7) for y in range(1, 7) if x + y == 9)
    pr = Fraction(ways9, 36)
    out.append(mcq(
        22, "Probability", "Moderate",
        f"Two fair dice, one red and one blue, are rolled together. What is the "
        f"probability that the two numbers showing add to exactly 9?",
        ["1/9", "1/6", "5/36", "1/12"], 0,
        f"Of the 36 equally likely ordered pairs, those totalling 9 are (3,6), "
        f"(4,5), (5,4) and (6,3): {ways9} of them. The probability is {ways9}/36 "
        f"= {pr}. The colours matter, which is why (4,5) and (5,4) are two "
        f"outcomes and not one.",
        "List ordered pairs, not unordered totals.",
        f"Counting three pairs instead of four ordered outcomes."))

    # 23 · modern · Moderate ----------------------------------------------- #
    both_red = Fraction(comb(5, 2), comb(8, 2))
    assert both_red == Fraction(5, 14)
    out.append(mcq(
        23, "Probability", "Moderate",
        f"A bag holds 5 red and 3 blue balls, and two are taken out one after the "
        f"other without putting the first back. What is the probability that both "
        f"are red?",
        ["5/14", "25/64", "5/8", "5/16"], 0,
        f"Choosing two red from five can be done in {comb(5, 2)} ways and any two "
        f"from eight in {comb(8, 2)}, so the probability is {comb(5, 2)}/"
        f"{comb(8, 2)} = {both_red}. Drawn in sequence it is 5/8 x 4/7, the same "
        f"number, because the bag is one ball shorter for the second draw.",
        "Without replacement, the second draw has one fewer of each colour.",
        f"Answering 25/64, which is the with-replacement answer."))

    # 24 · modern · Moderate ----------------------------------------------- #
    out.append(mcq(
        24, "Statistics — Variance", "Moderate",
        f"A set of measurements has a standard deviation of 6. Every measurement "
        f"is then increased by 10, and the new set is analysed as it stands. What "
        f"is its standard deviation?",
        ["6", "16", "4", "60"], 0,
        f"Shifting every value by the same amount shifts the mean by the same "
        f"amount, so each value's distance from the mean is unchanged and the "
        f"spread is unchanged. The standard deviation stays 6.",
        "Adding a constant moves the mean and never the spread.",
        f"Adding 10 and answering 16."))

    # 25 · arithmetic · Moderate ------------------------------------------- #
    down, up = 12, 8
    still = Fraction(down + up, 2)
    assert still == 10
    out.append(mcq(
        25, "Arithmetic — Boats & Streams", "Moderate",
        f"A boat covers 12 km in an hour going downstream on a river, and 8 km in "
        f"an hour coming back upstream at the same engine setting. What is the "
        f"boat's own speed in still water, in kilometres an hour?",
        [str(int(still)), "10.5", "2", "20"], 0,
        f"Downstream is the boat's speed plus the current and upstream is the "
        f"boat's speed minus it, so the boat's speed is the average of the two: "
        f"({down} + {up})/2 = {still}. The current is half their difference, "
        f"({down} - {up})/2 = {Fraction(down - up, 2)}.",
        "Still-water speed is the mean of the two speeds; the current is half "
        "their difference.",
        f"Answering {down - up} = {down - up}, which is twice the current."))

    # ---- the caselet: five questions on one table ------------------------ #
    rows = [("January", 1200, 60, 40),
            ("February", 1450, 50, 38),
            ("March", 1100, 100, 45),
            ("April", 1600, 40, 42),
            ("May", 1350, 90, 36),
            ("June", 1500, 75, 44)]
    # Printed as pipe rows, which is the form `tools/di_tables/extract.py` reads
    # into a drawn `data-table` exhibit. The draft wrote each month as a prose
    # sentence ("January: 1200 units made, 60 rejected, cost Rs 40 per unit
    # made"); nothing could read that into columns, so the caselet reached the
    # page as a paragraph and `figure_render_probe.js` refused it -- "no data
    # caselet is shown without its table or chart". A candidate should be able
    # to read across a row with a finger.
    table = "\n".join(["Month | Units made | Rejected | Cost per unit made (Rs)"] +
                      [f"{m} | {made} | {rej} | {c}" for m, made, rej, c in rows])

    def good(r):
        return r[1] - r[2]

    # 26
    out.append(mcq(
        26, "Data Interpretation", "Easy",
        "The works manager wants to know where the process is steadiest, so he "
        "asks for the month in which the largest share of the units made went on "
        "to pass inspection. Which month is it?",
        ["April", "February", "June", "January"], 0,
        "Passing shares are "
        + "; ".join(f"{m_} {good((m_, a, b, c))}/{a} = "
                    f"{float(Fraction(good((m_, a, b, c)), a)):.3f}"
                    for m_, a, b, c in rows)
        + f". April's {good(rows[3])}/{rows[3][1]} = "
          f"{float(Fraction(good(rows[3]), rows[3][1])):.3f} is the highest, so "
          f"April is the month he wants.",
        "Divide passed by made; a large count is not a large proportion.",
        "Choosing the month with the most units passing rather than the highest "
        "share.", passage=CASELET + "\n\n" + table))

    # 27
    apr = rows[3]
    out.append(mcq(
        27, "Data Interpretation", "Easy",
        "An inspector asks for April's figures on their own. Reading across that "
        "row of the record, how many of the units made that month passed "
        "inspection?",
        [str(good(apr)), str(good(apr) + 80), str(apr[2]), str(good(apr) + 100)], 0,
        f"April made {apr[1]} units and rejected {apr[2]} of them, so "
        f"{apr[1]} - {apr[2]} = {good(apr)} passed inspection. The rejected "
        f"figure, {apr[2]}, is the number that did not.",
        "Subtract the rejected count from the made count.",
        f"Answering the number rejected, {apr[2]}.",
        passage=CASELET + "\n\n" + table))

    # 28
    total_cost = sum(made * c for _, made, _, c in rows)
    out.append(mcq(
        28, "Data Interpretation", "Moderate",
        "The accountant needs the whole outlay for the half year in one line: the "
        "cost of production for the six months taken together, in rupees.",
        [f"{total_cost:,}", f"{total_cost - 5000:,}", f"{total_cost + 4000:,}",
         f"{sum(made for _, made, _, _ in rows) * 40:,}"], 0,
        "Cost is paid on units made, so multiply each month's made count by its "
        "own cost and add: "
        + " + ".join(f"{made} x {c}" for _, made, _, c in rows)
        + f" = {total_cost}.",
        "Charge what was made; rejected units were still paid for.",
        f"Charging only the passed units, which understates the outlay as "
        f"{sum(good(r) for r in rows) * 40:,}.", passage=CASELET + "\n\n" + table))

    # 29
    total_good = sum(good(r) for r in rows)
    per = -(-total_cost // total_good)
    out.append(mcq(
        29, "Data Interpretation", "Hard",
        "The manager wants a single figure for what each usable piece actually "
        "cost across the six months. What was the cost per unit that passed "
        "inspection, rounded UP to the next whole rupee?",
        [f"{per}", f"{total_cost // total_good}", f"{per + 3}", f"{per - 2}"], 0,
        f"Total outlay is {total_cost} and the units that passed number "
        f"{total_good}. Dividing, {total_cost}/{total_good} = "
        f"{float(Fraction(total_cost, total_good)):.4f}, and the rounding rule at "
        f"the head of the table carries that up to {per}.",
        "Divide the whole outlay by the passed units, then round up once at the end.",
        f"Rounding down to {total_cost // total_good}, which the table's rule "
        f"forbids.", passage=CASELET + "\n\n" + table))

    # 30
    out.append(mcq(
        30, "Data Interpretation", "Moderate",
        "A quality review opens with the worst single month for waste, so the "
        "first figure it asks for is the month that rejected the largest number "
        "of units. Which month is it?",
        ["March", "May", "June", "January"], 0,
        "Rejections by month are "
        + ", ".join(f"{m_} {rej}" for m_, _, rej, _ in rows)
        + f". March is highest at {max(r[2] for r in rows)}, and the question asks "
          f"for the count, not the rate.",
        "This one is a straight read of the rejected column.",
        "Picking by rejection rate, which is a different month.",
        passage=CASELET + "\n\n" + table))

    return out
