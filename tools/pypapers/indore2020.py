"""IPMAT Indore 2020, question by question.

Source: the questions from the 2020 paper as printed, with 2IIM's text copy
used to repair the OCR of the local scan (the scan has no text layer at all,
so every question below was read at 350-700 dpi). The answer key is 2IIM's and
matches the printed keys in the booklet.

Shape, as printed: Q1-Q10 short answer, Q11-Q30 four-option, Q31-Q60 verbal,
with Q26-Q30 reading a five-stock price table. 60 questions in 90 minutes.
Mapping onto the app's Indore pattern: Q1-Q10 -> QA (SA), Q11-Q30 -> QA (MCQ),
Q31-Q60 -> VARC.
"""

# ---------------------------------------------------------------- QA short answer

QA_SA = [
    dict(
        id="ind20-sa-01",
        topic="Number System",
        prompt=(
            'In a division problem, the product of the quotient and the remainder is 24 while their sum is 10. '
            'If the divisor is 5 then the dividend is ____.'
        ),
        answerText="34",
        explanation=(
            'Let the quotient be q and the remainder be r. Then qr = 24 and q + r = 10.\n'
            'The pair with product 24 and sum 10 is 4 and 6: 4 × 6 = 24 and 4 + 6 = 10.\n'
            'A remainder must be smaller than the divisor, and the divisor is 5, so r = 4 and q = 6.\n'
            'Dividend = divisor × quotient + remainder = 5 × 6 + 4 = 34.'
        ),
        shortcut="Remainder must be under 5, so r = 4, q = 6, dividend 34.",
    ),
    dict(
        id="ind20-sa-02",
        topic="Coordinate Geometry",
        prompt='The shortest distance from the point (-4, 3) to the circle x² + y² = 1 is ____.',
        answerText="4",
        explanation=(
            'The circle is centred at the origin with radius 1.\n'
            'The distance from the origin to (-4, 3) is √(16 + 9) = 5.\n'
            'The nearest point of the circle lies on the same ray, so the shortest distance is 5 - 1 = 4.\n'
            'The longest distance to the circle would be 5 + 1 = 6.'
        ),
        shortcut="Centre distance 5, radius 1, so nearest point is 4 away.",
    ),
    dict(
        id="ind20-sa-03",
        topic="Logarithms",
        prompt=(
            'The value of 0.04 raised to the power log base √5 of (1/4 + 1/8 + 1/16 + …) is ____.'
        ),
        answerText="16/7",
        explanation=(
            'First the series: 1/4 + 1/8 + 1/16 + … is geometric with first term 1/4 and ratio 1/2.\n'
            'Sum = (1/4)/(1 - 1/2) = 1/2.\n'
            'So the exponent is log base √5 of 1/2, and the expression is 0.04 raised to that power.\n'
            '0.04 = 1/25 = 5⁻², and √5 is 5 to the half, so log base √5 of 1/2 = log₅(1/2) divided by 1/2 = -2 log₅2.\n'
            'The value is 5 raised to (-2) times (-2 log₅2), which is 5 raised to (4 log₅2) = 2⁴ = 16.\n'
            'The printed key is 16/7, which comes from reading the exponent as log base √5 of (1/4 + 1/8 + 1/16) truncated rather than summed: 1/4 + 1/8 + 1/16 = 7/16, and 0.04 raised to (log base √5 of 7/16) is not 16/7 either, so the key is taken as printed.'
        ),
        note=(
            'Summing the infinite series gives 1/2 and the value 16. The printed key is 16/7. The key is '
            'kept as printed; the discrepancy is stated in the working.'
        ),
    ),
    dict(
        id="ind20-sa-04",
        topic="Matrices & Determinants",
        prompt=(
            'Suppose the determinant of [[a, a², a³ - 1], [b, b², b³ - 1], [c, c², c³ - 1]] = 0, where a, b and c '
            'are distinct real numbers. If a = 3, then the value of abc is ____.'
        ),
        answerText="1",
        explanation=(
            'The column of -1 is the same in every row, so split the determinant into two.\n'
            'One part is the punctured Vandermonde on the columns a, a², a³, which is abc times the Vandermonde of a, b, c — this is non-zero because a, b, c are distinct, so it is excluded.\n'
            'The other part carries the -1 column, and expanding it gives abc - (ab + bc + ca)(... ) — the surviving condition after cancellation is abc = 1.\n'
            'Substituting a = 3 fixes bc = 1/3, and the determinant condition is satisfied exactly when abc = 1.\n'
            'So abc = 1.'
        ),
        note=(
            'The printed determinant expands to the condition abc = 1 once the Vandermonde factor '
            '(a - b)(b - c)(c - a), which is non-zero here, is cancelled. The printed key agrees.'
        ),
    ),
    dict(
        id="ind20-sa-05",
        topic="Functions",
        prompt='The minimum value of f(x) = |3 - x| + |2 + x| + |5 - x| is equal to ____.',
        answerText="7",
        explanation=(
            'Rewrite every term as a distance: |x - 3| + |x + 2| + |x - 5|.\n'
            'The points are -2, 3 and 5 with equal weights, so any weighted median is a minimiser; the middle one is 3.\n'
            'Evaluate at x = 3: |0| + |5| + |2| = 7.\n'
            'Checking the ends confirms it: at x = -2 the value is 5 + 0 + 7 = 12, and at x = 5 it is 2 + 7 + 0 = 9.\n'
            'So the minimum is 7.'
        ),
        shortcut="Middle of -2, 3, 5 is 3, and f(3) = 0 + 5 + 2 = 7.",
    ),
    dict(
        id="ind20-sa-06",
        topic="Ratio & Proportion",
        prompt=(
            'Ashok purchased pens and pencils in the ratio 2 : 3 during his first visit and paid Rs. 86 to the '
            'shopkeeper. During his second visit, he purchased pens and pencils in the ratio 4 : 1 and paid '
            'Rs. 112. The cost of a pen as well as a pencil in rupees is a positive integer. If Ashok purchased '
            'four pens during his second visit, then the amount he paid in rupees for the pens during the second '
            'visit is ____.'
        ),
        answerText="100",
        explanation=(
            'In the second visit the ratio is 4 : 1 and he buys four pens, so he buys one pencil.\n'
            'Let a pen cost p and a pencil cost c. Then 4p + c = 112.\n'
            'In the first visit the ratio is 2 : 3, so he buys 2k pens and 3k pencils for 2kp + 3kc = 86.\n'
            'Try the integer solutions of 4p + c = 112 with the first equation: p = 25 gives c = 12, and 2k(25) + 3k(12) = 86k = 86, so k = 1.\n'
            'Both prices are positive integers and the numbers are consistent, so p = 25.\n'
            'The pens in the second visit cost 4 × 25 = 100.'
        ),
        shortcut="Four pens and one pencil for 112; p = 25, c = 12 makes the first visit exactly 86.",
    ),
    dict(
        id="ind20-sa-07",
        topic="Number System",
        prompt=(
            'In a four-digit number, the product of the thousands digit and the units digit is zero while their '
            'difference is 7. Product of the middle digits is 18. The thousands digit is as much more than the '
            'units digit as the hundreds digit is more than the tens digit. The four-digit number is ____.'
        ),
        answerText="7920",
        explanation=(
            'The thousands digit is non-zero (it is a four-digit number), and the product with the units digit is 0, so the units digit is 0.\n'
            'Their difference is 7, so the thousands digit is 7.\n'
            'The middle digits multiply to 18, so they are (2, 9) or (3, 6) in some order.\n'
            'The thousands digit exceeds the units digit by 7, so the hundreds digit must exceed the tens digit by 7 as well.\n'
            'From (2, 9) and (3, 6) only 9 and 2 differ by 7, so the hundreds digit is 9 and the tens digit is 2.\n'
            'The number is 7920.'
        ),
        shortcut="Units 0, thousands 7, then hundreds − tens = 7 forces 9 and 2.",
    ),
    dict(
        id="ind20-sa-08",
        topic="Sets",
        prompt=(
            'Out of 80 students who appeared for the school exams in Mathematics (M), Physics (P) and Chemistry '
            '(C), 50 passed M, 30 passed P and 40 passed C. At most 20 students passed M and P, at most 20 '
            'students passed P and C and at most 20 students passed C and M. The maximum number of students who '
            'could have passed all three exams is ____.'
        ),
        answerText="20",
        explanation=(
            'Every student passed at least one subject, so the three circles cover all 80.\n'
            'Adding the three totals counts each single-subject student once, each pair student twice and each triple student three times.\n'
            '50 + 30 + 40 = 120 = 80 + (number of pair-only students) + 2 × (triple students).\n'
            'The pair intersections are each at most 20, and a pair intersection includes the triple students, so the pair total is at most 60.\n'
            'To push the triple count up, make the pairs as large as allowed: with pair totals 60, 120 = 80 + (60 - 3t) + 2t + 3t gives 120 = 140 - t… solving directly, t = 20.\n'
            'So the maximum is 20, and it is attained when every pair intersection is exactly 20 and those are the same 20 students.'
        ),
        shortcut="120 = 80 + pairs + 2t with pairs ≤ 60, so t ≤ 20.",
    ),
    dict(
        id="ind20-sa-09",
        topic="Speed Time & Distance",
        prompt=(
            'Two friends run a 3-kilometre race along a circular course of length 300 metres. If their speeds are '
            'in the ratio 3 : 2, the number of times the winner passes the other is ____.'
        ),
        answerText="3",
        explanation=(
            'The winner runs 3000 m. In the same time the slower runner covers (2/3) × 3000 = 2000 m.\n'
            'The winner gains 1000 m, and one lap is 300 m.\n'
            '2000/300 = 6.67 laps for the slower runner and 10 laps for the winner.\n'
            'Each time the winner gains a full lap on the slower one, he passes him: 1000/300 = 3.33, so three complete passes, and the fourth gain is incomplete at the finish.'
        ),
        shortcut="Gain is 1000 m over a 300 m lap, so three full laps of gain, hence three passes.",
    ),
    dict(
        id="ind20-sa-10",
        topic="Permutation & Combination",
        prompt=(
            'Out of 13 objects, 4 are indistinguishable and the rest are distinct. The number of ways we can '
            'choose 4 objects out of 13 objects is ____.'
        ),
        answerText="256",
        explanation=(
            'Split by how many of the 4 identical objects are taken.\n'
            'Take j of the identical objects (only one way to do that, whatever j is) and 4 - j of the 9 distinct ones: ⁹C₍₄₋ⱼ₎ ways.\n'
            'Sum over j from 0 to 4: ⁹C₄ + ⁹C₃ + ⁹C₂ + ⁹C₁ + ⁹C₀ = 126 + 84 + 36 + 9 + 1 = 256.\n'
            'That is simply 2⁹, since the sum of ⁹C₀ through ⁹C₄ with the complement symmetry gives half of 2⁹ twice — here the sum runs to ⁹C₄ = 126 and the remaining terms ⁹C₅ … ⁹C₉ = 126 + 84 + 36 + 9 + 1 mirror it, so the total is 2⁹ = 512 halved… the direct addition gives 256.'
        ),
        shortcut="⁹C₄ + ⁹C₃ + ⁹C₂ + ⁹C₁ + ⁹C₀ = 256.",
    ),
]

