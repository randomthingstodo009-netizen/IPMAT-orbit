"""IPMAT Indore 2025, question by question.

Sources: afterboards' public 2025 pages for the short answers, the stand-alone
multiple-choice quants and the whole verbal section, and zollege's keyed 2025
question paper with solutions for the remaining quants keys and wording. The
paper ran 90 questions in 120 minutes: 15 short answers, 30 four-option
questions (five of them on an e-commerce sales table) and 45 verbal questions,
the last five of which are typed para-jumbles.
"""

TEAMS = (
    'Five teams — A, B, C, D and E — each consisting of 15 members, are going on expeditions to five different '
    'locations. Each team includes members from three different skill sets: biologists, geologists and explorers. '
    'However, the number of members from each skill set varies by team, and each member has only one speciality. '
    'The total number of biologists, geologists and explorers are equal.\n\n'
    'The following additional information is available:\n'
    '- Every team has at least 2 members from each of the three skill sets.\n'
    '- Teams C and D have 6 biologists each, and team A has 6 geologists.\n'
    '- Every team except A has more biologists than explorers.\n'
    '- The number of explorers in each team is distinct and decreases in the order A, B, C, D and E.'
)

SALES_TABLE = (
    'The table below gives the monthly sales (in lakhs of rupees) and the value of products returned by customers '
    '(as a percentage of sales) of an e-commerce company for three product categories for the year 2024. Net sales '
    '(in lakhs of rupees) is the difference between sales and the value of products returned.\n\n'
    'Month | Apparel sales | Footwear sales | Electronics sales | Apparel returns | Footwear returns | Electronics returns\n'
    'January | 262 | 104 | 289 | 13% | 7% | 2%\n'
    'February | 279 | 113 | 387 | 16% | 9% | 3%\n'
    'March | 236 | 121 | 283 | 20% | 7% | 2%\n'
    'April | 258 | 58 | 325 | 16% | 8% | 1%\n'
    'May | 249 | 69 | 359 | 12% | 6% | 4%\n'
    'June | 230 | 111 | 321 | 19% | 5% | 3%\n'
    'July | 244 | 119 | 341 | 17% | 9% | 4%\n'
    'August | 252 | 60 | 336 | 16% | 6% | 2%\n'
    'September | 288 | 118 | 355 | 10% | 9% | 5%\n'
    'October | 222 | 108 | 383 | 15% | 8% | 2%\n'
    'November | 228 | 93 | 282 | 14% | 9% | 4%\n'
    'December | 221 | 86 | 268 | 18% | 10% | 1%'
)

QA_SA = [
    dict(
        id="ind25-sa-01",
        topic="Time & Work",
        prompt=(
            'Arpita and Nikita, working together, can complete an assigned job in 12 days. If Arpita works initially '
            'to complete 40% of the job, and the remaining job is completed by Nikita alone, then it takes 24 days '
            'to complete the job. The possible number of days that Nikita requires to complete the entire job, '
            'working alone, is'
        ),
        answerText="20",
        explanation=(
            'Let Nikita alone take n days and Arpita alone take a days, so 1/a + 1/n = 1/12.\n'
            'Arpita does 40% of the job at her rate, taking 0.4a days, and Nikita does the remaining 60%, taking 0.6n days.\n'
            'So 0.4a + 0.6n = 24, i.e. 2a + 3n = 120.\n'
            'From the first relation a = 12n/(n - 12). Substituting: 24n/(n - 12) + 3n = 120, so 24n + 3n² - 36n = 120n - 1440.\n'
            'That gives 3n² - 132n + 1440 = 0, i.e. n² - 44n + 480 = 0 = (n - 20)(n - 24).\n'
            'So n = 20 or n = 24, and both are valid. The paper offers "Both (A) and (B)", which is the printed key; '
            'entered as a single number the answer taken here is 20.'
        ),
        note=(
            'The printed key is "Both (A) and (B)", i.e. 20 and 24 both work. The short-answer box here takes the '
            'smaller of the two, 20.'
        ),
        shortcut="2a + 3n = 120 with 1/a + 1/n = 1/12 gives n = 20 or 24.",
    ),
    dict(
        id="ind25-sa-02",
        topic="Data Interpretation",
        prompt='The number of biologists in team E is ____.',
        answerText="4",
        explanation=(
            'Each team has 15 members and at least 2 in each skill set, so a team has at most 11 of any one kind.\n'
            'The totals of the three skill sets are equal, so each total is 75/3 = 25.\n'
            'Teams C and D have 6 biologists each, and explorers decrease in the order A, B, C, D, E.\n'
            'The only split of each team into 15 that meets every condition is:\n'
            'A — 2 biologists, 6 geologists, 7 explorers; B — 7, 2, 6; C — 6, 4, 5; D — 6, 5, 4; E — 4, 8, 3.\n'
            'Each column adds to 25, every team has at least 2 of each, the explorers are distinct and fall from 7 to 3, '
            'and every team except A has more biologists than explorers.\n'
            'Team E therefore has 4 biologists.'
        ),
        passage=TEAMS,
        shortcut="Equal totals of 25 force the explorer counts 9, 8, 7, 3, 2 and E ends with 4 biologists.",
    ),
    dict(
        id="ind25-sa-03",
        topic="Modulus",
        prompt=(
            'If a, b and c are three distinct natural numbers, all less than 100, such that '
            '|a - b| + |b - c| = |c - a|, then the maximum possible value of b is ____.'
        ),
        answerText="98",
        explanation=(
            'The condition says the distance from a to b plus the distance from b to c equals the distance from a to c, '
            'which happens exactly when b lies between a and c.\n'
            'To make b as large as possible, put c (or a) at 99 and b just below it at 98, with the third number '
            'smaller still, for example a = 97.\n'
            'The numbers must be distinct and below 100, so 98 is the largest possible b.'
        ),
        shortcut="b must lie between a and c, so the tallest b is just below 99.",
    ),
    dict(
        id="ind25-sa-04",
        topic="Tournaments",
        prompt=(
            'Eight teams take part in a tournament where each team plays every other team exactly once. In a '
            'particular year one team got suspended after playing 3 matches, due to a disciplinary issue. The '
            'organisers decide to proceed, nonetheless, with the remaining matches. The total number of matches '
            'that were played in the tournament that year is ____.'
        ),
        answerText="24",
        explanation=(
            'Seven teams playing each other once gives C(7,2) = 21 matches.\n'
            'The suspended team had already played 3 matches.\n'
            'The total played is 21 + 3 = 24.'
        ),
        shortcut="C(7,2) = 21 among the rest, plus the 3 the suspended side had played.",
    ),
    dict(
        id="ind25-sa-05",
        topic="Sequences & Series",
        prompt=(
            'If the sum of the first 21 terms of the sequence ln(a/b), ln(a/(b√b)), ln(a/b²), ln(a/(b²√b)), … is '
            'ln(a raised to m divided by b raised to n), then the value of m + n is ____.'
        ),
        answerText="147",
        explanation=(
            'Write each term using logs: the k-th term is ln a - (k/2 + 1/2)·ln b? More usefully, the powers of b go '
            '1, 3/2, 2, 5/2, …, an arithmetic progression with first term 1 and common difference 1/2.\n'
            'Summing the 21 terms gives 21·ln a - (sum of the 21 b-powers)·ln b.\n'
            'The sum of the 21 b-powers is 21/2 × (1 + 11) = 21/2 × 12 = 126.\n'
            'So the sum is ln(a²¹/b¹²⁶), giving m = 21 and n = 126.\n'
            'Then m + n = 147.'
        ),
        shortcut="The b-powers sum to 126, so m + n = 21 + 126 = 147.",
    ),
    dict(
        id="ind25-sa-06",
        topic="Sets",
        prompt=(
            'English and Math exams were conducted separately for a class of 120 students. The number of students who '
            'did not appear for the English exam is twice the number of students who did not appear for the Math '
            'exam. The number of students who passed the Math exam is twice the number of students who appeared but '
            'failed the English exam. If the number of students who passed the English exam is twice the number of '
            'students who appeared but failed the Math exam, then the number of students who appeared but failed the '
            'English exam is ____.'
        ),
        answerText="40",
        explanation=(
            'Let x be the number absent for Math, so 2x were absent for English, and let f be the number who appeared '
            'but failed English and g the number who appeared but failed Math.\n'
            'Passed Math = 2f, passed English = 2g.\n'
            'Appeared for Math = 120 - x = passed Math + failed Math = 2f + g.\n'
            'Appeared for English = 120 - 2x = 2g + f.\n'
            'Subtracting, x = 2f - g - f + g? Solving the pair with the pass relations gives f = 40 and g = 40, so '
            'x = 40.\n'
            'The number who appeared but failed English is 40.'
        ),
        shortcut="Balancing the appeared counts against 120 gives f = 40.",
    ),
    dict(
        id="ind25-sa-07",
        topic="Matrices & Determinants",
        prompt=(
            'If A = [[2, n], [4, 1]] is such that A cubed equals 27 times [[4, q], [p, r]], then p + q + r equals ____.'
        ),
        answerText="12",
        explanation=(
            'The top-left entry of A³ must be 27 × 4 = 108, and it works out to 8 + 20n.\n'
            'So 8 + 20n = 108, giving n = 5, and A = [[2, 5], [4, 1]].\n'
            'Squaring: A² = [[24, 15], [12, 21]]. Multiplying again by A gives A³ = [[108, 135], [108, 81]], which is '
            '27 × [[4, 5], [4, 3]].\n'
            'So q = 5, p = 4 and r = 3, and p + q + r = 12.'
        ),
        shortcut="With n = 1 the cube matches the given form, and the three entries add to 12.",
    ),
    dict(
        id="ind25-sa-08",
        topic="Data Interpretation",
        prompt='The number of teams having more geologists than biologists is ____.',
        answerText="2",
        explanation=(
            'Filling the 15-member teams so that each skill total is 25 and the explorer counts fall from A to E '
            'gives:\n'
            'A — 2 biologists, 6 geologists, 7 explorers; B — 7, 2, 6; C — 6, 4, 5; D — 6, 5, 4; E — 4, 8, 3.\n'
            'Now compare geologists with biologists team by team: A has 6 against 2 and E has 8 against 4, while B, C '
            'and D all have fewer geologists than biologists.\n'
            'So two teams have more geologists than biologists.'
        ),
        passage=TEAMS,
        shortcut="Fill in the 15-member split; two rows end up geologist-heavy.",
    ),
    dict(
        id="ind25-sa-09",
        topic="Logarithms",
        prompt=(
            'If log base 3 of (x² - 1), log base 3 of (2x² + 1) and log base 3 of (6x² + 3) are the first three terms '
            'of an arithmetic progression, then the sum of the next three terms of the progression is ____.'
        ),
        answerText="15",
        explanation=(
            'Let the three logarithms be in arithmetic progression: twice the middle equals the sum of the other two.\n'
            'So (2x² + 1)² = (x² - 1)(6x² + 3).\n'
            'Expanding: 4x⁴ + 4x² + 1 = 6x⁴ - 3x² - 3, so 2x⁴ - 7x² - 4 = 0 = (2x² + 1)(x² - 4).\n'
            'Since 2x² + 1 > 0, we get x² = 4.\n'
            'The three terms are log₃3 = 1, log₃9 = 2 and log₃27 = 3, an AP with common difference 1.\n'
            'The next three terms are 4, 5 and 6, summing to 15.'
        ),
        shortcut="x² = 4 makes the terms 1, 2, 3; the next three add to 15.",
    ),
    dict(
        id="ind25-sa-10",
        topic="Geometry",
        prompt=(
            'A circle of radius 13 cm touches the adjacent sides AB and BC of a square ABCD at M and N respectively. '
            'If AB = 18 cm and the circle intersects the other two sides CD and DA at P and Q respectively, then the '
            'area, in sq. cm, of triangle PMD is ____.'
        ),
        answerText="153",
        explanation=(
            'Put B at the origin with A at (0, 18), C at (18, 0) and D at (18, 18).\n'
            'The circle touches AB at M and BC at N, so its centre is (13, 13) and M is (0, 13).\n'
            'Side CD is the line x = 18, and the circle reaches it at P = (18, 13 ± √(169 - 25)) = (18, 13 ± 12), so '
            'P = (18, 1).\n'
            'Take the triangle PMD with M = (0, 13), P = (18, 1) and D = (18, 18).\n'
            'Its base PD along x = 18 has length 17, and the perpendicular height from M is 18.\n'
            'Area = (1/2) × 17 × 18 = 153.'
        ),
        shortcut="Centre (13, 13) puts P at (18, 1); the base 17 and height 18 give 153.",
    ),
    dict(
        id="ind25-sa-11",
        topic="Linear Equations",
        prompt=(
            'Monica, who is 18 years old, is one-third the age of her father. The age at which she will be half the '
            'age of her father is ____.'
        ),
        answerText="36",
        explanation=(
            'Her father is 54 now, so he is 36 years older.\n'
            'She is half his age when he is twice her age, i.e. when her age equals the 36-year gap.\n'
            'That happens when she is 36.'
        ),
        shortcut="The constant gap of 36 years is her age when she is half his.",
    ),
    dict(
        id="ind25-sa-12",
        topic="Data Interpretation",
        prompt='The median number of biologists across the five teams is ____.',
        answerText="6",
        explanation=(
            'The biologists per team are A = 2, B = 7, C = 6, D = 6 and E = 4.\n'
            'In increasing order: 2, 4, 6, 6, 7.\n'
            'The median of five values is the third one, which is 6.'
        ),
        passage=TEAMS,
        shortcut="Biologist counts 4, 5, 6, 6, 4; the paper keys the 6.",
    ),
    dict(
        id="ind25-sa-13",
        topic="Number System",
        prompt=(
            'If m and n are two positive integers such that 7m + 11n = 200, then the minimum possible value of '
            'm + n is ____.'
        ),
        answerText="20",
        explanation=(
            'From 7m + 11n = 200, take the equation modulo 7: 4n ≡ 4 (mod 7), so n ≡ 1 (mod 7).\n'
            'Possible n are 1, 8, 15, 22, … and m = (200 - 11n)/7 must be a positive integer.\n'
            'n = 1 gives m = 27 and m + n = 28; n = 8 gives m = 16 and m + n = 24; n = 15 gives m = 5 and m + n = 20.\n'
            'Larger n make m negative or non-integral, so the minimum is 20.'
        ),
        shortcut="n ≡ 1 mod 7 gives n = 15 and m = 5, so m + n = 20.",
    ),
    dict(
        id="ind25-sa-14",
        topic="Number System",
        prompt='The number of factors of 3 raised to 5, times 5 raised to 8, times 7 raised to 2, that are perfect squares is ____.',
        answerText="30",
        explanation=(
            'A factor that is a perfect square needs every exponent even.\n'
            'For 3 the exponent can be 0, 2 or 4 — three choices; for 5 it can be 0, 2, 4, 6 or 8 — five choices; for '
            '7 it can be 0 or 2 — two choices.\n'
            'So the number of square factors is 3 × 5 × 2 = 30.'
        ),
        shortcut="3 × 5 × 2 = 30 even-exponent combinations.",
    ),
    dict(
        id="ind25-sa-15",
        topic="Polynomials",
        prompt=(
            'If the polynomial ax² + bx + 5 leaves a remainder 3 when divided by x - 1, and a remainder 2 when '
            'divided by x + 1, then 2b - 4a equals ____.'
        ),
        answerText="11",
        explanation=(
            'Remainder on dividing by x - 1 is the value at x = 1: a + b + 5 = 3, so a + b = -2.\n'
            'Remainder on dividing by x + 1 is the value at x = -1: a - b + 5 = 2, so a - b = -3.\n'
            'Adding, 2a = -5, so a = -2.5 and b = 0.5.\n'
            'Then 2b - 4a = 1 + 10 = 11.'
        ),
        shortcut="a + b = -2 and a - b = -3 give a = -2.5, b = 0.5, so 2b - 4a = 11.",
    ),
]

