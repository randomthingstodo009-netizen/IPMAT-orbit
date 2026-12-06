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
        id="fl3-sa-01", section="qa-sa", qtype="sa", topic="Number System — Counting",
        difficulty="Hard",
        prompt=(
            "How many positive integers n below 1000 are divisible by 6 but not by 10?"
        ),
        answerText="133",
        explanation=(
            "Multiples of 6 below 1000: 6, 12, ..., 996, which is 996/6 = 166 of them.\n"
            "Multiples of both 6 and 10 are multiples of lcm(6, 10) = 30: 30, 60, ..., 990, which is "
            "990/30 = 33 of them.\n"
            "So 166 - 33 = 133 are divisible by 6 and not by 10.\n"
            "Answer: 133."
        ),
        shortcut=(
            "Count the multiples of the lcm once and subtract, rather than testing the condition "
            "number by number."
        ),
        trap=(
            "Subtracting the multiples of 10 rather than the multiples of 30. A number divisible by "
            "both is divisible by their lcm, not by both factors counted separately."
        ),
    ),

    dict(
        id="fl3-sa-02", section="qa-sa", qtype="sa", topic="Number System — Remainders",
        difficulty="Hard",
        prompt=(
            "The smallest positive integer n that leaves a remainder of 7 when divided by 12 and a "
            "remainder of 13 when divided by 18 is"
        ),
        answerText="31",
        explanation=(
            "A solution needs the two conditions to agree modulo the gcd of 12 and 18, which is 6: "
            "7 = 1 (mod 6) and 13 = 1 (mod 6), so a solution exists.\n"
            "The solutions of n = 13 (mod 18) are 13, 31, 49, ...; test them against n = 7 (mod 12). "
            "13 = 1 (mod 12) fails, and 31 = 2 x 12 + 7 succeeds.\n"
            "By the Chinese remainder theorem the solutions then repeat every lcm(12, 18) = 36, so 31 "
            "is the smallest.\n"
            "Answer: 31."
        ),
        shortcut=(
            "List the residues of the larger modulus in increasing order and test each against the "
            "smaller one; by the CRT you never need more than gcd(12, 18) = 6 candidates."
        ),
        trap=(
            "Answering 13, the first number that fits the modulus-18 condition, without testing it "
            "against the modulus-12 condition. There is no solution at all unless the two residues "
            "agree modulo the gcd."
        ),
    ),

    dict(
        id="fl3-sa-03", section="qa-sa", qtype="sa", topic="Geometry — Circles",
        difficulty="Hard",
        prompt=(
            "A chord of a circle is 48 cm long and its distance from the centre is 7 cm. The radius of "
            "the circle, in cm, is"
        ),
        answerText="25",
        explanation=(
            "The perpendicular from the centre bisects the chord, so the chord gives a half-chord of "
            "24 cm.\n"
            "That half-chord, the distance 7 cm and the radius r form a right triangle with r as the "
            "hypotenuse: r² = 24² + 7² = 576 + 49 = 625, so r = 25.\n"
            "Answer: 25."
        ),
        shortcut=(
            "24 and 7 are two legs of the 7-24-25 triple, so the radius is 25 without any square "
            "roots. Recognising scaled triples saves the arithmetic."
        ),
        trap=(
            "Using the full chord 48 as the leg, which gives r² = 48² + 7² = 2353 and no clean answer. "
            "The perpendicular from the centre always bisects the chord."
        ),
    ),

    dict(
        id="fl3-sa-04", section="qa-sa", qtype="sa", topic="Number System — Digits",
        difficulty="Hard",
        prompt=(
            "How many four-digit numbers use only the digits 1, 2 and 3, allow repetition, and have no "
            "two adjacent digits equal?"
        ),
        answerText="24",
        explanation=(
            "The first digit can be any of the three, so there are 3 choices for it.\n"
            "Each later digit cannot repeat the one before it, which leaves 2 choices each time.\n"
            "Three further positions give 2 x 2 x 2 = 8 possibilities, so the total is 3 x 8 = 24.\n"
            "Answer: 24."
        ),
        shortcut=(
            "Under a no-repeat-neighbours rule the choice count is constant after the first position, "
            "so the answer is (choices for first) x (choices - 1) raised to the remaining positions."
        ),
        trap=(
            "Counting 3⁴ = 81 by forgetting the adjacency rule, or starting the product at 3 and "
            "losing one factor."
        ),
    ),

    dict(
        id="fl3-sa-05", section="qa-sa", qtype="sa", topic="Inequalities",
        difficulty="Hard",
        prompt=(
            "The number of integers n satisfying (n² - 7n + 10)(n² - 11n + 30) < 0 is"
        ),
        answerText="2",
        explanation=(
            "Factor both quadratics: n² - 7n + 10 = (n - 2)(n - 5) and n² - 11n + 30 = (n - 5)(n - 6).\n"
            "The product is (n - 2)(n - 5)² (n - 6).\n"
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
            "After three operations the milk is 64 x (3/4)³ = 64 x 27/64 = 27 litres.\n"
            "Check it operation by operation: 64 -> 48 -> 36 -> 27.\n"
            "Answer: 27."
        ),
        shortcut=(
            "For repeated draw-and-replace with a fixed fraction, milk left = initial x (1 - f)ⁿ, where "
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
            "tr(A) + tr(ABC/2) + tr(A(BC)²/4) + tr(A(BC)³/8) + ... to infinity equals"
        ),
        answerText="10",
        explanation=(
            "First compute BC = [[2, 1], [3, 2]] x [[2, -1], [-3, 2]] = [[4 - 3, -2 + 2], [6 - 6, -3 + 4]] = [[1, 0], [0, 1]].\n"
            "So BC is the identity matrix, and (BC)ᵏ = I for every k.\n"
            "The series collapses to tr(A) + tr(A)/2 + tr(A)/4 + tr(A)/8 + ... = tr(A)(1 + 1/2 + 1/4 + ...) = 2 tr(A).\n"
            "Here tr(A) = 3 + 2 = 5, so the sum is 10.\n"
            "Answer: 10."
        ),
        shortcut=(
            "Multiply B and C before anything else. If the product is a scalar multiple of the identity, "
            "every higher power is trivial and the series is geometric."
        ),
        trap=(
            "Summing the traces as if (BC)ᵏ had to be computed term by term, which is impossible to do "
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
        id="fl3-sa-11", section="qa-sa", qtype="sa", topic="Algebra — Quadratics",
        difficulty="Hard",
        prompt=(
            "The equation x² - 9x + 20 = 0 and the equation x² - bx + 12 = 0 share exactly one root, "
            "and b is positive. The smallest possible value of b is"
        ),
        answerText="7",
        explanation=(
            "x² - 9x + 20 factors as (x - 4)(x - 5), so the shared root is 4 or 5.\n"
            "If 4 is a root of x² - bx + 12, then 16 - 4b + 12 = 0, so b = 7.\n"
            "If 5 is a root, then 25 - 5b + 12 = 0, so b = 37/5 = 7.4.\n"
            "Both are positive, and 7 < 7.4, so the smallest possible value is 7.\n"
            "Answer: 7."
        ),
        shortcut=(
            "Factor the equation whose roots are visible, then substitute each root into the second "
            "equation. Two roots give two candidates and no quadratic formula is needed."
        ),
        trap=(
            "Stopping at the first root you try. The other shared root gives a larger b here, and "
            "'smallest' is a strict comparison of the two candidates, not of their integer parts."
        ),
    ),

    dict(
        id="fl3-sa-12", section="qa-sa", qtype="sa", topic="Number System — Powers",
        difficulty="Hard",
        prompt=(
            "The last three digits of 7¹⁰³ - 3¹⁰³ are xyz. Then x + y + z equals"
        ),
        answerText="10",
        explanation=(
            "Work modulo 1000 = 8 x 125.\n"
            "Modulo 8: 7 is odd, so 7¹⁰³ = 7 = -1 (mod 8) since 7² = 49 = 1 (mod 8) and 103 is odd. "
            "Likewise 3¹⁰³: 3² = 9 = 1 (mod 8), so 3¹⁰³ = 3 (mod 8). The difference is -1 - 3 = -4 = 4 (mod 8).\n"
            "Modulo 125: the powers of 7 modulo 125 repeat with period 100 (Euler's theorem, "
            "since 7 and 125 are coprime). So 7¹⁰³ = 7³ = 343 = 93 (mod 125), because 343 - 250 = 93.\n"
            "The powers of 3 modulo 125 also repeat with period 100, so 3¹⁰³ = 3³ = 27 (mod 125).\n"
            "The difference is 93 - 27 = 66 (mod 125).\n"
            "Now find N with N = 66 (mod 125) and N = 4 (mod 8). The candidates are 66, 191, 316, 441, ... "
            "and 316 = 39 x 8 + 4, so N = 316.\n"
            "Check by direct computation: 7¹⁰³ - 3¹⁰³ ends in 316.\n"
            "So x + y + z = 3 + 1 + 6 = 10.\n"
            "Answer: 10."
        ),
        shortcut=(
            "Split 1000 into coprime parts (8 and 125), find the residue of each, then recombine with "
            "the Chinese remainder theorem."
        ),
        trap=(
            "Working modulo 1000 directly by spotting a cycle in the last three digits of 7ⁿ and "
            "3ⁿ separately, then subtracting the two cycles. They have different lengths, so the "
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
            "log_b a = 3/2 means a = b raised to (3/2), so a² = b³. For a and b to be integers with the smallest "
            "such pair, b must be a perfect square: b = 4 gives a = 4 raised to (3/2) = 8.\n"
            "log_d c = 4/5 means c = d raised to (4/5), so c⁵ = d⁴, which needs d to be a fifth power: d = 32 "
            "gives c = 32 raised to (4/5) = 16.\n"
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
            "Let M be the matrix with rows (1, 1, 1), (a, b, c) and (a², b², c²), where a, b, c are "
            "real numbers with a + b + c = 0 and abc not equal to 0. If det M = 0, the maximum possible "
            "value of (a² + b²)/c² is"
        ),
        answerText="5",
        explanation=(
            "This is a Vandermonde matrix, so det M = (b - a)(c - a)(c - b).\n"
            "det M = 0 exactly when two of a, b, c are equal.\n"
            "Case a = b: then c = -2a, and (a² + b²)/c² = 2a²/4a² = 1/2.\n"
            "Case a = c: then b = -2a, and (a² + b²)/c² = (a² + 4a²)/a² = 5.\n"
            "Case b = c: then a = -2b, and (a² + b²)/c² = (4b² + b²)/b² = 5.\n"
            "The maximum is therefore 5.\n"
            "Answer: 5."
        ),
        shortcut=(
            "Rows of the form 1, x, x² form a Vandermonde matrix, whose determinant is the product of "
            "all pairwise differences — so singularity just means two variables coincide."
        ),
        trap=(
            "Expanding the determinant by hand and losing track of which pair is equal; only the "
            "case analysis above shows that two of the three cases give 5 and one gives 1/2."
        ),
    ),
]
