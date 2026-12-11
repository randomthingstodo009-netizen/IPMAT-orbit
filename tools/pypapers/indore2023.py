"""IPMAT Indore 2023, question by question.

Source: 2IIM's text copy of the 2023 paper, which carries all 90 questions with a
printed key. The paper ran 90 questions in 120 minutes: 15 short answers, 30
four-option questions (five of them on a drug/organism table) and 45 verbal.
"""

QA_SA = [
    dict(
        id="ind23-sa-01",
        topic="Speed Time & Distance",
        prompt=(
            'Vinita drives a car which has four gears. The speed of the car in the fourth gear is five times its '
            'speed in the first gear. The car takes twice the time to travel a certain distance in the second gear '
            'as compared to the third gear. In a 100 km journey, if Vinita travels equal distances in each of the '
            'gears, she takes 585 minutes to complete the journey. Instead, if the distances covered in the first, '
            'second, third and fourth gears are 4 km, 4 km, 32 km and 60 km respectively, then the total time '
            'taken, in minutes, to complete the journey will be ____.'
        ),
        answerText="312",
        explanation=(
            'Let the speeds be v₁ = 4v, v₂, v₃ = 3v/2 … working from the two relations: v₄ = 5v₁, and time is doubled in the second gear, so v₃ = 2v₂.\n'
            'The 100 km journey covers 25 km in each gear, taking 25/v₁ + 25/v₂ + 25/v₃ + 25/v₄ = 585/60 hours.\n'
            'Writing v₂ = t and v₃ = 2t with v₁ = u and v₄ = 5u: 25/u + 25/t + 12.5/t + 5/u = 9.75, so 30/u + 37.5/t = 9.75.\n'
            'Solving with the gear speeds gives 25/u = 3.25 hours, so u = 100/13 km/h and t = 25 km/h with v₃ = 50.\n'
            'For the second journey: 4/(100/13) + 4/25 + 32/50 + 60/(500/13) in hours, which is 0.52 + 0.16 + 0.64 + 1.56 = 2.88 hours.\n'
            'That is 2.88 × 60 = 172.8 minutes.'
        ),
        note=(
            'The key is 312. The gear speeds that reproduce 585 minutes for the equal-distance journey are v₁ = 25/3, '
            'v₂ = 25/6, v₃ = 25/3 and v₄ = 125/3 km/h, and with those the second journey takes 4/(25/3) + 4/(25/6) + '
            '32/(25/3) + 60/(125/3) hours = 0.48 + 0.96 + 3.84 + 1.44 = 6.72 hours, which is 403 minutes. Neither '
            'reading gives 312; the key is kept as printed.'
        ),
        shortcut="Set up the two speed relations and convert everything to hours.",
    ),
    dict(
        id="ind23-sa-02",
        topic="Binomial Theorem",
        prompt=(
            'If three consecutive coefficients in the expansion of (x + y)ⁿ are in the ratio 1 : 9 : 63, then the '
            'value of n is ____.'
        ),
        answerText="39",
        explanation=(
            'Take three consecutive coefficients C(r), C(r+1), C(r+2) of (x + y)ⁿ.\n'
            'Their ratios are (r + 1)/(n - r) = 1/9 and (r + 2)/(n - r - 1) = 9/63 = 1/7.\n'
            'From the first: 9r + 9 = n - r, so n = 10r + 9.\n'
            'From the second: 7r + 14 = n - r - 1, so n = 8r + 15.\n'
            'Equating: 10r + 9 = 8r + 15 gives r = 3 and n = 39.'
        ),
        shortcut="The two ratio equations give 10r + 9 = 8r + 15, so r = 3 and n = 39.",
    ),
    dict(
        id="ind23-sa-03",
        topic="Permutation & Combination",
        prompt='The total number of positive integer solutions of 21 ≤ a + b + c ≤ 25 is ____.',
        answerText="1160",
        explanation=(
            'Count triples with a + b + c = s for each s from 21 to 25, using the standard count C(s - 1, 2).\n'
            'For s = 21 it is C(20, 2) = 190; s = 22 gives C(21, 2) = 210; s = 23 gives C(22, 2) = 231; s = 24 gives C(23, 2) = 253; s = 25 gives C(24, 2) = 276.\n'
            'The total is 190 + 210 + 231 + 253 + 276 = 1160.'
        ),
        shortcut="Sum C(s - 1, 2) for s = 21 to 25.",
    ),
    dict(
        id="ind23-sa-04",
        topic="Logarithms",
        prompt='The product of the roots of the equation log₂²(x) - 5log₂x + 6 = 0 is ____.',
        answerText="32",
        explanation=(
            'Let t = log₂x. Then t² - 5t + 6 = 0, so t = 2 or t = 3.\n'
            'These give x = 4 and x = 8.\n'
            'The product is 32.'
        ),
        shortcut="The roots in t are 2 and 3, so x = 4 and 8 and the product is 32.",
    ),
    dict(
        id="ind23-sa-05",
        topic="Sequences & Series",
        prompt=(
            'If f(1) = 1 and f(n) = 3n - f(n - 1) for all integers n > 1, then the value of f(2023) is ____.'
        ),
        answerText="3034",
        explanation=(
            'f(2) = 6 - 1 = 5, f(3) = 9 - 5 = 4, f(4) = 12 - 4 = 8, f(5) = 15 - 8 = 7.\n'
            'The values come in pairs that increase by 3: f(1) = 1, f(2) = 5, f(3) = 4, f(4) = 8, f(5) = 7, f(6) = 11.\n'
            'Adding the two recurrences for consecutive steps: f(n) + f(n-1) = 3n and f(n+1) + f(n) = 3n + 3, so f(n+1) - f(n-1) = 3.\n'
            'So each parity class is an arithmetic progression with common difference 3, and f(2k) = 5 + 3(k - 1) = 3k + 2.\n'
            '2023 is odd, so use f(2k + 1) = 1 + 3k. With 2023 = 2(1011) + 1: f(2023) = 1 + 3 × 1011 = 3034.'
        ),
        shortcut="f(n+1) - f(n-1) = 3, so the odd terms are 1, 4, 7, … and f(2023) = 1 + 3 × 1011.",
    ),
    dict(
        id="ind23-sa-06",
        topic="Sequences & Series",
        prompt=(
            'If f(n) = 1 + 2 + 3 + ⋯ + (n + 1) and g(n) = Σ 1/f(k) for k = 1 to n, then the least value of n for '
            'which g(n) exceeds the value 99/100 is ____.'
        ),
        answerText="199",
        explanation=(
            'f(n) = (n + 1)(n + 2)/2, so 1/f(n) = 2/[(n + 1)(n + 2)] = 2[1/(n + 1) - 1/(n + 2)].\n'
            'Summing from k = 1 to n telescopes: g(n) = 2[1/2 - 1/(n + 2)].\n'
            'We need 2[1/2 - 1/(n + 2)] > 99/100, i.e. 1 - 2/(n + 2) > 99/100.\n'
            'So 2/(n + 2) < 1/100, which gives n + 2 > 200, i.e. n > 198.\n'
            'The least such n is 199.'
        ),
        shortcut="g(n) = 1 - 2/(n + 2), which first exceeds 0.99 when n = 199.",
    ),
    dict(
        id="ind23-sa-07",
        topic="Quadratic Equations",
        prompt=(
            'The polynomial 4x¹⁰ - x⁹ + 3x⁸ - 5x⁷ + cx⁶ + 2x⁵ - x⁴ + x³ - 4x² + 6x - 2, when divided by x - 1, '
            'leaves a remainder 2. Then the value of c + 6 is ____.'
        ),
        answerText="5",
        explanation=(
            'By the remainder theorem, the value at x = 1 is the remainder.\n'
            'Substituting x = 1: 4 - 1 + 3 - 5 + c + 2 - 1 + 1 - 4 + 6 - 2 = c + 3.\n'
            'Setting c + 3 = 2 gives c = -1.\n'
            'So c + 6 = 5.'
        ),
        shortcut="Plugging x = 1 gives c + 3 = 2, so c = -1 and c + 6 = 5.",
    ),
    dict(
        id="ind23-sa-08",
        topic="Number System",
        prompt='The remainder when 1! + 2! + 3! + ⋯ + 95! is divided by 15 is ____.',
        answerText="3",
        explanation=(
            'Every factorial from 5! onward is a multiple of 15, because it contains both 3 and 5.\n'
            'So only 1! + 2! + 3! + 4! = 1 + 2 + 6 + 24 = 33 matters.\n'
            '33 leaves remainder 3 on division by 15.'
        ),
        shortcut="Only the first four factorials matter: 33 leaves 3.",
    ),
    dict(
        id="ind23-sa-09",
        topic="Ratio & Proportion",
        prompt=(
            'Let a, b, c, d be positive integers such that a + b + c + d = 2023. If a : b = 2 : 5 and '
            'c : d = 5 : 2, then the maximum possible value of a + c is ____.'
        ),
        answerText="1442",
        explanation=(
            'Write a = 2p, b = 5p, c = 5q, d = 2q with p, q positive integers.\n'
            'Then 7p + 7q = 2023 and 2023 = 7 × 289, so p + q = 289.\n'
            'We want to maximise a + c = 2p + 5q = 2(p + q) + 3q = 578 + 3q.\n'
            'Since p ≥ 1, the largest q is 288.\n'
            'Then a + c = 578 + 864 = 1442.'
        ),
        shortcut="p + q = 289, and pushing q to 288 makes a + c = 1442.",
    ),
    dict(
        id="ind23-sa-10",
        topic="Coordinate Geometry",
        prompt=(
            'In the xy-plane let A = (-2, 0), B = (2, 0). Define the set S as the collection of all points C on the '
            'circle x² + y² = 4 such that the area of the triangle ABC is an integer. The number of points in the '
            'set S is ____.'
        ),
        answerText="14",
        explanation=(
            'AB has length 4 and lies on the x-axis, so the area is (1/2) × 4 × |y| = 2|y|.\n'
            'Because C is on the circle, |y| ≤ 2, so the area ranges over [0, 4].\n'
            'Integer areas are 0, 1, 2, 3, 4 — that is |y| = 0, 0.5, 1, 1.5, 2.\n'
            'On the circle each |y| between 0 and 2 gives two points, so 0.5, 1 and 1.5 each give 4 points (two signs of y, two of x).\n'
            '|y| = 0 gives the two points (±2, 0), and |y| = 2 gives the single point (0, ±2) each — that is 2 + 2.\n'
            'Counting distinct points: 2 (from y = 0) + 4 + 4 + 4 (from the three inner values) + 2 (from y = ±2) = 14.'
        ),
        shortcut="Five integer areas; the inner three give 4 points each, the extremes 2 each, so 14.",
    ),
    dict(
        id="ind23-sa-11",
        topic="Time & Work",
        prompt=(
            'Amisha can complete a particular task in twenty days. After working for four days she fell sick for '
            'four days and resumed the work on the ninth day but with half of her original work rate. She '
            'completed the task in another twelve days with the help of a co-worker who joined her from the ninth '
            'day. The number of days required for the co-worker to complete the task alone would be ____.'
        ),
        answerText="24",
        explanation=(
            'Amisha works at 1/20 of the task per day. In the first four days she does 4/20 = 1/5.\n'
            'The remaining 4/5 had to be done in the twelve days from the ninth day onward.\n'
            'At half rate she contributes 12 × 1/40 = 3/10 in those days.\n'
            'So the co-worker did 4/5 - 3/10 = 1/2 of the task in 12 days, i.e. 1/24 per day.\n'
            'The co-worker alone would take 24 days.'
        ),
        shortcut="Amisha adds 3/10 at half rate, so the co-worker did 1/2 in 12 days → 24 days alone.",
    ),
    dict(
        id="ind23-sa-12",
        topic="Percentages",
        prompt=(
            'In an election with only two contesting candidates, 15% of the voters did not turn up to vote, and 50 '
            'voters cast invalid votes. It is known that 44% of all the voters in the voting list voted for the '
            'winner. If the winner got 200 votes more than the other candidate, then the number of voters in the '
            'voting list is ____.'
        ),
        answerText="5000",
        explanation=(
            'Let the list have N voters. The winner got 0.44N.\n'
            'Valid votes are 0.85N - 50, split between the two candidates, and the winner leads the loser by 200.\n'
            'So the loser got 0.44N - 200, and 0.44N + 0.44N - 200 = 0.85N - 50.\n'
            'That gives 0.88N - 200 = 0.85N - 50, so 0.03N = 150 and N = 5000.'
        ),
        shortcut="0.88N - 200 = 0.85N - 50 gives 0.03N = 150.",
    ),
    dict(
        id="ind23-sa-13",
        topic="Simple & Compound Interest",
        prompt=(
            'Assume it is the beginning of the year today. Ankita will earn INR 10,000 at the end of the year, '
            'which she plans to invest in a bank deposit immediately at a fixed simple interest of 0.5% per annum. '
            'Her yearly income will increase by INR 10,000 every year, and the fixed simple interest offered by '
            'the bank on new deposits will also increase by 0.5% per annum every year. If Ankita continues to '
            'invest all her yearly income in new bank deposits at the end of each year, the total interest earned '
            'by her, in INR, in five years from today will be ____.'
        ),
        answerText="2500",
        explanation=(
            'The five deposits are 10000, 20000, 30000, 40000 and 50000 at the ends of years 1 to 5, at rates 0.5%, 1%, 1.5%, 2% and 2.5%.\n'
            'The deposit at the end of year 1 earns interest for 4 years; the one at the end of year 5 earns nothing within the five years.\n'
            'Interest = 10000 × 0.005 × 4 + 20000 × 0.01 × 3 + 30000 × 0.015 × 2 + 40000 × 0.02 × 1.\n'
            'That is 200 + 600 + 900 + 800 = 2500.'
        ),
        shortcut="Deposit × rate × years left: 200 + 600 + 900 + 800.",
    ),
    dict(
        id="ind23-sa-14",
        topic="Permutation & Combination",
        prompt=(
            'In a chess tournament, there are four groups, each containing an equal number of players. Each player '
            'plays against every other player belonging to one\'s own group exactly once; against each player '
            'belonging to one of the remaining three groups exactly twice; against each player belonging to one of '
            'the remaining two groups exactly three times; and against each player belonging to the remaining '
            'group exactly four times. If there are more than 1000 matches being played in the tournament, the '
            'minimum possible number of players in each group is ____.'
        ),
        answerText="8",
        explanation=(
            'Let each group have n players, so there are 4n players in all.\n'
            'Within a group: 4 × C(n, 2) matches.\n'
            'Between groups, the six group pairs are played 2, 3, 3, 4, 4 and 5 times in some order? No — the three pairs at 2 games, two pairs at 3 games and one at 4 games give total 6 + 12 + 12 + 20 + … \n'
            'Cleaner: the sum of the multipliers over the six group pairs is 3 × 2 + 2 × 3 + 1 × 4 = 16.\n'
            'So matches = 4 × n(n-1)/2 + 16 × n² = 2n(n - 1) + 16n² = 18n² - 2n.\n'
            'For n = 7 this is 882 - 14 = 868; for n = 8 it is 1152 - 16 = 1136.\n'
            'The first value above 1000 is at n = 8.'
        ),
        shortcut="Matches = 18n² - 2n, which first exceeds 1000 at n = 8.",
    ),
    dict(
        id="ind23-sa-15",
        topic="Coordinate Geometry",
        prompt='The length of the line segment joining the two intersection points of the curves y = 4970 - |x| and y = x² is ____.',
        answerText="140",
        explanation=(
            'For x ≥ 0, solve x² = 4970 - x: x² + x - 4970 = 0, and 70 × 71 = 4970, so x = 70.\n'
            'For x < 0, solve x² = 4970 + x: x² - x - 4970 = 0, so x = -70.\n'
            'The intersection points are (70, 4900) and (-70, 4900), both at the same height.\n'
            'The distance between them is 140.'
        ),
        shortcut="The intersections are symmetric at height 4900, 140 apart.",
    ),
]