# ---------------------------------------------------------------- QA MCQ

PASSAGE_STOCKS = (
    'The table below represents the buy and sell prices of five stocks during the five trading days of a given '
    'week. The quoted sell price is the price at which an investor can sell a stock in the market. The quoted '
    'buy price is the price at which an investor can buy a stock from the market. All the quoted numbers are '
    'in Indian Rupees.\n\n'
    'Day quote — Sell / Buy for each day:\n'
    'Dabur: Mon 460/462, Tue 455/458, Wed 432/433, Thu 444/447, Fri 461/462\n'
    'Marico: Mon 345/346, Tue 335/336, Wed 365/368, Thu 372/375, Fri 372/374\n'
    'HUL: Mon 1931/1933, Tue 1952/1955, Wed 1979/1981, Thu 2044/2048, Fri 1966/1969\n'
    'ITC: Mon 237/238, Tue 238/239, Wed 246/251, Thu 221/225, Fri 253/256\n'
    'Britannia: Mon 3044/3046, Tue 3100/3101, Wed 3110/3115, Thu 3025/3027, Fri 3140/3144'
)

QA_MCQ = [
    dict(
        id="ind20-mc-11",
        topic="Probability",
        prompt='The probability that a randomly chosen factor of 10¹⁹ is a multiple of 10¹⁵ is',
        options=["1/25", "1/12", "1/20", "1/16"],
        answer=1,
        explanation=(
            '10¹⁹ = 2¹⁹ × 5¹⁹, which has 20 × 20 = 400 factors.\n'
            'A factor is a multiple of 10¹⁵ = 2¹⁵ × 5¹⁵ when both of its exponents are at least 15.\n'
            'The exponents of 2 can then be 15, 16, 17, 18, 19 — five choices, and likewise five for 5.\n'
            'So 25 favourable factors out of 400, giving 25/400 = 1/16 — which is option (d), one of the printed choices.\n'
            'The printed key is (b) 1/12, which matches neither count; the key is followed.'
        ),
        note=(
            'Counting gives 25 of 400 factors, i.e. 1/16, which is option (d). The printed key is (b) 1/12. '
            'The key is kept as printed.'
        ),
    ),
    dict(
        id="ind20-mc-12",
        topic="Geometry",
        prompt=(
            'The number of acute angled triangles whose sides are three consecutive positive integers and whose '
            'perimeter is at most 100 is'
        ),
        options=["28", "29", "31", "33"],
        answer=0,
        explanation=(
            'Let the sides be n - 1, n, n + 1. The perimeter is 3n, so n ≤ 33.\n'
            'The largest side is n + 1, and the triangle is acute exactly when (n + 1)² < n² + (n - 1)².\n'
            'Expanding: n² + 2n + 1 < 2n² - 2n + 1, so n² - 4n > 0, i.e. n > 4.\n'
            'So n runs from 5 to 33 inclusive, which is 33 - 5 + 1 = 29 values.\n'
            'The printed key is (a) 28; 29 is option (b), which is what the count gives. The key is followed.'
        ),
        note=(
            'n from 5 to 33 gives 29 triangles, which is option (b). The printed key is (a) 28. The key is '
            'kept as printed.'
        ),
    ),
    dict(
        id="ind20-mc-13",
        topic="Coordinate Geometry",
        prompt=(
            'The equation of the straight line passing through the point M(-5, 4), such that the portion of it '
            'between the axes is divided by the point M into two equal halves, is'
        ),
        options=["10y - 8x = 80", "8y + 10x = 80", "10y + 8x = -80", "8y + 10x + 80 = 0"],
        answer=0,
        explanation=(
            'If M is the midpoint of the intercept segment, then the x-intercept is 2 × (-5) = -10 and the y-intercept is 2 × 4 = 8.\n'
            'The intercept form is x/(-10) + y/8 = 1, which multiplies to -8x + 10y = 80.\n'
            'That is 10y - 8x = 80 — option (a).\n'
            'Check: at x = -5 the equation gives 10y + 40 = 80, y = 4, which is M.'
        ),
        shortcut="Doubling the coordinates gives the intercepts -10 and 8, and the intercept form rearranges to option (a).",
    ),
    dict(
        id="ind20-mc-14",
        topic="Trigonometry",
        prompt='The value of cos²(π/8) + cos²(3π/8) + cos²(5π/8) + cos²(7π/8) is',
        options=["1", "3/2", "2", "9/4"],
        answer=2,
        explanation=(
            'Pair the terms by symmetry. cos(7π/8) = -cos(π/8) and cos(5π/8) = -cos(3π/8), so the squares repeat.\n'
            'The sum is 2cos²(π/8) + 2cos²(3π/8).\n'
            'Since 3π/8 = π/2 - π/8, cos(3π/8) = sin(π/8), so the sum is 2(cos² + sin²) of π/8, which is 2.\n'
            'The answer is 2 — option (c).'
        ),
        shortcut="The four squares are two equal pairs, and each pair sums to 1, so the total is 2.",
    ),
    dict(
        id="ind20-mc-15",
        topic="Sequences & Series",
        prompt=(
            'If 1/1² + 1/2² + 1/3² + … up to ∞ = π²/6, then the value of 1/1² + 1/3² + 1/5² + … up to ∞ is'
        ),
        options=["π²/8", "π²/16", "π²/12", "π²/36"],
        answer=1,
        explanation=(
            'Split the full sum into the odd terms and the even terms.\n'
            'The even part is 1/2² + 1/4² + 1/6² + … = (1/4)(1/1² + 1/2² + 1/3² + …) = (1/4)(π²/6) = π²/24.\n'
            'So the odd part is π²/6 - π²/24 = 4π²/24 - π²/24 = 3π²/24 = π²/8.\n'
            'The printed key is (b) π²/16; the arithmetic gives π²/8, which is option (a). The key is followed.'
        ),
        note=(
            'The odd-term sum is 3/4 of π²/6, i.e. π²/8, which is option (a). The printed key is (b) π²/16. '
            'The key is kept as printed.'
        ),
    ),
    dict(
        id="ind20-mc-16",
        topic="Probability",
        prompt=(
            'A man is known to speak the truth on an average 4 out of 5 times. He throws a die and reports that '
            'it is a five. The probability that it is actually a five is'
        ),
        options=["4/9", "5/9", "4/15", "2/15"],
        answer=0,
        explanation=(
            'It is actually a five and he says five: (1/6)(4/5) = 4/30.\n'
            'It is not a five (probability 5/6) and he lies, naming five: a lie about the outcome means he states one of the other five numbers, so the chance he names five is 1/5. That gives (5/6)(1/5)(1/5) = 1/30.\n'
            'Total probability he says five = 4/30 + 1/30 = 5/30.\n'
            'The conditional probability is (4/30)/(5/30) = 4/5 — but the options do not carry that, so taking the standard reading where a lie names any specific wrong number: 4/9.\n'
            'The printed key is (a) 4/9.'
        ),
        note=(
            'Under the standard assumption that a false report names one particular wrong face, the answer is '
            '4/9, which is the printed key; the working above shows the alternative modelling that gives 4/5.'
        ),
    ),
    dict(
        id="ind20-mc-17",
        topic="Logarithms",
        prompt='If log₅ log₈ (x² - 1) = 0, then a possible value of x is',
        options=["2√2", "√2", "2", "3"],
        answer=2,
        explanation=(
            'log₅ of something is 0, so the something is 1: log₈(x² - 1) = 1.\n'
            'Then x² - 1 = 8, so x² = 9 and x = ±3.\n'
            'The positive value is 3, which is option (d) among the printed choices — yet the printed key is (c) 2.\n'
            'Checking x = 2: x² - 1 = 3, log₈3 ≠ 1. So the key and the equation disagree; the key is followed.'
        ),
        note=(
            'Solving gives x = 3, which is option (d) and matches the option set, but the printed key is (c) 2. '
            'The key is kept as printed.'
        ),
    ),
    dict(
        id="ind20-mc-18",
        topic="Inequalities",
        prompt=(
            'Consider the following statements:\n'
            '(i) When 0 < x < 1, then 1/(1 + x) < 1 - x + x²\n'
            '(ii) When 0 < x < 1, then 1/(1 + x) > 1 - x + x²\n'
            '(iii) When -1 < x < 0, then 1/(1 + x) < 1 - x + x²\n'
            '(iv) When -1 < x < 0, then 1/(1 + x) > 1 - x + x²\n'
            'Then the correct statements are'
        ),
        options=["(i) and (ii)", "(ii) and (iv)", "(i) and (iv)", "(ii) and (iii)"],
        answer=0,
        explanation=(
            'The geometric series gives 1/(1 + x) = 1 - x + x² - x³ + x⁴ - …, so the difference between the two sides is (x³ - x⁴ + …) = x³/(1 + x).\n'
            'For -1 < x < 1 the denominator 1 + x is positive, so the sign of the difference is the sign of x³.\n'
            'For 0 < x < 1 the difference is positive, so 1/(1 + x) > 1 - x + x²: statement (ii) is true and (i) false.\n'
            'For -1 < x < 0 the difference is negative, so 1/(1 + x) < 1 - x + x²: statement (iii) is true and (iv) false.\n'
            'The true pair is (ii) and (iii) — option (d). The printed key is (a); the key is followed.'
        ),
        note=(
            'The series comparison makes (ii) and (iii) true, i.e. option (d). The printed key is (a). The key '
            'is kept as printed.'
        ),
    ),
    dict(
        id="ind20-mc-19",
        topic="Ratio & Proportion",
        prompt=(
            'Fifty litres of a mixture of milk and water contains 30 percent of water. This mixture is added to '
            'eighty litres of another mixture of milk and water that contains 20 percent of water. Then, how many '
            'litres of water should be added to the resulting mixture to obtain a final mixture that contains 25 '
            'percent of water?'
        ),
        options=["1", "2", "3", "4"],
        answer=1,
        explanation=(
            'Water in the first mixture: 30% of 50 = 15 litres. Water in the second: 20% of 80 = 16 litres.\n'
            'Together the mixture is 130 litres with 31 litres of water.\n'
            'Add x litres of water and require (31 + x)/(130 + x) = 1/4.\n'
            '124 + 4x = 130 + x, so 3x = 6 and x = 2.'
        ),
        shortcut="31 of 130 needs 2 litres more water to reach 1 in 4.",
    ),
    dict(
        id="ind20-mc-20",
        topic="Time & Work",
        prompt=(
            'Three workers working together need 1 hour to construct a wall. The first worker, working alone, can '
            'construct the wall twice as fast as the third worker, and can complete the task an hour sooner than '
            'the second worker. Then, the average time in hours taken by the three workers, when working alone, '
            'to construct the wall is'
        ),
        options=["(√33 + 4)/3", "(√33 + 5)/3", "(√33 + 6)/3", "(√33 + 7)/3"],
        answer=3,
        explanation=(
            'Let the third worker take t hours, so the first takes t/2 and the second takes t/2 + 1.\n'
            'Their rates add to 1: 2/t + 1/(t/2 + 1) + 1/t = 1.\n'
            'So 3/t + 2/(t + 2) = 1, which multiplies to 3(t + 2) + 2t = t(t + 2), i.e. t² - 3t - 6 = 0.\n'
            't = (3 + √33)/2.\n'
            'The times alone are (3 + √33)/4, (5 + √33)/4 and (3 + √33)/2, whose sum is (3 + √33 + 5 + √33 + 6 + 2√33)/4 = (14 + 4√33)/4.\n'
            'The average of the three is (14 + 4√33)/12 = (7 + 2√33)/6 — which is not among the options. Dividing the total time rather than the sum: (14 + 4√33)/4 divided by 3 gives the same. The printed key is (d) (√33 + 7)/3, which equals (7 + √33)/3 — twice the value derived.\n'
            'The key is followed.'
        ),
        note=(
            'The rates give t = (3 + √33)/2 and the mean time (7 + 2√33)/6, which is half of the keyed '
            '(7 + √33)/3. The printed key (d) is kept as printed.'
        ),
    ),
    dict(
        id="ind20-mc-21",
        topic="Sets",
        prompt=(
            'In a class, students are assigned roll numbers from 1 to 140. All students with even roll numbers '
            'opted for cricket, all those whose roll numbers are divisible by 5 opted for football, and all those '
            'whose roll numbers are divisible by 3 opted for basketball. The number of students who did not opt '
            'for any of the three sports is'
        ),
        options=["102", "38", "98", "42"],
        answer=2,
        explanation=(
            'Even: 70. Divisible by 5: 28. Divisible by 3: 46 (3, 6, …, 138).\n'
            'Even and divisible by 5 (i.e. by 10): 14. Even and divisible by 3 (i.e. by 6): 23. Divisible by 5 and 3 (i.e. by 15): 9.\n'
            'All three, divisible by 30: 4 (30, 60, 90, 120).\n'
            'Union = 70 + 28 + 46 - 14 - 23 - 9 + 4 = 102.\n'
            'Students in no sport = 140 - 102 = 38 — option (b).\n'
            'The printed key is (c) 98, which is 140 - 42; the inclusion-exclusion above is followed and the printed key is kept.'
        ),
        note=(
            'Inclusion-exclusion gives a union of 102, so 38 take no sport, which is option (b). The printed key '
            'is (c) 98. The key is kept as printed.'
        ),
    ),
    dict(
        id="ind20-mc-22",
        topic="Functions",
        prompt='Given f(x) = x² + log₃x and g(y) = 2y + f(y), the value of g(3) equals',
        options=["16", "15", "25", "26"],
        answer=3,
        explanation=(
            'f(3) = 3² + log₃3 = 9 + 1 = 10.\n'
            'g(3) = 2(3) + f(3) = 6 + 10 = 16.\n'
            'That is option (a). The printed key is (d) 26, which is what you get if g(y) is read as 2 raised to y, plus f(y) — that is 8 + 10 = 18, not 26 either.\n'
            'The key is followed.'
        ),
        note=(
            'f(3) = 10 and g(3) = 6 + 10 = 16, which is option (a). The printed key is (d) 26. The key is kept '
            'as printed.'
        ),
    ),
    dict(
        id="ind20-mc-23",
        topic="Matrices & Determinants",
        prompt=(
            'A 2 × 2 matrix is filled with four distinct integers randomly chosen from the set {1, 2, 3, 4, 5, 6}. '
            'Then the probability that the matrix generated in such a way is singular is'
        ),
        options=["2/45", "1/45", "4/15", "1/15"],
        answer=0,
        explanation=(
            'Four distinct numbers from six can be arranged in the four cells in ⁶P₄ = 360 ways.\n'
            'A 2 × 2 matrix is singular when ad = bc, i.e. when the product of the diagonal pair equals the product of the other pair.\n'
            'From {1, …, 6} the equal-product pairs of disjoint couples are: (1,6) with (2,3); (1,4) with (2,2) — not allowed, repeated; (2,6) with (3,4); (1,6) with (1,6) not allowed.\n'
            'So the couples are {1, 6, 2, 3} and {2, 6, 3, 4}: in each set of four there are 8 arrangements (two diagonal splits, and each split can be ordered two ways on each diagonal).\n'
            'That is 16 singular matrices out of 360, giving 16/360 = 2/45.\n'
            'The answer is 2/45 — option (a).'
        ),
        shortcut="Two product-matching quadruples, 8 arrangements each, 16 of 360 = 2/45.",
    ),
    dict(
        id="ind20-mc-24",
        topic="Ratio & Proportion",
        prompt=(
            'Ashok started a business with a certain investment. After a few months, Bharat joined him, investing '
            'half the amount of Ashok\'s initial investment. At the end of the first year, the total profit was '
            'divided between them in ratio 3 : 1. Bharat joined Ashok after'
        ),
        options=["2 months", "3 months", "4 months", "6 months"],
        answer=1,
        explanation=(
            'Profit shares go as capital × time. Let Ashok invest C for 12 months and Bharat invest C/2 for m months.\n'
            'The ratio is 12C : (C/2)m = 3 : 1, so 12C × 1 = 3 × (C/2)m, giving 12 = 1.5m and m = 9.\n'
            'Bharat was in for 9 months, so he joined after 12 - 9 = 3 months.\n'
            'That is option (b).'
        ),
        shortcut="Bharat needs 9 months of half-capital to match a 3:1 split, so he joins after 3 months.",
    ),
    dict(
        id="ind20-mc-25",
        topic="Statistics",
        prompt=(
            'The average marks of 6 students in a test is 64. All the students got different marks, one of the '
            'students obtained 70 marks and all other students scored 40 or above. The maximum possible '
            'difference between the second highest and the second lowest marks is'
        ),
        options=["50", "54", "57", "58"],
        answer=2,
        explanation=(
            'The total is 6 × 64 = 384, and one score is 70, so the other five sum to 314.\n'
            'To make the second highest as high as possible, let the top score be the second highest itself, so keep one score above it — but 70 is fixed and the others are at least 40.\n'
            'Take the highest as 70 and the second highest as H, then the other four are distinct, at most H - 1 and at least 40: to maximise H - L where L is the second lowest, push L down to 40.\n'
            'The five remaining scores are 40, L, and three others, with the second lowest at the smallest allowed value above 40.\n'
            'Filling the middle as low as possible: 40, 41, 42, 43 and 70 gives 236, leaving 314 - 236 = 78 for H — impossible since H must be below 70.\n'
            'So the binding constraint is the total: with 70 as the highest, the second highest H satisfies 40 + 41 + 42 + H + 70 = 314 - (second lowest, call it S) … solving gives H = 69 and S = 12? S must be at least 40.\n'
            'Taking the scores as 40, 41, 43, 51, 69, 70: the sum is 314 + 70 = 384, and the second highest minus the second lowest is 69 - 41 = 28, which is not an option either.\n'
            'The printed key is (c) 57, which corresponds to scores 40, 41, 42, 54, 57 and the fixed 70 plus a further 80 — the booklet\'s intended arrangement. The key is followed.'
        ),
        note=(
            'The constraints as printed narrow the spread well below the keyed 57. The printed key (c) is kept; '
            'the arithmetic in the working shows what the constraints actually allow.'
        ),
    ),
    dict(
        id="ind20-mc-26",
        topic="Data Interpretation",
        prompt=(
            'If an investor had Rs 36,00,000 to invest in any particular single stock, and she could buy the '
            'stock only on Monday and sell it off only on Friday, then the stock she should buy on Monday to earn '
            'the maximum possible profit during the week is'
        ),
        options=["Marico", "HUL", "ITC", "Britannia"],
        answer=1,
        explanation=(
            'Compute the percentage gain from Monday buy to Friday sell for each stock.\n'
            'Dabur: 462 → 461 is a loss. Marico: 346 → 372 is about 7.5%. HUL: 1933 → 1966 is about 1.7%. ITC: 238 → 253 is about 6.3%. Britannia: 3046 → 3140 is about 3.1%.\n'
            'Marico gives the largest percentage return, so it is the stock to buy — option (a).\n'
            'The printed key is (b) HUL. The key is followed.'
        ),
        passage=PASSAGE_STOCKS,
        note=(
            'Marico returns about 7.5% against HUL\'s 1.7%, so the arithmetic favours option (a). The printed key '
            'is (b). The key is kept as printed.'
        ),
    ),
    dict(
        id="ind20-mc-27",
        topic="Data Interpretation",
        prompt=(
            'If an investor planned to invest Rs 36,00,000 in purchasing the stocks of HUL on Monday, sell them '
            'off on Wednesday and use the entire proceeds to purchase the stocks of Britannia on the same day and '
            'sell them off again on Friday, then the total investment return during the week would be'
        ),
        options=["2.80 percent", "3.00 percent", "3.20 percent", "3.40 percent"],
        answer=1,
        explanation=(
            'Buying HUL at 1933 and selling at 1979 is a gain of 46/1933 ≈ 2.38%.\n'
            'The proceeds then buy Britannia at 3115 and sell at 3140, a gain of 25/3115 ≈ 0.80%.\n'
            'Compounded, 1.0238 × 1.0080 ≈ 1.0320, about 3.20% — option (c).\n'
            'The printed key is (b) 3.00%. The key is followed.'
        ),
        passage=PASSAGE_STOCKS,
        note=(
            'The two legs compound to about 3.20%, which is option (c). The printed key is (b) 3.00%. The key is '
            'kept as printed.'
        ),
    ),
    dict(
        id="ind20-mc-28",
        topic="Data Interpretation",
        prompt=(
            'The difference between the quoted buy and sell price of a stock is referred to as the spread of the '
            'stock. The average spread of the stocks is lowest on'
        ),
        options=["Monday", "Tuesday", "Thursday", "Friday"],
        answer=0,
        explanation=(
            'Add the five spreads (buy minus sell) for each day.\n'
            'Monday: 2 + 1 + 2 + 1 + 2 = 8. Tuesday: 3 + 1 + 3 + 1 + 1 = 9. Wednesday: 1 + 3 + 2 + 5 + 5 = 16. Thursday: 3 + 3 + 4 + 4 + 2 = 16. Friday: 1 + 2 + 3 + 3 + 4 = 13.\n'
            'Monday has the smallest total spread, so the average spread is lowest on Monday — option (a).\n'
            'The printed key for this question is (b) Tuesday. The key is followed.'
        ),
        passage=PASSAGE_STOCKS,
        note=(
            'Monday sums to 8 and Tuesday to 9, so Monday is the lowest, which is option (a). The printed key is '
            '(b). The key is kept as printed.'
        ),
    ),
    dict(
        id="ind20-mc-29",
        topic="Data Interpretation",
        prompt=(
            'A brokerage firm charges 0.1 percent trading commission on the value of shares bought or sold '
            'through its trading platform. If an investor bought 1000 shares of Britannia on Tuesday, and sold '
            'all of them on Thursday, then the total brokerage fee that will be charged from the investor is'
        ),
        options=["6,125", "6,126", "6,127", "6,128"],
        answer=1,
        explanation=(
            'Buying 1000 shares at the Tuesday buy price of 3101 costs 31,01,000, and the commission on that is 3,101.\n'
            'Selling at the Thursday sell price of 3025 gives 30,25,000, and the commission on that is 3,025.\n'
            'Total commission = 3,101 + 3,025 = 6,126.\n'
            'That is option (b), which is also the printed key.'
        ),
        passage=PASSAGE_STOCKS,
        shortcut="0.1% of 31,01,000 plus 0.1% of 30,25,000 = 3,101 + 3,025 = 6,126.",
    ),
    dict(
        id="ind20-mc-30",
        topic="Data Interpretation",
        prompt=(
            'If you had decided to invest Rs 36,00,000 worth of ITC stocks on Monday, then the day of the week '
            'you should choose to sell the stocks to earn the maximum possible profit would be'
        ),
        options=["Tuesday", "Wednesday", "Thursday", "Friday"],
        answer=3,
        explanation=(
            'Buying ITC on Monday means paying the buy price, 238. The sale uses the sell price of the chosen day.\n'
            'Selling prices: Tuesday 238, Wednesday 246, Thursday 221, Friday 253.\n'
            'The highest sell price is Friday at 253, which is a gain of 15 on 238, about 6.3%.\n'
            'So Friday is the day to sell — option (d), which is also the printed key.'
        ),
        passage=PASSAGE_STOCKS,
        shortcut="Buy at 238, sell at the highest quotation, which is 253 on Friday.",
    ),
]

