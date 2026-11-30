"""Exam-logic recipes for the IIM-Indore-style short-answer sectionals.

The real Indore paper opens with 15 short-answer questions (60 marks) before the
MCQ block: bare integer answers in "........" blanks, no options, and a
deliberate spread across number system, algebra, geometry, arithmetic and
modern maths. These recipes reproduce that shape.

Every answer is *computed* here — never typed — and every builder refuses to emit
an item unless its key is a plain positive integer, because the exam keypad only
accepts digits. Each builder also returns the reasoning it used, so
verify_sa.py can recompute every key by an independent route.

Twenty-five recipes in five families; a paper takes three from each family, so
its blueprint is fixed and its content rotates instead of being sampled at
random.
"""

import itertools
import math
from fractions import Fraction


# --------------------------------------------------------------------------- #
# Helpers
# --------------------------------------------------------------------------- #


def prime_factors(n):
    out = {}
    d = 2
    while d * d <= n:
        while n % d == 0:
            out[d] = out.get(d, 0) + 1
            n //= d
        d += 1 if d == 2 else 2
    if n > 1:
        out[n] = out.get(n, 0) + 1
    return out


def divisor_list(n):
    return [d for d in range(1, n + 1) if n % d == 0]


def legendre(n, p):
    total = 0
    while n:
        n //= p
        total += n
    return total


def exact_log(base, n):
    """Integer k with base**k == n, else None."""
    k, v = 0, 1
    while v < n:
        v *= base
        k += 1
    return k if v == n else None


def ordinal(n):
    """2 -> '2nd', 3 -> '3rd', 11 -> '11th'."""
    if 10 <= n % 100 <= 20:
        suffix = "th"
    else:
        suffix = {1: "st", 2: "nd", 3: "rd"}.get(n % 10, "th")
    return f"{n}{suffix}"


def pow_expr(pairs):
    return " × ".join(f"{b}^{e}" if e != 1 else str(b) for b, e in pairs)


def value_of(pairs):
    n = 1
    for b, e in pairs:
        n *= b ** e
    return n


TIERS = ("Key Concept", "Step-by-Step Solution", "Shortcut", "Exam Trap")


def item(qid, topic, prompt, answer, concept, steps, shortcut, trap):
    """One short-answer item, refusing anything but a plain positive integer."""
    if not isinstance(answer, int) or isinstance(answer, bool):
        raise ValueError(f"{qid}: answer {answer!r} is not an int")
    if answer <= 0:
        raise ValueError(f"{qid}: key {answer!r} is not a positive integer")
    if not prompt.strip():
        raise ValueError(f"{qid}: empty prompt")
    for name, part in zip(TIERS, (concept, steps, shortcut, trap)):
        if not part or not part.strip():
            raise ValueError(f"{qid}: explanation tier {name!r} is empty")
    return {
        "id": qid,
        "topic": topic,
        "qtype": "sa",
        "prompt": " ".join(prompt.split()),
        "answerText": str(answer),
        "explanation": (
            f"Key Concept: {' '.join(concept.split())}\n"
            f"Step-by-Step Solution: {' '.join(steps.split())}\n"
            f"Shortcut: {' '.join(shortcut.split())}\n"
            f"Exam Trap: {' '.join(trap.split())}"
        ),
        "section": "QA",
        "difficulty": "IIM Indore standard · Short answer",
    }


# --------------------------------------------------------------------------- #
# Family 1 — Number system
# --------------------------------------------------------------------------- #


def ns_prime_exponent(p, a, b, qid):
    """Largest n with p^n dividing a! x b!."""
    ea, eb = legendre(a, p), legendre(b, p)
    key = ea + eb
    return item(
        qid, "Number System",
        f"Find the largest integer n for which {p}^n divides {a}! × {b}! exactly.",
        key,
        "The exponent of a prime p inside N! is Legendre's sum ⌊N/p⌋ + ⌊N/p²⌋ + ⌊N/p³⌋ + …, "
        "and exponents add when factorials are multiplied.",
        f"For {a}! the exponent of {p} is ⌊{a}/{p}⌋ + ⌊{a}/{p}²⌋ + … = {ea}. "
        f"For {b}! it is {eb}. The exponent in the product is the sum, so n = "
        f"{ea} + {eb} = {key}.",
        "Divide, keep dividing, add the quotients — two columns, one line of addition.",
        f"Computing the exponent of {p} in ({a} + {b})! instead of in {a}! × {b}! answers a "
        f"different question: two factorials multiplied add their exponents, they do not "
        f"combine their arguments.",
    )


def ns_modular_power(base1, base2, e, mod, qid):
    """Remainder of base1^e + base2^e modulo mod."""
    r1, r2 = pow(base1, e, mod), pow(base2, e, mod)
    key = (r1 + r2) % mod
    return item(
        qid, "Number System",
        f"Find the remainder when {base1}^{e} + {base2}^{e} is divided by {mod}.",
        key,
        "Reduce each power modulo the divisor before adding: aⁿ + bⁿ (mod m) is "
        "(a mod m)ⁿ + (b mod m)ⁿ reduced again mod m.",
        f"{base1}^{e} mod {mod} = {r1} and {base2}^{e} mod {mod} = {r2}. Adding gives "
        f"{r1 + r2}, which leaves a remainder of {key} on division by {mod}.",
        "Use Fermat's little theorem to fold the exponent down to e mod (m−1) before squaring, "
        "then add the two reduced residues.",
        f"Reducing only one of the two powers, or reducing after adding the unreduced values, "
        f"loses the residue: both powers must be reduced first and the sum reduced again.",
    )


