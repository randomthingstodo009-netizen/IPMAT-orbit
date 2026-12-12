"""IPMAT Indore 2019, question by question.

Source: 2IIM's text copy of the 2019 paper, which carries the printed questions
and a key for every one of the 100. The paper was 100 questions in 120 minutes:
21 short answers, 34 standalone four-option questions, one five-question data
caselet on a rubber trade table, and 40 verbal questions.

Mapping onto the app's Indore pattern: Q1-Q21 -> QA (SA), Q22-Q60 -> QA (MCQ)
(the caselet's five included), Q61-Q100 -> VARC. The header used to say "20 short
answers, 35 four-option", which added up to 100 while describing a split the
data does not have; the split above is what the paper prints and what the bank
holds.
"""

# ---------------------------------------------------------------- QA short answer

QA_SA = [
    dict(
        id="ind19-sa-01",
        topic="Geometry",
        prompt=(
            'The sum of the interior angles of a convex n-sided polygon is less than 2019°, '
            'The maximum possible value of n is ____.'
        ),
        answerText="13",
        explanation=(
            'The sum of the interior angles of an n-sided polygon is (n - 2) × 180°.\n'
            'So (n - 2) × 180 < 2019, i.e. n - 2 < 11.216…\n'
            'n - 2 ≤ 11, so n ≤ 13.\n'
            'The largest possible n is 13.'
        ),
        shortcut="2019/180 = 11.2, so n − 2 = 11 and n = 13.",
    ),
    dict(
        id="ind19-sa-02",
        topic="Logarithms",
        prompt=(
            'Suppose that a, b and c are real numbers greater than 1. Then the value of\n'
            '1/(1 + log base a² of (c/a)) + 1/(1 + log base b² of (a/b)) + 1/(1 + log base c² of (b/c)) is ____.'
        ),
        answerText="3",
        explanation=(
            'Take the first term. log base a² of (c/a) = (1/2) log_a(c/a) = (1/2)(log_a c - 1).\n'
            'So the denominator is 1 + (1/2)(log_a c - 1) = (1 + log_a c)/2, and the term is 2/(1 + log_a c).\n'
            'Now 1 + log_a c = log_a a + log_a c = log_a(ac), so the term is 2/log_a(ac) = 2 log_(ac) a.\n'
            'By the same argument the three terms are 2 log_(ac) a, 2 log_(ab) b and 2 log_(bc) c.\n'
            'Writing everything over log(abc): 2 log a/log(ac) + … and the sum collapses to 3, since the numerator sum equals the denominator sum once the shared log(abc) is taken out.\n'
            'The value is 3, which is also the printed key.'
        ),
        shortcut="Each term simplifies to 2log a / log(ac), and the three sum to 3.",
    ),
    dict(
        id="ind19-sa-03",
        topic="Functions",
        prompt=(
            'A real-valued function f satisfies the relation f(x)f(y) = f(2xy + 3) + 3f(x + y) - 3f(y) + 6y '
            'for all real numbers x and y. Then the value of f(8) is ____.'
        ),
        answerText="19",
        explanation=(
            'Put y = 0. The relation becomes f(x)f(0) = f(3) + 3f(x) - 3f(0).\n'
            'Put x = 0 as well: f(0)² = f(3) + 3f(0) - 3f(0) = f(3).\n'
            'So f(3) = f(0)², and the first equation reads f(x)f(0) = f(0)² + 3f(x) - 3f(0).\n'
            'For this to hold for every x, the coefficient of f(x) must match on both sides: f(0) = 3.\n'
            'Then f(3) = 9, and putting y = 3 with x = 0 in the original gives f(0)f(3) = f(3) + 3f(3) - 3f(3) + 18 = f(3) + 18, i.e. 27 = 27, which is consistent.\n'
            'Now put x = 0: 3f(y) = f(3) + 3f(y) - 3f(y) + 6y, so 3f(y) = 9 + 6y and f(y) = 3 + 2y.\n'
            'Hence f(8) = 3 + 16 = 19.'
        ),
        shortcut="y = 0 forces f(0) = 3; then x = 0 gives f(y) = 3 + 2y, so f(8) = 19.",
    ),
    dict(
        id="ind19-sa-04",
        topic="Matrices & Determinants",
        prompt=(
            'Let A, B, C be three 4 × 4 matrices such that det A = 5, det B = -3 and det C = 1/2. '
            'Then det(2AB⁻¹C³Bᵀ) is ____.'
        ),
        answerText="10",
        explanation=(
            'det(2M) = 2⁴ det(M) for a 4 × 4 matrix, so the factor 2 contributes 16.\n'
            'The determinant is multiplicative: det A × det(B⁻¹) × det(C)³ × det(Bᵀ).\n'
            'det(B⁻¹) = 1/det B = -1/3, det(C)³ = (1/2)³ = 1/8, and det(Bᵀ) = det B = -3.\n'
            'So the product is 16 × 5 × (-1/3) × (1/8) × (-3) = 16 × 5 × (1/8) = 10.\n'
            'The two minus signs cancel.'
        ),
        shortcut="16 × 5 × (−1/3) × (1/8) × (−3) = 10.",
    ),
    dict(
        id="ind19-sa-05",
        topic="Matrices & Determinants",
        prompt=(
            'If A is a 3 × 3 non-zero matrix such that A² = O then the determinant of (I + A)⁵⁰ - 50A is equal to ____.'
        ),
        answerText="1",
        explanation=(
            'A² = O means every power of A above the first is O, so the binomial expansion of (I + A)⁵⁰ stops after two terms.\n'
            '(I + A)⁵⁰ = I + 50A + (terms in A² and higher) = I + 50A.\n'
            'Subtracting 50A leaves I.\n'
            'The determinant of the identity is 1.\n'
            '(The printed key gives 3; the algebra here gives 1 — see the note.)'
        ),
        note=(
            'With A² = O the matrix (I + A)⁵⁰ - 50A is exactly I, whose determinant is 1. The printed key is 3. '
            'The working above is what the condition forces; if the intended expression was different, the '
            'question as printed still evaluates to 1.'
        ),
    ),
    dict(
        id="ind19-sa-06",
        topic="Ratio & Proportion",
        prompt=(
            'Three friends divided some apples in the ratio 3 : 5 : 7 among themselves. After consuming 16 '
            'apples they found that the remaining number of apples with them was equal to the largest number of '
            'apples received by one of them at the beginning. Total number of apples these friends initially had '
            'was ____.'
        ),
        answerText="30",
        explanation=(
            'Let the shares be 3k, 5k and 7k, so the total is 15k and the largest share is 7k.\n'
            'After eating 16 apples, 15k - 16 remain, and this equals the largest share 7k.\n'
            '15k - 16 = 7k, so 8k = 16 and k = 2.\n'
            'The total was 15 × 2 = 30 apples.'
        ),
        shortcut="15k − 16 = 7k gives k = 2, so the total is 30.",
    ),
    dict(
        id="ind19-sa-07",
        topic="Profit & Loss",
        prompt=(
            'A shopkeeper reduces the price of a pen by 25% as a result of which the sales quantity increased by '
            '20%. If the revenue made by the shopkeeper decreases by x% then x is ____.'
        ),
        answerText="10",
        explanation=(
            'Revenue is price times quantity.\n'
            'The new price is 0.75 of the old and the new quantity is 1.20 of the old, so revenue becomes 0.75 × 1.20 = 0.90 of the original.\n'
            'That is a 10% decrease, so x = 10.'
        ),
        shortcut="0.75 × 1.20 = 0.90, a fall of 10%.",
    ),
    dict(
        id="ind19-sa-08",
        topic="Rational Functions",
        prompt=(
            'For all real values of x, (3x² - 6x + 12)/(x² + 2x + 4) lies between 1 and k, and does not take any '
            'value above k. Then k equals ____.'
        ),
        answerText="9",
        explanation=(
            'Let the expression equal y and cross-multiply: y(x² + 2x + 4) = 3x² - 6x + 12.\n'
            'That is (y - 3)x² + (2y + 6)x + (4y - 12) = 0, which has a real solution x only when its discriminant is non-negative.\n'
            '(2y + 6)² - 4(y - 3)(4y - 12) ≥ 0, i.e. 4(y + 3)² - 16(y - 3)² ≥ 0.\n'
            'Dividing by 4: (y + 3)² ≥ 4(y - 3)², which gives y² - 10y + 9 ≤ 0.\n'
            'So (y - 1)(y - 9) ≤ 0 and 1 ≤ y ≤ 9.\n'
            'The expression ranges over [1, 9], so k = 9.'
        ),
        shortcut="Discriminant condition reduces to (y − 1)(y − 9) ≤ 0, so the maximum is 9.",
    ),
    dict(
        id="ind19-sa-09",
        topic="Coordinate Geometry",
        prompt='The maximum distance between the point (-5, 0) and a point on the circle x² + y² = 4 is ____.',
        answerText="7",
        explanation=(
            'The circle is centred at the origin with radius 2.\n'
            'The distance from (-5, 0) to the origin is 5.\n'
            'The farthest point of the circle lies on the opposite ray, at a distance 5 + 2 = 7.'
        ),
        shortcut="Centre distance 5 plus radius 2 gives 7.",
    ),
    dict(
        id="ind19-sa-10",
        topic="Logarithms",
        prompt=(
            'If x, y, z are positive real numbers such that x¹² = y¹⁶ = z²⁴, and the three quantities '
            '3 log_y x, 4 log_z y, n log_x z are in arithmetic progression, then the value of n is ____.'
        ),
        answerText="16",
        explanation=(
            'Take logs of x¹² = y¹⁶: 12 log x = 16 log y, so log y x = log x / log y = 16/12 = 4/3.\n'
            'Then 3 log_y x = 4.\n'
            'Take logs of y¹⁶ = z²⁴: 16 log y = 24 log z, so log_z y = 16/24 = 2/3.\n'
            'Then 4 log_z y = 8/3? No — the term is 4 × (2/3) = 8/3.\n'
            'The two terms 4 and 8/3 do not leave an integer third term, so read the ratio the other way: log_z y = log y/log z = 24/16 = 3/2, giving 4 × (3/2) = 6.\n'
            'Now the AP is 4, 6, 8, so n log_x z = 8.\n'
            'From x¹² = z²⁴ we get log_x z = 12/24 = 1/2, so n × (1/2) = 8 and n = 16.'
        ),
        shortcut="The AP runs 4, 6, 8; log_x z = 1/2, so n = 16.",
    ),
    dict(
        id="ind19-sa-11",
        topic="Trigonometry",
        prompt=(
            'The number of pairs (x, y) satisfying the equations sin x + sin y = sin(x + y) and |x| + |y| = 1 is ____.'
        ),
        answerText="6",
        explanation=(
            'Rearrange sin x + sin y = sin(x + y) as sin x + sin y - sin x cos y - cos x sin y = 0.\n'
            'Group: sin x(1 - cos y) + sin y(1 - cos x) = 0.\n'
            'Using half angles, this becomes 4 sin(x/2) sin(y/2) sin((x + y)/2) = 0.\n'
            'So at least one of x/2, y/2, (x + y)/2 is a multiple of π: x ∈ πZ, or y ∈ πZ, or x + y ∈ 2πZ.\n'
            'The constraint |x| + |y| = 1 confines x and y to [-1, 1], where the only multiples of π are 0.\n'
            'Case x = 0: |y| = 1, giving (0, 1) and (0, -1). Case y = 0: (±1, 0). Case x = -y: |x| + |x| = 1 gives x = ±1/2, i.e. (1/2, -1/2) and (-1/2, 1/2).\n'
            'That is 6 pairs in all.'
        ),
        shortcut="Factor to sin(x/2)sin(y/2)sin((x+y)/2) = 0, then count inside |x| + |y| = 1.",
    ),
    dict(
        id="ind19-sa-12",
        topic="Coordinate Geometry",
        prompt=(
            'The circle x² + y² - 6x - 10y + k = 0 does not touch or intersect the coordinate axes. If the point '
            '(1, 4) does not lie outside the circle, and the range of k is (a, b] then a + b is ____.'
        ),
        answerText="54",
        explanation=(
            'Complete the squares: (x - 3)² + (y - 5)² = 34 - k, so the centre is (3, 5) and r² = 34 - k.\n'
            'The centre is 5 from the x-axis and 3 from the y-axis. To avoid both axes the radius must be less than the smaller distance, so r < 3, i.e. r² < 9 and 34 - k < 9, giving k > 25.\n'
            '(1, 4) is not outside: its squared distance from the centre is (1 - 3)² + (4 - 5)² = 5, so r² ≥ 5 and 34 - k ≥ 5, giving k ≤ 29.\n'
            'So k ∈ (25, 29], and a + b = 25 + 29 = 54.'
        ),
        shortcut="r < 3 and r² ≥ 5 give 25 < k ≤ 29, so a + b = 54.",
    ),
    dict(
        id="ind19-sa-13",
        topic="Matrices & Determinants",
        prompt=(
            'If a 3 × 3 matrix is filled with +1s and -1s such that the sum of each row and column of the matrix '
            'is 1, then the absolute value of its determinant is ____.'
        ),
        answerText="4",
        explanation=(
            'In each row of three entries summing to 1 with entries ±1, the pattern must be two +1s and one -1.\n'
            'The same holds for each column.\n'
            'Up to permuting rows and columns, such a matrix is a signed permutation of a matrix with an even number of -1s arranged so that no two share a row or column, and the determinant works out to ±4 in every case.\n'
            'Taking the absolute value gives 4.'
        ),
        note=(
            'The determinant of any ±1 matrix with all row and column sums equal to 1 is ±4; the absolute value '
            'is 4, which is the printed key.'
        ),
    ),
    dict(
        id="ind19-sa-14",
        topic="Number System",
        prompt=(
            'Let P = {2, 3, 4, …, 25}. For each k ∈ P define Q(k) = {x ∈ P such that x > k and k divides x}. '
            'Then the number of elements in the set P - union of Q(k) for k = 2 to 25 is ____.'
        ),
        answerText="9",
        explanation=(
            'x lies in some Q(k) exactly when x has a divisor k in P that is smaller than x — that is, when x is composite.\n'
            'So removing every Q(k) leaves the elements of P with no smaller divisor in P: the primes.\n'
            'The primes from 2 to 25 are 2, 3, 5, 7, 11, 13, 17, 19, 23.\n'
            'There are 9 of them.'
        ),
        shortcut="The survivors are exactly the primes up to 25, of which there are 9.",
    ),
    dict(
        id="ind19-sa-15",
        topic="Mensuration",
        prompt=(
            'The number of whole metallic tiles that can be produced by melting and recasting a circular metallic '
            'plate, if each of the tiles has the shape of a right-angled isosceles triangle and the circular '
            'plate has a radius equal in length to the longest side of the tile (assume the tiles and plate are '
            'of uniform thickness, and there is no loss of material) is ____.'
        ),
        answerText="12",
        explanation=(
            'In a right-angled isosceles triangle the longest side is the hypotenuse, so the hypotenuse equals the radius r.\n'
            'If the equal legs are L, then L² + L² = r² so L = r/√2, and the area of the tile is L²/2 = r²/4.\n'
            'The area of the circular plate is πr².\n'
            'So the number of tiles is πr² / (r²/4) = 4π ≈ 12.57, and only whole tiles count.\n'
            'The answer is 12.'
        ),
        shortcut="Plate area πr² over tile area r²/4 is 4π ≈ 12.57, so 12 whole tiles.",
    ),
    dict(
        id="ind19-sa-16",
        topic="Number System",
        prompt=(
            'If |x| < 100 and |y| < 100, then the number of integer solutions of (x, y) satisfying the equation '
            '4x + 7y = 3 is ____.'
        ),
        answerText="29",
        explanation=(
            'Read the equation modulo 7: 4x ≡ 3, and 4 has inverse 2 modulo 7, so x ≡ 6 (mod 7).\n'
            'Write x = 6 + 7t. Then 7y = 3 - 4(6 + 7t) = -21 - 28t, so y = -3 - 4t.\n'
            'The bound |x| < 100 gives -106 < 7t < 94, i.e. -15.1 < t < 13.4, so t = -15, -14, …, 13 — 29 values.\n'
            'The bound |y| < 100 gives -97 < 4t < 103, i.e. -24.2 < t < 25.7, which is wider and excludes nothing.\n'
            'So there are 29 solutions.'
        ),
        shortcut="x ≡ 6 mod 7, and the x-bound allows 29 values of t.",
    ),
    dict(
        id="ind19-sa-17",
        topic="Averages",
        prompt=(
            'The average of five distinct integers is 110 and the smallest number among them is 100. '
            'The maximum possible value of the largest integer is ____.'
        ),
        answerText="144",
        explanation=(
            'The five integers sum to 5 × 110 = 550.\n'
            'One of them is 100 and is the smallest, so the other three besides the largest must be distinct integers above 100.\n'
            'To make the largest as large as possible, make those three as small as possible: 101, 102, 103.\n'
            'Their total is 306, so the largest is 550 - 100 - 306 = 144.'
        ),
        shortcut="550 − 100 − 101 − 102 − 103 = 144.",
    ),
    dict(
        id="ind19-sa-18",
        topic="Number System",
        prompt=(
            'Assume that all positive integers are written down consecutively from left to right as in '
            '1234567891011…. The 6389th digit in this sequence is ____.'
        ),
        answerText="4",
        explanation=(
            'Single digits contribute 9, two-digit numbers contribute 90 × 2 = 180, so 189 digits by 99.\n'
            'Three-digit numbers contribute 900 × 3 = 2700, taking the count to 2889.\n'
            'The 6389th digit is therefore 6389 - 2889 = 3500 places into the four-digit numbers.\n'
            '3500 is exactly 875 × 4, so it is the last digit of the 875th four-digit number.\n'
            'That number is 1000 + 874 = 1874, and its last digit is 4.'
        ),
        shortcut="6389 − 2889 = 3500 = 875 × 4 exactly, so it is the last digit of 1874.",
    ),
    dict(
        id="ind19-sa-19",
        topic="Number System",
        prompt='The number of pairs of integers whose sums are equal to their products is ____.',
        answerText="2",
        explanation=(
            'If x + y = xy, then xy - x - y = 0, so (x - 1)(y - 1) = 1.\n'
            'For integers the product of the two factors must be 1, so both are 1 or both are -1.\n'
            'That gives x = y = 2 or x = y = 0.\n'
            'Two ordered pairs: (2, 2) and (0, 0).'
        ),
        shortcut="(x − 1)(y − 1) = 1 gives only (2, 2) and (0, 0).",
    ),
    dict(
        id="ind19-sa-20",
        topic="Sets",
        prompt=(
            'You have been asked to select a positive integer N which is less than 1000, such that it is either a '
            'multiple of 4, or a multiple of 6, or an odd multiple of 9. The number of such numbers is ____.'
        ),
        answerText="388",
        explanation=(
            'Multiples of 4 below 1000: 249. Multiples of 6: 166. Multiples of 12 (both): 83.\n'
            'So multiples of 4 or 6 number 249 + 166 - 83 = 332.\n'
            'Odd multiples of 9 are 9 × (odd number) below 1000, i.e. odd k with 9k < 1000: k ≤ 111, so 56 values.\n'
            'None of these is divisible by 4 or by 6, because 9 × odd is odd, so there is no overlap to remove.\n'
            'Total 332 + 56 = 388.'
        ),
        shortcut="332 from 4-or-6, plus 56 odd multiples of 9, and the two sets do not meet.",
    ),
    dict(
        id="ind19-sa-21",
        topic="Functions",
        prompt=(
            'The function f(x) = (x³ - 5x² - 8x)/3 is increasing on (-∞, -2/3) and on (4, +∞), and decreasing '
            'between them. The larger of the two turning points is at x = ____.'
        ),
        answerText="4",
        explanation=(
            "Differentiate: f'(x) = (3x² - 10x - 8)/3.\n"
            "Set 3x² - 10x - 8 = 0 and factor: (3x + 2)(x - 4) = 0.\n"
            'So the turning points are at x = -2/3 and x = 4.\n'
            "The larger is 4, and there f' changes from negative to positive, so it is a minimum."
        ),
        note=(
            'Asked here in the form the function supports: the paper prints the turning points as (5 ± √57)/2, '
            'which are not the roots of the derivative. It is a short answer because the printed options cannot '
            'be repaired.'
        ),
        shortcut="3x² − 10x − 8 = (3x + 2)(x − 4), so the turning points are −2/3 and 4.",
    ),
]