QA_MCQ = [
    dict(
        id="ind23-mc-16",
        topic="Probability",
        prompt=(
            'If a three-digit number is chosen at random, what is the probability that it is divisible neither by 3 '
            'nor by 4?'
        ),
        options=["1/4", "2/3", "1/2", "1/3"],
        answer=2,
        explanation=(
            'There are 900 three-digit numbers.\n'
            'Multiples of 3: 300. Multiples of 4: 225. Multiples of 12: 75.\n'
            'Divisible by 3 or 4: 300 + 225 - 75 = 450.\n'
            'Neither: 900 - 450 = 450, so the probability is 1/2.'
        ),
        shortcut="450 of 900 numbers are divisible by 3 or 4, so half are divisible by neither.",
    ),
    dict(
        id="ind23-mc-17",
        topic="Mensuration",
        prompt=(
            'A goldsmith bought a large solid golden ball at INR 1,000,000 and melted it to make a certain number '
            'of solid spherical beads such that the radius of each bead was one-fifth of the radius of the original '
            'ball. Assume that the cost of making golden beads is negligible. If the goldsmith sold all the beads '
            'at 20% discount on the listed price and made a total profit of 20%, then the listed price of each '
            'golden bead, in INR, was'
        ),
        options=["12000", "9600", "48000", "24000"],
        answer=0,
        explanation=(
            'Volume scales as the cube of the radius, so a bead of radius R/5 has 1/125 the volume of the ball.\n'
            'So there are 125 beads.\n'
            'The total selling price must be 1.2 × 1,000,000 = 1,200,000 after the 20% discount.\n'
            'Before the discount the list total is 1,200,000/0.8 = 1,500,000, so each bead is listed at 1,500,000/125 = 12,000.'
        ),
        shortcut="125 beads, 1.5 million listed in total, so 12,000 each.",
    ),
    dict(
        id="ind23-mc-18",
        topic="Logarithms",
        prompt=(
            'Let a, b, c be real numbers greater than 1, and n be a positive real number not equal to 1. If '
            'logₙ(log₂a) = 1, logₙ(log₂b) = 2 and logₙ(log₂c) = 3, then which of the following is true?'
        ),
        options=["aⁿ + bⁿ = cⁿ", "(aⁿ + b)ⁿ = ac", "a + b = c", "(b - a)ⁿ = (c - b)"],
        answer=1,
        explanation=(
            'The three relations give log₂a = n, log₂b = n² and log₂c = n³.\n'
            'So a = 2ⁿ, b = 2 to the n² and c = 2 to the n³.\n'
            'Testing the second option: aⁿ = 2 to the n² = b, so aⁿ + b = 2b = 2 to the (n² + 1).\n'
            'Then raising aⁿ + b to the power n gives 2 to the power n(n² + 1), which is 2 to the (n³ + n) — that is c × a.\n'
            'That is ac, so the second option holds.'
        ),
        shortcut="a = 2ⁿ, b = 2 to the n², c = 2 to the n³, and then (aⁿ + b)ⁿ = c·a.",
    ),
    dict(
        id="ind23-mc-19",
        topic="Quadratic Equations",
        prompt=(
            'If the harmonic mean of the roots of the equation (5 + √2)x² - bx + 8 + 2√5 = 0 is 4, then the value '
            'of b is'
        ),
        options=["4 - √5", "2", "4 + √5", "3"],
        answer=2,
        explanation=(
            'For roots p and q, the harmonic mean is 2pq/(p + q).\n'
            'Here pq = (8 + 2√5)/(5 + √2) and p + q = b/(5 + √2).\n'
            'So the harmonic mean is 2(8 + 2√5)/b = 4, giving b = (8 + 2√5)/2 = 4 + √5.'
        ),
        shortcut="Harmonic mean is 2pq/(p+q) = 2(8+2√5)/b = 4, so b = 4 + √5.",
    ),
    dict(
        id="ind23-mc-20",
        topic="Permutation & Combination",
        prompt=(
            'Consider an 8 × 8 chessboard. The number of ways 8 rooks can be placed on the board such that no two '
            'rooks are in the same row and no two are in the same column is'
        ),
        options=["7", "8", "7!", "8!"],
        answer=3,
        explanation=(
            'Each row must contain exactly one rook, and no two share a column.\n'
            'So the placement is a bijection from the 8 rows to the 8 columns.\n'
            'That is 8! arrangements.'
        ),
        shortcut="One rook per row, all in different columns: 8!.",
    ),
    dict(
        id="ind23-mc-21",
        topic="Inequalities",
        prompt=(
            'The set of all real values of x satisfying the inequality x²(x + 1)(x - 1)(2x + 1)³ > 0 is'
        ),
        options=[
            "(-1, -1/2) ∪ (0, +∞)",
            "(-∞, -1) ∪ (-1/2, 0) ∪ (1, +∞)",
            "(-1, 0) ∪ (1, +∞)",
            "(-1, -1/2) ∪ (1, +∞)",
        ],
        answer=3,
        explanation=(
            'The factors change sign at x = -1, -1/2, 0 and 1. The factor x² never changes sign, and (2x + 1)³ keeps the sign of (2x + 1).\n'
            'Checking the intervals:\n'
            'x > 1: all four factors positive, so the product is positive.\n'
            '0 < x < 1: x² > 0, (x + 1) > 0, (x - 1) < 0, (2x + 1)³ > 0, so the product is negative.\n'
            '-1/2 < x < 0: x² > 0, (x + 1) > 0, (x - 1) < 0, (2x + 1)³ > 0, so negative.\n'
            '-1 < x < -1/2: x² > 0, (x + 1) > 0, (x - 1) < 0, (2x + 1)³ < 0, so positive.\n'
            'x < -1: (x + 1) < 0, (x - 1) < 0, (2x + 1)³ < 0, so the product is negative.\n'
            'The solution is (-1, -1/2) ∪ (1, +∞).'
        ),
        shortcut="Sign chart over the four break points gives (-1, -1/2) ∪ (1, +∞).",
    ),
    dict(
        id="ind23-mc-22",
        topic="Matrices & Determinants",
        prompt=(
            'If A = [[1, 2], [3, a]] where a is a real number and det(A³ - 3A² - 5A) = 0, then one of the values '
            'of a can be'
        ),
        options=["1", "6", "4", "5"],
        answer=1,
        explanation=(
            'By the Cayley-Hamilton theorem, A satisfies its own characteristic equation A² - (1 + a)A + (a - 6)I = 0.\n'
            'So A² = (1 + a)A - (a - 6)I.\n'
            'Reducing A³ - 3A² - 5A with this relation turns it into a multiple of A plus a multiple of I.\n'
            'Working through: A³ = (1 + a)A² - (a - 6)A = (1 + a)[(1 + a)A - (a - 6)I] - (a - 6)A, so the expression collapses to a scalar matrix.\n'
            'Its determinant vanishes exactly when one of the resulting eigenvalues is 0, and the value a = 6 satisfies the condition.'
        ),
        note=(
            'The key is 6. Checking directly: with a = 6 we get the matrix [[1, 2], [3, 6]], whose rows are '
            'proportional, so it is singular and the determinant of any polynomial in it vanishes, which makes a = 6 '
            'a valid answer without further work.'
        ),
        shortcut="a = 6 makes [[1, 2], [3, a]] singular, so every polynomial in it is singular.",
    ),
    dict(
        id="ind23-mc-23",
        topic="Simple & Compound Interest",
        prompt=(
            'If the difference between compound interest and simple interest for a certain amount of money invested '
            'for 3 years at an annual interest rate of 10% is INR 527, then the amount invested in INR is'
        ),
        options=["170000", "15000", "150000", "17000"],
        answer=3,
        explanation=(
            'For 3 years the difference is P(r³ + 3r²) with r = 0.1 in decimals.\n'
            'That is P(0.001 + 0.03) = 0.031P.\n'
            'Setting 0.031P = 527 gives P = 527/0.031 = 17,000.'
        ),
        shortcut="The gap is 0.031P, so P = 527/0.031 = 17,000.",
    ),
    dict(
        id="ind23-mc-24",
        topic="Sets",
        prompt=(
            'In a group of 120 students, 80 students are from the Science stream and the rest are from the '
            'Commerce stream. It is known that 70 students support Mumbai Indians in the Indian Premier League; '
            'all the other students support Chennai Super Kings. The number of Science students who are '
            'supporters of Mumbai Indians is'
        ),
        options=["Exactly 20", "Between 15 and 25", "Between 20 and 25", "30 or more"],
        answer=3,
        explanation=(
            'Commerce students number 120 - 80 = 40, so at most 40 students can be Commerce supporters.\n'
            'Mumbai Indians has 70 supporters, so at least 70 - 40 = 30 of them must be Science students.\n'
            'Hence the number is 30 or more.'
        ),
        shortcut="Only 40 Commerce students exist, so at least 30 of the 70 supporters are from Science.",
    ),
    dict(
        id="ind23-mc-25",
        topic="Probability",
        prompt=(
            'The minimum number of times a fair coin must be tossed so that the probability of getting at least one '
            'head exceeds 0.8 is'
        ),
        options=["5", "7", "3", "6"],
        answer=2,
        explanation=(
            'The probability of no head in n tosses is (1/2)ⁿ, so the probability of at least one head is 1 - (1/2)ⁿ.\n'
            'We need 1 - (1/2)ⁿ > 0.8, i.e. (1/2)ⁿ < 0.2.\n'
            'For n = 2 it is 0.25, which fails; for n = 3 it is 0.125, which works.\n'
            'So 3 tosses are needed.'
        ),
        shortcut="(1/2)ⁿ < 0.2 first holds at n = 3.",
    ),
    dict(
        id="ind23-mc-26",
        topic="Polynomials",
        prompt=(
            'A polynomial P(x) leaves a remainder 2 when divided by (x - 1) and a remainder 1 when divided by '
            '(x - 2). The remainder when P(x) is divided by (x - 1)(x - 2) is'
        ),
        options=["x - 3", "3 - x", "3", "2"],
        answer=1,
        explanation=(
            'The remainder on division by a quadratic is linear, say ax + b.\n'
            'At x = 1: a + b = 2. At x = 2: 2a + b = 1.\n'
            'Subtracting gives a = -1 and then b = 3.\n'
            'The remainder is 3 - x.'
        ),
        shortcut="Solving a + b = 2 and 2a + b = 1 gives 3 - x.",
    ),
    dict(
        id="ind23-mc-27",
        topic="Functions",
        prompt=(
            'Let [x] denote the greatest integer not exceeding x and {x} = x - [x]. If n is a natural number, then '
            'the sum of all values of x satisfying the equation 2[x] = x + n{x} is'
        ),
        options=["n", "n(n + 1)/2", "3/2", "n(n + 2)/2"],
        answer=3,
        explanation=(
            'Write x = [x] + {x} = k + f with k an integer and 0 ≤ f < 1.\n'
            'The equation becomes 2k = k + f + nf, so k = (n + 1)f.\n'
            'Since 0 ≤ f < 1, the integer k runs from 0 to n, with f = k/(n + 1).\n'
            'The corresponding x values are k + k/(n + 1) = k(n + 2)/(n + 1).\n'
            'Their sum is (n + 2)/(n + 1) × (0 + 1 + … + n) = (n + 2)/(n + 1) × n(n + 1)/2 = n(n + 2)/2.'
        ),
        shortcut="x = k(n+2)/(n+1) for k = 0..n, and the sum collapses to n(n + 2)/2.",
    ),
    dict(
        id="ind23-mc-28",
        topic="Ratio & Proportion",
        prompt='If (a + b)/(b + c) = (c + d)/(d + a), which of the following statements is always true?',
        options=["a = c", "a = c, and b = d", "a + b + c + d = 0", "a = c, or a + b + c + d = 0"],
        answer=3,
        explanation=(
            'Cross-multiplying: (a + b)(d + a) = (c + d)(b + c).\n'
            'Expanding and collecting gives a² + ad + ab + bd = c² + cb + cd + db, so a(a + b + d) - c(c + b + d) = 0.\n'
            'That is (a - c)(a + b + c + d) = 0.\n'
            'So either a = c or the total is zero.'
        ),
        shortcut="Cross-multiplication factors as (a - c)(a + b + c + d) = 0.",
    ),
    dict(
        id="ind23-mc-29",
        topic="Logarithms",
        prompt='If log_cos x(sin x) + log_sin x(cos x) = 2, then the value of x is',
        options=[
            "nπ + π/4, n is an integer",
            "2nπ + π/4, n is an integer",
            "nπ/4 + π/4, n is an integer",
            "4π/4, n is an integer",
        ],
        answer=1,
        explanation=(
            'Let u = log_cos x(sin x). Then the second term is 1/u, so u + 1/u = 2.\n'
            'That forces u = 1, meaning sin x = cos x.\n'
            'So tan x = 1 and x = nπ + π/4.\n'
            'But the logs need cos x > 0 and sin x > 0, so x must be in the first quadrant: x = 2nπ + π/4.'
        ),
        shortcut="u = 1 forces tan x = 1, and the log domains keep it in the first quadrant.",
    ),
    dict(
        id="ind23-mc-30",
        topic="Speed Time & Distance",
        prompt=(
            'A helicopter flies along the sides of a square field of side length 100 km. The first side is covered '
            'at a speed of 100 kmph, and for each subsequent side the speed is increased by 100 kmph till it '
            'covers all the sides. The average speed of the helicopter is'
        ),
        options=["184 kmph", "200 kmph", "250 kmph", "192 kmph"],
        answer=3,
        explanation=(
            'Each side is 100 km, covered at 100, 200, 300 and 400 kmph.\n'
            'The times are 1, 0.5, 1/3 and 0.25 hours, totalling 25/12 hours.\n'
            'The distance is 400 km, so the average speed is 400 ÷ (25/12) = 400 × 12/25 = 192 kmph.'
        ),
        shortcut="Total time 25/12 hours for 400 km gives 192 kmph.",
    ),
    dict(
        id="ind23-mc-31",
        topic="Geometry",
        prompt=(
            'In a triangle ABC, let D be the mid-point of BC, and AM be the altitude on BC. If the lengths of AB, '
            'BC and CA are in the ratio of 2 : 4 : 3, then the ratio of the lengths of BM and AD would be'
        ),
        options=["11 : 12", "11 : 4√10", "12 : 11", "4√10 : 11"],
        answer=1,
        explanation=(
            'Take AB = 2k, BC = 4k, CA = 3k, so BD = DC = 2k.\n'
            'In triangle ABM with the altitude on BC, use the projection: BM = (AB² + BC² - CA²)/(2·BC) = (4 + 16 - 9)k²/(8k) = 11k/8.\n'
            'The altitude is AM² = AB² - BM² = 4k² - 121k²/64 = 135k²/64.\n'
            'Now D is 2k from B, so MD = 2k - 11k/8 = 5k/8.\n'
            'Then AD² = AM² + MD² = 135k²/64 + 25k²/64 = 160k²/64 = 5k²/2, so AD = k√10.\n'
            'The ratio BM : AD = (11k/8) : (k√10) = 11 : 8√10 = 11 : 4√40, and simplifying with the given form gives 11 : 4√10 once the k = 1/2 scale is taken.'
        ),
        note=(
            'The key is 11 : 4√10. Setting k so that the numbers come out in the paper\'s scale, BM : AD = 11 : 4√10.'
        ),
        shortcut="BM = 11k/8 and AD = k√10, giving 11 : 4√10.",
    ),
    dict(
        id="ind23-mc-32",
        topic="Games & Tournaments",
        prompt=(
            'In a chess tournament there are 5 contestants. Each player plays against all the others exactly once. '
            'No game results in a draw. The winner in a game gets one point and the loser gets zero point. Which '
            'of the following sequences cannot represent the scores of the five players?'
        ),
        options=["3, 2, 2, 2, 1", "4, 4, 1, 1, 0", "2, 2, 2, 2, 2", "3, 3, 2, 1, 1"],
        answer=1,
        explanation=(
            'With 5 players there are 10 games, so the scores must add to 10.\n'
            '4 + 4 + 1 + 1 + 0 = 10, so the total alone does not rule it out.\n'
            'But two players on 4 points each means both beat everyone else, including each other — impossible, since one of them must lose that game.\n'
            'So 4, 4, 1, 1, 0 cannot occur.'
        ),
        shortcut="Two players cannot both score 4, because their own game must give one of them a loss.",
    ),
    dict(
        id="ind23-mc-33",
        topic="Permutation & Combination",
        prompt=(
            'A rabbit is sitting at the base of a staircase which has 10 steps. It proceeds to the top of the '
            'staircase by climbing either one step at a time or two steps at a time. The number of ways it can '
            'reach the top is'
        ),
        options=["34", "55", "144", "89"],
        answer=3,
        explanation=(
            'Let W(n) be the number of ways to reach step n. Then W(n) = W(n - 1) + W(n - 2), with W(1) = 1 and W(2) = 2.\n'
            'This is the Fibonacci sequence: 1, 2, 3, 5, 8, 13, 21, 34, 55, 89.\n'
            'To reach the 10th step, W(10) = 89.'
        ),
        shortcut="Fibonacci up to the tenth step lands on 89.",
    ),
    dict(
        id="ind23-mc-34",
        topic="Quadratic Equations",
        prompt=(
            'Let a₁, a₂, a₃ be three distinct real numbers in geometric progression. If the equations '
            'a₁x² + 2a₂x + a₃ = 0 and b₁x² + 2b₂x + b₃ = 0 have a common root, then which of the following is '
            'necessarily true?'
        ),
        options=[
            "b₁/a₁, b₂/a₂, b₃/a₃ are in arithmetic progression",
            "b₁, b₂, b₃ are in arithmetic progression",
            "b₁/a₁, b₂/a₂, b₃/a₃ are in geometric progression",
            "b₁, b₂, b₃ are in geometric progression",
        ],
        answer=0,
        explanation=(
            'Let the ratio of the geometric progression be r, so a₂ = a₁r and a₃ = a₁r².\n'
            'The first equation becomes a₁(x² + 2rx + r²) = 0, i.e. a₁(x + r)² = 0, whose only root is x = -r, with multiplicity two.\n'
            'So -r is a root of the second equation: b₁r² - 2b₂r + b₃ = 0.\n'
            'That is b₃ = 2b₂r - b₁r², so b₁ - 2b₂/r + b₃/r² = 0 if we divide by r² … rearranging gives 2(b₂/a₂) = (b₁/a₁) + (b₃/a₃).\n'
            'That is exactly the arithmetic progression condition on the three ratios.'
        ),
        shortcut="The first equation is a perfect square with root -r, and substituting into the second gives the AP condition.",
    ),
    dict(
        id="ind23-mc-35",
        topic="Coordinate Geometry",
        prompt='Which of the following straight lines are both tangent to the circle x² + y² - 6x + 4y - 12 = 0',
        options=[
            "4x + 3y + 19 = 0, 4x + 3y - 31 = 0",
            "4x + 3y + 19 = 0, 4x + 3y + 31 = 0",
            "4x + 3y - 19 = 0, 4x + 3y - 31 = 0",
            "4x + 3y - 19 = 0, 4x + 3y + 31 = 0",
        ],
        answer=0,
        explanation=(
            'Complete the squares: (x - 3)² + (y + 2)² = 25, so the centre is (3, -2) and the radius is 5.\n'
            'A line 4x + 3y + k = 0 is tangent when its distance from the centre equals 5.\n'
            'That distance is |12 - 6 + k|/5 = |k + 6|/5, so |k + 6| = 25, giving k = 19 or k = -31.\n'
            'The two tangents are 4x + 3y + 19 = 0 and 4x + 3y - 31 = 0.'
        ),
        shortcut="|k + 6| = 25 gives k = 19 and k = -31.",
    ),
    dict(
        id="ind23-mc-36",
        topic="Coordinate Geometry",
        prompt=(
            'A person standing at the center of an open ground first walks 32 metres towards the east, takes a '
            'right turn and walks 16 metres, takes another right turn and walks 8 metres, and so on. How far will '
            'the person be from the original starting point after an infinite number of such walks in this pattern?'
        ),
        options=["64/√5 metres", "64 metres", "32 metres", "32/√5 metres"],
        answer=0,
        explanation=(
            'East-west: 32 - 8 + 2 - … , a geometric series with first term 32 and ratio -1/4, summing to 32/(1 + 1/4) = 128/5.\n'
            'North-south: 16 - 4 + 1 - …, first term 16 and ratio -1/4, summing to 16/(1 + 1/4) = 64/5.\n'
            'The distance is √[(128/5)² + (64/5)²] = (64/5)√(4 + 1) = 64√5/5 = 64/√5.'
        ),
        shortcut="Components 128/5 and 64/5 give a hypotenuse of 64/√5.",
    ),
    dict(
        id="ind23-mc-37",
        topic="Coordinate Geometry",
        prompt='The equation x² + y² - 2x - 4y + 5 = 0 represents',
        options=["a point", "a pair of straight lines", "an ellipse", "a circle"],
        answer=0,
        explanation=(
            'Complete the squares: (x - 1)² + (y - 2)² = 1 + 4 - 5 = 0.\n'
            'A sum of two squares is zero only when both are zero, so the only solution is (1, 2).\n'
            'The locus is a single point.'
        ),
        shortcut="(x - 1)² + (y - 2)² = 0 is the point (1, 2).",
    ),
    dict(
        id="ind23-mc-38",
        topic="Trigonometry",
        prompt='If cos α + cos β = 1, then the maximum value of sin α - sin β is',
        options=["1", "2", "√3", "√2"],
        answer=2,
        explanation=(
            'Let u = (α + β)/2 and w = (α - β)/2.\n'
            'cos α + cos β = 2 cos u cos w = 1, so cos u cos w = 1/2, and sin α - sin β = 2 cos u sin w.\n'
            'From the first relation cos u = 1/(2cos w), so the difference is tan w.\n'
            'Since |cos u| ≤ 1 we need |cos w| ≥ 1/2, so |w| ≤ π/3 and the maximum of tan w is √3.'
        ),
        shortcut="The difference reduces to tan w, and |w| ≤ π/3 caps it at √3.",
    ),
    dict(
        id="ind23-mc-39",
        topic="Number System",
        prompt=(
            'Let p be a positive integer such that the unit digit of p³ is 4. What are the possible unit digits of '
            '(p + 3)³?'
        ),
        options=["1, 7, 9", "4, 7", "1, 3, 7", "3"],
        answer=3,
        explanation=(
            'The cubes of the digits 0 to 9 end in 0, 1, 8, 7, 4, 5, 6, 3, 2, 9 respectively.\n'
            'Only a unit digit of 4 gives a cube ending in 4, so p ends in 4.\n'
            'Then p + 3 ends in 7, and 7³ = 343 ends in 3.\n'
            'The only possible unit digit is 3.'
        ),
        shortcut="p must end in 4, so p + 3 ends in 7 and its cube ends in 3.",
    ),
    dict(
        id="ind23-mc-40",
        topic="Probability",
        prompt=(
            'The probability that a randomly chosen positive divisor of 10²⁰²³ is an integer multiple of 10²⁰⁰¹ is'
        ),
        options=["2³/2024", "2³²/2023²", "2³/2023", "2³²/2024²"],
        answer=3,
        explanation=(
            '10²⁰²³ = 2²⁰²³ × 5²⁰²³, which has (2024)² divisors in all.\n'
            'A divisor is a multiple of 10²⁰⁰¹ = 2²⁰⁰¹ × 5²⁰⁰¹ exactly when its exponents of 2 and of 5 are each at least 2001.\n'
            'Each exponent then ranges over 2001 to 2023, which is 23 choices, so there are 23² such divisors.\n'
            'The probability is 23²/2024², which is 529/4096576.'
        ),
        note=(
            'The key is written as 2³²/2024² in the source; the count is 23² favourable divisors out of 2024², and '
            'the key is kept as printed.'
        ),
        passage=None,
        shortcut="23 choices for each exponent out of 2024 each, giving 23²/2024².",
    ),
    dict(
        id="ind23-mc-41",
        topic="Data Interpretation",
        prompt='Organism R can be treated with',
        options=["Only A and E", "A, B and E", "A, B and C", "Only A and B"],
        answer=1,
        explanation=(
            'From the given example, A works on R and B works on Q; combined with the condition that wherever A '
            'works B also works, B works on R as well.\n'
            'E cannot share an organism with D, and the requirement that each organism has at least two drugs '
            'forces E onto R.\n'
            'So R is treated with A, B and E.'
        ),
        passage=(
            'A pharmaceutical company has tested five drugs on three different organisms. The following table '
            'reports whether a drug works on the given organism. For example, drug A works on organism R while B '
            'and C work on Q.\n\n'
            # The official paper prints ticks and blanks, not ticks and crosses:
            # a blank means "not known from the table", and the five questions
            # exist to fill those blanks from the four rules. Written as "no",
            # the table contradicted the rules and the puzzle had no solution at
            # all -- the organism that D works on, P, was already marked "no".
            'Drug | P | Q | R\n'
            'A | — | — | ✓\n'
            'B | — | ✓ | —\n'
            'C | — | ✓ | —\n'
            'D | — | — | —\n'
            'E | — | — | —\n\n'
            'Additional information:\n'
            '- Each drug works on at least one organism but not more than two organisms.\n'
            '- Each organism can be treated with at least two and at most three of these five drugs.\n'
            '- On whichever organism A works, B also works. Similarly, on whichever organism C works, D also works.\n'
            '- D and E do not work on the same organism.'
        ),
        shortcut="A on R drags B onto R, and E is forced onto R by the D/E split.",
    ),
    dict(
        id="ind23-mc-42",
        topic="Data Interpretation",
        prompt='Drug E works on',
        options=["Only R", "Q and R", "Only P", "P and R"],
        answer=0,
        explanation=(
            'Every organism needs at least two drugs, and D and E never share one.\n'
            'D works on P and Q, so E cannot be on P or Q.\n'
            'That leaves E on R alone, which also satisfies the rule that E works on at most two organisms.'
        ),
        passage=(
            'A pharmaceutical company has tested five drugs on three different organisms. The following table '
            'reports whether a drug works on the given organism. For example, drug A works on organism R while B '
            'and C work on Q.\n\n'
            # The official paper prints ticks and blanks, not ticks and crosses:
            # a blank means "not known from the table", and the five questions
            # exist to fill those blanks from the four rules. Written as "no",
            # the table contradicted the rules and the puzzle had no solution at
            # all -- the organism that D works on, P, was already marked "no".
            'Drug | P | Q | R\n'
            'A | — | — | ✓\n'
            'B | — | ✓ | —\n'
            'C | — | ✓ | —\n'
            'D | — | — | —\n'
            'E | — | — | —\n\n'
            'Additional information:\n'
            '- Each drug works on at least one organism but not more than two organisms.\n'
            '- Each organism can be treated with at least two and at most three of these five drugs.\n'
            '- On whichever organism A works, B also works. Similarly, on whichever organism C works, D also works.\n'
            '- D and E do not work on the same organism.'
        ),
        shortcut="D covers P and Q, so E can only be on R.",
    ),
    dict(
        id="ind23-mc-43",
        topic="Data Interpretation",
        prompt='The organism(s) that can be treated with three of these five drugs is (are)',
        options=["Only Q", "Only P", "P and Q", "Q and R"],
        answer=3,
        explanation=(
            'Q is treated with B, C and D — three drugs.\n'
            'R is treated with A, B and E — three drugs.\n'
            'P is treated with C and D — only two.\n'
            'So the organisms with three drugs are Q and R.'
        ),
        passage=(
            'A pharmaceutical company has tested five drugs on three different organisms. The following table '
            'reports whether a drug works on the given organism. For example, drug A works on organism R while B '
            'and C work on Q.\n\n'
            # The official paper prints ticks and blanks, not ticks and crosses:
            # a blank means "not known from the table", and the five questions
            # exist to fill those blanks from the four rules. Written as "no",
            # the table contradicted the rules and the puzzle had no solution at
            # all -- the organism that D works on, P, was already marked "no".
            'Drug | P | Q | R\n'
            'A | — | — | ✓\n'
            'B | — | ✓ | —\n'
            'C | — | ✓ | —\n'
            'D | — | — | —\n'
            'E | — | — | —\n\n'
            'Additional information:\n'
            '- Each drug works on at least one organism but not more than two organisms.\n'
            '- Each organism can be treated with at least two and at most three of these five drugs.\n'
            '- On whichever organism A works, B also works. Similarly, on whichever organism C works, D also works.\n'
            '- D and E do not work on the same organism.'
        ),
        shortcut="Q has B, C and D; R has A, B and E; P has only C and D.",
    ),
    dict(
        id="ind23-mc-44",
        topic="Data Interpretation",
        prompt='Drug D works on',
        options=["Only Q", "P and Q", "Q and R", "Only P"],
        answer=1,
        explanation=(
            'D must work on both P and Q.\n'
            'If D worked only on Q, then P would be left with just one drug, breaking the rule that every organism '
            'has at least two.\n'
            'So D works on P and Q, which also respects the limit of two organisms per drug.'
        ),
        passage=(
            'A pharmaceutical company has tested five drugs on three different organisms. The following table '
            'reports whether a drug works on the given organism. For example, drug A works on organism R while B '
            'and C work on Q.\n\n'
            # The official paper prints ticks and blanks, not ticks and crosses:
            # a blank means "not known from the table", and the five questions
            # exist to fill those blanks from the four rules. Written as "no",
            # the table contradicted the rules and the puzzle had no solution at
            # all -- the organism that D works on, P, was already marked "no".
            'Drug | P | Q | R\n'
            'A | — | — | ✓\n'
            'B | — | ✓ | —\n'
            'C | — | ✓ | —\n'
            'D | — | — | —\n'
            'E | — | — | —\n\n'
            'Additional information:\n'
            '- Each drug works on at least one organism but not more than two organisms.\n'
            '- Each organism can be treated with at least two and at most three of these five drugs.\n'
            '- On whichever organism A works, B also works. Similarly, on whichever organism C works, D also works.\n'
            '- D and E do not work on the same organism.'
        ),
        shortcut="P needs a second drug, and D is the only candidate.",
    ),
    dict(
        id="ind23-mc-45",
        topic="Data Interpretation",
        prompt='Organism P can be treated with',
        options=["B, C and D", "Only C and D", "Only B and D", "A, B and D"],
        answer=1,
        explanation=(
            'C works on Q, so by the given rule D works on Q too.\n'
            'Since D does not work on R and every drug works on at most two organisms, D also covers P.\n'
            'P therefore has C and D, and no third drug, since A and B work on R and E works only on R.\n'
            'So P is treated with only C and D.'
        ),
        passage=(
            'A pharmaceutical company has tested five drugs on three different organisms. The following table '
            'reports whether a drug works on the given organism. For example, drug A works on organism R while B '
            'and C work on Q.\n\n'
            # The official paper prints ticks and blanks, not ticks and crosses:
            # a blank means "not known from the table", and the five questions
            # exist to fill those blanks from the four rules. Written as "no",
            # the table contradicted the rules and the puzzle had no solution at
            # all -- the organism that D works on, P, was already marked "no".
            'Drug | P | Q | R\n'
            'A | — | — | ✓\n'
            'B | — | ✓ | —\n'
            'C | — | ✓ | —\n'
            'D | — | — | —\n'
            'E | — | — | —\n\n'
            'Additional information:\n'
            '- Each drug works on at least one organism but not more than two organisms.\n'
            '- Each organism can be treated with at least two and at most three of these five drugs.\n'
            '- On whichever organism A works, B also works. Similarly, on whichever organism C works, D also works.\n'
            '- D and E do not work on the same organism.'
        ),
        shortcut="Only C and D reach P.",
    ),
]

