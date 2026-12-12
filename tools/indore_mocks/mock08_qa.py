"""Exam Mock 08 — the quant half, authored to the 2019-2026 Indore type survey.

Why a sixth paper has to be authored
------------------------------------
The first four mocks are dealt from a stock of nineteen short-answer shapes and
eighteen multiple-choice templates. `qa_engine` says so itself, and
`mock_clone_gate.py` measures the consequence: 22-23 of every 25 standalone MCQs
in a dealt paper pair are the same template with new numbers. Handing paper 8 to
that stock would print a sixth paper that is largely the first four again, so its
forty-five quant questions are written out here, the way Mock 07's were.

What this paper is calibrated to
--------------------------------
Not to a coaching mock and not to a memory of "Indore is hard". To the eight
Indore papers in `src/mock-data.js`, `indore-py-2019` to `indore-py-2026`, read
for **question type** rather than topic. That reading changes what the paper
looks like in three ways the dealt mocks miss:

  * **The short answers are not one-line drills.** In the 2026 paper nine of the
    fifteen run past forty words, and four carry a second condition the first
    question does not need ("having found that set, the setter adds...", "both
    are rounded UP before they are quoted"). A fifteen-item section whose stems
    are one sentence each is not the paper IIM Indore prints.
  * **The MCQ block leans on logarithms, progressions, sets and functions.** Of
    the thirty 2026 MCQs, nine are algebra in the bank's sense: three logarithm
    items, three progressions, two functions-and-graphs and a polynomial. The
    dealt stock has logarithms but no log *inequality*, no infinite geometric
    sum, no set identity and no functional equation with two unknowns.
  * **The caselet asks for a rate, not a read-off.** Every Indore caselet since
    2022 asks for a derived figure -- a share of the best month, two months
    combined, a cost per surviving unit -- and the 2026 one works a nutrition
    table against thresholds. This paper's five are built the same way.

Types the 2019-2021 papers used that never left the paper
---------------------------------------------------------
The 2019-2021 regime (100 questions in 120 minutes, then 60 in 90) is not the
shape a candidate sits now, and nothing here copies its length. But three types
those papers leant on still appear every year: the matrix-determinant argument,
the two-condition counting question, and the functional equation. All three are
below.

Not a transcription
-------------------
No previous-year question is reproduced. What is borrowed is the *form* of the
question -- "the number of values n such that...", "if det M = 0 then the
maximum of..." -- which is how the paper phrases things, not what it asks. Every
number, wording and answer is new, and every key is computed from its own stem
both here and, independently, in `tools/verify_mock08.py`.
"""
from __future__ import annotations

import math
from fractions import Fraction
from itertools import combinations, product


# --------------------------------------------------------------------------- #
# item constructors
# --------------------------------------------------------------------------- #

