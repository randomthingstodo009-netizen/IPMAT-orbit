"""Number System sets 4, 5, 6: digit counting in bases, set counting, and
primes/units structure."""

from math import comb, gcd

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


def to_base(n, b):
    digits = "0123456789"
    out = ""
    while n:
        out = digits[n % b] + out
        n //= b
    return out or "0"


# --------------------------------------------------------------------------- #
# Set 4 — digits, bases and positional counting
# --------------------------------------------------------------------------- #

def digits():
    q, s = _mk()
    out = []

    total = sum(len(str(i)) for i in range(1, 501))
    out.append(q("nsx-dig-m1-q01",
        "How many digits are used in writing every integer from 1 to 500?",
        total, 1500, 1393, 1493,
        "Split the count by digit length: 1..9, 10..99, 100..499, then 500.",
        "1..9: 9 digits. 10..99: 90 × 2 = 180. 100..499: 400 × 3 = 1200. 500: 3 digits. Total 9 + 180 + 1200 + 3 = 1392.",
        "9 + 180 + 1200 + 3 in one line.",
        "1500 assumes every number has three digits. 1393 is an off-by-one on the 500 above."))

    sevens = sum(str(i).count("7") for i in range(1, 1001))
    out.append(q("nsx-dig-m1-q02",
        "How many times does the digit 7 appear when writing all integers from 1 to 1000?",
        sevens, 243, 271, 297,
        "Count by position: how many times 7 appears in the units place, the tens place and the hundreds place.",
        "Units: 100 times (7, 17, …, 997). Tens: 100 times (70–79, 170–179, …). Hundreds: 100 times (700–799). Thousands: 1000 contributes none. Total 300.",
        "Each of the three positions carries the digit 7 exactly 100 times in 1..1000.",
        "243 counts only complete blocks and misses the 7s inside 700–799. 271 omits one whole position, and 297 forgets 1000 contributes nothing but 999 does."))

    nodup = 9 * 9 * 8
    out.append(q("nsx-dig-m1-q03",
        "How many three-digit positive integers have three distinct digits?",
        nodup, 648 - 9 * 8, 720, 504,
        "Choose position by position, remembering the hundreds digit cannot be 0.",
        "Hundreds: 9 choices (1–9). Tens: 9 choices (0–9 minus the one used). Units: 8 choices. Total 9 × 9 × 8 = 648.",
        "9 × 9 × 8 — the pattern 9, 9, 8 repeats for any 'distinct digits' three-digit count.",
        "9 × 9 × 9 counts repeats in the units place. 504 comes from forbidding 0 anywhere."))

    b5 = int("1234", 5)
    out.append(q("nsx-dig-m1-q04",
        "What is the value in base 10 of the base-5 numeral 1234₅?",
        b5, 125, 164, 154,
        "Each digit is multiplied by a power of the base, counting from 0 on the right.",
        "1 × 125 + 2 × 25 + 3 × 5 + 4 × 1 = 125 + 50 + 15 + 4 = 194.",
        "Powers of 5: 125, 25, 5, 1. Multiply and add.",
        "125 is just 5³. 164 uses 4 × 25 instead of 4 × 1 for the units digit, and 154 misplaces the middle digits."))

    o8 = "3752"
    out.append(q("nsx-dig-m1-q05",
        "What is 2026 written in base 8?",
        o8, "3275", "3751", "2752",
        "Repeatedly divide by 8 and read the remainders from last to first.",
        "2026 ÷ 8 = 253 r 2; 253 ÷ 8 = 31 r 5; 31 ÷ 8 = 3 r 7; 3 ÷ 8 = 0 r 3. Reading upward: 3752.",
        "Read remainders bottom-up; the last quotient 3 is the leading digit.",
        "3275 reads the remainders in the wrong order. 3751 loses a unit."))

    three7 = 7 ** 3 - 7 ** 2
    out.append(q("nsx-dig-m1-q06",
        "How many three-digit numbers exist in base 7?",
        three7, 343, 294 - 7, 240,
        "In base b, three-digit numerals run from b² to b³ − 1.",
        "b = 7, so they run from 49 to 342, giving 342 − 49 + 1 = 294. Equivalently 7³ − 7².",
        "Count the leading digit (6 choices: 1–6) times 7² for the rest.",
        "343 is every three-character combination including a leading zero. 240 assumes leading digit and next digit are both restricted to 6."))

    four7 = len(range(1001, 10000, 7))
    out.append(q("nsx-dig-m1-q07",
        "How many four-digit numbers are divisible by 7?",
        four7, 1428, 1285, 1287,
        "Divide the range length by 7 and count how many multiples land inside it.",
        "The first multiple of 7 above 1000 is 1001 = 7 × 143 and the last below 10000 is 9996 = 7 × 1428. That is 1428 − 143 + 1 = 1286.",
        "⌊9999/7⌋ − ⌊1000/7⌋ = 1428 − 142 = 1286.",
        "1285 is the classic off-by-one. 1428 counts from 0 rather than from 1001."))

    out.append(q("nsx-dig-m1-q08",
        "What is the digit sum of 2¹⁰?",
        sum(map(int, str(2 ** 10))), 10, 13, 1,
        "Compute the power, then add its digits.",
        "2¹⁰ = 1024, and 1 + 0 + 2 + 4 = 7.",
        "Memoise 2¹⁰ = 1024; the digit sum follows immediately.",
        "10 is the digit sum of 2¹⁰ read as exponents. 13 is the digit sum of 1024 misinterpreted as 2⁴."))

    out.append(q("nsx-dig-m1-q09",
        "What is 2026 written in binary?",
        "11111101010", "11111101011", "1111101010", "1111111010",
        "Repeatedly divide by 2 and read remainders upward.",
        "2026 = 1024 + 512 + 256 + 128 + 64 + 32 + 8 + 2, giving 11111101010₂. Check: 1024+512+256+128+64+32 = 2016, plus 8 and 2 makes 2026.",
        "Subtract the largest powers of 2 in turn and put a 1 in each place used.",
        "1111101010 is only ten bits (1018). 11111101011 overshoots by 1."))

    v9 = int("1111", 9)
    out.append(q("nsx-dig-m1-q10",
        "What is 1111₉ equal to in base 10?",
        v9, 1111, 729, 364,
        "Place values in base 9 are 729, 81, 9 and 1.",
        "1 × 729 + 1 × 81 + 1 × 9 + 1 × 1 = 820.",
        "The sum of four consecutive powers of 9 is (9⁴ − 1)/8 = 820.",
        "729 is 9³ alone. 364 is the same count in base 8."))

    all_digits = sum(len(str(i)) for i in range(1, 1001))
    out.append(q("nsx-dig-m1-q11",
        "How many digits are written when listing every integer from 1 to 1000?",
        all_digits, 3893, 2884, 3000,
        "Split by digit length and add the contributions.",
        "9 × 1 = 9; 90 × 2 = 180; 900 × 3 = 2700; 1000 contributes 4. Total 9 + 180 + 2700 + 4 = 2893.",
        "9 + 180 + 2700 + 4.",
        "3000 assumes all numbers are three digits. 2884 forgets the four-digit 1000, and 3893 double-counts it."))

    zeros = sum(1 for i in range(1, 101) if "0" in str(i))
    out.append(q("nsx-dig-m1-q12",
        "How many integers from 1 to 100 contain the digit 0?",
        zeros, 11, 9, 20,
        "Count by position, then remove any double count.",
        "Numbers ending in 0 up to 100: 10, 20, …, 100 — that is 10 numbers. No smaller number contains an internal 0 without also ending in one in this range, so the answer is 10.",
        "10, 20, …, 100 is one per ten, ten in total.",
        "11 counts 100 twice. 9 forgets 100 itself."))

    b3 = to_base(87, 3)
    out.append(q("nsx-dig-m1-q13",
        "What is 87 written in base 3?",
        b3, "10021", "10110", "1002",
        "Divide by 3 repeatedly, reading remainders upward.",
        "87 = 3 × 29, r 0; 29 = 3 × 9, r 2; 9 = 3 × 3, r 0; 3 = 3 × 1, r 0; 1 = 3 × 0, r 1. Reading up: 10020.",
        "87 is 81 + 6 = 3⁴ + 2·3¹, so the numeral is 1 0 0 2 0.",
        "10021 overshoots by 1. 10110 misplaces a remainder."))

    out.append(q("nsx-dig-m1-q14",
        "A two-digit number is such that the sum of its digits is 9 and reversing the digits increases it by 27. What is the number?",
        36, 63, 45, 54,
        "Reversing digits changes the value by 9 × (difference of digits).",
        "Let the number be 10a + b with a + b = 9. Reversing gives 10b + a, and (10b + a) − (10a + b) = 9(b − a) = 27, so b − a = 3. With a + b = 9 this gives a = 3, b = 6: the number is 36.",
        "Reversal changes the value by 9 times the digit difference; solve the two small equations.",
        "63 is its reverse and would decrease by 27, not increase. 45 reverses to 54, a change of only 9."))

    out.append(q("nsx-dig-m1-q15",
        "How many five-digit numbers use only odd digits, with repetition allowed?",
        5 ** 5, 5 ** 4, 9 ** 5, 5 ** 5 - 5 ** 4,
        "Each of the five positions is filled independently from the set of odd digits.",
        "There are five odd digits (1, 3, 5, 7, 9), and a five-digit number cannot start with 0 — but 0 is not odd, so there is no restriction. Every position has 5 choices: 5⁵ = 3125.",
        "No leading-zero correction is needed because 0 is not in the allowed set.",
        "5⁵ − 5⁴ subtracts a leading-zero case that cannot occur here. 9⁵ allows every digit."))

    out.append(q("nsx-dig-m1-q16",
        "What is the sum of the digits of the number 10²⁰ − 2026?",
        sum(map(int, str(10 ** 20 - 2026))), 180, 162, 189,
        "Write the power as 1 followed by zeros and borrow across the tail.",
        "10²⁰ − 2026 = 999…9 (16 nines) followed by 7974. Digit sum = 16 × 9 + 27 = 144 + 27 = 171.",
        "Count the nines, then add the four tail digits.",
        "180 assumes all twenty digits are nine. 162 drops one nine, and 189 double-counts one."))

    out.append(q("nsx-dig-m1-q17",
        "How many integers between 100 and 999 are divisible by 3 and have a digit sum of 12?",
        len([n for n in range(100, 1000) if n % 3 == 0 and sum(map(int, str(n))) == 12]),
        78, 60, 48,
        "Any number with digit sum 12 is automatically divisible by 3, so the divisibility condition is redundant.",
        "Count three-digit numbers with digit sum 12: the coefficient of x¹² in (x + x² + … + x⁹)(1 + x + … + x⁹)². Enumerating gives 66.",
        "Digit sum 12 already implies divisibility by 3 — the second condition adds nothing.",
        "60 forgets that the hundreds digit cannot be 0, and 48 is the count for digit sum 9."))

    out.append(q("nsx-dig-m1-q18",
        "In base 6, what is the value of the numeral 555₆?",
        215, 180, 216, 330,
        "Place values in base 6 are 36, 6 and 1.",
        "5 × 36 + 5 × 6 + 5 = 180 + 30 + 5 = 215.",
        "555₆ = 6³ − 1 = 215, the base-6 analogue of 999 = 1000 − 1.",
        "216 is 6³, one more than the answer. 330 wrongly uses 36, 6, 0."))

    out.append(q("nsx-dig-m1-q19",
        "How many three-digit numbers are there in which the hundreds digit is greater than both other digits?",
        285, 300, 240, 165,
        "Fix the hundreds digit h and count pairs (t, u) with both below h.",
        "For h = 2..9, the tens and units digits each have h choices from 0..h−1, giving h² pairs. Total 1² + 2² + … + 9² − 1² = 285.",
        "Sum of squares 1..9 is 285; h starts at 2 because h = 1 admits no smaller digit.",
        "300 assumes 10 choices per position. 165 undercounts by ignoring that the tens and units may repeat."))

    out.append(q("nsx-dig-m1-q20",
        "How many zeros appear at the end of 1000! written in base 12?",
        497, 498, 249, 250,
        "Trailing zeros in base b need complete copies of b; 12 = 2² × 3, so 2 is the limiting factor.",
        "The exponent of 2 in 1000! is 500 + 250 + 125 + 62 + 31 + 15 + 7 + 3 + 1 = 994. Each 12 = 2² × 3 consumes two 2s, so 2 limits: ⌊994/2⌋ = 497 zeros. The exponent of 3 is 333 + 111 + 37 + 12 + 4 + 1 = 498, which is available in surplus.",
        "Count the limiting prime, halve it for the 2² in 12, and confirm the other prime is not scarcer.",
        "498 is the exponent of 3, not the zero count. 249 halves the answer twice, and 250 is the crude ⌊1000/4⌋ estimate."))

    out.append(s("nsx-dig-m1-s01",
        "How many digits are used in writing every integer from 1 to 100?",
        9 + 90 * 2 + 3,
        "Split by digit length.",
        "1..9: 9 digits. 10..99: 90 × 2 = 180. 100: 3 digits. Total 192.",
        "9 + 180 + 3.",
        "189 is the count for 1..99, forgetting the final hundred."))

    out.append(s("nsx-dig-m1-s02",
        "What is 100 in base 2?",
        "1100100",
        "Divide by 2 and read remainders upward, or use 100 = 64 + 32 + 4.",
        "100 = 64 + 32 + 4 = 2⁶ + 2⁵ + 2², giving 1100100₂.",
        "Fill the powers of 2: 64, 32, 16, 8, 4, 2, 1 → 1 1 0 0 1 0 0.",
        "1100010 places the 4 in the wrong column, giving 98."))

    out.append(s("nsx-dig-m1-s03",
        "How many integers from 1 to 999 contain the digit 3?",
        999 - 728,
        "Count the complement: numbers with no 3 at all.",
        "Write each number with exactly three digits, allowing leading zeros. Each position has 9 choices (every digit except 3), giving 9³ = 729 three-digit strings with no 3 — but 000 is not a positive integer, so 728 real numbers from 1 to 999 contain no 3. Hence 999 − 728 = 271 contain at least one.",
        "999 − 728 = 271; the 728 is 9³ minus the string 000, which is not a number in the range.",
        "729 is the three-digit string count including 000, and 270 is the value you get by forgetting that 000 must be excluded."))

    out.append(s("nsx-dig-m1-s04",
        "What is the digit sum of 111111 × 111111?",
        sum(map(int, str(111111 ** 2))),
        "Recognise the square pattern of repunits before multiplying out.",
        "111111² = 12345654321, whose digits sum to 1 + 2 + 3 + 4 + 5 + 6 + 5 + 4 + 3 + 2 + 1 = 36.",
        "Repunit squares climb to the length of the repunit, then descend.",
        "49 assumes the digits are 1 seven times over; the pattern is triangular, not flat."))

    out.append(s("nsx-dig-m1-s05",
        "How many three-digit numbers contain at least one zero?",
        900 - 9 ** 3,
        "Count the complement: three-digit numbers with no zero in any position.",
        "The hundreds digit has 9 choices (1-9). Tens and units each have 9 choices (1-9, excluding 0). So 9 × 9 × 9 = 729 have no zero, and 900 − 729 = 171 contain at least one.",
        "900 − 9³ = 171.",
        "729 counts the zero-free numbers, not the ones containing a zero."))

    return out


SETS_4 = [
    {
        "id": "topic-qa-ns-dig",
        "title": "Digits, Bases & Positional Counting",
        "subtitle": "Digit counting, base conversion and place-value puzzles",
        "durationMin": 45,
        "note": "Mixed: digit-counting by position, base 2/3/5/6/7/8/9 conversion both ways, digit-sum constraints, and reversal puzzles.",
        "items": digits,
    },
]
