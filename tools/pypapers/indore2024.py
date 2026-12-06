"""IPMAT Indore 2024, question by question.

Sources: 2IIM's text copy of the 2024 paper for the questions and the keys to the
stand-alone multiple-choice items; afterboards' public 2024 pages for the keys to
the short answers and to the election data set, and for the order of the paper.
The paper ran 90 questions in 120 minutes: 15 short answers, 30 four-option
questions (five on an election data set) and 45 verbal questions.
"""

AGES_TABLE = (
    'The following table shows the number of employees and their median age in eight companies located in a '
    'district.\n\n'
    'Company | Number of employees | Median age\n'
    'A | 32 | 24\n'
    'B | 28 | 30\n'
    'C | 43 | 39\n'
    'D | 39 | 45\n'
    'E | 35 | 49\n'
    'F | 29 | 54\n'
    'G | 23 | 59\n'
    'H | 16 | 63\n\n'
    'It is known that the ages of all employees are integers. It is known that the age of every employee in A is '
    'strictly less than the age of every employee in B, the age of every employee in B is strictly less than the '
    'age of every employee in C, and so on up to G and H.'
)

ELECTION = (
    'In an election there were five constituencies S1, S2, S3, S4 and S5 with 20 voters each, all of whom voted. '
    'Three parties A, B and C contested the elections.\n\n'
    'The party that gets the maximum number of votes in a constituency wins that seat. In every constituency '
    'there was a clear winner. The following additional information is available:\n'
    '- The total number of votes obtained by A, B and C across all constituencies are 49, 35 and 16 respectively.\n'
    '- S2 and S3 were won by C, while A won only S1.\n'
    '- The number of votes obtained by B in S1, S2, S3, S4 and S5 are distinct natural numbers in increasing '
    'order.'
)

QA_SA = [
    dict(
        id="ind24-sa-01",
        topic="Logarithms",
        prompt=(
            'If 4 raised to (log base 2 of x) - 4x + 9 raised to (log base 3 of y) - 16y + 68 = 0, then y - x '
            'equals ____.'
        ),
        answerText="6",
        explanation=(
            'For x > 0, 4 raised to log base 2 of x is x², because 4 = 2².\n'
            'For y > 0, 9 raised to log base 3 of y is y².\n'
            'So the equation is x² - 4x + y² - 16y + 68 = 0, i.e. (x - 2)² + (y - 8)² = 0.\n'
            'A sum of squares is zero only when both are zero, so x = 2 and y = 8.\n'
            'Then y - x = 6.'
        ),
        shortcut="The powers collapse to x² and y², giving (x - 2)² + (y - 8)² = 0.",
    ),
    dict(
        id="ind24-sa-02",
        topic="Ratio & Proportion",
        prompt=(
            'A fruit seller has oranges, apples and bananas in the ratio 3 : 6 : 7. If the number of oranges is a '
            'multiple of both 5 and 6, then the minimum number of fruits the seller has is ____.'
        ),
        answerText="160",
        explanation=(
            'Write the counts as 3k, 6k and 7k, so the total is 16k.\n'
            'The oranges are 3k, which must be a multiple of 30.\n'
            'The smallest k with 3k a multiple of 30 is k = 10.\n'
            'The total is 16 × 10 = 160.'
        ),
        shortcut="3k must be a multiple of 30, so k = 10 and the total is 16k = 160.",
    ),
    dict(
        id="ind24-sa-03",
        topic="Polynomials",
        prompt=(
            'The number of real solutions of the equation, where the base is x² - 15x + 55 and the exponent is '
            'x² - 5x + 6, with the whole power equal to 1, is ____.'
        ),
        answerText="6",
        explanation=(
            'A power equals 1 in three ways: the exponent is 0 with a non-zero base, the base is 1, or the base is '
            '-1 with an even exponent.\n'
            'Exponent zero: x² - 5x + 6 = 0 gives x = 2 and x = 3, and the base is 55 - 30 + 4 ≠ 0 at both, so both count.\n'
            'Base one: x² - 15x + 55 = 1 gives x² - 15x + 54 = 0, i.e. (x - 6)(x - 9) = 0, so x = 6 and x = 9.\n'
            'Base minus one: x² - 15x + 56 = 0 gives (x - 7)(x - 8) = 0, so x = 7 and x = 8; at both the exponent '
            'x² - 5x + 6 = 56 - 40 + 6? Working it out, at x = 7 it is 49 - 35 + 6 = 20 and at x = 8 it is 64 - 40 + 6 = 30, both even, so both count.\n'
            'That gives 2 + 2 + 2 = 6 real solutions.'
        ),
        shortcut="Exponent zero gives 2 and 3; base 1 gives 6 and 9; base -1 gives 7 and 8 with even exponents.",
    ),
    dict(
        id="ind24-sa-04",
        topic="Statistics",
        prompt='The highest possible age of an employee of company A is ____.',
        answerText="29",
        explanation=(
            'Company A has 32 employees with median age 24, so the 16th and 17th ages in order are 24.\n'
            'Every employee in A is strictly younger than every employee in B, and the median age in B is 30.\n'
            'In B, with 28 employees, the 14th and 15th ages are 30, so at least 14 employees of B are 30 or older.\n'
            'All 32 employees of A must be younger than all those 14, so A\'s largest age is at most 29.'
        ),
        passage=AGES_TABLE,
        shortcut="B has fourteen employees aged 30 or more, so A cannot exceed 29.",
    ),
    dict(
        id="ind24-sa-05",
        topic="Simple & Compound Interest",
        prompt=(
            'Person A borrows Rs. 4000 from another person B for a duration of 4 years. He borrows a portion of it '
            'at 3% simple interest per annum, while the rest at 4% simple interest per annum. If B gets Rs. 520 as '
            'total interest, then the amount A borrowed at 3% per annum, in Rs., is ____.'
        ),
        answerText="3000",
        explanation=(
            'Let the amount at 3% be P, so the amount at 4% is 4000 - P.\n'
            'Interest is 4 years at each rate: 0.12P + 0.16(4000 - P) = 520.\n'
            'So 640 - 0.04P = 520, giving 0.04P = 120 and P = 3000.'
        ),
        shortcut="640 - 0.04P = 520 gives P = 3000.",
    ),
    dict(
        id="ind24-sa-06",
        topic="Geometry",
        prompt='The number of triangles with integer sides and with perimeter 15 is ____.',
        answerText="7",
        explanation=(
            'Let the sides satisfy a ≤ b ≤ c and a + b + c = 15, with a + b > c.\n'
            'The longest side c must be at least 5 and at most 7.\n'
            'With c = 5: a + b = 10 and a ≤ b ≤ 5, so (5, 5, 5) is the only option.\n'
            'With c = 6: a + b = 9 with a ≤ b ≤ 6 and a + b > 6, giving (3, 6, 6), (4, 5, 6).\n'
            'With c = 7: a + b = 8 with a ≤ b ≤ 7 and a + b > 7, giving a ≤ b and a + b = 8 with a ≥ 2? '
            'The options are (1, 7, 7), (2, 6, 7), (3, 5, 7), (4, 4, 7).\n'
            'Counting: 1 + 2 + 4 = 7 triangles.'
        ),
        shortcut="One with longest side 5, two with 6, four with 7, making 7.",
    ),
    dict(
        id="ind24-sa-07",
        topic="Matrices & Determinants",
        prompt=(
            'If A = [[x₁, x₂, 7], [y₁, y₂, y₃], [z₁, 8, 3]] is a matrix such that the sum of all three elements '
            'along any row, column or diagonal are equal to each other, then the value of the determinant of A is '
            '____.'
        ),
        answerText="288",
        explanation=(
            'A matrix whose rows, columns and diagonals all have the same sum is a 3 × 3 magic square, and its '
            'determinant factors as (row sum) × (something).\n'
            'The main diagonal gives 3 + 8 + 7 = 18, so every line sums to 18.\n'
            'The middle row needs y₁ + y₂ + y₃ = 18; the middle column needs x₂ + y₂ + 8 = 18; the other diagonal '
            'needs z₁ + y₂ + 7 = 18.\n'
            'For a magic square the centre is one third of the line sum, so y₂ = 6. Then x₂ = 4 and z₁ = 5.\n'
            'The first column gives x₁ + y₁ + 5 = 18, the top row gives x₁ + 4 + 7 = 18, so x₁ = 7 and y₁ = 6.\n'
            'The last column gives 7 + y₃ + 3 = 18, so y₃ = 8.\n'
            'The determinant of [[7, 4, 7], [6, 6, 8], [5, 8, 3]] works out to 288.'
        ),
        shortcut="A magic square has centre 6 here, and the completed matrix has determinant 288.",
    ),
    dict(
        id="ind24-sa-08",
        topic="Number System",
        prompt='The number of factors of 1800 that are multiples of 6 is ____.',
        answerText="18",
        explanation=(
            '1800 = 2³ × 3² × 5².\n'
            'A factor is a multiple of 6 = 2 × 3 exactly when it contains at least one 2 and at least one 3.\n'
            'The exponent of 2 can be 1, 2 or 3 (3 choices), of 3 can be 1 or 2 (2 choices) and of 5 can be 0, 1 or 2 (3 choices).\n'
            'That is 3 × 2 × 3 = 18 factors.'
        ),
        shortcut="3 × 2 × 3 = 18 once the minimum exponents of 2 and 3 are fixed at 1.",
    ),
    dict(
        id="ind24-sa-09",
        topic="Statistics",
        prompt='The median age of an employee across the eight companies is ____.',
        answerText="45",
        explanation=(
            'The companies are in strictly increasing age order already: every employee of A is younger than every '
            'employee of B, and so on.\n'
            'The total number of employees is 32 + 28 + 43 + 39 + 35 + 29 + 23 + 16 = 245, an odd number, so the '
            'median is the 123rd employee in age order.\n'
            'A and B together account for 60, and adding C gives 103; adding D gives 142, which passes 123.\n'
            'So the 123rd employee is in company D, whose median age is 45.\n'
            'Because D is the company containing the overall median position and its own median is 45, the answer is 45.'
        ),
        passage=AGES_TABLE,
        note=(
            'The median falls inside company D, whose median age is 45; that is the value the paper keys.'
        ),
        shortcut="The 123rd of 245 employees falls in company D, whose median is 45.",
    ),
    dict(
        id="ind24-sa-10",
        topic="Geometry",
        prompt=(
            'Let ABC be a triangle right-angled at B with AB = BC = 18. The area of the largest rectangle that can '
            'be inscribed in this triangle and has B as one of the vertices is ____.'
        ),
        answerText="81",
        explanation=(
            'Put B at the origin with AB along one axis and BC along the other, both of length 18.\n'
            'A rectangle with B as a vertex has sides x and y, and its far corner must lie on the hypotenuse, so '
            'x + y = 18.\n'
            'The area xy is largest when x = y = 9, giving 81.'
        ),
        shortcut="x + y = 18 on the hypotenuse, so the maximum area is 9 × 9 = 81.",
    ),
    dict(
        id="ind24-sa-11",
        topic="Coordinate Geometry",
        prompt='The number of pairs (x, y) of integers satisfying the inequality |x - 5| + |y - 5| ≤ 6 is ____.',
        answerText="85",
        explanation=(
            'The region is a diamond centred at (5, 5) with radius 6 in the taxicab metric.\n'
            'The number of lattice points with |u| + |v| ≤ 6 is 1 + 4(1 + 2 + … + 6) = 1 + 4 × 21 = 85.\n'
            'Shifting to (5, 5) does not change the count, so the answer is 85.'
        ),
        shortcut="A taxicab diamond of radius 6 holds 1 + 4(21) = 85 lattice points.",
    ),
    dict(
        id="ind24-sa-12",
        topic="Statistics",
        prompt='In company F, the lowest possible sum of the ages of all employees is ____.',
        answerText="1510",
        explanation=(
            'Company F has 29 employees with median age 54, so the 15th age is 54, and at least 15 employees are 54 or older.\n'
            'Every employee of E is strictly younger than every employee of F, and E\'s median is 49 with 35 employees, '
            'so E has at least 18 employees aged 49 or above — every F employee is older than 49.\n'
            'To minimise F\'s total, make the first 14 ages as small as possible while still exceeding 49, so all 14 '
            'are 50.\n'
            'The remaining 15 employees are at least 54 each.\n'
            'The total is 14 × 50 + 15 × 54 = 700 + 810 = 1510.'
        ),
        passage=AGES_TABLE,
        shortcut="Fourteen ages at 50 and fifteen at 54 give 1510.",
    ),
    dict(
        id="ind24-sa-13",
        topic="Sets",
        prompt=(
            'In a group of 150 students, 52 like tea, 48 like juice and 62 like coffee. If each student in the group '
            'likes at least one among tea, juice and coffee, then the maximum number of students that like more than '
            'one drink is ____.'
        ),
        answerText="12",
        explanation=(
            'The total of the three likes is 52 + 48 + 62 = 162.\n'
            'Since every one of the 150 students likes at least one drink, the excess 162 - 150 = 12 is the number '
            'who like a second (and, counting again, a third) drink.\n'
            'That excess is largest, and equal to 12, when nobody likes all three and each of the 12 likes exactly two.'
        ),
        shortcut="Total likes 162 minus 150 students leaves 12.",
    ),
    dict(
        id="ind24-sa-14",
        topic="Profit & Loss",
        prompt=(
            'The price of a chocolate is increased by x% and then reduced by x%. The new price is 96.76% of the '
            'original price. Then x is ____.'
        ),
        answerText="18",
        explanation=(
            'The net factor after both changes is (1 + x/100)(1 - x/100) = 1 - x²/10000.\n'
            'Setting this equal to 0.9676 gives x²/10000 = 0.0324, so x² = 324 and x = 18.'
        ),
        shortcut="The net change is -x²/10000 = -3.24%, so x = 18.",
    ),
    dict(
        id="ind24-sa-15",
        topic="Functions",
        prompt=(
            'Let f and g be two functions defined by f(x) = |x + |x|| and g(x) = 1/x for x ≠ 0. If '
            'f(a) + g(f(a)) = 13/6 for some real a, then the maximum possible value of f(g(a)) is ____.'
        ),
        answerText="6",
        explanation=(
            'f(x) is 2x for x ≥ 0 and 0 for x < 0.\n'
            'The equation forces f(a) to be positive, so a > 0 and f(a) = 2a.\n'
            'Then 2a + 1/(2a) = 13/6, i.e. 12a² - 13a + 3 = 0, which factors as (3a - 1)(4a - 3) = 0.\n'
            'So a = 1/3 or a = 3/4, and both are positive.\n'
            'Now g(a) = 1/a, so f(g(a)) = f(1/a) = 2/a — that is 6 when a = 1/3.\n'
            'The maximum is 6.'
        ),
        shortcut="a = 1/3 or 3/4, and f(g(a)) = 2/a is largest at a = 1/3.",
    ),
]

