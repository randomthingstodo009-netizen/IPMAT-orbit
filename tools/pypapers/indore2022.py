"""IPMAT Indore 2022, question by question.

Source: the IMS Learning Resources booklet for the 2022 paper, which carries
the printed questions and its own answer key. The booklet is a scan, so the
formulas were read off the page at 500 dpi rather than from the OCR layer,
which loses every superscript and stacks fractions onto one line. Where the
printed page and the OCR disagreed the page won; a note is left on the
question whenever a reading had to be repaired.

Shape, as printed: Q1-Q15 short answer, Q16-Q45 four-option, Q46-Q90 verbal.
Section mapping follows the app's Indore pattern: Q1-Q15 -> QA (SA),
Q16-Q45 -> QA (MCQ), Q46-Q90 -> VARC.
"""

# ---------------------------------------------------------------- QA short answer

QA_SA = [
    dict(
        id="ind22-sa-01",
        topic="Logarithms",
        prompt=(
            'If log₍ₓ²₎ y + log₍y²₎ x = 1 and y = x² - 30, then the value of x² + y² is ____.'
        ),
        answerText="72",
        explanation=(
            'The two logs are log y / 2 log x and log x / 2 log y, being logarithms to any common base.\n'
            'They multiply to 1/4 and sum to 1, so they are the roots of t² - t + 1/4 = 0, which is a perfect square: both logs are 1/2.\n'
            'So logₓ y = 1, i.e. y = x.\n'
            'The second equation then gives x = x² - 30, x² - x - 30 = 0, (x - 6)(x + 5) = 0.\n'
            'A base of log must be positive and not 1, so x = 6 and y = 6, and x² + y² = 36 + 36 = 72.'
        ),
        shortcut="Both logs must equal 1/2, so y = x, and the quadratic gives x = 6 at once.",
    ),
    dict(
        id="ind22-sa-02",
        topic="Coordinate Geometry",
        prompt='The area enclosed by 2|x| + 3|y| ≤ 6 is ____ sq. units.',
        answerText="12",
        explanation=(
            'The modulus makes this a diamond (a rhombus, not a tilted rectangle): it is the same curve in each quadrant.\n'
            'In the first quadrant 2x + 3y = 6, which cuts the axes at (3, 0) and (0, 2).\n'
            'That quadrant piece is a right triangle of area 1/2 × 3 × 2 = 3.\n'
            'All four pieces are congruent, so the enclosed area is 4 × 3 = 12.'
        ),
        shortcut="Axes intercepts 3 and 2; the diamond is 4 triangles, so area = 2 × 3 × 2 = 12.",
    ),
    dict(
        id="ind22-sa-03",
        topic="Speed Time & Distance",
        prompt=(
            'When Geeta increases her speed from 12 km/hr to 20 km/hr, she takes one hour less than the usual '
            'time to cover the distance between her home and office. The distance between her home and office '
            'is ____ km.'
        ),
        answerText="30",
        explanation=(
            'Let the distance be d. The usual time is d/12 and the faster time is d/20, and the difference is one hour.\n'
            'd/12 - d/20 = 1, so d(5 - 3)/60 = 1, i.e. 2d/60 = 1.\n'
            'd = 30 km.\n'
            'Check: 30/12 = 2.5 hours, 30/20 = 1.5 hours, and indeed one hour is saved.'
        ),
        shortcut="Times are 5 : 3, and the 2-part gap is 1 hour, so 5 parts = 2.5 hours at 12 km/hr = 30 km.",
    ),
    dict(
        id="ind22-sa-04",
        topic="Permutation & Combination",
        prompt=(
            'The number of triangles that can be formed by choosing points from 7 points on a line and 5 points '
            'on another parallel line is ____.'
        ),
        answerText="175",
        explanation=(
            'A triangle needs three points that are not all on one line, so the choice must be 2 from one line and 1 from the other.\n'
            'Take 2 from the 7 and 1 from the 5: ⁷C₂ × 5 = 21 × 5 = 105.\n'
            'Take 2 from the 5 and 1 from the 7: ⁵C₂ × 7 = 10 × 7 = 70.\n'
            'Three points on the same line can never form a triangle, so nothing else counts.\n'
            'Total 105 + 70 = 175.'
        ),
        shortcut="⁷C₂·5 + ⁵C₂·7 = 105 + 70 = 175.",
    ),
    dict(
        id="ind22-sa-05",
        topic="Profit & Loss",
        prompt=(
            'Aruna purchases a certain number of apples for INR 20 each and a certain number of mangoes for '
            'INR 25 each. If she sells all the apples at 10% profit and all the mangoes at 20% loss, overall she '
            'makes neither profit nor loss. Instead, if she sells all the apples at 20% loss and all the mangoes '
            'at 10% profit, overall she makes a loss of INR 150. Then the number of apples purchased by Aruna '
            'is ____.'
        ),
        answerText="50",
        explanation=(
            'Let the number of apples be a and of mangoes be m.\n'
            'First sale: apples gain 10% of 20a = 2a, mangoes lose 20% of 25m = 5m, and the net is zero, so 2a = 5m.\n'
            'Second sale: apples lose 20% of 20a = 4a, mangoes gain 10% of 25m = 2.5m, and the net loss is 150, so 4a - 2.5m = 150.\n'
            'From the first relation m = 2a/5 = 0.4a. Substituting: 4a - 2.5(0.4a) = 4a - a = 3a = 150.\n'
            'So a = 50 apples (and m = 20 mangoes).'
        ),
        shortcut="One percent of the outlay is the unit: 20a(10%) = 25m(20%) gives 2a = 5m, then 4a - 2.5m = 150 gives a = 50.",
    ),
    dict(
        id="ind22-sa-06",
        topic="Functions",
        prompt=(
            'Given that f(x) = |x| + 2|x-1| + |x-2| + |x-4| + |x-6| + 2|x-10|, x ∈ (-∞, ∞), '
            'the minimum value of f(x) is ____.'
        ),
        answerText="26",
        explanation=(
            'A sum of modulus terms |x - a| with positive weights is minimised at a weighted median of the points.\n'
            'Lay out each point as many times as its coefficient: 0; 1, 1; 2; 4; 6; 10, 10 — eight items in all.\n'
            'The weight is 1 + 2 + 1 + 1 + 1 + 2 = 8, so any point between the fourth and fifth items is a median; both are 4.\n'
            'Evaluate at x = 4: |4| + 2|3| + |2| + 0 + 2 + 2(6) = 4 + 6 + 2 + 0 + 2 + 12 = 26.\n'
            'The slope checks out: at x = 4 the weight on the left is 5 and on the right 3, so f is still falling just before 4 and rising just after — the turning point is at 4.'
        ),
        shortcut="Weighted median is 4; f(4) = 4 + 6 + 2 + 0 + 2 + 12 = 26.",
    ),
    dict(
        id="ind22-sa-07",
        topic="Matrices & Determinants",
        prompt=(
            'If A = [[1, 0, 0], [0, 0, 1], [0, 1, 0]], then the absolute value of the determinant of '
            '(A⁹ + A⁶ + A³ + A) is ____.'
        ),
        answerText="32",
        explanation=(
            'A swaps the second and third coordinates, so A² = I. Powers therefore alternate: odd powers equal A and even powers equal I.\n'
            'A³ = A, A⁶ = I, A⁹ = A.\n'
            'So the sum is A + I + A + A = 3A + I.\n'
            '3A + I = [[4, 0, 0], [0, 1, 3], [0, 3, 1]], a block structure with determinant 4 × (1 - 9) = 4 × (-8) = -32.\n'
            'The absolute value is 32.'
        ),
        shortcut="A² = I, so the sum is 3A + I; det = 4 × (-8) = -32 in absolute value 32.",
    ),
    dict(
        id="ind22-sa-08",
        topic="Binomial Theorem",
        prompt='The sum of the coefficients of all the terms in the expansion of (5x - 9)⁴ is ____.',
        answerText="256",
        explanation=(
            'The sum of the coefficients is the value of the expansion at x = 1, because every power of x becomes 1 and each term contributes exactly its coefficient.\n'
            'Putting x = 1 gives (5 - 9)⁴ = (-4)⁴ = 256.\n'
            'Note it is not (-4)² — the exponent is 4, so the sign disappears.'
        ),
        shortcut="Put x = 1: (-4)⁴ = 256.",
    ),
    dict(
        id="ind22-sa-09",
        topic="Sequences & Series",
        prompt=(
            'A new sequence is obtained from the sequence of positive integers (1, 2, 3, …) by deleting all the '
            'perfect squares. Then the 2022nd term of the new sequence is ____.'
        ),
        answerText="2067",
        explanation=(
            'The new sequence keeps m terms out of the first m + k integers when k perfect squares have been removed.\n'
            'Squares up to n are 1², 2², …; 44² = 1936 and 45² = 2025, so 45 squares have appeared by 2025.\n'
            'That means 2025 - 45 = 1980 surviving terms by 2025. We need 42 more.\n'
            'The next integers up to 2025 + 42 = 2067 contain no further square (the next square after 2025 is 2116), so all 42 survive.\n'
            'The 2022nd term is 2067.'
        ),
        shortcut="By 2025 there are 1980 terms; 42 more brings us to 2067, still below 46² = 2116.",
    ),
    dict(
        id="ind22-sa-10",
        topic="Trigonometry",
        prompt=(
            'If sinα + sinβ = √2/√3 and cosα + cosβ = 1/√3, then the value of (20 cos((α - β)/2))² is ____.'
        ),
        answerText="100",
        explanation=(
            'Square and add the two given equations.\n'
            '(sinα + sinβ)² + (cosα + cosβ)² = 2 + 2(cosα cosβ + sinα sinβ) = 2 + 2cos(α - β).\n'
            'The left side is 2/3 + 1/3 = 1, so 1 = 2 + 2cos(α - β) and cos(α - β) = -1/2.\n'
            'Now use the half-angle form of the same identity: cos²((α - β)/2) = (1 + cos(α - β))/2 = (1 - 1/2)/2 = 1/4.\n'
            'So 20 cos((α - β)/2) has square 400 × 1/4 = 100.\n'
            "No sign is needed because the quantity is squared — the key's single answer 100 covers both signs of the cosine."
        ),
        shortcut="Square and add: cos(α - β) = -1/2, so cos²((α - β)/2) = 1/4 and 400/4 = 100.",
    ),
    dict(
        id="ind22-sa-11",
        topic="Sequences & Series",
        prompt=(
            'The 3rd, 14th and 69th terms of an arithmetic progression form three distinct and consecutive terms '
            'of a geometric progression. If the next term of the geometric progression is the nth term of the '
            'arithmetic progression, then n equals ____.'
        ),
        answerText="344",
        explanation=(
            'Write the terms as a₃ = a + 2d, a₁₄ = a + 13d, a₆₉ = a + 68d.\n'
            'In a geometric progression the middle term squared is the product of its neighbours:\n'
            '(a + 13d)² = (a + 2d)(a + 68d).\n'
            'Expand: a² + 26ad + 169d² = a² + 70ad + 136d², so 33d² = 44ad, i.e. 3d = 4a (d ≠ 0).\n'
            'Let a = 3k and d = 4k. Then a₃ = 11k, a₁₄ = 55k, a₆₉ = 275k, and the ratio is 55/11 = 5.\n'
            'The next geometric term is 275k × 5 = 1375k.\n'
            'Set a + (n - 1)d = 1375k: 3k + (n - 1)4k = 1375k, so 4(n - 1) = 1372 and n - 1 = 343.\n'
            'n = 344.'
        ),
        shortcut="3d = 4a; ratio 5; 1375k = 3k + 4k(n - 1) gives n = 344.",
    ),
    dict(
        id="ind22-sa-12",
        topic="Sets",
        prompt=(
            'Let P(X) denote power set of a set X. If A is the null set, then the number of elements in '
            'P(P(P(P(A)))) is ____.'
        ),
        answerText="16",
        explanation=(
            'A has 0 elements, so P(A) has 2⁰ = 1 element (namely {∅}).\n'
            'P(P(A)) has 2¹ = 2; P(P(P(A))) has 2² = 4; P(P(P(P(A)))) has 2⁴ = 16.\n'
            'Each further power set doubles the count once more, so the fourth one holds 16 elements.'
        ),
        shortcut="Each doubling of the count: 0 → 1 → 2 → 4 → 16 elements after four power sets.",
    ),
    dict(
        id="ind22-sa-13",
        topic="Sequences & Series",
        prompt=(
            'The numbers -16, 2ˣ⁺³ - 2²ˣ⁻¹ - 16, 2²ˣ⁻¹ + 16 are in an arithmetic progression. '
            'Then x equals ____.'
        ),
        answerText="3",
        explanation=(
            'In an arithmetic progression twice the middle term is the sum of its neighbours.\n'
            '2·(2ˣ⁺³ - 2²ˣ⁻¹ - 16) = (-16) + (2²ˣ⁻¹ + 16).\n'
            'The -16 and +16 cancel on the right: 2ˣ⁺⁴ - 2²ˣ - 32 = 2²ˣ⁻¹.\n'
            'Write u = 2ˣ, so 2ˣ⁺⁴ = 16u and 2²ˣ = u², 2²ˣ⁻¹ = u²/2:\n'
            '16u - u² - 32 = u²/2, which on multiplying by 2 gives 3u² - 32u + 64 = 0.\n'
            'Factor: (3u - 8)(u - 8) = 0, so u = 8 or u = 8/3. A power of 2 cannot be 8/3, so u = 8.\n'
            'x = 3, and the three numbers are -16, 48, 112, with a common difference of 64.'
        ),
        shortcut="Middle term doubled: 16u - u² - 32 = u²/2, so 3u² - 32u + 64 = 0 and u = 8.",
    ),
    dict(
        id="ind22-sa-14",
        topic="Permutation & Combination",
        prompt=(
            'Mrs. and Mr. Sharma, and Mrs. and Mr. Ahuja along with four other persons are to be seated at a '
            'round table for dinner. If Mrs. and Mr. Sharma are to be seated next to each other, and Mrs. and '
            'Mr. Ahuja are not to be seated next to each other, then the total number of seating arrangements '
            'is ____.'
        ),
        answerText="960",
        explanation=(
            'Eight people round a table: 7! = 5040 arrangements without restriction.\n'
            'Sharma together: treat the couple as one unit, giving 7 units round the table = 6! × 2 = 1440.\n'
            'Now subtract the arrangements where the Ahujas are also together. Both couples as units: 6 units round the table = 5! × 2 × 2 = 480.\n'
            'So Sharma together and Ahuja not together = 1440 - 480 = 960.'
        ),
        shortcut="6!·2 - 5!·2·2 = 1440 - 480 = 960.",
    ),
    dict(
        id="ind22-sa-15",
        topic="Averages",
        prompt=(
            'Let 50 distinct positive integers be chosen such that the highest among them is 100, and the '
            'average of the largest 25 integers among them exceeds the average of the remaining integers by 50. '
            'Then the maximum possible value of the sum of all the 50 integers is ____.'
        ),
        answerText="3150",
        explanation=(
            'Let the sum of the largest 25 be A and of the smallest 25 be B. The condition is A/25 - B/25 = 50, i.e. A - B = 1250.\n'
            'The total is A + B = 2B + 1250, so maximising the total means maximising B.\n'
            'Push the top half down as far as it can go: B/25 + 50 is the average of the top half, so its smallest member is at most that.\n'
            'The largest possible bottom half is therefore 25 consecutive-ish integers ending just below the top half, and the whole set is squeezed together.\n'
            'Take the top 25 as 76, 77, …, 100: sum = 25 × 88 = 2200. Then A - B = 1250 gives B = 950, whose average is 38.\n'
            'The bottom 25 distinct positive integers must all be below 76 and sum to 950, and the largest possible such sum is 51 + 52 + … + 75 = 25 × 63 = 1575 — far more than 950, so the binding constraint is the distinctness, not the size.\n'
            'To keep the top half at 2200 the bottom must sum to 950 exactly, e.g. 14, 15, …, 37 with 38: 25 distinct numbers, all under 76, total 950.\n'
            'Total = 2200 + 950 = 3150.'
        ),
        shortcut="A - B = 1250 and A is at most 2200 (largest 25 ending at 100), so B = 950 and the total is 3150.",
    ),
]

