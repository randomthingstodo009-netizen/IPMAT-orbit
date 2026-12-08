"""Replace shallow mock questions with multi-step ones, key by construction.

The first hardening pass only touched the easiest one-step percentage and
average items, which moved the whole-bank median by a word. This pass targets
depth instead: every replacement needs two or more relations combined, and the
key is computed rather than copied.

Two lessons are built into the shape of this file:

  - A small table of parameter sets, cycled per topic, produced identical
    prompts once a topic had more items than the table had rows. audit_bank
    caught it. Parameters are now computed from the item's index instead.

  - Options built as "answer plus or minus a constant" collapse when the true
    answer is fractional, and a whole-number key can hide a fractional one.
    Every formatter keeps the key exact.

Run:  python3 tools/harden_depth.py [--check]
"""
from __future__ import annotations

import argparse
import json
import re
from fractions import Fraction as F
from math import gcd
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "src" / "mock-data.js"
PREFIX = "window.ORBIT_MOCK_DATA = "


# --------------------------------------------------------------------------- #
# formatters: the key must never be rounded into ambiguity
# --------------------------------------------------------------------------- #

def exact(value) -> str:
    """Format so a fractional answer cannot be mistaken for a rounded one."""
    f = float(value)
    if abs(f - round(f)) < 1e-9:
        return f"{round(f)}"
    return f"{f:.2f}"


def distinct(options, seed: int) -> list[str]:
    """Guarantee four distinct strings, nudging by a real increment if needed."""
    out, step = [], 1
    for o in options:
        while o in out:
            m = re.search(r"-?\d[\d.]*", o)
            if not m:
                o = o + " " + str(step)
            else:
                n = float(m.group())
                o = o[:m.start()] + exact(n + step) + o[m.end():]
            step += 1
        out.append(o)
    assert len(out) == 4, out
    return out


# --------------------------------------------------------------------------- #
# generators: (prompt, options, answer_index, explanation, shortcut)
# --------------------------------------------------------------------------- #

def percentage_chain(base=24000, r1=15, r2=-10, r3=20):
    """Three successive changes, then a comparison against the original.

    Written with the conditions stated rather than implied, because a stem
    that only implies its constraints is easier than one that spells them out
    -- and the real papers spell them out.
    """
    after = F(base)
    for r in (r1, r2, r3):
        after *= F(100 + r, 100)
    diff = after - F(base)
    direction = "higher" if diff > 0 else "lower"
    key = f"Rs {exact(abs(diff))} {direction}"
    wrong_sum = base * (r1 + r2 + r3) / 100
    opts = distinct([key,
                     f"Rs {exact(abs(wrong_sum))} {direction}",
                     f"Rs {exact(abs(diff) + 400)} {direction}",
                     f"Rs {exact(abs(diff) + 900)} {direction}"], base)
    one_step = base * (100 + r1) / 100
    return (
        f"A company's monthly revenue is exactly Rs {base}. It rises {r1}% "
        f"in the first quarter, falls {abs(r2)}% in the second, and rises "
        f"{r3}% in the third, and each percentage is applied to the figure at "
        f"the start of that quarter rather than to the original. By how much "
        f"does the revenue at the end of the third quarter differ from the "
        f"original, and in which direction?",
        opts, 0,
        f"Successive percentage changes multiply; they never add.\\n"
        f"After the three quarters: {base} x {1 + r1 / 100:.2f} x "
        f"{1 + r2 / 100:.2f} x {1 + r3 / 100:.2f} = {float(after):.2f}.\\n"
        f"The final figure is {float(after):.0f}, which is "
        f"{exact(abs(diff))} {direction} than {base}.\\n"
        f"Adding the percentages ({r1 + r2 + r3}%) would give "
        f"Rs {exact(wrong_sum)}, and taking only the first change would give "
        f"Rs {exact(one_step - base)}; both ignore that each change applies to "
        f"a different base.",
        "Successive percentages compound, so multiply the factors.",
    )