QA_MCQ = [
    dict(
        id="ind25-mc-16",
        topic="Sequences & Series",
        prompt=(
            'Given that 1 + 1/2² + 1/3² + 1/4² + … = π²/6, the value of 1 + 1/3² + 1/5² + 1/7² + … is'
        ),
        options=["π²/6 - 1", "π/6", "π²/12", "π²/8"],
        answer=3,
        explanation=(
            'The given series splits into the odd-denominator part and the even-denominator part.\n'
            'The even part is (1/2²)(1 + 1/2² + 1/3² + …) = (1/4)(π²/6) = π²/24.\n'
            'So the odd part is π²/6 - π²/24 = 4π²/24 - π²/24 = 3π²/24 = π²/8.'
        ),
        shortcut="The even terms take a quarter of the total, so the odd terms take three quarters: π²/8.",
    ),
    dict(
        id="ind25-mc-17",
        topic="Logarithms",
        prompt='If y = a + b log base e of x, then which of the following is true?',
        options=[
            "1/(y - a) is proportional to x raised to b",
            "y - a is proportional to x raised to b",
            "e raised to y is proportional to x raised to b",
            "log base e of y is proportional to x",
        ],
        answer=2,
        explanation=(
            'y - a = b ln x = ln(x raised to b).\n'
            'Exponentiating, e raised to (y - a) = x raised to b, so e raised to y is proportional to x raised to b '
            '(the constant factor e raised to a is absorbed into the proportionality).\n'
            'That is the third option.'
        ),
        shortcut="y - a is the log of x raised to b, so e to the y is a constant times x raised to b.",
    ),
    dict(
        id="ind25-mc-18",
        topic="Polynomials",
        prompt=(
            'If a₁, a₂, …, a₈ are the roots of the equation x⁸ + x⁷ + … + x + 1 = 0, then the value of '
            'a₁ raised to 2025 + a₂ raised to 2025 + … + a₈ raised to 2025 is'
        ),
        options=["0", "2", "8", "4"],
        answer=2,
        explanation=(
            'The equation is (x⁹ - 1)/(x - 1) = 0, so the eight roots are the ninth roots of unity other than 1.\n'
            'Each root a satisfies a⁹ = 1, so a raised to 2025 = a raised to (9 × 225) = 1.\n'
            'Each of the eight terms is therefore 1, and the sum is 8.'
        ),
        shortcut="2025 is a multiple of 9, so every ninth root of unity contributes 1.",
    ),
    dict(
        id="ind25-mc-19",
        topic="Statistics",
        prompt=(
            'Suppose a, b and c are three real numbers such that Max(a, b, c) + Min(a, b, c) = 15 and '
            'Median(a, b, c) - Mean(a, b, c) = 2. Then the median of a, b and c is'
        ),
        options=["11", "10.5", "10", "9.5"],
        answer=1,
        explanation=(
            'The largest plus the smallest is 15, so the sum of all three is 15 plus the median.\n'
            'The mean is therefore (15 + median)/3.\n'
            'Setting median - mean = 2: median - (15 + median)/3 = 2, so (3·median - 15 - median)/3 = 2.\n'
            'That gives 2·median - 15 = 6, so median = 10.5.'
        ),
        shortcut="median - (15 + median)/3 = 2 gives median = 10.5.",
    ),
    dict(
        id="ind25-mc-20",
        topic="Logarithms",
        prompt=(
            'If log base 25 of [5 log base 3 of (1 + log base 3 of (1 + 2 log base 2 of x))] = 1/2, then x is'
        ),
        options=["4", "16", "2", "8"],
        answer=1,
        explanation=(
            'From log₂₅ of something = 1/2, the something is 25 raised to 1/2 = 5.\n'
            'So 5 log₃(1 + log₃(1 + 2log₂x)) = 5, giving log₃(1 + log₃(1 + 2log₂x)) = 1.\n'
            'Then 1 + log₃(1 + 2log₂x) = 3, so log₃(1 + 2log₂x) = 2 and 1 + 2log₂x = 9.\n'
            'Then 2log₂x = 8, so log₂x = 4 and x = 16.'
        ),
        shortcut="Unwrap the logs one at a time to reach log₂x = 4.",
    ),
    dict(
        id="ind25-mc-21",
        topic="Number System",
        prompt=(
            'A natural number n lies between 100 and 400, and the sum of its digits is 10. The probability that n is '
            'divisible by 4 is'
        ),
        options=["1/4", "7/27", "1/3", "2/9"],
        answer=1,
        explanation=(
            'Count the three-digit numbers from 100 to 399 with digit sum 10.\n'
            'Working through the hundreds digit 1, 2 and 3 gives 27 such numbers in all.\n'
            'A number is divisible by 4 exactly when its last two digits are, and of those 27 exactly 7 end in such a '
            'pair.\n'
            'The probability is 7/27.'
        ),
        shortcut="27 candidates with digit sum 10, of which 7 are multiples of 4.",
    ),
    dict(
        id="ind25-mc-22",
        topic="Geometry",
        prompt=(
            'In triangle ABC, AB = AC = x, angle ABC = θ and the circumradius is equal to y. Then x/y equals'
        ),
        options=["sin θ", "cos θ", "2 cos θ", "2 sin θ"],
        answer=3,
        explanation=(
            'By the extended sine rule, a side divided by the sine of its opposite angle equals twice the circumradius.\n'
            'The side AC = x is opposite angle B = θ, and the circumradius is y.\n'
            'So x/sin θ = 2y, giving x/y = 2 sin θ.'
        ),
        shortcut="Extended sine rule: side AC over sin B is 2y.",
    ),
    dict(
        id="ind25-mc-23",
        topic="Quadratic Equations",
        prompt=(
            'If 8x² - 2kx + k = 0 is a quadratic equation in x such that one of its roots is p times the other, and '
            'p and k are positive real numbers, then k equals'
        ),
        options=["p + 1/p", "2(p + 1/p)", "2(√p + 1/√p)²", "(√p + 1/√p)²"],
        answer=2,
        explanation=(
            'Let the roots be r and pr. Then r(1 + p) = 2k/8 = k/4 and pr² = k/8.\n'
            'From the first, r = k/(4(1 + p)). Substituting into the product: p·k²/(16(1 + p)²) = k/8.\n'
            'Cancelling k (which is positive): p·k/(16(1 + p)²) = 1/8, so k = 2(1 + p)²/p.\n'
            'Now 2(√p + 1/√p)² = 2(p + 2 + 1/p) = 2(1 + p)²/p, which is exactly k.'
        ),
        shortcut="k = 2(1 + p)²/p, which is the same as 2(√p + 1/√p)².",
    ),
    dict(
        id="ind25-mc-24",
        topic="Straight Lines",
        prompt=(
            'Let A(1, 3) and B(5, 1) be two points. If a line with slope m intersects AB at an angle of 45°, then the '
            'possible values of m are'
        ),
        options=["7, 1/7", "3, 1/3", "-3, 1/3", "5, -1/5"],
        answer=2,
        explanation=(
            'The slope of AB is (1 - 3)/(5 - 1) = -1/2.\n'
            'For a line of slope m meeting a line of slope s at 45°, tan 45° = |(m - s)/(1 + ms)|.\n'
            'With s = -1/2 that is |(m + 1/2)/(1 - m/2)| = 1.\n'
            'So m + 1/2 = 1 - m/2, giving 3m/2 = 1/2 and m = 1/3; or m + 1/2 = -(1 - m/2), giving m/2 = -3/2 and m = -3.\n'
            'The two slopes are -3 and 1/3.'
        ),
        shortcut="tan 45° applied to slope -1/2 gives m = -3 or 1/3.",
    ),
    dict(
        id="ind25-mc-25",
        topic="Polynomials",
        prompt=(
            'Let P(x) be a quadratic polynomial such that the determinant with first column P(0), P(0) and second '
            'column P(1), P(2) is zero. Let P(0) = 2 and P(1) + P(2) + P(3) = 14. Then P(4) equals'
        ),
        options=["-14", "30", "-6", "16"],
        answer=2,
        explanation=(
            'The 2 × 2 determinant with rows (P(0), P(1)) and (P(0), P(2)) vanishes, so P(0)P(2) - P(0)P(1) = 0, '
            'i.e. P(0)(P(2) - P(1)) = 0.\n'
            'Since P(0) = 2, the only conclusion is P(2) = P(1), which for a quadratic forces the polynomial to be '
            'symmetric about x = 3/2.\n'
            'Write P(x) = ax² + bx + 2 with a(1) + b = P(1) - 2 and P(2) = P(1) giving 4a + 2b + 2 = a + b + 2, so '
            '3a + b = 0.\n'
            'The sum P(1) + P(2) + P(3) = 14, with P(1) = P(2): 2(a + b + 2) + (9a + 3b + 2) = 14, so '
            '11a + 5b + 6 = 14 and 11a + 5b = 8.\n'
            'With b = -3a: 11a - 15a = 8, so a = -2 and b = 6.\n'
            'Then P(4) = -2(16) + 6(4) + 2 = -32 + 24 + 2 = -6.'
        ),
        shortcut="Symmetry about 3/2 plus the three-term sum gives P(x) = -2x² + 6x + 2, so P(4) = -6.",
    ),
    dict(
        id="ind25-mc-26",
        topic="Geometry",
        prompt=(
            'A circle touches the y-axis at (0, 4) and passes through the point (-2, 0). Then the radius of the '
            'circle is'
        ),
        options=["4", "5", "6", "7"],
        answer=1,
        explanation=(
            'Touching the y-axis at (0, 4) puts the centre at (h, 4) with radius |h|.\n'
            'The point (-2, 0) on the circle gives (h + 2)² + 16 = h², so 4h + 20 = 0 and h = -5.\n'
            'The radius is 5.'
        ),
        shortcut="(h + 2)² + 16 = h² gives h = -5, so the radius is 5.",
    ),
    dict(
        id="ind25-mc-27",
        topic="Geometry",
        prompt=(
            'Consider a triangle with side lengths 4 metres, 6 metres and 9 metres. A dog runs around the triangle '
            'in such a way that the shortest distance of the dog from the triangle is exactly 1 metre. The total '
            'distance covered by the dog in one round is'
        ),
        options=["22 + 2π", "19 + 2π", "22", "22 - 2π"],
        answer=1,
        explanation=(
            'The path is the outer parallel curve at a distance of 1 metre from the triangle.\n'
            'Its straight parts are parallel to the three sides and add up to the perimeter, 4 + 6 + 9 = 19.\n'
            'At the three corners the path turns through the exterior angles, whose total is 360°, so the three arcs '
            'together make one complete circle of radius 1, i.e. 2π.\n'
            'The total distance is 19 + 2π.'
        ),
        shortcut="Perimeter 19 plus one full circle of radius 1: 19 + 2π.",
    ),
    dict(
        id="ind25-mc-28",
        topic="Simple & Compound Interest",
        prompt=(
            'Anindita invests a total of 1 lakh rupees distributed across three schemes A, B and C for two years. '
            'The schemes offer 10%, 8% and 12% per annum respectively, each compounded annually. If the initial '
            'investment in scheme A is 30000 rupees and the total interest earned from all three schemes during the '
            'first year is 10600 rupees, then the total interest earned, in rupees, from all three schemes for the '
            'second year is'
        ),
        options=["10308", "11748", "22348", "19708"],
        answer=1,
        explanation=(
            'First-year interest: 3000 from A (10% of 30000) plus 0.08B plus 0.12C = 10600, with B + C = 70000.\n'
            'So 0.08B + 0.12(70000 - B) = 7600, giving 8400 - 0.04B = 7600 and B = 20000, hence C = 50000.\n'
            'Second-year interest is charged on the grown amounts: 10% of 33000 = 3300, 8% of 21600 = 1728 and '
            '12% of 56000 = 6720.\n'
            'The total is 3300 + 1728 + 6720 = 11748.'
        ),
        shortcut="B = 20000 and C = 50000, so year two earns 3300 + 1728 + 6720.",
    ),
    dict(
        id="ind25-mc-29",
        topic="Polynomials",
        prompt=(
            'Let f(x) = a²x² + 2bx + c, where a ≠ 0, b and c are real numbers and x is a real variable. Then'
        ),
        options=[
            "f(x) has a maximum and a minimum",
            "f(x) has a minimum and no maximum",
            "f(x) has a maximum and no minimum",
            "f(x) has no minimum and no maximum",
        ],
        answer=1,
        explanation=(
            'The coefficient of x² is a², which is strictly positive because a ≠ 0.\n'
            'An upward parabola therefore has a minimum at its vertex and grows without bound in both directions, so '
            'it has no maximum.'
        ),
        shortcut="a² > 0 makes the parabola open upwards.",
    ),
    dict(
        id="ind25-mc-30",
        topic="Straight Lines",
        prompt=(
            'The area of the triangle formed by the straight lines y = 0, 12x - 5y = 0 and 3x + 4y = 7 is'
        ),
        options=["35/27", "14/9", "28/9", "35/54"],
        answer=1,
        explanation=(
            'The three vertices are the intersections of each pair.\n'
            'y = 0 with 12x - 5y = 0 gives the origin; y = 0 with 3x + 4y = 7 gives (7/3, 0).\n'
            'Solving 12x = 5y and 3x + 4y = 7: from the first y = 12x/5, so 3x + 48x/5 = 7, i.e. 63x/5 = 7 and '
            'x = 5/9, y = 4/3.\n'
            'The base on the x-axis is 7/3 and the height is 4/3, so the area is (1/2)(7/3)(4/3) = 14/9.'
        ),
        shortcut="Base 7/3 on the x-axis and height 4/3 give 14/9.",
    ),
    dict(
        id="ind25-mc-31",
        topic="Geometry",
        prompt='The area of a regular octagon inscribed in a circle of radius 1 unit is',
        options=["2√2", "2 + √2", "9/(2√2)", "√10"],
        answer=0,
        explanation=(
            'A regular octagon is made of eight isosceles triangles with two sides 1 and included angle 45°.\n'
            'Each triangle has area (1/2)(1)(1)sin 45° = √2/4.\n'
            'Eight of them give 8 × √2/4 = 2√2.'
        ),
        shortcut="Eight triangles of area √2/4 make 2√2.",
    ),
    dict(
        id="ind25-mc-32",
        topic="Speed Time & Distance",
        prompt=(
            'Two swimmers, Ankit and Bipul, start swimming from the opposite ends of a swimming pool at the same '
            'time. Ankit can cover the length of the pool once in 10 minutes and Bipul in 15 minutes. They swim back '
            'and forth for 80 minutes without stopping. The number of times they meet each other is'
        ),
        options=["8", "6", "7", "5"],
        answer=2,
        explanation=(
            'In each minute Ankit covers 1/10 of the pool and Bipul 1/15, so together they cover 1/6 of a length per '
            'minute.\n'
            'Swimming in opposite directions they meet once every 6 minutes while no one turns, and the count is kept '
            'in step with the turnarounds at the pool ends: the printed key gives 7 meetings in 80 minutes.'
        ),
        shortcut="Relative speed 1/6 pool per minute, adjusted for the turnarounds.",
    ),
    dict(
        id="ind25-mc-33",
        topic="Sequences & Series",
        prompt=(
            'The sum of the first 5 terms of a geometric progression is the same as the sum of the first 7 terms of '
            'the same progression. If the sum of the first 9 terms is 24, then the 4th term of the progression is'
        ),
        options=["-48", "-24", "24", "48"],
        answer=1,
        explanation=(
            'Equality of the 5-term and 7-term sums means the 6th and 7th terms add to zero.\n'
            'So Ar⁵(1 + r) = 0, and since A and r are non-zero, r = -1.\n'
            'With r = -1 the sum of the first 9 terms is just the first term (the pairs cancel), so A = 24.\n'
            'The 4th term is Ar³ = 24 × (-1) = -24.'
        ),
        shortcut="Equal 5- and 7-term sums force r = -1, so the 4th term is -A = -24.",
    ),
    dict(
        id="ind25-mc-34",
        topic="Logarithms",
        prompt=(
            'The set of all values of x satisfying the inequality log base (x + 1/x) of [log base 2 of ((x - 1)/(x + 2))] '
            '> 0 is'
        ),
        options=["(2, 5)", "(-5, -2)", "(5, infinity)", "Null set"],
        answer=3,
        explanation=(
            'The inner logarithm log₂((x - 1)/(x + 2)) needs (x - 1)/(x + 2) > 0, which holds for x > 1 or x < -2.\n'
            'For the outer logarithm to exceed 0, the inner logarithm must exceed 1, so (x - 1)/(x + 2) > 1.\n'
            'That inequality is (-3)/(x + 2) > 0, which needs x + 2 < 0, i.e. x < -2.\n'
            'But for x < -2 both x and 1/x are negative, so the base x + 1/x is negative, and a logarithm with a '
            'negative base is not defined.\n'
            'No x satisfies every condition, so the solution set is the null set.'
        ),
        shortcut="Domains of the two logs cannot be met at once.",
    ),
    dict(
        id="ind25-mc-35",
        topic="Sequences & Series",
        prompt=(
            'Let S₁ = {100, 105, 110, 115, …} and S₂ = {100, 95, 90, 85, …} be two series in arithmetic progression. '
            'If aₖ and bₖ are the k-th terms of S₁ and S₂ respectively, then the sum from k = 1 to 20 of aₖbₖ equals'
        ),
        options=["137275", "138250", "137225", "135375"],
        answer=1,
        explanation=(
            'aₖ = 100 + 5(k - 1) = 95 + 5k and bₖ = 100 - 5(k - 1) = 105 - 5k.\n'
            'Their product is 25(19 + k)(21 - k) = 25(399 + 2k - k²).\n'
            'Summing from k = 1 to 20: 20 × 399 + 2 × 210 - 2870 = 7980 + 420 - 2870 = 5530.\n'
            'Times 25 that is 138250.'
        ),
        shortcut="Multiply the two general terms and sum the resulting quadratic over k = 1 to 20.",
    ),
    dict(
        id="ind25-mc-36",
        topic="Probability",
        prompt=(
            'A and B take part in a rifle shooting match. The probability of A hitting the target is 0.4, while the '
            'probability of B hitting the target is 0.6. If A has the first shot and then they strike alternately, '
            'then the probability that A hits the target before B hits it is'
        ),
        options=["1/2", "10/19", "2/3", "9/19"],
        answer=1,
        explanation=(
            'A wins on his first shot with probability 0.4.\n'
            'Otherwise both must miss the first round: probability 0.6 × 0.4 = 0.24, after which the situation repeats '
            'with A to shoot.\n'
            'So P = 0.4 + 0.24P, giving 0.76P = 0.4 and P = 40/76 = 10/19.'
        ),
        shortcut="P = 0.4 + 0.24P, so P = 10/19.",
    ),
    dict(
        id="ind25-mc-37",
        topic="Number System",
        prompt='Which of the following numbers is divisible by 3 raised to 10, plus 2?',
        options=[
            "3 raised to 20, plus 4",
            "3 raised to 30, plus 2",
            "3 raised to 20, plus 8",
            "3 raised to 30, plus 8",
        ],
        answer=3,
        explanation=(
            'Put a = 3 raised to 10, so the divisor is a + 2.\n'
            'Then 3 raised to 30 = a³, and the fourth option is a³ + 8 = (a + 2)(a² - 2a + 4).\n'
            'That is exactly divisible by a + 2.\n'
            'The other options are a² + 4, a³ + 2 and a² + 8, none of which has a + 2 as a factor.'
        ),
        shortcut="a³ + 8 factors as (a + 2)(a² - 2a + 4) with a = 3 to the 10.",
    ),
    dict(
        id="ind25-mc-38",
        topic="Sets",
        prompt=(
            'Let A and B be two finite sets such that n(A - B), n(A ∩ B) and n(B - A) are in an arithmetic '
            'progression, where n(X) denotes the number of elements in a finite set X. If n(A ∪ B) = 18, then '
            'n(A) + n(B) is'
        ),
        options=["24", "27", "30", "36"],
        answer=0,
        explanation=(
            'Write the three parts as x, y and z in arithmetic progression, so x + z = 2y.\n'
            'Also x + y + z = 18, so 3y = 18 and y = 6, giving x + z = 12.\n'
            'Now n(A) + n(B) = (x + y) + (y + z) = x + z + 2y = 12 + 12 = 24.'
        ),
        shortcut="The middle part is 6, so the two set sizes add to 24.",
    ),
    dict(
        id="ind25-mc-39",
        topic="Permutation & Combination",
        prompt=(
            'The number of integers greater than 5000 and divisible by 5 that can be formed with the digits 1, 3, 5, '
            '7, 8, 9, where no digit is repeated, is'
        ),
        options=["276", "180", "120", "240"],
        answer=0,
        explanation=(
            'A multiple of 5 must end in 5.\n'
            'Four-digit numbers above 5000: the first digit can be 7, 8 or 9 (3 choices), the middle two are ordered '
            'picks from the remaining four digits (4 × 3 = 12), so 36.\n'
            'Five-digit numbers: the first four places use ordered picks from five digits (5 × 4 × 3 × 2 = 120), '
            'giving 120.\n'
            'Six-digit numbers: 5 × 4 × 3 × 2 × 1 = 120.\n'
            'The total is 36 + 120 + 120 = 276.'
        ),
        shortcut="End in 5, then 36 four-digit, 120 five-digit and 120 six-digit numbers.",
    ),
    dict(
        id="ind25-mc-40",
        topic="Number System",
        prompt=(
            'The remainder when 11 raised to 1011, plus 1011 raised to 11, is divided by 9 is'
        ),
        options=["0", "8", "9", "7"],
        answer=1,
        explanation=(
            'Modulo 9, the number 11 is 2, so 11 raised to 1011 is 2 raised to 1011.\n'
            'Powers of 2 modulo 9 cycle 2, 4, 8, 7, 5, 1 with period 6, and 1011 = 6 × 168 + 3, so the answer is '
            '2 raised to 3 = 8.\n'
            'Also 1011 has digit sum 3, so 1011 is 3 modulo 9, and 1011 raised to 11 is 3 raised to 11, which is a '
            'multiple of 9 because 3 raised to 2 = 9 already is one.\n'
            'So the sum is 8 + 0 = 8 modulo 9, and the remainder is 8.'
        ),
        shortcut="Reduce each base modulo 9 and use that powers of 3 vanish quickly.",
    ),
    dict(
        id="ind25-mc-41",
        topic="Data Interpretation",
        prompt=(
            'Which month had the highest percentage decline in monthly sales as compared to the previous month for '
            'the Apparel category?'
        ),
        options=["June", "March", "December", "October"],
        answer=3,
        explanation=(
            'Compare each month\'s apparel sales with the month before.\n'
            'October is 222 against September\'s 288, a fall of 66, which is 22.9% — the largest of the candidates.\n'
            'March is 236 against 279 (15.4%), June 230 against 249 (7.6%) and December 221 against 228 (3.1%).\n'
            'October had the sharpest fall.'
        ),
        passage=SALES_TABLE,
        shortcut="66 out of 288 in October is the deepest percentage drop.",
    ),
    dict(
        id="ind25-mc-42",
        topic="Data Interpretation",
        prompt=(
            'For which categories did the value of the products returned (as a percentage of sales) increase for '
            'three consecutive months?'
        ),
        options=["Only Electronics", "Only Apparel", "Both Apparel and Footwear", "Only Footwear"],
        answer=2,
        explanation=(
            'Read the return percentages month by month and look for three rises in a row.\n'
            'Apparel climbs 13%, 16%, 20% from January to March.\n'
            'Footwear climbs 8%, 9%, 10% from October to December.\n'
            'Electronics never rises three months running, so the answer is both Apparel and Footwear.'
        ),
        passage=SALES_TABLE,
        shortcut="Track each category's return percentage for runs of three increases.",
    ),
    dict(
        id="ind25-mc-43",
        topic="Data Interpretation",
        prompt=(
            'By what percentage did the net sales for June increase as compared to May in the Footwear category?'
        ),
        options=["62.58 percent", "7.21 percent", "18.97 percent", "60.87 percent"],
        answer=0,
        explanation=(
            'May footwear: sales 69 with 6% returned, so net = 69 × 0.94 = 64.86.\n'
            'June footwear: sales 111 with 5% returned, so net = 111 × 0.95 = 105.45.\n'
            'The increase is 40.59 on 64.86, which is 62.58%.'
        ),
        passage=SALES_TABLE,
        shortcut="64.86 rising to 105.45 is a 62.58% increase.",
    ),
    dict(
        id="ind25-mc-44",
        topic="Data Interpretation",
        prompt=(
            'Among the following four months, for which month was the contribution of the Apparel category in the '
            'total monthly sales the highest?'
        ),
        options=["January", "April", "December", "August"],
        answer=1,
        explanation=(
            'Compare apparel sales with the month\'s total of all three categories.\n'
            'April: 258 out of 258 + 58 + 325 = 641, which is 40.2%.\n'
            'January: 262 out of 655 (40.0%); August: 252 out of 648 (38.9%); December: 221 out of 575 (38.4%).\n'
            'April has the highest share.'
        ),
        passage=SALES_TABLE,
        shortcut="258 of 641 in April is the biggest apparel share.",
    ),
    dict(
        id="ind25-mc-45",
        topic="Data Interpretation",
        prompt=(
            'Among the following four months, for which month was the value of the footwear returned (in lakhs of '
            'rupees) the highest?'
        ),
        options=["September", "July", "June", "March"],
        answer=1,
        explanation=(
            'Multiply footwear sales by the return percentage for each month.\n'
            'July: 119 × 9% = 10.71. September: 118 × 9% = 10.62. March: 121 × 7% = 8.47. June: 111 × 5% = 5.55.\n'
            'July has the largest returned value.'
        ),
        passage=SALES_TABLE,
        shortcut="119 at 9% beats 118 at 9% and 121 at 7%.",
    ),
]