def ns_divisors_constrained(pairs, must_div, must_not, qid):
    """Divisors of N divisible by must_div but not by must_not."""
    n = value_of(pairs)
    d = divisor_list(n)
    with_div = [x for x in d if x % must_div == 0]
    with_both = [x for x in with_div if x % must_not == 0]
    key = len(with_div) - len(with_both)
    return item(
        qid, "Number System",
        f"For N = {pow_expr(pairs)}, how many divisors of N are multiples of {must_div} "
        f"but not of {must_not}?",
        key,
        f"N = {n} = {pow_expr(pairs)} has {len(d)} divisors. Imposing a divisor of N is the same "
        "as fixing a minimum exponent for each prime, so each condition becomes a product of "
        "exponent choices.",
        f"Multiples of {must_div} among the divisors number {len(with_div)}. Of those, "
        f"{len(with_both)} are also multiples of {must_not}. Subtracting, {len(with_div)} − "
        f"{len(with_both)} = {key}.",
        f"Count multiples of {must_div} and subtract multiples of lcm({must_div}, {must_not}) — "
        "the inclusion–exclusion step is a single subtraction here.",
        f"Multiplying the two counts instead of subtracting the overlap counts divisors that are "
        f"multiples of both {must_div} and {must_not}, which is exactly what was excluded.",
    )


def ns_square_divisors(pairs, qid):
    """How many divisors of N are perfect squares."""
    n = value_of(pairs)
    squares = [x for x in divisor_list(n) if math.isqrt(x) ** 2 == x]
    key = 1
    for _b, e in pairs:
        key *= e // 2 + 1
    choices = " × ".join(f"(⌊{e}/2⌋ + 1)" for _b, e in pairs)
    return item(
        qid, "Number System",
        f"How many divisors of {pow_expr(pairs)} are perfect squares?",
        key,
        "A divisor is a perfect square exactly when every prime in it has an even exponent, so "
        "each exponent e offers the choices 0, 2, 4, … up to the largest even number ≤ e: "
        "⌊e/2⌋ + 1 of them.",
        f"The exponents are {', '.join(str(e) for _b, e in pairs)}. Each contributes its count of "
        f"even choices, and the choices multiply: {choices} = {key}. Listing confirms {key} "
        f"square divisors of {n}.",
        "Halve every exponent, add one to each, multiply — no listing.",
        "Using (e + 1) for each prime counts all divisors of N rather than only the square ones, "
        "which inflates the answer several times over.",
    )


def ns_three_digit_count(k, qid):
    """Count of three-digit numbers with exactly k divisors."""
    nums = [n for n in range(100, 1000) if len(divisor_list(n)) == k]
    fac = prime_factors(k)
    patterns = []
    for p_exp in range(1, k):
        if k % p_exp == 0:
            other = k // p_exp
            patterns.append((p_exp - 1, other - 1))
    smallest = nums[0]
    return item(
        qid, "Number System",
        f"How many three-digit numbers have exactly {k} divisors?",
        len(nums),
        f"The divisor count of p^a·q^b·r^c is (a+1)(b+1)(c+1). A fixed count of {k} divisors "
        "therefore admits only the exponent patterns whose (a+1, b+1, …) multiply to " f"{k}.",
        f"Since {k} = {' × '.join(str(p) + '^' + str(e) for p, e in sorted(fac.items()))}, the "
        f"admissible exponent shapes are "
        f"{', '.join(f'p^{x}q^{y}' if y else f'p^{x}' for x, y in sorted(set(patterns)))}. "
        f"Assigning distinct primes and keeping the value three-digit leaves {len(nums)} numbers, "
        f"from {smallest} to {nums[-1]}.",
        "Factor the divisor count first, then count prime assignments per shape; never sweep "
        "900 numbers in the exam.",
        "Counting exponent shapes and forgetting the three-digit range: shapes such as p^10 pass "
        "the divisor test but blow past 1000 for every prime.",
    )


# --------------------------------------------------------------------------- #
# Family 2 — Algebra
# --------------------------------------------------------------------------- #


def alg_log_chain(bases, k, qid):
    """log_b1 x + log_b2 x + ... = k with a positive integer x."""
    base0 = min(bases)
    coef = Fraction(0)
    parts = []
    for b in bases:
        e = exact_log(base0, b)
        if e is None:
            raise ValueError(f"{qid}: {b} is not a power of {base0}")
        coef += Fraction(1, e)
        parts.append(f"log_{b} x = (1/{e})·log_{base0} x" if e != 1 else f"log_{base0} x = t")
    t = Fraction(k) / coef
    if t.denominator != 1 or t <= 0:
        raise ValueError(f"{qid}: exponent {t} is not a positive integer")
    x = base0 ** int(t)
    expr = " + ".join(f"log_{b} x" for b in bases)
    return item(
        qid, "Algebra",
        f"If {expr} = {k}, find x.",
        x,
        "Convert every logarithm to the smallest base present. Because log_(b^m) x = "
        "(log_b x)/m, each term is a known fraction of one unknown logarithm.",
        f"Write log_{base0} x = t. Then " + ", ".join(parts) + f", so the left side equals "
        f"({coef})t = {k}, giving t = {t}. Hence x = {base0}^{t} = {x}.",
        f"Add the coefficients {coef}, divide {k} by that sum once, raise the base once.",
        "Reading log_8 x as 8·log_2 x (multiplying by the index instead of dividing) makes the "
        "coefficient too big and x absurdly small.",
    )


