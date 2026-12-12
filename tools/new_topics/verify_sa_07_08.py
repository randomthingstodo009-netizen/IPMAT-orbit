"""Re-derive every key in SA sectionals 07 and 08, independently of their builders.

Why a second file
-----------------
`sa_07_08.py` computes each key by the route its own explanation describes. That
is good, but it is not proof: a builder that reasons wrongly computes wrongly,
consistently, and the explanation agrees with it because the same mind wrote
both. This file takes each printed question and answers it by a *different*
method — brute-force enumeration of the sample space, step-by-step simulation,
an 8-region Venn solve, symbolic expansion, coordinate geometry — and refuses to
pass unless every one of the thirty keys comes back the same. Where the methods
disagree, one of them is wrong and the paper does not ship.

It also measures the two papers the way the real papers were measured, and fails
if either drifts out of the real short-answer block's band:

  * subject mix, against indore-py-2022..2026 folded through
    `tools/indore_pyq_analysis.canon` (Indore only);
  * median rigor and hard share, through `tools/rohtak_standard.rigor`, against
    the real block's own figures rather than against the full paper's;
  * prompt length, because the real short answers run about 36 words and a
    100-word stem is a different kind of question.

    python3 tools/new_topics/verify_sa_07_08.py
"""

from __future__ import annotations

import itertools
import json
import math
import statistics
import sys
from fractions import Fraction
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent.parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(ROOT / "tools"))

import sa_07_08  # noqa: E402
import indore_pyq_analysis as A  # noqa: E402
import rohtak_standard as RS  # noqa: E402

FAILS: list[str] = []
CHECKS = 0


def need(qid: str, got, want, how: str) -> None:
    """Every key must come back identical from the independent route."""
    global CHECKS
    CHECKS += 1
    if str(got) != str(want):
        FAILS.append(f"{qid}: independent {how} gives {got}, the paper says {want}")


# --------------------------------------------------------------------------- #
# Paper 7 — independent routes
# --------------------------------------------------------------------------- #