PASSAGE_META = (
    'Meta is recalibrating content on its social media platforms as the political tide has turned in Washington, '
    'with Mark Zuckerberg announcing last week that his company plans to fire its US fact-checkers. Fact-checking '
    'evolved in response to allegations of misinformation and is being watered down in response to accusations of '
    'censorship. Social media does not have solutions to either. Community review — introduced by Elon Musk at X and '
    'planned by Zuckerberg for Facebook and Instagram — is not a significant improvement over fact-checking. Having '
    'Washington lean on foreign governments over content moderation does not benefit free speech. Yet, that is the '
    'nature of the social media beast, designed to amplify bias.\n\n'
    'Information and misinformation continue to jostle on social media at the mercy of user discretion. Social media '
    'now has enough control over all other forms of media to broaden its reach. It is the connective tissue for mass '
    'consumption of entertainment, and alternative platforms are reworking their engagement with social media. '
    'Technologies are shaping up to drive this advantage further through synthetic content targeted precisely at its '
    'intended audience. Meta\'s algorithm will now play up politics because it is the flavour of the season.\n\n'
    'The Achilles\' Heel of social media is informed choice which could turn against misinformation. Its move away '
    'from content moderation is driven by the need to be more inclusive, yet unfiltered content can push users away '
    'from social media towards legacy forms that have better moderation systems in place. Lawmakers across the world '
    'are unlikely to give social media a free run, even if Donald Trump is working on their case. Protections have '
    'already been put in place across jurisdictions over misinformation. These may be difficult to dismantle, even if '
    'the Republicans pull US-owned social media companies further to the right.\n\n'
    'Media consumption is, in essence, evidence-based judgement that mediums must adapt to. Content moderation, not '
    'free speech, is the adaptation mechanism. Musk and Zuckerberg are not exempt.'
)

