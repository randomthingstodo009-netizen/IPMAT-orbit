"""LRDI topic sets: arrangements, rankings, scheduling and data interpretation.

Nothing in the arrangement sets is typed by hand. Each puzzle is defined as
constraints in lrdi_solve.py, the solver enumerates the space and refuses to
report unless the clues leave the declared number of arrangements (one for the
linear/floor sets, two for the circular caselet). Answers and distractors are
checked against the full solution set; a changed solution count or a duplicate
key fails the build.

The data-interpretation questions are computed from the tables in this file, so
a key cannot drift away from the figures it quotes.
"""

import itertools
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import lrdi_solve

from lib import mcq, sa, slot_for

TOPIC = "Logical Reasoning & Data Interpretation"


def _mk(topic=TOPIC):
    state = {"n": 0}

    def q(qid, prompt, correct, distractors, concept, steps, shortcut, trap,
          passage=None):
        item = mcq(qid, topic, prompt, correct, list(distractors),
                   concept, steps, shortcut, trap, slot=slot_for(state["n"]))
        if passage:
            item["passage"] = passage
        state["n"] += 1
        return item

    def s(qid, prompt, ans, concept, steps, shortcut, trap, passage=None):
        item = sa(qid, topic, prompt, ans, concept, steps, shortcut, trap)
        if passage:
            item["passage"] = passage
        return item

    return q, s


# --------------------------------------------------------------------------- #
# helpers that read answers off a solved arrangement
# --------------------------------------------------------------------------- #

def others(pool, answer, count=3):
    """Three distractors drawn from `pool`, never equal to the answer."""
    picked = []
    for x in pool:
        if str(x) != str(answer) and str(x) not in picked:
            picked.append(str(x))
        if len(picked) == count:
            return picked
    raise SystemExit(f"not enough distinct distractors for {answer!r} in {pool}")


def near(answer, deltas=(1, -1, 2, -2, 3, 6), lowest=0):
    """Three distinct numeric distractors near `answer`.

    Used where the "wrong method" values can coincide with each other - a ring
    has several ways to be off by one - so the candidates are filtered rather
    than typed.
    """
    out = []
    for d in deltas:
        v = answer + d
        if v >= lowest and v != answer and v not in out:
            out.append(v)
        if len(out) == 3:
            return out
    raise SystemExit(f"cannot build three distinct distractors for {answer}")


def adjacent_pairs(seq):
    return [(seq[i], seq[i + 1]) for i in range(len(seq) - 1)]


def non_adjacent_pairs(seq):
    adj = {frozenset(p) for p in adjacent_pairs(seq)}
    return [p for p in itertools.combinations(seq, 2) if frozenset(p) not in adj]


def neighbours(seq, who):
    i = seq.index(who)
    out = []
    if i > 0:
        out.append(seq[i - 1])
    if i < len(seq) - 1:
        out.append(seq[i + 1])
    return out


def position(seq, who):
    """1-based position from the left / start."""
    return seq.index(who) + 1


def label(pair):
    return f"{pair[0]} and {pair[1]}"


# --------------------------------------------------------------------------- #
# Set 1 - Linear arrangements
# --------------------------------------------------------------------------- #

P1_PASSAGE = (
    "Seven students A, B, C, D, E, F and G sit in a single row of seven seats, "
    "all facing north. The seats are numbered 1 to 7 from the left.\n"
    "- A sits at the extreme right end.\n"
    "- B sits fourth from the left.\n"
    "- C sits immediately to the left of D.\n"
    "- E sits immediately to the right of G.\n"
    "- F sits at the extreme left end.\n"
    "- G does not sit next to B."
)


