"""Paper 04 — Quantitative Ability, short answer (15).

Written to the standard recorded in EXAM_PATTERN_INDORE.md: at Indore the hard
work is finding the rule, not doing the arithmetic. Every item here has one
hidden move — a case split, a cycle length, a self-similarity, a cubic whose
roots are given by its coefficients, a repeated factor that must be dropped from
a strict inequality.

Keys were computed by tools/fl4_keys.py before the prose was written, and the
working is repeated inside each explanation.

No key is negative and none is a ratio: the real number pad types digits only.
"""

ITEMS = [
    dict(
        id="fl4-sa-01", section="qa-sa", qtype="sa", topic="Number System — Divisors",
        difficulty="Hard",
        prompt=(
            "The number of positive integers not exceeding 200 that have exactly six positive "
            "divisors is"
        ),
        answerText="27",
        explanation=(
            "A number with exactly six divisors has one of two prime shapes: p^5, or p^2 x q with "
            "p and q distinct primes.\n"
            "Shape p^5: 2^5 = 32 qualifies; 3^5 = 243 is already above 200. That is one number.\n"
            "Shape p^2 x q, counting by the squared prime:\n"
            "p = 2 gives 4q <= 200, so q <= 50 with q an odd prime: 3, 5, 7, 11, 13, 17, 19, 23, 29, "
            "31, 37, 41, 43, 47, which is fourteen.\n"
            "p = 3 gives 9q <= 200, so q <= 22: 2, 5, 7, 11, 13, 17, 19, which is seven.\n"
            "p = 5 gives 25q <= 200, so q <= 8: 2, 3, 7, which is three.\n"
            "p = 7 gives 49q <= 200, so q <= 4: 2, 3, which is two.\n"
            "p = 11 gives 121q <= 200, so q <= 1: nothing.\n"
            "Total: 1 + 14 + 7 + 3 + 2 = 27.\n"
            "Answer: 27."
        ),
        shortcut=(
            "Six divisors means the exponent pattern is either 5, or 2-and-1. Fix the squared prime "
            "first, because it is the one that grows fastest and cuts the search down to one line "
            "per prime."
        ),
        trap=(
            "Forgetting that p and q must be distinct, which would let 2^2 x 2 = 8 and 3^2 x 3 = 27 "
            "in; those have four divisors, not six. Also easy to miss that 32 is the only fifth "
            "power, since 3^5 overshoots 200."
        ),
    ),
    dict(
        id="fl4-sa-02", section="qa-sa", qtype="sa", topic="Combinatorics — Parity",
        difficulty="Hard",
        prompt=(
            "From the integers 1 to 30 inclusive, three distinct numbers are chosen at random. The "
            "number of ways in which the three numbers have an odd sum is"
        ),
        answerText="2030",
        explanation=(
            "There are fifteen odd numbers and fifteen even numbers in the range.\n"
            "A sum of three numbers is odd when an odd number of them are odd: either one odd and "
            "two even, or all three odd.\n"
            "One odd and two even: 15 x C(15, 2) = 15 x 105 = 1575.\n"
            "Three odd: C(15, 3) = 455.\n"
            "Total: 1575 + 455 = 2030.\n"
            "Answer: 2030."
        ),
        shortcut=(
            "Odd sums come from an odd count of odd numbers, so there are exactly two shapes to "
            "count: (1 odd, 2 even) and (3 odd). Count the shapes, not the numbers."
        ),
        trap=(
            "Counting two odd and one even instead: the parity of a sum of three numbers flips with "
            "each odd number, so two odd terms give an even total."
        ),
    ),
    dict(
        id="fl4-sa-03", section="qa-sa", qtype="sa", topic="Number System — Cycles",
        difficulty="Hard",
        prompt=(
            "The last two digits of 3 raised to the power 2026 are"
        ),
        answerText="29",
        explanation=(
            "Work modulo 100 and look for the cycle. 3^4 = 81, 3^8 = 81^2 = 6561, so 3^8 = 61 "
            "(mod 100), and 3^16 = 61^2 = 3721 = 21, then 3^20 = 3^16 x 3^4 = 21 x 81 = 1701 = 1 "
            "(mod 100).\n"
            "So the powers of 3 repeat every 20 steps modulo 100.\n"
            "Now 2026 = 20 x 101 + 6, so 3^2026 = (3^20)^101 x 3^6 = 1 x 729 = 29 (mod 100).\n"
            "Answer: 29."
        ),
        shortcut=(
            "Carmichael's theorem shortens the search: the exponent group modulo 100 has order 20, "
            "so only the exponent's residue modulo 20 matters."
        ),
        trap=(
            "Using a cycle length of 4, which is the period modulo 10 rather than modulo 100. The "
            "last digit cycles with period 4 but the last two digits cycle with period 20."
        ),
    ),
    dict(
        id="fl4-sa-04", section="qa-sa", qtype="sa", topic="Algebra — Infinite Nested Radicals",
        difficulty="Hard",
        prompt=(
            "Let a be the value of sqrt(12 + sqrt(12 + sqrt(12 + ...))) and b the value of "
            "sqrt(12 - sqrt(12 - sqrt(12 - ...))), both continuing without end. Then a - b equals"
        ),
        answerText="1",
        explanation=(
            "Self-similarity: the whole nested root reappears inside itself.\n"
            "For a: a = sqrt(12 + a), so a^2 = 12 + a and a^2 - a - 12 = 0, giving (a - 4)(a + 3) = 0. "
            "A square root is non-negative, so a = 4.\n"
            "For b: b = sqrt(12 - b), so b^2 = 12 - b and b^2 + b - 12 = 0, giving (b + 4)(b - 3) = 0, "
            "so b = 3.\n"
            "Then a - b = 4 - 3 = 1.\n"
            "Answer: 1."
        ),
        shortcut=(
            "Whenever a nested radical repeats itself, set the whole expression equal to the letter "
            "and square. You get a quadratic in one line."
        ),
        trap=(
            "Keeping the negative root of either quadratic. The expression is a square root, so it "
            "cannot be -3 for a or -4 for b; rejecting those roots is the whole reason the answer "
            "is 1 rather than 7."
        ),
    ),
    dict(
        id="fl4-sa-05", section="qa-sa", qtype="sa", topic="Matrices — Determinants",
        difficulty="Hard",
        prompt=(
            "The numbers x, y and z are the three roots of t^3 - 6t^2 + 11t - 6 = 0. The value of "
            "the determinant of the matrix whose rows are (1, 1, 1), (x, y, z) and (x^2, y^2, z^2) is"
        ),
        answerText="2",
        explanation=(
            "This is a Vandermonde determinant, which equals (y - x)(z - x)(z - y).\n"
            "The cubic t^3 - 6t^2 + 11t - 6 factors as (t - 1)(t - 2)(t - 3), since 1 + 2 + 3 = 6, "
            "1x2 + 2x3 + 3x1 = 11 and 1x2x3 = 6. So the roots are 1, 2 and 3 in some order.\n"
            "Take x = 1, y = 2, z = 3: (2 - 1)(3 - 1)(3 - 2) = 1 x 2 x 1 = 2.\n"
            "The sign depends on the order of the roots, but the roots of a cubic have a fixed "
            "ordering once sorted, and with x < y < z every factor is positive.\n"
            "Answer: 2."
        ),
        shortcut=(
            "Recognise the shape as Vandermonde rather than expanding six terms. The coefficients "
            "6, 11, 6 are the elementary symmetric functions of 1, 2, 3, which hands you the roots "
            "without solving anything."
        ),
        trap=(
            "Computing the discriminant of the cubic instead, which is the square of the "
            "determinant. That gives 4 and the question asks for the determinant, so the answer is "
            "its square root."
        ),
    ),
    dict(
        id="fl4-sa-06", section="qa-sa", qtype="sa", topic="Probability — Conditional",
        difficulty="Hard",
        prompt=(
            "A bag holds 5 red and 3 blue marbles. Two marbles are drawn without replacement. Given "
            "that at least one of them is red, the probability that both are red is p/q, where p and "
            "q are coprime positive integers. Then q equals"
        ),
        answerText="5",
        explanation=(
            "There are C(8, 2) = 28 equally likely pairs.\n"
            "Both red: C(5, 2) = 10.\n"
            "At least one red: everything except the C(3, 2) = 3 blue-blue pairs, so 28 - 3 = 25.\n"
            "The conditional probability is 10/25 = 2/5.\n"
            "That is already in lowest terms, so p = 2 and q = 5.\n"
            "Answer: 5."
        ),
        shortcut=(
            "Count the complement for the condition: 'at least one red' is easier as 'not both "
            "blue'. Then divide, and remember to reduce."
        ),
        trap=(
            "Answering with 28 in the denominator, which is the unconditional space. Conditioning on "
            "'at least one red' removes the three blue-blue draws from the denominator, not from the "
            "numerator."
        ),
    ),
    dict(
        id="fl4-sa-07", section="qa-sa", qtype="sa", topic="Time, Speed and Distance — Circular",
        difficulty="Medium",
        prompt=(
            "Two runners start together from the same point on a 400-metre circular track and run in "
            "the same direction at 5 m/s and 3 m/s. The number of times they are together again at "
            "the starting point, within 20 minutes and excluding the start, is"
        ),
        answerText="6",
        explanation=(
            "They are together whenever the faster runner has gained a whole number of laps: "
            "2t = 400k, so t = 200k seconds.\n"
            "That is every 200 seconds, that is every 3 minutes 20 seconds.\n"
            "In 20 minutes = 1200 seconds there are 1200 / 200 = 6 such moments, at k = 1 to 6.\n"
            "Answer: 6."
        ),
        shortcut=(
            "Two bodies on a circle in the same direction coincide every (circumference / relative "
            "speed) seconds. Divide the total time by that interval."
        ),
        trap=(
            "Using the faster runner's own lap time of 80 seconds, which counts passes of the "
            "starting point rather than meetings between the two runners."
        ),
    ),
    dict(
        id="fl4-sa-08", section="qa-sa", qtype="sa", topic="Inequalities — Sign Analysis",
        difficulty="Hard",
        prompt=(
            "The number of integers n for which (n - 4)^2 (n + 3)(n - 9) < 0 is"
        ),
        answerText="10",
        explanation=(
            "The squared factor is never negative, so it cannot change the sign of the product. It "
            "can, however, make the product zero, and the inequality is strict.\n"
            "So the product is negative exactly when (n + 3)(n - 9) < 0, that is -3 < n < 9, and "
            "additionally n is not 4.\n"
            "The integers strictly between -3 and 9 are -2, -1, 0, 1, 2, 3, 4, 5, 6, 7, 8, which is "
            "eleven integers.\n"
            "Removing n = 4, where the product equals zero, leaves ten.\n"
            "Answer: 10."
        ),
        shortcut=(
            "A repeated even-power factor controls only where the expression vanishes, never where "
            "it changes sign. Find the interval from the odd factors, then delete the root of the "
            "even one."
        ),
        trap=(
            "Leaving n = 4 in and answering 11. At n = 4 the product is zero, not negative, and the "
            "inequality is strict."
        ),
    ),
    dict(
        id="fl4-sa-09", section="qa-sa", qtype="sa", topic="Logarithms",
        difficulty="Medium",
        prompt=(
            "If log base 2 of x, plus log base 4 of x, plus log base 8 of x, equals 11, and x is "
            "positive, then x equals"
        ),
        answerText="64",
        explanation=(
            "Put every term over the same base 2. log_4 x = (log_2 x)/2 and log_8 x = (log_2 x)/3.\n"
            "Writing L = log_2 x, the equation becomes L + L/2 + L/3 = 11, so (11/6)L = 11 and "
            "L = 6.\n"
            "Then x = 2^6 = 64. Check: 6 + 3 + 2 = 11.\n"
            "Answer: 64."
        ),
        shortcut=(
            "Convert all three logs to the smallest base, factor out log_2 x, and the coefficient "
            "1 + 1/2 + 1/3 does the rest."
        ),
        trap=(
            "Adding the bases 2 + 4 + 8 and concluding something about x^14. Bases do not add; only "
            "logs of the same base add, and the conversion has to happen first."
        ),
    ),
    dict(
        id="fl4-sa-10", section="qa-sa", qtype="sa", topic="Number System — Factorials",
        difficulty="Medium",
        prompt=(
            "The number of trailing zeros in 75! is"
        ),
        answerText="18",
        explanation=(
            "Trailing zeros come from factors of 10, and 2s are always more plentiful than 5s, so "
            "count the 5s.\n"
            "floor(75/5) = 15, floor(75/25) = 3, floor(75/125) = 0.\n"
            "Total 15 + 3 = 18.\n"
            "Answer: 18."
        ),
        shortcut=(
            "Legendre's formula: keep dividing by 5 and adding the quotients until the quotient "
            "reaches zero."
        ),
        trap=(
            "Stopping at floor(75/5) = 15 and missing the three extra fives contributed by 25, 50 "
            "and 75, each of which contains 5 twice."
        ),
    ),
    dict(
        id="fl4-sa-11", section="qa-sa", qtype="sa", topic="Geometry — Triangles",
        difficulty="Hard",
        prompt=(
            "A triangle has sides 13, 14 and 15. The length of the altitude drawn to the side of "
            "length 14 is"
        ),
        answerText="12",
        explanation=(
            "Semi-perimeter s = (13 + 14 + 15)/2 = 21.\n"
            "By Heron's formula the area is sqrt(21 x 8 x 7 x 6) = sqrt(7056) = 84.\n"
            "Area is also half of base times height, so 84 = (1/2) x 14 x h, giving h = 12.\n"
            "Answer: 12."
        ),
        shortcut=(
            "The 13-14-15 triangle is the standard Heron example and its area is 84, so only the "
            "final division remains. If you do not remember 84, drop the altitude and solve the two "
            "right triangles instead."
        ),
        trap=(
            "Dividing the area by the base without the factor of one half, which would produce 24. "
            "Area = (1/2) x base x height in every triangle."
        ),
    ),
    dict(
        id="fl4-sa-12", section="qa-sa", qtype="sa", topic="Functions — Inequalities",
        difficulty="Medium",
        prompt=(
            "For the function f defined by f(x) = x^2 - x + 1, the number of integers x satisfying "
            "f(x) < 7 is"
        ),
        answerText="4",
        explanation=(
            "Solve x^2 - x + 1 < 7, so x^2 - x - 6 < 0, which factors as (x - 3)(x + 2) < 0.\n"
            "The solution set is -2 < x < 3.\n"
            "The integers in that open interval are -1, 0, 1 and 2, that is four of them.\n"
            "Answer: 4."
        ),
        shortcut=(
            "Bring everything to one side and factor. Then count integers strictly between the "
            "roots, remembering that the endpoints fail because the inequality is strict."
        ),
        trap=(
            "Counting -2 and 3 as well and answering 6. At both endpoints f(x) equals exactly 7, so "
            "neither satisfies the strict inequality."
        ),
    ),
    dict(
        id="fl4-sa-13", section="qa-sa", qtype="sa", topic="Arithmetic — Pipes and Cisterns",
        difficulty="Medium",
        prompt=(
            "Pipe A fills a tank in 12 minutes and pipe B fills it in 24 minutes. Both are opened "
            "together, but B is closed 3 minutes before the tank is full. The total time taken, in "
            "minutes, is"
        ),
        answerText="9",
        explanation=(
            "Let the total time be t minutes. A runs for all t minutes, filling t/12 of the tank. "
            "B runs for t - 3 minutes, filling (t - 3)/24.\n"
            "So t/12 + (t - 3)/24 = 1. Multiply through by 24: 2t + t - 3 = 24, that is 3t = 27, so "
            "t = 9.\n"
            "Check: 9/12 + 6/24 = 0.75 + 0.25 = 1.\n"
            "Answer: 9."
        ),
        shortcut=(
            "Give the pipe that runs the whole time the variable t and the other t - 3, then clear "
            "denominators once. Checking against 1 at the end takes five seconds."
        ),
        trap=(
            "Assuming both pipes run for the same time and splitting the work equally, which would "
            "give 8 minutes; the last three minutes are being filled by A alone."
        ),
    ),
    dict(
        id="fl4-sa-14", section="qa-sa", qtype="sa", topic="Number System — Simultaneous Congruences",
        difficulty="Hard",
        prompt=(
            "The least positive integer that leaves remainders 2, 3 and 2 when divided by 3, 5 and 7 "
            "respectively is"
        ),
        answerText="23",
        explanation=(
            "The moduli 3, 5 and 7 are pairwise coprime, so the answer is unique modulo 105.\n"
            "Numbers equal to 2 modulo 3 and 3 modulo 5: start at 8 and add 15 at a time, giving 8, "
            "23, 38, 53, ...\n"
            "Now impose the requirement of 2 modulo 7. Check 8: 8 = 7 + 1, remainder 1, no. Check "
            "23: 23 = 21 + 2, remainder 2, yes.\n"
            "So the least positive solution is 23.\n"
            "Answer: 23."
        ),
        shortcut=(
            "Merge two conditions at a time. Combine the mod-3 and mod-5 conditions into a single "
            "mod-15 condition, then test that short list against 7 rather than solving all three at "
            "once."
        ),
        trap=(
            "Adding 3 + 5 + 7 - something, or taking 7 x 5 x 3 = 105 as the answer. The moduli "
            "multiply into 105 as the period, not as the smallest solution."
        ),
    ),
    dict(
        id="fl4-sa-15", section="qa-sa", qtype="sa", topic="Combinatorics — Digits",
        difficulty="Hard",
        prompt=(
            "The number of three-digit numbers whose digits are all non-zero and are in strictly "
            "increasing order from left to right is"
        ),
        answerText="84",
        explanation=(
            "A strictly increasing three-digit number is completely determined by which three "
            "digits are chosen, because there is only one way to arrange them in increasing order.\n"
            "The digits available are 1 to 9, all nine of them, so the count is C(9, 3).\n"
            "C(9, 3) = (9 x 8 x 7)/(3 x 2 x 1) = 504/6 = 84.\n"
            "Answer: 84."
        ),
        shortcut=(
            "Ordered selections are combinations here: choose, do not arrange. Nine choose three."
        ),
        trap=(
            "Multiplying by 3! for the arrangements, which would double back to 504. Once the three "
            "digits are chosen, increasing order is the only arrangement that counts."
        ),
    ),
]