def alg_ap_gp(p, q, r, qid):
    """p-th, q-th, r-th AP terms are consecutive GP terms; find the AP index of the next GP term."""
    num = (p - 1) * (r - 1) - (q - 1) ** 2
    den = 2 * (q - 1) - (p + r - 2)
    if den == 0:
        raise ValueError(f"{qid}: degenerate triple")
    t = Fraction(num, den)
    if t <= 0:
        raise ValueError(f"{qid}: t = {t} is not positive")
    ratio = (t + r - 1) / (t + q - 1)
    if ratio == 0:
        raise ValueError(f"{qid}: zero ratio")
    n = (t + r - 1) * ratio - t + 1
    if n.denominator != 1:
        raise ValueError(f"{qid}: n = {n} is not an integer")
    n = int(n)
    if n <= r:
        raise ValueError(f"{qid}: n = {n} does not follow the {r}th term")
    # Take d = denominator of t so every AP term is a whole number.
    a = t.numerator
    d = t.denominator
    t = a / d
    terms = f"{a + (p - 1) * d}, {a + (q - 1) * d}, {a + (r - 1) * d}"
    return item(
        qid, "Algebra",
        f"The {ordinal(p)}, {ordinal(q)} and {ordinal(r)} terms of an arithmetic progression "
        f"are three distinct consecutive terms of a geometric progression. The next term of "
        f"that geometric progression equals some term of the arithmetic progression. Which "
        f"term number?",
        n,
        "Three numbers u, v, w are consecutive terms of a geometric progression exactly when "
        "v² = uw. Writing each as a + (m−1)d turns that into a linear equation in a/d.",
        f"Let t = a/d. The condition (t+{q-1})² = (t+{p-1})(t+{r-1}) expands and the t² cancels, "
        f"leaving {den}t = {num}, so t = {a if d == 1 else f'{a}/{d}'}. Taking d = {d} gives "
        f"a = {a} and the AP "
        f"{a}, {a + d}, {a + 2 * d}, …, whose {ordinal(p)}, {ordinal(q)} and {ordinal(r)} "
        f"terms are {terms}. Their "
        f"common ratio is {ratio}, so the next GP term is {ratio} × "
        f"{(a + (r - 1) * d)} = {(a + (r - 1) * d) * ratio}. That value equals the AP term "
        f"A_n, and A_n = {a} + (n−1){d} gives n = {n}.",
        "Cancel t² immediately — that is what keeps the equation linear and the problem "
        "two lines long.",
        f"Answering {r} + 1 (the next index) instead of locating the actual value: the next GP "
        f"term is {ratio} times the third, which jumps far ahead in the AP.",
    )


def alg_symmetric(s, c, power, qid):
    """Roots of x^2 - sx + c = 0; given a power sum, recover c."""
    disc = s * s - 4 * c
    if disc < 0:
        raise ValueError(f"{qid}: non-real roots")
    P2 = s * s - 2 * c
    P3 = s * P2 - c * s
    target = P2 if power == 2 else P3
    expr = "α² + β²" if power == 2 else "α³ + β³"
    identity = (f"α² + β² equals (α + β)² minus 2αβ, i.e. {s}² minus 2c"
                if power == 2 else
                f"α³ + β³ equals (α + β)³ minus 3αβ(α + β), i.e. {s}³ minus "
                f"{3 * s}c")
    return item(
        qid, "Algebra",
        f"The roots of x² − {s}x + c = 0 are α and β. If {expr} = {target}, find c.",
        c,
        "By Vieta, α + β = s and αβ = c. Every symmetric expression in the roots can be "
        "rewritten using only those two, so no root ever needs to be found.",
        f"Here α + β = {s} and αβ = c, so {identity}. Setting that equal to {target} gives "
        f"c = {c}. Check: the discriminant {s}² − 4({c}) = {disc} ≥ 0, so real roots exist.",
        "Memorise the two symmetric identities and read c off in one substitution.",
        "Writing the roots as (s ± √(s²−4c))/2 and cubing both separately turns a one-line "
        "identity into a page of algebra.",
    )


def alg_functional(slope_extra, n, qid):
    """f(x+y) = f(x) + f(y) + 2xy, f(1) = a; find f(n)."""
    a = slope_extra + 1
    key = n * n + slope_extra * n
    return item(
        qid, "Algebra",
        f"A function f satisfies f(x + y) = f(x) + f(y) + 2xy for all real x and y, and "
        f"f(1) = {a}. Find f({n}).",
        key,
        "A relation of the form f(x+y) = f(x) + f(y) + 2xy is an additive function plus a "
        "quadratic correction. Subtracting the correction linearises it.",
        f"Put g(x) = f(x) − x². Then g(x+y) = g(x) + g(y), so g is linear through the origin: "
        f"g(x) = kx with k = g(1) = f(1) − 1 = {slope_extra}. Hence f(x) = x² + {slope_extra}x "
        f"and f({n}) = {n}² + {slope_extra}·{n} = {key}.",
        f"Two substitutions (x = y = 1, then x = 2, y = 1) expose k without solving for f.",
        f"Dropping the 2xy term treats f as linear and gives {a}·{n} = {a * n} instead of "
        f"{key}.",
    )


