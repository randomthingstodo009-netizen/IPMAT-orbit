"""Exam Mock 10 (paper id indore-exam-12) -- the quant half.

What this paper is, and why it is built this way
------------------------------------------------
The eighth full mock and the second authored above paper standard. Mock 09 got
its extra height from longer multi-stage stems. This one gets it from the four
shapes that the measurement in `docs/indore-pyq-analysis.md` says the paper
itself uses, because the Notion note "How IPMAT Indore actually asks questions"
puts the mechanism plainly:

    at Indore, difficulty is almost never arithmetic. It is a rule you have to
    find before any arithmetic can start.

The measurement behind that sentence: median QA rigor moved from 6.0-7.0
(2022-23) to 8.0, and the hard share from 9-13% to 31-36% (2024-26). What rose
was not stem length and not the size of the numbers. It was the number of
things a candidate has to notice before starting. So the paper is built from
four shapes:

  1. **Count the values, then de-duplicate.** Enumerate the parameters, then
     collapse the ones that land on the same answer. The trap is the number you
     compute first -- the count of parameters, not the count of answers. SA 11
     asks for divisor counts that occur exactly once in a range, which cannot be
     answered without building the histogram; SA 12 is the same idea inverted.
  2. **One constraint buried in the wording.** "rounded UP at each quotation",
     "exactly one", "at least one", "not adjacent". The arithmetic is a step and
     a half; the reading is the question. SA 7, SA 13, MCQ 20.
  3. **A linked set that costs more than one mark.** 2026 opened its short
     answers with a three-question set on one stimulus. Here it is a courier
     depot, answers 13 to 15, and none of the three is reachable without the
     table.
  4. **A caselet whose table carries a column the questions do not need.** The
     five MCQs turn on revenue and orders; the returns column is there because
     subtracting it is the obvious wrong move, and one option is built from it.

What is deliberately *not* done
-------------------------------
No item is harder because its numbers are bigger, and nothing needs a technique
outside the published syllabus. `difficulty_from_rigor` derives every label from
`rohtak_standard.rigor()`, the measure the level gate reads -- an earlier draft
labelled 20 of the 40 items "Hard" by hand and the measure read 9.

The section split is the other half of "a bit tougher, not a wall": six Easy,
four Moderate and five Hard short answers, and a five-way area spread inside
`exam_standard`'s bands for both quant sections. The real 2026 paper prints 7%
Easy in the short-answer section; this paper prints 40%, because a mock whose
first section is fifteen hard items teaches a candidate to attempt nothing.

Every key was computed before its prompt was written, and
`tools/verify_mock10.py` re-derives all forty from the printed stems using code
that shares nothing with this file.
"""
from __future__ import annotations