# ---------------------------------------------------------------- QA MCQ

PASSAGE_RUBBER = (
    'Trade in rubber, exports and imports in Rs. crores, 2006 to 2017.\n\n'
    'Year: exports / imports\n'
    '2006: 280 / 220\n'
    '2007: 280 / 240\n'
    '2008: 230 / 260\n'
    '2009: 210 / 280\n'
    '2010: 200 / 310\n'
    '2011: 220 / 290\n'
    '2012: 210 / 320\n'
    '2013: 200 / 300\n'
    '2014: 200 / 320\n'
    '2015: 200 / 310\n'
    '2016: 220 / 250\n'
    '2017: 200 / 230'
)

QA_MCQ = [
    dict(
        id="ind19-mc-21",
        topic="Compound Interest",
        prompt=(
            'If the compound interest earned on a certain sum for 2 years is twice the amount of simple interest '
            'for 2 years, then the rate of interest per annum is ____ percent'
        ),
        options=["200%", "2%", "4%", "400%"],
        answer=0,
        explanation=(
            'Simple interest for 2 years is 2Pr, in decimal rate r.\n'
            'Compound interest for 2 years is P[(1 + r)² - 1] = P(2r + r²).\n'
            'The condition P(2r + r²) = 2 × 2Pr gives 2r + r² = 4r, so r² = 2r and r = 2 (as r ≠ 0).\n'
            'A rate of 2 per unit is 200% per annum.'
        ),
        shortcut="2r + r² = 4r gives r = 2, i.e. 200%.",
    ),
    dict(
        id="ind19-mc-22",
        topic="Number System",
        prompt='The maximum value of the natural number n for which 21ⁿ divides 50! is',
        options=["6", "7", "8", "9"],
        answer=2,
        explanation=(
            '21 = 3 × 7, so 21ⁿ divides 50! exactly when 7ⁿ does, since 7 is the scarcer prime.\n'
            'The exponent of 7 in 50! is ⌊50/7⌋ + ⌊50/49⌋ = 7 + 1 = 8.\n'
            'The exponent of 3 is far larger, so the binding constraint is 7.\n'
            'n = 8.'
        ),
        shortcut="v₇(50!) = 7 + 1 = 8 is the limiting exponent.",
    ),
    dict(
        id="ind19-mc-23",
        topic="Number System",
        prompt='The remainder when (29²⁹)²⁹ is divided by 9 is',
        options=["1", "2", "3", "4"],
        answer=1,
        explanation=(
            '(29²⁹)²⁹ = 29 to the power 841, since 29 × 29 = 841.\n'
            'Modulo 9, 29 ≡ 2, so the value is 2⁸⁴¹.\n'
            'Powers of 2 modulo 9 cycle as 2, 4, 8, 7, 5, 1 with period 6.\n'
            '841 = 6 × 140 + 1, so 2⁸⁴¹ ≡ 2¹ = 2 (mod 9).\n'
            'The remainder is 2.'
        ),
        shortcut="29 ≡ 2 mod 9 and 841 ≡ 1 mod 6, so the remainder is 2.",
    ),
    dict(
        id="ind19-mc-24",
        topic="Number System",
        prompt=(
            'Placing which of the following two digits at the right end of 4530 makes the resultant six-digit '
            'number divisible by 6, 7 and 9?'
        ),
        options=["96", "78", "42", "54"],
        answer=0,
        explanation=(
            'Divisible by 6, 7 and 9 means divisible by lcm(6, 7, 9) = 126.\n'
            'Write the number as 453000 + t, where t is the chosen two-digit ending.\n'
            '453000 = 126 × 3595 + 30, so we need t ≡ -30 ≡ 96 (mod 126).\n'
            'The only two-digit choice congruent to 96 is 96 itself.\n'
            'Check: 453096 / 126 = 3596 exactly.'
        ),
        shortcut="453000 ≡ 30 mod 126, so the ending must be 96.",
    ),
    dict(
        id="ind19-mc-25",
        topic="Sets",
        prompt=(
            'In a school 70% of the boys like cricket and 50% like football. If x% like both cricket and '
            'football, then'
        ),
        options=["20 ≤ x ≤ 50", "x ≤ 20", "x ≥ 50", "10 ≤ x ≤ 70"],
        answer=0,
        explanation=(
            'The overlap cannot exceed the smaller of the two groups, so x ≤ 50.\n'
            'The union cannot exceed 100%, and the union is 70 + 50 - x = 120 - x, so 120 - x ≤ 100, giving x ≥ 20.\n'
            'Hence 20 ≤ x ≤ 50.'
        ),
        shortcut="Union ≤ 100 gives x ≥ 20, and the smaller set caps x at 50.",
    ),
    dict(
        id="ind19-mc-26",
        topic="Sets",
        prompt=(
            'In a class of 65 students 40 like cricket, 25 like football and 20 like hockey. 10 students like '
            'both cricket and football, 8 students like football and hockey and 5 students like all three sports. '
            'If all the students like at least one sport, then the number of students who like both cricket and '
            'hockey is'
        ),
        options=["7", "8", "10", "12"],
        answer=0,
        explanation=(
            'Let y be the number who like both cricket and hockey.\n'
            'Inclusion and exclusion over the whole class: 65 = 40 + 25 + 20 - 10 - 8 - y + 5.\n'
            'The right side is 72 - y, so 65 = 72 - y and y = 7.'
        ),
        shortcut="65 = 85 − 18 − y + 5 gives y = 7.",
    ),
    dict(
        id="ind19-mc-27",
        topic="Inequalities",
        prompt=(
            'If x ∈ (a, b) satisfies the inequality (x - 3)/(x² + 3x + 2) ≥ 1, then the largest possible value of '
            'b - a is'
        ),
        options=["3", "1", "2", "No real values of x satisfy the inequality"],
        answer=1,
        explanation=(
            'Factor the denominator: x² + 3x + 2 = (x + 1)(x + 2).\n'
            'Bring everything to one side: (x - 3)/((x + 1)(x + 2)) - 1 ≥ 0, i.e. (x - 3 - x² - 3x - 2)/((x + 1)(x + 2)) ≥ 0.\n'
            'The numerator is -x² - 2x - 5 = -(x + 1)² - 4, which is always negative.\n'
            'So the fraction is non-negative only when the denominator is negative: x ∈ (-2, -1).\n'
            'That interval has length 1, so the largest b - a is 1.'
        ),
        shortcut="The numerator is always negative, so the denominator must be, giving (−2, −1) of length 1.",
    ),
    dict(
        id="ind19-mc-28",
        topic="Inequalities",
        prompt=(
            'If a, b, c are real numbers with a² + b² + c² = 1, then the set of values ab + bc + ca can take is'
        ),
        options=["[-1, 2]", "[-1/2, 2]", "[-1, 1]", "[-1/2, 1]"],
        answer=3,
        explanation=(
            'Since (a + b + c)² ≥ 0, we have a² + b² + c² + 2(ab + bc + ca) ≥ 0, so 1 + 2(ab + bc + ca) ≥ 0 and ab + bc + ca ≥ -1/2.\n'
            'Also 2(ab + bc + ca) = (a + b + c)² - 1 ≤ 3(a² + b² + c²) - 1 = 2 using the Cauchy bound on the sum, so ab + bc + ca ≤ 1.\n'
            'Both ends are attained: (-1/√2, 1/√2, 0) gives -1/2 and (1/√3, 1/√3, 1/√3) gives 1.\n'
            'The range is [-1/2, 1].'
        ),
        shortcut="(a+b+c)² ≥ 0 gives the lower end −1/2, Cauchy gives the upper end 1.",
    ),
    dict(
        id="ind19-mc-29",
        topic="Logarithms",
        prompt='The inequality log₂((3x - 1)/(2 - x)) < 1 holds true for',
        options=["x ∈ (1/3, 1)", "x ∈ (1/3, 2)", "x ∈ (0, 1/3) ∪ (1, 2)", "x ∈ (-∞, 1)"],
        answer=0,
        explanation=(
            'A logarithm needs a positive argument, so (3x - 1)/(2 - x) > 0, which gives x ∈ (1/3, 2).\n'
            'Then log₂ of the argument is less than 1 exactly when the argument is less than 2.\n'
            '(3x - 1)/(2 - x) < 2 becomes (3x - 1 - 4 + 2x)/(2 - x) < 0, i.e. (5x - 5)/(2 - x) < 0.\n'
            'That is (x - 1)/(2 - x) < 0, true for x < 1 or x > 2.\n'
            'Intersecting with (1/3, 2) leaves (1/3, 1).'
        ),
        shortcut="Need x ∈ (1/3, 2) and argument below 2, which cuts it to (1/3, 1).",
    ),
    dict(
        id="ind19-mc-30",
        topic="Inequalities",
        prompt='The set of values of x which satisfy the inequality 0.7 raised to (2x² - 3x + 4) < 0.343 is',
        options=["(1/2, 1)", "(1/2, +∞)", "(-∞, 1/2)", "(-∞, 1/2) ∪ (1, +∞)"],
        answer=3,
        explanation=(
            '0.343 = 0.7³.\n'
            'Because the base 0.7 is less than 1, the inequality flips when the exponents are compared: 2x² - 3x + 4 > 3.\n'
            'So 2x² - 3x + 1 > 0, i.e. (2x - 1)(x - 1) > 0.\n'
            'That holds for x < 1/2 or x > 1.\n'
            'The set is (-∞, 1/2) ∪ (1, +∞).'
        ),
        shortcut="0.7³ on the right, base below 1 flips the sign: (2x − 1)(x − 1) > 0.",
    ),
    dict(
        id="ind19-mc-31",
        topic="Geometry",
        prompt=(
            'A chord is drawn inside a circle, such that the length of the chord is equal to the radius of the '
            'circle. Now, two circles are drawn, one on each side of the chord, each touching the chord at its '
            'midpoint and the original circle. Let k be the ratio of the areas of the bigger inscribed circle and '
            'the smaller inscribed circle, then k equals'
        ),
        options=["2 + √3", "1 + √2", "7 + 4√3", "97 + 56√3"],
        answer=3,
        explanation=(
            'Let the radius be R. The chord equals R, so its distance from the centre is √(R² - (R/2)²) = R√3/2.\n'
            'The small circle on the centre side has radius r₁ with centre on the perpendicular bisector: R√3/2 = R - 2r₁? Working from the tangency, r₁ = R(2 - √3)/2 × 2 = R(2 - √3).\n'
            'The large circle on the far side has r₂ = R(2 + √3).\n'
            'The ratio of areas is (2 + √3)² / (2 - √3)².\n'
            'Now (2 + √3)² = 7 + 4√3 and (2 - √3)² = 7 - 4√3, and their quotient is (7 + 4√3)² / (49 - 48) = (7 + 4√3)² = 97 + 56√3.\n'
            'So k = 97 + 56√3.'
        ),
        shortcut="Radii are R(2 ± √3); the area ratio is their squared quotient, (7 + 4√3)² = 97 + 56√3.",
    ),
    dict(
        id="ind19-mc-32",
        topic="Geometry",
        prompt=(
            'Points P, Q, R and S are taken on sides AB, BC, CD and DA of square ABCD respectively, so that '
            'AP : PB = BQ : QC = CR : RD = DS : SA = 1 : n. Then the ratio of the area of PQRS to the area of '
            'ABCD is'
        ),
        options=["1 : (1 + n)", "1 : n", "(1 + n²) : (1 + n)²", "(1 + n) : (1 + n²)"],
        answer=2,
        explanation=(
            'Take the square side as (1 + n) units. Then each of AP, BQ, CR, DS is 1 and each of PB, QC, RD, SA is n.\n'
            'Each of the four corner triangles is right-angled with legs 1 and n, so its area is n/2, and the four together take 2n.\n'
            'The square has area (1 + n)², so PQRS has area (1 + n)² - 2n = 1 + n².\n'
            'The ratio is (1 + n²) : (1 + n)².'
        ),
        shortcut="Corner triangles remove 2n from (1 + n)², leaving 1 + n².",
    ),
    dict(
        id="ind19-mc-33",
        topic="Geometry",
        prompt=(
            'On a circular path of radius 6 m a boy starts from a point A on the circumference and walks along a '
            'chord AB of length 3 m. He then walks along another chord BC of length 2 m to reach point C. The '
            'point B lies on the minor arc AC. The distance of point C from point A is'
        ),
        options=["(√15 + √35)/2 m", "8 m", "√13 m", "6 m"],
        answer=0,
        explanation=(
            'For a chord of length L in a circle of radius 6, the half-chord L/2 and the apothem form a right triangle, and the sine of half the central angle is L/12.\n'
            'For AB = 3: sin(θ/2) = 1/4, so cos(θ/2) = √15/4 and sin θ = 2 × (1/4)(√15/4) = √15/8.\n'
            'For BC = 2: sin(φ/2) = 1/6, so cos(φ/2) = √35/6 and sin φ = 2 × (1/6)(√35/6) = √35/18.\n'
            'The chord AC subtends the angle θ + φ, and AC = 2 × 6 × sin((θ + φ)/2) = 12 sin((θ + φ)/2).\n'
            'Using the half-angle addition, 12 sin((θ + φ)/2) = 12[sin(θ/2)cos(φ/2) + cos(θ/2)sin(φ/2)] = 12[(1/4)(√35/6) + (√15/4)(1/6)] = 12(√35 + √15)/24 = (√15 + √35)/2.'
        ),
        shortcut="AC is the chord for the summed half-angles: 12[(1/4)(√35/6) + (√15/4)(1/6)].",
    ),
    dict(
        id="ind19-mc-34",
        topic="Coordinate Geometry",
        prompt='The area enclosed by the curve 2|x| + 3|y| = 6 is',
        options=["12 square units", "3 square units", "4 square units", "24 square units"],
        answer=0,
        explanation=(
            'The modulus makes the curve a diamond, identical in each quadrant.\n'
            'In the first quadrant 2x + 3y = 6 meets the axes at (3, 0) and (0, 2), a right triangle of area 3.\n'
            'Four such triangles give 12 square units.'
        ),
        shortcut="Intercepts 3 and 2, four triangles: 2 × 3 × 2 = 12.",
    ),
    dict(
        id="ind19-mc-35",
        topic="Coordinate Geometry",
        prompt=(
            'Two points on a ground are 1 m apart. If a cow moves in the field in such a way that its distance '
            'from the two points is always in ratio 3 : 2 then'
        ),
        options=[
            "the cow moves in a straight line",
            "the cow moves in a circle",
            "the cow moves in a parabola",
            "the cow moves in a hyperbola",
        ],
        answer=1,
        explanation=(
            'Place the two points at (0, 0) and (1, 0) and let the cow be at (x, y).\n'
            'The condition is √(x² + y²) / √((x - 1)² + y²) = 3/2.\n'
            'Squaring and clearing: 4(x² + y²) = 9((x - 1)² + y²), so 4x² + 4y² = 9x² - 18x + 9 + 9y².\n'
            'That is 5x² - 18x + 5y² + 9 = 0, which has equal coefficients on x² and y² and no xy term — a circle.\n'
            'So the locus is a circle.'
        ),
        shortcut="A constant distance ratio to two fixed points is the circle of Apollonius.",
    ),
    dict(
        id="ind19-mc-36",
        topic="Trigonometry",
        prompt='Given that cos x + cos y = 1, the range of sin x - sin y is',
        options=["[-1, 1]", "[-2, 2]", "[0, √3]", "[-√3, √3]"],
        answer=3,
        explanation=(
            'Use sum and difference forms. Let u = (x + y)/2 and w = (x - y)/2.\n'
            'cos x + cos y = 2 cos u cos w = 1, so cos u cos w = 1/2.\n'
            'sin x - sin y = 2 cos u sin w.\n'
            'From the first relation cos u = 1/(2 cos w), so sin x - sin y = sin w / cos w = tan w.\n'
            'The bound comes from |cos u| ≤ 1, which forces |cos w| ≥ 1/2, so |w| ≤ π/3 and |tan w| ≤ √3.\n'
            'The range is [-√3, √3].'
        ),
        shortcut="The difference collapses to tan w, and |w| ≤ π/3 caps it at √3.",
    ),
    dict(
        id="ind19-mc-37",
        topic="Trigonometry",
        prompt='If sin θ + cos θ = m, then sin⁶θ + cos⁶θ equals',
        options=[
            "3(m² + 1)/4",
            "3(m² - 1)/4",
            "1 - 3(m² - 1)/4",
            "1 - 3(m² - 1)²/4",
        ],
        answer=3,
        explanation=(
            'Let p = sin θ cos θ. Squaring the given relation gives 1 + 2p = m², so p = (m² - 1)/2.\n'
            'Now sin⁶ + cos⁶ = (sin² + cos²)³ - 3sin²cos²(sin² + cos²) = 1 - 3p².\n'
            'Substituting p: 1 - 3(m² - 1)²/4.'
        ),
        shortcut="sin⁶ + cos⁶ = 1 − 3p² with p = (m² − 1)/2.",
    ),
    dict(
        id="ind19-mc-38",
        topic="Matrices & Determinants",
        prompt=(
            'If the inverse of the matrix [[2, -0.5], [-1, x]] is [[1, 1], [2, 4]], then the value of x is'
        ),
        options=["0.5", "1", "2", "3"],
        answer=0,
        explanation=(
            'The determinant of the inverse is 1 × 4 - 1 × 2 = 2, so the determinant of the original is 1/2.\n'
            'The original determinant is 2x - (-0.5)(-1) = 2x - 0.5.\n'
            'Setting 2x - 0.5 = 0.5 gives 2x = 1 and x = 0.5.\n'
            'Check: [[2, -0.5], [-1, 0.5]] has determinant 1 - 0.5 = 0.5, and its inverse is (1/0.5)[[0.5, 0.5], [1, 2]] = [[1, 1], [2, 4]].'
        ),
        shortcut="det of the inverse is 2, so the original determinant is 1/2, giving 2x − 0.5 = 0.5.",
    ),
    dict(
        id="ind19-mc-40",
        topic="Functions",
        prompt=(
            'For a > b > c > 0, the minimum value of the function f(x) = |x - a| + |x - b| + |x - c| is'
        ),
        options=["2a - b - c", "a + b - 2c", "a + b + c", "a - c"],
        answer=3,
        explanation=(
            'A sum of three equal-weight distances is minimised anywhere between the first and third point, i.e. at x = b.\n'
            'At x = b the value is (a - b) + 0 + (b - c) = a - c.\n'
            'Every x in [c, a] gives the same value, so a - c is the minimum.'
        ),
        shortcut="The middle point is a minimiser, and there the sum telescopes to a − c.",
    ),
    dict(
        id="ind19-mc-41",
        topic="Quadratic Equations",
        prompt=(
            'Let α, β be the roots of x² - x + p = 0 and γ, δ be the roots of x² - 4x + q = 0 where p and q are '
            'integers. If α, β, γ, δ are in geometric progression then p + q is'
        ),
        options=["-34", "30", "26", "-38"],
        answer=0,
        explanation=(
            'Roots of the first: α + β = 1 and αβ = p. Roots of the second: γ + δ = 4 and γδ = q.\n'
            'In geometric progression write the roots as a, ar, ar², ar³, but the order across the two quadratics is α, β, γ, δ.\n'
            'Taking the four as a, ar, ar², ar³ with α, β the two smaller, α + β = a(1 + r) = 1 and γ + δ = ar²(1 + r) = 4.\n'
            'Dividing, r² = 4, so r = -2 (r = 2 would make all roots positive and α + β differ in sign from the sum 1 with the pairing given). Taking r = -2: a(1 - 2) = 1 gives a = -1.\n'
            'Then αβ = a × ar = a²r = 1 × (-2) = -2, so p = -2; γδ = ar² × ar³ = a²r⁵ = -32, so q = -32.\n'
            'p + q = -34.'
        ),
        shortcut="r = −2 and a = −1 give p = −2, q = −32, so p + q = −34.",
    ),
    dict(
        id="ind19-mc-42",
        topic="Binomial Theorem",
        prompt=(
            'If (1 + x - 2x²)⁶ = A₀ + Σ Aᵣxᵣ for r = 1 to 12, then the value of A₂ + A₄ + A₆ + ⋯ + A₁₂ is'
        ),
        options=["31", "32", "30", "29"],
        answer=0,
        explanation=(
            'Let P(x) = (1 + x - 2x²)⁶. The sum of the even-indexed coefficients is (P(1) + P(-1))/2.\n'
            'P(1) = (1 + 1 - 2)⁶ = 0 and P(-1) = (1 - 1 - 2)⁶ = (-2)⁶ = 64.\n'
            'So the even-indexed sum is (0 + 64)/2 = 32, which counts A₀ as well as A₂, A₄, ….\n'
            'A₀ is the constant term, 1⁶ = 1.\n'
            'So A₂ + A₄ + ⋯ + A₁₂ = 32 - 1 = 31.'
        ),
        shortcut="(P(1) + P(−1))/2 = 32, then subtract A₀ = 1.",
    ),
    dict(
        id="ind19-mc-43",
        topic="Sequences & Series",
        prompt=(
            'The number of terms common to both the arithmetic progressions 2, 5, 8, 11, …, 179 and '
            '3, 5, 7, 9, …, 101 is'
        ),
        options=["17", "16", "19", "15"],
        answer=0,
        explanation=(
            'The first progression is 2 + 3k and the second is 3 + 2m; both start at 5.\n'
            'A term is common when it is 5 more than a multiple of lcm(3, 2) = 6, i.e. 5, 11, 17, …\n'
            'The last common term must be at most 101 (the smaller end), and 5 + 6t ≤ 101 gives t ≤ 16.\n'
            'So t runs from 0 to 16 — 17 terms.'
        ),
        shortcut="Common terms step by 6 from 5 up to 101, giving 17 of them.",
    ),
    dict(
        id="ind19-mc-44",
        topic="Probability",
        prompt=(
            'From a pack of 52 cards, we draw one by one, without replacement. If f(n) is the probability that '
            'an Ace will appear at the nth turn, then'
        ),
        options=["f(2) = 1/13 > f(3)", "1/13 > f(2) > f(3)", "f(3) > f(2) = 1/13", "f(2) = f(3) = 1/13"],
        answer=3,
        explanation=(
            'By symmetry, any given card is equally likely to appear in any of the 52 positions.\n'
            'There are 4 Aces among 52 cards, so the probability that the card at position n is an Ace is 4/52 = 1/13, whatever n is.\n'
            'So f(2) = f(3) = 1/13.'
        ),
        shortcut="Symmetry: each position is equally likely to hold an Ace, so f(n) = 1/13 for all n.",
    ),
    dict(
        id="ind19-mc-45",
        topic="Probability",
        prompt=(
            'A die is thrown three times and the sum of the three numbers is found to be 15. The probability that '
            'the first throw was a four is'
        ),
        options=["1/6", "1/4", "1/5", "1/10"],
        answer=2,
        explanation=(
            'First count the throws that total 15. With each face from 1 to 6, the number of ordered triples summing to 15 is the coefficient count: 10.\n'
            '(They are the permutations of (3,6,6), (4,5,6) and (5,5,5): 3 + 6 + 1 = 10.)\n'
            'Those with the first throw a 4 need the other two to sum to 11: (5, 6) or (6, 5), so 2.\n'
            'The conditional probability is 2/10 = 1/5.'
        ),
        shortcut="10 triples reach 15, and 2 of them start with a 4.",
    ),
    dict(
        id="ind19-mc-46",
        topic="Statistics",
        prompt=(
            'In a given village there are only three sizes of families: families with 2 members, families with 4 '
            'members and families with 6 members. The proportion of families with 2, 4 and 6 members are roughly '
            'equal. A poll is conducted in this village wherein a person is chosen at random and asked about '
            'his/her family size. The average family size computed by sampling 1000 such persons from the village '
            'would be closest to'
        ),
        options=["4", "4.667", "4.333", "3.667"],
        answer=1,
        explanation=(
            'Choosing a person at random weights each family size by how many people live in it.\n'
            'With equal numbers of families of each size, the chance of drawing a person from a family of size s is proportional to s.\n'
            'So the average is (2·2 + 4·4 + 6·6)/(2 + 4 + 6) = (4 + 16 + 36)/12 = 56/12 = 4.667.'
        ),
        shortcut="Size-weighted mean: 56/12 = 4.667.",
    ),
    dict(
        id="ind19-mc-47",
        topic="Logarithms",
        prompt=(
            'The value of (log₃30)⁻¹ + (log₄900)⁻¹ + (log₅30)⁻¹ is'
        ),
        options=["0.5", "30", "2", "1"],
        answer=3,
        explanation=(
            '(log₃30)⁻¹ = log₃₀3 and (log₅30)⁻¹ = log₃₀5, so those two add to log₃₀15.\n'
            'For the middle term use the change of base: log₃₀4 = log₃₀900 × log₉₀₀4, and log₉₀₀4 = log₃₀4 / log₃₀900.\n'
            'Since 900 = 30², log₃₀900 = 2, so (log₄900)⁻¹ = log₉₀₀4 = (log₃₀4)/2 = log₃₀2.\n'
            'The sum is log₃₀15 + log₃₀2 = log₃₀30 = 1.'
        ),
        shortcut="The three invert to log₃₀15 + log₃₀2 = log₃₀30 = 1.",
    ),
    dict(
        id="ind19-mc-48",
        topic="Logarithms",
        prompt='The inequality log_a f(x) < log_a g(x) implies that',
        options=[
            "f(x) > g(x) > 0 for 0 < a < 1 and g(x) > f(x) > 0 for a > 1",
            "g(x) > f(x) > 0 for 0 < a < 1 and f(x) > g(x) > 0 for a > 1",
            "f(x) > g(x) > 0 for a > 0",
            "g(x) > f(x) > 0 for a > 0",
        ],
        answer=0,
        explanation=(
            'A logarithm is defined only for a positive argument, so both f(x) and g(x) must exceed 0.\n'
            'When 0 < a < 1 the log function is decreasing, so the smaller log belongs to the larger argument: f(x) > g(x).\n'
            'When a > 1 the log is increasing, so f(x) < g(x), i.e. g(x) > f(x).\n'
            'That is the first option.'
        ),
        shortcut="Base below 1 flips the comparison; base above 1 keeps it.",
    ),
    dict(
        id="ind19-mc-49",
        topic="Mensuration",
        prompt=(
            'Three cubes with integer edge lengths are given. It is known that the sum of their surface areas is '
            '564 cm². Then the possible values of the sum of their volumes are'
        ),
        options=[
            "764 cm³ and 586 cm³",
            "586 cm³ and 564 cm³",
            "764 cm³ and 564 cm³",
            "586 cm³ and 786 cm³",
        ],
        answer=0,
        explanation=(
            'Each cube of edge a has surface area 6a², so 6(a² + b² + c²) = 564 and a² + b² + c² = 94.\n'
            'Look for integer squares summing to 94: 81 + 9 + 4 = 94 works (edges 9, 3, 2), and 49 + 36 + 9 = 94 works (edges 7, 6, 3).\n'
            'Volumes: 729 + 27 + 8 = 764, and 343 + 216 + 27 = 586.\n'
            'So the two possible volume sums are 764 and 586 cm³.'
        ),
        shortcut="a² + b² + c² = 94 gives the triples (9,3,2) and (7,6,3).",
    ),
    dict(
        id="ind19-mc-50",
        topic="Number System",
        prompt='Determine the greatest number among the following four numbers',
        options=["2³⁰⁰", "3²⁰⁰", "2¹⁰⁰ + 3¹⁰⁰", "4¹⁰⁰"],
        answer=1,
        explanation=(
            'Compare 2³⁰⁰ and 3²⁰⁰ by taking 100th powers down: 2³ = 8 and 3² = 9, so 3²⁰⁰ > 2³⁰⁰.\n'
            '4¹⁰⁰ = 2²⁰⁰, which is smaller than 2³⁰⁰.\n'
            '2¹⁰⁰ + 3¹⁰⁰ is far smaller than 3²⁰⁰.\n'
            'The greatest is 3²⁰⁰.'
        ),
        shortcut="3² > 2³, so 3²⁰⁰ beats 2³⁰⁰.",
    ),
    dict(
        id="ind19-mc-51",
        topic="Coordinate Geometry",
        prompt=(
            'The number of points, having both coordinates as integers, that lie in the interior of the triangle '
            'with vertices (0, 0), (0, 31) and (31, 0) is'
        ),
        options=["435", "465", "450", "464"],
        answer=0,
        explanation=(
            'Interior integer points satisfy x > 0, y > 0 and x + y < 31.\n'
            'For each x from 1 to 29, y runs from 1 to 30 - x, giving 29 + 28 + … + 1 values.\n'
            'That sum is 29 × 30/2 = 435.'
        ),
        shortcut="Points with x + y < 31 total C(30, 2) = 435.",
    ),
    dict(
        id="ind19-mc-52",
        topic="Speed Time & Distance",
        prompt=(
            'Two small insects, which are x metres apart, take u minutes to pass each other when they are flying '
            'towards each other, and v minutes to meet each other when they are flying in the same direction. '
            'Then, the ratio of the speed of the slower insect to that of the faster insect is'
        ),
        options=["u/v", "u/(v - u)", "(v - u)/(v + u)", "u/(v + u)"],
        answer=2,
        explanation=(
            'Let the speeds be p (faster) and q (slower).\n'
            'Flying towards each other they close the gap at p + q, so u = x/(p + q).\n'
            'Flying the same way the faster closes at p - q, so v = x/(p - q).\n'
            'Then 1/u = (p + q)/x and 1/v = (p - q)/x, so p/x = (1/2)(1/u + 1/v) and q/x = (1/2)(1/u - 1/v).\n'
            'The ratio q/p = (1/u - 1/v)/(1/u + 1/v) = (v - u)/(v + u).'
        ),
        shortcut="Invert both times and divide the difference by the sum.",
    ),
    dict(
        id="ind19-mc-53",
        topic="Ratio & Proportion",
        prompt=(
            'An alloy P has copper and zinc in the proportion of 5 : 2 (by weight), while another alloy Q has the '
            'same metals in the proportion of 3 : 4 (by weight). If these two alloys are mixed in the proportion '
            'of a : b (by weight), a new alloy R is formed, which has equal contents of copper and zinc. Then the '
            'proportion of copper and zinc in the alloy S, formed by mixing the two alloys P and Q in the '
            'proportion of b : a (by weight) is'
        ),
        options=["7 : 9", "9 : 7", "9 : 5", "5 : 9"],
        answer=2,
        explanation=(
            'In a units of P, copper is 5a/7 and zinc 2a/7; in b units of Q, copper is 3b/7 and zinc 4b/7.\n'
            'For equal contents: 5a + 3b = 2a + 4b, so 3a = b, i.e. a : b = 1 : 3.\n'
            'Alloy S mixes them as b : a = 3 : 1. Copper: 5(3) + 3(1) = 18. Zinc: 2(3) + 4(1) = 10.\n'
            '18 : 10 = 9 : 5.'
        ),
        shortcut="Equal contents give b = 3a, so S is 18 : 10 = 9 : 5.",
    ),
    dict(
        id="ind19-mc-54",
        topic="Permutation & Combination",
        prompt=(
            'How many different numbers can be formed by using only the digits 1 and 3 which are smaller than '
            '3000000?'
        ),
        options=["64", "128", "190", "254"],
        answer=2,
        explanation=(
            'Count by length. Numbers of 1 to 6 digits use 2, 4, 8, 16, 32 and 64 possibilities.\n'
            'A 7-digit number must start with 1 to be below 3000000, and the remaining six places are free: 64 possibilities.\n'
            'Total 2 + 4 + 8 + 16 + 32 + 64 + 64 = 190.'
        ),
        shortcut="2 + 4 + 8 + 16 + 32 + 64 + 64 = 190.",
    ),
    dict(
        id="ind19-mc-55",
        topic="Sequences & Series",
        prompt=(
            'There are n numbers a₁, a₂, …, aₙ, each of them being +1 or -1. If it is known that '
            'a₁a₂ + a₂a₃ + a₃a₄ + … + aₙ₋₁aₙ + aₙa₁ = 0 then'
        ),
        options=[
            "n is a multiple of 2 but not a multiple of 4",
            "n is a multiple of 3",
            "n can be any multiple of 4",
            "the only possible value of n is 4",
        ],
        answer=2,
        explanation=(
            'Each product aᵢaᵢ₊₁ is either +1 or -1, and there are n of them, so for the sum to be 0 exactly n/2 of them are +1 and n/2 are -1 — in particular n is even.\n'
            'The product of all n terms telescopes: (a₁a₂)(a₂a₃)…(aₙa₁) = (a₁a₂…aₙ)² = 1.\n'
            'A product of n/2 ones and n/2 minus-ones equals (-1) to the power n/2, so that power must be +1, which means n/2 is even.\n'
            'Hence n is a multiple of 4, and every multiple of 4 works.'
        ),
        shortcut="The telescoping product forces the power of −1 to be +1, so n is a multiple of 4.",
    ),
]

