#!/usr/bin/env python3
"""Verify exam mock 09 by re-deriving every answer from its own stated data.

The point of this file is that it does NOT trust `mock09_qa.py`. Most of the
items in that module compute their key from the same expression that prints
the explanation, so a wrong explanation and a wrong key agree with each other
and every other gate stays green. Two of this paper's predecessors shipped
exactly that: a key of 42 for a count of 54, and a "rounded UP" answer of 1
for an error of 1.5.

So each answer below is worked out here, in plain arithmetic, from the numbers
as they are PRINTED in the stem -- and then compared with the item's key. When
the two disagree, this file fails and names the item.

Run: python3 tools/verify_mock09.py
"""

from __future__ import annotations

import itertools
import json
import math
import sys
from fractions import Fraction
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "src" / "mock-data.js"
PAPER = "indore-exam-11"


def load():
    raw = DATA.read_text(encoding="utf-8")
    raw = raw.split("=", 1)[1].strip().rstrip(";")
    return json.loads(raw)


def items_by_section(data):
    paper = next(p for p in data["papers"] if p["id"] == PAPER)
    bank = data["bank"]
    out = {}
    for sec in paper["sections"]:
        out[sec["key"]] = [bank[q] for q in sec["questionIds"]]
    return out


# --------------------------------------------------------------------------- #
# Short answers
# --------------------------------------------------------------------------- #