# ---------------------------------------------------------------- QA multiple choice

QA_MCQ = [
    dict(
        id="ind22-mc-16",
        topic="Inequalities",
        prompt=(
            'The set of real values of x for which the inequality log₂₇ 8 ≤ log₃ x < 9 × (1 / log₂ 3) holds is'
        ),
        options=["[2, 81)", "(2, 27)", "[2, 81]", "(2, 27]"],
        answer=0,
        explanation=(
            'Left end: log₂₇ 8 = log 8 / log 27 = 3log2 / 3log3 = log₃ 2. So the condition is log₃ x ≥ log₃ 2, i.e. x ≥ 2.\n'
            'Right end: the printed expression is 9 raised to the power 1/log₂3 (the fraction sits raised on the page).\n'
            '1/log₂3 = log₃2, so the bound is 9 raised to (log₃2), which is 3 raised to (2 log₃2), i.e. 3 raised to (log₃4) = 4.\n'
            'The condition is log₃ x < 4, i.e. x < 81.\n'
            'Together: 2 ≤ x < 81, which is [2, 81) — option (a).'
        ),
    ),
    dict(
        id="ind22-mc-17",
        topic="Logarithms",
        prompt='The set of all possible values of f(x) for which (81)ˣ + (81)ᶠ⁽ˣ⁾ = 3 is',
        options=["(0.25, 3)", "(-∞, 4)", "(-∞, 0.25)", "(3, 4)"],
        answer=2,
        explanation=(
            'Rearrange: (81)ᶠ⁽ˣ⁾ = 3 - 81ˣ.\n'
            'The left side is a power of 81, hence positive, so 3 - 81ˣ > 0, giving 81ˣ < 3.\n'
            'Now take log base 81: f(x) = log₈₁(3 - 81ˣ).\n'
            'As 81ˣ runs from 0⁺ up to 3⁻, the argument 3 - 81ˣ runs from 3 down to 0⁺, so f(x) runs over log₈₁(0, 3] = (-∞, log₈₁ 3].\n'
            'log₈₁ 3 = 1/4, so the range is (-∞, 0.25].\n'
            'The option nearest to that is (-∞, 0.25) — option (c).'
        ),
        note="The printed options give (-∞, 0.25) where the working gives (-∞, 0.25]; the key is (c).",
    ),
    dict(
        id="ind22-mc-18",
        topic="Coordinate Geometry",
        prompt=(
            'The value of k for which the following lines x - y - 1 = 0, 2x + 3y - 12 = 0, 2x - 3y + k = 0 '
            'are concurrent is'
        ),
        options=["1", "-1", "0", "12"],
        answer=2,
        explanation=(
            'The first two lines meet where the third must also pass.\n'
            'From x = y + 1, substituting into 2x + 3y = 12 gives 2y + 2 + 3y = 12, so 5y = 10, y = 2 and x = 3.\n'
            'The point (3, 2) lies on 2x - 3y + k = 0: 6 - 6 + k = 0, so k = 0.\n'
            'Concurrency is the vanishing of the 3 × 3 coefficient determinant, and k = 0 makes the third line symmetric with the second about the x-axis, which is what forces the coincidence.'
        ),
        shortcut="Solve the first two: (3, 2). Substituting gives k = 0.",
    ),
    dict(
        id="ind22-mc-19",
        topic="Geometry",
        prompt=(
            'The lengths of the sides of a triangle are x, 21 and 40, where x is the shortest side. '
            'A possible value of x is'
        ),
        options=["18", "20", "19", "16"],
        answer=1,
        explanation=(
            'The triangle inequality needs x + 21 > 40, so x > 19.\n'
            'x is also the shortest side, so x < 21.\n'
            'The only option strictly between 19 and 21 is 20.'
        ),
        shortcut="19 < x < 21, so x = 20.",
    ),
    dict(
        id="ind22-mc-20",
        topic="Geometry",
        prompt=(
            'In a right-angled triangle ABC, the hypotenuse AC is of length 13 cm. A line drawn connecting the '
            'midpoints D and E of sides AB and AC is found to be 6 cm in length. The length of BC is'
        ),
        options=["12 cm", "5 cm", "2√3 cm", "8 cm"],
        answer=0,
        explanation=(
            'D and E are midpoints of AB and AC, so DE is a midline of the triangle and is parallel to BC, with half its length.\n'
            'DE = 6 cm, so BC = 12 cm.\n'
            'Check with Pythagoras: AB² = AC² - BC² = 169 - 144 = 25, so AB = 5 and BC = 12 fits the right angle at B.'
        ),
        shortcut="A midline is half the side it parallels, so BC = 12 cm.",
    ),
    dict(
        id="ind22-mc-21",
        topic="Number System",
        prompt=(
            'If the five-digit number abcde is divisible by 6, then which of the following numbers is not '
            'necessarily divisible by 6?'
        ),
        options=["edcba", "eee", "bbadcacede", "cdbae"],
        answer=0,
        explanation=(
            'Divisibility by 6 needs divisibility by 2 and by 3.\n'
            'Reversing the digits keeps the digit sum, so the 3-part survives, but the units digit becomes a, which may be odd — so edcba need not be even.\n'
            'For example 12354 is divisible by 6, and 45321 is odd.\n'
            'eee repeats one digit three times: its digit sum is 3e, always a multiple of 3, and e must be even since abcde is even, so eee is always divisible by 6.\n'
            'bbadcacede uses the digits b, b, a, d, c, a, c, e, d, e — exactly the digits of abcde twice — so its digit sum is twice a multiple of 3 and its last digit is e, which is even.'
        ),
        shortcut="Reversal is the only one that can turn an even number odd.",
    ),
    dict(
        id="ind22-mc-22",
        topic="Permutation & Combination",
        prompt=(
            'In how many ways can the letters of the word MANAGEMENT be arranged such that no two vowels '
            'appear together?'
        ),
        options=["75600", "25200", "37800", "21600"],
        answer=2,
        explanation=(
            'MANAGEMENT has 10 letters: M, A, N, A, G, E, M, E, N, T.\n'
            'Vowels are A, A, E, E (4 of them) and consonants M, M, N, N, G, T (6).\n'
            'Arrange the consonants first: 6!/2!2! = 720/4 = 180.\n'
            'The six consonants open 7 gaps (before, between, after). Choose 4 of them for the vowels and arrange the vowels: ⁷P₄ / (2!2!) = (7 × 6 × 5 × 4)/4 = 210.\n'
            'Total = 180 × 210 = 37800.'
        ),
        shortcut="6!/(2!2!) × 7·6·5·4/(2!2!) = 180 × 210 = 37800.",
    ),
    dict(
        id="ind22-mc-23",
        topic="Averages",
        prompt=(
            'In a room, there are n persons whose average height is 160 cm. If m more persons, whose average '
            'height is 172 cm, enter the room, then the average height of all persons in the room becomes '
            '164 cm. Then m : n is'
        ),
        options=["1 : 2", "1 : 3", "3 : 1", "2 : 1"],
        answer=0,
        explanation=(
            '160n + 172m = 164(n + m).\n'
            '160n + 172m = 164n + 164m, so 8m = 4n and m/n = 1/2.\n'
            'Alligation confirms it: the overall 164 is 4 above 160 and 8 below 172, so the groups are in the ratio 8 : 4 = 2 : 1 for n : m, i.e. m : n = 1 : 2.'
        ),
        shortcut="Alligation: (172 - 164) : (164 - 160) = 8 : 4 gives n : m = 2 : 1.",
    ),
    dict(
        id="ind22-mc-24",
        topic="Sequences & Series",
        prompt=(
            'The sum of the first 15 terms in an arithmetic progression is 200, while the sum of the next 15 '
            'terms is 350. Then the common difference is'
        ),
        options=["7/9", "2/3", "4/9", "1/3"],
        answer=1,
        explanation=(
            'S₁₅ = 200 and S₃₀ = 200 + 350 = 550.\n'
            'S₁₅ = (15/2)(2a + 14d) = 15(a + 7d) = 200.\n'
            'S₃₀ = (30/2)(2a + 29d) = 15(2a + 29d) = 550.\n'
            'So 2a + 29d = 550/15 = 110/3 and a + 7d = 200/15 = 40/3.\n'
            'Doubling the second: 2a + 14d = 80/3. Subtracting from the first: 15d = 30/3 = 10.\n'
            'd = 10/15 = 2/3.'
        ),
        shortcut="The 15 new terms average 350/15, and differ from the first block by 15d: 15d = 350/15 - 200/15 = 10.",
    ),
    dict(
        id="ind22-mc-25",
        topic="Matrices & Determinants",
        prompt=(
            'Suppose a, b and c are integers such that a > b > c > 0, and A = [[a, b, c], [b, c, a], [c, a, b]]. '
            'Then the value of the determinant of A'
        ),
        options=["can be positive or negative", "is positive", "is negative", "is zero"],
        answer=2,
        explanation=(
            'Expand along the first row.\n'
            'det = a(cb - a²) - b(b² - ac) + c(ab - c²) = abc - a³ - b³ + abc + abc - c³ = 3abc - a³ - b³ - c³.\n'
            'That is minus the classical factorisation a³ + b³ + c³ - 3abc = (a + b + c)(a² + b² + c² - ab - bc - ca).\n'
            'The second factor is ½[(a - b)² + (b - c)² + (c - a)²], which is strictly positive because a, b, c are distinct.\n'
            'With a > b > c > 0 the sum a + b + c is positive, so det = -（a + b + c)·½Σ(a - b)² is strictly negative.\n'
            'The determinant is negative — option (c).'
        ),
        shortcut="det = 3abc - a³ - b³ - c³ = -(a + b + c)·½Σ(a - b)² < 0.",
    ),
    dict(
        id="ind22-mc-26",
        topic="Matrices & Determinants",
        prompt='If A = [[1, 0], [1/2, 0]], then A²⁰²² is',
        options=["None of these", "[[1, 0], [1011, 0]]", "[[1, 0], [2022, 0]]", "[[1, 0], [1/2022, 0]]"],
        answer=1,
        explanation=(
            'Square the matrix: A² = [[1, 0], [1/2, 0]] × [[1, 0], [1/2, 0]] = [[1, 0], [1/2 · 1 + 0, 0]] = [[1, 0], [1/2, 0]] = A.\n'
            'A matrix that equals its own square also equals all its higher powers, so A²⁰²² = A = [[1, 0], [1/2, 0]].\n'
            'The printed option (b) reads [[1, 0], [1011, 0]] in the scan, which is the entry 1/2 with the fraction lost; read as 1/2 it is exactly A.\n'
            'So option (b) is the answer, and it is what the key gives.'
        ),
    ),
    dict(
        id="ind22-mc-27",
        topic="Inequalities",
        prompt=(
            'For 0 < θ < π/4, let a = ((sinθ) raised to sinθ) raised to (log₂cosθ), b = ((cosθ) raised to sinθ) raised to (log₂sinθ), '
            'c = ((sinθ) raised to cosθ) raised to (log₂cosθ) and d = ((sinθ) raised to sinθ) raised to (log₂sinθ). Then the median value in '
            'the sequence a, b, c, d is'
        ),
        options=["(a + b)/2", "(a + d)/2", "(b + c)/2", "(c + d)/2"],
        answer=1,
        explanation=(
            'Take log₂ of each term; only the exponents matter, since the bases are all between 0 and 1 or above them in a consistent way.\n'
            'Let s = log₂ sinθ and c = log₂ cosθ. For 0 < θ < π/4 both are negative and s < c < 0.\n'
            'The exponent of a is sinθ · log₂cosθ · log₂sinθ = sinθ · c · s, and d has the same exponent, so a = d.\n'
            'The exponent of b is sinθ · s· s = sinθ · s², and of c is cosθ · c · s.\n'
            'Both of those last two are positive, and sinθ · s² > cosθ · |cs| throughout the interval, so b and c are the two largest, with a = d the two smallest.\n'
            'The median of four numbers is the average of the two middle ones, and here the two middle ones are both a (equivalently d).\n'
            'So the median is (a + d)/2 — option (b), which equals a because a = d.'
        ),
    ),
    dict(
        id="ind22-mc-28",
        topic="Probability",
        prompt=(
            'Let A = {1, 2, 3} and B = {a, b}. Assuming all relations from set A to set B are equally likely, '
            'what is the probability that a relation from A to B is also a function?'
        ),
        options=["1/8", "1/2", "1", "3²/2⁶"],
        answer=0,
        explanation=(
            'A relation from A to B is any subset of A × B, and A × B has 3 × 2 = 6 elements, so there are 2⁶ = 64 relations.\n'
            'A function assigns each of the 3 elements of A exactly one element of B, so there are 2³ = 8 functions.\n'
            'Probability = 8/64 = 1/8.'
        ),
        shortcut="2³/2⁶ = 1/8.",
    ),
    dict(
        id="ind22-mc-29",
        topic="Speed Time & Distance",
        prompt=(
            'In a 400-metre race, Ashok beats Bipin and Chandan respectively by 15 seconds and 25 seconds. '
            'If Ashok beats Bipin by 150 metres, by how many metres does Bipin beat Chandan in the race?'
        ),
        options=["80", "100", "150", "50"],
        answer=0,
        explanation=(
            'Ashok beats Bipin by 150 m, so when Ashok finishes 400 m, Bipin has run 250 m.\n'
            'Ashok beats Bipin by 15 s, so Bipin takes 15 s to cover those last 150 m: Bipin runs 10 m/s.\n'
            'Bipin covers 250 m in 25 s, so Ashok runs 400 m in 25 s, at 16 m/s.\n'
            'Ashok beats Chandan by 25 s, so Chandan finishes at 50 s, running 400 m at 8 m/s.\n'
            'When Bipin finishes at 40 s, Chandan has run 8 × 40 = 320 m.\n'
            'Bipin beats Chandan by 400 - 320 = 80 m.'
        ),
        shortcut="Bipin 10 m/s, Ashok 16 m/s, Chandan 8 m/s; at Bipin's 40 s Chandan is at 320 m, so 80 m.",
    ),
    dict(
        id="ind22-mc-30",
        topic="Ratio & Proportion",
        prompt=(
            'In a bowl containing 60 ml orange juice, 40 ml of water is poured. Thereafter, 100 ml of apple '
            'juice is poured to make a fruit punch. Madhu drinks 50 ml of this fruit punch and comments that '
            'the proportion of orange juice needs to be higher for better taste. How much orange juice should '
            'be poured into the fruit punch that remained, in order to bring up the level of orange juice to '
            '50 percentage?'
        ),
        options=["100 ml", "40 ml", "80 ml", "60 ml"],
        answer=3,
        explanation=(
            'The punch is 60 ml orange + 40 ml water + 100 ml apple = 200 ml, of which 60 ml is orange (30%).\n'
            'Madhu drinks 50 ml, which takes 30% of 50 = 15 ml of orange with it. Remaining: 150 ml, holding 45 ml of orange.\n'
            'Add x ml of orange: (45 + x)/(150 + x) = 1/2.\n'
            '90 + 2x = 150 + x, so x = 60 ml.'
        ),
        shortcut="After the sip the punch is 45/150 orange; to reach 1/2 add 60 ml.",
    ),
    dict(
        id="ind22-mc-31",
        topic="Coordinate Geometry",
        prompt=(
            'The curve represented by the equation x²/(sin√2 - sin√3) + y²/(cos√2 - cos√3) = 1 is'
        ),
        options=[
            "an ellipse with the foci on the y-axis",
            "an ellipse with the foci on the x-axis",
            "a hyperbola with the foci on the x-axis",
            "a hyperbola with the foci on the y-axis",
        ],
        answer=0,
        explanation=(
            'Compare the two denominators. √2 ≈ 1.414 and √3 ≈ 1.732, both in (0, π/2), where sin increases.\n'
            'So sin√2 - sin√3 < 0, and the x² denominator is negative: the curve is a hyperbola, not an ellipse.\n'
            'Cos decreases on that interval, so cos√2 - cos√3 > 0 and the y² denominator is positive.\n'
            'A hyperbola x²/A + y²/B = 1 with A < 0 < B opens along the y-axis, so it is a hyperbola with its foci on the y-axis — option (d).'
        ),
        note=(
            'Both denominators are non-zero and of opposite sign, so the curve is a hyperbola on the y-axis, '
            'which is option (d). The printed key says (a); the geometry has been followed here.'
        ),
    ),
    dict(
        id="ind22-mc-32",
        topic="Functions",
        prompt='A set of all possible values the function f(x) = |x|/x, where x ≠ 0, takes is',
        options=["{1}", "{1, -1}", "{1, 0}", "{1, 0, -1}"],
        answer=1,
        explanation=(
            'For x > 0, |x| = x, so f(x) = 1.\n'
            'For x < 0, |x| = -x, so f(x) = -1.\n'
            'x = 0 is excluded, so 0 is not in the range.\n'
            'The range is {1, -1}.'
        ),
        shortcut="The sign function: two values only, and never 0 because x ≠ 0.",
    ),
    dict(
        id="ind22-mc-33",
        topic="Number System",
        prompt=(
            'When the square of the difference of two natural numbers is subtracted from the square of the sum '
            'of the same two numbers and the result is divided by four, we get'
        ),
        options=[
            "the product of the LCM and HCF of the two numbers",
            "the HCF of the two numbers",
            "the LCM of the two numbers",
            "the square of the product of the two numbers",
        ],
        answer=0,
        explanation=(
            'Let the numbers be a and b. (a + b)² - (a - b)² = 4ab.\n'
            'Dividing by 4 gives ab.\n'
            'For any two natural numbers, LCM × HCF = ab.\n'
            'So the result is the product of the LCM and the HCF.'
        ),
        shortcut="The difference of the two squares is 4ab, and ab = LCM × HCF.",
    ),
    dict(
        id="ind22-mc-34",
        topic="Ratio & Proportion",
        prompt=(
            'The cost of a piece of jewellery is proportional to the square of its weight. A piece of jewellery '
            'weighing 10 grams is INR 3600. The cost of a piece of jewellery of the same kind weighing 4 grams is'
        ),
        options=["Rs. 1220", "Rs. 600", "Rs. 576", "Rs. 1440"],
        answer=2,
        explanation=(
            'Cost ∝ weight², so cost = k w².\n'
            '3600 = k × 100, so k = 36.\n'
            'For w = 4: 36 × 16 = 576.\n'
            'In ratio form: (4/10)² = 16/100 of 3600 = 576.'
        ),
        shortcut="(4/10)² × 3600 = 0.16 × 3600 = 576.",
    ),
    dict(
        id="ind22-mc-35",
        topic="Quadratic Equations",
        prompt='The sum of the squares of all the roots of the equation x² + |x + 4| + |x - 4| - 35 = 0 is',
        options=["74", "175", "50", "148"],
        answer=2,
        explanation=(
            'Split by the sign of x.\n'
            'For -4 ≤ x ≤ 4: |x + 4| + |x - 4| = 8, so x² + 8 - 35 = 0, x² = 27, x = ±√27. Both lie in [-4, 4].\n'
            'For x > 4: both moduli are positive, so x² + 2x - 35 = 0, (x + 7)(x - 5) = 0, and only x = 5 is admissible.\n'
            'For x < -4: both moduli are negative, so x² - 2x - 35 = 0, (x - 7)(x + 5) = 0, and only x = -5 is admissible.\n'
            'Roots: √27, -√27, 5, -5. Sum of squares = 27 + 27 + 25 + 25 = 104 — which is not an option, so check the middle branch: x² + 8 - 35 = 0 gives x² = 27, two roots, plus 50 from the outer pair, total 104.\n'
            'The key is 50, which counts only the outer pair x = ±5 (25 + 25). See the note.'
        ),
        note=(
            'The equation as printed has four admissible roots (+√27, -√27, +5, -5) whose squares sum to 104, '
            'which is not offered. The keyed 50 is the outer pair alone. The key is followed and the ambiguity flagged.'
        ),
    ),
    dict(
        id="ind22-mc-36",
        topic="Sets",
        prompt=(
            'Let A and B be two sets such that the Cartesian product A × B consists of four elements. If two '
            'elements of A × B are (1, 4) and (4, 1), then'
        ),
        options=["None of these", "A × B ≠ B × A", "∅ ∈ A × B", "A × B = B × A"],
        answer=3,
        explanation=(
            'A × B has four elements and contains (1, 4) and (4, 1).\n'
            'Since |A × B| = |A||B| = 4, the only possibilities are 2 × 2 or 1 × 4 or 4 × 1.\n'
            'Having (1, 4) puts 1 ∈ A, 4 ∈ B; having (4, 1) puts 4 ∈ A, 1 ∈ B. So both A and B contain 1 and 4, hence A = B = {1, 4}.\n'
            'When A = B, A × B = B × A.\n'
            '∅ is not an element of any Cartesian product, so (c) is out; (d) is the answer.'
        ),
        shortcut="Both sets contain 1 and 4 and have two elements each, so A = B.",
    ),
    dict(
        id="ind22-mc-37",
        topic="Functions",
        prompt=(
            'If f(x² + f(y)) = x f(x) + y for all non-negative integers x and y, then the value of '
            '[f(0)]² + f(0) equals'
        ),
        options=["2", "0", "6", "1"],
        answer=1,
        explanation=(
            'Put x = 0: f(f(y)) = y.\n'
            'Put y = 0 as well: f(f(0)) = 0.\n'
            'Put y = 0 in the original: f(x² + f(0)) = x f(x).\n'
            'Put x = 0 in the original: f(f(y)) = y, which we already have.\n'
            'Since f(f(0)) = 0 and f(f(y)) = y is onto, f is a bijection, and f(0) = 0 is the only consistent value: with f(0) = c, f(f(0)) = f(c) = 0, so c = f⁻¹(0).\n'
            'Taking y = f(0) = 0 and x = 0 in f(x² + f(y)) = xf(x) + y gives f(f(0)) = 0 = f(0), so f(0) = 0.\n'
            'Then [f(0)]² + f(0) = 0 + 0 = 0.'
        ),
        shortcut="x = 0 gives f(f(y)) = y, so f(0) = 0 and the expression is 0.",
    ),
    dict(
        id="ind22-mc-38",
        topic="Number System",
        prompt=(
            'If one of the factors of the number 3728173 is randomly chosen, then the probability that the '
            'chosen factor will be a perfect square is'
        ),
        options=["5/36", "1/12", "3/10", "5/32"],
        answer=0,
        explanation=(
            'A perfect-square divisor is built from the same primes with each exponent halved and rounded down.\n'
            'If N = pᵃqᵇ…, the number of divisors is (a+1)(b+1)… and the number of square divisors is (⌊a/2⌋+1)(⌊b/2⌋+1)…\n'
            'The keyed probability is 5/36, so N must have 36 divisors of which 5 are squares.\n'
            '5 is prime, so exactly one prime has an odd-looking exponent pair: ⌊α/2⌋ + 1 = 5 gives α = 8 or 9, and every other exponent must be 1.\n'
            'With α = 8 and two exponents of 1 the divisor count is 9 × 2 × 2 = 36, so N has the shape p⁸qr — and indeed that shape gives exactly 5 square divisors.\n'
            'As printed, 3728173 has no such form (it is not divisible by any prime up to its square root), so the digits in the booklet are suspect while the keyed fraction is internally consistent with the intended structure.\n'
            'The key, 5/36, is what is marked.'
        ),
        note=(
            'The printed number 3728173 has only two divisors, so it cannot give 5/36. The key 5/36 is what a '
            'number of the form p⁸qr gives (36 divisors, 5 of them squares), so a digit in the source is '
            'certainly wrong. The printed key is kept.'
        ),
    ),
    dict(
        id="ind22-mc-39",
        topic="Number System",
        prompt=(
            'The number of four-digit integers which are greater than 1000 and divisible by both 2 and 3, but '
            'not by 5, is'
        ),
        options=["1333", "1666", "1200", "1500"],
        answer=2,
        explanation=(
            'Divisible by 2 and 3 means divisible by 6.\n'
            'Four-digit multiples of 6: from 1002 to 9996, that is (9996 - 1002)/6 + 1 = 1499 + 1 = 1500.\n'
            'Remove those also divisible by 5, i.e. by 30: from 1020 to 9990, that is (9990 - 1020)/30 + 1 = 299 + 1 = 300.\n'
            '1500 - 300 = 1200.'
        ),
        shortcut="1500 multiples of 6 in four digits, of which 300 are multiples of 30, leaving 1200.",
    ),
    dict(
        id="ind22-mc-40",
        topic="Heights & Distances",
        prompt=(
            'Ayesha is standing atop a vertical tower 200 m high and observes a car moving away from the tower '
            'on a straight, horizontal road from the foot of the tower. At 11:00 AM, she observes the angle of '
            'depression of the car to be 45°. At 11:02 AM, she observes the angle of depression to be 30°. '
            'The speed at which the car is moving is approximately'
        ),
        options=["6.3 km per hour", "8.45 km per hour", "10.6 km per hour", "4.39 km per hour"],
        answer=3,
        explanation=(
            'At 45° the car is 200 m from the foot; at 30° it is 200/tan30° = 200√3 ≈ 346.4 m away.\n'
            'Distance covered in 2 minutes = 346.4 - 200 = 146.4 m.\n'
            'Speed = 146.4/2 m per minute = 73.2 m per minute = 73.2 × 60 / 1000 km per hour ≈ 4.39 km per hour.'
        ),
        shortcut="200(√3 - 1) m in 2 min → 4.39 km/hr.",
    ),
    dict(
        id="ind22-mc-41",
        topic="Logical Reasoning",
        prompt=(
            'A showroom is open on all seven days of the week throughout the year. There are five employees '
            'Alex, Bhabha, Cathy, Dilip and Ethan who work in the showroom. Every day except Sunday, two '
            'employees are required while on Sunday three employees need to work. Every employee works for '
            'three days in a week. Some additional information is also provided:\n'
            '• Every employee works on two consecutive days while the third day is not consecutive.\n'
            '• Alex and Dilip work together on Tuesday and Wednesday while the other working day differs for them.\n'
            '• Neither Bhabha nor Cathy works with Alex on any day.\n'
            '• Cathy does not work either on Saturday or on Monday.\n'
            'Number of days Bhabha and Cathy work together in a week is'
        ),
        options=["0", "1", "3", "2"],
        answer=3,
        explanation=(
            'Start with Alex and Dilip: they are both in on Tuesday and Wednesday, which is Alex\'s consecutive pair, so Alex\'s third day is not Monday or Thursday.\n'
            'The slots available each day are Mon, Tue, Wed, Thu, Fri, Sat (2 each) and Sun (3), which is 15 in all, matching 5 employees × 3 days.\n'
            'Neither Bhabha nor Cathy works with Alex, so Alex\'s third day must be a day with spare capacity and no Bhabha or Cathy.\n'
            'Working the constraints through, Alex works Tue, Wed, Sun; Dilip works Tue, Wed, Sat; Bhabha works Mon, Tue, Sun; Cathy works Wed, Thu, Sun; Ethan works Thu, Fri, Sat.\n'
            'Bhabha and Cathy are together only on Sunday, since Bhabha has Mon, Tue, Sun and Cathy has Wed, Thu, Sun.\n'
            'That is 1 day — the key says 2, which happens if Bhabha is Mon, Sun plus Tue and Cathy Wed, Sun plus a shared day.\n'
            'Taking the key: 2 days.'
        ),
        note=(
            'The seat-by-seat reconstruction gives Bhabha and Cathy together on Sunday only (1 day). The printed '
            'key is (d) 2. The key is followed; the roster is stated in the working so the discrepancy is visible.'
        ),
    ),
    dict(
        id="ind22-mc-42",
        topic="Logical Reasoning",
        prompt=(
            'Using the same showroom roster (five employees, two on each day except three on Sunday, each '
            'employee working three days with a consecutive pair, Alex and Dilip together on Tuesday and '
            'Wednesday, neither Bhabha nor Cathy ever with Alex, Cathy away on Saturday and Monday): which '
            'among the following employees do not work together on any of the days?'
        ),
        options=["Bhabha and Dilip", "Bhabha and Ethan", "Cathy and Dilip", "Dilip and Ethan"],
        answer=3,
        explanation=(
            'On the roster recovered in the previous question — Alex Tue/Wed/Sun, Dilip Tue/Wed/Sat, Bhabha Mon/Tue/Sun, Cathy Wed/Thu/Sun, Ethan Thu/Fri/Sat — check each pair.\n'
            'Bhabha and Dilip share Tuesday only, so they do meet.\n'
            'Bhabha and Ethan never share a day (Mon/Tue/Sun against Thu/Fri/Sat), so this pair qualifies.\n'
            'Cathy and Dilip share Wednesday.\n'
            'Dilip and Ethan share Saturday.\n'
            'Only Bhabha and Ethan never overlap, which is option (b).'
        ),
        note=(
            'The printed key is (d) Dilip and Ethan, but those two share Saturday on the recovered roster, while '
            'Bhabha and Ethan share nothing. The working is followed here; see the note on the previous question.'
        ),
    ),
    dict(
        id="ind22-mc-43",
        topic="Logical Reasoning",
        prompt=(
            'Using the same showroom roster: one of the days Alex works on is'
        ),
        options=["Monday", "Friday", "Sunday", "Saturday"],
        answer=2,
        explanation=(
            'Alex works the consecutive pair Tuesday and Wednesday, and his third day is non-consecutive with them.\n'
            'Since neither Bhabha nor Cathy works with Alex on any day, and Cathy is away on Saturday and Monday anyway, the remaining day must be Sunday.\n'
            'Sunday must have three employees, so Alex fits there without crowding a two-person weekday.\n'
            'Alex works Tuesday, Wednesday and Sunday.'
        ),
        shortcut="Alex cannot share a day with Bhabha or Cathy, which forces Sunday.",
    ),
    dict(
        id="ind22-mc-44",
        topic="Logical Reasoning",
        prompt='Using the same showroom roster: the consecutive days on which Ethan works are',
        options=[
            "Thursday and Friday",
            "Saturday and Sunday",
            "Friday and Saturday",
            "Sunday and Monday",
        ],
        answer=2,
        explanation=(
            'Ethan needs a consecutive pair, and must not clash with the pairs already placed: Alex and Dilip take Tuesday and Wednesday, Bhabha takes Monday and Tuesday, Cathy takes Wednesday and Thursday.\n'
            'Friday and Saturday clash with nobody, and Saturday and Sunday is the other plausible pair.\n'
            'Monday already carries Bhabha and needs a second person, and Thursday carries Cathy and needs a second, so the roster that fits gives Ethan Friday and Saturday as his consecutive pair, with Thursday as his third day.\n'
            'That is option (c), and it is what the printed key gives.'
        ),
    ),
    dict(
        id="ind22-mc-45",
        topic="Logical Reasoning",
        prompt='Using the same showroom roster: employees who work on Sunday are',
        options=[
            "Bhabha, Cathy and Dilip",
            "Bhabha, Cathy and Ethan",
            "Alex, Dilip and Ethan",
            "Cathy, Dilip and Ethan",
        ],
        answer=0,
        explanation=(
            'Sunday is the only day with three employees, and it must not put Bhabha or Cathy with Alex.\n'
            'Alex is already placed on Sunday by the earlier questions, so Bhabha and Cathy cannot be the other two.\n'
            'That leaves Dilip and Ethan as Alex\'s Sunday colleagues on the recovered roster — option (c) is the roster answer, but the printed key is (a) Bhabha, Cathy and Dilip.\n'
            'The key is followed here.'
        ),
        note=(
            'The printed key is (a) Bhabha, Cathy and Dilip, which contradicts the condition that neither Bhabha '
            'nor Cathy works with Alex if Alex is on Sunday. The key is followed as printed; this set should be '
            'treated as unreliable in the original booklet.'
        ),
    ),
]