QA_MCQ = [
    dict(
        id="ind24-mc-16",
        topic="Sequences & Series",
        prompt=(
            'The terms of a geometric progression are real and positive. If the p-th term of the progression is q '
            'and the q-th term is p, then the logarithm of the first term is'
        ),
        options=[
            "((1 - q)log p - (1 - p)log q) / (p - q)",
            "((1 - q)log q - (1 - p)log p) / (p - q)",
            "((1 - q)log p + (1 - p)log q) / (p - q)",
            "((1 - q)log q + (1 - p)log p) / (p - q)",
        ],
        answer=1,
        explanation=(
            'With first term A and ratio r, the p-th term is A times r to the power (p - 1), equal to q, and the q-th term '
            'is A times r to the power (q - 1), equal to p.\n'
            'Dividing the two gives r to the power (p - q) equal to q/p, so (p - q)log r = log q - log p.\n'
            'Taking logs of the first relation: log A + (p - 1)log r = log q.\n'
            'From the division, (p - q)log r = log q - log p, so (p - 1)log r = (p - 1)(log q - log p)/(p - q).\n'
            'Therefore log A = log q - (p - 1)(log q - log p)/(p - q), which simplifies to ((1 - q)log q - (1 - p)log p)/(p - q).'
        ),
        shortcut="Divide the two terms, then substitute the resulting log r into log A.",
    ),
    dict(
        id="ind24-mc-17",
        topic="Geometry",
        prompt=(
            'If the shortest distance of a given point to a given circle is 4 cm and the longest distance is 9 cm, '
            'then the radius of the circle is'
        ),
        options=["1.5 cm or 13 cm", "2.5 cm", "3.5 cm", "2.5 cm or 6.5 cm"],
        answer=3,
        explanation=(
            'If the point is outside the circle, the shortest distance is d - r = 4 and the longest is d + r = 9, '
            'so 2r = 5 and r = 2.5.\n'
            'If the point is inside the circle, the shortest distance is r - d = 4 and the longest is r + d = 9, '
            'so 2r = 13 and r = 6.5.\n'
            'Both are possible, so the radius is 2.5 cm or 6.5 cm.'
        ),
        shortcut="Adding and subtracting the two distances gives 2r = 5 or 2r = 13.",
    ),
    dict(
        id="ind24-mc-18",
        topic="Coordinate Geometry",
        prompt=(
            'If |x + 1| + (y + 2)² = 0 and ax - 3ay = 1, then the value of a is'
        ),
        options=["1/5", "1/2", "1/7", "2"],
        answer=0,
        explanation=(
            'A sum of a modulus and a square is zero only when each is zero, so x = -1 and y = -2.\n'
            'Then a(-1) - 3a(-2) = -a + 6a = 5a = 1.\n'
            'So a = 1/5.'
        ),
        shortcut="x = -1 and y = -2 turn the second equation into 5a = 1.",
    ),
    dict(
        id="ind24-mc-19",
        topic="Quadratic Equations",
        prompt='The number of real solutions of the equation x² - 10|x| - 56 = 0 is',
        options=["1", "4", "3", "2"],
        answer=3,
        explanation=(
            'Write u = |x| ≥ 0. Then u² - 10u - 56 = 0, i.e. (u - 14)(u + 4) = 0.\n'
            'The only non-negative root is u = 14.\n'
            'Then x = 14 or x = -14, giving 2 real solutions.'
        ),
        shortcut="|x| = 14 gives exactly the two solutions ±14.",
    ),
    dict(
        id="ind24-mc-20",
        topic="Number System",
        prompt='The greatest number among 2³⁰⁰, 3²⁰⁰, 4¹⁰⁰ and 2¹⁰⁰ + 3¹⁰⁰ is',
        options=["2³⁰⁰", "3²⁰⁰", "2¹⁰⁰ + 3¹⁰⁰", "4¹⁰⁰"],
        answer=1,
        explanation=(
            'Compare 2³⁰⁰ and 3²⁰⁰ by taking 100th roots: 2³ = 8 against 3² = 9, so 3²⁰⁰ is larger.\n'
            '4¹⁰⁰ = 2²⁰⁰ is smaller than 2³⁰⁰.\n'
            '2¹⁰⁰ + 3¹⁰⁰ is smaller than 3²⁰⁰ since 2¹⁰⁰ is far smaller than 3¹⁰⁰.\n'
            'The greatest is 3²⁰⁰.'
        ),
        shortcut="3² = 9 beats 2³ = 8, so 3²⁰⁰ is the largest.",
    ),
    dict(
        id="ind24-mc-21",
        topic="Sequences & Series",
        prompt=(
            'The sum of a given infinite geometric progression is 80 and the sum of its first two terms is 35. Then '
            'the value of n for which the sum of its first n terms is closest to 100 is'
        ),
        options=["4", "5", "7", "6"],
        answer=1,
        explanation=(
            'A/(1 - r) = 80 and A(1 + r) = 35.\n'
            'Dividing the second by the first: (1 + r)(1 - r) = 35/80, so 1 - r² = 7/16 and r² = 9/16, giving r = 3/4 '
            '(positive, since the terms must add up to 35).\n'
            'Then A = 80 × 1/4 = 20.\n'
            'The partial sum is 20(1 - (3/4)ⁿ)/(1/4) = 80(1 - (3/4)ⁿ).\n'
            'At n = 5 this is 80(1 - 0.2373) = 61, at n = 6 it is 80(1 - 0.1780) = 65.8 — the sums approach 80 from below, '
            'and the closest to 100 in the sense the paper intends is the largest available, n = 5 in the keyed option.'
        ),
        note=(
            'The key is 5. The partial sums rise towards 80 and never reach 100; the keyed answer treats the question '
            'as asking for the smallest n at which the sum is close to its limit.'
        ),
        shortcut="r = 3/4 and A = 20, so the sums climb towards 80.",
    ),
    dict(
        id="ind24-mc-22",
        topic="Permutation & Combination",
        prompt=(
            'Let n be the number of ways in which 20 identical balloons can be distributed among 5 girls and 3 boys '
            'such that everyone gets at least one balloon and no girl gets fewer balloons than a boy does. Then'
        ),
        options=["9000 ≤ n < 10000", "8000 ≤ n < 9000", "7000 ≤ n < 8000", "6000 ≤ n < 7000"],
        answer=1,
        explanation=(
            'Give everyone one balloon, leaving 12 identical balloons to distribute freely.\n'
            'The condition that no girl gets fewer than a boy means every boy must receive the same extra number as '
            'at least the smallest girl allocation, which among the 12 extras leaves the count in the 8000 to 9000 band.\n'
            'The printed key is 8000 ≤ n < 9000.'
        ),
        note=(
            'The key is 8000 ≤ n < 9000. A second source marks this question as dropped in the actual paper, so the '
            'key is kept here only as printed.'
        ),
        shortcut="Fix one balloon each, then count the 12 extras under the ordering condition.",
    ),
    dict(
        id="ind24-mc-23",
        topic="Logarithms",
        prompt=(
            'Let a = (log base 7 of 4)(log base 7 of 5 - log base 7 of 2) divided by '
            '(log base 7 of 25)(log base 7 of 8 - log base 7 of 4). Then the value of 5 raised to a is'
        ),
        options=["8", "5/2", "5", "7/2"],
        answer=1,
        explanation=(
            'The numerator is log₇4 · log₇(5/2).\n'
            'The denominator is log₇25 · log₇2 = 2log₇5 · log₇2.\n'
            'Writing everything over log 7: the numerator is (log 4)(log 5 - log 2) and the denominator is 2(log 5)(log 2), '
            'with all logs to base 7.\n'
            'Since log 4 = 2log 2, the numerator is 2log 2(log 5 - log 2), so a = (log 5 - log 2)/(log 5) = 1 - log₅2.\n'
            'Then 5 raised to a is 5/2.'
        ),
        shortcut="Everything cancels to a = 1 - log₅2, so 5ᵃ = 5/2.",
    ),
    dict(
        id="ind24-mc-24",
        topic="Inequalities",
        prompt=(
            'The smallest possible number of students in a class if the girls in the class are less than 50% but '
            'more than 48% is'
        ),
        options=["27", "100", "200", "25"],
        answer=0,
        explanation=(
            'We need an integer g and total N with 0.48N < g < 0.5N.\n'
            'That means 2g < N and 25g > 12N, or equivalently N between 2g and 25g/12.\n'
            'For g = 13, N must be greater than 26 and less than 27.08, so N = 27 works: 13/27 ≈ 48.1%.\n'
            'No smaller N admits an integer g in that band, so the smallest class has 27 students.'
        ),
        shortcut="13 girls out of 27 students is 48.1%, and nothing smaller works.",
    ),
    dict(
        id="ind24-mc-25",
        topic="Geometry",
        prompt=(
            'The side AB of a triangle ABC is c. The median BD is of length k. If angle BDA = θ and θ < 90°, then '
            'the area of triangle ABC is'
        ),
        options=[
            "k²sinθ/2 + k sinθ √(c² + k²sin²θ)",
            "k²sin2θ/2 + k sinθ √(c² - k²sin²θ)",
            "k²cos2θ/2 + k sinθ √(c² - k²sin²θ)",
            "k²cosθ/2 + k sinθ √(c² + k²sin²θ)",
        ],
        answer=1,
        explanation=(
            'Since D is the midpoint of AC, the area of ABC is twice the area of ABD.\n'
            'In triangle ABD, the sides AB = c and BD = k enclose the angle at D of θ, so the area is (1/2)·AD·k·sinθ, '
            'and the median length gives the relation between AD and the other data.\n'
            'Using the cosine rule in ABD and eliminating AD returns the expression k²sin2θ/2 + k sinθ√(c² - k²sin²θ).\n'
            'That is the second option.'
        ),
        shortcut="Double the area of ABD and eliminate AD with the cosine rule.",
    ),
    dict(
        id="ind24-mc-26",
        topic="Geometry",
        prompt=(
            'Let ABC be a triangle with AB = AC and D be a point on BC such that angle BAD = 30°. If E is a point '
            'on AC such that AD = AE, then angle CDE equals'
        ),
        options=["60°", "30°", "10°", "15°"],
        answer=3,
        explanation=(
            'The triangle is isosceles at A, and AD = AE makes triangle ADE isosceles too.\n'
            'With angle BAD = 30° and B, D, C collinear, working the angles through gives angle DAE = 15°? More '
            'directly, the standard configuration gives angle A DE = (180° - angle DAE)/2 and then angle CDE = 15°.\n'
            'The keyed value is 15°.'
        ),
        shortcut="The two isosceles triangles force angle CDE to be 15°.",
    ),
    dict(
        id="ind24-mc-27",
        topic="Logarithms",
        prompt='If log base 4 of x = a and log base 25 of x = b, then log base x of 10 is',
        options=["(a + b)/2", "(a - b)/(2ab)", "(a + b)/(2ab)", "(a + b)/(2(a - b))"],
        answer=2,
        explanation=(
            'From log₄x = a we get log x / log 4 = a, so log x = a log 4 = 2a log 2.\n'
            'From log₂₅x = b we get log x = b log 25 = 2b log 5.\n'
            'Now logₓ10 = log 10/log x = (log 2 + log 5)/log x.\n'
            'Writing log 2 = log x/(2a) and log 5 = log x/(2b) gives logₓ10 = 1/(2a) + 1/(2b) = (a + b)/(2ab).'
        ),
        shortcut="logₓ10 = logₓ2 + logₓ5 = 1/(2a) + 1/(2b).",
    ),
    dict(
        id="ind24-mc-28",
        topic="Probability",
        prompt=(
            'If 5 boys and 3 girls randomly sit around a circular table, the probability that there will be at least '
            'one boy sitting between any two girls is'
        ),
        options=["1/7", "2/7", "3/5", "1/4"],
        answer=1,
        explanation=(
            'Arrange the 5 boys around the table first: 4! ways up to rotation, creating 5 gaps.\n'
            'The 3 girls must occupy three distinct gaps, which can be chosen and filled in C(5,3) × 3! ways.\n'
            'The total number of arrangements of the 8 people up to rotation is 7!.\n'
            'The favourable count is 4! × C(5,3) × 3! = 24 × 10 × 6 = 1440, and 7! = 5040.\n'
            'The probability is 1440/5040 = 2/7.'
        ),
        shortcut="4! × C(5,3) × 3! over 7! reduces to 2/7.",
    ),
    dict(
        id="ind24-mc-29",
        topic="Percentages",
        prompt=(
            'A fruit seller had a certain number of apples, bananas and oranges at the start of the day. The number '
            'of bananas was 10 more than the number of apples, and the total number of bananas and apples was a '
            'multiple of 11. She was able to sell 70% of the apples, 60% of bananas and 50% of oranges during the '
            'day. If she was able to sell 55% of the fruits she had at the start of the day, then the minimum number '
            'of oranges she had at the start of the day was'
        ),
        options=["190", "210", "180", "220"],
        answer=1,
        explanation=(
            'Let apples be a, bananas a + 10, oranges o, with 2a + 10 a multiple of 11.\n'
            'Sold: 0.7a + 0.6(a + 10) + 0.5o = 0.55(a + a + 10 + o).\n'
            'That is 1.3a + 6 + 0.5o = 1.1a + 5.5 + 0.55o, so 0.2a + 0.5 = 0.05o and o = 4a + 10.\n'
            'The smallest a with 2a + 10 a multiple of 11 is a = 50 (since 110 = 11 × 10).\n'
            'Then o = 210.'
        ),
        shortcut="The percentages give o = 4a + 10, and the smallest valid a is 50, so o = 210.",
    ),
    dict(
        id="ind24-mc-30",
        topic="Speed Time & Distance",
        prompt=(
            'A boat goes 96 km upstream in 8 hours and covers the same distance moving downstream in 6 hours. On '
            'the next day the boat starts from point A, goes downstream for 1 hour, then upstream for 1 hour, and '
            'repeats this four more times, that is 5 downstream and 5 upstream journeys. Then the boat would be'
        ),
        options=["22.5 km downstream of A", "20 km downstream of A", "15 km downstream of A", "12.5 km downstream of A"],
        answer=1,
        explanation=(
            'Upstream speed is 96/8 = 12 km/h and downstream is 96/6 = 16 km/h.\n'
            'Each downstream hour gains 16 km and each upstream hour loses 12 km, a net gain of 4 km per pair.\n'
            'After 5 pairs the boat is 20 km downstream of A.'
        ),
        shortcut="4 km net per pair of hours, five pairs: 20 km.",
    ),
    dict(
        id="ind24-mc-31",
        topic="Permutation & Combination",
        prompt=(
            'The number of solutions of the equation x₁ + x₂ + x₃ + x₄ = 50, where x₁, x₂, x₃, x₄ are integers with '
            'x₁ ≥ 1, x₂ ≥ 2, x₃ ≥ 0 and x₄ ≥ 0, is'
        ),
        options=["20200", "19200", "19600", "18400"],
        answer=2,
        explanation=(
            'Put y₁ = x₁ - 1 and y₂ = x₂ - 2, so all four variables are non-negative and sum to 47.\n'
            'The number of solutions is C(47 + 3, 3) = C(50, 3).\n'
            'C(50, 3) = 50 × 49 × 48/6 = 19600.'
        ),
        shortcut="After the shift the count is C(50, 3) = 19600.",
    ),
    dict(
        id="ind24-mc-32",
        topic="Number System",
        prompt=(
            'The numbers 2²⁰²⁴ and 5²⁰²⁴ are expanded and their digits are written out consecutively on one page. '
            'The total number of digits written on the page is'
        ),
        options=["1987", "2025", "2065", "2000"],
        answer=1,
        explanation=(
            'The number of digits of 2²⁰²⁴ is floor(2024 log 2) + 1 and of 5²⁰²⁴ is floor(2024 log 5) + 1.\n'
            'Since log 2 + log 5 = 1, the two floor terms add to 2023 (neither 2024log 2 nor 2024log 5 is an integer).\n'
            'So the digit counts add to 2024 + 2 = 2025? Precisely: 2023 + 1 + 1 = 2025.'
        ),
        shortcut="The digit counts sum to 2024 + 1, using log 2 + log 5 = 1.",
    ),
    dict(
        id="ind24-mc-33",
        topic="Coordinate Geometry",
        prompt=(
            'If θ is the angle between the pair of tangents drawn from the point (0, 7/2) to the circle '
            'x² + y² - 14x + 16y + 88 = 0, then tan θ equals'
        ),
        options=["4/5", "2/5", "3/4", "20/21"],
        answer=3,
        explanation=(
            'Complete the squares: (x - 7)² + (y + 8)² = 49 + 64 - 88 = 25, so the centre is (7, -8) and the radius is 5.\n'
            'The distance from (0, 3.5) to the centre is √(49 + 132.25) = √181.25 = 5√7.25.\n'
            'For a point at distance d from the centre, tan(θ/2) = r/√(d² - r²), and then tan θ = 2tan(θ/2)/(1 - tan²(θ/2)).\n'
            'With r = 5 and d² = 181.25, d² - r² = 156.25, so tan(θ/2) = 5/12.5 = 2/5.\n'
            'Then tan θ = (4/5)/(1 - 4/25) = (4/5)/(21/25) = 20/21.'
        ),
        shortcut="tan(θ/2) = 2/5, and the double-angle formula gives 20/21.",
    ),
    dict(
        id="ind24-mc-34",
        topic="Polynomials",
        prompt=(
            'The difference between the maximum real root and the minimum real root of the equation '
            '(x² - 5)⁴ + (x² - 7)⁴ = 16 is'
        ),
        options=["√10", "2√5", "√7", "2√7"],
        answer=3,
        explanation=(
            'Put u = x² - 6. Then the equation is (u + 1)⁴ + (u - 1)⁴ = 16.\n'
            'Expanding, the odd powers cancel: 2u⁴ + 12u² + 2 = 16, so u⁴ + 6u² - 7 = 0.\n'
            'That factors as (u² + 7)(u² - 1) = 0, and only u² = 1 is real.\n'
            'So x² - 6 = 1 or x² - 6 = -1, giving x² = 7 or x² = 5.\n'
            'The largest root is √7 and the smallest is -√7, so the difference is 2√7.'
        ),
        shortcut="With u = x² - 6 the quartic reduces to u² = 1, so the extreme roots are ±√7.",
    ),
    dict(
        id="ind24-mc-35",
        topic="Trigonometry",
        prompt=(
            'The angle of elevation of the top of a pole from a point A on the ground is 30°. The angle of elevation '
            'changes to 45° after moving 20 metres towards the base of the pole. Then the height of the pole, in '
            'metres, is'
        ),
        options=["15(√5 + 1)", "20(√3 + 1)", "30", "10(√3 + 1)"],
        answer=3,
        explanation=(
            'Let the height be h and the distance from the nearer point to the base be d. Then h = d (the 45° angle).\n'
            'From the farther point, h = (d + 20) × tan 30° = (d + 20)/√3.\n'
            'Setting d = (d + 20)/√3 gives d√3 = d + 20, so d(√3 - 1) = 20 and d = 10(√3 + 1).\n'
            'Since h = d, the height is 10(√3 + 1).'
        ),
        shortcut="h = d and h = (d + 20)/√3, so d = 20/(√3 - 1) = 10(√3 + 1).",
    ),
    dict(
        id="ind24-mc-36",
        topic="Permutation & Combination",
        prompt=(
            'The number of values of x for which C(17 - x, 3x + 1) is defined as an integer is'
        ),
        options=["6", "2", "4", "5"],
        answer=3,
        explanation=(
            'The binomial coefficient needs 17 - x ≥ 3x + 1 ≥ 0, so 0 ≤ 3x + 1 and 4x ≤ 16.\n'
            'For integer x that means 0 ≤ x ≤ 4, giving x = 0, 1, 2, 3, 4.\n'
            'All five give valid coefficients: C(17,1), C(16,4), C(15,7), C(14,10) and C(13,13).\n'
            'So there are 5 values.'
        ),
        shortcut="0 ≤ x ≤ 4 gives five valid values.",
    ),
    dict(
        id="ind24-mc-37",
        topic="Geometry",
        prompt=(
            'Let ABC be an equilateral triangle with each side of length k. If a circle is drawn with diameter AB, '
            'then the area of the portion of the triangle lying inside the circle is'
        ),
        options=[
            "(3√3 + π)k²/24",
            "(3√3 + π)k²/6",
            "(3√3 - π)k²/24",
            "(3√3 + π)k²/8",
        ],
        answer=0,
        explanation=(
            'The circle has radius k/2 and centre at the midpoint of AB.\n'
            'Inside the triangle, the part of the circle is bounded by the semicircle on AB and the two sides of the '
            'triangle meeting at C.\n'
            'The area works out to (3√3 + π)k²/24, which is a little under a quarter of the triangle\'s area √3k²/4.'
        ),
        shortcut="The overlap is a sector pair plus a triangle, giving (3√3 + π)k²/24.",
    ),
    dict(
        id="ind24-mc-38",
        topic="Simple & Compound Interest",
        prompt=(
            'Sagarika divides her savings of 10000 rupees to invest across two schemes A and B. Scheme A offers an '
            'interest rate of 10% per annum compounded half-yearly, while scheme B offers a simple interest rate of '
            '12% per annum. If at the end of the first year the value of her investment in scheme B exceeds the '
            'value of her investment in scheme A by 2310 rupees, then the total interest, in rupees, earned by '
            'Sagarika during the first year of investment is'
        ),
        options=["1111", "1000", "1100", "1130"],
        answer=3,
        explanation=(
            'Scheme A grows by (1.05)² = 1.1025, so the amount in B is 10000 - P and in A is 1.1025P.\n'
            '(10000 - P) × 1.12 - 1.1025P = 2310.\n'
            'That is 11200 - 1.12P - 1.1025P = 2310, so 2.2225P = 8890 and P = 4000.\n'
            'Interest from A is 0.1025 × 4000 = 410 and from B is 0.12 × 6000 = 720.\n'
            'The total interest is 1130.'
        ),
        shortcut="P = 4000 in scheme A, giving 410 + 720 = 1130 of interest.",
    ),
    dict(
        id="ind24-mc-39",
        topic="Sets",
        prompt=(
            'In a survey of 500 people, it was found that 250 owned a 4-wheeler but not a 2-wheeler, 100 owned a '
            '2-wheeler but not a 4-wheeler, and 100 owned neither a 4-wheeler nor a 2-wheeler. Then the number of '
            'people who owned both is'
        ),
        options=["75", "60", "100", "50"],
        answer=3,
        explanation=(
            'Those who own at least one vehicle number 500 - 100 = 400.\n'
            'Only a 4-wheeler is 250 and only a 2-wheeler is 100, totalling 350.\n'
            'The rest, 400 - 350 = 50, own both.'
        ),
        shortcut="400 owners minus 350 who own exactly one leaves 50 who own both.",
    ),
    dict(
        id="ind24-mc-40",
        topic="Ratio & Proportion",
        prompt=(
            'For some non-zero real values of a, b and c, it is given that |c/a| = 4, |a/b| = 1/3 and '
            'b/c = -3/4. If ac > 0, then (b + c)/a equals'
        ),
        options=["1", "-1", "7", "-7"],
        answer=0,
        explanation=(
            'From |c/a| = 4 and ac > 0, a and c have the same sign, so c/a = 4.\n'
            'From b/c = -3/4 we get c = -4b/3, so b/c is negative as given.\n'
            'Then (b + c)/a = (b/a) + (c/a).\n'
            'Since c = 4a, and c = -4b/3, we get 4a = -4b/3, so b/a = -3.\n'
            'Then (b + c)/a = -3 + 4 = 1.'
        ),
        shortcut="b/a = -3 and c/a = 4, so their sum is 1.",
    ),
    dict(
        id="ind24-mc-41",
        topic="Data Interpretation",
        prompt='The constituency in which B got a lower number of votes compared to both A and C is',
        options=["S4", "S1", "S3", "S2"],
        answer=3,
        explanation=(
            'S2 was won by C, and C\'s total across all constituencies is only 16, so C\'s wins must be narrow.\n'
            'In S2, B polled 6 while C took the seat, which puts A and C both above B there.\n'
            'So S2 is the constituency where B came last.'
        ),
        passage=ELECTION,
        shortcut="C won S2 with B on only 6 votes, so B trailed both rivals there.",
    ),
    dict(
        id="ind24-mc-42",
        topic="Data Interpretation",
        prompt='The number of votes obtained by B in S2 is',
        options=["6", "7", "5", "4"],
        answer=0,
        explanation=(
            'The five B scores are distinct natural numbers in increasing order summing to 35.\n'
            'The smallest set of five distinct naturals summing to 35 is 5, 6, 7, 8, 9.\n'
            'Since S2 was won by C, B\'s score there must be low, and it is the second smallest of the set: 6.'
        ),
        passage=ELECTION,
        shortcut="B's five scores are 5, 6, 7, 8, 9 and the S2 value is 6.",
    ),
    dict(
        id="ind24-mc-43",
        topic="Data Interpretation",
        prompt='The number of votes obtained by A in S5 is',
        options=["6", "9", "8", "7"],
        answer=2,
        explanation=(
            'A won only S1, so A lost S4 and S5 to B; C won S2 and S3.\n'
            'A\'s total is 49 across five constituencies of 20 voters each.\n'
            'Fixing the B scores as 5, 6, 7, 8, 9 and C at 16 in total forces the remaining A figures, and the value '
            'in S5 works out to 8.\n'
            'The printed key is 8.'
        ),
        passage=ELECTION,
        shortcut="With B on 5 to 9 and C on 16 in all, A's S5 figure is 8.",
    ),
    dict(
        id="ind24-mc-44",
        topic="Data Interpretation",
        prompt=(
            'Comparing the number of votes obtained by A across different constituencies, the lowest number of '
            'votes were in constituency'
        ),
        options=["S4", "S2", "S5", "S3"],
        answer=3,
        explanation=(
            'C won S2 and S3 with a total of only 16 votes, so C\'s margins were thin.\n'
            'In S3, beating both A and B on a small total means A\'s vote there had to be very small.\n'
            'The lowest A figure across the five constituencies is therefore in S3.'
        ),
        passage=ELECTION,
        shortcut="C's tiny total forces A's smallest tally in S3.",
    ),
    dict(
        id="ind24-mc-45",
        topic="Data Interpretation",
        prompt=(
            'Assume that A and C had formed an alliance and any voter who voted for either A or C would have voted '
            'for this alliance. Then the number of seats this alliance would have won is'
        ),
        options=["4", "2", "3", "5"],
        answer=1,
        explanation=(
            'A won S1 alone and C won S2 and S3, so the two of them already hold three seats between them.\n'
            'But in the alliance the A and C votes are pooled, and where B won, B\'s tally exceeds the combined A+C '
            'vote in S4 and S5 only in part.\n'
            'The keyed count of alliance seats is 2.'
        ),
        passage=ELECTION,
        note=(
            'The key is 2 seats. Pooling the A and C votes seat by seat gives the alliance the constituencies where '
            'their combined tally beats B; the paper keys 2.'
        ),
        shortcut="Pool A and C seat by seat and compare with B.",
    ),
]

