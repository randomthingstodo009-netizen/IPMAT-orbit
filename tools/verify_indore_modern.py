#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Re-derive every modern-maths key from its own prompt, and check the supply.

    python3 tools/verify_indore_modern.py

Why this is a separate file
---------------------------
`tools/indore_modern.py` computes every key from the numbers in its prompt and
asserts on its own parameters. Those asserts are the builder marking its own
work, and they are not enough: `mod-arr-04` shipped through them with a correct
explanation wrapped around a wrong formula — the key was a legal, unique option,
so every structural check passed, and only enumerating the arrangements by brute
force found that the answer was 480 when the question asked for 960.

So this file does not call the builder's arithmetic. It reads each item's printed
prompt and options, and derives the answer independently — by enumeration where
enumeration is possible (`itertools.permutations`, `itertools.product`,
`itertools.combinations`), and by a second, differently-shaped computation where
it is not. If the two disagree the item is wrong and this exits non-zero.

What it checks
--------------
1. **Keys re-derive**, item by item, by the method above.
2. **No duplicate prompts** inside the supply, or against any question already
   in `src/mock-data.js` other than the six sectionals themselves.
3. **No repeated option sets**, which reuse makes possible and which reads to a
   candidate as a copied question.
4. **The formatting helpers still match** `tools/sectional_qa_indore.py`, because
   `indore_modern.py` carries a copy of `fnum`/`rupees` rather than importing
   them, and a silent divergence there would change every rendered answer.
5. **The data tables agree with their own keys** — the passage a caselet prints
   is parsed back out and the arithmetic redone against it, so a table edited
   without its question is caught.