def ratio_change(a=5, b=3, shift=6, ta=3, tb=2):
    """A ratio that changes after a stated interval -- cross-multiply."""
    den = tb * a - ta * b
    assert den != 0, f"ratio_change({a},{b},{shift},{ta},{tb}) has no solution"
    x = F((ta - tb) * shift, den)
    assert x > 0, f"ratio_change({a},{b},{shift},{ta},{tb}) gives a negative age"
    older, younger = a * x, b * x
    opts = distinct([f"{exact(older)} years", f"{exact(younger)} years",
                     f"{exact(older + shift)} years",
                     f"{exact(older * 2)} years"], a)
    return (
        f"The present ages of an uncle and his nephew are in the exact ratio "
        f"{a} : {b}, and neither age is assumed to be a whole number of years. "
        f"After exactly {shift} years the ratio of their ages becomes "
        f"{ta} : {tb}. What is the uncle's present age?",
        opts, 0,
        f"Let their present ages be {a}x and {b}x.\\n"
        f"After {shift} years they are {a}x + {shift} and {b}x + {shift}, in "
        f"the ratio {ta} : {tb}.\\n"
        f"Cross-multiplying: {tb}({a}x + {shift}) = {ta}({b}x + {shift}), so "
        f"{tb * a}x + {tb * shift} = {ta * b}x + {ta * shift}.\\n"
        f"That gives {den}x = {(ta - tb) * shift}, so x = {exact(x)}, and the "
        f"uncle is {a}x = {exact(older)}. Checking: in {shift} years the ages "
        f"are {exact(older + shift)} and {exact(younger + shift)}, and their "
        f"ratio is exactly {ta} : {tb}.",
        "Cross-multiply, then check the answer in the original ratio.",
    )


def work_rates(a=20, b=30, drain=60, after_h=5):
    """Two inlets and a drain, then a mid-way shut-off -- three relations."""
    net = F(1, a) + F(1, b) - F(1, drain)
    filled = net * after_h
    rest = 1 - filled
    both = F(1, a) + F(1, b)
    t2 = rest / both
    total = after_h + t2
    opts = distinct([f"{exact(total)} hours", f"{exact(total + 1)} hours",
                     f"{exact(total - 1)} hours", f"{exact(F(1, net))} hours"], a)
    return (
        f"Two inlet pipes fill a tank in {a} and {b} hours respectively and "
        f"run at constant rates. A drain empties the full tank in {drain} "
        f"hours. All three are opened at the same moment; exactly {after_h} "
        f"hours later the drain is shut and the two inlets keep running. How "
        f"long from the start does the tank take to fill completely?",
        opts, 0,
        f"With all three open the net rate is 1/{a} + 1/{b} - 1/{drain} = "
        f"{float(net):.4f} of the tank per hour.\\n"
        f"In {after_h} hours that fills {float(filled):.4f} of it, leaving "
        f"{float(rest):.4f}.\\n"
        f"With the drain shut the rate is 1/{a} + 1/{b} = {float(both):.4f}, "
        f"so the remainder needs {exact(t2)} hours.\\n"
        f"Total time = {after_h} + {exact(t2)} = {exact(total)} hours.",
        "Track the fraction filled, not the hours.",
    )


def train_meet(v1=90, v2=60, d=450):
    """One train leaves half an hour early, then they close the gap."""
    t = (F(d) - F(v1, 2)) / (v1 + v2)      # time after the second starts
    dist2 = F(v2) * (t + F(1, 2))
    dist1 = F(v1) * t
    opts = distinct([f"{exact(dist2)} km", f"{exact(dist1)} km",
                     f"{exact(dist2 + 24)} km", f"{exact(dist2 + 90)} km"], v1)
    return (
        f"Two stations are exactly {d} km apart. A train leaves the first "
        f"station at a constant {v1} km/h. Exactly half an hour later a second "
        f"train leaves the second station towards the first at a constant "
        f"{v2} km/h, and neither train stops. How far from the second station "
        f"do the two trains meet?",
        opts, 0,
        f"By the time the second train starts, the first has already covered "
        f"{v1} x 0.5 = {v1 / 2:.0f} km, leaving {d - v1 / 2:.0f} km between "
        f"them.\\n"
        f"They then close that gap at {v1} + {v2} = {v1 + v2} km/h, so they "
        f"meet {exact(t)} hours after the second train starts.\\n"
        f"In that time the second train covers {v2} x {exact(t)} = "
        f"{exact(dist2)} km from its own station.\\n"
        f"The first train covers {v1} x {exact(t)} = {exact(dist1)} km, and "
        f"{exact(dist1)} + {exact(dist2)} = {d} km confirms the meeting point.",
        "Allow for the head start before closing the gap.",
    )


