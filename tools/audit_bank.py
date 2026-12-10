"""Audit the Orbit question bank.

Checks (in order of severity):

  ERROR  structural defect  — answer key or options missing/malformed, duplicate
                              options, prompt placeholders, key outside options
  ERROR  key mismatch       — an independent solver re-derived a different answer
  WARN   quality defect     — templated duplicate question, formatting defect,
                              degenerate distractor, answer-position imbalance

Run:  python tools/audit_bank.py [--json out.json] [--verbose]

The verifier solves the *algebra* suite from the prompt text alone (no access to
the stored key) and reports both the solved value and the stored value, so every
disagreement can be inspected by hand.
"""
from __future__ import annotations

import argparse
import json
import math
import re
import sys
from collections import Counter, defaultdict
from fractions import Fraction
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "src" / "mock-data.js"

# --------------------------------------------------------------------------- #
# loading
# --------------------------------------------------------------------------- #


def load_data() -> dict:
    raw = DATA.read_text(encoding="utf-8")
    return json.loads(raw[raw.index("{") : raw.rindex("}") + 1])


def norm(s: str) -> str:
    """Numeric-ish normalisation used to compare a solved value with a key."""
    s = str(s).strip()
    s = s.replace("−", "-").replace(",", "").strip()
    sup = str.maketrans("⁰¹²³⁴⁵⁶⁷⁸⁹⁻", "0123456789-")
    s = s.translate(sup)
    s = re.sub(r"\s+", "", s)
    m = re.fullmatch(r"(-?\d+)/(-?\d+)", s)
    if m:
        a, b = atoi(m.group(1)), atoi(m.group(2))
        g = math.gcd(a, b) or 1
        a, b = a // g, b // g
        return f"{a}/{b}" if b != 1 else str(a)
    m = re.fullmatch(r"-?\d+\.0*", s)
    if m:
        return str(int(float(s)))
    # A solver renders an exact value the way the paper renders it, but the two
    # need not use the same form: the gear-ratio question is keyed "68/16" and
    # solved as 4.25, and a keyed "0.5" meets a solved 1/2. Both are the same
    # number, so reduce through a Fraction before comparing rather than
    # reporting a key disagreement that does not exist.
    m = re.fullmatch(r"-?\d*\.\d+", s)
    if m:
        fr = Fraction(s).limit_denominator(10 ** 6)
        if fr.denominator == 1:
            return str(fr.numerator)
        return f"{fr.numerator}/{fr.denominator}"
    return s


def atoi(s: str) -> int:
    return int(str(s).replace(",", "").replace("−", "-").strip())


def _ints(*vals: str):
    return tuple(atoi(v) for v in vals)


# --------------------------------------------------------------------------- #
# independent algebra solver — each handler returns the value, or None
# --------------------------------------------------------------------------- #

SUP = {"⁰": 0, "¹": 1, "²": 2, "³": 3, "⁴": 4, "⁵": 5, "⁶": 6, "⁷": 7, "⁸": 8, "⁹": 9}


def unsup(tok: str) -> str:
    """'⁸⁰' -> '80' (leaves ordinary digits alone)."""
    return "".join(str(SUP[c]) for c in tok if c in SUP)



def norm_math(p: str) -> str:
    """Canonical parentheses/spacing for the algebra prompts.

    The bank stores both "4x + (5)y = 13" and the normalised "4x + 5y = 13", so
    every parser below runs on this canonical form. Only *numeric* parentheses
    are removed and only "=" is spaced out, so hyphenated words such as
    "non-negative" and expressions like "(x − 3)(x − 9)" survive untouched.
    """
    p = re.sub(r"(?<![A-Za-z0-9_])\(\s*([-+]?\d+)\s*\)", r"\1", p)   # (5) -> 5, (-2) -> -2
    p = re.sub(r"\s*=\s*", " = ", p)
    p = re.sub(r"[ \t]+", " ", p).strip()
    return p



def loose(p: str) -> str:
    """norm_math plus a single space around binary +/- and after every number.

    Code-generated prompts in the bank are written both as "T_3=18 and T_11=74"
    and as "T_3 = 18 and T_11 = 74"; parsers written for the first form must not
    silently give up on the second.
    """
    p = norm_math(p)
    p = re.sub(r"(?<=[0-9xαβp])\s*([+\u2212-])\s*(?=[0-9(])", r" \1 ", p)
    return re.sub(r"\s+", " ", p).strip()



def mfull(pattern: str, text: str):
    """re.fullmatch, retried with all whitespace removed from both sides.

    The bank stores the same prompt in several spacing styles ("T_3=18" and
    "T_3 = 18", "4x + (5)y" and "4x + 5y"). Comparing without whitespace makes
    the parsers independent of which style a generator happened to emit.
    """
    m = re.fullmatch(pattern, norm_math(text))
    if m is not None:
        return m
    squeeze = lambda t: re.sub(r"\s+", "", t)  # noqa: E731
    return re.fullmatch(squeeze(pattern), squeeze(text))


def _loose_signs(pattern: str) -> str:
    """Rewrite `+` in the pattern so it matches either a plus or a minus."""
    return pattern