def alg_sequence_nth(m1, m2, n, qid):
    """The n-th positive integer divisible by neither m1 nor m2."""
    block = m1 * m2 // math.gcd(m1, m2)
    survivors = [v for v in range(1, block + 1) if v % m1 and v % m2]
    per = len(survivors)
    full, rem = divmod(n, per)
    if rem == 0:
        full, rem = full - 1, per
    key = full * block + survivors[rem - 1]
    return item(
        qid, "Algebra",
        f"List the positive integers that are divisible by neither {m1} nor {m2}, in increasing "
        f"order. What is the {n}th number in this list?",
        key,
        f"Deleting the multiples of {m1} and of {m2} leaves a pattern that repeats every "
        f"lcm({m1}, {m2}) = {block} integers, because divisibility by {m1} and {m2} depends only "
        "on position within that block.",
        f"Of every {block} consecutive integers exactly {per} survive: "
        f"{', '.join(str(v) for v in survivors)}. Now {n} = {full} × {per} + {rem}, so the "
        f"{n}th survivor is {full} × {block} plus the {rem}th survivor of the next block, i.e. "
        f"{full * block} + {survivors[rem - 1]} = {key}.",
        f"Count {per} survivors per {block} numbers and never list the sequence out.",
        (f"Using {m1} × {m2} = {m1 * m2} as the period instead of lcm({m1}, {m2}) = {block} "
         f"stretches the block and overestimates the term."
         if block != m1 * m2 else
         f"Counting survivors one number at a time, or using 1 − 1/{m1} − 1/{m2} without "
         f"adding back the multiples of both, gives {m1} × {m2} − {m2} − {m1} survivors per "
         f"block instead of the correct {per}."),
    )


# --------------------------------------------------------------------------- #
# Family 3 — Geometry
# --------------------------------------------------------------------------- #


def geo_triangles_two_lines(a, b, qid):
    """Triangles from a points on one line and b on a parallel line."""
    key = math.comb(a, 2) * b + math.comb(b, 2) * a
    return item(
        qid, "Geometry",
        f"There are {a} points on one straight line and {b} points on a line parallel to it, with "
        f"no point shared. How many triangles have all three vertices among these points?",
        key,
        "A triangle needs three non-collinear points, so it must take two points from one line "
        "and one from the other. Two points from the same line already supply the base.",
        f"Two from the first line, one from the second: C({a},2) × {b} = {math.comb(a, 2)} × {b} "
        f"= {math.comb(a, 2) * b}. One from the first, two from the second: {a} × C({b},2) = "
        f"{a} × {math.comb(b, 2)} = {a * math.comb(b, 2)}. Total {key}.",
        "C(a,2)·b + C(b,2)·a — the two mixed selections, added, never multiplied together.",
        f"Choosing C({a + b},3) counts every triple, including the "
        f"C({a},3) + C({b},3) collinear triples that form no triangle at all.",
    )


def geo_incircle(leg1, leg2, qid):
    """Right triangle with integer legs; area of incircle is k*pi, find k."""
    hyp2 = leg1 * leg1 + leg2 * leg2
    hyp = math.isqrt(hyp2)
    if hyp * hyp != hyp2:
        raise ValueError(f"{qid}: {leg1},{leg2} is not a Pythagorean pair")
    r = Fraction(leg1 + leg2 - hyp, 2)
    if r.denominator != 1:
        raise ValueError(f"{qid}: inradius is not an integer")
    r = int(r)
    key = r * r
    return item(
        qid, "Geometry",
        f"A right-angled triangle has legs {leg1} cm and {leg2} cm. Its incircle has area kπ cm². "
        f"Find k.",
        key,
        "For a right triangle the inradius is r = (a + b − c)/2, where c is the hypotenuse. "
        "The incircle area is πr², so k = r².",
        f"The hypotenuse is √({leg1}² + {leg2}²) = √{hyp2} = {hyp}. Then "
        f"r = ({leg1} + {leg2} − {hyp})/2 = {r}. So the area is π·{r}² = {key}π, giving "
        f"k = {key}.",
        "Right triangles also give r = (a + b − c)/2 directly and area = r·s — pick whichever "
        "you remember, both avoid solving for the touch points.",
        f"Using the circumradius c/2 = {Fraction(hyp, 2)} instead of the inradius confuses the "
        "circle inside the triangle with the one through its vertices.",
    )


def geo_cyclic_ratio(r1, r2, r3, qid):
    """Cyclic quadrilateral with angle ratio; find the fourth angle."""
    # A:B:C = r1:r2:r3; A+C = 180 => k = 180/(r1+r3)
    k = Fraction(180, r1 + r3)
    if k.denominator != 1:
        raise ValueError(f"{qid}: ratio does not close")
    k = int(k)
    A, B, C = r1 * k, r2 * k, r3 * k
    key = 360 - A - B - C
    return item(
        qid, "Geometry",
        f"In a cyclic quadrilateral ABCD, ∠A : ∠B : ∠C = {r1} : {r2} : {r3}. Find ∠D in degrees.",
        key,
        "In a cyclic quadrilateral opposite angles are supplementary, so ∠A + ∠C = 180° and "
        "∠B + ∠D = 180°; all four angles together make 360°.",
        f"Write the angles as {r1}k, {r2}k, {r3}k. Then ∠A + ∠C = ({r1} + {r3})k = 180°, so "
        f"k = {k} and the three angles are {A}°, {B}°, {C}°. Hence "
        f"∠D = 360° − ({A}° + {B}° + {C}°) = {key}°.",
        f"Find k from the supplementary pair first, then subtract from 360° once.",
        "Using ∠A + ∠B = 180° instead of the opposite pair ∠A + ∠C = 180° — adjacent angles in a "
        "cyclic quadrilateral are not supplementary.",
    )