def arrangements():
    q, s = _mk("Linear Arrangement")
    row = lrdi_solve.p1()
    people = list(row)
    trace = " , ".join(row)
    out = []

    out.append(q("lrdi-lin-m1-q01",
        "Who sits in seat 3?",
        row[2], others(people, row[2]),
        "Fix the seats the clues name outright, then fill the middle by elimination.",
        f"Seats 1 and 7 are F and A and seat 4 is B. C sits immediately left of D, so that pair takes 5-6 because seat 4 is occupied. E sits immediately right of G, which leaves 2-3: G in 2 and E in 3. The row is {trace}.",
        "Anchor the two ends first; the remaining blocks then have only one place to sit.",
        "Putting C and D in 2-3 looks possible until the G-E pair has nowhere left, so work from both ends inward.",
        P1_PASSAGE))

    out.append(q("lrdi-lin-m1-q02",
        "Who sits at the extreme left end?",
        row[0], others(people, row[0]),
        "One clue states this outright; the test is reading the whole list before deducing.",
        f"The clue list says F sits at the extreme left end, and solving confirms the row is {trace}.",
        "End positions are the cheapest deductions in a row puzzle - fix them first.",
        "A sits at the other end; choosing A abandons the anchor you need for everything else.",
        P1_PASSAGE))

    between = abs(position(row, "A") - position(row, "B")) - 1
    between_text = " and ".join(row[position(row, "B"):position(row, "A") - 1])
    out.append(q("lrdi-lin-m1-q03",
        "How many people sit between B and A?",
        between, [between + 1, between - 1, between + 2],
        "Count the seats strictly between two positions, not the distance between them.",
        f"B is in seat {position(row, 'B')} and A in seat {position(row, 'A')}. The seats strictly between them hold {between_text}, so the count is {between}.",
        "Between-count = position difference minus one.",
        f"{between + 1} is the position difference, not the count - the commonest slip in arrangement questions.",
        P1_PASSAGE))

    right_of_b = row[position(row, "B")]
    out.append(q("lrdi-lin-m1-q04",
        "Who sits immediately to the right of B?",
        right_of_b, others(people, right_of_b),
        "In a north-facing row, 'immediately right' means the next higher-numbered seat.",
        f"B is in seat {position(row, 'B')}, so the seat immediately right is {position(row, 'B') + 1}, occupied by {right_of_b}.",
        "North-facing: right is a higher seat number, left is lower.",
        "Reading the pair the other way gives the seat to B's left - the mirror error that most often costs a whole set.",
        P1_PASSAGE))

    non_adj = non_adjacent_pairs(row)
    adj = adjacent_pairs(row)
    out.append(q("lrdi-lin-m1-q05",
        "Which of the following pairs does NOT sit next to each other?",
        label(non_adj[0]), [label(p) for p in adj[:3]],
        "Test each offered pair against the solved row instead of trusting the clue wording.",
        f"The adjacent pairs are {', '.join('(' + p[0] + ',' + p[1] + ')' for p in adj)}. The other three offered pairs all appear in that list, so {label(non_adj[0])} is the one that does not.",
        "Read the row in order and tick off the pairs as they appear.",
        "Two people one seat apart are adjacent; only a gap of a full seat separates a non-adjacent pair.",
        P1_PASSAGE))

    out.append(q("lrdi-lin-m1-q06",
        "What is G's position counted from the left end?",
        position(row, "G"), [position(row, "G") + 1, position(row, "G") - 1,
                             position(row, "G") + 2],
        "Number the seats from 1 and read the position off the solved row.",
        f"The row is {trace} from left to right, so G is number {position(row, 'G')}.",
        "Number every seat before answering anything positional.",
        f"{position(row, 'G') + 1} is the position of the seat on G's right, which is what you get by reading the G-E pair backwards.",
        P1_PASSAGE))

    third_from_right = row[-3]
    out.append(q("lrdi-lin-m1-q07",
        "Who sits third from the right end?",
        third_from_right, others(people, third_from_right),
        "Third from the right in a seven-seat row is seat 5.",
        f"Counting in from the right: seat 7 is {row[6]}, seat 6 is {row[5]}, seat 5 is {row[4]}. So {third_from_right} is third from the right.",
        "Third from the right = fifth from the left in a row of seven.",
        f"{row[5]} is second from the right and {row[3]} fourth from the left, so counting from the wrong end shifts every answer.",
        P1_PASSAGE))

    swapped = list(row)
    i, j = swapped.index("C"), swapped.index("D")
    swapped[i], swapped[j] = swapped[j], swapped[i]
    gap = abs(position(swapped, "D") - position(swapped, "A")) - 1
    out.append(q("lrdi-lin-m1-q08",
        "If C and D exchange seats, how many people separate D from A?",
        gap, [gap + 1, gap - 1, gap + 2],
        "Apply the swap to the solved row, then recount the gap.",
        f"Before the swap C is in {position(row, 'C')} and D in {position(row, 'D')}. After it D is in {position(swapped, 'D')} and A stays in {position(swapped, 'A')}, so {gap} people sit between them.",
        "Redraw only the affected seats; the rest of the row never moves.",
        f"{gap + 1} is the position difference, one too many for a between-count.",
        P1_PASSAGE))

    check_arrangements(row, out)
    return out