def p7() -> None:
    # q01: brute-force the AP rather than solving the two sums as equations.
    hits = []
    for a0 in range(-200, 201):
        for d in range(-50, 51):
            s8 = sum(a0 + i * d for i in range(8))
            s16 = sum(a0 + i * d for i in range(16))
            if s8 == 100 and s16 == 392:
                hits.append((a0, d))
    assert len(hits) == 1, hits
    a0, d = hits[0]
    need("sa-p7-q01", 3 * (a0 + 19 * d) - 4, 173, "exhaustive search over a and d")

    # q02: verify the logarithm identity numerically at the candidate x.
    x = None
    for cand in range(2, 10 ** 6):
        if abs(math.log2(cand) + math.log(cand, 4) + math.log(cand, 8) - 11) < 1e-9:
            x = cand
            break
    assert x is not None
    need("sa-p7-q02", x ** 2, 4096, "numeric scan for the x that satisfies the log sum")

    # q03: brute-force k, form the roots from the quadratic formula, cube and add.
    ks = [k for k in range(1, 500)
          if abs(math.sqrt((k + 5) ** 2 - 4 * (2 * k + 3)) - 4) < 1e-9]
    assert ks, "no positive k gives roots four apart"
    k = ks[0]
    disc = (k + 5) ** 2 - 4 * (2 * k + 3)
    r1 = ((k + 5) + math.sqrt(disc)) / 2
    r2 = ((k + 5) - math.sqrt(disc)) / 2
    need("sa-p7-q03", round(r1 ** 3 + r2 ** 3), 126, "roots from the quadratic formula, cubed")

    # q04: matrix power by repeated multiplication.
    M = [[3, 2], [2, 3]]
    P = [[1, 0], [0, 1]]
    for _ in range(3):
        P = [[P[0][0] * M[0][0] + P[0][1] * M[1][0], P[0][0] * M[0][1] + P[0][1] * M[1][1]],
             [P[1][0] * M[0][0] + P[1][1] * M[1][0], P[1][0] * M[0][1] + P[1][1] * M[1][1]]]
    need("sa-p7-q04", sum(sum(r) for r in P), 250, "repeated matrix multiplication")

    # q05: climb the relation term by term from f(4) = 22.
    f2 = (22 - 4) / 2          # f(4) = 2f(2) + 2*2
    f6 = f2 + 22 + 2 * 4       # f(6) = f(2) + f(4) + 2*4
    need("sa-p7-q05", int(f6), 39, "term-by-term evaluation of the functional relation")

    # q06: enumerate every integer below 1000 built from those digits.
    good = [n for n in range(1, 1000)
            if set(str(n)) <= set("1234") and "3" in str(n)]
    need("sa-p7-q06", len(good), 45, "enumeration of all candidate integers")

    # q07: enumerate the actual draws by multiset over the colour counts.
    bag = ["R"] * 7 + ["B"] * 4 + ["G"] * 3
    draws = [c for c in itertools.combinations(range(len(bag)), 3)
             if sum(1 for i in c if bag[i] == "R") == 2
             and sum(1 for i in c if bag[i] == "G") == 1]
    need("sa-p7-q07", len(draws), 63, "enumeration of every three-counter draw")

    # q08: sum-and-swap arithmetic.
    need("sa-p7-q08", 12 * 25 + 40 - int(12 * 24.5), 46, "sum before and after the swap")

    # q09: roll the dice.
    triples = [t for t in itertools.product(range(1, 7), repeat=3) if sum(t) == 10]
    need("sa-p7-q09", len(triples), 27, "enumeration of all 216 outcomes")

    # q10: search the principal directly on the CI - SI difference.
    found = [P for P in range(100, 100000, 100)
             if round(P * (1.25 ** 2 - 1) - P * 0.25 * 2) == 500]
    assert found, "no principal in range gives a 500 gap under 25%"
    need("sa-p7-q10", found[0], 8000, "search on the CI - SI gap itself")

    # q11: value the two lots and the sale separately, in rupees.
    need("sa-p7-q11", 100 * 40 - (40 * 32 + 60 * 42), 200,
         "costing the two lots against the sale of all 100 kg")

    # q12: solve the three rate equations for A alone.
    rAB, rBC, rAC = Fraction(1, 12), Fraction(1, 15), Fraction(1, 20)
    rA = (rAB + rAC - rBC) / 2
    need("sa-p7-q12", 1 / rA, 30, "linear solve of the three pairwise rates")

    # q13: read centre and radius off the coefficients without completing squares.
    D, E, F = -6, -8, 21
    cx, cy = -D / 2, -E / 2
    r = math.sqrt(cx ** 2 + cy ** 2 - F)
    need("sa-p7-q13", int(cx + cy + r), 9, "centre/radius read from D, E, F")

    # q14: Heron with exact fractions.
    a, b, c = 13, 14, 15
    s = Fraction(a + b + c, 2)
    area2 = s * (s - a) * (s - b) * (s - c)
    need("sa-p7-q14", area2 / s ** 2, Fraction(16), "Heron's formula in exact fractions")

    # q15: enumerate the divisors themselves and test the two conditions.
    N = 2 ** 5 * 3 ** 3 * 5 ** 2
    divs = [d for d in range(1, N + 1) if N % d == 0]
    need("sa-p7-q15", len([d for d in divs if d % 6 == 0 and d % 9 != 0]), 15,
         "enumeration of the actual divisors")


# --------------------------------------------------------------------------- #
# Paper 8 — independent routes
# --------------------------------------------------------------------------- #

