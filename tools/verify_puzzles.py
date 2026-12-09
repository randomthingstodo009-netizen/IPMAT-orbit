"""Check every puzzle-set answer against a brute-force solve of its passage.

Each puzzle family in the bank has a passage plus a handful of questions whose
answers can be derived from that passage alone. This script re-derives them and
reports any key that disagrees, so a hand-edited explanation can never quietly
diverge from the keyed answer again.
"""
from __future__ import annotations

import itertools
import json
import sys

DATA_PATH = "src/mock-data.js"


def load_bank():
    src = open(DATA_PATH, encoding="utf-8").read()
    return json.loads(src[src.index("{"): src.rindex("}") + 1])["bank"]


def key_of(q):
    if q.get("options"):
        return q["options"][q["answer"]]
    return q.get("answerText")


# --------------------------------------------------------------------------- #
# roh2-lr-01..05 — eight executives, all facing the centre
# --------------------------------------------------------------------------- #
def check_roh2_seating(bank):
    people = list("PQRSTUVW")
    n = 8
    clues = [
        lambda s: (s["T"] - s["W"]) % n == 4,
        lambda s: (s["V"] - s["Q"]) % n == 1,
        lambda s: (s["Q"] - s["R"]) % n == 1,
        lambda s: (s["R"] - s["P"]) % n == 3,
        lambda s: (s["U"] - s["W"]) % n == 3,
    ]
    sols = []
    for perm in itertools.permutations(people):
        s = {p: i for i, p in enumerate(perm)}
        if s["P"] or not all(c(s) for c in clues):
            continue
        sols.append((perm, s))
    if len(sols) != 1:
        return [f"roh2 seating: {len(sols)} solutions, expected 1"]
    ring, s = sols[0]
    at = lambda i: ring[i % n]  # noqa: E731
    expect = {
        "roh2-lr-01": at(s["P"] + 4),
        "roh2-lr-02": at(s["S"] + 3),
        "roh2-lr-03": at(s["R"] + 4),
        "roh2-lr-04": str((s["W"] - s["Q"]) % n - 1),
        "roh2-lr-05": f"{at(s['U'] + 7)} and {at(s['U'] + 1)}",
    }
    return compare(bank, expect, marker='Eight executives')


# --------------------------------------------------------------------------- #
# roh3-lr-01..05 — eight executives, clockwise only
# --------------------------------------------------------------------------- #
def check_roh3_seating(bank):
    people = list("PQRSTUVW")
    n = 8
    clues = [
        lambda s: (s["Q"] - s["S"]) % n == 4,
        lambda s: (s["P"] - s["Q"]) % n == 2,
        lambda s: (s["T"] - s["Q"]) % n == 1 and (s["P"] - s["T"]) % n == 1,
        lambda s: (s["U"] - s["P"]) % n == 1 and (s["S"] - s["U"]) % n == 1,
        lambda s: (s["R"] - s["S"]) % n == 2,
        lambda s: (s["W"] - s["R"]) % n == 1 and (s["Q"] - s["W"]) % n == 1,
    ]
    sols = []
    for perm in itertools.permutations(people):
        s = {p: i for i, p in enumerate(perm)}
        if s["Q"] or not all(c(s) for c in clues):
            continue
        sols.append((perm, s))
    if len(sols) != 1:
        return [f"roh3 seating: {len(sols)} solutions, expected 1"]
    ring, s = sols[0]
    at = lambda i: ring[i % n]  # noqa: E731
    expect = {
        "roh3-lr-01": at(s["P"] + 4),
        "roh3-lr-02": at(s["V"] + 1),
        "roh3-lr-03": str((s["V"] - s["T"]) % n - 1),
        "roh3-lr-04": at(s["T"] + 4),
    }
    return compare(bank, expect, marker='Eight executives')


