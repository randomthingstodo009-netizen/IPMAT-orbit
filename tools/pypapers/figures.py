"""The figures JIPMAT 2022 printed, as data the site can draw.

Three questions in the 2022 paper cannot be answered from words: the activity
pie chart behind LR-19 to LR-21, and the two number circles behind LR-25 and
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

# Which question carries which figure.
FIGURES = {
    "jip22-lr-19": {"kind": "activity-pie", "spec": ACTIVITY_SPEC,
                    "caption": ACTIVITY_SPEC["caption"]},
    "jip22-lr-20": {"kind": "activity-pie", "spec": ACTIVITY_SPEC,
                    "caption": ACTIVITY_SPEC["caption"]},
    "jip22-lr-21": {"kind": "activity-pie", "spec": ACTIVITY_SPEC,
                    "caption": ACTIVITY_SPEC["caption"]},
    "jip22-lr-25": {"kind": "number-ring", "spec": CUBES_SPEC,
                    "caption": CUBES_SPEC["caption"]},
    "jip22-lr-29": {"kind": "number-ring", "spec": CHAIN_SPEC,
                    "caption": CHAIN_SPEC["caption"]},
}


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
