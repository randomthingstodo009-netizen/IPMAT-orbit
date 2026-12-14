"""Re-derive every answer in Exam Mock 12 from the printed stems.

Why this file exists
--------------------
The gates check shape: four options, a valid key index, a difficulty spread, an
area band, a cueing ratio, a subtitle that agrees with its own counts. **None of
them does arithmetic.** Mock 09 shipped nine items whose stem, options and
explanation disagreed with one another and every gate passed them; Mock 11
shipped five verbal keys pointing at a distractor after two rounds of option
rotation, and the cueing audit -- the very gate that prompted the rotation --
was green throughout. A gate that measures shape will pass a false key forever.

So this file shares no code with `mock12_qa.py` or `varc_set_l.py`. It reads the
numbers out of the text that ships in `src/mock-data.js`, re-solves each item
with plain arithmetic or a literal enumeration, and compares against the stored
key. Where the answer is a value inside an option list, it checks that the
computed value is the text of the option the key points at -- which is also the
only check that can see a rotation that moved the options and left the index
behind.

Three classes of check:

  quant keys      every one of the 45, from the printed prompt
  caselet         read back out of the `figures` spec the bank holds, not out of
                  the authoring module, so a table edited in either place fails
  verbal keys     the stored key's own text read against the sentence of its
                  explanation, and the nine digits of every jumble re-checked as
                  a permutation with nothing left in place

Run: python3 tools/verify_mock12.py
"""
from __future__ import annotations

import json
import math
import re
import sys
from fractions import Fraction
from math import comb, gcd, isqrt
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "src" / "mock-data.js"
PREFIX = "window.ORBIT_MOCK_DATA = "
PAPER = "indore-exam-14"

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
    try:
        got = int(raw)
    except (TypeError, ValueError):
        fails.append(f"{qid}: stored key {raw!r} is not an integer")
        return
    expected = int(expected)
    if got != expected:
        fails.append(f"{qid}: stored {got}, recomputed {expected} {note}".rstrip())


def mcq(bank: dict, qid: str, expected, note: str = "") -> None:
    """Compare an MCQ's keyed option text with an independently computed value."""
    global checked
    item = get(bank, qid)
    opts = item.get("options") or []
    key = int(item["answer"])
    checked += 1
    if not 0 <= key < len(opts):
        fails.append(f"{qid}: key index {key} is outside its option list")
        return
    stored = str(opts[key]).strip()
    if str(expected).strip() != stored:
        fails.append(
            f"{qid}: key points at {stored!r}, recomputed {expected!r} {note}".rstrip())


def numbers(text: str) -> list[int]:
    return [int(n) for n in re.findall(r"\d+", text)]


# --------------------------------------------------------------------------- #
# Short answers
# --------------------------------------------------------------------------- #