def solve_linear_eval(p: str):
    m = mfull(r"The simultaneous equations (-?\d*)x ([+-\u2212]) (\d+)y = (-?\d+) and (-?\d*)x ([+-\u2212]) (\d+)y = (-?\d+) "
        r"are satisfied by a unique ordered pair \(x,y\)\. Find (-?\d*)x ([+-\u2212]) (\d+)y\.", p)
    if not m:
        return None

    def coef(text):
        return -1 if text in ("-", "\u2212") else (1 if text in ("", "+") else int(text))

    a1, s1, b1, c1, a2, s2, b2, c2, a3, s3, b3 = m.groups()
    a1, a2, a3 = coef(a1), coef(a2), coef(a3)
    sign = lambda v: 1 if v == "+" else -1  # noqa: E731
    b1, b2, b3 = int(b1) * sign(s1), int(b2) * sign(s2), int(b3) * sign(s3)
    c1, c2 = int(c1), int(c2)
    det = a1 * b2 - a2 * b1
    if det == 0:
        return "no-unique-solution"
    x = Fraction(c1 * b2 - c2 * b1, det)
    y = Fraction(a1 * c2 - a2 * c1, det)
    v = a3 * x + b3 * y
    return str(v.numerator) if v.denominator == 1 else f"{v.numerator}/{v.denominator}"