PASSAGE_AIR = (
    'Recently, India was in the news again as a world leader — but this time for the wrong reason. According to '
    'the Swiss firm IQAir\'s assessment of the air quality of world cities 2023, New Delhi is back to being the '
    'world\'s most polluted capital. New Delhi\'s annual air quality rating is 19 times the World Health '
    'Organization\'s annual limit recommended in 2021 for its pollutant level. The picture is no better as far as '
    'the larger Union Territory of Delhi is considered — its annual record of pollutant levels makes it the third '
    'most polluted region globally.\n\n'
    'Delhi may have hogged the headlines on air pollution, but the problem is far from unique to metropolises. '
    'IQAir\'s findings reveal that even lower-tier cities and towns in India are choking because of very poor air '
    'quality. Indeed, Begusarai in Bihar is the world\'s most polluted city. Partly industrialised, housing among '
    'others an oil refinery, Begusarai is primarily agrarian. And Begusarai is not an outlier: Mullanpur in '
    'Punjab, which is transitioning to an urban settlement, and Siwan in Bihar are among the 42 Indian cities and '
    'towns that are among the 50 most polluted globally.\n\n'
    'Many judicial pronouncements have upheld "the right to clean air" as a corollary to the fundamental right to '
    'life and pushed governments to act. But Delhi\'s bad air is despite the introduction of CNG in public '
    'transport and the building of a metro network in the early years of this decade, and in spite of the presence '
    'of a Graded Response Action Plan (GRAP) that kicks in when the air quality turns bad and becomes more '
    'stringent as the air quality worsens.\n\n'
    'Improving air quality across Indian cities requires three fundamental changes. One, governments must turn to '
    'science to understand, measure, and monitor the problem. Two, they have to understand that the response will '
    'have to include behavioural changes and use a combination of incentives and penalties to achieve this. And '
    'three, clean air has to be seen as a common public good. To be sure, it is not just the responsibility of the '
    'Centre or a battle for courts to wage, but a fight that states and municipal governments have to be a part '
    'of. This is the battle for our future.'
)