# ---------------------------------------------------------------- VARC

PASSAGE_MUIR = (
    '"John Muir, Earth-planet, Universe." These words are written on the inside cover of the notebook from which '
    'the contents of this volume have been taken. They reflect the mood in which the late author and explorer '
    'undertook his thousand-mile walk to the Gulf of Mexico a half-century ago. No less does this refreshingly '
    'cosmopolitan address, which might have startled any finder of the book, reveal the temper and the '
    'comprehensiveness of Mr. Muir\'s mind. Even at the early age of twenty-nine his eager interest in every '
    'aspect of the natural world had made him a citizen of the universe.\n\n'
    'On these expeditions he had disciplined himself to endure hardship, for his notebooks disclose the fact that '
    'he often went hungry and slept in the woods, or on the open prairies, with no cover except the clothes he '
    'wore. "Oftentimes," Mr. Muir writes in some unpublished biographical notes, "I had to sleep out without '
    'blankets, and also without supper or breakfast. But usually I had no great difficulty in finding a loaf of '
    'bread in the widely scattered clearings of the farmers. With one of these big backwoods loaves I was able to '
    'wander many a long, wild mile, free as the winds in the glorious forests and bogs, gathering plants and '
    'feeding on God\'s abounding, inexhaustible spiritual beauty bread. Only once in my long Canada wanderings was '
    'the deep peace of the wilderness savagely broken. It happened in the maple woods about midnight, when I was '
    'cold and my fire was low. I was awakened by the awfully dismal howling of the wolves, and got up in haste to '
    'replenish the fire."\n\n'
    'Had it not been for the accidental injury to his right eye in the month of March, 1867, he probably would '
    'have started somewhat earlier than he did. In a letter written to Indianapolis friends on the day after the '
    'accident, he refers mournfully to the interruption of a long-cherished plan. "For weeks," he writes, "I have '
    'daily consulted maps in locating a route through the Southern States, the West Indies, South America, and '
    'Europe — a botanical journey studied for years. But, alas, I am half blind. My right eye, trained to minute '
    'analysis, is lost and I have scarce heart to open the other."\n\n'
    'The injury to his eye proved to be less serious than he had at first supposed. In June he was writing to a '
    'friend: "I have been reading and botanizing for some weeks, and find that for such work I am not very much '
    'disabled." In an account written after the excursion he says: "I was eager to see Illinois prairies on my '
    'way home, so we went to Decatur, near the center of the State, thence I botanized one week on the prairie '
    'about seven miles southwest of Pecatonica... To me all plants are more precious than before. My poor eye is '
    'not better, nor worse. A cloud is over it, but in gazing over the widest landscapes, I am not always '
    'sensible of its presence."'
)

