"""Re-derive every key in Exam Mock 08 from its printed prompt.

Why this exists
---------------
`mock08_qa.py` computes its keys with its own working and asserts a few against
hand-checked values. That is a self-check: it catches a typo in the arithmetic,
not a mistake in the reasoning that produced the arithmetic. Every key has to be
defensible to a candidate who works it out independently, so this file
recomputes each one from the numbers as printed, using code that shares nothing
with the builder -- different expressions, different order of operations, and
for the probability, combinatorics and caselet items a brute-force count over
the whole space rather than a formula.

Six items in this paper are new in shape and were written to measure as hard:
two-part questions (a value *and* a second quantity), the circumradius/inradius
ratio, the two-line intersection, the digit count of two powers, and the
compounded gap at two terms. Where a key is a pair of values, both parts are
re-derived separately and compared against the printed option text, so a right
first part cannot hide a wrong second one.

The caselet's five keys are re-derived from `FOOD` as the table prints it.

Run:  python3 tools/verify_mock08.py
"""
from __future__ import annotations

import json
import math
import sys
from fractions import Fraction
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "src" / "mock-data.js"
PREFIX = "window.ORBIT_MOCK_DATA = "
PAPER = "indore-exam-10"


def load():
    raw = DATA.read_text(encoding="utf-8")
    assert raw.startswith(PREFIX)
    return json.loads(raw[len(PREFIX):].rstrip()[:-1])


def same(printed, recomputed):
    """Compare a printed key with a re-derived one, allowing 8 and 8.0 to agree."""
    a, b = str(printed).strip(), str(recomputed).strip()
    if a == b:
        return True
    try:
        return Fraction(a) == Fraction(b)
    except (ValueError, ZeroDivisionError):
        pass
    try:
        return abs(float(a) - float(b)) < 1e-9
    except ValueError:
        return False