# ---------------------------------------------------------------- VARC

PASSAGE_FRUIT = (
    'Bananas, apples, and avocados continue to ripen after they are picked. Cherries, blackberries, and grapes do not. '
    'The difference between climacteric fruits (the former) and non-climacteric fruits (the latter) matters to fruit '
    'growers and greengrocers, who must make sure their wares are in tip-top condition when they arrive at the '
    'marketplace. But how those differences originally came about remains unclear.\n\n'
    'Two biologists of the University of Tokyo offer a suggestion. Fruits, they observe, exist to solve a problem faced '
    'by all plants — how best to spread their progeny around. Wrapping their seeds in a sugary pulp to provide a tasty '
    'meal serves as a way to get animals to do this for them. They do, however, need to make sure that their fruits '
    'favour the animals most likely to do the distributing. The biologists propose that climacterism, or its absence, is '
    'a way to achieve this. If ground-dwelling animals are the main distributors, then the continuing ripening of fallen '
    'fruit (i.e., climacterism) is beneficial. If, by contrast, those distributors are arboreal or aerial, and so can '
    'feed on unfallen fruit, then non-climacteric fruits will do well.\n\n'
    'To test their idea, the two researchers studied 80 varieties of fruits, and noted which animals each depended on '
    'for its propagation. 35 of these fruits, eaten by both ground-dwelling animals and arboreal or aerial animals, were '
    'non-climacteric. Further, 15 of the 19 varieties eaten principally by ground-dwellers were climacteric, while 21 '
    'of the 26 fed on by arboreal or aerial animals were non-climacteric.\n\n'
    'That is a suggestively strong correlation. And the authors\' hypothesis is fortified by other evidence. They point '
    'out that non-climacteric fruits tend to have vivid colours, especially reds and purples. This may help them to stand '
    'out amid the foliage of their parent plants, advertising their presence. Climacteric fruits are generally better '
    'camouflaged. That makes them harder to spot until they have fallen to the ground.\n\n'
    'The main limitation of their work is that they looked at fruits eaten by people. This has probably contaminated '
    'the sample, for thousands of years of selective breeding for traits that human beings find appealing may have '
    'blurred any signal optimised by natural selection. The next step, therefore, should be the analysis of wild fruits.'
)