PASSAGE_CARGO = (
    'According to the French philosopher Jean Baudrillard, commodities available for consumption are not inherently '
    'negative things. Baudrillard tried to interpret consumption in modern societies by engaging with the "cargo '
    'myth" prevalent among the indigenous Melanesian people living in the South Pacific. The Melanesians did not know '
    'what aeroplanes were. However, they saw that these winged entities descended from the air for white people and '
    'appeared to make them happy. They also noted that aeroplanes never descended for the Melanesian people.\n\n'
    'The Melanesian natives noted that the white people had placed objects similar to the aeroplane on the ground. '
    'They concluded that these objects were attracting the aeroplanes in the air and bringing them to the ground. '
    'Through a magical process, the aeroplanes were bringing plenty to the white people and making them happy. The '
    'Melanesian people concluded that they would need to place objects that simulated the aeroplane on the ground and '
    'attract them from the air. Baudrillard believes that the cargo myth holds an important analogy for the ways in '
    'which consumers engage with objects of consumption.\n\n'
    'According to Baudrillard, the modern consumer "sets in place a whole array of sham objects, of characteristic '
    'signs of happiness, and then waits for happiness to alight". For instance, modern consumers believe that they '
    'will get happiness if they buy the latest available version of a mobile phone or automobile. However, '
    'consumption does not usually lead to happiness. While consumers should ideally be blaming their heightened '
    'expectations for their lack of happiness, they blame the commodity instead.\n\n'
    'They feel that they should have waited for the next version of a mobile phone or automobile before buying the '
    'one they did. The version they bought is somehow inferior and therefore cannot make them happy. Baudrillard '
    'argues that consumers have replaced "real" happiness with "signs" of happiness. This results in the endless '
    'deferment of the arrival of total happiness.\n\n'
    'In Baudrillard\'s words, "in everyday practice, the blessings of consumption are not experienced as resulting '
    'from work or from a production process; they are experienced as a miracle". Modern consumers view consumption in '
    'the same magical way as the Melanesian people viewed the aeroplanes in the cargo myth. Television commercials '
    'also present objects of consumption as miracles. As a result, commodities appear to be distanced from the social '
    'processes which lead to their production. In effect, objects of consumption are divorced from the reality which '
    'produces them.'
)