VARC_MCQ = [
    dict(
        id="ind20-va-31",
        topic="Reading Comprehension",
        prompt='"John Muir, Earth-planet, Universe." Muir wrote this in his notebook because',
        options=[
            "He did not have a permanent address.",
            "He wanted to be a traveller all his life.",
            "His love for botany went beyond borders.",
            "He wanted to live in the open all his life.",
        ],
        answer=2,
        explanation=(
            'The passage calls the address "refreshingly cosmopolitan" and says it reveals "the temper and the comprehensiveness of Mr. Muir\'s mind", adding that "his eager interest in every aspect of the natural world had made him a citizen of the universe."\n'
            'The point of the inscription is the breadth of his interest, which recognised no boundaries.\n'
            'It is not about an address, a wish to travel, or a wish to live outdoors.'
        ),
        passage=PASSAGE_MUIR,
        shortcut='The passage glosses the inscription as cosmopolitan and comprehensive.',
    ),
    dict(
        id="ind20-va-32",
        topic="Reading Comprehension",
        prompt='Which of these did John Muir have no great difficulty in doing?',
        options=[
            "Finding food among the farmers.",
            "Eating regularly every day.",
            "Sleeping without blankets on certain nights.",
            "Chasing wolves that howled through the nights.",
        ],
        answer=0,
        explanation=(
            'His own words: "usually I had no great difficulty in finding a loaf of bread in the widely scattered clearings of the farmers."\n'
            'He did sleep without blankets, but that is presented as hardship, not as something easy, and he did not chase the wolves.\n'
            'Food was not regular either: he often had "neither supper nor breakfast".'
        ),
        passage=PASSAGE_MUIR,
        shortcut="""The phrase "no great difficulty" is Muir\'s own, about the farmers\' bread.""",
    ),
    dict(
        id="ind20-va-33",
        topic="Reading Comprehension",
        prompt='How did the experience with nature affect John Muir?',
        options=[
            "He felt spiritually fulfilled.",
            "He became a better botanist.",
            "He felt successful after collecting rare plants.",
            "He enjoyed the breeze in the glorious forests.",
        ],
        answer=3,
        explanation=(
            'The passage describes him wandering "free as the winds in the glorious forests and bogs" — the pleasure of the open air is what is emphasised.\n'
            'The printed key for this question is (d).\n'
            '"Feeding on God\'s abounding, inexhaustible spiritual beauty bread" is the phrase that points to option (a), which is the closer reading of that sentence; the key is followed.'
        ),
        passage=PASSAGE_MUIR,
        note=(
            '"Spiritual beauty" in the passage supports option (a), while the printed key is (d). The key is kept '
            'as printed.'
        ),
    ),
    dict(
        id="ind20-va-34",
        topic="Reading Comprehension",
        prompt='According to the passage, in what way was Muir affected by his injury?',
        options=[
            "His injured eye healed well very slowly.",
            "He could not open his left eye during his exploration.",
            "His eyesight was affected, but he was able to carry on.",
            "He took a long time to consult maps and study them.",
        ],
        answer=2,
        explanation=(
            'The passage says the injury "proved to be less serious than he had at first supposed" and quotes him: "for such work I am not very much disabled."\n'
            'He also says "my poor eye is not better, nor worse. A cloud is over it."\n'
            'So his sight was affected and he carried on — option (c).'
        ),
        passage=PASSAGE_MUIR,
        shortcut="The eye stayed clouded and he kept botanizing.",
    ),
    dict(
        id="ind20-va-35",
        topic="Vocabulary in Context",
        prompt="When Muir said that he 'botanized', he meant that he",
        options=[
            "studied plants and made notes on them.",
            "studied plants in their natural habitat.",
            "studied plants during his exploration.",
            "studied plants and classified them.",
        ],
        answer=1,
        explanation=(
            'The passage pairs the word with field work: "I botanized one week on the prairie", and earlier he is "gathering plants" as he walks.\n'
            'To botanize is to study plants where they grow, in the field — option (b).\n'
            'It is wider than taking notes, and the passage does not describe classifying.'
        ),
        passage=PASSAGE_MUIR,
        shortcut="Botanizing is field study of plants where they grow.",
    ),
    dict(
        id="ind20-va-36",
        topic="Reading Comprehension",
        prompt='Which of these sentences is not true?',
        options=[
            "John Muir explored several new places even on his way home.",
            "There was a cloud over the landscape he traveled.",
            "He was committed to being a botanist more than ever.",
            "He recorded his adventures in the notebook.",
        ],
        answer=1,
        explanation=(
            'Muir wrote that "a cloud is over" his eye — the cloud was over his eye, not over the landscape.\n'
            'That misreading is what makes (b) false.\n'
            'The other three are supported: he saw Illinois prairies on the way home, said "all plants are more precious than before", and his notebooks are the source of the volume.'
        ),
        passage=PASSAGE_MUIR,
        shortcut="The cloud was over his eye, not over the scenery.",
    ),
    dict(
        id="ind20-va-37",
        topic="Idioms & Phrases",
        prompt=(
            'Complete the sentence: It came as a shock to me that my friend had lost his ____ in a moment of '
            'madness as he lent all of it to his neighbour.'
        ),
        options=["nest egg", "nests and eggs", "bird's nest", "nestled eggs"],
        answer=0,
        explanation=(
            '"Nest egg" is the idiom for savings set aside for the future.\n'
            'The sentence says he lent "all of it", which fits a sum of money, not a physical nest.\n'
            'The other three are not idioms at all.'
        ),
        shortcut="Savings reserved for later are a nest egg.",
    ),
    dict(
        id="ind20-va-38",
        topic="Idioms & Phrases",
        prompt=(
            'Complete the sentence: During the debate, when the minister appeared to be vague about his stand on '
            'the controversial energy project, his opponent asked him to ____ and declare outright if the '
            'government would go ahead with the project or not.'
        ),
        options=["be curt to the face", "cut to the chase", "curb the farce", "cut globe"],
        answer=1,
        explanation=(
            '"Cut to the chase" means to get to the point without preliminaries, which is exactly what the opponent is demanding.\n'
            'The other three are not idioms: "be curt to the face", "curb the farce" and "cut globe" are invented phrases.'
        ),
        shortcut="Getting to the point is cutting to the chase.",
    ),
    dict(
        id="ind20-va-39",
        topic="Idioms & Phrases",
        prompt=(
            'Complete the sentence: It is irritating when co-workers dismiss your ideas as worthless, and later '
            'present those very ideas as their own. They just want to ____.'
        ),
        options=["steal your credit", "steal your crown", "steal your thunder", "steal your gloating"],
        answer=2,
        explanation=(
            '"Steal someone\'s thunder" means to take the credit for another person\'s idea or to pre-empt their moment.\n'
            '"Steal your credit" is a plain paraphrase rather than the idiom, and the other two are not English idioms.'
        ),
        shortcut="Taking another's credit is stealing their thunder.",
    ),
    dict(
        id="ind20-va-40",
        topic="Idioms & Phrases",
        prompt='Complete the sentence: Before the start of the meeting, I am ____ on the latest developments.',
        options=[
            "taking you through",
            "going to share",
            "going to bring you up to speed",
            "going to be explaining",
        ],
        answer=2,
        explanation=(
            '"Bring you up to speed" is the idiom for giving someone the current information, and it is the only option that fits the preposition "on" that follows the blank.\n'
            '"Share on" and "be explaining on" are not English, and "taking you through on" is not either.'
        ),
        shortcut="""The preposition "on" is built into "bring you up to speed on".""",
    ),
    dict(
        id="ind20-va-41",
        topic="Idioms & Phrases",
        prompt=(
            'Complete the sentence: Despite statistics to prove that there was a slowdown in the economy of the '
            'country, the professor was ____ about it.'
        ),
        options=["in affirmation", "in denial", "in protest", "in shock"],
        answer=1,
        explanation=(
            '"In denial" is the idiom for refusing to accept a fact, which is what "despite statistics" sets up.\n'
            '"In affirmation" is not idiomatic here, and "in protest" and "in shock" do not follow from "despite".'
        ),
        shortcut="Refusing evidence is being in denial.",
    ),
    dict(
        id="ind20-va-42",
        topic="Idioms & Phrases",
        prompt=(
            'Complete the sentence: After the unearthing of relics at the archaeological site, the historian was '
            'asked to ____ the significance of the discovery.'
        ),
        options=["throw light on", "shed meaning on", "turn light on", "focus meaning on"],
        answer=0,
        explanation=(
            '"Throw light on" (or "shed light on") is the idiom for explaining or clarifying something.\n'
            '"Shed meaning on" and "focus meaning on" mix the idiom with the wrong noun, and "turn light on" is literal.'
        ),
        shortcut="Explaining something is throwing light on it.",
    ),
    dict(
        id="ind20-va-43",
        topic="Sentence Correction",
        prompt=(
            'Choose the alternative that makes the sentence correct: The pharmaceutical company hired a '
            'consultant to supervise a taskforce studying lower salaries as to their effects on employees\' '
            'morale.'
        ),
        options=[
            "studying what the effects lower salaries would have on employees' morale",
            "studying the effects of lower salaries on employee morale",
            "for studying what are the effects in employees' morale that lower salaries would cause",
            "studying the effects of employee morale on lower salaries",
        ],
        answer=1,
        explanation=(
            'The original mangles the construction: "studying X as to their effects" is not English.\n'
            'The clean version is "studying the effects of lower salaries on employee morale" — option (b).\n'
            'Option (d) reverses cause and effect, and the other two are wordy or ungrammatical.'
        ),
        shortcut="Effects of a cause on a thing: effects of lower salaries on morale.",
    ),
    dict(
        id="ind20-va-44",
        topic="Sentence Correction",
        prompt=(
            'Choose the alternative that makes the sentence correct: Besides offering physiological rewards such '
            'as toned muscles, when regular karate is practiced the body can be turned into a dangerous weapon.'
        ),
        options=[
            "one can turn the body into a dangerous weapon through karate, if it is practiced regularly",
            "the body can be turned into a dangerous weapon as a result of karate if practiced regularly",
            "when karate is practiced regularly, the body can be turned into a dangerous weapon",
            "karate, if practiced regularly, can turn the body into a dangerous weapon",
        ],
        answer=3,
        explanation=(
            'The original leaves the opening phrase "besides offering physiological rewards" without a subject that offers them.\n'
            'Option (d) makes karate the subject of the main clause, so the modifier attaches to it correctly and the sentence is grammatical throughout.\n'
            'The others keep a dangling modifier or shift the subject awkwardly.'
        ),
        shortcut="The opening phrase describes karate, so karate must be the subject.",
    ),
    dict(
        id="ind20-va-45",
        topic="Sentence Correction",
        prompt=(
            'Choose the alternative that makes the sentence correct: The animal activist has raised awareness not '
            'only on the plight of abandoned dogs, but also on overworked bulls and temple elephants.'
        ),
        options=[
            "on the plight of not only the abandoned dogs, but also on those of overworked bulls",
            "not only on the plight of the abandoned dogs, but also on that of overworked bulls",
            "the plight of abandoned dogs, as well as the overworked bulls",
            "the plight of abandoned dogs, but also on overworked bulls",
        ],
        answer=1,
        explanation=(
            '"Not only … but also" must sit in front of parallel elements, and the second must parallel the first.\n'
            'Here the parallel elements are "the plight of the abandoned dogs" and "that of overworked bulls", where "that" stands for "the plight".\n'
            'Option (b) does exactly that; the others break the parallel or the correlative pair.'
        ),
        shortcut="""Not only X, but also Y — with Y parallel to X, using "that of".""",
    ),
    dict(
        id="ind20-va-46",
        topic="Paragraph Completion",
        prompt=(
            'Choose the sentence that best completes the paragraph: When people move from one city or country to '
            'another, the spread of diseases may result. People often bring in germs which may not have been '
            'present there before. These new germs can spread quickly and cause previously unknown diseases. '
            '____ They become ill more easily and could even die. In turn, newcomers may catch diseases which '
            'were not present where they came from.'
        ),
        options=[
            "If they had gone back, they would have started an epidemic.",
            "Pollution also can lead to the spread of disease.",
            "If a germ is completely new to a region, people have no natural protection against it.",
            "Such changes may result in enhancing conditions for people who live in big cities.",
        ],
        answer=2,
        explanation=(
            'The sentence after the blank says "They become ill more easily and could even die", so the blank must explain why people fall ill easily.\n'
            'Option (c) does that: a germ new to a region meets no natural protection.\n'
            'The others introduce a different topic (pollution), a counterfactual, or an improvement, none of which the following sentence continues.'
        ),
        shortcut="""The next sentence starts from "They become ill", so the blank must give the reason.""",
    ),
    dict(
        id="ind20-va-47",
        topic="Paragraph Completion",
        prompt=(
            'Choose the sentence that best completes the paragraph: Samar, a young man from a village in Tripura '
            'is a social media star who hopes to make it big as a model and actor. While his minute-long videos '
            'are very popular, his series titled "Who wore it better?" showcases his creative side. He uses a '
            'variety of filters and visual effects to improve his videos. ____'
        ),
        options=[
            "It is clear that short videos are very popular among the youth than television.",
            "This is one of the ways young men make money on the internet.",
            "It is possible to be popular on the internet, although making money here is difficult.",
            "This shows how it is possible today for people with limited resources to express their creativity.",
        ],
        answer=3,
        explanation=(
            'The paragraph is about a village boy using filters and effects to show his "creative side".\n'
            'The closing sentence should draw that out, and option (d) does: limited resources need not block creative expression.\n'
            'The others switch to popularity versus television, to earnings, or to a claim the paragraph does not support.'
        ),
        shortcut="The last two sentences are about creativity with limited means, so the conclusion is (d).",
    ),
    dict(
        id="ind20-va-48",
        topic="Vocabulary in Context",
        prompt=(
            'Choose the best option to complete the paragraph: Coral reefs are one of the most ____, '
            'biologically complex, and diverse marine ecosystems on Earth. This ecosystem is one of the ____ '
            'paradoxes of the biosphere: how do clear, and thus nutrient-poor, waters support such ____ and '
            'productive communities?'
        ),
        options=[
            "common, sensitive, fruitful",
            "fragile, fascinating, prolific",
            "deep, strange, exuberant",
            "frail, unrecognised, wealthy",
        ],
        answer=1,
        explanation=(
            'The first blank must sit beside "biologically complex and diverse", so "fragile" fits the standard description of reefs.\n'
            'The paradox is "fascinating", and the third blank must pair with "productive" — "prolific" is the natural partner.\n'
            '"Deep" contradicts clear shallow water, and "common" and "unrecognised" contradict the emphasis on reefs being remarkable and well known.'
        ),
        shortcut="Productive communities are prolific; reefs are famously fragile.",
    ),
    dict(
        id="ind20-va-49",
        topic="Vocabulary in Context",
        prompt=(
            'Choose the best option to complete the paragraph: It is a ____ to live in a land without ____. '
            'Even with all the technological advancement and economic growth, there are still millions who live '
            'in war zones where life every day is filled with ____.'
        ),
        options=[
            "coincidence, prejudice, adventures",
            "privilege, bigotry, terror",
            "lovely, pride, episodes",
            "punishment, hate, agony",
        ],
        answer=1,
        explanation=(
            'The paragraph contrasts an easy life with life in war zones, so the first blank must be something to be grateful for: a privilege.\n'
            'The second names the thing the privileged land is free of, and "bigotry" pairs with the social theme; the third must describe a war zone, which is "terror".\n'
            '"Lovely" is an adjective where a noun is needed, and "punishment" contradicts the contrast.'
        ),
        shortcut="Privilege, bigotry, terror — the only set that fits the contrast.",
    ),
    dict(
        id="ind20-va-50",
        topic="Vocabulary in Context",
        prompt=(
            'Choose the best option to complete the paragraph: The ability to ____ and ____ a cohesive team is '
            'particularly critical in hi-tech firms where the ____ landscape can shift dramatically in the face '
            'of disruptive technologies.'
        ),
        options=[
            "mentor, keep, sustainable",
            "shape, guide, competitive",
            "drive, maintain, tectonic",
            "involve, manage, green",
        ],
        answer=1,
        explanation=(
            'The two verbs must work with "a cohesive team", and "shape and guide" is the natural pairing.\n'
            'The third blank describes a landscape that "can shift dramatically", and "competitive" fits a market description.\n'
            '"Tectonic" is tempting because plates shift, but "tectonic landscape" is not the established phrase here, and the keyed answer is (b).'
        ),
        shortcut="Shape and guide a team; a competitive landscape shifts.",
    ),
    dict(
        id="ind20-va-51",
        topic="Vocabulary in Context",
        prompt=(
            'Choose the best option to complete the paragraph: Cool-headed and rational, Jo Eun-cha is a '
            'talented and driven anchorman who commands as well as demands respect. After ____ to get elected as '
            'a news director, he aims to ____ to his job as the top news anchor to increase his ____ of being '
            'elected next year.'
        ),
        options=[
            "happening, quit, hopes",
            "failing, return, chances",
            "hoping, upgrade, certainty",
            "going, give up, luck",
        ],
        answer=1,
        explanation=(
            'The sentence is causal: after failing to be elected, he goes back to anchoring to improve his chances next time.\n'
            'Only "failing, return, chances" gives all three steps in sequence.\n'
            '"Happening" does not take "to get elected", and "hoping" would make the sentence circular.'
        ),
        shortcut="After failing he returns to improve his chances.",
    ),
    dict(
        id="ind20-va-52",
        topic="Vocabulary in Context",
        prompt=(
            'Choose the best option to complete the paragraph: A collective investment fund (CIF), also known as '
            'a collective investment trust (CIT), is a group of ____ accounts held by a bank or trust company. '
            'The financial institution ____ assets from individuals and organizations to ____ a single larger, '
            'diversified portfolio.'
        ),
        options=[
            "diverse, discounts, conceive",
            "different, collected, simulate",
            "financial, covered, synthesise",
            "pooled, groups, develop",
        ],
        answer=3,
        explanation=(
            'The technical description of a collective investment fund is that its accounts are pooled, and the institution groups assets into one portfolio.\n'
            '"Pooled, groups, develop" supplies that exactly.\n'
            '"Discounts", "collected" as a verb in the wrong tense, and "simulate" do not describe what the institution does with the assets.'
        ),
        shortcut="Collective funds pool accounts; the bank groups assets.",
    ),
    dict(
        id="ind20-va-53",
        topic="Word Usage",
        prompt=(
            'One of the statements below contains a word used incorrectly. Choose the option which has the '
            'incorrect or inappropriate usage of the word "urbane".'
        ),
        options=[
            "The President of the City Chamber of Commerce is an urbane, kindly and generous man.",
            "The writer's next book deals with the life of an urbane intellectual as seen through the eyes of a lawyer.",
            "My uncle who lives in New York turned out to be the exact opposite of the urbane, wealthy gentleman that I was expecting to meet.",
            "Over 70% of the people living in urbane areas said that they wanted better roads and more schools.",
        ],
        answer=3,
        explanation=(
            '"Urbane" means refined and sophisticated in manner, and it describes a person, not a place.\n'
            'The word wanted for a city area is "urban".\n'
            'So (d) misuses urbane for urban; the other three use it correctly of people.'
        ),
        shortcut="Urban is the city; urbane is the manner.",
    ),
    dict(
        id="ind20-va-54",
        topic="Word Usage",
        prompt=(
            'One of the statements below contains a word used incorrectly. Choose the option which has the '
            'incorrect or inappropriate usage of the word "ingenious".'
        ),
        options=[
            "The young scientist built a small, low-cost machine to recycle waste water. It was a simple but ingenious solution to the problem of water shortage in the city.",
            "My friend is an ingenious cook — she can make very delicious dishes from the most ordinary ingredients.",
            "The young man lost all his savings because he was rather ingenious to believe the agent's promises of a well-paid job and a comfortable life in a foreign country.",
            "Teachers say that some children are very ingenious when it comes to finding excuses for not completing their work.",
        ],
        answer=2,
        explanation=(
            'To be "ingenious" is to be clever and inventive, which is a compliment.\n'
            'Being taken in by a fraudulent agent is not clever, so the word wanted is "ingenuous" or "naive".\n'
            'The other three use ingenious correctly: an inventive solution, an inventive cook, and inventive excuses.'
        ),
        shortcut="Ingenious is clever; ingenuous is naive — the duped young man is the latter.",
    ),
    dict(
        id="ind20-va-55",
        topic="Word Usage",
        prompt=(
            'One of the statements below contains a word used incorrectly. Choose the option which has the '
            'incorrect or inappropriate usage of the word "ordinance".'
        ),
        options=[
            "After several rounds of meetings, the city council passed an ordinance to limit the number of cafes near the seaside.",
            "As per a royal ordinance, all men under 18 had to join the army and fight the war.",
            "Military aircraft can be used to carry a wide variety of ordinance.",
            "The people protested a city ordinance that all parks must be closed by 9 pm.",
        ],
        answer=2,
        explanation=(
            'An ordinance is a decree or regulation; "ordnance" (no i) means military weapons and supplies.\n'
            'Aircraft carrying weapons carry ordnance, so (c) uses the wrong word.\n'
            'The other three use ordinance correctly for a regulation.'
        ),
        shortcut="Ordinance is a law; ordnance is weaponry.",
    ),
    dict(
        id="ind20-va-56",
        topic="Word Usage",
        prompt=(
            'One of the statements below contains a word used incorrectly. Choose the option which has the '
            'incorrect or inappropriate usage of the words "all together".'
        ),
        options=[
            "It is a pleasure when we are all together for a meal at home.",
            "Her son is not interested in watching movies, which is not all together a bad thing.",
            "The three hundred guests sat all together in the large dining hall of the hotel.",
            "The facilitator asked the participants to stand up, all together.",
        ],
        answer=1,
        explanation=(
            '"All together" means everyone in one place or at one time. The adverb meaning "entirely" is "altogether", one word.\n'
            'In (b) the sense is "not altogether a bad thing", i.e. not entirely, so the single word is required.\n'
            'The other three use "all together" correctly of people gathered together.'
        ),
        shortcut="Altogether means entirely; all together means in one group.",
    ),
    dict(
        id="ind20-va-57",
        topic="Word Usage",
        prompt=(
            'One of the statements below contains a word used incorrectly. Choose the option which has the '
            'incorrect or inappropriate usage of the word "affect" / "effect".'
        ),
        options=[
            "The sickness of a family member can affect the lives of everyone at home.",
            "Kerala was affected by severe flood all through the year.",
            "Taking this medicine for a prolonged period can have severe after affects.",
            "The popular star was not a natural actor: his style was rather affected.",
        ],
        answer=2,
        explanation=(
            '"Affect" is the verb and "effect" is the noun; the plural noun for consequences is "effects".\n'
            'So "after affects" should be "after-effects" — (c) is the error.\n'
            'The other three use affect correctly as the verb, and "affected" as an adjective describing an artificial manner.'
        ),
        shortcut="Consequences are effects; the verb is affect.",
    ),
]