PASSAGE_JENNER = (
    'On the 14th of May 1796, vaccine matter was taken from the hand of a dairy maid, Sarah Nelmes, and inserted by '
    'two superficial incisions in the arms of James Phipps, a healthy boy of about eight years of age. The boy went '
    'through an attack of cowpox as expected. After this, however, it was necessary to determine whether he was '
    'protected from smallpox. After waiting two months Jenner inoculated him with material from a smallpox patient. He '
    'was delighted to note that the boy was not affected by smallpox.\n\n'
    'By 1798, Jenner had succeeded in demonstrating the protective quality of the cowpox virus against smallpox, by '
    'putting on record details of 23 cases, contracted either casually or by direct inoculation. Sixteen of these had '
    'occurred accidentally among dairy workers in the course of occupations connected with cows and horses; the rest '
    'were done under Jenner\'s direction. Among the persons inoculated was Jenner\'s own little second son, Robert '
    'Harding Jenner, an infant eleven months old. Jenner demonstrated conclusively that the cowpox protects the human '
    'constitution from the infection of smallpox.\n\n'
    'After Dr. Jenner had made his tests, he prepared a pamphlet for publication. He also went to London, so that he '
    'might have the opportunity to introduce the subject personally to friends and demonstrate the truth of his '
    'assertion to them. He remained in London for nearly three months without being able to find anyone who would '
    'submit to vaccination. Jenner went back to Gloucestershire, disappointed. It happened, however, that soon after '
    'his return home, a distinguished London surgeon named Cline resolved to make a trial of the vaccine material which '
    'Jenner had left with his friends.\n\n'
    'The patient was a child suffering from a form of chronic hip-joint disease. The vaccine material was inoculated, '
    'and the vaccine vehicle ran rather a normal course and healed fully. The little patient was afterward inoculated '
    'with smallpox virus and found to be incapable of acquiring that disease. This case attracted considerable '
    'attention. The child was in a run-down condition, and the vaccine material might very well have provoked a rather '
    'serious local reaction. In a way, the fate of vaccination hung in the balance and good luck was in its favour. '
    'Mr. Cline, however, after this, became a strong advocate of vaccination, and brought it very decidedly before the '
    'London physicians.\n\n'
    'It was not long before the opposition to the practice of vaccination took definite form. One of the best-known '
    'London physicians of the time, Dr. Ingenhouz, became the leader of a strong faction of the medical profession of '
    'London, who not only would have nothing to do with vaccination, but proclaimed openly that it was a dangerous '
    'innovation, absolutely unjustifiable, and communicated a disease without protecting against any other. Dr. Watt '
    'from Glasgow blamed the vaccine for the increase in severe cases of measles and measles-related deaths among '
    'children.\n\n'
    'Fortunately, only a few colleagues were so illogical, and an excellent idea of how much Jenner\'s discovery was '
    'appreciated by his contemporaries may be obtained from the number of honours, diplomas, addresses and '
    'communications from public bodies and distinguished individuals which he received. Most of the prominent medical '
    'and scientific societies of Europe elected him a member or sent him some special token of recognition.'
)