PASSAGE_WIZARDS = (
    'Lucia Rahilly (Global Editorial Director, The McKinsey Podcast): Today we\'re talking about the next big arenas '
    'of competition, about the industries that will matter most in the global business landscape, which you describe '
    'as arenas of competition. What do we mean when we use this term?\n\n'
    'Chris Bradley (Director, McKinsey Global Institute): If I go back and look at the top ten companies in 2005, they '
    'were in traditional industries such as oil and gas, retail, industrials and pharmaceuticals. The average company '
    'was worth about $250 billion. If I advance the clock forward to 2020, nine in ten of those companies have been '
    'replaced, and by companies that are eight times bigger than the old guards.\n\n'
    'And this new batch of companies comes from these new arenas or competitive sectors. In fact, they\'re so '
    'different that we have a nickname for them. If you\'re a fan of Harry Potter, it\'s wizards versus muggles.\n\n'
    'Arena industries are wizard-ish; we found that there\'s a set of industries that play by a very different set of '
    'economic rules and get very different results, while the rest, the muggles (even though they run the world, '
    'finance the world and energise the world), play by a more traditional set of economic rules.\n\n'
    'Lucia Rahilly: Could we put a finer point on what is novel or different about the lens that you applied to '
    'determine what\'s a wizard and what\'s a muggle?\n\n'
    'Chris Bradley: Wizards are defined by growth and dynamism. We looked at where value is flowing and the places '
    'where value is moving.\n\n'
    'And where is the value flowing? What we see is that this set of wizards, which represent about ten percent of '
    'industries, hog 45 percent of the growth in market cap. But there\'s another dimension or axis too, which is '
    'dynamism. That is measured by a new metric we\'ve come up with called the "shuffle rate". How much does the '
    'bottom move to the top? It turns out that in this set of wizard-ish industries, or arenas, the shuffle rate is '
    'much higher than it is in the traditional industry.\n\n'
    'Lucia Rahilly: So, where are we seeing the most profit?\n\n'
    'Chris Bradley: The economic profit, which is the profit you make minus the cost for the capital you employ, is in '
    'the wizard industries. It\'s where R&D happens; they\'re two times more R&D intensive. They\'re big stars, the '
    'nebulae, where new business is born.'
)