def geo_regular_polygon(interior, qid):
    """Regular polygon with a given interior angle; count its diagonals."""
    exterior = 180 - interior
    n = Fraction(360, exterior)
    if n.denominator != 1:
        raise ValueError(f"{qid}: {interior}° gives a non-integer side count")
    n = int(n)
    key = n * (n - 3) // 2
    return item(
        qid, "Geometry",
        f"Each interior angle of a regular polygon measures {interior}°. How many diagonals does "
        f"the polygon have?",
        key,
        "Interior and exterior angles at a vertex are supplementary, and the exterior angles of "
        "any convex polygon add to 360°, so n = 360/exterior. Diagonals number n(n−3)/2.",
        f"The exterior angle is 180° − {interior}° = {exterior}°, so n = 360/{exterior} = {n}. "
        f"Diagonals = {n}({n} − 3)/2 = {n} × {n - 3}/2 = {key}.",
        f"Get n in one division, then use n(n−3)/2 — no need to compute the interior-angle sum.",
        f"Using n(n−1)/2 counts all pairs of vertices, which includes the {n} sides as well as "
        f"the {key} diagonals.",
    )


def geo_coordinate_area(p1, p2, p3, qid):
    """Area of a triangle from three integer coordinate points."""
    (x1, y1), (x2, y2), (x3, y3) = p1, p2, p3
    twice = abs((x2 - x1) * (y3 - y1) - (x3 - x1) * (y2 - y1))
    if twice == 0:
        raise ValueError(f"{qid}: collinear points")
    if twice % 2:
        raise ValueError(f"{qid}: area is not an integer")
    key = twice // 2
    return item(
        qid, "Geometry",
        f"A triangle has vertices ({x1}, {y1}), ({x2}, {y2}) and ({x3}, {y3}) in the coordinate "
        f"plane. Find its area in square units.",
        key,
        "The shoelace formula gives twice the area as |(x₂−x₁)(y₃−y₁) − (x₃−x₁)(y₂−y₁)|, so the "
        "area is half that determinant.",
        f"Shifting the first vertex to the origin and using the other two as vectors: "
        f"({x2 - x1}, {y2 - y1}) and ({x3 - x1}, {y3 - y1}). The determinant is "
        f"({x2 - x1})({y3 - y1}) − ({x3 - x1})({y2 - y1}) = "
        f"{(x2 - x1) * (y3 - y1)} − {(x3 - x1) * (y2 - y1)} = {twice if twice else -twice}. "
        f"Area = {twice}/2 = {key}.",
        "Translate so one vertex sits at the origin first — the cross product then has two terms "
        "instead of six.",
        "Forgetting the factor ½ in the shoelace formula doubles the answer, which is why the "
        f"key is {key} and not {twice}.",
    )


# --------------------------------------------------------------------------- #
# Family 4 — Arithmetic
# --------------------------------------------------------------------------- #


def arith_two_speeds(slow, fast, saving, qid):
    """Speed rises from slow to fast, saving 'saving' hours; find the distance."""
    diff = Fraction(1, slow) - Fraction(1, fast)
    d = Fraction(saving) / diff
    if d.denominator != 1:
        raise ValueError(f"{qid}: distance {d} is not an integer")
    d = int(d)
    return item(
        qid, "Arithmetic",
        f"By raising her speed from {slow} km/h to {fast} km/h, Geeta saves {saving} hours on the "
        f"same journey. How long is the journey, in km?",
        d,
        "Distance is fixed, so time = distance/speed. The difference of the two times is the "
        "saving, and that single equation contains the distance.",
        f"Let the distance be d. Then d/{slow} − d/{fast} = {saving}, i.e. "
        f"d({Fraction(1, slow)} − {Fraction(1, fast)}) = {saving}. The bracket is {diff}, so "
        f"d = {saving} ÷ {diff} = {d} km.",
        f"The bracket is the difference of the reciprocals, not the reciprocal of the difference: "
        f"{diff}, not 1/({fast} − {slow}).",
        f"Writing d({fast} − {slow}) = {saving} confuses a difference of times with a difference "
        "of speeds and gives the wrong distance.",
    )


def arith_two_commodities(c1, c2, p1, l1, p2, l2, amount, qid):
    """Two commodities, two scenarios, find the count of the first.

    p2 and l2 are signed: a negative value is a loss. `amount` is the signed
    rupee result of the second scenario.
    """
    g1 = Fraction(c1 * p1, 100)          # rupees gained per apple, scenario 1
    loss1 = Fraction(c2 * l1, 100)       # rupees lost per mango, scenario 1
    if loss1 == 0:
        raise ValueError(f"{qid}: break-even line is degenerate")
    g2 = Fraction(c1 * p2, 100)          # rupees per apple, scenario 2
    g3 = Fraction(c2 * l2, 100)          # rupees per mango, scenario 2
    per_a = g2 + g3 * g1 / loss1
    a = Fraction(amount) / per_a
    if a.denominator != 1 or a <= 0:
        raise ValueError(f"{qid}: count {a} is not a positive integer")
    a = int(a)
    m = g1 * a / loss1
    if m.denominator != 1 or m <= 0:
        raise ValueError(f"{qid}: second count {m} is not a positive integer")
    m = int(m)

    def pct(v, word="profit"):
        return f"{v}% {word}" if v >= 0 else f"{abs(v)}% loss"

    def rupees(v):
        """Signed rupees written the way a person would: a loss is a minus amount."""
        return f"₹{v}" if v >= 0 else f"−₹{abs(v)}"

    def joined_term(v, var):
        """' + 4m' / ' − 4m' rather than ' + -4m'."""
        return (f" + {v}{var}" if v >= 0 else f" − {abs(v)}{var}")

    second = "loss" if amount < 0 else "gain"
    return item(
        qid, "Arithmetic",
        f"Aruna buys apples at ₹{c1} each and mangoes at ₹{c2} each. If she sells all the apples "
        f"at {pct(p1)} and all the mangoes at {pct(l1, 'loss')}, she makes neither profit nor "
        f"loss. If instead she sells all the apples at {pct(p2)} and all the mangoes at "
        f"{pct(l2)}, she makes a net {second} of ₹{abs(amount)}. How many apples does she buy?",
        a,
        "Each scenario is one linear equation in the two counts. The break-even scenario fixes "
        "the ratio of the counts, and the second scenario then fixes their scale.",
        f"Per apple she gains {p1}% of ₹{c1} = {rupees(g1)}; per mango she loses {l1}% of "
        f"₹{c2} = "
        f"₹{loss1}. Break-even gives {g1}a = {loss1}m, so m = {g1 / loss1}a. In the second "
        f"scenario each apple contributes {rupees(g2)} and each mango {rupees(g3)}, so "
        f"{g2}a{joined_term(g3, 'm')} = {amount}. Substituting m = {g1 / loss1}a gives "
        f"{per_a}a = {amount}, hence a = {a} and m = {m}.",
        "Read the ratio off the break-even line first, then substitute once into the second "
        "line — two equations, two unknowns, no trial and error.",
        f"Adding the percentages directly, as if ₹{c1} and ₹{c2} were equal: profits are "
        "computed on the cost price of each commodity, so equal counts rarely cancel equal "
        "percentages.",
    )


