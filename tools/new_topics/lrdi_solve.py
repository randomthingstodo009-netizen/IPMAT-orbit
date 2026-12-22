"""Brute-force solvers for the LRDI puzzles.

Every puzzle in the LRDI sets is expressed here as a set of constraints, not as
prose. The solver enumerates the whole space and the set is only allowed to ship
if the clues pin the arrangement down to one solution, except for P2, whose two
valid layouts are deliberate and are tested as a pair. Each question's answer
is then read off the solution set rather than typed by hand.

    python3 tools/new_topics/lrdi_solve.py
"""

import itertools
import sys


def solutions(perms, constraints):
    return [p for p in perms if all(c(p) for c in constraints)]


def unique(perms, constraints, label):
    found = solutions(perms, constraints)
    if len(found) != 1:
        raise SystemExit(f"{label}: {len(found)} solutions, expected exactly 1")
    return found[0]


# --------------------------------------------------------------------------- #
# P1 - seven people in a row facing north
# --------------------------------------------------------------------------- #

P1_PEOPLE = "A B C D E F G".split()


def p1():
    """Row of seven, positions 1..7 from the left."""
    perms = itertools.permutations(P1_PEOPLE)
    cons = [
        lambda p: p.index("A") == 6,                     # A at the extreme right
        lambda p: p.index("B") == 3,                     # B fourth from the left
        lambda p: p.index("C") == p.index("D") - 1,      # C immediately left of D
        lambda p: p.index("E") == p.index("G") + 1,      # E immediately right of G
        lambda p: p.index("F") == 0,                     # F at the extreme left
        lambda p: abs(p.index("G") - p.index("B")) != 1,  # G not beside B
    ]
    return unique(perms, cons, "p1")


# --------------------------------------------------------------------------- #
# P2 - six people around a circle facing the centre
# --------------------------------------------------------------------------- #

P2_PEOPLE = "P Q R S T U V W".split()


def p2_solutions():
    """Eight-person circular caselet; return every layout, fixing P at seat 1."""
    perms = [p for p in itertools.permutations(P2_PEOPLE) if p[0] == "P"]
    def adjacent(p, a, b):
        return (p.index(a) - p.index(b)) % 8 in (1, 7)
    cons = [
        lambda p: p.index("T") == 4,                       # T opposite P
        lambda p: p.index("R") == 7,                       # R immediately ccw of P
        lambda p: p.index("S") == (p.index("U") + 2) % 8, # S two cw of U
        lambda p: not adjacent(p, "Q", "R"),
        lambda p: (p.index("V") - p.index("W")) % 8 != 4, # V/W not opposite
        lambda p: not adjacent(p, "U", "T"),
    ]
    found = [p for p in perms if all(c(p) for c in cons)]
    expected = {tuple("PUQSTVWR"), tuple("PUQSTWVR")}
    if set(found) != expected:
        raise SystemExit(f"p2: layouts {found!r}, expected {sorted(expected)!r}")
    return found


def p2():
    """First valid circular layout, retained for callers needing one ordering."""
    return p2_solutions()[0]


# --------------------------------------------------------------------------- #
# P3 - six floors, one person per floor
# --------------------------------------------------------------------------- #

P3_PEOPLE = "K L M N O W".split()


def p3():
    """pos[0] is floor 1, pos[5] is floor 6."""
    perms = itertools.permutations(P3_PEOPLE)
    cons = [
        lambda p: p.index("M") == 5,                     # M on the top floor
        lambda p: p.index("K") == p.index("N") + 1,      # K immediately above N
        lambda p: p.index("L") < p.index("O") < p.index("W"),   # L below O below W
        lambda p: abs(p.index("K") - p.index("W")) == 1,  # K on a floor beside W
    ]
    return unique(perms, cons, "p3")


# --------------------------------------------------------------------------- #
# P4 - five talks on five consecutive days
# --------------------------------------------------------------------------- #

P4_TALKS = "Physics Botany Chemistry Drama Ethics".split()


def p4():
    """pos[0] is Monday, pos[4] is Friday."""
    perms = itertools.permutations(P4_TALKS)
    cons = [
        lambda p: p.index("Drama") == 0,                    # Drama on Monday
        lambda p: p.index("Chemistry") == p.index("Physics") + 1,   # Chem the day after Physics
        lambda p: p.index("Physics") != 4,                  # Physics not on Friday
        lambda p: p.index("Ethics") == 4,                   # Ethics on Friday
        lambda p: p.index("Physics") != 2,                  # Physics not on Wednesday either
    ]
    return unique(perms, cons, "p4")


def all_puzzles():
    return {name: fn() for name, fn in
            (("p1", p1), ("p2", p2), ("p3", p3), ("p4", p4))}


if __name__ == "__main__":
    for name, sol in all_puzzles().items():
        print(f"{name}: {sol}")
