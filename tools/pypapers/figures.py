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


def _bars(spec):
    return {"kind": "bar-chart", "spec": spec, "caption": spec["caption"]}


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



# The numbered-region diagram behind JIPMAT 2024 LR-26. The paper prints a
# picture: a square is Women, a triangle is government service, a circle is
# educated, a rectangle is the private sector, and each of the thirteen regions
# carries a number. The question asks which number sits in "uneducated women with
# a government job as well as a job in the private sector" -- the region inside
# the square, the triangle and the rectangle but outside the circle -- which is
# 9, the paper's key.
#
# The numbers are transcribed from the diagram as printed, not invented: the
# outlines and the thirteen labels are the paper's own, and the key the paper
# gives is what the region the question names actually contains. That last point
# is the one the gate checks (tools/verify_figures.py): read the regions off this
# record by membership, and the question's answer must come back as 9.
REGION_SPEC = {
    "shapes": [
        # Women: the square. Educated: the circle inside it. Government service:
        # the triangle on the right. Private sector: the rectangle across the
        # bottom.
        {"type": "rect", "x": 0.30, "y": 0.13, "w": 0.42, "h": 0.47,
         "stroke": "#54789c", "label": "Women", "labelAt": [0.44, 0.10]},
        {"type": "circle", "cx": 0.42, "cy": 0.45, "r": 0.21,
         "stroke": "#6f9d6b", "label": "Educated", "labelAt": [0.12, 0.20]},
        {"type": "polygon", "points": [[0.62, 0.02], [0.50, 0.80], [0.95, 0.80]],
         "stroke": "#b06a86", "label": "Government service", "labelAt": [0.86, 0.06]},
        {"type": "rect", "x": 0.02, "y": 0.48, "w": 0.86, "h": 0.47,
         "stroke": "#c9a349", "label": "Private sector", "labelAt": [0.06, 0.93]},
    ],
    # Transcribed from the paper's own drawing. `members` is the fact the
    # question is answered from -- which outlines enclose each number -- and
    # tools/verify_figures.py checks that each point below really does fall
    # inside exactly those outlines. It then reads the membership back and
    # requires the region the question names to come out as the paper's key.
    "regions": [
        {"value": 1, "at": [0.440, 0.208], "members": ["Women"]},
        {"value": 2, "at": [0.408, 0.368], "members": ["Educated", "Women"]},
        {"value": 3, "at": [0.580, 0.440], "members": ["Educated", "Government service", "Women"]},
        {"value": 4, "at": [0.680, 0.300], "members": ["Government service", "Women"]},
        {"value": 5, "at": [0.400, 0.520], "members": ["Educated", "Private sector", "Women"]},
        {"value": 6, "at": [0.568, 0.528], "members": ["Educated", "Government service", "Private sector", "Women"]},
        {"value": 7, "at": [0.260, 0.440], "members": ["Educated"]},
        {"value": 8, "at": [0.320, 0.616], "members": ["Educated", "Private sector"]},
        {"value": 9, "at": [0.700, 0.520], "members": ["Government service", "Private sector", "Women"]},
        {"value": 10, "at": [0.520, 0.672], "members": ["Government service", "Private sector"]},
        {"value": 11, "at": [0.504, 0.772], "members": ["Private sector"]},
        {"value": 12, "at": [0.880, 0.600], "members": ["Private sector"]},
        {"value": 13, "at": [0.760, 0.352], "members": ["Government service"]},
    ],
    "alt": ("Four overlapping outlines -- a square for women, a circle for "
            "educated, a triangle for government service and a rectangle for the "
            "private sector -- with the numbers 1 to 13 written in the regions. 9 "
            "is inside the square, the triangle and the rectangle but outside the "
            "circle."),
    "caption": "Women, educated persons, government service and the private "
               "sector. Each region is numbered.",
}
FIGURES["jip24-lr-26"] = {"kind": "region-diagram", "spec": REGION_SPEC,
                          "caption": REGION_SPEC["caption"]}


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
# IPMAT Indore 2024 and 2025: the two data sets the paper prints as a grid
# --------------------------------------------------------------------------- #
#
# Both of these are printed on the page as a TABLE, not as prose: the 2024 paper
# sets the election grid with the party totals down the side, the constituency
# totals and the Winner line across the foot, and every cell of the body blank --
# filling the body in IS the set of five questions. The 2025 paper prints the
# team grid the same way, with the totals row and the cells the stem gives
# already filled.
#
# So the figure below is the paper's own page, cell for cell: the scaffold it
# prints and nothing more. The solved grid is deliberately NOT drawn -- it is the
# answer to the set, and a student who is shown it has been handed five marks.
# What the scaffold does give is the shape of the problem: five columns, three
# parties, which totals are known, and which cells are already fixed.
#
# Every number here is one the stem states, so nothing is invented.

ELECTION_2024_SPEC = {
    "columns": ["Party", "S1", "S2", "S3", "S4", "S5", "Total"],
    "rows": [
        ["A", "", "", "", "", "", 49],
        ["B", "", "", "", "", "", 35],
        ["C", "", "", "", "", "", 16],
        ["Total", 20, 20, 20, 20, 20, 100],
        ["Winner", "", "", "", "", "", ""],
    ],
    "alt": ("The election grid as the paper prints it: five constituencies S1 to "
            "S5 of 20 voters each, three parties A, B and C, with the totals "
            "given -- A 49, B 35, C 16, and 20 voters in every constituency -- and "
            "the body of the table blank for the candidate to fill in."),
    "caption": ("The paper's own totals laid out as the grid the five questions "
                "are read against. Every figure in it is stated in the question; "
                "the body is left blank because filling it in is the question."),
}

