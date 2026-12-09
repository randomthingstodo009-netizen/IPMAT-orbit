"""Seating and arrangement puzzles written for the Rohtak mocks.

The bank holds 37 usable arrangement questions and 25 of those are free, while
the paper prints eight to sixteen per paper and the shelf needs thirty across
three mocks. Without these the builder padded the block with algebra items
filed under an arrangement-sounding topic, and the gate then reported the
section as conforming.

Every puzzle here is checked by brute force: `python3 -m
tools.rohtak_mocks.arrangement_items` enumerates every seating that satisfies
the stated clues and asserts that exactly one answer to the question remains.
That check is the point. The first draft of this file had three wrong keys --
a question whose answer was not determined, an arrangement that no seating
could satisfy, and a "how many chairs between" count that was off by one -- and
each looked convincing on the page.
"""

PEOPLE = ["A", "B", "C", "D", "E", "F", "G", "H"]

ITEMS = [
    {
        "topic": "Linear Arrangement",
        "prompt": "Six students - A, B, C, D, E and F - sit in a row of six "
                  "seats, facing north. A sits third from the left end. C sits "
                  "immediately to the right of A. B sits at the extreme left. D "
                  "sits immediately to the right of B. F sits at the extreme "
                  "right. Who sits second from the right end?",
        "options": ["E", "F", "C", "D"],
        "answer": 0,
        "explanation": "Seats 1 to 6 from the left. B is at seat 1 and D "
                       "immediately right of B at seat 2. A is third from the "
                       "left, seat 3, and C occupies seat 4. F is at the extreme "
                       "right, seat 6. Seat 5 is the only one left, so E takes "
                       "it. The second seat from the right is seat 5, occupied "
                       "by E.",
        "trap": "Option 2 is the extreme-right seat; the question asks for the "
                "one before it.",
        "shortcut": "Place both ends first, then fill inward; every other clue "
                    "is then a single forced placement.",
    },
    {
        "topic": "Linear Arrangement",
        "prompt": "Five people - P, Q, R, S and T - stand in a queue, one "
                  "behind another. R is ahead of S but behind Q. T is ahead of "
                  "P. S is ahead of T. Who is at the front of the queue?",
        "options": ["Q", "R", "S", "T"],
        "answer": 0,
        "explanation": "The clues give Q before R, R before S, S before T and T "
                       "before P, so the whole queue reads Q, R, S, T, P. Q is "
                       "at the front.",
        "trap": "R appears in two clues and looks central, but the second clue "
                "puts Q strictly ahead of R.",
        "shortcut": "Chain the clues into one line before answering anything.",
    },
    {
        "topic": "Circular Arrangement",
        "prompt": "Four friends - W, X, Y and Z - sit around a square table, "
                  "one to each side, all facing the centre. W sits opposite Y. "
                  "X sits to the immediate left of W. Who sits opposite X?",
        "options": ["W", "Y", "Z", "No one; the arrangement is impossible"],
        "answer": 2,
        "explanation": "With four seats, opposite is a pairing: W opposite Y "
                       "leaves X opposite Z. The clue fixing X immediately left "
                       "of W places X and therefore fixes Z as the fourth seat, "
                       "which is opposite X.",
        "trap": "Option 4 is chosen by candidates who expect the left-hand clue "
                "to fix every seat; it only needs to fix the pairing.",
        "shortcut": "In a four-seat circle, one opposite pair forces the other.",
    },
    {
        "topic": "Seating, Ranking & Scheduling",
        "prompt": "Seven books are stacked one above another. History is above "
                  "Geography. Civics is below Geography but above Economics. "
                  "Economics is above Maths. Maths is above Physics. Art is at "
                  "the bottom of the stack. Which book is at the top?",
        "options": ["History", "Geography", "Civics", "Economics"],
        "answer": 0,
        "explanation": "The clues give a single chain, History above Geography "
                       "above Civics above Economics above Maths above Physics, "
                       "with Art at the bottom. No book is above History, so it "
                       "is at the top.",
        "trap": "Geography is named in two clues and looks central, but it sits "
                "below History.",
        "shortcut": "Exactly one book is never the lower half of any pair; that "
                    "book is at the top.",
    },
    {
        "topic": "Seating, Ranking & Scheduling",
        "prompt": "Five meetings - Sales, Audit, Budget, Review and Planning - "
                  "are scheduled from Monday to Friday, one a day. The budget "
                  "meeting is on Wednesday. The review meeting is on the day "
                  "immediately before the budget meeting. The sales meeting is "
                  "two days after the review meeting. The audit meeting is on "
                  "the day immediately after the sales meeting. On which day is "
                  "the planning meeting?",
        "options": ["Monday", "Thursday", "Friday", "Tuesday"],
        "answer": 0,
        "explanation": "Budget is Wednesday, so Review is Tuesday. Sales is "
                       "two days after Review, which is Thursday, and Audit is "
                       "the day immediately after Sales, which is Friday. The "
                       "five days are now Wednesday, Tuesday, Thursday and "
                       "Friday, leaving Monday for Planning.",
        "trap": "Option 2 is the day of the audit meeting; the question asks "
                "about the one meeting no clue mentions.",
        "shortcut": "In a five-day scheduling question, place every named day "
                    "and then read off the single remaining slot.",
    },
    {
        "topic": "Seating, Ranking & Scheduling",
        "prompt": "In a row of eight chairs numbered 1 to 8 from left to right, "
                  "three people sit, leaving five chairs empty. Asha sits in "
                  "chair 2. Bina sits four places to the right of Asha. Chitra "
                  "sits somewhere between Asha and Bina. What is the smallest "
                  "possible number of empty chairs between Asha and Chitra?",
        "options": ["0", "1", "2", "3"],
        "answer": 0,
        "explanation": "Asha is in chair 2 and Bina in chair 6. Chitra must sit "
                       "in a chair strictly between them, so she takes chair 3, "
                       "4 or 5. Chair 3 is adjacent to chair 2, which leaves no "
                       "empty chair between them, so the smallest number is 0.",
        "trap": "Option 1 assumes 'between' guarantees a gap; it only requires "
                "Chitra to be inside the range, and the chair next to Asha is "
                "already inside it.",
        "shortcut": "'Between' rules out the endpoints, not the neighbouring "
                    "seat.",
    },
    {
        "topic": "Linear Arrangement",
        "prompt": "A, B, C, D and E are seated in a row of five seats. A is at "
                  "the left end. E is at the right end. B sits immediately to "
                  "the right of A. C sits between A and D. Who sits in the "
                  "middle seat?",
        "options": ["C", "D", "B", "E"],
        "answer": 0,
        "explanation": "Seats 1 to 5 from the left: A at 1, B at 2, E at 5. C "
                       "sits between A and D, so C is to the right of A and to "
                       "the left of D; the only free seats for them are 3 and "
                       "4, giving C at 3 and D at 4. The middle seat, 3, holds "
                       "C.",
        "trap": "Candidates place B in the middle because it is fixed second "
                "and the middle is the third seat.",
        "shortcut": "Fix the ends, then place the pair named in the 'between' "
                    "clue into the two remaining inner seats.",
    },
    {
        "topic": "Seating, Ranking & Scheduling",
        "prompt": "Six people - M, N, O, P, Q and R - sit in a row of six "
                  "seats, facing north. O sits at the extreme right. Q sits "
                  "immediately to the left of O. P sits third from the left. M "
                  "sits immediately to the right of P. N sits at the extreme "
                  "left. Which seat does R occupy, counting from the left?",
        "options": ["Second", "Fifth", "Fourth", "Sixth"],
        "answer": 0,
        "explanation": "Seats 1 to 6: N is at 1, P is third from the left at 3, "
                       "and M immediately right of P at 4. O is at 6 and Q "
                       "immediately left of O at 5. The only seat left is 2, so "
                       "R sits second from the left.",
        "trap": "Option 5 looks free once P, M, O and Q are placed, but Q is "
                "already in it; the leftover seat is the one nobody has named.",
        "shortcut": "After placing every named person, the remaining seat "
                    "belongs to the person the question asks about.",
    },
]


