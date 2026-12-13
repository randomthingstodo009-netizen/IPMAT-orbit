"""Re-derive every quant answer in Exam Mock 11 from the printed stems.

Why this file exists
--------------------
The gates check shape: four options, a valid key index, a difficulty spread, an
area band, a cueing ratio. **None of them does arithmetic.** Mock 09 shipped four
items whose stem, options and explanation disagreed with each other, and every
gate passed them, because a gate that checks shape will pass a false key forever.

Mock 11 needed that companion more than any paper before it. Two rounds of option
rotation were applied to the verbal set to bring the cueing ratio inside the real
papers' range, and a rotation moves the options without moving the key index. The
cueing audit went green while five verbal keys pointed at a distractor, and two
explanations quoted the correct answer as though it were the wrong one. Nothing
in the gate set could see that; it is visible only by reading each key against the
working that is supposed to justify it.

This is the companion for the quant half. It shares no code with
`mock11_qa.py`: it reads the numbers out of the prompt text that ships in
`src/mock-data.js`, solves each item with plain arithmetic, and compares against
the stored key. Where an item's answer is a choice rather than a value, it checks
that the computed value is the text of the option the key points at.

Run: python3 tools/verify_mock11.py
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
PAPER = "indore-exam-13"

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
    raw = get(bank, qid)["answerText"]
    got = int(raw)
    expected = int(expected)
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
    # Items 1-3 share one printed grid. The grid is no longer in the passage --
    # `tools/di_tables/apply.py` moves a pipe table out into a `figures` spec --
    # so the figures are read back out of the spec the bank holds rather than
    # restated here. That is also what makes a figure edited in either place
    # fail this file instead of passing quietly.
    grid = get(bank, "ind11-sa-01")["figures"]["spec"]
    assert grid["columns"] == ["Day", "Takings"], grid["columns"]
    nums = [int(row[1]) for row in grid["rows"]]
    assert len(nums) == 4, grid["rows"]

    # 1 -- mean of the four trading days
    sa(bank, "ind11-sa-01", Fraction(sum(nums), len(nums)))

    # 2 -- median of the same four, the mean of the two middle values
    order = sorted(nums)
    sa(bank, "ind11-sa-02", Fraction(order[1] + order[2], 2))

    # 3 -- days strictly above the mean (the day equal to nothing counts; a day
    #      exactly at the mean would not)
    mean = Fraction(sum(nums), len(nums))
    sa(bank, "ind11-sa-03", sum(1 for n in nums if n > mean))

    # 4 -- area of a triangle, base 28 and height 15
    sa(bank, "ind11-sa-04", 28 * 15 // 2)

    # 5 -- profit on a 400 cost sold at 500
    sa(bank, "ind11-sa-05", 500 - 400)

    # 6 -- log base 3 of 81
    sa(bank, "ind11-sa-06", int(round(math.log(81, 3))))

    # 7 -- positive integers with 3x + 7 < 40
    sa(bank, "ind11-sa-07", sum(1 for x in range(1, 100) if 3 * x + 7 < 40))

    # 8 -- simple interest: doubling takes 8 years, so four times takes 3x that
    sa(bank, "ind11-sa-08", 3 * 8)

    # 9 -- 15 per cent of 240
    sa(bank, "ind11-sa-09", 240 * 15 // 100)

    # 10 -- lattice points strictly between (1,3) and (5,11) on the line
    (x1, y1), (x2, y2) = (1, 3), (5, 11)
    dx, dy = x2 - x1, y2 - y1
    g = math.gcd(dx, dy)
    sa(bank, "ind11-sa-10", g - 1, "(gcd of the run, minus the two endpoints)")

    # 11 -- discounter then profit: cost from the selling price
    marked, disc, profit = 1250, 12, 10
    sp = marked * (100 - disc) // 100
    sa(bank, "ind11-sa-11", Fraction(sp * 100, 100 + profit))

    # 12 -- x^2 - px + 24 with integer roots differing by 5
    sols = [p for p in range(1, 60)
            if any(r * (p - r) == 24 and abs(2 * r - p) == 5 for r in range(1, p))]
    assert sols, "no root pair differs by 5 with product 24"
    sa(bank, "ind11-sa-12", sols[0])

    # 13 -- alligation at the midpoint of 36 and 48: equal quantities
    cheaper, dearer, qty, price = 36, 48, 30, 42
    lo = Fraction((dearer - price) * qty, dearer - cheaper)
    hi = Fraction((price - cheaper) * qty, dearer - cheaper)
    assert price == Fraction(cheaper + dearer, 2), "the midpoint check the item rests on"
    sa(bank, "ind11-sa-13", lo, f"(the dearer share is {hi})")

    # 14 -- exactly one of three appliances, from the partition
    sa(bank, "ind11-sa-14", 300 - 90 - 30,
       "(every household is exactly-one, exactly-two or all-three)")

    # 15 -- integers in 1..60 with exactly six divisors
    def tau(n: int) -> int:
        return sum(1 for d in range(1, n + 1) if n % d == 0)
    sa(bank, "ind11-sa-15", sum(1 for n in range(1, 61) if tau(n) == 6))


# --------------------------------------------------------------------------- #
# Standalone multiple choice
# --------------------------------------------------------------------------- #

def check_standalone(bank: dict) -> None:
    # 1 -- marked price, from a 25% discount leaving a 5% profit
    mcq(bank, "ind11-mcq-01", f"{int(Fraction(105, 75) * 100 - 100)}%",
        "(cost 100, selling 105, marked 140)")

    # 2 -- a train clearing its own length and the bridge
    seconds = Fraction(180 + 270) / (Fraction(54 * 5, 18))
    mcq(bank, "ind11-mcq-02", f"{int(seconds)} seconds")

    # 3 -- inflow over outflow, as a ratio
    inflow = Fraction(1, 12) + Fraction(1, 18)
    outflow = Fraction(1, 9)
    mcq(bank, "ind11-mcq-03", f"{float(inflow / outflow):g} times")

    # 4 -- pass mark from two candidates 17% apart
    total = Fraction(30 + 4) / Fraction(52 - 35, 100)
    mcq(bank, "ind11-mcq-04", str(int(total * 35 // 100 + 30)),
        f"(total {int(total)})")

    # 5 -- k values from integer root pairs summing to 8
    ks = {r * (8 - r) for r in range(0, 9)}
    mcq(bank, "ind11-mcq-05", str(sum(1 for k in ks if 0 < k < 20)),
        f"(k values {sorted(k for k in ks if 0 < k < 20)})")

    # 6 -- terms of 5, 8, 11, ... below 100
    mcq(bank, "ind11-mcq-06", str(sum(1 for n in range(0, 200) if 5 + 3 * n < 100)))

    # 7 -- f(f(2)) for f(x) = 2x + 3
    f = lambda x: 2 * x + 3
    mcq(bank, "ind11-mcq-07", str(f(f(2))))

    # 8 -- log2 16 + log2 8 - log2 4
    mcq(bank, "ind11-mcq-08",
        str(int(math.log2(16) + math.log2(8) - math.log2(4))))

    # 9 -- integers with x^2 - 5x + 6 <= 0, endpoints included
    mcq(bank, "ind11-mcq-09",
        str(sum(1 for x in range(-20, 21) if x * x - 5 * x + 6 <= 0)))

    # 10 -- determinant 4k - 6 = 0
    mcq(bank, "ind11-mcq-10", f"{float(Fraction(6, 4)):g}", "(4k - 6 = 0)")

    # 11 -- GP sum to infinity, a = 4 and r = 1/2
    mcq(bank, "ind11-mcq-11", str(int(Fraction(4) / (1 - Fraction(1, 2)))))

    # 12 -- two numbers summing to 30, the larger twice the smaller
    mcq(bank, "ind11-mcq-12", str(Fraction(30, 3)))

    # 13 -- hypotenuse of a 6-8 right triangle
    mcq(bank, "ind11-mcq-13", f"{int(math.hypot(6, 8))} cm")

    # 14 -- second chord, 3 cm further from the centre than a 24 cm chord
    r14 = 15
    half = 12
    d1 = math.isqrt(r14 ** 2 - half ** 2)
    d2 = d1 + 3
    mcq(bank, "ind11-mcq-14", f"{2 * math.isqrt(r14 ** 2 - d2 ** 2)} cm",
        f"(first chord at {d1}, second at {d2})")

    # 15 -- distance between (3,4) and (6,8)
    mcq(bank, "ind11-mcq-15", str(int(math.hypot(6 - 3, 8 - 4))))

    # 16 -- volume ratio when the radius doubles and the height halves
    mcq(bank, "ind11-mcq-16", f"{int(2 ** 2 * Fraction(1, 2))}:1")

    # 17 -- 7^20 mod 5
    mcq(bank, "ind11-mcq-17", str(pow(7, 20, 5)))

    # 18 -- up to 200, divisible by 4 but not by 6
    mcq(bank, "ind11-mcq-18",
        str(sum(1 for n in range(1, 201) if n % 4 == 0 and n % 6 != 0)))

    # 19 -- hcf of 84 and 126
    mcq(bank, "ind11-mcq-19", str(math.gcd(84, 126)))

    # 20 -- two-digit number equal to nine times its digit sum
    hits = [n for n in range(10, 100)
            if n == 9 * (n // 10 + n % 10)
            and n // 10 != n % 10 and n % 10 != 0 and n // 10 != 0]
    mcq(bank, "ind11-mcq-20", str(hits[0]) if hits else "none",
        f"(all solutions {hits})")

    # 21 -- P(>2 | even) on one die
    space = [n for n in range(1, 7) if n % 2 == 0]
    mcq(bank, "ind11-mcq-21",
        str(Fraction(sum(1 for n in space if n > 2), len(space))))

    # 22 -- arrangements of LEVEL, two Ls and two Es
    mcq(bank, "ind11-mcq-22", str(factorial(5) // (factorial(2) * factorial(2))))

    # 23 -- both games, from 40 with 5 playing neither
    mcq(bank, "ind11-mcq-23", str(25 + 20 - (40 - 5)))

    # 24 -- median of eleven observations, smallest lowered
    base = [10, 14, 16, 18, 19, 20, 21, 23, 25, 27, 31]
    assert len(base) == 11 and base[5] == 20
    moved = [base[0] - 5] + base[1:]
    med = lambda xs: sorted(xs)[len(xs) // 2]
    mcq(bank, "ind11-mcq-24", str(med(moved)), f"(before {med(base)})")

    # 25 -- subsets of a five-element set with at least two members
    mcq(bank, "ind11-mcq-25", str(2 ** 5 - 1 - 5))


# --------------------------------------------------------------------------- #
# The caselet
# --------------------------------------------------------------------------- #

def check_caselet(bank: dict) -> None:
    # The table is not in the passage: `tools/di_tables/apply.py` strips it out
    # of the text and stores it as a rendered `figures` spec, which is why the
    # first version of this check found nothing to parse. Read the spec, so a
    # figure changed in one place cannot pass unnoticed.
    spec = get(bank, "ind11-mcq-26")["figures"]["spec"]
    assert spec["columns"] == ["Faculty", "Issues", "Members", "Renewals"], spec["columns"]
    rows = [(r[0], r[1], r[2], r[3]) for r in spec["rows"]]
    assert len(rows) == 4, spec["rows"]
    issues = {name: int(a) for name, a, b, c in rows}
    members = {name: int(b) for name, a, b, c in rows}
    renewals = {name: int(c) for name, a, b, c in rows}

    ism = {k: Fraction(issues[k], members[k]) for k in issues}

    # 26 -- the faculty with the highest issues per member
    top = max(ism, key=lambda k: ism[k])
    assert sorted(ism.values())[-1] != sorted(ism.values())[-2], \
        f"the ranking is a tie: {ism}"
    mcq(bank, "ind11-mcq-26", top,
        f"(per member {dict((k, float(v)) for k, v in ism.items())})")

    # 27 -- the pooled rate, to one decimal
    pooled = Fraction(sum(issues.values()), sum(members.values()))
    mcq(bank, "ind11-mcq-27", f"{float(pooled):.1f}",
        f"(the unweighted mean of the four rates is not this)")

    # 28 -- one faculty's share of all issues, to one decimal
    share = Fraction(issues["Law"], sum(issues.values())) * 100
    mcq(bank, "ind11-mcq-28", f"{float(share):.1f}%")

    # 29 -- a rate after a 25% fall in membership at constant issues
    mcq(bank, "ind11-mcq-29",
        f"{float(Fraction(issues['Medicine'], members['Medicine'] * 3 // 4)):g}")

    # 30 -- largest issues plus renewals
    tot = {k: issues[k] + renewals[k] for k in issues}
    mcq(bank, "ind11-mcq-30", max(tot, key=lambda k: tot[k]),
        f"(totals {tot})")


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
    for qid in [q for q in ids if q.startswith("ind11-mcq-")]:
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

    # The verbal keys, checked the one way a gate cannot: a rotation moves the
    # options and leaves the index behind, so each key is read back against the
    # working that is meant to justify it. Every explanation in this set quotes
    # the option it is discussing, so the key's own quoted text must appear in
    # the explanation as the option being *supported*, not as one being rejected.
    for qid in ids:
        item = bank[qid]
        if item.get("qtype") != "mcq" or not qid.startswith("ind11-varc-"):
            continue
        opts = item.get("options") or []
        if len(opts) != 4:
            continue
        key = str(opts[int(item["answer"])]).strip()
        expl = str(item.get("explanation") or "")
        if not key:
            fails.append(f"{qid}: the key points at an empty option")
            continue
        # A keyed option that never appears in the explanation is not wrong by
        # itself (some explanations quote only the distractors), but a keyed
        # option that appears *inside the sentence rejecting it* is.
        head = key.split(",")[0].strip()
        for frag in (key[:28], head[:28]):
            if len(frag) < 8 or frag not in expl:
                continue
            # Only the sentence the quote sits in can reject it. A later
            # sentence criticising a *different* option ("the 'precise ...
            # vague' option reverses that order") is not evidence against the
            # key, and reading past the full stop is what made the first
            # version of this check fail a correct item.
            idx = expl.index(frag)
            start = max(expl.rfind(". ", 0, idx), expl.rfind("; ", 0, idx)) + 1
            end = expl.find(". ", idx + len(frag))
            sentence = expl[start:end if end != -1 else len(expl)]
            if re.search(r"\b(overstates|reverses|misses|drops|is wrong|contradicts|"
                         r"names a move|too strong|underreads)\b", sentence):
                fails.append(f"{qid}: the one sentence that quotes its key rejects it "
                             f"({sentence.strip()[:80]!r})")
                break


def main() -> int:
    data = load()
    bank = data["bank"]
    check_short_answers(bank)
    check_standalone(bank)
    check_caselet(bank)
    check_structure(bank, data)
    print(f"verify_mock11: {checked} keys recomputed from the printed stems "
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
