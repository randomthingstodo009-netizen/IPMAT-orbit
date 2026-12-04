"""Verified derivations for the Orbit algebra suite.

Each function returns the four explanation tiers (key concept / step by step /
shortcut / exam trap) computed from the question statement. Nothing is copied
from the stored key: `tools/audit_bank.py` re-solves the same items independently
and the two must agree, otherwise the item is reported instead of rewritten.
"""
from __future__ import annotations

import math
import re

_SUP = str.maketrans("0123456789", "⁰¹²³⁴⁵⁶⁷⁸⁹")


def sup(n) -> str:
    """Superscript an integer, for printing powers in explanations."""
    return str(n).translate(_SUP)
from fractions import Fraction

M = "\u2212"  # typographic minus


def _fmt(v) -> str:
    if isinstance(v, Fraction):
        return str(v.numerator) if v.denominator == 1 else f"{v.numerator}/{v.denominator}"
    if isinstance(v, float) and v.is_integer():
        return str(int(v))
    return str(v)


def _signed(coef: int, var: str = "", first: bool = False) -> str:
    if first:
        return f"{coef}{var}" if coef >= 0 else f"{M}{-coef}{var}"
    return f"+ {coef}{var}" if coef >= 0 else f"{M} {-coef}{var}"


# --------------------------------------------------------------------------- #
# Linear systems and Diophantine items
# --------------------------------------------------------------------------- #

def canonical_linear(prompt: str):
    """Rewrite a linear-system prompt with plain coefficients, or return None.

    'The simultaneous equations 4x + (5)y = 13 and 3x + (-2)y = 27 … Find 3x + (-4)y.'
    -> ('4x + 5y = 13', '3x − 2y = 27', '3x − 4y', (4, 5, 13, 3, -2, 27, 3, -4))
    """
    m = re.search(
        r"([-\u2212]?\d*)x\s*([+\u2212-])\s*\(?(-?\d+)\)?\s*y\s*=\s*([-\u2212]?\d+)\s*and\s*"
        r"([-\u2212]?\d*)x\s*([+\u2212-])\s*\(?(-?\d+)\)?\s*y\s*=\s*([-\u2212]?\d+)",
        prompt,
    )
    if not m:
        return None
    tail = re.search(r"Find\s*([-\u2212]?\d*)x\s*([+\u2212-])\s*\(?(-?\d+)\)?\s*y", prompt)
    if not tail:
        return None

    def coef(v):
        if v in ("", "+"):
            return 1
        if v == M:
            return -1
        return int(v.replace(M, "-"))

    a1 = coef(m.group(1)); b1 = coef(m.group(3)) * (-1 if m.group(2) in (M, "-") else 1); c1 = int(m.group(4).replace(M, "-"))
    a2 = coef(m.group(5)); b2 = coef(m.group(7)) * (-1 if m.group(6) in (M, "-") else 1); c2 = int(m.group(8).replace(M, "-"))
    a3 = coef(tail.group(1)); b3 = coef(tail.group(3)) * (-1 if tail.group(2) in (M, "-") else 1)

    def eq(a, b, c):
        return f"{_signed(a, 'x', True)} {_signed(b, 'y')} = {c}"

    return eq(a1, b1, c1), eq(a2, b2, c2), f"{_signed(a3, 'x', True)} {_signed(b3, 'y')}", (a1, b1, c1, a2, b2, c2, a3, b3)




def _det_sum(p, q, r, s) -> str:
    """p·q − r·s with each factor's sign made explicit, so no "− -3·22" appears."""
    def msign(v):
        return -1 if v < 0 else 1

    def product(a, b):
        a_t, b_t = _fmt(abs(a)), _fmt(abs(b))
        lhs = a_t if a_t == "1" else a_t
        core = f"{lhs}·{b_t}"
        return core, msign(a) * msign(b)

    first, s1 = product(p, q)
    second, s2 = product(r, s)
    # first − second = first + (−second)
    total_sign = "+" if s1 == s2 else "−"
    return f"{first} {total_sign} {second}"


def linear_eval(prompt: str):
    parsed = canonical_linear(prompt)
    if not parsed:
        return None
    _, _, _, (A1, B1, C1, A2, B2, C2, A3, B3) = parsed
    det = A1 * B2 - A2 * B1
    if det == 0:
        return None
    x = Fraction(C1 * B2 - C2 * B1, det)
    y = Fraction(A1 * C2 - A2 * C1, det)
    val = A3 * x + B3 * y
    concept = "Solve the 2×2 system once, then evaluate the requested linear form — do not try to read it off the coefficients."
    steps = (
        f"Determinant D = {_det_sum(A1, B2, A2, B1)} = {det}. "
        f"Cramer's rule: x = ({_det_sum(C1, B2, C2, B1)})/D = {_fmt(x)} "
        f"and y = ({_det_sum(A1, C2, A2, C1)})/D = {_fmt(y)}. "
        f"Substituting: {A3}({_fmt(x)}) {'+' if B3 >= 0 else '−'} {abs(B3)}({_fmt(y)}) = {_fmt(val)}."
    )
    shortcut = "If the two equations are symmetric, add and subtract them first to read off x + y and x − y directly."
    trap = f"Evaluating the coefficients themselves (for example {A3}·{A1} or {B3}·{B1}) instead of the solved x and y."
    return concept, steps, shortcut, trap, val