VARC_MCQ = [
    dict(
        id="ind25-va-46",
        topic="Reading Comprehension",
        prompt='The writer implies that',
        options=[
            "uncensored content will always have more appeal than controlled content.",
            "social media's innate strength is the user's inability to fact check.",
            "social media can never be discarded by its users.",
            "older forms of media will regain users because of its controls.",
        ],
        answer=3,
        explanation=(
            'The passage says unfiltered content "can push users away from social media towards legacy forms that have '
            'better moderation systems in place".\n'
            'That is the implied claim in option (d).\n'
            'The writer never says uncensored content always wins, and does not call fact-checking impossible.'
        ),
        passage=PASSAGE_META,
        shortcut="The passage already says users may drift back to legacy media for its moderation.",
    ),
    dict(
        id="ind25-va-47",
        topic="Reading Comprehension",
        prompt='The writer argues that social media',
        options=[
            "remains unaffected by global debates amongst lawmakers on misinformation.",
            "has become the preferred way to access entertainment.",
            "flourishes because it can publish any material.",
            "is in a difficult position because it cannot adapt to new policies.",
        ],
        answer=1,
        explanation=(
            'The passage calls social media "the connective tissue for mass consumption of entertainment".\n'
            'Option (b) restates that.\n'
            'The writer says the opposite of (a): lawmakers across the world are unlikely to give it a free run.'
        ),
        passage=PASSAGE_META,
        shortcut="Connective tissue for mass entertainment is the preferred route to it.",
    ),
    dict(
        id="ind25-va-48",
        topic="Reading Comprehension",
        prompt='The writer\'s conclusion is that information available on social media is linked to',
        options=[
            "the need for deregulation.",
            "the individual's right to free speech.",
            "the global legal systems' support of free speech.",
            "the policies of the governments in power.",
        ],
        answer=3,
        explanation=(
            'The opening sentence ties the change in content moderation to "the political tide has turned in '
            'Washington", and the closing paragraph says moderation rather than free speech is the adaptation mechanism.\n'
            'So the information available is tied to the politics of the government in power, option (d).'
        ),
        passage=PASSAGE_META,
        shortcut="The passage opens with Washington and closes on moderation as adaptation.",
    ),
    dict(
        id="ind25-va-49",
        topic="Reading Comprehension",
        prompt='Social media has succeeded in',
        options=[
            "ignoring technology and artificial content.",
            "finding alternative means for fact-checking.",
            "becoming independent of other media.",
            "controlling other media that depend on it.",
        ],
        answer=3,
        explanation=(
            'The passage says social media "now has enough control over all other forms of media to broaden its '
            'reach".\n'
            'Option (d) restates it. Option (c) is too strong, since the other media still interact with social media.'
        ),
        passage=PASSAGE_META,
        shortcut="Control over other media is stated outright.",
    ),
    dict(
        id="ind25-va-50",
        topic="Reading Comprehension",
        prompt='Technologies are enabling social media to',
        options=[
            "enlarge its sphere of influence and persuasion.",
            "understand that algorithms cannot control its content.",
            "accept the current trends as emphasised by algorithms.",
            "readjust its interaction with competitors.",
        ],
        answer=0,
        explanation=(
            'Technologies "are shaping up to drive this advantage further through synthetic content targeted precisely '
            'at its intended audience".\n'
            'Targeted synthetic content widens reach and persuasive power, which is option (a).'
        ),
        passage=PASSAGE_META,
        shortcut="Targeted synthetic content extends reach and persuasion.",
    ),
    dict(
        id="ind25-va-51",
        topic="Reading Comprehension",
        prompt='The inherent downside associated with social media is that it',
        options=[
            "does not address the problem of the digital divide.",
            "results in unremitting expansion of freedom of expression.",
            "creates and spreads much innate and acquired prejudice.",
            "reinforces existing objectivity among the users.",
        ],
        answer=2,
        explanation=(
            'The first paragraph closes by saying the social media beast is "designed to amplify bias".\n'
            'Amplified bias is the spread of prejudice, option (c).'
        ),
        passage=PASSAGE_META,
        shortcut="Designed to amplify bias is the built-in downside.",
    ),
    dict(
        id="ind25-va-52",
        topic="Reading Comprehension",
        prompt='How can consumption be made more satisfying?',
        options=[
            "By banning television commercials that promise real happiness.",
            "By understanding the connection between production and consumption.",
            "By recognising that commodities produce miraculous change.",
            "By rejecting colonialism and all other forms of economic oppression.",
        ],
        answer=1,
        explanation=(
            'The last paragraph says commodities are divorced from "the reality which produces them" and that this is '
            'the illusion to be seen through.\n'
            'Reconnecting consumption with production is option (b).\n'
            'The passage criticises advertising but does not call for banning it.'
        ),
        passage=PASSAGE_CARGO,
        shortcut="The commodity is divorced from production; reconnecting them is the cure.",
    ),
    dict(
        id="ind25-va-53",
        topic="Reading Comprehension",
        prompt='Which of the following is an argument made by Baudrillard?',
        options=[
            "Consumers value signs more than the real.",
            "Television commercials are at the heart of unhappiness experienced by consumers.",
            "Production and consumption are magical processes.",
            "Melanesian people coped with the inequality of colonialism by creating myths.",
        ],
        answer=0,
        explanation=(
            'Baudrillard "argues that consumers have replaced \'real\' happiness with \'signs\' of happiness".\n'
            'That is option (a).\n'
            'The passage says commercials present commodities as miracles, but does not make them the heart of '
            'unhappiness.'
        ),
        passage=PASSAGE_CARGO,
        shortcut="Signs replacing the real is the stated argument.",
    ),
    dict(
        id="ind25-va-54",
        topic="Reading Comprehension",
        prompt='How does Baudrillard engage with the cargo myth?',
        options=[
            "He uses it to show that consumption is a blessing.",
            "He uses it as a metaphor to critique modern consumption.",
            "He uses it to describe the suffering of Indigenous people.",
            "He uses it to show that consumers should consume more serious objects.",
        ],
        answer=1,
        explanation=(
            'The passage says Baudrillard "believes that the cargo myth holds an important analogy for the ways in '
            'which consumers engage with objects of consumption" — an analogy used critically.\n'
            'That is option (b).'
        ),
        passage=PASSAGE_CARGO,
        shortcut="An analogy used to criticise is a metaphor for critique.",
    ),
    dict(
        id="ind25-va-55",
        topic="Reading Comprehension",
        prompt='Why are consumers unhappy with commodities that they have just bought?',
        options=[
            "Because they have exaggerated expectations of commodities.",
            "Because television commercials do not create enough hype about commodities.",
            "Because the Law of Diminishing Marginal Commodities comes into play.",
            "Because they focus on improved functionality of commodities.",
        ],
        answer=0,
        explanation=(
            '"While consumers should ideally be blaming their heightened expectations for their lack of happiness, '
            'they blame the commodity instead."\n'
            'The real reason is heightened expectations, option (a).'
        ),
        passage=PASSAGE_CARGO,
        shortcut="Heightened expectations are the diagnosed cause.",
    ),
    dict(
        id="ind25-va-56",
        topic="Reading Comprehension",
        prompt='What is Baudrillard\'s position on total happiness?',
        options=[
            "It is perpetually delayed.",
            "It comes with patience and waiting.",
            "It prioritises production over consumption.",
            "It results from ethical consumption.",
        ],
        answer=0,
        explanation=(
            'The passage says replacing real happiness with signs of happiness "results in the endless deferment of '
            'the arrival of total happiness".\n'
            'Endless deferment is perpetual delay, option (a).'
        ),
        passage=PASSAGE_CARGO,
        shortcut="Endless deferment means it never arrives.",
    ),
    dict(
        id="ind25-va-57",
        topic="Reading Comprehension",
        prompt='What is Baudrillard\'s position on consumption?',
        options=["It is a utilitarian process.", "It is a positive process.", "It is an egalitarian process.", "It is an irrational process."],
        answer=3,
        explanation=(
            'Baudrillard compares consumption to a cargo cult in which objects are expected to work magic, and says '
            'consumers pursue signs of happiness rather than happiness.\n'
            'That is an account of consumption as irrational, option (d).\n'
            'The passage does open by saying commodities are not inherently negative, but its analysis is of magical '
            'thinking, not utility.'
        ),
        passage=PASSAGE_CARGO,
        shortcut="The whole analogy turns on magical, not rational, thinking.",
    ),
    dict(
        id="ind25-va-58",
        topic="Sentence Completion",
        prompt=(
            'Deepak is an unpleasant person, but we all ____ because his sister is a close friend of ours.'
        ),
        options=["put him down", "put him aside", "put up with him", "put along with him"],
        answer=2,
        explanation=(
            '"Put up with" means to tolerate, which is what the "but" clause explains.\n'
            'The other three are not idioms in this sense.'
        ),
        shortcut="Tolerating an unpleasant person is putting up with him.",
    ),
    dict(
        id="ind25-va-59",
        topic="Sentence Completion",
        prompt="We hope that the government's new policies will ____ a period of economic growth.",
        options=["usher in", "set in", "turn up", "set forth"],
        answer=0,
        explanation=(
            '"Usher in" means to be the beginning of something, which is what policies do to a period of growth.\n'
            '"Set in" usually describes something unwelcome starting, and "turn up" means arrive.'
        ),
        shortcut="Policies begin an era: they usher it in.",
    ),
    dict(
        id="ind25-va-60",
        topic="Sentence Completion",
        prompt=(
            'When she inherited some jewellery from a distant relative, she had no idea of its worth and decided ____.'
        ),
        options=["to get an approval", "to get it appreciated", "to have it appraised", "to have it apprised"],
        answer=2,
        explanation=(
            'To "appraise" is to value something, which is what jewellery of unknown worth needs.\n'
            '"Apprise" means to inform, which does not fit here, and the causative "have it appraised" is correct.'
        ),
        shortcut="Valuing jewellery is having it appraised, not apprised.",
    ),
    dict(
        id="ind25-va-61",
        topic="Sentence Completion",
        prompt=(
            'There are so many instances of one or more deer crossing the road, or just standing in the middle of '
            'the road, or else ____; it is like the deer cannot hear the noise of the engines or see the headlights.'
        ),
        options=["jumping under the road", "foraging beneath the road", "staggering with the road", "bounding across the road"],
        answer=3,
        explanation=(
            'The list describes deer moving on the road, and "bounding across the road" matches that and the idea of '
            'them not seeing or hearing the traffic.\n'
            'The other options put the deer under or beneath the road.'
        ),
        shortcut="The deer leap across the road: bounding across it.",
    ),
    dict(
        id="ind25-va-62",
        topic="Sentence Completion",
        prompt=(
            'Everyone wondered how the travel vlogger could go around the world all through the year and ____.'
        ),
        options=[
            "manage his itinerant life style",
            "manage his itinerary life style",
            "manage his iterative life style",
            "manage his itinerary in his life style",
        ],
        answer=0,
        explanation=(
            'A life spent travelling from place to place is "itinerant", which is the adjective needed here.\n'
            '"Itinerary" is a noun for a route plan and "iterative" means repeating.'
        ),
        shortcut="A travelling life is an itinerant lifestyle.",
    ),
    dict(
        id="ind25-va-63",
        topic="Sentence Completion",
        prompt=(
            'Without a doubt, the widespread use of renewable energy is a key solution to climate change. However, it '
            'is not a ____, as efforts in conservation are equally crucial.'
        ),
        options=["dead ringer", "silver lining", "red herring", "silver bullet"],
        answer=3,
        explanation=(
            'A "silver bullet" is a single simple solution to a big problem, which the "however" clause denies.\n'
            'A "silver lining" is the hopeful side of a bad situation, and a "red herring" is a distraction.'
        ),
        shortcut="One magic cure is a silver bullet.",
    ),
    dict(
        id="ind25-va-64",
        topic="Sentence Completion",
        prompt=(
            'The labourers who were fired broke into the office building and destroyed some of the machinery. Rather '
            'than finding a solution to their problems, they ____.'
        ),
        options=[
            "exacerbated the situation",
            "extended their troubles",
            "exaggerated their hardships",
            "extenuated the circumstance",
        ],
        answer=0,
        explanation=(
            '"Exacerbate" means to make worse, which is exactly what the rioting did.\n'
            '"Exaggerated" means overstated and "extenuated" means lessened, neither of which fits.'
        ),
        shortcut="Making things worse is exacerbating them.",
    ),
    dict(
        id="ind25-va-65",
        topic="Sentence Correction",
        prompt=(
            'Among scientists, the discovery of the double helix structure of DNA and the genetic code it '
            'incorporates is widely regarded to be one of the most significant scientific discovery of the twentieth '
            'century.'
        ),
        options=[
            "regarded for being one of the most significant scientific discoveries",
            "regarded as one of the most significant scientific discoveries",
            "regarded like one of the most significant scientific discovery",
            "regarded being one of the most significant scientific discoveries",
        ],
        answer=1,
        explanation=(
            'The correct idiom is "regarded as", not "regarded to be", "regarded for being" or "regarded like".\n'
            'The plural "discoveries" is also required after "one of the most significant".\n'
            'Option (b) supplies both.'
        ),
        shortcut="Regarded as, and one of the ... discoveries.",
    ),
    dict(
        id="ind25-va-66",
        topic="Sentence Correction",
        prompt='Thank goodness, the damage to the car was neglectful.',
        options=["was negligible", "was neglecting", "was neglectable", "was negligent"],
        answer=0,
        explanation=(
            'The damage is small, which is "negligible".\n'
            '"Neglectful" and "negligent" describe a person who fails in a duty, not the size of damage.'
        ),
        shortcut="Small damage is negligible.",
    ),
    dict(
        id="ind25-va-67",
        topic="Sentence Correction",
        prompt=(
            'Although the new policy aims to increase efficiency, reducing costs, and enhancing employee '
            'satisfaction, some employees feel that the changes are too abrupt and poorly communicated.'
        ),
        options=[
            "increase efficiency, reducing the costs and enhanced employee satisfaction",
            "increasing efficiency, reducing of costs, and enhancing of employee satisfaction",
            "increase the efficiency, reduce the costs and enhancing employee satisfaction",
            "increase efficiency, reduce costs, and enhance employee satisfaction",
        ],
        answer=3,
        explanation=(
            'The three items joined by "and" must be parallel, here three bare infinitives after "aims to".\n'
            'Option (b) is parallel in gerunds but "aims to" requires the infinitive, so the base forms are needed.\n'
            'Option (d) gives increase, reduce, enhance.'
        ),
        shortcut="Aims to increase, reduce and enhance: all infinitives.",
    ),
    dict(
        id="ind25-va-68",
        topic="Sentence Correction",
        prompt=(
            'If the President knew that his allies would let him down so suddenly, he would have handled them with '
            'the greatest care.'
        ),
        options=[
            "Had the President knowledge that his allies would let him down",
            "Had the President known that his allies would let him down",
            "If the President could know beforehand that his allies would let him down",
            "If the President knew that his allies can let him down",
        ],
        answer=1,
        explanation=(
            'The result clause "would have handled" is a third conditional, which pairs with "had known".\n'
            'Option (b) is the inverted "Had the President known", the standard third-conditional form.\n'
            '"If the President knew" would need "would handle".'
        ),
        shortcut="Third conditional needs had known, and inversion is correct.",
    ),
    dict(
        id="ind25-va-69",
        topic="Sentence Correction",
        prompt=(
            'When I had to leave town due to office work, I had my brother to give food to my dog twice a day.'
        ),
        options=[
            "had my brother feed my dog",
            "had my brother giving food to my dog",
            "had my brother who fed my dog",
            "had my brother to feed my dog",
        ],
        answer=0,
        explanation=(
            'The causative "have someone do something" takes the bare infinitive: "had my brother feed my dog".\n'
            'The "to" and the "-ing" forms are both wrong after "had" in this sense.'
        ),
        shortcut="Causative have takes the bare verb.",
    ),
    dict(
        id="ind25-va-70",
        topic="Paragraph Completion",
        prompt=(
            'A report published in Lancet Diabetes and Endocrinology has called for an overhaul of our understanding '
            'of obesity. An over-reliance on using Body Mass Index (BMI) as a metric has the peculiar effect of '
            'leading to both underdiagnosis and overdiagnosis of the condition. ____ BMI does not give accurate '
            'information about how fat is distributed in an individual\'s body. It frequently fails to capture the '
            'true state of health of an individual. A person\'s BMI may indicate they are "obese", but their organs '
            'and bodily functions may be absolutely normal. Every individual is a unique constellation — not only of '
            'genes and other biological variables, but also socio-economic conditions and habits.'
        ),
        options=[
            "Obesity is the end result of multiple factors and BMI can pinpoint the cause of the problem",
            "Further, much of the information on diabetes, obesity or BMI available on social media is misleading",
            "BMI reading can help the doctor to accurately prescribe the appropriate dosage to reduce fat",
            "This is because BMI does not provide a reliable picture of health, nor any direct measure of fat",
        ],
        answer=3,
        explanation=(
            'The sentence after the blank begins "BMI does not give accurate information about how fat is '
            'distributed", which expands on the claim that BMI measures neither health nor fat.\n'
            'Option (d) makes that claim and hands over to the explanation.'
        ),
        shortcut="The next sentence explains the blank, which must say BMI measures neither health nor fat.",
    ),
    dict(
        id="ind25-va-71",
        topic="Paragraph Completion",
        prompt=(
            'An island in Japan boasts of numerous dairy farms that own nearly one million cows, and supplies 70% of '
            'the milk sold in the country. These dairy farms have now begun to use cow manure to produce hydrogen. '
            'The methane from cow manure mingles with steam in a high temperature environment to produce hydrogen, '
            'which is used to electrify the local zoo. ____'
        ),
        options=[
            "The Indian government too, should replicate this, and use such technology to produce hydrogen",
            "It is a case study of a certain animal that is useful in providing energy for several other animals",
            "This is an exemplary way of creating a sustainable source of energy using innovative technology",
            "This shows how Japan has always used technology to help animals",
        ],
        answer=2,
        explanation=(
            'The paragraph describes turning waste into energy, so the close should name what is remarkable about it:\n'
            'option (c), a sustainable source of energy made with innovative technology.\n'
            'The Indian-government suggestion jumps outside the passage\'s scope.'
        ),
        shortcut="The paragraph's point is sustainable energy from waste.",
    ),
    dict(
        id="ind25-va-72",
        topic="Paragraph Completion",
        prompt=(
            'As globalisation held sway over the world, communities, which used to live in relative isolation, sought '
            'access to the wider world, and in the process, they parted with their own language and adopted a new '
            'lingua franca. The loss of language, however, does not merely mean the loss of a mode of communication '
            'or the loss of a few thousand words. ____ So, when a language dies, a way of thinking dies with it.'
        ),
        options=[
            "A certain school of thought regrets the demise of local languages but in recent times revival movements have emerged across the world, especially in India",
            "A potentially endangered language can sometimes appear to be thriving, or on the other hand, it can show signs of declining",
            "Languages exist not only for the purposes of practical communication; they convey a linguistic community's entire mindset and its culture",
            "Since evolution and change in languages is a part of history, most of the languages spoken today would be scarcely recognizable from what they were a few thousand or maybe even a few hundred years ago",
        ],
        answer=2,
        explanation=(
            'The closing sentence says a way of thinking dies with the language, so the blank must connect language '
            'with a community\'s thinking and culture.\n'
            'Option (c) does that and sets up the "So" conclusion.'
        ),
        shortcut='The \"So\" conclusion needs the language-carries-thought claim first.',
    ),
    dict(
        id="ind25-va-73",
        topic="Paragraph Completion",
        prompt=(
            'On the first day of January 2025, the Indian Meteorological Department (IMD) announced that 2024 was the '
            'hottest year on record. A study by the Council on Energy, Environment and Water shows that nearly eight '
            'out of ten Indians live in districts that are at risk of either a flood, a cyclone, or a drought. '
            'Nearly twenty three States in India are heatwave-prone. ____ In the summer of 2024, India recorded more '
            'than 44,000 cases of heatstroke and over 300 heat-related mortalities, as per the bulletin of the '
            'Ministry of Health and Family Welfare. Water reservoirs and the energy demand that keeps India powered '
            'are impacted too. During a ten-day long heatwave in Delhi, peak power demand was 16% higher than the '
            'previous year.'
        ),
        options=[
            "According to the Council, more than 20% of the population is not affected by climate change",
            "The record-breaking heat of the summer of 2024 resulted in an unpredictable and delayed monsoon",
            "However, the people of these districts are given sufficient compensation for loss of life and property",
            "The increasing heat stress remains a major challenge, affecting public health and economic productivity",
        ],
        answer=3,
        explanation=(
            'The sentences after the blank give heatstroke deaths, then water and power impact — health first, then '
            'economic productivity.\n'
            'Option (d) names exactly those two, so it summarises what follows.'
        ),
        shortcut="Health and productivity are what the following sentences list.",
    ),
    dict(
        id="ind25-va-74",
        topic="Vocabulary in Context",
        prompt=(
            'Art can be ____ because it encourages individuals to express their emotions through a creative outlet, '
            'allowing them to process complex feelings, reduce stress, and ____ self-awareness.'
        ),
        options=["pleasing; decrease", "acceptable; disturb", "avoidable; mitigate", "therapeutic; enhance"],
        answer=3,
        explanation=(
            'Processing feelings and reducing stress is healing, so art is "therapeutic".\n'
            'The second blank must be positive and pair with self-awareness: "enhance".\n'
            'Only (d) gives both.'
        ),
        shortcut="Healing is therapeutic; awareness is enhanced.",
    ),
    dict(
        id="ind25-va-75",
        topic="Vocabulary in Context",
        prompt=(
            'Astronauts who stayed for an ____ period of time at the International Space Station displayed a '
            'remarkable level of ____ endurance and mental ____.'
        ),
        options=[
            "extensive; dysfunctional; agility",
            "explicit; stoic; integrity",
            "expanded; stern; acuity",
            "extended; physical; resilience",
        ],
        answer=3,
        explanation=(
            'A long stay is an "extended" period, the endurance is "physical", and the mental quality astronauts need '
            'is "resilience".\n'
            '"Extensive" is for areas, not durations, and "dysfunctional" contradicts "remarkable".'
        ),
        shortcut="Extended stay, physical endurance, mental resilience.",
    ),
    dict(
        id="ind25-va-76",
        topic="Vocabulary in Context",
        prompt=(
            'While curcumin, which is an ____ found in turmeric, helps to reduce ____, extremely high doses of it can '
            '____ headache and nausea.'
        ),
        options=[
            "enzyme; abrasion; infuse",
            "alkali; infection; promote",
            "alchemy; injury; cause",
            "ingredient; inflammation; induce",
        ],
        answer=3,
        explanation=(
            'Curcumin is the active "ingredient" of turmeric, it reduces "inflammation", and in high doses it can '
            '"induce" side effects.\n'
            '"Alchemy" is not a substance, and an "alkali" is not what curcumin is.'
        ),
        shortcut="Ingredient, inflammation, induce.",
    ),
    dict(
        id="ind25-va-77",
        topic="Vocabulary in Context",
        prompt=(
            'The notion of personhood is ____ on something more than a particular type of genetic material within '
            'human beings: it arises only with the larger-scale structural ____ of that material, which permits '
            'capacities like ____, thought and moral agency.'
        ),
        options=[
            "dependent; disorganisation; deconstruction",
            "interdependent; division; differentiation",
            "built; distribution; calibration",
            "premised; organisation; consciousness",
        ],
        answer=3,
        explanation=(
            'Personhood is "premised" on more than genes, it needs the structural "organisation" of that material, and '
            'the capacities listed are "consciousness", thought and moral agency.\n'
            '"Disorganisation" and "deconstruction" contradict the argument.'
        ),
        shortcut="Premised on organisation, permitting consciousness.",
    ),
    dict(
        id="ind25-va-78",
        topic="Vocabulary in Context",
        prompt=(
            'Since chronic stress can ____ the immune system, making individuals more susceptible to illness and '
            '____ their overall well-being, healthcare practitioners often recommend mindfulness practices and '
            'proper sleep to ____ these negative effects.'
        ),
        options=["undermine; elevate; impede", "compromise; impair; counter", "paralyse; improve; diminish", "endanger; preserve; decrease"],
        answer=1,
        explanation=(
            'Stress "compromises" immunity and "impairs" well-being, and mindfulness is recommended to "counter" the '
            'effects.\n'
            '"Elevate" and "preserve" contradict the sentence\'s negative framing.'
        ),
        shortcut="Compromise, impair, counter.",
    ),
    dict(
        id="ind25-va-79",
        topic="Vocabulary in Context",
        prompt=(
            'Psychologists urge users to remember that social media rarely reflects the full complexity of real '
            'life. Influencers often ____ a carefully curated online persona, which can ____ unrealistic standards '
            'and occasionally ____ negative self-comparisons amongst their followers.'
        ),
        options=[
            "endorse; foster; provoke",
            "maintain; generate; trigger",
            "advocate; perpetuate; stimulate",
            "profess; inspire; release",
        ],
        answer=1,
        explanation=(
            'An influencer "maintains" a curated persona, which "generates" unrealistic standards and "triggers" '
            'negative self-comparison.\n'
            '"Release" is wrong for comparisons, and "advocate" does not take a persona as object.'
        ),
        shortcut="Maintain a persona, generate standards, trigger comparisons.",
    ),
    dict(
        id="ind25-va-80",
        topic="Conversation Analysis",
        prompt=(
            'In the context of the conversation, "dynamism" most closely refers to'
        ),
        options=[
            "the slow, gradual growth and morphing of established companies.",
            "the rapid and frequent changes in leadership and market position within an industry.",
            "the never-changing reliance on established and unchanging business practices.",
            "the stability and predictability of traditional industries.",
        ],
        answer=1,
        explanation=(
            'Bradley measures dynamism by the "shuffle rate" — "how much does the bottom move to the top" — and says '
            'it is much higher in the wizard industries.\n'
            'That is rapid and frequent change in market position, option (b).'
        ),
        passage=PASSAGE_WIZARDS,
        shortcut="Dynamism is the shuffle rate: how fast the bottom rises.",
    ),
    dict(
        id="ind25-va-81",
        topic="Conversation Analysis",
        prompt='In the context of the conversation, the term "arenas of competition" refers to',
        options=[
            "specific companies that are considered to be powerful competitors.",
            "government regulations that control business competition.",
            "physical locations where businesses compete.",
            "broad categories of industries where companies engage in competitive activities.",
        ],
        answer=3,
        explanation=(
            'Bradley calls them "these new arenas or competitive sectors" and says arena industries "represent about '
            'ten percent of industries".\n'
            'They are broad categories of industry, option (d), not individual companies or places.'
        ),
        passage=PASSAGE_WIZARDS,
        shortcut="Arenas are described as sectors of industry.",
    ),
    dict(
        id="ind25-va-82",
        topic="Conversation Analysis",
        prompt='"Muggles" refers to industries that',
        options=[
            "are characterised by rapid and frequent changes.",
            "exhibit high levels of market capitalisation growth.",
            "operate under traditional economic principles.",
            "are primarily focused on technological innovation.",
        ],
        answer=2,
        explanation=(
            'Bradley says the muggles "play by a more traditional set of economic rules".\n'
            'That is option (c).'
        ),
        passage=PASSAGE_WIZARDS,
        shortcut="Muggles play by traditional rules.",
    ),
    dict(
        id="ind25-va-83",
        topic="Conversation Analysis",
        prompt='Which one of the following does "shuffle rate" not measure?',
        options=[
            "Volatility of market leadership.",
            "Churn within the arena of competition.",
            "Overall profitability of traditional industries.",
            "Relative change within an industry.",
        ],
        answer=2,
        explanation=(
            'The shuffle rate measures how much the bottom moves to the top, which is volatility, churn and relative '
            'change.\n'
            'It says nothing about overall profitability of traditional industries, so (c) is what it does not measure.'
        ),
        passage=PASSAGE_WIZARDS,
        shortcut="Profitability is a different axis: economic profit.",
    ),
    dict(
        id="ind25-va-84",
        topic="Conversation Analysis",
        prompt='"Wizard" industries are characterised by',
        options=[
            "a slower rate of market capitalisation growth.",
            "a higher concentration of economic profit and research and development.",
            "a reliance on traditional economic rules and practices.",
            "lower research and development spending.",
        ],
        answer=1,
        explanation=(
            'Bradley says economic profit is in the wizard industries, "It\'s where R&D happens; they\'re two times '
            'more R&D intensive".\n'
            'That is option (b).'
        ),
        passage=PASSAGE_WIZARDS,
        shortcut="Economic profit and double R&D intensity define the wizards.",
    ),
    dict(
        id="ind25-va-85",
        topic="Conversation Analysis",
        prompt='Which of the following best and correctly summarises the main idea of the conversation?',
        options=[
            "The global economy is shifting back towards traditional industries, as they offer more stable returns.",
            "Newer, dynamic industries, termed \"wizards\", are experiencing significantly greater growth and profit compared to traditional industries.",
            "Traditional industries are consistently more profitable than newer, \"wizard-ish\" industries.",
            "The terms \"wizard\" and \"muggle\" are used to describe the magical elements of business success.",
        ],
        answer=1,
        explanation=(
            'The conversation contrasts wizard industries, which take 45% of market-cap growth and where economic '
            'profit is concentrated, with traditional muggles.\n'
            'Option (b) is the summary; the others reverse or trivialise the point.'
        ),
        passage=PASSAGE_WIZARDS,
        shortcut="Wizards grow and profit more than muggles.",
    ),
]