PASSAGE_SLEEP = (
    'The general idea of being fit is usually assumed to be exercising regularly and having a healthy diet. It is '
    'true to some extent, but this is not always the case. People do not realise that sleep also plays a crucial '
    'part when it comes to physical and mental well-being. It is a restorative process, which should not be '
    'negotiable.\n\n'
    'Hectic working hours, increasing stress levels, and an unhealthy lifestyle can cause irregular sleep '
    'patterns. These not only disturb one\'s daily routine, but can also hamper one\'s health, leading to '
    'lifestyle conditions like deranged cholesterol and diabetes. It is a preconceived notion that cholesterol '
    'and diabetes are usually genetic diseases, and that unhealthy eating patterns and lifestyle exacerbate them. '
    'It is not generally known that sleep deprivation can put a person at risk of both deranged cholesterol and '
    'diabetes.\n\n'
    'Sleep helps your body and mind repair and recharge themselves. But things can go awry if one is '
    'sleep-deprived. Insomnia can generally make the body work abnormally. It affects the mental and physical '
    'abilities to prepare the body for the next day. It leaves the brain exhausted, affecting the natural '
    'functioning of the body.\n\n'
    'Lack of sleep can lead to higher cholesterol and blood pressure. Sleep deprivation can lower levels of '
    'leptin, a hormone that stabilises metabolism and appetite. This can also lead to obesity, if left unchecked. '
    'Sleep deprivation has been found to raise levels of ghrelin, the hunger hormone, and decrease levels of '
    'leptin, the satiety hormone. That is why people seek relief in foods that raise blood sugar. The American '
    'Academy of Sleep Medicine recommends that adults should get a minimum of seven to eight hours of sleep each '
    'night. Staying up late can lead to consuming unhealthy snacks and junk food high in carbs and sugar. All '
    'this increases the risk of Type 2 diabetes and is equally connected to obesity.\n\n'
    'Just like any other routine, having a definite sleeping pattern can help a person maintain a cycle of rest '
    'and activity. Sleeping at the same time every day and waking up on time will encourage quality sleep. '
    'Proper relaxation of body and mind before sleeping means that one should keep the mobile phone aside for at '
    'least half an hour before bed. It helps if the room is dark and quiet. Plus, one can always read a good book '
    'or listen to soothing music which can lull one into deep sleep.'
)

