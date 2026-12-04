"""Paper 03 — Quantitative Ability, short answer (15).

Every item here was written after reading the 2026 paper and the IMS all-India
mock, and mirrors what those papers actually ask: multi-case counting, sign
analysis with a modulus, a series that must be recognised as geometric, and
arithmetic that has to be worked in the right order. Each key was computed by
/tmp/p3_keys.py and the working is repeated inside the explanation.

No key is a negative number or a ratio: the exam's number pad types digits only.
"""
from __future__ import annotations

ITEMS = [
    dict(
        id="fl3-sa-01", section="qa-sa", qtype="sa", topic="Progressions",
        difficulty="Hard",
        prompt=(
            "S is an arithmetic progression whose first term is either 108 or 146, and whose common "
            "difference is an even integer less than 10. If the 162 is a term of S, the number of "
            "possible distinct positions at which 162 can occur is"
        ),
        answerText="5",
        explanation=(
            "With first term a, the term 162 sits at position n where (n - 1)d = 162 - a.\n"
            "For a = 108 this needs (n - 1)d = 54; for a = 146 it needs (n - 1)d = 16.\n"
            "The common difference is even and below 10, so d is 2, 4, 6 or 8.\n"
            "a = 108: 54 is divisible by 2 and 6 only, giving n - 1 = 27 or 9, so n = 28 or 10.\n"
            "a = 146: 16 is divisible by 2, 4 and 8, giving n - 1 = 8, 4 or 2, so n = 9, 5 or 3.\n"
            "The distinct values of n are 3, 5, 9, 10, 28, which is five values.\n"
            "Answer: 5."
        ),
        shortcut=(
            "A term sits at a valid position exactly when (162 - a) has an even divisor below 10; "
            "count those divisors rather than the progresses."
        ),
        trap=(
            "Counting eleven positions instead of five by treating each (a, d) pair as a separate "
            "position, when a = 108 with d = 6 gives n = 10 and a = 146 with d = 2 gives n = 9 — "
            "distinct pairs can still collide on n, and duplicates must be dropped."
        ),
    ),
    dict(
        id="fl3-sa-02", section="qa-sa", qtype="sa", topic="Number System — Remainders",
        difficulty="Hard",
        prompt=(
            "The remainder when 3^101 + 3^99 is divided by 7 is"
        ),
        answerText="4",
        explanation=(
            "Work modulo 7. The powers of 3 cycle with period 6: 3, 2, 6, 4, 5, 1, then repeats.\n"
            "101 = 6 x 16 + 5, so 3^101 = (3^6)^16 x 3^5 = 1 x 3^5. And 3^5 = 243 = 34 x 7 + 5, so 3^101 = 5 (mod 7).\n"
            "99 = 6 x 16 + 3, so 3^99 = 3^3 = 27 = 3 x 7 + 6, so 3^99 = 6 (mod 7).\n"
            "The sum is 5 + 6 = 11 = 7 + 4, so the remainder is 4.\n"
            "Answer: 4."
        ),
        shortcut="Find the cycle length of 3 modulo 7 (it is 6), then reduce the exponents modulo 6.",
        trap=(
            "Reducing the exponents modulo 7 instead of modulo 6, the cycle length. The exponents "
            "live on a cycle of six, not seven."
        ),
    ),
    dict(
        id="fl3-sa-03", section="qa-sa", qtype="sa", topic="Geometry — Circles",
        difficulty="Hard",
        prompt=(
            "ABCD is a cyclic quadrilateral with AB = 13, BC = 84, CD = 36 and AC = 85. Then AD equals"
        ),
        answerText="77",
        explanation=(
            "In triangle ABC, AB^2 + BC^2 = 169 + 7056 = 7225 = 85^2 = AC^2, so angle ABC is 90 degrees.\n"
            "A right angle standing on the chord AC means AC is a diameter of the circle.\n"
            "Then angle ADC also stands on that diameter, so angle ADC is 90 degrees as well, and "
            "triangle ADC is right-angled at D with hypotenuse AC = 85 and leg CD = 36.\n"
            "So AD^2 = 85^2 - 36^2 = 7225 - 1296 = 5929, and AD = 77.\n"
            "Answer: 77."
        ),
        shortcut=(
            "Spot the Pythagorean triple 13-84-85: a right angle on a chord turns that chord into a "
            "diameter, which makes the opposite angle right too. Then use the 36-77-85 triple."
        ),
        trap=(
            "Assuming AD = BC or reconstructing the quadrilateral from the side lengths alone, when "
            "the only thing that fixes AD is the second right angle at D."
        ),
    ),
    dict(
        id="fl3-sa-04", section="qa-sa", qtype="sa", topic="Permutations and Combinations",
        difficulty="Hard",
        prompt=(
            "Three distinct integers are chosen from the set {1, 2, 3, ..., 10}. The number of choices "
            "whose product is divisible by 4 is"
        ),
        answerText="80",
        explanation=(
            "There are C(10, 3) = 120 selections in all. Count the complement: products NOT divisible by 4.\n"
            "A product fails to be divisible by 4 exactly when the total power of 2 in it is 0 or 1.\n"
            "Power 0 means all three numbers are odd: C(5, 3) = 10 selections from {1, 3, 5, 7, 9}.\n"
            "Power 1 means exactly one number carries a single factor of 2 and the other two are odd. "
            "The numbers with exactly one factor of 2 are 2, 6, 10, so there are 3 ways to pick that "
            "one, and C(5, 2) = 10 ways to pick the two odds: 3 x 10 = 30 selections.\n"
            "(Picking 4 or 8 would already give a power of at least 2, so those never appear here.)\n"
            "The complement is 10 + 30 = 40, so the answer is 120 - 40 = 80.\n"
            "Answer: 80."
        ),
        shortcut="Count the complement: divisible by 4 fails only when the power of 2 is 0 or 1.",
        trap=(
            "Forgetting that 10 contributes exactly one factor of 2 and lumping it with 4 and 8, which "
            "gives 2 x C(5,2) = 20 instead of 30 and an answer of 90."
        ),
    ),
    dict(
        id="fl3-sa-05", section="qa-sa", qtype="sa", topic="Inequalities",
        difficulty="Hard",
        prompt=(
            "The number of integers n satisfying (n^2 - 7n + 10)(n^2 - 11n + 30) < 0 is"
        ),
        answerText="2",
        explanation=(
            "Factor both quadratics: n^2 - 7n + 10 = (n - 2)(n - 5) and n^2 - 11n + 30 = (n - 5)(n - 6).\n"
            "The product is (n - 2)(n - 5)^2 (n - 6).\n"
            "The squared factor is never negative and is zero at n = 5, so the sign of the product is "
            "the sign of (n - 2)(n - 6) except at n = 5, where the product is 0, not negative.\n"
            "(n - 2)(n - 6) < 0 on the open interval (2, 6), whose integers are 3, 4 and 5 — and 5 must "
            "be removed because the product is exactly 0 there.\n"
            "That leaves n = 3 and n = 4: two values.\n"
            "Answer: 2."
        ),
        shortcut=(
            "Factor, then look for repeated roots. A squared factor never changes the sign, so it can "
            "only ever switch the expression to zero."
        ),
        trap=(
            "Counting 5 as a solution because it lies between 2 and 6, which loses the effect of the "
            "double root and gives 3."
        ),
    ),
    dict(
        id="fl3-sa-06", section="qa-sa", qtype="sa", topic="Mixtures and Alligation",
        difficulty="Hard",
        prompt=(
            "A vessel holds 64 litres of pure milk. 16 litres are drawn out and replaced by water. This "
            "operation is performed a total of three times. The quantity of pure milk left in the vessel, "
            "in litres, is"
        ),
        answerText="27",
        explanation=(
            "Each operation leaves three quarters of the milk behind, because drawing 16 of 64 litres "
            "removes a quarter of whatever milk is present at that moment.\n"
            "After three operations the milk is 64 x (3/4)^3 = 64 x 27/64 = 27 litres.\n"
            "Check it operation by operation: 64 -> 48 -> 36 -> 27.\n"
            "Answer: 27."
        ),
        shortcut=(
            "For repeated draw-and-replace with a fixed fraction, milk left = initial x (1 - f)^n, where "
            "f is the fraction of the vessel drawn each time."
        ),
        trap=(
            "Subtracting 16 litres three times, giving 64 - 48 = 16. The amount removed each round is "
            "always 16 litres of the mixture, so the milk removed shrinks each time — the loss is "
            "geometric, not linear."
        ),
    ),
    dict(
        id="fl3-sa-07", section="qa-sa", qtype="sa", topic="Matrices and Determinants",
        difficulty="Hard",
        prompt=(
            "Let A = [[3, 1], [5, 2]], B = [[2, 1], [3, 2]] and C = [[2, -1], [-3, 2]]. Then "
            "tr(A) + tr(ABC/2) + tr(A(BC)^2/4) + tr(A(BC)^3/8) + ... to infinity equals"
        ),
        answerText="10",
        explanation=(
            "First compute BC = [[2, 1], [3, 2]] x [[2, -1], [-3, 2]] = [[4 - 3, -2 + 2], [6 - 6, -3 + 4]] = [[1, 0], [0, 1]].\n"
            "So BC is the identity matrix, and (BC)^k = I for every k.\n"
            "The series collapses to tr(A) + tr(A)/2 + tr(A)/4 + tr(A)/8 + ... = tr(A)(1 + 1/2 + 1/4 + ...) = 2 tr(A).\n"
            "Here tr(A) = 3 + 2 = 5, so the sum is 10.\n"
            "Answer: 10."
        ),
        shortcut=(
            "Multiply B and C before anything else. If the product is a scalar multiple of the identity, "
            "every higher power is trivial and the series is geometric."
        ),
        trap=(
            "Summing the traces as if (BC)^k had to be computed term by term, which is impossible to do "
            "by hand and unnecessary once BC is seen to be the identity."
        ),
    ),
    dict(
        id="fl3-sa-08", section="qa-sa", qtype="sa", topic="Percentages",
        difficulty="Hard",
        prompt=(
            "Fahrenheit and Celsius readings are related by F = 1.8C + 32. A student notes a temperature "
            "as x degrees Fahrenheit but records it as x degrees Celsius. As a result the recorded "
            "temperature is 125% higher than the true temperature on the Celsius scale. Then x equals"
        ),
        answerText="160",
        explanation=(
            "The true Celsius value is (x - 32)/1.8. The recorded value is x.\n"
            "'125% higher' means the recorded value is 1 + 1.25 = 2.25 times the true value, not 1.25 times.\n"
            "So x = 2.25 (x - 32)/1.8, which gives 1.8x = 2.25x - 72, hence 0.45x = 72 and x = 160.\n"
            "Check: (160 - 32)/1.8 = 128/1.8 = 71.11 degrees Celsius, and 71.11 x 2.25 = 160.\n"
            "Answer: 160."
        ),
        shortcut="'p% higher than' multiplies by (1 + p/100); solve the single linear equation it produces.",
        trap=(
            "Multiplying by 1.25 instead of 2.25. That is the difference between '25% higher' and "
            "'125% higher', and it is the most common error in this style of question."
        ),
    ),
    dict(
        id="fl3-sa-09", section="qa-sa", qtype="sa", topic="Profit and Loss",
        difficulty="Hard",
        prompt=(
            "A shopkeeper buys 4 pens at Rs. 15 each and 6 notebooks at Rs. 40 each. He marks every pen "
            "up by some percentage and marks every notebook up by some percentage, then offers a 20% "
            "discount on the pens and a 25% discount on the notebooks. He makes a profit of 40% on the "
            "pens alone and a total profit of 30% on the whole transaction. The marked price of one "
            "notebook, in rupees, is"
        ),
        answerText="68",
        explanation=(
            "Cost of the pens is 4 x 15 = 60 and cost of the notebooks is 6 x 40 = 240, so the whole "
            "transaction costs 300.\n"
            "Pens sold at 40% profit give 60 x 1.4 = 84.\n"
            "The whole transaction at 30% profit gives 300 x 1.3 = 390, so the notebooks were sold for "
            "390 - 84 = 306.\n"
            "That 306 is after a 25% discount, so the marked price of all six notebooks was "
            "306 / 0.75 = 408, and each notebook was marked at 408 / 6 = 68.\n"
            "Answer: 68."
        ),
        shortcut=(
            "Work in totals, not per item: find the total selling price from the overall profit, "
            "subtract the pens' selling price, then gross up for the discount and divide by the count."
        ),
        trap=(
            "Applying the 30% overall profit to the pens as well, which double-counts the 40% the pens "
            "already earned."
        ),
    ),
    dict(
        id="fl3-sa-10", section="qa-sa", qtype="sa", topic="Time, Speed and Distance",
        difficulty="Medium",
        prompt=(
            "A man cycles from P to Q at 6 km/hr. A second cyclist leaves P 40 minutes later and rides "
            "the same route at 9 km/hr, reaching Q 10 minutes before the first man. The distance from P "
            "to Q, in km, is"
        ),
        answerText="15",
        explanation=(
            "The first man takes d/6 hours and the second d/9 hours.\n"
            "The second leaves 40 minutes later but finishes 10 minutes earlier, so the second man's "
            "riding time is 50 minutes shorter: d/6 - d/9 = 50/60 = 5/6.\n"
            "d/6 - d/9 = (3d - 2d)/18 = d/18, so d/18 = 5/6 and d = 15.\n"
            "Check: the first takes 15/6 = 2 h 30 min, the second takes 15/9 = 1 h 40 min. Starting 40 "
            "minutes later, the second finishes 2h30 - 40 min - 1h40 = 10 minutes early.\n"
            "Answer: 15."
        ),
        shortcut=(
            "When the gap at the start and the gap at the finish are both given, add them: the "
            "difference in travelling time is the start gap plus the finish gap."
        ),
        trap=(
            "Using 40 - 10 = 30 minutes as the difference in travelling time. The later start and the "
            "earlier finish both shorten the second man's riding time, so they add."
        ),
    ),
    dict(
        id="fl3-sa-11", section="qa-sa", qtype="sa", topic="Quadratic Equations",
        difficulty="Hard",
        prompt=(
            "The equations x^2 - 14x + 40 = 0 and x^2 + ax + 60 = 0 have at least one common root. The "
            "minimum possible value of y^2 + 6y - 4a over all real y and all such a is"
        ),
        answerText="55",
        explanation=(
            "x^2 - 14x + 40 = (x - 4)(x - 10), so the common root is 4 or 10.\n"
            "If 4 is a root of the second equation, 16 + 4a + 60 = 0 so a = -19.\n"
            "If 10 is a root, 100 + 10a + 60 = 0 so a = -16.\n"
            "For a fixed a, y^2 + 6y - 4a is a parabola with minimum value -9 - 4a (attained at y = -3).\n"
            "This is smallest when a is largest, so take a = -16, giving -9 + 64 = 55. "
            "With a = -19 the value would be -9 + 76 = 67, which is larger.\n"
            "Answer: 55."
        ),
        shortcut=(
            "A common root must satisfy both equations: substitute each root of the easier one into the "
            "other. Then minimise the quadratic part separately, since y and a are independent."
        ),
        trap=(
            "Taking the smaller a = -19 because it looks like it should give the smaller value. The term "
            "is -4a, so the largest a minimises the expression."
        ),
    ),
    dict(
        id="fl3-sa-12", section="qa-sa", qtype="sa", topic="Number System — Powers",
        difficulty="Hard",
        prompt=(
            "The last three digits of 7^103 - 3^103 are xyz. Then x + y + z equals"
        ),
        answerText="10",
        explanation=(
            "Work modulo 1000 = 8 x 125.\n"
            "Modulo 8: 7 is odd, so 7^103 = 7 = -1 (mod 8) since 7^2 = 49 = 1 (mod 8) and 103 is odd. "
            "Likewise 3^103: 3^2 = 9 = 1 (mod 8), so 3^103 = 3 (mod 8). The difference is -1 - 3 = -4 = 4 (mod 8).\n"
            "Modulo 125: the powers of 7 modulo 125 repeat with period 100 (Euler's theorem, "
            "since 7 and 125 are coprime). So 7^103 = 7^3 = 343 = 93 (mod 125), because 343 - 250 = 93.\n"
            "The powers of 3 modulo 125 also repeat with period 100, so 3^103 = 3^3 = 27 (mod 125).\n"
            "The difference is 93 - 27 = 66 (mod 125).\n"
            "Now find N with N = 66 (mod 125) and N = 4 (mod 8). The candidates are 66, 191, 316, 441, ... "
            "and 316 = 39 x 8 + 4, so N = 316.\n"
            "Check by direct computation: 7^103 - 3^103 ends in 316.\n"
            "So x + y + z = 3 + 1 + 6 = 10.\n"
            "Answer: 10."
        ),
        shortcut=(
            "Split 1000 into coprime parts (8 and 125), find the residue of each, then recombine with "
            "the Chinese remainder theorem."
        ),
        trap=(
            "Working modulo 1000 directly by spotting a cycle in the last three digits of 7^n and "
            "3^n separately, then subtracting the two cycles. They have different lengths, so the "
            "cycle of the difference is not either of them."
        ),
    ),
    dict(
        id="fl3-sa-13", section="qa-sa", qtype="sa", topic="Logarithms",
        difficulty="Hard",
        prompt=(
            "The integers a, b, c, d satisfy log base b of a = 3/2, log base d of c = 4/5, and c - a = 8, "
            "with a, b, c and d all greater than 1. Then |b - d| equals"
        ),
        answerText="28",
        explanation=(
            "log_b a = 3/2 means a = b^(3/2), so a^2 = b^3. For a and b to be integers with the smallest "
            "such pair, b must be a perfect square: b = 4 gives a = 4^(3/2) = 8.\n"
            "log_d c = 4/5 means c = d^(4/5), so c^5 = d^4, which needs d to be a fifth power: d = 32 "
            "gives c = 32^(4/5) = 16.\n"
            "Check the difference: c - a = 16 - 8 = 8, which matches.\n"
            "So |b - d| = |4 - 32| = 28.\n"
            "Answer: 28."
        ),
        shortcut=(
            "A logarithm of the form p/q with p, q coprime forces the base to be a perfect q-th power. "
            "Take q = 2 to make b a square and q = 5 to make d a fifth power."
        ),
        trap=(
            "Reading log base b of a = 3/2 as b = 3/2 and a = 1, or solving for b and d independently of "
            "the condition c - a = 8 that pins the scale."
        ),
    ),
    dict(
        id="fl3-sa-14", section="qa-sa", qtype="sa", topic="Permutations and Combinations",
        difficulty="Hard",
        prompt=(
            "The number of distinct arrangements of the letters of the word EXAMINATION in which no two "
            "vowels are adjacent is"
        ),
        answerText="10800",
        explanation=(
            "EXAMINATION has 11 letters: E, X, A, M, I, N, A, T, I, O, N. The vowels are E, A, I, A, I, O "
            "(six of them, with A twice and I twice) and the consonants are X, M, N, T, N (five, with N twice).\n"
            "Arrange the five consonants first: 5!/2! = 60 ways, because N repeats.\n"
            "Five consonants create six gaps (before the first, between each pair, after the last), and "
            "all six vowels must go into the six gaps to keep them apart — one vowel per gap.\n"
            "Place the six vowels in the six gaps: 6!/(2! x 2!) = 720/4 = 180 ways, because A and I each repeat.\n"
            "Total = 60 x 180 = 10800.\n"
            "Answer: 10800."
        ),
        shortcut=(
            "To separate identical letters, arrange the other letters first and then use the gaps. With "
            "exactly as many gaps as vowels, every gap must be filled."
        ),
        trap=(
            "Forgetting the repeated letters and computing 5! x 6! = 86400, which treats the two As, the "
            "two Is and the two Ns as distinguishable."
        ),
    ),
    dict(
        id="fl3-sa-15", section="qa-sa", qtype="sa", topic="Matrices and Determinants",
        difficulty="Hard",
        prompt=(
            "Let M be the matrix with rows (1, 1, 1), (a, b, c) and (a^2, b^2, c^2), where a, b, c are "
            "real numbers with a + b + c = 0 and abc not equal to 0. If det M = 0, the maximum possible "
            "value of (a^2 + b^2)/c^2 is"
        ),
        answerText="5",
        explanation=(
            "This is a Vandermonde matrix, so det M = (b - a)(c - a)(c - b).\n"
            "det M = 0 exactly when two of a, b, c are equal.\n"
            "Case a = b: then c = -2a, and (a^2 + b^2)/c^2 = 2a^2/4a^2 = 1/2.\n"
            "Case a = c: then b = -2a, and (a^2 + b^2)/c^2 = (a^2 + 4a^2)/a^2 = 5.\n"
            "Case b = c: then a = -2b, and (a^2 + b^2)/c^2 = (4b^2 + b^2)/b^2 = 5.\n"
            "The maximum is therefore 5.\n"
            "Answer: 5."
        ),
        shortcut=(
            "Rows of the form 1, x, x^2 form a Vandermonde matrix, whose determinant is the product of "
            "all pairwise differences — so singularity just means two variables coincide."
        ),
        trap=(
            "Expanding the determinant by hand and losing track of which pair is equal; only the "
            "case analysis above shows that two of the three cases give 5 and one gives 1/2."
        ),
    ),
]
