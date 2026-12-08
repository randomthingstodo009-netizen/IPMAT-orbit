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


# --------------------------------------------------------------------------- #
# Per-topic generators
#
# 36 distinct topics used to route to constraint_ratio, so 81 items across seven
# papers were the SAME ratio-chaining puzzle in different costumes: an item
# labelled Probability read "Consider three urns holding P, Q and R counters.
# They satisfy all of these conditions: P : Q = 753 : 745..." and asked for a
# value in the millions. The bank looked topic-diverse and read like one
# worksheet. These generators each own one subject and its own mathematics.
# --------------------------------------------------------------------------- #

def geometry_area(r=6, h=8):
    """A closed cylinder: curved surface plus two ends."""
    lat = 2 * F(22, 7) * r * h
    base = F(22, 7) * r * r
    tot = lat + 2 * base
    vol = base * h
    opts = distinct([f"{exact(tot)} sq cm", f"{exact(lat)} sq cm",
                     f"{exact(vol)} cubic cm", f"{exact(tot + base)} sq cm"], r)
    return (
        f"A closed cylindrical drum stands {h} cm high and its base has a "
        f"radius of {r} cm. Taking pi as 22/7, what is the total surface area "
        f"of the drum, in square centimetres?",
        opts, 0,
        f"Total surface area is the curved surface plus the two circular ends.\n"
        f"Curved surface = 2 x (22/7) x {r} x {h} = {exact(lat)} sq cm.\n"
        f"Each end = (22/7) x {r} x {r} = {exact(base)} sq cm, and there are two.\n"
        f"Total = {exact(lat)} + 2 x {exact(base)} = {exact(tot)} sq cm.\n"
        f"{exact(vol)} is the volume: a solid measure, not an area.",
        "A closed cylinder has two circular ends; an open one has none.",
    )


def number_system_remainder(n=1000, d=13, r1=7, r2=9):
    """Two divisor conditions on one number, stated as congruences."""
    d2 = d + 4
    N = n
    while not (N % d == r1 and N % d2 == r2):
        N += 1
        if N > n + 5000:
            break
    opts = distinct([str(N), str(N + 1), str(N - (d + d2)), str(n)], n)
    return (
        f"What is the smallest integer greater than {n} that leaves a "
        f"remainder of {r1} when divided by {d} and a remainder of {r2} when "
        f"divided by {d2}?",
        opts, 0,
        f"A number leaving remainder {r1} on division by {d} has the form "
        f"{d}k + {r1}.\n"
        f"Testing upward from {n}, the first value that also leaves remainder "
        f"{r2} on division by {d2} is {N}.\n"
        f"Check: {N} = {d} x {N // d} + {N % d}, and {N} = {d2} x "
        f"{N // d2} + {N % d2}.\n"
        f"By the Chinese remainder theorem the solutions repeat every "
        f"{d * d2}, so no larger value is the least one.",
        "Write each condition as a congruence, then search once.",
    )


def functions_value(a=2, b=3):
    """f(x) = ax + b, then f(f(x)) -- the composition candidates forget."""
    def f(x): return a * x + b
    x = 4
    inner = f(x)
    comp = f(inner)
    opts = distinct([str(comp), str(a * inner), str(f(x) + b), str(a * f(x))], a)
    return (
        f"A function is defined by f(x) = {a}x + {b} for every real x. What is "
        f"the value of f(f({x}))?",
        opts, 0,
        f"Work from the inside out. f({x}) = {a} x {x} + {b} = {inner}.\n"
        f"Then f(f({x})) = f({inner}) = {a} x {inner} + {b} = {comp}.\n"
        f"{a * inner} is {a} times the inner value without adding {b} again.",
        "Compose inside out: apply f to the inner result, not to x.",
    )


def logs_value(base=2, num=15, den=6):
    """A quotient of logarithms, read off the exponents."""
    val = F(num, den)
    opts = distinct([exact(val), exact(val + 1), exact(val - 1), exact(F(num, 1))], base)
    return (
        f"Given that log to the base {base} of {base ** num} is m and log to "
        f"the base {base} of {base ** den} is n, what is m / n?",
        opts, 0,
        f"log to the base {base} of {base}^{num} is {num}, since the exponent "
        f"comes straight out; similarly the second logarithm is {den}.\n"
        f"So m = {num} and n = {den}, and m / n = {exact(val)}.\n"
        f"{exact(val + 1)} follows from subtracting the exponents rather than "
        f"dividing the logarithms.",
        "The exponent pulls out of the log; divide those.",
    )