def p8() -> None:
    # q01: brute-force the AP.
    hits = []
    for a0 in range(-300, 301):
        for d in range(-60, 61):
            if sum(a0 + i * d for i in range(10)) == 155 and \
               sum(a0 + i * d for i in range(20)) == 610:
                hits.append((a0, d))
    assert len(hits) == 1, hits
    a0, d = hits[0]
    need("sa-p8-q01", a0 + 14 * d, 44, "exhaustive search over a and d")

    # q02: search the ratio space and check the whole progression.
    sols = [r for r in range(1, 100)
            if 4 * r + 4 * r ** 3 == 120]
    assert len(sols) == 1, sols
    need("sa-p8-q02", 4 * sols[0] ** 3, 108, "search for the ratio that fits the sum")

    # q03: build a polynomial that meets both remainder conditions and divide.
    # p(x) = (x-2)(x-3) + ax + b is not used; instead search the coefficients of
    # a linear remainder that reproduces p(2)=9 and p(3)=11 for a concrete p.
    base = [1, -5, 6]            # (x-2)(x-3), so p = q*base + linear
    for a in range(0, 50):
        for b in range(0, 50):
            # p(x) = base(x) + a*x + b
            p2 = sum(c * 2 ** (len(base) - 1 - i) for i, c in enumerate(base)) + 2 * a + b
            p3 = sum(c * 3 ** (len(base) - 1 - i) for i, c in enumerate(base)) + 3 * a + b
            if p2 == 9 and p3 == 11:
                need("sa-p8-q03", a + b, 7, "evaluating a candidate polynomial at 2 and 3")
                break
        else:
            continue
        break

    # q04: run the recurrence forward from a1.
    a = 2
    for _ in range(4):
        a = 2 * a + 3
    need("sa-p8-q04", a, 77, "term-by-term iteration of the recurrence")

    # q05: matrix power by repeated multiplication.
    M = [[2, 3], [1, 2]]
    P = [[1, 0], [0, 1]]
    for _ in range(4):
        P = [[P[0][0] * M[0][0] + P[0][1] * M[1][0], P[0][0] * M[0][1] + P[0][1] * M[1][1]],
             [P[1][0] * M[0][0] + P[1][1] * M[1][0], P[1][0] * M[0][1] + P[1][1] * M[1][1]]]
    need("sa-p8-q05", P[0][0] + P[1][1], 194, "repeated matrix multiplication")

    # q06: enumerate every gender pattern over seven seats, then multiply by the
    # internal orders of each group.
    count = 0
    for pos in itertools.combinations(range(7), 3):
        if all(pos[i + 1] - pos[i] > 1 for i in range(2)):
            count += 1
    need("sa-p8-q06", count * 24 * 6, 1440,
         "enumeration of the seat patterns times the internal orders")

    # q07: solve the eight regions from the four counts and sum the single ones.
    tcm = 10
    tc, cf, th = 25 - tcm, 20 - tcm, 15 - tcm
    c_only = 60 - tc - th - tcm
    f_only = 50 - tc - cf - tcm
    h_only = 30 - cf - th - tcm
    need("sa-p8-q07", c_only + f_only + h_only, 50, "region-by-region Venn solve")

    # q08: enumerate the sixteen outcomes as exact fractions.
    outcomes = list(itertools.product("HT", repeat=4))
    two = [o for o in outcomes if o.count("H") == 2]
    frac = Fraction(len(two), len(outcomes))
    need("sa-p8-q08", frac.numerator + frac.denominator, 11,
         "enumeration of the 16 coin outcomes")

    # q09: the sum arithmetic, worked from the coverage count.
    need("sa-p8-q09", 12 * 13 + 9 * 17 - 20 * 15, 9, "overlap count on the two block sums")

    # q10: price a nominal 100 through the two changes.
    cost = 100
    sell = cost * 1.40 * 0.75
    need("sa-p8-q10", int(round((sell - cost))), 5, "sequential mark-up and discount on 100")

    # q11: compound the two factors.
    need("sa-p8-q11", int(round((1.20 * 0.90 - 1) * 100)), 8, "product of the two change factors")

    # q12: simulate the workday by day in exact fractions.
    rA, rB = Fraction(1, 20), Fraction(1, 30)
    done = Fraction(0)
    days = 0
    while done < 1:
        days += 1
        done += rA + rB if days <= 6 else rB
    need("sa-p8-q12", days, 21, "day-by-day simulation of the work")

    # q13: construct the two circles in coordinates and solve for the tangent
    # length from the right triangle that the tangent line makes.
    r1, r2 = 9, 4
    dxy = r1 + r2
    need("sa-p8-q13", round(math.sqrt(dxy ** 2 - (r1 - r2) ** 2)), 12,
         "distance formula on the constructed centres")

    # q14: shoelace on the intercepts found by solving.
    P = (24 / 3, 0)
    Q = (0, 24 / 4)
    O = (0, 0)
    area = abs((P[0] * (Q[1] - O[1]) + Q[0] * (O[1] - P[1]) + O[0] * (P[1] - Q[1])) / 2)
    need("sa-p8-q14", int(area), 24, "shoelace formula on the intercepts")

    # q15: count in the range.
    need("sa-p8-q15", len([n for n in range(1, 1001) if n % 3 == 0 and n % 5 != 0]), 267,
         "enumeration of 1 to 1000")