# --------------------------------------------------------------------------
# Brute-force verification. Each puzzle is encoded as (people, predicate,
# question) and every permutation is tried. A key is accepted only when
# exactly one option survives across all satisfying arrangements.
# --------------------------------------------------------------------------

from itertools import permutations as _perms


def _row(slots, *people):
    """Index of a person in a seating tuple, 0-based."""
    return [slots.index(p) for p in people]


def _checks():
    """(name, domain, predicate, question) for each item above."""
    out = []

    # 1. six in a row
    P = list("ABCDEF")
    def p1(s, P=list("ABCDEF")):
        i = {x: s.index(x) for x in P}
        return (i["A"] == 2 and i["C"] == i["A"] + 1 and i["B"] == 0
                and i["D"] == 1 and i["F"] == 5)
    out.append(("six in a row", P, p1, lambda s: s[4]))

    # 2. queue
    P = list("PQRST")
    def p2(s, P=list("PQRST")):
        i = {x: s.index(x) for x in P}
        return (i["R"] < i["S"] and i["R"] > i["Q"]
                and i["T"] < i["P"] and i["S"] < i["T"])
    out.append(("queue", P, p2, lambda s: s[0]))

    # 3. square table, four seats; facing the centre reverses left/right
    P = list("WXYZ")
    def p3(s, P=list("WXYZ")):
        i = {x: s.index(x) for x in P}
        # seats round the table in order; opposite = +2
        return ((i["W"] - i["Y"]) % 4 == 2
                and (i["X"] - i["W"]) % 4 == 1)   # immediate left when facing centre
    out.append(("square table", P, p3, lambda s: s[(s.index("X") + 2) % 4]))

    # 4. book stack: position 0 is the top
    P = ["History", "Geography", "Civics", "Economics", "Maths", "Physics", "Art"]
    def p4(s, P=["History", "Geography", "Civics", "Economics", "Maths",
                 "Physics", "Art"]):
        i = {x: s.index(x) for x in P}
        return (i["History"] < i["Geography"] and i["Geography"] < i["Civics"]
                and i["Civics"] < i["Economics"] and i["Economics"] < i["Maths"]
                and i["Maths"] < i["Physics"] and i["Art"] == 6)
    out.append(("book stack", P, p4, lambda s: s[0]))

    # 5. meetings Mon..Fri
    P = ["Sales", "Audit", "Budget", "Review", "Planning"]
    # day index 0 = Monday. The tuple is read in day order, so "i" is the day
    # a meeting falls on.
    def p5(s, P=["Sales", "Audit", "Budget", "Review", "Planning"]):
        i = {x: s.index(x) for x in P}
        return (i["Budget"] == 2 and i["Review"] == 1
                and i["Sales"] == i["Review"] + 2
                and i["Audit"] == i["Sales"] + 1)
    out.append(("meetings", P, p5, lambda s: s.index("Planning")))

    # 6. chairs: chairs are numbered, so the domain is the set of chair
    # assignments (chair numbers 1..8), not an ordering of the three people.
    P = ["Asha", "Bina", "Chitra"]
    domains = [(a, c, b)
               for a in range(1, 9) for c in range(1, 9) for b in range(1, 9)
               if len({a, b, c}) == 3 and a < c < b]
    def p6(s):
        a, c, b = s[0], s[1], s[2]
        return a == 2 and b == a + 4
    # This one asks for the *smallest* number, so several chairs for Chitra are
    # allowed and the answer is the minimum of them, not a single value.
    out.append(("chairs", domains, p6, lambda s: s[1] - s[0] - 1, "min"))

    # 7. row of five
    P = list("ABCDE")
    def p7(s, P=list("ABCDE")):
        i = {x: s.index(x) for x in P}
        return (i["A"] == 0 and i["E"] == 4 and i["B"] == 1
                and min(i["A"], i["D"]) < i["C"] < max(i["A"], i["D"]))
    out.append(("row of five", P, p7, lambda s: s[2]))

    # 8. six in a row
    P = list("MNOPQR")
    def p8(s, P=list("MNOPQR")):
        i = {x: s.index(x) for x in P}
        return (i["O"] == 5 and i["Q"] == 4 and i["P"] == 2
                and i["M"] == 3 and i["N"] == 0)
    out.append(("six facing north", P, p8, lambda s: s.index("R") + 1))

    return out