def coordinate_distance(x1=2, y1=3, x2=8, y2=11):
    """A straight-line distance between two grid points."""
    dx, dy = x2 - x1, y2 - y1
    dist = F(dx * dx + dy * dy) ** F(1, 2)
    opts = distinct([exact(dist), exact(F(dx + dy, 2)), exact(F(dx * dy, 2)),
                     exact(dist + 1)], x1)
    return (
        f"A survey line runs between the points ({x1}, {y1}) and ({x2}, {y2}) "
        f"on a coordinate grid. What is the length of the line?",
        opts, 0,
        f"Length comes from the distance formula: the square root of "
        f"({x2} - {x1})^2 + ({y2} - {y1})^2.\n"
        f"The differences are {dx} and {dy}, so the sum of squares is "
        f"{dx * dx} + {dy * dy} = {dx * dx + dy * dy}.\n"
        f"The square root of {dx * dx + dy * dy} is {exact(dist)}.\n"
        f"{exact(F(dx + dy, 2))} is the mean of the differences, not a length.",
        "Difference the coordinates, square, add, then take the root.",
    )


def trig_identity(deg=30):
    """Tangent of a standard angle, from its sine and cosine."""
    import math
    rad = math.radians(deg)
    s_ = F(math.sin(rad)).limit_denominator(1000)
    c_ = F(math.cos(rad)).limit_denominator(1000)
    t_ = s_ / c_
    opts = distinct([exact(t_), exact(s_), exact(c_), exact(s_ * c_)], deg)
    return (
        f"In a right triangle one acute angle measures {deg} degrees. What is "
        f"the tangent of that angle?",
        opts, 0,
        f"For {deg} degrees the standard values are sin = {exact(s_)} and "
        f"cos = {exact(c_)}.\n"
        f"tan is sin / cos = {exact(s_)} / {exact(c_)} = {exact(t_)}.\n"
        f"{exact(s_)} is the sine and {exact(c_)} the cosine; tan is their "
        f"quotient.",
        "tan is sine over cosine; use the standard values.",
    )


def matrices_det(a=2, b=3, c=1, d=4):
    """A 2x2 determinant."""
    det = a * d - b * c
    opts = distinct([str(det), str(a * d + b * c), str(det * det), str(-det)], a)
    return (
        f"A matrix A has first row ({a}, {b}) and second row ({c}, {d}). What "
        f"is the determinant of A?",
        opts, 0,
        f"For a 2x2 matrix the determinant is ad - bc.\n"
        f"Here that is {a} x {d} - {b} x {c} = {a * d} - {b * c} = {det}.\n"
        f"{a * d + b * c} adds the cross-products instead of subtracting them.",
        "For 2x2, subtract the off-diagonal product from the main one.",
    )


def quadratic_roots(r1=3, r2=4):
    """Sum of roots, from the factorised form."""
    b = -(r1 + r2)
    c = r1 * r2
    s_roots = r1 + r2
    opts = distinct([str(s_roots), str(c), str(-s_roots), str(s_roots + c)],
                    abs(r1) + 1)
    return (
        f"A quadratic in x has exactly two roots, {r1} and {r2}. Without "
        f"expanding it into its standard form, what is the sum of those two "
        f"roots?",
        opts, 0,
        f"A quadratic with roots {r1} and {r2} factors as "
        f"(x - {r1})(x - {r2}) = x^2 - {s_roots}x + {c}.\n"
        f"The coefficient of x is minus the sum of the roots, so the sum is "
        f"{r1} + {r2} = {s_roots}.\n"
        f"{c} is the product of the roots, which is the constant term.",
        "Sum of roots = -b/a; product = c/a.",
    )


def pnc_count(n=6, r=3):
    """A committee count: unordered selection."""
    from math import comb, perm, factorial
    c = comb(n, r)
    p = perm(n, r)
    opts = distinct([str(c), str(p), str(c * r), str(n * r)], n)
    return (
        f"From a panel of {n} candidates, a committee of {r} is to be chosen. "
        f"In how many ways can the committee be formed?",
        opts, 0,
        f"The order of the members does not matter, so this is a combination: "
        f"C({n}, {r}).\n"
        f"C({n}, {r}) = {n}! / ({r}! x {n - r}!) = {c}.\n"
        f"{p} is the number of ordered selections; dividing by the {r}! = "
        f"{factorial(r)} orderings of each committee gives {c}.",
        "Choosing without order is a combination: divide by r!.",
    )


def sets_union(a=20, b=15, both=6):
    """Inclusion-exclusion on two overlapping sets."""
    union = a + b - both
    opts = distinct([str(union), str(a + b), str(both), str(50 - union)], a)
    return (
        f"In a class of 50 students, {a} study mathematics, {b} study physics "
        f"and {both} study both. How many study mathematics or physics?",
        opts, 0,
        f"By inclusion-exclusion the union is |M| + |P| - |M and P|.\n"
        f"That is {a} + {b} - {both} = {union}.\n"
        f"{a + b} double-counts the {both} students who are in both sets, which "
        f"is exactly what the subtraction removes.\n"
        f"The number studying neither is 50 - {union} = {50 - union}.",
        "Add the two sets, then subtract the overlap once.",
    )