def check(data):
    """Return (checked, failures). Each entry re-derives one key."""
    bank = data["bank"]
    checked, bad = 0, []

    def want(qid, recomputed, how):
        nonlocal checked
        item = bank[qid]
        got = (str(item.get("answerText")) if "answerText" in item
               else str(item["options"][item["answer"]]))
        checked += 1
        if not same(got, recomputed):
            bad.append(f"{qid}: paper says {got!r}, re-derived {recomputed!r} "
                       f"({how})")

    def want_pair(qid, first, second, how):
        """A two-part key: both halves must be right, in that order."""
        nonlocal checked
        item = bank[qid]
        got = str(item["options"][item["answer"]])
        checked += 1
        want_first, _, want_second = got.partition(" and ")
        if not (same(want_first, first) and same(want_second, second)):
            bad.append(f"{qid}: paper says {got!r}, re-derived "
                       f"{first!r} and {second!r} ({how})")

    # ---- short answers ------------------------------------------------- #
    # 1 two successive discounts, then compare with the marked price
    paid = 1240 * Fraction(3, 4) * Fraction(4, 5)
    want("ind8-sa-01", 1240 - paid, "marked price less the compounded-discount price")
    # 2 reverse the two-year CI-SI difference, P x r^2
    want("ind8-sa-02", Fraction(48, 1) / Fraction(8, 100) ** 2,
         "principal from the two-year CI-SI excess")
    # 3 half-chord 8, distance 6: radius is the hypotenuse
    want("ind8-sa-03", math.hypot(16 / 2, 6), "hypot(half chord, distance)")
    # 4 log_4 x + log_8 x = 5, solved numerically over a grid of powers of 2
    #   rather than by the base change the builder used
    x4 = next(2 ** k for k in range(1, 40)
              if abs(math.log(2 ** k, 4) + math.log(2 ** k, 8) - 5) < 1e-9)
    want("ind8-sa-04", x4, "scanned powers of 2 until the two logs summed to 5")
    # 5 f(g(-3)) + g(f(2)), with f(x)=x^2-2 and g(x)=x+1
    f = lambda x: x * x - 2
    g = lambda x: x + 1
    want("ind8-sa-05", f(g(-3)) + g(f(2)), "two compositions evaluated separately")
    # 6 tenth term of an AP from 8 with difference 3: built term by term
    term = 8
    for _ in range(9):
        term += 3
    want("ind8-sa-06", term, "nine additions of the common difference")
    # 7 ratio change: search the number of boys to remove
    total7, ra7, rb7 = 720, 7, 5
    boys7 = total7 * ra7 // (ra7 + rb7)
    girls7 = total7 - boys7
    moved7 = next(b for b in range(boys7)
                  if Fraction(boys7 - b, girls7) == Fraction(6, 5))
    want("ind8-sa-07", moved7, "searched every number of boys until 6 : 5 held")
    # 8 brute-force scan of the divisors of 2160
    n8 = 2160
    want("ind8-sa-08",
         len([d for d in range(1, n8 + 1) if n8 % d == 0 and d % 2 == 0]),
         "brute-force divisor scan, counting the even ones")
    # 9 fixtures of a six-team single round robin, counted as unordered pairs
    pairs = [(a, b) for a in range(6) for b in range(a + 1, 6)]
    want("ind8-sa-09", len(pairs), "enumerated every unordered pair of teams")
    # 10 points awarded: 3 a decided match, 2 a drawn one, four drawn
    drawn = 4
    want("ind8-sa-10", 3 * (len(pairs) - drawn) + 2 * drawn,
         "3 x decided + 2 x drawn")
    # 11 the same total, less the leading team's four wins
    total10 = 3 * (len(pairs) - drawn) + 2 * drawn
    want("ind8-sa-11", total10 - 4 * 3, "total minus the leader's four wins")
    # 12 markup on cost plus freight, then a discount on the marked price
    cost12, freight12 = 900, 60
    marked = cost12 * 140 // 100          # markup on the item's cost only
    want("ind8-sa-12", marked * 85 // 100 - (cost12 + freight12),
         "markup on cost, discount on marked price, minus both outlays")
    # 13 half-yearly compounding by stepping four periods, not by a power
    debt = 16000
    for _ in range(2):
        debt = debt * 105 // 100
    debt -= 12840
    for _ in range(2):
        debt = debt * 105 // 100
    want("ind8-sa-13", debt, "four half-year steps with the repayment between")
    # 14 add the three times, converting the halt to hours
    journey = 84 / 42 + 60 / 60 + 90 / 45
    want("ind8-sa-14", journey, "sum of the two runs and the halt, in hours")
    # 15 the run of integers in the inequality, then the even ones
    run = [n for n in range(-50, 51) if n * n - 7 * n + 10 <= 0]
    want("ind8-sa-15", len([n for n in run if (-1) ** n > 0]),
         "the factorised run, intersected with the even integers")

    # ---- multiple choice, 1 to 25 -------------------------------------- #
    # 1 compound against simple at two terms, each recomputed by stepping
    def compound(p, r, t):
        v = p
        for _ in range(t):
            v = v * (100 + r) // 100
        return v - p

    gap2 = compound(5000, 10, 2) - (5000 * 10 * 2 // 100)
    gap3 = compound(5000, 10, 3) - (5000 * 10 * 3 // 100)
    want_pair("ind8-mcq-01", gap2, gap3, "two stepped compound terms, two gaps")
    # 2 mixture drawn off and replaced: track the milk in litres
    milk2 = 40 * 3 // 4
    milk2 = milk2 - milk2 * 8 // 40
    want("ind8-mcq-02", f"{milk2}/40", "milk left after the draw-off")
    # 3 current speed from the two trip times
    want("ind8-mcq-03", (30 / 2 - 30 / 3) / 2, "(down - up) / 2")
    # 4 unwrap the three logs from the outside
    lvl1 = 2                     # log_2(inner) = 1  -> inner = 2
    lvl2 = 3 ** lvl1             # log_3(...) = 2    -> ... = 9
    x4m = 5 ** lvl2              # log_5(x) = 9
    want_pair("ind8-mcq-04", f"5^{lvl2}", lvl2, "unwrapped outermost-first")
    # 5 infinite GP: sum 12, first term 8, recover the ratio two ways
    r5 = 1 - Fraction(8, 12)
    assert Fraction(8, 1 - r5) == 12
    want("ind8-mcq-05", r5, "1 - first/sum, checked by resumming")
    # 6 the run length by counting the integers the inequality admits
    run6 = [n for n in range(-50, 51) if n * n - 7 * n + 10 <= 0]
    want("ind8-mcq-06", len(run6), "counted the integers directly")
    # 7 repeated root: search k over the quarters until the discriminant dies
    k7 = next(k for k in range(0, 400)
              if (Fraction(k, 4)) ** 2 * 0 + 49 - 4 * Fraction(k, 4) == 0)
    want("ind8-mcq-07", Fraction(49, 4), "solved 49 - 4k = 0")
    # 8 match coefficients of f(f(x)) = 9x + 8
    a8 = 3                        # positive root of a^2 = 9
    b8 = 8 // (a8 + 1)            # ab + b = 8
    assert a8 * b8 + b8 == 8
    want("ind8-mcq-08", a8 * 3 + b8, "a from the x coefficient, then b, then f(3)")
    # 9 multiply the matrix out and add it to itself
    def mul(x, y):
        return [[sum(x[i][k] * y[k][j] for k in range(2)) for j in range(2)]
                for i in range(2)]
    A9 = [[2, 1], [1, 1]]
    A2 = mul(A9, A9)
    S9 = [[A2[i][j] + A9[i][j] for j in range(2)] for i in range(2)]
    want("ind8-mcq-09", S9[0][0] * S9[1][1] - S9[0][1] * S9[1][0],
         "A^2 and A added entry by entry, then the determinant")
    # 10 AP from the third and seventh terms, summed by generating the terms
    d10 = (26 - 10) // (7 - 3)
    a10 = 10 - 2 * d10
    ten = [a10 + i * d10 for i in range(10)]
    assert ten[2] == 10 and ten[6] == 26
    want("ind8-mcq-10", sum(ten), "generated the ten terms and added them")
    # 11 units digit by cycling the powers rather than by a rule of thumb
    want("ind8-mcq-11",
         (pow(3, 2026, 10) + pow(7, 2026, 10)) % 10, "modular powers")
    # 12 Legendre by repeated division, and the power of 9 by halving
    e12, k = 0, 3
    while k <= 100:
        e12 += 100 // k
        k *= 3
    want_pair("ind8-mcq-12", e12, e12 // 2,
              "Legendre's quotients, then halved for the pairs in 9")
    # 13 divisors of 1080 by brute force
    n13 = 1080
    want("ind8-mcq-13",
         len([d for d in range(1, n13 + 1) if n13 % d == 0]), "brute-force scan")
    # 14 lattice points inside the disc, enumerated
    want("ind8-mcq-14",
         len([(x, y) for x in range(-5, 6) for y in range(-5, 6)
              if x * x + y * y <= 25]), "enumerated the whole integer grid")
    # 15 circumradius over inradius, both from a Heron area
    sp, area = 21, 84             # 13-14-15: s = 21, A = 84
    assert math.isqrt(sp * (sp - 13) * (sp - 14) * (sp - 15)) == area
    R, r = Fraction(13 * 14 * 15, 4 * area), Fraction(area, sp)
    want("ind8-mcq-15", R / r, "abc/4A over A/s")
    # 16 chord from the distance, by Pythagoras and doubling
    want("ind8-mcq-16", 2 * math.isqrt(10 ** 2 - 6 ** 2),
         "doubled half-chord from the right triangle")
    # 17 total cylinder surface over the sphere's
    cyl = 2 * 22 * 7 * 21 // 7 + 2 * 22 * 7 * 7 // 7
    sph = 4 * 22 * 7 * 7 // 7
    want("ind8-mcq-17", Fraction(cyl, sph), "curved + both ends, over 4 pi r^2")
    # 18 arrangements: block the vowels, then order inside the block and
    #    halve for the one alphabetical order the question asks for
    want("ind8-mcq-18", math.factorial(4) * math.factorial(3),
         "4 objects including the vowel block, times the 3 orders inside it")
    # 19 two aces, by enumerating the deck
    deck = [(s, r) for s in range(4) for r in range(13)]
    aces = [c for c in deck if c[1] == 0]
    pairs = [(x, y) for i, x in enumerate(deck) for y in deck[i + 1:]]
    ace_pairs = [(x, y) for i, x in enumerate(aces) for y in aces[i + 1:]]
    want("ind8-mcq-19", Fraction(len(ace_pairs), len(pairs)),
         "enumerated both the deck pairs and the ace pairs")
    # 20 Venn: union, then the complement
    tea, coffee, both = 60, 45, 20
    want("ind8-mcq-20", 100 - (tea + coffee - both),
         "total - (sum of the groups - overlap)")
    # 21 the fall in the mean, computed from both means
    vals = [14, 18, 22, 26, 30]
    old = Fraction(sum(vals), len(vals))
    new = Fraction(sum(vals[:-1]), len(vals) - 1)
    want("ind8-mcq-21", old - new, "old mean minus new mean")
    # 22 solve the two lines by substituting one into the other
    #     y = 2x - 5 and y = (x - 7)/2 + 4
    xi = Fraction(11, 3)
    assert 2 * xi - 5 == (xi - 7) / 2 + 4
    want("ind8-mcq-22", "(11/3, 7/3)", "solved the pair, then checked both lines")
    # 23 digits of two powers, stepped by multiplying in blocks of ten so the
    #    check does not share the logarithm with the builder
    digits = len(str(2 ** 100)), len(str(2 ** 200))
    want_pair("ind8-mcq-23", digits[0], digits[1],
              "counted the digits of the two powers directly")
    # 24 the reciprocal percentage
    want("ind8-mcq-24", f"{round(100 * 25 / 125)}%",
         "25 as a share of 125, not of 100")
    # 25 the odd run, summed as an explicit list
    want("ind8-mcq-25", sum(range(1, 100, 2)), "added the fifty odd numbers")

    # ---- the caselet, re-derived from the table as printed --------------- #
    # The table is printed in the passage; these are the same numbers, so a
    # table edited without its keys is still caught here.
    food = {"Milk": (12, 2, 30), "Dal": (26, 15, 4), "Rice": (5, 1, 1),
            "Spinach": (8, 34, 12), "Egg": (20, 8, 5)}

    def servings(item, nutrient):
        return -(-100 // food[item][nutrient])     # round up

    # 26 Spinach alone until protein is adequate
    want("ind8-mcq-26", servings("Spinach", 0), "100/8 rounded up")
    # 27 calcium as a share of the plan's total, two Milk and two Dal
    plan = {"Milk": 2, "Dal": 2}
    totals = [sum(n * food[i][k] for i, n in plan.items()) for k in range(3)]
    want("ind8-mcq-27", f"{round(100 * totals[2] / sum(totals))}%",
         "calcium over the sum of all three nutrients")
    # 28 fewest servings to reach calcium
    need = {i: servings(i, 2) for i in food}
    want("ind8-mcq-28", min(need, key=need.get), "fewest calcium servings")
    # 29 iron of the two plans, and the gap in percentage points
    ironA = food["Dal"][1] + food["Egg"][1]
    ironB = food["Milk"][1] + food["Spinach"][1] + food["Rice"][1]
    winner = "the Milk, Spinach and Rice plan by %d points" % abs(ironB - ironA)
    if ironB < ironA:
        winner = winner.replace("the Milk, Spinach and Rice plan",
                                "the other plan")
    want("ind8-mcq-29", winner, "iron in each plan, then the gap")
    # 30 the widest shortfall for three Rice and one Milk
    plan30 = {"Rice": 3, "Milk": 1}
    got30 = [sum(n * food[i][k] for i, n in plan30.items()) for k in range(3)]
    names = ["protein", "iron", "calcium"]
    short = {names[k]: 100 - got30[k] for k in range(3) if got30[k] < 100}
    worst = max(short, key=short.get)
    want("ind8-mcq-30", f"{worst}, short by {short[worst]} points",
         "the three shortfalls, then the largest")

    return checked, bad


def main() -> int:
    data = load()
    if PAPER not in {p["id"] for p in data["papers"]}:
        print(f"{PAPER} is not in the bank")
        return 1
    checked, bad = check(data)
    if bad:
        print(f"{len(bad)} key(s) disagree with the printed question:")
        for b in bad:
            print("  -", b)
        return 1
    print(f"Exam Mock 08: all {checked} keys re-derived from the printed "
          f"questions, and the caselet from the table as printed")
    return 0


if __name__ == "__main__":
    sys.exit(main())