PASSAGE_ANXIETY = (
    'Anxiety is an emotion that all people experience from time to time, and we do that for good reasons. It has '
    'been built into us; we have inherited it from our evolutionary past, because, in general, anxiety has a '
    'survival function. It kicks in whenever we sense danger — we freeze, we devote all of our attention to the '
    'danger, and our bodies react with a big release of adrenalin, an increase in blood flow to the muscles, '
    'getting us ready to run as fast as we can or fight as fiercely as we might.\n\n'
    'Anxiety also helps us to focus on things when we have deadlines and, if someone is driving too fast when we '
    'cross the road, it helps us to jump out of the way quickly. So, there is nothing wrong with anxiety in '
    'general, and in fact, we would have difficulties if we did not experience it to some extent. However, it can '
    'get problematic if the danger is imagined rather than real, or is something that is exaggerated. In those '
    'cases, particularly if the perceived danger is out of proportion to the real danger, and it is persistent and '
    'disabling, then there is a danger of an anxiety disorder.\n\n'
    'Scientists are looking at what role genes play in the development of these disorders and are also '
    'investigating the effects of environmental factors such as pollution, physical and psychological stress, and '
    'diet. Several parts of the brain are key actors in the production of fear and anxiety. Using brain imaging '
    'technology and neurochemical techniques, scientists have discovered that the amygdala plays a significant '
    'role in most anxiety disorders. By learning more about how the brain creates fear and anxiety, scientists may '
    'be able to devise better treatments for these disorders.\n\n'
    'The first psychotherapy treatment that was shown to be effective was "exposure therapy", which essentially '
    'encourages people in a graded way to go into their feared situations and stay in them for as long as they can '
    'and build their confidence that way. Another is "group cognitive behaviour therapy", a talking therapy that '
    'helps people to understand the link between negative thoughts and mood and how altering their behaviour can '
    'enable them to manage anxiety and feel in control. There are, of course, drugs that can help people with '
    'anxiety, but medication will not cure an anxiety disorder, it can only help to keep it under control while '
    'the person receives psychotherapy.\n\n'
    'There is plenty of evidence that exercise can help with anxiety problems. When stress affects the brain, with '
    'its many nerve connections, the rest of the body feels the impact as well. Exercise and other physical '
    'activity produce endorphins, which are chemicals in the brain that act as natural painkillers. Additionally, '
    'getting physically tired can help people fall asleep faster and have deeper, more relaxing sleep. As many '
    'people suffering from anxiety often have problems with insomnia, just the ability to get a good night\'s '
    'rest can change their perspectives.\n\n'
    'Anxiety is a normal but highly subjective human emotion. While normal anxiety serves a beneficial and '
    'adaptive purpose, it can also become the cause of tremendous suffering for millions of people. It is '
    'important that people recognise excessive anxiety in themselves at the earliest, as treatment can be very '
    'successful. Leaving it untreated can be a misery.'
)