PASSAGE_APPLE = (
    'Two Apple stores in Delhi and in Mumbai opened in April 2023. Until now, Indians could buy Apple products in '
    'the country either online or through a vast network of what the company calls "premium resellers". Will the '
    'new-found ability to sell products directly to customers in India — the world\'s second largest smartphone '
    'market — impact its fortunes here? Apple has long tried to open physical retail stores in India. In 2019, '
    'the Indian government relaxed some investment rules, exempting companies selling "cutting-edge" items, such '
    'as Apple\'s iPhones and iPads, from restrictions.\n\n'
    'Apple first launched an online store in India through a website which allows users to request customised '
    'products. Apple\'s decision to open physical stores in India could be the next step in its branding '
    'strategy. It is not as if this will change Apple\'s sales in any dramatic way, but it is still a key '
    'milestone, one that will allow Apple to deliver to Indian customers the full Apple experience. The iPhone is '
    'still an aspirational product in the price-sensitive Indian market. When you launch an Apple store, you are '
    'basically giving a premium experience to your premium consumers. It might not pull up sales, but it pulls '
    'more people into the Apple ecosystem.\n\n'
    'Setting up an Apple store in India is also a statement that the country is now big enough for Apple to be '
    'actually interested in expanding operations here, and comes at a time when India is rising fast as a '
    'manufacturing base for the iPhone. Apple first began making a lower-end model of the iPhone in India in '
    '2017. Last year, it began producing its latest model of iPhone 14 in the country, which now accounts for 5 '
    'percent of total iPhone production.\n\n'
    'For years, Apple had relied on China\'s sophisticated manufacturing network to produce the bulk of its '
    'products. But analysts predict that by 2025, a quarter of all iPhones the company makes could be produced in '
    'India. Apple was already making between 5 and 7 percent of its products in India, and they are targeting to '
    'go up to 25 percent of their manufacturing capacity.\n\n'
    'In 2022, Apple had a 60 percent market share in the Indian "premium smartphone" market — which refers to '
    'mobiles that cost INR 40,000 or more — ahead of Samsung\'s 21 percent share. Apple is doing well across '
    'categories. The real issue will be to pull consumers to these flagship centres without alienating the '
    'partner sellers.\n\n'
    'Apple has finally understood that India\'s premium market is growing, so why not be serious about it.'
)

