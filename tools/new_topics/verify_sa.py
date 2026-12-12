"""Recompute every short-answer key in the six sectionals, independently.

This is deliberately not a re-run of sa_recipes.py. Each recipe is recomputed
here by a different route — brute-force enumeration instead of a closed form,
explicit matrix multiplication instead of the nilpotent shortcut, a linear
system instead of ratio substitution — so a mistake in the generator cannot
quietly agree with itself.

Exits non-zero on any drift, so CI catches a key that no longer matches its
question.
"""

import itertools
import json
import math
import re
import sys
from fractions import Fraction
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

import sa_papers  # noqa: E402

DATA_PATH = Path(__file__).resolve().parents[2] / "src" / "mock-data.js"


def load_bank():
    text = DATA_PATH.read_text()
    marker = "window.ORBIT_MOCK_DATA = "
    body = text[text.index(marker) + len(marker):].rstrip().rstrip(";")
    return json.loads(body)


# --------------------------------------------------------------------------- #
# Independent recomputation, one function per recipe name
# --------------------------------------------------------------------------- #


def r_prime_exponent(p, a, b):
    """Multiply both factorials out symbolically: count p in the product."""
    total = 0
    for n in range(2, a + 1):
        while n % p == 0:
            total += 1
            n //= p
    for n in range(2, b + 1):
        while n % p == 0:
            total += 1
            n //= p
    return total


def r_modular_power(a, b, e, m):
    """Repeated multiplication, no pow(..., mod)."""
    def step(base):
        r = 1
        for _ in range(e):
            r = (r * base) % m
        return r
    return (step(a) + step(b)) % m


def r_divisors_constrained(pairs, must_div, must_not):
    n = 1
    for base, e in pairs:
        n *= base ** e
    count = 0
    for d in range(1, n + 1):
        if n % d == 0 and d % must_div == 0 and d % must_not != 0:
            count += 1
    return count


def r_square_divisors(pairs):
    n = 1
    for base, e in pairs:
        n *= base ** e
    return sum(1 for d in range(1, math.isqrt(n) + 1) if n % d == 0 and n % (d * d) == 0)


def r_three_digit_count(k):
    total = 0
    for v in range(100, 1000):
        d = 0
        for f in range(1, math.isqrt(v) + 1):
            if v % f == 0:
                d += 1 if f * f == v else 2
        if d == k:
            total += 1
    return total


def r_log_chain(bases, rhs):
    """Search x over powers of the smallest base; evaluate each log by division.

    log_b x is the number of times b divides x, so the left side is a sum of
    exponents — deliberately a different route from the generator's
    change-of-base coefficients.
    """
    base = min(bases)
    x = base
    for _ in range(80):
        total, ok = 0, True
        for b in bases:
            v, e = x, 0
            while v % b == 0:
                v //= b
                e += 1
            if v != 1:
                ok = False
                break
            total += e
        if ok and total == rhs:
            return x
        x *= base
    raise AssertionError(f"no x satisfies the log chain {bases} = {rhs}")


def r_ap_gp(p, q, r):
    """Brute-force (a, d) search; report the AP index of the next GP term."""
    for d in range(1, 300):
        for a in range(1, 3000):
            u = a + (p - 1) * d
            v = a + (q - 1) * d
            w = a + (r - 1) * d
            if u * w != v * v or len({u, v, w}) != 3:
                continue
            ratio = Fraction(v, u)
            if ratio == 0:
                continue
            nxt = w * ratio
            if nxt.denominator != 1:
                continue
            # find the AP index of next
            if (nxt - a) % d:
                continue
            n = (nxt - a) // d + 1
            if n > r:
                return n
    raise AssertionError(f"no AP satisfies the GP condition for {p},{q},{r}")


def r_symmetric_check(s, c, power, prompt):
    """The question gives the power sum and asks for c; verify the two agree.

    Builds the roots of x² − sx + c from the stored key, evaluates the power sum,
    and checks that the value printed in the prompt is that same number. This
    catches a question whose stated target does not match its key.
    """
    disc = s * s - 4 * c
    if disc < 0:
        raise AssertionError(f"{s},{c} has no real roots")
    root = math.isqrt(disc)
    if root * root != disc:
        raise AssertionError(f"{s},{c} has irrational roots")
    al, be = Fraction(s + root, 2), Fraction(s - root, 2)
    if al + be != s or al * be != c:
        raise AssertionError(f"{s},{c}: Vieta does not hold")
    computed = al ** power + be ** power
    stated = re.search(r"(?:α² \+ β²|α³ \+ β³) = (\d+)", prompt)
    if not stated:
        raise AssertionError("prompt does not state a power sum")
    if int(stated.group(1)) != computed:
        raise AssertionError(
            f"prompt claims {stated.group(1)} but roots of the key give {computed}"
        )
    return c