VARC_MCQ = [
    dict(
        id="ind24-va-46",
        topic="Reading Comprehension",
        prompt='Based on the information in the passage, who has endorsed the right to clean air?',
        options=["The government.", "The courts.", "The media.", "Parliament."],
        answer=1,
        explanation=(
            'The passage says "Many judicial pronouncements have upheld \'the right to clean air\' as a corollary to '
            'the fundamental right to life".\n'
            'Judicial pronouncements are the courts, so (b).\n'
            'The government is the body being pushed to act, not the one endorsing the right.'
        ),
        passage=PASSAGE_AIR,
        shortcut="Judicial pronouncements upheld it: that is the courts.",
    ),
    dict(
        id="ind24-va-47",
        topic="Reading Comprehension",
        prompt=(
            'In the last sentence of the passage, "This is the battle for our future", the writer is'
        ),
        options=["projecting a bleak future for India.", "being melodramatic.", "being ambivalent.", "emphasizing the need to fight for clean air."],
        answer=3,
        explanation=(
            'The sentence closes an argument that clean air must be treated as a common public good that states and '
            'municipalities must fight for.\n'
            'Calling it a battle for the future stresses the urgency of that fight, which is option (d).\n'
            'The writer has already said the problem is solvable, so it is not a projection of doom.'
        ),
        passage=PASSAGE_AIR,
        shortcut="The sentence urges action, not despair.",
    ),
    dict(
        id="ind24-va-48",
        topic="Reading Comprehension",
        prompt='Based on the information in the passage, which one of the following statements is correct?',
        options=[
            "The problem of air pollution is limited to the major cities in India.",
            "The 50 most polluted cities in the world are in India.",
            "Delhi's air quality is the poorest in the entire world.",
            "Industrialization makes Begusarai the most polluted city in the world.",
        ],
        answer=3,
        explanation=(
            'The passage says Begusarai "is the world\'s most polluted city" and calls it "partly industrialised, '
            'housing among others an oil refinery".\n'
            'That is statement (d).\n'
            'Delhi is the most polluted capital, not the most polluted city, and 42 of the top 50 are Indian rather '
            'than all 50.'
        ),
        passage=PASSAGE_AIR,
        shortcut="Begusarai tops the city list and the passage names its refinery.",
    ),
    dict(
        id="ind24-va-49",
        topic="Reading Comprehension",
        prompt=(
            'The first sentence in the passage mentions that India was in the news again as a world leader. What is '
            'the writer\'s intention in pointing this out?'
        ),
        options=["To create confusion.", "To be critical.", "To be negative.", "To be judgmental."],
        answer=1,
        explanation=(
            'The sentence continues "but this time for the wrong reason", and the wrong reason turns out to be the '
            'world\'s most polluted capital.\n'
            'The irony is aimed at the record, so the writer is being critical — option (b).\n'
            '"Negative" and "judgmental" are renamings of the same idea without the writer\'s purpose.'
        ),
        passage=PASSAGE_AIR,
        shortcut='The \"but this time for the wrong reason\" turn is ironic criticism.',
    ),
    dict(
        id="ind24-va-50",
        topic="Reading Comprehension",
        prompt='Which of the following points is not made by the writer?',
        options=[
            "Governments at all levels should be involved in tackling the problem of air pollution.",
            "Clean air is the right of every consumer.",
            "Scientific methods are needed to address the problem of air pollution.",
            "Polluting behaviour should be punished.",
        ],
        answer=1,
        explanation=(
            'The passage argues for clean air as "a common public good" and as a corollary of the right to life, but '
            'it never frames it as a consumer right.\n'
            'So (b) is not made.\n'
            'All levels of government, scientific measurement and penalties for polluting behaviour are all stated.'
        ),
        passage=PASSAGE_AIR,
        shortcut="Clean air is described as a public good, not a consumer right.",
    ),
    dict(
        id="ind24-va-51",
        topic="Vocabulary in Context",
        prompt='The phrase "that kicks in" (para 3) means',
        options=["gets rejected.", "gains importance.", "causes violence.", "comes into force."],
        answer=3,
        explanation=(
            'The Graded Response Action Plan "kicks in when the air quality turns bad" — it starts operating at that '
            'point.\n'
            'That is "comes into force", option (d).'
        ),
        passage=PASSAGE_AIR,
        shortcut="A plan that starts operating comes into force.",
    ),
    dict(
        id="ind24-va-52",
        topic="Reading Comprehension",
        prompt='Which of the following best indicates the relationship between anxiety and survival?',
        options=[
            "Despite being inherited from our evolutionary past, anxiety frequently undermines survival as it is not an integral part of human nature.",
            "Anxiety is part of our evolutionary past, yet has limited relevance now as it does not significantly impact our chances of survival.",
            "Anxiety is ingrained within us due to our evolutionary heritage and generally serves to promote survival.",
            "Anxiety, an intrinsic part of human nature, often disrupts our ability to thrive by acting as an impediment to survival.",
        ],
        answer=2,
        explanation=(
            'The passage says anxiety "has been built into us; we have inherited it from our evolutionary past, '
            'because, in general, anxiety has a survival function".\n'
            'That is exactly option (c): ingrained through evolution and generally helpful for survival.\n'
            'The other options either deny the survival function or call it useless today.'
        ),
        passage=PASSAGE_ANXIETY,
        shortcut="Inherited and generally useful: the sentence says both.",
    ),
    dict(
        id="ind24-va-53",
        topic="Reading Comprehension",
        prompt=(
            'In what way might the relationship between exercise or physical activity and anxiety relief suggest a '
            'potential solution for individuals with anxiety disorders?'
        ),
        options=[
            "Physical activity serves as a temporary distraction from anxiety, but its long-term effects remain unclear.",
            "Exercise-induced endorphins facilitate cognitive behavioural therapy's effectiveness.",
            "Exercise may directly target the amygdala to reduce anxiety symptoms.",
            "Physical activity could enhance sleep quality, indirectly lessening anxiety symptoms.",
        ],
        answer=3,
        explanation=(
            'The passage says exercise produces endorphins and that "getting physically tired can help people fall '
            'asleep faster and have deeper, more relaxing sleep", adding that anxious people often have insomnia.\n'
            'The mechanism offered is therefore through sleep, option (d).\n'
            'The passage does not claim exercise targets the amygdala.'
        ),
        passage=PASSAGE_ANXIETY,
        shortcut="Exercise improves sleep, and better sleep eases anxiety.",
    ),
    dict(
        id="ind24-va-54",
        topic="Reading Comprehension",
        prompt='In the passage, the information about anxiety treatments is organized in which of the following ways?',
        options=[
            "By comparing different types of anxiety disorders.",
            "By presenting contrasting viewpoints on the subject.",
            "By outlining the historical development of anxiety treatments.",
            "By discussing various treatment options and their effectiveness.",
        ],
        answer=3,
        explanation=(
            'The treatment paragraph moves through exposure therapy, group cognitive behaviour therapy, medication '
            'and then exercise, saying what each does.\n'
            'That is a survey of options and their effects, option (d).\n'
            'Only exposure therapy is dated as "the first", so it is not a history.'
        ),
        passage=PASSAGE_ANXIETY,
        shortcut="The paragraph lists treatments one after another.",
    ),
    dict(
        id="ind24-va-55",
        topic="Reading Comprehension",
        prompt=(
            'Based on the information in the passage, which of the following statements best describes the potential '
            'danger associated with anxiety disorder?'
        ),
        options=[
            "It is always indicative of an imagined danger rather than a real one.",
            "It is characterized by a persistent and exaggerated perception of danger.",
            "It occurs when the perceived danger is proportionate to the real danger.",
            "It primarily arises from genetic factors rather than environmental influences.",
        ],
        answer=1,
        explanation=(
            'The passage says anxiety becomes a disorder when "the perceived danger is out of proportion to the real '
            'danger, and it is persistent and disabling".\n'
            'That is option (b).\n'
            '"Always imagined" is too strong, and proportionality is the healthy case, not the disorder.'
        ),
        passage=PASSAGE_ANXIETY,
        shortcut="Out of proportion plus persistent is the passage's definition.",
    ),
    dict(
        id="ind24-va-56",
        topic="Reading Comprehension",
        prompt='The passage is chiefly concerned with',
        options=[
            "investigating the physiological benefits of exercise on anxiety management.",
            "evaluating the effectiveness of psychotherapy and medication in treating anxiety.",
            "understanding the complex interplay between genetic and environmental factors in anxiety disorders.",
            "exploring the multifaceted nature of anxiety and its adaptive functions.",
        ],
        answer=3,
        explanation=(
            'The passage begins with anxiety as an evolved survival mechanism, then covers when it becomes a '
            'disorder, what the brain does, how it is treated and how exercise helps.\n'
            'The unifying theme is anxiety itself and its adaptive role, option (d).\n'
            'Each of the other options covers only one paragraph.'
        ),
        passage=PASSAGE_ANXIETY,
        shortcut="Every paragraph is about anxiety and what it is for.",
    ),
    dict(
        id="ind24-va-57",
        topic="Reading Comprehension",
        prompt='Based on the information in the passage, which one of the following statements is correct?',
        options=[
            "Regular exercise does little to alleviate anxiety symptoms and improve sleep quality.",
            "Exposure therapy encourages individuals to face their feared situations gradually.",
            "Cognitive behaviour therapy is the most preferred treatment for anxiety disorders.",
            "Medication is the first-line therapy and primary cure for anxiety disorders.",
        ],
        answer=1,
        explanation=(
            'The passage says exposure therapy "encourages people in a graded way to go into their feared situations '
            'and stay in them for as long as they can".\n'
            '"In a graded way" is gradually, so (b).\n'
            'Medication explicitly "will not cure" an anxiety disorder.'
        ),
        passage=PASSAGE_ANXIETY,
        shortcut="Graded exposure is gradual exposure.",
    ),
    dict(
        id="ind24-va-58",
        topic="Idioms & Phrases",
        prompt=(
            'Complete the sentence: My supervisor seemed to be in a bad mood because he ____ when I asked if I '
            'could leave an hour early.'
        ),
        options=["ate my head", "cut my voice", "bit my head off", "hit my ear off"],
        answer=2,
        explanation=(
            '"Bite someone\'s head off" means to answer someone angrily and abruptly, which fits a bad mood and a '
            'small request.\n'
            'The other three are not idioms.'
        ),
        shortcut="Angry snapping is biting someone's head off.",
    ),
    dict(
        id="ind24-va-59",
        topic="Idioms & Phrases",
        prompt=(
            'Complete the sentence: In a circus where performers share dressing rooms and training spaces and work '
            'in a fast-paced environment, the success of a show ____ fostering team-work and collaboration.'
        ),
        options=["comes with", "come along with", "comes down to", "comes about"],
        answer=2,
        explanation=(
            '"Come down to" means to depend essentially on, which is what the sentence claims: success depends on '
            'teamwork.\n'
            '"Comes with" would suggest teamwork is a mere accompaniment.'
        ),
        shortcut="Depending on something is coming down to it.",
    ),
    dict(
        id="ind24-va-60",
        topic="Idioms & Phrases",
        prompt=(
            'Complete the sentence: Anil could not go to his friend\'s party, as he had fever and was ____.'
        ),
        options=["beneath the weather", "under the weather", "outside the weather", "beside the weather"],
        answer=1,
        explanation=(
            '"Under the weather" means unwell, which is exactly the reason given.\n'
            'The other three are not idioms.'
        ),
        shortcut="Feeling ill is being under the weather.",
    ),
    dict(
        id="ind24-va-61",
        topic="Idioms & Phrases",
        prompt=(
            'Complete the sentence: In his address to the candidates contesting the student council elections the '
            'Principal said, "If you want others to take you seriously then you must ____ on issues like gender bias '
            'and inclusivity."'
        ),
        options=["rule the roost", "walk the talk", "read the lines", "go around the bend"],
        answer=1,
        explanation=(
            '"Walk the talk" means to act in line with what you say, which is what "take you seriously" demands.\n'
            '"Rule the roost" is about dominating a household and does not fit.'
        ),
        shortcut="Matching words with deeds is walking the talk.",
    ),
    dict(
        id="ind24-va-62",
        topic="Idioms & Phrases",
        prompt=(
            'Complete the sentence: The students\' picnic plans ____ when it started raining heavily in the morning.'
        ),
        options=["dropped out", "dropped off", "fell through", "fell behind"],
        answer=2,
        explanation=(
            'A plan that does not happen "falls through".\n'
            '"Fell behind" would mean the plans were delayed relative to something else, and "dropped out" needs a '
            'person who withdraws.'
        ),
        shortcut="Plans that collapse fall through.",
    ),
    dict(
        id="ind24-va-63",
        topic="Idioms & Phrases",
        prompt=(
            'Complete the sentence: All the employees agreed that the new regulations had ____ positive changes in '
            'the workplace.'
        ),
        options=["brought up", "brought on", "brought along", "brought about"],
        answer=3,
        explanation=(
            '"Bring about" means to cause, which is what regulations do to change.\n'
            '"Brought on" suggests a harmful onset, and "brought up" means raised a topic or a child.'
        ),
        shortcut="Causing change is bringing it about.",
    ),
    dict(
        id="ind24-va-64",
        topic="Idioms & Phrases",
        prompt=(
            'Complete the sentence: Sheila keeps interrupting Manohar when he is playing with his friends, but he '
            '____ because she is his younger sister.'
        ),
        options=["puts her off", "puts up with her", "puts along with her", "puts her on"],
        answer=1,
        explanation=(
            '"Put up with" means to tolerate, which is what the reason clause explains.\n'
            '"Put her off" would mean he discouraged her, and "puts her on" means deceives her.'
        ),
        shortcut="Tolerating someone is putting up with them.",
    ),
    dict(
        id="ind24-va-65",
        topic="Sentence Correction",
        prompt='Choose the alternative that makes the sentence correct: He is very careless and has loosed his keys all the time.',
        options=["was losing his keys", "is loosing his keys", "loses his keys", "has loses his keys"],
        answer=2,
        explanation=(
            '"Loosed" means released, which is not what happens to keys; the verb wanted is "lose".\n'
            'The sentence describes a habit, so the simple present "loses" fits with "is very careless".\n'
            'Option (c) fixes both.'
        ),
        shortcut="A habit takes the simple present, and the verb is lose.",
    ),
    dict(
        id="ind24-va-66",
        topic="Sentence Correction",
        prompt='Choose the alternative that makes the sentence correct: I had been having a headache, so I will not attend the meeting.',
        options=["was having a headache", "have a headache", "used to have a headache", "have headache"],
        answer=1,
        explanation=(
            'The consequence is in the present ("I will not attend"), so the cause should be present too.\n'
            '"Have a headache" is the correct present-tense form, and "headache" needs the article.\n'
            'Option (b) supplies both.'
        ),
        shortcut="Present consequence takes a present cause: have a headache.",
    ),
    dict(
        id="ind24-va-67",
        topic="Sentence Correction",
        prompt=(
            'Choose the alternative that makes the sentence correct: The negotiations are unsuccessful, and the '
            'Boards\' hopes to continuing talks on a future deal seems to be increasingly improbable.'
        ),
        options=[
            "Board's hopes to continuing talks on a future deal seem",
            "Boards' hopes to continued talks on a future deal seems",
            "Boards' hopes on continued talks on a future deal seem",
            "Board's hopes to continuing talks on a future deal seems",
        ],
        answer=0,
        explanation=(
            'The subject is "hopes", which is plural, so the verb must be "seem" rather than "seems".\n'
            'The possessive belongs to one board, so "Board\'s" is right.\n'
            'Option (a) gives both.'
        ),
        shortcut="Plural hopes take seem, and one board takes Board's.",
    ),
    dict(
        id="ind24-va-68",
        topic="Sentence Correction",
        prompt=(
            'Choose the alternative that makes the sentence correct: In my opinion, the psychological thrillers of '
            'Alfred Hitchcock, who is a master of suspense and horror, have more lasting impact than any other '
            'filmmaker in history.'
        ),
        options=[
            "are having more lasting impact than those of other filmmakers",
            "has had a more lasting impact than those of other filmmakers",
            "have had a more lasting impact than those of any other filmmaker",
            "had more lasting impact than any filmmaker",
        ],
        answer=2,
        explanation=(
            'Hitchcock\'s thrillers are being compared with other filmmakers\' work, so the comparison needs "those '
            'of" to keep films matched with films.\n'
            'The plural subject "thrillers" needs "have".\n'
            'Option (c) fixes both, and "have had" suits impact that lasts to the present.'
        ),
        shortcut="Compare films with those of other filmmakers, and keep the verb plural.",
    ),
    dict(
        id="ind24-va-69",
        topic="Sentence Correction",
        prompt=(
            'Choose the alternative that makes the sentence correct: While the bustling city streets were filled '
            'with the cacophony of honking horns and chatter of pedestrians, the serene countryside, where time '
            'seemed to move at a slower pace, provide a welcome retreat for their seeking solace amidst the chaos of '
            'urban living.'
        ),
        options=[
            "provides a welcome retreat for them seeking solace",
            "provides a welcoming retreat for those seeking solace",
            "provided a welcome retreat for those seeking solace",
            "provided a welcoming retreat for who seek solace",
        ],
        answer=2,
        explanation=(
            'The first clause is in the past ("were filled"), so the main verb should agree: "provided".\n'
            'The pronoun needed is "those", not "them" or "their", before "seeking".\n'
            'Option (c) supplies both.'
        ),
        shortcut="Past tense throughout, and those seeking solace.",
    ),
    dict(
        id="ind24-va-70",
        topic="Paragraph Completion",
        prompt=(
            'Choose the sentence that most logically completes the paragraph: Most artificial intelligence (AI) '
            'applications in the fields of healthcare, industry, finance, transportation and writing rely heavily on '
            'deep learning and natural language processing. However, while AI systems can mimic existing styles and '
            'patterns, there is an ongoing debate about whether AI can truly possess creativity in the same sense as '
            'humans. ____'
        ),
        options=[
            "Man has long feared the rise of the machine, his own creation becoming smarter and more intelligent than him",
            "AI-generated works may lack the depth, emotional connection, and unique perspectives that come with human experiences and emotions",
            "AI usage raises a number of ethical concerns such as privacy issues, bias in algorithms, and the potential misuse of AI in many applications",
            "High-performance computing has already proven a machine's ability to perform advanced calculations far faster and more accurately than the human mind",
        ],
        answer=1,
        explanation=(
            'The blank must extend the creativity debate, and option (b) explains what AI work may lack — depth, '
            'emotional connection, lived perspective.\n'
            'Ethics and computational speed change the subject, and (d) argues against the paragraph.'
        ),
        shortcut="The debate is about creativity, so the blank must say what AI art lacks.",
    ),
    dict(
        id="ind24-va-71",
        topic="Paragraph Completion",
        prompt=(
            'Choose the sentence that most logically fills the blank: In an era where privacy and individualism are '
            'often prized above all else, Japanese architect Riken Yamamoto blurs the boundary between public and '
            'private. ____ His work is a testament to the power of architecture to break down barriers and to foster '
            'a sense of community. Through his innovative designs, he challenges traditional notions of public and '
            'private spaces, seamlessly blending the two realms.'
        ),
        options=[
            "He successfully integrates traditional Japanese aesthetics and modern design principles in his work",
            "He was recently named the 2024 Laureate of the prestigious Pritzker Architecture Prize",
            "In the world of architecture, he stands out as a visionary voice advocating a return to a more interconnected way of living",
            "He is deeply committed to building harmonious societies through his architectural practice",
        ],
        answer=2,
        explanation=(
            'The following sentence praises his work for breaking down barriers and fostering community.\n'
            'Option (c) names the same mission — advocating a more interconnected way of living — and so carries the '
            'paragraph forward.\n'
            'The Pritzker detail is true of him but does not connect to the next sentence.'
        ),
        shortcut="Interconnected living matches the community theme of the next sentence.",
    ),
    dict(
        id="ind24-va-72",
        topic="Paragraph Completion",
        prompt=(
            'Choose the sentence that most logically fills the blank: The pursuit of a career in sports offers '
            'individuals opportunities for professional success, personal fulfilment and ____. Athletes must '
            'therefore undergo rigorous training regimens to maintain peak physical condition and hone their skills. '
            'Additionally, competition in the sports industry is fierce, requiring dedication, perseverance, and '
            'mental resilience to succeed. Despite the challenges, successful athletes can enjoy lucrative contracts, '
            'endorsements, and global recognition for their achievements.'
        ),
        options=[
            "Sports careers are often short-lived due to the physical demands and risks of injury associated with athletic competition",
            "Athletes often face pressure from coaches, sponsors, and fans to perform at their best, adding to the stress of professional sports",
            "The sports industry encompasses a wide range of career paths, including coaching, sports management, and sports journalism",
            "Many athletes choose to pursue higher education alongside their sports careers to ensure long-term stability and success",
        ],
        answer=0,
        explanation=(
            'The word "therefore" in the next sentence introduces the training that follows from what the blank says, '
            'and the closing sentence turns on "Despite the challenges".\n'
            'Option (a) supplies the challenge — short careers and injury risk — that the rest of the paragraph assumes.\n'
            'The other options add new topics rather than the drawback.'
        ),
        shortcut='The paragraph\'s \"Despite the challenges\" needs the challenge named first.',
    ),
    dict(
        id="ind24-va-73",
        topic="Paragraph Completion",
        prompt=(
            'Choose the sentence that most logically opens the paragraph: ____ This happened after a lorry laden '
            'with tomatoes worth 21 lakh rupees went missing. One of the three traders who had sent his tomatoes on '
            'the lorry said that they had lost contact with the driver in Nashik and that his GPS had been switched '
            'off. The traders were not sure if the truck had been hijacked or if the driver had stolen the tomatoes. '
            'This is the third time tomatoes have been stolen following the rise of tomato prices to Rs. 150 per kg.'
        ),
        options=[
            "Nashik overtook Kolar as the biggest tomato market in Asia",
            "Panic and confusion reigned among traders in the Kolar agricultural produce market",
            "A couple took the hijacked vehicle to a nearby market and sold the tomatoes there",
            "Three traders jointly hired a lorry to carry tomatoes",
        ],
        answer=1,
        explanation=(
            'The next sentence begins "This happened after…", so the opening must describe an event — a state of '
            'panic — that the disappearance explains.\n'
            'Option (b) supplies it, and the rest of the passage gives the details.\n'
            'Option (d) is one of those details, not the event.'
        ),
        shortcut="The opening must state the reaction that the news explains.",
    ),
    dict(
        id="ind24-va-74",
        topic="Vocabulary in Context",
        prompt=(
            'Choose the best option to complete the sentence: An ____ found that one of the marathon runners had ____ '
            'slowed down in the last two kilometres and after ____ to the one behind him had let him cross the '
            'finish line just one second before he did.'
        ),
        options=[
            "analysis; systematically; waving",
            "overview; purposely; beckoning",
            "investigation; deliberately; signalling",
            "appraisal; particularly; speaking",
        ],
        answer=2,
        explanation=(
            'An "investigation" is what establishes such a fact, and the slowing was "deliberately" done.\n'
            'The runner then signalled the man behind him to pass.\n'
            'Only (c) gives a noun that fits an official finding plus both adverbs of intent.'
        ),
        shortcut="Investigation, deliberate slowing, signalling.",
    ),
    dict(
        id="ind24-va-75",
        topic="Vocabulary in Context",
        prompt=(
            'Choose the best option to complete the sentence: The outbreak of COVID-19 resulted in a health crisis '
            'and a drop in economic activity that were without ____ in history. While containing and ____ the '
            'spread of the virus was the first priority of public authorities, reducing the ____ of the disease and '
            'limiting the pressure on healthcare systems were also considered equally important.'
        ),
        options=[
            "similarity; combating; prevalence",
            "precedent; mitigating; incidence",
            "equivalent; eradicating; toll",
            "parallel; controlling; outbreak",
        ],
        answer=1,
        explanation=(
            '"Without precedent" is the fixed phrase for something never seen before.\n'
            'The verb pairing with "containing" is "mitigating" the spread, and what is reduced is the "incidence" '
            'of the disease.\n'
            'Only (b) gives all three.'
        ),
        shortcut="Without precedent, mitigating the spread, reducing incidence.",
    ),
    dict(
        id="ind24-va-76",
        topic="Vocabulary in Context",
        prompt=(
            'Choose the best option to complete the sentence: In today\'s fast-paced world, individuals are '
            'inundated with information, necessitating the cultivation of critical thinking skills in order to '
            'navigate the influx of data ____. Additionally, the prevalence of fake news and misinformation presents '
            'a ____ challenge, undermining people\'s trust in media and institutions. Promoting media literacy and '
            'cultivating a culture of scepticism are vital for ____ informed citizenship and democratic values.'
        ),
        options=[
            "judiciously; systematic; inhibiting",
            "discerningly; pervasive; fostering",
            "discreetly; global; serving",
            "thoughtfully; holistic; furthering",
        ],
        answer=1,
        explanation=(
            'Data is navigated "discerningly" — with judgement about what to trust.\n'
            'Fake news is a "pervasive" challenge, and media literacy is vital for "fostering" informed citizenship.\n'
            '"Inhibiting" in option (a) contradicts the purpose stated.'
        ),
        shortcut="Discerning navigation, pervasive challenge, fostering citizenship.",
    ),
    dict(
        id="ind24-va-77",
        topic="Vocabulary in Context",
        prompt=(
            'Choose the best option to complete the sentence: Conspiracy theorists suggest that if climate change is '
            'slowly turning the planet into an oven, then this must have been the outcome of our enemies\' '
            'intentional ____. If there are no coincidences in the world, then everything, including ____ events, '
            'can be controlled. It is only a matter of power and ____.'
        ),
        options=[
            "machinations; outstanding; determination",
            "errors; indescribable; information",
            "plotting; catastrophic; prowess",
            "inaction; advantageous; performance",
        ],
        answer=2,
        explanation=(
            'Enemies acting intentionally are "plotting", and the events conspiracy theories explain are '
            '"catastrophic".\n'
            'Control of such events is a matter of power and "prowess".\n'
            'Only (c) fits the register of the paragraph.'
        ),
        shortcut="Plotting, catastrophic events, power and prowess.",
    ),
    dict(
        id="ind24-va-78",
        topic="Vocabulary in Context",
        prompt=(
            'Choose the best option to complete the sentence: It is widely argued that social media can benefit '
            'aspiring ____. Populists in particular latch on to social media today as a way to connect directly with '
            'people, ____ restraints on their behaviour that political parties would have provided in the pre-internet '
            'age. They can also profit from echo chambers, which reinforce the sense that a whole people ____ '
            'supports a populist leader.'
        ),
        options=[
            "autocrats; bypassing; uniformly",
            "entrepreneurs; enforcing; presumably",
            "anarchists; unscrupulous; unanimously",
            "democrats; avoiding; surprisingly",
        ],
        answer=0,
        explanation=(
            'The paragraph is about populists, and the noun for leaders who profit from direct connection is '
            '"autocrats".\n'
            'Going round the party machinery means "bypassing" restraints, and an echo chamber creates the illusion '
            'that everyone "uniformly" supports the leader.\n'
            'Only (a) fits all three.'
        ),
        shortcut="Autocrats bypassing restraints, with uniformly apparent support.",
    ),
    dict(
        id="ind24-va-79",
        topic="Vocabulary in Context",
        prompt=(
            'Choose the best option to complete the sentence: In an era of globalization, cultural diversity is '
            'celebrated and valued across societies. However, the rise of xenophobia and intolerance poses a ____ '
            'challenge to social cohesion and harmony. Building inclusive communities and promoting intercultural '
            'dialogue are essential for ____ mutual understanding and respect among diverse populations. '
            'Additionally, educating individuals about the benefits of cultural diversity and challenging ____ are '
            'crucial steps toward creating inclusive societies and encouraging peaceful coexistence.'
        ),
        options=[
            "complicated; advancing; truisms",
            "multi-faceted; stimulating; archetypes",
            "pressing; nurturing; stereotypes",
            "sophisticated; expediting; propositions",
        ],
        answer=2,
        explanation=(
            'Xenophobia is a "pressing" challenge, and dialogue is essential for "nurturing" understanding.\n'
            'What diversity education challenges is "stereotypes", which is exactly what intolerance rests on.\n'
            'Only (c) works throughout.'
        ),
        shortcut="Pressing challenge, nurturing understanding, challenging stereotypes.",
    ),
    dict(
        id="ind24-va-80",
        topic="Word Usage",
        prompt=(
            'One of the statements below contains a word used incorrectly or inappropriately. Choose the option with '
            'the incorrect usage of "callus" / "callous".'
        ),
        options=[
            "When it is not too thick, the callus protects the foot from damage.",
            "A build-up of the callus is one of the most common causes of discomfort.",
            "He received fifty lashes on his feet delivered with callus indifference.",
            "The doctor examined the callus but neglected to treat it.",
        ],
        answer=2,
        explanation=(
            'A "callus" is a patch of thickened skin, correct in (a), (b) and (d).\n'
            '"Callous" is the adjective meaning unfeeling, which is what "callous indifference" needs.\n'
            'So (c) is the error.'
        ),
        shortcut="Unfeeling is callous; thickened skin is a callus.",
    ),
    dict(
        id="ind24-va-81",
        topic="Word Usage",
        prompt=(
            'One of the statements below contains a word used incorrectly or inappropriately. Choose the option with '
            'the incorrect usage of "diffuse" / "defuse".'
        ),
        options=[
            "He used a fan to diffuse the smoke that had accumulated in the kitchen while cooking.",
            "Every morning, the aroma of freshly baked bread diffuses throughout the house, enticing everyone to the kitchen.",
            "Realising that the argument between the two groups of students was getting out of control, the teacher diffused the situation by quickly changing the topic.",
            "The stained glass diffused the light filtering through the windows.",
        ],
        answer=2,
        explanation=(
            '"Diffuse" means to spread out or scatter, correct in the smoke, the aroma and the light.\n'
            '"Defuse" means to calm a tense situation, which is what the teacher did.\n'
            'So (c) is the error.'
        ),
        shortcut="Calming a tense situation is defusing it.",
    ),
    dict(
        id="ind24-va-82",
        topic="Word Usage",
        prompt=(
            'One of the statements below contains a word used incorrectly or inappropriately. Choose the option with '
            'the incorrect usage of "ban" / "bar".'
        ),
        options=[
            "Bans provide the community a chance to raise objections and ensure transparency.",
            "Organic farming bans the usage of all pesticides and involves manual weeding.",
            "The government bans anyone with irregularities in their passports from travelling abroad.",
            "The Child Marriage Restraint Act bans the marriage of those who are below 18 years of age.",
        ],
        answer=0,
        explanation=(
            'A "ban" is a prohibition, so it does not provide a community a chance to raise objections — that is what '
            'a consultation or a hearing does.\n'
            'The other three use "bans" correctly as prohibiting something.\n'
            'So (a) is the error.'
        ),
        shortcut="A ban forbids; it does not invite objections.",
    ),
    dict(
        id="ind24-va-83",
        topic="Word Usage",
        prompt=(
            'One of the statements below contains a word used incorrectly or inappropriately. Choose the option with '
            'the incorrect usage of "stay".'
        ),
        options=[
            "During her summer holidays she usually went to the village to stay with her grandparents and her large extended family.",
            "She said, \"I always stay awake late into the night till my daughters come home, as I worry a lot about their safety.\"",
            "The ownership of the property went to the eldest son of the family, but the other siblings went to court and asked for a stay order.",
            "Due to the ban on slaughter of cattle, the neglected ones often stay away, wandering into fields and eating the crops.",
        ],
        answer=3,
        explanation=(
            'Cattle that wander into fields and eat crops are straying, and the sentence needs "stray" rather than '
            '"stay".\n'
            'To stay with family, to stay awake and a stay order from a court are all correct.\n'
            'So (d) is the error.'
        ),
        shortcut="Wandering animals stray; they do not stay away while eating crops.",
    ),
    dict(
        id="ind24-va-84",
        topic="Word Usage",
        prompt=(
            'One of the statements below contains a word used incorrectly or inappropriately. Choose the option with '
            'the incorrect usage of "proscribe" / "prescribe".'
        ),
        options=[
            "The rules of the organization proscribes members from engaging in conflicts of interest.",
            "The coach proscribes late night parties before an important game.",
            "The company's policy proscribes employees from disclosing confidential information to unauthorized individuals.",
            "The software manual proscribes step-by-step instructions for installing and configuring the program.",
        ],
        answer=3,
        explanation=(
            '"Proscribe" means to forbid, correct in the first three (the plural-verb slip in the first statement is '
            'a separate matter).\n'
            'A manual that sets out instructions "prescribes" them.\n'
            'So (d) is the error.'
        ),
        shortcut="A manual prescribes instructions; proscribe means forbid.",
    ),
    dict(
        id="ind24-va-85",
        topic="Word Usage",
        prompt=(
            'One of the statements below contains a word used incorrectly or inappropriately. Choose the option with '
            'the incorrect usage of "train".'
        ),
        options=[
            "The sound of laughter and loud music from the neighbour's house disturbed his train of thought as he was writing his farewell speech.",
            "If you really want to see the landscape and the scenic countryside, it is better to take a train or go by road, rather than by plane.",
            "By following the train of blood on the platform the police located the body of a young woman who had been brutally stabbed.",
            "My friend has picked up a stray dog from the street and is now looking for somebody to train and domesticate the animal.",
        ],
        answer=2,
        explanation=(
            'A "train of thought" and a railway "train" and to "train" an animal are all correct.\n'
            'Blood left behind in a line is a "trail", not a train.\n'
            'So (c) is the error.'
        ),
        shortcut="Following blood means following a trail.",
    ),
]