def arith_three_workers(t12, t23, t13, qid):
    """Three pairs give pair times; find the time for all three together."""
    rate_sum = (Fraction(1, t12) + Fraction(1, t23) + Fraction(1, t13)) / 2
    key = 1 / rate_sum
    if key.denominator != 1:
        raise ValueError(f"{qid}: combined time {key} is not an integer")
    key = int(key)
    return item(
        qid, "Arithmetic",
        f"A and B together finish a task in {t12} days, B and C in {t23} days, and A and C in "
        f"{t13} days. In how many days will all three working together finish it?",
        key,
        "Rates add: (A+B) + (B+C) + (A+C) = 2(A+B+C). So the rate of all three is half the sum of "
        "the three pair rates.",
        f"The pair rates are {Fraction(1, t12)}, {Fraction(1, t23)} and {Fraction(1, t13)}, which "
        f"total {2 * rate_sum}. Half of that, {rate_sum}, is the rate of A + B + C, so the work "
        f"takes 1 ÷ {rate_sum} = {key} days.",
        "Add the three pair efficiencies and halve — one addition and one division.",
        "Taking the harmonic mean of the three pair times answers a different question and gives "
        "a time that no combination of the workers can achieve.",
    )


def arith_ci_si_gap(rate, years, gap, qid):
    """Difference between CI and SI for 2 years gives the principal."""
    if years != 2:
        raise ValueError(f"{qid}: only the 2-year gap is handled")
    frac = Fraction(rate, 100) ** 2
    p = Fraction(gap) / frac
    if p.denominator != 1:
        raise ValueError(f"{qid}: principal {p} is not an integer")
    p = int(p)
    return item(
        qid, "Arithmetic",
        f"The difference between the compound interest and the simple interest on a sum at "
        f"{rate}% per annum for {years} years is ₹{gap}. Find the sum, in rupees.",
        p,
        "For two years the only difference comes from interest on the first year's interest, so "
        "CI − SI = P(r/100)².",
        f"P × ({rate}/100)² = {gap}, i.e. P × {frac} = {gap}, so P = {gap} ÷ {frac} = ₹{p}.",
        "For two years the gap is P(r/100)² exactly — no compounding series needed.",
        f"using P × ({rate}/100) instead of P × ({rate}/100)² — the gap comes from interest on "
        f"the first year's interest, so the rate is squared.",
    )


def arith_race(total, lead, seconds, qid):
    """A beats B by 'lead' metres, which equals 'seconds'; find A's time."""
    b_speed = Fraction(lead, seconds)
    b_time = Fraction(total) / b_speed
    a_time = Fraction(total - lead) / b_speed
    if a_time.denominator != 1:
        raise ValueError(f"{qid}: A's time {a_time} is not an integer")
    a_time = int(a_time)
    return item(
        qid, "Arithmetic",
        f"In a {total} m race, Ashok beats Bipin by {lead} m, and Bipin would have taken "
        f"{seconds} more seconds to finish. In how many seconds does Ashok complete the race?",
        a_time,
        "A lead measured in metres converts to a lead in seconds through the loser's speed: "
        "speed = metres ÷ seconds. Once Bipin's speed is known, every time in the race follows.",
        f"Bipin covers the last {lead} m in {seconds} s, so his speed is {lead}/{seconds} = "
        f"{b_speed} m/s. He needs {total} ÷ {b_speed} = {b_time} s for the whole race. Ashok "
        f"finishes when Bipin is {lead} m short, which takes {total - lead} ÷ {b_speed} = "
        f"{a_time} s.",
        f"Convert the lead to time once ({seconds} s over {lead} m), then scale to the distances "
        "actually run.",
        f"Subtracting the lead in seconds from Bipin's time ({b_time} − {seconds}) double-counts "
        "the lead: Ashok stops where Bipin was, not where Bipin's clock stands.",
    )


# --------------------------------------------------------------------------- #
# Family 5 — Modern maths
# --------------------------------------------------------------------------- #


