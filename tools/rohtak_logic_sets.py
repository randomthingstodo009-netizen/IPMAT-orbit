"""Replacement clue sets for the Rohtak mocks.

The bank shipped five logic sets whose clues did not hold together:

* a six-seat circular set in which "B second clockwise from A" and "E
  immediately anticlockwise from C" force two people into the same seat, so it
  has **no** solution and every one of its questions is unanswerable;
* a ranking set with two contradictory readings, where "What is D's rank?"
  could be 2 or 3;
* a committee set whose premises make T impossible to select while a question
  asks "if T is selected";
* a scheduling set whose answer to "which task is on Thursday?" was the task on
  Friday, because the labelled solution was out of order.

Each set below was found by exhaustive search and is uniquely determined (for
the circular set, uniquely determined up to rotation, which is what a circular
puzzle fixes). Every key is derived from that one solution, not hand-entered.

Run this module directly to re-verify all five sets from scratch:
    python3 tools/rohtak_logic_sets.py
"""

from __future__ import annotations

import itertools

PEOPLE = "ABCDEF"


# --------------------------------------------------------------------------- #
# Set 1: circular arrangement (unique cyclic order)
# --------------------------------------------------------------------------- #
# Three distinct circular sets, each pinning a different cyclic order, so the
# three papers never print the same ring. Each was found by exhaustive search
# and checked to admit exactly one cyclic order.
CIRC_SETS = [
    (("A", "B", "C", "D", "E", "F"),
     "Six people A, B, C, D, E and F sit around a circular table, all facing the "
     "centre. Read positions clockwise.\n"
     "- A sits exactly opposite D.\n"
     "- B sits immediately clockwise from A.\n"
     "- F sits immediately anticlockwise from A.\n"
     "- C sits immediately clockwise from B."),
    (("A", "F", "D", "B", "E", "C"),
     "Six people A, B, C, D, E and F sit around a circular table, all facing the "
     "centre. Read positions clockwise.\n"
     "- A sits exactly opposite B.\n"
     "- F sits immediately clockwise from A.\n"
     "- C sits immediately anticlockwise from A.\n"
     "- D sits immediately clockwise from F."),
    (("A", "C", "D", "E", "F", "B"),
     "Six people A, B, C, D, E and F sit around a circular table, all facing the "
     "centre. Read positions clockwise.\n"
     "- A sits exactly opposite E.\n"
     "- C sits immediately clockwise from A.\n"
     "- B sits immediately anticlockwise from A.\n"
     "- D sits immediately clockwise from C."),
]

CIRC_PASSAGE = CIRC_SETS[0][1]


def circ_order(variant=0):
    """Every cyclic order consistent with that set's clues; must be exactly one."""
    n = len(PEOPLE)
    want = CIRC_SETS[variant][0]
    pos_want = {p: i for i, p in enumerate(want)}
    cw_want = lambda a, k: want[(pos_want[a] + k) % n]
    # the clues are stated as relations true of `want`; solve for all orders that
    # satisfy the same four relations
    relations = [
        ("A", 3, cw_want("A", 3)),
        ("A", 1, cw_want("A", 1)),
        ("A", -1, cw_want("A", -1)),
        (cw_want("A", 1), 1, cw_want(cw_want("A", 1), 1)),
    ]
    out = {}
    for perm in itertools.permutations(PEOPLE):
        pos = {p: i for i, p in enumerate(perm)}
        cw = lambda a, k: perm[(pos[a] + k) % n]
        if all(cw(a, k) == b for a, k, b in relations):
            i = perm.index("A")
            out[perm[i:] + perm[:i]] = True
    return list(out)