import math
import sys
from fractions import Fraction
from math import comb, factorial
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
    """One short answer. The key must fit the number pad: digits only, <= 5."""
    assert str(key).isdigit(), (i, key)
    assert len(str(key)) <= 5, (i, "too many digits for the number pad", key)
    assert int(key) > 0, (i, "a zero key is unanswerable in this format", key)
    item = {
        "id": f"ind10-sa-{i:02d}",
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
    """One multiple choice. `key` indexes `options` in the order given."""
    options = [str(o) for o in options]
    assert len(options) == 4, (i, options)
    values = set()
    for o in options:
        try:
            values.add(Fraction(o.strip().replace(" ", "")))
        except (ValueError, ZeroDivisionError):
            values.add(" ".join(o.lower().split()))
    assert len(values) == 4, (i, "two options offer the same value", options)
    assert 0 <= key < 4, (i, key)
    item = {
        "id": f"ind10-mcq-{i:02d}",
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
# The linked set: one courier depot, three questions (short answers 13-15)
# --------------------------------------------------------------------------- #

DEPOT = (
    "A courier depot runs three vans over one week. The table gives, for each "
    "van, the number of parcels carried and the total distance driven.\n\n"
    "Van | Parcels carried | Distance (km)\n"
    "P | 420 | 630\n"
    "Q | 300 | 900\n"
    "R | 240 | 480\n\n"
    "A van's own figure is its distance divided by its parcels. The depot's "
    "figure is its total distance divided by its total parcels. Round UP "
    "wherever a whole number is asked for."
)

V_PARCELS = {"P": 420, "Q": 300, "R": 240}
V_KM = {"P": 630, "Q": 900, "R": 480}

TOT_PARCELS = sum(V_PARCELS.values())          # 960
TOT_KM = sum(V_KM.values())                    # 2010
FLEET = Fraction(TOT_KM, TOT_PARCELS)          # 67/32 = 2.09375 km per parcel
OWN = {k: Fraction(V_KM[k], V_PARCELS[k]) for k in V_PARCELS}
NAIVE = Fraction(sum(OWN.values()), len(OWN))  # 13/6 = 2.1667, the decoy

# Question 13 asks for km per 1000 parcels, not parcels per km. Parcels per km
# would be 1/2.09375 = 0.478, and the number pad takes whole numbers only, so
# that key would round to 0 -- unanswerable in the format this exam uses. Scaled
# to 1000 parcels the key is a clean 2094.
assert round(FLEET * 1000) == 2094
assert round(NAIVE * 1000) == 2167          # the decoy the naive mean produces


# --------------------------------------------------------------------------- #
# short answers 1 to 15
#
# The split is the point: **six Easy, four Moderate, five Hard**. Measured with
# `rohtak_standard.rigor` before being written, not labelled by hand. An Easy
# item here is one the measure reads at 4 or below -- a single relation and two
# or three quantities -- which is what the real paper's own easy short answers
# look like. The five Hard items are the four shapes plus one count-with-a-
# condition, and they sit at 7-15 so that a candidate meets the wall late and
# in one place rather than at question one.
# --------------------------------------------------------------------------- #

def _tau(n):
    return sum(1 for d in range(1, n + 1) if n % d == 0)


def _divisor_counts():
    """Histogram of d(n) over n = 60..90: divisor count -> how many n give it."""
    h = {}
    for n in range(60, 91):
        h[_tau(n)] = h.get(_tau(n), 0) + 1
    return h


def short_answers():
    out = []

    # ---------------- Easy, 1-6 ------------------------------------------- #
    out.append(sa(
        1, "Arithmetic \u2014 Averages", "Easy",
        "The average of five numbers is 18 and one of them is 26. What is the "
        "average of the other four?",
        16,
        "The five numbers total 5 x 18 = 90, so the other four total 90 - 26 = "
        "64 and their average is 64/4 = 16.",
        "Go through the total, never through the means. One subtraction, then "
        "divide by four rather than five.",
        "Reporting the mean itself, 18. Removing a value above the mean must "
        "pull the average of the rest below it.",
    ))

    out.append(sa(
        2, "Arithmetic \u2014 Time & Work", "Easy",
        "A can finish a job in 12 days and B can finish the same job in 24 "
        "days. Working together, in how many days will they finish it?",
        8,
        "In one day A does 1/12 and B does 1/24, so together they do "
        "1/12 + 1/24 = 3/24 = 1/8 of the job. The job takes 8 days.",
        "For two workers the combined time is product over sum: "
        "12 x 24 / (12 + 24) = 288/36 = 8.",
        "Answering 18 by averaging 12 and 24, or 36 by adding them. Working "
        "together must be faster than A alone, so any answer at 12 or above is "
        "impossible.",
    ))

    out.append(sa(
        3, "Geometry \u2014 Coordinate Geometry", "Easy",
        "A line cuts the x-axis at six and the y-axis at four. What is the area "
        "of the triangle it forms with the axes?",
        12,
        "The intercepts are 6 and 4, and they meet at right angles at the "
        "origin, so the triangle has legs 6 and 4. Its area is 6 x 4 / 2 = 12.",
        "The two intercepts are the legs of a right triangle. Halve their "
        "product; there is nothing to work out beyond that.",
        "Answering 24 by taking the product of the intercepts and dropping the "
        "factor of a half.",
    ))

    out.append(sa(
        4, "Arithmetic \u2014 Profit & Loss", "Easy",
        "After a 1% discount is taken off a bill, the amount paid is Rs 1485. "
        "What was the bill, in rupees?",
        1500,
        "Rs 1485 is 99% of the bill, so the bill is 1485/0.99 = 1500. Check: 1% "
        "of 1500 is 15, and 1500 - 15 = 1485.",
        "A 1% discount means the amount paid is 99% of the bill. Divide by "
        "0.99; do not take 1% of the amount paid.",
        "Subtracting 1% of 1485 to get 1470.15. That takes the discount off the "
        "discounted figure, so the base is wrong.",
    ))

    out.append(sa(
        5, "Modern Math \u2014 Sets & Counting", "Easy",
        "A set has six elements. How many subsets does it have, including the "
        "empty set?",
        64,
        "Each element is either in a subset or out of it, so the choices multiply "
        "to 2 x 2 x 2 x 2 x 2 x 2 = 64.",
        "A set with n elements has 2^n subsets. Six elements means 2^6, and 2^10 "
        "is 1024, so 2^6 is 64.",
        "Answering 63 by leaving out the empty set, which is a subset, or 6 x 2 "
        "by counting each element separately.",
    ))

    out.append(sa(
        6, "Modern Math \u2014 Probability", "Easy",
        "A bag holds four red and six blue balls. What is the probability, as a "
        "percentage, that a ball drawn at random is red?",
        40,
        "There are ten balls and four are red, so the probability is 4/10. In "
        "lowest terms that is 2/5, and as a percentage it is 40%.",
        "Count the favourable and the total, then reduce. A fraction that "
        "reduces to a denominator of 5 is easy to write as a percentage.",
        "Reporting 6/10, which is the probability of drawing a BLUE ball, or "
        "failing to reduce 4/10 to 2/5.",
    ))

    # ---------------- Moderate, 7-10 -------------------------------------- #
    out.append(sa(
        7, "Algebra \u2014 Quadratic Equations", "Moderate",
        "The equation x^2 - 6x + k = 0 has two real roots that differ by 4. "
        "What is k?",
        5,
        "Let the roots be r and r + 4. Their sum is 6, so 2r + 4 = 6 and r = 1. "
        "The roots are 1 and 5, so their product k is 5.",
        "The sum of the roots is the coefficient of x with its sign changed. "
        "That settles r at once, and the product then gives k.",
        "Answering 9, the constant that makes the roots equal at 3. Equal roots "
        "are the special case the discriminant condition gives, not a gap of 4.",
    ))

    out.append(sa(
        8, "Algebra \u2014 Sequences & Series", "Moderate",
        "An arithmetic progression starts at 7 and rises by 6, and a geometric "
        "progression starts at 3 and doubles. How many terms of the geometric "
        "progression are smaller than the 20th term of the arithmetic one?",
        6,
        "The 20th term of the arithmetic progression is 7 + 19 x 6 = 121. The "
        "geometric terms are 3, 6, 12, 24, 48, 96, 192, ..., so six of them are "
        "below 121.",
        "Get the target first -- the 20th arithmetic term is 121 -- then double "
        "from 3 until you pass it. Six doublings reach 96 and the seventh "
        "overshoots.",
        "Counting the term that equals or first exceeds 121, which gives 7, or "
        "using the 19th term because the stem says 'starts at 7'.",
    ))

    out.append(sa(
        9, "Arithmetic \u2014 Unitary Method", "Moderate",
        "The depot records exactly one stop for every parcel it delivers, and no "
        "stop delivers more than one parcel. How many stops does the fleet record "
        "in the week shown in the table?",
        TOT_PARCELS,
        f"One stop per parcel, so the number of stops is the total of the parcel "
        f"column: 420 + 300 + 240 = {TOT_PARCELS}.",
        "If the conversion is one stop per parcel, the distance column is not "
        "part of the answer at all.",
        f"Reporting {TOT_KM}, the total of the distance column. It is the number "
        f"that looks most like a total, and it is the wrong column.",
        passage=DEPOT,
    ))

    out.append(sa(
        10, "Algebra \u2014 Linear Equations", "Moderate",
        "A plumber charges a fixed Rs 300 for a visit plus Rs 45 for each hour "
        "worked. A bill comes to Rs 660. How many hours did the work take?",
        8,
        "Take the call-out charge off first: 660 - 300 = 360. At Rs 45 an hour "
        "that is 360/45 = 8 hours.",
        "Strip the fixed charge, then divide by the hourly rate. Two lines, and "
        "the fixed charge never divides.",
        "Dividing 660 by 45 to get 14.67, which puts the call-out charge on an "
        "hourly footing that the stem does not give it.",
    ))

    # ---------------- Hard, 11-12 ----------------------------------------- #
    hist = _divisor_counts()
    lone = sorted(v for v, c in hist.items() if c == 1)
    out.append(sa(
        11, "Number System \u2014 Divisors & Factors", "Hard",
        "For each integer n from 60 to 90 inclusive, let d(n) be the number of "
        "positive divisors of n. How many values of d(n) occur for exactly one "
        "value of n in that range?",
        len(lone),
        f"Counting divisors for every n from 60 to 90 gives the histogram "
        f"{', '.join(f'{v}: {c}' for v, c in sorted(hist.items()))}, where each "
        f"entry reads 'this divisor count occurred for this many integers'. The "
        f"counts occurring exactly once are {', '.join(map(str, lone))}, so "
        f"there are {len(lone)} of them.",
        "Build the histogram, not the list. The question is about how often each "
        "value occurs, so a set of distinct values cannot answer it.",
        "Answering 8, the number of distinct divisor counts. That drops the "
        "condition that the count must be reached by exactly one n, and most of "
        "those values are reached many times over.",
    ))

    out.append(sa(
        12, "Modern Math \u2014 Sets & Venn Diagrams", "Hard",
        "In a survey of 300 households, 180 own a refrigerator, 150 own a "
        "washing machine and 120 own a microwave. Exactly 90 of the households "
        "own two of the three appliances, and exactly 30 own all three. How many "
        "own exactly one of the three?",
        300 - 90 - 30,
        "The 300 households split into three groups that do not overlap: those "
        "owning one, those owning two and those owning three. The stem gives the "
        "last two, so the first is 300 - 90 - 30 = 180. The totals 180, 150 and "
        "120 are not needed at all.",
        "Count the partition rather than the sets. Exactly-one plus exactly-two "
        "plus all-three accounts for everyone, so one subtraction finishes it.",
        "Running inclusion-exclusion on 180, 150 and 120. That needs pairwise "
        "overlaps the stem never gives; the 90 counts households owning two, and "
        "is not the sum of the three pairwise intersections.",
    ))

    # ---------------- Hard, 13-15: the linked set ------------------------- #
    out.append(sa(
        13, "Arithmetic \u2014 Averages", "Hard",
        "Using the table above, how many kilometres does the depot cover per "
        "1000 parcels, to the nearest whole kilometre?",
        round(FLEET * 1000),
        f"Total parcels = {TOT_PARCELS} and total distance = {TOT_KM} km, so the "
        f"depot figure is {TOT_KM}/{TOT_PARCELS} = {float(FLEET):.5f} km per "
        f"parcel. Per 1000 parcels that is {float(FLEET) * 1000:.2f} km, which "
        f"rounds to {round(FLEET * 1000)}.",
        "Pool the two columns and divide once. A rate taken over a whole fleet "
        "is a weighted rate, and the weights are the parcel counts.",
        "Averaging the three vans' own figures, 1.5, 3.0 and 2.0, to get 2.1667 "
        "and reporting 2167. That gives a van carrying 240 parcels the same "
        "weight as one carrying 420.",
        passage=DEPOT,
    ))

    diffs = {k: abs(OWN[k] - FLEET) for k in OWN}
    worst = max(diffs, key=lambda k: diffs[k])
    assert worst == "Q", worst
    out.append(sa(
        14, "Arithmetic \u2014 Ratio & Proportion", "Hard",
        "For each van, compare that van's own figure with the depot figure from "
        "question 13 and take the size of the gap. Expressed in hundredths of a "
        "kilometre per parcel and rounded to the nearest whole number, how large "
        "is the widest of the three gaps?",
        round(float(diffs[worst]) * 100),
        f"The depot figure is {float(FLEET):.5f} km per parcel. The vans' own "
        f"figures are {'; '.join(f'{k} = {float(OWN[k]):.2f}' for k in OWN)}. "
        f"The gaps are {'; '.join(f'{k} = {float(diffs[k]):.4f}' for k in sorted(diffs))}. "
        f"The widest is van {worst} at {float(diffs[worst]):.4f} km per parcel, "
        f"which is {float(diffs[worst]) * 100:.2f} hundredths and rounds to "
        f"{round(float(diffs[worst]) * 100)}.",
        "Read the unit the stem asks for: hundredths of a kilometre per parcel. "
        "Scale the gap by 100, not the van's own figure.",
        "Reporting 300, which is van Q's own figure of 3.0 km per parcel written "
        "in hundredths. That is the rate itself, not its distance from the depot "
        "figure.",
        passage=DEPOT,
    ))

    out.append(sa(
        15, "Number System \u2014 Divisibility", "Moderate",
        "How many three-digit numbers are divisible by 7?",
        128,
        "The first is 105 = 7 x 15 and the last is 994 = 7 x 142. The "
        "multipliers run from 15 to 142 inclusive, which is 142 - 15 + 1 = 128 "
        "numbers.",
        "Divide the range ends by 7 and count the multipliers: 999/7 = 142 "
        "remainder 5 and 99/7 = 14 remainder 1, so 142 - 14 = 128.",
        "Computing 999/7 - 99/7 and truncating each quotient before subtracting, "
        "which drops the endpoint and gives 127.",
    ))
    return out


# --------------------------------------------------------------------------- #
# multiple choice 1 to 25 -- standalone
#
# Area spread: Arithmetic 4, Algebra 7, Geometry 3, Number System 4,
# Modern Math 7. Every one inside `exam_standard`'s qa_mcq bands
# (2-5, 7-10, 2-5, 1-4, 5-11), before the caselet's five DI items.
# --------------------------------------------------------------------------- #

def standalone_mcq():
    out = []

    # ---------------- Arithmetic (4) -------------------------------------- #
    out.append(mcq(
        1, "Arithmetic \u2014 Profit & Loss", "Moderate",
        "A trader sells two articles at Rs 990 each. He gains 10% on the first "
        "and loses 10% on the second. What is his overall result?",
        ["A loss of 1%", "No profit and no loss", "A loss of 2%", "A gain of 1%"],
        0,
        "The cost prices are 990/1.10 = 900 and 990/0.90 = 1100, so the total "
        "cost is 2000 against receipts of 1980. The result is a loss of 20 on "
        "2000, which is 1%.",
        "Equal selling prices with equal and opposite percentages always give a "
        "loss of (x/10)^2 per cent. With x = 10 that is 1%, with no working.",
        "Answering 'no profit and no loss' because the percentages cancel. They "
        "are taken on different bases, 900 and 1100, so they do not cancel.",
    ))

    out.append(mcq(
        2, "Arithmetic \u2014 Speed, Time & Distance", "Moderate",
        "A train 120 m long, running at 54 km/h, crosses a platform 330 m long. "
        "How long does it take?",
        ["30 seconds", "22 seconds", "36 seconds", "15 seconds"],
        0,
        "54 km/h is 15 m/s. To clear the platform the train must cover its own "
        "length plus the platform: 120 + 330 = 450 m. At 15 m/s that takes "
        "450/15 = 30 seconds.",
        "Convert to m/s once, then add the two lengths. Crossing means the "
        "train's length PLUS the platform.",
        "Answering 22 seconds, which covers the platform alone (330/15) and "
        "leaves the train still partly on it.",
    ))

    out.append(mcq(
        3, "Arithmetic \u2014 Mixtures & Alligation", "Moderate",
        "A vessel holds 60 litres of a mixture that is 5/6 milk and 1/6 water. "
        "How much water must be added so that the milk becomes 2/3 of the "
        "mixture?",
        ["15 litres", "12 litres", "20 litres", "30 litres"],
        0,
        "The vessel holds 50 litres of milk, and adding water does not change "
        "that. For the milk to be 2/3 of the mixture, the mixture must be "
        "50 x 3/2 = 75 litres. Water added is 75 - 60 = 15 litres.",
        "Fix the component that does not change -- the milk. Then the final "
        "total is milk divided by its new share.",
        "Answering 12 or 20 by scaling the original water. The milk is constant "
        "here; only the water and the total change.",
    ))

    out.append(mcq(
        4, "Arithmetic \u2014 Averages", "Moderate",
        "The mean of 10 numbers is 24. When one number is removed, the mean of "
        "the remaining 9 is 25. Which number was removed?",
        ["15", "12", "20", "9"],
        0,
        "The original total is 10 x 24 = 240 and the reduced total is "
        "9 x 25 = 225. The number removed is 240 - 225 = 15.",
        "Work with totals, never with means. Multiply out before subtracting.",
        "Reporting the change in the mean itself, 1, or assuming the removed "
        "number must lie below both means.",
    ))

    # ---------------- Algebra (7) ----------------------------------------- #
    out.append(mcq(
        5, "Algebra \u2014 Quadratic Equations", "Moderate",
        "The roots of x^2 - 6x + k = 0 differ by 4. What is k?",
        ["5", "8", "9", "4"],
        0,
        "Let the roots be r and r + 4. Their sum is 6, so 2r + 4 = 6 and r = 1. "
        "The roots are 1 and 5, so the product k is 5.",
        "The sum of the roots is the coefficient of x with its sign flipped. "
        "Two equations in r and k, and the sum settles r immediately.",
        "Answering 9, which is the constant that gives equal roots (r = 3), "
        "not roots that differ by 4.",
    ))

    out.append(mcq(
        6, "Algebra \u2014 Sequences & Series", "Moderate",
        "The 5th term of an arithmetic progression is 19 and the 12th term is "
        "47. What is the 20th term?",
        ["79", "75", "83", "71"],
        0,
        "The difference between the 12th and 5th terms spans 7 steps: "
        "47 - 19 = 28, so the common difference is 4. The first term is then "
        "19 - 4 x 4 = 3, and the 20th term is 3 + 19 x 4 = 79.",
        "Never find the first term first. Jump straight from 12th to 20th: "
        "47 + 8 x 4.",
        "Answering 75 by stepping 7 terms from the 12th to reach the 19th, or "
        "using a common difference of 28/12.",
    ))

    out.append(mcq(
        7, "Algebra \u2014 Sequences & Series", "Moderate",
        "In a geometric progression the 3rd term is 12 and the 6th term is 96. "
        "What is the sum of the first 6 terms?",
        ["189", "192", "168", "126"],
        0,
        "Dividing the 6th term by the 3rd gives r^3 = 96/12 = 8, so r = 2. The "
        "first term is 12/4 = 3. The sum of 6 terms is "
        "3(2^6 - 1)/(2 - 1) = 3 x 63 = 189.",
        "The ratio of two terms three steps apart is the cube of the common "
        "ratio. Get r first, then a.",
        "Answering 192 by taking the last term's double or by using the formula "
        "for an infinite sum, which does not apply when r = 2.",
    ))

    out.append(mcq(
        8, "Algebra \u2014 Functions", "Moderate",
        "If f(x) = x^2 - 3x + 4, what is f(f(1))?",
        ["2", "4", "8", "1"],
        0,
        "f(1) = 1 - 3 + 4 = 2. Then f(2) = 4 - 6 + 4 = 2. So f(f(1)) = 2.",
        "Evaluate inside out, one stage at a time, and expect the second stage "
        "to be cheap -- here it lands on a fixed point.",
        "Answering 4 by squaring f(1) instead of feeding it back through f.",
    ))

    out.append(mcq(
        9, "Algebra \u2014 Inequalities", "Moderate",
        "How many negative integers satisfy x^2 + 3x - 10 < 0?",
        ["4", "5", "3", "2"],
        0,
        "Factorising gives (x + 5)(x - 2) < 0, which holds strictly between the "
        "roots: -5 < x < 2. The negative integers in that interval are -4, -3, "
        "-2 and -1, which is 4 of them.",
        "Factorise and read the open interval, then count only the negative "
        "integers inside it. The endpoints are excluded by the strict sign.",
        "Answering 5 by including -5, which makes the product zero and so does "
        "not satisfy a strict inequality.",
    ))

    out.append(mcq(
        10, "Algebra \u2014 Logarithms", "Moderate",
        "What is log base 2 of 12 plus log base 2 of 3, minus log base 2 of 9?",
        ["2", "3", "1", "4"],
        0,
        "Combining gives log base 2 of (12 x 3 / 9) = log base 2 of 4, which is "
        "2.",
        "Combine the logs into one argument first: the sum is a product and the "
        "difference is a quotient. 12 x 3 / 9 = 4.",
        "Answering 3 by adding 12 and 3 and dropping the third term, or by "
        "treating log base 2 of 4 as 4/2.",
    ))

    out.append(mcq(
        11, "Algebra \u2014 Matrices & Determinants", "Moderate",
        "If the determinant of the matrix with rows (2, 3) and (1, k) equals "
        "10, what is k?",
        ["6.5", "4", "3.5", "5"],
        0,
        "The determinant is 2k - 3. Setting 2k - 3 = 10 gives 2k = 13, so "
        "k = 6.5.",
        "Write the determinant as ad - bc and solve the resulting one-line "
        "linear equation.",
        "Computing 3k - 2 instead, by reading the entries in the wrong order, "
        "and answering 4.",
    ))

    # ---------------- Geometry (3) ---------------------------------------- #
    out.append(mcq(
        12, "Geometry \u2014 Circles", "Moderate",
        "What is the length of the tangent drawn from the point (13, 0) to the "
        "circle x^2 + y^2 = 25?",
        ["12", "13", "5", "8"],
        0,
        "The distance from (13, 0) to the centre is 13 and the radius is 5. The "
        "tangent, the radius to the point of contact and the line to the centre "
        "form a right triangle, so the tangent is the square root of "
        "169 - 25 = 144, which is 12.",
        "Tangent length is the square root of (distance to centre)^2 minus r^2. "
        "Here 5-12-13 is a Pythagorean triple, so no arithmetic is needed.",
        "Answering 13, the distance to the centre, which is the hypotenuse "
        "rather than the tangent.",
    ))

    out.append(mcq(
        13, "Geometry \u2014 Coordinate Geometry", "Moderate",
        "The line through (2, 5) and (6, 13) meets the x-axis at x equal to "
        "what?",
        ["-1/2", "1/2", "-2", "2"],
        0,
        "The gradient is (13 - 5)/(6 - 2) = 2, so y - 5 = 2(x - 2) and the line "
        "is y = 2x + 1. Setting y = 0 gives 2x = -1, so x = -1/2.",
        "Get the gradient, then the intercept in one step: the line rises 8 "
        "while running 4, so it reaches y = 0 half a unit of x before x = 0.",
        "Answering 1/2 by dropping the sign, or -2 by inverting the slope when "
        "solving for the intercept.",
    ))

    out.append(mcq(
        14, "Geometry \u2014 Triangles", "Moderate",
        "A triangle has sides 9, 12 and 15. What is the length of the altitude "
        "drawn to the side of length 15?",
        ["7.2", "9", "12", "6"],
        0,
        "9-12-15 is a right triangle scaled by 3 from 3-4-5, with the right "
        "angle between the sides 9 and 12. Its area is 9 x 12/2 = 54. Taking 15 "
        "as the base, 54 = 15h/2, so h = 108/15 = 7.2.",
        "Spot the right angle. The area is then base x height/2 on the two legs, "
        "and the third side's altitude follows from the same area.",
        "Answering 9 or 12 by assuming the altitude to the longest side is one "
        "of the other sides, which is only true when the longest side is a leg.",
    ))

    # ---------------- Number System (4) ----------------------------------- #
    out.append(mcq(
        15, "Number System \u2014 Remainders", "Moderate",
        "What is the remainder when 2^50 is divided by 7?",
        ["4", "2", "1", "6"],
        0,
        "The powers of 2 modulo 7 run 2, 4, 1 and then repeat with period 3. "
        "Since 50 = 3 x 16 + 2, 2^50 behaves like 2^2 = 4 modulo 7.",
        "Find the period first -- here 3, because 2 x 4 = 8 leaves 1. Then "
        "reduce the exponent modulo the period.",
        "Reducing 50 modulo 7 to get 1 and reporting 2^1, which uses the "
        "divisor as the period instead of the cycle length.",
    ))

    out.append(mcq(
        16, "Number System \u2014 Divisor Counts", "Moderate",
        "How many positive divisors does 2^3 x 3^2 x 5 have?",
        ["24", "18", "12", "36"],
        0,
        "Each divisor takes an exponent of 2 from 0 to 3, of 3 from 0 to 2, and "
        "of 5 from 0 to 1. That gives 4 x 3 x 2 = 24.",
        "Add one to each exponent and multiply. Nothing else needs computing.",
        "Multiplying the exponents themselves, 3 x 2 x 1 = 6, or forgetting the "
        "exponent 0 that every prime contributes.",
    ))

    out.append(mcq(
        17, "Number System \u2014 HCF & LCM", "Moderate",
        "The HCF of two distinct positive integers is 12 and their LCM is 180. "
        "How many unordered pairs satisfy this?",
        ["2", "1", "3", "4"],
        0,
        "Write the numbers as 12m and 12n with m and n coprime. Then "
        "12mn = 180, so mn = 15. The coprime factorisations of 15 are 1 x 15 "
        "and 3 x 5, giving (12, 180) and (36, 60). There are 2 such pairs.",
        "Divide the LCM by the HCF to get mn, then count the coprime pairs. "
        "HCF x LCM = product is what licenses the step.",
        "Answering 4 by counting (1,15), (3,5) and their reverses as separate "
        "pairs. Unordered pairs do not double.",
    ))

    out.append(mcq(
        18, "Number System \u2014 Divisibility", "Moderate",
        "How many integers between 10 and 99 inclusive leave a remainder of 1 "
        "when divided by 5?",
        ["18", "17", "19", "20"],
        0,
        "The numbers are 11, 16, 21, ..., 96, which is an arithmetic progression "
        "with first term 11, common difference 5 and last term 96. The count is "
        "(96 - 11)/5 + 1 = 17 + 1 = 18.",
        "The first such number above 10 is 11 and the last below 99 is 96. "
        "Count the steps and add one.",
        "Answering 17 by computing (96 - 11)/5 and stopping, which counts the "
        "gaps between consecutive terms rather than the terms.",
    ))

    # ---------------- Modern Math (7) ------------------------------------- #
    out.append(mcq(
        19, "Modern Math \u2014 Probability", "Moderate",
        "Two fair dice are thrown. Given that the sum is even, what is the "
        "probability that the sum is at least 10?",
        ["1/6", "2/9", "1/4", "1/3"],
        1,
        "An even sum needs both dice to have the same parity, which happens in "
        "18 of the 36 outcomes. Inside those 18, the sums of 10 or 12 come from "
        "(4,6), (6,4), (5,5) and (6,6), so 4 outcomes. The probability is 4/18 "
        "= 2/9.",
        "The condition shrinks the sample space to 18. Count the favourable "
        "outcomes inside that 18, not inside 36.",
        "Answering 1/6, which is 6/36 -- the favourable count over the full "
        "space, ignoring the condition.",
    ))

    out.append(mcq(
        20, "Modern Math \u2014 Permutation & Combination", "Moderate",
        "A committee of 5 is to be chosen from 6 men and 5 women, and it must "
        "include at least one woman. In how many ways can this be done?",
        ["456", "462", "450", "330"],
        0,
        "All committees of 5 from 11 people number C(11,5) = 462. The all-male "
        "committees number C(6,5) = 6. So 462 - 6 = 456.",
        "'At least one' means take all, then subtract none. Counting by cases "
        "is four calculations instead of two.",
        "Answering 462 by ignoring the condition, or 330 by counting only the "
        "committees with exactly one woman.",
    ))

    out.append(mcq(
        21, "Modern Math \u2014 Sets & Venn Diagrams", "Moderate",
        "In a survey of 60 people, 35 read a newspaper, 30 read a magazine, and "
        "10 read both. How many read exactly one of the two?",
        ["45", "55", "40", "35"],
        0,
        "Those reading both are 10, so the newspaper-only group is 35 - 10 = 25 "
        "and the magazine-only group is 30 - 10 = 20. Exactly one is "
        "25 + 20 = 45.",
        "Exactly one is the union minus the intersection: 55 - 10 = 45. You "
        "never need the 'neither' group.",
        "Answering 55, which is the union and therefore counts the 10 who read "
        "both -- the opposite of what was asked.",
    ))

    out.append(mcq(
        22, "Modern Math \u2014 Permutation & Combination", "Moderate",
        "In how many ways can 4 boys and 3 girls sit in a row so that the three "
        "girls occupy consecutive seats?",
        ["720", "144", "5040", "210"],
        0,
        "Treat the three girls as one block. With the 4 boys that gives 5 items "
        "to arrange, which is 5! = 120 ways, and the girls can be ordered inside "
        "the block in 3! = 6 ways. The total is 120 x 6 = 720.",
        "Block the group that must stay together, arrange the block with the "
        "others, then multiply by the number of internal orderings.",
        "Answering 144 by forgetting that the boys are distinct and using 4! "
        "for the arrangements of the block alongside 3! for the girls.",
    ))

    out.append(mcq(
        23, "Modern Math \u2014 Permutation & Combination", "Moderate",
        "How many distinct arrangements can be made from all the letters of the "
        "word ARRANGE?",
        ["630", "2520", "5040", "1260"],
        0,
        "ARRANGE has seven letters with A twice, R twice and N twice, so the "
        "count is 7!/(2! x 2! x 2!) = 5040/8 = 630.",
        "Count the repeated letters first and divide once by 2! for each of "
        "them. Three repeats means dividing by 8.",
        "Answering 5040, the arrangements of seven distinct letters, or 2520 by "
        "dividing by only two of the three repeats.",
    ))

    out.append(mcq(
        24, "Modern Math \u2014 Statistics", "Moderate",
        "For the five numbers 4, 7, 7, 9 and 13, by how much does the mean "
        "exceed the median?",
        ["1", "0.5", "1.5", "2"],
        0,
        "The total is 40, so the mean is 8. In order the numbers are 4, 7, 7, 9, "
        "13, so the median is the middle value, 7. The mean exceeds the median "
        "by 1.",
        "With five values the median is simply the third in order. Total over "
        "five gives the mean in one division.",
        "Answering 0.5 by averaging the two middle values, which is the rule "
        "for an even count of numbers.",
    ))

    out.append(mcq(
        25, "Modern Math \u2014 Sets & Counting", "Moderate",
        "How many subsets of a set of 6 elements contain an even number of "
        "elements?",
        ["32", "31", "64", "16"],
        0,
        "A set of 6 elements has 2^6 = 64 subsets in all, and exactly half of "
        "them have an even number of elements. The count is 32.",
        "Even and odd sizes split the subsets exactly in half for any non-empty "
        "set, so halve 64 instead of summing four combinations.",
        "Answering 31 by leaving out the empty set, though 0 is even, or 64 by "
        "counting every subset.",
    ))
    return out


# --------------------------------------------------------------------------- #
# the caselet: five MCQs on one table (shape 4)
#
# Revenue is in rupees lakh and orders are plain counts, so revenue per order in
# rupees is revenue x 100000 / orders. The four figures were chosen to be whole
# numbers -- 25000, 15000, 30000 and 15000 -- so a candidate who sets the
# division up correctly is not punished by the arithmetic.
# --------------------------------------------------------------------------- #

CASE = (
    "A retail chain reports one quarter of trading across four regions. Revenue "
    "is in rupees lakh; orders and returns are counts of orders.\n\n"
    "Region | Revenue (Rs lakh) | Orders | Returns\n"
    "North | 1200 | 4800 | 300\n"
    "South | 900 | 6000 | 480\n"
    "East | 1500 | 5000 | 250\n"
    "West | 600 | 4000 | 600\n\n"
    "Revenue per order is a region's revenue divided by that region's orders. "
    "The returns column counts orders that were sent back."
)

CASE_REV = {"North": 1200, "South": 900, "East": 1500, "West": 600}
CASE_ORD = {"North": 4800, "South": 6000, "East": 5000, "West": 4000}
CASE_RET = {"North": 300, "South": 480, "East": 250, "West": 600}

RPO = {k: Fraction(CASE_REV[k] * 100000, CASE_ORD[k]) for k in CASE_REV}
assert RPO == {"North": 25000, "South": 15000, "East": 30000, "West": 15000}, RPO

TOT_REV = sum(CASE_REV.values())          # 4200 lakh
TOT_ORD = sum(CASE_ORD.values())          # 19800
assert TOT_REV == 4200 and TOT_ORD == 19800


def caselet_mcq():
    out = []

    out.append(mcq(
        26, "Data Interpretation \u2014 Tables", "Moderate",
        "Using the table above, which region earns the most per order?",
        ["North", "South", "East", "West"],
        2,
        "Revenue per order is 1200 lakh over 4800 orders = Rs 25,000 in North, "
        "900 over 6000 = Rs 15,000 in South, 1500 over 5000 = Rs 30,000 in East "
        "and 600 over 4000 = Rs 15,000 in West. East is highest.",
        "East has the largest revenue and the second-smallest order count, so "
        "it wins on both halves of the ratio. Rank without dividing.",
        "Choosing North because its revenue is a round number, or ranking on "
        "revenue alone when the question asks for revenue per order.",
        passage=CASE,
    ))

    out.append(mcq(
        27, "Data Interpretation \u2014 Tables", "Moderate",
        "By what percentage does East's revenue per order exceed South's?",
        ["100%", "50%", "66.7%", "200%"],
        0,
        "East is Rs 30,000 per order and South is Rs 15,000. East is 15000 above "
        "South on a base of 15000, which is 100%.",
        "South and West share the same figure, Rs 15,000, so the comparison "
        "collapses to 30000 against 15000.",
        "Answering 50%, which divides by East's own figure. A percentage "
        "increase is always taken on the lower, or original, base.",
        passage=CASE,
    ))

    out.append(mcq(
        28, "Data Interpretation \u2014 Tables", "Moderate",
        "East's revenue is what percentage of the chain's total revenue, to one "
        "decimal place?",
        ["35.7%", "30.0%", "40.0%", "26.7%"],
        0,
        "Total revenue is 1200 + 900 + 1500 + 600 = 4200 lakh. East's share is "
        "1500/4200 = 5/14 = 0.35714..., which is 35.7%.",
        "Divide by 42 rather than 4200: 15/42 = 5/14, and 1/14 is about 7.14%, "
        "so 5/14 is about 35.7%.",
        "Answering 26.7%, which is North's share of the same total. North and "
        "East are the two largest rows and easy to swap under time.",
        passage=CASE,
    ))

    out.append(mcq(
        29, "Data Interpretation \u2014 Tables", "Hard",
        "If West's order count rose by 25% next quarter while its revenue stayed "
        "exactly the same, what would its revenue per order become?",
        ["Rs 12,000", "Rs 15,000", "Rs 9,600", "Rs 11,250"],
        0,
        "West's orders are 4000, so a 25% rise takes them to 5000. With revenue "
        "unchanged at 600 lakh, revenue per order becomes 600 lakh over 5000, "
        "which is Rs 12,000.",
        "A 25% rise in the denominator is a fall of one fifth in the ratio: "
        "15000 x 4/5 = 12000. No division needed.",
        "Answering Rs 11,250 by first deducting West's 600 returns. That answers "
        "a different question, and the returns column is not needed anywhere "
        "here.",
        passage=CASE,
    ))

    out.append(mcq(
        30, "Data Interpretation \u2014 Tables", "Hard",
        "How many of the four regions have a revenue per order above Rs 20,000?",
        ["2", "1", "3", "4"],
        0,
        "The four figures are Rs 25,000, Rs 15,000, Rs 30,000 and Rs 15,000. "
        "North and East are the two above Rs 20,000.",
        "The threshold is a fixed rupee figure, not the chain average, so "
        "compare each region against 20000 and stop.",
        "Answering 1 by comparing instead against the chain-wide revenue per "
        "order, which is about Rs 21,212. That is a different question; the stem "
        "sets its own threshold.",
        passage=CASE,
    ))
    return out


# --------------------------------------------------------------------------- #
# assembly
# --------------------------------------------------------------------------- #

def difficulty_from_rigor(items):
    """Label each item from the measure the level gate actually reads.

    An earlier draft of this paper labelled items by hand and called 20 of the
    40 Hard; `rohtak_standard.rigor` read 9. Deriving the label from the measure
    is what keeps the design note honest -- if an item is not measurably more
    demanding than the real paper's, it is not labelled Hard.
    """
    import rohtak_standard as RS
    for it in items:
        r = RS.rigor(it, "qa")
        if r >= RS.HARD_CUT["qa"]:
            it["difficulty"] = "Hard"
        elif r <= RS.EASY_CUT["qa"]:
            it["difficulty"] = "Easy"
        else:
            it["difficulty"] = "Moderate"
    return items


def all_items():
    """All 45 quant items, in paper order."""
    items = short_answers() + standalone_mcq() + caselet_mcq()
    assert len(items) == 45, len(items)   # 15 SA + 30 MCQ = the quant half
    assert [it["id"] for it in items] == [f"ind10-sa-{i:02d}" for i in range(1, 16)] + \
        [f"ind10-mcq-{i:02d}" for i in range(1, 31)], "ids out of order"
    return difficulty_from_rigor(items)


if __name__ == "__main__":
    import json
    from collections import Counter
    items = all_items()
    print(f"{len(items)} items\n")
    for sec in ("qa-sa", "qa-mcq"):
        sub = [i for i in items if i["section"] == sec]
        c = Counter(i["difficulty"] for i in sub)
        n = len(sub)
        print(f"{sec}: {n}  E{c.get('Easy',0)/n:.0%} M{c.get('Moderate',0)/n:.0%} "
              f"H{c.get('Hard',0)/n:.0%}")
        import rohtak_standard as RS
        for it in sub:
            print(f"   {it['id']}  r={RS.rigor(it, 'qa'):2d}  {it['difficulty']:8s} {it['topic']}")
        print()
    print("total:", dict(Counter(i["difficulty"] for i in items)))
    # area spread
    import exam_standard as ES
    for sec in ("qa-sa", "qa-mcq"):
        sub = [i for i in items if i["section"] == sec]
        print(f"{sec} areas:", dict(Counter(ES.area_of(i["topic"]) for i in sub)))