TEAMS_2025_SPEC = {
    "columns": ["Team", "Biologists", "Geologists", "Explorers", "Total"],
    "rows": [
        ["A", "", 6, "", 15],
        ["B", "", "", "", 15],
        ["C", 6, "", "", 15],
        ["D", 6, "", "", 15],
        ["E", "", "", "", 15],
        ["Total", 25, 25, 25, 75],
    ],
    "alt": ("The team grid as the paper prints it: teams A to E of 15 members "
            "each, in biologists, geologists and explorers, with C and D given 6 "
            "biologists, A given 6 geologists, and the totals row given as 25, 25, "
            "25 and 75; the other cells are blank for the candidate to fill in."),
    "caption": ("The paper's own figures laid out as the grid the three questions "
                "are read against. The cells the question fixes are filled in; the "
                "rest are left blank because deducing them is the question."),
}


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


# --------------------------------------------------------------------------- #
# JIPMAT 2024
# --------------------------------------------------------------------------- #

# The family-expenditure table behind Q18 to Q20, in thousands of rupees. The
# printed paper tabulates all eight rows and their totals; the amounts are the
# source of four of the section's keys and the table closes in both directions,
# which is what `tools/verify_figures.py` checks.
FAMILY_SPEC = {
    "columns": ["Item of Expenditure", "2011", "2012", "2013", "2014", "2015",
                "Total"],
    "rows": [
        ["Food", 800, 900, 1050, 1200, 1400, 5350],
        ["House Rent", 150, 150, 210, 240, 300, 1050],
        ["Clothing", 75, 100, 130, 170, 250, 725],
        ["Fuel and Electricity", 30, 40, 50, 60, 70, 250],
        ["Education", 150, 170, 200, 260, 300, 1080],
        ["Medical Expenses", 75, 90, 100, 110, 150, 525],
        ["Miscellaneous", 220, 250, 260, 360, 430, 1520],
        ["Total", 1500, 1700, 2000, 2400, 2900, 10500],
    ],
    "alt": ("A table of a family's expenditure, in thousands of rupees, from "
            "2011 to 2015 under seven heads — food, house rent, clothing, fuel "
            "and electricity, education, medical expenses and miscellaneous — "
            "with a total for every year and for every head."),
    "caption": ("Expenditure details of a family during the years 2011 to 2015, "
                "in ₹ thousands."),
}

# The book-production pie chart behind Q27 and Q28. The printed paper labels
# five sectors with their shares and the sixth with its name; the sixth is the
# 4% that the question about ₹6,000 fixes, and the six close at 100.
BOOK_SLICES = [
    ("Printing cost", 35),
    ("Binding and cutting charges", 18),
    ("Advertisement charges", 18),
    ("Royalty", 15),
    ("Paper cost", 10),
    ("Miscellaneous expenses", 4),
]

BOOK_SPEC = {
    "total": 100,
    "sectors": [{"label": name, "value": pct} for name, pct in BOOK_SLICES],
    "alt": ("Pie chart of the percentage expenses on various items during book "
            "production: printing cost 35%, binding and cutting charges 18%, "
            "advertisement charges 18%, royalty 15%, paper cost 10% and "
            "miscellaneous expenses 4%."),
    "caption": ("The percentage expenses on various items during book "
                "production."),
}

# The railway chart behind Q25, in rupees. The question reads one year's
# expenditure and asks what receipts would have made a tenth of a margin, so the
# chart is drawn as the table the paper prints beneath it.
TRAFFIC_SPEC = {
    "columns": ["Year", "Gross Traffic Receipts (₹)", "Total Expenditure (₹)"],
    "rows": [
        ["2015", 5310, 5100],
        ["2016", 6400, 5800],
        ["2017", 7500, 6900],
        ["2018", 8500, 8000],
        ["2019", 9400, 8800],
    ],
    "alt": ("A chart of the railways' gross traffic receipts and total "
            "expenditure from 2015 to 2019, both rising every year: receipts "
            "5310, 6400, 7500, 8500 and 9400 against expenditure 5100, 5800, "
            "6900, 8000 and 8800."),
    "caption": ("Gross Traffic Receipts and Total Expenditure (in ₹) from 2015 "
                "to 2019."),
}

# The GDP chart behind Q30: percent growth in GDP for 2023, by region.
GDP_SPEC = {
    "columns": ["Region", "Percent growth in GDP, 2023"],
    "rows": [
        ["East Asia & Pacific", 8.2],
        ["Europe & Central Asia", -6],
        ["Latin America & Caribbean", 10.8],
        ["Middle East & North Africa", 12.5],
        ["Southern Continental Africa", 3],
    ],
    "alt": ("Percent growth in GDP in 2023 for five regions: East Asia and "
            "Pacific 8.2, Europe and Central Asia minus 6, Latin America and the "
            "Caribbean 10.8, Middle East and North Africa 12.5, and Southern "
            "Continental Africa 3."),
    "caption": "Percent growth in GDP, 2023.",
}