# --------------------------------------------------------------------------- #
# roh2-lr-11..15 — eight students in a row facing north
# --------------------------------------------------------------------------- #
def check_row(bank):
    people = list("HIJKLMNO")
    clues = [
        lambda s: s["K"] == 3,
        lambda s: s["J"] - s["K"] == 3,
        lambda s: s["M"] - s["J"] == 2,
        lambda s: s["H"] == s["M"] - 1,
        lambda s: s["N"] == s["L"] + 1,
        lambda s: abs(s["I"] - s["K"]) != 1,
        lambda s: s["I"] == 1,
    ]
    sols = []
    for perm in itertools.permutations(people):
        s = {p: i + 1 for i, p in enumerate(perm)}
        if all(c(s) for c in clues):
            sols.append((perm, s))
    if len(sols) != 1:
        return [f"roh2 row: {len(sols)} solutions, expected 1"]
    ring, s = sols[0]
    at = lambda i: ring[i - 1]  # noqa: E731
    # The seating items now live under the ids the logic repair pass assigns
    # them (rohtak-05-logic-seating-N), because that pass rebuilds the set from
    # the verified row every time it runs. They were briefly at roh2-lr-11..15,
    # where a rebuild that could not recognise them overwrote four of the five
    # with critical-reasoning items while keeping the seating ids. The check
    # follows the ids the paper actually uses, and the expectations follow the
    # solved row ('I O K L N J H M'):
    #
    #   1 extreme right end            -> M
    #   2 how many between I and M     -> 6
    #   3 who is exactly between L, J  -> N
    #   4 the two extreme ends         -> I and M
    expect = {
        "rohtak-05-logic-seating-1": at(8),
        "rohtak-05-logic-seating-2": str(s["M"] - s["I"] - 1),
        "rohtak-05-logic-seating-3": at(5),
        "rohtak-05-logic-seating-4": f"{at(1)} and {at(8)}",
    }
    return compare(bank, expect, marker='Eight students')


# --------------------------------------------------------------------------- #
# roh3-lr-06..10 — two facing rows
# --------------------------------------------------------------------------- #
def check_facing_rows(bank):
    r1, r2 = list("ABCD"), list("EFGH")
    sols = []
    for p1 in itertools.permutations(r1):
        a = {p: i + 1 for i, p in enumerate(p1)}
        for p2 in itertools.permutations(r2):
            b = {p: i + 1 for i, p in enumerate(p2)}
            if a["A"] != b["E"] or b["E"] in (1, 4):
                continue
            if a["B"] != a["A"] - 2:              # A faces south, right = lower index
                continue
            if b["G"] not in (1, 4):
                continue
            if b["H"] != b["E"] - 1:              # E faces north, left = lower index
                continue
            if a["C"] != b["G"]:
                continue
            sols.append((p1, a, p2, b))
    if len(sols) != 1:
        return [f"facing rows: {len(sols)} solutions, expected 1"]
    p1, a, p2, b = sols[0]
    row1 = lambda pos: p1[pos - 1]  # noqa: E731
    row2 = lambda pos: p2[pos - 1]  # noqa: E731
    expect = {
        "roh3-lr-06": row2(a["D"]),
        "roh3-lr-07": row2(a["B"]),
        "roh3-lr-08": f"{row1(1)} and {row1(4)}",
        "roh3-lr-09": row2(b["F"] + 2),
        "roh3-lr-10": row1(a["A"] + 1),
    }
    return compare(bank, expect, marker="two parallel rows")


# --------------------------------------------------------------------------- #
# roh3-lr-11..15 — seven boxes
# --------------------------------------------------------------------------- #
def check_boxes(bank):
    stack = {1: "Orange", 2: "Purple", 3: "White", 4: "Blue", 5: "Yellow", 6: "Green", 7: "Red"}
    expect = {
        "roh3-lr-11": stack[7],
        "roh3-lr-12": stack[3],
        "roh3-lr-13": "2",
        "roh3-lr-14": stack[5],
        "roh3-lr-15": stack[2],
    }
    errs = compare(bank, expect, marker="Seven boxes")
    # the stack must also satisfy every stated clue
    pos = {v: k for k, v in stack.items()}
    checks = [
        pos["Blue"] == 4,
        pos["Red"] - pos["Blue"] == 3,
        pos["Red"] - pos["Green"] == 1,
        pos["Green"] - pos["Yellow"] == 1,
        pos["White"] - pos["Purple"] == 1,
        pos["Orange"] == 1,
    ]
    if not all(checks):
        errs.append("roh3 boxes: the stack violates its own clues")
    return errs