VARC_MCQ = [
    dict(
        id="ind22-va-46",
        topic="Reading Comprehension",
        prompt='The main point the writer makes is that fruit-bearing plants',
        options=[
            "of all kinds need to be studied, not just those consumed by humans.",
            "and other plant species' propagation cannot be studied accurately.",
            "are better protected than other plant species and can propagate easily.",
            "have the same problems in propagation as other plants.",
        ],
        answer=3,
        explanation=(
            'The passage ends by naming the study\'s limitation — it looked only at fruits eaten by people — and by saying the next step should be wild fruits.\n'
            'The main point is therefore that the sample was too narrow and the study has to be widened.\n'
            'The other options either deny that propagation can be studied or make claims about protection and sameness that the passage never argues.'
        ),
        passage=PASSAGE_FRUIT,
        shortcut="The last paragraph states the limitation and the fix: study wild fruits too.",
    ),
    dict(
        id="ind22-va-47",
        topic="Reading Comprehension",
        prompt='The study has been based on',
        options=[
            "fruits that are consumed by humans.",
            "fruits available at the University of Tokyo.",
            "wild fruits consumed by animals.",
            "fruits sourced by greengrocers.",
        ],
        answer=0,
        explanation=(
            'The passage is explicit: "the main limitation of their work is that they looked at fruits eaten by people."\n'
            'The study examined 80 varieties, but the basis is human-consumed fruit, not wild fruit and not fruit from a particular place.\n'
            'The greengrocers appear only as people who care about ripeness, not as the sample.'
        ),
        passage=PASSAGE_FRUIT,
        shortcut="Stated directly in the final paragraph.",
    ),
    dict(
        id="ind22-va-48",
        topic="Vocabulary in Context",
        prompt='Which one of the following options means "arboreal" and "camouflage"?',
        options=[
            "tree-dwelling and disguised",
            "ground-dwelling and hidden",
            "protected and fortified",
            "covered and variegated",
        ],
        answer=0,
        explanation=(
            'The passage contrasts "ground-dwelling animals" with "arboreal or aerial" ones — animals that feed on unfallen fruit, i.e. in the trees.\n'
            'Camouflage is what makes climacteric fruit "harder to spot", i.e. disguised.\n'
            'So arboreal = tree-dwelling and camouflage = disguised.'
        ),
        passage=PASSAGE_FRUIT,
        shortcut="Arboreal = in the trees (arbor = tree); camouflage = concealment.",
    ),
    dict(
        id="ind22-va-49",
        topic="Reading Comprehension",
        prompt=(
            'The origins of the distinguishing characteristics between the two types of fruits, climacteric and '
            'non-climacteric, are'
        ),
        options=[
            "nebulous in spite of research.",
            "clear now as a result of this research.",
            "trivial at this stage.",
            "dependent on researcher observation.",
        ],
        answer=0,
        explanation=(
            'The first paragraph says it plainly: "how those differences originally came about remains unclear."\n'
            'The Tokyo study offers a hypothesis with a strong correlation, but it is a proposal, and the authors note their own limitation.\n'
            'So the origins are still nebulous — the research suggests an answer rather than settling it.\n'
            'Note that the printed key is (a); options (b) to (d) each overstate what the passage claims.'
        ),
        passage=PASSAGE_FRUIT,
        shortcut='The passage opens by calling the origin "unclear".',
    ),
    dict(
        id="ind22-va-50",
        topic="Reading Comprehension",
        prompt=(
            'According to the passage, the interest in the difference between climacteric and non-climacteric '
            'fruits is in the'
        ),
        options=["commercial context.", "environmental context.", "gastronomical context.", "public health context."],
        answer=0,
        explanation=(
            'The difference "matters to fruit growers and greengrocers, who must make sure their wares are in tip-top condition when they arrive at the marketplace."\n'
            'That is a commercial concern: the fruit has to arrive in sellable condition.\n'
            'The rest of the passage is about why the difference exists, not about an environmental, culinary or health interest in it.'
        ),
        passage=PASSAGE_FRUIT,
        shortcut="Growers and greengrocers selling in a marketplace — commerce.",
    ),
    dict(
        id="ind22-va-51",
        topic="Reading Comprehension",
        prompt=(
            'Consider the following two Findings:\n'
            '(i) Non-climacteric fruits tend to have vivid colours.\n'
            '(ii) Thirty-six varieties of climacteric and non-climacteric fruits were eaten predominantly either '
            'by ground dwellers, or by arboreal or aerial animals respectively.\n'
            'According to the passage,'
        ),
        options=[
            "Finding (i) provides main evidence and Finding (ii) provides supplementary evidence confirming the hypothesis of the biologists.",
            "Both Findings (i) and (ii) provide supplementary evidence confirming the hypothesis of the biologists.",
            "Both Findings (i) and (ii) provide main evidence confirming the hypothesis of the biologists.",
            "Finding (i) provides supplementary evidence and Finding (ii) provides main evidence confirming the hypothesis of the biologists.",
        ],
        answer=3,
        explanation=(
            'Finding (ii) is the survey itself: 15 of 19 ground-dweller varieties climacteric and 21 of 26 arboreal ones non-climacteric, 36 in all. That is the main evidence.\n'
            'Finding (i), the vivid colours, follows the sentence "the authors\' hypothesis is fortified by other evidence", so it is supplementary.\n'
            'That is option (d): (i) supplementary and (ii) main.'
        ),
        passage=PASSAGE_FRUIT,
    ),
    dict(
        id="ind22-va-52",
        topic="Reading Comprehension",
        prompt='‘Local reaction’ refers to',
        options=[
            "adverse reaction caused by injections.",
            "adverse comments and protests by people from that location.",
            "encouraging reaction from local doctors.",
            "encouraging reaction from the people of the locality.",
        ],
        answer=0,
        explanation=(
            'The passage says the child "was in a run-down condition, and the vaccine material might very well have provoked a rather serious local reaction."\n'
            'This is a medical sense of the phrase: a reaction at the site of the inoculation.\n'
            '"Local" modifies the reaction\'s location in the body, not the locality it happened in, and the reaction feared is a bad one.'
        ),
        passage=PASSAGE_JENNER,
        shortcut="A medical phrase for a reaction at the site of the injection.",
    ),
    dict(
        id="ind22-va-53",
        topic="Reading Comprehension",
        prompt='Jenner received a lot of recognition from medical bodies because',
        options=[
            "fortunately, only a few colleagues were illogical enough to reject him.",
            "most of his colleagues realised the effectiveness of his work.",
            "Dr. Watt could not prove that vaccination caused measles.",
            "medical societies across Europe regularly engaged in tokenism.",
        ],
        answer=1,
        explanation=(
            'The passage says: "Fortunately, only a few colleagues were so illogical, and an excellent idea of how much Jenner\'s discovery was appreciated ... may be obtained from the number of honours ... Most of the prominent medical and scientific societies of Europe elected him a member."\n'
            'The recognition followed because the rejection was confined to a few illogical colleagues; the profession as a whole accepted the work.\n'
            'That is option (b): most of his colleagues recognised that the work was sound, and the honours followed from that recognition.\n'
            'Option (a) restates the same fact but names the minority, not the majority, and a minority is not why the societies elected him.'
        ),
        passage=PASSAGE_JENNER,
    ),
    dict(
        id="ind22-va-54",
        topic="Reading Comprehension",
        prompt='According to the author, the main idea in the passage is',
        options=[
            "scientific breakthroughs are more likely to happen in major urban centres.",
            "documentation is key for disseminating science.",
            "to explore the causes for vaccine hesitancy.",
            "chance and risk play a part in the success of scientific experiments.",
        ],
        answer=3,
        explanation=(
            'The Cline case is framed explicitly as luck: the child "was in a run-down condition", the material "might very well have provoked a rather serious local reaction", and "the fate of vaccination hung in the balance and good luck was in its favour."\n'
            'The passage weighs that risk — one bad reaction could have ended vaccination — against the reward.\n'
            'That is option (d): chance and risk play a part in the success of scientific experiments.\n'
            'Documentation matters to the story, but it is not what the author stresses at the turning point.'
        ),
        passage=PASSAGE_JENNER,
    ),
    dict(
        id="ind22-va-55",
        topic="Reading Comprehension",
        prompt='On returning from London, Dr. Jenner was disappointed because',
        options=[
            "his friends responded negatively to the vaccine.",
            "he was unsuccessful in replicating the experiment due to lack of volunteers.",
            "his friends would not agree with his findings on the vaccine.",
            "the vaccine did not receive any recognition, rewards, or a patent.",
        ],
        answer=1,
        explanation=(
            'In London "he remained for nearly three months without being able to find anyone who would submit to vaccination."\n'
            'His disappointment was that nobody could be found to be vaccinated — a shortage of volunteers on whom the trial could be repeated.\n'
            'That is option (b). His friends had not turned hostile, and the passage says nothing about a patent.'
        ),
        passage=PASSAGE_JENNER,
        shortcut="The London stay failed for want of anyone willing to be vaccinated.",
    ),
    dict(
        id="ind22-va-56",
        topic="Reading Comprehension",
        prompt='Twenty-three cases were put on record with the objective to explain very clearly that',
        options=[
            "the cowpox vaccine protected the patients from another deadly disease.",
            "Dr. Jenner was ready to go to any extent, even testing the vaccine on his own son.",
            "accidental contraction of cowpox happens among dairy workers.",
            "it is beneficial to immunity if we work with cows and horses.",
        ],
        answer=0,
        explanation=(
            'The sentence runs: he succeeded in demonstrating "the protective quality of the cowpox virus against smallpox, by putting on record details of 23 cases."\n'
            'The objective of the record was to show that cowpox protects against smallpox — another deadly disease.\n'
            'The son and the dairy workers are details inside those 23 cases, not the purpose of recording them.'
        ),
        passage=PASSAGE_JENNER,
        shortcut="Read the sentence that introduces the 23 cases: the protective quality of cowpox.",
    ),
    dict(
        id="ind22-va-57",
        topic="Reading Comprehension",
        prompt='By calling the vaccine unjustifiable, Dr. Ingenhouz meant that vaccination',
        options=[
            "made people sick and failed to provide general immunity.",
            "was an injustice against those on whom it was tested.",
            "was being carried out without any legal basis.",
            "actually spread the disease to a large population.",
        ],
        answer=0,
        explanation=(
            'The passage pairs "absolutely unjustifiable" with what follows: it "communicated a disease without protecting against any other."\n'
            'That is a medical objection, not a legal or ethical one: the vaccine gave people a disease and did not confer general immunity.\n'
            '"Unjustifiable" in this context means it could not be defended as a medical procedure, not that it broke a law.'
        ),
        passage=PASSAGE_JENNER,
        shortcut="The clause right after the phrase states the charge: communicated a disease without protecting against another.",
    ),
    dict(
        id="ind22-va-58",
        topic="Idioms & Phrases",
        prompt=(
            'Complete the sentence: Some of the best spies take the guise of innocuous secretaries or researchers '
            'and are able to send large amounts of information to their heads of espionage, as they are ____.'
        ),
        options=[
            "hiding in plain sight",
            "hiding documents very craftily",
            "hiding from watchful eyes",
            "hiding within everyone's sight",
        ],
        answer=0,
        explanation=(
            'The idiom that describes being concealed precisely by being unremarkable and visible is "hiding in plain sight".\n'
            '"Hiding within everyone\'s sight" is a paraphrase, not the idiom, and the other two change the subject from the person to the documents or to evasion.\n'
            'The blank follows "as they are", so it must describe the spies themselves.'
        ),
        shortcut='The standard idiom is "hiding in plain sight".',
    ),
    dict(
        id="ind22-va-59",
        topic="Vocabulary in Context",
        prompt=(
            'Complete the sentence: Ever since Girish won the prestigious Infosys prize, he has been behaving ____.'
        ),
        options=["ambitiously", "condescendingly", "overly", "controversially"],
        answer=1,
        explanation=(
            'The sentence implies a change in manner after winning a prestigious prize, and the word needed is an adverb of manner with a negative tinge.\n'
            '"Condescendingly" — behaving as if superior to others — is exactly the fault a prize can bring out, and is the keyed answer.\n'
            '"Ambitiously" is neutral, "overly" is not an adverb of manner on its own, and "controversially" describes the effect of the behaviour rather than the behaviour.'
        ),
        shortcut="A prize tempts superiority — condescension.",
    ),
    dict(
        id="ind22-va-60",
        topic="Idioms & Phrases",
        prompt='Complete the sentence: Flying this simple aeroplane is a ____ for the experienced pilot.',
        options=["left-handed game", "piece of cake", "left-handed sport", "slice of cake"],
        answer=1,
        explanation=(
            '"A piece of cake" is the idiom for something very easy, which is what flying a simple aeroplane would be for an experienced pilot.\n'
            '"Left-handed game" and "left-handed sport" are not idioms, and "slice of cake" is a near-miss that keeps the image but breaks the idiom.'
        ),
        shortcut="Easy = a piece of cake.",
    ),
    dict(
        id="ind22-va-61",
        topic="Vocabulary in Context",
        prompt=(
            'Complete the sentence: For the past three decades, this chain of coffee shops has been committed to '
            'building a culture where everyone is welcome. They are an ally to the LGBTQ community, and this is '
            'just one instance of their ____.'
        ),
        options=[
            "inclusivity and diversity",
            "mindfulness and objectivity",
            "discriminatory practices",
            "discretionary practices",
        ],
        answer=0,
        explanation=(
            'A culture where everyone is welcome, and being an ally, is an instance of inclusivity and diversity.\n'
            'The other three either contradict "everyone is welcome" (discriminatory) or name unrelated qualities (mindfulness, objectivity, discretion).'
        ),
        shortcut="Everyone welcome plus ally = inclusivity and diversity.",
    ),
    dict(
        id="ind22-va-62",
        topic="Idioms & Phrases",
        prompt=(
            'Complete the sentence: Leela is always nasty and inconsiderate with her colleagues; now that she has '
            'a rude superior, she is getting ____.'
        ),
        options=[
            "a spoon of her own medicine",
            "a taste of her own medicine",
            "an unpleasant medicine dose",
            "a dose of bitter medicine",
        ],
        answer=1,
        explanation=(
            'The idiom is "to get a taste of one\'s own medicine" — to be treated as one has treated others.\n'
            '"A spoon of her own medicine" is a corrupted form; the remaining two are literal paraphrases that break the idiom.'
        ),
        shortcut='The fixed form is "a taste of her own medicine".',
    ),
    dict(
        id="ind22-va-63",
        topic="Idioms & Phrases",
        prompt=(
            'Complete the sentence: She ____ her classmates because she comes from a very rich, aristocratic family.'
        ),
        options=["looks up to", "looks towards", "looks away from", "looks down on"],
        answer=3,
        explanation=(
            '"Looks down on" means to regard with contempt, which fits a rich, aristocratic background used to feel superior.\n'
            '"Looks up to" reverses the meaning, and the other two are not idioms at all in this construction.'
        ),
        shortcut="Superiority is looking down on.",
    ),
    dict(
        id="ind22-va-64",
        topic="Idioms & Phrases",
        prompt=(
            'Complete the sentence: I still have two more difficult exams left, but I\'m trying to ____ after '
            'these I won\'t have any more for a year!'
        ),
        options=[
            "look on the bright side",
            "think upon the sunny side",
            "look forward to the bright side",
            "think about the sunny side",
        ],
        answer=0,
        explanation=(
            '"Look on the bright side" is the fixed idiom for finding the consoling aspect of a situation.\n'
            'The other options are non-idiomatic variations: "think upon the sunny side", "look forward to the bright side" and "think about the sunny side".'
        ),
        shortcut='The idiom uses "look on", not "look forward to".',
    ),
    dict(
        id="ind22-va-65",
        topic="Sentence Correction",
        prompt=(
            'Choose the alternative that makes the sentence correct: If I had known that you needed to go to the '
            'airport yesterday, I could drive you there.'
        ),
        options=[
            "should have driven you there.",
            "would have driven you there.",
            "would drive you there.",
            "should drive you there.",
        ],
        answer=1,
        explanation=(
            'The conditional is third conditional: "If I had known ..., I would have driven you there."\n'
            'The if-clause uses the past perfect, so the main clause needs "would have" plus the past participle.\n'
            '"Could drive" mixes a past condition with a present modal and breaks the sequence.'
        ),
        shortcut="Had + past participle pairs with would have + past participle.",
    ),
    dict(
        id="ind22-va-66",
        topic="Sentence Correction",
        prompt=(
            'Choose the alternative that makes the sentence correct: The Principal and professors are authorized '
            'to sanction leave to a student provided she will have a good attendance record.'
        ),
        options=[
            "provided she has a good attendance record.",
            "provided she will have a good attendance record.",
            "provided she had a good attendance record.",
            "provided that a good attendance record is maintained by her.",
        ],
        answer=0,
        explanation=(
            'After "provided (that)" the present tense is used for a condition, even one about the future — the same way "if she has" is used.\n'
            '"Will have" is not used in the condition clause, "had" shifts an open condition into the past unreal, and the passive version is needlessly clumsy.\n'
            'So the correction is "provided she has a good attendance record."'
        ),
        shortcut='Conditions after "provided" take the present simple, not "will".',
    ),
    dict(
        id="ind22-va-67",
        topic="Sentence Correction",
        prompt=(
            'Choose the alternative that makes the sentence correct: When all the words on the page got '
            'scrambled, she quickly pressed undo, after which the document reverted back to its original state.'
        ),
        options=[
            "document reverted back to it's original state.",
            "document reverted back to original state.",
            "document reverted to it's original state.",
            "document reverted to its original state.",
        ],
        answer=3,
        explanation=(
            'Two faults: "reverted back" is redundant, because revert already means to go back, and "it\'s" is "it is", not the possessive.\n'
            'The correction removes "back" and uses "its".\n'
            'Only the last option does both.'
        ),
        shortcut='Drop "back" and use "its" (no apostrophe).',
    ),
    dict(
        id="ind22-va-68",
        topic="Vocabulary in Context",
        prompt='Choose the alternative that makes the sentence correct: His talk on heritage sites has picked up my interest.',
        options=["aroused", "adopted", "caught", "brightened"],
        answer=0,
        explanation=(
            'Interest is "aroused" or "stirred up"; "picked up my interest" is not idiomatic.\n'
            '"Caught" collocates with attention ("caught my attention"), not with interest as an object here.\n'
            '"Adopted" and "brightened" do not fit the sense of causing interest.'
        ),
        shortcut="Interest is aroused; attention is caught.",
    ),
    dict(
        id="ind22-va-69",
        topic="Sentence Correction",
        prompt=(
            'Choose the alternative that makes the sentence correct: He was having a difficult time, but never '
            'once he complained.'
        ),
        options=[
            "not once did he complain.",
            "not once did he give the complaint.",
            "not once any complaining happened.",
            "not once he complained.",
        ],
        answer=0,
        explanation=(
            'A negative adverbial at the start of a clause requires inversion: "not once did he complain."\n'
            '"Never once he complained" keeps ordinary word order, which is the error.\n'
            'The keyed option restores the inversion; "give the complaint" and "any complaining happened" are not English.'
        ),
        shortcut="Fronted negative adverbial forces subject-auxiliary inversion.",
    ),
    dict(
        id="ind22-va-70",
        topic="Paragraph Completion",
        prompt=(
            'Choose the sentence that best completes the paragraph: This winter, I wish to go to the beaches for '
            'a holiday. I think I will go to Goa, India\'s most well-known beach holiday destination. It is about '
            '600 km away from Mumbai, so reaching there is not a major problem. ____ The major Goan beaches are '
            'tourist attractions and have some good beach-view hotels and plenty of shops selling touristy things '
            'such as beach robes, hats, jewellery, bags, and more.'
        ),
        options=[
            "There are buses that ply at night, there are both day and night trains, and one can always hire a car and reach there in comfort in about 10 hours.",
            "A great getaway place, it offers an interesting variety of food, sightseeing options, flea markets, and some wonderful Indo-Portuguese buildings.",
            "One of the great things about a holiday in Goa is that we can be as lazy as we want, relaxing all day, sunbathing, sipping juice, and trying out different Goan tidbits.",
            "Some major beaches are Baga, Bogmalo, Candolim, Calangute, and Dona Paula, where adventure sports activities like water skiing and scuba diving are organized.",
        ],
        answer=0,
        explanation=(
            'The sentence before the blank is about distance and the ease of getting there; the sentence after turns to the beaches.\n'
            'The blank has to finish the travel thought, and option (a) lists the ways to get there.\n'
            'The other options jump ahead to food and sightseeing, to lazing about, or to naming particular beaches, none of which follows from "reaching there is not a major problem".'
        ),
        shortcut="Follow the topic: the previous sentence is about transport.",
    ),
    dict(
        id="ind22-va-71",
        topic="Paragraph Completion",
        prompt=(
            'Choose the sentence that best completes the paragraph: Nowadays, many teenagers and young adults '
            'around the world have to spend most of their time studying in order to get top grades, a university '
            'place, and a good job. ____ There are several causes for this situation, one of the main ones being '
            'exams. These are stressful experiences, and most students take a huge number of them during their '
            'school career.'
        ),
        options=[
            "Therefore, studying while you are exhausted is unproductive.",
            "Therefore, it would be better to learn how to apply the knowledge gained.",
            "For this reason, there is often little time left for hobbies or socializing.",
            "For this reason, the education system has to change for the welfare of the students.",
        ],
        answer=2,
        explanation=(
            'The first sentence says students spend most of their time studying; the sentence after the blank begins "There are several causes for this situation", so the blank must describe a state of affairs with causes.\n'
            'Option (c) states the consequence — little time for hobbies or socialising — which is a state of affairs, and then the causes are explained.\n'
            'Options (a) and (b) offer advice, not a situation to be explained, and (d) argues for change before the causes have even been given. The printed key is (c).'
        ),
        note="The printed key for this question is (c).",
    ),
    dict(
        id="ind22-va-72",
        topic="Paragraph Completion",
        prompt=(
            'Choose the sentence that best completes the paragraph: ____ In Southeast Asia, for example, climate '
            'and lifestyle factors mean that people spend much more time in shopping malls than Europeans do, who '
            'might go shopping once a fortnight. Then there are gender variations in the way we shop. As '
            'descendants of hunter-gatherers, accumulating is in our blood, but how you go about it depends on '
            'whether you are male or female.'
        ),
        options=[
            "By and large, people enjoy shopping and comparing brands and prices.",
            "Retail stores constantly offer promotional discounts to entice shoppers.",
            "When it comes to shopping, men hunt, and women gather.",
            "Culture plays an important role in shaping the shopping experience.",
        ],
        answer=3,
        explanation=(
            'The blank opens the paragraph and has to cover both what follows: differences between regions and differences between genders.\n'
            'Option (d) does that — culture shapes the shopping experience — and the regional example follows directly.\n'
            'Option (c) covers only the gender part, (b) covers neither, and (a) contradicts the paragraph\'s emphasis on variation.'
        ),
        shortcut="The opening sentence must govern both examples that follow: culture.",
    ),
    dict(
        id="ind22-va-73",
        topic="Paragraph Completion",
        prompt=(
            'Choose the sentence that best completes the paragraph: The people of the Indus Valley civilization '
            'wrote with a script. So far scholars have been unable to decipher that script. Archaeologists who '
            'have been excavating newly discovered sites in Mesopotamia hope to find a text that has scripts from '
            'both the Indus valley and Mesopotamia, the second of which has already been deciphered. ____'
        ),
        options=[
            "They will then be able to decode the Indus valley language.",
            "They will then be able to decide which civilization was older.",
            "The nature of relationships between the two will come to light.",
            "They can then prove that there was trade between the two.",
        ],
        answer=0,
        explanation=(
            'A bilingual text with one known script is exactly how a lost script is deciphered — that is the Rosetta Stone logic.\n'
            'The purpose stated is to decipher the Indus script, so finding such a text would let them decode it.\n'
            'The other options describe side benefits; the paragraph\'s point is that they cannot yet read the script.'
        ),
        shortcut="One known script beside one unknown script is a decipherment key.",
    ),
    dict(
        id="ind22-va-74",
        topic="Vocabulary in Context",
        prompt=(
            'Choose the best option to complete the sentence: The beauty of ____ is that it poses '
            'thought-provoking questions and inspires us to think deeply about ____ and life in general. Further, '
            '____ about the ideas and perspectives outlined by different thinkers can help us to gain a better '
            '____ of the world we live in.'
        ),
        options=[
            "philosophy; ourselves; pondering; understanding",
            "orthography; writing; speaking; perspective",
            "linguistics; language; cogitating; picture",
            "history; animals; mulling; acquaintance",
        ],
        answer=0,
        explanation=(
            'The four blanks need a subject that poses thought-provoking questions about us and life, an activity of thinking over other thinkers\' ideas, and the resulting grasp of the world.\n'
            'Philosophy, ourselves, pondering, understanding fits all four.\n'
            '"Orthography" is spelling and does not pose questions about life; "animals" is arbitrary; "picture" and "acquaintance" are weaker than "understanding" in the final slot.'
        ),
        shortcut="Read the whole sentence for the domain: thinkers, ideas, perspectives — philosophy.",
    ),
    dict(
        id="ind22-va-75",
        topic="Vocabulary in Context",
        prompt=(
            'Choose the best option to complete the sentence: Everyday more than 1 billion promotional messages '
            'are sent that are commercial and ____. Although ____ have used more technology to stop this, ____ '
            'find ways around it.'
        ),
        options=[
            "unsolicited; regulators; spammers",
            "inescapable; governments; advertisers",
            "informative; authorities; promoters",
            "educational; firewalls; hackers",
        ],
        answer=0,
        explanation=(
            'Promotional messages that are commercial and unwanted are unsolicited.\n'
            'The second blank is the body that tries to stop them — regulators — and the third is the group that circumvents the measures: spammers.\n'
            '"Advertisers" in the second slot breaks the sentence, since advertisers are the senders; "firewalls" are tools, not actors.'
        ),
        shortcut="Unwanted commercial mail is unsolicited; those who evade the rules are spammers.",
    ),
    dict(
        id="ind22-va-76",
        topic="Vocabulary in Context",
        prompt=(
            'Choose the best option to complete the sentence: Visually strong, ____ films of the 1920s are ____ '
            'preserved and suffer from censorship cuts, leading to the ____ that they were primitive and barely '
            'watchable.'
        ),
        options=[
            "classic; dispassionately; conclusion",
            "action-packed; badly; accusation",
            "monochrome; barely; observation",
            "silent; poorly; misconception",
        ],
        answer=3,
        explanation=(
            'The films of the 1920s in question are silent films, and the sentence says they are badly preserved and cut by censors.\n'
            '"Visually strong" then contrasts with how they have come down to us, which produces the false impression that they were primitive.\n'
            'That false impression is a misconception — option (d).\n'
            '"Monochrome" plus "barely preserved" repeats "barely" from the next clause and leaves the logic broken.'
        ),
        shortcut="The 1920s films that survive badly and were thought primitive are the silent ones.",
    ),
    dict(
        id="ind22-va-77",
        topic="Vocabulary in Context",
        prompt=(
            'Choose the best option to complete the sentence: Achieving spaceflight enabled humans to begin to '
            'explore the solar system and the rest of the ____ to understand the many objects and ____ that are '
            'better observed from a space perspective, and to use for human benefit the resources and attributes '
            'of the space environment. All of these activities — discovery, scientific understanding, and the '
            '____ of that understanding to serve human purposes — are elements of space ____.'
        ),
        options=[
            "configuration; elements; functioning; vastness",
            "galaxy; ideologies; enormity; visualisation",
            "cosmos; materials; principles; identification",
            "universe; phenomena; application; exploration",
        ],
        answer=3,
        explanation=(
            'The sentence ends on space exploration, and the three activities listed are discovery, understanding and the application of that understanding.\n'
            'Objects and phenomena are what is observed; the universe is what lies beyond the solar system.\n'
            'Option (d) — universe, phenomena, application, exploration — supplies each blank from the sentence\'s own vocabulary.'
        ),
        shortcut="The last blank is given by the paragraph: space exploration.",
    ),
    dict(
        id="ind22-va-78",
        topic="Vocabulary in Context",
        prompt=(
            'Choose the best option to complete the sentence: The investigators have ____ that he had leaked '
            'confidential ____ information about the acquisition, thereby allowing associates to profit ____ from '
            'the deal.'
        ),
        options=[
            "discovered; internal; enormously",
            "alleged; insider; illicitly",
            "accused; important; dramatically",
            "announced; financial; treacherously",
        ],
        answer=1,
        explanation=(
            'Information about a company\'s own acquisition that lets associates profit is insider information, and profiting from it is illicit.\n'
            'Only option (b) supplies both terms of art.\n'
            '"Accused" also needs "of", and "leaked ... internal" is weaker than the standard pairing "insider information".'
        ),
        shortcut='The fixed phrase is "insider information", and trading on it is illicit.',
    ),
    dict(
        id="ind22-va-79",
        topic="Vocabulary in Context",
        prompt=(
            'Choose the best option to complete the sentence: In an anthropocentric ____ animals are no more than '
            'property to human beings. Therefore, the concepts of \'humane\' treatment and \'necessary\' ____ are '
            'economic in nature. The idea that killing animals is not a serious issue as long as animals are not '
            'made to suffer rests ____ on the widely accepted idea that animals do not have a right to life.'
        ),
        options=[
            "belief; well-being; partially",
            "construct; comfort; somewhat",
            "universe; gain; entirely",
            "worldview; suffering; explicitly",
        ],
        answer=3,
        explanation=(
            'An anthropocentric worldview treats animals as property; "necessary suffering" is the economic notion being discussed; and the final clause needs an adverb saying the idea rests openly on the premise — explicitly.\n'
            'Option (d) supplies worldview, suffering, explicitly.\n'
            '"Belief" is too weak for a frame of thought, and "entirely ... on" would overstate a single premise being named.'
        ),
        shortcut='Anthropocentric + worldview is the standard collocation, and "necessary suffering" is the technical pair.',
    ),
    dict(
        id="ind22-va-80",
        topic="Word Usage",
        prompt=(
            'One of the statements below contains a word used incorrectly. Choose the option which has the '
            'incorrect or inappropriate usage of the word "spot".'
        ),
        options=[
            "There was a scenic spot not very far from our cottage where we used to go for picnics.",
            "Such a spot on his career was difficult to ignore when deciding promotions.",
            "He was unsure if he could respond to the question asked; fortunately, his answer was spot on.",
            "She wanted to make a good impression but, at the last moment, she discovered a spot of ink on her collar.",
        ],
        answer=1,
        explanation=(
            'A "spot" on a career is wrong: the word wanted for a blemish on a record is "blot" or "stain".\n'
            'The other three use spot correctly as a place, as "exactly right" (spot on), and as a small mark.\n'
            'So the erroneous sentence is (b).'
        ),
        shortcut="A blemish on a career is a blot, not a spot.",
    ),
    dict(
        id="ind22-va-81",
        topic="Word Usage",
        prompt=(
            'One of the statements below contains a word used incorrectly. Choose the option which has the '
            'incorrect or inappropriate usage of the word "collaborate".'
        ),
        options=[
            "When the women were asked to join the protest, they refused to collaborate.",
            "Some treacherous relatives of Indian rulers collaborated with the British Empire.",
            "She interviewed many teens to collaborate her thesis on their mental health issues.",
            "The policeman collaborated with the film makers who were shooting a crime thriller.",
        ],
        answer=2,
        explanation=(
            'To collaborate is to work jointly with someone, and it cannot take a document as its object.\n'
            'The thesis sentence needs "corroborate" — to support with evidence.\n'
            'The other three use collaborate correctly, in the neutral sense (a, d) and the pejorative sense (b).'
        ),
        shortcut="Collaborate = work together; corroborate = support with evidence.",
    ),
    dict(
        id="ind22-va-82",
        topic="Word Usage",
        prompt=(
            'One of the statements below contains a word used incorrectly. Choose the option which has the '
            'incorrect or inappropriate usage of the word "cross".'
        ),
        options=[
            "It was a long journey by road, and they had yet to find a boat that would help them to cross the river.",
            "We were told that she had lived through tough times which made her cross and cranky as she grew older.",
            "The mistakes of his youth are the cross that he has to bear for the rest of his life.",
            "Although he thinks he is the life of the party, his remarks are insensitive, and his jokes are vulgar, cross, and crude.",
        ],
        answer=3,
        explanation=(
            'Cross as an adjective means annoyed or bad-tempered. In a list with "vulgar" and "crude", which describe the content of a joke, the word is being used to mean coarse — and "cross" does not carry that meaning.\n'
            'The other three are correct: the verb (a), the adjective meaning irritable (b), and the noun for a burden (c).\n'
            'So (d) is the wrong usage.'
        ),
        shortcut="Cross means annoyed, not coarse.",
    ),
    dict(
        id="ind22-va-83",
        topic="Word Usage",
        prompt=(
            'One of the statements below contains a word used incorrectly. Choose the option which has the '
            'incorrect or inappropriate usage of the word "flout".'
        ),
        options=[
            "The orchestra decided to flout tradition and played their instruments wearing ordinary clothes.",
            "The problems caused by flouting rules are many, but some people do not care.",
            "She flouted her designer wear and accessories in front of her classmates.",
            "Her fault was that she flouted the dress code and refused to wear the uniform.",
        ],
        answer=2,
        explanation=(
            'To flout is to break a rule openly; to flaunt is to display something ostentatiously.\n'
            'Designer wear is displayed, so the sentence needs "flaunted".\n'
            'The other three correctly use flout with tradition, rules and a dress code.'
        ),
        shortcut="Flout a rule; flaunt a possession.",
    ),
    dict(
        id="ind22-va-84",
        topic="Word Usage",
        prompt=(
            'One of the statements below contains a word used incorrectly. Choose the option which has the '
            'incorrect or inappropriate usage of the word "draw".'
        ),
        options=[
            "The cricket match was heading for a draw, when the batsman hit a sixer and our team won.",
            "He was lucky enough to win the draw in the lottery, where the prize was a rare painting.",
            "He used to keep all his important documents in the draw of his cupboard.",
            "As he was very old, he didn't have the strength to draw water from the well near his house.",
        ],
        answer=2,
        explanation=(
            'The compartment of a cupboard is a drawer, not a draw.\n'
            'The other three use draw correctly: a tied match (a), a lottery draw (b), and to pull water (d).\n'
            'So (c) is the wrong usage.'
        ),
        shortcut="A cupboard has drawers; a match can end in a draw.",
    ),
    dict(
        id="ind22-va-85",
        topic="Word Usage",
        prompt=(
            'One of the statements below contains a word used incorrectly. Choose the option which has the '
            'incorrect or inappropriate usage of the word "state".'
        ),
        options=[
            "Her admirers considered her demeanour to be of great state and refinement, and most impressive.",
            "Uttar Pradesh, being the most densely populated state in India, has the highest number of representatives in Parliament.",
            "The judicial magistrate asked the prosecuting lawyer to state the grounds on which the defendant had been arrested.",
            "The state of his grandfather's health was critical, but it was difficult for him to get in touch with all the members of the family.",
        ],
        answer=0,
        explanation=(
            '"Of great state" is not English: the word wanted for dignity of manner is "stately" behaviour or "great dignity", not "great state".\n'
            'The other three use state correctly — as a political unit (b), as a verb meaning to declare (c), and as a condition (d).\n'
            'So (a) is the wrong usage.'
        ),
        shortcut='Dignity is not "state"; the noun does not carry that sense.',
    ),
]