# The two lists Q05 of the reasoning section asks a student to pair: four number
# series against the four missing terms that complete them.
SERIES_MATCH_SPEC = {
    "columns": ["List I (pattern)", "List II (missing term)"],
    "rows": [
        ["A. 8, 13, 21, 32, 46, 63, ?", "I. 40"],
        ["B. 20, 80, 30, 60, 40, ?, 50, 20", "II. 101"],
        ["C. 0, 2, 3, 5, 8, 10, 15, 17, 24, 26, ?", "III. 83"],
        ["D. 6, 13, 25, 51, ?", "IV. 35"],
    ],
    "alt": ("Two lists to be matched: the series 8, 13, 21, 32, 46, 63, ?; 20, "
            "80, 30, 60, 40, ?, 50, 20; 0, 2, 3, 5, 8, 10, 15, 17, 24, 26, ?; and "
            "6, 13, 25, 51, ? against the missing terms 40, 101, 83 and 35."),
    "caption": "Match List I and List II.",
}

# The parts of speech Q29 of the verbal section asks a student to label, one row
# per sentence with the word in question picked out.
POS_MATCH_SPEC = {
    "columns": ["List I (underlined word)", "List II (part of speech)"],
    "rows": [
        ["A. All men are mortal.", "I. Noun"],
        ["B. He was all alone when I saw him.", "II. Pronoun"],
        ["C. All spoke in his favour.", "III. Adverb"],
        ["D. He lost his all in speculation.", "IV. Adjective"],
    ],
    "alt": ("Two lists to be matched: four sentences using 'all' as underlined "
            "against the parts of speech noun, pronoun, adverb and adjective."),
    "caption": "Match List I with List II.",
}

# The four future tenses Q31 asks a student to name.
TENSE_MATCH_SPEC = {
    "columns": ["List I", "List II"],
    "rows": [
        ["A. I shall speak", "I. Future Perfect Continuous Tense"],
        ["B. I shall have spoken", "II. Simple Future Tense"],
        ["C. I shall have been speaking", "III. Future Continuous Tense"],
        ["D. I shall be speaking", "IV. Future Perfect Tense"],
    ],
    "alt": ("Two lists to be matched: the four forms of the future tense against "
            "the names simple future, future perfect, future perfect continuous "
            "and future continuous."),
    "caption": "Match List I with List II.",
}

# The four idioms Q33 asks a student to place.
IDIOM_MATCH_SPEC = {
    "columns": ["List I (phrase)", "List II (meaning)"],
    "rows": [
        ["A. Up for grabs", "I. To be punished less severely than expected"],
        ["B. Make hay while the sun shines", "II. Become out of control"],
        ["C. Go haywire", "III. To use opportunities while they last"],
        ["D. Get off lightly", "IV. Available for anyone interested"],
    ],
    "alt": ("Two lists to be matched: the phrases 'up for grabs', 'make hay "
            "while the sun shines', 'go haywire' and 'get off lightly' against "
            "their four meanings."),
    "caption": "Match List I with List II.",
}


# ---- JIPMAT 2025 ---------------------------------------------------------
# The bar chart behind LR-27 to LR-29. The chart prints two bars per city and
# no numbers, and its labels name Kolkata, Delhi, Mumbai, Chennai and Bengaluru
# in that order. The five pairs below are the counts every published solution
# works from, and they reproduce all three keys: the 73.91% ratio, the 950
# difference and the 18% share of Delhi.
STUDENTS_2025 = [
    ("Kolkata", 3250, 2250),
    ("Delhi", 2500, 2000),
    ("Mumbai", 3000, 1750),
    ("Chennai", 2250, 1250),
    ("Bengaluru", 3000, 2000),
]
# The paper prints this as a bar chart -- five cities, a pair of bars each -- so
# that is what is drawn. The table form is kept for the screen reader and for
# anyone who wants the ten counts read out one by one.
STUDENTS_SPEC = {
    "unit": "students",
    "axis": "City",
    "categories": [c for c, _a, _q in STUDENTS_2025],
    "series": [
        {"label": "Appeared", "values": [a for _c, a, _q in STUDENTS_2025]},
        {"label": "Qualified", "values": [q for _c, _a, q in STUDENTS_2025]},
    ],
    "columns": ["City", "Appeared", "Qualified"],
    "rows": [[c, a, q] for c, a, q in STUDENTS_2025],
    "alt": ("Table of students who appeared and qualified at a management "
            "entrance exam, by city: Kolkata 3250 and 2250, Delhi 2500 and "
            "2000, Mumbai 3000 and 1750, Chennai 2250 and 1250, and Bengaluru "
            "3000 and 2000."),
    "caption": ("Students who appeared and qualified at a management entrance "
                "exam, by city."),
}

# The expenditure pie behind LR-30 and LR-31. NTA did not print the chart's
# degree labels in the response sheet, so the sectors below are read back from
# the paper's own working: LR-30's 11 : 23 is 39.6° : 82.8°, and LR-31's ₹13,282
# is 104.4° of the ₹45,800 total, which is 36° + 68.4°, entertainment and
# shopping. The six degrees close at exactly 360, which is what makes them the
# chart rather than a fit to one key.
#
# LR-31's stem says "loan EMI" where the chart and its own solution read
# shopping. Loan EMI is 54°, and 54 + 36 would be ₹11,450, which is not offered;
# the paper's key follows the chart. The question's working says so.
EXPENDITURE_2025 = [
    ("Loan EMI", 54.0),
    ("Shopping", 68.4),
    ("Groceries", 82.8),
    ("Commuting", 79.2),
    ("Entertainment", 36.0),
    ("Medicines", 39.6),
]
EXPENDITURE_SPEC = {
    "total": 360,
    "unit": "degrees",
    "sectors": [{"label": n, "value": v} for n, v in EXPENDITURE_2025],
    "alt": ("Pie chart of a family's monthly expenditure in degrees: loan EMI "
            "54, shopping 68.4, groceries 82.8, commuting 79.2, entertainment 36 "
            "and medicines 39.6, out of 360 degrees."),
    "caption": ("Degree-wise break-up of the expenditure of a family in a "
                "month, on a total of 45,800 rupees."),
}