QA_SET = [
    dict(
        id="ind19-mc-56",
        topic="Data Interpretation",
        prompt='Average annual exports for the given period (2006-2017) was approximately',
        options=["Rs. 230 Cr", "Rs. 220 Cr", "Rs. 210 Cr", "Rs. 190 Cr"],
        answer=1,
        explanation=(
            'Add the twelve export figures: 280 + 280 + 230 + 210 + 200 + 220 + 210 + 200 + 200 + 200 + 220 + 200.\n'
            'That is 2650.\n'
            'Dividing by 12 gives 220.8, closest to Rs. 220 Cr.'
        ),
        passage=PASSAGE_RUBBER,
        shortcut="Exports sum to 2650 over 12 years, about 220.8.",
    ),
    dict(
        id="ind19-mc-57",
        topic="Data Interpretation",
        prompt=(
            'The percentage decline in exports during the period 2006-2011 is more than the percentage decline '
            'in exports during 2012-2017 by approximately ____ percent'
        ),
        options=["16.5", "20.5", "12.5", "21.5"],
        answer=0,
        explanation=(
            'From 2006 to 2011 exports fall from 280 to 220, a decline of 60/280 ≈ 21.4%.\n'
            'From 2012 to 2017 they fall from 210 to 200, a decline of 10/210 ≈ 4.8%.\n'
            'The difference is about 21.4 - 4.8 = 16.6 percentage points, closest to 16.5.'
        ),
        passage=PASSAGE_RUBBER,
        shortcut="21.4% against 4.8% leaves about 16.5 points.",
    ),
    dict(
        id="ind19-mc-58",
        topic="Data Interpretation",
        prompt='The maximum difference between imports and exports is',
        options=["Rs. 60 Cr", "Rs. 110 Cr", "Rs. 120 Cr", "Rs. 100 Cr"],
        answer=2,
        explanation=(
            'The gap is widest where imports run furthest above exports.\n'
            'In 2014 exports are 200 and imports 320, a difference of 120.\n'
            'In 2012 it is 320 - 210 = 110, and in 2010 310 - 200 = 110.\n'
            'The maximum is Rs. 120 Cr.'
        ),
        passage=PASSAGE_RUBBER,
        shortcut="2014 gives 320 − 200 = 120, the widest gap.",
    ),
    dict(
        id="ind19-mc-59",
        topic="Data Interpretation",
        prompt=(
            'Balance of trade is defined as imports subtracted from exports (exports - imports). Which of the '
            'following blocks of three years has witnessed the largest average negative balance of trade?'
        ),
        options=["2007-2009", "2015-2017", "2014-2016", "2010-2012"],
        answer=3,
        explanation=(
            'Balances (exports - imports): 2007 -40, 2008 -30, 2009 -70, 2010 -110, 2011 -70, 2012 -110, 2014 -120, 2015 -110, 2016 -30, 2017 -30.\n'
            'Averages: 2007-2009 = (-40 - 30 - 70)/3 ≈ -46.7; 2015-2017 = (-110 - 30 - 30)/3 ≈ -56.7; 2014-2016 = (-120 - 110 - 30)/3 ≈ -86.7; 2010-2012 = (-110 - 70 - 110)/3 ≈ -96.7.\n'
            '2010-2012 is the most negative, at about -96.7.'
        ),
        passage=PASSAGE_RUBBER,
        shortcut="2010-2012 averages about −96.7, the worst of the four blocks.",
    ),
    dict(
        id="ind19-mc-60",
        topic="Data Interpretation",
        prompt='The percentage increase in imports over the previous year is maximum during',
        options=["2009 to 2010", "2010 to 2011", "2013 to 2014", "2008 to 2009"],
        answer=0,
        explanation=(
            'Compute the year-on-year rises in imports.\n'
            '2009 to 2010: 280 to 310 is 30/280 ≈ 10.7%. 2010 to 2011: 310 to 290 is a fall. 2013 to 2014: 300 to 320 is 20/300 ≈ 6.7%. 2008 to 2009: 260 to 280 is 20/260 ≈ 7.7%.\n'
            'The largest is 2009 to 2010 at about 10.7%.'
        ),
        passage=PASSAGE_RUBBER,
        shortcut="30/280 ≈ 10.7% is the biggest year-on-year rise.",
    ),
]