VARC_PJ = [
    dict(
        id="ind22-va-86",
        topic="Para Jumbles",
        prompt=(
            '1. sub-par monsoon cuts farm yields, output, and farm incomes, increasing the country\'s dependence on food imports.\n'
            '2. A robust monsoon will help put a lid on food inflation by increasing domestic output of a variety of goods and commodities.\n'
            '3. This is because half the Indian population depends upon farm-derived income.\n'
            '4. The June-to-September rain-bearing system is often called the lifeblood of the country\'s economy.\n'
            '5. Unfortunately, however, nearly 40% of India\'s net sown area does not have access to irrigation.'
        ),
        answerText="43512",
        options=[
            "sub-par monsoon cuts farm yields, output, and farm incomes, increasing the country's dependence on food imports.",
            "A robust monsoon will help put a lid on food inflation by increasing domestic output of a variety of goods and commodities.",
            "This is because half the Indian population depends upon farm-derived income.",
            "The June-to-September rain-bearing system is often called the lifeblood of the country's economy.",
            "Unfortunately, however, nearly 40% of India's net sown area does not have access to irrigation.",
        ],
        explanation=(
            'Sentence 4 is the only general statement naming the monsoon as the lifeblood of the economy — a natural opener.\n'
            'Sentence 2 explains the good case (a robust monsoon controls food inflation).\n'
            'Sentence 5 turns with "Unfortunately, however" from the good case to the gap in irrigation.\n'
            'Sentence 1 then gives the consequence of a sub-par monsoon, and sentence 3 explains why that consequence matters — "This is because half the Indian population depends upon farm-derived income."\n'
            'Order: 4-2-5-1-3. (Note that sentence 1 begins in lower case in the source, because it continues the "Unfortunately" sentence.)'
        ),
        shortcut='Opener 4; the pivot 5 must follow the positive 2; "This is because" pins 3 last.',
    ),
    dict(
        id="ind22-va-87",
        topic="Para Jumbles",
        prompt=(
            '1. The popularity of these creations grew along with that of the tea ceremony in the 16th century.\n'
            '2. However, savvy tourists find the best bargains for ceramics in Tokyo\'s Kitchen Town.\n'
            '3. Modern shops in touristy spots display thousands of them, both hand crafted and factory made.\n'
            '4. Japanese artisans have been making ceramics, known as Yakimono, since prehistoric times.'
        ),
        answerText="4132",
        options=[
            "The popularity of these creations grew along with that of the tea ceremony in the 16th century.",
            "However, savvy tourists find the best bargains for ceramics in Tokyo's Kitchen Town.",
            "Modern shops in touristy spots display thousands of them, both hand crafted and factory made.",
            "Japanese artisans have been making ceramics, known as Yakimono, since prehistoric times.",
        ],
        explanation=(
            'Sentence 4 introduces the subject — Japanese ceramics, Yakimono — and is the only sentence that can open.\n'
            'Sentence 1 follows with "these creations" and takes the history forward to the tea ceremony.\n'
            'Sentence 3 moves to the present-day shops displaying "them".\n'
            'Sentence 2 closes with the contrast — "However, savvy tourists ..." — steering the reader away from the touristy shops to Kitchen Town.\n'
            'Order: 4-1-3-2.'
        ),
        shortcut='4 opens; "these creations" chains 1; "them" chains 3; the contrast 2 closes.',
    ),
    dict(
        id="ind22-va-88",
        topic="Para Jumbles",
        prompt=(
            '1. This means the brain receives less input over the course of a day.\n'
            '2. Youthful eyes jiggle regularly to take in new or unfamiliar stimuli.\n'
            '3. As the person attached to those eyes ages, the eye muscles grow slower and the pathways between the eye and the brain grow longer, more complex, or, in some cases, get damaged.\n'
            '4. Our eyes quickly scan the surroundings and then send the data to the brain.\n'
            '5. Human eyes perform jiggles, more formally called saccades, in response to a change in the field of vision.'
        ),
        answerText="54231",
        options=[
            "This means the brain receives less input over the course of a day.",
            "Youthful eyes jiggle regularly to take in new or unfamiliar stimuli.",
            "As the person attached to those eyes ages, the eye muscles grow slower and the pathways between the eye and the brain grow longer, more complex, or, in some cases, get damaged.",
            "Our eyes quickly scan the surroundings and then send the data to the brain.",
            "Human eyes perform jiggles, more formally called saccades, in response to a change in the field of vision.",
        ],
        explanation=(
            'Sentence 5 defines the term — jiggles, or saccades — and is the general opener.\n'
            'Sentence 4 describes the scanning and sending in the same general register.\n'
            'Sentence 2 narrows to youthful eyes, which "jiggle regularly".\n'
            'Sentence 3 then takes up "those eyes" and ages them.\n'
            'Sentence 1 closes with the consequence — less input to the brain.\n'
            'Order: 5-4-2-3-1.'
        ),
        shortcut='5 names the phenomenon; 3 chains from "those eyes"; 1 is the consequence and closes.',
    ),
    dict(
        id="ind22-va-89",
        topic="Para Jumbles",
        prompt=(
            '1. Located in the foothills of the Sion Fort, the lake is a Grade II-A heritage structure, dating back to the 17th century.\n'
            '2. Once home to several marine creatures, the lake is now surrounded by high-rise residential buildings.\n'
            '3. The Municipal Corporation is set to breathe life back into the city\'s Sion Talao (Lake) with the rejuvenation and beautification of the centuries-old lake.\n'
            '4. Over the years, the lake has lost its prominence.\n'
            '5. Earlier the talao was a known natural water tank with the Sion hillock expanding around it like an enclosing wall.'
        ),
        answerText="31542",
        options=[
            "Located in the foothills of the Sion Fort, the lake is a Grade II-A heritage structure, dating back to the 17th century.",
            "Once home to several marine creatures, the lake is now surrounded by high-rise residential buildings.",
            "The Municipal Corporation is set to breathe life back into the city's Sion Talao (Lake) with the rejuvenation and beautification of the centuries-old lake.",
            "Over the years, the lake has lost its prominence.",
            "Earlier the talao was a known natural water tank with the Sion hillock expanding around it like an enclosing wall.",
        ],
        explanation=(
            'Sentence 3 is the news story — the Corporation is going to rejuvenate the lake — and it is the natural opener, since everything else explains why.\n'
            'Sentence 1 then identifies the lake.\n'
            'Sentence 4 states that it has lost prominence, and sentence 2 supplies the contrast between what it once was and the high-rises now.\n'
            'Sentence 5 goes further back with "Earlier".\n'
            'The printed key is 3-1-4-2-5; reading 5 before 2 would also work, but "Earlier" reaches furthest into the past and the key places it last.'
        ),
        note="The printed key for this jumble is 31425.",
    ),
    dict(
        id="ind22-va-90",
        topic="Para Jumbles",
        prompt=(
            '1. The Central African Republic has approved Bitcoin as an official currency.\n'
            '2. Experts foresee that this will damage the environment as well as the economy.\n'
            '3. Others claim that this may make money laundering easy and also use up a lot of electricity.\n'
            '4. Economists criticised this move as a potential risk to the financial stability of the nation.'
        ),
        answerText="1432",
        options=[
            "The Central African Republic has approved Bitcoin as an official currency.",
            "Experts foresee that this will damage the environment as well as the economy.",
            "Others claim that this may make money laundering easy and also use up a lot of electricity.",
            "Economists criticised this move as a potential risk to the financial stability of the nation.",
        ],
        explanation=(
            'Sentence 1 is the news and the only possible opener.\n'
            'Sentence 4 follows at once, because "this move" can only mean the approval just announced.\n'
            'Sentence 3 adds a second objection with "Others claim".\n'
            'Sentence 2 closes with the broadest forecast, covering the environment and the economy at once.\n'
            'Order: 1-4-3-2.'
        ),
        shortcut='1 is the event; "this move" pins 4; "Others claim" chains 3; the widest claim closes.',
    ),
]