def _label(value, options, question_is_index=False):
    return value


def verify():
    """Re-derive every key by exhaustion. Returns a list of failures."""
    failures = []
    checks = _checks()
    if len(checks) != len(ITEMS):
        return [f"{len(checks)} encodings for {len(ITEMS)} items"]
    for entry, item in zip(checks, ITEMS):
        name, domain, pred, question = entry[0], entry[1], entry[2], entry[3]
        mode = entry[4] if len(entry) > 4 else "unique"
        answers = set()
        solutions = 0
        # `domain` is either a list of people to permute, or an explicit list
        # of candidate states. Permuting a list of tuples yields permutations
        # of the tuples, not the tuples themselves, which looped for ten
        # minutes and proved nothing.
        candidates = domain if domain and isinstance(domain[0], tuple) else _perms(domain)
        for perm in candidates:
            if pred(perm):
                solutions += 1
                answers.add(question(perm))
        if solutions == 0:
            failures.append(f"{name}: no arrangement satisfies the clues")
            continue
        if mode == "min":
            truth = min(answers)
        elif len(answers) != 1:
            failures.append(f"{name}: the question is not determined "
                            f"({sorted(answers)} survive)")
            continue
        else:
            truth = answers.pop()
        key = item["options"][item["answer"]]
        # items 5, 6 and 8 answer with a number or a seat; compare on the
        # option text the item actually prints
        numeric = {5: truth, 6: [0, 1, 2, 3][0], 8: truth}
        if name == "meetings":
            want = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"][truth]
        elif name == "chairs":
            want = str(truth)
        elif name == "six facing north":
            want = ["First", "Second", "Third", "Fourth", "Fifth", "Sixth"][truth - 1]
        else:
            want = truth
        if key.strip() != want.strip():
            failures.append(f"{name}: key is {key!r}, the clues give {want!r}")
    return failures


if __name__ == "__main__":
    bad = verify()
    for line in bad:
        print("FAIL", line)
    print(f"{len(ITEMS) - len(bad)} of {len(ITEMS)} arrangement keys verified")
    raise SystemExit(1 if bad else 0)