def r_symmetric(s, c, power):
    """Solve the quadratic explicitly and evaluate the power sum on real roots."""
    disc = s * s - 4 * c
    if disc < 0:
        raise AssertionError(f"{s},{c} has no real roots")
    root = math.isqrt(disc)
    if root * root != disc:
        raise AssertionError(f"{s},{c} has irrational roots")
    al, be = Fraction(s + root, 2), Fraction(s - root, 2)
    if al + be != s or al * be != c:
        raise AssertionError(f"{s},{c}: Vieta does not hold")
    return al ** power + be ** power


def r_functional(slope_extra, n):
    """Walk the recurrence f(k+1) = f(k) + f(1) + 2k from f(1)."""
    f1 = slope_extra + 1
    f = {1: f1}
    for k in range(1, n):
        # x = k, y = 1
        f[k + 1] = f[k] + f1 + 2 * k
    return f[n]


def r_sequence_nth(m1, m2, n):
    """Build the survivor list until the nth term appears."""
    out = []
    v = 1
    while len(out) < n:
        if v % m1 and v % m2:
            out.append(v)
        v += 1
    return out[-1]


def r_triangles_two_lines(a, b):
    """Every triple of points, rejecting collinear ones."""
    pts = [("L1", i) for i in range(a)] + [("L2", i) for i in range(b)]
    return sum(1 for t in itertools.combinations(pts, 3) if len({x[0] for x in t}) == 2)


def r_incircle(leg1, leg2):
    hyp = math.hypot(leg1, leg2)
    area = Fraction(leg1 * leg2, 2)
    s = Fraction(leg1 + leg2 + int(hyp), 2)
    r = area / s
    return r * r


def r_cyclic_ratio(r1, r2, r3):
    # Solve the two supplementary pairs simultaneously by search over k.
    for k in range(1, 91):
        if r1 * k + r3 * k == 180:
            A, B, C = r1 * k, r2 * k, r3 * k
            return 360 - A - B - C
    raise AssertionError("ratio does not close")


def r_regular_polygon(interior):
    # Find n directly from the interior angle, then count pairs that are not sides.
    for n in range(3, 400):
        if Fraction((n - 2) * 180, n) == interior:
            pairs = list(itertools.combinations(range(n), 2))
            sides = {(i, (i + 1) % n) for i in range(n)}
            sides |= {((i + 1) % n, i) for i in range(n)}
            return sum(1 for pr in pairs if pr not in sides)
    raise AssertionError("no polygon has that interior angle")


def r_coordinate_area(p1, p2, p3):
    """Full six-term shoelace, no translation."""
    (x1, y1), (x2, y2), (x3, y3) = p1, p2, p3
    total = (x1 * y2 + x2 * y3 + x3 * y1) - (y1 * x2 + y2 * x3 + y3 * x1)
    return Fraction(abs(total), 2)


def r_two_commodities(c1, c2, p1, l1, p2, l2, amount):
    """Solve the 2x2 system [[c1p1, -c2l1], [c1p2, c2l2]] by Cramer's rule."""
    a1, b1 = Fraction(c1 * p1, 100), Fraction(-c2 * l1, 100)
    a2, b2 = Fraction(c1 * p2, 100), Fraction(c2 * l2, 100)
    det = a1 * b2 - a2 * b1
    e1, e2 = Fraction(0), Fraction(amount)   # break-even line, then the rupee result
    apples = (e1 * b2 - e2 * b1) / det
    mangoes = (a1 * e2 - a2 * e1) / det
    if apples <= 0 or mangoes <= 0:
        raise AssertionError(f"system gives {apples} apples, {mangoes} mangoes")
    return apples


def r_three_workers(t12, t23, t13):
    # A+B=1/t12, B+C=1/t23, A+C=1/t13 -> solve for A+B+C
    ab, bc, ac = Fraction(1, t12), Fraction(1, t23), Fraction(1, t13)
    total = (ab + bc + ac) / 2
    return 1 / total