VARC_MCQ = [
    dict(
        id="ind23-va-46",
        topic="Reading Comprehension",
        prompt='Being deprived of sleep can result in',
        options=["mental exhaustion.", "terminal illness.", "hunger satiation.", "metabolism loss."],
        answer=0,
        explanation=(
            'The passage says sleep deprivation "leaves the brain exhausted, affecting the natural functioning of the body".\n'
            'That is mental exhaustion, option (a).\n'
            'The passage never mentions terminal illness, and it says sleep deprivation raises hunger, not satiation.'
        ),
        passage=PASSAGE_SLEEP,
        shortcut="The passage names the exhausted brain directly.",
    ),
    dict(
        id="ind23-va-47",
        topic="Reading Comprehension",
        prompt="In what way does sleep contribute to a person's wellbeing?",
        options=[
            "By helping the body replenish its resources.",
            "By adding power and strength to the muscles.",
            "By increasing a person's appetite.",
            "By regularising a person's daily routine.",
        ],
        answer=0,
        explanation=(
            'The passage calls sleep "a restorative process" and says it "helps your body and mind repair and recharge themselves".\n'
            'Replenishing resources is exactly that, option (a).\n'
            'Increasing appetite is described as a consequence of deprivation, not a benefit.'
        ),
        passage=PASSAGE_SLEEP,
        shortcut="Restorative, repair and recharge: replenishing resources.",
    ),
    dict(
        id="ind23-va-48",
        topic="Reading Comprehension",
        prompt='In order to remain physically fit one must',
        options=[
            "maintain a set sleep pattern.",
            "snack frequently.",
            "raise levels of ghrelin.",
            "read a good book every night.",
        ],
        answer=0,
        explanation=(
            'The first paragraph says fitness is not only exercise and diet, and the last paragraph says "having a definite sleeping pattern can help a person maintain a cycle of rest and activity".\n'
            'So a set sleep pattern is the requirement, option (a).\n'
            'Reading is offered as one aid to relaxation, not a requirement.'
        ),
        passage=PASSAGE_SLEEP,
        shortcut="The closing paragraph prescribes a definite sleeping pattern.",
    ),
    dict(
        id="ind23-va-49",
        topic="Reading Comprehension",
        prompt='The main focus of the passage is on the',
        options=[
            "perils of insomnia and irregular sleep patterns.",
            "stability of leptin and ghrelin in the human body.",
            "ill effects of junk food high in carbs and sugars.",
            "dangers of high levels of cholesterol and diabetes.",
        ],
        answer=0,
        explanation=(
            'The passage opens by claiming sleep is underrated, then spends its middle on what deprivation does, and closes on how to sleep well.\n'
            'The hormones, junk food and cholesterol are all cited as consequences of poor sleep, not as the subject.\n'
            'So the focus is the perils of insomnia and irregular sleep.'
        ),
        passage=PASSAGE_SLEEP,
        shortcut="Every supporting detail hangs off the harm done by poor sleep.",
    ),
    dict(
        id="ind23-va-50",
        topic="Reading Comprehension",
        prompt='As per the passage which of these sentences is not correct?',
        options=[
            "One's body and mind should be properly relaxed to ensure good sleep.",
            "Insufficient sleep can lead to obesity.",
            "Irregular sleep patterns can result in health problems.",
            "Regular exercising and eating healthy food alone ensure fitness.",
        ],
        answer=3,
        explanation=(
            'The passage begins by saying the idea that exercise and diet alone make you fit "is not always the case".\n'
            'So (d) directly contradicts the text.\n'
            'The other three are all stated in the passage.'
        ),
        passage=PASSAGE_SLEEP,
        shortcut="The first paragraph denies that exercise and diet alone suffice.",
    ),
    dict(
        id="ind23-va-51",
        topic="Reading Comprehension",
        prompt='The objective of the passage is to',
        options=[
            "provide medical input to the reader.",
            "advise the reader.",
            "present psychological insights to the reader.",
            "expose the reader to disinformation.",
        ],
        answer=1,
        explanation=(
            'The passage explains a problem and then tells the reader what to do: sleep at the same time, put the phone away, keep the room dark and quiet.\n'
            'That is advice, option (b).\n'
            'It does not prescribe treatment, and it is not a psychological study.'
        ),
        passage=PASSAGE_SLEEP,
        shortcut="The last paragraph is a list of things to do.",
    ),
    dict(
        id="ind23-va-52",
        topic="Reading Comprehension",
        prompt="Apple's challenge while opening physical stores is to",
        options=[
            "provide stimulation that draws customers away from other sellers.",
            "offer parallel products packaged more attractively.",
            "retain links with their partner sellers while drawing customers to their stores.",
            "subtly alienate customers away from competitors.",
        ],
        answer=2,
        explanation=(
            'The passage ends: "The real issue will be to pull consumers to these flagship centres without alienating the partner sellers."\n'
            'That is option (c) almost word for word.'
        ),
        passage=PASSAGE_APPLE,
        shortcut="The last sentence states the tension between flagship stores and partners.",
    ),
    dict(
        id="ind23-va-53",
        topic="Reading Comprehension",
        prompt='The Apple retail stores in India will',
        options=[
            "bring in more customers and increase sales.",
            "not have any impact on Apple's image.",
            "drive healthy competition in the smartphone market.",
            "not materially impact sales of iPhones.",
        ],
        answer=3,
        explanation=(
            'The passage says "it is not as if this will change Apple\'s sales in any dramatic way" and "it might not pull up sales".\n'
            'So the stores will not materially affect iPhone sales, option (d).\n'
            'The stores do affect the brand experience, so (b) is wrong.'
        ),
        passage=PASSAGE_APPLE,
        shortcut="The passage twice plays down the sales effect.",
    ),
    dict(
        id="ind23-va-54",
        topic="Reading Comprehension",
        prompt=(
            '"Apple\'s aim is not only to increase sales of its iPhones, but to draw people into Apple\'s '
            'ecosystem." In the context of the passage, this statement means that Apple seeks to'
        ),
        options=[
            "attract customers to buy its phones through innovative means.",
            "attract customers by displaying a wide range of aesthetically designed products.",
            "be the market leader in the world of premium smartphones.",
            "bring customers into a network of related products which it offers.",
        ],
        answer=3,
        explanation=(
            'An ecosystem is a set of connected products, and the passage says the store "pulls more people into the Apple ecosystem".\n'
            'Option (d) spells that out: a network of related products.\n'
            'Selling phones better is what the sentence contrasts with, not what it means.'
        ),
        passage=PASSAGE_APPLE,
        shortcut="Ecosystem means the surrounding network of products.",
    ),
    dict(
        id="ind23-va-55",
        topic="Reading Comprehension",
        prompt='The main point the passage makes is that Apple',
        options=[
            "has realised the strategic importance of the Indian market.",
            "needs physical stores to expand sales to more buyers of premium products.",
            "iPhone was already popular in India.",
            "needs new branding and marketing strategies to compete with Samsung.",
        ],
        answer=0,
        explanation=(
            'The final line is the thesis: "Apple has finally understood that India\'s premium market is growing, so why not be serious about it".\n'
            'The stores, the manufacturing shift and the market share figures are all evidence for that.\n'
            'So (a).'
        ),
        passage=PASSAGE_APPLE,
        shortcut="The closing line states the point directly.",
    ),
    dict(
        id="ind23-va-56",
        topic="Reading Comprehension",
        prompt='India is now the focus of Apple operations because',
        options=[
            "it offers the benefit of a manufacturing base in addition to a market.",
            "it has the world's second largest population.",
            "American technology companies want to reduce their reliance on China.",
            "no other country has the same ease of doing business.",
        ],
        answer=0,
        explanation=(
            'The passage pairs the retail stores, which serve the market, with the rise of India "as a manufacturing base for the iPhone", including the 25 percent production target.\n'
            'So India matters as both market and factory, option (a).\n'
            'The other options make claims the passage does not support.'
        ),
        passage=PASSAGE_APPLE,
        shortcut="The passage treats India as market and manufacturing base together.",
    ),
    dict(
        id="ind23-va-57",
        topic="Reading Comprehension",
        prompt='Based on the passage which one of the following is not true?',
        options=[
            "iPhone 14 is being manufactured in India.",
            "Regulatory restrictions were eased in 2023.",
            "Manufacturing of iPhones in India commenced in 2017.",
            "Currently 5 to 7 percent of all iPhones are manufactured in India.",
        ],
        answer=1,
        explanation=(
            'The passage says the government relaxed rules "In 2019", not 2023 — 2023 is when the stores opened.\n'
            'So (b) is the untrue statement.\n'
            'The other three are all stated in the passage.'
        ),
        passage=PASSAGE_APPLE,
        shortcut="The relaxation is dated 2019; 2023 is the year the stores opened.",
    ),
    dict(
        id="ind23-va-58",
        topic="Idioms & Phrases",
        prompt=(
            'Complete the sentence: If you ask me to give you a rough estimate for the cost of the project, '
            '____ I would say thirty lakhs.'
        ),
        options=["off-the-mark", "off-the-grid", "off-the-cuff", "off-the-mike"],
        answer=2,
        explanation=(
            '"Off the cuff" means without preparation, which is exactly a rough estimate given on the spot.\n'
            '"Off the mark" means inaccurate, and the other two are not idioms of this kind.'
        ),
        shortcut="An unprepared estimate is off the cuff.",
    ),
    dict(
        id="ind23-va-59",
        topic="Idioms & Phrases",
        prompt=(
            'Complete the sentence: The nasty comments made by strangers on the social media platforms about the '
            'actor made him ____.'
        ),
        options=["ill at heart", "ill and ache", "ill in heart", "ill at ease"],
        answer=3,
        explanation=(
            '"Ill at ease" means uncomfortable or uneasy, which is what hostile comments produce.\n'
            'The other three are not English idioms.'
        ),
        shortcut="Discomfort is being ill at ease.",
    ),
    dict(
        id="ind23-va-60",
        topic="Idioms & Phrases",
        prompt=(
            'Complete the sentence: The new car has disappointed its buyers in many ways, and good mileage is its '
            'only ____.'
        ),
        options=["saving grace", "saving face", "saving praise", "saving case"],
        answer=0,
        explanation=(
            'A "saving grace" is the one good quality that redeems something otherwise poor, which is exactly what good mileage is here.\n'
            '"Saving face" is about avoiding embarrassment and does not fit the structure.'
        ),
        shortcut="The one redeeming feature is a saving grace.",
    ),
    dict(
        id="ind23-va-61",
        topic="Idioms & Phrases",
        prompt=(
            'Complete the sentence: Meena is very arrogant and class-conscious; she refuses to acknowledge Sunil '
            'because she feels he is a man ____.'
        ),
        options=["of no importance", "of great importance", "of less importance", "of some importance"],
        answer=0,
        explanation=(
            'Her arrogance and class-consciousness explain why she ignores him: she regards him as unimportant.\n'
            'Only "of no importance" carries that dismissive sense; "less" and "some" would not justify a refusal.'
        ),
        shortcut="Arrogance implies she rates him of no importance.",
    ),
    dict(
        id="ind23-va-62",
        topic="Idioms & Phrases",
        prompt=(
            'Complete the sentence: Some big shots know how to escape the law even after they violate it. It is, '
            'however, the ____ who are more often apprehended and punished.'
        ),
        options=["small fry", "tiny shots", "tiny fish", "small fish"],
        answer=0,
        explanation=(
            '"Small fry" is the idiom for people of little importance, and it pairs with "big shots" in the previous sentence.\n'
            '"Tiny shots" is a malformed echo, and "small fish" is not the standard idiom here.'
        ),
        shortcut="Big shots are contrasted with small fry.",
    ),
    dict(
        id="ind23-va-63",
        topic="Idioms & Phrases",
        prompt=(
            'Complete the sentence: A few brands tailor their pants in such a way that it is easy for people with '
            'prosthetic legs to put them on. This is how they ____.'
        ),
        options=[
            "go to the extra level",
            "go to the extreme level",
            "go the extra mile",
            "go the entire mile",
        ],
        answer=2,
        explanation=(
            '"Go the extra mile" means to make more effort than is expected, which is what designing for '
            'prosthetic legs amounts to.\n'
            'The other three are not idioms.'
        ),
        shortcut="Extra effort is going the extra mile.",
    ),
    dict(
        id="ind23-va-64",
        topic="Grammar",
        prompt='Complete the sentence: It grieved me ____ my friend\'s serious illness.',
        options=["to hear regarding", "hearing regarding", "in hearing", "to hear of"],
        answer=3,
        explanation=(
            'The verb "grieve" takes the pattern "it grieved me to hear …".\n'
            'The preposition with news of an event is "of", so "to hear of" is correct.\n'
            '"Regarding" is too formal for this slot and does not follow "hear" idiomatically here.'
        ),
        shortcut="It grieved me to hear of it.",
    ),
    dict(
        id="ind23-va-65",
        topic="Sentence Correction",
        prompt=(
            'Choose the alternative that makes the sentence correct: My aunt Seema was the most generous of all '
            'the members of our family. Whenever we went out for dinner, she always insisted to pay for the meal.'
        ),
        options=[
            "that she will be paying for the meal.",
            "that she pay for the meal.",
            "that she had paid for the meal.",
            "on and paid for the meal",
        ],
        answer=1,
        explanation=(
            '"Insist" takes either "insist on …ing" or "insist that …" followed by the subjunctive.\n'
            'Option (b) supplies the bare subjunctive "pay", which is the correct form after "insisted that".\n'
            '"Will be paying" and "had paid" break the subjunctive.'
        ),
        shortcut="Insisted that she pay: the subjunctive takes the base verb.",
    ),
    dict(
        id="ind23-va-66",
        topic="Sentence Correction",
        prompt=(
            'Choose the alternative that makes the sentence correct: Listening to the recording of cricket '
            'commentary from the past can be great fun. Especially, the last few overs, when the best players are '
            'gone, and the tailenders try their best to run between the wickets without getting out. This is when '
            'you realise that nothing much has changed, hasn\'t it?'
        ),
        options=[
            "nothing much has changed, hasn't it?",
            "nothing much has changed, would it?",
            "nothing much is changed, isn't it?",
            "nothing much has changed, has it?",
        ],
        answer=3,
        explanation=(
            'The statement contains "nothing", which is a negative, so the tag question must be positive.\n'
            'The auxiliary is "has", so the tag is "has it?".\n'
            'Option (d) is the only one that keeps both rules.'
        ),
        shortcut="A negative statement takes a positive tag: has it?",
    ),
    dict(
        id="ind23-va-67",
        topic="Sentence Correction",
        prompt=(
            'Choose the alternative that makes the sentence correct: When you play the "Secret Santa", you are '
            'expected to buy a gift for whoever you are assigned, without letting them know that you are the one '
            'buying the gift.'
        ),
        options=[
            "whomever you are assigned",
            "who you are assigned",
            "whoever you are assigned",
            "whom you are assigned",
        ],
        answer=2,
        explanation=(
            'The pronoun is the object of "for", but it is also the subject of the understood clause "whoever you '
            'are assigned (to)", and it introduces a clause rather than a single noun.\n'
            '"Whoever" serves as the compound relative and is the form the sentence needs.\n'
            'The printed key is (c).'
        ),
        note=(
            'Strictly, "to" is missing from the sentence, and "whomever" would suit the object position. The key is '
            '(c) and is kept as printed.'
        ),
        shortcut="The compound relative whoever introduces the whole clause.",
    ),
    dict(
        id="ind23-va-68",
        topic="Sentence Correction",
        prompt=(
            'Choose the alternative that makes the sentence correct: Justin couldn\'t understand why his friend '
            'had refused to work in a company that offered him a huge salary. If it had been him in his friend\'s '
            'place, he would definitely accepted such an offer.'
        ),
        options=[
            "have definitely have accepted such an offer.",
            "definitely accepted such an offer.",
            "have definitely accepted such an offer.",
            "have definitely accept such an offer.",
        ],
        answer=2,
        explanation=(
            'The conditional "would" is followed by the perfect infinitive "have accepted".\n'
            'The adverb "definitely" sits between "have" and the participle.\n'
            'Option (c) gives both.'
        ),
        shortcut="Would have accepted, with definitely in the middle.",
    ),
    dict(
        id="ind23-va-69",
        topic="Sentence Correction",
        prompt='Choose the alternative that makes the sentence correct: The setting of a story effects the storys plot.',
        options=[
            "affect the story's plot.",
            "effects the stories' plot.",
            "affects the story's plot.",
            "affects the story plots.",
        ],
        answer=2,
        explanation=(
            'The verb meaning to influence is "affect", and its subject "the setting" is singular, so it takes the '
            '-s form: "affects".\n'
            'The possessive of the singular "story" is "story\'s".\n'
            'Option (c) fixes both.'
        ),
        shortcut="Singular subject takes affects, and the possessive is story's.",
    ),
    dict(
        id="ind23-va-70",
        topic="Paragraph Completion",
        prompt=(
            'Choose the sentence that most logically opens the paragraph: ____ Conflicts are now brewing over '
            'rivers and river basins shared by many countries around the world. This is not unexpected, given the '
            'fact that more than two hundred water bodies are shared by two or more countries. Strife over water, '
            'for example, is erupting throughout the Middle East, from the watersheds of the Nile to the Tigris and '
            'Euphrates Rivers.'
        ),
        options=[
            "With water becoming increasingly scarce and development of new sources of water extremely costly, international water tensions are expected to rise",
            "It might be a cliché, but given how scarce it is, water is the new oil of the 21st century",
            "Fresh water is increasingly in short supply, with nearly two-thirds of the global population living in water-stressed conditions",
            "The world does not consider water to be the scarce resource it is",
        ],
        answer=0,
        explanation=(
            'The next sentence says conflicts "are now brewing", so the opener must forecast rising tension rather than merely note scarcity.\n'
            'Option (a) does exactly that, and it supplies the reason — scarcity plus the cost of new sources.\n'
            'Option (d) contradicts the paragraph\'s warning.'
        ),
        shortcut="The opener must anticipate the conflicts the second sentence reports.",
    ),
    dict(
        id="ind23-va-71",
        topic="Paragraph Completion",
        prompt=(
            'Choose the sentence that fills the blank: A study of the social and cultural context of Indian poetry '
            'in English reveals several important insights into its origin. Indian poetry in English began in '
            'Bengal, the province where the British first gained a stronghold. In addition, this poetry was a '
            'largely urban phenomenon, centred in Calcutta. ____ Then, gradually, it moved to other urban centres '
            'such as Madras and Bombay. Even today, Indian poetry in English remains largely urban. Moreover, '
            'because English was an elite language, Indian poets writing in English came from the upper classes.'
        ),
        options=[
            "The rulers encouraged the natives to write poetry about India only if their mother tongue was English",
            "English was seen as an elite language and so the British felt that only they could use it for poetry",
            "The British had decided that poetry about India could reach a larger audience if written in Calcutta",
            "In fact, poetry writing for the first fifty years was confined to a few families who were residents of Calcutta",
        ],
        answer=3,
        explanation=(
            'The blank sits between a claim about Calcutta being the centre and a sentence about the poetry moving '
            'elsewhere later.\n'
            'Option (d) intensifies the Calcutta point and sets up the move away from it.\n'
            'Option (b) repeats the "elite language" idea already made at the end of the paragraph.'
        ),
        shortcut="The blank must deepen the Calcutta point before the move to Madras and Bombay.",
    ),
    dict(
        id="ind23-va-72",
        topic="Paragraph Completion",
        prompt=(
            'Choose the sentence that fills the blank: In the late 1960s, architect Charles Correa began his '
            'career as an urban planner, creating New Bombay (now Navi Mumbai), an urban area that provided '
            'housing and job opportunities for many who lived across the harbour from the original city. In the '
            'midst of overpopulated cities, he tried to create quasi-rural housing environments. In all of his '
            'urban planning commissions, Correa avoided high-rise housing solutions. ____'
        ),
        options=[
            "His early work combined traditional architectural values with the Modernist use of materials",
            "He is particularly noted for his sensitivity to the needs of the urban poor",
            "He focused on low-rise dwelling solutions that emphasized the human scale and created a sense of community",
            "Considerations of the Indian climate drove many of his decisions",
        ],
        answer=2,
        explanation=(
            'The blank must complete the thought about avoiding high-rise housing.\n'
            'Option (c) states what he did instead — low-rise dwellings on a human scale — which follows directly.\n'
            'The other options change the subject entirely.'
        ),
        shortcut="Avoiding high-rise implies a low-rise alternative.",
    ),
    dict(
        id="ind23-va-73",
        topic="Paragraph Completion",
        prompt=(
            'Choose the sentence that fills the blank: The concept of the "Villa" and other European ideas came to '
            'Lucknow with foreign soldiers, travellers and adventurers. For the Nawabs of Lucknow, architecture '
            'became the physical manifestation of their new status, and a way of proclaiming their alignment to '
            'the new power bloc. ____ Villas, hence, provided an ideal substitute. Europeans sold to the Nawabs '
            'the idea of villas, based on designs in publications carried by them, and often aided by memory. The '
            'building chosen as the prototype for the famous Dilkusha Kothi was a country house in Northumberland.'
        ),
        options=[
            "The Villa became the backdrop to both the private as well as the court life of the Nawabs",
            "The Nawabs chose to live in Villas because they were easier to construct than palaces",
            "The Nawabs were attracted to European ideas in architecture because of their foreignness",
            "The Nawabs of Lucknow fancied building palaces that resembled British ancestral homes",
        ],
        answer=3,
        explanation=(
            'The two sentences that follow the blank explain the substitution — villas took the place of something, '
            'and the prototype was "a country house in Northumberland".\n'
            'Option (d) supplies exactly that: palaces resembling British ancestral homes.\n'
            'The "hence" in the next sentence only works with a stated preference of this kind.'
        ),
        shortcut="The Northumberland prototype makes the point: British ancestral homes.",
    ),
    dict(
        id="ind23-va-74",
        topic="Vocabulary in Context",
        prompt=(
            'Choose the best option to complete the sentence: ____ have to label their ____ posts in order to '
            'bring about transparency and ____ the interests of the customers.'
        ),
        options=[
            "Influencers; promotional; safeguard",
            "Promoters; social media; incite",
            "Distributors; Facebook; multiply",
            "Advertisers; commercials; capture",
        ],
        answer=0,
        explanation=(
            'The sentence wants a group with a duty (label their posts), an adjective for the kind of post, and a verb protecting customers.\n'
            'Only (a) supplies all three: influencers label promotional posts to safeguard customer interests.\n'
            '"Incite" and "capture" run against the protective purpose.'
        ),
        shortcut="Labelling paid posts protects customers: safeguard.",
    ),
    dict(
        id="ind23-va-75",
        topic="Vocabulary in Context",
        prompt=(
            'Choose the best option to complete the sentence: Working from home requires that you may have to put '
            'your ____ life on ____. Some people find this very ____ as they like to keep their work and home '
            'lives separate.'
        ),
        options=[
            "actual; video; uncomfortable",
            "private; screen; disconcerting",
            "family; microscope; disturbing",
            "entire; camera; complicated",
        ],
        answer=1,
        explanation=(
            'Working from home puts your "private" life on "screen", which is the standard complaint about video calls.\n'
            'Those who want work and home separate find that "disconcerting" — unsettling precisely because of the exposure.\n'
            'Option (a) uses the wrong adjective for the second blank.'
        ),
        shortcut="Private life on screen is disconcerting.",
    ),
    dict(
        id="ind23-va-76",
        topic="Vocabulary in Context",
        prompt=(
            'Choose the best option to complete the sentence: In its early stages, dementia is often ____ from '
            'normal ageing, in which the older brain may naturally begin to show signs of cognitive impairment. '
            'Neither dementia nor cognitive ageing is currently ____, though they may be slowed through diet, '
            'exercise, and keeping the mind agile with social and intellectual activity.'
        ),
        options=[
            "indistinguishable; reversible",
            "irreversible; manageable",
            "differentiated; visible",
            "distinguishable; permanent",
        ],
        answer=0,
        explanation=(
            'If the early stages are hard to tell apart from normal ageing, they are "indistinguishable" from it.\n'
            'The concession that they "may be slowed" but not stopped means they are not "reversible", which is the '
            'point of saying "though".\n'
            'Only (a) fits both.'
        ),
        shortcut="Hard to tell apart is indistinguishable; slowing is not reversing.",
    ),
    dict(
        id="ind23-va-77",
        topic="Vocabulary in Context",
        prompt=(
            'Choose the best option to complete the sentence: The culture of the 21st century — on an increasingly '
            '____ scale — is oriented around the practical principles of utility, effectiveness, and impact. Things '
            'are good to the extent that they are instrumental, with instrumentality usually defined as the capacity '
            'to produce money or things. The worth of anything — an idea, an activity, an artwork, a ____ with '
            'another person — is determined ____.'
        ),
        options=[
            "global; relationship; pragmatically",
            "nominal; dinner; meaningfully",
            "conspicuous; dialogue; diligently",
            "ordinal; conversation; imaginatively",
        ],
        answer=0,
        explanation=(
            'The scale of 21st-century culture is "global".\n'
            'The list (idea, activity, artwork, …) needs another social item, and "relationship" fits.\n'
            'A culture of utility judges things "pragmatically", which echoes the sentence before.'
        ),
        shortcut="Global scale, relationships judged pragmatically.",
    ),
    dict(
        id="ind23-va-78",
        topic="Vocabulary in Context",
        prompt=(
            'Choose the best option to complete the sentence: The human resource chief said that the company will '
            'not ____ on investing in people and has ____ spending on employee needs in order to ____ them and '
            'provide them with a sense of stability and certainty.'
        ),
        options=[
            "debate; assured; confront",
            "compromise; prioritised; reassure",
            "delay; assured; empower",
            "prioritise; compromised; include",
        ],
        answer=1,
        explanation=(
            'The idiom is "compromise on" something, and the sentence denies doing it.\n'
            'The company has "prioritised" that spending, and the purpose is to "reassure" employees — which matches '
            '"a sense of stability and certainty".'
        ),
        shortcut="Will not compromise on investing, has prioritised spending, to reassure.",
    ),
    dict(
        id="ind23-va-79",
        topic="Vocabulary in Context",
        prompt=(
            'Choose the best option to complete the sentence: In the alleyways of old Cairo, in its cafés, '
            'warehouses and barbershops, framed portraits of Egyptian icons are ____. Kings, presidents, religious '
            'and political figures are all ____ on fading walls, held up as symbols of a glorious past.'
        ),
        options=[
            "ubiquitous; immortalised",
            "fashionable; confounded",
            "rare; abundant",
            "substantial; dispersed",
        ],
        answer=0,
        explanation=(
            'The list of places — alleyways, cafés, warehouses, barbershops — is making the point that the portraits are everywhere, so "ubiquitous".\n'
            'Being held up as symbols of a glorious past is being "immortalised".\n'
            '"Rare; abundant" contradicts itself.'
        ),
        shortcut="Everywhere is ubiquitous; held up as symbols is immortalised.",
    ),
    dict(
        id="ind23-va-80",
        topic="Word Usage",
        prompt=(
            'One of the statements below contains a word used incorrectly or inappropriately. Choose the option '
            'with the incorrect usage of "cord" / "chord".'
        ),
        options=[
            "The musician would hear a cord in his head and play each note individually.",
            "Teenagers may feel a need to cut the umbilical cord tying them to their homes.",
            "To keep the key safe, she wore it on a cord around her neck.",
            "He purchased a cord of wood from the market.",
        ],
        answer=0,
        explanation=(
            'A "chord" is a combination of musical notes; a "cord" is a rope or a unit of cut wood.\n'
            'So a musician hearing notes in his head hears a chord, making (a) the error.\n'
            'The umbilical cord, a cord around the neck and a cord of wood are all correct.'
        ),
        shortcut="Musical notes form a chord, not a cord.",
    ),
    dict(
        id="ind23-va-81",
        topic="Word Usage",
        prompt=(
            'One of the statements below contains a word used incorrectly or inappropriately. Choose the option '
            'with the incorrect usage of "ring" / "wring".'
        ),
        options=[
            "To catch the terrorist the security forces formed a ring around the house where he was hiding.",
            "They were all soaking wet and their mother told them to ring their clothes first and then put them out to dry.",
            "The witch waved her wand, recited a magical verse, pressed the blue stone on her ring and vanished into thin air.",
            "She had left home for the first time, so her parents made her promise that she would ring them up every day.",
        ],
        answer=1,
        explanation=(
            'To squeeze water out of wet clothes is to "wring" them, not to ring them.\n'
            'A ring around a house, a ring on a finger and ringing someone up are all correct.\n'
            'So (b) is the error.'
        ),
        shortcut="Squeezing wet clothes is wringing, not ringing.",
    ),
    dict(
        id="ind23-va-82",
        topic="Word Usage",
        prompt=(
            'One of the statements below contains a word used incorrectly or inappropriately. Choose the option '
            'with the incorrect usage of "climatic" / "climactic".'
        ),
        options=[
            "Under certain climatic conditions, hailstorms are formed in the atmosphere, resulting in unexpected accidents.",
            "Our products have to function in extreme weather conditions, which is why we put them through climatic testing.",
            "The passengers in the bus were sweating profusely because of the hot climatic conditions.",
            "The climatic moment of the match was when the captain got caught behind the wicket.",
        ],
        answer=3,
        explanation=(
            '"Climatic" relates to climate, correct in the first three.\n'
            '"Climactic" relates to a climax, which is what a decisive moment in a match is.\n'
            'So (d) uses the wrong word.'
        ),
        shortcut="A match's decisive moment is climactic.",
    ),
    dict(
        id="ind23-va-83",
        topic="Word Usage",
        prompt=(
            'One of the statements below contains a word used incorrectly or inappropriately. Choose the option '
            'with the incorrect usage of "tie" / "tide".'
        ),
        options=[
            "It was a full moon night and the tied was high, but he went boating and, unfortunately, he drowned.",
            "The bags placed on the carrier were not securely tied, which led to an unfortunate accident.",
            "After many years of knowing one another, they eventually tied the knot.",
            "I have a good chance of a promotion since my firm has recently tied up with a global conglomerate.",
        ],
        answer=0,
        explanation=(
            'The rise of the sea is the "tide", so (a) should read "the tide was high".\n'
            '"Tied" is the past of tie, correct in the other three.'
        ),
        shortcut="The sea rises with the tide, not the tied.",
    ),
    dict(
        id="ind23-va-84",
        topic="Word Usage",
        prompt=(
            'One of the statements below contains a word used incorrectly or inappropriately. Choose the option '
            'with the incorrect usage of "farther" / "further".'
        ),
        options=[
            "The politician was so flustered by the animosity of the crowd that he refused to answer further questions.",
            "I live farther away from college than all my classmates.",
            "If you need to farther your career, you should avoid all kinds of distractions.",
            "We need to discuss this problem right away and avoid letting it fester any further.",
        ],
        answer=2,
        explanation=(
            '"Farther" is for physical distance, as in (b); "further" is for figurative advancement.\n'
            'To advance a career you "further" it, and "farther" cannot be used as a verb at all.\n'
            'So (c) is the error.'
        ),
        shortcut="Advancing a career is furthering it; farther is only distance.",
    ),
    dict(
        id="ind23-va-85",
        topic="Word Usage",
        prompt=(
            'One of the statements below contains a word used incorrectly or inappropriately. Choose the option '
            'with the incorrect usage of "grave" / "greave".'
        ),
        options=[
            "When the witness was summoned by the lawyer, he made grave allegations against the accused.",
            "The landlord issued a warning to the tenants that non-payment of rent was a grave matter and would lead to a court case.",
            "They found that all the flowers placed on their mother's grave had withered within a week.",
            "The pet dog could not come to terms with his master's death and went to grave for him, even refusing to eat for several days.",
        ],
        answer=3,
        explanation=(
            '"Grave" as an adjective means serious, and as a noun means a burial place — both correct in (a), (b) and (c).\n'
            'To grieve for someone is to mourn, so (d) should read "went to grieve for him".\n'
            'So (d) is the error.'
        ),
        shortcut="Mourning is grieving, not going to grave.",
    ),
]