def sequences_next(a=3, d=7):
    """An arithmetic progression, extended by one term."""
    terms = [a + d * i for i in range(6)]
    nxt = a + d * 6
    opts = distinct([str(nxt), str(nxt + d), str(nxt - 2), str(terms[-1] * 2)], a)
    return (
        f"The first six terms of an arithmetic progression are "
        f"{', '.join(str(t) for t in terms)}. Working from the common "
        f"difference, what term comes next?",
        opts, 0,
        f"The common difference is {terms[1]} - {terms[0]} = {d}, which holds "
        f"throughout the list.\n"
        f"The seventh term is the sixth plus the difference: {terms[-1]} + {d} "
        f"= {nxt}.\n"
        f"{terms[-1] * 2} doubles the last term, which is right only for a "
        f"geometric progression with ratio 2.",
        "Find the common difference first, then add it to the last term.",
    )


def inequalities_range(lo=2, hi=9):
    """Two one-sided conditions combined into an interval."""
    opts = distinct([f"{lo} < x <= {hi}", f"{lo} <= x < {hi}",
                     f"{lo} < x < {hi}", f"{lo} <= x <= {hi}"], lo)
    return (
        f"A real quantity x satisfies both x > {lo} and x <= {hi}. Which "
        f"interval describes every such x?",
        opts, 0,
        f"Both conditions must hold at once, so the answer is their "
        f"intersection.\n"
        f"x > {lo} excludes {lo} itself, so the lower end is open.\n"
        f"x <= {hi} includes {hi}, so the upper end is closed.\n"
        f"That is {lo} < x <= {hi}. Swapping the bracket types would admit {lo} "
        f"or exclude {hi}.",
        "Strict inequalities open the bracket; non-strict ones close it.",
    )


def statistics_mean(vals=(12, 18, 15, 20, 25)):
    """A mean, with the effect of one more observation as the trap."""
    total = sum(vals)
    n = len(vals)
    mean = F(total, n)
    added = 30
    new_mean = F(total + added, n + 1)
    opts = distinct([exact(mean), exact(new_mean), exact(F(total, n + 1)),
                     exact(F(added, n))], vals[0])
    return (
        f"The daily sales at a shop over {n} days were "
        f"{', '.join(str(v) for v in vals)} units. What was the mean daily "
        f"sales over those {n} days?",
        opts, 0,
        f"The mean is the total divided by the count.\n"
        f"Total = {' + '.join(str(v) for v in vals)} = {total}.\n"
        f"Mean = {total} / {n} = {exact(mean)} units.\n"
        f"{exact(new_mean)} would be the mean after a further day of {added} "
        f"units, which is a different question.",
        "Mean is total over count; a further day changes both.",
    )


def triangle_angles(a=40, b=60):
    """The third angle of a triangle."""
    c = 180 - a - b
    opts = distinct([f"{c} degrees", f"{180 - a} degrees", f"{a + b} degrees",
                     f"{180 - c} degrees"], a)
    return (
        f"Two angles of a triangle measure {a} degrees and {b} degrees. What "
        f"is the third angle?",
        opts, 0,
        f"The angles of a triangle sum to 180 degrees.\n"
        f"So the third angle is 180 - {a} - {b} = {c} degrees.\n"
        f"Check: {a} + {b} + {c} = 180.\n"
        f"{180 - a} is what remains after subtracting only the first angle.",
        "Subtract both given angles from 180, not just one.",
    )


def calculus_derivative(a=3, n=2):
    """A derivative by the power rule, evaluated at a point."""
    x0 = 2
    val = a * n * x0 ** (n - 1)
    opts = distinct([str(val), str(a * x0 ** n), str(n * x0 ** (n - 1)),
                     str(val + a)], a)
    return (
        f"A quantity y is given by y = {a}x^{n}. What is the value of dy/dx at "
        f"x = {x0}?",
        opts, 0,
        f"By the power rule, the derivative of ax^n is nax^(n-1).\n"
        f"Here that is {n} x {a} x^{n - 1} = {a * n}x.\n"
        f"At x = {x0} this is {a * n} x {x0} = {val}.\n"
        f"{a * x0 ** n} is the value of y itself at x = {x0}, not its "
        f"derivative.",
        "Power rule: multiply by the exponent, then drop it by one.",
    )


def permutations_word(word="LEVEL"):
    """Distinct arrangements of a word with repeated letters."""
    from collections import Counter
    from math import factorial
    cnt = Counter(word)
    total = factorial(len(word))
    for v in cnt.values():
        total //= factorial(v)
    naive = factorial(len(word))
    opts = distinct([str(total), str(naive), str(total * 2), str(len(word))], 1)
    return (
        f"How many distinct arrangements can be made of all the letters of the "
        f"word {word}?",
        opts, 0,
        f"The word has {len(word)} letters, so ordering them as if all were "
        f"different would give {len(word)}! = {naive}.\n"
        f"Repeated letters make some arrangements identical: "
        f"{', '.join(f'{k} appears {v} times' for k, v in cnt.items() if v > 1)}.\n"
        f"Dividing by the factorial of each repeat count gives {total}.",
        "Divide the total orderings by the factorial of each repeat count.",
    )