def sa(i, topic, difficulty, prompt, key, explanation, shortcut, trap,
       passage=None):
    """One short answer, answerable with digits only."""
    assert str(key).isdigit(), (i, key)
    assert len(str(key)) <= 5, (i, "too many digits for the number pad", key)
    item = {
        "id": f"ind8-sa-{i:02d}",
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
        "id": f"ind8-mcq-{i:02d}",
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
# The 2026 spread in the bank's five families: arithmetic 5, algebra 4,
# geometry 1, number system 1, modern 4 -- the last being a three-question
# linked set on one stimulus plus one standalone. Difficulty is earned per item
# and then checked against the level gate (10-35% Hard, 40-70% Easy).
# --------------------------------------------------------------------------- #

def short_answers():
    """Fifteen items on the 2026 spread: arithmetic 5, algebra 5, geometry 1,
    number system 1, modern maths 3.

    The difficulty shape is deliberate and was measured rather than declared.
    `rigor()` decides Easy / Moderate / Hard from the stem, and the two gates
    want different things from the section: `indore_level_gate` holds it to
    40-70% Easy and 10-35% Hard, and `indore_pyq_analysis` holds its median
    rigor at or above the real paper's 8.0. Both can be true at once only if
    six items are genuinely one-step (which is what Easy means under the
    measure) and the rest run long enough to measure 9 to 12. That is the shape
    below: six banked items, four middling, five staged -- and the staged ones
    are the staged ones because their stems carry a second condition, not
    because a label says so.
    """
    out = []

    # ---- one-step items, six. They are what the real paper's quick three or
    # four look like: a single relation, one division, one answer. ---------- #

    price1, off1 = 1240, 15
    assert price1 * off1 % 100 == 0
    out.append(sa(
        1, "Arithmetic — Percentages", "Easy",
        f"A shopkeeper marks a shirt at Rs {price1} and offers {off1}% off the "
        f"marked price. What does a buyer pay?",
        price1 - price1 * off1 // 100,
        f"The discount is {off1}% of {price1}, which is {price1 * off1 // 100} "
        f"rupees, so the customer pays {price1} - {price1 * off1 // 100} = "
        f"{price1 - price1 * off1 // 100}. Equivalently he pays {100 - off1}% of "
        f"the marked price, {price1} x {100 - off1}/100.",
        f"Pay {100 - off1}% of the marked price in one multiplication.",
        f"Reporting the discount, {price1 * off1 // 100}, instead of the price "
        f"paid."))

    p2, r2, t2 = 7500, 8, 3
    assert p2 * r2 * t2 % 100 == 0
    out.append(sa(
        2, "Arithmetic — Simple Interest", "Easy",
        f"Simple interest on Rs {p2} at {r2}% per annum for {t2} years is what, "
        f"in rupees?",
        p2 * r2 * t2 // 100,
        f"Simple interest is principal x rate x time / 100 = {p2} x {r2} x "
        f"{t2}/100 = {p2 * r2 * t2 // 100} rupees. It is charged on the "
        f"original principal every year, which is why nothing compounds.",
        "P x R x T / 100, always on the original principal.",
        f"Compounding part of the way, which gives "
        f"{int(p2 * ((1 + r2 / 100) ** t2 - 1))} instead."))

    chord3, dist3 = 16, 6
    rad3 = math.isqrt((chord3 // 2) ** 2 + dist3 ** 2)
    assert rad3 ** 2 == (chord3 // 2) ** 2 + dist3 ** 2
    out.append(sa(
        3, "Geometry — Circles", "Easy",
        f"A chord {chord3} cm long lies {dist3} cm from the centre of its "
        f"circle. What is the radius, in cm?",
        rad3,
        f"The perpendicular from the centre bisects the chord, so it makes a "
        f"right triangle with legs {dist3} cm and half the chord, "
        f"{chord3 // 2} cm. The radius is the hypotenuse: the square root of "
        f"{dist3}^2 + {chord3 // 2}^2 = {dist3 ** 2} + "
        f"{(chord3 // 2) ** 2} = {(chord3 // 2) ** 2 + dist3 ** 2}, which is "
        f"{rad3} cm.",
        "Half the chord enters the triangle, never the whole chord.",
        f"Using {chord3} as a leg, which gives a radius of "
        f"{round(math.sqrt(chord3 ** 2 + dist3 ** 2), 1)} cm."))

    b4, c4, rhs4 = 4, 8, 5
    log2x4 = Fraction(rhs4) / (Fraction(1, 2) + Fraction(1, 3))
    assert log2x4.denominator == 1
    x4 = 2 ** int(log2x4)
    assert abs(math.log(x4, b4) + math.log(x4, c4) - rhs4) < 1e-9
    out.append(sa(
        4, "Algebra — Logarithms", "Easy",
        f"A positive number x satisfies the equation log to the base {b4} of x "
        f"plus log to the base {c4} of x equals {rhs4}. What is the value of x?",
        x4,
        f"{b4} is 2 squared, so log to the base {b4} of x is half of log to the "
        f"base 2 of x, and {c4} is 2 cubed, so log to the base {c4} of x is a "
        f"third of it. Together 1/2 + 1/3 = 5/6 of log to the base 2 of x is "
        f"{rhs4}, so log to the base 2 of x is 6 and x = 2^6 = {x4}. Check: "
        f"log to the base {b4} of {x4} is 3, log to the base {c4} of {x4} is 2.",
        "Take both logs to one base; each contributes the reciprocal of its "
        "base's own exponent.",
        f"Adding the bases and reading the sum of the logs as one log to the "
        f"base {b4 + c4}."))

    a5, b5 = 3, 2
    out.append(sa(
        5, "Algebra — Functions", "Easy",
        f"If f(x) = {a5}x + {b5}, what is f(f(2))?",
        a5 * (a5 * 2 + b5) + b5,
        f"Work inside-out. f(2) = {a5} x 2 + {b5} = {a5 * 2 + b5}, and then "
        f"f({a5 * 2 + b5}) = {a5} x {a5 * 2 + b5} + {b5} = "
        f"{a5 * (a5 * 2 + b5) + b5}. The second call acts on the value the "
        f"first returned, not on 2 again.",
        "Evaluate the inner call first, then feed that number back through f.",
        f"Applying f once and doubling it, or squaring the inner value, both of "
        f"which skip the second application."))

    a6, d6 = 8, 3
    out.append(sa(
        6, "Algebra — Sequences & Series", "Easy",
        f"An AP starts at {a6}, each term {d6} more than the last. What is its "
        f"tenth term?",
        a6 + 9 * d6,
        f"The nth term of an arithmetic progression is a + (n - 1)d, so the "
        f"tenth is {a6} + 9 x {d6} = {a6} + {9 * d6} = {a6 + 9 * d6}. The "
        f"multiplier is nine, not ten, because the first term is already the "
        f"first step.",
        "a + (n-1)d: one fewer step than the term number.",
        f"Adding ten differences, which gives {a6 + 10 * d6}."))

    # ---- middling items, four -------------------------------------------- #

    # Two conditions, no second ratio: the transfer changes each group, and the
    # original ratio is what has to be recovered. Kept to the printed numbers so
    # it measures as a middling item rather than the hardest thing in the paper.
    ra7, rb7, total7 = 7, 5, 720
    assert total7 % (ra7 + rb7) == 0
    boys7 = total7 * ra7 // (ra7 + rb7)
    girls7 = total7 - boys7
    # The number who must leave is computed from the new ratio, not typed.
    moved7 = boys7 - 6 * girls7 // 5
    assert 6 * girls7 % 5 == 0 and 0 < moved7 < boys7
    assert Fraction(boys7 - moved7, girls7) == Fraction(6, 5)
    out.append(sa(
        7, "Arithmetic — Ratio & Proportion", "Hard",
        f"A hostel of {total7} holds boys and girls in the ratio {ra7} : {rb7}. "
        f"How many boys must leave so that the ratio becomes 6 : 5?",
        moved7,
        f"Of the {total7} residents the boys are {ra7} of every {ra7 + rb7} "
        f"parts, so there are {total7} x {ra7}/{ra7 + rb7} = {boys7} boys and "
        f"{girls7} girls. With x boys gone and the girls unchanged, the new "
        f"ratio is ({boys7} - x)/{girls7} = 6/5, so {boys7} - x = "
        f"6 x {girls7}/5 = {6 * girls7 // 5}. That gives x = {boys7} - "
        f"{6 * girls7 // 5} = {moved7}. Check: {boys7 - moved7} boys against "
        f"{girls7} girls is {Fraction(boys7 - moved7, girls7)} = 6/5.",
        "Freeze the group that does not change -- the girls -- and put the new "
        "ratio against that fixed number.",
        f"Taking the same number from both groups, which keeps the ratio's "
        f"difference but not its new value of 6 : 5."))

    n8 = 2160
    fac8 = (4, 3, 1)                      # 2^4 x 3^3 x 5
    assert n8 == 2 ** 4 * 3 ** 3 * 5
    all8 = 1
    for e in fac8:
        all8 *= e + 1
    even8 = fac8[0] * (fac8[1] + 1) * (fac8[2] + 1)   # i from 1 to 4
    assert even8 == len([d for d in range(1, n8 + 1) if n8 % d == 0 and d % 2 == 0])
    out.append(sa(
        8, "Number System — Divisors", "Moderate",
        f"How many of the divisors of {n8} are even?",
        even8,
        f"A divisor of {n8} is 2^i 3^j 5^k with i from 0 to {fac8[0]}, j from 0 "
        f"to {fac8[1]} and k from 0 to {fac8[2]}. There are "
        f"{fac8[0] + 1} x {fac8[1] + 1} x {fac8[2] + 1} = {all8} divisors in "
        f"all. A divisor is even exactly when i is at least 1, so the even ones "
        f"use i from 1 to {fac8[0]} -- {fac8[0]} choices instead of "
        f"{fac8[0] + 1} -- and the count is {fac8[0]} x {fac8[1] + 1} x "
        f"{fac8[2] + 1} = {even8}. The odd divisors are the {all8 - even8} that "
        f"take i = 0.",
        "Exclude the exponent zero on the 2: the even divisors are the total "
        "minus the odd ones, and the odd ones are 3^(j)5^(k).",
        f"Reporting all {all8} divisors, which counts the odd ones as well."))

    # The linked set: three questions on one stimulus, the form both the 2025
    # and 2026 papers open this section with. The stimulus is printed with every
    # question, so it can be read in any order.
    n9 = 6
    games9 = n9 * (n9 - 1) // 2
    drawn9 = 4
    points9 = (games9 - drawn9) * 3 + drawn9 * 2
    wins9 = 4
    rules = (
        f"A six-team league plays a single round robin: every team meets every "
        f"other team exactly once, with no return matches. A win scores 3 points "
        f"to the winner, a draw scores 1 point to each team and a loss scores "
        f"nothing. Exactly {drawn9} of the matches were drawn. One team won "
        f"{wins9} of its five matches and drew none, and every other team "
        f"finished below it."
    )
    out.append(sa(
        9, "Sets & Counting", "Moderate",
        "A statistician reviewing the season wants the size of the fixture "
        "list. How many matches does the six-team league described above contain "
        "in all, counting each pairing of two teams exactly once?",
        games9,
        f"Each match is an unordered pair of the {n9} teams, so the count is "
        f"{n9} x {n9 - 1}/2 = {games9}. Adding it up team by team gives the "
        f"same: 5 + 4 + 3 + 2 + 1 = {games9}.",
        f"{n9}({n9} - 1)/2; each pair meets once, so no doubling.",
        f"Counting ordered pairs, {n9 * (n9 - 1)}, which books every match twice.",
        passage=rules))

    out.append(sa(
        10, "Sets & Counting", "Moderate",
        "A statistician reviewing the season wants the total the table "
        "contains. How many points did the league described above award in all, "
        "adding up every match's points as the rules set them out?",
        points9,
        f"{drawn9} matches were drawn and {games9 - drawn9} were decided. A "
        f"decided match puts 3 points into the table and a drawn match 2, so "
        f"the total is {games9 - drawn9} x 3 + {drawn9} x 2 = {points9}. Every "
        f"match distributes a fixed number of points, so the total depends on "
        f"how many were drawn, not on who beat whom.",
        "3 x decided + 2 x drawn, and the two counts add to the matches.",
        f"Paying 3 points for every match, which gives {games9 * 3} and credits "
        f"draws with a point nobody won.",
        passage=rules))

    out.append(sa(
        11, "Sets & Counting", "Moderate",
        "A statistician reviewing the season wants the rest of the table. How "
        "many of those points went to the other five teams, once the leading "
        "team's own total has been set aside?",
        points9 - wins9 * 3,
        f"The team with {wins9} wins holds {wins9 * 3} of the {points9} points in "
        f"the table. The other five hold the rest, {points9} - {wins9 * 3} = "
        f"{points9 - wins9 * 3}, which is a subtraction from a total the draw "
        f"count has already fixed.",
        "One team's points come out of a fixed total.",
        f"Multiplying {wins9} wins by five opponents, which counts matches that "
        f"were never played.",
        passage=rules))

    # ---- staged items, five. Each carries a second condition. ------------ #

    # Three conditions: markup, discount, and a freight cost outside the price.
    cost12, up12, down12, freight12 = 900, 40, 15, 60
    marked12 = cost12 * (100 + up12) // 100
    assert marked12 * (100 - down12) % 100 == 0
    sold12 = marked12 * (100 - down12) // 100
    out.append(sa(
        12, "Arithmetic — Percentages", "Moderate",
        f"A retailer buys an item for Rs {cost12} and pays Rs {freight12} to "
        f"have it delivered. He marks it up by {up12}% on the {cost12} he paid "
        f"for the item itself, the freight being excluded from the markup, and "
        f"after a season sells it at {down12}% off the marked price. By how much "
        f"does what he receives exceed everything he laid out, in rupees?",
        sold12 - (cost12 + freight12),
        f"The marked price is {cost12} x 140/100 = {marked12}, and {down12}% off "
        f"that is {marked12} x 85/100 = {sold12}. What he laid out is the {cost12} "
        f"paid plus {freight12} freight, which is {cost12 + freight12}. The gain "
        f"is {sold12} - {cost12 + freight12} = {sold12 - (cost12 + freight12)} "
        f"rupees. Two things separate it from a plain 19%: the discount is taken "
        f"on the marked price, not on the cost, and the freight is a cost that "
        f"never enters the price at all.",
        "Treat the two percentage steps as factors -- 1.40 x 0.85 = 1.19 -- and "
        "then subtract both costs.",
        f"Measuring against the {cost12} alone and forgetting the freight, "
        f"which gives {sold12 - cost12}."))

    # Two compounding periods, a repayment, then two more periods.
    principal13, rate13, repaid13 = 16000, 10, 12840
    factor13 = Fraction(105, 100)
    after_1 = Fraction(principal13) * factor13 ** 2
    assert after_1.denominator == 1
    outstanding13 = int(after_1) - repaid13
    final13 = Fraction(outstanding13) * factor13 ** 2
    assert final13.denominator == 1
    out.append(sa(
        13, "Arithmetic — Interest", "Moderate",
        f"Savitri borrows Rs {principal13} for two years at {rate13}% per annum "
        f"compounded half-yearly. At the end of the first year she repays "
        f"Rs {repaid13} and leaves the rest to run to the end of the second year. "
        f"What does she owe then, in rupees?",
        int(final13),
        f"Compounded half-yearly, {rate13}% a year is 5% every half year, so one "
        f"year is two periods and the yearly factor is 1.05 x 1.05 = "
        f"{float(factor13 ** 2):.4f}. After the first year the debt is "
        f"{principal13} x {float(factor13 ** 2):.4f} = {int(after_1)}, and "
        f"repaying {repaid13} leaves {outstanding13}. Two more periods give "
        f"{outstanding13} x {float(factor13 ** 2):.4f} = {int(final13)}.",
        "Halve the annual rate and double the number of periods; the repayment "
        "stops growing the moment it is made.",
        f"Letting the whole sum run for two years and then subtracting the "
        f"repayment, which gives {int(Fraction(principal13) * factor13 ** 4) - repaid13}."))

    # A rate that changes, and a halt that is measured in minutes.
    d14, s14, d15, s15, halt14 = 84, 42, 90, 45, 60
    hours14 = Fraction(d14, s14) + Fraction(halt14, 60) + Fraction(d15, s15)
    assert hours14.denominator == 1
    out.append(sa(
        14, "Arithmetic — Time, Speed & Distance", "Hard",
        f"A bus covers {d14} km at {s14} km/h, halts for {halt14} minutes, and "
        f"then covers a further {d15} km at {s15} km/h. How many hours pass "
        f"between leaving and arriving?",
        int(hours14),
        f"The first stage takes {d14}/{s14} = {float(Fraction(d14, s14)):g} "
        f"hours, the halt {halt14}/60 = {float(Fraction(halt14, 60)):g} hours, "
        f"and the second stage {d15}/{s15} = {float(Fraction(d15, s15)):g} hours. "
        f"Adding, {float(Fraction(d14, s14)):g} + "
        f"{float(Fraction(halt14, 60)):g} + {float(Fraction(d15, s15)):g} = "
        f"{int(hours14)} hours.",
        "Add times rather than speeds, and convert the halt into hours before "
        "adding it.",
        f"Averaging the two speeds over the two distances, which gives "
        f"{round((s14 + s15) / 2)} km/h and a shorter run than the bus makes."))

    # Two conditions on one count: the quadratic's run, then a parity filter.
    mid15, c15 = 7, 10
    ints15 = [n for n in range(-20, 21)
              if n * n - mid15 * n + c15 <= 0 and (-1) ** n > 0]
    assert ints15 == [2, 4], ints15
    out.append(sa(
        15, "Algebra — Inequalities", "Hard",
        f"The integers n for which n^2 - {mid15}n + {c15} is less than or equal "
        f"to zero form one run of consecutive integers. Of those integers, only "
        f"the ones for which (-1)^n is positive are counted. How many are "
        f"counted?",
        len(ints15),
        f"n^2 - {mid15}n + {c15} factorises as (n - 2)(n - 5), and a product of "
        f"two factors is zero or negative only between its roots, so the first "
        f"condition holds for 2 <= n <= 5: the integers 2, 3, 4 and 5. The "
        f"second condition keeps only the even n, since (-1)^n is positive "
        f"exactly when n is even. That leaves {', '.join(map(str, ints15))}, so "
        f"{len(ints15)} integers are counted.",
        "Solve the first condition into a run of integers, then intersect it "
        "with the parity condition.",
        f"Counting the whole run of four, or reporting the gap between the "
        f"roots, which is {max(ints15) - min(ints15)}."))

    assert len(out) == 15, len(out)
    return out


# --------------------------------------------------------------------------- #
# Multiple choice — 30, the last five on one caselet
# --------------------------------------------------------------------------- #

def _relabel(items):
    """Set every item's difficulty label from `rohtak_standard.rigor`.

    A label written by the author is an opinion, and three of Mock 07's items
    were labelled Hard at a measured rigor of 3. Deriving the label from the same
    measure the gates read means the two cannot disagree, which is what
    `indore_rigor_gate` exists to catch elsewhere. The thresholds are that
    module's own HARD_CUT and EASY_CUT, not numbers chosen here.
    """
    import sys
    from pathlib import Path as _P
    tools_dir = str(_P(__file__).resolve().parents[1])
    if tools_dir not in sys.path:
        sys.path.insert(0, tools_dir)
    import rohtak_standard as RS
    for it in items:
        # A caselet prints its numbers in a drawn table, and `rigor()` reads the
        # passage and the prompt only -- so it scores the five caselet items off
        # the table's prose and calls every one of them Hard. `indore_rigor_gate`
        # already excludes data-interpretation items for this exact reason; the
        # same reason applies to the label, so those five keep the label the
        # author gave them and the rest are derived from the measure.
        if it.get("passage"):
            continue
        r = RS.rigor(it, "qa")
        it["difficulty"] = ("Hard" if r >= RS.HARD_CUT["qa"]
                            else "Easy" if r <= RS.EASY_CUT["qa"]
                            else "Moderate")
    return items

CASELET = (
    "A district health office audited five food items against the daily "
    "requirement for three nutrients. The table gives, for one standard "
    "serving of each item, the share of the daily requirement it supplies. A "
    "diet plan is a set of servings; the shares a plan supplies add up across "
    "its items, and a plan is called adequate for a nutrient when the total "
    "reaches 100% of the requirement.\n\n"
    "All questions are answered from the five rows of this table. Where a "
    "question asks for a whole number of servings or a whole percentage, round "
    "UP to the next whole number."
)

# item: (protein, iron, calcium) as percentages of the daily requirement
FOOD = {
    "Milk":   (12, 2, 30),
    "Dal":    (26, 15, 4),
    "Rice":   (5, 1, 1),
    "Spinach": (8, 34, 12),
    "Egg":    (20, 8, 5),
}


def _table_text(food):
    """The grid as pipe rows, which is the form `tools/di_tables/extract.py` reads.

    It is deliberately NOT drawn by hand here: that pipeline parses these rows
    into a `data-table` exhibit with a caption, removes them from the passage,
    and re-derives every key against the drawn table. A space-padded grid, which
    this used to be, does not parse -- the caselet then shipped with its data in
    a paragraph and no exhibit at all, and `verify_figures.py` reported it.
    """
    rows = ["Item | Protein % | Iron % | Calcium %"]
    for name, (p_, i, c) in food.items():
        rows.append(f"{name} | {p_} | {i} | {c}")
    return "\n".join(rows)


TABLE = _table_text(FOOD)
EXHIBIT = CASELET + "\n\n" + TABLE


def multiple_choice():
    out = []
    F = FOOD

    # ---- 1 to 25, standalone --------------------------------------------- #

    # 1 — simple against compound interest, arithmetic. Short stem: this is a
    # banked item, and the level gate wants a fifth of the section Easy.
    p1, r1, t1 = 5000, 10, 2
    si1 = p1 * r1 * t1 // 100
    ci1 = int(p1 * ((1 + r1 / 100) ** t1 - 1))
    si3 = p1 * r1 * (t1 + 1) // 100
    ci3 = int(p1 * ((1 + r1 / 100) ** (t1 + 1) - 1))
    assert (si1, ci1, si3, ci3) == (1000, 1050, 1500, 1655)
    out.append(mcq(
        1, "Arithmetic — Simple & Compound Interest", "Easy",
        f"Rs {p1:,} is invested at {r1}% per annum. By how much does the "
        f"compound interest for {t1} years exceed the simple interest for the "
        f"same {t1} years, and by how much at the end of {t1 + 1} years?",
        [f"{ci1 - si1} and {ci3 - si3}", f"{ci1 - si1} and {ci3 - si1}",
         f"{ci1 - si1} and {2 * (ci1 - si1)}", f"{si1} and {ci3 - si3}"], 0,
        f"Simple interest is {p1} x {r1} x {t1}/100 = {si1}. Compound interest "
        f"is {p1} x (1.{r1}^2 - 1) = {ci1}, since the second year earns interest "
        f"on the first year's interest as well as on the principal. The gap is "
        f"{ci1} - {si1} = {ci1 - si1}, which is exactly {r1}% of one year's "
        f"interest -- the interest on the first year's interest.",
        f"The gap is the rate applied once to the first year's interest: "
        f"{r1}% of {si1 // t1} = {ci1 - si1}.",
        f"For {t1 + 1} years the simple interest is {si3} and the compound "
        f"interest {ci3}, so the gap widens to {ci3 - si3}: the interest on "
        f"interest is earned in every year after the first, and it compounds. "
        f"Reporting the compound interest itself, {ci1}, or the simple "
        f"interest, {si1}, instead of the difference between them, is the "
        f"first slip; using {ci3 - si1} for the longer term, which taxes the "
        f"compound figure with the wrong simple one, is the second."))

    # 2 — mixture after replacement. Two operations, so it is not a ratio
    # read-off.
    total2, milk_parts, water_parts, removed2 = 40, 3, 1, 8
    milk2 = total2 * milk_parts // (milk_parts + water_parts)
    after_removal = milk2 * (total2 - removed2) // total2
    out.append(mcq(
        2, "Arithmetic — Mixtures & Alligation", "Moderate",
        f"A can holds {total2} litres of a mixture in which milk and water are "
        f"in the ratio {milk_parts} : {water_parts}. Exactly {removed2} litres "
        f"of the mixture are drawn off and thrown away, and the can is filled "
        f"back to {total2} litres with pure water. What fraction of the new "
        f"mixture is milk?",
        [f"{after_removal}/{total2}", f"1/2", f"2/3", f"3/4"], 0,
        f"The can starts with {milk2} litres of milk and {total2 - milk2} of "
        f"water. Drawing off {removed2} litres removes the mixture in the same "
        f"proportion, so the milk left is {milk2} x {total2 - removed2}/"
        f"{total2} = {after_removal} litres. Adding water adds no milk, so the "
        f"fraction of milk is {after_removal}/{total2}. Note that the "
        f"denominator never changes: the can is always full.",
        f"Only the milk matters: multiply it by the fraction of the can that "
        f"survives, {total2 - removed2}/{total2}.",
        f"Subtracting {removed2} litres of milk, which treats the draw-off as "
        f"pure milk when it is a mixture."))

    # 3 — boats and streams, two directions. Speeds are recovered from two
    # times, then combined.
    d3, down_h, up_h = 30, 2, 3
    down3, up3 = Fraction(d3, down_h), Fraction(d3, up_h)
    boat3 = (down3 + up3) / 2
    stream3 = (down3 - up3) / 2
    out.append(mcq(
        3, "Arithmetic — Boats & Streams", "Moderate",
        f"A boat covers {d3} km downstream in {down_h} hours and returns over "
        f"the same {d3} km in {up_h} hours against the current, rowing at a "
        f"constant effort both ways. What is the speed of the current, in km/h?",
        [f"{float(stream3):g}", f"{float(boat3):g}", "5", "7.5"], 0,
        f"Downstream the boat makes {d3}/{down_h} = {float(down3):g} km/h and "
        f"upstream {d3}/{up_h} = {float(up3):g} km/h. Each speed is the boat's "
        f"own speed plus or minus the current, so the current is half their "
        f"difference: ({float(down3):g} - {float(up3):g})/2 = "
        f"{float(stream3):g} km/h, and the boat's own speed is half their sum, "
        f"{float(boat3):g} km/h.",
        "Half the difference of the two speeds is the current, half the sum is "
        "the boat.",
        f"Reporting half the sum, {float(boat3):g} km/h, which is the boat's "
        f"speed in still water."))

    # 4 — a nested logarithm. The answer is a power, so it cannot be reached by
    # guessing which of four numbers looks logarithmic.
    inner4, mid4, outer4 = 5, 3, 2
    exp_mid = outer4 ** 1                      # log_3(log_5 x) = 2 after unwrapping?
    # log_2( log_3( log_5 x ) ) = 1  ->  log_3(log_5 x) = 2  ->  log_5 x = 9  -> x = 5^9
    lvl1 = outer4 ** 1
    lvl2 = mid4 ** lvl1
    x4 = inner4 ** lvl2
    assert abs(math.log(math.log(math.log(x4, inner4), mid4), outer4) - 1) < 1e-9
    out.append(mcq(
        4, "Algebra — Logarithms", "Hard",
        f"A real number x greater than 1 satisfies log to the base {outer4} of "
        f"the quantity log to the base {mid4} of the quantity log to the base "
        f"{inner4} of x, all taken together, equals 1. What is x, and what is "
        f"log to the base {inner4} of x?",
        [f"{inner4}^{lvl2} and {lvl2}", f"{inner4}^{lvl2} and {lvl1}",
         f"{inner4}^{lvl1} and {lvl2}", f"{mid4}^{lvl1} and {lvl2}"],
        0,
        f"Unwrap from the outside. log to the base {outer4} of the middle "
        f"expression is 1, so that expression is {outer4}^1 = {lvl1}. Then log "
        f"to the base {mid4} of log to the base {inner4} of x is {lvl1}, so log "
        f"to the base {inner4} of x is {mid4}^{lvl1} = {lvl2}, and x is "
        f"{inner4}^{lvl2}. Each unwrap is one raise to a power; the exponents "
        f"compose rather than add.",
        "Work outwards in: each log equals the base raised to the value the "
        "outer log produced.",
        f"The second part is what the unwrapping produces on the way, "
        f"{lvl2} = {mid4}^{lvl1}. Reporting {lvl1} there instead, which is the "
        f"outer log's own value, or stopping at {lvl2} and giving it as x, "
        f"which is the logarithm and not the number."))

    # 5 — infinite geometric series with a stated sum.
    first5, sum5 = 8, 12
    ratio5 = 1 - Fraction(first5, sum5)
    assert Fraction(first5) / (1 - ratio5) == sum5
    out.append(mcq(
        5, "Algebra — Sequences & Series", "Moderate",
        f"An infinite geometric series has a first term of {first5} and a sum "
        f"of exactly {sum5}. Every term after the first is the previous term "
        f"multiplied by the same constant ratio, and the ratio is positive. "
        f"What is that ratio?",
        [str(ratio5), "2/3", "1/2", "1/4"], 0,
        f"For an infinite geometric series with first term a and ratio r the "
        f"sum is a/(1 - r), which is valid only for -1 < r < 1. Here "
        f"{first5}/(1 - r) = {sum5}, so 1 - r = {first5}/{sum5} = "
        f"{float(Fraction(first5, sum5)):g} and r = {ratio5}. The second term is "
        f"{first5} x {ratio5} = {float(first5 * ratio5):g}, and the series "
        f"{first5} + {float(first5 * ratio5):g} + ... does sum to {sum5}.",
        "Divide the first term by the sum: that is 1 - r, so subtract from 1.",
        f"Dividing the sum by the first term, which gives {float(Fraction(sum5, first5)):g} "
        f"-- the reciprocal of the quantity that is actually 1 - r."))

    # 6 — an inequality counted over the integers, the type 2019-2021 set
    # every year and 2026 still sets.
    aa6, bb6, cc6 = 1, -7, 10
    roots6 = [n for n in range(-20, 21) if aa6 * n * n + bb6 * n + cc6 <= 0]
    assert roots6 == [2, 3, 4, 5], roots6
    out.append(mcq(
        6, "Algebra — Inequalities", "Moderate",
        f"The values of n for which n^2 - {abs(bb6)}n + {cc6} is less than or "
        f"equal to zero form a range of consecutive integers. How many integers "
        f"does that range contain?",
        [len(roots6), 3, 5, 6], 0,
        f"n^2 - {abs(bb6)}n + {cc6} factorises as (n - 2)(n - 5). A product of "
        f"two factors is negative or zero exactly between its roots, so the "
        f"inequality holds for 2 <= n <= 5. Those integers are "
        f"{', '.join(map(str, roots6))}, which is {len(roots6)} of them. The "
        f"endpoints are included, because the inequality allows equality.",
        "Factorise, then count the integers between the roots inclusive -- the "
        "count is the gap plus one.",
        f"Reading off the gap between the roots, {max(roots6) - min(roots6)}, "
        f"and answering 3 by leaving one endpoint out."))

    # 7 — a repeated root, stated as a discriminant condition.
    b7, c7 = -7, None
    # x^2 - 7x + k has a repeated root when 49 - 4k = 0
    k7 = Fraction(49, 4)
    assert (b7) ** 2 - 4 * k7 == 0
    out.append(mcq(
        7, "Algebra — Quadratic Equations", "Moderate",
        f"The quadratic x^2 - {abs(b7)}x + k has two roots that are equal to "
        f"each other, and k is a constant. What is k?",
        [str(k7), "7/2", "14", "49"], 0,
        f"A quadratic has a repeated root exactly when its discriminant "
        f"vanishes. Here the discriminant is ({abs(b7)})^2 - 4k = {abs(b7) ** 2} "
        f"- 4k, which is zero only when k = {abs(b7) ** 2}/4 = {k7}. Check: "
        f"x^2 - {abs(b7)}x + {k7} = (x - {abs(b7)}/2)^2, a perfect square with "
        f"the single root {abs(b7)}/2.",
        "A repeated root means the quadratic is a perfect square: k is (half "
        "the middle coefficient) squared.",
        f"Using k = {abs(b7) ** 2}, forgetting the 4 in the discriminant, or "
        f"k = {abs(b7)}/2, stopping at the root rather than at the constant."))

    # 8 — a linear function composed with itself, then evaluated.
    a8, b8 = 3, 2
    assert a8 * a8 == 9 and a8 * b8 + b8 == 8
    out.append(mcq(
        8, "Algebra — Functions", "Moderate",
        f"The function f is defined by f(x) = ax + b, where a and b are "
        f"constants with a greater than zero, and it is given that f(f(x)) = 9x "
        f"+ 8 for every x. What is f(3)?",
        [a8 * 3 + b8, a8 * 3, 9 * 3 + 8, a8 * 3 + 2 * b8], 0,
        f"f(f(x)) = a(ax + b) + b = a^2 x + ab + b. Matching coefficients with "
        f"9x + 8 gives a^2 = 9, so a = 3 because a is positive, and then "
        f"3b + b = 8, so b = 2. The function is f(x) = 3x + 2 and f(3) = "
        f"{a8 * 3} + {b8} = {a8 * 3 + b8}.",
        "Match the coefficient of x first to get a, then use the constant to "
        "get b.",
        f"Taking a = -3, which satisfies a^2 = 9 but contradicts a > 0 and "
        f"gives b = -4."))

    # 9 — a matrix expression, determinant of a sum.
    A9 = [[2, 1], [1, 1]]

    def mm(x, y):
        return [[sum(x[i][k] * y[k][j] for k in range(2)) for j in range(2)]
                for i in range(2)]

    def dt(x):
        return x[0][0] * x[1][1] - x[0][1] * x[1][0]

    A9sq = mm(A9, A9)
    S9 = [[A9sq[i][j] + A9[i][j] for j in range(2)] for i in range(2)]
    det9 = dt(S9)
    out.append(mcq(
        9, "Algebra — Matrices", "Hard",
        f"A is the 2 x 2 matrix whose rows are 2, 1 and 1, 1. The matrix A^2 is "
        f"formed by multiplying A by itself, and then the matrix A^2 + A is "
        f"formed by adding A to it entry by entry. What is the determinant of "
        f"A^2 + A?",
        [det9, dt(A9sq) + dt(A9), det9 - 2, det9 + 12], 0,
        f"A^2 has rows {A9sq[0][0]}, {A9sq[0][1]} and {A9sq[1][0]}, "
        f"{A9sq[1][1]}, so A^2 + A has rows {S9[0][0]}, {S9[0][1]} and "
        f"{S9[1][0]}, {S9[1][1]}. Its determinant is {S9[0][0]} x {S9[1][1]} - "
        f"{S9[0][1]} x {S9[1][0]} = {S9[0][0] * S9[1][1]} - "
        f"{S9[0][1] * S9[1][0]} = {det9}. The determinant is not additive, so "
        f"det(A^2) + det(A) = {dt(A9sq)} + {dt(A9)} is a different number.",
        "Square first, add second: the entries must be combined before the "
        "determinant is taken.",
        f"Adding the determinants, {dt(A9sq)} + {dt(A9)} = "
        f"{dt(A9sq) + dt(A9)}, which assumes det(A + B) = det A + det B."))

    # 10 — an AP with two terms given, then a partial sum.
    a3_10, a7_10 = 10, 26
    d10 = (a7_10 - a3_10) // (7 - 3)
    a10 = a3_10 - 2 * d10
    sum10 = 10 * (2 * a10 + 9 * d10) // 2
    assert a3_10 + 4 * d10 == a7_10
    out.append(mcq(
        10, "Algebra — Sequences & Series", "Moderate",
        f"In an arithmetic progression the third term is {a3_10} and the "
        f"seventh term is {a7_10}. What is the sum of the first ten terms of "
        f"the progression?",
        [sum10, sum10 - 10, sum10 + 10, sum10 * 2], 0,
        f"The seventh term is the third plus four common differences: "
        f"{a7_10} - {a3_10} = {a7_10 - a3_10} over 4 steps, so the difference "
        f"is {d10} and the first term is {a3_10} - 2 x {d10} = {a10}. The sum of "
        f"the first ten terms is 10/2 x (2 x {a10} + 9 x {d10}) = 5 x "
        f"{2 * a10 + 9 * d10} = {sum10}.",
        "The sum of n terms is n/2 x (first + last), and the tenth term is "
        f"{a10} + 9 x {d10} = {a10 + 9 * d10}.",
        f"Treating {a3_10} as the first term and {a7_10} as the fourth, which "
        f"misplaces the difference by two steps."))

    # 11 — a unit digit of a sum of two large powers.
    e11 = 2026
    u11 = (pow(3, e11, 10) + pow(7, e11, 10)) % 10
    assert pow(3, 4, 10) == 1 and pow(7, 4, 10) == 1
    out.append(mcq(
        11, "Number System — Units Digit", "Moderate",
        f"Neither power can be written out. What is the units digit of 3 raised "
        f"to the power {e11}, plus 7 raised to the power {e11}?",
        [u11, (u11 + 2) % 10, (u11 + 4) % 10, (u11 + 8) % 10], 0,
        f"The units digits of powers of 3 run 3, 9, 7, 1 and repeat with period "
        f"4; {e11} leaves 2 on division by 4, so 3^{e11} ends in 9. The units "
        f"digits of powers of 7 run 7, 9, 3, 1 with the same period, so 7^{e11} "
        f"also ends in 9. Their sum ends in 9 + 9 = 18, so the units digit is "
        f"{u11} and a 1 is carried.",
        "Reduce both exponents modulo 4 and read the cycle; do not compute the "
        "powers.",
        f"Adding 3 and 7 without reducing the exponents, which gives 0."))

    # 12 — a factorial's prime exponent.
    n12, p12 = 100, 3
    e12, k12 = 0, p12
    while k12 <= n12:
        e12 += n12 // k12
        k12 *= p12
    out.append(mcq(
        12, "Number System — Factorials", "Hard",
        f"The number {n12} factorial is the product of every whole number from "
        f"1 up to {n12}. What is the highest power of {p12} that divides it "
        f"exactly, and what is the highest power of 9 that divides it?",
        [f"{e12} and {e12 // 2}", f"{e12} and {e12}", f"{e12} and {e12 // 3}",
         f"{n12 // p12} and {e12 // 2}"], 0,
        f"Count the multiples of {p12} up to {n12}, then the multiples of "
        f"{p12}^2, and so on, because a multiple of {p12}^2 contributes two "
        f"factors. The floors are {n12}//{p12} = {n12 // p12}, "
        f"{n12}//{p12 ** 2} = {n12 // p12 ** 2}, "
        f"{n12}//{p12 ** 3} = {n12 // p12 ** 3} and "
        f"{n12}//{p12 ** 4} = {n12 // p12 ** 4}, which add to {e12}. The next "
        f"power, {p12}^5 = {p12 ** 5}, exceeds {n12} and contributes nothing.",
        "Legendre's rule: keep dividing the number by the prime and add the "
        "quotients.",
        f"Since 9 = {p12}^2, the highest power of 9 divides {n12}! exactly "
        f"{e12 // 2} times, because two factors of {p12} are needed for each "
        f"one. Dividing the power of {p12} by 3 instead of by 2 is the usual "
        f"slip. Counting only the multiples of {p12}, which gives "
        f"{n12 // p12}, ignores the extra factors from {p12 ** 2} and "
        f"{p12 ** 3}."))

    # 13 — a divisor count from a prime factorisation.
    n13 = 1080
    fac13 = {2: 3, 3: 3, 5: 1}
    prod13 = 1
    for prime, e in fac13.items():
        assert n13 % prime ** e == 0
        prod13 *= e + 1
    assert n13 == 2 ** 3 * 3 ** 3 * 5
    out.append(mcq(
        13, "Number System — Divisors", "Moderate",
        f"The number {n13} factorises as 2 cubed times 3 cubed times 5. Every "
        f"divisor of {n13} is built by choosing an exponent for each of those "
        f"three primes. How many divisors does {n13} have in all?",
        [prod13, prod13 - 8, prod13 - 4, prod13 + 4], 0,
        f"A divisor of 2^3 x 3^3 x 5 is 2^i x 3^j x 5^k with i from 0 to 3, j "
        f"from 0 to 3 and k from 0 to 1. Those are 4, 4 and 2 choices, and the "
        f"choices are independent, so the count is 4 x 4 x 2 = {prod13}. The "
        f"divisors include 1 and {n13} itself.",
        "Add one to each exponent and multiply; the 1 counts the exponent zero.",
        f"Squaring an exponent count, or answering {2 ** 3 * 3 ** 3 * 5 // 2}, "
        f"which is a divisor and not a count of them."))

    # 14 — integer lattice points in a disc. Enumerated, not estimated.
    rad14 = 5
    pts14 = [(x, y) for x in range(-rad14, rad14 + 1)
             for y in range(-rad14, rad14 + 1) if x * x + y * y <= rad14 * rad14]
    out.append(mcq(
        14, "Permutation & Combination", "Hard",
        f"The inequality x^2 + y^2 is less than or equal to {rad14 * rad14} "
        f"describes a disc of radius {rad14} centred at the origin. How many "
        f"pairs of integers (x, y) satisfy it?",
        [len(pts14), len(pts14) - 12, len(pts14) + 8, 4 * rad14 + 1], 0,
        f"The boundary is a circle of radius {rad14}, so no integer x lies "
        f"outside -{rad14} to {rad14}. Count the rows: x = 0 allows y from "
        f"{-rad14} to {rad14}, which is {2 * rad14 + 1}; x = plus or minus 1 "
        f"allows y^2 up to 24 and so nine values of y each; x = plus or minus 2 "
        f"allows y^2 up to 21 and nine each; x = plus or minus 3 allows y^2 up "
        f"to 16 and nine each; x = plus or minus 4 allows y^2 up to 9 and seven "
        f"each; x = plus or minus 5 allows only y = 0, one each. Adding, "
        f"{2 * rad14 + 1} + 18 + 18 + 18 + 14 + 2 = {len(pts14)}.",
        "Count by columns of constant x and use symmetry: each x and its "
        "negative give the same count.",
        f"Counting only the boundary, or answering {4 * rad14 + 1} as though "
        f"every row were as long as the middle one."))

    # 15 — inradius of a 13-14-15 triangle.
    sides15 = (13, 14, 15)
    sp15 = sum(sides15) / 2
    area15 = math.isqrt(int(sp15 * (sp15 - 13) * (sp15 - 14) * (sp15 - 15)))
    inr15 = Fraction(int(area15), int(sp15))
    circ15 = Fraction(13 * 14 * 15, 4 * area15)
    assert circ15 == Fraction(65, 8) and inr15 == 4
    assert circ15 / inr15 == Fraction(65, 32)
    out.append(mcq(
        15, "Geometry — Triangles", "Hard",
        f"A triangle has sides of 13, 14 and 15 cm. One circle passes through "
        f"its three vertices and another touches all three sides. What is the "
        f"ratio of the first circle's radius to the second's?",
        ["65/32", "32/65", "5/4", "13/8"], 0,
        f"The semi-perimeter is {13 + 14 + 15}/2 = {sp15:g}, and by Heron's "
        f"formula the area is the square root of {sp15:g} x {sp15 - 13:g} x "
        f"{sp15 - 14:g} x {sp15 - 15:g} = {area15}. The inradius is the area "
        f"over the semi-perimeter, {area15}/{sp15:g} = {inr15}. The "
        f"circumradius is abc/4A = {13 * 14 * 15}/{4 * area15} = {circ15}. The "
        f"ratio is {circ15} / {inr15} = {circ15 / inr15}.",
        "Two radii, two formulas: r = A/s for the inscribed circle and "
        "R = abc/4A for the circumscribed one. Heron gives A once.",
        f"Dividing the inradius by the circumradius, which inverts the ratio, "
        f"or taking the perimeter instead of the semi-perimeter in the "
        f"inradius, which halves it."))

    # 16 — a chord's distance from the centre.
    rad16, chord16 = 10, 16
    half16 = chord16 // 2
    dist16 = math.isqrt(rad16 ** 2 - half16 ** 2)
    assert dist16 ** 2 == rad16 ** 2 - half16 ** 2
    out.append(mcq(
        16, "Geometry — Circles", "Moderate",
        f"A chord of a circle of radius {rad16} cm is {dist16} cm from the "
        f"centre. How long is the chord, in cm?",
        [chord16, chord16 // 2, rad16 - dist16, 2 * rad16], 0,
        f"The perpendicular from the centre bisects the chord, so half of it is "
        f"a leg of a right triangle whose hypotenuse is the radius: the square "
        f"root of {rad16}^2 - {dist16}^2 = {rad16 ** 2} - {dist16 ** 2} = "
        f"{half16 ** 2}, which is {half16} cm. The whole chord is twice that, "
        f"{chord16} cm.",
        "Half the chord is the leg; double it at the end.",
        f"Answering {half16}, which is half the chord and not the chord, or "
        f"{rad16 - dist16}, which subtracts the given lengths directly."))

    # 17 — mensuration: the cylinder's total surface against the sphere's.
    # Both ends are counted here, which is what makes it a second question
    # rather than the curved-surface subtraction it used to ask for: with the
    # ends in, the ratio is exactly 2 and can be seen without arithmetic; with
    # them out it is 3/2, and that is the trap offered as an option.
    r17, h17 = 7, 21
    curved17 = 2 * 22 * r17 * h17 // 7          # 2 pi r h
    ends17 = 2 * 22 * r17 * r17 // 7            # 2 pi r^2
    total17 = curved17 + ends17                 # cylinder's total surface
    sphere17 = 4 * 22 * r17 * r17 // 7          # 4 pi r^2
    assert curved17 == 924 and ends17 == 308 and total17 == 1232
    assert sphere17 == 616 and total17 == 2 * sphere17
    out.append(mcq(
        17, "Geometry — Mensuration", "Moderate",
        f"A cylinder has radius {r17} cm and height {h17} cm. A sphere has the "
        f"same radius {r17} cm. Taking pi as 22/7, how many times the sphere's "
        f"surface area is the cylinder's total surface area?",
        ["2", "3", "3/2", "4"], 0,
        f"The cylinder's total surface is its curved part plus both circular "
        f"ends: 2 x 22/7 x {r17} x {h17} = {curved17} for the curved part and "
        f"2 x 22/7 x {r17}^2 = {ends17} for the ends, giving {total17} square "
        f"cm. The sphere's surface is 4 x 22/7 x {r17}^2 = {sphere17} square "
        f"cm. The ratio is {total17}/{sphere17} = 2, exactly, because "
        f"2 pi r h + 2 pi r^2 with h = 3r is 8 pi r^2, and the sphere is "
        f"4 pi r^2.",
        "Total surface, not curved surface: add the two ends before dividing.",
        f"Using the curved surface alone, which gives {curved17} and a ratio of "
        f"{Fraction(curved17, sphere17)}, the answer to the different question "
        f"this item used to ask."))

    # 18 — arrangements with a repeated letter and a fixed position.
    word18 = "INDORE"
    n18 = len(word18)
    vowels18 = sum(1 for ch in word18 if ch in "AEIOU")
    together18 = math.factorial(n18 - vowels18 + 1) * math.factorial(vowels18)
    out.append(mcq(
        18, "Permutation & Combination", "Hard",
        f"The letters of the word {word18} are all different. They are arranged "
        f"in a row, using every letter once, under the condition that the three "
        f"vowels occupy three consecutive positions. How many such arrangements "
        f"are there?",
        [together18, together18 // 2, math.factorial(n18), together18 * 2], 0,
        f"{word18} has {vowels18} vowels and {n18 - vowels18} consonants. Bind "
        f"the vowels into one block: that block and the {n18 - vowels18} "
        f"consonants are {n18 - vowels18 + 1} objects, arranged in "
        f"{n18 - vowels18 + 1}! = {math.factorial(n18 - vowels18 + 1)} ways. "
        f"Inside the block the {vowels18} vowels can be ordered in "
        f"{vowels18}! = {math.factorial(vowels18)} ways. The product is "
        f"{math.factorial(n18 - vowels18 + 1)} x {math.factorial(vowels18)} = "
        f"{together18}.",
        "Bind the constrained letters together, arrange the block with the "
        "rest, then arrange inside the block.",
        f"Arranging the six letters freely, {math.factorial(n18)}, which "
        f"ignores the condition entirely."))

    # 19 — two aces, enumerated over the unordered pairs.
    aces19 = 4
    pairs19 = math.comb(52, 2)
    ace_pairs19 = math.comb(aces19, 2)
    pr19 = Fraction(ace_pairs19, pairs19)
    out.append(mcq(
        19, "Probability", "Moderate",
        f"Two cards are drawn at once from a pack of 52. What is the probability "
        f"both are aces?",
        [str(pr19), "1/169", "2/221", "1/26"], 0,
        f"The number of unordered pairs of cards is 52 x 51 / 2 = {pairs19}, and "
        f"the number of pairs of aces is 4 x 3 / 2 = {ace_pairs19}. The "
        f"probability is {ace_pairs19}/{pairs19} = {pr19}. The same answer comes "
        f"from drawing one card and then the other: 4/52 x 3/51 = {pr19}.",
        "Count unordered pairs on both sides, or multiply the two conditional "
        "probabilities -- never mix the two.",
        f"Taking the draws as independent, which gives (4/52)^2 = 1/169 and "
        f"puts the first card back."))

    # 20 — a Venn region, with the overlap given rather than implied.
    n20, tea20, coffee20, both20 = 100, 60, 45, 20
    neither20 = n20 - (tea20 + coffee20 - both20)
    out.append(mcq(
        20, "Set Theory — Sets & Counting", "Easy",
        f"In a group of {n20} students, {tea20} like tea, {coffee20} like "
        f"coffee and {both20} like both. How many like neither drink?",
        [neither20, n20 - tea20 - coffee20, both20, neither20 + both20], 0,
        f"The number who like at least one drink is {tea20} + {coffee20} - "
        f"{both20} = {tea20 + coffee20 - both20}, subtracting the overlap "
        f"because those students were counted in both figures. The rest like "
        f"neither: {n20} - {tea20 + coffee20 - both20} = {neither20}.",
        "Union = sum minus overlap; then subtract the union from the total.",
        f"Adding the two groups and subtracting from the total, "
        f"{n20 - tea20 - coffee20}, which double-counts the overlap."))

    # 21 — a mean that changes when one observation is dropped.
    vals21 = [14, 18, 22, 26, 30]
    mean21 = sum(vals21) / len(vals21)
    dropped21 = 30
    left21 = len(vals21) - 1
    newmean21 = Fraction(sum(vals21) - dropped21, left21)
    out.append(mcq(
        21, "Statistics — Mean & Median", "Moderate",
        f"Five observations are {', '.join(map(str, vals21))}. The largest of "
        f"them is discarded and the mean of the remaining four is taken afresh. "
        f"By how much does the new mean fall below the old one?",
        ["2", "1", "3", "4"], 0,
        f"The five add to {sum(vals21)}, so the old mean is {sum(vals21)}/5 = "
        f"{mean21:g}. Removing {dropped21} leaves {sum(vals21) - dropped21} over "
        f"four observations, a mean of {float(newmean21):g}. The fall is "
        f"{mean21:g} - {float(newmean21):g} = {mean21 - float(newmean21):g}, and "
        f"the arithmetic behind that is that the discarded value was "
        f"{dropped21} - {mean21:g} = {dropped21 - mean21:g} above the old mean, "
        f"spread over the four that remain.",
        "The change in the mean is the gap between the removed value and the "
        "old mean, divided by the new count.",
        f"Dividing that gap by five, the old count, instead of by the four "
        f"observations that remain."))

    # 22 — a point on a line, and a distance.
    x22, y22, m22, c22 = 3, None, 2, -5
    y22 = m22 * x22 + c22
    # Line y = 2x - 5; a point on it at x = 3, and its distance from the origin.
    out.append(mcq(
        22, "Geometry — Coordinate Geometry", "Moderate",
        f"Two straight lines are drawn, one through the point (3, 1) with slope "
        f"2 and the other through the point (7, 4) with slope 1/2. At which "
        f"point do the two lines intersect?",
        ["(11/3, 7/3)", "(3, 1)", "(7, 4)", "(13/3, 10/3)"], 0,
        f"Through (3, 1) with slope 2 the line is y = 2x - 5. Through (7, 4) "
        f"with slope 1/2 it is y = x/2 + 1/2. Setting them equal, "
        f"2x - 5 = x/2 + 1/2, so 3x/2 = 11/2 and x = 11/3, which gives "
        f"y = 22/3 - 5 = 7/3. Check the second line: 11/6 + 1/2 = 14/6 = 7/3.",
        "Write both lines in y = mx + c form, equate, and solve for x first.",
        f"Taking the midpoint of the two given points, (5, 2.5), which lies on "
        f"neither line."))

    # 23 — the number of digits in a large power, from a given logarithm.
    n23, mant23 = 100, 0.3010
    digits23 = int(n23 * mant23) + 1
    digits2_23 = int(2 * n23 * mant23) + 1
    assert digits23 == 31 and digits2_23 == 61 and 2 * digits23 - 1 == 61
    out.append(mcq(
        23, "Algebra — Logarithms", "Hard",
        f"Taking log to the base 10 of 2 as {mant23}, and without computing "
        f"either power, how many digits does 2 raised to the power {n23} have, "
        f"and how many does 2 raised to the power {2 * n23} have?",
        [f"{digits23} and {digits2_23}", f"{digits23} and {2 * digits23}",
         f"{digits23 - 1} and {digits2_23}", f"{digits23} and {digits23 ** 2}"], 0,
        f"A number N has as many digits as the integer part of log N, plus one. "
        f"Here log(2^{n23}) = {n23} x {mant23} = {n23 * mant23:.2f}, whose "
        f"integer part is {int(n23 * mant23)}, so the number has "
        f"{int(n23 * mant23)} + 1 = {digits23} digits. The leftover "
        f"{n23 * mant23 - int(n23 * mant23):.2f} is the logarithm of the leading "
        f"digits, roughly the digit that starts the number.",
        f"Doubling the exponent doubles the logarithm, so log(2^{2 * n23}) = "
        f"{2 * n23} x {mant23} = {2 * n23 * mant23:.2f} and that power has "
        f"{digits2_23} digits -- one fewer than twice {digits23}, because "
        f"doubling a logarithm adds a digit only for each whole unit. Digits = "
        f"floor(log N) + 1; the plus one is what the floor drops.",
        f"Answering {int(n23 * mant23)} and forgetting the plus one, or dividing "
        f"by the logarithm, which inverts the relation."))

    # 24 — a percentage whose base is the larger number.
    pct24 = 25
    less24 = Fraction(pct24, 100 + pct24) * 100
    assert less24 == 20
    out.append(mcq(
        24, "Arithmetic — Percentages", "Moderate",
        f"A's monthly income is {pct24}% more than B's. By what percentage is "
        f"B's income less than A's?",
        ["20%", "25%", "15%", "30%"], 0,
        f"Take B's income as 100. Then A's is {100 + pct24}, and B is short of A "
        f"by {pct24} measured against A's {100 + pct24}: {pct24}/{100 + pct24} "
        f"= {float(less24 / 100):.2f}, which is 20%. The two percentages are "
        f"measured against different bases, and the smaller base gives the "
        f"larger percentage.",
        "A rise of p% needs a fall of 100p/(100 + p)% to undo it, and a fall of "
        "p% needs a rise of 100p/(100 - p)% to undo it.",
        f"Answering {pct24}% back, which measures the gap against the smaller "
        f"base instead of the larger one."))

    # 25 — sum of an odd-number run.
    n25 = 50
    sum25 = n25 ** 2
    assert sum(2 * k + 1 for k in range(n25)) == sum25
    out.append(mcq(
        25, "Algebra — Sequences & Series", "Easy",
        f"The odd numbers from 1 to {2 * n25 - 1} are added. What is the sum?",
        [sum25, sum25 - 50, sum25 + 50, 2 * sum25], 0,
        f"There are {n25} odd numbers in the run, and the first {n25} odd "
        f"numbers always add to {n25}^2. Check with the arithmetic progression "
        f"formula: {n25}/2 x (1 + {2 * n25 - 1}) = {n25}/2 x {2 * n25} = "
        f"{sum25}. The last term is {2 * n25 - 1}, so the number of terms is "
        f"({2 * n25 - 1} + 1)/2 = {n25}.",
        "The first n odd numbers sum to n squared; find n from the last term.",
        f"Counting {2 * n25 - 1} terms, mistaking the last term for the count, "
        f"which inflates the sum."))

    # ---- 26 to 30, the caselet ------------------------------------------- #
    # Not read-offs. Each of the five asks for a figure the table does not
    # contain: a count of servings, a share of a plan's own total, the cheapest
    # plan to reach one threshold, a comparison of two plans, and how far a plan
    # misses a third threshold. That is the shape every Indore caselet since
    # 2022 has had.
    def need(item, nutrient):
        return (100 + F[item][nutrient] - 1) // F[item][nutrient]   # servings, rounded up

    # 26 — servings of one item needed to reach one threshold.
    n26 = need("Spinach", 0)
    assert n26 * F["Spinach"][0] >= 100 > (n26 - 1) * F["Spinach"][0]
    out.append(mcq(
        26, "Data Interpretation", "Easy",
        "A plan consists of Spinach alone. How many complete servings of "
        "Spinach does it take before the plan is adequate for protein, rounded "
        "UP to a whole serving?",
        [n26, n26 - 1, n26 + 2, 4], 0,
        f"One serving of Spinach supplies {F['Spinach'][0]}% of the protein "
        f"requirement, so the plan needs 100/{F['Spinach'][0]} = "
        f"{100 / F['Spinach'][0]:.2f} servings. Rounding up gives {n26} "
        f"servings, which supply {n26} x {F['Spinach'][0]} = "
        f"{n26 * F['Spinach'][0]}%, while {n26 - 1} servings supply only "
        f"{(n26 - 1) * F['Spinach'][0]}%.",
        "Divide the requirement by the item's own share and round up; never "
        "round down, because one short is short.",
        f"Rounding {100 / F['Spinach'][0]:.2f} down to {n26 - 1}, which leaves "
        f"the plan at {(n26 - 1) * F['Spinach'][0]}% of protein.",
        passage=EXHIBIT))

    # 27 — a share of a plan's own total, which is not a share of the
    # requirement. Two servings each of Milk and Dal.
    plan27 = {"Milk": 2, "Dal": 2}
    tot27 = {k: sum(plan27[item] * F[item][k] for item in plan27)
             for k in range(3)}
    share27 = Fraction(tot27[2], tot27[0] + tot27[1] + tot27[2])
    out.append(mcq(
        27, "Data Interpretation", "Moderate",
        "A plan is two servings of Milk and two servings of Dal. Taking the "
        "three nutrients together, calcium is what percentage of the plan's "
        "total across all three, to the nearest whole per cent?",
        [f"{round(float(share27) * 100)}%", "30%", "12%", f"{round(float(share27) * 100) + 9}%"], 0,
        f"Two servings each give protein {tot27[0]}%, iron {tot27[1]}% and "
        f"calcium {tot27[2]}%, so the plan's three totals add to "
        f"{tot27[0] + tot27[1] + tot27[2]}. Calcium's share of that is "
        f"{tot27[2]}/{tot27[0] + tot27[1] + tot27[2]} = "
        f"{float(share27):.4f}, which is {round(float(share27) * 100)}% to the "
        f"nearest whole per cent.",
        "The denominator is the plan's own three totals added together, not "
        "300%.",
        f"Answering {tot27[2]}%, which reads calcium's total as though the "
        f"whole were 100%.",
        passage=EXHIBIT))

    # 28 — the fewest servings of one item that reach the least reachable
    # threshold: which item gets there in fewest servings for calcium.
    need28 = {item: need(item, 2) for item in F}
    best28 = min(need28, key=lambda k: (need28[k], k))
    out.append(mcq(
        28, "Data Interpretation", "Moderate",
        "A single food item will be chosen and eaten in repeated servings "
        "until the plan is adequate for calcium, and only for calcium. Which "
        "item reaches the calcium requirement in the fewest servings?",
        [best28, "Dal", "Rice", "Egg"], 0,
        f"Servings needed to reach 100% of calcium: "
        + ", ".join(f"{k} {v}" for k, v in need28.items())
        + f". The fewest is {need28[best28]}, from {best28}. Note that the "
          f"question asks for servings, not for the share per serving: an item "
          f"with a large share reaches the threshold in fewer servings.",
        "Compare the servings each item needs, not the percentages each "
        "supplies -- the two orderings agree here, but only because no item "
        "supplies more than 100%.",
        f"Choosing Egg, which reaches its own calcium threshold soonest among "
        f"the non-milk items, or choosing Dal, which supplies the most protein "
        f"when calcium is what the question asks about.",
        passage=EXHIBIT))

    # 29 — two plans against one threshold, and which misses it.
    planA = {"Dal": 1, "Egg": 1}
    planB = {"Milk": 1, "Spinach": 1, "Rice": 1}
    def iron_of(plan):
        return sum(n * F[item][1] for item, n in plan.items())
    ahead29 = "the Dal and Egg plan" if iron_of(planA) > iron_of(planB) else "the Milk, Spinach and Rice plan"
    gap29 = abs(iron_of(planA) - iron_of(planB))
    out.append(mcq(
        29, "Data Interpretation", "Hard",
        "Two plans are compared on iron alone. Plan A is one serving of Dal "
        "and one of Egg; plan B is one serving of Milk, one of Spinach and one "
        "of Rice. Which plan supplies more iron, and by how many percentage "
        "points?",
        [f"{ahead29} by {gap29} points", f"{ahead29} by {gap29 + 6} points",
         f"the other plan by {gap29} points", "the two supply the same iron"],
        0,
        f"Plan A supplies {F['Dal'][1]} + {F['Egg'][1]} = {iron_of(planA)} "
        f"points of iron. Plan B supplies {F['Milk'][1]} + {F['Spinach'][1]} + "
        f"{F['Rice'][1]} = {iron_of(planB)} points. A carries more by "
        f"{iron_of(planA)} - {iron_of(planB)} = {gap29} percentage points, "
        f"which is more than Plan B's own total.",
        "Add the iron column only, and compare two sums rather than three "
        "items against two.",
        f"Comparing the number of items in the plan, which is three against "
        f"two and says nothing about iron.",
        passage=EXHIBIT))

    # 30 — how far a plan falls short across two nutrients, and which one it
    # does reach.
    plan30 = {"Rice": 3, "Milk": 1}
    tot30 = {k: sum(plan30[item] * F[item][k] for item in plan30) for k in range(3)}
    short30 = [k for k in range(3) if tot30[k] < 100]
    names = {0: "protein", 1: "iron", 2: "calcium"}
    worst30 = names[max(short30, key=lambda k: 100 - tot30[k])] if short30 else "none"
    shortfall30 = max(100 - tot30[k] for k in short30) if short30 else 0
    out.append(mcq(
        30, "Data Interpretation", "Hard",
        "A plan is three servings of Rice and one of Milk. Of the nutrients the "
        "plan fails to make adequate, name the one it misses by the widest "
        "margin, and give that margin in percentage points.",
        [f"{worst30}, short by {shortfall30} points",
         f"{worst30}, short by {shortfall30 + 10} points",
         f"calcium, short by {100 - tot30[2]} points",
         "the plan is adequate for all three"],
        0,
        f"Three servings of Rice and one of Milk give protein "
        f"{3 * F['Rice'][0] + F['Milk'][0]}%, iron "
        f"{3 * F['Rice'][1] + F['Milk'][1]}% and calcium "
        f"{3 * F['Rice'][2] + F['Milk'][2]}%. Calcium is already over 100%, so "
        f"the nutrients it misses are protein, short by "
        f"{100 - tot30[0]} points, and iron, short by {100 - tot30[1]} points. "
        f"The wider miss is {worst30}, at {shortfall30} points.",
        "Add each nutrient's column separately, then compare the shortfalls "
        "against 100% -- a nutrient can fail by very little or by a lot.",
        f"Reading the plan's totals as shares of each other rather than against "
        f"the 100% requirement, which makes calcium look short too.",
        passage=EXHIBIT))

    # The table is NOT attached as a figure here. `tools/di_tables/extract.py`
    # owns the drawn exhibits: it reads the pipe grid out of the passage and
    # writes the figure, with a caption taken from the passage's own opening
    # line, after every rebuild. Attaching one by hand as well produced two
    # exhibits for the same caselet -- one captioned, one not -- and
    # `tools/verify_figures.py` caught it by finding the drawn grid reprinted
    # as pipe rows in the same passage.
    assert len(out) == 30, len(out)
    return out


if __name__ == "__main__":
    sa_items = short_answers()
    mcq_items = multiple_choice()
    print(f"{len(sa_items)} short answers, {len(mcq_items)} multiple choice")
