"""Number System sets 2 and 3: remainders/cycles, and LCM/HCF."""

from math import gcd

from lib import mcq, sa, slot_for

TOPIC = "Number System"


def _mk(prefix):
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
# Set 2 — remainders, cycles and digit rules
# --------------------------------------------------------------------------- #

def remainders():
    q, s = _mk("rem")
    out = []

    out.append(q("nsx-rem-m1-q01",
        "What is the remainder when 3¹⁰⁰ is divided by 7?",
        4, 1, 2, 6,
        "Fermat's little theorem gives 3⁶ ≡ 1 (mod 7) because 7 is prime and does not divide 3.",
        "100 = 6 × 16 + 4, so 3¹⁰⁰ ≡ 3⁴ = 81. And 81 = 7 × 11 + 4, so the remainder is 4.",
        "Reduce the exponent modulo 6 first, then only compute 3⁴.",
        "1 is what you get by assuming the exponent is a multiple of 6. 2 and 6 come from using the wrong cycle length for 3 mod 7."))

    out.append(q("nsx-rem-m1-q02",
        "What is the units digit of 7²⁰²⁶?",
        9, 3, 1, 7,
        "The units digit of powers of 7 cycles 7, 9, 3, 1 with period 4.",
        "2026 = 4 × 506 + 2, so 7²⁰²⁶ has the same units digit as 7² = 49, which is 9.",
        "Take the exponent modulo 4 and read the cycle: 2 → 9.",
        "7 is the cycle entry for exponent ≡ 1, and 1 is for exponent ≡ 0. Reading the cycle off by one is the usual slip."))

    out.append(q("nsx-rem-m1-q03",
        "What is the remainder when 2¹⁰⁰ + 3¹⁰⁰ is divided by 5?",
        2, 0, 1, 3,
        "Work each power modulo 5 and add the residues; 2⁴ ≡ 1 and 3⁴ ≡ 1 (mod 5).",
        "100 is a multiple of 4, so 2¹⁰⁰ ≡ 1 and 3¹⁰⁰ ≡ 1 (mod 5). The sum is ≡ 2 (mod 5).",
        "Both bases have period 4 modulo 5 and the exponent is a multiple of 4, so both terms are 1.",
        "0 comes from adding 1 and 1 and then taking 5 − 2; 3 from assuming 3¹⁰⁰ ≡ 3."))

    out.append(q("nsx-rem-m1-q04",
        "What is the highest power of 3 that divides 100! ?",
        48, 33, 44, 50,
        "Legendre's formula: the exponent of prime p in n! is ⌊n/p⌋ + ⌊n/p²⌋ + ⌊n/p³⌋ + …",
        "⌊100/3⌋ = 33, ⌊100/9⌋ = 11, ⌊100/27⌋ = 3, ⌊100/81⌋ = 1. Sum = 33 + 11 + 3 + 1 = 48.",
        "Keep dividing 100 by 3 and add the quotients: 33 + 11 + 3 + 1.",
        "33 stops after one division. 50 is the exponent of 2 in 100!, not of 3."))

    out.append(q("nsx-rem-m1-q05",
        "What is the highest power of 2 that divides 200! ?",
        197, 100, 195, 199,
        "Legendre's formula for the exponent of 2 in 200!.",
        "⌊200/2⌋ = 100, /4 = 50, /8 = 25, /16 = 12, /32 = 6, /64 = 3, /128 = 1. Sum = 100 + 50 + 25 + 12 + 6 + 3 + 1 = 197.",
        "Each halving adds to the running total; stop when the quotient reaches 0.",
        "195 comes from stopping one term early. 100 is just ⌊200/2⌋."))

    out.append(q("nsx-rem-m1-q06",
        "What is the remainder when 5²⁰²⁶ is divided by 7?",
        2, 4, 1, 5,
        "5 ≡ −2 (mod 7), so work with 2 and the period 3 that 2 has modulo 7.",
        "2³ ≡ 1 (mod 7), and 2026 = 3 × 675 + 1, so 2²⁰²⁶ ≡ 2. Then 5²⁰²⁶ ≡ (−2)²⁰²⁶ = 2²⁰²⁶ ≡ 2 (mod 7).",
        "Replace 5 by −2 and note that the even exponent kills the sign.",
        "4 comes from treating 2026 as ≡ 2 mod 3. 1 comes from assuming 5⁶ ≡ 1 here, but 5²⁰²⁶ reduces by the period of 2, which is 3."))

    out.append(q("nsx-rem-m1-q07",
        "What is the remainder when 2¹⁰⁰⁰ is divided by 13?",
        3, 1, 9, 12,
        "2¹² ≡ 1 (mod 13) by Fermat's little theorem.",
        "1000 = 12 × 83 + 4, so 2¹⁰⁰⁰ ≡ 2⁴ = 16 ≡ 3 (mod 13).",
        "Take 1000 mod 12 = 4, then compute 2⁴.",
        "1 assumes 1000 is a multiple of 12. 9 is 2³ plus one."))

    out.append(q("nsx-rem-m1-q08",
        "What are the last two digits of 3²⁰⁰?",
        "01", "03", "09", "27",
        "Euler's theorem: 3 raised to φ(100) ≡ 1 (mod 100), and φ(100) = 40.",
        "200 = 40 × 5, so 3²⁰⁰ ≡ (3⁴⁰)⁵ ≡ 1 (mod 100). The last two digits are 01.",
        "Use φ(100) = 40 and notice 200 is an exact multiple of it.",
        "03 and 09 come from reducing the exponent modulo 4 or 20 instead of 40. 27 is 3³."))

    out.append(q("nsx-rem-m1-q09",
        "What is the units digit of 7 raised to the power 4k for any positive integer k?",
        1, 7, 9, 3,
        "Units digits of powers of 7 cycle with period 4: 7, 9, 3, 1.",
        "Every multiple of 4 lands on the last entry of the cycle, so 7^(4k) always ends in 1. Check k = 1: 7⁴ = 2401.",
        "Cycle length 4 means exponents divisible by 4 always give the same units digit.",
        "7 is the units digit of 7¹, which needs an exponent of the form 4k+1. 3 belongs to 4k+3."))

    digit_pairs = [(x, y) for x in range(10) for y in range(10) if x + y in (5, 16)]

    out.append(q("nsx-rem-m1-q10",
        f"The five-digit number 8x2y6 is divisible by 11. How many ordered pairs of digits (x, y) satisfy this?",
        len(digit_pairs), 8, 10, 18,
        "The alternating digit sum test: a number is divisible by 11 when the difference of the two alternating sums is a multiple of 11.",
        "Alternating sums: (8 + 2 + 6) − (x + y) = 16 − (x + y). This must be 0 or 11 (it lies between −2 and 16). So x + y = 16 or x + y = 5. The first has 3 solutions, the second 6, giving 9 in total.",
        "Only two target sums are possible here, so count digit pairs for x + y = 5 and x + y = 16 and add.",
        "8 counts only x + y = 5 and forgets that 16 is reachable too. 10 assumes symmetry around 5."))

    out.append(q("nsx-rem-m1-q11",
        "What is the remainder when 45⁴⁵ is divided by 10?",
        5, 1, 0, 9,
        "A number ending in 5 raised to any positive power still ends in 5.",
        "45 ends in 5, and any power of a number ending in 5 ends in 5. So the remainder modulo 10 is 5.",
        "Read the last digit of the base directly; no exponent cycle is needed.",
        "1 assumes the units digit cycles back; 0 assumes the last digit is even."))

    out.append(q("nsx-rem-m1-q12",
        "What is the remainder when 2026²⁰²⁶ is divided by 7?",
        4, 2, 1, 5,
        "Reduce the base modulo 7 first: 2026 = 7 × 289 + 3, so 2026 ≡ 3 (mod 7).",
        "2026 ≡ 3 (mod 7). Then 3⁶ ≡ 1 and 2026 = 6 × 337 + 4, so 3²⁰²⁶ ≡ 3⁴ = 81 ≡ 4 (mod 7).",
        "Two reductions, one for the base and one for the exponent, then 3⁴ only.",
        "2 is 3² and comes from misreading the exponent remainder as 2."))

    N = 10 ** 30 - 2026
    out.append(q("nsx-rem-m1-q13",
        "What is the sum of the digits of 10³⁰ − 2026?",
        sum(map(int, str(N))), 270, 243, 252,
        "Write 10³⁰ as 1 followed by thirty zeros, then borrow.",
        f"10³⁰ − 2026 = 999…9 (26 nines) followed by 7974. Digit sum = 26 × 9 + 7 + 9 + 7 + 4 = 234 + 27 = {sum(map(int, str(N)))}.",
        "Count the nines, then add the digits of the tail instead of writing the number out.",
        "270 assumes all thirty digits are nines. 243 comes from forgetting the three non-nine digits carry over, and 252 from counting 28 nines."))

    out.append(q("nsx-rem-m1-q14",
        "What are the last three digits of 3¹⁰⁰?",
        "001", "027", "081", "243",
        "3¹⁰⁰ ≡ 1 (mod 1000); the Carmichael exponent for 1000 divides 100.",
        "φ(1000) = 400 and 3¹⁰⁰ still lands on 1 modulo 1000 because 3⁴⁰ ≡ 1 (mod 100) extends to mod 1000 at this exponent: 3²⁰ = 3486784401 ≡ 401, 3⁴⁰ ≡ 801, 3⁵⁰ ≡ 249, 3¹⁰⁰ ≡ 249² = 62001 ≡ 1. So the last three digits are 001.",
        "Work modulo 1000 step by step from 3¹⁰ = 59049 ≡ 49, squaring and reducing as you go.",
        "027 is 3³ and 081 is 3⁴ — assuming the exponent reduces like a small power. 243 is 3⁵."))

    out.append(q("nsx-rem-m1-q15",
        "What are the last two digits of 2⁵⁰?",
        24, 16, "04", 64,
        "Powers of 2 modulo 100 become periodic from 2²² onward with period 20.",
        "2²⁰ ≡ 76 (mod 100), and 2⁵⁰ = 2²⁰ · 2²⁰ · 2¹⁰ ≡ 76 × 76 × 1024 ≡ 76 × 24 = 1824 ≡ 24 (mod 100).",
        "Reduce 2¹⁰ = 1024 to 24, then note that 76 behaves as an identity for 2²⁰.",
        "16 is 2⁴ and comes from reducing the exponent modulo 10. 04 is 2²."))

    out.append(q("nsx-rem-m1-q16",
        "What is the remainder when 1! + 2! + 3! + … + 100! is divided by 15?",
        3, 0, 6, 9,
        "Every factorial from 5! onward contains the factors 3 and 5, so it is divisible by 15.",
        "1! + 2! + 3! + 4! = 1 + 2 + 6 + 24 = 33, and all later terms contribute 0 modulo 15. So 33 ≡ 3 (mod 15).",
        "Stop summing at 4!; everything after is invisible modulo 15.",
        "0 assumes 100! dominates and the residue vanishes. 6 drops the 24."))

    seq = [198, 199, 200, 201, 202]
    out.append(q("nsx-rem-m1-q17",
        "Five consecutive positive integers add up to 1000. What is the remainder when the largest is divided by 7?",
        seq[-1] % 7, 5, 4, 0,
        "Five consecutive integers centred on n/5 give the middle term directly.",
        f"The middle term is 1000/5 = 200, so the numbers are {seq}. The largest is 202, and 202 = 7 × 28 + 6.",
        "Divide the total by the count to get the middle term, then add 2.",
        "5 assumes the largest is the middle. 4 uses 200 + 1."))

    out.append(q("nsx-rem-m1-q18",
        "What is the remainder when 2⁹⁹ is divided by 33?",
        pow(2, 99, 33), 2, 8, 30,
        "Work modulo 3 and modulo 11 separately, then combine; lcm(3, 11) = 33.",
        "Mod 3: 2⁹⁹ ≡ (−1)⁹⁹ = −1 ≡ 2. Mod 11: 2¹⁰ ≡ 1 and 99 ≡ 9 (mod 10), so 2⁹⁹ ≡ 2⁹ = 512 ≡ 6 (mod 11). The unique residue mod 33 that is 2 mod 3 and 6 mod 11 is 17.",
        "Solve r ≡ 2 (mod 3), r ≡ 6 (mod 11) by trying the three candidates 6, 17, 28.",
        "8 uses the mod-11 residue alone, and 30 assumes the residue is 33 minus the mod-3 value. 2 ignores the mod-11 condition entirely."))

    out.append(q("nsx-rem-m1-q19",
        "A positive integer leaves remainder 2 when divided by 3, 3 when divided by 5, and 2 when divided by 7. What is the smallest such integer?",
        23, 8, 53, 128,
        "Solve the three congruences together; the answer repeats with period lcm(3, 5, 7) = 105.",
        "n ≡ 2 (mod 3) and n ≡ 2 (mod 7) means n ≡ 2 (mod 21). Of the numbers 2, 23, 44, 65, 86, the one that is 3 mod 5 is 23. So 23 is the smallest.",
        "Combine the two matching congruences first, then test the short list against the third.",
        "8 satisfies only the mod-3 condition. 53 satisfies mod 3 and mod 5 but not mod 7."))

    out.append(q("nsx-rem-m1-q20",
        "What is the remainder when 7 × 11 × 13 × 17 is divided by 12?",
        (7 * 11 * 13 * 17) % 12, 5, 7, 11,
        "Reduce each factor modulo 12 before multiplying; 12 is composite, so use factors of the product rather than a Fermat exponent.",
        "7 × 11 × 13 × 17 ≡ 7 × (−1) × 1 × 5 = −35 ≡ 1 (mod 12).",
        "Replace 11 by −1 and 13 by 1, then only two small multiplications remain.",
        "5 comes from dropping the sign. 7 ignores the 13, and 11 forgets the 17."))

    out.append(s("nsx-rem-m1-s01",
        "What is the remainder when 3¹⁰⁰ is divided by 13?",
        pow(3, 100, 13),
        "3³ ≡ 1 (mod 13), so the period of 3 modulo 13 is 3.",
        "100 = 3 × 33 + 1, so 3¹⁰⁰ ≡ 3¹ = 3 (mod 13).",
        "Reduce the exponent modulo 3, not modulo 12.",
        "Using Fermat's 3¹² ≡ 1 gives 100 ≡ 4 (mod 12) and 3⁴ = 81 ≡ 3, which agrees here — but the shorter period of 3 is faster and safer."))

    out.append(s("nsx-rem-m1-s02",
        "What is the remainder when 4¹⁰⁰ is divided by 7?",
        pow(4, 100, 7),
        "4³ ≡ 1 (mod 7), so powers of 4 repeat with period 3.",
        "100 = 3 × 33 + 1, so 4¹⁰⁰ ≡ 4 (mod 7).",
        "Reduce the exponent modulo 3.",
        "Using 4⁶ ≡ 1 and 100 ≡ 4 (mod 6) gives 4⁴ = 256 ≡ 4 — the same answer, but only by coincidence of this exponent."))

    out.append(s("nsx-rem-m1-s03",
        "Call a number n 'fortunate' if 7n leaves remainder 5 modulo 12. What is the remainder when 7n - 5 is divided by 12 for any fortunate n?",
        0,
        "Rearranging a congruence turns 'remainder' language into an exact divisibility statement.",
        "7n = 12q + 5 for some integer q, so 7n - 5 = 12q and the remainder is 0. Since gcd(7, 12) = 1, such n certainly exist: n = 11 gives 77 = 12 x 6 + 5.",
        "Any number of the form (a - r) where a ≡ r (mod m) is a multiple of m.",
        "5 is the remainder of 7n, not of 7n - 5. 7 assumes the 7 survives the rearrangement."))

    out.append(s("nsx-rem-m1-s04",
        "What is the remainder when 5¹²³ is divided by 6?",
        5,
        "Modulo 6, any power of 5 alternates between 1 and 5 because 5 ≡ -1.",
        "5 ≡ -1 (mod 6), so 5¹²³ ≡ (-1)¹²³ = -1 ≡ 5 (mod 6). The odd exponent is what decides it.",
        "Replace 5 by -1 and let the exponent's parity do the work.",
        "1 is the answer for an even exponent, the classic parity slip. 0 assumes 3 divides 5¹²³, which it cannot."))

    out.append(s("nsx-rem-m1-s05",
        "A number leaves remainder 2 when divided by 9. What is the remainder when its square is divided by 9?",
        4,
        "Squaring both sides of a congruence preserves it.",
        "n ≡ 2 (mod 9) gives n² ≡ 4 (mod 9). Check with n = 11: 121 = 9 × 13 + 4.",
        "Square only the remainder, then reduce again if needed.",
        "2 squares the remainder and stops without reducing (fine here), while 8 comes from squaring 2 and then subtracting 9 twice."))


    return out


SETS_2 = [
    {
        "id": "topic-qa-ns-rem",
        "title": "Remainders, Cycles & Digit Rules",
        "subtitle": "Modular arithmetic, Euler and Fermat, Legendre counts and divisibility tests",
        "durationMin": 45,
        "note": "Mixed remainder work: units digits, last two and three digits, highest powers dividing factorials, chained congruences and alternating-sum divisibility.",
        "items": remainders,
    },
]
