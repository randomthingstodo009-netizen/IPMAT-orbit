"""Number System sets 5 and 6: set counting with Venn logic, and prime/units
structure."""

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


# --------------------------------------------------------------------------- #
# Set 5 — sets, Venn diagrams and inclusion–exclusion
# --------------------------------------------------------------------------- #

def sets():
    q, s = _mk()
    out = []

    out.append(q("nsx-set-m1-q01",
        "In a group of 300 students, 180 study Mathematics, 150 study Physics, and 100 study both. How many study neither?",
        70, 30, 80, 130,
        "Inclusion–exclusion: neither equals the total minus the union.",
        "|M ∪ P| = 180 + 150 − 100 = 230. So 300 − 230 = 70 study neither.",
        "Subtract the overlap once, then subtract the union from the total.",
        "30 comes from subtracting 180 and 150 from 300 but forgetting to add the 100 back. 130 uses only one subject's count."))

    out.append(q("nsx-set-m1-q02",
        "If |A| = 60, |B| = 50 and |A ∩ B| = 20, what is |A ∪ B|?",
        90, 110, 70, 130,
        "The union is the sum of the sizes minus the intersection.",
        "60 + 50 − 20 = 90.",
        "Add the two sizes and subtract the overlap once.",
        "110 adds them without removing the double-counted 20. 70 subtracts the intersection twice."))

    out.append(q("nsx-set-m1-q03",
        "If |A| = 60, |B| = 50, |C| = 40, |A ∩ B| = 20, |B ∩ C| = 15, |A ∩ C| = 10 and |A ∩ B ∩ C| = 5, what is |A ∪ B ∪ C|?",
        110, 105, 115, 100,
        "Three-set inclusion–exclusion: add singles, subtract pairs, add the triple.",
        "60 + 50 + 40 = 150. Subtract 20 + 15 + 10 = 45, giving 105. Add back the triple 5, giving 110.",
        "150 − 45 + 5 = 110; the triple is subtracted three times and must be restored once.",
        "105 forgets to add the triple back. 100 subtracts it a further time."))

    out.append(q("nsx-set-m1-q04",
        "A set has 6 elements. How many subsets does it have?",
        64, 32, 12, 63,
        "Each element is either in or out, independently.",
        "2⁶ = 64 subsets, including the empty set and the set itself.",
        "2 raised to the size of the set.",
        "63 excludes the empty set, which is still a subset. 32 is 2⁵ from counting one element short."))

    out.append(q("nsx-set-m1-q05",
        "How many non-empty proper subsets does a set with 5 elements have?",
        30, 32, 31, 62,
        "Total subsets minus the two trivial ones (empty set and the whole set).",
        "2⁵ = 32; subtract the empty set and the full set: 32 − 2 = 30.",
        "2⁵ − 2.",
        "31 removes only one of the two trivial subsets. 32 is every subset."))

    out.append(q("nsx-set-m1-q06",
        "How many subsets of the set {1, 2, 3, 4, 5, 6} contain no two consecutive integers?",
        21, 13, 34, 28,
        "Count by size: subsets of size k with no two adjacent follow a Fibonacci pattern.",
        "Size 0: 1; size 1: 6; size 2: 10 (choose 2 of 6 minus 5 adjacent pairs); size 3: 4; larger sizes are impossible. Total 1 + 6 + 10 + 4 = 21.",
        "For a set of n elements the answer is F(n+2) = 21 for n = 6.",
        "13 is the answer for n = 5. 34 counts the empty set twice or uses F(9)."))

    out.append(q("nsx-set-m1-q07",
        "If |A| = 40, |B| = 30 and |A ∪ B| = 60, what is |A ∩ B|?",
        10, 20, 0, 70,
        "Rearrange the union formula to solve for the intersection.",
        "60 = 40 + 30 − x, so x = 10.",
        "Intersection equals the sum of the sizes minus the union.",
        "70 adds instead of subtracting. 0 assumes the sets are disjoint, but then the union would be 70."))

    out.append(q("nsx-set-m1-q08",
        "In a survey of 1000 readers, 600 read paper A, 500 read paper B and 300 read both. How many read neither?",
        200, 100, 300, 400,
        "Neither equals total minus the union.",
        "Union = 600 + 500 − 300 = 800, so 200 read neither.",
        "1000 − 800 = 200.",
        "100 subtracts the intersection twice. 300 is the overlap itself, not the complement."))

    out.append(q("nsx-set-m1-q09",
        "How many 3-element subsets does a 7-element set have?",
        comb(7, 3), 21, 42, 210,
        "Choosing without order means a combination, not a permutation.",
        "C(7,3) = 7!/(3!·4!) = 35.",
        "7 × 6 × 5 / 6 = 35 — divide the ordered count by 3!.",
        "210 is the permutation count P(7,3), and 42 is exactly twice C(7,3), the usual slip from dividing by 3 instead of 3!."))

    out.append(q("nsx-set-m1-q10",
        "How many subsets of a 10-element set contain a specific fixed pair of elements?",
        2 ** 8, 2 ** 10, 2 ** 9, 2 ** 8 - 1,
        "A subset containing two fixed elements is determined by its choices on the remaining eight.",
        "The two elements are forced in; each of the other eight is in or out, giving 2⁸ = 256.",
        "Freeze the forced elements and count only the free ones.",
        "2⁹ leaves only one element fixed. 2⁸ − 1 wrongly excludes the subset consisting of just the pair."))

    out.append(q("nsx-set-m1-q11",
        "Of 120 students, 70 play cricket, 50 play hockey and 20 play both. How many play exactly one of the two games?",
        80, 100, 60, 120,
        "Exactly one means each single-game region, not the union.",
        "Cricket only = 70 − 20 = 50; hockey only = 50 − 20 = 30. Total 80.",
        "(70 − 20) + (50 − 20) = 80, or union (100) minus both (20).",
        "100 is the union, which includes the 20 who play both. 60 ignores the hockey-only group."))

    out.append(q("nsx-set-m1-q12",
        "If a set has 5 elements, how many of its subsets have an odd number of elements?",
        16, 15, 10, 8,
        "For any non-empty set, exactly half the subsets have odd size.",
        "Total subsets 32; the odd-sized ones are 1 + 10 + 5 = 16 (sizes 1, 3, 5).",
        "Half of 2ⁿ for n ≥ 1: 32/2 = 16.",
        "15 forgets the empty set is even but miscounts a size. 10 counts only size 3."))

    out.append(q("nsx-set-m1-q13",
        "A class of 50 students: 30 like tea, 25 like coffee, 10 like neither. How many like both?",
        15, 5, 20, 45,
        "Convert 'neither' into the union first.",
        "Union = 50 − 10 = 40. Then 30 + 25 − 40 = 15 like both.",
        "Both = (sum of likes) − (total − neither).",
        "5 forgets to include the 10 who like neither in the total. 20 ignores the neither group entirely."))

    out.append(q("nsx-set-m1-q14",
        "How many subsets of {1, 2, 3, 4, 5, 6, 7} contain the element 1 and do not contain 7?",
        2 ** 5, 2 ** 6, 2 ** 7, 2 ** 5 - 1,
        "Fix the two constrained elements, then count freely over the rest.",
        "1 is forced in, 7 is forced out, leaving 5 free elements: 2⁵ = 32.",
        "Freeze 1 and 7 and raise 2 to the number of remaining elements.",
        "2⁶ forgets that 7 is excluded. 2⁵ − 1 wrongly removes the subset {1} itself."))

    out.append(q("nsx-set-m1-q15",
        "In a group of 100 people, 60 speak Hindi, 45 speak English and 25 speak both. How many speak exactly one language?",
        55, 80, 70, 25,
        "Exactly one is the two single-language regions added.",
        "Hindi only = 60 − 25 = 35; English only = 45 − 25 = 20. Total 55.",
        "Union (80) minus both (25) equals 55.",
        "80 is the union. 70 adds the overlap instead of removing it."))

    out.append(q("nsx-set-m1-q16",
        "A set A has 4 elements and set B has 3 elements. What is the maximum possible size of A ∪ B?",
        7, 4, 12, 3,
        "The union is largest when the sets are disjoint.",
        "With no common elements, |A ∪ B| = 4 + 3 = 7.",
        "Disjoint sets maximise the union; identical sets minimise it.",
        "12 is the size of the Cartesian product, not the union. 4 is the larger set alone."))

    out.append(q("nsx-set-m1-q17",
        "A set A has 5 elements and set B has 3 elements, with A ∩ B non-empty. What is the minimum possible size of A ∪ B?",
        5, 3, 8, 4,
        "The union is smallest when one set contains the other.",
        "If B ⊆ A then A ∪ B = A, with size 5. Any smaller value would require B to be larger than A's surplus.",
        "Union size lies between max(|A|, |B|) and |A| + |B|.",
        "3 would mean the union is smaller than A, which is impossible. 8 assumes disjointness."))

    out.append(q("nsx-set-m1-q18",
        "In a survey, 55% like product X, 45% like product Y, and 20% like neither. What percentage like both?",
        20, 10, 30, 0,
        "Convert 'neither' into the union percentage first.",
        "Union = 100 − 20 = 80. Then both = 55 + 45 − 80 = 20.",
        "Both = (sum of likes) − (100 − neither).",
        "0 assumes the likes partition the population, but they only cover 80%."))

    out.append(q("nsx-set-m1-q19",
        "How many ways can a 4-element subset be chosen from an 8-element set so that it contains at least one specific element e?",
        comb(7, 3), comb(8, 4), 42, 56,
        "Count the complement: subsets that exclude e.",
        "C(8,4) − C(7,4) = 70 − 35 = 35, which equals C(7,3).",
        "Force e in and choose the remaining three from the other seven.",
        "42 comes from subtracting C(7,3) instead of C(7,4) in the complement, and 56 is C(8,3) — the count when e is left out of the pool."))

    out.append(q("nsx-set-m1-q20",
        "If |A ∪ B| = 45, |A| = 30 and |A ∩ B| = 8, what is |B|?",
        23, 15, 37, 7,
        "Rearrange the union formula.",
        "45 = 30 + |B| − 8, so |B| = 23.",
        "|B| = union − |A| + intersection.",
        "37 adds the intersection instead of subtracting it. 15 subtracts it twice."))

    out.append(s("nsx-set-m1-s01",
        "In a class of 40, 22 like maths, 18 like science and 8 like both. How many like neither?",
        40 - (22 + 18 - 8),
        "Neither equals total minus union.",
        "Union = 22 + 18 − 8 = 32, so 40 − 32 = 8 like neither.",
        "40 − 32 = 8.",
        "30 comes from adding both likes without removing the overlap."))

    out.append(s("nsx-set-m1-s02",
        "A set has 7 elements. How many of its subsets contain exactly 2 elements?",
        comb(7, 2),
        "Choosing 2 from 7 without order is a combination.",
        "C(7,2) = 21.",
        "7 × 6 / 2 = 21.",
        "42 is P(7,2), which counts each pair twice."))

    out.append(s("nsx-set-m1-s03",
        "If |A| = 25, |B| = 20 and |A ∩ B| = 6, find |A ∪ B|.",
        25 + 20 - 6,
        "Union equals the sum minus the intersection.",
        "25 + 20 − 6 = 39.",
        "45 − 6 = 39.",
        "51 adds the intersection instead of subtracting it."))

    out.append(s("nsx-set-m1-s04",
        "How many subsets of a 9-element set have an even number of elements?",
        2 ** 8,
        "Exactly half of all subsets of a non-empty set have even size — including the empty set.",
        "There are 2⁹ = 512 subsets; half of them, 256, are even-sized.",
        "2ⁿ⁻¹ = 256.",
        "255 excludes the empty set, which is even-sized (zero elements)."))

    out.append(s("nsx-set-m1-s05",
        "A survey of 200 students: 120 use a phone, 90 use a tablet, 40 use both. How many use neither?",
        200 - (120 + 90 - 40),
        "Neither equals total minus the union.",
        "Union = 120 + 90 − 40 = 170, so 200 − 170 = 30.",
        "200 − 170 = 30.",
        "70 comes from adding the two counts without the overlap correction."))

    return out