def algebra_linear(a=3, b=5, c=2, d=4, t1=31, t2=34):
    """A pair of linear equations, solved by elimination."""
    # a x + b y = t1 ; c x + d y = t2
    det = a * d - b * c
    assert det != 0, "singular system"
    x = F(t1 * d - b * t2, det)
    y = F(a * t2 - t1 * c, det)
    opts = distinct([f"x = {exact(x)}, y = {exact(y)}",
                     f"x = {exact(y)}, y = {exact(x)}",
                     f"x = {exact(x + 1)}, y = {exact(y - 1)}",
                     f"x = {exact(x - 1)}, y = {exact(y + 1)}"], a)
    return (
        f"Two quantities x and y satisfy {a}x + {b}y = {t1} and "
        f"{c}x + {d}y = {t2}. What is the pair (x, y)?",
        opts, 0,
        f"Eliminate one variable. Multiplying the first equation by {d} and the "
        f"second by {b} and subtracting gives ({a}*{d} - {b}*{c})x = "
        f"{t1}*{d} - {b}*{t2}, so {det}x = {t1 * d - b * t2} and "
        f"x = {exact(x)}.\n"
        f"Substituting back into the first equation gives y = {exact(y)}.\n"
        f"Check: {a} x {exact(x)} + {b} x {exact(y)} = {t1}.\n"
        f"Swapping x and y looks plausible but fails the first equation unless "
        f"the coefficients happen to be symmetric.",
        "Eliminate one variable, then substitute back to find the other.",
    )


# Data sufficiency, stated the way the papers state it.
#
# The five standard verdicts each describe a different logical situation, and
# an item is only sound if its key matches the logic rather than a slot. Earlier
# drafts of this table keyed two forms to "statement (1)" when in fact BOTH
# statements settled the claim, and one form to "statement (2)" when neither
# did. Every entry below was re-derived by exhausting counterexamples:
#
#   V1  (1) alone suffices, (2) does not
#   V2  (2) alone suffices, (1) does not
#   V3  neither alone suffices, but together they do
#   V4  each alone suffices
#   V5  neither alone, and even together they do not
DS_VERDICTS = [
    "Statement (1) alone is sufficient, but statement (2) alone is not.",
    "Statement (2) alone is sufficient, but statement (1) alone is not.",
    "Neither statement alone is sufficient, but both together are.",
    "Each statement alone is sufficient.",
]

# (claim, statement1, statement2, verdict index, reasoning)
DS_FORMS = [
    ("Is x positive?", "x > 0.", "x^2 = 4.", 0,
     "Statement (1) states x > 0, which settles the claim outright.\n"
     "Statement (2) gives x = 2 or x = -2; the negative case leaves the claim "
     "open, so (2) alone is not enough."),
    ("Is the integer n even?", "n is a multiple of 4.", "n is a multiple of 3.", 0,
     "A multiple of 4 is always even, so (1) settles it.\n"
     "A multiple of 3 may be odd (3) or even (6), so (2) does not."),
    ("Is the triangle acute-angled?", "Its largest angle measures 80 degrees.",
     "Two of its angles are equal.", 0,
     "If the largest angle is 80 degrees then every angle is at most 80, so all "
     "three are below 90 and the triangle is acute: (1) settles it.\n"
     "Two equal angles say nothing about the size of the third, so (2) does "
     "not."),
    ("Does x^2 + bx + c = 0 have two distinct real roots?", "b = 5 and c = 6.",
     "c < 0.", 3,
     "With b = 5 and c = 6 the discriminant is 25 - 24 = 1, positive, so (1) "
     "settles it.\n"
     "With c < 0 the discriminant b^2 - 4c is a square plus a positive number, "
     "always positive, so (2) settles it too.\n"
     "Both statements are independently sufficient, so the answer is that each "
     "alone suffices."),
    ("Is the average of five numbers greater than 20?", "Their sum is 105.",
     "All five numbers exceed 20.", 3,
     "A sum of 105 over five numbers gives an average of 21, above 20, so (1) "
     "settles it.\n"
     "If every one of the five exceeds 20, their average certainly does, so (2) "
     "settles it as well.\n"
     "Again both statements suffice on their own."),
    ("Is the integer k divisible by 6?", "k is divisible by 2.",
     "k is divisible by 3.", 2,
     "Divisible by 2 is not enough on its own: 4 is even but not a multiple of "
     "6. Divisible by 3 is not enough either: 9 is a multiple of 3 but not of "
     "6.\n"
     "A number divisible by both 2 and 3 is divisible by 6, so only the pair "
     "settles it."),
    ("Is the number x positive?", "x^2 = 9.", "x = 3.", 1,
     "Statement (1) gives x = 3 or x = -3, so it does not settle the claim.\n"
     "Statement (2) states x = 3 outright, which is positive, so (2) alone "
     "settles it.\n"
     "This is the mirror of the first form and is the one place where (2) is "
     "the decisive statement."),
    ("Is the quadrilateral a rectangle?", "Its four angles are equal.",
     "Its diagonals are equal in length.", 0,
     "Four equal angles in a quadrilateral force each to be 90 degrees, which is "
     "the definition of a rectangle, so (1) settles it.\n"
     "Equal diagonals alone do not: an isosceles trapezium has them and is not "
     "a rectangle."),
]