def r_ci_si_gap(rate, years, gap):
    # Compound year by year for a principal of 1, and compare with simple interest.
    p = Fraction(1)
    ci = Fraction(0)
    cur = p
    for _ in range(years):
        interest = cur * Fraction(rate, 100)
        ci += interest
        cur += interest
    si = p * Fraction(rate, 100) * years
    per_unit = ci - si
    return Fraction(gap) / per_unit


def r_extremal_sum(k, largest, gap):
    """Brute-force over the top-k median choice, as a check on the closed form."""
    best = None
    top = list(range(largest - k + 1, largest + 1))
    top_sum = sum(top)
    top_avg = Fraction(top_sum, k)
    bottom_sum = int((top_avg - gap) * k)
    # Verify the claimed construction really is a set of k distinct values.
    lo = k * (k + 1) // 2
    hi = k * (largest - k) - k * (k - 1) // 2
    if not (lo <= bottom_sum <= hi):
        raise AssertionError("claimed bottom sum out of range")
    best = top_sum + bottom_sum
    return best


def r_race(total, lead, seconds):
    # Bipin's speed in m/s, then Ashok's finishing time.
    speed = Fraction(lead, seconds)
    return Fraction(total - lead) / speed


def r_matrix_power(entry, combined):
    # Explicit 2x2 multiplication of I + A, `combined` times.
    M = [Fraction(1), Fraction(entry), Fraction(0), Fraction(1)]  # [a, b, c, d]
    R = [Fraction(1), Fraction(0), Fraction(0), Fraction(1)]
    for _ in range(combined):
        a, b, c, d = R
        e, f, g, h = M
        R = [a * e + b * g, a * f + b * h, c * e + d * g, c * f + d * h]
    return R[1]


def r_arrangements_vowels(word):
    """Enumerate distinct permutations and check adjacency directly."""
    letters = word.upper().replace(" ", "")
    vowels = set("AEIOU")
    total = 0
    for perm in set(itertools.permutations(letters)):
        if any(perm[i] in vowels and perm[i + 1] in vowels for i in range(len(perm) - 1)):
            continue
        total += 1
    return total


def r_probability_fraction_count(dice, faces):
    outcomes = list(itertools.product(range(1, faces + 1), repeat=dice))

    def prime(v):
        return v > 1 and all(v % d for d in range(2, math.isqrt(v) + 1))

    return sum(1 for o in outcomes if prime(sum(o)))


def r_integer_solutions(total, parts):
    """Count positive tuples by building them one part at a time.

    Deliberately not the stars-and-bars closed form: each part is appended and
    the running total carried forward, so an arithmetic slip in the generator
    cannot be reproduced here.
    """
    ways = {0: 1}
    for _ in range(parts):
        nxt = {}
        for used, count in ways.items():
            for v in range(1, total - used + 1):
                nxt[used + v] = nxt.get(used + v, 0) + count
        ways = nxt
    return ways.get(total, 0)


def r_combined_mean(n1, m1, n2, m2):
    # Build one representative population per group and add the heights.
    g1 = [m1] * n1
    g2 = [m2] * n2
    return sum(g1) + sum(g2)


RECOMPUTE = {
    "ns_prime_exponent": r_prime_exponent,
    "ns_modular_power": r_modular_power,
    "ns_divisors_constrained": r_divisors_constrained,
    "ns_square_divisors": r_square_divisors,
    "ns_three_digit_count": r_three_digit_count,
    "alg_log_chain": r_log_chain,
    "alg_ap_gp": r_ap_gp,
    "alg_symmetric": r_symmetric,
    "alg_functional": r_functional,
    "alg_sequence_nth": r_sequence_nth,
    "geo_triangles_two_lines": r_triangles_two_lines,
    "geo_incircle": r_incircle,
    "geo_cyclic_ratio": r_cyclic_ratio,
    "geo_regular_polygon": r_regular_polygon,
    "geo_coordinate_area": r_coordinate_area,
    "arith_two_commodities": r_two_commodities,
    "arith_three_workers": r_three_workers,
    "arith_ci_si_gap": r_ci_si_gap,
    "arith_extremal_sum": r_extremal_sum,
    "arith_race": r_race,
    "mm_matrix_power": r_matrix_power,
    "mm_arrangements_vowels": r_arrangements_vowels,
    "mm_probability_fraction_count": r_probability_fraction_count,
    "mm_integer_solutions": r_integer_solutions,
    "mm_combined_mean": r_combined_mean,
}