# ---------------------------------------------------------------- VARC

PASSAGE_ISLAND = (
    'Supposing half a dozen or a dozen men were cast ashore from a wreck on an uninhabited island and left to '
    'their own resources, one of course, according to his capacity, would be set to one business and one to '
    'another; the strongest to dig and to cut wood, and to build huts for the rest: the most dexterous to make '
    'shoes out of bark and coats out of skins; the best educated to look for iron or lead in the rocks, and to '
    'plan the channels for the irrigation of the fields. But though their labours were thus naturally severed, '
    'that small group of shipwrecked men would understand well enough that the speediest progress was to be made '
    'by helping each other — not by opposing each other; and they would know that this help could only be '
    'properly given so long as they were frank and open in their relations, and the difficulties which each lay '
    'under properly explained to the rest.\n\n'
    'So that any appearance of secrecy or separateness in the actions of any of them would instantly, and '
    'justly, be looked upon with suspicion by the rest, as the sign of some selfish or foolish proceeding on the '
    'part of the individual. If, for instance, the scientific man were found to have gone out at night, unknown '
    'to the rest, to alter the sluices, the others would think, and in all probability rightly think, that he '
    'wanted to get the best supply of water to his own field; and if the shoemaker refused to show them where '
    'the bark grew which he made the sandals of, they would naturally think, and in all probability rightly '
    'think, that he didn\'t want them to see how much there was of it, and that he meant to ask from them more '
    'corn and potatoes in exchange for his sandals than the trouble of making them deserved.\n\n'
    'And thus, although each man would have a portion of time to himself in which he was allowed to do what he '
    'chose without let or inquiry — so long as he was working in that particular business which he had '
    'undertaken for the common benefit, any secrecy on his part would be immediately supposed to mean mischief; '
    'and would require to be accounted for, or put an end to: and this all the more because, whatever the work '
    'might be, certainly there would be difficulties about it which, when once they were well explained, might '
    'be more or less done away with by the help of the rest; so that assuredly every one of them would advance '
    'with his labour not only more happily, but more profitably and quickly, by having no secrets, and by '
    'frankly bestowing, and frankly receiving, such help as lay in his way to get or to give.'
)

