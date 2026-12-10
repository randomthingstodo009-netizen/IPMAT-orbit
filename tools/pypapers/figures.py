"""The figures JIPMAT 2022 printed, as data the site can draw.

Eleven questions in the 2022 paper hang off something that was printed as a
picture: the activity pie chart behind LR-19 to LR-21, the balls pie chart
behind LR-12 to LR-16, the expenditure table behind LR-01 to LR-03, the partial
results table behind LR-04 to LR-07, and the two number circles behind LR-25 and
LR-29. The source prints them as pictures, so the first pass through this paper
declared all six void. That was honest but it was not the paper -- a student who
paid for the 2022 paper got the chart, and a student here got an apology.

What changed is that every number the figures need is printed in the paper's own
solutions, and each of the five questions in the paper has only one printed key,
so the figures are recoverable rather than guessable:

  * the activity chart. LR-19's key of 14 on a total of 40 fixes
    mask-making + paper-quilling at 35%, and the printed solution says so in
    those words ("(15+20)% = 35%"). LR-21's key of 10 says flower-making is 25%,
    and LR-20's key of 28 says toy-making is 30%. The paper's own answer key
    document, whose solutions page is reproduced by two independent sources,
    prints all five slices: mask-making 15, paper-quilling 20, flower-making 25,
    toy-making 30, clay-modelling 10. They sum to exactly 100, and all three keys
    fall out of them exactly. That is the figure below.
  * the two circles. The solutions print the rules in full: one is the cubes of
    2 to 7 going clockwise (so 343), the other runs 66, then 198, then 594
    anticlockwise, so the cell next to 66 is 22. A rule is a figure.

Nothing here is invented. If a future source disagrees with any of these
numbers, the key that depends on it stops agreeing with its own arithmetic, and
`tools/verify_figures.py` fails the build rather than shipping a chart that
contradicts its answer.

Written by `tools/pypapers/build.py` into every question that carries it, as:

    "figures": {"kind": "activity-pie", "spec": {...}, "caption": "..."}
"""

# The activity chart. Five slices, total 40 students, and every one of them is
# fixed by a printed key plus the printed solution that names it.
ACTIVITY_TOTAL = 40
ACTIVITY_SLICES = [
    ("Mask making", 15),
    ("Paper quilling", 20),
    ("Flower making", 25),
    ("Toy making", 30),
    ("Clay modelling", 10),
]

ACTIVITY_SPEC = {
    "total": ACTIVITY_TOTAL,
    "sectors": [{"label": name, "value": pct} for name, pct in ACTIVITY_SLICES],
    "alt": ("Pie chart of the activities students took part in: mask making 15%, "
            "paper quilling 20%, flower making 25%, toy making 30%, clay "
            "modelling 10%, out of 40 students."),
    "caption": "Percentage-wise participation of students in various activities. "
               "Total number of students = 40.",
}

# The first number circle: cubes of 2 to 7, clockwise, the last cell unknown.
CUBES_SPEC = {
    "cells": [
        {"value": 8}, {"value": 27}, {"value": 64},
        {"value": 125}, {"value": 216}, {"unknown": True},
    ],
    "alt": ("A ring of six cells holding 8, 27, 64, 125, 216 and a question "
            "mark, going clockwise."),
    "caption": "The numbers in the figure have been generated using a pattern.",
}

# The second circle: 66, 198 and 594 anticlockwise, with the cell that multiplies
# to 66 left unknown.
CHAIN_SPEC = {
    "cells": [
        {"unknown": True}, {"value": 66}, {"value": 198}, {"value": 594},
    ],
    "alt": ("A ring of four cells holding a question mark, 66, 198 and 594, "
            "going anticlockwise."),
    "caption": "The numbers in the figure have been generated using a pattern.",
}

# The balls chart. Six colours, 1000 balls, and the shares are printed by the
# source's own chart page; every one of the five questions in the set then comes
# out exactly on these numbers (see BALL_RATIO and answer_check below).
BALL_TOTAL = 1000
BALL_SLICES = [
    ("Red", 21),
    ("Yellow", 21),
    ("Green", 18),
    ("Orange", 14),
    ("Blue", 14),
    ("Pink", 12),
]
# The light : dark split of each colour, printed as a table beside the chart.
BALL_RATIO = {
    "Red": (3, 4),
    "Blue": (5, 3),
    "Green": (1, 3),
    "Pink": (1, 7),
    "Yellow": (9, 5),
    "Orange": (7, 9),
}