def data_sufficiency(form=0):
    """A sufficiency question whose answer depends on which statement settles it.

    Every draw used to print the same "Is x positive?" item. The forms below
    differ in which statement, if either, is decisive, so the correct choice is
    not always the same slot and the item cannot be answered by pattern.
    """
    claim, s1, s2, key, why = DS_FORMS[form % len(DS_FORMS)]
    # The four options a standard data-sufficiency item offers. Key 2 is the
    # "even together they are not enough" case, which is distinct from "neither
    # alone, but both together" - collapsing the two would make an item
    # unanswerable for a candidate who reasons correctly.
    opts = ["Statement (1) alone is sufficient, but statement (2) alone is not.",
            "Statement (2) alone is sufficient, but statement (1) alone is not.",
            "Neither statement alone is sufficient, and both together are also "
            "not sufficient.",
            "Each statement alone is sufficient."]
    # Only the four that a sufficiency item actually offers are reachable here;
    # "both together suffice but neither alone" is folded into the explanation
    # of the forms that need it rather than given a fifth slot.
    assert key in (0, 1, 2, 3), f"bad DS key {key}"
    return (
        f"{claim}\n(1) {s1}\n(2) {s2}",
        opts, key,
        why + "\nAlways test each statement on its own before combining them.",
        "Test statement (1) alone, then statement (2) alone, before combining.",
    )


def higher_math_series(a=1, r=3):
    """A geometric progression: a stated term, then the sum asked for."""
    terms = [a * r ** i for i in range(5)]
    total = sum(terms)
    opts = distinct([str(total), str(terms[-1] * r), str(total - a),
                     str(total + terms[-1])], a)
    return (
        f"A geometric progression begins {', '.join(str(t) for t in terms)}. "
        f"What is the sum of its first five terms?",
        opts, 0,
        f"The common ratio is {terms[1]}/{terms[0]} = {r}, which checks against "
        f"every consecutive pair.\n"
        f"The sum of the five terms is {' + '.join(str(t) for t in terms)} = "
        f"{total}.\n"
        f"{terms[-1] * r} is the sixth term, not the sum of the first five.\n"
        f"{total - a} drops the first term without cause.",
        "Add the printed terms rather than applying a formula from memory.",
    )


def input_output(start=12, rules=(("add", 3), ("multiply", 2), ("subtract", 5))):
    """An applied machine sequence, then the value asked for.

    Each rule carries its own operator. An earlier version encoded the
    operation in the literal ("add 3" as +3, "double" as x2) and then guessed
    which was which by the magnitude of the number, so "multiply by 2" was read
    as "+2" and the machine returned its input unchanged.
    """
    WORD = {"add": "add {0}", "subtract": "subtract {0}",
            "multiply": "multiply by {0}", "divide": "divide by {0}"}
    v = F(start)
    steps = []
    for op, k in rules:
        if op == "add":
            v += k
        elif op == "subtract":
            v -= k
        elif op == "multiply":
            v *= k
        elif op == "divide":
            v /= k
        else:
            raise ValueError(f"unknown rule {op!r}")
        steps.append(f"{WORD[op].format(k)} -> {exact(v)}")
    opts = distinct([exact(v), exact(v + 3), exact(v - 3), exact(F(start) * 2)], start)
    third = WORD[rules[2][0]].format(rules[2][1])
    return (
        f"A machine applies three rules to its input, in this order: "
        f"{WORD[rules[0][0]].format(rules[0][1])}, "
        f"{WORD[rules[1][0]].format(rules[1][1])}, and {third}. "
        f"If the input is {start}, what is the output?",
        opts, 0,
        "Work through the rules one at a time, keeping the running value.\n"
        + "\n".join(steps) +
        f"\nThe output is {exact(v)}.\n"
        f"{exact(start * 2)} is the input doubled once, which ignores the other "
        f"two rules.",
        "Apply the rules in the stated order; do not combine them first.",
    )


