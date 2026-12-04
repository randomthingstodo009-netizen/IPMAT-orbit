"""Number System sets 3 and 4: LCM/HCF chains, and digit counting in bases."""

from math import gcd, lcm, isqrt

from lib import mcq, sa, slot_for

TOPIC = "Number System"


def _mk():
    state = {"n": 0}

    def q(qid, prompt, correct, d1, d2, d3, concept, steps, shortcut, trap):
        item = mcq(qid, TOPIC, prompt, correct, [d1, d2, d3],
                   concept, steps, shortcut, trap, slot=slot_for(state["n"]))
        state["n"] += 1
        return item

    def s(qid, prompt, ans, concept, steps, shortcut, trap):
        return sa(qid, TOPIC, prompt, ans, concept, steps, shortcut, trap)

    return q, s


# --------------------------------------------------------------------------- #
# Set 3 — LCM, HCF and the Euclidean algorithm
# --------------------------------------------------------------------------- #

def lcmhcf():
    q, s = _mk()
    out = []

    out.append(q("nsx-lcm-m1-q01",
        "Find the HCF of 2⁵ · 3² and 2³ · 3⁴ · 5.",
        72, 1080, 216, 12,
        "The HCF takes the smaller exponent of each prime that appears in every number.",
        "Common primes are 2 and 3. HCF = 2 raised to the smaller exponent · 3 raised to the smaller exponent = 2³ · 3² = 72. The 5 is absent from the first number, so it cannot appear.",
        "Take the minimum exponent prime by prime, and drop primes that are not in both.",
        "1080 is the LCM (2⁵·3⁴·5). 216 comes from taking 2³·3³. 12 ignores the 3² in the HCF."))

    out.append(q("nsx-lcm-m1-q02",
        "Find the LCM of 12, 18 and 30.",
        180, 2160, 360, 90,
        "The LCM takes the largest exponent of every prime appearing anywhere.",
        "12 = 2²·3, 18 = 2·3², 30 = 2·3·5. LCM = 2² · 3² · 5 = 4 × 9 × 5 = 180.",
        "Multiply the highest power of each prime: 4 × 9 × 5.",
        "2160 is the product of the three numbers. 90 is the LCM of 18 and 30 but misses the 2² from 12."))

    out.append(q("nsx-lcm-m1-q03",
        "How many integers from 1 to 1000 are divisible by both 6 and 8?",
        41, 40, 83, 125,
        "Divisible by both means divisible by their LCM, and lcm(6, 8) = 24.",
        "⌊1000/24⌋ = 41, since 24 × 41 = 984 and 24 × 42 = 1008.",
        "Replace 'both 6 and 8' by '24' and then just divide into the range.",
        "83 adds the two counts without removing the overlap. 125 divides by 8 alone."))

    out.append(q("nsx-lcm-m1-q04",
        "Find the HCF of 1071 and 462 using the Euclidean algorithm.",
        21, 7, 42, 63,
        "Repeatedly replace the pair (a, b) with (b, a mod b) until the remainder is 0.",
        "1071 = 2 × 462 + 147; 462 = 3 × 147 + 21; 147 = 7 × 21 + 0. The last non-zero remainder is 21.",
        "Three division steps are enough; never factorise large numbers by trial division.",
        "63 is the HCF of 1071 and 819, a different pair. 42 and 7 are common divisors but not the highest."))

    out.append(q("nsx-lcm-m1-q05",
        "The HCF of two numbers is 12 and their LCM is 180. One number is 36. Find the other.",
        60, 48, 72, 90,
        "For two numbers, HCF × LCM equals the product of the numbers.",
        "12 × 180 = 2160, and 2160 ÷ 36 = 60. Check: HCF(36, 60) = 12 and LCM(36, 60) = 180.",
        "Divide the product of HCF and LCM by the known number.",
        "48 and 72 are multiples of 12 that students guess; neither pairs correctly with 36."))

    out.append(q("nsx-lcm-m1-q06",
        "Three bells ring at intervals of 6, 8 and 10 minutes. If they ring together at 6:00 a.m., when do they next ring together?",
        "8:00 a.m.", "7:00 a.m.", "9:00 a.m.", "8:30 a.m.",
        "The next simultaneous ring is one LCM of the intervals later.",
        "lcm(6, 8) = 24 and lcm(24, 10) = 120 minutes, i.e. two hours after 6:00 a.m.",
        "Build the LCM pairwise: 24, then 120.",
        "Adding the intervals gives 24 minutes, which is lcm(6, 8) and ignores the 10."))

    out.append(q("nsx-lcm-m1-q07",
        "Find the smallest positive integer that leaves remainder 2 when divided by 3, remainder 3 when divided by 4, and remainder 4 when divided by 5.",
        59, 29, 119, 14,
        "All three remainders are one less than the divisor, so the number is one less than a common multiple.",
        "n + 1 is divisible by 3, 4 and 5 simultaneously, whose LCM is 60. So n = 59.",
        "Spot the pattern r = d − 1 and read the answer as lcm(3, 4, 5) − 1.",
        "29 satisfies the mod-3 and mod-5 conditions but 29 mod 4 = 1. 14 fails mod 4 and mod 5."))

    out.append(q("nsx-lcm-m1-q08",
        "Two positive integers have HCF 15 and add up to 180. How many such unordered pairs exist?",
        2, 4, 3, 6,
        "Write both numbers as 15a and 15b with gcd(a, b) = 1 and a + b = 12.",
        "a + b = 12 with gcd(a, b) = 1 gives (1, 11) and (5, 7). Pairs (2, 10), (3, 9) and (4, 8) share a factor. So the numbers are (15, 165) and (75, 105): 2 unordered pairs.",
        "Count coprime pairs summing to 12; discard any pair with a common factor.",
        "4 counts ordered pairs, i.e. (15, 165) and (165, 15) separately, and also admits (45, 135) whose HCF is 45."))

    out.append(q("nsx-lcm-m1-q09",
        "Find the HCF of 3¹⁰⁰ − 1 and 3⁹⁶ − 1.",
        80, 8, 242, 1,
        "For a > b, gcd(x^a − 1, x^b − 1) = x raised to gcd(a, b), minus 1.",
        "gcd(100, 96) = 4, so the answer is 3⁴ − 1 = 81 − 1 = 80.",
        "Reduce the exponents by their gcd and evaluate one small power.",
        "1 assumes the two numbers are coprime; 8 is 3² − 1, using gcd 2 instead of 4."))

    out.append(q("nsx-lcm-m1-q10",
        "Two numbers have product 3600 and HCF 6. What is their LCM?",
        600, 21600, 6, 300,
        "HCF × LCM = product of the numbers, always.",
        "6 × LCM = 3600, so LCM = 600.",
        "Divide the product by the HCF.",
        "21600 multiplies instead of dividing. 300 halves the correct value."))

    out.append(q("nsx-lcm-m1-q11",
        "What is the smallest positive integer that leaves remainder 5 when divided by either 6 or 8?",
        5, 24, 29, 53,
        "A number leaving the same remainder r for both divisors is r plus a multiple of their LCM.",
        "The smallest such positive integer is 5 itself: 5 = 0 × 6 + 5 and 5 = 0 × 8 + 5.",
        "Check whether the remainder itself qualifies before adding LCM steps.",
        "29 is the second such number. 24 is the LCM and leaves remainder 0."))

    out.append(q("nsx-lcm-m1-q12",
        "How many ordered pairs of positive integers (a, b) satisfy a · b = 3600 and gcd(a, b) = 6?",
        4, 2, 8, 6,
        "Write a = 6m and b = 6n with gcd(m, n) = 1 and mn = 100.",
        "mn = 3600/36 = 100, and gcd(m, n) = 1. Factorisations of 100 into coprime pairs: (1, 100), (4, 25) and their reverses. That is 4 ordered pairs.",
        "Look for coprime factor pairs of 100; each yields one ordered pair in both directions.",
        "8 counts all factor pairs of 100 without the coprimality condition. 2 counts only unordered pairs."))

    out.append(q("nsx-lcm-m1-q13",
        "Find the LCM of the fractions 2/3, 4/9 and 8/15.",
        "8/3", "8/45", "2/15", "16/45",
        "For fractions, LCM = lcm(numerators) / hcf(denominators).",
        "lcm(2, 4, 8) = 8 and hcf(3, 9, 15) = 3, so the LCM is 8/3.",
        "Top by LCM, bottom by HCF — the opposite of what feels natural.",
        "8/45 uses the HCF of the numerators and the LCM of the denominators, which is the HCF of the fractions."))

    out.append(q("nsx-lcm-m1-q14",
        "Find the HCF of the fractions 2/3, 4/9 and 8/15.",
        "2/45", "2/15", "8/3", "2/3",
        "For fractions, HCF = hcf(numerators) / lcm(denominators).",
        "hcf(2, 4, 8) = 2 and lcm(3, 9, 15) = 45, so the HCF is 2/45. Checking: (2/3) ÷ (2/45) = 15, (4/9) ÷ (2/45) = 10, (8/15) ÷ (2/45) = 12, all integers with HCF 1.",
        "Bottom value: bottom by LCM. Confirm by dividing each fraction by the candidate.",
        "2/15 divides the first two fractions but not 8/15. 8/3 is the LCM of the same fractions. 2/3 is a divisor of only the first."))

    out.append(q("nsx-lcm-m1-q15",
        "The HCF of two numbers is 4 and their LCM is 48. Which of the following could be the pair?",
        "4 and 48", "16 and 12", "8 and 24", "6 and 32",
        "Both numbers must be multiples of the HCF, and their product must equal HCF × LCM = 192.",
        "Check each pair. 16 × 12 = 192 with HCF 4 and LCM 48 — works. 8 × 24 = 192 but HCF is 8. 4 × 24 = 96, wrong product. 6 × 32 = 192 but 6 is not a multiple of 4.",
        "Verify the product first, then the HCF — it eliminates three options in one step.",
        "8 and 24 has the right product but the wrong HCF — 8, not 4. 6 and 32 fails because 6 is not a multiple of 4."))

    out.append(q("nsx-lcm-m1-q16",
        "A number leaves remainder 3 when divided by 7 and remainder 5 when divided by 9. What is the smallest such positive integer?",
        59, 38, 101, 52,
        "The answer repeats with period lcm(7, 9) = 63, so search one period.",
        "n = 7a + 3. Testing a = 0..8: 3, 10, 17, 24, 31, 38, 45, 52, 59. The residues mod 9 are 3, 1, 8, 6, 4, 2, 0, 7, 5 — and 59 ≡ 5 (mod 9). So 59.",
        "Work in steps of 7 from 3 and test each against mod 9; at most nine candidates.",
        "38 is 3 mod 7 but 2 mod 9. 101 is the next solution after 59, not the smallest."))

    out.append(q("nsx-lcm-m1-q17",
        "What is the largest positive integer that divides both 2¹⁰ · 3⁵ and 2⁷ · 3⁸ · 5?",
        "2⁷ · 3⁵", "2¹⁰ · 3⁵", "2⁷ · 3⁸", "2¹⁰ · 3⁸ · 5",
        "A common divisor can only use primes that appear in every number, with the smaller exponent.",
        "Common primes are 2 and 3; 5 appears in only the second number. So the largest common divisor is 2 raised to the smaller exponent · 3 raised to the smaller exponent = 2⁷ · 3⁵.",
        "Take the minimum exponent prime by prime, and discard any prime missing from one side.",
        "2¹⁰·3⁵ keeps the larger exponent of 2, which does not divide the second number. 2⁷·3⁸ fails on 3⁸."))

    out.append(q("nsx-lcm-m1-q18",
        "How many integers from 1 to 100 are divisible by exactly one of 4 and 6?",
        25, 33, 41, 50,
        "Exactly one means the union minus the intersection counted twice.",
        "Multiples of 4: 25. Multiples of 6: 16. Multiples of 12: 8. Exactly one = (25 − 8) + (16 − 8) = 17 + 8 = 25.",
        "(25 − 8) + (16 − 8) = 25; alternatively union minus intersection = 33 − 8.",
        "33 is the union, which includes the 8 numbers divisible by both. 41 adds the two counts outright, and 50 is the union of the multiples of 4 and 6 over 1..120 rather than 1..100."))

    out.append(q("nsx-lcm-m1-q19",
        "The HCF and LCM of two numbers are 6 and 120. If one number is 24, what is the other?",
        30, 20, 36, 45,
        "Product of the numbers equals HCF × LCM.",
        "6 × 120 = 720 and 720 ÷ 24 = 30. Check: HCF(24, 30) = 6 and LCM(24, 30) = 120.",
        "720 ÷ 24 = 30 in one step.",
        "20 and 36 are multiples of the HCF but give the wrong LCM."))

    out.append(q("nsx-lcm-m1-q20",
        "What is the smallest positive integer divisible by every integer from 1 to 8?",
        840, 2520, 40320, 720,
        "The LCM of 1..8 uses the highest power of each prime not exceeding 8.",
        "Primes up to 8 are 2, 3, 5, 7. Highest powers: 2³ = 8, 3¹ = 3, 5¹, 7¹. Product 8 × 3 × 5 × 7 = 840.",
        "Only 8, 3, 5 and 7 matter; 4, 6 and 8 are already covered by 8.",
        "2520 is the LCM of 1..10, which is the usual misremembering. 720 is 6!. 40320 is 8!."))

    out.append(s("nsx-lcm-m1-s01",
        "Find the LCM of 2⁴ · 3³ and 2² · 3⁵ · 7.",
        "2⁴ · 3⁵ · 7",
        "The LCM takes the largest exponent of every prime present in either number.",
        "LCM = 2 raised to the larger exponent · 3 raised to the larger exponent · 7 = 2⁴ · 3⁵ · 7.",
        "Max the exponents, do not multiply the numbers.",
        "Writing 2⁴·3³·7 drops the 3⁵; writing 2²·3³·7 takes the minimums, which gives the HCF."))

    out.append(s("nsx-lcm-m1-s02",
        "How many integers from 1 to 500 are divisible by both 4 and 6?",
        500 // 12,
        "Divisible by both 4 and 6 means divisible by lcm(4, 6) = 12.",
        "⌊500/12⌋ = 41, since 12 × 41 = 492.",
        "Replace 'both' with the LCM and divide once.",
        "Using 24 (the product) gives 20, which undercounts because 24 is not the LCM of 4 and 6."))

    out.append(s("nsx-lcm-m1-s03",
        "Two numbers have LCM 240 and HCF 8. If one of them is 48, find the other.",
        240 * 8 // 48,
        "HCF × LCM equals the product of the two numbers.",
        "8 × 240 = 1920 and 1920 ÷ 48 = 40. Check: HCF(48, 40) = 8 and LCM(48, 40) = 240.",
        "1920 ÷ 48 = 40.",
        "Dividing 240 by 48 gives 5, which ignores the HCF entirely."))

    out.append(s("nsx-lcm-m1-s04",
        "Find the smallest positive integer that leaves remainder 1 when divided by each of 4, 5 and 6.",
        lcm(lcm(4, 5), 6) + 1,
        "A common remainder of 1 means the number is one more than a common multiple.",
        "lcm(4, 5, 6) = 60, so the smallest such integer is 61.",
        "Take the LCM and add the common remainder.",
        "60 leaves remainder 0, not 1. Subtracting 1 gives the 'one less than a multiple' family instead."))

    out.append(s("nsx-lcm-m1-s05",
        "How many integers from 1 to 1000 are divisible by 4 and by 6 but not by 24?",
        42,
        "Divisible by both means divisible by their LCM; the extra condition then removes a fixed subset of those.",
        "lcm(4, 6) = 12, and floor(1000/12) = 83 multiples of 12. Multiples of 24 up to 1000 number floor(1000/24) = 41, and every multiple of 24 is already a multiple of 12, so the answer is 83 - 41 = 42.",
        "Take the LCM first, then subtract the multiples of the doubled condition (here 24 = 2 x 12).",
        "83 forgets the exclusion. 41 answers the number of multiples of 24 itself, not the difference."))

    return out


SETS_3 = [
    {
        "id": "topic-qa-ns-lcm",
        "title": "LCM, HCF & the Euclidean Algorithm",
        "subtitle": "Prime-power HCF and LCM, fraction LCM, and simultaneous remainders",
        "durationMin": 45,
        "note": "Mixed: prime-exponent HCF/LCM, Euclidean chains including powers, coprime-pair counting, fraction LCM/HCF and the 'same remainder' family.",
        "items": lcmhcf,
    },
]