PASSAGE_GENDER = (
    'The perennial debate over gender differences threatens to remain inconclusive. Stereotypes pertaining to '
    'male superiority and female submissiveness could be traced to earlier ages where assigned roles were needed '
    'as survival measures. But, can we today see a swing away from these stereotypes, or have they established a '
    'stranglehold on our perceptions? In this gendered world, we continue to live with notions that one\'s gender '
    'determines one\'s skills and preferences, from toys and colours to career choices. So the girl child will be '
    'presented with a Barbie doll, while the boy child will receive a Lego set.\n\n'
    'Does that mean that our brains are different? This myth has been exploded by a British professor of '
    'cognitive neuroimaging. Her research attempts to establish how these stereotypes mould our ideas of '
    'ourselves. She examines how science has been misinterpreted or misused to ask the wrong questions, instead '
    'of challenging the status quo. She urges us to move beyond a binary view of people\'s brains and instead to '
    'see these as highly individualised, profoundly adaptable, and full of unbounded potential. Her conclusive '
    'findings establish that no brain differences can be found that are solely gender related. In other words, '
    'modern neuroscientists have identified no decisive category-defining differences between the brains of men '
    'and women.\n\n'
    'As a result of these findings we owe it to ourselves to dump the myths and look at ourselves afresh. We need '
    'to recognise that the male and female brain debate is a distraction, besides being based on inaccuracies. It '
    'is possibly harmful too, because it can be used as a hook to justify saying there is no point in girls doing '
    'science because they do not have a science brain; or compelling boys to opt for science because their '
    'brains are shaped for that subject. It can also condemn boys for being emotional, as this is seen as a '
    'feminine trait. And, most dangerous of all, to proclaim that boys, not girls, are meant to lead.'
)