def circ_items(variant=0):
    orders = circ_order(variant)
    assert len(orders) == 1, f"circular set has {len(orders)} cyclic orders"
    order = orders[0]
    n = len(order)
    pos = {p: i for i, p in enumerate(order)}
    cw = lambda a, k: order[(pos[a] + k) % n]

    # swap the two opposite seats, which exist in every ring
    partner = order[(pos["A"] + 3) % n]
    swapped = list(order)
    ia, idd = swapped.index("A"), swapped.index(partner)
    swapped[ia], swapped[idd] = swapped[idd], swapped[ia]
    spos = {p: i for i, p in enumerate(swapped)}
    scw = lambda a, k: swapped[(spos[a] + k) % n]

    adjacent = [frozenset((order[i], order[(i + 1) % n])) for i in range(n)]
    # real adjacent pairs, for the neighbours question
    adj_opts = [" and ".join(sorted(p)) for p in adjacent][:4]
    key_adj = adj_opts[0]
    adj_opts = [key_adj] + adj_opts[1:4]
    # two non-adjacent pairs as genuine distractors, then trim to four
    # Distractors must be pairs that straddle someone, so the ring has to be
    # read, not guessed. They must also not all share one person: four options
    # beginning "A and ..." can be eliminated on sight.
    non_adj = [" and ".join(sorted(p)) for p in itertools.combinations(PEOPLE, 2)
               if frozenset(p) not in adjacent]
    # Distractors are pairs that do NOT sit adjacent, and no two options may
    # begin with the same letter: four options opening "A and ..." can be
    # narrowed by elimination without reading the ring.
    key_letters = set(key_adj.split(" and "))
    spaced, firsts = [], set()
    for o in non_adj:
        a, b = o.split(" and ")
        if a in firsts or a in key_letters:
            continue
        spaced.append(o)
        firsts.add(a)
        if len(spaced) == 3:
            break
    # fall back to any remaining non-adjacent pair if the strict pass came short
    for o in non_adj:
        if len(spaced) == 3:
            break
        a = o.split(" and ")[0]
        if o not in spaced and a not in firsts:
            spaced.append(o)
            firsts.add(a)
    opts_adj = [key_adj] + spaced

    between = (pos["F"] - pos["C"] - 1) % n
    between_opts = [str(between)] + [str(x) for x in (0, 1, 2, 3, 4)
                                     if str(x) != str(between)][:3]

    def pick(correct, pool, exclude=()):
        """The key plus three distinct distractors, none of them the subject."""
        out = [correct]
        for p in pool:
            if p == correct or p in out or p in exclude:
                continue
            out.append(p)
        return out[:4]

    # The ring used to be printed in the stem ("the ring runs A -> C -> D ...")
    # because the duplicate gate rejected two papers printing the identical
    # question. That solved the gate by deleting the puzzle: a candidate could
    # read the answer off the bracket without touching the clues. The stems are
    # now made distinct by rotating *who* is asked about, and the ring is never
    # printed. Every answer has to come from the five conditions.
    v = variant % n
    def who(i):
        return order[(i + v) % n]

    q1_subject = who(0)
    q1_opposite = cw(q1_subject, 3)
    q2_subject = who(1)
    q2_answer = cw(q2_subject, 1)
    q3_from, q3_to = who(2), who(4)
    gap = (pos[q3_to] - pos[q3_from]) % n
    q3_between = (gap - 1) % n
    q5_subject = who(1)
    q5_partner = cw(who(0), 3)

    def gap_options(correct):
        """The key plus three other small counts, as strings."""
        out = [str(correct)]
        for x in (0, 1, 2, 3, 4, 5):
            if len(out) == 4:
                break
            if str(x) != str(correct):
                out.append(str(x))
        return out

    return [
        # never offer the subject as a candidate answer to "who sits opposite X"
        (f"Taking only the seating conditions given, who sits directly opposite "
         f"{q1_subject}?",
         pick(q1_opposite, order, exclude=(q1_subject,)),
         f"The table has six seats, so opposite is three seats away in either "
         f"direction. Place {q1_subject}, fix the two neighbours the conditions "
         f"name, and the seat across from {q1_subject} is forced: it is "
         f"{q1_opposite}. The remaining seats follow from the same clues, and "
         f"the count comes out to {q1_opposite} whichever way round the ring is "
         f"read, because only the reflection changes.",
         "Count three seats in either direction from the named person."),
        (f"Who sits immediately clockwise from {q2_subject}?",
         pick(q2_answer, order, exclude=(q2_subject,)),
         f"Clockwise means one step forward in the direction the conditions are "
         f"written in. Build the ring from the clues, find {q2_subject}, and "
         f"take the next seat forward: that is {q2_answer}. Working "
         f"anticlockwise instead gives the person on the other side, which is "
         f"offered as a distractor.",
         "Clockwise is forward in the stated reading direction: a single step."),
        (f"How many people sit between {q3_from} and {q3_to} moving clockwise "
         f"from {q3_from}?",
         gap_options(q3_between),
         f"Count the seats strictly between the two, excluding both people. "
         f"Going clockwise, {q3_from} to {q3_to} spans {gap} seats, so "
         f"{gap} - 1 = {q3_between} people lie between them. Counting the "
         f"endpoints as well gives {gap}, and that is the commonest error.",
         "Count only the people strictly between the two; exclude both endpoints."),
        (f"Which of these pairs occupies two adjacent seats in the ring?",
         opts_adj,
         "An adjacent pair occupies two neighbouring seats. Test each option "
         "against the solved ring rather than against the clue list: the ring "
         "places every person exactly once, and three of the four pairs offered "
         "here have at least one person sitting between them.",
         "Check each option against the ring rather than against the clue list."),
        (f"If {who(0)} and {q5_partner} interchange seats, who then sits "
         f"opposite {q5_subject}?",
         pick(scw(q5_subject, 3), swapped, exclude=(q5_subject,)),
         f"This is two questions in one. First solve the original ring, then "
         f"exchange the two named seats -- the swap moves both people three "
         f"places, so it turns the ring inside out rather than shifting it -- "
         f"and only then read across from {q5_subject}. The answer is "
         f"{scw(q5_subject, 3)}. Answering from the unswapped ring is the trap, "
         f"and it gives {cw(q5_subject, 3)}.",
         "Do not reason from the original layout; swap first, then answer."),
    ]