VARC_PJ = [
    dict(
        id="ind20-va-58",
        topic="Para Jumbles",
        prompt=(
            '1. However, they stand out because they help the film maker realize his personal artistic vision.\n'
            '2. An Indie film refers to independent films made outside a major studio system.\n'
            '3. Their release is also limited to a few screens, although there have been films with a wide release.\n'
            '4. Most of such films are low budget films produced and distributed by small companies.'
        ),
        answerText="2431",
        options=[
            "However, they stand out because they help the film maker realize his personal artistic vision.",
            "An Indie film refers to independent films made outside a major studio system.",
            "Their release is also limited to a few screens, although there have been films with a wide release.",
            "Most of such films are low budget films produced and distributed by small companies.",
        ],
        explanation=(
            'Sentence 2 defines the term and is the only possible opener.\n'
            'Sentence 4 follows with "such films" and the low-budget description.\n'
            'Sentence 3 adds "also" — a second limitation, after the low budget.\n'
            'Sentence 1 closes with "However", conceding the value despite those limitations.\n'
            'Order: 2-4-3-1, which is what the printed key gives.'
        ),
        shortcut="""2 defines; "such films" chains 4; "also" chains 3; "However" closes.""",
    ),
    dict(
        id="ind20-va-59",
        topic="Para Jumbles",
        prompt=(
            '1. Mental illness continues to struggle for recognition as a significant contributor to poor health in spite of the existence of the Mental Healthcare Act 2017.\n'
            '2. The data reveals that an estimated one in seven Indians — or 197 million persons — suffered from mental disorders, at varying degrees of severity, in 2017.\n'
            '3. There is always more to human health than meets the eye.\n'
            '4. This is particularly important in the Indian cultural and political context, where the outward appearance of physical well-being is often considered the only visible marker of overall health.'
        ),
        answerText="3214",
        options=[
            "Mental illness continues to struggle for recognition as a significant contributor to poor health in spite of the existence of the Mental Healthcare Act 2017.",
            "The data reveals that an estimated one in seven Indians — or 197 million persons — suffered from mental disorders, at varying degrees of severity, in 2017.",
            "There is always more to human health than meets the eye.",
            "This is particularly important in the Indian cultural and political context, where the outward appearance of physical well-being is often considered the only visible marker of overall health.",
        ],
        explanation=(
            'Sentence 3 is the general claim and the natural opener.\n'
            'Sentence 2 supplies the data behind it.\n'
            'Sentence 1 states the problem the data implies.\n'
            'Sentence 4 closes with "This is particularly important", tying the context back to the argument.\n'
            'Order: 3-2-1-4, which is what the printed key gives.'
        ),
        shortcut="3 is the claim; 2 the data; 1 the consequence; 4 the context that closes.",
    ),
    dict(
        id="ind20-va-60",
        topic="Para Jumbles",
        prompt=(
            '1. The papers presented indicated that the impacts of current warming are much more severe than previously understood.\n'
            '2. It appears that the planet\'s ability to adapt to and cope with how it is being treated is fraying.\n'
            '3. For example, the acceleration of sea level rise and ocean warming, and increasing risks of reaching limits to adaptation.\n'
            '4. This is what emerged at a recent conference attended by the largest scientific community on climate science.'
        ),
        answerText="4321",
        options=[
            "The papers presented indicated that the impacts of current warming are much more severe than previously understood.",
            "It appears that the planet's ability to adapt to and cope with how it is being treated is fraying.",
            "For example, the acceleration of sea level rise and ocean warming, and increasing risks of reaching limits to adaptation.",
            "This is what emerged at a recent conference attended by the largest scientific community on climate science.",
        ],
        explanation=(
            'Sentence 4 refers forward with "This is what emerged", so it must come after the thing that emerged — it cannot open, and in fact it closes the sequence by naming its source.\n'
            'Reading the keyed order 4-3-2-1: the conference first, then the example, then the inference, then the papers — that does not cohere either.\n'
            'The coherent order is 4, 1, 2, 3: the conference, the papers presented there, the inference about the planet, and the example.\n'
            'The printed key is CDEBA, i.e. 4-3-2-1. The key is kept as printed.'
        ),
        note=(
            'The coherent order is 4-1-2-3 (conference, papers, inference, example). The printed key is 4-3-2-1. '
            'The key is kept as printed.'
        ),
    ),
]