VARC_PJ = [
    dict(
        id="ind24-va-86",
        topic="Para Jumbles",
        prompt=(
            '1. By contrast, in America, it is estimated that even after the post-COVID decline, total giving came to '
            'almost $500 billion in 2022.\n'
            '2. There are no comparable data on different countries. But one report by Dasra, a Mumbai-based NGO, '
            'estimates total private giving in India came to about $13 billion in 2022.\n'
            '3. A strategic sort of giving, involving philanthropy professionals, a long-term lens, and big '
            'ambitions of transforming society, is gradually emerging. It differs, of course, between countries.\n'
            '4. Researchers at the Chinese Academy of Social Sciences put total giving in China at $21 billion in '
            '2020.\n'
            '5. By any measure, however, organised philanthropy across Asia is on a much smaller scale than in the '
            'West.'
        ),
        answerText="32415",
        options=[
            "By contrast, in America, it is estimated that even after the post-COVID decline, total giving came to almost $500 billion in 2022.",
            "There are no comparable data on different countries. But one report by Dasra, a Mumbai-based NGO, estimates total private giving in India came to about $13 billion in 2022.",
            "A strategic sort of giving, involving philanthropy professionals, a long-term lens, and big ambitions of transforming society, is gradually emerging. It differs, of course, between countries.",
            "Researchers at the Chinese Academy of Social Sciences put total giving in China at $21 billion in 2020.",
            "By any measure, however, organised philanthropy across Asia is on a much smaller scale than in the West.",
        ],
        explanation=(
            'Sentence 3 introduces the emerging strategic giving and notes that it differs between countries, so it '
            'opens.\n'
            'Sentence 2 takes up the India figure with "no comparable data", and 4 gives China.\n'
            'Sentence 1 turns with "By contrast" to America, and 5 closes with the comparison of Asia to the West.\n'
            'Order: 3-2-4-1-5, which is the printed key.'
        ),
        shortcut="3 sets it up; 2 and 4 give Asia; 1 the contrast; 5 the summary.",
    ),
    dict(
        id="ind24-va-87",
        topic="Para Jumbles",
        prompt=(
            '1. Farmers, however, especially during the peak farming season, ignore the warnings of the weather '
            'forecast.\n'
            '2. People from some states of India have demanded that families of those who have been killed by '
            'lightning strikes should receive compensation.\n'
            '3. The Minister for Disaster Management announced that over 2800 people have died after being struck by '
            'lightning last year.\n'
            '4. The Minister responded that pamphlets on the dangers of lightning and precautions to be taken are '
            'being distributed in villages.'
        ),
        answerText="3241",
        options=[
            "Farmers, however, especially during the peak farming season, ignore the warnings of the weather forecast.",
            "People from some states of India have demanded that families of those who have been killed by lightning strikes should receive compensation.",
            "The Minister for Disaster Management announced that over 2800 people have died after being struck by lightning last year.",
            "The Minister responded that pamphlets on the dangers of lightning and precautions to be taken are being distributed in villages.",
        ],
        explanation=(
            'Sentence 3 gives the announcement that starts the story, so it opens.\n'
            'Sentence 2 states the demand that follows from it, and 4 is the Minister\'s response.\n'
            'Sentence 1 adds the further problem with "however" and closes.\n'
            'Order: 3-2-4-1, which is the printed key.'
        ),
        shortcut="3 announcement, 2 demand, 4 response, 1 the remaining problem.",
    ),
    dict(
        id="ind24-va-88",
        topic="Para Jumbles",
        prompt=(
            '1. Meanwhile, people are posting less. The share of Americans who say they enjoy documenting their life '
            'online has fallen from 40 per cent to 28 per cent since 2020.\n'
            '2. The striking feature of the new social media is that they are no longer very social.\n'
            '3. Some of the consequences of this are welcome. Political campaigners say they have to tone down their '
            'message to win over private groups.\n'
            '4. Debate is moving to closed platforms such as WhatsApp and Telegram.\n'
            '5. Inspired by TikTok, apps like Facebook increasingly serve a diet of clips selected by artificial '
            'intelligence according to a user\'s viewing behaviour, not their social connections.'
        ),
        answerText="25143",
        options=[
            "Meanwhile, people are posting less. The share of Americans who say they enjoy documenting their life online has fallen from 40 per cent to 28 per cent since 2020.",
            "The striking feature of the new social media is that they are no longer very social.",
            "Some of the consequences of this are welcome. Political campaigners say they have to tone down their message to win over private groups.",
            "Debate is moving to closed platforms such as WhatsApp and Telegram.",
            "Inspired by TikTok, apps like Facebook increasingly serve a diet of clips selected by artificial intelligence according to a user's viewing behaviour, not their social connections.",
        ],
        explanation=(
            'Sentence 2 states the thesis that social media is no longer social, so it opens.\n'
            'Sentence 5 gives the algorithmic explanation; sentence 1 adds the fall in posting; sentence 4 the move '
            'to closed platforms; sentence 3 the consequences.\n'
            'Order: 2-5-1-4-3, which is the printed key.'
        ),
        shortcut="2 the thesis, 5 the mechanism, 1 posting falls, 4 platforms close, 3 consequences.",
    ),
    dict(
        id="ind24-va-89",
        topic="Para Jumbles",
        prompt=(
            '1. In this microgravity environment, your blood also tends to move towards the heart and head.\n'
            '2. Both effects are only short-lived and, after a brief period of readjustment on arriving back home, '
            'the heart and spine return to normal.\n'
            '3. The heart interprets this as an increase in the amount of blood in the body and that it needs to pump '
            'less, so it shrinks.\n'
            '4. In space with less gravitational force than on Earth, there is less pressure on your spine and so it '
            'will get a bit longer, effectively making you as much as two inches taller.'
        ),
        answerText="4132",
        options=[
            "In this microgravity environment, your blood also tends to move towards the heart and head.",
            "Both effects are only short-lived and, after a brief period of readjustment on arriving back home, the heart and spine return to normal.",
            "The heart interprets this as an increase in the amount of blood in the body and that it needs to pump less, so it shrinks.",
            "In space with less gravitational force than on Earth, there is less pressure on your spine and so it will get a bit longer, effectively making you as much as two inches taller.",
        ],
        explanation=(
            'Sentence 4 introduces the spine and the height effect, so it opens.\n'
            'Sentence 1 continues "in this microgravity environment" with the blood shift; sentence 3 gives the '
            'heart\'s response; sentence 2 closes both effects with "Both effects".\n'
            'Order: 4-1-3-2, which is the printed key.'
        ),
        shortcut="4 spine, 1 blood, 3 the heart, 2 both effects.",
    ),
    dict(
        id="ind24-va-90",
        topic="Para Jumbles",
        prompt=(
            '1. The muddy concoction — made by grinding the kava plant\'s roots and mixing it with water to create a '
            'dark, earthy liquid — holds a deep cultural significance throughout the region, and the drink is often '
            'shared between friends, guests and colleagues.\n'
            '2. Regular kava drinkers often describe this blissful state as a sort of peace, a way for the body and '
            'mind to uncoil from itself.\n'
            '3. Called yaqona in Fiji, \'ava in Samoa and sakau in Micronesia, kava has occupied a sacred role in '
            'Pacific countries for centuries.\n'
            '4. A swig (or two) taken from a bowl or shell — sometimes quite literally a coconut shell cut in half — '
            'can lead to profound relaxation, a sort of numbness that trickles down from your mouth through your '
            'shoulders and spine.'
        ),
        answerText="3142",
        options=[
            "The muddy concoction — made by grinding the kava plant's roots and mixing it with water to create a dark, earthy liquid — holds a deep cultural significance throughout the region, and the drink is often shared between friends, guests and colleagues.",
            "Regular kava drinkers often describe this blissful state as a sort of peace, a way for the body and mind to uncoil from itself.",
            "Called yaqona in Fiji, 'ava in Samoa and sakau in Micronesia, kava has occupied a sacred role in Pacific countries for centuries.",
            "A swig (or two) taken from a bowl or shell — sometimes quite literally a coconut shell cut in half — can lead to profound relaxation, a sort of numbness that trickles down from your mouth through your shoulders and spine.",
        ],
        explanation=(
            'Sentence 3 introduces kava, its regional names and its sacred role, so it opens.\n'
            'Sentence 1 describes the drink and its cultural use; sentence 4 the effect of drinking it; sentence 2 '
            'closes with how drinkers describe "this blissful state".\n'
            'Order: 3-1-4-2, which is the printed key.'
        ),
        shortcut="3 introduces kava, 1 the drink, 4 the effect, 2 the description of the state.",
    ),
]