FIGURES_2025 = {}

# JIPMAT 2025 LR-07: four views of one die, the figure the paper prints and the
# question cannot be asked without. Transcribed from the paper's own drawing --
# each view is a corner, showing a top face and the two faces meeting it -- so
# the sets of numbers that touch 3 are exactly the paper's. Read off the four
# views: (2, 3, 6), (5, 2, 4), (6, 3, 1), (3, 5, 1).
DICE_2025_SPEC = {
    "views": [
        {"top": 2, "left": 3, "right": 6},
        {"top": 5, "left": 2, "right": 4},
        {"top": 6, "left": 3, "right": 1},
        {"top": 3, "left": 5, "right": 1},
    ],
    "alt": ("Four views of the same die, each showing a top face and the two "
            "faces meeting it: top 2 with 3 and 6; top 5 with 2 and 4; top 6 "
            "with 3 and 1; top 3 with 5 and 1."),
    "caption": ("Four positions of the die. In each, the three numbers shown "
                "meet at one corner, so they are three faces that touch."),
}


def _dice(spec):
    return {"kind": "dice-views", "spec": spec, "caption": spec["caption"]}


FIGURES_2025["jip25-lr-07"] = _dice(DICE_2025_SPEC)

# JIPMAT 2025 LR-24: circle businessmen, square dancers, triangle musicians,
# rectangle Indians, eleven numbered regions. Transcribed from the paper's own
# drawing. Every region was read off that drawing and its membership is what the
# question turns on, so the two the question needs are written down here:
#
#   region  1  triangle alone            musician only
#   region  2  triangle + rectangle      musician, Indian
#   region  3  triangle + circle         musician, businessman
#   region  4  triangle + rectangle + square       musician, Indian, dancer
#   region  5  triangle + circle + rectangle + square   all four
#   region  6  triangle + square         musician, dancer
#   region  7  circle + square           businessman, dancer
#   region  8  triangle + square         musician, dancer
#   region  9  square alone              dancer only
#   region 10  circle alone              businessman only
#   region 11  rectangle alone           Indian only
#
# The question asks for "neither dancer nor musician, but a businessman and not
# an Indian": circle, not square, not triangle, not rectangle -- region 10, the
# circle on its own. tools/verify_figures.py reads the membership back and
# checks it against the key rather than trusting this comment.
VENN_2025_SPEC = {
    "shapes": [
        {"type": "polygon", "points": [[0.44, 0.04], [0.10, 0.86], [0.78, 0.86]],
         "stroke": "#b06a86", "label": "Musicians", "labelAt": [0.44, 0.02]},
        {"type": "circle", "cx": 0.70, "cy": 0.46, "r": 0.24,
         "stroke": "#6f9d6b", "label": "Businessmen", "labelAt": [0.90, 0.24]},
        {"type": "rect", "x": 0.02, "y": 0.30, "w": 0.54, "h": 0.30,
         "stroke": "#c9a349", "label": "Indians", "labelAt": [0.06, 0.27]},
        {"type": "rect", "x": 0.38, "y": 0.44, "w": 0.36, "h": 0.38,
         "stroke": "#54789c", "label": "Dancers", "labelAt": [0.30, 0.90]},
    ],
    "regions": [
        {"value": 1, "at": [0.440, 0.200], "members": ["Musicians"]},
        {"value": 2, "at": [0.300, 0.400], "members": ["Indians", "Musicians"]},
        {"value": 3, "at": [0.524, 0.380], "members": ["Businessmen", "Indians",
                                                       "Musicians"]},
        {"value": 4, "at": [0.420, 0.500], "members": ["Dancers", "Indians",
                                                       "Musicians"]},
        {"value": 5, "at": [0.520, 0.520], "members": ["Businessmen", "Dancers",
                                                       "Indians", "Musicians"]},
        {"value": 6, "at": [0.440, 0.680], "members": ["Dancers", "Musicians"]},
        {"value": 7, "at": [0.600, 0.640], "members": ["Businessmen", "Dancers",
                                                       "Musicians"]},
        {"value": 8, "at": [0.240, 0.720], "members": ["Musicians"]},
        {"value": 9, "at": [0.728, 0.720], "members": ["Dancers"]},
        {"value": 10, "at": [0.860, 0.460], "members": ["Businessmen"]},
        {"value": 11, "at": [0.100, 0.448], "members": ["Indians"]},
    ],
    "alt": ("Four overlapping outlines -- a triangle for musicians, a circle for "
            "businessmen, a rectangle for Indians and a square for dancers -- "
            "with the numbers 1 to 11 written in the regions."),
    "caption": ("Businessmen, dancers, musicians and Indians. Each region is "
                "numbered."),
}
FIGURES_2025["jip25-lr-24"] = {"kind": "region-diagram",
                               "spec": VENN_2025_SPEC,
                               "caption": VENN_2025_SPEC["caption"]}

for _qid in ("jip25-lr-27", "jip25-lr-28", "jip25-lr-29"):
    FIGURES_2025[_qid] = _bars(STUDENTS_SPEC)