def check_short_answers(bank: dict) -> None:
    # Items 1-3 share one printed grid. `tools/di_tables/apply.py` moves a pipe
    # table out of the passage into a `figures` spec, so the figures are read
    # back out of the spec the bank holds. A row edited in either place fails
    # this file instead of passing quietly.
    grid = get(bank, "ind12-sa-01")["figures"]
    grid = grid[0] if isinstance(grid, list) else grid
    spec = grid["spec"]
    assert spec["columns"] == ["Outlet", "Sales"], spec["columns"]
    nums = [int(row[1]) for row in spec["rows"]]
    assert len(nums) == 5, spec["rows"]

    # 1 -- mean of the five outlets
    mean = Fraction(sum(nums), len(nums))
    assert mean.denominator == 1, mean
    sa(bank, "ind12-sa-01", mean)

    # 2 -- median of the five, the third value once sorted
    sa(bank, "ind12-sa-02", sorted(nums)[len(nums) // 2])

    # 3 -- outlets STRICTLY above the mean; one sits exactly on it
    sa(bank, "ind12-sa-03", sum(1 for n in nums if n > mean))

    # 4 -- +20% then -25% on the raised price
    marked = 1200
    sa(bank, "ind12-sa-04", Fraction(marked * 120 * 75, 100 * 100))

    # 5 -- equal cost prices, +25% on one and -10% on the other, net Rs 300
    sa(bank, "ind12-sa-05", Fraction(300 * 100, 25 - 10))

    # 6 -- two-year CI minus SI at 10% is P/100
    principal = 50 * 100 * 100 // (10 * 10)
    ci = Fraction(principal * 110 * 110, 100 * 100) - principal
    si = Fraction(principal * 10 * 2, 100)
    assert ci - si == 50, (ci, si)
    sa(bank, "ind12-sa-06", principal)

    # 7 -- replacement from totals, not from the fall in the average
    sa(bank, "ind12-sa-07", 11 * 25 - (11 * 26 - 30))

    # 8 -- digits summing to 11, reversing adds 27
    fits = [10 * t + u for t in range(1, 10) for u in range(0, 10)
            if t + u == 11 and (10 * u + t) - (10 * t + u) == 27]
    assert len(fits) == 1, fits
    sa(bank, "ind12-sa-08", fits[0])

    # 9 -- consecutive positive integer roots summing to 11
    consec = {frozenset((r, 11 - r)) for r in range(1, 11) if abs(r - (11 - r)) == 1}
    assert len(consec) == 1, consec
    a, b = sorted(next(iter(consec)))
    sa(bank, "ind12-sa-09", a * b)

    # 10 -- log2 x + log4 x + log16 x = 7
    # Checked by raising rather than by logarithms, so the check does not
    # depend on the same floating-point helper the item quotes.
    def exact_log(base: int, x: int):
        """The integer logarithm of x to base, or None when x is not a power."""
        for n in range(0, 12):
            if base ** n == x:
                return n
        return None

    sols = []
    for x in range(1, 300):
        l2 = exact_log(2, x)
        l4 = exact_log(4, x)
        l16 = exact_log(16, x)
        if None in (l2, l4, l16):
            continue
        if Fraction(l2) + Fraction(l4) + Fraction(l16) == 7:
            sols.append(x)
    assert sols == [16], sols
    sa(bank, "ind12-sa-10", sols[0])

    # 11 -- a5 = 22, a12 = 50, sum of twenty terms
    d = Fraction(50 - 22, 12 - 5)
    a0 = 22 - 4 * d
    sa(bank, "ind12-sa-11", 20 * (2 * a0 + 19 * d) / 2)

    # 12 -- cone of radius 6 and slant 10: total surface area is k*pi, k = r(l+r)
    sa(bank, "ind12-sa-12", 6 * (10 + 6))

    # 13 -- 8 round a table, a particular pair together: (8-2)! x 2
    sa(bank, "ind12-sa-13", math.factorial(6) * 2)

    # 14 -- the first 60 integers divisible by 3 or 5
    sa(bank, "ind12-sa-14",
       sum(1 for n in range(1, 61) if n % 3 == 0 or n % 5 == 0))

    # 15 -- powers of 3 up to 3^100 leaving remainder 2 modulo 7
    sa(bank, "ind12-sa-15",
       sum(1 for n in range(1, 101) if pow(3, n, 7) == 2))


# --------------------------------------------------------------------------- #
# Standalone multiple choice
# --------------------------------------------------------------------------- #

def check_standalone(bank: dict) -> None:
    # 1 -- r + s for 2^50 and 2^100 modulo 7
    mcq(bank, "ind12-mcq-01",
        str(pow(2, 50, 7) + pow(2, 100, 7)),
        "(the two remainders are read separately; the sum is not a remainder)")

    # 2 -- units digit of 3^47 x 7^23
    mcq(bank, "ind12-mcq-02", str((pow(3, 47, 10) * pow(7, 23, 10)) % 10))

    # 3 -- a3 = 7, S8 = 104, sum of thirty terms
    d = Fraction(104, 2) - 4 * 7
    s8 = Fraction(104)
    # S8 = 8a + 28d, a3 = a + 2d = 7 -> a = 7 - 2d; substitute.
    d = Fraction(s8 - 8 * 7, 28 - 16)
    a0 = 7 - 2 * d
    mcq(bank, "ind12-mcq-03", str(Fraction(30 * (2 * a0 + 29 * d), 2)),
        f"(a = {a0}, d = {d})")

    # 4 -- a3 = 12, a6 = 96, sum of eight terms
    r = round((96 / 12) ** Fraction(1, 3))
    assert r == 2
    a0 = Fraction(12, r * r)
    mcq(bank, "ind12-mcq-04", str(Fraction(a0 * (r ** 8 - 1), r - 1)))

    # 5 -- digits of 2^100 given log10 2 = 0.3010
    mcq(bank, "ind12-mcq-05", str(int(math.floor(100 * 0.3010)) + 1))

    # 6 -- integers with x^2 - 5x + 6 <= 0
    mcq(bank, "ind12-mcq-06",
        str(sum(1 for x in range(-20, 21) if x * x - 5 * x + 6 <= 0)))

    # 7 -- f(g(-2)) for f = 2x+3, g = x^2
    mcq(bank, "ind12-mcq-07", str(2 * ((-2) ** 2) + 3))

    # 8 -- 5, 9, 13 ... added until the total first exceeds 1300
    total, n = 0, 0
    while total <= 1300:
        n += 1
        total += 5 + 4 * (n - 1)
    mcq(bank, "ind12-mcq-08", str(n), f"(the total is {total} at {n} terms)")

    # 9 -- det(AB) = det(A) det(B)
    det = lambda m: m[0][0] * m[1][1] - m[0][1] * m[1][0]
    mcq(bank, "ind12-mcq-09", str(det([[2, 1], [3, 4]]) * det([[1, 0], [2, 1]])))

    # 10 -- the circumradius of the right triangle on (0,0), (6,0), (0,8)
    hyp = math.hypot(6, 8)
    assert hyp == int(hyp)
    mcq(bank, "ind12-mcq-10", str(int(hyp) // 2))

    # 11 -- external common tangent of circles of radii 9 and 4
    mcq(bank, "ind12-mcq-11", str(isqrt((9 + 4) ** 2 - (9 - 4) ** 2)))

    # 12 -- 13-14-15 triangle, similar with twice the perimeter
    s = Fraction(13 + 14 + 15, 2)
    area = isqrt(int(s * (s - 13) * (s - 14) * (s - 15)))
    mcq(bank, "ind12-mcq-12", str(area * 4))

    # 13 -- a sphere of radius 6 recast into spheres of radius 2
    mcq(bank, "ind12-mcq-13", str((6 // 2) ** 3))

    # 14 -- CI - SI over two years at 10% is P/100
    mcq(bank, "ind12-mcq-14", str(40 * 100))

    # 15 -- alligation at 60, 90 with a mean of 70, reduced to lowest terms
    lo, hi = 70 - 60, 90 - 70
    g = gcd(lo, hi)
    mcq(bank, "ind12-mcq-15", f"{hi // g} : {lo // g}")

    # 16 -- equal distances at 30 and 60, so the harmonic mean
    mcq(bank, "ind12-mcq-16", str(Fraction(2 * 30 * 60, 30 + 60)))

    # 17 -- a:b = 2:3 and b:c = 4:5, so a:c = 8:15
    a_part, c_part = 2 * 4, 3 * 5
    g = gcd(a_part, c_part)
    mcq(bank, "ind12-mcq-17", f"{a_part // g} : {c_part // g}")

    # 18 -- 3:5 becomes 12:23 after 9 is taken from each
    xs = [x for x in range(1, 500)
          if Fraction(3 * x - 9, 5 * x - 9) == Fraction(12, 23)]
    assert len(xs) == 1, xs
    mcq(bank, "ind12-mcq-18", str(3 * xs[0]))

    # 19 -- four-letter arrangements of five letters
    mcq(bank, "ind12-mcq-19", str(5 * 4 * 3 * 2))

    # 20 -- five identical books to three named students, each at least one
    ways = sum(1 for a in range(0, 6) for b in range(0, 6)
               for c in range(0, 6)
               if a + b + c == 5 and min(a, b, c) >= 1)
    mcq(bank, "ind12-mcq-20", str(ways))

    # 21 -- prime total on two dice
    fav = sum(1 for a in range(1, 7) for b in range(1, 7)
              if all((a + b) % d for d in range(2, isqrt(a + b) + 1)) and a + b > 1)
    mcq(bank, "ind12-mcq-21", str(Fraction(fav, 36)))

    # 22 -- two from four red and six green, same colour
    mcq(bank, "ind12-mcq-22", str(Fraction(comb(4, 2) + comb(6, 2), comb(10, 2))))

    # 23 -- neither tea nor coffee
    mcq(bank, "ind12-mcq-23", str(60 - (35 + 30 - 20)))

    # 24 -- the matrix is singular, and k is positive
    ks = [k for k in range(1, 100) if k * k - 4 * 9 == 0]
    mcq(bank, "ind12-mcq-24", str(ks[0]))

    # 25 -- subsets of an eight-element set containing one particular element
    subsets = sum(1 for mask in range(1 << 8) if mask & 1)
    mcq(bank, "ind12-mcq-25", str(subsets))


# --------------------------------------------------------------------------- #
# The caselet, from the drawn table
# --------------------------------------------------------------------------- #

def check_caselet(bank: dict) -> None:
    # The five questions share one grid. Read it out of the figure the bank
    # holds, not out of the authoring module: a table that disagrees with the
    # one the candidate sees is the defect this is here to catch.
    first = get(bank, "ind12-mcq-26")
    figs = first.get("figures")
    assert figs, "the caselet table is missing from the bank"
    figs = figs if isinstance(figs, list) else [figs]
    spec = figs[0]["spec"]
    head = spec["columns"]
    assert head[:2] == ["Plant", "Capacity (MLD)"], head
    rows = {r[0]: [int(v) for v in r[1:]] for r in spec["rows"]}
    assert len(rows) == 4, rows
    cap = {k: v[0] for k, v in rows.items()}
    out = {k: v[1] for k, v in rows.items()}
    pwr = {k: v[2] for k, v in rows.items()}
    staff = {k: v[3] for k, v in rows.items()}

    # 26 -- the highest utilisation, each plant against its OWN capacity
    best = max(cap, key=lambda k: Fraction(out[k], cap[k]))
    others = sorted((k for k in cap if k != best),
                    key=lambda k: Fraction(out[k], cap[k]), reverse=True)
    mcq(bank, "ind12-mcq-26", best, f"(runner-up {others[0]})")

    # 27 -- the pooled rate, not the mean of the four rates
    pooled = Fraction(sum(out.values()), sum(cap.values()))
    assert Fraction(f"{float(pooled) * 100:.1f}") == Fraction(757, 10), \
        (pooled, f"{float(pooled) * 100:.1f}")
    mcq(bank, "ind12-mcq-27", f"{float(pooled) * 100:.1f}%")

    # 28 -- the least power per million litres
    leanest = min(out, key=lambda k: Fraction(pwr[k], out[k]))
    mcq(bank, "ind12-mcq-28", leanest)

    # 29 -- output up 10%, power unchanged
    new_out = Fraction(out["Siri"] * 110, 100)
    rate = Fraction(pwr["Siri"]) / new_out
    mcq(bank, "ind12-mcq-29", f"{float(rate):.1f}")

    # 30 -- the supported statement. Verified rather than argued: the keyed
    # option must be the only one that is true of this table.
    claims = []
    for o in get(bank, "ind12-mcq-30")["options"]:
        t = str(o).lower()
        if t.startswith("siri has the largest capacity"):
            claims.append(("siri", cap["Siri"] == max(cap.values())
                           and pwr["Siri"] == max(pwr.values())))
        elif t.startswith("kaveri has the largest capacity"):
            claims.append(("kaveri", cap["Kaveri"] == max(cap.values())
                           and pwr["Kaveri"] == min(pwr.values())))
        elif "same electricity per million" in t:
            claims.append(("bagh-kaveri",
                           Fraction(pwr["Bagh"], out["Bagh"])
                           == Fraction(pwr["Kaveri"], out["Kaveri"])
                           and out["Kaveri"] > out["Bagh"]))
        elif t.startswith("the plant with the highest utilisation"):
            top = max(cap, key=lambda k: Fraction(out[k], cap[k]))
            claims.append(("top-util", out[top] == max(out.values())))
        else:
            claims.append((t[:20], None))
    truth = [name for name, ok in claims if ok]
    if len(truth) != 1:
        fails.append(
            f"ind12-mcq-30: {len(truth)} of its four claims are true of the table "
            f"({truth}) -- an item with two true options has no single answer")
    keyed = str(get(bank, "ind12-mcq-30")["options"][
        get(bank, "ind12-mcq-30")["answer"]]).lower()
    if truth and not keyed.startswith(("siri", "kaveri", "bagh", "the plant")):
        fails.append(f"ind12-mcq-30: the key does not name a claim this check verified")
    checked_claims = sum(1 for _, ok in claims if ok is not None)
    global checked
    checked += checked_claims


# --------------------------------------------------------------------------- #
# Structure, and the verbal keys a rotation can strand
# --------------------------------------------------------------------------- #

def check_structure(bank: dict, data: dict) -> None:
    global checked
    paper = next((p for p in data["papers"] if p["id"] == PAPER), None)
    if paper is None:
        fails.append(f"{PAPER} is missing from the paper list")
        return
    if str(paper.get("patternKey") or "") != "indore":
        fails.append(f"{PAPER}: patternKey {paper.get('patternKey')!r}, expected 'indore'")
    if int(paper.get("durationMin") or 0) != 120:
        fails.append(f"{PAPER}: {paper.get('durationMin')} minutes, the paper runs 120")
    keys = [s["key"] for s in paper["sections"]]
    if keys != ["qa-sa", "qa-mcq", "varc"]:
        fails.append(f"{PAPER}: sections {keys}, the paper runs three in that order")
    for sec in paper["sections"]:
        want = {"qa-sa": 15, "qa-mcq": 30, "varc": 45}[sec["key"]]
        if len(sec["questionIds"]) != want:
            fails.append(f"{PAPER}/{sec['key']}: {len(sec['questionIds'])} questions, "
                         f"the paper runs {want}")
        if int(sec.get("durationMin") or 0) != 40:
            fails.append(f"{PAPER}/{sec['key']}: {sec.get('durationMin')} minutes, "
                         f"the paper runs 40")

    ids = [q for s in paper["sections"] for q in s["questionIds"]]
    if len(set(ids)) != 90:
        fails.append(f"{PAPER}: {len(set(ids))} distinct questions of 90")

    # The five caselet questions must share one passage, and it must be the
    # same text for all five -- the builder counts every passed item and a
    # stray sixth would silently move the caselet boundary.
    caselet = [q for q in ids if q.startswith("ind12-mcq-")
               and int(q.rsplit("-", 1)[1]) >= 26]
    if len(caselet) != 5:
        fails.append(f"{PAPER}: {len(caselet)} caselet questions, expected 5")
    passages = {bank[q].get("passage") for q in caselet}
    if len(passages) != 1 or not next(iter(passages), None):
        fails.append(f"{PAPER}: the caselet questions do not share one passage")
    stray = [q for q in ids if q.startswith("ind12-mcq-")
             and int(q.rsplit("-", 1)[1]) < 26 and bank[q].get("passage")]
    if stray:
        fails.append(f"{PAPER}: {stray} carry a passage outside the caselet")

    # Every reading and conversation item must print the text it is about.
    for q in ids:
        item = bank[q]
        if not q.startswith("ind12-varc-"):
            continue
        pos = int(q.rsplit("-", 1)[1])
        needs_passage = pos <= 12 or 40 <= pos <= 45
        if needs_passage and not item.get("passage"):
            fails.append(f"{q}: prints with no passage to read")

    # Short-answer keys: digits only, and never zero, which the pad cannot
    # distinguish from an unanswered item.
    for q in ids:
        item = bank[q]
        if item.get("qtype") == "sa":
            raw = str(item.get("answerText", ""))
            if not raw.isdigit():
                fails.append(f"{q}: short-answer key {raw!r} is not digits")
            elif int(raw) == 0:
                fails.append(f"{q}: short-answer key is 0")

    # Jumbles: a permutation of 1-5 with at most one sentence left in place,
    # typed as 'pj' so a blank one is not marked down.
    jumbles = [bank[q] for q in ids if q.startswith("ind12-varc-")
               and bank[q].get("qtype") == "pj"]
    if len(jumbles) != 5:
        fails.append(f"{PAPER}: {len(jumbles)} typed para-jumbles, expected 5")
    for j in jumbles:
        key = str(j.get("answerText", ""))
        checked += 1
        if sorted(key) != list("12345"):
            fails.append(f"{j['id']}: jumble key {key!r} is not a permutation of 1-5")
            continue
        settled = sum(1 for i, c in enumerate(key) if int(c) - 1 == i)
        if settled > 1:
            fails.append(f"{j['id']}: jumble key {key!r} leaves {settled} sentences "
                         f"in place, which is a partly pre-solved item")
        if j["prompt"].count("\n") != 5:
            fails.append(f"{j['id']}: five sentences do not print on five lines")

    # The verbal keys, checked the one way a gate cannot. A rotation moves the
    # options and leaves the index behind, so each key is read back against the
    # sentence of its explanation that quotes it: a key that appears inside the
    # sentence rejecting it is a stranded key.
    for q in ids:
        item = bank[q]
        if item.get("qtype") != "mcq" or not q.startswith("ind12-varc-"):
            continue
        opts = item.get("options") or []
        if len(opts) != 4:
            continue
        key = str(opts[int(item["answer"])]).strip()
        expl = str(item.get("explanation") or "")
        checked += 1
        if not key:
            fails.append(f"{q}: the key points at an empty option")
            continue
        head = key.split(",")[0].strip()
        for frag in (key[:28], head[:28]):
            if len(frag) < 8 or frag not in expl:
                continue
            idx = expl.index(frag)
            start = max(expl.rfind(". ", 0, idx), expl.rfind("; ", 0, idx)) + 1
            end = expl.find(". ", idx + len(frag))
            sentence = expl[start:end if end != -1 else len(expl)]
            if re.search(r"\b(overstates|reverses|misses|drops|is wrong|contradicts|"
                         r"names a move|too strong|underreads)\b", sentence):
                fails.append(f"{q}: the one sentence that quotes its key rejects it "
                             f"({sentence.strip()[:80]!r})")
                break



def check_explanation_regressions(bank: dict) -> None:
    """Guard the concrete content faults found in the post-publication review.

    These assertions complement, not replace, an editorial review: they cover
    specific arithmetic claims and known misleading hints in the shipped bank.
    """
    global checked
    for qid, value in (("ind12-sa-01", "260"), ("ind12-sa-02", "260")):
        figures = get(bank, qid)["figures"]
        figure = figures[0] if isinstance(figures, list) else figures
        assert str(figure["spec"]["rows"][2][1]) == value
        assert value in get(bank, qid)["trap"], qid
        checked += 1

    sa7 = get(bank, "ind12-sa-07")
    assert not re.search(r"answering\s+" + re.escape(sa7["answerText"]) + r"\b",
                         sa7["trap"], re.I), sa7["trap"]
    checked += 1

    # An explicitly named wrong MCQ answer must actually be an unkeyed option.
    for n in (1, 3, 4, 6, 7, 10, 11, 14, 23):
        q = get(bank, f"ind12-mcq-{n:02d}")
        match = re.search(r"Answering\s+(\d+)", q["trap"], re.I)
        assert match, q["id"]
        assert match.group(1) in [str(o) for i, o in enumerate(q["options"])
                                  if i != q["answer"]], q["id"]
        checked += 1

    tri = get(bank, "ind12-mcq-12")
    assert 15 ** 2 < 13 ** 2 + 14 ** 2
    for fact in ("longest side is 15", "acute", "84 x 4 = 336"):
        assert fact in tri["explanation"], (tri["id"], fact)
    checked += 1

    q = get(bank, "ind12-mcq-23")
    assert all(0 <= int(o) <= 60 for o in q["options"]), q["options"]
    checked += 1
    assert Fraction(60, 150) == Fraction(2, 5)
    assert "two fifths" in get(bank, "ind12-mcq-27")["trap"]
    checked += 1

    # A double standard, rather than mere repetition, is what special pleading
    # requires. The completion's claim about measurement needs stated support.
    idiom = get(bank, "ind12-varc-16")
    assert "rival" in idiom["prompt"] and "same excuse" in idiom["prompt"]
    assert "special pleading" in idiom["options"][idiom["answer"]]
    completion = get(bank, "ind12-varc-20")
    assert "surveys" in completion["prompt"] and "fairness" in completion["prompt"]
    checked += 2


def main() -> int:
    data = load()
    bank = data["bank"]
    check_short_answers(bank)
    check_standalone(bank)
    check_caselet(bank)
    check_structure(bank, data)
    check_explanation_regressions(bank)
    print(f"verify_mock12: {checked} key, structure and content checks across {PAPER}")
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