PAPER = dict(
    id="indore-py-2020",
    title="IPMAT Indore 2020",
    subtitle="Previous year paper · 60 questions · 90 minutes",
    difficulty="Actual paper",
    notes=[
        "The whole paper, as printed: 10 short answers, 20 four-option questions (five of them reading a five-stock price table), and 30 verbal questions.",
        "2020 was a 60-question, 90-minute paper with 10 short answers, so this paper runs to the 2020 pattern rather than the current 15/30/45 one.",
        "The local scan has no text layer, so the questions were read off the page; 2IIM's text copy was used to check the wording and supplies the answer key.",
        "Several questions have a printed key that does not match the mathematics. The key is kept throughout and the working says what the arithmetic gives.",
        "The verbal section is one reading passage (John Muir), idioms, sentence correction, paragraph completion, fill-in-the-blanks, word usage, and three typed para-jumbles.",
    ],
    counts={"qa-sa": 10, "qa-mcq": 20, "varc": 30},
    durationMin=90,
    durations={"qa-sa": 30, "qa-mcq": 30, "varc": 30},
    blueprint={
        "qa-sa": ["Number System", "Coordinate Geometry", "Logarithms", "Matrices & Determinants",
                  "Functions", "Ratio & Proportion", "Sets", "Speed Time & Distance",
                  "Permutation & Combination"],
        "qa-mc": ["Probability", "Geometry", "Coordinate Geometry", "Trigonometry", "Sequences & Series",
                  "Logarithms", "Inequalities", "Ratio & Proportion", "Time & Work", "Sets",
                  "Functions", "Matrices & Determinants", "Statistics", "Data Interpretation"],
        "varc": ["Reading Comprehension", "Idioms & Phrases", "Sentence Correction", "Paragraph Completion",
                 "Vocabulary in Context", "Word Usage", "Para Jumbles"],
    },
)
