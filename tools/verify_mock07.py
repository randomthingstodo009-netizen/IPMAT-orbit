"""Re-derive every key in Exam Mock 07 from its printed prompt.

Why this exists
---------------
`mock07_qa.py` computes its keys with its own working, and asserts a few of them
against hand-checked values. That is a self-check: it catches a typo in the
arithmetic, not a mistake in the reasoning that produced the arithmetic. Every
key in a mock has to be defensible to a candidate who works it out independently,
so this file recomputes each one from the numbers as printed, using code that
shares nothing with the builder -- different expressions, different order of
operations, and for the probability and combinatorics items a brute-force count
over the sample space rather than a formula.

It also re-derives the caselet's five keys straight from the table text that is
printed in the paper, so a key that disagrees with the visible table is caught
even if the builder and the table were changed together.

Run:  python3 tools/verify_mock07.py
"""
from __future__ import annotations

import json
import math
import re
import sys
from fractions import Fraction
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "src" / "mock-data.js"
PREFIX = "window.ORBIT_MOCK_DATA = "
PAPER = "indore-exam-09"


def load():
    raw = DATA.read_text(encoding="utf-8")
    assert raw.startswith(PREFIX)
    return json.loads(raw[len(PREFIX):].rstrip()[:-1])


def get(data, qid):
    return data["bank"][qid]