# --------------------------------------------------------------------------- #
# Set 6 — primes, factorisation structure and units
# --------------------------------------------------------------------------- #

def primes():
    q, s = _mk()
    out = []

    def isprime(n):
        if n < 2:
            return False
        return all(n % d for d in range(2, int(n ** 0.5) + 1))

    def divisor_count(n):
        return sum(n % d == 0 for d in range(1, n + 1))

    least24 = next(n for n in range(72, 10000, 72) if divisor_count(n) == 24)
    out.append(q("nsx-pri-m1-q01",
        "A number N has exactly 24 positive divisors and is divisible by 72. What is the least possible N?",
        least24, 648, 864, 1944,
        "The divisibility condition restricts N to multiples of 72; test their exponent patterns in increasing order.",
        "The multiples below 360 have 12, 15, 16 and 18 divisors respectively: 72, 144, 216 and 288. The next multiple, 360=2³·3²·5, has 4·3·2=24 divisors.",
        "Check only the increasing multiples of 72 until the divisor count reaches 24.",
        "Increasing a prime exponent does not increase the divisor count by a fixed amount; use the factorisation formula."))

    restricted = sum(1 for a in range(4, 11) for b in range(2, 6)
                     if not (a >= 8 and b >= 4))
    out.append(q("nsx-pri-m1-q02",
        "How many positive divisors of 2¹⁰·3⁵ are divisible by 2⁴·3² but not by 2⁸·3⁴?",
        restricted, 18, 20, 24,
        "Translate divisibility into lower bounds on the prime exponents of a divisor.",
        "A divisor is 2ᵃ3ᵇ with 4≤a≤10 and 2≤b≤5: 7·4=28 choices. Excluding those with a≥8 and b≥4 removes 3·2=6, leaving 22.",
        "Count the allowed exponent rectangle, then subtract its upper-right excluded block.",
        "Counting the excluded block as 3+2 instead of 3·2 is the main trap."))

    exponent_pairs = [(a, b) for a in range(1, 20) for b in range(1, 20)
                      if (2*a + 1) * (2*b + 1) == 45]
    greatest_tau = max((a + 1) * (b + 1) for a, b in exponent_pairs)
    out.append(q("nsx-pri-m1-q03",
        "A positive integer N has exactly two distinct prime factors. If N² has 45 positive divisors, what is the greatest possible number of positive divisors of N?",
        greatest_tau, 12, 15, 18,
        "If N=pᵃqᵇ, then d(N²)=(2a+1)(2b+1).",
        "The factor pairs of 45 with both factors at least 3 are 3·15 and 5·9. They give exponent pairs (1,7) and (2,4), up to order. Thus d(N) is 16 or 15; the greatest is 16.",
        "Factor 45 into odd factors first, then halve each factor-minus-one to recover exponents.",
        "The divisor count of N² is not twice the divisor count of N; use its own exponent formula."))

    four_divisors = sum(divisor_count(n) == 4 for n in range(1, 101))
    out.append(q("nsx-pri-m1-q04",
        "How many positive integers not exceeding 100 have exactly four positive divisors?",
        four_divisors, 28, 30, 34,
        "The exponent patterns for four divisors are p³ and pq for distinct primes.",
        "There are two prime cubes (8, 27) and 30 semiprimes pq≤100 with p<q. Total: 32.",
        "Count prime cubes separately, then count semiprimes by their smaller prime factor.",
        "The square of a prime has three divisors, not four."))

    twin = [(p, p + 2) for p in range(2, 49)
            if isprime(p) and isprime(p + 2)]
    out.append(q("nsx-pri-m1-q05",
        "How many pairs of twin primes are there below 50?",
        len(twin), 5, 7, 4,
        "Twin primes differ by 2; both members must be prime.",
        "(3,5), (5,7), (11,13), (17,19), (29,31), (41,43) — six pairs.",
        "List primes ending in 1/3, 7/9 or 9/1 pairs and check each.",
        "5 misses (5,7), which is easy to overlook because 5 is the only prime ending in 5. 7 incorrectly includes (2,4) or (47,49)."))

    out.append(q("nsx-pri-m1-q06",
        "What is the smallest number with exactly four distinct prime factors?",
        210, 30, 2310, 120,
        "Multiply the four smallest distinct primes for the minimum.",
        "2 × 3 × 5 × 7 = 210.",
        "Never reuse a prime: the product of the smallest four distinct primes is the answer.",
        "30 has only three distinct prime factors. 2310 uses five. 120 has only three (2, 3, 5)."))

    restricted12 = sum(1 for a in range(2, 6) for b in range(1, 5)
                       for c in range(3))
    out.append(q("nsx-pri-m1-q07",
        "How many positive divisors of 2⁵·3⁴·5² are divisible by 12?",
        restricted12, 36, 42, 54,
        "A divisor is divisible by 12=2²·3 only if its exponents of 2 and 3 meet both lower bounds.",
        "The exponent choices are 2–5 for 2 (4 choices), 1–4 for 3 (4 choices), and 0–2 for 5 (3 choices). Thus there are 4·4·3=48 divisors.",
        "Count choices independently for each prime; divisibility by 12 fixes only the 2- and 3-exponents.",
        "Requiring exactly 2²·3¹ would count only one exponent pair; divisibility permits larger exponents."))

    out.append(q("nsx-pri-m1-q08",
        "How many divisors of 2³ · 3² · 5 are composite?",
        20, 23, 21, 18,
        "Total divisors minus the divisors that are 1 or prime.",
        "Total divisors (3+1)(2+1)(1+1) = 24. The prime divisors are 2, 3 and 5 (three of them), and 1 is neither composite nor prime. So composite divisors = 24 − 1 − 3 = 20.",
        "24 − 4 = 20: subtract 1 and the three primes.",
        "23 subtracts only 1 and keeps the primes. 21 subtracts 1 and only two primes, and 18 double-subtracts."))

    out.append(q("nsx-pri-m1-q09",
        "Which of these numbers is prime?",
        "101", "91", "87", "119",
        "Test divisibility by every prime up to the number's square root.",
        "91 = 7 × 13; 87 = 3 × 29; 119 = 7 × 17. Only 101 has no factor up to 10, so it is prime.",
        "Three of the four are products of two primes just above 10 — a classic distractor set.",
        "91 looks prime but is 7 × 13, the most-missed composite below 100."))

    least15 = next(n for n in range(1, 1000) if divisor_count(n) == 15)
    out.append(q("nsx-pri-m1-q10",
        "What is the least positive integer with exactly 15 positive divisors?",
        least15, 108, 180, 216,
        "The exponent pattern for 15 divisors is either 14 or 4 and 2.",
        "Assign exponents 4 and 2 to the two smallest primes: 2⁴·3²=144, which has (4+1)(2+1)=15 divisors. A single prime to exponent 14 is larger.",
        "For a minimum, assign the larger exponent to the smaller prime.",
        "The number 108 has 12 divisors; check that the exponent-plus-one factors multiply to 15."))

    out.append(q("nsx-pri-m1-q11",
        "The number 2310 is the product of five consecutive primes. What is the smallest prime not dividing it?",
        13, 11, 7, 17,
        "The five primes are 2, 3, 5, 7 and 11, so the next one is the answer.",
        "2 × 3 × 5 × 7 × 11 = 2310, and the next prime after 11 is 13.",
        "2310 = 11!/8! and the largest prime in it is 11, so the smallest missing prime is 13.",
        "11 is already a factor. 17 is the second missing prime."))

    out.append(q("nsx-pri-m1-q12",
        "How many positive integers below 20 are coprime to 20?",
        8, 9, 10, 12,
        "Coprime to 20 means odd and not a multiple of 5; equivalently count φ(20).",
        "φ(20) = 20 × (1 − 1/2) × (1 − 1/5) = 8. The numbers are 1, 3, 7, 9, 11, 13, 17, 19.",
        "Half are odd (10) and two of those are divisible by 5, leaving 8.",
        "9 includes 5, which shares a factor with 20. 10 counts only the odd numbers."))

    out.append(q("nsx-pri-m1-q13",
        "N is the smallest positive integer with exactly 12 divisors. What is N?",
        60, 72, 48, 96,
        "d(N) = 12 arises from patterns (11), (5,1), (3,2) and (2,1,1); the smallest comes from (2,1,1).",
        "Pattern (2,1,1) gives 2²·3·5 = 60 with 3 × 2 × 2 = 12 divisors. Compare (3,2): 2³·3² = 72; (5,1): 2⁵·3 = 96. So 60 is smallest.",
        "Assign exponents in descending order to ascending primes: 2², 3¹, 5¹.",
        "72 is a common answer but larger. 48 = 2⁴·3 has only 10 divisors."))

    out.append(q("nsx-pri-m1-q14",
        "What is the exponent of 2 in the prime factorisation of 300! ?",
        sum(300 // 2 ** k for k in range(1, 9)), 295, 150, 148,
        "Legendre's formula for the exponent of 2 in a factorial.",
        "150 + 75 + 37 + 18 + 9 + 4 + 2 + 1 = 296.",
        "Keep halving and summing; stop when the quotient hits 0.",
        "150 is only ⌊300/2⌋. 295 is the classic off-by-one from omitting the final 1, and 148 assumes 300 has an odd exponent of 2."))

    out.append(q("nsx-pri-m1-q15",
        "The exponent of 7 in 100! is 16. What is the exponent of 7 in 200! ?",
        32, 28, 33, 30,
        "Use Legendre's formula on 200 rather than doubling the 100! result.",
        "⌊200/7⌋ = 28, ⌊200/49⌋ = 4, ⌊200/343⌋ = 0. Total 32.",
        "28 + 4 = 32, because 49 and its multiples contribute an extra 7 each.",
        "28 stops after one division and is the most common wrong answer here."))

    out.append(q("nsx-pri-m1-q16",
        "Which of the following is a perfect square?",
        "2⁵⁰ · 3⁴⁰", "2⁵¹ · 3⁴⁰", "2⁵⁰ · 3⁴¹", "2⁵¹ · 3⁴¹",
        "A number is a perfect square exactly when every exponent in its prime factorisation is even.",
        "Only 2⁵⁰ · 3⁴⁰ has both exponents even, so it equals (2²⁵ · 3²⁰)². The other three each contain at least one odd exponent.",
        "Scan for odd exponents; the first option where all are even wins.",
        "2⁵⁰ · 3⁴¹ looks square-ish because 50 is even, but one odd exponent is enough to destroy perfect-square status."))

    three_divisors = sum(divisor_count(n) == 3 for n in range(1, 101))
    out.append(q("nsx-pri-m1-q17",
        "How many positive integers not exceeding 100 have exactly three positive divisors?",
        three_divisors, 2, 3, 5,
        "An integer has exactly three divisors only when it is the square of a prime.",
        "The prime squares not exceeding 100 are 2², 3², 5² and 7²: four integers.",
        "Translate the divisor-count condition to p², then bound p by √100.",
        "The square 1 is not included: it has only one positive divisor."))

    out.append(q("nsx-pri-m1-q18",
        "What is the smallest positive integer that has exactly three divisors?",
        4, 9, 8, 6,
        "d(n) = 3 requires the shape p², since 3 is prime.",
        "The smallest p² is 2² = 4, whose divisors are 1, 2 and 4.",
        "Three divisors means a prime square; take the smallest prime.",
        "9 is also p² but larger. 8 has four divisors, and 6 has four as well."))

    out.append(q("nsx-pri-m1-q19",
        "If p and q are distinct primes, how many positive divisors does p³q² have?",
        12, 6, 10, 36,
        "Multiplicative divisor count: (3+1)(2+1).",
        "The exponents allow 4 choices for p and 3 for q, giving 12 divisors.",
        "(3+1)(2+1) = 12, and no further information about p and q is needed.",
        "6 adds the exponents instead of incrementing them. 36 squares one of them."))

    remainder = (pow(7, 2026, 13) + pow(3, 2026, 13)) % 13
    out.append(q("nsx-pri-m1-q20",
        "What is the remainder when 7²⁰²⁶ + 3²⁰²⁶ is divided by 13?",
        remainder, 3, 5, 11,
        "Reduce the exponent modulo 12 using Fermat’s little theorem.",
        "2026≡10 (mod 12). Repeated squaring gives 7¹⁰≡4 and 3¹⁰≡3 (mod 13), so the sum has remainder 7.",
        "The nonzero powers modulo 13 repeat every 12; reduce before computing.",
        "The individual remainders must be added and reduced modulo 13; do not add their exponents."))

    out.append(s("nsx-pri-m1-s01",
        "How many primes are there between 20 and 40?",
        len([p for p in range(21, 40) if isprime(p)]),
        "List and test each candidate against primes up to 6.",
        "23, 29, 31 and 37 — four primes.",
        "Check only divisibility by 2, 3 and 5.",
        "5 slips 21 = 3 × 7 or 33 = 3 × 11 in."))

    out.append(s("nsx-pri-m1-s02",
        "What is the smallest positive integer with exactly 8 divisors?",
        24,
        "d(n) = 8 arises from (7), (3,1) and (1,1,1); compare the smallest of each.",
        "2⁷ = 128; 2³·3 = 24; 2·3·5 = 30. The smallest is 24.",
        "Assign the largest exponent to 2 first, then compare.",
        "30 uses three distinct primes and is larger than 24."))

    out.append(s("nsx-pri-m1-s03",
        "What is the largest prime factor of 2¹⁰ − 1?",
        31,
        "2¹⁰ − 1 = (2⁵ − 1)(2⁵ + 1) = 31 × 33.",
        "2¹⁰ − 1 = 1023 = 31 × 33 = 31 × 3 × 11, so the largest prime factor is 31.",
        "Factor by the difference of squares first.",
        "11 is the largest factor of 33 but not of 1023."))

    out.append(s("nsx-pri-m1-s04",
        "How many prime numbers are there between 40 and 60?",
        len([p for p in range(41, 60) if isprime(p)]),
        "Test each candidate against 2, 3, 5 and 7.",
        "41, 43, 47, 53 and 59 — five primes.",
        "Only numbers ending in 1, 3, 7 or 9 survive the first filter.",
        "6 usually adds 49 = 7² or 51 = 3 × 17."))

    out.append(s("nsx-pri-m1-s05",
        "What is the sum of all prime factors of 180, counted with multiplicity?",
        2 + 2 + 3 + 3 + 5,
        "Factorise fully, then add every prime including repeats.",
        "180 = 2² · 3² · 5, so the sum is 2 + 2 + 3 + 3 + 5 = 15.",
        "Read the exponents as repeats: two 2s, two 3s, one 5.",
        "10 counts each distinct prime once, ignoring the squares."))

    return out


SETS_5 = [
    {
        "id": "topic-qa-ns-set",
        "title": "Sets, Venn & Inclusion–Exclusion",
        "subtitle": "Two and three-set counting, power-set cardinality and survey puzzles",
        "durationMin": 45,
        "note": "Mixed: two and three-set inclusion–exclusion, neither-groups, exactly-one regions, subset counting including no-consecutive families and constrained subsets.",
        "items": sets,
    },
    {
        "id": "topic-qa-ns-prime",
        "title": "Primes, Factorisation Structure & Units",
        "subtitle": "Prime counting, Legendre exponents and divisor-shape reasoning",
        "durationMin": 45,
        "note": "Mixed: prime counting in ranges, twin primes, largest prime factors, Legendre exponents, reciprocal divisor shapes and coprimality counting.",
        "items": primes,
    },
]