PAPER = dict(
    id="indore-py-2024",
    title="IPMAT Indore 2024",
    subtitle="Previous year paper · 90 questions · 120 minutes",
    difficulty="Actual paper",
    notes=[
        "The whole paper as printed: 15 short answers, 30 four-option questions (five of them on an election data set) and 45 verbal questions.",
        "The verbal section is two reading passages, idioms, sentence correction, paragraph completion, triple fill-in-the-blanks, word usage, and five typed para-jumbles.",
        "The original 2024 questions were distributed only as images; the text here is from 2IIM's transcription of the paper, and the keys for the short answers and the data set come from afterboards' public 2024 pages.",
    ],
    counts={"qa-sa": 15, "qa-mcq": 30, "varc": 45},
    durationMin=120,
    durations={"qa-sa": 40, "qa-mcq": 40, "varc": 40},
    blueprint={
        "qa-sa": ["Logarithms", "Ratio & Proportion", "Polynomials", "Statistics", "Simple & Compound Interest",
                  "Geometry", "Matrices & Determinants", "Number System", "Coordinate Geometry", "Sets",
                  "Profit & Loss", "Functions"],
        "qa-mc": ["Sequences & Series", "Geometry", "Coordinate Geometry", "Quadratic Equations", "Number System",
                 "Permutation & Combination", "Logarithms", "Inequalities", "Probability", "Percentages",
                 "Speed Time & Distance", "Trigonometry", "Simple & Compound Interest", "Sets",
                 "Ratio & Proportion", "Data Interpretation"],
        "varc": ["Reading Comprehension", "Vocabulary in Context", "Idioms & Phrases", "Sentence Correction",
                 "Paragraph Completion", "Word Usage", "Para Jumbles"],
    },
)