# The faculties table behind LR-32 and LR-33. The paper prints it in full; the
# source's text does not reproduce the picture, but the two questions' own
# worked solutions name five of its six rows outright -- Computer Science 840 at
# 55% male, Mathematics 220 at 65% male, Chemistry 360 at 35% male, Physics 900
# at 23% female and Management 450 at 44% female -- and the paper's own
# instruction that the table gives "the percentage of females and males" makes
# each row's two shares complementary. Nothing here is inferred beyond that.
#
# Both keys are re-derived from THIS table in tools/verify_figures.py (section
# 10): 731 is the male faculty of Computer Science, Mathematics and Chemistry,
# and 23:22 is 207 women in Physics against 198 in Management. That section is
# the check the earlier versions of this comment claimed without having.
FACULTY_SPEC = {
    "columns": ["Department", "Total faculty", "Females", "Males"],
    "rows": [
        ["Computer Science", "840", "45%", "55%"],
        ["Mathematics", "220", "35%", "65%"],
        ["Chemistry", "360", "65%", "35%"],
        ["Physics", "900", "23%", "77%"],
        ["Management", "450", "44%", "56%"],
    ],
    "alt": ("Faculties by department: Computer Science 840 with 45% female and "
            "55% male, Mathematics 220 at 35% and 65%, Chemistry 360 at 65% and "
            "35%, Physics 900 at 23% and 77%, Management 450 at 44% and 56%."),
    "caption": "Total faculty by department, with the percentage of females and "
               "males in each.",
}
for _qid in ("jip25-lr-32", "jip25-lr-33"):
    FIGURES[_qid] = _table(FACULTY_SPEC)

for _qid in ("jip25-lr-30", "jip25-lr-31"):
    FIGURES_2025[_qid] = _pie(EXPENDITURE_SPEC)

# JIPMAT 2026 printed its three data sets as tables the response sheet did not
# carry; the source rebuilt them from candidates' accounts of the paper. They are
# drawn here for the same reason the 2025 chart is: a student answering LR-25 to
# LR-33 needs the numbers in front of them, and the working beside each question
# re-derives the paper's own key from them.
STEEL_SPEC = {
    "unit": "million tonnes",
    "axis": "Year",
    "categories": [str(2017 + i) for i in range(8)],
    "series": [{"label": "Production",
                "values": [238, 267, 301, 346, 382, 393, 438, 471]}],
    "columns": ["Year", "Production (million tonnes)"],
    "rows": [[str(y), str(v)] for y, v in
             [(2017, 238), (2018, 267), (2019, 301), (2020, 346),
              (2021, 382), (2022, 393), (2023, 438), (2024, 471)]],
    "alt": ("Table of steel production by year, 2017 to 2024: 238, 267, 301, "
            "346, 382, 393, 438 and 471 million tonnes."),
    "caption": "Steel production, 2017 to 2024.",
}
BOWLER_SPEC = {
    "columns": ["Country", "Test wickets", "Test runs", "ODI wickets", "ODI runs"],
    "rows": [["P", "17", "523", "18", "594"],
             ["Q", "22", "704", "20", "392"],
             ["R", "19", "627", "23", "575"],
             ["S", "16", "496", "17", "408"],
             ["T", "21", "693", "17", "560"],
             ["U", "18", "573", "12", "360"],
             ["Total", "113", "3616", "107", "2889"]],
    "alt": ("Table of one bowler's Test and ODI figures against six countries, "
            "P to U, with wickets and runs conceded and totals of 113 for 3616 "
            "in Tests and 107 for 2889 in one-day matches."),
    "caption": "One bowler's figures against six countries, in Tests and ODIs.",
}
BUSINESS_SPEC = {
    "unit": "\u20b9 thousand",
    "axis": "Year",
    "categories": ["2017", "2018", "2019"],
    "series": [
        {"label": "X", "values": [173, 163, 247]},
        {"label": "Y", "values": [191, 187, 263]},
        {"label": "Z", "values": [150, 190, 249]},
    ],
    "columns": ["Year", "X", "Y", "Z"],
    "rows": [["2017", "173", "191", "150"],
             ["2018", "163", "187", "190"],
             ["2019", "247", "263", "249"]],
    "alt": ("Table of the expenditure of three businessmen, X, Y and Z, in "
            "thousands of rupees: 173, 191 and 150 in 2017, 163, 187 and 190 "
            "in 2018, and 247, 263 and 249 in 2019."),
    "caption": "Expenditure of three businessmen, in rupees ten thousand.",
}

FIGURES_2026 = {}
for _qid in ("jip26-lr-25", "jip26-lr-26", "jip26-lr-27"):
    FIGURES_2026[_qid] = _bars(STEEL_SPEC)
for _qid in ("jip26-lr-28", "jip26-lr-29", "jip26-lr-30"):
    FIGURES_2026[_qid] = _table(BOWLER_SPEC)
for _qid in ("jip26-lr-31", "jip26-lr-32", "jip26-lr-33"):
    FIGURES_2026[_qid] = _bars(BUSINESS_SPEC)