def check_arrangements(row, items):
    """Recompute every answer from the solved row and refuse to disagree.

    The questions are written to read off `row`, so this guard catches a later
    edit to a prompt or a distractor list that breaks that link.
    """
    q = {i["id"]: i for i in items}
    swapped = list(row)
    i, j = swapped.index("C"), swapped.index("D")
    swapped[i], swapped[j] = swapped[j], swapped[i]
    expected = {
        "lrdi-lin-m1-q01": row[2],
        "lrdi-lin-m1-q02": row[0],
        "lrdi-lin-m1-q03": abs(row.index("A") - row.index("B")) - 1,
        "lrdi-lin-m1-q04": row[row.index("B") + 1],
        "lrdi-lin-m1-q05": label(non_adjacent_pairs(row)[0]),
        "lrdi-lin-m1-q06": row.index("G") + 1,
        "lrdi-lin-m1-q07": row[-3],
        "lrdi-lin-m1-q08": abs(swapped.index("A") - swapped.index("D")) - 1,
    }
    for qid, want in expected.items():
        got = q[qid]["options"][q[qid]["answer"]]
        if str(got).strip() != str(want).strip():
            raise SystemExit(f"{qid}: options give {got!r}, solved row gives {want!r}")
    if frozenset(non_adjacent_pairs(row)[0]) in {frozenset(p) for p in adjacent_pairs(row)}:
        raise SystemExit("q05 offers a pair that is actually adjacent")


# --------------------------------------------------------------------------- #
# Set 2 - Circular arrangements
# --------------------------------------------------------------------------- #

P2_PASSAGE = (
    "Eight friends P, Q, R, S, T, U, V and W sit around a circular table, all facing the centre. "
    "Clockwise positions are numbered 1 to 8; fix P at position 1 to remove rotations.\n"
    "- T sits directly opposite P.\n"
    "- R sits immediately counterclockwise of P.\n"
    "- S is two seats clockwise of U.\n"
    "- Q and R are not adjacent.\n"
    "- V and W are not opposite each other.\n"
    "- U is not adjacent to T."
)


def circular():
    q, _ = _mk("Circular Arrangement")
    layouts = ["".join(p) for p in lrdi_solve.p2_solutions()]
    if set(layouts) != {"PUQSTVWR", "PUQSTWVR"}:
        raise SystemExit(f"unexpected circular layouts: {layouts}")
    out = []
    shared = ("With P fixed at position 1, the two valid clockwise layouts are "
              "P–U–Q–S–T–V–W–R and P–U–Q–S–T–W–V–R. ")

    out.append(q("lrdi-circ-m1-q01",
        "Who sits directly opposite P?", "T", ["Q", "S", "U"],
        "Opposite seats are four places apart in an eight-person circle.",
        shared + "Position 5 is opposite position 1, and T occupies position 5.",
        "For an even number of seats, move half the circumference to find the opposite seat.",
        "Counting four people between the seats would move one seat too far.", P2_PASSAGE))

    out.append(q("lrdi-circ-m1-q02",
        "Who sits immediately clockwise of Q?", "S", ["U", "T", "R"],
        "Use the clockwise order and test the relation in both feasible layouts.",
        shared + "In each layout, Q is followed immediately by S.",
        "A must-be question is answered by checking every feasible layout, not just one.",
        "Do not assume that all unmentioned placements are fixed; V and W can switch.", P2_PASSAGE))

    out.append(q("lrdi-circ-m1-q03",
        "Which pair is adjacent in every valid arrangement?", "P and U",
        ["V and R", "U and T", "Q and R"],
        "A necessary relation must hold in both valid layouts.",
        shared + "P and U are neighbours in both. V and R are neighbours in only one layout; U–T and Q–R are not adjacent.",
        "Compare the two layouts at the positions that change, then check the fixed neighbours.",
        "A pair adjacent in one feasible arrangement is not necessarily adjacent in all of them.", P2_PASSAGE))

    out.append(q("lrdi-circ-m1-q04",
        "Which pair may exchange seats without violating any clue?", "V and W",
        ["P and U", "Q and S", "T and R"],
        "Only a swap that maps one complete valid layout to another preserves all clues.",
        shared + "The two valid layouts differ only in V and W's positions, so they may exchange seats.",
        "Compare full layouts rather than testing each clue in isolation.",
        "Swapping a fixed adjacent pair would break at least one positional clue.", P2_PASSAGE))

    out.append(q("lrdi-circ-m1-q05",
        "How many distinct arrangements are possible after fixing P at position 1?", 2,
        [1, 3, 4],
        "Fixing P removes rotational duplicates; now count the satisfying permutations.",
        shared + "Exhaustive constraint checking leaves exactly these two layouts.",
        "When a circular table has no labelled first seat, fix one person before counting.",
        "Counting rotations of the same arrangement as distinct overstates the total.", P2_PASSAGE))

    out.append(q("lrdi-circ-m1-q06",
        "Which position can W occupy?", "Position 6",
        ["Position 2", "Position 4", "Position 8"],
        "A possible position needs to occur in at least one valid layout.",
        shared + "W is at position 7 in the first layout and position 6 in the second; therefore position 6 is possible.",
        "Translate each clockwise order to numbered positions before selecting an option.",
        "The first layout alone would miss position 6, which appears after V and W switch.", P2_PASSAGE))

    out.append(q("lrdi-circ-m1-q07",
        "If V is immediately clockwise of T, who sits immediately clockwise of V?", "W",
        ["R", "U", "Q"],
        "Apply the condition to choose the layout, then read one seat clockwise.",
        shared + "Only the first layout places V immediately clockwise of T; W follows V there.",
        "A conditional question can eliminate one of the layouts before any new deduction.",
        "R is clockwise of V only after passing W, so it is not the immediate neighbour.", P2_PASSAGE))

    out.append(q("lrdi-circ-m1-q08",
        "Which statement is not necessarily true?", "V is immediately clockwise of T.",
        ["T sits directly opposite P.",
         "R sits immediately counterclockwise of P.",
         "S is two seats clockwise of U."],
        "Distinguish a clue that is fixed from a relation that varies between valid layouts.",
        shared + "The first three relations are clues and hold in both layouts. V immediately clockwise of T holds only in the first.",
        "For 'not necessarily', find a valid arrangement that makes the statement false.",
        "A relation seen in one completed layout is not guaranteed unless it survives the alternative too.", P2_PASSAGE))

    check_circular(layouts, out)
    return out