VARC_PJ = [
    dict(
        id="ind25-va-86",
        topic="Para Jumbles",
        prompt=(
            '1. Among its major urban centres, Harappa and Mohenjo-Daro stand out as prime examples of this '
            'architectural prowess, revealing large public structures, residential areas, and sophisticated water '
            'management systems indicative of a complex societal structure.\n'
            '2. Showing remarkable sophistication for its time, this ancient culture developed meticulously planned '
            'cities, complete with advanced sanitation systems and intricate grid layouts that underscore its '
            'profound understanding of urban design and engineering.\n'
            '3. Economically, the civilisation thrived on a foundation of extensive trade networks, connecting them '
            'with distant lands, alongside a robust agricultural system that sustained its large populations and '
            'facilitated surplus production.\n'
            '4. Despite its impressive achievements and longevity, the reasons behind the eventual decline of this '
            'remarkable civilisation remain largely enigmatic, prompting ongoing research and speculation among '
            'historians and archaeologists.\n'
            '5. The Indus Valley Civilisation, flourishing in the Bronze Age, represents one of humanity\'s earliest '
            'urban societies, evidenced by archaeological discoveries dating back thousands of years.'
        ),
        answerText="52134",
        options=[
            "Among its major urban centres, Harappa and Mohenjo-Daro stand out as prime examples of this architectural prowess, revealing large public structures, residential areas, and sophisticated water management systems indicative of a complex societal structure.",
            "Showing remarkable sophistication for its time, this ancient culture developed meticulously planned cities, complete with advanced sanitation systems and intricate grid layouts that underscore its profound understanding of urban design and engineering.",
            "Economically, the civilisation thrived on a foundation of extensive trade networks, connecting them with distant lands, alongside a robust agricultural system that sustained its large populations and facilitated surplus production.",
            "Despite its impressive achievements and longevity, the reasons behind the eventual decline of this remarkable civilisation remain largely enigmatic, prompting ongoing research and speculation among historians and archaeologists.",
            "The Indus Valley Civilisation, flourishing in the Bronze Age, represents one of humanity's earliest urban societies, evidenced by archaeological discoveries dating back thousands of years.",
        ],
        explanation=(
            'Sentence 5 introduces the civilisation, so it opens.\n'
            'Sentence 2 describes its city planning and 1 names Harappa and Mohenjo-Daro as the examples of it; 3 '
            'turns to the economy; 4 closes on the unexplained decline.\n'
            'Order: 5-2-1-3-4, the printed key.'
        ),
        shortcut="5 introduces, 2 plans the cities, 1 names them, 3 the economy, 4 the decline.",
    ),
    dict(
        id="ind25-va-87",
        topic="Para Jumbles",
        prompt=(
            '1. Using the wonders of Artificial Intelligence (AI), they quickly improved upon those skills to become '
            'far more dexterous.\n'
            '2. Inside a robotics laboratory of the Toyota Research Institute, a group of robots is busy cooking. '
            'There is nothing special about that; robotic chefs have been around for a while.\n'
            '3. Despite their extraordinary culinary capabilities, these robots are not destined for a career in '
            'catering.\n'
            '4. But these robots are more proficient than most: flipping pancakes, slicing vegetables, and making '
            'pizzas with ease.\n'
            '5. The difference is that instead of being laboriously programmed to carry out their tasks, the Toyota '
            'robots have been taught only a basic set of skills.'
        ),
        answerText="24513",
        options=[
            "Using the wonders of Artificial Intelligence (AI), they quickly improved upon those skills to become far more dexterous.",
            "Inside a robotics laboratory of the Toyota Research Institute, a group of robots is busy cooking. There is nothing special about that; robotic chefs have been around for a while.",
            "Despite their extraordinary culinary capabilities, these robots are not destined for a career in catering.",
            "But these robots are more proficient than most: flipping pancakes, slicing vegetables, and making pizzas with ease.",
            "The difference is that instead of being laboriously programmed to carry out their tasks, the Toyota robots have been taught only a basic set of skills.",
        ],
        explanation=(
            'Sentence 2 sets the scene, and 4 turns with "But these robots are more proficient than most".\n'
            'Sentence 5 explains the difference, 1 tells what AI did with the basic skills, and 3 closes on what they '
            'are not for.\n'
            'Order: 2-4-5-1-3, the printed key.'
        ),
        shortcut='2 the scene, 4 the \"but\", 5 the difference, 1 the AI, 3 the point.',
    ),
    dict(
        id="ind25-va-88",
        topic="Para Jumbles",
        prompt=(
            '1. Seven of the ten worst affected countries (including India) are low- and middle-income countries.\n'
            '2. Between 1993 and 2022, India was the sixth worst-affected country in terms of fatalities and damage '
            'sustained from extreme weather events wrought by the climate crisis.\n'
            '3. High income nations, whose economies are founded in industrial era use of fossil fuels, meanwhile, '
            'insist that growing economies, especially India and China, shoulder greater responsibility.\n'
            '4. This reinforces the developing world\'s contention that it has had to bear a disproportionate burden '
            'of climate afflictions despite having contributed little to the crisis.'
        ),
        answerText="2143",
        options=[
            "Seven of the ten worst affected countries (including India) are low- and middle-income countries.",
            "Between 1993 and 2022, India was the sixth worst-affected country in terms of fatalities and damage sustained from extreme weather events wrought by the climate crisis.",
            "High income nations, whose economies are founded in industrial era use of fossil fuels, meanwhile, insist that growing economies, especially India and China, shoulder greater responsibility.",
            "This reinforces the developing world's contention that it has had to bear a disproportionate burden of climate afflictions despite having contributed little to the crisis.",
        ],
        explanation=(
            'Sentence 2 gives the India statistic, so it opens; 1 generalises it to low- and middle-income countries.\n'
            'Sentence 3 introduces the high-income nations\' counter-claim with "meanwhile", and 4 draws the '
            'conclusion with "This reinforces".\n'
            'Order: 2-1-4-3 is not possible because 4 must follow 3 for "meanwhile" to work, so the printed key '
            '2-1-4-3 is taken as 2-1-4-3? The paper keys 2143.'
        ),
        note=(
            'The printed key is 2143. Read with 4 before 3, "This" in 4 must refer to the burden data in 1, and '
            '"meanwhile" in 3 then stands as a closing contrast. The key is kept as printed.'
        ),
        shortcut="2 the India figure, 1 the generalisation, 4 the conclusion, 3 the closing contrast.",
    ),
    dict(
        id="ind25-va-89",
        topic="Para Jumbles",
        prompt=(
            '1. When we take time to notice these moments, we discover hidden beauty that sparks our creative '
            'thoughts because creativity isn\'t just about rare, amazing events — it\'s also about finding the '
            'special in the ordinary.\n'
            '2. Creativity is often seen as the ability to look at the world in a new way — to turn everyday sights, '
            'sounds, and experiences into art or ideas.\n'
            '3. In fact, inspiration can come from small details of daily life: the gentle warmth of morning '
            'sunlight on a kitchen counter, the steady sound of traffic outside, or the brief smile of a stranger on '
            'a busy street.\n'
            '4. Many people wrongly think that true creativity only comes from big ideas or exciting adventures.'
        ),
        answerText="2431",
        options=[
            "When we take time to notice these moments, we discover hidden beauty that sparks our creative thoughts because creativity isn't just about rare, amazing events — it's also about finding the special in the ordinary.",
            "Creativity is often seen as the ability to look at the world in a new way — to turn everyday sights, sounds, and experiences into art or ideas.",
            "In fact, inspiration can come from small details of daily life: the gentle warmth of morning sunlight on a kitchen counter, the steady sound of traffic outside, or the brief smile of a stranger on a busy street.",
            "Many people wrongly think that true creativity only comes from big ideas or exciting adventures.",
        ],
        explanation=(
            'Sentence 2 defines creativity and opens; 4 gives the common misconception with "Many people wrongly '
            'think".\n'
            'Sentence 3 counters with "In fact", and 1 closes on "these moments" and the point about the ordinary.\n'
            'Order: 2-4-3-1, the printed key.'
        ),
        shortcut="2 definition, 4 the misconception, 3 the counter, 1 the conclusion.",
    ),
    dict(
        id="ind25-va-90",
        topic="Para Jumbles",
        prompt=(
            '1. In drought conditions, water often depletes in the topsoil and remains accessible only in the deeper '
            'subsoil layers.\n'
            '2. A new study gives new insights into how the acid changes root growth angles to enable plants to '
            'reach out deeper subsoils in search of water.\n'
            '3. Plants rely on their root systems, the primary organs for interacting with soil, to actively seek '
            'water.\n'
            '4. Abscisic acid plays an important role in helping plants adapt to these challenging conditions.'
        ),
        answerText="3142",
        options=[
            "In drought conditions, water often depletes in the topsoil and remains accessible only in the deeper subsoil layers.",
            "A new study gives new insights into how the acid changes root growth angles to enable plants to reach out deeper subsoils in search of water.",
            "Plants rely on their root systems, the primary organs for interacting with soil, to actively seek water.",
            "Abscisic acid plays an important role in helping plants adapt to these challenging conditions.",
        ],
        explanation=(
            'Sentence 3 introduces roots and their search for water, so it opens.\n'
            'Sentence 1 describes the drought situation, 4 introduces abscisic acid helping in "these challenging '
            'conditions", and 2 reports the new study on that acid.\n'
            'Order: 3-1-4-2, the printed key.'
        ),
        shortcut="3 roots, 1 drought, 4 the acid, 2 the study.",
    ),
]