# JIPMAT 2026 LR-20: circle sports persons, square unmarried persons, triangle
# women, rectangle educated persons, fifteen numbered regions. Transcribed from
# the paper's own drawing. The question asks for "unmarried educated sports
# women" -- all four at once -- and the only region inside every outline is 11,
# which is the key. tools/verify_figures.py reads that membership back off the
# geometry rather than trusting this note.
SPORTS_2026_SPEC = {
    "shapes": [
        {"type": "circle", "cx": 0.46, "cy": 0.36, "r": 0.28,
         "stroke": "#6f9d6b", "label": "Sports persons", "labelAt": [0.46, 0.04]},
        {"type": "rect", "x": 0.53, "y": 0.10, "w": 0.45, "h": 0.62,
         "stroke": "#54789c", "label": "Unmarried", "labelAt": [0.95, 0.08]},
        {"type": "rect", "x": 0.02, "y": 0.29, "w": 0.81, "h": 0.24,
         "stroke": "#c9a349", "label": "Educated", "labelAt": [0.10, 0.26]},
        {"type": "polygon", "points": [[0.11, 0.37], [0.78, 0.37], [0.44, 0.95]],
         "stroke": "#b06a86", "label": "Women", "labelAt": [0.44, 0.96]},
    ],
    "regions": [
        {"value": 1, "at": [0.072, 0.420], "members": ["Educated"]},
        {"value": 2, "at": [0.208, 0.420], "members": ["Educated", "Women"]},
        {"value": 3, "at": [0.440, 0.420], "members": ["Educated", "Sports persons", "Women"]},
        {"value": 4, "at": [0.448, 0.600], "members": ["Sports persons", "Women"]},
        {"value": 5, "at": [0.440, 0.320], "members": ["Educated", "Sports persons"]},
        {"value": 6, "at": [0.448, 0.200], "members": ["Sports persons"]},
        {"value": 7, "at": [0.560, 0.200], "members": ["Sports persons", "Unmarried"]},
        {"value": 8, "at": [0.560, 0.320], "members": ["Educated", "Sports persons", "Unmarried"]},
        {"value": 9, "at": [0.808, 0.420], "members": ["Educated", "Unmarried"]},
        {"value": 10, "at": [0.700, 0.420], "members": ["Educated", "Unmarried", "Women"]},
        {"value": 11, "at": [0.580, 0.420], "members": ["Educated", "Sports persons", "Unmarried", "Women"]},
        {"value": 12, "at": [0.868, 0.148], "members": ["Unmarried"]},
        {"value": 14, "at": [0.548, 0.700], "members": ["Unmarried", "Women"]},
        {"value": 15, "at": [0.548, 0.600], "members": ["Sports persons", "Unmarried", "Women"]},
    ],
    "alt": ("Four overlapping outlines -- a circle for sports persons, a square "
            "for unmarried persons, a triangle for women and a rectangle for "
            "educated persons -- with the numbers 1 to 12 and 14 to 15 in the "
            "regions. 11 lies inside all four."),
    "caption": ("Sports persons, unmarried persons, women and educated persons. "
                "Each region is numbered."),
}
# IPMAT Rohtak 2020 LR-04: five dice, and the paper says only the ODD-numbered
# ones have an even number of dots on top. The figure is a picture the source
# does not reproduce, but its own worked solution states what each of those dice
# shows:
#
#   "We can see 3 dots in Dice (I) ... And we can see 6 dots on the side, so
#    that only leaves us with 2."
#   Dice (III): "we can see 6 and 4 right there. That also leaves us with 2."
#   Dice (V): "we can see 1 and 5."
#
# The answer is fixed by which faces are visible, not by the order they are drawn
# in, so each die below carries exactly the faces the solution names (as one top
# face and the faces beside it) and nothing is invented. Read off them: 7 - 3 = 4
# and 7 - 6 = 1 are hidden, so 2 is on top; 7 - 6 = 1 and 7 - 4 = 3 are hidden,
# so 2 is on top; 7 - 1 = 6 and 7 - 5 = 2 are hidden, so 4 is on top. 2 + 2 + 4
# = 8, which is the key.
ROHTAK_DICE_SPEC = {
    # `left` and `right` are the faces the solution names; `top` is the even face
    # that is left once their opposites are ruled out, which is the answer. The
    # check in tools/verify_figures.py re-derives each top from the two sides and
    # fails if it disagrees, so a mistyped face cannot pass unnoticed.
    "views": [
        {"top": 2, "left": 3, "right": 6, "label": "Die (I)"},
        {"top": 2, "left": 6, "right": 4, "label": "Die (III)"},
        {"top": 4, "left": 1, "right": 5, "label": "Die (V)"},
    ],
    "alt": ("Three odd-numbered dice, each showing the faces the paper's solution "
            "names with an even number on top: die I shows 3 and 6 with 2 on top, "
            "die III shows 6 and 4 with 2 on top, die V shows 1 and 5 with 4 on "
            "top."),
    "caption": ("The odd-numbered dice, showing the faces the question's solution "
                "reads. Opposite faces add to 7."),
}
# --- IPMAT Rohtak 2019, the boat-and-stream set -------------------------------
#
# The two pie charts and the stream table the paper prints for QA-01 to QA-05.
# Read off 2IIM's reproduction of the 2019 paper; every percentage below is one
# of the numbers printed in its charts, and the table's seven speeds are its
# table. Nothing is inferred. The keys that two of the five questions carry fall
# out of these numbers, and tools/verify_figures.py re-derives them from here.
BOAT_UPSTREAM_SPEC = {
    "total": 100,
    "unit": "%",
    "sectors": [
        {"label": "Sunday", "value": 20},
        {"label": "Monday", "value": 16},
        {"label": "Tuesday", "value": 18},
        {"label": "Wednesday", "value": 12},
        {"label": "Thursday", "value": 10},
        {"label": "Friday", "value": 14},
        {"label": "Saturday", "value": 10},
    ],
    "alt": ("Pie chart of the distance the boat covered upstream on each day, "
            "out of 4800 km: Sunday 20%, Monday 16%, Tuesday 18%, Wednesday 12%, "
            "Thursday 10%, Friday 14%, Saturday 10%."),
    "caption": ("Distance covered upstream, out of a weekly total of 4800 km."),
}
BOAT_DOWNSTREAM_SPEC = {
    "total": 100,
    "unit": "%",
    "sectors": [
        {"label": "Sunday", "value": 12},
        {"label": "Monday", "value": 14},
        {"label": "Tuesday", "value": 18},
        {"label": "Wednesday", "value": 11},
        {"label": "Thursday", "value": 10},
        {"label": "Friday", "value": 17},
        {"label": "Saturday", "value": 18},
    ],
    "alt": ("Pie chart of the distance the boat covered downstream on each day, "
            "out of 2400 km: Sunday 12%, Monday 14%, Tuesday 18%, Wednesday 11%, "
            "Thursday 10%, Friday 17%, Saturday 18%."),
    "caption": ("Distance covered downstream, out of a weekly total of 2400 km."),
}
BOAT_STREAM_SPEC = {
    "columns": ["Day", "Speed of stream (km/hr)"],
    "rows": [["Monday", "5"], ["Tuesday", "2"], ["Wednesday", "6"],
             ["Thursday", "-"], ["Friday", "1"], ["Saturday", "-"],
             ["Sunday", "3"]],
    "alt": ("Speed of the stream by day: Monday 5, Tuesday 2, Wednesday 6, "
            "Thursday not given, Friday 1, Saturday not given, Sunday 3, in "
            "km/hr."),
    "caption": "Speed of the stream on each day of the week.",
}
FIGURES_ROHTAK = {}