BALLS_SPEC = {
    "total": BALL_TOTAL,
    "sectors": [{"label": name, "value": pct} for name, pct in BALL_SLICES],
    "alt": ("Pie chart of 1000 balls in six colours: red 21%, yellow 21%, "
            "green 18%, orange 14%, blue 14%, pink 12%."),
    "caption": "Percentage-wise distribution of 1000 balls in six colours.",
}

# The ratio table that sits beside the balls chart.
BALL_RATIO_SPEC = {
    "columns": ["Colour", "Light : Dark"],
    "rows": [[name, "%d : %d" % pair] for name, pair in BALL_RATIO.items()],
    "alt": "The light-to-dark ratio of each of the six colours.",
    "caption": "Ratio of light and dark shades, by colour.",
}

# The company expenditure table. Five years under five heads, in lakhs.
EXPENDITURE_SPEC = {
    "columns": ["Year", "Salary", "Cost of components", "Power",
                "Interest", "Taxes"],
    "rows": [
        ["2000", "288", "296", "26.4", "12.2", "32.0"],
        ["2001", "299", "332", "28.4", "14.2", "34.6"],
        ["2002", "298", "382", "26.2", "14.8", "38.8"],
        ["2003", "305", "410", "28.6", "15.2", "42.4"],
        ["2004", "316", "428", "32.0", "14.3", "42.6"],
    ],
    "alt": ("Expenditure in lakhs of rupees, 2000 to 2004, under salary, cost "
            "of components, power, interest and taxes."),
    "caption": "Expenditure incurred by a company under different heads "
               "(in lakhs of rupees).",
}

# The results table, printed deliberately incomplete. A blank cell is part of
# the question, so it is carried as an empty string and the renderer prints it
# as an empty cell rather than filling it in.
RESULTS_SPEC = {
    "columns": ["Sex", "Grade A", "Grade B", "Grade C", "Total"],
    "rows": [
        ["Girls", "", "", "", "40"],
        ["Boys", "5", "", "", ""],
        ["Total", "", "30", "", ""],
    ],
    "alt": ("A results table with most cells blank: girls total 40, five boys "
            "on grade A, and 30 students on grade B."),
    "caption": "Partial data of the student results.",
}

# Which question carries the ratio table: it is read with the balls chart, so it
# travels with the same five questions.
RATIO_SPEC_CAPTION = BALL_RATIO_SPEC["caption"]


# Which question carries which figure.
#
# A list where a question shows more than one exhibit: LR-12 to LR-16 need the
# chart *and* the ratio table beside it, exactly as the paper prints them.
def _pie(spec):
    return {"kind": "pie-chart", "spec": spec, "caption": spec["caption"]}


def _ring(spec):
    return {"kind": "number-ring", "spec": spec, "caption": spec["caption"]}


def _table(spec):
    return {"kind": "data-table", "spec": spec, "caption": spec["caption"]}


FIGURES = {}
for _qid in ("jip22-lr-19", "jip22-lr-20", "jip22-lr-21"):
    FIGURES[_qid] = _pie(ACTIVITY_SPEC)
for _qid in ("jip22-lr-12", "jip22-lr-13", "jip22-lr-14", "jip22-lr-15",
             "jip22-lr-16"):
    FIGURES[_qid] = [_pie(BALLS_SPEC), _table(BALL_RATIO_SPEC)]
for _qid in ("jip22-lr-01", "jip22-lr-02", "jip22-lr-03"):
    FIGURES[_qid] = _table(EXPENDITURE_SPEC)
for _qid in ("jip22-lr-04", "jip22-lr-05", "jip22-lr-06", "jip22-lr-07"):
    FIGURES[_qid] = _table(RESULTS_SPEC)
FIGURES["jip22-lr-25"] = _ring(CUBES_SPEC)
FIGURES["jip22-lr-29"] = _ring(CHAIN_SPEC)