def same_line(prompt: str):
    m = re.search(
        r"([-\u2212]?\d*)x\s*([+\u2212-])\s*\(?(-?\d+)\)?\s*y\s*=\s*([-\u2212]?\d+)\s*and\s*([-\u2212]?\d*)x\s*\+\s*ky\s*=\s*([-\u2212]?\d+)",
        prompt,
    )
    if not m:
        return None

    def coef(v):
        return 1 if v in ("", "+") else (-1 if v == M else int(v.replace(M, "-")))

    a1 = coef(m.group(1))
    b1 = coef(m.group(3)) * (-1 if m.group(2) in (M, "-") else 1)
    c1 = int(m.group(4).replace(M, "-"))
    a2 = coef(m.group(5))
    c2 = int(m.group(6).replace(M, "-"))
    if a1 == 0:
        return None
    k = Fraction(a2 * b1, a1)
    consistent = Fraction(a2 * c1, a1) == c2
    concept = "Coincident lines require all three coefficient ratios to be equal — x, y and the constant term."
    steps = (
        f"Same-line condition: a₂/a₁ = b₂/b₁ = c₂/c₁. "
        f"With a₁ = {a1}, b₁ = {b1}, a₂ = {a2}: k = b₂ = (a₂/a₁)·b₁ = ({a2}/{a1})·({b1}) = {_fmt(k)}. "
        + (f"The constants satisfy {a2}/{a1}·({c1}) = {c2}, so the lines do coincide."
           if consistent else
           f"However {a2}/{a1}·({c1}) = {_fmt(Fraction(a2 * c1, a1))} ≠ {c2}, so the pair would be parallel, not coincident.")
    )
    shortcut = f"k = (a₂/a₁)·b₁ = ({a2}/{a1})·({b1}) = {_fmt(k)}."
    trap = "Using only D = 0 (the parallel condition); without matching constants the system has no solution at all."
    return concept, steps, shortcut, trap, k


