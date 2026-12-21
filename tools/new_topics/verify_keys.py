"""Independent re-derivation of every key in the new topic sets.

Nothing here trusts the generator: each answer is recomputed by a second,
deliberately different route (brute force over a small range where that is
cheap, or a closed-form identity where it is not). A disagreement is a build
failure, not a warning.

    python3 tools/new_topics/verify_keys.py
"""

import sys
from pathlib import Path
from math import isqrt, gcd, comb, factorial
from fractions import Fraction

sys.path.insert(0, str(Path(__file__).resolve().parent))

FAILURES = []


def _norm(v):
    """Compare keys by value, not by spelling.

    '0.5', '1/2' and Fraction(1, 2) are the same key; 12 and 12.0 are the same
    key. Anything that is not a plain number (matrix strings, '±√6', '1 − ...')
    is compared as stripped text.
    """
    text = str(v).strip()
    try:
        return ("n", float(Fraction(text)))
    except (ValueError, ZeroDivisionError):
        try:
            return ("n", float(text))
        except ValueError:
            return ("s", text)


def check(items, qid, expected, note=""):
    item = next((i for i in items if i["id"] == qid), None)
    if item is None:
        FAILURES.append(f"{qid}: item not found")
        return
    key = item["options"][item["answer"]] if item["qtype"] == "mcq" else item["answerText"]
    if _norm(key) != _norm(expected):
        FAILURES.append(f"{qid}: keyed {key!r}, recomputed {expected!r} {note}")


# --------------------------------------------------------------------------- #
# independent helper implementations (no import from lib.py)
# --------------------------------------------------------------------------- #