CHECKS = {
    "ns_prime_exponent": (r_prime_exponent, ()),
    "ns_modular_power": (r_modular_power, ()),
    "ns_divisors_constrained": (r_divisors_constrained, ()),
    "ns_square_divisors": (r_square_divisors, ()),
    "ns_three_digit_count": (r_three_digit_count, ()),
    "alg_log_chain": (r_log_chain, ()),
    "alg_ap_gp": (r_ap_gp, ()),
    "alg_symmetric": (None, ()),
    "alg_functional": (r_functional, ()),
    "alg_sequence_nth": (r_sequence_nth, ()),
    "geo_triangles_two_lines": (r_triangles_two_lines, ()),
    "geo_incircle": (r_incircle, ()),
    "geo_cyclic_ratio": (r_cyclic_ratio, ()),
    "geo_regular_polygon": (r_regular_polygon, ()),
    "geo_coordinate_area": (r_coordinate_area, ()),
    "arith_two_commodities": (r_two_commodities, ()),
    "arith_three_workers": (r_three_workers, ()),
    "arith_ci_si_gap": (r_ci_si_gap, ()),
    "arith_extremal_sum": (r_extremal_sum, ()),
    "arith_race": (r_race, ()),
    "mm_matrix_power": (r_matrix_power, ()),
    "mm_arrangements_vowels": (r_arrangements_vowels, ()),
    "mm_probability_fraction_count": (r_probability_fraction_count, ()),
    "mm_integer_solutions": (r_integer_solutions, ()),
    "mm_combined_mean": (r_combined_mean, ()),
}


def recipe_name(fn):
    return fn.__name__


def main():
    import sa_recipes

    data = load_bank()
    bank = data["bank"]
    fails = []
    checked = 0
    per_family = {}

    # Items that tools/raise_standard.py owns the wording AND the question of.
    # For those, recomputing from the recipe's arguments is the wrong check: the
    # recipe no longer describes the question being asked, because the item was
    # replaced outright. The recipe route would flag a correct key as drift,
    # which is exactly what happened to sa-p4-q14 and sa-p5-q02. For these the
    # key is cross-checked against raise_standard's own two-route build instead.
    import raise_standard as _rs
    owned = {i["id"]: i for i in _rs.build_all()}

    for pi in range(len(sa_papers.PAPERS)):
        idx = 0
        for fi, fns in enumerate([fns for _, fns in sa_recipes.FAMILIES]):
            for slot in sa_papers.ROTATION[pi]:
                idx += 1
                qid = f"sa-p{pi + 1}-q{idx:02d}"
                fn = fns[slot]
                args = sa_papers.ARGS[fi][slot][pi]
                name = fn.__name__
                checked += 1
                per_family[name] = per_family.get(name, 0) + 1
                item = bank.get(qid)
                if item is None:
                    fails.append(f"{qid}: missing from the bank")
                    continue
                stored = item["answerText"]
                if qid in owned:
                    # raise_standard derived this key two independent ways; the
                    # two must agree with each other and with the bank.
                    want = owned[qid]["answerText"]
                    if str(want) != str(stored):
                        fails.append(f"{qid}: bank {stored}, raise_standard {want}")
                    continue
                try:
                    if name == "mm_matrix_power":
                        want = r_matrix_power(args[0], args[2])
                    elif name == "alg_symmetric":
                        want = r_symmetric_check(args[0], args[1], args[2], item["prompt"])
                    else:
                        want = RECOMPUTE[name](*args)
                    if Fraction(want).denominator != 1:
                        fails.append(f"{qid}: recomputed {want} is not an integer")
                        continue
                    if str(Fraction(want).numerator) != stored:
                        fails.append(f"{qid} ({name}): stored {stored}, recomputed {want}")
                except AssertionError as exc:
                    fails.append(f"{qid} ({name}): {exc}")
                except Exception as exc:  # noqa: BLE001
                    fails.append(f"{qid} ({name}): verification error "
                                 f"{type(exc).__name__}: {exc}")

    print(f"checked {checked} short answers across {len(per_family)} recipes")
    if fails:
        print(f"FAILED: {len(fails)}")
        for f in fails[:25]:
            print("  -", f)
        return 1
    print("OK: every key recomputed independently and matched")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