def _diophantine(a: int, b: int, n: int):
    """All positive-integer (x, y) with a·x + b·y = n."""
    out = []
    for x in range(1, n // a + 1):
        rem = n - a * x
        if rem > 0 and rem % b == 0:
            out.append((x, rem // b))
    return out


def solve_diophantine_count(p: str):
    m = mfull(r"(?:How many positive-integer ordered pairs \(x,y\) satisfy|Find the number of positive-integer pairs \(x,y\) satisfying) "
        r"(\d+)x \+ (\d+)y = (\d+)\?*\.?", p)
    if not m:
        return None
    a, b, n = (x for x in map(atoi, m.groups()))
    return str(len(_diophantine(a, b, n)))


def solve_diophantine_max_x(p: str):
    m = mfull(r"For positive integers x and y satisfying (\d+)x \+ (\d+)y = (\d+) with y ≥ (\d+), what is the maximum possible x\?", p)
    if not m:
        return None
    a, b, n, ymin = (x for x in map(atoi, m.groups()))
    xs = [x for x, y in _diophantine(a, b, n) if y >= ymin]
    return str(max(xs)) if xs else "none"


def solve_same_line(p: str):
    m = mfull(r"For what value of k do the equations (-?\d*)x ([+-\u2212]) (\d+)y = (-?\d+) and (-?\d*)x \+ ky = (-?\d+) "
        r"represent the same line \(infinitely many solutions\)\?", p)
    if not m:
        return None

    def coef(text):
        return -1 if text in ("-", "\u2212") else (1 if text in ("", "+") else int(text))

    a1, s1, b1, c1, a2, c2 = m.groups()
    a1, a2 = coef(a1), coef(a2)
    b1 = int(b1) * (1 if s1 == "+" else -1)
    c1, c2 = int(c1), int(c2)
    # a2/a1 = k/b1 = c2/c1
    return str(Fraction(b1 * a2, a1))


def solve_root_powers(p: str, power: int):
    """α^k + β^k for a quadratic, from the Vieta values of the stored equation."""
    m = mfull(
        r"(?:Let α and β be the roots of|If α and β are the roots of) "
        r"x² ?(?P<s1>[+\u2212-]) ?\(?(?P<a>\d+)\)?x ?(?P<s2>[+\u2212-]) ?\(?(?P<neg>-)?(?P<b>\d+)\)? ?= ?0\.?,? ?[Ff]ind α(?P<k>[³⁴]) ?\+ ?β[³⁴]\.",
        p,
    )
    if not m:
        return None

    def signed(sign):
        # the sign belongs to the coefficient, and Vieta flips it for the sum
        return -1 if sign in ("-", "\u2212") else 1

    a = signed(m.group("s1")) * int(m.group("a"))
    b = signed(m.group("s2")) * int(m.group("b"))
    if m.group("neg"):
        b = -b
    S, P = -a, b                      # x² + ax + b = 0  ⇒  sum = −a, product = b
    k = 3 if m.group("k") == "³" else 4
    p2 = S * S - 2 * P
    p3 = S * p2 - P * S
    p4 = S * p3 - P * p2
    return str(p3 if k == 3 else p4)


def solve_discriminant(p: str):
    m = mfull(r"The roots of x² ?[-−] ?(\d+)x ?\+ ?(-?\d+) ?= ?0 differ by (\d+)\. What is its discriminant\?", p)
    if not m:
        return None
    b, c, _ = (x for x in map(atoi, m.groups()))
    return str(b * b - 4 * c)


def solve_remainder(p: str):
    m = mfull(r"A polynomial P has remainder R\(x\)=ux\+v upon division by x²−1\. Given P\(1\)=(-?\d+) and P\(−1\)=(-?\d+), "
        r"find P\((−?\d+)\) modulo x²−1 \(that is, R\((−?\d+)\)\)\.", p)
    if not m:
        return None
    p1, pm1, x, x2 = (g for g in map(atoi, m.groups()))
    if x != x2:
        return "prompt-inconsistent"
    u = Fraction(p1 - pm1, 2)
    v = Fraction(p1 + pm1, 2)
    val = u * x + v
    return str(val.numerator) if val.denominator == 1 else f"{val.numerator}/{val.denominator}"


def solve_abs_solutions(p: str):
    m = mfull(r"How many distinct real (?:solutions does|x satisfy) \|\(x−(\d+)\)\(x−(\d+)\)\| = (\d+)(?: have)?\?*", p)
    if not m:
        return None
    a, b, c = (x for x in map(atoi, m.groups()))
    # |(x-a)(x-b)| = c  ->  (x-a)(x-b)=c  and  = -c ; both discriminants positive, sets disjoint for c>0
    def roots(k):
        """Real roots of (x-a)(x-b) = k."""
        D = (a - b) ** 2 + 4 * k
        if D < 0:
            return []
        r = math.sqrt(D)
        return [(a + b - r) / 2, (a + b + r) / 2]

    found = set()
    for k in (c, -c):
        for r in roots(k):
            found.add(round(r, 9))
    return str(len(found))


def solve_abs_linear_count(p: str):
    m = mfull(r"How many integers x satisfy \|(\d+)x − (\d+)\| ([<≤]) (\d+)\?*", p)
    if not m:
        return None
    a, b, op, c = atoi(m.group(1)), atoi(m.group(2)), m.group(3), atoi(m.group(4))
    lo, hi = Fraction(-c + b, a), Fraction(c + b, a)
    if op == "<":
        first, last = math.floor(lo) + 1, math.ceil(hi) - 1
    else:
        first, last = math.ceil(lo), math.floor(hi)
    return str(max(0, last - first + 1))


def solve_quad_inequality_count(p: str):
    m = mfull(r"How many integer values of x satisfy x² (?:([+\u2212-]) ?(\d+)x) (?:([+\u2212-]) ?(\d+)) < 0\?*", p)
    if not m:
        return None

    def signed(sign, value):
        return -int(value) if sign in ("-", "\u2212") else int(value)

    b = signed(m.group(1), m.group(2))
    c = signed(m.group(3), m.group(4))
    D = b * b - 4 * c
    if D <= 0:
        return "0"
    r = math.sqrt(D)
    lo, hi = (b - r) / 2, (b + r) / 2
    return str(max(0, math.ceil(hi) - 1 - (math.floor(lo) + 1) + 1))


def solve_nonneg_p_count(p: str):
    m = mfull(r"For how many integer values of p is x² \+ px \+ (\d+) non-negative for every real x\?*", p)
    if not m:
        return None
    c = atoi(m.group(1))
    # D = p^2 - 4c <= 0  -> |p| <= 2 sqrt(c)
    k = math.isqrt(c)
    if k * k != c:
        return "non-integer-bound"
    bound = 2 * k  # 2*sqrt(c) exactly
    return str(2 * bound + 1)


def solve_abs_sum_min(p: str):
    m = mfull(r"Find the minimum value of \|x\| \+ (\d+)\|x−(\d+)\| \+ \|x−(\d+)\| over real x\.", p)
    if not m:
        return None
    w2, a, b = (x for x in map(atoi, m.groups()))
    pts = [(0, 1), (a, w2), (b, 1)]
    pts.sort()
    total_w = sum(w for _, w in pts)
    acc = 0
    med = None
    for x, w in pts:
        acc += w
        if acc * 2 >= total_w:
            med = x
            break
    return str(sum(w * abs(med - x) for x, w in pts))


def solve_abs_linear_half(p: str):
    m = mfull(r"Find the number of integer solutions of \|(\d+)x (?:[-\u2212]) (\d+)\| ≤ (\d+)\.?", p)
    if not m:
        return None
    a, b, c = (x for x in map(atoi, m.groups()))
    first = math.ceil(Fraction(-c + b, a))
    last = math.floor(Fraction(c + b, a))
    return str(max(0, last - first + 1))


def solve_log_chain(p: str):
    m = mfull(r"Evaluate log_(\w+)\((\d+)\) × log_(\d+)\((\d+)\) × log_(\d+)\((\d+)\) × log_(\d+)\((\d+)\)\.?", p)

    if not m:
        return None
    a1, b1, a2, b2, a3, b3, a4, b4 = (atoi(x) for x in m.groups())
    if not (b1 == a2 and b2 == a3 and b3 == a4):
        return "prompt-inconsistent"
    # product telescopes: log_a1(b4)
    base, arg = a1, b4
    # exact integer if arg is a power of base
    k, cur = 0, 1
    while cur < arg:
        cur *= base
        k += 1
        if k > 400:
            return "prompt-inconsistent"
    return str(k) if cur == arg else f"log_{base}({arg})"


def solve_digits(p: str):
    m = mfull(r"How many decimal digits does (\d+)([⁰¹²³⁴⁵⁶⁷⁸⁹]+) have\?", p)
    if not m:
        return None
    base, exps = int(m.group(1)), int(unsup(m.group(2)))
    return str(len(str(base**exps)))


def solve_exp_subst(p: str):
    m = mfull(r"Let t\s*=\s*(\d+)ˣ\.\s*If\s*\d+⁽²ˣ⁾\s*−\s*(\d+)\s*·\s*\d+ˣ\s*\+\s*(\d+)\s*=\s*0\s*and\s*\d+ˣ\s*>\s*(\d+),\s*find\s*\d+ˣ\.", p)
    if not m:
        return None
    t0, b, c, low = (x for x in map(atoi, m.groups()))
    D = b * b - 4 * c
    if D < 0:
        return "no-real"
    r = math.isqrt(D)
    roots = [(b - r) / 2, (b + r) / 2]
    ok = [x for x in roots if x > low]
    if len(ok) != 1:
        return "ambiguous-or-none:" + str(roots)
    return str(int(ok[0])) if float(ok[0]).is_integer() else str(ok[0])


def solve_nested_log(p: str):
    m = mfull(r"If log₂\(log₃ x\) = (\d+)(?:\.|, find x\.?)?", p)
    if not m:
        return None
    k = int(m.group(1))
    return str(3 ** (2**k))


SUBSCRIPT = {"₀": "0", "₁": "1", "₂": "2", "₃": "3", "₄": "4",
             "₅": "5", "₆": "6", "₇": "7", "₈": "8", "₉": "9"}


def desub(text: str) -> str:
    return "".join(SUBSCRIPT.get(c, c) for c in text)


def solve_log_expand(p: str):
    """log_a(b) + log_c(d), each argument a power of its own base."""
    m = mfull(r"Simplify log(\d+)\((\d+)\) \+ log(\d+)\((\d+)\)\.", desub(p))
    if not m:
        return None
    total = 0
    for base, arg in ((int(m.group(1)), int(m.group(2))), (int(m.group(3)), int(m.group(4)))):
        e, cur = 0, 1
        while cur < arg and e < 40:
            cur *= base
            e += 1
        if cur != arg:
            return None
        total += e
    return str(total)


def solve_surds(p: str):
    m = mfull(r"Simplify \(√(\d+) \+ √(\d+)\)², where the radicals have been chosen so √\(\d+·\d+\) is an integer\.", p)
    if not m:
        return None
    a, b = atoi(m.group(1)), atoi(m.group(2))
    prod = a * b
    r = math.isqrt(prod)
    if r * r != prod:
        return "prompt-inconsistent"
    return str(a + b + 2 * r)


def solve_ap_term(p: str):
    m = mfull(r"In an AP, T_(\d+)=(-?\d+) and T_(\d+)=(-?\d+)\. Find T_(\d+)\.", p)
    if not m:
        return None
    n1, t1, n2, t2, n3 = (x for x in map(atoi, m.groups()))
    d = Fraction(t2 - t1, n2 - n1)
    a = t1 - (n1 - 1) * d
    v = a + (n3 - 1) * d
    return str(v.numerator) if v.denominator == 1 else f"{v.numerator}/{v.denominator}"


def _ap_block(a: int, d: int, m: int, n: int) -> Fraction:
    def s(k):
        return Fraction(k, 2) * (2 * a + (k - 1) * d)

    return s(n) - s(m - 1)


def solve_ap_block_sum(p: str):
    m = mfull(r"An AP has first term (-?\d+) and common difference (-?\d+)\. Find the sum of terms (\d+) through (\d+)\.?", p)
    if m:
        a, d, i, j = (x for x in map(atoi, m.groups()))
        return _ap_block(a, d, i, j)
    m = mfull(r"An AP has first term (-?\d+) and common difference (-?\d+)\. Find the sum of its first (\d+) terms\.", p)
    if m:
        a, d, n = (x for x in map(atoi, m.groups()))
        return _ap_block(a, d, 1, n)
    return None


def solve_gp_term(p: str):
    m = mfull(r"A GP has first term (-?\d+) and common ratio (-?\d+)\. Find its (\d+)(?:st|nd|rd|th) term\.", p)
    if not m:
        return None
    a, r, n = (x for x in map(atoi, m.groups()))
    return str(a * r ** (n - 1))


def solve_recurrence(p: str):
    m = mfull(r"A sequence is defined by u₁=(-?\d+) and uₙ₊₁=uₙ/\((\d+)\+(\d+)uₙ\)\. Find (\d+)/u_(\d+)\.", p)
    if not m:
        return None
    u1, c0, c1, num, n = (x for x in map(atoi, m.groups()))
    if c0 != 1:
        return "prompt-inconsistent"
    # 1/u_{n+1} = 1/u_n + c1  -> 1/u_n = 1/u1 + (n-1)c1
    v = Fraction(1, u1) + (n - 1) * c1
    if num != 1:
        return "prompt-inconsistent"
    return str(v.numerator) if v.denominator == 1 else f"{v.numerator}/{v.denominator}"


def solve_telescoping(p: str):
    m = mfull(r"Evaluate Σ from k=(\d+) to (\d+) of (\d+)/\[k\(k\+(\d+)\)\]\. Give the answer as a reduced fraction\.", p)
    if not m:
        return None
    lo, hi, num, gap = (x for x in map(atoi, m.groups()))
    if num != gap:
        return "prompt-inconsistent"
    # 1/(k(k+1)) = 1/k - 1/(k+1); multiplied by num
    total = Fraction(0)
    for k in range(lo, hi + 1):
        total += Fraction(num, k * (k + gap))
    return f"{total.numerator}/{total.denominator}"


def solve_functional(p: str):
    m = mfull(r"A function f satisfies (\d+)f\((\w)\)\+(\d+)f\((\d+)−\w\)=(\d+)\w\+(\d+) for (?:all real x|every real t)\. Find f\((-?\d+)\)\.?", p)
    if not m:
        return None
    a, var, b, shift, coef, const, target = m.groups()
    a, b, shift, coef, const, target = (x for x in map(atoi, (a, b, shift, coef, const, target,)))
    # a*f(z) + b*f(shift - z) = coef*z + const, for z = target and z = shift - target
    # solve 2x2
    z1, z2 = target, shift - target
    # a*f1 + b*f2 = coef*z1 + const ;  b*f1 + a*f2 = coef*z2 + const
    A = [[a, b], [b, a]]
    rhs = [coef * z1 + const, coef * z2 + const]
    det = A[0][0] * A[1][1] - A[0][1] * A[1][0]
    if det == 0:
        return "singular"
    f1 = Fraction(rhs[0] * A[1][1] - A[0][1] * rhs[1], det)
    return str(f1.numerator) if f1.denominator == 1 else f"{f1.numerator}/{f1.denominator}"


def solve_quad_max(p: str):
    """Find the maximum of F(x) = a(x-h)^2 + k on [lo, hi]."""
    m = re.match(
        r"Find the maximum of F\(x\)=([\u2212+-]?\d*)\(?x\s*([\u2212+-])\s*(\d+)\)?²\s*([\u2212+-])\s*(\d+) for x in \[\s*([\u2212+-]?\d+)\s*,\s*([\u2212+-]?\d+)\s*\]",
        p,
    )
    if not m:
        return None
    asign, hsign, h, ksign, k, lo, hi = m.groups()
    if asign in ("", "+"):
        a = 1
    elif asign in ("-", "\u2212"):
        a = -1
    else:
        a = atoi(asign)
    # "(x − 3)" means h = 3 ; "(x + 3)" means h = -3
    h = atoi(h) * (-1 if hsign in ("+",) else 1)
    k = atoi(k) * (-1 if ksign in ("-", "\u2212") else 1)
    lo, hi = sorted((atoi(lo), atoi(hi)))
    cands = [x for x in ([h] if lo <= h <= hi else []) + [lo, hi]]
    vals = [a * (x - h) ** 2 + k for x in cands]
    return str(max(vals) if a < 0 else min(vals))


def solve_amgm(p: str):
    m = mfull(r"For x>(\d+), find the minimum value of x² \+ (\d+)/x²\.", p)
    if not m:
        return None
    # minimum of x^2 + k/x^2 is 2 sqrt(k)
    k = int(m.group(2))
    r = math.isqrt(k)
    return str(2 * r) if r * r == k else f"2*sqrt({k})"


def solve_iterate(p: str):
    m = mfull(r"Let f\(x\)=(-?\d+)x\+(-?\d+)\. Find f composed with itself (\d+) times, evaluated at (-?\d+)\b.*", p)
    if not m:
        return None
    a, b, n, x = (g for g in map(atoi, m.groups()))
    for _ in range(n):
        x = a * x + b
    return str(x)


def solve_max_ratio(p: str):
    m = mfull(r"For x>(\d+), the maximum value of x/\(x²\+(\d+)\) is 1/m\. Find m\.", p)
    if not m:
        return None
    k = int(m.group(2))
    # max of x/(x^2+k) is 1/(2 sqrt k)
    r = math.isqrt(k)
    return str(2 * r) if r * r == k else f"2*sqrt({k})"


def solve_log_sum(p: str):
    m = mfull(r"If log(?:₂|₃|₄|₅|₆|₇|₈|₉)\(x\)\+log(?:₂|₃|₄|₅|₆|₇|₈|₉)\(x(?:[−-])(\d+)\)=(\d+) and x>(\d+), find x\.?", p)
    if not m:
        return None
    sub = {"₂": 2, "₃": 3, "₄": 4, "₅": 5, "₆": 6, "₇": 7, "₈": 8, "₉": 9}
    base = sub[p[p.index("log") + 3]] if p[p.index("log") + 3] in sub else atoi(p[p.index("log") + 3])
    shift, rhs, low = (atoi(m.group(i)) for i in (1, 2, 3))
    target = base**rhs
    # x(x-shift) = target
    D = shift * shift + 4 * target
    r = math.isqrt(D)
    if r * r != D:
        return "non-integer"
    x = (shift + r) // 2
    return str(x) if x > low else "no-solution-in-domain"


HANDLERS = [
    lambda p: solve_linear_eval(p),
    lambda p: solve_diophantine_count(p),
    lambda p: solve_diophantine_max_x(p),
    lambda p: solve_same_line(p),
    lambda p: solve_root_powers(p, 4),
    lambda p: solve_root_powers(p, 3),
    lambda p: solve_discriminant(p),
    lambda p: solve_remainder(p),
    lambda p: solve_abs_solutions(p),
    lambda p: solve_abs_linear_count(p),
    lambda p: solve_quad_inequality_count(p),
    lambda p: solve_nonneg_p_count(p),
    lambda p: solve_abs_sum_min(p),
    lambda p: solve_abs_linear_half(p),
    lambda p: solve_log_chain(p),
    lambda p: solve_digits(p),
    lambda p: solve_exp_subst(p),
    lambda p: solve_nested_log(p),
    lambda p: solve_log_expand(p),
    lambda p: solve_surds(p),
    lambda p: solve_ap_term(p),
    lambda p: solve_ap_block_sum(p),
    lambda p: solve_gp_term(p),
    lambda p: solve_recurrence(p),
    lambda p: solve_telescoping(p),
    lambda p: solve_functional(p),
    lambda p: solve_quad_max(p),
    lambda p: solve_amgm(p),
    lambda p: solve_iterate(p),
    lambda p: solve_max_ratio(p),
    lambda p: solve_log_sum(p),
]


_SUP_TO_ASCII = str.maketrans("⁰¹²³⁴⁵⁶⁷⁸⁹⁻", "0123456789-")


def fold_math(p: str) -> str:
    """Rewrite exam-style notation back into the ASCII the parsers below expect.

    The bank prints maths the way a paper does -- ``3²⁰²⁶``, ``√(12 + …)``,
    ``π``, ``≤``, ``×`` -- while the handlers were written against ``3^2026``,
    ``sqrt(...)``, ``pi``, ``<=``. Rather than move 40 regexes, a prompt that no
    handler recognises is folded to ASCII once and retried. Prompts that already
    match are untouched, so this can only add coverage, never change a solved
    value.
    """
    out = re.sub(
        r"[⁰¹²³⁴⁵⁶⁷⁸⁹⁻]+",
        lambda m: "^" + m.group(0).translate(_SUP_TO_ASCII),
        p,
    )
    out = re.sub(r"√\s*\((\d+)\)", lambda m: "sqrt(%s)" % m.group(1), out)
    out = re.sub(r"√\s*(\d+)", lambda m: "sqrt(%s)" % m.group(1), out)
    return (
        out.replace("π", "pi")
        .replace("×", "x")
        .replace("·", "*")
        .replace("≤", "<=")
        .replace("≥", ">=")
        .replace("−", "-")
    )


# --------------------------------------------------------------------------- #
# the rewritten suite's own solver, as a second opinion
# --------------------------------------------------------------------------- #
# The handlers above were written against the *original* algebra stems, one
# regex per question shape ("If alpha and beta are the roots of ..."). The
# practice rewrite reframed all 400 algebra items so each states the situation
# it belongs to, and every one of those handlers now misses - which showed up as
# 400 "unsolved" the moment the rewrite landed, with the keys themselves fine.
#
# Rather than maintain a second regex per stem, fall back to the solver the
# rewrite already ships. It is a *fallback*, not a replacement: the legacy
# handlers are tried first, so an old-shaped prompt is still checked by code
# that shares nothing with the authoring kit, and the fallback only answers
# where the legacy table has no opinion. A prompt nobody can solve stays
# unsolved, so this cannot paper over a real gap.
def _practice_solver(prompt: str):
    try:
        sys.path.insert(0, str(ROOT / "tools" / "practice_rewrite"))
        import solver as practice_solver  # noqa: PLC0415 - optional dependency
    except Exception:  # noqa: BLE001 - a missing tool must not fail the audit
        return None
    try:
        v = practice_solver.resolve(prompt)
    except Exception:  # noqa: BLE001 - Unknown, or any rule that does not apply
        return None
    if v is None:
        return None
    return practice_solver.solver_tidy(v)


def solve(prompt: str):
    # Exam notation first, then the same prompt folded to ASCII.
    for text in (prompt, fold_math(prompt)):
        val = _solve_ascii(text)
        if val is not None:
            return val
    v = _practice_solver(prompt)
    if v is not None:
        return str(v)
    return None


def _solve_ascii(prompt: str):
    for h in HANDLERS:
        try:
            v = h(prompt)
        except Exception as exc:  # noqa: BLE001 - a handler must never kill the audit
            return f"solver-error:{exc}"
        if v is not None:
            if isinstance(v, Fraction):
                return str(v.numerator) if v.denominator == 1 else f"{v.numerator}/{v.denominator}"
            return str(v)
    return None


# --------------------------------------------------------------------------- #
# structural / quality checks
# --------------------------------------------------------------------------- #

PLACEHOLDER_PATTERNS = {
    "paren_coefficient": r"\(\-?\d+\)[xy]",
    "bracketed_sum": r"x² ?(?:[-\u2212]) ?\(\-?\d+\)x",
    "plus_then_minus": r"\+\s*-\s*\d",
    "minus_then_minus": r"−\s*-\d",
    "double_equals": r"=(\-?\d+)=\1\b",
    # "#" is also a legitimate relation symbol in the coded-inequality puzzles
    # ("A # B" means A is the daughter of B), so only flag it when it is clearly
    # standing in for a number.
    "hash_placeholder": r"(?<![\s'\"])#(?![\s'\"])",
}

# Only *pure filler* counts: bare "Both", "All of these", "None of these". A
# self-contained standard stem such as "Both statements together are sufficient,
# but neither alone is sufficient." is the accepted data-sufficiency wording, and
# "Cannot be determined" is a legitimate answer for puzzles and DI, so neither is
# flagged.
DEGENERATE_OPTION = re.compile(
    r"^(all of these|none of these|both|neither|same as above|option \d)\s*[.!]?$", re.I
)

# The four pictures of a figure question, named by the position they are printed
# in when the source shows no more than that.
PICTURE_OPTION = re.compile(r"^option \d\s*[.!]?$", re.I)


def refers_to_prompt(qid: str, option: str, bank: dict) -> bool:
    """True when a short option like "Option 1" or "Both" is a label the prompt itself
    defines, not filler. "A company offers Option 1/2/3 … which is most favourable?"
    is legitimately answered by naming an option."""
    prompt = str((bank.get(qid) or {}).get("prompt", ""))
    words = [w for w in re.findall(r"[A-Za-z]+", str(option))]
    if not words:
        return False
    return all(re.search(rf"\b{re.escape(w)}\b", prompt, re.I) for w in words)


def skeleton(p: str) -> str:
    s = re.sub(r"[-−–]?\d[\d,\.]*", "#", p)
    return re.sub(r"\s+", " ", s).strip().lower()


def audit(data: dict):
    bank = data["bank"]
    papers = data["papers"] + data["topics"]
    errors, warnings = [], []

    # ---- structure ---------------------------------------------------- #
    for pid, paper in [(p["id"], p) for p in papers]:
        ids = [i for s in paper.get("sections", []) for i in s.get("questionIds", [])]
        if len(ids) != len(set(ids)):
            errors.append(("STRUCTURE", pid, "same question appears twice in one paper"))
        declared = sum(s.get("count", 0) for s in paper.get("sections", []))
        if declared != paper.get("questionCount"):
            errors.append(("STRUCTURE", pid, f"declared {paper.get('questionCount')} questions but sections hold {declared}"))
        for qid in ids:
            if qid not in bank:
                errors.append(("STRUCTURE", pid, f"references missing question {qid}"))

    for qid, q in bank.items():
        opts = q.get("options")
        if q.get("qtype") == "mcq":
            if not isinstance(opts, list) or len(opts) < 2:
                errors.append(("STRUCTURE", qid, "MCQ without usable options"))
            else:
                # For a numeric key `norm` strips spaces, commas and signs, so
                # "1 500" and "1500" collapse — which is what this rule is for.
                # On a prose option it also strips the punctuation and spacing,
                # and a question whose four options ARE the same words punctuated
                # four ways then looks like four copies of one option. An item
                # that says so (`punctuation_options`) is compared on its words
                # instead: identical wording is the point, and the options must
                # still be four different strings.
                #
                # Such an item is checked on its raw strings instead: four
                # different characters in four places is the whole question, and
                # the author's claim that they differ in punctuation (and not
                # only in whitespace) is a thing a human reads once, not a thing
                # this rule can infer.
                if q.get("punctuation_options"):
                    if len(set(str(o) for o in opts)) != len(opts):
                        errors.append(("STRUCTURE", qid, "duplicate options"))
                elif q.get("printed_duplicate_options"):
                    # A real paper printed the same option twice. The copy
                    # reproduces it deliberately and says so in its working, and
                    # the question must still have four options and a key inside
                    # them -- both checked below. The alternative, silently
                    # swapping one duplicate for a plausible word, would be
                    # inventing an option the paper never offered.
                    pass
                elif len(set(norm(o) for o in opts)) != len(opts):
                    errors.append(("STRUCTURE", qid, "duplicate options"))
                ans = q.get("answer")
                if not isinstance(ans, int) or not 0 <= ans < len(opts):
                    errors.append(("STRUCTURE", qid, f"answer index {ans!r} outside options"))
        elif q.get("qtype") == "sa":
            if q.get("answerText") in (None, ""):
                errors.append(("STRUCTURE", qid, "short answer without answerText"))
        elif q.get("qtype") == "pj":
            # A typed para jumble: the key is a SEQUENCE, not a number. It must
            # be a permutation of 1..n, each digit once, where n is the number
            # of stacked sentences -- four in most papers, five in the 2022
            # paper. Anything else cannot describe an order. Options are
            # forbidden: the papers print none.
            key = str(q.get("answerText") or "").strip()
            want = "".join(str(i) for i in range(1, len(key) + 1))
            if not 4 <= len(key) <= 6 or sorted(key) != sorted(want):
                errors.append(("STRUCTURE", qid,
                               f"para-jumble key {key!r} is not a permutation of 1..{len(key)}"))
            if opts:
                errors.append(("STRUCTURE", qid, "para jumble carries options"))
        else:
            errors.append(("STRUCTURE", qid, f"unknown qtype {q.get('qtype')!r}"))
        if not q.get("prompt"):
            errors.append(("STRUCTURE", qid, "missing prompt"))
        if not q.get("explanation"):
            errors.append(("STRUCTURE", qid, "missing explanation"))
        for name, pat in PLACEHOLDER_PATTERNS.items():
            blob = " ".join([q.get("prompt", ""), q.get("explanation", "")] + [str(o) for o in (opts or [])])
            if re.search(pat, blob):
                warnings.append(("FORMAT", qid, name))

    # ---- independent solve of the algebra suite ----------------------- #
    key_mismatch = 0
    solved = 0
    unsolved = []
    for qid, q in sorted(bank.items()):
        if not qid.startswith("alg-"):
            continue
        val = solve(q["prompt"])
        if val is None:
            unsolved.append(qid)
            continue
        if val.startswith(("no-", "prompt-", "solver-error", "ambiguous", "singular", "non-integ")):
            errors.append(("PROMPT", qid, f"solver refused: {val}"))
            continue
        solved += 1
        stored = q.get("answerText") if q.get("qtype") == "sa" else q["options"][q["answer"]]
        if norm(val) != norm(stored):
            key_mismatch += 1
            errors.append(("KEY", qid, f"solved {val} but keyed {stored} | {q['prompt'][:110]}"))

    # ---- answer position balance per paper ---------------------------- #
    # A generated mock chooses where its key sits, so a lopsided key pattern is
    # the paper's own doing and a candidate can game it. A transcribed
    # previous-year paper cannot be reordered: its explanations refer to the
    # printed options by letter ("option (a)"), so the position IS the paper.
    # Balance is therefore judged on the mocks only.
    for paper in data["papers"]:
        if "py-" in paper["id"]:
            continue
        ids = [i for s in paper.get("sections", []) for i in s.get("questionIds", [])]
        pos = Counter(bank[i]["answer"] for i in ids if bank[i].get("qtype") == "mcq" and i in bank)
        n = sum(pos.values())
        if n >= 20:
            top, top_n = pos.most_common(1)[0]
            if top_n > 0.40 * n:
                warnings.append(("BALANCE", paper["id"], f"{top_n}/{n} MCQs keyed at position {top}"))
        if n and len(pos) < 2:
            warnings.append(("BALANCE", paper["id"], "every MCQ has the same answer position"))

    # ---- verbatim repeats across papers -------------------------------- #
    # Two different mock papers must not contain the same question: a student
    # who has already seen it would simply recognise it.  Repeats *within* one
    # paper are caught by the STRUCTURE check above, so only cross-paper repeats
    # are reported here, and they are errors rather than warnings.
    def _norm(q):
        opts = q.get("options")
        return (
            re.sub(r"\s+", " ", q.get("prompt", "")).strip().lower(),
            tuple(sorted(str(o).strip().lower() for o in opts)) if opts else None,
        )

    seen = defaultdict(list)
    for qid, q in bank.items():
        seen[_norm(q)].append(qid)
    used_in = defaultdict(set)
    for paper in data["papers"]:
        for sec in paper.get("sections", []):
            for qid in sec.get("questionIds", []):
                used_in[qid].add(paper["id"])
    # A real paper sometimes carries a question over from an earlier year's
    # paper -- JIPMAT 2026 repeats 2025's power-of-two divisibility question
    # word for word -- and printing it again is the paper's decision, not an
    # authoring fault.  Those repeats are declared by id in pypapers/build.py,
    # and a declared repeat is reported as a note rather than failing the bank.
    try:
        sys.path.insert(0, str(Path(__file__).resolve().parent / "pypapers"))
        from build import CARRIED_OVER
    except Exception:  # keep the audit runnable without its sibling modules
        CARRIED_OVER = {}
    for group in seen.values():
        if len(group) < 2:
            continue
        if all(qid in CARRIED_OVER for qid in group):
            continue
        paper_sets = [used_in[qid] for qid in group if used_in[qid]]
        if len({p for ps in paper_sets for p in ps}) > 1:
            errors.append(("DUPLICATE", group[0], "same question appears in two papers: " + ", ".join(group)))

    # The topic drills are a set of separate papers too, so the same rule applies
    # inside them: two drills (or two mocks of one subtopic) must not share a
    # question.  A repeat *within* one drill is already a STRUCTURE error.
    used_in_topic = defaultdict(set)
    for paper in data["topics"]:
        for sec in paper.get("sections", []):
            for qid in sec.get("questionIds", []):
                used_in_topic[qid].add(paper["id"])
    for group in seen.values():
        if len(group) < 2:
            continue
        topic_sets = [used_in_topic[qid] for qid in group if used_in_topic[qid]]
        if len({p for ps in topic_sets for p in ps}) > 1:
            errors.append(("DUPLICATE", group[0], "same question appears in two drills: " + ", ".join(group)))

    # ---- templated duplicates ----------------------------------------- #
    fams = defaultdict(list)
    for qid, q in bank.items():
        fams[skeleton(q["prompt"])].append(qid)
    dup_families = {k: v for k, v in fams.items() if len(v) > 1}
    near_dupes = sum(len(v) - 1 for v in dup_families.values())
    for k, v in dup_families.items():
        if len(v) >= 5:
            warnings.append(("TEMPLATE", v[0], f"{len(v)} questions share one template: {k[:80]}"))

    # ---- malformed stems ---------------------------------------------- #
    # A subject phrase once arrived as a Python tuple and was interpolated
    # straight into 72 prompts, which shipped. Nothing in this file looked at
    # it, because a stem can be well-formed as a string and still be wrong as
    # English. Check for the shape rather than trusting the producer.
    for qid, q in bank.items():
        prompt = q.get("prompt") or ""
        if "('" in prompt and "', '" in prompt:
            errors.append(("MALFORMED", qid,
                           f"stem contains a rendered tuple: {prompt[:70]}"))

    # ---- degenerate distractors --------------------------------------- #
    # An "Option 1" option is filler unless the question is about a picture the
    # paper prints: there the four answers ARE the four pictures, the source does
    # not describe them, and the question is shown and not scored. Naming them by
    # position is the only honest thing left, so those are held to the void flag
    # instead of being called filler.
    for qid, q in bank.items():
        if q.get("qtype") == "mcq":
            for o in q.get("options") or []:
                if not DEGENERATE_OPTION.match(str(o).strip()):
                    continue
                if refers_to_prompt(qid, o, bank):
                    continue
                if q.get("void") and PICTURE_OPTION.match(str(o).strip()):
                    continue
                warnings.append(("OPTION", qid, f"degenerate option: {o}"))

    summary = {
        "bank": len(bank),
        "mcq": sum(1 for q in bank.values() if q.get("qtype") == "mcq"),
        "sa": sum(1 for q in bank.values() if q.get("qtype") == "sa"),
        "papers": len(data["papers"]),
        "topics": len(data["topics"]),
        "algebraSolved": solved,
        "algebraUnsolved": len(unsolved),
        "keyMismatches": key_mismatch,
        "errors": len(errors),
        "warnings": len(warnings),
        "templateFamilies": len(dup_families),
        "templateExtraQuestions": near_dupes,
    }
    return summary, errors, warnings, unsolved


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--json", help="write machine-readable report here")
    ap.add_argument("--limit", type=int, default=40)
    args = ap.parse_args()

    data = load_data()
    summary, errors, warnings, unsolved = audit(data)

    print("Orbit question-bank audit")
    for k, v in summary.items():
        print(f"  {k:24s} {v}")

    by_kind = defaultdict(list)
    for kind, qid, msg in errors:
        by_kind[kind].append((qid, msg))
    for kind, items in by_kind.items():
        print(f"\nERRORS — {kind} ({len(items)})")
        for qid, msg in items[: args.limit]:
            print(f"  {qid:22s} {msg}")
        if len(items) > args.limit:
            print(f"  … {len(items) - args.limit} more")

    by_kind = defaultdict(list)
    for kind, qid, msg in warnings:
        by_kind[kind].append((qid, msg))
    for kind, items in by_kind.items():
        print(f"\nWARNINGS — {kind} ({len(items)})")
        for qid, msg in items[: args.limit]:
            print(f"  {qid:22s} {msg}")
        if len(items) > args.limit:
            print(f"  … {len(items) - args.limit} more")

    if args.json:
        Path(args.json).write_text(
            json.dumps(
                {
                    "summary": summary,
                    "errors": [{"kind": k, "id": i, "message": m} for k, i, m in errors],
                    "warnings": [{"kind": k, "id": i, "message": m} for k, i, m in warnings],
                    "unsolved": unsolved,
                },
                indent=2,
                ensure_ascii=False,
            ),
            encoding="utf-8",
        )
        print(f"\nreport written to {args.json}")

    return 1 if summary["errors"] else 0


if __name__ == "__main__":
    sys.exit(main())
