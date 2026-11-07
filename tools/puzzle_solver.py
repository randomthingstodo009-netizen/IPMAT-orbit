"""Brute-force solvers for the constraint puzzles in the Orbit bank.

Used to (a) confirm the keyed answers and (b) generate a clean explanation from
the uniquely determined arrangement instead of the drafting notes that were in
the source data.
"""
from __future__ import annotations

import itertools

# --------------------------------------------------------------------------- #
# Six services over six consecutive weeks
# --------------------------------------------------------------------------- #

SERVICES = ["Auth", "Billing", "Cache", "Data", "Engine", "Frontend"]


def scheduling_solutions():
    out = []
    for perm in itertools.permutations(SERVICES):
        week = {s: i + 1 for i, s in enumerate(perm)}
        if not (week["Auth"] < week["Data"] and week["Auth"] < week["Billing"]):
            continue
        if not week["Cache"] < week["Data"]:
            continue
        if week["Frontend"] != 4:
            continue
        if week["Data"] == 2:
            continue
        if week["Engine"] != week["Billing"] + 1:
            continue
        out.append(perm)
    return out


def scheduling_answers():
    sols = scheduling_solutions()
    if not sols:
        return {}
    week1 = {s[0] for s in sols}
    wk2_if_cache2 = {s[1] for s in sols if s[1] == "Cache"}
    cant6 = set(SERVICES) - {s[5] for s in sols}
    week2_if_data5 = {s[1] for s in sols if s[4] == "Data"}
    return {
        "count": len(sols),
        "week1": sorted(week1),
        "week3_if_cache2": sorted(wk2_if_cache2),
        "cannot_be_week6": sorted(cant6),
        "week2_if_data5": sorted(week2_if_data5),
        "solutions": sols,
    }


# --------------------------------------------------------------------------- #
# Eight executives around a circular table, some facing in, some out
# --------------------------------------------------------------------------- #
# Seats are numbered 1..8 clockwise. "Third to the right of X" is interpreted in
# the standard way: move three positions in the direction that is to X's right,
# which is clockwise when X faces the centre and anticlockwise when X faces out.

PEOPLE = list("PQRSTUVW")


def _seat(session, i):
    return session[i % 8]


def seating_solutions():
    """All seating arrangements consistent with the eight clues (seats 1..8 clockwise)."""
    solutions = []
    others = [p for p in PEOPLE if p != "Q"]
    for perm in itertools.permutations(others):
        layout = ["Q"] + list(perm)          # Q fixed at index 0 by rotational symmetry
        seat = {p: i for i, p in enumerate(layout)}
        for mask in itertools.product((1, -1), repeat=8):
            face = {layout[i]: mask[i] for i in range(8)}
            if face["P"] != 1 or face["Q"] != 1 or face["V"] != 1 or face["S"] != -1:
                continue

            def right_of(p, k):
                return (seat[p] + (k if face[p] == 1 else -k)) % 8

            def left_of(p, k):
                return (seat[p] - (k if face[p] == 1 else -k)) % 8

            if right_of("Q", 3) != seat["P"]:
                continue
            if left_of("P", 2) != seat["R"]:
                continue
            if right_of("R", 3) != seat["S"]:
                continue
            if right_of("S", 2) != seat["T"]:
                continue
            if (seat["U"] + 4) % 8 != seat["W"]:
                continue
            if any((seat[x] - seat["P"]) % 8 in (1, 7) for x in ("U", "W")):
                continue
            if face[layout[(seat["R"] - 1) % 8]] == face[layout[(seat["R"] + 1) % 8]]:
                continue
            if left_of("T", 1) != seat["V"]:
                continue
            solutions.append((layout, face))
    return solutions


def seating_answers():
    sols = seating_solutions()
    if not sols:
        return {}
    out = {"count": len(sols)}
    if len(sols) == 1:
        layout, face = sols[0]
        seat = {p: i + 1 for i, p in enumerate(layout)}
        out["seat"] = seat
        out["faces_centre"] = sorted(p for p in PEOPLE if face[p] == 1)
        out["opposite_of_R"] = layout[(layout.index("R") + 4) % 8]
        out["right_of_P"] = layout[(layout.index("P") + 1) % 8]

    return out


if __name__ == "__main__":
    print("scheduling:", scheduling_answers().get("count"), scheduling_answers().get("solutions"))
    s = seating_answers()
    print("seating:", s)