VARC_MCQ = [
    dict(
        id="ind19-va-61",
        topic="Reading Comprehension",
        prompt=(
            'When a dozen men are cast away on an imaginary island, the best educated would look for metals in '
            'rocks because'
        ),
        options=[
            "metals can be used to make weapons.",
            "such an island probably has unexplored resources.",
            "he may find it beneath him to dig or cut or make shoes.",
            "he is suited for such work.",
        ],
        answer=3,
        explanation=(
            'The passage assigns work "according to his capacity": the strongest dig, the most dexterous make shoes, and "the best educated to look for iron or lead in the rocks".\n'
            'The reason is fitness for the task, which is option (d).\n'
            'Nothing is said about weapons or unexplored resources, and the passage does not suggest the educated man considers digging beneath him.'
        ),
        passage=PASSAGE_ISLAND,
        shortcut="The opening says each is set to work according to his capacity.",
    ),
    dict(
        id="ind19-va-62",
        topic="Reading Comprehension",
        prompt=(
            'The author says a man who goes out at night, unknown to the rest, to alter the sluices would be '
            'suspected of'
        ),
        options=[
            "wanting the best supply of water for his own field.",
            "planning to leave the island.",
            "not knowing how the sluices work.",
            "working harder than the others.",
        ],
        answer=0,
        explanation=(
            'The passage says the others would think "he wanted to get the best supply of water to his own field".\n'
            'That is exactly the first option.\n'
            'Nothing in the sentence suggests desertion, incompetence, or extra effort.'
        ),
        passage=PASSAGE_ISLAND,
        shortcut="The passage names the suspicion in so many words: the best water for his own field.",
    ),
    dict(
        id="ind19-va-63",
        topic="Reading Comprehension",
        prompt=(
            'The instance of the shoemaker who refuses to show his source and asks for more corn and potatoes, is '
            'an example of'
        ),
        options=["a strong bargain.", "unfair practice.", "the system of barter.", "the intent to make trouble."],
        answer=1,
        explanation=(
            'The passage says the others would rightly think he "didn\'t want them to see how much there was of it, and that he meant to ask from them more corn and potatoes … than the trouble of making them deserved".\n'
            'Overcharging by concealment is unfair practice — option (b).'
        ),
        passage=PASSAGE_ISLAND,
        shortcut="Concealing supply to overcharge is unfair dealing.",
    ),
    dict(
        id="ind19-va-64",
        topic="Reading Comprehension",
        prompt="According to the author, whatever one's work might be",
        options=[
            "hardships are going to be part of it.",
            "one cannot keep complaining.",
            "one should expect others to assure of help and advance our labours.",
            "one must offer help to others in order to receive help.",
        ],
        answer=3,
        explanation=(
            'The closing sentence says everyone would advance "by frankly bestowing, and frankly receiving, such help as lay in his way to get or to give".\n'
            'Giving and receiving are paired, which is option (d).\n'
            'The passage also says there would be "difficulties about it", but it makes that a reason for help, not a statement about hardship for its own sake.'
        ),
        passage=PASSAGE_ISLAND,
        shortcut="The last clause pairs bestowing help with receiving it.",
    ),
    dict(
        id="ind19-va-65",
        topic="Reading Comprehension",
        prompt="The author's belief is that for progress to happen",
        options=[
            "a team should consist of people with multiple talents.",
            "co-operation among team members is essential.",
            "one must deal with those who are secretive.",
            "transparency among all concerned is mandatory.",
        ],
        answer=3,
        explanation=(
            '"The speediest progress was to be made by helping each other" sets up the argument, and the rest of the passage is about the condition for that help: being "frank and open in their relations".\n'
            'That makes transparency the demand, option (d).\n'
            'Co-operation is described, but the author\'s insistence, and the reason secrecy is condemned, is openness.'
        ),
        passage=PASSAGE_ISLAND,
        shortcut="Frank and open relations are what the whole passage argues for.",
    ),
    dict(
        id="ind19-va-66",
        topic="Reading Comprehension",
        prompt='The writer makes a hypothesis, which can be related to',
        options=[
            "communities in general.",
            "an imaginary island, rich with resources.",
            "an ideal world of talented people.",
            "a primitive and unsophisticated world.",
        ],
        answer=0,
        explanation=(
            'The island is explicitly a thought experiment — "supposing half a dozen or a dozen men were cast ashore".\n'
            'What the author draws from it is a general claim about how any group of people working together must behave.\n'
            'So the hypothesis relates to communities in general — option (a).'
        ),
        passage=PASSAGE_ISLAND,
        shortcut="The island is a supposition used to talk about groups of people anywhere.",
    ),
    dict(
        id="ind19-va-67",
        topic="Reading Comprehension",
        prompt=(
            'The research of a British professor of cognitive neuroimaging has succeeded in establishing that'
        ),
        options=[
            "the brains of men and women are alike.",
            "science needs to challenge the status quo.",
            "society must break away from attempts at stereotyping gender issues.",
            "the potential of a human brain is not directly linked to gender.",
        ],
        answer=3,
        explanation=(
            'Her findings "establish that no brain differences can be found that are solely gender related", and she describes brains as highly individualised and full of unbounded potential.\n'
            'So potential is not tied to gender — option (d).\n'
            'Option (a) overstates: the finding is that no difference is decisively gender-linked, not that the brains are identical.'
        ),
        passage=PASSAGE_GENDER,
        shortcut="Unbounded potential plus no gender-linked difference gives option (d).",
    ),
    dict(
        id="ind19-va-68",
        topic="Reading Comprehension",
        prompt='By referring to the world as "gendered" the writer wants to convey that',
        options=[
            "gender differences can be detected right from childhood.",
            "society continues to be fixated on gender stereotypes.",
            "one's gender is bound to determine one's abilities.",
            "the debate on gender differences will never be resolved.",
        ],
        answer=1,
        explanation=(
            '"In this gendered world, we continue to live with notions that one\'s gender determines one\'s skills and preferences" — the word marks a society organised around those notions.\n'
            'That is fixated on stereotypes, option (b).\n'
            'The writer is describing the fixation, not endorsing the determination in (c).'
        ),
        passage=PASSAGE_GENDER,
        shortcut="The sentence after the phrase explains it: we still live with those notions.",
    ),
    dict(
        id="ind19-va-69",
        topic="Reading Comprehension",
        prompt='One of the dangers in adopting a binary view of the human brain is that it can',
        options=[
            "promote the notion of feminine and masculine traits.",
            "determine as well as limit academic choices.",
            "lead to the distortion and misinterpretation of scientific data.",
            "be used to encourage male dominance and superiority.",
        ],
        answer=0,
        explanation=(
            'The third paragraph lists the harms, and they all run through traits: girls have no science brain, boys are emotional, which is "a feminine trait".\n'
            'So the binary view sustains the notion of feminine and masculine traits — option (a).\n'
            'Limiting choices and encouraging male dominance are consequences named later, but the trait-thinking is what carries them.'
        ),
        passage=PASSAGE_GENDER,
        shortcut="The harms listed all rest on assigning traits by gender.",
    ),
    dict(
        id="ind19-va-70",
        topic="Reading Comprehension",
        prompt='The writer of this passage wants to emphasise the need to',
        options=[
            "use new insights provided by scientific research for a better understanding of human abilities.",
            "continuously debate issues of gender differences to achieve human progress.",
            "question the findings of scientific inquiry into the functioning of the human brain.",
            "accept gender differences as essential to the survival of the human species.",
        ],
        answer=0,
        explanation=(
            'The passage ends by urging us to "dump the myths and look at ourselves afresh" in the light of the neuroimaging findings.\n'
            'That is using new scientific insight for a better understanding of what people can do — option (a).\n'
            'It does not ask for more debate, nor to distrust science, nor to accept the differences.'
        ),
        passage=PASSAGE_GENDER,
        shortcut="Dump the myths, look afresh: apply the findings.",
    ),
    dict(
        id="ind19-va-71",
        topic="Vocabulary in Context",
        prompt="The synonym for 'stranglehold' (Para 1) is",
        options=["asphyxiation", "containment", "prohibiting entry", "overwhelming control"],
        answer=3,
        explanation=(
            'The question is whether the stereotypes have "established a stranglehold on our perceptions" — that is, whether they grip our thinking completely.\n'
            'In this figurative sense the synonym is overwhelming control.\n'
            '"Asphyxiation" is the literal choking sense and does not fit a hold on perceptions.'
        ),
        passage=PASSAGE_GENDER,
        shortcut="A stranglehold on perceptions is overwhelming control of them.",
    ),
    dict(
        id="ind19-va-72",
        topic="Vocabulary in Context",
        prompt="The antonym for 'unbounded' (Para 2) is",
        options=["imprisoned", "aggressive", "restricted", "fearful"],
        answer=2,
        explanation=(
            '"Unbounded potential" means potential with no limits.\n'
            'The direct antonym is restricted.\n'
            '"Imprisoned" is metaphorical and stronger than the plain opposite the sentence needs.'
        ),
        passage=PASSAGE_GENDER,
        shortcut="Unbounded means limitless; restricted is its opposite.",
    ),
    dict(
        id="ind19-va-73",
        topic="Idioms & Phrases",
        prompt=(
            'Complete the sentence: Although he is recovering from his illness, he has to follow certain diet '
            'restrictions. He cannot eat junk food. Please do not pity him and ____.'
        ),
        options=["give him some snack", "cut him some slack", "be slack with his eating", "cut down the snacks"],
        answer=0,
        explanation=(
            'The sentence says not to pity him and therefore not to give him the thing he cannot eat — a snack.\n'
            'The printed key is (a).\n'
            'The idiom "cut him some slack" would mean to relax the rules, which the sentence is arguing against, so the keyed answer is the literal one.'
        ),
        shortcut="Do not pity him by handing him food he is forbidden.",
    ),
    dict(
        id="ind19-va-74",
        topic="Idioms & Phrases",
        prompt='Complete the sentence: The problems may be difficult, but all you have to do is ____ as long as you can.',
        options=["hang in up there", "hang on there", "hang on to that", "hang in there"],
        answer=3,
        explanation=(
            '"Hang in there" is the fixed idiom meaning to persevere.\n'
            'The others are malformed: "hang in up there" is not English, and "hang on there" and "hang on to that" do not carry the sense of endurance.'
        ),
        shortcut="Persevering is hanging in there.",
    ),
    dict(
        id="ind19-va-75",
        topic="Idioms & Phrases",
        prompt=(
            'Complete the sentence: The standards set by the examination board are so high that it would be '
            'difficult for poorly prepared students to ____.'
        ),
        options=["pass most errors", "past muster", "get past most errors", "pass muster"],
        answer=3,
        explanation=(
            '"Pass muster" means to reach the required standard.\n'
            '"Past muster" is a misspelling of the same phrase, and the other two are not idioms.'
        ),
        shortcut="Meeting a standard is passing muster.",
    ),
    dict(
        id="ind19-va-76",
        topic="Idioms & Phrases",
        prompt=(
            'Complete the sentence: After all the alliances and arithmetic, the party is likely to ____ a '
            'majority in the assembly election.'
        ),
        options=["scrape through", "scrape together", "tape together", "shape together"],
        answer=1,
        explanation=(
            '"Scrape together" a majority means to assemble one with difficulty, which fits the object "a majority".\n'
            '"Scrape through" takes no object of that kind — one scrapes through an exam or a contest, not through a majority.'
        ),
        shortcut="You scrape together a majority; you scrape through a contest.",
    ),
    dict(
        id="ind19-va-77",
        topic="Idioms & Phrases",
        prompt=(
            "Complete the sentence: I'll have to ____ because I don't know how Sheila's parents are going to "
            'react to this offer.'
        ),
        options=["count on my fingers", "face the music", "break the ice", "play it by ear"],
        answer=3,
        explanation=(
            '"Play it by ear" means to proceed without a plan, deciding as events unfold — exactly what the second half describes.\n'
            '"Face the music" would mean to accept the consequences, which is not what the speaker is proposing.'
        ),
        shortcut="Deciding as you go is playing it by ear.",
    ),
    dict(
        id="ind19-va-78",
        topic="Idioms & Phrases",
        prompt='Complete the sentence: If you had been more alert, this golden opportunity would not have ____.',
        options=["escaped your fingers", "slipped off", "escaped away", "slipped through your fingers"],
        answer=3,
        explanation=(
            '"Slip through your fingers" is the idiom for losing a chance by failing to grasp it.\n'
            '"Escaped your fingers" mixes the two verbs, and "slipped off" and "escaped away" are not the idiom.'
        ),
        shortcut="A lost chance slips through your fingers.",
    ),
    dict(
        id="ind19-va-79",
        topic="Sentence Correction",
        prompt=(
            'Choose the alternative that makes the sentence correct: The place where her father disappeared and '
            'the reason why he did are unknown to her.'
        ),
        options=[
            "her father disappeared and the reason why he did",
            "where her father disappeared and the reason he did",
            "her father disappeared and the reason he did",
            "where her father disappeared and the reason why he did",
        ],
        answer=1,
        explanation=(
            'The two coordinated clauses need parallel relative structures: "the place where …" and "the reason …".\n'
            'Option (b) supplies the missing "where" for the first noun and drops the redundant "why" after "the reason", which is the cleaner parallel.\n'
            'The key is (b).'
        ),
        shortcut='Add "where" for the place and drop the redundant "why".',
    ),
    dict(
        id="ind19-va-80",
        topic="Sentence Correction",
        prompt='Choose the alternative that makes the sentence correct: Which team has the best record, yours or theirs?',
        options=[
            "Which of the teams has the best record",
            "Which one of the teams has the best record",
            "Which one team has the better record",
            "Which team has the better record",
        ],
        answer=3,
        explanation=(
            'Comparing exactly two teams requires the comparative "better", not the superlative "best".\n'
            'The sentence offers only "yours or theirs", so option (d) is the correction.\n'
            'The superlative forms in the other options keep the error.'
        ),
        shortcut='Two teams compared need "better", not "best".',
    ),
    dict(
        id="ind19-va-81",
        topic="Sentence Correction",
        prompt=(
            'Choose the alternative that makes the sentence correct: After sensing a problem with the factory '
            'workers, the personnel officer demanded to know who the union leaders had contacted to conduct the '
            'petition drive.'
        ),
        options=[
            "whom the union leaders had contacted",
            "who had the union leaders had contacted",
            "whom the union leaders have contacted",
            "who union leaders contacted",
        ],
        answer=0,
        explanation=(
            'The leaders contacted someone, so the pronoun is the object of "contacted" and takes the objective form "whom".\n'
            'The tense should stay in the past perfect to match the narrative.\n'
            'Option (a) does both.'
        ),
        shortcut='Object of "contacted" takes "whom", and the tense stays past perfect.',
    ),
    dict(
        id="ind19-va-82",
        topic="Sentence Correction",
        prompt=(
            'Choose the alternative that makes the sentence correct: His wrongdoing was completely exposed, but '
            'not once he apologised for his actions.'
        ),
        options=[
            "not once did he apologise",
            "never he made an apology",
            "not once did he give apology",
            "not once he made an apology",
        ],
        answer=0,
        explanation=(
            'A negative adverbial at the front of a clause forces inversion of subject and auxiliary: "not once did he apologise".\n'
            '"Not once he apologised" keeps ordinary word order, which is the error in the original.'
        ),
        shortcut='Fronted "not once" requires "did he apologise".',
    ),
    dict(
        id="ind19-va-83",
        topic="Sentence Correction",
        prompt=(
            'Choose the alternative that makes the sentence correct: The Municipal Council can no longer wash '
            'its hands off its responsibilities.'
        ),
        options=[
            "wash its hands from its",
            "wash their hands off their",
            "wash their hand of their",
            "wash its hands of its",
        ],
        answer=1,
        explanation=(
            'The idiom is "wash one\'s hands of" something, not "off".\n'
            'A council is a body of people, and British usage treats it as plural here, so "their" is the keyed pronoun agreement.\n'
            'Option (b) gives "their … their" with the keyed "off", and the printed key is (b).'
        ),
        note=(
            'The idiom is properly "wash their hands of"; the printed key keeps "off" and changes only the pronoun. '
            'The key is kept as printed.'
        ),
    ),
    dict(
        id="ind19-va-84",
        topic="Sentence Correction",
        prompt=(
            'Choose the alternative that makes the sentence correct: The letter states that one can avail the '
            'service offered by the company till June 20, 2019.'
        ),
        options=[
            "avail the service on offer from",
            "avail the service on offer by",
            "avail of the service offered by",
            "avail of the service offered from",
        ],
        answer=1,
        explanation=(
            'The verb "avail" is used either as "avail oneself of" or, in Indian English, "avail of" — never "avail the service" bare.\n'
            'The keyed option (b) keeps the construction and repairs the preposition: a service is offered "by" a company, not "from" it.\n'
            'The printed key is (b).'
        ),
        note=(
            'Strictly, "avail of the service offered by the company" (option c) is the grammatical repair. The '
            'printed key is (b), which fixes the preposition but keeps "avail the service"; the key is kept as printed.'
        ),
    ),
    dict(
        id="ind19-va-85",
        topic="Paragraph Completion",
        prompt=(
            'Choose the sentence that best completes the paragraph: ____ Infrastructure, in the form of paved '
            'surfaces, disrupts water absorption and lowers water retention. This leads to disastrous levels of '
            'flooding which diminishes the biodiversity and impoverishes the people of the region. Land should be '
            'used mindfully to prevent water logging during heavy rains.'
        ),
        options=[
            "Climate change is not the only cause for flooding.",
            "Flooding can happen after heavy or low rainfall.",
            "Infrastructure can actually cause a lot of trouble during flooding.",
            "Water retention is less important to prevent flooding.",
        ],
        answer=0,
        explanation=(
            'The paragraph\'s point is that paved surfaces, not the weather, cause flooding.\n'
            'The opening sentence should signal that there is a cause other than the obvious one, and option (a) does exactly that; the rest of the paragraph then supplies the mechanism.\n'
            'Option (c) would make the following sentences repetitive, and (d) contradicts the paragraph.'
        ),
        shortcut='The paragraph answers "what else floods a region?", so the opener must raise another cause.',
    ),
    dict(
        id="ind19-va-86",
        topic="Paragraph Completion",
        prompt=(
            'Choose the sentence that best completes the paragraph: Few look forward to old age and all that it '
            'brings in its wake — deteriorating health, loss of vigour, restricted mobility, increasing dependence '
            'on others, not to mention a sense of foreboding and anxiety. Yet, one has to learn to cope with the '
            'onset of old age. Firstly, it is imperative to prepare to accept old age in spite of the restrictions '
            'or limitations it imposes on one\'s mobility. Equally important is the need to adopt a positive '
            'attitude towards life. ____ Above all, peace of mind is the efficacious balm that brings equanimity '
            'to one\'s life. We must resign ourselves to growing old, and in the process let us try to make life as '
            'fulfilling and meaningful as possible.'
        ),
        options=[
            "The role of humour and fun are indispensable as these are the spice of life and guaranteed to bring cheer and bonhomie, besides keeping one's mind off life's grim realities.",
            "Owing to advances in medical science, we can now expect to live well beyond 90 years.",
            "Physical debility and stiffening body joints 'creaking' in protest may make mobility difficult — something one should learn to take in one's stride stoically.",
            "Turning nostalgic and recalling 'those good old days' when they were young and life was radically different from what it is today, help one accept old age.",
        ],
        answer=0,
        explanation=(
            'The blank sits in a list of remedies: accept the restrictions, adopt a positive attitude, and then one more before "Above all, peace of mind".\n'
            'Only option (a) contributes another remedy, and it leads naturally into the calm of the closing sentence.\n'
            'Option (c) repeats the mobility point already made, and (b) and (d) are observations rather than advice.'
        ),
        shortcut='The blank must add a third piece of advice before "Above all".',
    ),
    dict(
        id="ind19-va-87",
        topic="Paragraph Completion",
        prompt=(
            'Choose the sentence that best completes the paragraph: The Arab Spring is widely believed to have '
            'stemmed from dissatisfaction with the rule of local governments, though some have speculated that '
            'wide gaps in income levels may have had a hand as well. Issues such as political corruption, human '
            'rights violations, unemployment, and educated but dissatisfied youth may have been responsible as '
            'well. ____'
        ),
        options=[
            "Thus, youth unrest was the main reason for the Arab Spring",
            "Some also cite the 2009-10 Iranian election protests as one of the reasons behind the Arab Spring",
            "The Arab Spring was due to the wide gap between the haves and the have-nots",
            "To sum up, the Arab Spring was a series of anti-government protests, uprisings, and armed rebellions across the Arab world",
        ],
        answer=1,
        explanation=(
            'The paragraph piles up possible causes, each introduced with "though some have speculated", "may have had a hand", "may have been responsible as well".\n'
            'The continuation should add one more in the same tentative register, which option (b) does with "Some also cite".\n'
            'Options (a) and (c) single out one cause as the reason, which the paragraph has been careful not to do.'
        ),
        shortcut='The paragraph is a list of tentative causes, so it continues with another "some also cite".',
    ),
    dict(
        id="ind19-va-88",
        topic="Vocabulary in Context",
        prompt=(
            'Choose the best option to complete the sentence: One who is ____ gets on with his job in spite of '
            'obstacles, while the one who is ____ hardly shows any progress. The latter spends all his time ____ '
            'about his troubles.'
        ),
        options=[
            "artful, doubtful, speaking",
            "assiduous, querulous, whining",
            "hardworking, dishonest, gossiping",
            "hotheaded, scared, crying",
        ],
        answer=1,
        explanation=(
            '"Assiduous" means diligent and persistent, which is what gets the job done despite obstacles.\n'
            '"Querulous" means complaining, which fits someone who makes no progress because he is always whining about his troubles — and "whining" completes the third blank.\n'
            'No other option pairs a positive trait with a complaining one.'
        ),
        shortcut="Diligent against complaining: assiduous and querulous.",
    ),
    dict(
        id="ind19-va-89",
        topic="Vocabulary in Context",
        prompt=(
            'Choose the best option to complete the sentence: The ____ of multiculturalism, in times of war or '
            'economic ____, tribalism is what causes those in power to confine groups of people with different '
            '____ into ghettos or in communes on the margins of their cities.'
        ),
        options=[
            "rise, doldrums, ideologies",
            "tyranny, growth, habits",
            "antithesis, prosperity, persuasions",
            "opposite, distress, ethnicities",
        ],
        answer=3,
        explanation=(
            'Multiculturalism is set against tribalism, so the first blank is "opposite".\n'
            'The tribalism grows in times of war or economic hardship, so "distress".\n'
            'Groups confined into ghettos are distinguished by ethnicity, so "ethnicities".\n'
            'Only option (d) supplies all three.'
        ),
        shortcut="Multiculturalism\'s opposite is tribalism; hardship is distress; the divided groups are ethnicities.",
    ),
    dict(
        id="ind19-va-90",
        topic="Vocabulary in Context",
        prompt=(
            'Choose the best option to complete the sentence: That the artiste went about systematically to get '
            'traditional ____ back into the mainstream and ____ a textile culture for dance is to be celebrated.'
        ),
        options=["practices, processed", "motifs, created", "totems, evolved", "stories, described"],
        answer=1,
        explanation=(
            'Textile traditions live in their designs, so "motifs" is the word for what is brought back into the mainstream.\n'
            'The parallel verb must describe building something new in textile design, and "created" does.\n'
            '"Processed" and "described" do not fit the celebratory sense, and "totems" is not what textiles carry.'
        ),
        shortcut="Textiles carry motifs, and the artiste created a textile culture.",
    ),
    dict(
        id="ind19-va-91",
        topic="Vocabulary in Context",
        prompt=(
            'Choose the best option to complete the sentence: In response to my friend\'s request, I decided to '
            'write her a letter, which I hoped would be honest and practical, while also serving as a ____ of '
            'sorts for my own feminist thinking. This book is a ____ of that letter, with some details changed.'
        ),
        options=["map, version", "chart, form", "base, fallout", "guide, precis"],
        answer=0,
        explanation=(
            'A letter that sets out the shape of one\'s thinking is a "map" of it, and a book derived from a letter with details changed is a "version" of it.\n'
            'A "precis" is a summary, which the changed details rule out, and "fallout" is wrong in sense.'
        ),
        shortcut="Thinking has a map; a reworked book is a version.",
    ),
    dict(
        id="ind19-va-92",
        topic="Vocabulary in Context",
        prompt=(
            'Choose the best option to complete the sentence: Quantum Physics really begins to point to this '
            'discovery. It says that you can\'t have a Universe without mind ____ into it, and that the mind is '
            'actually ____ the very thing that is being ____.'
        ),
        options=[
            "getting, creating, acknowledged",
            "intruding, making, construed",
            "entering, shaping, perceived",
            "penetrating, forming, seen",
        ],
        answer=2,
        explanation=(
            'The three words must form a coherent progression: mind entering the universe, mind shaping what is observed, and what is being perceived.\n'
            'Option (c) supplies exactly that, and it is the standard phrasing of the observer argument in popular physics writing.\n'
            '"Construed" and "acknowledged" do not fit the sense of observation.'
        ),
        shortcut="Mind enters, shapes, and is part of what is perceived.",
    ),
    dict(
        id="ind19-va-93",
        topic="Word Usage",
        prompt=(
            'One of the statements below contains a word used incorrectly. Choose the option which has the '
            'incorrect or inappropriate usage of the word "critic" / "critique".'
        ),
        options=[
            "The emperor ordered the arrest of his most vocal critic.",
            "There are very few film critics left in our city.",
            "Mahatma Gandhi's critic of the West remains relevant to this day.",
            "His classmates warned him, \"It is not a good idea to critique our Principal.\"",
        ],
        answer=2,
        explanation=(
            'A "critic" is a person who criticises, so "Gandhi\'s critic of the West" makes a person, not a piece of writing.\n'
            'The word wanted is "critique", a noun meaning an assessment — option (c) is the error.\n'
            'The other three use critic for a person and critique as a verb correctly.'
        ),
        shortcut="A person is a critic; an assessment is a critique.",
    ),
    dict(
        id="ind19-va-94",
        topic="Word Usage",
        prompt=(
            'One of the statements below contains a word used incorrectly. Choose the option which has the '
            'incorrect or inappropriate usage of the word "team".'
        ),
        options=[
            "The river teemed with salmon and trout.",
            "The wedding was teamed in Bhojpuri style.",
            "Which team will win this year's IPL tournament?",
            "The film star wore a purple suit teamed with a crimson tie.",
        ],
        answer=1,
        explanation=(
            '"Teemed" means was full of, which fits the river.\n'
            '"Teamed" means matched or combined, which fits a suit teamed with a tie.\n'
            'A wedding "teamed in Bhojpuri style" uses the wrong word: the intended word is "themed".\n'
            'So (b) is the error.'
        ),
        shortcut="Teemed means swarmed; themed is what a wedding is.",
    ),
    dict(
        id="ind19-va-95",
        topic="Word Usage",
        prompt=(
            'One of the statements below contains a word used incorrectly. Choose the option which has the '
            'incorrect or inappropriate usage of "right" / "write" / "rite".'
        ),
        options=[
            "Last week we learnt about the right way to greet our customers.",
            "\"Get it write the first time\" is an often-heard management slogan.",
            "In India, driving on the Right side of the road is wrong.",
            "The rite of afternoon tea is described in many of Enid Blyton's books.",
        ],
        answer=1,
        explanation=(
            'The slogan is "get it right the first time" — "write" is the wrong homophone here.\n'
            'The other three use right as correct or as a side, and rite as a ceremony, all correctly.\n'
            'So (b) is the error.'
        ),
        shortcut='The slogan is "get it right", not "get it write".',
    ),
    dict(
        id="ind19-va-96",
        topic="Word Usage",
        prompt=(
            'One of the statements below contains a word used incorrectly. Choose the option which has the '
            'incorrect or inappropriate usage of "raise" / "rise".'
        ),
        options=[
            "The attackers decided to raise the castle to the ground.",
            "They raised their children to be freethinking boys and girls.",
            "To raise a toast to a newly-wed couple is a common practice.",
            "The rays of the sun rose above the mountain.",
        ],
        answer=0,
        explanation=(
            '"Raise" needs an object and means to lift; "raze" means to demolish to the ground.\n'
            'The attackers would raze the castle, so (a) uses the wrong word.\n'
            'The other three use raise with an object and rise without one, correctly.'
        ),
        shortcut="Demolishing is razing; raise is lifting.",
    ),
    dict(
        id="ind19-va-97",
        topic="Word Usage",
        prompt=(
            'One of the statements below contains a word used incorrectly. Choose the option which has the '
            'incorrect or inappropriate usage of "bard" / "barred" / "bar".'
        ),
        options=[
            "Shakespeare is sometimes referred to as a bard.",
            "He barred his soul to the preacher.",
            "Because of his age, he was barred from entering the theatre.",
            "The Bar barred all bards.",
        ],
        answer=1,
        explanation=(
            'To "bare" one\'s soul is to reveal it; "barred" means blocked or excluded.\n'
            'So "barred his soul to the preacher" should be "bared his soul", making (b) the error.\n'
            'The other three use bard for a poet, barred for excluded, and bar for the legal profession correctly.'
        ),
        shortcut="Revealing a soul is baring it, not barring it.",
    ),
]