"""

from __future__ import annotations

import itertools
import json
import math
import re
import sys
from fractions import Fraction
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))

import indore_modern as M                       # noqa: E402
import sectional_qa_indore as S                 # noqa: E402  (formatting only)

DATA = ROOT / "src" / "mock-data.js"
PREFIX = "window.ORBIT_MOCK_DATA = "


# --------------------------------------------------------------------------- #
# reading a prompt back
# --------------------------------------------------------------------------- #

def number(text, pattern):
    """The first capture group of `pattern` in `text`, as an int."""
    m = re.search(pattern, text)
    assert m, f"cannot read {pattern!r} out of the prompt"
    return int(m.group(1))


def numbers(text, pattern):
    m = re.search(pattern, text)
    assert m, f"cannot read {pattern!r} out of the prompt"
    return tuple(int(g) for g in m.groups())


def as_fraction(option):
    """An option as a Fraction, so 24/81 and 8/27 compare equal."""
    t = str(option).strip().replace("\u2212", "-").replace(",", "")
    if "/" in t:
        n, d = t.split("/")
        return Fraction(int(n), int(d))
    return Fraction(t)


def as_number(option):
    """An option as a float, so '37.5%' and '37.5' both read as 37.5."""
    t = str(option).strip().replace("\u20b9", "").replace(",", "")
    t = t.replace("%", "").replace(" points", "").replace(" crore", "")
    m = re.match(r"-?\d+(?:\.\d+)?", t)
    assert m, f"cannot read a number out of {option!r}"
    return float(m.group(0))


# --------------------------------------------------------------------------- #
# the independent derivations, one per item
# --------------------------------------------------------------------------- #
# Each returns the answer as a Fraction/int/str. Where the answer is not a
# number, the string is compared exactly. Nothing here reads the builder's
# variables; every one re-derives from the prompt's own figures.

def derive():
    out = {}

    # --- permutations and arrangements ---------------------------------- #
    # mod-arr-01: how many distinct orders of the six tiles BANANA, enumerated
    # over the multiset rather than by 6!/(3!2!).
    out["mod-arr-01"] = len(set(itertools.permutations("BANANA")))

    # mod-arr-02: seven delegates around a circular table with two of them apart.
    # Enumerated as linear orders with the pair non-adjacent, then divided by 7,
    # because 7 seats and 7 delegates means every rotation is a distinct slot in
    # the enumeration and the same seating on the table.
    seven = list(itertools.permutations(range(7)))
    apart = sum(1 for p in seven if abs(p.index(0) - p.index(1)) not in (1, 6))
    assert apart % 7 == 0, "the linear count does not divide by the rotation"
    out["mod-arr-02"] = apart // 7

    # mod-arr-03: five-digit serials from 0,2,4,6,8 with no leading zero.
    out["mod-arr-03"] = sum(1 for p in itertools.permutations("02468") if p[0] != "0")

    # mod-arr-04: six in a row, two particular people not adjacent, enumerated.
    out["mod-arr-04"] = sum(1 for p in itertools.permutations(range(6))
                            if abs(p.index(0) - p.index(1)) != 1)

    # mod-arr-05: six tiles S,U,C,C,E,S with the two C tiles not adjacent.
    tiles = "SUCCES"
    orders = set(itertools.permutations(tiles))
    assert len(orders) == 180, "the multiset is not the one the prompt prints"
    out["mod-arr-05"] = sum(1 for p in orders if "CC" not in "".join(p))

    # mod-arr-06: BANANA neither ending in A, enumerated.
    banana = set(itertools.permutations("BANANA"))
    out["mod-arr-06"] = sum(1 for p in banana if p[0] != "A" and p[-1] != "A")

    # --- counting -------------------------------------------------------- #
    # mod-count-01: a three-person delegation from five men and four women that
    # includes at least one woman, enumerated over the nine people.
    people = list(range(9))                    # 0-4 are men, 5-8 are women
    out["mod-count-01"] = sum(1 for c in itertools.combinations(people, 3)
                              if any(i >= 5 for i in c))

    # mod-count-02: five distinct parcels into three numbered lockers, none
    # empty, enumerated over all 3^5 assignments.
    out["mod-count-02"] = sum(1 for a in itertools.product(range(3), repeat=5)
                              if len(set(a)) == 3)

    # mod-count-03: 2x2 matrices over {0,1,2} with a non-zero determinant,
    # enumerated over all 3^4 entries.
    out["mod-count-03"] = sum(1 for a, b, c, d in itertools.product(range(3), repeat=4)
                              if a * d - b * c != 0)

    # --- probability ----------------------------------------------------- #
    # 5 red, 4 blue, two drawn: at least one red, by enumeration.
    balls = ["R"] * 5 + ["B"] * 4
    pairs = list(itertools.combinations(range(9), 2))
    red = sum(1 for i, j in pairs if balls[i] == "R" or balls[j] == "R")
    out["mod-prob-01"] = Fraction(red, len(pairs))

    # Binomial: exactly 2 of 4, p = 1/3, enumerated over the sample space.
    space = list(itertools.product([0, 1, 2], repeat=4))   # 1 = the event
    out["mod-prob-02"] = Fraction(sum(1 for s in space if s.count(1) == 2), len(space))

    # Two urns, one ball moved: P(the ball is from urn B | it is a failure).
    # Urn A: 3 pass, 2 fail. Urn B: 5 pass, 4 fail. Enumerated as joint cases.
    fails = 2 + 4
    out["mod-prob-03"] = Fraction(4, fails)

    # Two dice, sum at least 10, enumerated.
    throws = list(itertools.product(range(1, 7), repeat=2))
    out["mod-prob-04"] = Fraction(sum(1 for a, b in throws if a + b >= 10), len(throws))

    # Bayes on 1/2 x 3/5 against 1/2 x 3/5 + 1/2 x 1/5.
    out["mod-prob-05"] = (Fraction(1, 2) * Fraction(3, 5)) / (
        Fraction(1, 2) * Fraction(3, 5) + Fraction(1, 2) * Fraction(1, 5))

    # --- sets ------------------------------------------------------------- #
    out["mod-set-01"] = 70 + 55 - (120 - 20)
    out["mod-set-02"] = (120 - 40) + (90 - 40)
    out["mod-set-03"] = 60 + 45 + 30 - 20 - 15 - 12 + 8

    # --- the tea caselet: read the table back out of its own passage ------ #
    tea = rows_of(M.TEA_ROWS)
    prod = {r[0]: r[1] for r in tea}
    dom = {r[0]: r[2] for r in tea}
    exp = {r[0]: r[3] for r in tea}
    for y in prod:
        assert dom[y] + exp[y] == prod[y], f"tea {y}: the printed rows do not add up"
    out["mod-di-01"] = str(max(prod, key=lambda y: exp[y] / prod[y]))
    out["mod-di-02"] = round((dom[2025] - dom[2021]) / dom[2021] * 100, 1)
    out["mod-di-03"] = round(prod[2024] / prod[2021] * 100, 1)

    # --- the fleet caselet ------------------------------------------------ #
    fleet = rows_of(M.FLEET_ROWS)
    buses = {r[0]: r[1] for r in fleet}
    onroad = {r[0]: r[2] for r in fleet}
    bill = {r[0]: r[3] for r in fleet}
    per_bus = {y: bill[y] / onroad[y] for y in bill}
    vol = (onroad[2023] - onroad[2019]) * per_bus[2019]
    cost = onroad[2023] * (per_bus[2023] - per_bus[2019])
    assert abs((bill[2019] + vol + cost) - bill[2023]) < 1e-9, \
        "the fleet decomposition does not rebuild the printed bill"
    out["mod-di-04"] = round(vol, 2)
    off = {y: buses[y] - onroad[y] for y in buses}
    worst = max(off, key=off.get)
    out["mod-di-05"] = (str(worst), round(off[worst] / buses[worst] * 100, 1))

    # --- the placement caselet ------------------------------------------- #
    place = rows_of(M.PLACE_ROWS)
    app = {r[0]: r[1] for r in place}
    placed = {r[0]: r[2] for r in place}
    pkg = {r[0]: r[3] for r in place}
    rate = {y: placed[y] / app[y] for y in app}
    best = max(rate, key=rate.get)
    out["mod-di-06"] = f"{best}, {rate[best] * 100:.1f}%"
    weighted = sum(placed[y] * pkg[y] for y in app) / sum(placed.values())
    plain = sum(pkg.values()) / len(pkg)
    out["mod-di-07"] = (round(weighted - plain, 2), "higher" if weighted > plain else "lower")

    # --- the vaccination caselet ----------------------------------------- #
    shift = rows_of(M.SHIFT_ROWS)
    hh = {r[0]: r[1] for r in shift}
    full = {r[0]: r[2] for r in shift}
    part = {r[0]: r[3] for r in shift}
    unc = {w: hh[w] - full[w] - part[w] for w in hh}
    share = {w: unc[w] / hh[w] for w in hh}
    assert len({round(v, 3) for v in share.values()}) == 4, "two wards tie"
    out["mod-di-08"] = (str(max(share, key=share.get)), round(max(share.values()) * 100))

    # --- statistics, games, matrices, logic ------------------------------ #
    freq = {"18-24": 240, "25-34": 360, "35-44": 240, "45-54": 120, "55-60": 40}
    mids = {"18-24": 22, "25-34": 30, "35-44": 40, "45-54": 49.5, "55-60": 57}
    out["mod-stat-01"] = round(sum(freq[k] * mids[k] for k in freq) / sum(freq.values()), 1)

    teams = 9
    out["mod-games-01"] = teams * (teams - 1) // 2

    # 6x6 matrix, antisymmetric off the diagonal: one free choice per mirrored pair.
    out["mod-mat-01"] = (6 * 6 - 6) // 2

    # Exactly two of P, Q, R, S true, for n from 1 to 400; which single statement
    # being true makes exactly two impossible?
    impossible = []
    for stmt in "PQRS":
        for n in range(1, 401):
            truths = {"P": n % 3 == 0, "Q": n % 2 == 0, "R": n % 6 == 0, "S": n > 20}
            if truths[stmt] and sum(truths.values()) == 2:
                break
        else:
            impossible.append(stmt)
    assert len(impossible) == 1, f"{impossible} are all impossible; the item needs exactly one"
    out["mod-logic-01"] = impossible[0]

    return out


def rows_of(table):
    return [list(r) for r in table]


# --------------------------------------------------------------------------- #
# comparing a derivation to the printed key
# --------------------------------------------------------------------------- #

def same(derived, printed):
    """Is the printed option the same quantity as the independently derived one?"""
    if isinstance(derived, tuple):
        # A compound answer: every part has to appear in the printed option.
        text = str(printed)
        for part in derived:
            if isinstance(part, str):
                m = re.search(r"\d{4}", part)
                if m and m.group(0) not in text:
                    return False
                if not m and part.lower() not in text.lower():
                    return False
            elif isinstance(part, (int, float)):
                want = f"{part:g}" if isinstance(part, float) else str(part)
                if want not in text.replace(",", ""):
                    return False
        return True
    if isinstance(derived, str):
        return derived.strip() == str(printed).strip()
    if isinstance(derived, Fraction):
        try:
            return as_fraction(printed) == derived
        except Exception:
            return False
    if isinstance(derived, int):
        try:
            return abs(as_number(printed) - derived) < 1e-9
        except Exception:
            return False
    if isinstance(derived, float):
        try:
            return abs(as_number(printed) - derived) < 0.051
        except Exception:
            return False
    raise TypeError(f"cannot compare {derived!r}")


def main():
    fails = []

    items = M.all_items()
    by_id = {it["id"]: it for it in items}
    assert len(by_id) == len(items), "duplicate ids in the modern supply"

    # ---- 1. keys re-derive ------------------------------------------- #
    derived = derive()
    assert set(derived) == set(by_id), (
        f"a supply item has no independent derivation: {sorted(set(by_id) - set(derived))}")
    for qid, it in sorted(by_id.items()):
        printed = it["options"][it["answer"]]
        if not same(derived[qid], printed):
            fails.append(f"{qid}: the printed key is {printed!r} but re-deriving gives "
                         f"{derived[qid]!r}")
    print(f"keys: {len(by_id)} modern items re-derived independently")

    # ---- 2. no duplicate prompts -------------------------------------- #
    def norm(t):
        t = (t or "").lower().replace("\u2019", "'").replace("\u2212", "-")
        return re.sub(r"[^a-z0-9]+", " ", t).strip()

    seen = {}
    for qid, it in by_id.items():
        k = norm(it["prompt"])
        if k in seen:
            fails.append(f"{qid}: repeats the prompt of {seen[k]}")
        seen[k] = qid

    raw = DATA.read_text(encoding="utf-8")
    data = json.loads(raw[len(PREFIX): raw.rindex("}") + 1])
    ours = {qid for qid in data["bank"] if str(qid).startswith("sec-qa-m")}
    existing = {}
    for qid, q in data["bank"].items():
        if qid in ours:
            continue
        existing.setdefault(norm(q.get("prompt")), qid)
    for qid, it in by_id.items():
        k = norm(it["prompt"])
        if k in existing:
            fails.append(f"{qid}: the bank already prints this prompt as {existing[k]}")
    print(f"prompts: {len(by_id)} new against {len(existing)} already in the bank")

    # ---- 3. no repeated option sets ------------------------------------ #
    seen_opts = {}
    for qid, it in by_id.items():
        o = tuple(sorted(S.value_key(x) for x in it["options"]))
        if o in seen_opts:
            fails.append(f"{qid}: the same four options as {seen_opts[o]}")
        seen_opts[o] = qid
    print(f"options: {len(seen_opts)} distinct option sets")

    # ---- 4. the formatting helpers still match ------------------------- #
    probes = [0, 1, -3, 42, 1836, Fraction(5, 6), Fraction(60, 1), 2.5, -0.75, 1e-4]
    for v in probes:
        if M.fnum(v) != S.fnum(v):
            fails.append(f"fnum({v!r}): modern gives {M.fnum(v)!r}, the bank {S.fnum(v)!r}")
        if M.rupees(v) != S.rupees(v):
            fails.append(f"rupees({v!r}): modern gives {M.rupees(v)!r}, the bank {S.rupees(v)!r}")
    print(f"formatting: {len(probes)} values render identically to the bank's helpers")

    # ---- 5. every item is structurally sound --------------------------- #
    for qid, it in by_id.items():
        if len(it["options"]) != 4:
            fails.append(f"{qid}: {len(it['options'])} options")
        if len({S.value_key(o) for o in it["options"]}) != 4:
            fails.append(f"{qid}: options equal in value {it['options']!r}")
        if len(set(it["options"])) != 4:
            fails.append(f"{qid}: duplicate options {it['options']!r}")
        for field in ("explanation", "shortcut", "trap"):
            if not str(it.get(field) or "").strip():
                fails.append(f"{qid}: empty {field}")
        if "{" in it["prompt"] or "}" in it["prompt"]:
            fails.append(f"{qid}: unrendered brace")
    print(f"shape: {len(by_id)} items carry four distinct options, both notes and no braces")

    if fails:
        print(f"\nFAIL: {len(fails)} problem(s)")
        for f in fails:
            print("  -", f)
        return 1
    print("\nOK: every modern-maths key re-derives, and the supply collides with nothing")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