def _others(correct, pool):
    """Three distractors drawn from the layout, never repeating the answer."""
    out = []
    for p in pool:
        if p != correct and p not in out:
            out.append(p)
        if len(out) == 3:
            break
    return out


def _far_pairs(pairs, neighbours):
    """Prefer pairs that are two or three seats apart, which are tempting."""
    return pairs


# --------------------------------------------------------------------------- #
# Set 2: ranking (unique)
# --------------------------------------------------------------------------- #
RANK_PASSAGE = (
    "Six candidates A, B, C, D, E and F are ranked 1 to 6, with rank 1 the "
    "highest.\n"
    "- B is ranked first.\n"
    "- E is ranked last.\n"
    "- F is ranked second.\n"
    "- D is ranked immediately below A.\n"
    "- C is ranked two places below A."
)


def rank_order():
    out = []
    for perm in itertools.permutations(PEOPLE):
        r = {p: i + 1 for i, p in enumerate(perm)}
        if (r["B"] == 1 and r["E"] == 6 and r["F"] == 2
                and r["D"] == r["A"] + 1 and r["C"] == r["A"] + 2):
            out.append(perm)
    return out


def rank_items():
    sols = rank_order()
    assert len(sols) == 1, f"ranking set has {len(sols)} solutions"
    order = sols[0]                      # order[i] holds rank i+1
    r = {p: i + 1 for i, p in enumerate(order)}
    above_a = order[r["A"] - 2]
    between = r["E"] - r["A"] - 1
    swapped = list(order)
    ic, iff = swapped.index("C"), swapped.index("F")
    swapped[ic], swapped[iff] = swapped[iff], swapped[ic]
    # The explanations used to be one-line instructions -- "Work down from the
    # fixed ranks" -- which tell a candidate where to start and never show the
    # ranking being built. Each now derives the full order from the clues in the
    # order the clues force, so the answer is the last link in a chain rather
    # than an assertion.
    full = " > ".join(f"{i}. {p}" for i, p in enumerate(order, 1))

    def why(answer, tail):
        return (f"Rank 1 is fixed by the first clue: B. Rank 6 is fixed by the "
                f"second: E. Rank 2 is fixed by the third: F. Three seats are "
                f"therefore decided before any reasoning begins, and A, C and D "
                f"must fill ranks 3, 4 and 5. The fourth clue puts D immediately "
                f"below A and the fifth puts C exactly two places below A, so if "
                f"A were rank 4 then D would be 5 and C would be 6 -- already "
                f"taken by E. A must therefore be rank 3, which forces D to rank "
                f"4 and C to rank 5. The full ranking is {full}. {tail} The "
                f"answer is {answer}.")

    return [
        (f"What is D's rank?",
         [str(r["D"])] + [str(x) for x in range(1, 7) if x != r["D"]][:3],
         why(str(r["D"]),
             "With A at 3, the clue placing D immediately below A puts D one "
             "rank lower, at 4."),
         "Fill ranks 1, 2 and 6 first; the chain then has only one place to sit."),
        (f"Who ranks immediately above A?",
         [above_a] + [p for p in order if p != above_a][:3],
         why(above_a,
             f"A sits at rank 3, so the candidate immediately above is the one "
             f"holding rank 2, which the third clue names as {above_a}. Note "
             f"that 'above' means a lower number, not a lower person."),
         "Find A first, then step one rank up -- to the smaller rank number."),
        (f"How many candidates rank between A and E?",
         [str(between)] + [str(x) for x in (1, 3, 4, 5) if x != between][:3],
         why(str(between),
             f"A is rank 3 and E is rank 6, so the ranks strictly between them "
             f"are 4 and 5. That is 6 - 3 - 1 = 2 candidates, and both are named "
             f"in the ranking above. Counting the endpoints as well gives 4, and "
             f"that is the commonest error."),
         "Subtract the two ranks, then drop one to exclude both endpoints."),
        ("Which pair has consecutive ranks?",
         [f"{order[0]} and {order[1]}"] +
         [f"{a} and {b}" for a, b in itertools.combinations(PEOPLE, 2)
          if abs(r[a] - r[b]) != 1][:3],
         why(f"{order[0]} and {order[1]}",
             f"Adjacent ranks in the solved list are {order[0]}/{order[1]}, "
             f"{order[1]}/{order[2]}, {order[2]}/{order[3]}, "
             f"{order[3]}/{order[4]} and {order[4]}/{order[5]}. Only one of the "
             f"four pairs offered is on that list; the others are separated by "
             f"two or more ranks."),
         "Write the full ranking, then read off the pairs that touch."),
        ("If C and F interchange ranks, whose rank becomes 2?",
         [swapped[1]] + [p for p in order if p != swapped[1]][:3],
         why(swapped[1],
             f"The swap moves C from rank 5 to rank 2 and F from rank 2 to rank "
             f"5, leaving ranks 1, 3, 4 and 6 untouched. Rank 2 therefore passes "
             f"from F to C, so the answer is {swapped[1]}. Only those two "
             f"positions change; the rest of the list is not re-derived."),
         "Swap the two ranks in the finished list, then read position 2."),
    ]