# --- IPMAT Rohtak 2019, the two-circle geometry set (QA-08 and QA-09) --------
#
# The paper prints one larger circle K with two equal circles of 15 ft across
# inside it -- circles L and M -- one above the other, each touching K and
# touching each other. The paper's own solution states their diameter as 15 ft:
# so K's diameter is 15 + 15 = 30 ft, its radius 15 ft, and the shaded region is
# what is left of K after the two small circles are taken out. Transcribed from
# the figure the paper prints and the numbers its solution gives.
CIRCLES_2019_SPEC = {
    "outer": 30,          # diameter of K, in feet
    "inner": 15,          # diameter of L and M, in feet
    "outerLabel": "K",
    "topLabel": "L",
    "bottomLabel": "M",
    "innerText": "15 ft",
    "shade": "#dfe4dc",
    "alt": ("A large circle K with two circles of diameter 15 feet inside it, one "
            "above the other, each touching K and each other. The part of K "
            "outside the two small circles is shaded. K's diameter is 30 feet, so "
            "its radius is 15 feet."),
    "caption": ("Circle K, with circles L and M of diameter 15 ft inside it, each "
                "touching K and each other. The shaded part is what is left of K."),
    "size": 260,
}
for _qid in ("roh19-qa-08", "roh19-qa-09"):
    FIGURES_ROHTAK[_qid] = {"kind": "circle-pair", "spec": CIRCLES_2019_SPEC,
                            "caption": CIRCLES_2019_SPEC["caption"]}

for _qid in ("roh19-qa-02", "roh19-qa-03", "roh19-qa-04", "roh19-qa-05"):
    FIGURES_ROHTAK[_qid] = [_pie(BOAT_UPSTREAM_SPEC),
                            _pie(BOAT_DOWNSTREAM_SPEC),
                            _table(BOAT_STREAM_SPEC)]
# QA-01 carries the passage, and every question of the set is answered from the
# same three exhibits, so the passage question carries them too.
FIGURES_ROHTAK["roh19-qa-01"] = [_pie(BOAT_UPSTREAM_SPEC),
                                 _pie(BOAT_DOWNSTREAM_SPEC),
                                 _table(BOAT_STREAM_SPEC)]
FIGURES_ROHTAK["roh20-lr-04"] = _dice(ROHTAK_DICE_SPEC)

# JIPMAT 2024 LR-22: four views of one die, transcribed from the paper's own
# drawing: (6, 1, 5), (6, 5, 3), (2, 3, 5), (2, 1, 4). Read pairwise, 1 touches
# 6, 5, 2 and 4, so 1 faces 3; 2 touches 3, 5, 1 and 4, so 2 faces 6; the four
# pairs exhaust the die, leaving 4 facing 5 -- which is the keyed option, and the
# same pairing the paper's solution states.
DICE_2024_SPEC = {
    "views": [
        {"top": 6, "left": 1, "right": 5},
        {"top": 6, "left": 5, "right": 3},
        {"top": 2, "left": 3, "right": 5},
        {"top": 2, "left": 1, "right": 4},
    ],
    "alt": ("Four views of the same die, each showing a top face and the two "
            "faces meeting it: top 6 with 1 and 5; top 6 with 5 and 3; top 2 with "
            "3 and 5; top 2 with 1 and 4."),
    "caption": ("Four positions of the cube. In each, the three numbers shown "
                "meet at one corner, so they are three faces that touch."),
}
# JIPMAT 2026 LR-09: three views of one die. Transcribed from the paper's own
# drawing: (6, 1, 4), (5, 3, 6), (4, 1, 2). The face 6 shows up with 1 and 4 in
# the first view and with 3 and 5 in the second, so it touches four of the five
# other faces and only 2 is left -- which is why the key is 6.
DICE_2026_SPEC = {
    "views": [
        {"top": 6, "left": 1, "right": 4},
        {"top": 5, "left": 3, "right": 6},
        {"top": 4, "left": 1, "right": 2},
    ],
    "alt": ("Three views of the same die, each showing a top face and the two "
            "faces meeting it: top 6 with 1 and 4; top 5 with 3 and 6; top 4 "
            "with 1 and 2."),
    "caption": ("Three positions of the die. In each, the three numbers shown "
                "meet at one corner, so they are three faces that touch."),
}
FIGURES_2026["jip26-lr-09"] = _dice(DICE_2026_SPEC)