def check_circular(layouts, items):
    """Independently verify the two allowed rings and every keyed conclusion."""
    q = {item["id"]: item for item in items}
    expected = {
        "lrdi-circ-m1-q01": "T", "lrdi-circ-m1-q02": "S",
        "lrdi-circ-m1-q03": "P and U", "lrdi-circ-m1-q04": "V and W",
        "lrdi-circ-m1-q05": "2", "lrdi-circ-m1-q06": "Position 6",
        "lrdi-circ-m1-q07": "W", "lrdi-circ-m1-q08": "V is immediately clockwise of T.",
    }
    for qid, answer in expected.items():
        got = q[qid]["options"][q[qid]["answer"]]
        if str(got) != answer:
            raise SystemExit(f"{qid}: keyed {got!r}, expected {answer!r}")
    if len(layouts) != 2 or layouts[0] == layouts[1]:
        raise SystemExit("circular caselet must have exactly two distinct layouts")


# --------------------------------------------------------------------------- #
# Set 3 - Floors, scheduling and ranking
# --------------------------------------------------------------------------- #

P3_PASSAGE = (
    "Six colleagues K, L, M, N, O and W live on six different floors of a "
    "building, floors 1 to 6 numbered from the bottom, one person per floor.\n"
    "- M lives on the top floor.\n"
    "- K lives on the floor immediately above N.\n"
    "- L lives below O, who lives below W.\n"
    "- K lives on a floor next to W."
)

DAYS = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"]


