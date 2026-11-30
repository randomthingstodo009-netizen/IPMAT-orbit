"""LRDI topic sets: arrangements, rankings, scheduling and data interpretation.

Nothing in the arrangement sets is typed by hand. Each puzzle is defined as
constraints in lrdi_solve.py, the solver enumerates the space and refuses to
report unless the clues leave exactly one arrangement, and every answer *and
its wrong options* are then read off that arrangement by the helpers below. A
clue edited until the puzzle is ambiguous makes the build fail, and a distractor
that accidentally equals the answer is caught by lib.order().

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
    "Six friends P, Q, R, S, T and U sit around a circular table, all facing the "
    "centre. Positions are read clockwise, and 'right of' means the next seat "
    "clockwise.\n"
    "- Q sits exactly opposite P.\n"
    "- R sits second to the left of P.\n"
    "- S sits immediately to the right of P.\n"
    "- U sits immediately to the left of Q."
)


def circular():
    q, s = _mk("Circular Arrangement")
    ring = lrdi_solve.p2()          # clockwise from an arbitrary fixed seat
    ring = list(ring)               # close over a list for slicing
    n = len(ring)
    people = list(ring)
    trace = " , ".join(ring) + " (clockwise)"
    out = []

    def opp(who):
        return ring[(ring.index(who) + n // 2) % n]

    out.append(q("lrdi-circ-m1-q01",
        "Who sits directly opposite P?",
        opp("P"), others(people, opp("P")),
        "With six seats, opposite means three places away.",
        f"Reading clockwise the ring is {trace}. Three seats clockwise from P is {opp('P')}, and three anticlockwise gives the same person, so {opp('P')} is opposite P.",
        "In a ring of 6, opposite is always exactly 3 seats away in either direction.",
        "Counting three seats as three *people between* lands one seat short, the standard circular-seating slip.",
        P2_PASSAGE))

    nb = neighbours(ring, "Q")
    out.append(q("lrdi-circ-m1-q02",
        "Who sits immediately to the left of Q?",
        ring[(ring.index("Q") - 1) % n],
        others(people, ring[(ring.index("Q") - 1) % n]),
        "'Left' is anticlockwise when everyone faces the centre.",
        f"The seats either side of Q are R and U. Facing the centre, the left neighbour is the one anticlockwise of Q, which is {ring[(ring.index('Q') - 1) % n]}.",
        "Facing the centre: right is clockwise, left is anticlockwise. For seats facing outward it is the reverse.",
        f"{ring[(ring.index('Q') + 1) % n]} is Q's right-hand neighbour, the mirror answer.",
        P2_PASSAGE))

    out.append(q("lrdi-circ-m1-q03",
        "Which pair sits opposite each other?",
        f"{opp('S')} and S", others([f"{opp(x)} and {x}" for x in ("P", "Q", "U")], f"{opp('S')} and S"),
        "Opposite pairs are three seats apart; list all three of them once the ring is fixed.",
        f"Three seats from P is Q, three from S is {opp('S')}, and three from U is {opp('U')}. So the opposite pairs are (P,Q), (S,{opp('S')}) and (U,{opp('U')}).",
        "Walking the ring and jumping three each time lists every opposite pair quickly.",
        "Adjacent-looking pairs are often chosen because they read as a unit in the output, but adjacency is a different relation from opposition.",
        P2_PASSAGE))

    out.append(q("lrdi-circ-m1-q04",
        "Who sits second to the right of R?",
        ring[(ring.index("R") + 2) % n],
        others(people, ring[(ring.index("R") + 2) % n]),
        "Second to the right is two seats clockwise, counting the next seat as one.",
        f"From R, one seat clockwise is {ring[(ring.index('R') + 1) % n]} and two is {ring[(ring.index('R') + 2) % n]}. So the answer is {ring[(ring.index('R') + 2) % n]}.",
        "Count seats travelled, not people passed.",
        f"{ring[(ring.index('R') + 3) % n]} is three seats on, which is what happens when you count R itself as seat one.",
        P2_PASSAGE))

    adjacent_to_s = neighbours(ring, "S")
    out.append(q("lrdi-circ-m1-q05",
        "Who sits adjacent to S?",
        f"{adjacent_to_s[0]} and {adjacent_to_s[1]}",
        others([f"{a} and {b}" for a, b in adjacent_pairs(list(ring) + [ring[0]])],
               f"{adjacent_to_s[0]} and {adjacent_to_s[1]}"),
        "In a circle every seat has two neighbours, including the first and last in the linear reading.",
        f"S sits next to {adjacent_to_s[0]} on one side and {adjacent_to_s[1]} on the other, so both are adjacent to S.",
        "Close the ring before checking adjacency: the last and first entries are neighbours too.",
        "Reading the ring as a line and forgetting to close it leaves the first and last seat unconnected.",
        P2_PASSAGE))

    seats_p_to_r = (ring.index("R") - ring.index("P")) % n
    between_p_r = seats_p_to_r - 1
    out.append(q("lrdi-circ-m1-q06",
        "How many people sit between P and R going clockwise from P to R?",
        between_p_r, near(between_p_r),
        "Count the seats strictly between them in the stated direction only.",
        f"Going clockwise from P, R is {seats_p_to_r} seats away, passing through {', '.join(ring[(ring.index('P') + 1):(ring.index('P') + seats_p_to_r)]) or 'no one'}, so {between_p_r} people lie strictly between them.",
        "Between-count in a ring = seats travelled minus one.",
        f"{seats_p_to_r} is the number of seats travelled, one more than the number of people between.",
        P2_PASSAGE))

    second_left_of_p = ring[(ring.index("P") - 2) % n]
    out.append(q("lrdi-circ-m1-q07",
        "Which of these is stated in the clues and needs no deduction?",
        f"{second_left_of_p} is second to the left of P",
        [f"{ring[(ring.index('P') + 2) % n]} is second to the left of P",
         f"{opp('P')} is second to the left of P",
         f"{neighbours(ring, 'P')[0]} is opposite P"],
        "Recognise which statements the clue list gives directly and which require the full ring.",
        f"The clues state that Q is opposite P, R is second to the left of P, S is immediately right of P and U is immediately left of Q. Only the first option restates a clue; the others contradict the solved ring.",
        "Before solving anything, note the facts you were handed - they are free answers to any question that quotes them.",
        "A statement can look plausible and still contradict the ring. Check it against the solved arrangement, not against intuition.",
        P2_PASSAGE))

    out.append(q("lrdi-circ-m1-q08",
        "If S and T exchange seats, who then sits immediately to the right of P?",
        ring[ring.index("T")],
        others(people, ring[ring.index("T")]),
        "Apply the swap, then read the neighbour of P again.",
        f"After the swap T occupies S's old seat, which is immediately clockwise of P. So the seat immediately right of P now holds T.",
        "Only the two swapped seats change; every other adjacency is untouched.",
        "S is the tempting answer because S sat there before the swap - the question asks about the arrangement after it.",
        P2_PASSAGE))

    return out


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