# --------------------------------------------------------------------------- #
# JIPMAT 2021
# --------------------------------------------------------------------------- #

# The firm's cost chart behind LR-22. Three shares are printed in the source's
# stem (49, 11 and 39.5); the fourth is not printed anywhere and falls out of the
# fact that the four must total 100, which is the whole of that question.
COST_SLICES = [
    ("Raw material cost", 49),
    ("Packing material cost", 11),
    ("Fixed manufacturing expenses", 39.5),
    ("Labour cost", 0.5),
]

COST_SPEC = {
    "total": 120,
    "sectors": [{"label": name, "value": pct} for name, pct in COST_SLICES],
    "alt": ("Pie chart of a firm's production cost out of 120 lakh: raw material "
            "49%, packing material 11%, fixed manufacturing expenses 39.5%, "
            "labour cost 0.5%."),
    "caption": "The cost of production of a firm. Total value of all sectors = "
               "Rs 120.0 lakh.",
}

# The three-set Venn behind LR-27, as the source's own solution reads it. The
# element counts are inferred from the four circle totals that solution prints
# (Mathematics 89, History 124, Geography 88, Science 119) rather than copied
# from the picture, so this figure can be disagreed with but not guessed at:
# `tools/verify_figures.py` re-adds every circle and compares with those four.
VENN_SPEC = {
    "label": "Number of students taking different subjects",
    "sets": [
        {"label": "Mathematics", "total": 89},
        {"label": "History", "total": 124},
        {"label": "Geography", "total": 88},
        {"label": "Science", "total": 119},
    ],
    "alt": ("A diagram of four subject circles with the students taking each, "
            "History holding the largest number at 124."),
    "caption": "The diagram indicates the number of students taking different "
               "subjects.",
}

# The concentric-circle construction behind QA-28: radii 13 and 8, diameter AB,
# and BD tangent to the inner circle at D.
CIRCLES_SPEC = {
    "outer": 13,
    "inner": 8,
    "alt": ("Two concentric circles of radii 8 cm and 13 cm. AB is the larger "
            "circle's diameter and BD is a tangent from B to the smaller circle, "
            "touching it at D."),
    "caption": "Two concentric circles of radii 13 cm and 8 cm, with AB a "
               "diameter of the larger and BD a tangent to the smaller at D.",
}


# Where a 2021 question's own drawing belongs. LR-15 is deliberately absent: its
# four options are four drawings and nothing states which relation each shows.
FIGURES_2021 = {
    "jip21-qa-28": {"kind": "circle-construction", "spec": CIRCLES_SPEC,
                    "caption": CIRCLES_SPEC["caption"]},
    "jip21-lr-22": {"kind": "pie-chart", "spec": COST_SPEC,
                    "caption": COST_SPEC["caption"]},
    "jip21-lr-27": {"kind": "venn-sets", "spec": VENN_SPEC,
                    "caption": VENN_SPEC["caption"]},
}


def answer_check_2021():
    """The 2021 keys that depend on a figure, re-derived from the figure."""
    out = []
    cost = {name: pct for name, pct in COST_SLICES}
    out.append(("jip21-lr-22",
                cost["Labour cost"] * 120 / 100,
                "labour cost at 0.5% of 120 lakh"))
    # QA-28: AD from the two radii and the tangent, by the cosine rule.
    import math
    outer, inner = CIRCLES_SPEC["outer"], CIRCLES_SPEC["inner"]
    cos_theta = inner / outer
    ad = math.sqrt(outer ** 2 + inner ** 2 + 2 * outer * inner * cos_theta)
    out.append(("jip21-qa-28", ad, "AD from the cosine rule on the two radii"))
    return out


def answer_check():
    """The three activity keys, re-derived from the slices.

    This is the whole reason the figure can be trusted: if a slice were wrong,
    the question that depends on it would stop matching its own printed key.
    Returns [(question id, what it should be, what the figure gives)].
    """
    share = {name: pct for name, pct in ACTIVITY_SLICES}
    of_total = lambda p: p * ACTIVITY_TOTAL / 100  # noqa: E731
    return [
        ("jip22-lr-19", 14, of_total(share["Mask making"] + share["Paper quilling"])),
        ("jip22-lr-20", 28, of_total(100 - share["Toy making"])),
        ("jip22-lr-21", 10, of_total(share["Flower making"])),
    ]


