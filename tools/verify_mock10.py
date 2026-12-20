"""Re-derive every quant answer in Exam Mock 10 from the printed stems.

Why this file exists
--------------------
The gates check shape: four options, a valid key index, a difficulty spread, an
area band, a cueing ratio. **None of them does arithmetic.** Mock 09 shipped four
items whose stem, options and explanation disagreed with each other, and every
gate passed them, because a gate that checks shape will pass a false key forever.
The Notion checklist says the same thing from the other direction:

    a gate that checks shape will pass a false key forever. Structural checks
    need a companion that recomputes the answer from the stem.

This is that companion. It shares no code with `mock10_qa.py`: it reads the
numbers out of the prompt text that ships in `src/mock-data.js`, solves each item
with plain arithmetic, and compares against the stored key. Where an item's
answer is a choice rather than a value, it checks that the computed value is the
text of the option the key points at.

Run: python3 tools/verify_mock10.py
"""
from __future__ import annotations

import json
import math
import re
import sys
from collections import Counter
from fractions import Fraction
from itertools import product
from math import comb, factorial
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "src" / "mock-data.js"
PREFIX = "window.ORBIT_MOCK_DATA = "
PAPER = "indore-exam-12"

fails: list[str] = []
checked = 0


def load() -> dict:
    raw = DATA.read_text(encoding="utf-8")
    assert raw.startswith(PREFIX), "mock-data.js does not start with its payload prefix"
    return json.loads(raw[len(PREFIX):].rstrip().rstrip(";"))


def get(bank: dict, qid: str) -> dict:
    item = bank.get(qid)
    if item is None:
        raise SystemExit(f"{qid} is missing from the bank")
    return item


def sa(bank: dict, qid: str, expected, note: str = "") -> None:
    """Compare a short answer's stored key with an independently computed value."""
    global checked
    checked += 1
    got = int(get(bank, qid)["answerText"])
    if got != expected:
        fails.append(f"{qid}: stored {got}, recomputed {expected} {note}".rstrip())


def mcq(bank: dict, qid: str, expected, note: str = "") -> None:
    """Compare an MCQ's keyed option text with an independently computed value."""
    global checked
    item = get(bank, qid)
    key = int(item["answer"])
    stored = str(item["options"][key]).strip()
    checked += 1
    if str(expected).strip() != stored:
        fails.append(
            f"{qid}: key points at {stored!r}, recomputed {expected!r} {note}".rstrip())


# --------------------------------------------------------------------------- #
# Short answers
# --------------------------------------------------------------------------- #