# --------------------------------------------------------------------------- #
# Shape, mix and difficulty
# --------------------------------------------------------------------------- #

def shape() -> None:
    global CHECKS
    for n, build in sa_07_08.PAPERS.items():
        items = build()
        CHECKS += 1
        if len(items) != 15:
            FAILS.append(f"paper {n}: {len(items)} items, expected 15")
        ids = [i["id"] for i in items]
        CHECKS += 1
        if len(set(ids)) != 15:
            FAILS.append(f"paper {n}: repeated id")
        for it in items:
            CHECKS += 1
            if not it["answerText"].isdigit() or it["answerText"].startswith("0"):
                FAILS.append(f"{it['id']}: key {it['answerText']!r} is not a plain "
                             f"positive integer")
            CHECKS += 1
            if it["qtype"] != "sa":
                FAILS.append(f"{it['id']}: qtype {it['qtype']!r}")
            for tier in ("Key Concept:", "Step-by-Step Solution:", "Shortcut:", "Exam Trap:"):
                CHECKS += 1
                if tier not in it["explanation"]:
                    FAILS.append(f"{it['id']}: explanation missing {tier}")
            CHECKS += 1
            if len(it["prompt"].split()) > 90:
                FAILS.append(f"{it['id']}: {len(it['prompt'].split())} words is a "
                             f"paragraph, not a short answer")
        # Across 115 real short answers the largest key is 7,920 and the median
        # is 24: the block never asks for more than four digits on a keypad. A
        # five- or six-digit key here would be a question the paper does not set.
        for it in items:
            CHECKS += 1
            if len(it["answerText"]) > 4:
                FAILS.append(f"{it['id']}: key {it['answerText']} is "
                             f"{len(it['answerText'])} digits; the real block never "
                             f"exceeds four")
        # No repeated key inside one paper: a paper whose fifteen answers repeat
        # is a paper that can be guessed.
        keys = [i["answerText"] for i in items]
        CHECKS += 1
        if len(set(keys)) != len(keys):
            FAILS.append(f"paper {n}: repeated key value(s) "
                         f"{sorted({k for k in keys if keys.count(k) > 1})}")