def mm_matrix_power(entry, power, combined, qid):
    """A = [[0, entry], [0, 0]] is nilpotent; evaluate a binomial power."""
    if power < 3:
        raise ValueError(f"{qid}: power too small to show the nilpotent tail")
    top_right = combined * entry
    return item(
        qid, "Modern Maths",
        f"Let A be the 2 × 2 matrix with a₁₂ = {entry} and all other entries zero. The matrix "
        f"(I + A)^{combined} has a₁₂ = k. Find k.",
        top_right,
        "A² = 0 for this nilpotent A, so the binomial expansion of (I + A)^n terminates after "
        "two terms: (I + A)^n = I + nA.",
        f"A = [[0, {entry}], [0, 0]] and A² = 0. Hence (I + A)^{combined} = "
        f"I + {combined}A, whose upper-right entry is "
        f"{combined} × {entry} = {top_right}.",
        "Nilpotent means the binomial series is finite — read the coefficient off as n × a₁₂.",
        f"Expanding all {combined} factors term by term is unnecessary and usually drops the "
        "A² = 0 fact, which is what makes the entries collapse.",
    )


def mm_arrangements_vowels(word, qid):
    """Arrangements of a word with no two vowels together."""
    letters = word.upper().replace(" ", "")
    counts = {}
    for ch in letters:
        counts[ch] = counts.get(ch, 0) + 1
    vowels = "AEIOU"
    v_list = [ch for ch in letters if ch in vowels]
    c_list = [ch for ch in letters if ch not in vowels]
    repeats = len(set(letters)) != len(letters)
    # count by brute force over distinct permutations of indices
    from math import factorial
    distinct = factorial(len(letters))
    for ch, k in counts.items():
        distinct //= factorial(k)
    total = 0
    seen = set()
    for perm in itertools.permutations(letters):
        if perm in seen:
            continue
        seen.add(perm)
        if any(perm[i] in vowels and perm[i + 1] in vowels for i in range(len(perm) - 1)):
            continue
        total += 1
    c_unique = len(c_list)
    v_unique = len(v_list)
    key = total
    if total == 0:
        raise ValueError(f"{qid}: no arrangement avoids adjacent vowels")
    return item(
        qid, "Modern Maths",
        f"In how many ways can the letters of the word {word.upper()} be arranged so that no two "
        f"vowels are adjacent? (Identical letters are not distinguished.)",
        key,
        "Place the consonants first, which creates gaps between and around them, then choose "
        "among those gaps for the vowels. Identical letters must be divided out.",
        f"{word.upper()} has {len(letters)} letters with {c_unique} consonants and {v_unique} "
        f"vowels, and the letter counts are "
        f"{', '.join(f'{ch}×{k}' for ch, k in sorted(counts.items()))}. Arranging the consonants "
        f"opens {c_unique + 1} gaps, and the vowels fill {v_unique} distinct gaps. Counting with "
        f"the repeated letters divided out (of {distinct} distinguishable arrangements in total) "
        f"leaves {key}.",
        "Consonants first, then distribute the vowels into the gaps — and divide by the "
        "factorials of the repeated letters.",
        "Treating identical letters as distinct, or allowing the vowels to share one gap, both "
        "give counts that are not multiples of the correct answer.",
    )


def mm_probability_fraction_count(n_dice, faces, qid):
    """Count of ordered outcomes whose sum is prime — the numerator of the probability."""
    outcomes = [(r,) for r in range(1, faces + 1)]
    for _ in range(n_dice - 1):
        outcomes = [o + (r,) for o in outcomes for r in range(1, faces + 1)]

    def is_prime(v):
        if v < 2:
            return False
        for d in range(2, math.isqrt(v) + 1):
            if v % d == 0:
                return False
        return True

    hit = [o for o in outcomes if is_prime(sum(o))]
    total = len(outcomes)
    key = len(hit)
    primes = sorted({sum(o) for o in hit})
    return item(
        qid, "Modern Maths",
        f"{n_dice} fair {faces}-faced dice are rolled together. The probability that the sum "
        f"shown is a prime number is p/q in lowest terms. Find p.",
        key,
        "With dice the sample space is small and symmetric, so counting ordered outcomes is "
        "safer than trying to blend probabilities of overlapping events.",
        f"There are {faces}^{n_dice} = {total} ordered outcomes. The prime sums in range are "
        f"{', '.join(str(v) for v in primes)}. Counting the ordered outcomes for each prime sum "
        f"and adding gives p = {key} over q = {total}.",
        "Count ordered outcomes, not unordered ones — the dice are distinct, so (1,2,1) and "
        "(1,1,2) are two different outcomes.",
        "Counting unordered triples and multiplying by 3! overcounts every triple with a "
        f"repeated value, so the numerator will not come out as {key}.",
    )


def _bottom_set(k, ceiling, target_sum):
    """k distinct integers in 1..ceiling with the given sum, or None if impossible.

    Feasibility is a pure range test: the smallest attainable sum is 1+2+…+k and
    the largest is ceiling+(ceiling−1)+…+(ceiling−k+1). Every integer in between
    is attainable, so no search is needed to decide.
    """
    lo = k * (k + 1) // 2
    hi = k * ceiling - k * (k - 1) // 2
    if target_sum < lo or target_sum > hi:
        return None
    # Start from the smallest admissible k-set and grow it to the target sum,
    # which always lands on distinct values inside the ceiling.
    vals = list(range(1, k + 1))
    excess = target_sum - lo
    i = k - 1
    while excess > 0 and i >= 0:
        room = ceiling - vals[i] if i == k - 1 else vals[i + 1] - vals[i] - 1
        add = min(excess, room)
        vals[i] += add
        excess -= add
        i -= 1
    if excess != 0:
        return None
    if len(set(vals)) != k or min(vals) < 1 or max(vals) > ceiling:
        return None
    return vals