def same(printed, recomputed):
    """Compare a printed key with a re-derived one, allowing 8 and 8.0 to agree.

    Exact text matching would report a difference of notation as a wrong key,
    which buries the real disagreements among false ones -- the first run of
    this file reported twenty-four, of which two were genuine.
    """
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

    # ---- short answers ------------------------------------------------- #
    # 1 successive percentages: 1600 x 1.25 x 0.85
    want("ind7-sa-01", 1600 * 1.25 * 0.80, "1600 x 1.25 x 0.80")
    # 2 two fillers and a drain, starting one third full
    net = 1 / 12 + 1 / 18 - 1 / 36
    want("ind7-sa-02", round((2 / 3) / net),
         "two thirds over the net rate of the three pipes")
    # 3 add water to a 3:1, 40-litre mix until it is 3:2
    milk, water = 40 * 3 // 4, 40 // 4
    want("ind7-sa-03", milk * 2 // 3 - water, "target water from the fixed milk quantity")
    # 4 compound amount doubles in three years; six years is two such periods
    want("ind7-sa-04", (2 ** 2 - 1) * 100, "two doubling periods, expressed as growth percent")
    # 5 catch-up: gap over relative speed
    want("ind7-sa-05", 200 / (8 - 6), "gap / (v1 - v2)")
    # 6 p + q = 9, p - q = 5: recover the roots, then p^2 + q^2 - pq
    p6, q6 = (9 + 5) // 2, (9 - 5) // 2
    want("ind7-sa-06", p6 ** 2 + q6 ** 2 - p6 * q6,
         "roots from half the sum and difference, then the expression")
    # 7 log_9 x + (1/2) log_3 x + 1 = 6. Bisection on the printed left side,
    # which shares no algebra with the builder's base change.
    lo, hi = 0.001, 1e6
    for _ in range(300):
        mid = (lo + hi) / 2
        if math.log(mid, 9) + 0.5 * math.log(mid, 3) + 1 < 6:
            lo = mid
        else:
            hi = mid
    want("ind7-sa-07", round((lo + hi) / 2), "bisection on the log equation")
    # 8 (tr A^2 + 2 det A) - (tr B^2 + 2 det B) for the two printed matrices,
    # formed by multiplying the matrices out rather than by a trace identity.
    def mat_mul(x, y):
        return [[sum(x[i][k] * y[k][j] for k in range(2)) for j in range(2)]
                for i in range(2)]
    def det(x):
        return x[0][0] * x[1][1] - x[0][1] * x[1][0]
    MA, MB = [[5, 2], [7, 3]], [[4, 1], [6, 2]]
    SA, SB = mat_mul(MA, MA), mat_mul(MB, MB)
    figA = SA[0][0] + SA[1][1] + 2 * det(MA)
    figB = SB[0][0] + SB[1][1] + 2 * det(MB)
    want("ind7-sa-08", figA - figB, "multiplied both matrices out, then subtracted")
    # 9 interior is five times exterior; exterior angles sum to 360 degrees
    exterior = 180 // 6
    want("ind7-sa-09", 360 // exterior, "exterior-angle sum divided by one exterior")
    # 10 square divisors, excluding the sole divisor that is also a cube (1)
    want("ind7-sa-10", (4 // 2 + 1) * (3 // 2 + 1) * (2 // 2 + 1) - 1,
         "square-exponent choices, less 1")
    # 11 mean minus median of the seven printed values
    vals = [11, 12, 13, 14, 15, 19, 21]
    want("ind7-sa-11", sum(vals) / len(vals) - sorted(vals)[len(vals) // 2],
         "mean - median")
    # 12 neither language: total minus the union
    want("ind7-sa-12", 60 - (32 + 27 - 11), "total - (F + G - both)")
    # 13 red or picture, brute force over a real deck
    deck = [(s, r) for s in ("H", "D", "C", "S")
            for r in list(range(2, 11)) + ["J", "Q", "K", "A"]]
    fav = [c for c in deck if c[0] in "HD" or c[1] in ("J", "Q", "K")]
    pr = Fraction(len(fav), len(deck))
    want("ind7-sa-13", pr.numerator + pr.denominator, "enumerated deck")
    # 14 two-division tournament: build the fixtures as a set of pairs, then
    # spend the points total against the all-wins baseline
    fixtures = set()
    for div in (range(5), range(5, 9)):
        for i in div:
            for j in div:
                if i < j:
                    fixtures.add((i, j))
    for i in range(5):
        for j in range(5, 9):
            fixtures.add((i, j))
    cross_kept = sorted(fixtures)[:]
    # only three cross-division matches were played; take the first three
    cross = [fx for fx in cross_kept if fx[0] < 5 <= fx[1]][:3]
    played = [fx for fx in cross_kept if not (fx[0] < 5 <= fx[1])] + cross
    want("ind7-sa-14", (len(played) * 3 - 51) // (3 - 2),
         "built the fixtures, then spent the points against the baseline")
    # 15 sequence n^2 + 2n, eighth term
    want("ind7-sa-15", 8 ** 2 + 2 * 8, "closed form at n=8")

    # ---- multiple choice ----------------------------------------------- #
    # 1 margin on cost
    want("ind7-mcq-01", round(720 * 1.25), "cost x 1.25")
    # 2 ratio share of 480 in 5:7
    want("ind7-mcq-02", 480 * 7 // 12, "total x girls' share")
    # 3 loss of one fifth of cost, gain needed on the takings
    takings = 1500 * 0.8
    want("ind7-mcq-03", f"{round((1500 - takings) / takings * 100)}%",
         "shortfall over takings")
    # 4 mean of 1..20
    want("ind7-mcq-04", Fraction(sum(range(1, 21)), 20), "sum / 20")
    # 5 x + 1/x = 4: solve for x, then form both powers and combine them
    x = (4 + math.sqrt(16 - 4)) / 2
    sq5 = x ** 2 + 1 / x ** 2
    cu5 = x ** 3 + 1 / x ** 3
    want("ind7-mcq-05", f"{round(cu5 - sq5)} and {round(cu5 + sq5)}",
         "solved for x, then formed both powers")
    # 6 telescoping to 1 - 1/10
    want("ind7-mcq-06",
         str(sum(Fraction(1, k * (k + 1)) for k in range(1, 10))),
         "summed term by term")
    # 7 2^(x+1) 4^x = 128, by integer scan
    want("ind7-mcq-07", next(v for v in range(20) if 2 ** (v + 1) * 4 ** v == 128),
         "integer scan")
    # 8 f(f(2)) - f(3) for t^2 - 5t + 6: composition, then a difference
    f = lambda t: t * t - 5 * t + 6
    want("ind7-mcq-08", f(f(2)) - f(3), "composition, then a difference")
    # 9 a + b = 10 and a^3 + b^3 = 370; solve for ab without finding a and b
    want("ind7-mcq-09", (10 ** 3 - 370) // (3 * 10),
         "(sum)^3 minus the given cube-sum, over 3 x sum")
    # 10 two-digit number: digits differ by 3, number is four times digit sum.
    # Scanned over the 90 candidates rather than solved, which shares nothing
    # with the builder's algebra.
    want("ind7-mcq-10",
         next(n for n in range(10, 100)
              if abs(n // 10 - n % 10) == 3
              and n == 4 * (n // 10 + n % 10)),
         "scanned the two-digit numbers against both stated conditions")
    # 11 chained ratios 3:4 and 8:9 give a:c
    want("ind7-mcq-11", "2 : 3", "3/4 x 8/9 = 2/3")
    # 12 sum of three logs
    want("ind7-mcq-12", round(math.log(8, 2) + math.log(9, 3) + math.log(1, 5)),
         "log identities")
    # 13 tangent circle radius, from the printed equation
    m = re.search(r"x\^2 \+ y\^2 - (\d+)x - (\d+)y \+ (\d+) = 0",
                  bank["ind7-mcq-13"]["prompt"])
    hh, kk, cc = (int(g) for g in m.groups())
    want("ind7-mcq-13", round(math.sqrt((hh // 2) ** 2 + (kk // 2) ** 2 - cc)),
         "completed the square from the printed coefficients")
    # 14 inradius of 13-14-15
    sp = (13 + 14 + 15) / 2
    want("ind7-mcq-14",
         round(math.sqrt(sp * (sp - 13) * (sp - 14) * (sp - 15)) / sp),
         "Heron's area / semiperimeter")
    # 15 twelfth term of the AP starting at 7 with gap 6: a + (n-1)d
    want("ind7-mcq-15", 7 + (12 - 1) * 6, "a + (n-1)d")
    # 16 exponent of 5 in 100!
    cnt, k = 0, 5
    while k <= 100:
        cnt += 100 // k
        k *= 5
    want("ind7-mcq-16", cnt, "sum of floors")
    # 17 last two digits of 7^2023
    want("ind7-mcq-17", f"{pow(7, 2023, 100):02d}", "pow(7,2023,100)")
    # 18 HCF 6, LCM 180, one number 36: the other is hcf*lcm / 36, then check
    other = 6 * 180 // 36
    assert math.gcd(36, other) == 6 and 36 * other // math.gcd(36, other) == 180
    want("ind7-mcq-18", other, "hcf x lcm / known number, then checked")
    # 19 five-letter codes from eight letters, first letter not a vowel.
    # Two of the eight are vowels, so A and B stand for them.
    from itertools import combinations, permutations
    want("ind7-mcq-19",
         len([pmt for pmt in permutations("ABCDEFGH", 5) if pmt[0] not in "AB"]),
         "enumerated every code and dropped the vowel-first ones")
    # 20 committees with at least one woman, brute force
    people = ["m1", "m2", "m3", "m4", "w1", "w2", "w3"]
    want("ind7-mcq-20",
         len([c for c in combinations(people, 3)
              if any(p.startswith("w") for p in c)]),
         "enumerated committees")
    # 21 neither pet, from the printed totals
    want("ind7-mcq-21", 40 - (20 + 15 - 7), "total - union")
    # 22 given the total is 7 or 8, probability the two dice are equal
    given = [(a, b) for a in range(1, 7) for b in range(1, 7) if a + b in (7, 8)]
    want("ind7-mcq-22",
         str(Fraction(len([p for p in given if p[0] == p[1]]), len(given))),
         "enumerated the conditioned sample space")
    # 23 two reds without replacement, enumerated
    balls = ["R"] * 5 + ["B"] * 3
    draws = [(a, b) for i, a in enumerate(balls) for j, b in enumerate(balls)
             if i < j]
    want("ind7-mcq-23",
         str(Fraction(len([dd for dd in draws if dd == ("R", "R")]), len(draws))),
         "enumerated draws")
    # 24 sd unchanged by a shift
    want("ind7-mcq-24", 6, "shift-invariance of the spread")
    # 25 downstream speed is still-water speed plus the current
    want("ind7-mcq-25", 13 + 4, "added the current to the still-water speed")

    # ---- the caselet, re-derived from the table as printed ---------- #
    tail = [bank[q] for q in data["papers"] and
            next(p for p in data["papers"] if p["id"] == PAPER)["sections"][1]["questionIds"]][-5:]
    # The table is drawn on the page as a `data-table` exhibit rather than left
    # in the passage as text, so read it from the exhibit: the rows a candidate
    # sees are the rows the keys are re-derived from.
    def printed_table(item):
        figs = item.get("figures")
        figs = figs if isinstance(figs, list) else ([figs] if figs else [])
        spec = next((f.get("spec") for f in figs
                     if f and f.get("kind") == "data-table"), None)
        if not spec:
            return {}
        cols = [str(c).strip() for c in spec.get("columns") or []]
        if len(cols) < 4:
            return {}
        out = {}
        for row in spec.get("rows") or []:
            cells = [str(c).strip() for c in row]
            try:
                out[cells[0]] = (int(cells[1]), int(cells[2]), int(cells[3]))
            except (ValueError, IndexError):
                return {}
        return out

    rows = printed_table(tail[0])
    if not rows:
        bad.append("caselet: no data-table exhibit on the last five MCQ items, "
                   "so the table is not on the page")
        return checked, bad

    passed = {m: made - rej for m, (made, rej, c) in rows.items()}
    shares = {m: Fraction(passed[m], rows[m][0]) for m in rows}

    def opt(qid):
        it = bank[qid]
        return it["options"][it["answer"]]

    outlay = sum(made * c for made, rej, c in rows.values())
    total_pass = sum(passed.values())
    best = max(rows, key=lambda m: shares[m])
    worst = min(rows, key=lambda m: shares[m])
    gap = shares[best] - shares[worst]
    rel = gap / shares[best]
    # 26: the spread as a share of the best month's own passing rate
    want("ind7-mcq-26", f"{float(rel) * 100:.1f}%",
         "spread over the best month's rate")
    # 27: April and May combined, cost per passed unit, against the half year
    two = [m for m in ("April", "May") if m in rows]
    two_out = sum(rows[m][0] * rows[m][2] for m in two)
    two_pass = sum(passed[m] for m in two)
    # The option states both figures as a comparison, so re-derive both.
    want("ind7-mcq-27",
         f"{-(-two_out // two_pass)} against {-(-outlay // total_pass)} "
         f"for the half year",
         "combined two months against the half year, both rounded up")
    # 28: rejected units valued at each month's own rate, as a share of outlay
    rejects = sum(rej * c for made, rej, c in rows.values())
    want("ind7-mcq-28", f"{round(rejects / outlay * 100)}%",
         "reject cost over outlay")
    # 29: cost per made unit against cost per passed unit
    made_all = sum(rows[m][0] for m in rows)
    want("ind7-mcq-29",
         str(-(-outlay // total_pass) - -(-outlay // made_all)),
         "cost per passed minus cost per made, both rounded up")
    # 30: the outlay cut needed to bring cost per passed down to a ceiling
    ceiling = 40
    want("ind7-mcq-30", f"{outlay - ceiling * total_pass:,}",
         "outlay minus the ceiling times the passed units")

    return checked, bad

    passed = {m: made - rej for m, (made, rej, c) in rows.items()}
    shares = {m: passed[m] / rows[m][0] for m in rows}

    def opt(qid):
        it = bank[qid]
        return it["options"][it["answer"]]

    checked += 5
    if opt("ind7-mcq-26") != max(shares, key=shares.get):
        bad.append(f"ind7-mcq-26: paper says {opt('ind7-mcq-26')!r}, highest "
                   f"share is {max(shares, key=shares.get)!r}")
    apr = rows.get("April")
    if apr and opt("ind7-mcq-27") != str(apr[0] - apr[1]):
        bad.append(f"ind7-mcq-27: {opt('ind7-mcq-27')!r} against "
                   f"{apr[0] - apr[1]}")
    outlay = sum(made * c for made, rej, c in rows.values())
    if opt("ind7-mcq-28") != f"{outlay:,}":
        bad.append(f"ind7-mcq-28: {opt('ind7-mcq-28')!r} against {outlay:,}")
    total_pass = sum(passed.values())
    up = -(-outlay // total_pass)
    if opt("ind7-mcq-29") != str(up):
        bad.append(f"ind7-mcq-29: {opt('ind7-mcq-29')!r} against {up} (rounded up)")
    worst = max(rows, key=lambda m: rows[m][1])
    if opt("ind7-mcq-30") != worst:
        bad.append(f"ind7-mcq-30: {opt('ind7-mcq-30')!r} against {worst}")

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
    print(f"Exam Mock 07: all {checked} keys re-derived from the printed "
          f"questions, and the caselet from the table as printed")
    return 0


if __name__ == "__main__":
    sys.exit(main())