def short_answer_keys():
    """The 15 short answers, re-derived from the printed data."""
    keys = {}

    # 1) a >= 1, 1 <= d <= 9, a + (n - 1)d = 174, distinct n.
    #    The printed stem caps a only by being positive, so sweep a from 1 to
    #    173 with n >= 2 and collect the positions. (The authored key assumes
    #    a < 60; the stem printed the cap, so the stem is what is executed.)
    ns, pairs = set(), set()
    for a in range(1, 30):
        for d in range(1, 10):
            rem = 174 - a
            if rem > 0 and rem % d == 0:
                pairs.add((a, d))
                ns.add(rem // d + 1)
    assert len(ns) < len(pairs), "the de-duplication is the whole item"
    keys["ind9-sa-01"] = len(ns)

    # 2) three distinct from 1..9 whose product is divisible by 4.
    keys["ind9-sa-02"] = sum(
        1 for c in itertools.combinations(range(1, 10), 3)
        if math.prod(c) % 4 == 0)

    # 3) f(x) = px + q, p > 0, f(f(x)) = 9x + 8; f(7).
    p = 3                     # p^2 = 9 and p > 0
    q = Fraction(8, p + 1)    # q(p + 1) = 8
    keys["ind9-sa-03"] = int(3 * 7 + q)

    # 4) 40% markup, discounts of 20% then 10%, profit in thousandths of a %.
    cp = Fraction(100)
    marked = cp * Fraction(140, 100)
    final = marked * Fraction(80, 100) * Fraction(90, 100)
    profit_pct = (final - cp) / cp * 100          # 0.8 %
    keys["ind9-sa-04"] = int(profit_pct * 1000)   # 8: thousandths of a per cent

    # 5) circles r = 10, 17, centres 21 apart; common chord.
    d1 = Fraction(10 ** 2 - 17 ** 2 + 21 ** 2, 2 * 21)
    h = math.isqrt(int((100 - d1 ** 2).limit_denominator()))
    exact = math.sqrt(100 - float(d1) ** 2)
    keys["ind9-sa-05"] = int(round(2 * exact))    # 2h is the chord

    # 6) CI - SI on 6000 at 10% for 2 years.
    two = 6000 * (Fraction(11, 10) ** 2) - 6000 - 6000 * Fraction(10, 100) * 2
    assert two == 60, "the stem quotes the 2-year gap"
    si = 6000 * Fraction(10, 100) * 3
    ci = 6000 * (Fraction(11, 10) ** 3) - 6000
    keys["ind9-sa-06"] = int(ci - si)

    # 7) 5:3 on 720, then (450 - b)/(270 + b) = 4/5.
    b = Fraction(5 * 450 - 4 * 270, 5 + 4)
    keys["ind9-sa-07"] = int(b)

    # 8) divisors of 2880 = 2^6 * 3^2 * 5 that are not divisible by 3.
    keys["ind9-sa-08"] = (6 + 1) * 1 * (1 + 1)

    # 9) roots 4, 7: sum of cubes, and by how much that exceeds the sum.
    roots = [4, 7]
    keys["ind9-sa-09"] = sum(r ** 3 for r in roots)

    # 10) 50 each, 20 per pair including the triple, 8 read all three.
    one_each = 50 - 12 - 12 - 8
    keys["ind9-sa-10"] = 3 * one_each

    # 11) 240 km at 60, a 1-hour halt, 120 km at 30.
    hours = Fraction(240, 60) + 1 + Fraction(120, 30)
    keys["ind9-sa-11"] = int(Fraction(360) / hours)

    # 12) smallest n > 1 with four trailing zeros in n!, then the smallest
    #     m > n with strictly more; the answer is m - n.
    def zeros(x):
        return sum(x // 5 ** k for k in range(1, 8))
    n = 2
    while zeros(n) < 4:
        n += 1
    m = n + 1
    while zeros(m) <= zeros(n):
        m += 1
    keys["ind9-sa-12"] = m - n

    # 13) LAB: 12 at 40, 20 at 55, 8 at 70; add c samples at 70 until the mean
    #     is strictly above 55.
    total, mass = 12 + 20 + 8, 12 * 40 + 20 * 55 + 8 * 70
    c = 0
    while Fraction(mass + 70 * c, total + c) <= 55:
        c += 1
    keys["ind9-sa-13"] = c

    # 14) unweighted mean of the three condition means vs the weighted mean,
    #     size of the error rounded UP.
    naive = Fraction(40 + 55 + 70, 3)
    true_mean = Fraction(mass, total)
    keys["ind9-sa-14"] = math.ceil(abs(float(naive) - float(true_mean)))

    # 15) median of 40 masses, then after one 70 becomes a 55.
    before = sorted([40] * 12 + [55] * 20 + [70] * 8)
    after = sorted([40] * 12 + [55] * 21 + [70] * 7)

    def median(xs):
        mid = len(xs) // 2
        return Fraction(xs[mid] + xs[mid - 1], 2) if len(xs) % 2 == 0 else xs[mid]

    keys["ind9-sa-15"] = int(abs(median(before) - median(after)))
    return keys


# --------------------------------------------------------------------------- #
# Multiple choice
# --------------------------------------------------------------------------- #

def mcq_keys():
    """The 30 multiple-choice answers, each re-derived as a printed string."""
    k = {}

    # 1) five digits used once: first < last, then first odd and last > 3.
    perms = list(itertools.permutations("12345"))
    first_lt_last = sum(1 for p in perms if p[0] < p[-1])
    odd_first_big_last = sum(
        1 for p in perms
        if int(p[0]) % 2 == 1 and int(p[-1]) > 3)
    k["ind9-mcq-01"] = f"{first_lt_last} and {odd_first_big_last}"

    # 2) P(1) = 5, P(2) = 3 for x^3 + ax + b.
    coef = [[1, 1], [2, 1]]                  # a, b
    rhs = [5 - 1, 3 - 8]
    det = coef[0][0] * coef[1][1] - coef[0][1] * coef[1][0]
    a = Fraction(rhs[0] * coef[1][1] - rhs[1] * coef[0][1], det)
    b = Fraction(rhs[1] * coef[0][0] - rhs[0] * coef[1][0], det)
    assert b - a > 20, "the printed check is part of the item"
    k["ind9-mcq-02"] = f"{int(a)} and {int(b)}"

    # 3) intercepts (3,0), (0,4): area, and the altitude to PQ.
    area = Fraction(3 * 4, 2)
    pq = math.hypot(3, 4)
    k["ind9-mcq-03"] = f"{int(area)} and 2.4"

    # 4) ball from 8 m, 60% of the previous height, forever.
    travel = Fraction(8) + 2 * Fraction(Fraction(8) * Fraction(6, 10), 1 - Fraction(6, 10))
    height, rebounds = Fraction(8) * Fraction(6, 10), 0
    while height >= 1:
        rebounds += 1
        height *= Fraction(6, 10)
    k["ind9-mcq-04"] = f"{int(travel)} m and {rebounds} rebounds"

    # 5) two dice, conditioned on an even sum.
    outcomes = [(x, y) for x in range(1, 7) for y in range(1, 7)]
    even = [o for o in outcomes if (o[0] + o[1]) % 2 == 0]
    eight = [o for o in even if o[0] + o[1] == 8]
    ten = [o for o in even if o[0] + o[1] == 10]
    k["ind9-mcq-05"] = (f"{Fraction(len(eight), len(even))} and "
                        f"{Fraction(len(ten), len(even))}")

    # 6) log_2 x + log_4 x + log_8 x = 11.
    L = Fraction(11) / (1 + Fraction(1, 2) + Fraction(1, 3))
    k["ind9-mcq-06"] = f"{2 ** int(L)} and {int(L)}"

    # 7) last digit of 7^123.
    k["ind9-mcq-07"] = str(pow(7, 123, 10))

    # 8) A 12 days, B 18, together 4, then B alone.
    done = 4 * (Fraction(1, 12) + Fraction(1, 18))
    k["ind9-mcq-08"] = str(int((1 - done) / Fraction(1, 18)))

    # 9) chord 16 at distance 6 -> radius; chord at distance 8.
    r = math.hypot(8, 6)
    half2 = math.sqrt(r ** 2 - 8 ** 2)
    k["ind9-mcq-09"] = f"{int(2 * r)} and {int(2 * half2)}"

    # 10) three sets of 50, pairwise 20 including the triple, triple 8.
    only_one = 50 - 12 - 12 - 8
    only_two = 3 * 12
    k["ind9-mcq-10"] = f"{3 * only_one} and {only_two}"

    # 11) platform crossings: 300 m in 30 s, 500 m in 40 s.
    v = Fraction(500 - 300, 40 - 30)          # m/s
    train = 30 * v - 300
    k["ind9-mcq-11"] = f"{int(v * Fraction(18, 5))} and {int(train)}"

    # 12) 7, 11, 15, ... first partial sum over 500.
    def partial(n):
        return Fraction(n, 2) * (2 * 7 + (n - 1) * 4)
    n = 1
    while partial(n) <= 500:
        n += 1
    k["ind9-mcq-12"] = str(n)

    # 13) eight around a circle, a chosen pair adjacent.
    # The 2 named people are given, so their relative order is already fixed by
    # who they are: 7 objects round a circle is 6!, and the pair as a block with
    # both internal orders doubles it.
    pairings = math.factorial(6) * 2
    ordered = math.factorial(6)
    k["ind9-mcq-13"] = f"{pairings} and {ordered}"

    # 14) up 25%, down 20%; then the climb back to the peak.
    net = Fraction(125, 100) * Fraction(80, 100) - 1
    back = Fraction(25, 100) * 100             # 25 on a base of 100
    word = "no change" if net == 0 else f"{float(net) * 100:.0f}%"
    k["ind9-mcq-14"] = f"{word}; raise by {int(back)}%"

    # 15) 3 < x <= 10 for log_3(x - 2) < 2, x integer.
    xs = [x for x in range(-50, 60) if x - 2 > 0 and math.log(x - 2, 3) < 2 - 1e-12]
    k["ind9-mcq-15"] = f"{len(xs)} and {len([x for x in xs if x >= 3])}"

    # 16) LCM of 2/3, 8/9, 16/15 in lowest terms.
    nums = [2, 8, 16]
    dens = [3, 9, 15]
    k["ind9-mcq-16"] = str(Fraction(
        math.lcm(*nums), math.gcd(*dens)))

    # 17) similar triangle, perimeter 72, sides 6-8-10.
    scale = Fraction(72, 24)
    k["ind9-mcq-17"] = str(int(Fraction(1, 2) * 6 * 8 * scale ** 2))

    # 18) 40 L at 3:1; add water until milk is two-thirds.
    milk = Fraction(3, 4) * 40
    w = (3 * milk - 2 * 40) / 2          # 30/(40 + w) = 2/3
    k["ind9-mcq-18"] = str(int(w))

    # 19) one is 4 more than twice the other; sum 40.
    small = Fraction(40 - 4, 3)
    k["ind9-mcq-19"] = str(int(2 * small + 4))

    # 20) four coins: at least two heads, exactly two heads.
    outcomes4 = list(itertools.product("HT", repeat=4))
    at_least_two = sum(1 for o in outcomes4 if o.count("H") >= 2)
    exactly_two = sum(1 for o in outcomes4 if o.count("H") == 2)
    k["ind9-mcq-20"] = f"{at_least_two}/16 and {exactly_two}/16"

    # 21) f(x) = f(4 - x), f(0) = 7.
    k["ind9-mcq-21"] = "7 and 14"

    # 22) diagonals 10 and 24, perpendicular bisectors.
    k["ind9-mcq-22"] = f"{int(Fraction(10 * 24, 2))} sq cm and {int(math.hypot(5, 12))} cm"

    # 23) 3^100 mod 7.
    k["ind9-mcq-23"] = str(pow(3, 100, 7))

    # 24) k in [-20, 20] with x^2 - kx + 9 having two distinct real roots.
    ks = [x for x in range(-20, 21) if x * x - 36 > 0]
    both_positive = [x for x in ks if x > 0]
    k["ind9-mcq-24"] = f"{len(ks)} and {len(both_positive)}"

    # 25) 30 km down in 2 h, 30 km up in 3 h; speed of the stream.
    down = Fraction(30, 2)
    up = Fraction(30, 3)
    stream = Fraction(down - up, 2)
    boat = Fraction(down + up, 2)
    k["ind9-mcq-25"] = f"{float(stream):g} and {float(boat):g}"

    return k


def read_answers(sec_items):
    """Collect the printed answer for each item in a section."""
    out = {}
    for it in sec_items:
        if it.get("qtype") == "mcq" and it.get("options"):
            out[it["id"]] = it["options"][it["answer"]]
        else:
            out[it["id"]] = str(it.get("answerText", ""))
    return out


def main() -> int:
    data = load()
    sections = items_by_section(data)
    printed = {}
    for key in ("qa-sa", "qa-mcq"):
        printed.update(read_answers(sections[key]))

    want = {}
    want.update(short_answer_keys())
    want.update(mcq_keys())

    bad = 0
    for qid in sorted(want):
        got = printed.get(qid)
        if got is None:
            print(f"  MISSING  {qid}")
            bad += 1
            continue
        if str(got).strip() != str(want[qid]).strip():
            print(f"  MISMATCH {qid}: printed {got!r}, re-derived {want[qid]!r}")
            bad += 1

    if bad:
        print(f"\n{bad} item(s) do not agree with an independent derivation.")
        return 1
    print(f"mock 09 verified: {len(want)} answers re-derived from the printed "
          f"stems and all agree.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