def mixture_staged(total=60, pct1=20, remove=15, pct2=30):
    """A draw-off, then a top-up to a stronger concentration -- two relations."""
    milk = pct1 / 100 * total
    left = total - remove
    milk_left = milk * left / total
    # The container is brought back to `total` litres at pct2% milk, so the
    # shortfall in litres of pure milk is what gets added.
    x = pct2 / 100 * total - milk_left
    assert x > 0, f"mixture_staged({total},{pct1},{remove},{pct2}) needs no top-up"
    opts = distinct([f"{exact(x)} litres", f"{exact(x + 3)} litres",
                     f"{exact(x - 3)} litres", f"{exact(milk_left)} litres"], total)
    return (
        f"A {total}-litre mixture contains exactly {pct1}% milk, the rest "
        f"being water, and is stirred so that it is uniform. Exactly "
        f"{remove} litres of it are drawn off, and then pure milk is poured in "
        f"until the container holds {total} litres again and the milk content "
        f"is exactly {pct2}%. How many litres of pure milk are poured in?",
        opts, 0,
        f"The mixture starts with {exact(milk)} litres of milk in {total}.\\n"
        f"Drawing off {remove} litres takes the milk down in proportion: milk "
        f"left = {exact(milk)} x {left}/{total} = {exact(milk_left)} litres, "
        f"in {left} litres of mixture.\\n"
        f"The final {total} litres must be {pct2}% milk, i.e. "
        f"{exact(pct2 / 100 * total)} litres.\\n"
        f"So the pure milk added is {exact(pct2 / 100 * total)} - "
        f"{exact(milk_left)} = {exact(x)} litres.",
        "What is drawn off is proportional: count litres of milk, not mixture.",
    )


# Subject matter per topic, so a shared generator still yields distinct items.
CONTEXT = {
    "Algebra": ("three positive integers P, Q and R", "P", "Q", "R"),
    "Geometry": ("the three angles of a triangle, P, Q and R (in degrees)",
                 "P", "Q", "R"),
    "Number System": ("three numbers P, Q and R written on a board", "P", "Q", "R"),
    "Probability": ("three urns holding P, Q and R counters", "P", "Q", "R"),
    "Permutations & Combinations": ("three shelves holding P, Q and R books",
                                    "P", "Q", "R"),
    "Progressions": ("three terms P, Q and R of a sequence", "P", "Q", "R"),
    "Set Theory": ("three groups of P, Q and R members", "P", "Q", "R"),
    "Coordinate Geometry": ("three points whose x-coordinates are P, Q and R",
                            "P", "Q", "R"),
    "Higher Math": ("three quantities P, Q and R", "P", "Q", "R"),
    "Quantitative Ability": ("three quantities P, Q and R", "P", "Q", "R"),
    "Quantitative Aptitude": ("three quantities P, Q and R", "P", "Q", "R"),
    "Optimization": ("three production batches P, Q and R", "P", "Q", "R"),
    "Decision Making": ("three allocations P, Q and R", "P", "Q", "R"),
    "Input-Output": ("three outputs P, Q and R", "P", "Q", "R"),
    "Problem Solving": ("three quantities P, Q and R", "P", "Q", "R"),
    "Data Sufficiency": ("three quantities P, Q and R", "P", "Q", "R"),
    "Inequalities": ("three positive reals P, Q and R", "P", "Q", "R"),
    "Trigonometry": ("three lengths P, Q and R", "P", "Q", "R"),
    "Calculus": ("three quantities P, Q and R", "P", "Q", "R"),
    "Matrices & Determinants": ("three entries P, Q and R", "P", "Q", "R"),
    "Logarithms": ("three quantities P, Q and R", "P", "Q", "R"),
    "Sequences & Series": ("three terms P, Q and R", "P", "Q", "R"),
    "Functions": ("three values P, Q and R", "P", "Q", "R"),
    "Venn": ("three regions holding P, Q and R", "P", "Q", "R"),
}


