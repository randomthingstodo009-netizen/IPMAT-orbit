"""Build a verified circular-seating puzzle (all eight face the centre).

Seats are numbered 1..8 clockwise. Clues and questions speak only of clockwise /
counter-clockwise, so there is no facing convention to argue about.

The current roh2-lr-01..05 passage is unsatisfiable (a brute force over all 8!
seatings and 2^8 facing patterns satisfies at most six of its eight clues), so
the five questions that depend on it cannot have a correct answer. This script
replaces the passage with a five-clue puzzle whose solution is unique up to
rotation, and recomputes the five answers from that solution.
"""
from __future__ import annotations

import itertools
import json

PEOPLE = list("PQRSTUVW")
N = 8


def seat_map(layout):
    return {p: i for i, p in enumerate(layout)}


def cw(seat, a, b, k):
    """True when a is k seats clockwise from b."""
    return (seat[a] - seat[b]) % N == k


def build_clues(layout):
    s = seat_map(layout)
    return [
        ("T sits exactly opposite W", lambda x: (x["T"] - x["W"]) % N == 4),
        ("V sits immediately clockwise from Q", lambda x: cw(x, "V", "Q", 1)),
        ("Q sits immediately clockwise from R", lambda x: cw(x, "Q", "R", 1)),
        ("P sits third counter-clockwise from R", lambda x: (x["R"] - x["P"]) % N == 3),
        ("U sits third clockwise from W", lambda x: cw(x, "U", "W", 3)),
    ]


def solve(clues):
    out = []
    for perm in itertools.permutations(PEOPLE):
        s = seat_map(perm)
        if s["P"] != 0:  # kill the rotational symmetry
            continue
        if all(f(s) for _, f in clues):
            out.append(perm)
    return out


def questions(layout):
    s = seat_map(layout)
    seat_no = {p: i + 1 for i, p in enumerate(layout)}

    def at(i):
        return layout[i % N]

    def kth(p, k):
        """The person k seats clockwise from p (1 = immediate neighbour)."""
        return at(s[p] + k)

    def opposite(p):
        return at(s[p] + 4)

    def cw_from(p, k):
        return at(s[p] + k)

    out = [
        (
            "roh2-lr-01",
            "Who sits exactly opposite P?",
            [opposite("P"), opposite("T"), opposite("Q"), "none of these"],
            opposite("P"),
        ),
        (
            "roh2-lr-02",
            "Who sits third clockwise from S?",
            [cw_from("S", 3), cw_from("S", 1), cw_from("S", 4), "none of these"],
            cw_from("S", 3),
        ),
        (
            "roh2-lr-03",
            "Who sits exactly opposite R?",
            [opposite("R"), opposite("Q"), opposite("U"), "none of these"],
            opposite("R"),
        ),
        (
            "roh2-lr-04",
            "How many people sit between Q and W when counted clockwise from Q?",
            ["1", "2", "3", "4"],
            str((s["W"] - s["Q"]) % N - 1),
        ),
        (
            "roh2-lr-05",
            "Which pair are the immediate neighbours of U?",
            [
                f"{kth('U', 7)} and {kth('U', 1)}",
                f"{kth('U', 2)} and {kth('U', 3)}",
                f"{kth('U', 3)} and {kth('U', 5)}",
                f"{kth('U', 4)} and {kth('U', 6)}",
            ],
            f"{kth('U', 7)} and {kth('U', 1)}",
        ),
    ]
    return out


def main():
    target = ["V", "W", "S", "P", "U", "T", "R", "Q"]
    clues = build_clues(target)
    sols = solve(clues)
    assert len(sols) == 1, f"expected a unique solution, got {len(sols)}"
    layout = list(sols[0])
    seat = {p: i + 1 for i, p in enumerate(layout)}
    print("unique layout (seats 1..8 clockwise):", layout)
    print("positions:", seat)
    print()
    for text, _ in clues:
        print("  -", text)
    print()
    for qid, prompt, options, answer in questions(layout):
        assert answer in options, (qid, answer, options)
        assert len(set(options)) == 4, (qid, options)
        print(f"{qid}: {prompt}\n    options={options}\n    answer={answer!r}")


if __name__ == "__main__":
    main()