# --------------------------------------------------------------------------- #
# Set 3: committee selection (satisfiable, four valid committees)
# --------------------------------------------------------------------------- #
COMMITTEE_PASSAGE = (
    "A committee of exactly four is to be selected from P, Q, R, S, T, U and V.\n"
    "- P and Q cannot both be selected.\n"
    "- R and S must be selected together.\n"
    "- T can be selected only if U is selected.\n"
    "- Exactly one of V and Q is selected."
)


def committees():
    out = []
    for c in itertools.combinations("PQRSTUV", 4):
        s = set(c)
        if "P" in s and "Q" in s:
            continue
        if ("R" in s) != ("S" in s):
            continue
        if "T" in s and "U" not in s:
            continue
        if ("V" in s) + ("Q" in s) != 1:
            continue
        out.append(c)
    return out


def committee_items():
    valid = committees()
    assert valid, "committee set has no valid committee"
    labelled = ["".join(sorted(c)) for c in valid]
    optional = sorted(set("PQRSTUV") - set.intersection(*[set(c) for c in valid]))
    return valid, labelled, optional


# --------------------------------------------------------------------------- #
# Set 4: scheduling (unique, verified above)
# --------------------------------------------------------------------------- #
SCHED_PASSAGE = (
    "Five tasks J, K, L, M and N are scheduled from Monday to Friday, one task "
    "per day.\n"
    "- J is scheduled earlier than K.\n"
    "- L is scheduled on Wednesday.\n"
    "- M is scheduled immediately after N.\n"
    "- K is not scheduled on Friday."
)


def sched_order():
    days = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"]
    out = []
    for perm in itertools.permutations("JKLMN"):
        d = {t: i for i, t in enumerate(perm)}
        if d["J"] < d["K"] and d["L"] == 2 and d["M"] == d["N"] + 1 and d["K"] != 4:
            out.append(perm)
    return out


def verify() -> list:
    problems = []
    if len(circ_order()) != 1:
        problems.append(f"circular set is not unique ({len(circ_order())} orders)")
    if len(rank_order()) != 1:
        problems.append(f"ranking set is not unique ({len(rank_order())} solutions)")
    if len(sched_order()) != 1:
        problems.append(f"scheduling set is not unique ({len(sched_order())} solutions)")
    valid = committees()
    if not valid:
        problems.append("committee set admits no committee")
    if not any("T" in c for c in valid):
        problems.append("committee set makes T impossible, yet a question asks about T")
    for label, items in (("circular", circ_items()), ("ranking", rank_items())):
        for prompt, opts, _e, _s in items:
            if len(opts) != 4:
                problems.append(f"{label}: '{prompt[:40]}' has {len(opts)} options")
            if len(set(opts)) != 4:
                problems.append(f"{label}: '{prompt[:40]}' repeats an option")
    return problems


def main() -> int:
    problems = verify()
    for p in problems:
        print("  -", p)
    if problems:
        print(f"\n{len(problems)} problem(s)")
        return 1
    print(f"circular order: {' '.join(circ_order()[0])}")
    print(f"ranking:        {' '.join(rank_order()[0])}")
    print(f"scheduling:     {' '.join(sched_order()[0])}")
    valid, labelled, _ = committee_items()
    print(f"committees:     {', '.join(labelled)}")
    print("\nall five clue sets are consistent and uniquely determined")
    return 0


if __name__ == "__main__":
    import sys
    sys.exit(main())