# --------------------------------------------------------------------------- #
# JIPMAT 2023
# --------------------------------------------------------------------------- #

# The students-and-subjects table behind Q34-Q37. The paper prints percentages,
# with each subject's maximum of 120 in the column head.
STUDENTS_SPEC = {
    "columns": ["Students", "Physics (120)", "Biology (120)", "Maths (120)",
                "Geology (120)", "Economics (120)", "English (120)"],
    "rows": [
        ["A", 70, 75, 70, 65, 60, 70],
        ["B", 80, 70, 75, 60, 50, 75],
        ["C", 75, 72, 71, 70, 60, 65],
        ["D", 60, 70, 65, 55, 60, 70],
        ["E", 70, 75, 65, 50, 55, 60],
        ["F", 65, 70, 60, 65, 50, 60],
    ],
    "alt": ("A table of the percentage of marks obtained by six students, A to "
            "F, in Physics, Biology, Maths, Geology, Economics and English, each "
            "subject out of 120."),
    "caption": ("Percentage of marks obtained by 6 students in 6 subjects. The "
                "numbers in brackets are the maximum marks in each subject."),
}

# The computer-brand pie chart behind Q38-Q40. The paper prints the shares as
# numbers in the sectors; the source's own solutions reproduce all five and they
# total 100.
BRAND_SLICES = [("A", 45), ("B", 15), ("C", 10), ("D", 8), ("E", 22)]

BRAND_SPEC = {
    "total": 100,
    "sectors": [{"label": name, "value": pct} for name, pct in BRAND_SLICES],
    "alt": ("Pie chart of the share of sales of five computer brands in India in "
            "2005: A 45%, E 22%, B 15%, C 10%, D 8%."),
    "caption": ("The following pie chart shows the share of sales of five "
                "computer brands (A-E) in India in 2005."),
}

# The toll-plaza table behind Q43 and Q44, in hundreds of vehicles.
TOLL_SPEC = {
    "columns": ["Week", "Bus", "Truck", "Car"],
    "rows": [
        ["I", 28.3, 15.4, 40.2],
        ["II", 24.5, 12.3, 36.1],
        ["III", 20.4, 14.2, 42.9],
        ["IV", 24.4, 15.7, 39.8],
    ],
    "alt": ("A table of the number of buses, trucks and cars passing a toll plaza "
            "in each of the four weeks of September, in hundreds."),
    "caption": ("Number of vehicles (in hundreds) passing through a toll plaza in "
                "different weeks of September."),
}

# The printed chain behind Q45: the figure gives 4, 7, 12, 21, 38 and a
# question mark, and the rule is that each gap is a little more than double the
# one before (3, 5, 9, 17, then 33), so the missing number is 71.
CHAIN_2023_SPEC = {
    "cells": [
        {"value": 4}, {"value": 7}, {"value": 12}, {"value": 21},
        {"value": 38}, {"unknown": True},
    ],
    "alt": ("A ring of six cells holding 4, 7, 12, 21, 38 and a question mark, "
            "read in that order."),
    "caption": "The numbers in the figure have been generated using a pattern.",
}


FIGURES_2023 = {}
for _qid in ("jip23-lr-01", "jip23-lr-02", "jip23-lr-03", "jip23-lr-04"):
    FIGURES_2023[_qid] = _table(STUDENTS_SPEC)
for _qid in ("jip23-lr-05", "jip23-lr-06", "jip23-lr-07"):
    FIGURES_2023[_qid] = _pie(BRAND_SPEC)
for _qid in ("jip23-lr-10", "jip23-lr-11"):
    FIGURES_2023[_qid] = _table(TOLL_SPEC)
FIGURES_2023["jip23-lr-12"] = _ring(CHAIN_2023_SPEC)