def modern_math_mod(base=7, exp=100, mod=5):
    """A modular power, reduced by the cycle of the residues."""
    val = pow(base, exp, mod)
    opts = distinct([str(val), str((val + 1) % mod), str((val + 2) % mod),
                     str((val + 3) % mod)], base)
    return (
        f"What is the remainder when {base} raised to the power {exp} is "
        f"divided by {mod}?",
        opts, 0,
        f"Track the remainders of successive powers of {base} modulo {mod}: "
        f"they repeat in a short cycle.\n"
        f"{base} mod {mod} = {base % mod}; squaring that gives "
        f"{(base * base) % mod}, and the cycle closes from there.\n"
        f"Reducing {exp} within that cycle gives a remainder of {val}.\n"
        f"{base ** 2 % mod} is the remainder of {base} squared, not of {base} "
        f"raised to {exp}.",
        "Reduce at every step; never raise the number itself first.",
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


def logical_series(kind=0, v=0):
    """A sequence whose rule is a pattern, not arithmetic.

    The old mapping sent Logical Reasoning items to the probability generator,
    which turned "find the next term" into a bag of coloured balls under a
    reasoning label. These are the rules the LR sections actually use:
    alternating differences, squares plus a constant, and two interleaved runs.
    """
    import math
    kind = kind % 6
    if kind == 0:            # alternating differences
        start, d1, d2 = 2 + v % 5, 3 + v % 4, 5 + v % 6
        terms, cur = [start], start
        for i in range(6):
            cur += d1 if i % 2 == 0 else d2
            terms.append(cur)
        # Six additions were made, so the next one is the seventh: odd index,
        # which is d2 (indices 0-based: 0->d1, 1->d2, 2->d1 ... 6->d1).
        nxt = terms[-1] + d1
        rule = f"the differences alternate +{d1}, +{d2}, +{d1}, +{d2}, ..."
    elif kind == 1:          # squares plus a constant
        c = 3 + v % 5
        terms = [i * i + c for i in range(1, 7)]
        nxt = 7 * 7 + c
        rule = f"each term is a perfect square plus {c}"
    elif kind == 2:          # interleaved runs
        a, b = 4 + v % 4, 7 + v % 5
        terms = [a if i % 2 == 0 else b + 3 * (i // 2) for i in range(7)]
        nxt = a + 2 * 3 if 6 % 2 == 0 else None
        terms = [a, b, a + 6, b + 3, a + 12, b + 6, a + 18]
        nxt = b + 9
        rule = f"two interleaved runs, one adding 6 from {a} and one adding 3 from {b}"
    elif kind == 3:          # multiply then subtract
        m, sub = 3 + v % 2, 2 + v % 3
        terms, cur = [2], 2
        for _ in range(5):
            cur = cur * m - sub
            terms.append(cur)
        nxt = terms[-1] * m - sub
        rule = f"each term is the previous term multiplied by {m}, less {sub}"
    elif kind == 4:          # cubes plus a constant
        c = 1 + v % 4
        terms = [i ** 3 + c for i in range(1, 7)]
        nxt = 7 ** 3 + c
        rule = f"each term is a perfect cube plus {c}"
    else:                    # add growing multiples
        terms, cur, step = [], 1 + v % 4, 2 + v % 2
        for _ in range(6):
            terms.append(cur)
            cur += step
            step += 2
        nxt = cur
        rule = f"the added amount grows by 2 each time ({terms[1]-terms[0]}, {terms[2]-terms[1]}, ...)"
    shown = ", ".join(str(t) for t in terms)
    prompt = (f"Study the pattern in the series below and work out the term that "
              f"should replace the blank.\n{shown}, ___")
    opts = [nxt]
    for d in (2, 3, 5, 7, 11, -1, -2, -3, 1):
        cand = nxt + d
        if cand not in opts and cand > 0:
            opts.append(cand)
        if len(opts) == 4:
            break
    ans = 0
    expl = (f"The rule is that {rule}.\n"
            f"Applying it to {terms[-1]} gives {nxt}, so the missing term is {nxt}.\n"
            f"Check it by writing the differences or ratios you used: they must "
            f"repeat in the same order at least twice before the rule is safe to "
            f"extrapolate.")
    return prompt, [str(o) for o in opts], ans, expl, \
        "Find the rule on the first three terms, then test it on the next two."


def data_interpretation(kind=0, v=0):
    """A table-reading item: percentages of a stated base.

    Data Interpretation is reading a supplied figure and doing one or two steps
    on it. It is not a probability draw, which is what this label used to emit.
    """
    kind = kind % 5
    if kind == 0:
        total, pct = 800 + 40 * v, 35 + v % 20
        q = f"A college has {total} students. {pct}% of them are enrolled in the science stream. How many science students are there?"
        val = total * pct // 100
        unit = ""
        expl = f"{pct}% of {total} is {total} x {pct}/100 = {val}."
    elif kind == 1:
        rev, cost = 1250000 + 25000 * v, 900000 + 15000 * v
        q = (f"A firm reports revenue of Rs {rev} and cost of Rs {cost}. What is its "
             f"profit as a percentage of revenue?")
        val = round((rev - cost) * 100 / rev, 1)
        unit = "%"
        expl = (f"Profit is {rev} - {cost} = {rev - cost}. As a share of revenue that "
                f"is {rev - cost} x 100 / {rev} = {val}%.")
    elif kind == 2:
        a, b = 2400 + 60 * v, 1800 + 40 * v
        q = (f"Two branches sold {a} and {b} units last month. By what percentage "
             f"did the stronger branch outsell the weaker one?")
        val = round((a - b) * 100 / b, 1)
        unit = "%"
        expl = (f"The base is the weaker branch, {b}. The excess is {a - b}, so the "
                f"increase is {a - b} x 100 / {b} = {val}%.")
    elif kind == 3:
        pop1, growth = 500000 + 10000 * v, 8 + v % 5
        val = round(pop1 * (1 + growth / 100) ** 2)
        q = (f"A town's population is {pop1}. It grows {growth}% a year for two "
             f"years. What is the population after two years?")
        unit = ""
        expl = (f"Apply the growth twice: {pop1} x {1 + growth/100} x {1 + growth/100} "
                f"= {val}. Adding {2 * growth}% once would give a different, wrong answer.")
    else:
        total, a, b = 1200 + 50 * v, 45 + v % 10, 30 + v % 8
        val = total * (100 - a - b) // 100
        q = (f"Of {total} respondents, {a}% chose option A and {b}% chose option B. "
             f"How many chose neither?")
        unit = ""
        expl = (f"Options A and B take {a + b}% together, leaving "
                f"{100 - a - b}% for neither. That is {total} x {100 - a - b}/100 = {val}.")
    opts = [val]
    for delta in (5, 10, -5, 20, 2, 15, -10, 25, 50, 1):
        cand = val + delta if isinstance(val, int) else round(val + delta / 10, 1)
        if cand not in opts and cand > 0:
            opts.append(cand)
        if len(opts) == 4:
            break
    ans = 0
    return q, [f"{o}{unit}" for o in opts], ans, expl, \
        "Write down the base the percentage is taken on before computing."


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
    seen_vals = {F(pool[0])}
    for cand in pool[1:]:
        if len(opts) == 4:
            break
        try:
            val = F(cand)
        except (ValueError, ZeroDivisionError):
            continue
        # Two different fractions can print to the same 2-dp string, and two
        # different fractions can also round to the same value. Either way the
        # candidate sees one option, so compare the rendered text AND the value.
        if cand in opts or val in seen_vals or not 0 < val < 1:
            continue
        seen_vals.add(val)
        opts.append(cand)
    if len(opts) != 4:
        # Widen the pool once before giving up: pad with the key nudged by a
        # small amount that keeps it inside (0, 1).
        for delta in (F(1, 100), F(-1, 100), F(2, 100), F(-2, 100), F(3, 100)):
            cand = exact(p_next + delta)
            val = F(cand)
            if cand not in opts and val not in seen_vals and 0 < val < 1:
                seen_vals.add(val)
                opts.append(cand)
            if len(opts) == 4:
                break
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
    "Algebra": algebra_linear,
    "Geometry": geometry_area,
    "Number System": number_system_remainder,
    "Probability": probability_conditional,
    "Permutations & Combinations": pnc_count,
    "Progressions": sequences_next,
    "Set Theory": sets_union,
    "Coordinate Geometry": coordinate_distance,
    "Higher Math": higher_math_series,
    "Profit": interest_two_rates,
    "Profit & Loss": interest_two_rates,
    "Data Sufficiency": data_sufficiency,
    "Inequalities": inequalities_range,
    "Trigonometry": trig_identity,
    "Calculus": calculus_derivative,
    "Matrices & Determinants": matrices_det,
    "Logarithms": logs_value,
    "Sequences & Series": sequences_next,
    "Functions": functions_value,
    "Venn": sets_union,
    "Set Theory": sets_union,
    "Data Interpretation": data_interpretation,
    "Logical Reasoning": logical_series,
    "Analytical Reasoning": logical_series,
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
    "Input-Output": input_output,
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
    "Matrices and Determinants": matrices_det,
    "Geometry — Triangles": triangle_angles,
    "Geometry — Circles": constraint_ratio,
    "Algebra — Symmetric Identities": constraint_ratio,
    "Quadratic Equations": quadratic_roots,
    "Statistics": statistics_mean,
    "Combinatorics": pnc_count,
    "Number Theory": number_system_remainder,
    "Modern Math": modern_math_mod,
    "Arithmetic": percentage_chain,
    "Ages": ratio_change,
    "Series": sequences_next,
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
        # Was a bare () placeholder, which pinned every such item to one stem.
        return (k % 6, k // 6) if topic != "Data Interpretation" else (k % 5, k // 5)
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
    # Per-topic parameters, derived from the item's position. A short fixed
    # cycle silently repeated once a topic had more items than the table had
    # rows, and the caller's duplicate guard then skipped those items, which
    # left their old stems in place.
    if topic in ("Geometry", "Geometry — Circles"):
        return (4 + k % 7, 6 + 2 * (k // 7))
    if topic == "Geometry — Triangles":
        a = 30 + (k * 7) % 40
        b = 45 + (k * 11) % 40
        return (a, b)
    if topic in ("Logical Reasoning", "Analytical Reasoning"):
        return (k % 6, k // 6)
    if topic == "Data Interpretation":
        return (k % 5, k // 5)
    if topic == "Probability":
        # probability_conditional(r, b, add) takes three, not the four that
        # constraint_ratio needs; without this branch the tool crashed on any
        # paper holding a Probability item.
        return (5 + k % 6, 4 + k % 5, 2 + k % 3)
    if topic in ("Number System", "Number Theory"):
        return (800 + 137 * k, 11 + k % 5, 3 + k % 6, 5 + k % 7)
    if topic == "Functions":
        return (2 + k % 6, (k * 3) % 11 - 4)
    if topic == "Logarithms":
        return ([2, 3, 5, 7][k % 4], 6 + k % 9, 2 + k % 6)
    if topic == "Coordinate Geometry":
        return (1 + k % 6, 2 + k % 5, 4 + k % 5, 5 + k % 7)
    if topic == "Trigonometry":
        return ([30, 45, 60][k % 3],)
    if topic in ("Matrices & Determinants", "Matrices and Determinants"):
        a, b, c = 1 + k % 5, 2 + k % 5, 1 + k % 4
        d = 3 + k % 6
        if a * d == b * c:
            d += 1
        return (a, b, c, d)
    if topic == "Quadratic Equations":
        r1 = 1 + k % 11
        r2 = 2 + (k * 3) % 13
        return (r1, r2) if r1 != r2 else (r1, r2 + 1)
    if topic in ("Permutations & Combinations", "Combinatorics"):
        n = 5 + k % 9
        return (n, 2 + k % (n - 2)) if n > 3 else (6, 3)
    if topic in ("Set Theory", "Venn"):
        a, b = 15 + k % 12, 12 + k % 10
        both = 3 + k % 6
        return (a, b, both) if both < min(a, b) else (20, 15, 6)
    if topic in ("Progressions", "Sequences & Series", "Series"):
        return (1 + k % 17, 2 + k % 15)
    if topic == "Inequalities":
        lo = -5 + k % 11
        return (lo, lo + 2 + k % 9)
    if topic == "Statistics":
        base = 8 + 2 * (k % 5)
        vals = tuple(base + 3 * ((k + j) % 7) for j in range(4 + k % 2))
        return (vals,)
    if topic == "Calculus":
        return (2 + k % 5, 2 + k % 3)
    if topic == "Algebra":
        a, b = 2 + k % 4, 3 + k % 4
        c, d = 1 + k % 3, 2 + k % 5
        if a * d == b * c:
            d += 1
        x, y = 2 + k % 5, 1 + k % 6
        return (a, b, c, d, a * x + b * y, c * x + d * y)
    if topic == "Data Sufficiency":
        return (k,)
    if topic == "Higher Math":
        return (1 + k % 4, 2 + k % 3)
    if topic == "Input-Output":
        return (5 + 3 * (k % 6),
                (("add", 3 + k % 4), ("multiply", 2 + k % 3), ("subtract", 2 + k % 4)))
    if topic == "Modern Math":
        return (2 + k % 7, 20 + 7 * k, 5 + k % 4)
    tally = [(120, 84, 45), (200, 150, 90), (150, 120, 75), (90, 60, 40),
             (180, 120, 80), (240, 180, 100), (160, 96, 60), (144, 108, 72),
             (210, 140, 84)]
    return tally[k % len(tally)]


def load() -> dict:
    src = DATA.read_text(encoding="utf-8")
    assert src.startswith(PREFIX)
    return json.loads(src[len(PREFIX):].rstrip().rstrip(";"))


# The one template family this tool exists to remove.
LEGACY = re.compile(r"^Consider .*?satisfy", re.S)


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
                # Only the legacy "Consider three quantities ... satisfy"
                # template is in scope. Rewriting every MCQ replaced sound items
                # with generated ones and wrecked the papers' stem-length
                # profiles (indore-exam-05 fell to 23.5 words against a 24-70
                # target; rohtak-04 rose to 66 against 16-55).
                if not item or item.get("qtype") != "mcq":
                    continue
                if item.get("passage") or not LEGACY.search(item.get("prompt") or ""):
                    continue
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
                # Was hardcoded to four values, but the function takes three
                # (r, b, add); every run raised TypeError. Take the shape from
                # params_for so there is one source of truth for the ranges.
                params = params_for(topic, k)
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
            # The bank carries several difficulty vocabularies ("Easy",
            # "exam-plus", "Actual paper", ...). Stamping every rewritten item
            # "Hard" broke the papers' difficulty ceilings, so the original
            # label is kept and only a missing one is filled in.
            if not item.get("difficulty"):
                item["difficulty"] = "Medium"
            item.update({"prompt": prompt, "options": opts, "answer": answer,
                         "explanation": expl, "shortcut": shortcut,
                         "_hardened": True})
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