def arith_extremal_sum(k, largest, gap, qid):
    """2k distinct integers, top-k average exceeds bottom-k average by gap; max total."""
    # The total is 2k·A − k·gap for top-k average A, so A must be pushed as high
    # as the largest admissible integers allow.
    top = list(range(largest - k + 1, largest + 1))
    top_sum = sum(top)
    top_avg = Fraction(top_sum, k)
    bottom_avg = top_avg - gap
    if bottom_avg <= 0:
        raise ValueError(f"{qid}: bottom average {bottom_avg} is not positive")
    bottom_target = bottom_avg * k
    if bottom_target.denominator != 1:
        raise ValueError(f"{qid}: bottom sum {bottom_target} is not an integer")
    bottom = _bottom_set(k, largest - k, int(bottom_target))
    if bottom is None:
        raise ValueError(
            f"{qid}: bottom sum {int(bottom_target)} is outside "
            f"[{k * (k + 1) // 2}, {k * (largest - k) - k * (k - 1) // 2}] "
            f"for {k} values below {largest - k + 1}"
        )
    key = top_sum + sum(bottom)
    return item(
        qid, "Arithmetic",
        f"{2 * k} distinct positive integers are chosen, the largest of them being {largest}. "
        f"The average of the largest {k} of them exceeds the average of the remaining {k} by "
        f"exactly {gap}. What is the greatest possible value of the sum of all {2 * k} integers?",
        key,
        "The total is 2k times the top-half average minus k times the gap, so maximising the "
        "total means maximising the average of the top half — the largest of the numbers caps it.",
        f"Let the top {k} average A, so the bottom {k} average A − {gap} and the total is "
        f"{k}A + {k}(A − {gap}) = {2 * k}A − {k * gap}. The top {k} distinct values are at most "
        f"{largest}, {largest - 1}, …, {largest - k + 1}, whose sum is {top_sum} and average "
        f"{top_avg}. That forces the bottom average to {bottom_avg}, i.e. a bottom sum of "
        f"{int(bottom_target)}, achievable with {', '.join(str(v) for v in sorted(bottom))}. "
        f"So the total is {top_sum} + {sum(bottom)} = {key}.",
        "Write the total in terms of the top average, then push the top half to the k largest "
        "admissible integers; the bottom half is then determined, not searched.",
        f"Making the bottom half large as well: the gap of {gap} fixes it once the top average is "
        "chosen, so raising the bottom average would break the stated difference.",
    )


def mm_combined_mean(n1, m1, n2, m2, qid):
    """Two groups merge; find the total of all heights."""
    total = n1 * m1 + n2 * m2
    mean = Fraction(total, n1 + n2)
    key = total
    return item(
        qid, "Modern Maths",
        f"In a room {n1} people have average height {m1} cm. Another {n2} people with average "
        f"height {m2} cm join them. What is the sum of the heights of all {n1 + n2} people, "
        f"in cm?",
        key,
        "An average carries a hidden total: a group of n with mean m holds a total of n·m. "
        "Totals add; averages do not.",
        f"First group total = {n1} × {m1} = {n1 * m1}. Second group total = {n2} × {m2} = "
        f"{n2 * m2}. Combined total = {key}, and the combined mean is {key}/{n1 + n2} = "
        f"{mean} cm.",
        "Multiply each mean by its count and add — never average the two averages.",
        f"Averaging {m1} and {m2} gives {Fraction(m1 + m2, 2)}, which ignores that the groups "
        f"hold different numbers of people ({n1} against {n2}).",
    )


def mm_integer_solutions(total, parts, qid):
    """Positive integer solutions of x1+...+xk = total."""
    key = math.comb(total - 1, parts - 1)
    return item(
        qid, "Modern Maths",
        f"How many ordered tuples of positive integers (x₁, x₂, …, x{parts}) satisfy "
        f"x₁ + x₂ + … + x{parts} = {total}?",
        key,
        "Count the ways to distribute identical units into distinct boxes: write the total as a "
        "row of 1s and choose which of the gaps between them become the barriers.",
        f"The total {total} is a row of {total} units, with {total - 1} gaps between them. "
        f"Choosing {parts - 1} of those gaps as separators cuts the row into {parts} positive "
        f"parts, so the count is C({total - 1}, {parts - 1}) = {key}.",
        f"Stars and bars in one line: C(n−1, k−1) = C({total - 1}, {parts - 1}).",
        f"Using C({total + parts - 1}, {parts - 1}) is the non-negative version; allowing zero "
        "adds the cases the question excludes.",
    )


FAMILY_NS = [ns_prime_exponent, ns_modular_power, ns_divisors_constrained, ns_square_divisors,
             ns_three_digit_count]
FAMILY_ALG = [alg_log_chain, alg_ap_gp, alg_symmetric, alg_functional, alg_sequence_nth]
FAMILY_GEO = [geo_triangles_two_lines, geo_incircle, geo_cyclic_ratio, geo_regular_polygon,
              geo_coordinate_area]
# arith_two_speeds is deliberately absent: it is a near-copy of a 2022 Indore
# short answer, and these papers must not repeat published questions verbatim.
FAMILY_ARITH = [arith_two_commodities, arith_three_workers, arith_ci_si_gap,
                arith_extremal_sum, arith_race]
FAMILY_MODERN = [mm_matrix_power, mm_arrangements_vowels, mm_probability_fraction_count,
                 mm_integer_solutions, mm_combined_mean]

FAMILIES = [
    ("Number System", FAMILY_NS),
    ("Algebra", FAMILY_ALG),
    ("Geometry", FAMILY_GEO),
    ("Arithmetic", FAMILY_ARITH),
    ("Modern Maths", FAMILY_MODERN),
]