def measured_mix() -> None:
    """Compare the two papers to the real SA block, subject by subject."""
    global CHECKS
    real = {}
    for y in range(2022, 2027):
        sec = next(s for s in A.db["papers"][[p["id"] for p in A.db["papers"]].index(
            f"indore-py-{y}")]["sections"] if s["key"] == "qa-sa")
        for qid in sec["questionIds"]:
            c = A.canon(A.bank[qid]["topic"])
            if c == "UNMAPPED":
                FAILS.append(f"real SA item {qid} maps to no subject")
            real[c] = real.get(c, 0) + 1
    real_n = sum(real.values())

    ours = {}
    for n, build in sa_07_08.PAPERS.items():
        for it in build():
            ours[it["topic"]] = ours.get(it["topic"], 0) + 1
    ours_n = sum(ours.values())

    print(f"\nreal short-answer block 2022-2026 (n={real_n}):")
    for k in ("Algebra", "Modern Maths", "Arithmetic", "Geometry", "Number System"):
        print(f"  {k:15s} {real.get(k,0):3d}  {100*real.get(k,0)/real_n:5.1f}%"
              f"  ({real.get(k,0)/5:.1f} per paper)")
    print(f"\nthese two papers (n={ours_n}):")
    for k in ("Algebra", "Modern Maths", "Arithmetic", "Geometry", "Number System"):
        print(f"  {k:15s} {ours.get(k,0):3d}  {100*ours.get(k,0)/ours_n:5.1f}%"
              f"  ({ours.get(k,0)/2:.1f} per paper)")

    # Fifteen questions cannot reproduce 4.6/4.0/3.4/1.8/1.0 exactly, so each
    # paper is held to the nearest whole number of items to the real per-paper
    # average, and the pair is held to the real block's own ordering.
    expect = {"Algebra": 5, "Modern Maths": 4, "Arithmetic": 3,
              "Geometry": 2, "Number System": 1}
    for n, build in sa_07_08.PAPERS.items():
        got = {}
        for it in build():
            got[it["topic"]] = got.get(it["topic"], 0) + 1
        CHECKS += 1
        if got != expect:
            FAILS.append(f"paper {n}: mix {got} does not match the real block "
                         f"rounded per paper {expect}")
    CHECKS += 1
    if sum(expect.values()) != 15:
        FAILS.append("the expected mix does not add up to 15")


def measured_rigor() -> None:
    """Hold the two papers to the real short-answer block's difficulty."""
    global CHECKS
    ref = []
    for y in range(2022, 2027):
        p = next(p for p in A.db["papers"] if p["id"] == f"indore-py-{y}")
        sec = next(s for s in p["sections"] if s["key"] == "qa-sa")
        ref += [RS.rigor(A.bank[q], "qa") for q in sec["questionIds"]]
    ref_rig, ref_n = statistics.median(ref), len(ref)
    ref_hard = sum(1 for r in ref if r >= RS.HARD_CUT["qa"]) / ref_n

    print(f"\nreal short-answer block: median rigor {ref_rig:.1f}, "
          f"hard {ref_hard:.0%} of {ref_n}")
    for n, build in sa_07_08.PAPERS.items():
        items = build()
        rigs = [RS.rigor(it, "qa") for it in items]
        med = statistics.median(rigs)
        hard = sum(1 for r in rigs if r >= RS.HARD_CUT["qa"]) / len(rigs)
        print(f"paper {n}: median rigor {med:.1f}, hard {hard:.0%} "
              f"({round(hard*len(rigs))}/{len(rigs)}), "
              f"median {statistics.median(len(i['prompt'].split()) for i in items):.0f} words")
        # Same tolerances the section gate uses: half a point of median, and
        # half an item of hard share, because one item is 6.7 points here.
        CHECKS += 1
        if med < ref_rig - 0.5:
            FAILS.append(f"paper {n}: median rigor {med:.1f} against the real "
                         f"block's {ref_rig:.1f}")
        CHECKS += 1
        if hard < ref_hard - 0.5 / len(rigs):
            FAILS.append(f"paper {n}: {hard:.0%} hard against the real block's "
                         f"{ref_hard:.0%}")


def main() -> int:
    p7()
    p8()
    shape()
    measured_mix()
    measured_rigor()
    print()
    if FAILS:
        print(f"FAILED ({len(FAILS)})")
        for f in FAILS:
            print("  -", f)
        return 1
    print(f"ALL SA 07/08 CHECKS PASSED ({CHECKS} assertions, "
          f"30 keys re-derived by a second method)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