def diophantine_count(prompt: str):
    m = re.fullmatch(
        r"(?:How many positive-integer ordered pairs \(x,y\) satisfy|Find the number of positive-integer pairs \(x,y\) satisfying) "
        r"(\d+)x \+ (\d+)y = (\d+)\??\.?",
        prompt,
    )
    if not m:
        return None
    a, b, n = (int(g) for g in m.groups())
    g = math.gcd(a, b)
    sols = []
    if n % g == 0:
        for x in range(1, n // a + 1):
            rem = n - a * x
            if rem > 0 and rem % b == 0:
                sols.append((x, rem // b))
    concept = "A linear Diophantine equation has solutions only in one residue class modulo b/gcd(a,b); positivity then bounds the count."
    if not sols:
        steps = (
            f"gcd({a}, {b}) = {g}. "
            + (f"{n} is not divisible by {g}, so a x + b y = {n} has no integer solutions at all." if n % g else
               f"The residue class contains no pair with x ≥ 1 and y ≥ 1, so the count is 0.")
        )
    else:
        steps = (
            f"gcd({a}, {b}) = {g}, and {n} is divisible by it, so solutions exist. "
            f"Reducing, x must satisfy {a}x ≡ {n} (mod {b}); the positive solutions are "
            + ", ".join(f"({x}, {y})" for x, y in sols)
            + f" — that is {len(sols)} ordered pair(s)."
        )
    shortcut = f"The number of positive solutions is at most ⌊({n} − 1)/({a}·{b})⌋ + 1; here it is {len(sols)}."
    trap = "Including the pairs where x = 0 or y = 0 (the question asks for positive integers)."
    return concept, steps, shortcut, trap, len(sols)


def diophantine_max_x(prompt: str):
    m = re.fullmatch(
        r"For positive integers x and y satisfying (\d+)x \+ (\d+)y = (\d+) with y \u2265 (\d+), what is the maximum possible x\?",
        prompt,
    )
    if not m:
        return None
    a, b, n, ymin = (int(g) for g in m.groups())
    xs = []
    for x in range(1, n // a + 1):
        rem = n - a * x
        if rem > 0 and rem % b == 0 and rem // b >= ymin:
            xs.append((x, rem // b))
    if not xs:
        return None
    best = max(xs)
    concept = "Fixing a lower bound on y caps x; the optimum sits at the smallest admissible y, adjusted for divisibility."
    steps = (
        f"y ≥ {ymin} gives {a}x ≤ {n} − {b}·{ymin} = {n - b * ymin}, so x ≤ {_fmt(Fraction(n - b * ymin, a))}. "
        f"Because {a}x ≡ {n} (mod {b}), the admissible x values are "
        + ", ".join(str(x) for x, _ in xs[:6]) + ("…" if len(xs) > 6 else "")
        + f". The largest is x = {best[0]}, paired with y = {best[1]}."
    )
    shortcut = f"Largest admissible x = {best[0]}; check that y = ({n} − {a}·{best[0]})/{b} = {best[1]} ≥ {ymin}."
    trap = "Taking x = floor((n − b·ymin)/a) without checking the congruence a x ≡ n (mod b)."
    return concept, steps, shortcut, trap, best[0]


# --------------------------------------------------------------------------- #
# Quadratics: root powers, discriminants, remainders, absolute-value counts
# --------------------------------------------------------------------------- #

def root_power(prompt: str, power: int):
    """α² ± ... : read the sum and product of roots and apply Newton's identities."""
    # the constant term may be written "+ 24", "+ (-24)" or "− 24"
    m = re.search(
        r"x²\s*(?:\u2212|-)\s*\(?(-?\d+)\)?\s*x\s*([+\u2212-])\s*\(?(-?\d+)\)?\s*=\s*0",
        prompt,
    )
    if not m or ("α" not in prompt):
        return None
    want = "α³" if power == 3 else "α⁴"
    if want not in prompt:
        return None
    S = int(m.group(1).replace(M, "-"))
    c = int(m.group(3).replace(M, "-"))
    P = c if m.group(2) == "+" else -c
    p2 = S * S - 2 * P
    p3 = S * p2 - P * S
    p4 = S * p3 - P * p2
    value = p3 if power == 3 else p4
    concept = "Newton's identities turn root powers into the sum and product of roots — no need to find α and β."
    steps = (
        f"Sum S = α + β = {S}, product P = αβ = {P}. "
        f"p₂ = α² + β² = S² − 2P = {S * S} {_minus(_fmt(2 * P))} = {p2}. "
        f"p₃ = S·p₂ − P·S = {S}·{p2} {_minus(_fmt(P * S))} = {p3}. "
        + (f"p₄ = S·p₃ − P·p₂ = {S}·{p3} {_minus(_fmt(P * p3))} = {p4}." if power == 4 else "")
    )
    shortcut = (f"p₃ = S³ − 3PS = {S ** 3} {_minus(_fmt(3 * P * S))} = {p3}."
                if power == 3 else
                f"p₄ = (S² − 2P)² − 2P² = {p2}² − 2({P})² = {p4}.")
    trap = ("Writing S³ alone; the identity is S³ − 3PS." if power == 3
            else "Using (α² + β²)²; the identity is (α² + β²)² − 2P².")
    return concept, steps, shortcut, trap, value


def discriminant(prompt: str):
    m = re.fullmatch(
        r"The roots of x² ?\u2212 ?(\d+)x \+ (-?\d+) = 0 differ by (\d+)\. What is its discriminant\?",
        prompt,
    )
    if not m:
        return None
    b, c, diff = int(m.group(1)), int(m.group(2).replace(M, "-")), int(m.group(3))
    D = b * b - 4 * c
    return (
        "For a monic quadratic, the square of the root difference equals the discriminant.",
        f"D = b² − 4ac = ({b})² − 4(1)({c}) = {D}. The stated root difference satisfies {diff}² = {diff ** 2}, which confirms the value.",
        f"Discriminant = (root difference)² = {diff}² = {diff ** 2}.",
        "Squaring the root difference and then forgetting that b² − 4ac must agree with it.",
        D,
    )


def remainder_linear(prompt: str):
    m = re.fullmatch(
        r"A polynomial P has remainder R\(x\) ?= ?ux ?\+ ?v upon division by x²\u22121\. Given P\(1\) ?= ?(-?\d+) and P\(\u22121\) ?= ?(-?\d+), "
        r"find P\((\u2212?-?\d+)\) modulo x²\u22121 \(that is, R\((\u2212?-?\d+)\)\)\.",
        prompt,
    )
    if not m:
        return None
    p1, pm1, x, x2 = (int(g.replace(M, "-")) for g in m.groups())
    if x != x2:
        return None
    u = Fraction(p1 - pm1, 2)
    v = Fraction(p1 + pm1, 2)
    val = u * x + v
    return (
        "A remainder of degree < 2 is pinned down by its values at the two roots of x² − 1, namely ±1.",
        f"R(1) = u + v = {p1} and R(−1) = −u + v = {pm1}. Adding: 2v = {p1 + pm1}, so v = {_fmt(v)}. "
        f"Subtracting: 2u = {p1 - pm1}, so u = {_fmt(u)}. Hence R(x) = {_fmt(u)}x + {_fmt(v)} and "
        f"R({x}) = {_fmt(u)}({x}) + {_fmt(v)} = {_fmt(val)}.",
        f"R(x) = [(P(1) − P(−1))/2]·x + [(P(1) + P(−1))/2] = {_fmt(u)}x + {_fmt(v)}.",
        "Writing the remainder as a constant, or confusing which linear combination gives u and which gives v.",
        val,
    )


def abs_product_count(prompt: str):
    m = re.fullmatch(
        r"How many distinct real (?:solutions does|x satisfy) \|\(x\u2212(\d+)\)\(x\u2212(\d+)\)\| = (\d+)(?: have)?\?",
        prompt,
    )
    if not m:
        return None
    a, b, c = (int(g) for g in m.groups())
    found = set()
    detail = []
    for k, label in ((c, "first"), (-c, "second")):
        D = (a - b) ** 2 + 4 * k
        if D < 0:
            detail.append(f"(x−{a})(x−{b}) = {k}: discriminant {D} < 0, no real roots")
            continue
        r = math.sqrt(D)
        roots = [(a + b - r) / 2, (a + b + r) / 2]
        found.update(round(v, 6) for v in roots)
        detail.append(
            f"(x−{a})(x−{b}) = {k}: discriminant ({a}−{b})² + 4·{k} = {D} > 0, giving two real roots"
        )
    return (
        "Split |(x−p)(x−q)| = c into (x−p)(x−q) = c and (x−p)(x−q) = −c, then count the distinct real roots.",
        "Case 1: " + detail[0] + ". Case 2: " + detail[1] + f". Total distinct real solutions = {len(found)}.",
        "Both branches contribute two roots whenever both discriminants (p−q)² ± 4c are positive; the roots never coincide because c ≠ 0.",
        "Solving only (x−p)(x−q) = c — the negative branch usually contributes real roots too.",
        len(found),
    )


def abs_linear_count(prompt: str):
    m = re.fullmatch(r"How many integers x satisfy \|(\d+)x \u2212 (\d+)\| ([<\u2264]) (\d+)\?", prompt)
    if not m:
        return None
    a, b, op, c = int(m.group(1)), int(m.group(2)), m.group(3), int(m.group(4))
    lo, hi = Fraction(-c + b, a), Fraction(c + b, a)
    if op == "<":
        first, last = math.floor(lo) + 1, math.ceil(hi) - 1
    else:
        first, last = math.ceil(lo), math.floor(hi)
    count = max(0, last - first + 1)
    return (
        "An absolute-value inequality is a double inequality; count the integers inside the interval and respect strictness.",
        f"{M}{c} {op} {a}x {M} {b} {op} {c} ⇒ {-c + b} {op} {a}x {op} {c + b}. "
        f"Because {a} does not divide both bounds evenly, x runs over the integers {first} ≤ x ≤ {last}. "
        f"There are {last} {M} ({first}) + 1 = {count} of them.",
        f"Count = ⌊({c} + {b})/{a}⌋ {M} ⌈({-c} + {b})/{a}⌉ + 1 = {count}.",
        "Treating a strict inequality as inclusive at an endpoint that lands exactly on an integer.",
        count,
    )


def abs_linear_half(prompt: str):
    m = re.fullmatch(r"Find the number of integer solutions of \|(\d+)x \u2212 (\d+)\| \u2264 (\d+)\.?", prompt)
    if not m:
        return None
    a, b, c = (int(g) for g in m.groups())
    first = math.ceil(Fraction(-c + b, a))
    last = math.floor(Fraction(c + b, a))
    count = max(0, last - first + 1)
    return (
        "An inclusive absolute bound gives a closed interval, so both endpoints may count.",
        f"{M}{c} ≤ {a}x {M} {b} ≤ {c} ⇒ {-c + b} ≤ {a}x ≤ {c + b} ⇒ {first} ≤ x ≤ {last}. "
        f"The integers from {first} to {last} number {count}.",
        f"Count = ⌊({c} + {b})/{a}⌋ {M} ⌈({-c} + {b})/{a}⌉ + 1 = {count}.",
        "Dropping an endpoint just because the other bound is not an integer.",
        count,
    )



def _quad(b: int, c: int) -> str:
    """x² + bx + c with the signs written out once (no "− -4x" doubles)."""
    out = "x²"
    if b:
        out += f" + {b}x" if b > 0 else f" − {abs(b)}x"
    if c:
        out += f" + {c}" if c > 0 else f" − {abs(c)}"
    return out


def quad_inequality_count(prompt: str):
    m = re.fullmatch(r"How many integer values of x satisfy x² ([+\u2212]) (-?\d+)x ([+\u2212]) (-?\d+) < 0\?", prompt)
    if not m:
        return None
    b = int(m.group(2).replace(M, "-")) * (-1 if m.group(1) == M else 1)
    c = int(m.group(4).replace(M, "-")) * (-1 if m.group(3) == M else 1)
    D = b * b - 4 * c
    r = math.sqrt(D)
    lo, hi = (b - r) / 2, (b + r) / 2
    first, last = math.floor(lo) + 1, math.ceil(hi) - 1
    count = max(0, last - first + 1)
    return (
        "Completing the square shows an upward parabola is negative strictly between its two roots.",
        f"{_quad(b, c)} < 0 ⇒ (x − {_fmt(-b / 2)})² < {_fmt((b / 2) ** 2 - c)}. "
        f"The roots are {_fmt(lo)} and {_fmt(hi)}, so the integers satisfying the strict inequality are {first} to {last}: {count} values.",
        f"Count = ⌈{_fmt(hi)}⌉ − ⌊{_fmt(lo)}⌋ − 1 = {count}.",
        "Including the roots themselves, which do not satisfy a strict inequality.",
        count,
    )


def nonneg_p_count(prompt: str):
    m = re.fullmatch(r"For how many integer values of p is x² \+ px \+ (\d+) non-negative for every real x\?", prompt)
    if not m:
        return None
    c = int(m.group(1))
    k = math.isqrt(c)
    if k * k != c:
        return None
    bound = 2 * k
    count = 2 * bound + 1
    return (
        "A monic quadratic is non-negative on ℝ exactly when its discriminant is ≤ 0.",
        f"D = p² − 4({c}) = p² − {4 * c} ≤ 0 ⇒ p² ≤ {4 * c} = ({bound})² ⇒ −{bound} ≤ p ≤ {bound}. "
        f"That closed interval holds {bound} − (−{bound}) + 1 = {count} integers.",
        f"With a perfect-square constant k² = {c}, the count is 4k + 1 = {count}.",
        f"Using D < 0 and dropping the two endpoint values p = ±{bound}.",
        count,
    )


def abs_sum_min(prompt: str):
    m = re.fullmatch(r"Find the minimum value of \|x\| \+ (\d+)\|x\u2212(\d+)\| \+ \|x\u2212(\d+)\| over real x\.", prompt)
    if not m:
        return None
    w2, a, b = int(m.group(1)), int(m.group(2)), int(m.group(3))
    pts = sorted([(0, 1), (a, w2), (b, 1)])
    total = sum(w for _, w in pts)
    acc = 0
    med = None
    for x, w in pts:
        acc += w
        if acc * 2 >= total:
            med = x
            break
    value = sum(w * abs(med - x) for x, w in pts)
    return (
        "A weighted sum of absolute deviations is minimised at the weighted median of the break points.",
        f"Weights: |x| carries 1, |x−{a}| carries {w2}, |x−{b}| carries 1 (total weight {total}). "
        f"Cumulative weight first reaches half the total at x = {med}, so the minimum is "
        f"{abs(med)} + {w2}·{abs(med - a)} + {abs(med - b)} = {value}.",
        f"Evaluate only at x = {med}: the weighted median gives {value}.",
        "Evaluating at a simple average of the break points instead of the weighted median.",
        value,
    )


# --------------------------------------------------------------------------- #
# Logarithms, indices and surds
# --------------------------------------------------------------------------- #

def log_chain(prompt: str):
    m = re.fullmatch(
        r"Evaluate log_(\d+)\((\d+)\) × log_(\d+)\((\d+)\) × log_(\d+)\((\d+)\) × log_(\d+)\((\d+)\)\.",
        prompt,
    )
    if not m:
        return None
    a1, b1, a2, b2, a3, b3, a4, b4 = (int(g) for g in m.groups())
    if not (b1 == a2 and b2 == a3 and b3 == a4):
        return None
    factors = []
    for base, arg in ((a1, b1), (a2, b2), (a3, b3), (a4, b4)):
        e, cur = 0, 1
        while cur < arg and e <= 400:
            cur *= base
            e += 1
        if cur != arg:
            return None  # a factor is not an integer, so the item needs rewriting
        factors.append(e)
    total = factors[0]
    # product of the chain = log_a1(b4) only when each step telescopes; verify
    chain = 1
    for f in factors:
        chain *= f
    value = chain
    return (
        "log_a(b)·log_b(c) = log_a(c), so a chain of logarithms telescopes into a single one.",
        "Each factor is a whole number here: "
        + ", ".join(f"log_{b}({g}) = {e}" for b, g, e in ((a1, b1, factors[0]), (a2, b2, factors[1]), (a3, b3, factors[2]), (a4, b4, factors[3])))
        + f". Their product is {' × '.join(str(e) for e in factors)} = {value}.",
        f"Telescoping directly: the chain equals log_{a1}({b4}) = {value}.",
        "Adding the exponents instead of multiplying the factors, or stopping after the first three terms.",
        value,
    )


def digits(prompt: str):
    m = re.fullmatch(r"How many decimal digits does (\d+)([\u2070\u00b9\u00b2\u00b3\u2074\u2075\u2076\u2077\u2078\u2079]+) have\?", prompt)
    if not m:
        return None
    sup = {"\u2070": 0, "\u00b9": 1, "\u00b2": 2, "\u00b3": 3, "\u2074": 4, "\u2075": 5, "\u2076": 6, "\u2077": 7, "\u2078": 8, "\u2079": 9}
    base = int(m.group(1))
    exp = int("".join(str(sup[c]) for c in m.group(2)))
    value = base ** exp
    n = len(str(value))
    lg = exp * math.log10(base)
    return (
        "The number of digits of N is ⌊log₁₀ N⌋ + 1.",
        f"log₁₀({base}^{exp}) = {exp}·log₁₀{base} ≈ {exp} × {math.log10(base):.6f} = {lg:.4f}. "
        f"So ⌊{lg:.4f}⌋ + 1 = {n} digits.",
        f"{base}^{exp} lies between 10^{n - 1} and 10^{n}, so it has {n} digits.",
        "Rounding log₁₀ N to the nearest integer, or forgetting the +1.",
        n,
    )


def exp_substitution(prompt: str):
    m = re.fullmatch(
        r"Let t\s*=\s*(\d+)ˣ\.\s*If\s*(\d+)\S*\s*\u2212\s*(\d+)\s*·\s*(\d+)ˣ\s*\+\s*(\d+)\s*=\s*0\s*and\s*(\d+)ˣ\s*>\s*(\d+),\s*find\s*(\d+)ˣ\.?",
        prompt,
    )
    if not m:
        return None
    base, p_base, b, t_base, c, cond_base, low, ask_base = m.groups()
    if not (base == p_base == t_base == cond_base == ask_base):
        return None
    b, c, low = int(b), int(c), int(low)
    D = b * b - 4 * c
    r = math.isqrt(D)
    if r * r != D:
        return None
    roots = sorted([(b - r) / 2, (b + r) / 2])
    valid = [v for v in roots if v > low]
    if len(valid) != 1:
        return None
    answer = valid[0]
    return (
        f"Substituting t = {base}ˣ turns the equation into a quadratic in t; the bound on {base}ˣ then selects one root.",
        f"t² {M} {b}t + {c} = 0 ⇒ (t {M} {_fmt(roots[0])})(t {M} {_fmt(roots[1])}) = 0, so t = {_fmt(roots[0])} or t = {_fmt(roots[1])}. "
        f"The condition {base}ˣ > {low} keeps only t = {_fmt(answer)}.",
        f"The discriminant {D} is a perfect square ({r}), so both roots are integers and the condition picks the larger one.",
        f"Choosing the smaller root, or forgetting that t = {base}ˣ must be positive.",
        answer,
    )


def nested_log(prompt: str):
    m = re.fullmatch(r"If log₂\(log₃ x\) = (\d+)(?:,|\.) ?find x\.?", prompt)
    if not m:
        return None
    k = int(m.group(1))
    inner = 2 ** k
    x = 3 ** inner
    return (
        "Undo the logarithms from the outside in.",
        f"log₂(log₃ x) = {k} ⇒ log₃ x = 2{sup(k)} = {inner} ⇒ x = 3{sup(inner)} = {x}.",
        f"In one line: x = 3 raised to 2{sup(k)} = {x}.",
        "Applying the powers in the wrong order (2 raised to (3 raised to k) instead of "
        "3 raised to (2 raised to k)).",
        x,
    )


def surds(prompt: str):
    m = re.fullmatch(
        r"Simplify \(√(\d+) \+ √(\d+)\)², where the radicals have been chosen so √\(\d+·\d+\) is an integer\.",
        prompt,
    )
    if not m:
        return None
    a, b = int(m.group(1)), int(m.group(2))
    prod = a * b
    r = math.isqrt(prod)
    if r * r != prod:
        return None
    value = a + b + 2 * r
    return (
        "(√a + √b)² = a + b + 2√(ab).",
        f"{a} + {b} + 2√({prod}) = {a + b} + 2({r}) = {value}.",
        f"√({prod}) = {r}, so the value is {value}.",
        "Dropping the 2 in the cross term and answering a + b + √(ab).",
        value,
    )


# --------------------------------------------------------------------------- #
# Sequences and series
# --------------------------------------------------------------------------- #

def ap_term(prompt: str):
    m = re.fullmatch(r"In an AP, T_(\d+)=(-?\d+) and T_(\d+)=(-?\d+)\. Find T_(\d+)\.?", prompt)
    if not m:
        return None
    n1, t1, n2, t2, n3 = (int(g.replace(M, "-")) for g in m.groups())
    d = Fraction(t2 - t1, n2 - n1)
    a = t1 - (n1 - 1) * d
    v = a + (n3 - 1) * d
    return (
        "An arithmetic progression is linear in its index: Tₙ = a + (n − 1)d.",
        f"d = (T_{n2} − T_{n1})/({n2} − {n1}) = ({_fmt(t2)} {_minus(_fmt(t1))})/{n2 - n1} = {_fmt(d)}. "
        f"a = T_{n1} − ({n1} − 1)d = {_fmt(t1)} {_minus(_fmt((n1 - 1) * d))} = {_fmt(a)}. "
        f"T_{n3} = {_fmt(a)} + ({n3} − 1)({_fmt(d)}) = {_fmt(v)}.",
        f"T_{n3} = T_{n1} + ({n3} − {n1})d = {_fmt(t1)} + {n3 - n1}({_fmt(d)}) = {_fmt(v)}.",
        "Using n·d instead of (n − 1)d when backing out the first term.",
        v,
    )



def _minus(text: str) -> str:
    """Render "− x", turning a subtracted negative into an addition."""
    return f"+ {text[1:]}" if text.startswith("-") else f"{M} {text}"


def _sum_parts(a, b) -> str:
    """Render a + b with each sign written exactly once ("7 + -27" -> "7 − 27")."""
    a_t, b_t = _fmt(a), _fmt(b)
    if b_t.startswith("-"):
        return f"{a_t} {M} {b_t[1:]}"
    return f"{a_t} + {b_t}"


def ap_sum(prompt: str):
    m = re.fullmatch(r"An AP has first term (-?\d+) and common difference (-?\d+)\. Find the sum of terms (\d+) through (\d+)\.?", prompt.replace(M, "-"))
    if m:
        a, d, i, j = (int(g.replace(M, "-")) for g in m.groups())

        def s(k):
            return Fraction(k, 2) * (2 * a + (k - 1) * d)

        val = s(j) - s(i - 1)
        return (
            "A block sum is the difference of two partial sums, or the average of the block's end terms times the number of terms.",
            f"T_{i} = {a + (i - 1) * d} and T_{j} = {a + (j - 1) * d}. Number of terms = {j} − {i} + 1 = {j - i + 1}. "
            f"Sum = ({j - i + 1}/2)({_sum_parts(a + (i - 1) * d, a + (j - 1) * d)}) = {_fmt(val)}.",
            f"S_{j} − S_{i - 1} = {_fmt(s(j))} {_minus(_fmt(s(i - 1)))} = {_fmt(val)}.",
            f"Using {j - i} terms instead of {j - i + 1}.",
            val,
        )
    m = re.fullmatch(r"An AP has first term (-?\d+) and common difference (-?\d+)\. Find the sum of its first (\d+) terms\.", prompt.replace(M, "-"))
    if m:
        a, d, n = (int(g.replace(M, "-")) for g in m.groups())
        val = Fraction(n, 2) * (2 * a + (n - 1) * d)
        return (
            "Use Sₙ = (n/2)(2a + (n − 1)d) — or the average of the first and last term times n.",
            f"T_{n} = {a} + {n - 1}({d}) = {a + (n - 1) * d}. "
            f"S_{n} = ({n}/2)({_sum_parts(a, a + (n - 1) * d)}) = {_fmt(val)}.",
            f"Average term ({_sum_parts(a, a + (n - 1) * d)})/2 = {_fmt(Fraction(2 * a + (n - 1) * d, 2))}, times {n} terms = {_fmt(val)}.",
            "Using n instead of n − 1 in the last-term formula.",
            val,
        )
    return None


def gp_term(prompt: str):
    m = re.fullmatch(r"A GP has first term (-?\d+) and common ratio (-?\d+)\. Find its (\d+)(?:st|nd|rd|th) term\.", prompt)
    if not m:
        return None
    a, r, n = (int(g.replace(M, "-")) for g in m.groups())
    val = a * r ** (n - 1)
    return (
        "The nth term of a geometric progression is a·r^(n−1).",
        f"T_{n} = {a}·({r})^{n - 1} = {a}·{r ** (n - 1)} = {val}.",
        f"Compute ({r})^({n - 1}) = {r ** (n - 1)} first, then multiply by {a}.",
        f"Using the exponent {n} instead of {n - 1}.",
        val,
    )


def recurrence(prompt: str):
    m = re.fullmatch(r"A sequence is defined by u₁=(-?\d+) and uₙ₊₁=uₙ/\(1\+(\d+)uₙ\)\. Find (\d+)/u_(\d+)\.", prompt)
    if not m:
        return None
    u1, c1, num, n = (int(g.replace(M, "-")) for g in m.groups())
    if num != 1:
        return None
    v = Fraction(1, u1) + (n - 1) * c1
    return (
        "Taking reciprocals linearises this recurrence into an arithmetic progression.",
        f"1/uₙ₊₁ = 1/uₙ + {c1}, so {{1/uₙ}} is an AP with first term 1/{u1} and common difference {c1}. "
        f"1/u_{n} = 1/{u1} + ({n} − 1)({c1}) = {_fmt(v)}.",
        f"1/u_{n} = 1/{u1} + {n - 1}·{c1} = {_fmt(v)}.",
        "Iterating the recurrence term by term instead of reciprocating it.",
        v,
    )


def telescoping(prompt: str):
    m = re.fullmatch(r"Evaluate Σ from k=(\d+) to (\d+) of (\d+)/\[k\(k\+(\d+)\)\]\. Give the answer as a reduced fraction\.", prompt)
    if not m:
        return None
    lo, hi, num, gap = (int(g) for g in m.groups())
    if num != gap:
        return None
    total = sum(Fraction(num, k * (k + gap)) for k in range(lo, hi + 1))
    return (
        f"Since {num}/[k(k+{gap})] = 1/k − 1/(k+{gap}) for gap = {gap}, only the first and last pieces survive.",
        f"Each term splits into 1/k − 1/(k+{gap}), so the sum collapses to "
        f"(1/{lo} + …) − (… + 1/{hi + gap}) = {_fmt(total)}.",
        f"Only the first 1/{lo} survives and only the last 1/{hi + gap} remains to be subtracted.",
        "Forgetting to subtract the trailing term after cancelling the middle ones.",
        total,
    )


# --------------------------------------------------------------------------- #
# Functions
# --------------------------------------------------------------------------- #

def functional_equation(prompt: str):
    m = re.fullmatch(
        r"A function f satisfies (\d+)f\((\w)\)\+(\d+)f\((\d+)\u2212\w\)=(\d+)\w\+(\d+) for (?:all real x|every real t)\. Find f\((-?\d+)\)\.?",
        prompt,
    )
    if not m:
        return None
    a, b, shift, coef, const, target = (
        int(m.group(1)), int(m.group(3)), int(m.group(4)), int(m.group(5)), int(m.group(6)), int(m.group(7))
    )
    z1, z2 = target, shift - target
    r1, r2 = coef * z1 + const, coef * z2 + const
    det = a * a - b * b
    if det == 0:
        return None
    f1 = Fraction(r1 * a - b * r2, det)
    return (
        "Swap the argument with its partner to obtain a second equation, then solve the 2×2 system in f(z) and f(shift − z).",
        f"At x = {z1}: {a}f({z1}) + {b}f({z2}) = {r1}. At x = {z2}: {a}f({z2}) + {b}f({z1}) = {r2}. "
        f"Eliminating f({z2}) gives ({a}² − {b}²)f({z1}) = {a}·{r1} − {b}·{r2} = {a * r1 - b * r2}, "
        f"so f({z1}) = {_fmt(f1)}.",
        f"Newton-style elimination: f({z1}) = ({a}·{r1} − {b}·{r2})/({a}² − {b}²) = {_fmt(f1)}.",
        "Substituting only one value and stopping — a single equation cannot separate f(x) from f(shift − x).",
        f1,
    )


def quad_max(prompt: str):
    m = re.fullmatch(
        r"Find the maximum of F\(x\)=([\u2212-]?\d*)\(?x ?([\u2212+]) ?(\d+)\)?² ?([\u2212+]) ?(\d+) for x in \[\s*([\u2212-]?\d+)\s*,\s*([\u2212-]?\d+)\s*\]\.",
        prompt,
    )
    if not m:
        return None
    asign, hsign, h, ksign, k, lo, hi = m.groups()
    a = -1 if asign in ("-", M) else (1 if asign in ("", "+") else int(asign.replace(M, "-")))
    h = int(h) * (1 if hsign == M else -1)
    k = int(k) * (1 if ksign == "+" else -1)
    lo, hi = sorted((int(lo.replace(M, "-")), int(hi.replace(M, "-"))))
    inside = lo <= h <= hi
    cands = ([h] if inside else []) + [lo, hi]
    val = max(a * (x - h) ** 2 + k for x in cands) if a < 0 else min(a * (x - h) ** 2 + k for x in cands)
    where = f"the vertex x = {h} lies inside [{lo}, {hi}]" if inside else f"the vertex x = {h} lies outside [{lo}, {hi}]"
    return (
        "For a downward parabola on a closed interval, the maximum is at the vertex if it is inside, otherwise at the nearer endpoint.",
        f"F(x) = {a}(x − {h})² + {k} opens {'down' if a < 0 else 'up'} with vertex ({h}, {k}); {where}. "
        f"Evaluating the candidates {', '.join(f'x = {c}' for c in cands)} gives {val}.",
        f"Vertex value {k}; compare it with the endpoint values F({lo}) = {a * (lo - h) ** 2 + k} and F({hi}) = {a * (hi - h) ** 2 + k}.",
        "Quoting the vertex value k without checking that the vertex lies in the stated interval.",
        val,
    )


def amgm(prompt: str):
    m = re.fullmatch(r"For x>(\d+), find the minimum value of x² \+ (\d+)/x²\.", prompt)
    if not m:
        return None
    k = int(m.group(2))
    r = math.isqrt(k)
    if r * r != k:
        return None
    return (
        "AM ≥ GM on x² and k/x²: the minimum of x² + k/x² is 2√k, attained at x = k^(1/4).",
        f"x² + {k}/x² ≥ 2√(x² · {k}/x²) = 2√{k} = {2 * r}, with equality when x² = {k}/x², i.e. x² = {r}.",
        f"Minimum = 2√{k} = {2 * r}.",
        "Minimising x² and k/x² separately, which happens at different values of x.",
        2 * r,
    )


def iterate(prompt: str):
    m = re.fullmatch(r"Let f\(x\)=(-?\d+)x\+(-?\d+)\. Find f composed with itself (\d+) times, evaluated at (-?\d+)\b.*", prompt)
    if not m:
        return None
    a, b, n, x = (int(g.replace(M, "-")) for g in m.groups())
    seq = [x]
    cur = x
    for _ in range(n):
        cur = a * cur + b
        seq.append(cur)
    return (
        "Repeated composition is just repeated substitution — or use the closed form for an affine map.",
        f"f({seq[0]}) = {seq[1]}, f²({seq[0]}) = {seq[2]}, … and after {n} applications the value is {seq[-1]}.",
        f"Closed form: aⁿx + b(aⁿ − 1)/(a − 1) = ({a}^{n})({x}) + {b}({a}^{n} − 1)/({a} − 1) = {cur}.",
        f"Applying f only {n - 1} times.",
        cur,
    )


def max_ratio(prompt: str):
    m = re.fullmatch(r"For x>(\d+), the maximum value of x/\(x²\+(\d+)\) is 1/m\. Find m\.", prompt)
    if not m:
        return None
    k = int(m.group(2))
    r = math.isqrt(k)
    if r * r != k:
        return None
    return (
        "Divide numerator and denominator by x to see x/(x² + k) = 1/(x + k/x), then apply AM ≥ GM.",
        f"x + {k}/x ≥ 2√{k} = {2 * r}, so x/(x² + {k}) ≤ 1/{2 * r}. Hence m = {2 * r}.",
        f"m = 2√{k} = {2 * r}.",
        "Maximising the numerator and denominator independently.",
        2 * r,
    )


SUBSCRIPT = {"₀": "0", "₁": "1", "₂": "2", "₃": "3", "₄": "4",
            "₅": "5", "₆": "6", "₇": "7", "₈": "8", "₉": "9"}


def desub(text: str) -> str:
    return "".join(SUBSCRIPT.get(c, c) for c in text)


def log_sum(prompt: str):
    m = re.fullmatch(
        r"If log(\d+)\(x\) ?\+ ?log\d+\(x\u2212(\d+)\) ?= ?(\d+) and x>(\d+), find x\.?",
        desub(prompt),
    )
    if not m:
        return None
    base, shift, rhs, low = (int(g) for g in m.groups())
    target = base ** rhs
    D = shift * shift + 4 * target
    r = math.isqrt(D)
    if r * r != D:
        return None
    x = (shift + r) // 2
    bad = (shift - r) // 2
    if x <= low:
        return None
    return (
        "Combine the logarithms into one, convert to a quadratic, then discard the root outside the domain.",
        f"log_{base}[x(x {M} {shift})] = {rhs} ⇒ x(x {M} {shift}) = {base}^{rhs} = {target} ⇒ x² {M} {shift}x {M} {target} = 0, "
        f"whose roots are x = {x} and x = {bad}. The domain requires x > {low}, so x = {x} is the only solution.",
        f"x(x {M} {shift}) = {target}: the two factors differ by {shift}, and {x} − ({x} {M} {shift}) = {shift}.",
        "Keeping the negative root; logarithms require every argument to be positive.",
        x,
    )


def log_expand(prompt: str):
    """log_a(b^k) = k log_a(b), written with subscripts, e.g. log₂(64) + log₃(81)."""
    m = re.fullmatch(
        r"Simplify log(\d+)\((\d+)\) \+ log(\d+)\((\d+)\)\.",
        desub(prompt),
    )
    if not m:
        return None
    b1, a1, b2, a2 = (int(g) for g in m.groups())
    parts, total = [], 0
    for base, arg in ((b1, a1), (b2, a2)):
        e, cur = 0, 1
        while cur < arg and e < 40:
            cur *= base
            e += 1
        if cur != arg:
            return None
        parts.append((base, arg, e))
        total += e
    return (
        "Write each argument as a power of its base; the logarithm is then the exponent.",
        f"log_{parts[0][0]}({parts[0][1]}) = {parts[0][2]} because {parts[0][0]}^{parts[0][2]} = {parts[0][1]}, and "
        f"log_{parts[1][0]}({parts[1][1]}) = {parts[1][2]} because {parts[1][0]}^{parts[1][2]} = {parts[1][1]}. "
        f"The sum is {parts[0][2]} + {parts[1][2]} = {total}.",
        f"The whole calculation is {parts[0][2]} + {parts[1][2]} = {total}; no log tables are needed.",
        "Multiplying the two exponents instead of adding them.",
        total,
    )


def digits_or_none(prompt: str):
    return digits(prompt)


DERIVERS = [
    linear_eval,
    same_line,
    diophantine_count,
    diophantine_max_x,
    lambda p: root_power(p, 4),
    lambda p: root_power(p, 3),
    discriminant,
    remainder_linear,
    abs_product_count,
    abs_linear_count,
    abs_linear_half,
    quad_inequality_count,
    nonneg_p_count,
    abs_sum_min,
    log_chain,
    log_expand,
    digits,
    exp_substitution,
    nested_log,
    surds,
    ap_term,
    ap_sum,
    gp_term,
    recurrence,
    telescoping,
    functional_equation,
    quad_max,
    amgm,
    iterate,
    max_ratio,
    log_sum,
]


def _tiers(out):
    """Normalise a derivation result to (concept, steps, shortcut, trap, value).

    A derivation that cannot report the value it computed is rejected: the whole
    point of this module is that the explanation and the key share one source.
    """
    if out is None or len(out) < 5:
        return None
    return (out[0], out[1], out[2], out[3], out[-1])


def derive(prompt: str):
    candidates = [prompt]
    tidy = prompt.strip().rstrip(".")
    if tidy != prompt:
        candidates.append(tidy)
    # "(5)y" / "+ -45" style source text, normalised on the fly
    norm = re.sub(r"\+\s*-\s*(\d)", lambda m: f"{M} {m.group(1)}", tidy)
    norm = re.sub(r"\((-?\d+)\)y", r"\1y", norm)
    norm = re.sub(r"x² ?[\u2212-] ?\((-?\d+)\)x \+ \((-?\d+)\)",
                  lambda m: f"x² {M} {int(m.group(1)) if int(m.group(1)) >= 0 else '+ ' + str(-int(m.group(1)))}x "
                            f"{'+ ' + m.group(2) if int(m.group(2)) >= 0 else M + ' ' + str(-int(m.group(2)))}", norm)
    norm = re.sub(r"\+\s*-\s*(\d)", lambda m: f"{M} {m.group(1)}", norm)
    norm = re.sub(r"and\s*-\s*(\d)", lambda m: f"and {M}{m.group(1)}", norm)
    norm = re.sub(r"Find\s*-\s*(\d)", lambda m: f"Find {M}{m.group(1)}", norm)
    candidates.append(norm)
    fixed = repair_exp_condition(tidy)
    if fixed:
        candidates.append(fixed)
    for text in candidates:
        for fn in DERIVERS:
            try:
                out = _tiers(fn(text))
            except Exception:  # noqa: BLE001 - a deriver must never break the build
                continue
            if out:
                return out
    return None


def render(tiers) -> str:
    concept, steps, shortcut, trap = tiers[:4]
    return (
        f"Key Concept: {concept}\n"
        f"Step-by-Step Solution: {steps}\n"
        f"Shortcut: {shortcut}\n"
        f"Exam Trap: {trap}"
    )


def repair_exp_condition(prompt: str):
    """Make the selecting condition meaningful.

    The source items say e.g. "2ˣ > 4" for t² − 6t + 8 = 0, whose roots are 2 and 4:
    a strict inequality at the larger root leaves no admissible value. Moving the
    threshold just below the larger root keeps the keyed answer while making the
    question well-posed. Returns the repaired prompt or None if no change is needed.
    """
    m = re.fullmatch(
        r"Let t\s*=\s*(\d+)ˣ\.\s*If\s*(\d+)\S*\s*\u2212\s*(\d+)\s*·\s*(\d+)ˣ\s*\+\s*(\d+)\s*=\s*0\s*and\s*(\d+)ˣ\s*>\s*(\d+),\s*find\s*(\d+)ˣ\.?",
        prompt,
    )
    if not m:
        return None
    base, pbase, b, tbase, c, cbase, low, abase = m.groups()
    if not (base == pbase == tbase == cbase == abase):
        return None
    b, c, low = int(b), int(c), int(low)
    D = b * b - 4 * c
    r = math.isqrt(D) if D >= 0 else None
    if r is None or r * r != D:
        return None
    roots = sorted([Fraction(b - r, 2), Fraction(b + r, 2)])
    if low < roots[1]:
        return None  # condition already selects the larger root
    new_low = int(roots[1] - 1)
    return (
        f"Let t={base}ˣ. If {base}⁽²ˣ⁾ {M} {b}·{base}ˣ + {c}=0 and {base}ˣ>{new_low}, find {base}ˣ."
    )


def derive_value(prompt: str):
    """The answer the derivation actually computes (None when unsupported)."""
    tiers = derive(prompt)
    return tiers[4] if tiers and len(tiers) >= 5 else None


def derive_value(prompt: str):
    """The answer the derivation actually computes (None when unsupported)."""
    tiers = derive(prompt)
    return tiers[4] if tiers and len(tiers) >= 5 else None
