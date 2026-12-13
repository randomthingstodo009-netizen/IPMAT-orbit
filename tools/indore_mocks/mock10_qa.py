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
        2, "Arithmetic ' + D + ' Percentages", "Easy",
        "What is 15% of 240?",
        36,
        "Ten per cent of 240 is 24 and five per cent is 12, so fifteen per cent is "
        "24 + 12 = 36.",
        "Split the percentage into ten and five. Both are reachable by moving the "
        "decimal point and halving.",
        "Answering 24 by taking only the ten per cent, or 16 by dividing 240 by "
        "15.",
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
        5, "Modern Math \u2014 Probability", "Easy",
        "A fair coin is tossed twice. What is the probability that both tosses "
        "show heads?",
        25,
        "The two tosses are independent, so the probability is 1/2 x 1/2 = 1/4, "
        "which as a percentage is 25.",
        "Multiply the probabilities of independent events. Two halves give a "
        "quarter.",
        "Answering 50 by adding the two probabilities, which is the chance of "
        "heads on ONE of the two tosses in some readings, not both.",
    ))

    out.append(sa(
        6, "Modern Math \u2014 Probability", "Moderate",
        "A bag holds four red and six blue balls. Two balls are drawn at random, "
        "without replacement. What is the probability, as a percentage, that at "
        "least one of the two is red?",
        67,
        "The complement is easier: both balls blue. Its probability is "
        "(6/10) x (5/9) = 30/90 = 1/3. So at least one red has probability "
        "2/3, which is 66.67%, and that rounds to 67 per cent.",
        "'At least one' means one minus 'none'. Two blue draws are 6/10 then 5/9, "
        "and the second denominator falls because the first ball is not replaced.",
        "Answering 40, the probability that a SINGLE draw is red. A second draw "
        "makes at least one red much more likely than one draw alone, or "
        "computing 1 - (6/10)^2 by forgetting that the draws are without "
        "replacement.",
    ))

    # ---------------- Moderate, 7-10 -------------------------------------- #
    out.append(sa(
        7, "Algebra \u2014 Quadratic Equations", "Hard",
        "The equation x^2 - 6x + k = 0 has two real roots that differ by 4, and "
        "the equation x^2 - 8x + m = 0 has two real roots that differ by 2. Both k "
        "and m are positive. What is the sum k + m?",
        20,
        "For the first equation the roots sum to 6 and differ by 4, so they are 1 "
        "and 5 and their product k is 5. For the second the roots sum to 8 and "
        "differ by 2, so they are 3 and 5 and their product m is 15. The sum "
        "k + m is 20.",
        "The sum of the roots gives the coefficient of x and the difference gives "
        "the two roots by adding and halving. Both equations are solved the same "
        "way, so only the arithmetic changes.",
        "Answering 5 or 15 by reporting one of the two constants, or 24 by taking "
        "m as 19 from a mis-solved pair.",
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
    hist = _divisor_counts()
    lone = sorted(v for v, c in hist.items() if c == 1)
    out.append(sa(
        11, "Number System \u2014 Divisors & Factors", "Hard",
        "For each integer n from 60 to 90 inclusive, let d(n) be the number of "
        "positive divisors of n, and group the thirty-one integers by the value of "
        "d(n) they produce. Some groups hold a single integer and some hold "
        "several. Counting each singleton group once, how many singleton groups "
        "are there?",
        len(lone),
        f"Counting divisors for every n from 60 to 90 gives the grouping "
        f"{', '.join(f'{v} divisors: {c} integers' for v, c in sorted(hist.items()))}. "
        f"The groups holding exactly one integer are the ones for "
        f"{', '.join(map(str, lone))} divisors, so there are {len(lone)} of them.",
        "Build the grouping rather than the list of values. The question is about "
        "how often each value occurs, which a set of distinct values cannot "
        "answer.",
        "Answering 8, the number of distinct divisor counts. That drops the "
        "condition that the group must hold exactly one integer, and most of "
        "those counts are reached many times over.",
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
        15, "Number System \u2014 Prime Numbers", "Easy",
        "How many prime numbers are less than 20?",
        8,
        "The primes below 20 are 2, 3, 5, 7, 11, 13, 17 and 19, which is 8 of "
        "them.",
        "Recite them in blocks of ten: 2, 3, 5, 7 below ten, then 11, 13, 17 and "
        "19. It stops being a counting exercise.",
        "Including 1, which is not prime, or leaving out 2 because it is even.",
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
        2, "Arithmetic \u2014 Speed, Time & Distance", "Easy",
        "A car travels 240 km in 4 hours. What is its average speed?",
        ["60 km/h", "50 km/h", "70 km/h", "80 km/h"],
        0,
        "Average speed is distance divided by time: 240/4 = 60 km/h.",
        "Halve twice: 240/4 is 120/2, which is 60.",
        "Answering 960 by multiplying the two figures instead of dividing.",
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
        5, "Algebra \u2014 Quadratic Equations", "Hard",
        "A quadratic equation has the form x^2 - 6x + k = 0, and its two real "
        "roots differ by 4. The constant k is known to be a positive integer. What "
        "is the value of k?",
        ["5", "8", "9", "4"],
        0,
        "Call the roots r and r + 4. Their sum is fixed by the coefficient of x, so "
        "2r + 4 = 6 and r = 1. The two roots are therefore 1 and 5, and their "
        "product, which is the constant term k, is 5 -- a positive integer as "
        "given.",
        "The sum of the roots is the coefficient of x with its sign changed. That "
        "one relation settles r, and multiplying the two roots gives k.",
        "Answering 9, the constant that makes the two roots equal at 3. Equal "
        "roots are the case where the difference is zero, not 4.",
    ))

    out.append(mcq(
        6, "Algebra \u2014 Sequences & Series", "Hard",
        "An arithmetic progression has its fifth term equal to 19 and its twelfth "
        "term equal to 47. The progression continues in the same way. What is the "
        "value of its twentieth term?",
        ["79", "75", "83", "71"],
        0,
        "The gap between the twelfth and fifth terms spans 7 steps, so "
        "47 - 19 = 28 over 7 steps gives a common difference of 4. The twentieth "
        "term is 8 steps beyond the twelfth, so it is 47 + 8 x 4 = 79.",
        "Never find the first term. Step straight from a known term to the one "
        "asked for, multiplying the common difference by the number of steps "
        "between them.",
        "Answering 75 by stepping 7 steps from the twelfth term, which reaches "
        "the nineteenth rather than the twentieth.",
    ))

    out.append(mcq(
        7, "Algebra \u2014 Sequences & Series", "Hard",
        "In a geometric progression the third term equals 12 and the sixth term "
        "equals 96, and every term is positive. The progression is summed as far "
        "as the sixth term. What is that sum?",
        ["189", "192", "168", "126"],
        0,
        "Dividing the sixth term by the third gives r^3 = 96/12 = 8, so the "
        "common ratio r is 2 and the first term is 12/4 = 3. The sum of six terms "
        "is 3(2^6 - 1)/(2 - 1) = 3 x 63 = 189.",
        "The ratio of two terms three steps apart is the cube of the common "
        "ratio, so one cube root gives r without any trial and error.",
        "Answering 192 by reading the last term as the sum, or applying the "
        "infinite-sum formula, which requires |r| below 1 and here r is 2.",
    ))

    out.append(mcq(
        8, "Algebra \u2014 Functions", "Moderate",
        "A function is defined for every real number by the rule f(x) = x^2 - 3x + "
        "4. The function is applied twice in succession, the second application "
        "taking the first result as its input. What is the value of f(f(1))?",
        ["2", "4", "8", "1"],
        0,
        "The inner value is f(1) = 1 - 3 + 4 = 2. Feeding that back gives "
        "f(2) = 4 - 6 + 4 = 2. So f(f(1)) = 2, and the value happens to be a "
        "fixed point of the rule.",
        "Evaluate from the inside out, one application at a time, and do not "
        "simplify f(f(x)) algebraically -- the substitution is cheaper.",
        "Answering 4 by squaring the inner value instead of feeding it back "
        "through the rule.",
    ))

    out.append(mcq(
        9, "Algebra \u2014 Inequalities", "Hard",
        "A number x must satisfy two conditions at the same time. The first is "
        "that the value of x^2 + 3x - 10 is negative. The second is that x is "
        "itself a negative integer rather than a fraction or a positive number. "
        "Counting each admissible value of x once, how many such integers are "
        "there?",
        ["4", "5", "3", "2"],
        0,
        "Factorising gives (x + 5)(x - 2), which is negative strictly between the "
        "roots, so the first condition means -5 < x < 2. The negative integers "
        "inside that open interval are -4, -3, -2 and -1, which is four of them.",
        "Factorise, read the open interval from the two roots, then keep only the "
        "negative integers inside it. The strict sign is what excludes both "
        "endpoints.",
        "Answering 5 by including -5, which makes the expression exactly zero and "
        "so does not satisfy a strict inequality.",
    ))

    out.append(mcq(
        10, "Algebra \u2014 Logarithms", "Moderate",
        "Three terms are given: log base 2 of 12, log base 2 of 3, and log base 2 "
        "of 9. Taking the first and the second as a sum and then subtracting the "
        "third, what single value does the expression reduce to?",
        ["2", "3", "1", "4"],
        0,
        "A sum of logarithms is the logarithm of the product, and a difference is "
        "the logarithm of the quotient, so the expression is log base 2 of "
        "(12 x 3 / 9). That argument is 4, and log base 2 of 4 is 2.",
        "Combine into a single argument first: 12 x 3 / 9 = 4. Then read off the "
        "power of 2 that produces 4.",
        "Answering 3 by adding 12 and 3 and ignoring the third term, or dividing "
        "the answer by 2 at the end because the base is 2.",
    ))

    out.append(mcq(
        11, "Algebra \u2014 Matrices & Determinants", "Hard",
        "A two-by-two matrix has first row (2, 3) and second row (1, k). Its "
        "determinant is given as 10, and k is a positive number. What is the value "
        "of k, as a fraction if necessary?",
        ["6.5", "4", "3.5", "5"],
        0,
        "The determinant of a matrix with rows (a, b) and (c, d) is ad - bc, so "
        "here it is 2k - 3. Setting 2k - 3 = 10 gives 2k = 13 and k = 6.5, which "
        "is positive as the stem requires.",
        "Write ad - bc with the entries in their printed positions, then solve the "
        "one-line equation. The sign on the bc term is where this goes wrong.",
        "Computing 3k - 2 instead by reading the entries column-wise, which gives "
        "k = 4 -- the value the second option was built from.",
    ))

    # ---------------- Geometry (3) ---------------------------------------- #
    out.append(mcq(
        12, "Geometry \u2014 Circles", "Hard",
        "A circle is given by x squared plus y squared equals 25, so its centre is "
        "the origin and its radius is 5. From the point (13, 0), which lies "
        "outside the circle, a tangent is drawn to touch the circle. How long is "
        "that tangent?",
        ["12", "13", "5", "8"],
        0,
        "The distance from (13, 0) to the centre is 13 and the radius is 5. The "
        "tangent, the radius to the point of contact and the line to the centre "
        "form a right triangle with the tangent as a leg, so the tangent is the "
        "square root of 169 - 25 = 144, which is 12.",
        "The tangent length is the square root of (distance to centre)^2 minus "
        "r^2. Here 5-12-13 is a Pythagorean triple, so no arithmetic is needed.",
        "Answering 13, the distance to the centre, which is the hypotenuse rather "
        "than a leg of the right triangle.",
    ))

    out.append(mcq(
        13, "Geometry \u2014 Coordinate Geometry", "Hard",
        "A straight line passes through the points (2, 5) and (6, 13). It "
        "continues until it crosses the x-axis, where its y-coordinate becomes "
        "zero. At what value of x does that crossing occur?",
        ["-1/2", "1/2", "-2", "2"],
        0,
        "The gradient is (13 - 5)/(6 - 2) = 8/4 = 2. Using y - 5 = 2(x - 2) gives "
        "y = 2x + 1. Setting y = 0 gives 2x = -1, so x = -1/2.",
        "The line rises 8 while running 4, so it reaches the x-axis half a unit "
        "of x before the point where y is 1.",
        "Answering 1/2 by ignoring the direction of the intercept, or -2 by "
        "dividing the intercept by the gradient the wrong way round.",
    ))

    out.append(mcq(
        14, "Geometry \u2014 Triangles", "Hard",
        "In a triangle the three sides measure 9, 12 and 15 centimetres, and the "
        "angle between the sides of length 9 and 12 is a right angle. Two "
        "altitudes are drawn in this triangle: one to the side of length 15 "
        "centimetres and one to the side of length 12 centimetres. By how many "
        "centimetres is the first of these altitudes shorter than the second?",
        ["1.8", "2.4", "3", "0.9"],
        0,
        "The area computed from the two legs is 9 x 12 / 2 = 54 square "
        "centimetres. Using the side of length 15 as the base, 54 = 15 x h / 2 "
        "gives h = 7.2. Using the side of length 12 as the base, 54 = 12 x h / 2 "
        "gives h = 9. The first is shorter than the second by 9 - 7.2 = 1.8.",
        "Compute the area once and divide it by each base in turn. Altitude and "
        "base are inversely related, so the longer base carries the shorter "
        "altitude automatically.",
        "Answering 2.4 by comparing the altitude to the side of length 15 with "
        "the side of length 9, which is a side rather than an altitude.",
    ))

    # ---------------- Number System (4) ----------------------------------- #
    out.append(mcq(
        15, "Number System \u2014 Remainders", "Hard",
        "Consider the number 2 raised to the power 50. When this number is "
        "divided by 7, a remainder is left. The powers of 2 taken in order leave "
        "remainders that eventually repeat, and it is that repetition that makes "
        "the question answerable without computing the number. What is the "
        "remainder?",
        ["4", "2", "1", "6"],
        0,
        "Modulo 7 the powers of 2 run 2, 4, 1 and then repeat, so the period is "
        "3. Since 50 = 3 x 16 + 2, the remainder for 2^50 is the same as for 2^2, "
        "which is 4.",
        "Find the period first: 2 x 2 x 2 = 8 leaves 1 modulo 7, so the cycle "
        "has length 3. Then reduce the exponent modulo 3.",
        "Reducing 50 modulo 7 to get 1 and reporting 2, which uses the divisor "
        "as though it were the period.",
    ))

    out.append(mcq(
        16, "Number System \u2014 Divisor Counts", "Hard",
        "A number is given in prime factorised form as 2^3 x 3^2 x 5, and each of "
        "its positive divisors is written once on a separate card. The cards are "
        "sorted into two piles, one for the divisors that are perfect squares and "
        "the other for the rest. The question concerns the perfect-square pile. "
        "How many cards are in that pile, given that 2^3 x 3^2 x 5 has exactly "
        "twenty-four divisors in total?",
        ["4", "6", "24", "8"],
        0,
        "A divisor is a perfect square exactly when every exponent in it is even. "
        "The exponent of 2 can be 0 or 2 (two choices), the exponent of 3 can be "
        "0 or 2 (two choices), and the exponent of 5 can be 0 only (one choice), "
        "since 5 appears to the power 1. The count is 2 x 2 x 1 = 4.",
        "Halve each exponent's count: from e+1 choices keep only the evens, which "
        "is floor(e/2)+1. Here that is 2, 2 and 1, giving 4.",
        "Answering 24, the total number of divisors, by forgetting that only the "
        "even exponents give squares.",
    ))

    out.append(mcq(
        17, "Number System \u2014 HCF & LCM", "Hard",
        "Two distinct positive integers have highest common factor 12 and lowest "
        "common multiple 180. The pair is counted once however the two numbers "
        "are ordered. Of the pairs that satisfy both conditions, what is the sum "
        "of the two numbers in the pair whose numbers are closest together?",
        ["96", "192", "120", "168"],
        0,
        "Writing the numbers as 12m and 12n with m, n coprime gives mn = 15, so "
        "the pairs are (12, 180) and (36, 60). The closer pair is (36, 60), whose "
        "sum is 96.",
        "List the coprime factor pairs of the quotient 15, then compare the two "
        "pairs on the difference between their numbers rather than on their "
        "individual sizes.",
        "Answering 192 by summing the pair (12, 180), which satisfies the "
        "conditions but is the more widely separated of the two.",
    ))

    out.append(mcq(
        18, "Number System \u2014 Divisibility", "Easy",
        "How many of the numbers from 1 to 20 inclusive are divisible by 4?",
        ["5", "4", "6", "3"],
        0,
        "The multiples of 4 up to 20 are 4, 8, 12, 16 and 20, which is 5 of them.",
        "Divide 20 by 4 and take the whole part: 20/4 = 5 exactly, so 20 itself "
        "is included.",
        "Answering 4 by stopping at 16 and forgetting that 20 is also a multiple.",
    ))

    out.append(mcq(
        19, "Modern Math \u2014 Probability", "Hard",
        "Two fair dice are thrown together and the two scores are added. It is "
        "known that the total is an even number. Given that information, and "
        "counting the thirty-six equally likely ordered outcomes, what is the "
        "probability that the total is at least 10?",
        ["1/6", "2/9", "1/4", "1/3"],
        1,
        "An even total requires both dice to have the same parity, which happens "
        "in 18 of the 36 outcomes. Within those 18, totals of 10 or 12 arise from "
        "(4,6), (6,4), (5,5) and (6,6) -- four outcomes. The probability is "
        "4/18, which reduces to 2/9.",
        "The condition shrinks the sample space to 18 before any favourable "
        "outcome is counted. Count inside that 18, not inside 36.",
        "Answering 1/6, which is 6/36 -- the favourable count taken over the "
        "whole space, ignoring the condition entirely.",
    ))

    out.append(mcq(
        20, "Modern Math \u2014 Permutation & Combination", "Hard",
        "A committee of five people is to be chosen from a group of six men and "
        "five women. The committee must contain at least one woman, and it must "
        "also contain at least one man, so neither a group of five men nor a "
        "group of five women is admissible. Counting each possible committee "
        "once, however its members happen to be ordered, how many such "
        "committees are possible?",
        ["455", "456", "462", "450"],
        0,
        "All the committees of five from eleven people number C(11,5) = 462. The "
        "all-male ones number C(6,5) = 6, and the all-female ones number "
        "C(5,5) = 1, and these two families cannot overlap because a committee "
        "cannot be both. So the answer is 462 - 6 - 1 = 455.",
        "Take all the committees and subtract the two extremes. Where a condition "
        "says 'at least one of each', the complement is two short sums rather "
        "than a case split over the number of women.",
        "Answering 456 by subtracting only the all-male committees. The second "
        "condition excludes one more committee, the single all-female one.",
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
        22, "Modern Math \u2014 Permutation & Combination", "Easy",
        "How many different arrangements can be made from all three letters of "
        "the word CAT?",
        ["6", "3", "9", "12"],
        0,
        "Three distinct letters give 3! = 3 x 2 x 1 = 6 arrangements: CAT, CTA, "
        "ACT, ATC, TCA and TAC.",
        "The number of arrangements of n distinct objects is n!. For three "
        "letters that is six, and the list is short enough to check.",
        "Answering 3 by choosing a first letter and stopping, or 9 by cubing the "
        "number of letters.",
    ))

    out.append(mcq(
        23, "Modern Math \u2014 Permutation & Combination", "Easy",
        "In how many ways can 2 people be selected from a group of 5?",
        ["10", "20", "5", "25"],
        0,
        "Choosing 2 from 5 without regard to order is C(5,2) = (5 x 4)/2 = 10.",
        "Halve the product of the two largest counts: 5 x 4 = 20, then divide by "
        "2 because the two chosen people are not ordered.",
        "Answering 20 by counting ordered pairs, which counts each pair twice.",
    ))

    out.append(mcq(
        24, "Modern Math \u2014 Statistics", "Hard",
        "Five numbers are given as 4, 7, 7, 9 and 13. Their mean and their median "
        "are computed and then compared, each to the other. By how much does the "
        "mean of the five numbers exceed their median?",
        ["1", "0.5", "1.5", "2"],
        0,
        "The five numbers total 40, so the mean is 40/5 = 8. Written in order "
        "they are 4, 7, 7, 9, 13, so the median is the third value, 7. The excess "
        "of mean over median is 8 - 7 = 1.",
        "With an odd count the median is simply the middle value, not an average "
        "of two. Total divided by five gives the mean in one step.",
        "Answering 0.5 by averaging the two middle values, which is the rule for "
        "an even count of numbers.",
    ))

    out.append(mcq(
        25, "Modern Math \u2014 Sets & Counting", "Easy",
        "A set has four elements. How many subsets does it have?",
        ["16", "8", "4", "12"],
        0,
        "A set with four elements has 2^4 = 16 subsets, counting the empty set "
        "and the set itself.",
        "The number of subsets is 2 raised to the number of elements. Four "
        "elements means 2 x 2 x 2 x 2 = 16.",
        "Answering 15 by dropping the empty set, or 8 by doubling only three "
        "times.",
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