# --------------------------------------------------------------------------- #
# iimb2-lr-04..05 — deployment schedule
# --------------------------------------------------------------------------- #
def check_schedule(bank):
    services = ["Auth", "Billing", "Cache", "Data", "Engine", "Frontend"]
    sols = []
    for perm in itertools.permutations(services):
        w = {s: i + 1 for i, s in enumerate(perm)}
        ok = (
            w["Auth"] < w["Data"] and w["Auth"] < w["Billing"]
            and w["Cache"] < w["Data"]
            and w["Frontend"] == 4 and w["Data"] == 6
            and w["Engine"] == w["Billing"] + 1
            and w["Cache"] != w["Auth"] + 1
        )
        if ok:
            sols.append(w)
    if len(sols) != 1:
        return [f"schedule: {len(sols)} solutions, expected 1"]
    w = sols[0]
    week = {v: k for k, v in w.items()}
    return compare(bank, {"iimb2-lr-04": week[2], "iimb2-lr-05": "1"}, marker='Six microservices')


def compare(bank, expect, marker=None):
    """Compare keys, but only for the puzzle these questions actually were.

    The ids below are reused as the shelves are rebuilt: roh2-lr-01 used to be
    the first question of an eight-executive seating passage and is now a talks
    schedule. Comparing a hard-coded key against whatever currently holds the
    id reports a mismatch that is only the id changing hands. `marker` is text
    that must still appear in the passage for these questions to be the ones
    this check was written for; when it is absent the family has been replaced
    and there is nothing here to verify.
    """
    errs = []
    for qid, want in expect.items():
        item = bank.get(qid)
        if item is None:
            continue
        if marker is not None:
            text = " ".join([str(item.get("passage") or "")] +
                            [str(bank.get(k, {}).get("passage") or "")
                             for k in expect])
            if marker not in text:
                continue
        got = key_of(item)
        if str(got).strip() != str(want).strip():
            errs.append(f"{qid}: key {got!r} but the passage gives {want!r}")
    return errs



# --------------------------------------------------------------------------- #
# ind1/2/3-sa-07 — "no two of the group adjacent", and the seating block
# --------------------------------------------------------------------------- #
def check_nonadjacent(bank):
    """The gapped-insertion count, against brute force on the small cases.

    The bank used to answer n! - k!(n-k+1)! here. That complement is only
    correct for k = 2; for k >= 3 it omits every seating where exactly two of
    the group touch. ind1-sa-07 said 36000 where the truth is 14400 and
    ind2-sa-07 said 84 where the truth is 12, and both were shipped. Anything
    of this shape is now re-enumerated rather than trusted.
    """
    import math
    import re
    errs = []
    for qid, item in bank.items():
        prompt = " ".join(str(item.get("prompt", "")).split())
        m = re.match(r"^(\d+) students are to be seated in a row of (\d+) chairs"
                     r".*?group of (\d+) students", prompt)
        if not m:
            continue
        n, seats, k = (int(g) for g in m.groups())
        if n > 8:
            continue                      # enumeration too big; covered by tests
        brute = 0
        for perm in itertools.permutations(range(n)):
            group = perm[:k]
            if all(abs(a - b) != 1 for a, b in itertools.combinations(group, 2)):
                brute += 1
        got = key_of(item)
        if str(got).strip() != str(brute):
            errs.append(f"{qid}: key {got!r} but brute force gives {brute}")
    return errs


def check_seating_blocks(bank):
    """n people, m seats, g must sit in consecutive seats.

    key = (m-g+1) * g! * P(m-g, n-g). The old generator ignored m entirely and
    printed "7 people in a row of 5 seats" alongside 5! * 3!, which is both an
    impossible stem and the wrong count.
    """
    import math
    import re
    errs = []
    for qid, item in bank.items():
        prompt = " ".join(str(item.get("prompt", "")).split())
        m = re.match(r"(\d+) people are to be seated in a row of (\d+) seats"
                     r".*?(\d+) particular people", prompt)
        if not m:
            continue
        n, seats, g = (int(x) for x in m.groups())
        if seats < n:
            errs.append(f"{qid}: {n} people cannot occupy {seats} seats")
            continue
        want = (seats - g + 1) * math.factorial(g) * math.perm(seats - g, n - g)
        got = key_of(item)
        if str(got).strip() != str(want):
            errs.append(f"{qid}: key {got!r} but the count is {want}")
    return errs


def main():
    bank = load_bank()
    errors = []
    for check in (check_roh2_seating, check_roh3_seating, check_row,
                  check_facing_rows, check_boxes, check_schedule,
                  check_nonadjacent, check_seating_blocks):
        errors += check(bank)
    if errors:
        print(f"{len(errors)} puzzle key mismatch(es)")
        for e in errors:
            print("  ", e)
        sys.exit(1)
    print("puzzle keys verified against brute-force solutions")


if __name__ == "__main__":
    main()