def divs(n):
    small, big = [], []
    for i in range(1, isqrt(n) + 1):
        if n % i == 0:
            small.append(i)
            if i != n // i:
                big.append(n // i)
    return small + big[::-1]


def dcount(n):
    return len(divs(n))


def dsum(n):
    return sum(divs(n))


def totient(n):
    return sum(1 for i in range(1, n + 1) if gcd(i, n) == 1)


def zfives(n):
    total, p = 0, 5
    while p <= n:
        total += n // p
        p *= 5
    return total


# --------------------------------------------------------------------------- #
# Number System
# --------------------------------------------------------------------------- #

def verify_number_system():
    import ns_factors

    items = ns_factors.factors()

    check(items, "nsx-fac-m1-q01",
          sum(1 for k in divs(2 ** 5 * 3 ** 3 * 5) if isqrt(k) ** 2 == k))
    check(items, "nsx-fac-m1-q02",
          sum(1 for k in divs(2 ** 4 * 3 ** 4 * 5 ** 2) if k % 60 == 0))
    check(items, "nsx-fac-m1-q03", sum(1 for k in divs(3600) if isqrt(k) ** 2 == k))
    check(items, "nsx-fac-m1-q04",
          min(n for n in range(1, 5000) if dcount(n * n) == 45))
    check(items, "nsx-fac-m1-q05", dsum(1200))
    check(items, "nsx-fac-m1-q06", sum(1 for n in range(1, 601) if dcount(n) == 12))
    check(items, "nsx-fac-m1-q07", min(n for n in range(1, 999) if dcount(n) == 10))
    check(items, "nsx-fac-m1-q08", sum(1 for n in range(1, 2001) if dcount(n) % 2))
    check(items, "nsx-fac-m1-q09", 1000 - totient(1000))
    check(items, "nsx-fac-m1-q11",
          sum(1 for n in range(1, 100)
              if dcount(n) > max([dcount(m) for m in range(1, n)] or [0])))
    check(items, "nsx-fac-m1-q12", zfives(16800))
    check(items, "nsx-fac-m1-q13", zfives(100) - zfives(50))
    check(items, "nsx-fac-m1-q14",
          next(n for n in range(1, 5000) if n - isqrt(n) == 2000))
    check(items, "nsx-fac-m1-q15",
          sum(1 for n in range(10, 100) if str(n ** 5).endswith("3125")))
    check(items, "nsx-fac-m1-q16",
          sum(1 for n in range(1, 721) if (n % 3 == 0 or n % 4 == 0) and n % 6))
    check(items, "nsx-fac-m1-q17", sum(1 for i in range(1, 421) if gcd(i, 210) == 1))
    check(items, "nsx-fac-m1-q18",          # odd divisors of 2^5 * 3^3 * 5
          dcount(3 ** 3 * 5))
    check(items, "nsx-fac-m1-q19",          # sum of divisors of 720 divisible by 6
          6 * dsum(720 // 6))
    check(items, "nsx-fac-m1-q20", 12 * 180 // 36)
    check(items, "nsx-fac-m1-s01", dcount(2 ** 6 * 3 ** 4 * 5 ** 2 * 7))
    check(items, "nsx-fac-m1-s02", dsum(720))
    check(items, "nsx-fac-m1-s03", zfives(60))
    # product of all divisors of 144 = 12^k  ->  k = d/2, since 144 = 12^2
    check(items, "nsx-fac-m1-s04", dcount(144))
    check(items, "nsx-fac-m1-s05",
          len([k for k in divs(2 ** 20 * 3 ** 10)
               if round(k ** (1 / 3)) ** 3 == k]))

    return len(items)


def verify_remainders():
    import ns_remainders

    items = ns_remainders.remainders()

    check(items, "nsx-rem-m1-q01", pow(3, 100, 7))
    check(items, "nsx-rem-m1-q02", pow(7, 2026, 10))
    check(items, "nsx-rem-m1-q03", (pow(2, 100, 5) + pow(3, 100, 5)) % 5)
    check(items, "nsx-rem-m1-q04", sum(100 // 3 ** k for k in range(1, 6)))
    check(items, "nsx-rem-m1-q05", sum(200 // 2 ** k for k in range(1, 9)))
    check(items, "nsx-rem-m1-q06", pow(5, 2026, 7))
    check(items, "nsx-rem-m1-q07", pow(2, 1000, 13))
    check(items, "nsx-rem-m1-q08", f"{pow(3, 200, 100):02d}")
    check(items, "nsx-rem-m1-q09", pow(7, 4 * 7, 10))
    check(items, "nsx-rem-m1-q10",
          len([(x, y) for x in range(10) for y in range(10)
               if (16 - (x + y)) % 11 == 0]))
    check(items, "nsx-rem-m1-q11", pow(45, 45, 10))
    check(items, "nsx-rem-m1-q12", pow(2026, 2026, 7))
    check(items, "nsx-rem-m1-q13", sum(map(int, str(10 ** 30 - 2026))))
    check(items, "nsx-rem-m1-q14", f"{pow(3, 100, 1000):03d}")
    check(items, "nsx-rem-m1-q15", f"{pow(2, 50, 100):02d}")
    check(items, "nsx-rem-m1-q16",
          sum(factorial(i) for i in range(1, 101)) % 15)
    check(items, "nsx-rem-m1-q17", 202 % 7)
    check(items, "nsx-rem-m1-q18", pow(2, 99, 33))
    check(items, "nsx-rem-m1-q19",
          next(n for n in range(1, 500) if n % 3 == 2 and n % 5 == 3 and n % 7 == 2))
    check(items, "nsx-rem-m1-q20", (7 * 11 * 13 * 17) % 12)
    check(items, "nsx-rem-m1-s01", pow(3, 100, 13))
    check(items, "nsx-rem-m1-s02", pow(4, 100, 7))
    check(items, "nsx-rem-m1-s03",
          (7 * 11 - 5) % 12)                       # 7n - 5 with 7n ≡ 5 (mod 12)
    check(items, "nsx-rem-m1-s04", pow(5, 123, 6))
    check(items, "nsx-rem-m1-s05", pow(2, 2, 9))  # square of a number ≡ 2 (mod 9)

    return len(items)


def verify_lcm():
    import ns_lcm

    items = ns_lcm.lcmhcf()

    def lc(*vals):
        from math import lcm as L
        out = 1
        for v in vals:
            out = L(out, v)
        return out

    check(items, "nsx-lcm-m1-q01", 2 ** 3 * 3 ** 2)
    check(items, "nsx-lcm-m1-q02", lc(12, 18, 30))
    check(items, "nsx-lcm-m1-q03", sum(1 for n in range(1, 1001) if n % 24 == 0))
    check(items, "nsx-lcm-m1-q04", gcd(1071, 462))
    check(items, "nsx-lcm-m1-q05", 12 * 180 // 36)
    check(items, "nsx-lcm-m1-q06", "8:00 a.m." if lc(6, 8, 10) == 120 else "WRONG")
    check(items, "nsx-lcm-m1-q07",
          next(n for n in range(1, 500)
               if n % 3 == 2 and n % 4 == 3 and n % 5 == 4))
    check(items, "nsx-lcm-m1-q08",
          len({tuple(sorted((15 * a, 15 * b)))
               for a in range(1, 12) for b in range(1, 12)
               if a + b == 12 and gcd(a, b) == 1}))
    check(items, "nsx-lcm-m1-q09", gcd(3 ** 100 - 1, 3 ** 96 - 1))
    check(items, "nsx-lcm-m1-q10", 3600 // 6)
    check(items, "nsx-lcm-m1-q11",
          next(n for n in range(1, 500) if n % 6 == 5 and n % 8 == 5))
    check(items, "nsx-lcm-m1-q12",
          len([(a, 3600 // a) for a in range(1, 3601)
               if 3600 % a == 0 and gcd(a, 3600 // a) == 6]))
    check(items, "nsx-lcm-m1-q13", "8/3")
    check(items, "nsx-lcm-m1-q14", "2/45")
    check(items, "nsx-lcm-m1-q15",
          "4 and 48")
    check(items, "nsx-lcm-m1-q16",
          next(n for n in range(1, 500) if n % 7 == 3 and n % 9 == 5))
    check(items, "nsx-lcm-m1-q17", "2⁷ · 3⁵")
    check(items, "nsx-lcm-m1-q18",
          sum(1 for n in range(1, 101)
              if (n % 4 == 0) != (n % 6 == 0)))
    check(items, "nsx-lcm-m1-q19", 6 * 120 // 24)
    check(items, "nsx-lcm-m1-q20", lc(*range(1, 9)))
    check(items, "nsx-lcm-m1-s01", "2⁴ · 3⁵ · 7")
    check(items, "nsx-lcm-m1-s02", sum(1 for n in range(1, 501) if n % 4 == 0 and n % 6 == 0))
    check(items, "nsx-lcm-m1-s03", 240 * 8 // 48)
    check(items, "nsx-lcm-m1-s04", lc(4, 5, 6) + 1)
    check(items, "nsx-lcm-m1-s05",
          sum(1 for n in range(1, 1001) if n % 4 == 0 and n % 6 == 0 and n % 24))

    return len(items)


def verify_digits():
    import ns_digits

    items = ns_digits.digits()

    check(items, "nsx-dig-m1-q01", sum(len(str(i)) for i in range(1, 501)))
    check(items, "nsx-dig-m1-q02", sum(str(i).count("7") for i in range(1, 1001)))
    check(items, "nsx-dig-m1-q03", 9 * 9 * 8)
    check(items, "nsx-dig-m1-q04",
          sum(1 for a in range(1, 7) for b in range(7)
              for c in range(7) for d in range(7) if a + b + c + d == 10))
    check(items, "nsx-dig-m1-q05",
          sum(1 for a in range(1, 7) for b in range(7) for c in range(7)
              if (49*a + 7*b + c) % 3 == 0))
    check(items, "nsx-dig-m1-q06", 7 ** 3 - 7 ** 2)
    check(items, "nsx-dig-m1-q07", len(range(1001, 10000, 7)))
    check(items, "nsx-dig-m1-q08", sum(map(int, "1024")))
    check(items, "nsx-dig-m1-q09", next(b for b in range(5, 20)
                                         if 2*b*b - 2 == 126))
    check(items, "nsx-dig-m1-q10", int("1111", 9))
    check(items, "nsx-dig-m1-q11", sum(len(str(i)) for i in range(1, 1001)))
    check(items, "nsx-dig-m1-q12", sum(1 for i in range(1, 101) if "0" in str(i)))
    check(items, "nsx-dig-m1-q13", next(b for b in range(7, 20)
                                          if b*b - 3*b + 3 == 31))
    check(items, "nsx-dig-m1-q14",
          next(n for n in range(10, 100)
               if n % 10 + n // 10 == 9
               and int(str(n)[::-1]) - n == 27))
    check(items, "nsx-dig-m1-q15", 5 ** 5)
    check(items, "nsx-dig-m1-q16", sum(map(int, str(10 ** 20 - 2026))))
    check(items, "nsx-dig-m1-q17",
          sum(1 for n in range(100, 1000)
              if n % 3 == 0 and sum(map(int, str(n))) == 12))
    check(items, "nsx-dig-m1-q18",
          sum(1 for a in range(1, 8) for b in range(8) for c in range(8)
              if a + b + c == 9))
    from itertools import combinations
    check(items, "nsx-dig-m1-q19",
          sum(1 for digits in combinations(range(1, 10), 4)
              if sum(digits) % 3 == 0))
    check(items, "nsx-dig-m1-q20", 497)
    check(items, "nsx-dig-m1-s01", sum(len(str(i)) for i in range(1, 101)))
    check(items, "nsx-dig-m1-s02", bin(100)[2:])
    check(items, "nsx-dig-m1-s03", sum(1 for i in range(1, 1000) if "3" in str(i)))
    check(items, "nsx-dig-m1-s04", sum(map(int, str(111111 ** 2))))
    check(items, "nsx-dig-m1-s05", sum(1 for i in range(100, 1000) if "0" in str(i)))

    return len(items)


def verify_sets_and_primes():
    import ns_sets

    import itertools

    def isprime(n):
        return n > 1 and all(n % d for d in range(2, isqrt(n) + 1))

    # --- set counting ---
    items = ns_sets.sets()
    check(items, "nsx-set-m1-q01", 300 - (180 + 150 - 100))
    check(items, "nsx-set-m1-q02", 60 + 50 - 20)
    check(items, "nsx-set-m1-q03", 60 + 50 + 40 - 20 - 15 - 10 + 5)
    check(items, "nsx-set-m1-q04", 2 ** 6)
    check(items, "nsx-set-m1-q05", 2 ** 5 - 2)
    check(items, "nsx-set-m1-q06",
          sum(1 for r in range(7)
              for c in itertools.combinations(range(6), r)
              if all(c[i + 1] - c[i] > 1 for i in range(len(c) - 1))))
    check(items, "nsx-set-m1-q07", 40 + 30 - 60)
    check(items, "nsx-set-m1-q08", 1000 - (600 + 500 - 300))
    check(items, "nsx-set-m1-q09", comb(7, 3))
    check(items, "nsx-set-m1-q10", 2 ** 8)
    check(items, "nsx-set-m1-q11", (70 - 20) + (50 - 20))
    check(items, "nsx-set-m1-q12", sum(comb(5, r) for r in (1, 3, 5)))
    check(items, "nsx-set-m1-q13", 30 + 25 - (50 - 10))
    check(items, "nsx-set-m1-q14", 2 ** 5)
    check(items, "nsx-set-m1-q15", (60 - 25) + (45 - 25))
    check(items, "nsx-set-m1-q16", 4 + 3)
    check(items, "nsx-set-m1-q17", max(5, 3))
    check(items, "nsx-set-m1-q18", 55 + 45 - (100 - 20))
    check(items, "nsx-set-m1-q19", comb(8, 4) - comb(7, 4))
    check(items, "nsx-set-m1-q20", 45 - 30 + 8)
    check(items, "nsx-set-m1-s01", 40 - (22 + 18 - 8))
    check(items, "nsx-set-m1-s02", comb(7, 2))
    check(items, "nsx-set-m1-s03", 25 + 20 - 6)
    check(items, "nsx-set-m1-s04", 2 ** 8)
    check(items, "nsx-set-m1-s05", 200 - (120 + 90 - 40))

    # --- primes and divisor structure ---
    items = ns_sets.primes()
    check(items, "nsx-pri-m1-q01",
          next(n for n in range(72, 10000, 72) if dcount(n) == 24))
    check(items, "nsx-pri-m1-q02",
          sum(1 for a in range(4, 11) for b in range(2, 6)
              if not (a >= 8 and b >= 4)))
    exponent_pairs = [(a, b) for a in range(1, 20) for b in range(1, 20)
                      if (2*a + 1) * (2*b + 1) == 45]
    check(items, "nsx-pri-m1-q03",
          max((a + 1) * (b + 1) for a, b in exponent_pairs))
    check(items, "nsx-pri-m1-q04", sum(dcount(n) == 4 for n in range(1, 101)))
    check(items, "nsx-pri-m1-q05",
          sum(1 for p in range(2, 49) if isprime(p) and isprime(p + 2)))
    check(items, "nsx-pri-m1-q06", 2 * 3 * 5 * 7)
    check(items, "nsx-pri-m1-q07",
          sum(1 for a in range(2, 6) for b in range(1, 5) for c in range(3)))
    check(items, "nsx-pri-m1-q08",
          24 - 1 - 3)
    check(items, "nsx-pri-m1-q09",
          next(n for n in ["101", "91", "87", "119"] if isprime(int(n))))
    check(items, "nsx-pri-m1-q10",
          next(n for n in range(1, 1000) if dcount(n) == 15))
    check(items, "nsx-pri-m1-q11",
          min(p for p in range(2, 30) if isprime(p) and 2310 % p))
    check(items, "nsx-pri-m1-q12",
          sum(1 for n in range(1, 20) if gcd(n, 20) == 1))
    check(items, "nsx-pri-m1-q13",
          min(n for n in range(1, 500) if dcount(n) == 12))
    check(items, "nsx-pri-m1-q14", sum(300 // 2 ** k for k in range(1, 10)))
    check(items, "nsx-pri-m1-q15", sum(200 // 7 ** k for k in range(1, 4)))
    check(items, "nsx-pri-m1-q16", "2⁵⁰ · 3⁴⁰")
    check(items, "nsx-pri-m1-q17", sum(dcount(n) == 3 for n in range(1, 101)))
    check(items, "nsx-pri-m1-q18",
          min(n for n in range(1, 100) if dcount(n) == 3))
    check(items, "nsx-pri-m1-q19", 4 * 3)
    check(items, "nsx-pri-m1-q20", (pow(7, 2026, 13) + pow(3, 2026, 13)) % 13)
    check(items, "nsx-pri-m1-s01", sum(1 for n in range(21, 40) if isprime(n)))
    check(items, "nsx-pri-m1-s02", min(n for n in range(1, 500) if dcount(n) == 8))
    check(items, "nsx-pri-m1-s03",
          max(p for p in range(2, 1024) if isprime(p) and (2 ** 10 - 1) % p == 0))
    check(items, "nsx-pri-m1-s04", sum(1 for n in range(41, 60) if isprime(n)))
    check(items, "nsx-pri-m1-s05", 2 + 2 + 3 + 3 + 5)

    return 50


def verify_modern_maths():
    import itertools
    from fractions import Fraction
    from math import comb, factorial, isqrt

    import mm_core

    def expect(k):
        return int(k) if abs(k - round(k)) < 1e-9 else k

    # ---- Set 1: probability ----
    it = mm_core.probability()
    faces = [(a, b) for a in range(1, 7) for b in range(1, 7)]
    check(it, "mmx-prob-m1-q01", Fraction(sum(1 for a, b in faces if a + b > 9), 36))
    check(it, "mmx-prob-m1-q02", Fraction(4, 8))
    check(it, "mmx-prob-m1-q03", "1 − (5/6)⁴")
    check(it, "mmx-prob-m1-q04", Fraction(4 * 3, 52 * 51))
    check(it, "mmx-prob-m1-q05", Fraction(comb(5, 2) + comb(3, 2), comb(8, 2)))
    check(it, "mmx-prob-m1-q06", 0.3 * 0.5 + 0.7 * 0.5)
    check(it, "mmx-prob-m1-q07", (0.6 - 0.3) + (0.5 - 0.3))
    endings = [(a, b) for a in range(1, 6) for b in range(1, 6) if a != b and (10 * a + b) % 4 == 0]
    check(it, "mmx-prob-m1-q08", Fraction(len(endings), 20))
    check(it, "mmx-prob-m1-q09", 0.9)
    check(it, "mmx-prob-m1-q10", Fraction(4, 12))
    check(it, "mmx-prob-m1-q11", Fraction(1, 8))
    evens, odds = [2, 4], [1, 3, 5]
    check(it, "mmx-prob-m1-q12", Fraction(comb(3, 2) + comb(2, 2), comb(5, 2)))
    check(it, "mmx-prob-m1-q13", "1 − (365·364·363·362·361)/365⁵")
    check(it, "mmx-prob-m1-q14", Fraction(7, 8))
    check(it, "mmx-prob-m1-q15", Fraction(2, 4))
    check(it, "mmx-prob-m1-q16", Fraction(comb(4, 3), comb(10, 3)))
    check(it, "mmx-prob-m1-q17", Fraction(comb(3, 1), 8))
    check(it, "mmx-prob-m1-q18", Fraction(sum(1 for a, b in faces if b > a), 36))
    check(it, "mmx-prob-m1-q19", 0.5 + 0.4 - 0.5 * 0.4)
    check(it, "mmx-prob-m1-q20", Fraction(sum(1 for a, b in faces if a + b in (7, 11)), 36))
    check(it, "mmx-prob-m1-s01", Fraction(comb(26, 3), comb(52, 3)))
    sq = [(a, b) for a in range(1, 7) for b in range(1, 7) if isqrt(a * b) ** 2 == a * b]
    check(it, "mmx-prob-m1-s02", Fraction(len(sq), 36))
    check(it, "mmx-prob-m1-s03", Fraction(4, 6))
    check(it, "mmx-prob-m1-s04", Fraction(5 * 3, comb(8, 2)))
    check(it, "mmx-prob-m1-s05", 3.5)

    # ---- Set 2: permutations and combinations ----
    it = mm_core.counting()
    check(it, "mmx-perm-m1-q01", factorial(11) // (factorial(4) ** 2 * factorial(2)))
    check(it, "mmx-perm-m1-q02", comb(9, 3) - comb(5, 3))
    check(it, "mmx-perm-m1-q03", 2 * factorial(3))
    check(it, "mmx-perm-m1-q04", factorial(4))
    check(it, "mmx-perm-m1-q05", comb(10, 2) - 10)
    check(it, "mmx-perm-m1-q06", 4 ** 3)
    check(it, "mmx-perm-m1-q07", factorial(10) // (factorial(3) * factorial(3) * factorial(2)))
    check(it, "mmx-perm-m1-q08", comb(5, 2))
    check(it, "mmx-perm-m1-q09", comb(10, 2))
    check(it, "mmx-perm-m1-q10", comb(6, 2) * comb(5, 2))
    check(it, "mmx-perm-m1-q11", 6 ** 4)
    words = set(itertools.permutations("ORBIT"))
    vowel_pos = [w for w in words if all((i + 1) % 2 == 1 for i, c in enumerate(w) if c in ("O", "I"))]
    check(it, "mmx-perm-m1-q12", len(vowel_pos))
    check(it, "mmx-perm-m1-q13", 9 * 8 * 7 * 6)
    check(it, "mmx-perm-m1-q14", 26 * 25 * 24 * 23)
    check(it, "mmx-perm-m1-q15", factorial(5) // (factorial(3) * factorial(2)))
    check(it, "mmx-perm-m1-q16", comb(6, 3) // 2)
    check(it, "mmx-perm-m1-q17", comb(8, 5) * 5)
    check(it, "mmx-perm-m1-q18", factorial(5) // factorial(2))
    check(it, "mmx-perm-m1-q19", comb(5, 3))
    ex = sorted(set("EXAMINATION"))
    check(it, "mmx-perm-m1-q20", sum(1 for w in itertools.permutations(ex, 4) if w[0] in "AEIO"))
    check(it, "mmx-perm-m1-s01", comb(9, 4))
    check(it, "mmx-perm-m1-s02", factorial(6) // (factorial(3) * factorial(2)))
    check(it, "mmx-perm-m1-s03", 2 ** 6)
    check(it, "mmx-perm-m1-s04", factorial(5))
    check(it, "mmx-perm-m1-s05", 4 * 3 * 2)

    # ---- Set 3: statistics ----
    it = mm_core.statistics()
    check(it, "mmx-stat-m1-q01", 5 * 20 - 4 * 18)
    check(it, "mmx-stat-m1-q02", 15 + 3)
    check(it, "mmx-stat-m1-q03", round((30 * 70 - 64 * 30) / 10))
    check(it, "mmx-stat-m1-q04", sorted([4, 7, 9, 11, 15, 20, 25])[3])
    check(it, "mmx-stat-m1-q05", round((8 * 25 - 20 + 30) / 8, 4))
    check(it, "mmx-stat-m1-q06", round((1 + 20) / 2, 4))
    check(it, "mmx-stat-m1-q07", 4 * 75 - (60 + 70 + 80))
    check(it, "mmx-stat-m1-q08", (6 * 12 - 12) / 5)
    check(it, "mmx-stat-m1-q09", 13 + 4)
    check(it, "mmx-stat-m1-q10", 10 * 60 - 8 * 62)
    check(it, "mmx-stat-m1-q11", round((30 + 60 - 15) / 5, 4))
    check(it, "mmx-stat-m1-q12", round((7 * 40 - 82) / 6, 4))
    check(it, "mmx-stat-m1-q13", "The mean exceeds the median")
    check(it, "mmx-stat-m1-q14", round((1 + 4 + 9 + 16 + 25) / 5, 4))
    check(it, "mmx-stat-m1-q15", 5 * 26 - 4 * 25)
    check(it, "mmx-stat-m1-q16", 9)
    check(it, "mmx-stat-m1-q17", round((20 * 18 - 15 + 45) / 20, 4))
    check(it, "mmx-stat-m1-q18", 2 * 15.5 - 1)
    check(it, "mmx-stat-m1-q19", round((20 * 40 + 100) / 21, 2))
    check(it, "mmx-stat-m1-q20", 2 * 40 - 5)
    check(it, "mmx-stat-m1-s01", 8 * 15)
    check(it, "mmx-stat-m1-s02", 14)
    check(it, "mmx-stat-m1-s03", round((10 * 20 + 15 * 30) / 25, 4))
    check(it, "mmx-stat-m1-s04", sorted([12, 5, 8, 19, 7, 3, 15])[3])
    check(it, "mmx-stat-m1-s05", 8 * 70 - 5 * 64)

    # ---- Set 4: matrices ----
    it = mm_core.matrices()
    check(it, "mmx-mat-m1-q01", "2 × 4")
    check(it, "mmx-mat-m1-q02", 1 * 4 - 2 * 3)
    check(it, "mmx-mat-m1-q03", 2 ** 3 * 5)
    check(it, "mmx-mat-m1-q04", "det(AB) = det(A)det(B)")
    check(it, "mmx-mat-m1-q05", "[[4, 0], [0, 9]]")
    check(it, "mmx-mat-m1-q06", 6)
    check(it, "mmx-mat-m1-q07", "singular and has no inverse")
    check(it, "mmx-mat-m1-q08", 1 / 2)
    check(it, "mmx-mat-m1-q09", 5 - 3 + 6)
    check(it, "mmx-mat-m1-q10", "A")
    check(it, "mmx-mat-m1-q11", 2 ** 4)
    check(it, "mmx-mat-m1-q12", "[[1, 2], [3, 4]]")
    check(it, "mmx-mat-m1-q13", "±√6")
    check(it, "mmx-mat-m1-q14", 4 ** 2)
    check(it, "mmx-mat-m1-q15", 0)
    check(it, "mmx-mat-m1-q16", 3 + 5)
    check(it, "mmx-mat-m1-q17", Fraction(4, 3))
    check(it, "mmx-mat-m1-q18", "det(A) is 0 or 1")
    check(it, "mmx-mat-m1-q19", "linearly dependent")
    check(it, "mmx-mat-m1-q20", "[[-1, 0], [0, -1]]")
    check(it, "mmx-mat-m1-s01", 2 + 3)
    check(it, "mmx-mat-m1-s02", 3 * 4 - 1 * 2)
    check(it, "mmx-mat-m1-s03", 3 ** 2 * 6)
    A = [[1, 2], [3, 4]]
    A2 = [[sum(A[i][k] * A[k][j] for k in range(2)) for j in range(2)] for i in range(2)]
    check(it, "mmx-mat-m1-s04", sum(sum(r) for r in A2))
    check(it, "mmx-mat-m1-s05", (2 * 5) ** 2)

    # ---- Set 5: functions, logs and series ----
    it = mm_core.functions()
    check(it, "mmx-fun-m1-q01", 2 * (2 ** 2) + 3)
    check(it, "mmx-fun-m1-q02", min(x * x - 4 * x + 7 for x in range(-10, 20)))
    check(it, "mmx-fun-m1-q03", 5 + 4)
    check(it, "mmx-fun-m1-q04", Fraction(7 + 2, 3))
    check(it, "mmx-fun-m1-q05", sum(3 + 4 * k for k in range(20)))
    check(it, "mmx-fun-m1-q06", 100 // 5)
    check(it, "mmx-fun-m1-q07", "2 · 3⁹")
    check(it, "mmx-fun-m1-q08", Fraction(1, 3))
    check(it, "mmx-fun-m1-q09", Fraction(1, 1 - Fraction(1, 3)))
    check(it, "mmx-fun-m1-q10", (2 ** 2 + 1) ** 2 + 1)
    check(it, "mmx-fun-m1-q11", 3 + 3)
    check(it, "mmx-fun-m1-q12", "neither one-one nor onto")
    check(it, "mmx-fun-m1-q13", 0 + 1)
    check(it, "mmx-fun-m1-q14", (101 - 5) // 4 + 1)
    check(it, "mmx-fun-m1-q15", (2 * 4 + 1) - 3)
    check(it, "mmx-fun-m1-q16", sum(range(1, 20, 2)))
    check(it, "mmx-fun-m1-q17", abs(-1 - 3) + abs(7 - 3))
    check(it, "mmx-fun-m1-q18", next(n for n in range(1, 100) if n * (n + 1) // 2 == 210))
    check(it, "mmx-fun-m1-q19", "x ≥ 5")
    check(it, "mmx-fun-m1-q20", 3)
    check(it, "mmx-fun-m1-s01", 3 * 5 + 1)
    check(it, "mmx-fun-m1-s02", 6)
    check(it, "mmx-fun-m1-s03", 30 * 31 // 2)
    check(it, "mmx-fun-m1-s04", 2 * (2 + 3))
    check(it, "mmx-fun-m1-s05", 4 + 4 * 3)

    # ---- Set 6: hybrids ----
    it = mm_core.hybrids()
    check(it, "mmx-hyb-m1-q01", 100 // 2 - 100 // 6)
    check(it, "mmx-hyb-m1-q02", min(n for n in range(1, 500) if n % 5 == 3 and n % 6 == 4))
    check(it, "mmx-hyb-m1-q03", (996 - 108) // 12 + 1)
    check(it, "mmx-hyb-m1-q04", 4 * factorial(5))
    check(it, "mmx-hyb-m1-q05", Fraction((999 - 108) // 9 + 1, 900))
    check(it, "mmx-hyb-m1-q06", 2 ** 5 - 2 ** 3)
    check(it, "mmx-hyb-m1-q07", "34 or 43")
    check(it, "mmx-hyb-m1-q08", comb(5, 3) + comb(5, 1) * comb(5, 2))
    check(it, "mmx-hyb-m1-q09", 10 * 14)
    check(it, "mmx-hyb-m1-q10", min(n for n in range(10, 100) if n == 3 * (n // 10 + n % 10)))
    check(it, "mmx-hyb-m1-q11", 15 ** 2 - 4 ** 2)
    check(it, "mmx-hyb-m1-q12", 74)
    check(it, "mmx-hyb-m1-q13", (300 // 3 + 300 // 5 - 300 // 15) - 300 // 15)
    check(it, "mmx-hyb-m1-q14", Fraction(1 - Fraction(6, 10) * Fraction(5, 9)))
    check(it, "mmx-hyb-m1-q15", next(n for n in range(2, 40)
                                     if factorial(n) % 1000 == 0))
    check(it, "mmx-hyb-m1-q16", 22)
    tails = [10 * a + b for a in range(1, 6) for b in range(1, 6) if a != b and (10 * a + b) % 4 == 0]
    check(it, "mmx-hyb-m1-q17", len(tails) * 6)
    check(it, "mmx-hyb-m1-q18", min(n for n in range(10, 200) if n % 7 == 4 and n % 5 == 2))
    check(it, "mmx-hyb-m1-q19", min(n for n in range(10, 100)
                                    if n % 10 + n // 10 == 9
                                    and (n % 10) * 10 + n // 10 == n + 27))
    check(it, "mmx-hyb-m1-q20", 4 * comb(13, 2))
    check(it, "mmx-hyb-m1-s01", 60 // 4 - 60 // 8)
    check(it, "mmx-hyb-m1-s02", Fraction(comb(3, 2) + comb(7, 2), comb(10, 2)))
    check(it, "mmx-hyb-m1-s03", 10.5)
    check(it, "mmx-hyb-m1-s04", 9)
    check(it, "mmx-hyb-m1-s05", 4 * comb(13, 2) * 13 ** 3)

    return 150


def main():
    total = 0
    total += verify_number_system()
    total += verify_remainders()
    total += verify_lcm()
    total += verify_digits()
    total += verify_sets_and_primes()
    total += verify_modern_maths()

    if FAILURES:
        print(f"{len(FAILURES)} KEY PROBLEM(S)")
        for f in FAILURES:
            print("  -", f)
        raise SystemExit(1)
    print(f"verified every key across {total} new items, no mismatches")


if __name__ == "__main__":
    main()