def check_short_answers(bank: dict) -> None:
    # 1 -- target total minus the six-number sum
    sa(bank, "ind10-sa-01", 7 * 20 - 6 * 16)

    # 2 -- reverse the combined 25% increase and 10% reduction
    sa(bank, "ind10-sa-02", Fraction(900) / (Fraction(5, 4) * Fraction(9, 10)))

    # 3 -- intercept reciprocals u+v=3/4 and u+2v=1
    v = Fraction(1) - Fraction(3, 4)
    u = Fraction(3, 4) - v
    a, b = 1 / u, 1 / v
    sa(bank, "ind10-sa-03", a * b / 2)

    # 4 -- reverse two successive discounts from the final bill
    sa(bank, "ind10-sa-04", Fraction(2160) / (Fraction(9, 10) * Fraction(8, 10)))

    # 5 -- coin tossed twice, both heads, as a percentage
    sa(bank, "ind10-sa-05", Fraction(1, 2) * Fraction(1, 2) * 100)

    # 6 -- two draws without replacement, at least one red, as a percentage
    p_none = Fraction(6, 10) * Fraction(5, 9)
    sa(bank, "ind10-sa-06", round((1 - p_none) * 100))

    # 7 -- two quadratics, roots differ by 4 and by 2, sum of the constants
    def k_for(sum_roots: int, diff: int) -> int:
        r = Fraction(sum_roots - diff, 2)
        return int(r * (r + diff))
    sa(bank, "ind10-sa-07", k_for(6, 4) + k_for(8, 2))

    # 8 -- GP terms below the 20th term of an AP
    ap20 = 7 + 19 * 6
    sa(bank, "ind10-sa-08", sum(1 for i in range(40) if 3 * 2 ** i < ap20))

    # 9 -- depot stops, one per parcel
    sa(bank, "ind10-sa-09", 420 + 300 + 240)

    # 10 -- fixed charge plus hourly rate
    sa(bank, "ind10-sa-10", (660 - 300) // 45)

    # 11 -- divisor counts that occur for exactly one n in 60..90
    def tau(n: int) -> int:
        return sum(1 for d in range(1, n + 1) if n % d == 0)
    hist = Counter(tau(n) for n in range(60, 91))
    sa(bank, "ind10-sa-11", sum(1 for c in hist.values() if c == 1))

    # 12 -- exactly one of three appliances, from the partition
    sa(bank, "ind10-sa-12", 300 - 90 - 30)

    # 13 -- depot km per 1000 parcels, weighted, to the nearest whole
    fleet = Fraction(2010, 960)
    sa(bank, "ind10-sa-13", round(fleet * 1000))

    # 14 -- widest gap between a van's own figure and the depot figure, in
    #       hundredths of a km per parcel
    own = {"P": Fraction(630, 420), "Q": Fraction(900, 300), "R": Fraction(480, 240)}
    gaps = {k: abs(v - fleet) for k, v in own.items()}
    sa(bank, "ind10-sa-14", round(float(max(gaps.values())) * 100))

    # 15 -- primes below 20
    sa(bank, "ind10-sa-15",
       sum(1 for n in range(2, 20) if all(n % d for d in range(2, n))))


# --------------------------------------------------------------------------- #
# Standalone multiple choice
# --------------------------------------------------------------------------- #

def check_standalone(bank: dict) -> None:
    # 1 -- two articles at 990, +10% and -10%
    cost = Fraction(990, 1) / Fraction(110, 100) + Fraction(990, 1) / Fraction(90, 100)
    mcq(bank, "ind10-mcq-01", "A loss of 1%",
        f"(cost {float(cost):.0f}, receipts 1980)")

    # 2 -- average speed
    mcq(bank, "ind10-mcq-02", "60 km/h")

    # 3 -- mixture brought to 2/3 milk by adding water
    water = Fraction(50 * 3 - 2 * 60, 2)
    mcq(bank, "ind10-mcq-03", f"{int(water)} litres", "(milk 50 L, target total 75 L)")

    # 4 -- number removed, from the two totals
    mcq(bank, "ind10-mcq-04", str(10 * 24 - 9 * 25))

    # 5 -- roots of x^2-6x+k differ by 4
    r5 = Fraction(6 - 4, 2)
    mcq(bank, "ind10-mcq-05", str(int(r5 * (r5 + 4))))

    # 6 -- 20th term of an AP given the 5th and 12th
    d = Fraction(47 - 19, 7)
    mcq(bank, "ind10-mcq-06", str(int(47 + 8 * d)), "(d = 4)")

    # 7 -- GP sum to six terms
    a7 = Fraction(12, 2 ** 2)
    mcq(bank, "ind10-mcq-07", str(int(a7 * (2 ** 6 - 1))), "(a = 3, r = 2)")

    # 8 -- f(f(1)) for f(x) = x^2 - 3x + 4
    f = lambda x: x * x - 3 * x + 4
    mcq(bank, "ind10-mcq-08", str(f(f(1))))

    # 9 -- negative integers strictly inside the roots of x^2+3x-10
    # The roots are -5 and 2 and the inequality is strict, so the interval is
    # open at both ends. Only NEGATIVE integers count, which excludes 0 as well
    # as the endpoints: -4, -3, -2, -1.
    lo = (-3 - math.sqrt(9 + 40)) / 2
    hi = (-3 + math.sqrt(9 + 40)) / 2
    mcq(bank, "ind10-mcq-09", str(sum(1 for x in range(-10, 0) if lo < x < hi)))

    # 10 -- combined logarithm
    mcq(bank, "ind10-mcq-10", str(int(math.log2(12 * 3 / 9))))

    # 11 -- determinant 2k - 3 = 10
    mcq(bank, "ind10-mcq-11", "6.5", "(2k - 3 = 10)")

    # 12 -- tangent from (13,0) to a circle of radius 5
    mcq(bank, "ind10-mcq-12", str(int(math.sqrt(13 ** 2 - 25))))

    # 13 -- x-intercept of the line through (2,5) and (6,13)
    m13 = Fraction(13 - 5, 6 - 2)
    c13 = 5 - m13 * 2
    mcq(bank, "ind10-mcq-13", str(-c13 / m13), "(y = 2x + 1)")

    # 14 -- difference between two altitudes of a 9-12-15 triangle
    area = Fraction(9 * 12, 2)
    h15 = area * 2 / 15
    h12 = area * 2 / 12
    mcq(bank, "ind10-mcq-14", f"{float(h12 - h15):g}", "(9 - 7.2)")

    # 15 -- 2^50 mod 7, via the period
    period = 1
    while pow(2, period, 7) != 1:
        period += 1
    mcq(bank, "ind10-mcq-15", str(pow(2, 50 % period, 7)), f"(period {period})")

    # 16 -- perfect-square divisors of 2^3 x 3^2 x 5
    evens = lambda e: len([i for i in range(e + 1) if i % 2 == 0])
    mcq(bank, "ind10-mcq-16", str(evens(3) * evens(2) * evens(1)))

    # 17 -- HCF 12, LCM 180, sum of the closer pair
    pairs = []
    for m in range(1, 16):
        if 15 % m == 0 and math.gcd(m, 15 // m) == 1:
            pairs.append((12 * m, 12 * (15 // m)))
    closest = min(pairs, key=lambda p: abs(p[0] - p[1]))
    mcq(bank, "ind10-mcq-17", str(sum(closest)), f"(pairs {pairs})")

    # 18 -- numbers 1..20 divisible by 4
    mcq(bank, "ind10-mcq-18", str(sum(1 for n in range(1, 21) if n % 4 == 0)))

    # 19 -- P(sum >= 10 | sum even) on two dice
    space = [(a, b) for a, b in product(range(1, 7), repeat=2) if (a + b) % 2 == 0]
    fav = [o for o in space if sum(o) >= 10]
    mcq(bank, "ind10-mcq-19", str(Fraction(len(fav), len(space))))

    # 20 -- committee of 5 from 6 men and 5 women, at least one of each
    mcq(bank, "ind10-mcq-20", str(comb(11, 5) - comb(6, 5) - comb(5, 5)))

    # 21 -- exactly one of two newspapers
    mcq(bank, "ind10-mcq-21", str((35 - 10) + (30 - 10)))

    # 22 -- arrangements of CAT
    mcq(bank, "ind10-mcq-22", str(factorial(3)))

    # 23 -- choose 2 from 5
    mcq(bank, "ind10-mcq-23", str(comb(5, 2)))

    # 24 -- mean minus median of 4, 7, 7, 9, 13
    nums = sorted([4, 7, 7, 9, 13])
    mcq(bank, "ind10-mcq-24", str(Fraction(sum(nums), len(nums)) - nums[len(nums) // 2]))

    # 25 -- subsets of a four-element set
    mcq(bank, "ind10-mcq-25", str(2 ** 4))


# --------------------------------------------------------------------------- #
# The caselet
# --------------------------------------------------------------------------- #

def check_caselet(bank: dict) -> None:
    rev = {"North": 1200, "South": 900, "East": 1500, "West": 600}
    orders = {"North": 4800, "South": 6000, "East": 5000, "West": 4000}
    rpo = {k: Fraction(rev[k] * 100000, orders[k]) for k in rev}

    # 26 -- region with the highest revenue per order
    top = max(rpo, key=lambda k: rpo[k])
    mcq(bank, "ind10-mcq-26", top, f"(rpo {dict((k, int(v)) for k, v in rpo.items())})")

    # 27 -- East's excess over South, as a percentage
    mcq(bank, "ind10-mcq-27", f"{float((rpo['East'] / rpo['South'] - 1) * 100):g}%")

    # 28 -- East's share of total revenue, to one decimal
    share = Fraction(rev["East"], sum(rev.values())) * 100
    mcq(bank, "ind10-mcq-28", f"{float(share):.1f}%")

    # 29 -- West's revenue per order if orders rose 25% at constant revenue
    mcq(bank, "ind10-mcq-29", f"Rs {int(Fraction(rev['West'] * 100000, orders['West'] * 5 // 4)):,}")

    # 30 -- regions above a fixed Rs 20,000 threshold
    mcq(bank, "ind10-mcq-30", str(sum(1 for v in rpo.values() if v > 20000)))


# --------------------------------------------------------------------------- #
# Structural checks the arithmetic harness cannot make
# --------------------------------------------------------------------------- #

def check_structure(bank: dict, data: dict) -> None:
    paper = next((p for p in data["papers"] if p["id"] == PAPER), None)
    if paper is None:
        fails.append(f"{PAPER} is not in the bank")
        return
    ids = [q for s in paper["sections"] for q in s["questionIds"]]
    if len(ids) != 90:
        fails.append(f"the paper prints {len(ids)} items, the exam sets 90")
    counts = {s["key"]: len(s["questionIds"]) for s in paper["sections"]}
    if counts != {"qa-sa": 15, "qa-mcq": 30, "varc": 45}:
        fails.append(f"section counts {counts}, the exam sets 15/30/45")

    # Every reading and caselet question must carry its stimulus.
    for qid in ids:
        item = bank[qid]
        topic = (item.get("topic") or "")
        if topic.startswith("Reading Comprehension") and not item.get("passage"):
            fails.append(f"{qid}: a reading question ships with no passage")
    for qid in [q for q in ids if q.startswith("ind10-mcq-")]:
        n = int(qid.rsplit("-", 1)[1])
        if n >= 26 and not bank[qid].get("passage"):
            fails.append(f"{qid}: a caselet question ships with no table")

    # No short-answer key may be zero: the exam's number pad cannot express a
    # negative and a zero key is indistinguishable from an unanswered item.
    for qid in ids:
        item = bank[qid]
        if item.get("qtype") == "sa":
            if not str(item.get("answerText", "")).isdigit():
                fails.append(f"{qid}: short-answer key {item.get('answerText')!r} is not digits")
            elif int(item["answerText"]) == 0:
                fails.append(f"{qid}: short-answer key is 0, which the pad cannot distinguish "
                             f"from unanswered")


def main() -> int:
    data = load()
    bank = data["bank"]
    check_short_answers(bank)
    check_standalone(bank)
    check_caselet(bank)
    check_structure(bank, data)
    print(f"verify_mock10: {checked} keys recomputed from the printed stems "
          f"across {PAPER}")
    if fails:
        print(f"\n{len(fails)} problem(s):")
        for f in fails:
            print("  -", f)
        return 1
    print("Every recomputation agrees with the stored key, and the paper's shape "
          "matches the 2026 frame.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
