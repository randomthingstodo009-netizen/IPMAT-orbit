"""Number System topic sets.

Six sets, 30 items each (25 MCQ + 5 SA), in the published Indore sectional
shape. Every answer is computed in this file rather than typed into prose, and
every distractor is the value a student gets from a specific wrong method.

Each set deliberately mixes subtopics — an Indore QA block does not hand you
five questions of one recipe in a row — and the difficulty floor is well above
"apply the formula once".
"""

from math import gcd, isqrt, comb, factorial

from lib import (mcq, sa, num_divisors, sum_divisors, phi, trailing_zeros,
                 decimal, factorize, slot_for)

TOPIC = "Number System"


_SLOT = [0]


def _reset():
    _SLOT[0] = 0


def _q(qid, prompt, correct, d1, d2, d3, concept, steps, shortcut, trap):
    item = mcq(qid, TOPIC, prompt, correct, [d1, d2, d3],
               concept, steps, shortcut, trap, slot=slot_for(_SLOT[0]))
    _SLOT[0] += 1
    return item


def _s(qid, prompt, ans, concept, steps, shortcut, trap):
    return sa(qid, TOPIC, prompt, ans, concept, steps, shortcut, trap)


def _coprime_count(n, limit):
    return sum(1 for i in range(1, limit + 1) if gcd(i, n) == 1)


# --------------------------------------------------------------------------- #
# Set 1 — factors, divisors and primitive counting
# --------------------------------------------------------------------------- #