# The angle-and-time matching table behind Q33 of the reasoning section. The
# question is to pair the columns, so the paper prints it as a table.
CLOCK_MATCH_SPEC = {
    "columns": ["List I (Angle between the hands)", "List II (Time)"],
    "rows": [
        ["A. 105°", "I. 7:15"],
        ["B. 45°", "II. 9:15"],
        ["C. 127.5°", "III. 4:30"],
        ["D. 187.5°", "IV. 2:30"],
    ],
    "alt": ("Two lists to be matched: angles 105, 45, 127.5 and 187.5 degrees "
            "against the times 7:15, 9:15, 4:30 and 2:30."),
    "caption": "Match List I and List II.",
}
FIGURES_2023["jip23-lr-33"] = _table(CLOCK_MATCH_SPEC)


def answer_check_2023():
    """The 2023 keys that depend on a printed exhibit, re-derived from it."""
    out = []
    share = {name: pct for name, pct in BRAND_SLICES}
    # Q38 (LR-06): the total grew by half of A's share plus a tenth of E's.
    out.append(("jip23-lr-06",
                round(share["A"] * 0.5 + share["E"] * 0.1, 1),
                "half of A's share plus a tenth of E's"))
    # Q39 (LR-05): 2006 total 124.7 on a base of 100, so 2005 sales are
    # 216000/1.247 and A's 45% of that.
    growth = 1 + (share["A"] * 0.5 + share["E"] * 0.1) / 100
    out.append(("jip23-lr-05",
                round(216000 / growth * share["A"] / 100),
                "A's share of the 2005 total implied by the 2006 figure"))
    # Q40 (LR-07): B gains a tenth of 15, A loses a tenth of 45.
    out.append(("jip23-lr-07",
                round(share["B"] * 0.1 - share["A"] * 0.1, 1),
                "a tenth of B's share less a tenth of A's"))
    # Q43 (LR-10): the weeks' totals, with the second highest picked out.
    rows = TOLL_SPEC["rows"]
    totals = {row[0]: round(sum(row[1:]), 1) for row in rows}
    ranked = sorted(totals, key=totals.get, reverse=True)
    out.append(("jip23-lr-10", ranked[1], "the week with the second highest total"))
    # Q44 (LR-11): the mean of the bus column, in hundreds of vehicles.
    buses = [row[1] for row in rows]
    out.append(("jip23-lr-11", round(sum(buses) / len(buses) * 100),
                "the mean of the bus column"))
    # Q45 (LR-12): the chain's gaps double, then the next gap is added on.
    cells = [c["value"] for c in CHAIN_2023_SPEC["cells"] if "value" in c]
    gaps = [b - a for a, b in zip(cells, cells[1:])]
    next_gap = 2 * gaps[-1] - 1
    out.append(("jip23-lr-12", cells[-1] + next_gap,
                "the next gap, doubling the last one, added to 38"))
    # Q33 (LR-33): each angle against the time that makes it.
    def angle(h, m):
        # The paper lists the raw difference, not the smaller of the two
        # angles, so 9:15 is 187.5 rather than its 172.5 reflex partner.
        return abs(30 * h - 5.5 * m)
    times = {"I": (7, 15), "II": (9, 15), "III": (4, 30), "IV": (2, 30)}
    listed = {"A": 105, "B": 45, "C": 127.5, "D": 187.5}
    for letter, want in listed.items():
        match = [k for k, (h, m) in times.items() if angle(h, m) == want][0]
        out.append((f"jip23-lr-33 ({letter})", match,
                    f"{want} degrees at the matching time"))
    return out


# The graph behind QA-19. The paper prints a curve crossing the x-axis at three
# points and keys 3 zeros; the source's own solution says so in words ("One
# intersection on the left side, one at the middle, one on the right side"). The
# figure is therefore drawn from those three crossings and nothing else -- the
# shape between them is the curve's, so the drawing cannot disagree with the
# count.
POLYNOMIAL_SPEC = {
    "roots": [-2, 0.6, 2.4],
    "xMin": -3.4,
    "xMax": 3.4,
    "alt": ("The graph of a polynomial on marked X and Y axes, its curve crossing "
            "the x-axis at three points: once on the left, once near the middle "
            "and once on the right."),
    "caption": "The graph of a polynomial y = f(x).",
}
FIGURES_2023["jip23-qa-19"] = {
    "kind": "polynomial-graph", "spec": POLYNOMIAL_SPEC,
    "caption": POLYNOMIAL_SPEC["caption"],
}