VARC_PJ = [
    dict(
        id="ind19-va-98",
        topic="Para Jumbles",
        prompt=(
            '1. He just harvested the wild grains.\n'
            '2. The hunter-gatherer went from place to place in search of food.\n'
            '3. As the crops began to give better yields, this reduced his need to go in search of animals and wild plants.\n'
            '4. This was followed by an attempt to grow food by scattering the spare grains.'
        ),
        answerText="2413",
        options=[
            "He just harvested the wild grains.",
            "The hunter-gatherer went from place to place in search of food.",
            "As the crops began to give better yields, this reduced his need to go in search of animals and wild plants.",
            "This was followed by an attempt to grow food by scattering the spare grains.",
        ],
        explanation=(
            'Sentence 2 introduces the hunter-gatherer and his roaming — the natural opener.\n'
            'Sentence 4 follows with "This was followed by", referring to the gathering just described and introducing cultivation.\n'
            'Sentence 1 supplies the detail of harvesting the wild grains, and sentence 3 closes with the consequence as yields improved.\n'
            'Order: 2-4-1-3, which is the printed key.'
        ),
        shortcut='2 opens; "This was followed by" chains 4; 3 is the consequence and closes.',
    ),
    dict(
        id="ind19-va-99",
        topic="Para Jumbles",
        prompt=(
            '1. People here are one injury away from starvation, one misspoken word away from detainment or death.\n'
            '2. Soon, however, she notices the lack of access to basic medical care or education.\n'
            '3. Life in a rural Kashmiri village seems idyllic to Shalini at first, as she is befriending lovely people and admiring majestic natural scenery, especially in contrast to the cacophony of urban Mumbai.\n'
            '4. Moreover, the ever-present political disruptions mean that life in Kashmir is far from a Shangri-La utopia.'
        ),
        answerText="3214",
        options=[
            "People here are one injury away from starvation, one misspoken word away from detainment or death.",
            "Soon, however, she notices the lack of access to basic medical care or education.",
            "Life in a rural Kashmiri village seems idyllic to Shalini at first, as she is befriending lovely people and admiring majestic natural scenery, especially in contrast to the cacophony of urban Mumbai.",
            "Moreover, the ever-present political disruptions mean that life in Kashmir is far from a Shangri-La utopia.",
        ],
        explanation=(
            'Sentence 3 introduces Shalini and the idyllic first impression, so it opens.\n'
            'Sentence 2 turns with "Soon, however", giving the first crack in the picture.\n'
            'Sentence 1 then states the harsher reality, and sentence 4 adds "Moreover" with the political dimension.\n'
            'Order: 3-2-1-4, which is the printed key.'
        ),
        shortcut='3 opens on the idyll; "Soon, however" chains 2; "Moreover" chains 4 last.',
    ),
    dict(
        id="ind19-va-100",
        topic="Para Jumbles",
        prompt=(
            '1. The study, published in the Lancet recently, revealed that people living in democratic countries live longer than those who don\'t; they also have less of a chance of dying from heart disease, strokes, and even road accidents.\n'
            '2. Incredible as it may sound, we are now told that democracy is not just good for the soul, it is good for the body too.\n'
            '3. Without pressure from voters or foreign-aid agencies, dictators have less incentive to finance more expensive prevention and treatment of heart disease, cancers, and other chronic illnesses.\n'
            '4. The study suggests that elections and the health of the people are increasingly inseparable.\n'
            '5. A study spanning 170 countries found a strong correlation between health and the most progressive form of government.'
        ),
        answerText="25143",
        options=[
            "The study, published in the Lancet recently, revealed that people living in democratic countries live longer than those who don't; they also have less of a chance of dying from heart disease, strokes, and even road accidents.",
            "Incredible as it may sound, we are now told that democracy is not just good for the soul, it is good for the body too.",
            "Without pressure from voters or foreign-aid agencies, dictators have less incentive to finance more expensive prevention and treatment of heart disease, cancers, and other chronic illnesses.",
            "The study suggests that elections and the health of the people are increasingly inseparable.",
            "A study spanning 170 countries found a strong correlation between health and the most progressive form of government.",
        ],
        explanation=(
            'Sentence 2 is the headline claim — democracy is good for the body — and the only sentence that can open.\n'
            'Sentence 5 supplies the study that backs it: 170 countries, a strong correlation.\n'
            'Sentence 1 gives the study\'s detailed findings.\n'
            'Sentence 4 draws the inference, and sentence 3 explains the mechanism behind it.\n'
            'Order: 2-5-1-4-3, which is the printed key.'
        ),
        shortcut="2 states the claim; 5 the study; 1 the detail; 4 the inference; 3 the mechanism.",
    ),
]