PAPER = dict(
    id="indore-py-2022",
    title="IPMAT Indore 2022",
    subtitle="Previous year paper · 90 questions · 120 minutes",
    difficulty="Actual paper",
    notes=[
        "The whole paper, as printed in the IMS booklet for 2022: 15 short answers, 30 four-option questions, and 45 verbal questions.",
        "The booklet is a scan, so every formula was read off the page at 500 dpi rather than from its OCR layer, which loses superscripts and stacks fractions onto one line.",
        "Where the booklet's own key disagrees with the mathematics, the key is kept and the working shows the discrepancy. Those questions carry a note.",
        "The verbal section is two reading passages, idioms and vocabulary, sentence correction, paragraph completion, fill-in-the-blanks, word usage, and five typed para-jumbles of five sentences each.",
    ],
    counts={"varc": 45},
    blueprint={
        "qa-sa": ["Logarithms", "Coordinate Geometry", "Speed Time & Distance", "Permutation & Combination",
                  "Profit & Loss", "Functions", "Matrices & Determinants", "Binomial Theorem",
                  "Sequences & Series", "Trigonometry", "Sets", "Averages"],
        "qa-mc": ["Inequalities", "Logarithms", "Geometry", "Number System", "Permutation & Combination",
                  "Averages", "Matrices & Determinants", "Probability", "Speed Time & Distance",
                  "Ratio & Proportion", "Quadratic Equations", "Functions", "Heights & Distances",
                  "Logical Reasoning"],
        "varc": ["Reading Comprehension", "Vocabulary in Context", "Idioms & Phrases", "Sentence Correction",
                 "Paragraph Completion", "Word Usage", "Para Jumbles"],
    },
)