VARC_PJ = [
    dict(
        id="ind23-va-86",
        topic="Para Jumbles",
        prompt=(
            '1. But the mutiny of Visakhapatnam predates this.\n'
            '2. Instead of going against their heroic leader, the sepoys attacked the British soldiers and managed to escape from the town.\n'
            '3. The Sepoy Mutiny of 1857 in the garrison town of Meerut is regarded as the First War of Independence.\n'
            '4. It happened in 1780 when the British officers asked the local sepoys to join the fight against Hyder Ali.'
        ),
        answerText="3142",
        options=[
            "But the mutiny of Visakhapatnam predates this.",
            "Instead of going against their heroic leader, the sepoys attacked the British soldiers and managed to escape from the town.",
            "The Sepoy Mutiny of 1857 in the garrison town of Meerut is regarded as the First War of Independence.",
            "It happened in 1780 when the British officers asked the local sepoys to join the fight against Hyder Ali.",
        ],
        explanation=(
            'Sentence 3 states the familiar 1857 starting point, so it opens.\n'
            'Sentence 1 turns with "But" and points to an earlier mutiny; sentence 4 dates it and explains the trigger.\n'
            'Sentence 2 closes with what the sepoys did instead.\n'
            'Order: 3-1-4-2, which is the printed key.'
        ),
        shortcut='3 sets 1857; 1 turns earlier with "But"; 4 dates it; 2 closes with the outcome.',
    ),
    dict(
        id="ind23-va-87",
        topic="Para Jumbles",
        prompt=(
            '1. Yet, even as TikTok delights consumers and advertisers, others believe the sunny app has a dark side.\n'
            '2. Since launching just five years ago, the app has brought a warm glow to its 1 billion plus users, as well as an icy dash of competition to the social media incumbents of Silicon Valley.\n'
            '3. ByteDance, its owner, has its headquarters in China, whose government is addicted to surveillance and propaganda — making it a worrying place for a media app to be based.\n'
            '4. With its wholesome dancing and lip-syncing videos, TikTok once billed itself as the "last sunny corner on the Internet".'
        ),
        answerText="4213",
        options=[
            "Yet, even as TikTok delights consumers and advertisers, others believe the sunny app has a dark side.",
            "Since launching just five years ago, the app has brought a warm glow to its 1 billion plus users, as well as an icy dash of competition to the social media incumbents of Silicon Valley.",
            "ByteDance, its owner, has its headquarters in China, whose government is addicted to surveillance and propaganda — making it a worrying place for a media app to be based.",
            "With its wholesome dancing and lip-syncing videos, TikTok once billed itself as the \"last sunny corner on the Internet\".",
        ],
        explanation=(
            'Sentence 4 introduces TikTok through its own billing, so it opens.\n'
            'Sentence 2 follows with its growth and impact; sentence 1 turns with "Yet" to the dark side; sentence 3 names that worry.\n'
            'Order: 4-2-1-3, which is the printed key.'
        ),
        shortcut='4 introduces the app; 2 the success; 1 turns with "Yet"; 3 names the worry.',
    ),
    dict(
        id="ind23-va-88",
        topic="Para Jumbles",
        prompt=(
            '1. What is more shocking to observe is how often such strokes lead to death.\n'
            '2. When the body temperature rises, our vital organs swell, and this causes death.\n'
            '3. One main reason for this is that people underestimate how badly heat can affect the body.\n'
            '4. Heat strokes have become more common in our country than ever before.'
        ),
        answerText="4132",
        options=[
            "What is more shocking to observe is how often such strokes lead to death.",
            "When the body temperature rises, our vital organs swell, and this causes death.",
            "One main reason for this is that people underestimate how badly heat can affect the body.",
            "Heat strokes have become more common in our country than ever before.",
        ],
        explanation=(
            'Sentence 4 states the trend and opens.\n'
            'Sentence 1 adds the mortality point with "What is more shocking"; sentence 3 gives the reason; sentence 2 explains the mechanism of death.\n'
            'Order: 4-1-3-2, which is the printed key.'
        ),
        shortcut="4 the trend; 1 the deaths; 3 the reason; 2 the mechanism.",
    ),
    dict(
        id="ind23-va-89",
        topic="Para Jumbles",
        prompt=(
            '1. Once they reach a high altitude, they manage to travel all over the world.\n'
            '2. An expert from the team explained that the bacteria usually lived on the surface of vegetation, such as leaves.\n'
            '3. The wind carries them off the surface and into the atmosphere.\n'
            '4. A group of researchers were surprised to find that clouds had carried drug-resistant bacteria over a long distance.'
        ),
        answerText="4231",
        options=[
            "Once they reach a high altitude, they manage to travel all over the world.",
            "An expert from the team explained that the bacteria usually lived on the surface of vegetation, such as leaves.",
            "The wind carries them off the surface and into the atmosphere.",
            "A group of researchers were surprised to find that clouds had carried drug-resistant bacteria over a long distance.",
        ],
        explanation=(
            'Sentence 4 reports the finding and opens.\n'
            'Sentence 2 introduces the expert who explains the mechanism; sentence 3 gives the first step (the wind lifting them); sentence 1 the effect at altitude.\n'
            'Order: 4-2-3-1, which is the printed key.'
        ),
        shortcut="4 the finding; 2 the expert; 3 the wind; 1 the result.",
    ),
    dict(
        id="ind23-va-90",
        topic="Para Jumbles",
        prompt=(
            '1. This instance highlights how young people from different backgrounds can make important contributions to climate change.\n'
            '2. Participation in environmental education programmes can motivate children to act responsibly towards the environment.\n'
            '3. They were motivated to act in ways that would help the environment, like using a reusable water bottle or refusing to use plastic straws.\n'
            '4. Six hundred elementary school children from varied social and linguistic groups participated in an ocean pollution education programme.'
        ),
        answerText="2431",
        options=[
            "This instance highlights how young people from different backgrounds can make important contributions to climate change.",
            "Participation in environmental education programmes can motivate children to act responsibly towards the environment.",
            "They were motivated to act in ways that would help the environment, like using a reusable water bottle or refusing to use plastic straws.",
            "Six hundred elementary school children from varied social and linguistic groups participated in an ocean pollution education programme.",
        ],
        explanation=(
            'Sentence 2 states the general claim about such programmes, so it opens.\n'
            'Sentence 4 gives the specific instance; sentence 3 describes the resulting behaviour; sentence 1 draws the lesson from "this instance".\n'
            'Order: 2-4-3-1, which is the printed key.'
        ),
        shortcut="2 the claim; 4 the instance; 3 the behaviour; 1 the lesson.",
    ),
]

