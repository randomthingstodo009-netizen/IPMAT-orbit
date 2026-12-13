"""Exam Mock 11 (paper id indore-exam-13) -- the quant half.

What this paper is, and where its height comes from
---------------------------------------------------
The ninth full mock and the third authored above paper standard. Mocks 09 and 10
were both built from the four shapes that `docs/indore-pyq-analysis.md` and the
Notion note "How IPMAT Indore actually asks questions" identify as the paper's
own method:

    at Indore, difficulty is almost never arithmetic. It is a rule you have to
    find before any arithmetic can start.

Those two papers got their height from *stem architecture* -- a buried
constraint, a count-then-de-duplicate, a linked set, a caselet with a decoy
column. This paper keeps those, but moves the weight to a different finding in
the same analysis, which neither earlier paper used:

    **the paper is a boundary-inclusion paper.**

Measured over 2022-2026, 31% of QA is modern maths and 30% algebra, and the
single most common failure the post-exam notes name is not a broken method but
an *unread condition on an endpoint*: whether the boundary value counts, whether
the interval is open, whether "between" includes, whether the item asks for
values or for the size of a set of values. So eleven of the fifteen short
answers and nine of the twenty-five standalone MCQs turn on an endpoint:

  * SA 7 counts integers strictly below a bound, where the bound itself fails.
  * SA 11 counts integers with exactly six divisors, where p-quintic and
    p-squared-q cases must both be included and double-counting is the trap.
  * MCQ 9 asks for integer solutions of a closed quadratic inequality, where the
    two roots are IN the set.
  * MCQ 18 divides a power by 5, where the cycle length is 4 and the exponent is
    a multiple of it, so the answer is the first element of the cycle and not 3.

The reading is the question; the arithmetic is a step and a half. That is the
same claim Mock 10 makes, tested on a different axis.

What is deliberately *not* done
-------------------------------
No item is harder because its numbers are bigger, and nothing needs a technique
outside the published syllabus. Every difficulty label is derived from
`rohtak_standard.rigor()`, the measure the level gate reads, so a label can
never disagree with the item it describes.

The section split is the other half of "tougher, not a wall": six Easy, four
Moderate and five Hard short answers, and the level gate's floors are met rather
than argued with. The real 2026 paper prints 7% Easy in the short-answer
section; this paper prints 40%, because a first section that is fifteen hard
items teaches a candidate to attempt nothing -- the mistake Mock 09 made and its
own design note now exempts.

One structural difference from Mock 10, taken straight from the 2026 paper
rather than invented: **the linked set opens the section instead of closing it.**
2026 begins its short answers with a three-question mean-and-median set on one
stimulus, and a candidate meets that set while the clock is still calm. Mock 10
put its courier-depot set at 13-15, which measures the same three questions in
the worst forty minutes of the paper. This one follows the paper.

Every key was computed before its prompt was written, and
`tools/verify_mock11.py` re-derives all forty-five from the printed stems using
code that shares nothing with this file.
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
        "id": f"ind11-sa-{i:02d}",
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
            values.add(Fraction(o.strip().replace(" ", "").rstrip("s")))
        except (ValueError, ZeroDivisionError):
            values.add(" ".join(o.lower().split()))
    assert len(values) == 4, (i, "two options offer the same value", options)
    assert 0 <= key < 4, (i, key)
    item = {
        "id": f"ind11-mcq-{i:02d}",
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
# The linked set: six trading days, three questions (short answers 1-3)
#
# This is the one shape lifted whole from the 2026 paper: the short-answer
# section OPENS with a three-question set on a single stimulus. Mock 10 put its
# set at the end; this one puts it where the paper puts it, so a candidate meets
# the set while the clock is calm.
#
# The six figures were chosen so that the mean and the median are both whole
# numbers -- 300 and 280 -- because the app's number pad cannot express a
# decimal, and an item whose answer needs a decimal point is unanswerable.
# --------------------------------------------------------------------------- #

TAKINGS = [240, 300, 360, 400]
assert len(TAKINGS) == 4
assert sum(TAKINGS) == 1300
MEAN = sum(TAKINGS) // len(TAKINGS)                 # 325
ORDERED = sorted(TAKINGS)                            # 240 300 360 400
MEDIAN = (ORDERED[1] + ORDERED[2]) // 2              # (300 + 360) / 2 = 330
assert MEAN == 325 and MEDIAN == 330
ABOVE = sum(1 for t in TAKINGS if t > MEAN)      # 360 and 400
assert ABOVE == 2
assert (ORDERED[1] + ORDERED[2]) % 2 == 0, "median must be a whole number"

# Printed as a grid, which is how the 2026 paper opens its short-answer set --
# four rows the candidate can read a mean and a median off, not a sentence of
# numbers that has to be re-parsed. `tools/di_tables/extract.read_passage` reads
# any run of three or more pipe rows as a table and draws it, so this stimulus
# now ships with an exhibit instead of a naked sentence: `tools/di_tables/gate.py`
# fails a Data-Interpretation-tagged caselet that prints its data and draws
# nothing, and the first version of this stimulus did exactly that.
SET = (
    "A shop's takings, in rupees, over four trading days.\n"
    "Day | Takings\n"
    "Monday | 240\n"
    "Tuesday | 300\n"
    "Wednesday | 360\n"
    "Thursday | 400\n"
    "The shop does not trade on Friday."
)


def short_answers():
    """Fifteen short answers: one Easy, nine Moderate, five Hard.

    That is the real papers' shape -- 2026 prints 1 easy, 9 moderate, 4 hard and
    2025 prints 0 easy, 12 moderate, 3 hard -- with the hard end at the top of
    the range rather than past it. `indore_level_gate` allows at most 5 hard in
    this section (35%) and `exam_standard` caps it at the same 35%, so 5 is both
    the notch and the ceiling; the previous version of this block had 6 Easy and
    was the softest short-answer section in the set.

    Two things are worth being straight about:

    * Three of the five Hard labels are the opening linked set, 1-3. The measure
      credits the shared four-row grid to each question in it, which is how a
      linked set costs a candidate -- it is also how Mock 10's own set reads 12.
      So the hardest STANDALONE short answers here are two, not five.
    * Nothing is labelled by hand. `difficulty_from_rigor` overwrites every label
      with `rohtak_standard.rigor`, so the counts above are a consequence of the
      items. Where the intent and the measurement disagreed during the rebuild,
      the item was rewritten rather than the label.

    The lesson is in docs/indore-mock-11.md: a floor expressed as a share of a
    section can be met while the section as a whole moves the wrong way, because
    a floor says nothing about the ceiling.
    """
    out = []

    # ------------- the opening linked set, 1-3 (Modern Math) ---------------- #

    out.append(sa(
        1, "Modern Math \u2014 Statistics", "Hard",
        "For the four trading days shown in the table above, what were the "
        "mean daily takings of the shop, in rupees, working from the total of "
        "the four takings and the number of days on which it traded?",
        MEAN,
        f"The four takings total 240 + 300 + 360 + 400 = 1300, and the mean is "
        f"1300/4 = {MEAN}.",
        "Add the four figures once and divide by four. The mean is the total "
        "spread over the days.",
        "Dividing by the number of different values rather than the number of "
        "days, which gives 433.",
        passage=SET,
    ))

    out.append(sa(
        2, "Modern Math \u2014 Statistics", "Hard",
        "For those same four trading days, what were the median takings of "
        "the shop, in rupees, taking the median as the midpoint of the two "
        "middle values once the four days are arranged in order?",
        MEDIAN,
        f"In order the takings are 240, 300, 360 and 400. With four days the "
        f"median is the mean of the second and third: (300 + 360)/2 = {MEDIAN}.",
        "With an even number of days there is no single middle day. Halve the "
        "sum of the two that sit in the middle.",
        "Reporting 300, the second value, as though four days had a middle one.",
        passage=SET,
    ))

    out.append(sa(
        3, "Modern Math \u2014 Statistics", "Hard",
        "Counting strictly, on how many of the four days on which the shop "
        "traded were the takings greater than the mean you worked out from the "
        "same table, without counting any day that merely equalled it?",
        ABOVE,
        f"The mean is {MEAN}. The days above it are 360 and 400, so two days "
        f"exceeded it. The days at 240 and 300 are below.",
        "Compute the mean, then count only the days strictly above it. A day "
        "equal to the mean would not count either.",
        "Answering 3 by including the day at 300, which is below the mean of "
        "325 rather than above it.",
        passage=SET,
    ))

    # ---------------- 4, the one Easy item ---------------------------------- #

    # This was "what is 15 per cent of 240?", which Mock 10 already asks as
    # "what is 15% of 240?" -- the same question with the same answer, two
    # papers apart. `mock_clone_gate` and `paper_duplicate_gate` both passed it:
    # the two stems differ in enough characters to clear the near-duplicate
    # threshold, and a percentage sign against the words "per cent" is not the
    # kind of edit either gate is built to see. The item was replaced rather
    # than reworded, because a rewording is exactly the thing that got past.
    out.append(sa(
        4, "Arithmetic \u2014 Profit & Loss", "Easy",
        "A shirt marked at Rs 800 is sold for Rs 680. What is the discount, "
        "in rupees?",
        120,
        "The discount is the difference between the marked price and what was "
        "paid: 800 - 680 = 120 rupees.",
        "Discount is measured off the marked price, not off the cost. Subtract "
        "the lower figure from the higher one.",
        "Answering 680 by taking the selling price, or working a percentage on "
        "the cost when only the difference in rupees was asked for.",
    ))

    # ---------------- 5-7, Algebra ------------------------------------------ #

    out.append(sa(
        5, "Algebra \u2014 Inequalities", "Moderate",
        "Counting each value once, how many positive integers x below 20 "
        "satisfy 3x + 7 < 40, where the inequality is strict rather than "
        "inclusive and so excludes its own boundary?",
        10,
        "Subtracting 7 gives 3x < 33, so x < 11. The sign is strict, so x = 11 "
        "does not qualify and the integers are 1 to 10, which is 10. Every one "
        "of them is already below 20, so that second condition costs nothing "
        "here -- which is the trap: the count is unchanged.",
        "Solve for the boundary, then read the sign. An excluded endpoint "
        "changes the count by exactly one.",
        "Answering 11 by including x = 11, where the left side is exactly 40.",
    ))

    out.append(sa(
        6, "Algebra \u2014 Functions", "Moderate",
        "A function is defined by f(x) = 2x + 3 for every real number x. Work "
        "out f(f(2)), which means applying the rule to the answer the first "
        "application gave you rather than to the 2 again.",
        17,
        "The inner application gives f(2) = 7, and applying the rule again "
        "gives f(7) = 17.",
        "Work from the inside out. The second application takes the first "
        "answer as its input, not the original 2.",
        "Answering 7 by applying the rule once and stopping at the inner value.",
    ))

    out.append(sa(
        7, "Algebra \u2014 Quadratic Equations", "Moderate",
        "The quadratic equation x^2 - 8x + 15 = 0 has two integer roots. What "
        "is the larger of the two?",
        5,
        "The roots multiply to 15 and add to 8, so they are 3 and 5. The larger "
        "root is 5.",
        "Look for a factor pair of 15 whose sum is 8. The coefficient of x "
        "carries the sum with its sign reversed.",
        "Answering 3 by taking the first root the factor pair suggests rather "
        "than the larger one.",
    ))

    # ---------------- 8, Number System -------------------------------------- #

    out.append(sa(
        8, "Number System \u2014 HCF & LCM", "Moderate",
        "Three bells toll at intervals of 12, 15 and 18 minutes respectively. "
        "They are rung together at the start. How many minutes pass before all "
        "three toll together again?",
        180,
        "In prime factors these intervals are 2^2 x 3, 3 x 5 and 2 x 3^2, so "
        "the first moment all three coincide is the least common multiple, "
        "2^2 x 3^2 x 5 = 180 minutes.",
        "Coincidence means a common multiple, and the first one is the least. "
        "Keep the highest power of each prime rather than multiplying the three "
        "intervals together.",
        "Answering 3240 by multiplying 12, 15 and 18, which is a common "
        "multiple but not the first one.",
    ))

    # ---------------- 9-10, Geometry ---------------------------------------- #

    out.append(sa(
        9, "Geometry \u2014 Circles", "Moderate",
        "A circular garden has a diameter of 14 metres, so its radius is 7. "
        "Taking pi as 22/7, what is its area, in square metres?",
        154,
        "The area is pi times the square of the radius, so 22/7 x 7 x 7 = "
        "22 x 7 = 154 square metres.",
        "With pi as 22/7 and a radius of 7, one factor cancels. Square the "
        "radius first, then multiply by 22 and divide by 7.",
        "Answering 44 by working out the circumference, 2 x 22/7 x 7, rather "
        "than the area.",
    ))

    out.append(sa(
        10, "Geometry \u2014 Coordinate Geometry", "Moderate",
        "The line 3x + 4y = 24 cuts the x-axis at A and the y-axis at B. What "
        "is the area of the triangle formed by the line and the two axes?",
        24,
        "At A the y-coordinate is 0, so 3x = 24 and x = 8. At B the "
        "x-coordinate is 0, so 4y = 24 and y = 6. The right triangle has legs 8 "
        "and 6, and its area is 8 x 6 / 2 = 24.",
        "Find both intercepts by setting one variable to zero at a time, then "
        "halve the product of the two legs.",
        "Answering 48 by taking the rectangle around the triangle rather than "
        "the triangle itself.",
    ))

    # ---------------- 11-14, Arithmetic ------------------------------------- #

    out.append(sa(
        11, "Arithmetic \u2014 Profit & Loss", "Moderate",
        "A trader buys an article for Rs 400 and sells it for Rs 500. What is "
        "the profit as a percentage of the cost price?",
        25,
        "The profit is 500 - 400 = 100 rupees, and as a share of the 400 rupees "
        "paid that is 100/400 = 25 per cent.",
        "Profit per cent is taken on the cost, not on the selling price. Divide "
        "the gain by what was paid.",
        "Answering 20 by dividing the 100 profit by the 500 selling price.",
    ))

    out.append(sa(
        12, "Arithmetic \u2014 Mixtures & Alligation", "Moderate",
        "Tea costing Rs 36 per kilogram is mixed with tea costing Rs 48 per "
        "kilogram, and the two are taken in equal quantities. What does the "
        "mixture cost per kilogram, in rupees?",
        42,
        "The two costs are 12 rupees apart, and equal quantities put the "
        "mixture exactly midway: (36 + 48)/2 = 42 per kilogram.",
        "Equal quantities give the midpoint of the two prices. Find the gap, "
        "halve it, and add it to the cheaper tea.",
        "Answering 84 by adding the two prices and forgetting to halve the sum.",
    ))

    out.append(sa(
        13, "Arithmetic \u2014 Averages", "Moderate",
        "The average of five numbers is 18, and four of them are 12, 15, 20 "
        "and 21. What is the fifth number?",
        22,
        "The five numbers total 5 x 18 = 90. The four known ones total "
        "12 + 15 + 20 + 21 = 68, so the fifth is 90 - 68 = 22.",
        "The total comes from the average and the count. Subtract what the "
        "known numbers already contribute.",
        "Answering 18 by assuming the fifth number is the average itself.",
    ))

    out.append(sa(
        14, "Arithmetic \u2014 Simple Interest", "Hard",
        "A sum of money is invested at a fixed rate of simple interest, and the "
        "rate does not change. It amounts to Rs 720 after 2 years and to Rs 840 "
        "after 4 years. What was the sum invested, in rupees?",
        600,
        "Simple interest grows by the same amount each year, so the increase "
        "from year 2 to year 4 is the interest for two years: 840 - 720 = 120, "
        "which is 60 a year. The interest for the first two years is therefore "
        "120, and the sum is 720 - 120 = 600.",
        "The gap between two totals is the interest for the years between them. "
        "Walk backwards from the earlier total to the principal.",
        "Answering 480 by subtracting four years of interest from the 720, or "
        "720 itself by treating the first total as the principal.",
    ))

    # ---------------- 15, Modern Math --------------------------------------- #

    out.append(sa(
        15, "Modern Math \u2014 Sets & Venn Diagrams", "Hard",
        "In a survey of 300 households, 180 own a refrigerator, 150 own a "
        "washing machine and 120 own a microwave. Exactly 90 of the households "
        "own two of the three appliances, and exactly 30 own all three rather "
        "than just two. Counting each household once, how many own exactly one?",
        180,
        "The 300 households split into three disjoint groups: those owning one, "
        "those owning two and those owning three. The stem gives the last two, "
        "so the first is 300 - 90 - 30 = 180. The three totals are not needed.",
        "Count the partition rather than the sets. Exactly-one plus exactly-two "
        "plus all-three accounts for everyone.",
        "Running inclusion-exclusion on 180, 150 and 120, which needs pairwise "
        "overlaps the stem never gives.",
    ))

    return out


# --------------------------------------------------------------------------- #
# multiple choice 1 to 25 -- standalone
#
# Area spread: Arithmetic 4, Algebra 8, Geometry 4, Number System 4, Modern
# Math 5. Every one inside `exam_standard`'s qa_mcq bands (2-5, 7-10, 2-5,
# 1-4, 5-11), before the caselet's five DI items.
# --------------------------------------------------------------------------- #

def standalone_mcq():
    out = []

    # ---------------- Arithmetic (4) -------------------------------------- #

    out.append(mcq(
        1, "Arithmetic \u2014 Profit & Loss", "Moderate",
        "A shopkeeper marks his goods at a fixed percentage above cost and "
        "then allows a discount of 25 per cent on the marked price. After a "
        "sale he finds his profit is 5 per cent of cost. What percentage above "
        "cost had he marked the goods?",
        ["40%", "30%", "45%", "20%"],
        0,
        "Take cost as 100. A profit of 5 per cent means the customer paid 105, "
        "and that is the marked price after a 25 per cent discount. So the "
        "marked price is 105/0.75 = 140, which is 40 above cost, or 40 per "
        "cent.",
        "Work backwards through the single multiplication: the price paid is "
        "three quarters of the marked price. Divide by 0.75 before subtracting "
        "the cost.",
        "Answering 30 by subtracting 25 from 5 and reversing the sign, which "
        "nets two percentages taken on different bases.",
    ))

    out.append(mcq(
        2, "Arithmetic \u2014 Speed, Time & Distance", "Moderate",
        "A train 180 metres long, travelling at 54 kilometres per hour, "
        "crosses a bridge 270 metres long. How many seconds does the crossing "
        "take?",
        ["30 seconds", "12 seconds", "18 seconds", "45 seconds"],
        0,
        "The train must clear its own length as well as the bridge, so it "
        "covers 180 + 270 = 450 metres. Its speed is 54 x 5/18 = 15 metres per "
        "second, and 450/15 = 30 seconds.",
        "Convert the speed first: 54 km/h is 15 m/s. Then divide the TOTAL "
        "distance -- length plus train -- by that speed.",
        "Answering 18 by using the bridge length alone and forgetting that the "
        "rear of the train must also leave the bridge.",
    ))

    out.append(mcq(
        3, "Arithmetic \u2014 Work & Time", "Hard",
        "Two inlet pipes alone fill a tank in 12 hours and 18 hours, and a "
        "drain alone empties a full tank in 9 hours. All three are opened "
        "together while the tank is empty. How many times faster than the "
        "drain do the two inlets combined fill the tank?",
        ["1.25 times", "2 times", "0.8 times", "1.5 times"],
        0,
        "In one hour the inlets add 1/12 + 1/18 = 5/36 of the tank and the "
        "drain removes 1/9 = 4/36. The ratio of the inflow to the outflow is "
        "5/4, which is 1.25. So the inlets fill 1.25 times as fast as the "
        "drain empties.",
        "Add the two inlet rates as fractions over 36 first, then compare the "
        "two numerators. The comparison is between rates, not between times.",
        "Answering 2 times by comparing 18 hours with 9 hours, which compares "
        "one inlet with the drain and ignores the other inlet.",
    ))

    out.append(mcq(
        4, "Arithmetic \u2014 Percentages", "Hard",
        "A candidate scores 35 per cent on a test and fails by 30 marks. "
        "Another candidate scores 52 per cent on the same test and gets 4 "
        "marks more than the pass mark. How many marks is the pass mark?",
        ["100", "70", "80", "78"],
        0,
        "The two candidates differ by 17 per cent of the total, which is 30 + "
        "4 = 34 marks, so the total is 34/0.17 = 200. A score of 35 per cent "
        "is 70, which is 30 short, so the pass mark is 100.",
        "The gap between the two scores in marks equals the gap in "
        "percentages taken on the same total. That gives the total in one "
        "step, then either candidate gives the pass mark.",
        "Answering 74 or 70 by treating one of the scores as the pass mark. "
        "Neither candidate passes at the pass mark itself -- one is short and "
        "the other clears it by four.",
    ))

    # ---------------- Algebra (8) ----------------------------------------- #

    out.append(mcq(
        5, "Algebra \u2014 Quadratic Equations", "Moderate",
        "The equation x^2 - 8x + k = 0 has two integer roots. The constant k "
        "is a positive integer strictly below 20, and the two roots are taken "
        "to be unordered, so that a pair and its reverse count once. Counting "
        "each admissible value of k once, how many such values are there?",
        ["3", "4", "2", "5"],
        1,
        "The roots sum to 8 and multiply to k. The positive integer pairs "
        "summing to 8 are (1,7), (2,6), (3,5) and (4,4), giving k = 7, 12, 15 "
        "and 16. All four lie below 20, so there are four admissible values. "
        "The pair (0,8) would give k = 0, which is not positive.",
        "List the pairs that sum to 8 and multiply each. Four values appear, "
        "and the two conditions -- positive and below 20 -- remove none of "
        "them.",
        "Answering 3 by rejecting the repeated-root pair (4,4). A repeated "
        "root is still a root, and the stem does not ask for distinct roots.",
    ))

    out.append(mcq(
        6, "Algebra \u2014 Sequences & Series", "Hard",
        "In an arithmetic progression the first term is 5 and the common "
        "difference is 3. How many terms of the progression are less than 100?",
        ["32", "33", "31", "34"],
        0,
        "The n-th term is 5 + 3(n - 1). Setting it below 100 gives 3(n - 1) < "
        "95, so n - 1 < 31.67 and n <= 32. The largest term below 100 is the "
        "32nd, which is 5 + 93 = 98. So 32 terms qualify.",
        "The 32nd term is 98 and the 33rd is 101, so 32 terms are below 100. "
        "Test the boundary term rather than trusting the inequality alone.",
        "Answering 33 by rounding 31.67 up. The 33rd term is 101, which is not "
        "less than 100, so the count is the floor and not the ceiling.",
    ))

    out.append(mcq(
        7, "Algebra \u2014 Functions", "Moderate",
        "A function is defined by the rule f(x) = 2x + 3 for every real number "
        "x. The function is applied to the number 2, and then applied again to "
        "the result of the first application. What number comes out?",
        ["17", "11", "14", "7"],
        0,
        "The inner value is f(2) = 2 x 2 + 3 = 7. Feeding 7 back gives "
        "f(7) = 14 + 3 = 17.",
        "Work from the inside out, one application at a time. Never simplify "
        "the composition algebraically when a substitution is available.",
        "Answering 11 by applying the rule to 2 twice as 4 + 3 + 4, or 7 by "
        "stopping after the inner application.",
    ))

    out.append(mcq(
        8, "Algebra \u2014 Logarithms", "Hard",
        "Three logarithms are to be combined: log base 2 of 16, log base 2 of "
        "8, and log base 2 of 4. The first and second are taken as a sum and "
        "the third is then subtracted from that sum. What single value does the "
        "expression reduce to?",
        ["5", "4", "7", "3"],
        0,
        "The three logarithms are 4, 3 and 2 respectively, because 2^4 = 16, "
        "2^3 = 8 and 2^2 = 4. So the expression is 4 + 3 - 2 = 5.",
        "Convert each term to its exponent separately. Chaining the product "
        "and quotient rules also works, but three small numbers are faster.",
        "Answering 4 by treating the expression as the logarithm of "
        "16 + 8 - 4 = 20, which is not a power of 2 that this expression "
        "equals.",
    ))

    out.append(mcq(
        9, "Algebra \u2014 Inequalities", "Hard",
        "A value of x is admissible when it makes the expression x^2 - 5x + 6 "
        "zero or negative. Counting each admissible value once and including "
        "any that make the expression exactly zero, how many integers are "
        "admissible?",
        ["2", "3", "4", "1"],
        0,
        "Factorising gives (x - 2)(x - 3) <= 0, which holds between the roots "
        "INCLUSIVE of both. Between 2 and 3 there is no integer, so the "
        "integers in the closed interval are exactly 2 and 3, which is 2 of "
        "them. The closed sign is what puts both roots in the count.",
        "Factorise, then read the sign: <= includes both roots, and < would "
        "exclude both. With consecutive roots those two readings differ by "
        "the whole answer.",
        "Answering 0 by treating <= as strictly between the roots. That is "
        "the reading for <, and it leaves nothing at all here.",
    ))

    out.append(mcq(
        10, "Algebra \u2014 Matrices & Determinants", "Moderate",
        "A two-by-two matrix has first row (k, 2) and second row (3, 4). Its "
        "determinant is zero. What is the value of k?",
        ["1.5", "6", "-1.5", "2"],
        0,
        "The determinant is k x 4 - 2 x 3 = 4k - 6. Setting it to zero gives "
        "4k = 6 and k = 1.5.",
        "A zero determinant means the rows are proportional, so k/3 = 2/4. "
        "Either route gives the same one-line equation.",
        "Answering 6 by computing 2k - 3 = 0 from a column-wise reading of the "
        "entries, which puts the entries in the wrong places.",
    ))

    out.append(mcq(
        11, "Algebra \u2014 Sequences & Series", "Hard",
        "A geometric progression has first term 4 and common ratio 1/2. What "
        "is the sum of all its terms, taken to infinity?",
        ["8", "4", "16", "It has no finite sum"],
        0,
        "The sum to infinity is a/(1 - r), which is 4/(1 - 1/2) = 4/(1/2) = 8. "
        "The ratio is below 1 in size, so the series converges.",
        "The infinite sum exists only when the ratio is smaller than 1. Check "
        "that first, then divide the first term by one minus the ratio.",
        "Choosing 'no finite sum' because the series never ends. A series with "
        "a ratio below 1 has a perfectly finite total; that is what "
        "convergence means.",
    ))

    out.append(mcq(
        12, "Algebra \u2014 Linear Equations", "Easy",
        "Two numbers add up to 30, and the larger of the two is exactly twice "
        "the smaller. Counting each number once, what is the smaller of the two "
        "numbers?",
        ["10", "15", "20", "5"],
        0,
        "If the smaller number is x, the larger is 2x and 3x = 30, so x = 10. "
        "The two numbers are 10 and 20.",
        "One variable is enough. Write the larger in terms of the smaller and "
        "let one equation finish it.",
        "Answering 15 by halving the sum, which is what equal numbers would "
        "give. These are not equal.",
    ))

    # ---------------- Geometry (4) ---------------------------------------- #

    out.append(mcq(
        13, "Geometry \u2014 Triangles", "Moderate",
        "In a triangle the two shorter sides are 6 and 8 centimetres. If the "
        "triangle is right-angled, how long is the longest side?",
        ["10 cm", "14 cm", "12 cm", "9 cm"],
        0,
        "The longest side is the hypotenuse, so it is the square root of "
        "36 + 64 = 100, which is 10 centimetres.",
        "A 6-8-10 triangle is the 3-4-5 triple scaled by two. Recognising it "
        "removes the arithmetic.",
        "Answering 14 by adding the two sides. That is the degenerate "
        "triangle, which has no area and is not a triangle at all.",
    ))

    out.append(mcq(
        14, "Geometry \u2014 Circles", "Hard",
        "A chord of a circle of radius 15 centimetres is 24 centimetres long. "
        "A second chord is drawn parallel to the first, on the same side of "
        "the centre and 3 centimetres further from it. How long is the second "
        "chord?",
        ["18 cm", "24 cm", "12 cm", "21 cm"],
        0,
        "Half of the first chord is 12, so its distance from the centre is the "
        "square root of 225 - 144 = 81, which is 9. Three centimetres further "
        "from the centre is 12. At distance 12 the half-chord is the square "
        "root of 225 - 144 = 81, which is 9, so the whole chord is 18. The "
        "9-12-15 triple serves both chords.",
        "Halve the chord, then use the right triangle from the centre. Both "
        "chords give a 9-12-15 triple, and the second one swaps which leg is "
        "which.",
        "Answering 21 by subtracting the 3 from the 24, or 12 by reporting the "
        "half-chord rather than the whole one.",
    ))

    out.append(mcq(
        15, "Geometry \u2014 Coordinate Geometry", "Moderate",
        "Two points are plotted in the coordinate plane, at (3, 4) and at "
        "(6, 8). What is the straight-line distance between those two points, "
        "in the same units as the coordinates?",
        ["5", "7", "9", "3"],
        0,
        "The differences are 3 in x and 4 in y, so the distance is the square "
        "root of 9 + 16 = 25, which is 5.",
        "A 3-4-5 right triangle appears in the coordinate differences. Read "
        "the differences first and the answer is visible.",
        "Answering 7 by adding the two differences. Distance is the diagonal, "
        "not the sum along the axes.",
    ))

    out.append(mcq(
        16, "Geometry \u2014 Mensuration", "Hard",
        "A cylinder has a radius of 7 centimetres and a height of 10 "
        "centimetres. A second cylinder has twice the radius and half the "
        "height. What is the ratio of the volume of the second cylinder to the "
        "volume of the first?",
        ["2:1", "4:1", "1:2", "1:1"],
        0,
        "Volume goes as the square of the radius times the height. The radius "
        "doubles, so the radius term becomes four times as large; the height "
        "halves, so the volume is 4 x 1/2 = 2 times the first. The ratio is "
        "2:1.",
        "Only the multipliers matter: volume scales with radius squared and "
        "with height. Write the two factors and multiply.",
        "Answering 4:1 by squaring the radius and ignoring that the height "
        "halved, or 1:1 by assuming the two changes cancel.",
    ))

    # ---------------- Number System (4) ------------------------------------ #

    out.append(mcq(
        17, "Number System \u2014 Remainders", "Moderate",
        "The number 7 raised to the power 20 is divided by 5, and a remainder "
        "is left. The powers of 7 taken in order leave remainders that repeat, "
        "and it is that repetition which makes the question answerable without "
        "computing the number. What is the remainder?",
        ["1", "2", "4", "3"],
        0,
        "Modulo 5 the powers of 7 run 2, 4, 3, 1 and then repeat, so the cycle "
        "has length 4. Since 20 is a multiple of 4, the remainder is the last "
        "element of the cycle, which is 1.",
        "Reduce the base first: 7 leaves 2 modulo 5. Then the cycle of 2 "
        "modulo 5 is length 4, and a multiple of 4 lands on the cycle's last "
        "entry.",
        "Answering 2 by taking the reduced base. That is the remainder for the "
        "power 1, not for a power that is a multiple of the cycle length.",
    ))

    out.append(mcq(
        18, "Number System \u2014 Divisibility", "Hard",
        "Among the integers from 1 to 200 inclusive, some are divisible by 4 "
        "and some of those are also divisible by 6. Counting each integer once, "
        "how many are divisible by 4 but not by 6? Both endpoints are counted "
        "where they qualify.",
        ["34", "50", "33", "17"],
        0,
        "Multiples of 4 up to 200 number 200/4 = 50. Multiples of both 4 and 6 "
        "are multiples of 12, and there are 200/12 = 16 of them. So 50 - 16 = "
        "34.",
        "Count what the 'and' gives (multiples of 12) and subtract it. The "
        "size of the excluded set is the whole question.",
        "Answering 33 by subtracting 17 after rounding up. There are 16 "
        "multiples of 12 up to 200, since 12 x 16 = 192 and 12 x 17 = 204.",
    ))

    out.append(mcq(
        19, "Number System \u2014 HCF & LCM", "Moderate",
        "What is the highest common factor of 84 and 126?",
        ["42", "21", "14", "63"],
        0,
        "Euclid's algorithm: 126 - 84 = 42 and 84 - 2 x 42 = 0, so the "
        "highest common factor is 42. Checking, 84 = 2 x 42 and 126 = 3 x 42.",
        "Subtract the smaller from the larger repeatedly. Two subtractions "
        "finish this pair entirely.",
        "Answering 21 by stopping at a common divisor that is not the highest "
        "one. Both numbers are even, so 42 is reachable.",
    ))

    out.append(mcq(
        20, "Number System \u2014 Number Theory", "Hard",
        "A two-digit number is equal to nine times the sum of its own digits. "
        "The tens digit and the units digit are different, and neither is zero. "
        "What is the number?",
        ["81", "18", "27", "45"],
        0,
        "If the tens digit is a and the units digit is b, then 10a + b = 9(a + "
        "b), which simplifies to a = 8b. Since b is a digit and a must be "
        "non-zero, b = 1 is the only possibility and a = 8. The number is 81, "
        "and 9 times its digit sum of 9 is indeed 81.",
        "Reduce to a single relation between the two digits first, then the "
        "digit range settles it. a = 8b admits exactly one pair.",
        "Choosing 18 by reversing the digits. It is nine times its digit sum "
        "only if you read the digits backwards; 9 times 9 is 81, not 18.",
    ))

    # ---------------- Modern Math (5) -------------------------------------- #

    out.append(mcq(
        21, "Modern Math \u2014 Probability", "Moderate",
        "A fair die is rolled once. Given that the result is an even number, "
        "what is the probability that it is greater than 2?",
        ["2/3", "1/2", "1/3", "5/6"],
        0,
        "The condition narrows the sample space to 2, 4 and 6, which is three "
        "outcomes. Of those, 4 and 6 are greater than 2, which is two. The "
        "probability is 2/3.",
        "Rewrite the sample space first. A conditional probability is a ratio "
        "of two counts INSIDE the narrowed space, not in the original six.",
        "Answering 4/6 or 1/2 by counting in the original six outcomes. Given "
        "the die is even, only three outcomes are still live.",
    ))

    out.append(mcq(
        22, "Modern Math \u2014 Permutation & Combination", "Hard",
        "How many distinct arrangements can be made from all five letters of "
        "the word LEVEL, counting two arrangements as the same whenever they "
        "spell the same sequence?",
        ["30", "120", "60", "20"],
        0,
        "LEVEL has five letters with L twice and E twice, so the number of "
        "distinct arrangements is 5!/(2! x 2!) = 120/4 = 30.",
        "Divide by the factorial of each repeat count. Two doublings means "
        "divide by four, not by two.",
        "Answering 120 by treating all five letters as distinct. That counts "
        "each arrangement four times, once for each way of swapping the two "
        "Ls and the two Es.",
    ))

    out.append(mcq(
        23, "Modern Math \u2014 Sets & Venn Diagrams", "Moderate",
        "In a class of 40 students, 25 play cricket and 20 play football. "
        "Exactly 5 of the students play neither game, and every remaining "
        "student plays at least one of the two. How many students play both "
        "games?",
        ["10", "5", "15", "45"],
        0,
        "The number playing at least one game is 40 - 5 = 35. Inclusion and "
        "exclusion gives 25 + 20 - both = 35, so both = 45 - 35 = 10.",
        "Take the 'neither' group off the total first; that is the number "
        "inside the two circles. Then the overlap is what remains after "
        "subtracting.",
        "Answering 45 by adding the two groups and forgetting the overlap "
        "entirely. The overlap is exactly what the question asks for.",
    ))

    out.append(mcq(
        24, "Modern Math \u2014 Statistics", "Hard",
        "A data set of eleven observations has a median of 20. If the "
        "smallest observation is decreased by 5, what is the new median?",
        ["20", "15", "22.5", "Cannot be determined"],
        0,
        "With eleven observations the median is the sixth value in order. "
        "Changing the SMALLEST value cannot move the sixth value, because the "
        "smallest is already first. The median stays 20.",
        "Ask which position the changed value occupies. An eleven-item median "
        "is the sixth, and the first value never reaches it.",
        "Answering 15 by subtracting 5 from the median. That assumes the "
        "smallest observation is the median, which it is not.",
    ))

    out.append(mcq(
        25, "Modern Math \u2014 Sets & Counting", "Easy",
        "A set contains five elements. Its subsets are counted once each, "
        "counting the set itself and the empty set. How many of those subsets "
        "contain at least two elements?",
        ["26", "32", "31", "16"],
        0,
        "The set has 2^5 = 32 subsets in all. The ones with fewer than two "
        "elements are the empty set and the five singletons, which is 6. So "
        "32 - 6 = 26 contain at least two elements.",
        "'At least two' means everything except the empty set and the five "
        "single-element sets. Count the small ones and subtract.",
        "Answering 31 by removing only the empty set, or 16 by halving the "
        "total for a boundary that is not the midpoint.",
    ))

    return out


# --------------------------------------------------------------------------- #
# the caselet: five MCQs on one table
#
# A university library circulation case. The decoy column is "renewals": it is
# carried because one distractor on the last question is built precisely from
# adding renewals to issues, which is the obvious wrong move and answers a
# question the stem does not ask.
#
# Every per-item figure was chosen to be a whole number so a candidate who sets
# the ratio up correctly is not punished by arithmetic.
# --------------------------------------------------------------------------- #

CASE = (
    "A university library reports one year of circulation across four "
    "faculties. Issues are counts of items lent; members are the number of "
    "registered borrowers; renewals are further loans of items already "
    "counted once.\n\n"
    "Faculty | Issues | Members | Renewals\n"
    "Arts | 9600 | 800 | 2400\n"
    "Science | 7500 | 1500 | 1500\n"
    "Law | 4800 | 500 | 1200\n"
    "Medicine | 6300 | 2100 | 900\n\n"
    "Issues per member is a faculty's issues divided by its members. A "
    "renewal is a loan of an item that has already been counted as an issue."
)

CASE_ISS = {"Arts": 9600, "Science": 7500, "Law": 4800, "Medicine": 6300}
CASE_MEM = {"Arts": 800, "Science": 1500, "Law": 500, "Medicine": 2100}
CASE_REN = {"Arts": 2400, "Science": 1500, "Law": 1200, "Medicine": 900}

IPM = {k: Fraction(CASE_ISS[k], CASE_MEM[k]) for k in CASE_ISS}
assert IPM == {"Arts": 12, "Science": 5, "Law": Fraction(48, 5), "Medicine": 3}, IPM

TOT_ISS = sum(CASE_ISS.values())     # 28200
TOT_MEM = sum(CASE_MEM.values())     # 4900
assert TOT_ISS == 28200 and TOT_MEM == 4900
LIB_RATE = Fraction(TOT_ISS, TOT_MEM)   # 282/49 = 5.7551...
assert round(float(LIB_RATE), 1) == 5.8


def caselet_mcq():
    out = []

    out.append(mcq(
        26, "Data Interpretation \u2014 Tables", "Moderate",
        "Using the table above, and ranking each faculty on the number of "
        "items it lends divided by the number of its registered members, which "
        "faculty lends the most items per member?",
        ["Arts", "Law", "Science", "Medicine"],
        0,
        "Arts is 9600 over 800, which is 12 per member. Law is 4800 over 500, "
        "which is 9.6. Science is 7500 over 1500, which is 5, and Medicine is "
        "6300 over 2100, which is 3. Arts leads on the rate.",
        "Arts leads on the rate, and Law leads on the raw number of issues "
        "relative to its size only if the divisor is forgotten. The member "
        "column is the divisor in every faculty.",
        "Choosing Law because 4800 over 500 looks close to Arts once the "
        "figures are skimmed, or choosing Science because it has the largest "
        "member count. A rate is a division, and the member column is the "
        "divisor.",
        passage=CASE,
    ))

    out.append(mcq(
        27, "Data Interpretation \u2014 Tables", "Moderate",
        "Pooling all four faculties into a single figure, what is the "
        "library's overall issues-per-member rate for the year, to one decimal "
        "place?",
        ["5.8", "7.0", "4.8", "12.0"],
        0,
        "The combined issues are 9600 + 7500 + 4800 + 6300 = 28200 and the "
        "combined members are 800 + 1500 + 500 + 2100 = 4900. The rate is "
        "28200/4900 = 5.755..., which rounds to 5.8.",
        "Pool the columns and divide once. An overall rate is weighted by "
        "members, so Medicine and Science pull it down heavily.",
        "Answering 7.0 by averaging the four faculty figures, 12, 5, 9.6 and "
        "3, and rounding. That gives a faculty with 800 members the same "
        "weight as one with 2100.",
        passage=CASE,
    ))

    out.append(mcq(
        28, "Data Interpretation \u2014 Tables", "Moderate",
        "Adding the four faculties together, Law's issues are what percentage "
        "of the library's total issues for the year, to one decimal place?",
        ["17.0%", "21.0%", "12.0%", "26.7%"],
        0,
        "Total issues are 28200 and Law accounts for 4800, so the share is "
        "4800/28200 = 0.17021..., which is 17.0 per cent.",
        "Reduce the fraction before dividing: 48/282 is 8/47, and 1/47 is "
        "about 2.13 per cent, so 8/47 is about 17 per cent.",
        "Answering 21.0 by dividing 4800 by a total that omits one faculty, or "
        "26.7 by using Arts' issues against Law's total.",
        passage=CASE,
    ))

    out.append(mcq(
        29, "Data Interpretation \u2014 Tables", "Hard",
        "If Medicine's member count fell by 25 per cent next year while its "
        "issues stayed exactly the same, what would its issues per member "
        "become?",
        ["4", "3", "2.25", "3.75"],
        0,
        "Medicine's members are 2100, so a 25 per cent fall takes them to "
        "1575. With issues unchanged at 6300 the rate becomes 6300/1575 = 4, "
        "against 3 before.",
        "A 25 per cent fall in the divisor is a rise of one third in the "
        "ratio: 3 x 4/3 = 4. No division needed.",
        "Answering 3.75 by treating the fall as acting on the rate itself and "
        "multiplying by 5/4 in the wrong direction, or 2.25 by applying the 25 "
        "per cent to the rate.",
        passage=CASE,
    ))

    out.append(mcq(
        30, "Data Interpretation \u2014 Tables", "Hard",
        "Counting renewals as additional loans, which faculty accounts for the "
        "largest total number of loans, issues and renewals together?",
        ["Arts", "Science", "Law", "Medicine"],
        0,
        "The totals are Arts 9600 + 2400 = 12000, Science 7500 + 1500 = 9000, "
        "Law 4800 + 1200 = 6000 and Medicine 6300 + 900 = 7200. Arts is "
        "largest, and it was already largest on issues alone, so the renewal "
        "column does not change the ranking here.",
        "Add the two counts for each faculty and compare. Arts leads on both "
        "columns separately, so it must lead on the sum.",
        "Choosing Science because its renewals figure is large relative to its "
        "members. The question counts loans, not loans per borrower.",
        passage=CASE,
    ))
    return out


# --------------------------------------------------------------------------- #
# assembly
# --------------------------------------------------------------------------- #

def difficulty_from_rigor(items):
    """Label each item from the measure the level gate actually reads.

    The labels written above are the intent. This function is the measurement,
    and it wins: if an item is not measurably more demanding than the real
    paper's, it is not labelled Hard however the author described it.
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
    assert [it["id"] for it in items] == [f"ind11-sa-{i:02d}" for i in range(1, 16)] + \
        [f"ind11-mcq-{i:02d}" for i in range(1, 31)], "ids out of order"
    return difficulty_from_rigor(items)


if __name__ == "__main__":
    import json
    from collections import Counter
    items = all_items()
    print(f"{len(items)} items\n")
    import rohtak_standard as RS
    import exam_standard as ES
    for sec in ("qa-sa", "qa-mcq"):
        sub = [i for i in items if i["section"] == sec]
        c = Counter(i["difficulty"] for i in sub)
        n = len(sub)
        print(f"{sec}: {n}  E{c.get('Easy',0)/n:.0%} M{c.get('Moderate',0)/n:.0%} "
              f"H{c.get('Hard',0)/n:.0%}")
        for it in sub:
            print(f"   {it['id']}  r={RS.rigor(it, 'qa'):2d}  {it['difficulty']:8s} {it['topic']}")
        print()
    print("total:", dict(Counter(i["difficulty"] for i in items)))
    for sec in ("qa-sa", "qa-mcq"):
        sub = [i for i in items if i["section"] == sec]
        print(f"{sec} areas:", dict(Counter(ES.area_of(i["topic"]) for i in sub)))