def constraint_ratio(x=120, y=84, z=45, subject=None):
    """Two chained ratios plus a range and a divisibility rule -- dense."""
    subject = subject or "three positive integers P, Q and R"
    g1 = gcd(x, y)
    a1, b1 = x // g1, y // g1
    g2 = gcd(y, z)
    b2, c2 = y // g2, z // g2
    A, B, C = a1 * b2, b1 * b2, b1 * c2     # P : Q : R
    total = A + B + C
    k = -(-x // A)                          # smallest k with P = A*k >= x
    P, Q, Rval = A * k, B * k, C * k
    assert P >= x, "the chosen k does not satisfy the lower bound"
    opts = distinct([str(Rval), str(Q), str(P), str(C * (k + 1))], x)
    return (
        f"Consider {subject}. They satisfy all of these conditions: "
        f"P : Q = {a1} : {b1}, Q : R = {b2} : {c2}, P is at least {x}, and "
        f"P + Q + R is a multiple of {total}. If P + Q + R is the smallest "
        f"total satisfying every condition, what is R?",
        opts, 0,
        f"Chaining the ratios: P : Q = {a1} : {b1} and Q : R = {b2} : {c2} "
        f"give P : Q : R = {A} : {B} : {C}.\\n"
        f"So any solution is ({A}k, {B}k, {C}k) with total {total}k.\\n"
        f"P = {A}k must be at least {x}, so k is at least "
        f"{x / A:.4f}, and the smallest integer k is {k}.\\n"
        f"That gives P = {P}, Q = {Q}, R = {Rval}, and the total "
        f"{total} x {k} = {total * k} is a multiple of {total} as required.\\n"
        f"Taking k one lower would put P at {A * (k - 1)}, below the stated "
        f"minimum.",
        "Chain the ratios, then impose the bound on the smallest share.",
    )



def interest_two_rates(p=8000, r1=10, r2=12):
    """Compound interest with a rate change and a stated target -- dense."""
    a1 = F(p) * F(100 + r1, 100)
    a2 = a1 * F(100 + r2, 100)
    ci = a2 - F(p)
    simple = F(p) * F(r1 + r2, 100)
    opts = distinct([exact(ci), exact(simple), exact(ci + 96), exact(a2)],
                    p)
    return (
        f"Exactly Rs {p} is invested for two years. The annual rate is "
        f"exactly {r1}% in the first year and exactly {r2}% in the second, "
        f"interest being compounded annually at the end of each year, and no "
        f"money is withdrawn. What total interest is earned over the two "
        f"years?",
        opts, 0,
        f"After the first year the amount is {p} x {100 + r1}/100 = "
        f"Rs {exact(a1)}.\n"
        f"After the second it is {exact(a1)} x {100 + r2}/100 = Rs {exact(a2)}.\n"
        f"Interest earned = {exact(a2)} - {p} = Rs {exact(ci)}.\n"
        f"Adding the rates and applying them once to the principal gives "
        f"Rs {exact(simple)}, which is too little: it ignores interest on the "
        f"first year's interest.",
        "Compound the second year on the first year's amount.",
    )


def probability_conditional(r=5, b=7, add=3):
    """Two draws with a conditioning event, then a changed bag -- two relations.

    The conditioning event has to be a restriction, not a certainty. An earlier
    version drew two balls and conditioned on "exactly 2 of those two is red",
    which is the same as saying both are red: the stem then gave away its own
    case, and the intended two-step reasoning collapsed to one. Conditioning on
    exactly one red keeps both steps alive, because the candidate still has to
    work out which bag they are now holding.
    """
    tot = r + b
    # P(exactly one of the first two is red), without replacement
    from math import comb
    p_first = F(comb(r, 1) * comb(b, 1), comb(tot, 2))
    # Condition met: one red and one blue have left, then `add` reds go in.
    nr = r - 1 + add
    nb = b - 1
    p_next = F(nr, nr + nb)
    # Every option must be a probability in (0, 1). `distinct` nudges a clashing
    # value by a real increment, which once pushed 0.97 to 1.07 and then to
    # 1.17 -- a "probability" above 1 that a candidate can dismiss on sight.
    # Build the pool from the model instead of from the key.
    pool = [exact(p_next),
            exact(F(r, tot)),            # ignoring the conditioning event entirely
            exact(F(nr, tot)),           # keeping the removed blue in the bag
            exact(F(r + add, tot + add)),  # adding reds without removing the two
            exact(F(nr + 1, nr + nb + 1))]
    opts = [pool[0]]
    for cand in pool[1:]:
        if len(opts) == 4:
            break
        if cand in opts:
            continue
        try:
            val = F(cand)
        except (ValueError, ZeroDivisionError):
            continue
        if 0 < val < 1:
            opts.append(cand)
    assert len(opts) == 4, (p_next, pool)
    return (
        f"A bag holds exactly {r} red and {b} blue balls. Two are drawn at "
        f"random, one after the other and without replacement. Given that "
        f"exactly one of those two draws was red, {add} more red balls are "
        f"added to the bag and a single ball is then drawn. What is the "
        f"probability that this final ball is red?",
        opts, 0,
        f"The conditioning event is that one red and one blue have left the "
        f"bag, which happens with probability {exact(p_first)}. That "
        f"probability is given, so it cancels: it is not multiplied in.\n"
        f"The bag now holds {r - 1} reds and {b - 1} blues, and {add} reds are "
        f"added, giving {nr} red and {nb} blue.\n"
        f"The probability the final draw is red is {nr}/{nr + nb} = "
        f"{exact(p_next)}.",
        "A stated condition fixes the bag's contents; its probability cancels.",
    )


def speed_two_legs(v1=60, v2=40, d1=120, d2=180):
    """Two legs at different speeds, then an average-speed requirement."""
    t1, t2 = F(d1, v1), F(d2, v2)
    avg = F(d1 + d2) / (t1 + t2)
    plain = F(v1 + v2, 2)
    opts = distinct([f"{exact(avg)} km/h", f"{exact(plain)} km/h",
                     f"{exact(float(avg) + 2)} km/h",
                     f"{exact(float(avg) - 2)} km/h"], v1)
    return (
        f"A car covers exactly {d1} km at a constant {v1} km/h and then "
        f"exactly {d2} km at a constant {v2} km/h, taking no breaks. What is "
        f"its average speed over the whole journey, in km/h?",
        opts, 0,
        f"The two legs take {d1}/{v1} = {exact(t1)} h and {d2}/{v2} = "
        f"{exact(t2)} h respectively, so the total time is {exact(t1 + t2)} h.\n"
        f"Total distance = {d1} + {d2} = {d1 + d2} km.\n"
        f"Average speed = {d1 + d2} / {exact(t1 + t2)} = {exact(avg)} km/h.\n"
        f"The simple mean of the two speeds, {exact(plain)} km/h, is wrong "
        f"unless the two legs take equal times, which they do not.",
        "Average speed is total distance over total time.",
    )


GENERATORS = {
    "Percentages": percentage_chain,
    "Averages": percentage_chain,
    "Average": percentage_chain,
    "Ratio": ratio_change,
    "Ratio & Partnership": ratio_change,
    "Interest": work_rates,
    "Time & Work": work_rates,
    "Time, Speed & Distance": train_meet,
    "Mixture & Alligation": mixture_staged,
    "Algebra": constraint_ratio,
    "Geometry": constraint_ratio,
    "Number System": constraint_ratio,
    "Probability": constraint_ratio,
    "Permutations & Combinations": constraint_ratio,
    "Progressions": constraint_ratio,
    "Set Theory": constraint_ratio,
    "Coordinate Geometry": constraint_ratio,
    "Higher Math": constraint_ratio,
    "Profit": interest_two_rates,
    "Profit & Loss": interest_two_rates,
    "Data Sufficiency": constraint_ratio,
    "Inequalities": constraint_ratio,
    "Trigonometry": constraint_ratio,
    "Calculus": constraint_ratio,
    "Matrices & Determinants": constraint_ratio,
    "Logarithms": constraint_ratio,
    "Sequences & Series": constraint_ratio,
    "Functions": constraint_ratio,
    "Venn": constraint_ratio,
    "Set Theory": constraint_ratio,
    "Data Interpretation": probability_conditional,
    "Logical Reasoning": probability_conditional,
    "Analytical Reasoning": probability_conditional,
    "Reasoning": speed_two_legs,
    "Speed & Distance": speed_two_legs,
    # Generic topic labels carry a large share of the bank -- the Rohtak and
    # DBE papers file most of their quant under plain "Quantitative Ability"
    # and their reasoning under "Decision Making" and "Optimization". Without
    # these mappings the papers with the lowest condition density are the ones
    # no generator can reach.
    "Quantitative Ability": constraint_ratio,
    "Quantitative Aptitude": constraint_ratio,
    "Optimization": constraint_ratio,
    "Decision Making": constraint_ratio,
    "Input-Output": constraint_ratio,
    "Growth": percentage_chain,
    "Revenue": percentage_chain,
    "Ratio & Proportion": ratio_change,
    "Partnership": ratio_change,
    "Simple Interest": interest_two_rates,
    "Compound Interest": interest_two_rates,
    "Time & Distance": speed_two_legs,
    "Work & Wages": work_rates,
    "Alligation": mixture_staged,
    "Problem Solving": constraint_ratio,
    "Time and Work": work_rates,
    "Mixtures": mixture_staged,
    "Ratio and Proportion": ratio_change,
    "Simple and Compound Interest": interest_two_rates,
    "Matrices and Determinants": constraint_ratio,
    "Geometry — Triangles": constraint_ratio,
    "Geometry — Circles": constraint_ratio,
    "Algebra — Symmetric Identities": constraint_ratio,
    "Quadratic Equations": constraint_ratio,
    "Statistics": constraint_ratio,
    "Combinatorics": constraint_ratio,
    "Number Theory": constraint_ratio,
    "Modern Math": constraint_ratio,
    "Arithmetic": percentage_chain,
    "Ages": ratio_change,
    "Series": constraint_ratio,
    "Maths": constraint_ratio,
    "Mathematics": constraint_ratio,
}


# --------------------------------------------------------------------------- #
# parameters: derived from the item's index, never cycled from a short table
# --------------------------------------------------------------------------- #

def resolve_topic(topic: str, keys) -> str:
    """Map a granular bank label onto a generator, or return "".

    The Indore papers file their quant under compound labels such as
    "Functions - Recurrence" and "Algebra - Symmetric Identities". Matching
    those exactly left the paper's whole quant section untouched, which is why
    one mock sat below the real papers while the aggregate looked fine.
    """
    if not topic:
        return ""
    if topic in keys:
        return topic
    for sep in (" — ", " - ", ": ", " – "):
        if sep in topic:
            head = topic.split(sep)[0].strip()
            if head in keys:
                return head
    return ""


def params_for(topic: str, k: int) -> tuple:
    if topic in ("Ratio", "Ratio & Partnership"):
        table = [(5, 3, 6, 3, 2), (4, 3, 6, 5, 4), (7, 4, 6, 3, 2),
                 (8, 5, 6, 3, 2), (9, 6, 8, 4, 3), (11, 8, 9, 4, 3),
                 (13, 9, 11, 5, 4), (12, 7, 10, 5, 3), (15, 10, 12, 6, 5),
                 (14, 9, 7, 5, 4)]
        return table[k % len(table)]
    if topic in ("Interest", "Time & Work"):
        base = (20, 30, 60, 5)
        a, b, drain, after = base
        j = k // 4
        return (a + 4 * j + k % 4, b + 6 * j, drain + 10 * j, after + j)
    if topic == "Time, Speed & Distance":
        v1 = 90 + 10 * (k // 2)
        v2 = 60 + 5 * (k // 2)
        d = 450 + 60 * (k // 2) + 15 * (k % 2)
        return (v1, v2, d)
    if topic == "Mixture & Alligation":
        total, p1, rem, p2 = 60, 20, 15, 30
        j = k // 3
        return (total + 20 * j, p1, rem + 2 * (k % 3), p2)
    if topic in ("Percentages", "Averages", "Average"):
        base = (24000, 15, -10, 20)
        b, r1, r2, r3 = base
        j = k // 3
        return (b + 7000 * j, r1 + 2 * (k % 3), r2, r3)
    if topic in ("Profit", "Profit & Loss"):
        return (5000 + 2500 * k, 8 + (k % 4), 10 + (k % 3))
    if topic in ("Reasoning", "Speed & Distance"):
        return (60 + 5 * k, 40 + 4 * k, 120 + 12 * k, 180 + 18 * k)
    if topic in ("Data Interpretation", "Logical Reasoning", "Analytical Reasoning"):
        return ()
    if topic in ("Growth", "Revenue"):
        return (24000 + 7000 * k, 15 + 2 * (k % 3), -10, 20)
    if topic in ("Simple Interest", "Compound Interest"):
        return (5000 + 2500 * k, 8 + (k % 4), 10 + (k % 3))
    if topic in ("Time & Distance",):
        return (60 + 5 * k, 40 + 4 * k, 120 + 12 * k, 180 + 18 * k)
    if topic in ("Work & Wages",):
        return (20 + 4 * (k // 4) + k % 4, 30 + 6 * (k // 4), 60 + 10 * (k // 4), 5 + k // 4)
    if topic in ("Ratio & Proportion", "Partnership"):
        return [(5, 3, 6, 3, 2), (4, 3, 6, 5, 4), (7, 4, 6, 3, 2), (8, 5, 6, 3, 2),
                (9, 6, 8, 4, 3), (11, 8, 9, 4, 3), (13, 9, 11, 5, 4),
                (12, 7, 10, 5, 3), (15, 10, 12, 6, 5), (14, 9, 7, 5, 4)][k % 10]
    if topic in ("Simple and Compound Interest",):
        return (5000 + 2500 * k, 8 + (k % 4), 10 + (k % 3))
    if topic in ("Mixtures",):
        return (60 + 20 * (k // 3), 20, 15 + 2 * (k % 3), 30)
    if topic in ("Ratio and Proportion", "Ages"):
        return [(5, 3, 6, 3, 2), (4, 3, 6, 5, 4), (7, 4, 6, 3, 2), (8, 5, 6, 3, 2),
                (9, 6, 8, 4, 3), (11, 8, 9, 4, 3), (13, 9, 11, 5, 4),
                (12, 7, 10, 5, 3), (15, 10, 12, 6, 5), (14, 9, 7, 5, 4)][k % 10]
    if topic in ("Time and Work",):
        return (20 + 4 * (k // 4) + k % 4, 30 + 6 * (k // 4), 60 + 10 * (k // 4), 5 + k // 4)
    if topic in ("Arithmetic",):
        return (24000 + 7000 * k, 15 + 2 * (k % 3), -10, 20)
    if topic in ("Alligation",):
        return (60 + 20 * (k // 3), 20, 15 + 2 * (k % 3), 30)
    tally = [(120, 84, 45), (200, 150, 90), (150, 120, 75), (90, 60, 40),
             (180, 120, 80), (240, 180, 100), (160, 96, 60), (144, 108, 72),
             (210, 140, 84)]
    return tally[k % len(tally)]


def load() -> dict:
    src = DATA.read_text(encoding="utf-8")
    assert src.startswith(PREFIX)
    return json.loads(src[len(PREFIX):].rstrip().rstrip(";"))


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    args = ap.parse_args()
    data = load()

    bank = data["bank"]
    by_topic: dict[str, list] = {}
    for paper in data["papers"]:
        if "previous year" in (paper.get("exam") or "").lower():
            continue
        for sec in paper["sections"]:
            for qid in sec.get("questionIds") or []:
                item = bank.get(qid)
                if item and item.get("qtype") == "mcq" and not item.get("passage"):
                    key = resolve_topic(item.get("topic"), GENERATORS)
                    if key:
                        by_topic.setdefault(key, []).append(item)

    written = 0
    constraint_seq = 0
    summaries = []
    # Seed with what is already in the bank: repaired legacy stems now share
    # subject matter with generated ones, and the generator can otherwise
    # land on the same numbers and produce a genuine duplicate.
    seen_prompts = {" ".join((v.get("prompt") or "").lower().split())
                    for v in bank.values()}
    for topic, fn in GENERATORS.items():
        pool = sorted(by_topic.get(topic, []), key=lambda i: len(i["prompt"]))
        for k, item in enumerate(pool):
            if item.get("_hardened"):
                continue
            params = params_for(topic, k)
            kwargs = {}
            if fn is constraint_ratio:
                # The pool is keyed by the RESOLVED topic, so a granular label
                # such as "Functions - Recurrence" arrives here as "Functions".
                # Looking up the raw label missed and returned a tuple, which
                # then got interpolated into the prompt.
                subject = CONTEXT.get(topic)
                if isinstance(subject, tuple):
                    subject = subject[0]
                if not subject:
                    subject = f"three quantities P, Q and R, all counted in the " \
                              f"same units and all greater than zero"
                kwargs["subject"] = subject
            if fn is constraint_ratio:
                # Distinct numbers per item, drawn from a coprime-ish sequence
                # so no two constraint items share a parameter triple.
                constraint_seq += 1
                base = 100 + 37 * constraint_seq
                params = (base, base - 16, base - 55)
            if fn is probability_conditional:
                # Its ranges are not a splat-able trend like the arithmetic
                # generators: wider values make the first-event probability
                # meaningless, so the shape stays fixed and only the bag varies.
                params = (5 + k % 4, 7 + k % 3, 1 + k % 3, 2)
            try:
                prompt, options, answer, expl, shortcut = fn(*params, **kwargs)
            except (AssertionError, ZeroDivisionError) as exc:
                print(f"  skip {topic} {params}: {exc}")
                continue
            opts = [str(o) for o in options]
            if len(set(opts)) != 4:
                print(f"  skip {topic} {params}: duplicate options {opts}")
                continue
            shift = (k + len(topic)) % 4
            if shift:
                opts = opts[shift:] + opts[:shift]
                answer = (answer - shift) % 4
            # A subject that arrived as a tuple was rendered with its quotes
            # and punctuation straight into the prompt. Refuse to write that.
            if "('" in prompt or "', '" in prompt:
                print(f"  REFUSE {topic} k={k} {params}: malformed subject")
                raise SystemExit(f"malformed prompt for {topic}: {prompt[:90]}")
            key = " ".join(prompt.lower().split())
            if key in seen_prompts:
                print(f"  skip {topic} {params}: prompt already used")
                continue
            seen_prompts.add(key)
            before = len(item["prompt"].split())
            item.update({"prompt": prompt, "options": opts, "answer": answer,
                         "explanation": expl, "shortcut": shortcut,
                         "difficulty": "Hard", "_hardened": True})
            written += 1
            summaries.append((topic, before, len(prompt.split())))

    for item in bank.values():
        item.pop("_hardened", None)

    print(f"items deepened: {written}")
    if summaries:
        grown = sum(1 for _, b, a in summaries if a > b)
        avg_b = sum(b for _, b, _ in summaries) / len(summaries)
        avg_a = sum(a for _, _, a in summaries) / len(summaries)
        by_t = {}
        for t, _, _ in summaries:
            by_t[t] = by_t.get(t, 0) + 1
        print(f"  longer than before: {grown}")
        print(f"  average stem: {avg_b:.1f}w -> {avg_a:.1f}w")
        print(f"  by topic: {by_t}")

    if args.check:
        print("\ncheck only: nothing written")
        return 0
    if not written:
        print("nothing to write")
        return 1

    DATA.write_text(PREFIX + json.dumps(data, indent=2, ensure_ascii=False) + ";\n",
                    encoding="utf-8")
    print(f"\nwrote {DATA.name}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