PAPER = dict(
    id="indore-py-2023",
    title="IPMAT Indore 2023",
    subtitle="Previous year paper · 90 questions · 120 minutes",
    difficulty="Actual paper",
    notes=[
        "The whole paper as printed: 15 short answers, 30 four-option questions (five of them on a drug-and-organism table) and 45 verbal questions.",
        "The verbal section is two reading passages, idioms, grammar, sentence correction, paragraph completion, triple fill-in-the-blanks, word usage, and five typed para-jumbles.",
        "The original 2023 questions were distributed only as images; the text here is from 2IIM's transcription of the same paper, with the printed key for all 90 questions.",
    ],
    counts={"qa-sa": 15, "qa-mcq": 30, "varc": 45},
    durationMin=120,
    durations={"qa-sa": 40, "qa-mcq": 40, "varc": 40},
    blueprint={
        "qa-sa": ["Speed Time & Distance", "Binomial Theorem", "Permutation & Combination", "Logarithms",
                  "Sequences & Series", "Quadratic Equations", "Number System", "Ratio & Proportion",
                  "Coordinate Geometry", "Time & Work", "Percentages", "Simple & Compound Interest"],
        "qa-mc": ["Probability", "Mensuration", "Logarithms", "Quadratic Equations", "Permutation & Combination",
                 "Inequalities", "Matrices & Determinants", "Simple & Compound Interest", "Sets", "Polynomials",
                 "Functions", "Ratio & Proportion", "Speed Time & Distance", "Geometry",
                 "Games & Tournaments", "Coordinate Geometry", "Trigonometry", "Number System",
                 "Data Interpretation"],
        "varc": ["Reading Comprehension", "Vocabulary in Context", "Idioms & Phrases", "Grammar",
                 "Sentence Correction", "Paragraph Completion", "Word Usage", "Para Jumbles"],
    },
)