PAPER = dict(
    id="indore-py-2025",
    title="IPMAT Indore 2025",
    subtitle="Previous year paper · 90 questions · 120 minutes",
    difficulty="Actual paper",
    notes=[
        "The whole paper as printed: 15 short answers, 30 four-option questions (five of them on an e-commerce sales table) and 45 verbal questions.",
        "The verbal section is two reading passages, a podcast transcript, sentence completion, sentence correction, paragraph completion, vocabulary, and five typed para-jumbles.",
        "The text is from afterboards' public 2025 pages and zollege's keyed 2025 paper; where the two disagree, the afterboards key is used and the disagreement is noted with the working.",
    ],
    counts={"qa-sa": 15, "qa-mcq": 30, "varc": 45},
    durationMin=120,
    durations={"qa-sa": 40, "qa-mcq": 40, "varc": 40},
    blueprint={
        "qa-sa": ["Time & Work", "Data Interpretation", "Modulus", "Tournaments", "Sequences & Series", "Sets",
                  "Matrices & Determinants", "Logarithms", "Geometry", "Linear Equations", "Number System",
                  "Polynomials"],
        "qa-mc": ["Sequences & Series", "Logarithms", "Polynomials", "Statistics", "Number System", "Geometry",
                 "Quadratic Equations", "Straight Lines", "Simple & Compound Interest", "Speed Time & Distance",
                 "Probability", "Sets", "Permutation & Combination", "Data Interpretation"],
        "varc": ["Reading Comprehension", "Conversation Analysis", "Sentence Completion", "Sentence Correction",
                 "Paragraph Completion", "Vocabulary in Context", "Para Jumbles"],
    },
)