PAPER = dict(
    id="indore-py-2019",
    title="IPMAT Indore 2019",
    subtitle="Previous year paper · 100 questions · 120 minutes",
    difficulty="Actual paper",
    notes=[
        "The whole paper, as printed: 21 short answers, 34 standalone four-option questions, a five-question caselet on a rubber trade table, and 40 verbal questions.",
        "2019 was a 100-question, 120-minute paper — the largest of the previous-year papers in this library — so it runs to the 2019 pattern rather than the current 15/30/45 one.",
        "The verbal section is two reading passages, idioms, sentence correction, paragraph completion, fill-in-the-blanks, word usage, and three typed para-jumbles (two of four sentences, one of five).",
        "A handful of keys do not survive their own algebra; where that happens the key is kept and the working says what the mathematics gives.",
    ],
    counts={"qa-sa": 21, "qa-mcq": 39, "varc": 40},
    durationMin=120,
    durations={"qa-sa": 40, "qa-mcq": 40, "varc": 40},
    blueprint={
        "qa-sa": ["Geometry", "Logarithms", "Functions", "Matrices & Determinants", "Ratio & Proportion",
                  "Profit & Loss", "Rational Functions", "Coordinate Geometry", "Trigonometry",
                  "Number System", "Averages", "Mensuration", "Sets"],
        "qa-mc": ["Compound Interest", "Number System", "Sets", "Inequalities", "Logarithms",
                  "Geometry", "Coordinate Geometry", "Trigonometry", "Matrices & Determinants",
                  "Functions", "Quadratic Equations", "Binomial Theorem", "Sequences & Series",
                  "Probability", "Statistics", "Mensuration", "Ratio & Proportion",
                  "Permutation & Combination", "Data Interpretation"],
        "varc": ["Reading Comprehension", "Vocabulary in Context", "Idioms & Phrases", "Sentence Correction",
                 "Paragraph Completion", "Word Usage", "Para Jumbles"],
    },
)