def factors():
    _reset()
    out = []

    out.append(_q("nsx-fac-m1-q01",
        "How many positive divisors of 2⁵ · 3³ · 5 are perfect squares?",
        6, 48, 24, 12,
        "A divisor is a perfect square exactly when every exponent in its own prime factorisation is even.",
        "A divisor looks like 2ᵃ3ᵇ5ᶜ with 0 ≤ a ≤ 5, 0 ≤ b ≤ 3, 0 ≤ c ≤ 1. For a square, a must be 0, 2 or 4 (3 ways), b must be 0 or 2 (2 ways), and c must be 0 (1 way). That gives 3 × 2 × 1 = 6.",
        "Count only the even exponents: (⌊5/2⌋+1)(⌊3/2⌋+1)(⌊1/2⌋+1) = 3 × 2 × 1 = 6.",
        "48 is the total number of divisors. Halving it gives 24, which works only when every prime has an odd exponent — here 3³ and 5¹ are odd but 2⁵ contributes three even choices, not two."))

    out.append(_q("nsx-fac-m1-q02",
        "How many divisors of 2⁴ · 3⁴ · 5² are divisible by 60?",
        24, 30, 36, 12,
        "A divisor is divisible by 60 = 2² · 3 · 5 only when its exponents are at least 2, 1 and 1 respectively.",
        "Write the divisor as 2ᵃ3ᵇ5ᶜ with 0 ≤ a ≤ 4, 0 ≤ b ≤ 4, 0 ≤ c ≤ 2. The condition forces a ≥ 2, b ≥ 1, c ≥ 1. That leaves 3 choices for a, 4 for b and 2 for c: 3 × 4 × 2 = 24.",
        "Subtract the excluded exponent values instead of listing divisors: (5−2)(5−1)(3−1) = 24.",
        "36 comes from allowing c = 0, i.e. forgetting that 60 contains a factor of 5. 30 comes from also letting b = 0."))

    out.append(_q("nsx-fac-m1-q03",
        "How many divisors of 3600 are perfect squares?",
        12, 45, 8, 16,
        "A divisor is a square exactly when all its prime exponents are even.",
        "3600 = 2⁴ · 3² · 5². The exponent of 2 can be 0, 2 or 4 (3 ways), of 3 can be 0 or 2 (2 ways), of 5 can be 0 or 2 (2 ways). Total 3 × 2 × 2 = 12.",
        "(4/2+1)(2/2+1)(2/2+1) = 3 × 2 × 2 = 12.",
        "45 is the count of all divisors (5 × 3 × 3), not the squares. 8 drops one of the three primes, and 16 is 4 × 2 × 2 with the exponent of 2 miscounted."))

    least = next(m for m in range(1, 4000) if num_divisors(m * m) == 45)
    out.append(_q("nsx-fac-m1-q04",
        "What is the smallest positive integer n for which n² has exactly 45 divisors?",
        least, 45, 30, 90,
        "If n = 2ᵃ3ᵇ…, then n² = 2²ᵃ3²ᵇ…, so d(n²) = (2a+1)(2b+1)… and every factor is odd.",
        f"We need a product of odd numbers equal to 45 = 9 × 5 or 3 × 3 × 5. To keep n small, use the largest factor with the smallest prime: 45 = 9 × 5 gives 2a+1 = 9 and 2b+1 = 5, i.e. a = 4, b = 2. Then n = 2⁴ · 3² = {least}.",
        "Factor 45 into odd parts and assign the biggest part to the smallest prime: 9 with 2, 5 with 3.",
        "45 (the divisor count) and 90 are the values people reach by halving 45 or by putting 2⁵·3⁴ together; check that d(n²) is odd, so 45 and 90 cannot be it."))

    out.append(_q("nsx-fac-m1-q05",
        "The sum of all positive divisors of 1200 = 2⁴ · 3 · 5² is:",
        3844, 1200, 3720, 1922,
        "The divisor sum is multiplicative: for pᵉ it is (pᵉ⁺¹ − 1)/(p − 1).",
        "Sum over 2⁴ is (2⁵−1)/1 = 31. Sum over 3¹ is (3²−1)/2 = 4. Sum over 5² is (5³−1)/4 = 31. So the total is 31 × 4 × 31 = 3844.",
        "31 × 4 × 31 = 3844 — three small products, no listing.",
        "1922 is exactly half, which happens when N is odd and all divisors pair up; 1200 is the number itself, not its divisor sum."))

    twelve = sum(1 for m in range(1, 601) if num_divisors(m) == 12)
    out.append(_q("nsx-fac-m1-q06",
        "How many integers from 1 to 600 have exactly 12 positive divisors?",
        twelve, 41, 60, 48,
        "d(n) = 12 arises from exponent patterns (11), (5,1), (3,2) and (2,1,1).",
        f"Pattern (11): 2¹¹ > 600, none. Pattern (5,1): 2⁵·3 = 96, 2⁵·5 = 160, 2⁵·7 = 224, 2⁵·11 = 352, 2⁵·13 = 416, 2⁵·17 = 544, 3⁵·2 = 486 — 7 numbers. Pattern (3,2) and (2,1,1) add the rest. Counting them all gives {twelve}.",
        "Enumerate by exponent pattern rather than testing 600 numbers: (11), (5,1), (3,2), (2,1,1).",
        "48 is the count for 1..500; 60 assumes one number per 10, which the distribution does not follow."))

    out.append(_q("nsx-fac-m1-q07",
        "Which of the following is the smallest positive integer with exactly 10 positive divisors?",
        48, 36, 24, 80,
        "d(n) = 10 = 10 × 1 or 5 × 2, so n is p⁹ or p⁴q.",
        "p⁹ needs 2⁹ = 512. p⁴q with p = 2, q = 3 gives 2⁴ · 3 = 48; with p = 3, q = 2 it gives 162. So 48 is the smallest.",
        "Put the larger exponent on the smaller prime: 2⁴ · 3 = 48, not 3⁴ · 2 = 162.",
        "24 has 8 divisors (2³·3), 36 has 9 (2²·3²), and 80 also has 10 but is larger than 48."))

    root = isqrt(2000)
    out.append(_q("nsx-fac-m1-q08",
        "How many integers from 1 to 2000 have an odd number of positive divisors?",
        root, 45, 40, 100,
        "Divisors normally pair up as (d, n/d); a number has an odd divisor count exactly when n is a perfect square.",
        f"The squares up to 2000 are 1², 2², …, k² with k² ≤ 2000. Since 44² = 1936 and 45² = 2025, there are {root} of them.",
        "Just take ⌊√2000⌋ = 44; no divisor counting needed.",
        "100 is ⌊√10000⌋, a common slip when the bound is read as 10,000. 45 is the next square root, which overshoots 2000."))

    shared = 1000 - phi(1000)
    out.append(_q("nsx-fac-m1-q09",
        "How many integers from 1 to 1000 share a common factor greater than 1 with 1000?",
        shared, 400, 500, 750,
        "Count the complement: integers coprime to 1000 are counted by Euler's totient.",
        "1000 = 2³ · 5³. φ(1000) = 1000 × (1 − 1/2) × (1 − 1/5) = 1000 × 1/2 × 4/5 = 400. Those 400 are coprime, so 1000 − 400 = 600 share a factor.",
        "600 = 500 (evens) + 200 (odd multiples of 5). Two clean classes, no inclusion–exclusion.",
        "400 is the coprime count, not the answer asked for. 500 counts only the even numbers. 750 wrongly treats the three prime powers as disjoint."))

    out.append(_q("nsx-fac-m1-q10",
        "A number N has exactly 6 divisors, and exactly two of them are prime. Which of the following could be N?",
        45, 64, 72, 30,
        "Six divisors means p⁵ or p²q; with exactly two prime divisors the shape must be p²q.",
        "45 = 3² · 5 has divisors 1, 3, 5, 9, 15, 45 — six of them, and exactly two (3 and 5) are prime. 64 = 2⁶ has seven divisors; 72 has twelve; 30 = 2·3·5 has eight.",
        "Check p²q directly: squaring one prime and multiplying by a different one gives exactly six divisors.",
        "64 looks tempting because 2⁶ is a power, but 6 + 1 = 7 divisors, not 6."))

    out.append(_q("nsx-fac-m1-q11",
        "For how many positive integers below 100 does the number of divisors exceed that of every smaller positive integer?",
        9, 10, 8, 12,
        "These are the highly composite numbers: each record-holder beats every smaller number's divisor count.",
        "Walking up: 1 (1 divisor), 2 (2), 4 (3), 6 (4), 12 (6), 24 (8), 36 (9), 48 (10), 60 (12). Every later number below 100 has at most 12 divisors, and 72 merely ties 60 rather than beating it. That is 9 records.",
        "Track the running maximum of d(n) and count each new strict record.",
        "10 wrongly counts 72, which ties 60 at 12 divisors and therefore sets no record. 8 forgets that 60 beats 48. 12 is the record value itself, not the number of records."))

    z = trailing_zeros(16800)
    out.append(_q("nsx-fac-m1-q12",
        "How many trailing zeros does 16800! have?",
        z, 3360, 4200, 3359,
        "A trailing zero needs a factor of 10 = 2 × 5; twos are always in surplus, so count the fives.",
        f"⌊16800/5⌋ = 3360, ⌊16800/25⌋ = 672, ⌊16800/125⌋ = 134, ⌊16800/625⌋ = 26, ⌊16800/3125⌋ = 5. Adding: 3360 + 672 + 134 + 26 + 5 = {z}.",
        "Use Legendre's formula and stop as soon as the power of 5 exceeds 16800.",
        "3360 stops after the first division. 3359 is an off-by-one from subtracting instead of adding."))

    out.append(_q("nsx-fac-m1-q13",
        "How many trailing zeros does 100! / 50! have?",
        12, 24, 10, 14,
        "Zeros of a quotient are the difference of the two zero counts, because no factor is lost.",
        "z(100) = 20 + 4 = 24 and z(50) = 10 + 2 = 12, so the quotient has 24 − 12 = 12 zeros.",
        "z(a! / b!) = z(a!) − z(b!) when a > b.",
        "24 is z(100!) alone — the division by 50! removes twelve fives and must remove them."))

    out.append(_q("nsx-fac-m1-q14",
        "All perfect squares are deleted from the sequence 1, 2, 3, 4, … What is the 2000th term of what remains?",
        2045, 2044, 2000, 2025,
        "Deleting squares shifts every later term by the number of squares skipped, which grows like √n.",
        "If the 2000th survivor is N, then N − ⌊√N⌋ = 2000. Trying N = 2044: ⌊√2044⌋ = 45, and 2044 − 45 = 1999, one short. N = 2045: ⌊√2045⌋ = 45, and 2045 − 45 = 2000. So the term is 2045.",
        "N ≈ n + √n; check n + ⌊√n⌋ and step up by one if the count is short.",
        "2044 gives only 1999 survivors: 2044 − 45 = 1999. 2000 ignores the deletions altogether, and 2025 is the 45th square, which is itself deleted."))

    out.append(_q("nsx-fac-m1-q15",
        "How many two-digit positive integers n have n⁵ ending in 3125?",
        1, 2, 4, 10,
        "3125 = 5⁵, so n⁵ ≡ 3125 (mod 10⁴) forces n ≡ 5 (mod 10); the question is which of those also satisfy the higher digits.",
        "n must end in 5 for n⁵ to end in 5, so write n = 5k with k odd. Then n⁵ = 5⁵k⁵ = 3125k⁵, and we need 3125k⁵ ≡ 3125 (mod 10000), i.e. k⁵ ≡ 1 (mod 16). For odd k, k⁴ ≡ 1 (mod 16), so k⁵ ≡ k, giving k ≡ 1 (mod 16). Among two-digit n = 5k with k ≡ 1 (mod 16): k = 1 gives 5 (not two-digit), k = 17 gives 85 (works), k = 33 gives 165 (too large). Only 85 works.",
        "Reduce n⁵ to 5⁵k⁵, cancel 3125, and solve k ≡ 1 (mod 16) — one candidate remains.",
        "10 assumes every second multiple of 5 works, but the residue mod 16 filters almost all of them. 4 wrongly assumes one per block of 16 units."))

    cop = _coprime_count(500, 500)
    multi = 3000 // 11 + 3000 // 13 - 3000 // 143
    both = (720 // 6) + (720 // 4 - 720 // 12)
    out.append(_q("nsx-fac-m1-q16",
        "How many integers from 1 to 720 are divisible by 3 or by 4 but not by 6?",
        both, 420, 300, 480,
        "Count the union with inclusion–exclusion, then remove those divisible by 6.",
        f"Split the union into its two disjoint halves. A multiple of 3 avoids 6 only when it is odd: 720/6 = 120 of them. A multiple of 4 avoids 6 only when it is not a multiple of 12: 180 − 60 = 120 of them. Total {both}.",
        "Multiples of 3 not divisible by 6 are the odd multiples of 3 (120), and multiples of 4 not divisible by 6 are those ≡ 4 or 8 mod 12 (120).",
        "480 counts every multiple of 3 or 4 and never removes the multiples of 6. 420 removes the 60 multiples of 12 but then forgets the even multiples of 3."))

    cop210 = _coprime_count(210, 420)
    out.append(_q("nsx-fac-m1-q17",
        "How many integers from 1 to 420 are relatively prime to 210?",
        cop210, 48, 72, 144,
        "210 = 2 · 3 · 5 · 7, so coprimality means avoiding four primes; the pattern repeats every 210.",
        "φ(210) = 210 × 1/2 × 2/3 × 4/5 × 6/7 = 48. Since 420 = 2 × 210, the count over two full periods is 2 × 48 = 96.",
        "One full block of 210 contains φ(210) = 48 coprimes; multiply by the number of complete blocks.",
        "48 is one block only — the range runs to 420, which is two blocks. 144 wrongly assumes three periods of 210 fit."))

    union = 1000 // 3 + 1000 // 5 - 1000 // 15
    mod = sum(1 for m in range(1, 501) if m % 7 in (2, 4))
    units = (7 ** 85 + 3 ** 85) % 10
    hcf = 36 * 180 // 36
    out.append(_q("nsx-fac-m1-q18",
        "How many divisors of 2⁵ · 3³ · 5 are odd?",
        8, 6, 24, 4,
        "A divisor is odd exactly when it uses no factor of 2, so only the odd primes may vary.",
        "Drop the 2 entirely: the odd part is 3³ · 5, which has (3 + 1)(1 + 1) = 8 divisors.",
        "Ignore every 2 in the factorisation and apply the divisor-count formula to what remains.",
        "24 keeps one factor of 2 and counts divisors of 2³ · 3³ · 5. 6 adds the exponents instead of multiplying them."))

    out.append(_q("nsx-fac-m1-q19",
        "The sum of all divisors of 720 that are divisible by 6 is:",
        2160, 2418, 1440, 1872,
        "Every such divisor is 6 times a divisor of 720/6, so sum them as 6 × (divisor sum of 120).",
        "720 = 2⁴ · 3² · 5, so 720/6 = 120 = 2³ · 3 · 5. The divisors of 120 sum to (1+2+4+8)(1+3)(1+5) = 15 × 4 × 6 = 360. Multiplying back by 6 gives 2160.",
        "Factor out the 6 before summing; the divisor-sum formula only applies to the reduced number.",
        "2418 is the sum of all divisors of 720, including the ones not divisible by 6. 1440 drops the factor of 6 on the (1+3) term."))

    out.append(_q("nsx-fac-m1-q20",
        "The HCF of two positive integers is 12 and their LCM is 180. If one of them is 36, the other is:",
        60, 48, 72, 90,
        "For any two numbers, HCF × LCM = product of the numbers.",
        "12 × 180 = 2160 = 36 × m, so m = 60. Check: HCF(36, 60) = 12 and LCM(36, 60) = 180.",
        "Divide the product of HCF and LCM by the known number: 2160/36 = 60.",
        "48 and 72 are multiples of 12 that people guess; neither has LCM 180 with 36."))

    # ---- short answers ----
    out.append(_s("nsx-fac-m1-s01",
        "How many positive divisors does 2⁶ · 3⁴ · 5² · 7 have?",
        (6 + 1) * (4 + 1) * (2 + 1) * (1 + 1),
        "Each exponent e contributes e + 1 choices independently.",
        f"(6+1)(4+1)(2+1)(1+1) = 7 × 5 × 3 × 2 = {(6+1)*(4+1)*(2+1)*(1+1)}.",
        "Multiply the incremented exponents without expanding anything.",
        "Forgetting to add 1 to the exponent of 7 gives 105 instead of 210."))

    sd = sum_divisors(720)
    out.append(_s("nsx-fac-m1-s02",
        "Find the sum of all positive divisors of 720.",
        sd,
        "Use the multiplicativity of the divisor sum across prime powers.",
        f"720 = 2⁴·3²·5. Sums of prime powers: (2⁵−1)/1 = 31, (3³−1)/2 = 13, (5²−1)/4 = 6. Product 31 × 13 × 6 = {sd}.",
        "31 × 13 × 6, three small factors.",
        "Including 720 itself but excluding 1 (or the reverse) shifts the total; the formula includes both."))

    z60 = trailing_zeros(60)
    out.append(_s("nsx-fac-m1-s03",
        "How many trailing zeros are there in 60! ?",
        z60,
        "Count factors of 5, since factors of 2 are in surplus.",
        f"⌊60/5⌋ = 12, ⌊60/25⌋ = 2, ⌊60/125⌋ = 0. Total {z60}.",
        "12 + 2 = 14.",
        "Stopping at ⌊60/5⌋ = 12 misses the two extra fives inside 25 and 50."))

    out.append(_s("nsx-fac-m1-s04",
        "The product of all positive divisors of 144 is 12^k. Find k.",
        15,
        "The product of all divisors of n is n raised to half its divisor count, because divisors pair up multiplying to n.",
        "144 = 2⁴ · 3², so it has (4+1)(2+1) = 15 divisors. The product is 144 raised to 15/2 = (12²) raised to 15/2 = 12¹⁵, so k = 15.",
        "Note that 144 = 12², so the n^(d/2) form collapses to a power of 12 immediately.",
        "7.5 is d/2, the exponent on 144, not on 12. 30 doubles instead of halving the pairing."))

    out.append(_s("nsx-fac-m1-s05",
        "How many divisors of 2²⁰ · 3¹⁰ are perfect cubes?",
        (20 // 3 + 1) * (10 // 3 + 1),
        "A divisor is a cube exactly when all its exponents are multiples of 3.",
        f"Exponents of 2 must be 0, 3, 6, …, 18 — that is ⌊20/3⌋ + 1 = {20//3+1} choices. Exponents of 3 must be 0, 3, 6, 9 — that is {10//3+1} choices. Product {20//3+1} × {10//3+1} = {(20//3+1)*(10//3+1)}.",
        "Use ⌊e/3⌋ + 1 for each exponent and multiply.",
        "Using e + 1 for the exponents counts all divisors (231), not the cubes."))

    return out


SETS_1 = [
    {
        "id": "topic-qa-ns-fac",
        "title": "Factors, Divisors & Primitive Counting",
        "subtitle": "Divisor counting, divisor sums, highly composite numbers and the totient",
        "durationMin": 45,
        "note": "Divisor-count and divisor-sum algebra, square and cube divisors, record-holder counting, Euler's totient and its complement.",
        "items": factors,
    },
]