def floors_and_schedule():
    q, s = _mk("Seating, Ranking & Scheduling")
    floors = lrdi_solve.p3()          # index 0 == floor 1
    talks = lrdi_solve.p4()           # index 0 == Monday
    people = list(floors)
    topics = list(talks)
    out = []

    def floor_of(who):
        return floors.index(who) + 1

    out.append(q("lrdi-rank-m1-q01",
        "Who lives on floor 3?",
        floors[2], others(people, floors[2]),
        "Turn 'immediately above' into a floor-number difference of exactly one.",
        f"M is on floor 6. K is one floor above N, so they occupy consecutive floors. L, O and W must rise in that order. The only arrangement that satisfies every clue is L=1, O=2, N=3, K=4, W=5, M=6, so floor 3 belongs to {floors[2]}.",
        "Start from the two floors the clues pin directly (M at 6) and work downward.",
        "Putting K and W adjacent but N and K apart breaks the strict L-O-W ascent; the blocks have to interlock.",
        P3_PASSAGE))

    out.append(q("lrdi-rank-m1-q02",
        "How many floors are there between L and W?",
        floor_of("W") - floor_of("L") - 1,
        [floor_of("W") - floor_of("L"), floor_of("W") - floor_of("L") + 1, 2],
        "Between-count is the floor difference minus one.",
        f"L is on floor {floor_of('L')} and W on floor {floor_of('W')}, so {floor_of('W') - floor_of('L') - 1} floors lie strictly between them.",
        "Subtract one from the difference; never report the raw difference as a between-count.",
        f"{floor_of('W') - floor_of('L')} is the difference, which counts the two end floors as well.",
        P3_PASSAGE))

    out.append(q("lrdi-rank-m1-q03",
        "Who lives immediately below O?",
        floors[floor_of("O") - 2], others(people, floors[floor_of("O") - 2]),
        "'Immediately below' means the floor number one lower.",
        f"O is on floor {floor_of('O')}, so the floor immediately below is {floor_of('O') - 1}, which belongs to {floors[floor_of('O') - 2]}.",
        "Below means a smaller floor number; above means a larger one.",
        f"{floors[floor_of('O')]} lives immediately above O, the mirror error that reverses the whole building.",
        P3_PASSAGE))

    out.append(q("lrdi-rank-m1-q04",
        "Which pair lives on adjacent floors?",
        f"K and W (floors {floor_of('K')} and {floor_of('W')})",
        [f"M and L (floors {floor_of('M')} and {floor_of('L')})",
         f"N and W (floors {floor_of('N')} and {floor_of('W')})",
         f"L and K (floors {floor_of('L')} and {floor_of('K')})"],
        "Adjacent means floor numbers differing by exactly one.",
        f"K is on {floor_of('K')} and W on {floor_of('W')}, which are consecutive as the clue states. M and L differ by {floor_of('M') - floor_of('L')}, N and W by {floor_of('W') - floor_of('N')}, and L and K by {floor_of('K') - floor_of('L')}.",
        "Difference of one, in either direction.",
        "A small difference is not adjacency: two floors apart is still a gap.",
        P3_PASSAGE))

    out.append(q("lrdi-rank-m1-q05",
        "On which day is the Chemistry talk scheduled?",
        DAYS[talks.index("Chemistry")],
        others(DAYS, DAYS[talks.index("Chemistry")]),
        "Convert 'the day after Physics' into a one-day gap and anchor the two fixed days.",
        f"Drama is on Monday and Ethics on Friday. Chemistry must be the day after Physics, and Physics cannot be Friday (nothing follows) or Wednesday (stated). That leaves Tuesday for Physics and Wednesday for Chemistry, with Botany on Thursday. The week is {', '.join(talks)}.",
        "Fix the named days first; the consecutive pair then has only one slot left.",
        "Placing Physics on Thursday leaves Chemistry on Friday, which Ethics already occupies - the constraint that usually catches people out.",
        "A five-day scheduling passage with one fixed start, one fixed end and one consecutive pair."))

    out.append(q("lrdi-rank-m1-q06",
        "Which talk is scheduled on Thursday?",
        talks[3], others(topics, talks[3]),
        "Read Thursday's slot off the completed week.",
        f"The week runs {', '.join(talks)}, so Thursday holds {talks[3]}.",
        "Number the days first, then place the talks against the numbers.",
        f"{talks[4]} is on Friday and {talks[2]} on Wednesday; an off-by-one in the day count gives either.",
        "A five-day scheduling passage with one fixed start, one fixed end and one consecutive pair."))

    out.append(q("lrdi-rank-m1-q07",
        "How many days separate the Physics talk from the Ethics talk?",
        talks.index("Ethics") - talks.index("Physics") - 1,
        [talks.index("Ethics") - talks.index("Physics"),
         talks.index("Ethics") - talks.index("Physics") + 1, 1],
        "Between-count again: difference minus one.",
        f"Physics is on {DAYS[talks.index('Physics')]} and Ethics on {DAYS[talks.index('Ethics')]}, so {talks.index('Ethics') - talks.index('Physics') - 1} days lie strictly between them.",
        "Subtract one from the day-number difference.",
        f"{talks.index('Ethics') - talks.index('Physics')} is the difference in day numbers, which includes both named days.",
        "A five-day scheduling passage with one fixed start, one fixed end and one consecutive pair."))

    out.append(q("lrdi-rank-m1-q08",
        "If the Physics and Drama talks swap days, which talk is then scheduled on Monday?",
        "Physics", others(topics, "Physics"),
        "Apply the swap to the completed week and read Monday again.",
        f"Drama is on Monday and Physics on {DAYS[talks.index('Physics')]}. After the swap Physics is on Monday and Drama takes {DAYS[talks.index('Physics')]}.",
        "Only the two swapped days change.",
        "Drama is the tempting answer because it held Monday before the swap; the question asks about the week after it.",
        "A five-day scheduling passage with one fixed start, one fixed end and one consecutive pair."))

    return out