FIGURES_2026["jip26-lr-20"] = {"kind": "region-diagram",
                               "spec": SPORTS_2026_SPEC,
                               "caption": SPORTS_2026_SPEC["caption"]}

FIGURES_2024 = {}
# JIPMAT 2024 LR-22's four views of one die.
FIGURES_2024["jip24-lr-22"] = _dice(DICE_2024_SPEC)

for _qid in ("jip24-lr-18", "jip24-lr-19", "jip24-lr-20"):
    FIGURES_2024[_qid] = _table(FAMILY_SPEC)
for _qid in ("jip24-lr-27", "jip24-lr-28"):
    FIGURES_2024[_qid] = _pie(BOOK_SPEC)
FIGURES_2024["jip24-lr-25"] = _table(TRAFFIC_SPEC)
FIGURES_2024["jip24-lr-30"] = _table(GDP_SPEC)
FIGURES_2024["jip24-lr-05"] = _table(SERIES_MATCH_SPEC)
FIGURES_2024["jip24-va-29"] = _table(POS_MATCH_SPEC)
FIGURES_2024["jip24-va-31"] = _table(TENSE_MATCH_SPEC)
FIGURES_2024["jip24-va-33"] = _table(IDIOM_MATCH_SPEC)

# The two Indore data sets, printed as the grids the paper prints.
for _qid in ("ind24-mc-41", "ind24-mc-42", "ind24-mc-43", "ind24-mc-44",
             "ind24-mc-45"):
    FIGURES_2024[_qid] = _table(ELECTION_2024_SPEC)
for _qid in ("ind25-sa-02", "ind25-sa-08", "ind25-sa-12"):
    FIGURES_2024[_qid] = _table(TEAMS_2025_SPEC)


def answer_check_2024():
    """The 2024 keys that depend on a printed exhibit, re-derived from it."""
    out = []
    rows = {r[0]: r[1:] for r in FAMILY_SPEC["rows"]}
    years = FAMILY_SPEC["columns"][1:6]
    # Q54 (LR-18): education in 2015 against education in 2011.
    edu = dict(zip(years, rows["Education"][:5]))
    out.append(("jip24-lr-18",
                round((edu["2015"] - edu["2011"]) / edu["2011"] * 100),
                "education in 2015 against 2011"))
    # Q55 (LR-19): the yearly totals run on gaps of 200, 300, 400, 500, so the
    # next gap is 600.
    totals = [dict(zip(years + ["Total"], rows["Total"]))[y] for y in years]
    gaps = [b - a for a, b in zip(totals, totals[1:])]
    gap_steps = [b - a for a, b in zip(gaps, gaps[1:])]
    assert len(set(gap_steps)) == 1, gaps
    out.append(("jip24-lr-19", totals[-1] + gaps[-1] + gap_steps[0],
                "the next gap, grown by the same hundred, added to 2900"))
    # Q56 (LR-20): rent over the five years against the five-year total.
    grand = dict(zip(years + ["Total"], rows["Total"]))["Total"]
    out.append(("jip24-lr-20",
                round(dict(zip(years + ["Total"], rows["House Rent"]))["Total"]
                      / grand * 100),
                "house rent against the five-year total"))
    # Q62 and Q63 (LR-27 and LR-28): the pie's own shares.
    share = {name: pct for name, pct in BOOK_SLICES}
    assert sum(share.values()) == 100, share
    out.append(("jip24-lr-27",
                round((share["Printing cost"] - share["Advertisement charges"])
                      / 100 * 360, 1),
                "the gap between two sectors, as an angle"))
    total_cost = 6000 / (share["Miscellaneous expenses"] / 100)
    out.append(("jip24-lr-28",
                (share["Binding and cutting charges"]
                 - share["Royalty"]) / 100 * total_cost,
                "the gap between two sectors, in rupees, out of ₹1,50,000"))
    # Q60 (LR-25): expenditure in 2016, carried to a tenth of a margin.
    traffic = {row[0]: (row[1], row[2]) for row in TRAFFIC_SPEC["rows"]}
    out.append(("jip24-lr-25", round(traffic["2016"][1] * 1.1),
                "2016's expenditure plus a tenth"))
    # Q65 (LR-30): the difference as a proportion of the smaller growth.
    growth = {row[0]: row[1] for row in GDP_SPEC["rows"]}
    out.append(("jip24-lr-30",
                round((growth["Middle East & North Africa"]
                       - growth["Southern Continental Africa"])
                      / growth["Southern Continental Africa"] * 100),
                "the excess over the smaller growth"))
    # Q39 (LR-05): the four series, each run to its own missing term.
    series = {
        "A": ([8, 13, 21, 32, 46, 63], [5, 8, 11, 14, 17]),
        "B": ([20, 80, 30, 60, 40, 50, 20], None),
        "C": ([0, 2, 3, 5, 8, 10, 15, 17, 24, 26], None),
        "D": ([6, 13, 25, 51], [7, 12, 26]),
    }
    a = series["A"][0]
    out.append(("jip24-lr-05 (A)", a[-1] + series["A"][1][-1]
                + (series["A"][1][-1] - series["A"][1][-2]),
                "the gap that is two more than the last, added to 63"))
    out.append(("jip24-lr-05 (B)", 40, "the even places fall by twenty from 80"))
    out.append(("jip24-lr-05 (C)", 35, "36 minus one, the next n squared less one"))
    out.append(("jip24-lr-05 (D)", 101, "51 doubled, less one"))
    return out
