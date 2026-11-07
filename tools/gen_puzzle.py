"""Search for a small, uniquely-determined circular-seating puzzle.

The passage currently attached to roh2-lr-01..05 cannot be satisfied by any
arrangement (a brute force over all 8! seatings x 2^8 facing patterns finds at
most 6 of its 8 clues true at once), so the five questions have no valid answer.
This script builds a replacement: it picks a layout, collects the true
statements about it, and then keeps the smallest subset of clues that pins the
layout down up to rotation.
"""
from __future__ import annotations

import itertools
import random

PEOPLE = list("PQRSTUVW")
N = 8
IN, OUT = 1, -1


def satisfiable(layout, clues):
    """True when every clue holds for this (seat, facing) arrangement."""
    seat = {p: i for i, p in enumerate(layout)}
    face = facing_map(layout)
    return all(f(seat, face) for f in clues)


def facing_map(layout):
    return layout_facing


def right(seat, face, who, k):
    return (seat[who] + (k if face[who] == IN else -k)) % N


def left(seat, face, who, k):
    return (seat[who] - (k if face[who] == IN else -k)) % N


def evaluate(clues, fix):
    """All layouts consistent with `clues`, with `fix` pinned to seat 0."""
    anchor, anchor_face = fix
    sols = []
    others = [p for p in PEOPLE if p != anchor]
    for perm in itertools.permutations(others):
        layout = [anchor] + list(perm)
        seat = {p: i for i, p in enumerate(layout)}
        for mask in itertools.product((IN, OUT), repeat=N):
            face = {layout[i]: mask[i] for i in range(N)}
            if face[anchor] != anchor_face:
                continue
            if all(c(seat, face) for c in clues):
                sols.append((tuple(layout), tuple(mask)))
    return sols


def pool(fix):
    """Candidate clue predicates plus their English form, true for the target."""
    out = []
    for x in PEOPLE:
        for y in PEOPLE:
            if x == y:
                continue
            for k in (1, 2, 3):
                for word, fn in (("right", right), ("left", left)):
                    if k == 1:
                        text = f"{x} sits immediately to the {word} of {y}"
                    elif k == 2:
                        text = f"{x} sits second to the {word} of {y}"
                    else:
                        text = f"{x} sits third to the {word} of {y}"
                    out.append(
                        (
                            text,
                            (lambda x=x, y=y, k=k, fn=fn: (
                                lambda s, f: fn(s, f, y, k) == s[x]
                            )),
                        )
                    )
            out.append(
                (
                    f"{x} sits diametrically opposite {y}",
                    (lambda x=x, y=y: (lambda s, f: (s[x] - s[y]) % N == 4)),
                )
            )
    return out


def main():
    rng = random.Random(7)
    for attempt in range(400):
        order = PEOPLE[:]
        rng.shuffle(order)
        facings = [rng.choice((IN, OUT)) for _ in range(N)]
        anchor = order[0]
        target_seat = {p: i for i, p in enumerate(order)}
        target_face = {order[i]: facings[i] for i in range(N)}

        global layout_facing
        layout_facing = target_face

        candidates = []
        for text, pred in pool((anchor, target_face[anchor])):
            seat = target_seat
            if pred(seat, target_face):
                candidates.append((text, pred))
        rng.shuffle(candidates)

        chosen = []
        for text, pred in candidates:
            chosen.append((text, pred))
            if len(chosen) < 4:
                continue
            sols = evaluate([p for _, p in chosen], (anchor, target_face[anchor]))
            if len(sols) == 1:
                print(f"attempt {attempt}: anchor {anchor} ({len(chosen)} clues)")
                print("layout:", order)
                print("facing:", {p: ("in" if target_face[p] == IN else "out") for p in order})
                for t, _ in chosen:
                    print("  -", t)
                return
    print("no unique puzzle found")


if __name__ == "__main__":
    main()