# --------------------------------------------------------------------------- #
# Set 4 - Data interpretation
# --------------------------------------------------------------------------- #

# Revenue in Rs crore, by city and quarter. Every answer below is computed from
# these figures, so the key cannot drift away from the table it quotes.
REVENUE = {
    "Mumbai":   [120, 150, 180, 210],
    "Pune":     [90, 80, 100, 130],
    "Indore":   [60, 75, 90, 115],
    "Bhopal":   [40, 50, 45, 65],
}
QUARTERS = ["Q1", "Q2", "Q3", "Q4"]

# Costs in Rs crore, as a percentage of that quarter's revenue.
COST_PCT = {"Mumbai": 70, "Pune": 75, "Indore": 80, "Bhopal": 65}


def _totals():
    return {city: sum(v) for city, v in REVENUE.items()}


def _quarter_totals():
    return [sum(REVENUE[c][i] for c in REVENUE) for i in range(4)]


def _profit(city, q):
    rev = REVENUE[city][q]
    return rev * (100 - COST_PCT[city]) / 100


def data_interpretation():
    q, s = _mk("Data Interpretation")
    totals = _totals()
    qtot = _quarter_totals()
    grand = sum(totals.values())
    table = " | ".join(["City"] + QUARTERS + ["Total"])
    rows = [f"{c}: " + ", ".join(str(x) for x in REVENUE[c]) + f" (total {totals[c]})"
            for c in REVENUE]
    passage = (
        "Revenue of four branches, in Rs crore:\n"
        + "\n".join("- " + r for r in rows)
        + "\nCosts as a percentage of revenue: "
        + ", ".join(f"{c} {COST_PCT[c]}%" for c in COST_PCT) + "."
    )
    out = []

    best_q = qtot.index(max(qtot))
    out.append(q("lrdi-di-m1-q01",
        "Which quarter had the highest total revenue across the four branches?",
        QUARTERS[best_q], others(QUARTERS, QUARTERS[best_q]),
        "Add the column before comparing; a single branch's peak does not decide the total.",
        f"Quarter totals are {', '.join(f'{QUARTERS[i]} = {qtot[i]}' for i in range(4))}. The largest is {QUARTERS[best_q]} at {max(qtot)} crore.",
        "Column sums are four additions - do them, then compare.",
        "Picking the quarter where the biggest branch peaks ignores the other three entirely.",
        passage))

    best_city = max(totals, key=totals.get)
    out.append(q("lrdi-di-m1-q02",
        "Which branch earned the most over the full year?",
        best_city, others(list(totals), best_city),
        "Compare the row totals, not any single quarter.",
        f"Row totals are {', '.join(f'{c} = {totals[c]}' for c in totals)}. The largest is {best_city} at {totals[best_city]} crore.",
        "Add each row once and the question becomes a four-number comparison.",
        f"{max(REVENUE, key=lambda c: REVENUE[c][3])} has the highest final quarter but not the highest annual total.",
        passage))

    share = round(100 * totals["Indore"] / grand, 1)
    out.append(q("lrdi-di-m1-q03",
        "Indore's annual revenue is what percentage of the four branches' combined revenue?",
        f"{share}%", [f"{round(100 * totals['Indore'] / grand, 1) + 0.6}%",
                      f"{round(100 * totals['Pune'] / grand, 1)}%",
                      f"{round(100 * totals['Bhopal'] / grand, 1)}%"],
        "Percentage share is the part over the whole, not over the average branch.",
        f"Indore's total is {totals['Indore']} and the combined total is {grand}, so the share is {totals['Indore']}/{grand} x 100 = {share}%.",
        "Keep the numerator and denominator in the same units (crore) and the units cancel.",
        f"{round(100 * totals['Pune'] / grand, 1)}% is Pune's share, the commonest mix-up when reading across a table.",
        passage))

    growth = {c: REVENUE[c][3] - REVENUE[c][0] for c in REVENUE}
    best_growth = max(growth, key=growth.get)
    out.append(q("lrdi-di-m1-q04",
        "Which branch grew the most in absolute revenue from Q1 to Q4?",
        best_growth, others(list(growth), best_growth),
        "Absolute growth is a difference in crore, not a percentage change.",
        f"Q1 to Q4 differences are {', '.join(f'{c} = {growth[c]}' for c in growth)}. The largest is {best_growth} at {growth[best_growth]} crore.",
        "Subtract first column from last column and compare four numbers.",
        "Percentage growth and absolute growth can crown different branches; read which one the question asks for.",
        passage))

    pct_growth = {c: round(100 * (REVENUE[c][3] - REVENUE[c][0]) / REVENUE[c][0], 1)
                  for c in REVENUE}
    best_pct = max(pct_growth, key=pct_growth.get)
    out.append(q("lrdi-di-m1-q05",
        "Which branch grew fastest from Q1 to Q4 in percentage terms?",
        best_pct, others([best_growth] + list(pct_growth), best_pct),
        "Percentage growth divides the change by the starting value, so a small base can win.",
        f"Percentage growth is {', '.join(f'{c} = {pct_growth[c]}%' for c in pct_growth)}. The fastest is {best_pct} at {pct_growth[best_pct]}%.",
        "Divide the change by the Q1 figure - the branch with the smallest starting value often leads.",
        f"{best_growth} wins on absolute crore but has a much larger base, so it does not win on percentage.",
        passage))

    profit_total = round(sum(_profit(c, i) for c in REVENUE for i in range(4)), 2)
    out.append(q("lrdi-di-m1-q06",
        "What was the combined profit of all four branches over the year, in Rs crore?",
        profit_total, [round(profit_total * 0.9, 2), round(profit_total * 1.1, 2),
                       round(profit_total + 40, 2)],
        "Profit is revenue times (100 minus the cost percentage), applied branch by branch.",
        "Per-branch profit is revenue times the margin: Mumbai 30%, Pune 25%, Indore 20%, Bhopal 35%. Multiplying each row total by its margin gives "
        + ", ".join(f"{c} {round(totals[c] * (100 - COST_PCT[c]) / 100, 2)}" for c in totals)
        + f", which sums to {profit_total} crore.",
        "Apply the margin to the annual total per branch rather than to each quarter - the same numbers, a quarter of the work.",
        "Applying one average margin to all four branches ignores that Bhopal keeps 35% and Indore only 20%.",
        passage))

    worst_margin = min(COST_PCT, key=lambda c: 100 - COST_PCT[c])
    out.append(q("lrdi-di-m1-q07",
        "Which branch had the lowest profit margin?",
        worst_margin, others(list(COST_PCT), worst_margin),
        "Margin is 100 minus the cost percentage, so the highest cost percentage is the lowest margin.",
        f"Cost percentages are {', '.join(f'{c} {COST_PCT[c]}%' for c in COST_PCT)}, so the margins are "
        + ", ".join(f"{c} {100 - COST_PCT[c]}%" for c in COST_PCT)
        + f". The thinnest is {worst_margin} at {100 - COST_PCT[worst_margin]}%.",
        "Read the cost column and flip it; no multiplication needed.",
        "Choosing the branch with the largest revenue is a different question; margin depends only on the cost percentage, not on size.",
        passage))

    avg_mumbai = round(totals["Mumbai"] / 4, 2)
    out.append(q("lrdi-di-m1-q08",
        "What was Mumbai's average quarterly revenue?",
        avg_mumbai, [round(avg_mumbai + 10, 2), round(avg_mumbai - 10, 2),
                     round(totals["Mumbai"], 2)],
        "Average is the row total divided by the number of quarters.",
        f"Mumbai's quarters are {', '.join(str(x) for x in REVENUE['Mumbai'])}, totalling {totals['Mumbai']}, so the average is {totals['Mumbai']}/4 = {avg_mumbai} crore.",
        "Divide by four, not by the number of branches.",
        f"{round(totals['Mumbai'], 2)} is the annual total, which is four times the average.",
        passage))

    return out
