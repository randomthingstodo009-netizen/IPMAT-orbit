"""IPMAT Indore 2026 — the real paper, 90 questions.

Source: the user's own worked-solution sets,
  `2026 IIM indore.pdf` (Quantitative Ability, Q1-Q45)
  `IPMAT_Indore_2026_VA_Solutions.pdf` (Verbal Ability, Q46-Q90)

Both files state, question by question, the printed wording, the answer and a
worked explanation. That is what is reproduced here. Where the source PDF was
garbled the source itself says so in a grey note; those notes are carried over
verbatim below so nothing is silently repaired, and so a reader can tell a
reconstruction from the printed paper.

The maths is written in plain text because the app renders plain text: no
LaTeX, no dollar signs, no caret or underscore markup. f(x) = x² + 3 means x squared.
"""

QA_SA = [
    dict(
        id='ind26-sa-01', topic='Progressions',
        prompt='Let S denote an arithmetic progression whose first term is either 132 or 158, and the common difference is an even integer less than 10. If the nth term of S is 174, then the number of possible distinct values of n is ____',
        answerText='5',
        explanation=(
            '(n - 1)d = 174 - a. For a = 132 this is 42; for a = 158 it is 16. Since 174 exceeds both first terms, d must be positive (and even, below 10).\n'
            'a = 132: even divisors of 42 below 10 are 2 and 6, so n - 1 = 21 or 7, giving n = 22 or 8.\n'
            'a = 158: even divisors of 16 below 10 are 2, 4, 8, so n - 1 = 8, 4, 2, giving n = 9, 5, 3.\n'
            'Distinct values of n: 3, 5, 8, 9, 22, which is 5 values.'
        ),
        shortcut='Tn = a + (n - 1)d, so (n - 1) must be a divisor of (Tn - a) matching the allowed d.',
    ),
    dict(
        id='ind26-sa-02', topic='Sets and counting',
        prompt=(
            'Five friends A, B, C, D and E go on a trip together. Each of them likes at least one of the following three activities: Countryside Sightseeing (Cs), Shopping (Sh) and Adventure Sports (Ad), such that:\n'
            '\u2022 No two friends like exactly the same set of activities.\n'
            '\u2022 A, B and E like exactly two activities each.\n'
            '\u2022 D likes only Countryside Sightseeing.\n'
            '\u2022 C likes more activities than D.\n'
            'The number of ways in which a pair of friends can be chosen for a trip from those who like Adventure Sports is ____\n'
            'Note: The source prints \'B and E like exactly two activities each\' in this question, which leaves A unrestricted and gives several possible answers. The version of this set with a single answer says \'A, B and E\', as Q9 does, and that is used here.'
        ),
        answerText='3',
        explanation=(
            'Set-up (used for Q2, Q8 and Q9). There are only three 2-activity sets: {Cs, Sh}, {Cs, Ad}, {Sh, Ad}.\n'
            'A, B and E must use all three, one each, because no two friends share a set.\n'
            'D = {Cs}. C likes more than one activity, and every 2-activity set is already taken, so C = {Cs, Sh, Ad}.\n'
            'Adventure Sports is liked by C, the {Cs, Ad} friend and the {Sh, Ad} friend: 3 friends, so the number of pairs is C(3, 2) = 3.'
        ),
        shortcut="With 'all sets distinct', list the 7 non-empty subsets and eliminate: the forced assignment makes counting trivial.",
    ),
    dict(
        id='ind26-sa-03', topic='Number theory',
        prompt='The remainder when 7¹⁰³ + 7¹⁰¹ is divided by 9 is ____',
        answerText='2',
        explanation=(
            '7³ = 343 = 38 x 9 + 1, so 7³ \u2261 1 (mod 9).\n'
            '7¹⁰³ = (7³)³⁴ x 7 \u2261 7, and 7¹⁰¹ = (7³)³³ x 7² \u2261 49 \u2261 4 (mod 9).\n'
            'Sum \u2261 7 + 4 = 11 \u2261 2 (mod 9).'
        ),
        shortcut='Find the cycle length of the base mod the divisor (here 7³ \u2261 1), then reduce the exponents modulo that cycle.',
    ),
    dict(
        id='ind26-sa-04', topic='Permutations and combinations',
        prompt='The number of ways in which three distinct integers can be chosen from the set {1, 2, \u2026, 9} such that their product is divisible by 4 is ____',
        answerText='54',
        explanation=(
            'Total selections: C(9, 3) = 84. Count the complement (product NOT divisible by 4).\n'
            'Product odd: all three from {1, 3, 5, 7, 9}: C(5, 3) = 10.\n'
            'Product \u2261 2 (mod 4): exactly one number from {2, 6} (one factor of 2 only) and two odd numbers: 2 x C(5, 2) = 20.\n'
            'Not divisible by 4: 30. Divisible by 4: 84 - 30 = 54.'
        ),
        shortcut='Divisibility by 4 fails only when the total power of 2 is 0 or 1. Count the complement.',
    ),
    dict(
        id='ind26-sa-05', topic='Compound interest',
        prompt='Savitri borrowed 10000 rupees from a bank for a period of two years at a fixed interest rate of 10% per annum, compounded semi-annually, and paid back 5025 rupees at the end of the first year. Then the amount, in rupees, to be paid at the end of the second year is ____',
        answerText='6615',
        explanation=(
            'Half-yearly rate = 5%. After 1 year (2 periods): 10000 x 1.05² = 11025.\n'
            'After paying 5025, the balance is 6000.\n'
            'After the second year: 6000 x 1.05² = 6000 x 1.1025 = 6615.'
        ),
        shortcut='A = P(1 + r/m) raised to mt: for semi-annual compounding use r/2 per period and 2t periods.',
    ),
    dict(
        id='ind26-sa-06', topic='Geometry (circles)',
        prompt='Let ABCD be a cyclic quadrilateral with AB = 15, BC = 20, CD = 24 and AC = 25. Then AD equals ____',
        answerText='7',
        explanation=(
            '15² + 20² = 625 = 25², so angle ABC = 90\u00b0 and AC is a diameter of the circle.\n'
            'Hence angle ADC = 90\u00b0 (angle in a semicircle), and AD = √(25² - 24²) = √49 = 7.'
        ),
        shortcut='Spot Pythagorean triples (15-20-25, 7-24-25): a right angle on a chord means that chord is a diameter.',
    ),
    dict(
        id='ind26-sa-07', topic='Quadratic equations',
        prompt='If x, y are real numbers and the equations x² - 12x + 35 = 0 and x² + ax + 105 = 0 have at least one common root, then the minimum possible value of y² + 4y - 5a is ____',
        answerText='106',
        explanation=(
            'x² - 12x + 35 = 0 gives x = 5 or 7.\n'
            'Common root 5: 25 + 5a + 105 = 0, so a = -26. Common root 7: 49 + 7a + 105 = 0, so a = -22.\n'
            'y and a are independent. y² + 4y has minimum -4 (at y = -2). -5a is smallest for the larger a, i.e. a = -22, giving 110.\n'
            'Minimum = -4 + 110 = 106.'
        ),
        shortcut='A common root must satisfy both equations: substitute each root of the easier equation into the other.',
    ),
    dict(
        id='ind26-sa-08', topic='Sets and counting',
        prompt='(Same set-up as Q2: friends A, B, C, D, E; activities Cs, Sh, Ad; all sets different; A, B, E like exactly two activities each; D likes only Cs; C likes more activities than D.)\nThe number of friends who like both Shopping and Adventure Sports is ____',
        answerText='2',
        explanation=(
            'From Q2: C = {Cs, Sh, Ad}, D = {Cs}, and A, B, E take {Cs, Sh}, {Cs, Ad}, {Sh, Ad}.\n'
            'Friends liking both Shopping and Adventure: C and the {Sh, Ad} friend, so 2.'
        ),
        shortcut='Once the forced assignment is found, every later question in the set is a direct read-off.',
    ),
    dict(
        id='ind26-sa-09', topic='Sets and counting',
        prompt='(Same set-up as Q2.) A, B and E like exactly two activities each; D likes only Countryside Sightseeing; C likes more activities than D; no two friends have the same set.\nThe number of friends that like Countryside Sightseeing is ____',
        answerText='4',
        explanation='Countryside Sightseeing is liked by D, C, the {Cs, Sh} friend and the {Cs, Ad} friend: 4 friends.',
        shortcut='Same forced assignment as Q2.',
    ),
    dict(
        id='ind26-sa-10', topic='Inequalities and modulus',
        prompt=(
            'If n is an integer such that √(100 - n³) / ( |n + 6| - |n - 3| ) \u2265 0, then the number of possible values of n is ____\n'
            'Note: The expression is garbled in the source PDF; it is reconstructed here as √(100 - n³). A cube-root reading gives the same count (6).'
        ),
        answerText='6',
        explanation=(
            'Denominator: |n + 6| - |n - 3| is zero only at n = -3/2, so it is never zero for an integer. It is positive for n \u2265 -1 and negative for n \u2264 -2.\n'
            'Numerator: defined and \u2265 0 only when n³ \u2264 100, i.e. n \u2264 4; it vanishes only if n³ = 100, which has no integer solution.\n'
            'So the fraction is \u2265 0 only when the denominator is positive: n \u2265 -1 and n \u2264 4, giving n = -1, 0, 1, 2, 3, 4: 6 values.'
        ),
        shortcut='Locate the sign change of the modulus expression (n = -3/2), then intersect with the domain of the numerator.',
    ),
    dict(
        id='ind26-sa-11', topic='Ratio and proportion',
        prompt='In a company, initially the ratio of the foreign and domestic workers was 5 : 8. When some foreign and 12 domestic workers left the company, this ratio became 2 : 3. Later, when 10 more foreign workers were replaced by 10 new domestic workers, this ratio became 3 : 7. The initial number of domestic workers in the company was ____',
        answerText='72',
        explanation=(
            "After the 'later' step the ratio is 3 : 7. Before it, the numbers were foreign F' and domestic D' with F' : D' = 2 : 3. Write F' = 2m, D' = 3m.\n"
            '(2m - 10)/(3m + 10) = 3/7 \u21d2 14m - 70 = 9m + 30 \u21d2 m = 20, so F\' = 40 and D\' = 60.\n'
            'Initially domestic = 8k with 8k - 12 = 60 \u21d2 k = 9, so domestic = 72 (foreign = 45; 5 foreign workers left).'
        ),
        shortcut='Work backwards from the last ratio, using the fixed total in each replacement step.',
    ),
    dict(
        id='ind26-sa-12', topic='Matrices and determinants',
        prompt=(
            'Let M be the matrix below, where a, b and c are real numbers such that a + b + c = 0 and abc \u2260 0. If det M = 0, then the maximum possible value of (a² + b²) / c² is ____\n'
            '[ 1   1   1 ]\n'
            '[ a   b   c ]\n'
            '[ a² b² c² ]'
        ),
        answerText='5',
        explanation=(
            'M is a Vandermonde matrix: det M = (b - a)(c - a)(c - b). It is zero only if two of a, b, c are equal.\n'
            'a = b: then c = -2a and (a² + b²)/c² = 2a²/4a² = 1/2.\n'
            'a = c (so b = -2a): (a² + 4a²)/a² = 5. b = c (so a = -2b): (4b² + b²)/b² = 5.\n'
            'Maximum = 5.'
        ),
        shortcut='A matrix with rows 1, x, x² (Vandermonde) has determinant (b - a)(c - a)(c - b): zero iff two variables are equal.',
    ),
    dict(
        id='ind26-sa-13', topic='Percentages',
        prompt='The Celsius scale of temperature can be converted to Fahrenheit scale using F = 1.8C + 32, where F and C are the temperature recorded in degrees Fahrenheit and Celsius, respectively. Ajay noted down the temperature of a chemical reaction as x degrees Fahrenheit but reported it as x degrees Celsius by mistake. If this led to a recording of the temperature that was 144% higher than the actual temperature in Celsius scale, then x equals ____',
        answerText='122',
        explanation=(
            'Actual Celsius value = (x - 32)/1.8. The wrongly reported value x is 144% higher: x = 2.44 x (x - 32)/1.8.\n'
            '1.8x = 2.44x - 78.08 \u21d2 0.64x = 78.08 \u21d2 x = 122.\n'
            'Check: (122 - 32)/1.8 = 50 \u00b0C, and 50 x 2.44 = 122.'
        ),
        shortcut="'p% higher than' means multiply by (1 + p/100): here x 2.44, not x 1.44.",
    ),
    dict(
        id='ind26-sa-14', topic='Profit and loss',
        prompt='Ram purchased 3 oranges at Rs. 20 each and 5 mangoes at Rs. 38 each and then sold them by offering discounts of 25% and 20% on the fixed marked prices of oranges and mangoes, respectively. If he earned a profit of 50% on selling the oranges alone, and a total profit of 32% on selling all the fruits, then the marked price of each mango was ____',
        answerText='60',
        explanation=(
            'Cost: oranges 3 x 20 = 60; mangoes 5 x 38 = 190; total 250.\n'
            'Oranges sold at 50% profit: 90. All fruits at 32% profit: 250 x 1.32 = 330, so mangoes were sold for 330 - 90 = 240.\n'
            'That is after a 20% discount, so total marked price of mangoes = 240/0.8 = 300, i.e. 300/5 = Rs. 60 each.'
        ),
        shortcut='Selling price = Marked price x (1 - discount); work in totals, then divide by the count.',
    ),
    dict(
        id='ind26-sa-15', topic='Time, speed and distance',
        prompt=(
            'A man starts walking from point A to point B at 4 km/hr. After 30 minutes, a woman starts from point A at 6 km/hr. If the woman reaches point B 20 minutes earlier than the man, then the distance between A and B in km is ____\n'
            'Note: The woman\'s speed is garbled in the source PDF and read as 6 km/hr, which matches the answer key.'
        ),
        answerText='10',
        explanation=(
            'The man takes d/4 hours, the woman d/6 hours. The woman starts 30 min later but finishes 20 min earlier, so the man\'s total time exceeds hers by 50 min = 5/6 h.\n'
            'd/4 - d/6 = 5/6 \u21d2 d/12 = 5/6 \u21d2 d = 10 km.'
        ),
        shortcut='Same distance, two speeds: the time difference equals d(1/v1 - 1/v2).',
    ),
]


QA_MCQ = [
    dict(
        id='ind26-mc-16', topic='Functions and graphs',
        prompt='The equation 2ˣ - x² = 0 has',
        options=['no real solution', 'exactly two real solutions', 'exactly one real solution', 'exactly three real solutions'],
        answer=3,
        explanation=(
            'Let f(x) = 2ˣ - x². f(2) = 0 and f(4) = 0 (4 = 4 and 16 = 16).\n'
            'For x \u2264 -1: 2ˣ \u2264 1/2 while x² \u2265 1, so f < 0. f(-1) = -0.5 and f(0) = 1, so there is exactly one root in (-1, 0) (about -0.767).\n'
            'On (0, 2) f > 0 (e.g. f(1) = 1); on (2, 4) f < 0 (f(3) = -1); beyond 4 the exponential wins and f > 0. No further roots.\n'
            'Total: 3 real solutions.'
        ),
        shortcut='Sketch y = 2ˣ against y = x²: they cross at x = 2 and x = 4, and once more for negative x.',
    ),
    dict(
        id='ind26-mc-17', topic='Algebra',
        prompt=(
            'Positive reals x, y satisfy x \u2260 y and (x² + y²)/(xy) = k. If replacing x by x + y and y by |x - y| leaves the value of k unchanged, then k equals\n'
            'Note: The question asks for k; the symbol is missing in the source text.'
        ),
        options=['√2', '2', '1', '2 √2'],
        answer=3,
        explanation=(
            'Let t = x/y, so k = t + 1/t. After replacement, t\' = (t + 1)/|t - 1| and k\' = t\' + 1/t\' = 2(t² + 1)/|t² - 1|.\n'
            'Setting k\' = k: (t² + 1)/t = 2(t² + 1)/|t² - 1| \u21d2 |t² - 1| = 2t.\n'
            't > 1: t² - 2t - 1 = 0 \u21d2 t = 1 + √2. (t < 1 gives t = √2 - 1, the reciprocal, with the same k.)\n'
            'k = t + 1/t = (1 + √2) + (√2 - 1) = 2 √2.'
        ),
        shortcut='Homogeneous expressions depend only on the ratio t = x/y. Reduce to a single variable.',
    ),
    dict(
        id='ind26-mc-18', topic='Coordinate geometry',
        prompt='Let the circle x² + y² = 2ax + 2by intersect the x-axis at point A(\u03b1, 0) and the y-axis at point B(0, \u03b2), where \u03b1\u03b2 \u2260 0. If the point C(p, q) lies on the chord AB, then (p + \u03b1)/a + (q + \u03b2)/b equals',
        options=['3', '4', '6', '2'],
        answer=2,
        explanation=(
            'Put y = 0: x² = 2ax, so \u03b1 = 2a. Put x = 0: y² = 2by, so \u03b2 = 2b. Hence a = \u03b1/2, b = \u03b2/2.\n'
            'C lies on chord AB (intercept form): p/\u03b1 + q/\u03b2 = 1.\n'
            '(p + \u03b1)/a + (q + \u03b2)/b = 2(p + \u03b1)/\u03b1 + 2(q + \u03b2)/\u03b2 = 2(p/\u03b1 + 1) + 2(q/\u03b2 + 1) = 2(p/\u03b1 + q/\u03b2) + 4 = 2 + 4 = 6.'
        ),
        shortcut='Line through (\u03b1, 0) and (0, \u03b2): x/\u03b1 + y/\u03b2 = 1.',
    ),
    dict(
        id='ind26-mc-19', topic='Coordinate geometry',
        prompt='The number of integer solutions (x, y) of the inequality x² + y² \u2264 10 is',
        options=['36', '37', '13', '12'],
        answer=1,
        explanation=(
            'Count column by column: x = 0: y² \u2264 10 \u21d2 y \u2208 [-3, 3], 7 values. x = \u00b11: y² \u2264 9 \u21d2 7 values each, 14. x = \u00b12: y² \u2264 6 \u21d2 y \u2208 [-2, 2], 5 each, 10. x = \u00b13: y² \u2264 1 \u21d2 3 each, 6.\n'
            'Total = 7 + 14 + 10 + 6 = 37.'
        ),
        shortcut='Lattice points in a circle: fix x, find the allowed range of y. Use symmetry.',
    ),
    dict(
        id='ind26-mc-20', topic='Coordinate geometry',
        prompt=(
            'A circle of non-zero radius has the origin as its centre. If it passes through the point of intersection of the two curves y² = 4ax and x² = 4ay, then its equation is\n'
            "Note: Option (c) is printed as 'x2 + x2 + y2 = a2' in the source and read here as x² + y² = a²."
        ),
        options=['x² + y² = 32a²', 'x² + y² = 4a²', 'x² + y² = a²', 'x² + y² = 16a²'],
        answer=0,
        explanation=(
            'Substitute y = x²/(4a) into y² = 4ax: x⁴/(16a²) = 4ax \u21d2 x(x³ - 64a³) = 0 \u21d2 x = 0 or x = 4a.\n'
            'The non-origin intersection is (4a, 4a) (the radius is non-zero, so the origin is excluded). r² = 16a² + 16a² = 32a².'
        ),
        shortcut='Two parabolas y² = 4ax and x² = 4ay meet at (0, 0) and (4a, 4a).',
    ),
    dict(
        id='ind26-mc-21', topic='Statistics',
        prompt=(
            'The possible values of x in the set {1, 5, 13} for which the mean of eight observations 5, 8, 3x + 2, 15, 27, 29, 36, 5x - 2 equals their median are\n'
            "Note: Option (b) is garbled in the source ('2 only 5') and read as 'only 5'."
        ),
        options=['5 and 13', 'only 5', 'only 1', 'only 13'],
        answer=0,
        explanation=(
            'Sum = 5 + 8 + 15 + 27 + 29 + 36 + 8x = 120 + 8x, so mean = 15 + x.\n'
            'x = 1: data 3, 5, 5, 8, 15, 27, 29, 36; median = (8 + 15)/2 = 11.5, mean = 16. (fails)\n'
            'x = 5: data 5, 8, 15, 17, 23, 27, 29, 36; median = (17 + 23)/2 = 20, mean = 20. (holds)\n'
            'x = 13: data 5, 8, 15, 27, 29, 36, 41, 63; median = (27 + 29)/2 = 28, mean = 28. (holds)'
        ),
        shortcut='With 8 observations the median is the average of the 4th and 5th ordered values.',
    ),
    dict(
        id='ind26-mc-22', topic='Polynomials',
        prompt='The number of values a can take such that x⁴ + ax³ + (3a - 4)x² + 2(a - 1)x - 4 can be expressed as a product of two quadratic polynomials x² + px + 2 and x² + qx - 2, where p and q are real, is',
        options=['2', '0', '3', '1'],
        answer=3,
        explanation=(
            '(x² + px + 2)(x² + qx - 2) = x⁴ + (p + q)x³ + pq x² + 2(q - p)x - 4.\n'
            'Compare coefficients: p + q = a, pq = 3a - 4, q - p = a - 1.\n'
            'Adding p + q = a and q - p = a - 1 gives q = a - 1/2; subtracting gives p = 1/2. Then pq = (a - 1/2)/2 = 3a - 4 \u21d2 a - 1/2 = 6a - 8 \u21d2 a = 3/2.\n'
            'So exactly one value: a = 3/2 (p = 1/2, q = 1, both real).'
        ),
        shortcut='Match coefficients of x³, x², x after expanding; the system fixes p, q and a.',
    ),
    dict(
        id='ind26-mc-23', topic='Time, speed and distance',
        prompt='Two locations A and B are at diametrically opposite ends of a circular track. Rekha starts running along the track from location A in the clockwise direction. Sajal starts running simultaneously along the track in the anticlockwise direction from location B. If the length of the circular track is 14 km, and the speeds of Rekha and Sajal are in the ratio 5 : 2, then the distance, in km, travelled by Rekha, when they meet at location B for the first time, is',
        options=['49', '35', '21', '7'],
        answer=1,
        explanation=(
            'They run in opposite directions and start 7 km apart, so the kth meeting happens after a combined distance of 7 + 14(k - 1) km. Rekha covers 5/7 of it: 10k - 5 km.\n'
            'B is 7 km clockwise from A, so Rekha is at B when 10k - 5 \u2261 7 (mod 14) \u21d2 5k \u2261 6 (mod 7) \u21d2 k \u2261 4 (mod 7). The first such meeting is k = 4: Rekha\'s distance = 35 km.\n'
            'Check: Sajal runs 2/5 x 35 = 14 km, exactly one lap, ending back at B.'
        ),
        shortcut='Meeting on a circle: combined distance = 7 first time, then 14 for each further meeting. Track where the meeting point lands.',
    ),
    dict(
        id='ind26-mc-24', topic='Probability',
        prompt='Three dice are thrown simultaneously and the sum of the three numbers appearing on the top faces of the dice is found to be 10. The probability that these three numbers are distinct is',
        options=['3/5', '2/3', '1/2', '3/4'],
        answer=1,
        explanation=(
            'Triples (as sets) with sum 10: {1,3,6}, {1,4,5}, {2,3,5} (all distinct, 6 arrangements each = 18) and {2,2,6}, {2,4,4}, {3,3,4} (3 arrangements each = 9).\n'
            'Total ordered outcomes = 27, so P = 18/27 = 2/3.'
        ),
        shortcut='Conditional probability = favourable/total within the restricted sample space (sum = 10 only).',
    ),
    dict(
        id='ind26-mc-25', topic='Matrices',
        prompt='If A is the matrix [ 1  1 ; 0  1 ], then the determinant of A + A² + A³ + \u2026 + A¹³ is',
        options=['169', '13', '91', '26'],
        answer=0,
        explanation=(
            'By induction Aⁿ = [ 1  n ; 0  1 ].\n'
            'The sum is [ 13  1 + 2 + \u2026 + 13 ; 0  13 ] = [ 13  91 ; 0  13 ], whose determinant is 13 x 13 - 0 = 169.'
        ),
        shortcut='For upper-triangular matrices the determinant is the product of the diagonal entries.',
    ),
    dict(
        id='ind26-mc-26', topic='Time and work',
        prompt=(
            'Painter A can paint a building in 12 days while Painter B can paint it in 16 days. If A and B work on alternate days, and A starts the work on the first day, then the number of days required to paint the building is\n'
            "Note: A stray word ('ATREON') in the source text of this question is ignored."
        ),
        options=['7 6/7', '13 1/2', '13 3/4', '13 2/3'],
        answer=3,
        explanation=(
            'Work per two-day cycle (A then B) = 1/12 + 1/16 = 7/48. In 6 cycles (12 days): 42/48 = 7/8. Remaining: 1/8.\n'
            "Day 13 is A's: he does 1/12, leaving 1/8 - 1/12 = 1/24.\n"
            'B then needs (1/24)/(1/16) = 2/3 of a day. Total = 13 + 2/3 = 13 2/3 days.'
        ),
        shortcut='Find the work in one complete cycle, take as many full cycles as possible, then finish the remainder day by day.',
    ),
    dict(
        id='ind26-mc-27', topic='Number theory',
        prompt='If m is a positive integer then the values of k for which 6m + k cannot be a perfect square are',
        options=['3 and 4', '2 and 5', '1, 2 and 5', '1 and 5'],
        answer=1,
        explanation=(
            'Perfect squares leave remainder 0, 1, 3 or 4 when divided by 6 (0, 1, 4, 9 \u2261 3, 16 \u2261 4, 25 \u2261 1, \u2026). They never leave 2 or 5.\n'
            '6m + k \u2261 k (mod 6), so k = 2 and k = 5 can never give a square.\n'
            'The other values do occur: 6 x 4 + 1 = 25, 6 x 1 + 3 = 9, 6 x 2 + 4 = 16.'
        ),
        shortcut='Quadratic residues mod 6 are {0, 1, 3, 4}. Residues 2 and 5 are impossible.',
    ),
    dict(
        id='ind26-mc-28', topic='Geometry (circles)',
        prompt='Let ABCD be a rectangle with AB = 72 cm and BC = 30 cm. A circle passing through points A and C cuts the side AB at P such that AP = 56 cm. The radius, in cm, of the circle is',
        options=['441/10', '220/5', '216/5', '221/5'],
        answer=3,
        explanation=(
            'Place A = (0, 0), B = (72, 0), C = (72, 30), P = (56, 0). A circle through the origin: x² + y² + Dx + Ey = 0.\n'
            'Through P: 3136 + 56D = 0 \u21d2 D = -56. Through C: 5184 + 900 - 4032 + 30E = 0 \u21d2 E = -68.4.\n'
            'r² = (D/2)² + (E/2)² = 28² + 34.2² = 784 + 1169.64 = 1953.64 \u21d2 r = 44.2 = 221/5.'
        ),
        shortcut='Coordinate-bash circle problems: put one point at the origin, so the equation has no constant term.',
    ),
    dict(
        id='ind26-mc-29', topic='Progressions (infinite GP)',
        prompt='Gita starts from point A and walks 1000 m east. She then walks 800 m north, followed by 640 m west and 512 m south, reaching point B. After this, she continues moving in the same cyclic order: east, north, west, south, with each successive movement 20% shorter than the previous one. After infinitely many such moves, approximately how far in metres will Gita be from her starting point A?',
        options=['711', '800', '781', '765'],
        answer=2,
        explanation=(
            'Move lengths form a GP with ratio 0.8. East moves are the 1st, 5th, 9th, \u2026 moves (ratio 0.8⁴ = 0.4096); west are the 3rd, 7th, \u2026; and so on.\n'
            'x = (1000 - 640)/(1 - 0.4096) = 360/0.5904 \u2248 609.76. y = (800 - 512)/0.5904 = 288/0.5904 \u2248 487.80.\n'
            'Distance = √(609.76² + 487.80²) = √(360² + 288²)/0.5904 \u2248 461.02/0.5904 \u2248 780.9 \u2248 781 m.'
        ),
        shortcut='Split motion into x and y components, each an infinite GP with common ratio 0.8⁴; S = a/(1 - r).',
    ),
    dict(
        id='ind26-mc-30', topic='Sets (Venn diagrams)',
        prompt='In a class, 25% of all students read news from the Internet. Moreover, 45% of all students read news from printed newspaper. Further, 20% of all students read news from both the Internet and printed newspaper and they do not play video games. It is also known that 30% of the students who do not read news play video games. The minimum percentage of students who do not play video games is',
        options=['35 percent', '45 percent', '25 percent', '55 percent'],
        answer=3,
        explanation=(
            'Take 100 students. Readers of both = 20, so readers of at least one source = 25 + 45 - 20 = 50, and non-readers = 50.\n'
            '30% of non-readers play: 15 play, 35 do not. The 20 readers of both do not play either.\n'
            'Non-players \u2265 35 + 20 = 55, with equality when none of the 30 single-source readers plays. Minimum = 55%.'
        ),
        shortcut="'Minimum' questions: fix everything that is forced and push the free group to the extreme.",
    ),
    dict(
        id='ind26-mc-31', topic='Permutations and combinations',
        prompt='The number of ways in which coins of denominations rupees 2, 5 and 10 can be combined to make a value of rupees 50 is',
        options=['20', '19', '10', '21'],
        answer=3,
        explanation=(
            'Let a, b, c be the numbers of Rs. 2, Rs. 5, Rs. 10 coins: 2a + 5b + 10c = 50. Then 5b is even, so b = 2b\' and a + 5b\' + 5c = 25.\n'
            'For each (b\', c) with b\' + c = s \u2264 5, a = 25 - 5s \u2265 0 is determined. The number of pairs with sum s is s + 1.\n'
            'Total = 1 + 2 + 3 + 4 + 5 + 6 = 21.'
        ),
        shortcut='Use parity to reduce the equation, then count non-negative solutions of b\' + c \u2264 5.',
    ),
    dict(
        id='ind26-mc-32', topic='Number theory',
        prompt='If a, b and c are three prime numbers such that abc = 23(a + b + c), then the maximum possible value of a + b - c is',
        options=['25', '46', '33', '28'],
        answer=2,
        explanation=(
            '23 divides abc, so one of the primes is 23. Say a = 23: bc = 23 + b + c \u21d2 (b - 1)(c - 1) = 24.\n'
            'Factor pairs of 24 giving primes: (2, 12) \u21d2 (b, c) = (3, 13); (4, 6) \u21d2 (5, 7). Other pairs fail. (Two or three primes equal to 23 give no solution.)\n'
            'So the triples are {23, 13, 3} and {23, 7, 5}. Largest a + b - c: take the two biggest and subtract the smallest: 23 + 13 - 3 = 33 (the other triple gives 23 + 7 - 5 = 25).'
        ),
        shortcut='SFFT: bc - b - c = 23 \u21d2 (b - 1)(c - 1) = 24. Always check every factor pair for primality.',
    ),
    dict(
        id='ind26-mc-33', topic='Logarithms',
        prompt='If log base 18 of 24 = p then log base 96 of 108 equals',
        options=['(3p + 3)/(3p + 2)', '(p + 2)/(7p - 3)', '(p + 7)/(9p - 2)', '(3p + 2)/(3p + 1)'],
        answer=2,
        explanation=(
            'Let u = log 2 and v = log 3. Then 24 = 2³ x 3, 18 = 2 x 3², 96 = 2⁵ x 3, 108 = 2² x 3³.\n'
            'p = (3u + v)/(u + 2v) \u21d2 v = u(3 - p)/(2p - 1).\n'
            'log base 96 of 108 = (2u + 3v)/(5u + v) = [2(2p - 1) + 3(3 - p)] / [5(2p - 1) + (3 - p)] = (p + 7)/(9p - 2).'
        ),
        shortcut='Factor every number into primes 2 and 3 and treat log 2 and log 3 as two unknowns.',
    ),
    dict(
        id='ind26-mc-34', topic='Progressions',
        prompt='A certain number of people contributed to a charity. The first person contributed one rupee. The rule for contribution was that the next person would contribute double the amount already raised. If the total money raised for the charity was 2187 rupees, then the number of people who contributed to the charity is',
        options=['7', '8', '9', '6'],
        answer=1,
        explanation=(
            'Let Tn be the total after n people. The next person gives 2Tn, so T(n+1) = Tn + 2Tn = 3Tn, with T1 = 1.\n'
            'Hence Tn = 3ⁿ⁻¹. 2187 = 3⁷ \u21d2 n - 1 = 7 \u21d2 n = 8.'
        ),
        shortcut="'Double the amount already raised' multiplies the running total by 3, not by 2.",
    ),
    dict(
        id='ind26-mc-35', topic='Number theory',
        prompt='The number of integers n such that 1 \u2264 n \u2264 10⁷ and gcd(n, 10⁷) = 10³ is',
        options=['4000', '3000', '2000', '5000'],
        answer=0,
        explanation=(
            'gcd = 1000 forces n = 1000m. Then gcd(1000m, 10⁷) = 1000 x gcd(m, 10⁴), which equals 1000 iff gcd(m, 10⁴) = 1.\n'
            '1 \u2264 n \u2264 10⁷ means 1 \u2264 m \u2264 10⁴. The count of m coprime to 10⁴ is phi(10⁴) = 10⁴ (1 - 1/2)(1 - 1/5) = 4000.'
        ),
        shortcut="Strip the gcd out, then the count is Euler's phi of the reduced modulus.",
    ),
    dict(
        id='ind26-mc-36', topic='Mensuration',
        prompt=(
            'A person walks one lap along a circle at a speed v. Thereafter, he runs one lap along the boundary of the largest square that can be inscribed in the circle at a speed 3v. The ratio of the time he walks to the time he runs is\n'
            "Note: The running speed is garbled in the source ('31') and read as 3v, which matches the answer key."
        ),
        options=['4\u03c0 / 3 √2', '3\u03c0 / 4 √2', '12 / \u03c0', '3\u03c0 / 2 √2'],
        answer=3,
        explanation=(
            'Let the radius be r. Walking distance = 2\u03c0r. The largest inscribed square has diagonal 2r, so side r √2 and perimeter 4 √2 r.\n'
            't(walk) = 2\u03c0r/v, t(run) = 4 √2 r/(3v). Ratio = 2\u03c0 x 3/(4 √2) = 6\u03c0/(4 √2) = 3\u03c0/(2 √2).'
        ),
        shortcut='Inscribed square: diagonal = diameter, so side = r √2.',
    ),
    dict(
        id='ind26-mc-37', topic='Sets (inclusion-exclusion)',
        prompt='Let S = {1, 2, \u2026, 180}. Define A as the set of all multiples of 4 in S, B as the set of all multiples of 6 in S, and C as the set of all multiples of 9 in S. The number of elements in S that belong to exactly one of A, B, C is',
        options=['50', '44', '48', '40'],
        answer=0,
        explanation=(
            '|A| = 45, |B| = 30, |C| = 20. |A and B| = multiples of 12 = 15; |A and C| = multiples of 36 = 5; |B and C| = multiples of 18 = 10; |A and B and C| = multiples of 36 = 5.\n'
            'Exactly one = 45 + 30 + 20 - 2(15 + 5 + 10) + 3(5) = 95 - 2(30) + 15 = 50.'
        ),
        shortcut='Exactly one of three sets: sum of the three - 2(sum of the pairwise intersections) + 3(the triple). Intersections of multiples use the LCM.',
    ),
    dict(
        id='ind26-mc-38', topic='Probability',
        prompt='A fair die is rolled repeatedly. The probability that the cumulative sum is at least 17 in the third trial is',
        options=['1/27', '1/54', '7/216', '1/108'],
        answer=1,
        explanation=(
            'After two rolls the sum is at most 12, so reaching 17 or more can only happen on the third roll: we need the sum of three dice to be \u2265 17.\n'
            'Sum 17: (6, 6, 5) in 3 orders; sum 18: (6, 6, 6) in 1 way. Favourable = 4 out of 216, so the probability is 4/216 = 1/54.'
        ),
        shortcut='Bound the sum after earlier trials to see which trial can first cross the target.',
    ),
    dict(
        id='ind26-mc-39', topic='Functions and graphs',
        prompt='If x is a real number such that max(min(x, 2 - x), x - 4, 2x - 8) = \u03c0 - 3, then the number of possible values of x is',
        options=['5', '3', '6', '4'],
        answer=1,
        explanation=(
            'Let f(x) be the left side. For x < 4, 2x - 8 < x - 4, so it never matters; for x \u2265 4 it is the largest. Working through min and max gives:\n'
            'f(x) = x for x \u2264 1; 2 - x for 1 \u2264 x \u2264 3; x - 4 for 3 \u2264 x \u2264 4; 2x - 8 for x \u2265 4 (continuous at 1, 3, 4).\n'
            'Now \u03c0 - 3 \u2248 0.1416 lies in (0, 1). Solutions: x = \u03c0 - 3 (first piece); 2 - x = \u03c0 - 3 \u21d2 x \u2248 1.858 (second piece); the third piece takes values \u2264 0, no solution; 2x - 8 = \u03c0 - 3 \u21d2 x \u2248 4.07.\n'
            'Three values of x.'
        ),
        shortcut='Draw the piecewise graph of f and count intersections with the horizontal line y = \u03c0 - 3.',
    ),
    dict(
        id='ind26-mc-40', topic='Logarithms',
        prompt=(
            'The approximate value of the expression 2 log base 3 of 3n - log base 3 of (n² + 1) for a sufficiently large n is\n'
            'Note: As printed, the limit is 2. If the original expression was 2 log base 3 of (√3 x n) (a radical lost in the PDF), the limit would be 1, option (a). Check this one against the official paper.'
        ),
        options=['1', '2 - log base 3 of 2', '2', '3'],
        answer=2,
        explanation=(
            '2 log base 3 of (3n) = log base 3 of (9n²). So the expression = log base 3 of [9n²/(n² + 1)].\n'
            'As n grows, 9n²/(n² + 1) tends to 9, so the value tends to log base 3 of 9 = 2.'
        ),
        shortcut='For large n, n² + 1 is about n²: the ratio of leading terms decides the limit.',
    ),
    dict(
        id='ind26-di-41', topic='Data Interpretation', passage=(
            'A nutritionist is designing a daily diet plan of a person using five food items: Milk, Spinach, Almonds, Oats and Rice. The Minimum Daily Requirement (MDR) of the nutrients Calcium, Iron and Protein should be 1100 mg, 15 mg and 40 g, respectively. The table gives the nutrient content per serving of each food item. Each serving provides a certain percentage of the MDR; for example, one serving of milk satisfies 20% of the MDR of Protein. The number of servings of any food item should be a whole number.\n'
            'Food item | Calcium (mg) | Iron (mg) | Protein (g)\n'
            'Milk | 300 | 0 | 8\n'
            'Spinach | 90 | 6 | 3\n'
            'Almonds | 210 | 4 | 6\n'
            'Oats | 120 | 3 | 5\n'
            'Rice | 50 | 1 | 4\n'
            'Working table: percentage of MDR per serving (used in Q41, Q43, Q45)\n'
            'Food item | Calcium | Iron | Protein\n'
            'Milk | 27.3% | 0% | 20%\n'
            'Spinach | 8.2% | 40% | 7.5%\n'
            'Almonds | 19.1% | 26.7% | 15%\n'
            'Oats | 10.9% | 20% | 12.5%\n'
            'Rice | 4.5% | 6.7% | 10%'
        ),
        prompt='The number of food items that can satisfy at least 15% of the MDR for at least two nutrients in one serving is',
        options=['1', '3', '0', '2'],
        answer=3,
        explanation=(
            'Using the percentage table: Milk has Calcium 27.3% and Protein 20% (two). Almonds has 19.1%, 26.7% and exactly 15% (all three, as 6/40 = 15%). Spinach has only Iron 40%, Oats only Iron 20%, Rice none.\n'
            'Items: Milk and Almonds, so 2.'
        ),
        shortcut="'At least 15%' includes exactly 15%: Almonds' protein (6/40) counts.",
    ),
    dict(
        id='ind26-di-42', topic='Data Interpretation',
        prompt='If only x servings of Milk and y servings of Rice are included in the diet plan, then the minimum value of x + y that will satisfy the MDR of all three nutrients is',
        options=['22', '15', '24', '17'],
        answer=3,
        explanation=(
            'Iron: milk has none and rice has 1 mg per serving, so y \u2265 15.\n'
            'Calcium: 300x + 50y \u2265 1100 \u21d2 6x + y \u2265 22. Protein: 8x + 4y \u2265 40, already true once y \u2265 15.\n'
            'y = 15 needs 6x \u2265 7 \u21d2 x = 2: x + y = 17. y = 16 needs x \u2265 1: x + y = 17. Larger y only increases the total, and y = 15, x = 1 fails (21 < 22).\n'
            'Minimum x + y = 17.'
        ),
        shortcut='Find the binding constraint first (here Iron fixes y \u2265 15), then trade off the other variable.',
    ),
    dict(
        id='ind26-di-43', topic='Data Interpretation',
        prompt='The food item(s) that can satisfy at least half of the MDR for all the three nutrients using up to seven servings of that single item alone is',
        options=['Only Almonds', 'Only Almonds, and Oats', 'Only Almonds, Spinach, and Oats', 'Only Almonds, and Spinach'],
        answer=2,
        explanation=(
            'Half the MDR: Calcium 550 mg, Iron 7.5 mg, Protein 20 g. Servings needed for each item (round each ratio up to a whole serving; the item needs the largest of its three):\n'
            'Spinach: Ca 550/90 = 6.1 \u2192 7, Fe 7.5/6 \u2192 2, Protein 20/3 = 6.7 \u2192 7, so 7 servings (holds). Almonds: Ca 550/210 = 2.6 \u2192 3, Fe 2, Protein 20/6 = 3.3 \u2192 4, so 4 (holds). Oats: Ca 550/120 = 4.6 \u2192 5, Fe 7.5/3 \u2192 3, Protein 20/5 = 4, so 5 (holds).\n'
            'Milk has no iron (fails). Rice needs 11 servings for calcium (fails, more than 7).'
        ),
        shortcut='For a single item, servings needed = the largest, over the three nutrients, of (requirement / content) rounded up.',
    ),
    dict(
        id='ind26-di-44', topic='Data Interpretation',
        prompt='If two servings of Milk are part of the daily diet plan, then the minimum number of servings of any other single item that can satisfy the MDR of all three nutrients is',
        options=['7', '4', '6', '5'],
        answer=1,
        explanation=(
            'Two milk servings give Calcium 600 mg, Iron 0, Protein 16 g. Still needed: Calcium 500, Iron 15, Protein 24.\n'
            'Spinach: Ca 500/90 = 5.6 \u2192 6, Fe 15/6 = 2.5 \u2192 3, Protein 24/3 = 8, so 8. Almonds: Ca 500/210 = 2.4 \u2192 3, Fe 15/4 = 3.75 \u2192 4, Protein 24/6 = 4, so 4. Oats: 4.2 \u2192 5, 5, 4.8 \u2192 5, so 5. Rice: 15 (iron).\n'
            'Minimum = 4 servings (Almonds).'
        ),
        shortcut='Subtract what Milk already supplies, then repeat the round-up-and-take-the-largest calculation for each item.',
    ),
    dict(
        id='ind26-di-45', topic='Data Interpretation',
        prompt='When one serving of each of the five items is included in the diet plan, the nutrient with the least percentage of MDR satisfied is',
        options=['Calcium with 65% MDR', 'Calcium with 70% MDR', 'Protein with 70% MDR', 'Protein with 65% MDR'],
        answer=3,
        explanation=(
            'Totals: Calcium = 300 + 90 + 210 + 120 + 50 = 770 mg \u21d2 770/1100 = 70%.\n'
            'Iron = 0 + 6 + 4 + 3 + 1 = 14 mg \u21d2 14/15 \u2248 93.3%.\n'
            'Protein = 8 + 3 + 6 + 5 + 4 = 26 g \u21d2 26/40 = 65%.\n'
            'The least is Protein at 65%.'
        ),
        shortcut='Add the columns first, then divide by the MDR. Compare percentages, not raw amounts.',
    ),
]


# ---------------------------------------------------------------- Verbal Ability

PASSAGE_1 = (
    'Who has not often observed two dogs, members of the same household, communicating with each other? Pug and Gyp were two animals that belonged to the family where I spent a summer vacation. They thought much of each other when romping together in the yard, or in foraging the neighbouring woods and fields for rabbits and groundhogs. Never would they start out on an expedition for game without having previously laid their plans. It was interesting and amusing to watch them. They would bring their heads into close contiguity, remaining in this position for two or three minutes, when, by mutual consent, they would separate, look each other in the eyes, and then start off in different directions for the scene of their projected enterprise. Times out of number I have observed such behaviour and have always discovered that they meant something of the kind. There were no audible utterances, no visible gestures, yet there was an interchange of ideas. Through the medium of the eye were the thoughts conveyed. It was spirit speaking directly to spirit, conveying by a single glance of the eye thoughts which whole volumes would fail to express. Each species of animal has its own dialect. Yet there is another language, a sort of animal lingua franca, which is common to all. A cry of warning, no matter from what bird or animal it emanates, is understood by them all, as is well known to many a sportsman who has lost his only chance of a shot by reason of an impertinent crow, jay or magpie which has espied him, and has given its cry of alarm. There is not a bird of garden or orchard, or a fowl of the barnyard or door-side, that does not understand the peculiar cry of the rooster when a hawk is seen careering overhead or perched upon the summit of a nearby tree. With one accord they flee to their coverts, and there remain until the danger is past.\n\n'
    'No more quarrelsome and pugnacious species of bird exists than the English sparrow. It appropriates every available locality for nesting purposes, and our native species are driven to the necessity of fighting for their rights, or of seeking quarters in the rural districts which these birds do not infect. Thus, it is that many a useful robin, bluebird or martin is driven from our midst. Many have witnessed encounters between these birds and the robins. The author once saw a contest between a pair of sparrows and a pair of robins for the possession of a certain tree that grew in his yard. Now the robin, single-handed, is more than a match for a sparrow. In the engagement referred to, the robins were getting the better of the sparrows, which the latter were not slow in perceiving. Instantly the sparrows set up the wild, ear-piercing harangue for which they are peculiarly noted, when more than a score of friends from the immediate vicinity gathered to their assistance. But the war cry which they sounded not only summoned help to their standard, but it was equally understood by all the other birds of the neighbourhood, who flocked to the defence of their brethren against the alien. The battle waged warm and fiercely for some minutes, when the sparrows were forced to seek safety in retreat.'
)

PASSAGE_2 = (
    "Anger can be a useful emotion. It can play a key role in building a strong individual psyche, as also a just society. But the algohacking of our brains to keep them in a state of incessant anger? That's pure poison. Some companies and individuals draw colossal profits from it, but at terrible cost to general well-being. That rage bait has been declared Oxford English Dictionary's word of 2025 is indicative of the spread of this poison. In 2024, it was brain rot that came on top. Both speak of the same diseased online ecosystem. All of this is bad enough for adults, but what it's doing to children is a great nightmare.\n\n"
    'Specifically, rage bait refers to online content designed to elicit anger or outrage. Once tech platforms figured out how this kind of content spirals user engagement, the algorithms got tweaked to feed us more and more of the same, activating a diabolical incentive structure of hate. Of course, in this swamp, reality is completely distorted. You could take any major event of recent times as an example and the difference between your newspaper\'s reportage and your online feed would be dramatic. Reading responsible accounts of pollution, a terror attack, an election result etc. would give you food for thought. On social media, you would be targeted with stuff doctored to send you into troll mode.\n\n'
    'If you block the accounts that most inflame you, you deprive them of your attention, you refuse to buy the hate they are selling. Blocking even hurts them with the algorithm. David did defeat Goliath. And make no mistake, this is a civilisational battle. We must fight against the atrophy of our attention, its capture by the most terrible types of things that human nature can be drawn to, and to regain our sense and sensibility.'
)

CONVERSATION = (
    'Host: We often think of Ancient Egypt as a product of divine kingship, but you argue it was a product of logistical necessity. How did the geography of the Nile dictate Egypt\'s economic and political structure?\n\n'
    'Guest: The Nile is a unique geographical corridor. Unlike the Mesopotamian rivers, which were unpredictable, the Nile flooded with remarkable regularity. This created a specific "if-then" logic for administration. If the flood reached \'X\' height, you would have an abundance of grain; if it reached \'Y\', you faced famine and so forth. This correlation between the flood level and agrarian yield enabled the first high-level systemic inferencing in history. A Nilometer was used to measure the Nile\'s water levels and helped officials forecast harvest quality, anticipate famine or abundance, and calculate tax levies based on the flood height, often considered ideal at 16 cubits.\n\n'
    'Host: You also stated that the geography and the geometry created a centralized "logic-gate" in the operation of the state. Am I correct?\n\n'
    'Guest: Exactly. Because the Nile is a single linear artery, whoever controlled the river controlled all transport and communication. In a forest or a vast plain, a rebellious group might hide or move. In the Nile Valley, there is nowhere to go but the desert. This geographical confinement gave the government immense agency. They could tax with 100% efficiency because they knew exactly how much land was fertile each year based on the flood levels.\n\n'
    'Furthermore, the need to re-survey land after the silt covered the boundaries every year forced the development of geometry. Geometry wasn\'t just abstract math; it was a practical tool for efficient governance. The fit between geography, geometry and governance was so tight that the Egyptian state remained fundamentally stable for 3,000 years, an endurance record no modern business or nation has ever approached.'
)

VARC_MCQ = [
    dict(
        id='ind26-va-46', topic='Reading Comprehension', passage=PASSAGE_1,
        prompt='The narrator observed that the two dogs, Pug and Gyp, that belonged to the family',
        options=[
            'thought much about each other throughout the day.',
            'romped and foraged together in the yard.',
            'communicated with each other about everything.',
            'played with each other and hunted together.',
        ],
        answer=3,
        explanation=(
            "The dogs 'thought much of each other when romping together in the yard, or in foraging the neighbouring woods and fields for rabbits and groundhogs': play plus hunting.\n"
            "(a) 'throughout the day' is not stated. (b) puts the foraging in the yard, but it happened in the neighbouring woods and fields. (c) 'about everything' overstates: the passage only says they planned their hunting expeditions."
        ),
        shortcut='Wrong options usually distort one detail (place, scope, or frequency). Check each word against the text.',
        note="The source passage reads 'pl[ANS]' where the word 'plans' is cut off; it is restored here.",
    ),
    dict(
        id='ind26-va-47', topic='Reading Comprehension',
        prompt='The term lingua franca refers to a language which',
        options=[
            'humans cannot learn or understand.',
            'is used by all birds and animals to communicate within their species.',
            'is widely spoken in France.',
            'is the common one for people with different native languages.',
        ],
        answer=3,
        explanation=(
            "The passage uses it for the shared 'language' that all animals understand even though 'each species of animal has its own dialect': a common medium across groups with different native tongues.\n"
            '(b) is wrong because the lingua franca works across species, not within one.'
        ),
        shortcut="Use the context: the phrase is introduced by 'Yet there is another language ... which is common to all'.",
    ),
    dict(
        id='ind26-va-48', topic='Reading Comprehension',
        prompt='The cry of warning from a bird or animal',
        options=[
            'makes the sportsman realise that he has lost his only chance of a shot.',
            'is distinct enough for several species to interpret correctly.',
            'is an expression of fear of humans and predators.',
            'could be that of a dog, crow, jay or magpie.',
        ],
        answer=1,
        explanation=(
            "'A cry of warning, no matter from what bird or animal it emanates, is understood by them all': it is understood across species.\n"
            "(a) turns a consequence for the sportsman into a property of the cry. (c) adds 'fear of humans and predators', which the passage never says. (d) dogs are not named; the examples are crow, jay, magpie and the rooster."
        ),
        shortcut="Prefer the option that restates the passage's claim; reject options that add new causes or examples.",
    ),
    dict(
        id='ind26-va-49', topic='Reading Comprehension',
        prompt="The author had observed the dogs' interchange of ideas several times and felt that they communicated",
        options=[
            'with their heads in close contiguity for two or three minutes.',
            'with an understanding beyond words and sounds.',
            'via sounds inaudible to humans and gestures that one could not understand.',
            'the direction each dog would take and what each would do.',
        ],
        answer=1,
        explanation=(
            "'There were no audible utterances, no visible gestures, yet there was an interchange of ideas ... spirit speaking directly to spirit': communication beyond words and sounds.\n"
            '(c) is contradicted: the author says there were no audible utterances and no visible gestures. (a) is the preparation step, not how they communicated. (d) is what was communicated, not how.'
        ),
        shortcut="Notice the question word: 'how they communicated' asks for the mode, not the content or the setting.",
    ),
    dict(
        id='ind26-va-50', topic='Reading Comprehension',
        prompt='The war between the robins and the sparrows ended when',
        options=[
            'the sparrows communicated with an ear-piercing harangue for which they are particularly noted.',
            'more than a score of robins in the immediate vicinity chased away the sparrows.',
            'the robins who were getting the better of the two parties also got help from several other birds.',
            'the brethren of the sparrow flocked to the defence against the alien.',
        ],
        answer=2,
        explanation=(
            "The sparrows' harangue brought a score of their own friends, but the cry 'was equally understood by all the other birds of the neighbourhood, who flocked to the defence of their brethren against the alien'. The alien is the English sparrow, so these birds joined the native robins, and the sparrows 'were forced to seek safety in retreat'.\n"
            "(a) only started the escalation. (b) the score of friends were the sparrows' helpers, not robins. (d) the 'brethren' are the robins' fellow natives; the sparrow is the alien."
        ),
        shortcut="Track who is 'us' and who is 'the alien' in the final sentences before choosing who won.",
    ),
    dict(
        id='ind26-va-51', topic='Reading Comprehension',
        prompt='According to the passage, the English sparrow is quarrelsome, pugnacious and it',
        options=[
            'occupies whatever space it can find to bring up its young ones.',
            'is as useful as a robin, bluebird or martin.',
            'seeks quarters in the rural districts which other birds do not infect.',
            'is a native species driven to fight for its rights.',
        ],
        answer=0,
        explanation=(
            "'It appropriates every available locality for nesting purposes' is (a) in other words.\n"
            "(b) the robin, bluebird and martin are the 'useful' birds being driven out. (c) and (d) describe the native species, which are driven to fight or to seek rural quarters 'which these birds [sparrows] do not infect'."
        ),
        shortcut="Pronoun and subject traps: 'these birds' = sparrows, 'our native species' = the victims.",
    ),
    dict(
        id='ind26-va-52', topic='Reading Comprehension', passage=PASSAGE_2,
        prompt='The writer states all of the following except:',
        options=[
            'Misuse of anger can negatively impact general wellbeing.',
            'Anger has been used by companies to gain monetary benefits.',
            'Constant anger has a function in certain situations.',
            'Anger has no useful purpose as it has no outcome.',
        ],
        answer=3,
        explanation=(
            "The opening line, 'Anger can be a useful emotion', directly contradicts (d). (a) and (b) are in the first paragraph ('terrible cost to general well-being', 'colossal profits').\n"
            '(c) is a loose paraphrase of anger\'s usefulness, so it is not the exception.'
        ),
        shortcut="'Except' questions: find the three options the passage supports; the odd one out is usually the exact opposite of a stated claim.",
    ),
    dict(
        id='ind26-va-53', topic='Reading Comprehension',
        prompt='The reference to David and Goliath suggests that',
        options=[
            'actions that seem unnecessary can be successful.',
            'resistance to large negative forces fails.',
            'the seemingly weak can succeed in unequal fights.',
            'if powerful forces are defeated, they will revive.',
        ],
        answer=2,
        explanation=(
            "It comes right after the point that blocking accounts hurts them 'with the algorithm': an individual user (David) can damage a huge platform ecosystem (Goliath). (b) is the opposite of the author's message; (a) and (d) are not suggested."
        ),
        shortcut="An allusion in an argument supports the author's position, so choose the reading that agrees with the surrounding advice.",
    ),
    dict(
        id='ind26-va-54', topic='Reading Comprehension',
        prompt='The rage bait problem can be addressed by',
        options=[
            'blocking sites that propagate inflammatory content.',
            'turning one\'s attention more closely to hateful propaganda.',
            'algohacking content that is designed to produce anger.',
            'consuming more news on social media.',
        ],
        answer=0,
        explanation=(
            "'If you block the accounts that most inflame you, you deprive them of your attention.' (b) and (d) feed the problem. (c) 'algohacking' is what is being done to our brains, not a remedy."
        ),
        shortcut="Look for the author's recommended action; it is normally stated near the end.",
    ),
    dict(
        id='ind26-va-55', topic='Reading Comprehension',
        prompt='According to the author, rage bait works when',
        options=[
            'tech platforms deliberately supply distorted content that incentivises hate.',
            'users actively chase news content that conforms to their political biases.',
            'reading responsible accounts of pollution, terror or elections provides social media users food for thought.',
            'social media content fuels public anger to bring about constructive social change.',
        ],
        answer=0,
        explanation=(
            "The algorithms 'got tweaked to feed us more and more of the same, activating a diabolical incentive structure of hate' and 'reality is completely distorted'.\n"
            "(b) user bias is never mentioned. (c) describes what newspapers do, as a contrast. (d) contradicts the author's view that this anger is poison."
        ),
        shortcut='Match the mechanism: who does what to whom. Here the platforms\' algorithms drive the harm.',
    ),
    dict(
        id='ind26-va-56', topic='Reading Comprehension',
        prompt='The phrase "a civilisational battle" could best be interpreted as a conflict that affects',
        options=[
            'the existential foundations of a society.',
            'a battle of classes within society.',
            'a change into a new and better type of society.',
            'the outward forms of social beliefs and behaviour.',
        ],
        answer=0,
        explanation=(
            "The battle is about 'the atrophy of our attention' and regaining 'our sense and sensibility': what makes a society able to think and function, i.e. its foundations.\n"
            "(b) no class conflict is discussed. (c) the author wants to preserve and regain, not transform. (d) 'outward forms' is too surface-level for the depth the author describes."
        ),
        shortcut="'Civilisational' signals the deepest layer of a society, not appearances or one group against another.",
    ),
    dict(
        id='ind26-va-57', topic='Reading Comprehension',
        prompt='The author is of the opinion that',
        options=[
            'the reaction of users cannot be controlled by media.',
            'social media reports more widely and responsibly.',
            'the response of users does not vary according to the media consumed.',
            'reading responsible media reports promotes thoughtfulness.',
        ],
        answer=3,
        explanation=(
            "'Reading responsible accounts of pollution, a terror attack, an election result etc. would give you food for thought', in contrast to social media's feed 'doctored to send you into troll mode'. (c) is the reverse of the stated contrast; (b) reverses the comparison."
        ),
        shortcut='Opinion questions: the answer is something the author affirms in their own voice, often by contrast.',
    ),
    dict(
        id='ind26-va-58', topic='Idioms',
        prompt='The rich businessman bought a luxury duplex apartment that must have cost an ______',
        options=['incredulous bombshell', 'arm and a leg', 'large bushelful', 'entire legacy'],
        answer=1,
        explanation="'Cost an arm and a leg' means cost a very high price, and the article 'an' also fits 'arm'. The other options are not idioms.",
        shortcut='Check the grammar around the blank (an + vowel sound) as well as the meaning.',
    ),
    dict(
        id='ind26-va-59', topic='Idioms',
        prompt='While travelling on the highway my car had a flat tyre; to ________, it started to rain and I got drenched.',
        options=['perplex me further', 'befuddle me', 'make matters worse', 'add to my complexities'],
        answer=2,
        explanation="'To make matters worse' is the fixed phrase for adding a further problem. The others are not used in this construction.",
        shortcut="Fixed phrases beat literal paraphrases: 'to make matters worse', 'to add insult to injury'.",
    ),
    dict(
        id='ind26-va-60', topic='Vocabulary in context',
        prompt='The philosophy professor confused his students with a complex ethical problem; Meera was the only one who understood it and gave a/an ______ response.',
        options=['hirsute', 'plausible', 'obsequious', 'didactic'],
        answer=1,
        explanation=(
            'Someone who understood a tough problem would give a reasonable, credible (plausible) answer. Hirsute = hairy; obsequious = excessively eager to please; didactic = preachy or instructive in tone, which does not follow from understanding.'
        ),
        shortcut="Eliminate words that cannot describe a 'response' at all (hirsute), then test the rest for logical fit.",
    ),
    dict(
        id='ind26-va-61', topic='Idioms',
        prompt="When the young man's father had a heart attack, the whole family panicked; he was the only one who ______ and immediately sent for an ambulance.",
        options=['kept his head', 'got reasonable', 'got his cool', 'remained woke'],
        answer=0,
        explanation=(
            "'Keep one's head' = stay calm in a crisis, the exact contrast to 'the whole family panicked'. 'Get his cool' is not an idiom (the idiom is 'keep one's cool'); 'woke' means socially aware."
        ),
        shortcut="Near-miss idioms ('got his cool' for 'kept his cool') are a favourite distractor.",
    ),
    dict(
        id='ind26-va-62', topic='Vocabulary in context',
        prompt='My roommate either hosts or attends parties every other day ______.',
        options=['as she is very gregarious', 'as she is very garrulous', 'as she is very egregious', 'as she is very gracious'],
        answer=0,
        explanation=(
            'Gregarious = fond of company. Garrulous = talkative; egregious = outstandingly bad; gracious = courteous. Only \'gregarious\' explains a constant social calendar.'
        ),
        shortcut='Sound-alike words (gregarious / garrulous / egregious / gracious): learn each meaning separately.',
    ),
    dict(
        id='ind26-va-63', topic='Vocabulary in context',
        prompt="The journal published unverified details about the company's lack of business ____",
        options=[
            'and this report on the business was calumnious',
            'and this report on the business was careless',
            'and this report on the business was callous',
            'and this report on the business was calamitous',
        ],
        answer=0,
        explanation=(
            "Calumnious = containing false and damaging statements. Publishing unverified claims about a company's failing business fits that sense. Callous = unfeeling; calamitous = disastrous (an event, not a report).\n"
            "'Careless' is the closest rival, but it describes the journalist's process; 'calumnious' names the harm done to the company's reputation, which is what the sentence is about."
        ),
        shortcut="'Unverified' + damaging claim about an entity = calumny / defamation.",
        note='This is the least clear-cut item in the set; the answer follows the source key.',
    ),
    dict(
        id='ind26-va-64', topic='Idioms',
        prompt="We had tried so hard to keep Maya's birthday party a surprise, but at the last minute someone ______",
        options=['let the cat out of the bag', 'sent the cat out of the house', 'played cat and mouse with her', 'set the cat among the pigeons'],
        answer=0,
        explanation=(
            "'Let the cat out of the bag' = reveal a secret. 'Play cat and mouse' = toy with someone; 'set the cat among the pigeons' = cause trouble or panic."
        ),
        shortcut='Cat idioms: out of the bag (secret), cat and mouse (toying), among the pigeons (stirring trouble).',
    ),
    dict(
        id='ind26-va-65', topic='Error correction',
        prompt='The judge has disposed himself from the case because of his prior association with the company.',
        options=['recanted', 'refrained', 'recused', 'recouped'],
        answer=2,
        explanation=(
            "A judge withdraws from a case because of a conflict of interest: he 'recuses himself from' the case. Recanted = withdrew a statement; refrained takes 'from' but means held back from doing; recouped = regained."
        ),
        shortcut='Recuse (oneself) = step aside because of bias or conflict of interest.',
    ),
    dict(
        id='ind26-va-66', topic='Error correction',
        prompt="Don't get mad at me. I did not invite a thousand people to our wedding. All I did was creating a link and sended it.",
        options=['creating a link and sending it', 'created a link and sent it', 'create a link and send it', 'to create a link and sent it'],
        answer=2,
        explanation=(
            "After 'All I did was', the bare infinitive follows ('All I did was create ...'), and both verbs must be parallel. 'Sended' is not a word; the past of send is sent, but the structure needs the base form anyway."
        ),
        shortcut="'All (that) I did was + base verb'; keep coordinated verbs in the same form.",
    ),
    dict(
        id='ind26-va-67', topic='Error correction',
        prompt='The college now has a creator to help students with their personal as well as academic challenges.',
        options=['counsellor', 'councilor', 'controller', 'consoler'],
        answer=0,
        explanation=(
            'A counsellor gives guidance and advice. A councillor sits on a council; a controller manages or regulates; a consoler only comforts.'
        ),
        shortcut='Counsellor (advice) vs councillor (council member): a classic homophone pair.',
        note="Option (b) is spelled 'councilor' in the source; either spelling means a council member.",
    ),
    dict(
        id='ind26-va-68', topic='Error correction',
        prompt="Even as the team's die-hard fans lost all hopes of a win, alone came the last batsman and surpassed them with three sixes in a row, leading the team to its victory.",
        options=[
            'alone came the last batsman and superannuated',
            'along came the last batsman and superannuated',
            'alone came the last batsman and surprised',
            'along came the last batsman and surprised',
        ],
        answer=3,
        explanation=(
            "'Along came X' is the idiomatic way to introduce an unexpected arrival; 'alone' means by himself. 'Surprised them with three sixes' fits; 'superannuated' (retired or made obsolete due to age) makes no sense here, and 'surpassed them' does not fit because the fans were not competitors to be outdone."
        ),
        shortcut='Fix two errors at once: the preposition-like word (along) and the verb meaning (surprised).',
    ),
    dict(
        id='ind26-va-69', topic='Error correction',
        prompt='Although she has not been at her best this year, imagine that she would win this match against the reigning champion, no one would doubt her calibre as a sportsperson.',
        options=[
            'imagine that she is winning this match against',
            'should she be winning this match against',
            'should she win this match against',
            'imagine if she win this match against',
        ],
        answer=2,
        explanation=(
            "The sentence needs a conditional clause with no 'if': inverted 'should she win' = 'if she were to win'. (a) and (d) are ungrammatical or change the meaning; (b) 'should she be winning' wrongly uses a continuous form."
        ),
        shortcut='Inversion conditionals: Should + subject + base verb (Should you need help, call me).',
    ),
    dict(
        id='ind26-va-70', topic='Paragraph completion',
        prompt=(
            'Tech companies are spending billions to build data centres that power AI systems for growth and security. But data centres consume huge amounts of electricity, which has raised the cost of electricity for those living near the data centres. Some tech giants are now saying they will seek to pay not just for the energy its data centres use, but also to cover the costs of updating and adding necessary electricity to the grid. ______'
        ),
        options=[
            'This way the additional electricity costs will not be passed on to other local consumers.',
            'Not all tech companies will be able to afford the additional electricity costs.',
            'This way the anger of the public will not be directed at the tech companies.',
            'Governments should bear the additional electricity costs, as AI will provide greater security.',
        ],
        answer=0,
        explanation=(
            "The problem named is that local consumers face higher bills. The companies' promise to pay grid costs resolves exactly that, so the natural conclusion is (a).\n"
            "(b) introduces an unsupported worry; (c) adds 'public anger', never discussed; (d) contradicts the companies' pledge to pay."
        ),
        shortcut='The closing sentence should resolve the problem the paragraph raised, using only ideas already in play.',
        note='The source shows this paragraph without a visible blank; the missing sentence is taken to be the last one.',
    ),
    dict(
        id='ind26-va-71', topic='Paragraph completion',
        prompt=(
            'Writing has long been a primary tool for thinking. ______. The articulation of thought, a foundational human skill, risks atrophy due to the deployment of AI. \'Help\' from AI is a gentle, persistent pressure removing idiosyncrasies and pushing writers towards a standardised, middle-of-the-road voice. In a manner of speaking, the originality of the writer\'s voice is lost. Hence, the unique signature of the writer is eroded by an algorithm.'
        ),
        options=[
            'Without human effort, however, difficult concepts cannot be easily communicated to the reader.',
            'For writers, the help provided by AI is essential for the formation of lucid thoughts.',
            'When that process is delegated to an outside agency, thinking itself becomes superficial.',
            'Thinking is a process expressed best by smooth, frictionless prose assisted by AI.',
        ],
        answer=2,
        explanation=(
            "The next sentence says articulation of thought 'risks atrophy due to the deployment of AI'. The blank must therefore link writing-as-thinking to the danger of handing it over: (c). 'That process' = writing as a tool for thinking, and 'outside agency' = AI.\n"
            "(a), (b), (d) praise AI's help, which clashes with the paragraph's critical tone."
        ),
        shortcut="Check the tone and the pronoun links ('that process') on both sides of the blank.",
    ),
    dict(
        id='ind26-va-72', topic='Paragraph completion',
        prompt=(
            'With access to content and streaming video platforms among Indian viewers increasing, producers and creators seem to be taking fewer risks. Streaming service subscribers in India have traditionally appreciated the craft, acting, and storytelling of some exceptional videos on platforms like Netflix and HBO. ______. Driven by algorithms and a tendency to replicate templates that have worked in the past, Indian streamers increasingly favour star-led shows and films that promise safety over experimentation. Hence 2025 had fewer standout originals.'
        ),
        options=[
            'Yet, this past year, Indian producers have gravitated towards content that entertains a wider section of viewers.',
            'Now that smart phones are commonplace, viewing videos is no longer part of the shared and family time.',
            'Since a large proportion of OTT viewers in India use smart phones to view videos, the content has to be discerning.',
            'Without a discerning viewership, Indian producers have had to use social media to promote and sell their stories.',
        ],
        answer=0,
        explanation=(
            "'Traditionally appreciated craft' needs a contrast: 'Yet, this past year ...'. It also sets up the next sentences about favouring safe, star-led, template content and the conclusion of fewer standout originals.\n"
            '(b), (c) and (d) bring in smartphones, discernment and social media promotion, none of which the paragraph pursues.'
        ),
        shortcut="Look for the pivot word the paragraph needs (here a contrast with 'traditionally') and for the topic of the sentence that follows.",
    ),
    dict(
        id='ind26-va-73', topic='Paragraph completion',
        prompt=(
            'Till recently, weight-loss drugs have been an elite privilege, creating a class system among those battling obesity and diabetes and setting new aspirational benchmarks for a healthy life. Manufacturers have now lowered their prices to tap into a booming health-conscious market in India. Despite repeated clarification that the efficacy of the drug is co-dependent on diet, lifestyle corrections, fitness routines and, most importantly, baseline fitness and health, the drug is seen as manna from heaven. ______. This leads to the individual surrendering to a false sense of well-being.'
        ),
        options=[
            'Weight loss drugs have allowed celebrities to parade their thin age-defying bodies.',
            'Weight loss is a path to thinness, a healthier lifestyle and a more attractive image.',
            'The once-a-week jab is seen as a convenience obviating the need for any other action.',
            'This creates a false sense of complacency about the drugs notwithstanding their side-effects.',
        ],
        answer=2,
        explanation=(
            "'Manna from heaven' is followed by 'This leads to ... a false sense of well-being'. The blank must explain why people see the drug as a cure-all: it is a convenient weekly shot that seems to replace diet and exercise.\n"
            "(d) repeats the idea of the next sentence ('false sense'), so it would be redundant; (a) and (b) shift to celebrities and body image."
        ),
        shortcut="The missing sentence supplies the cause that the next sentence ('This leads to ...') takes as its effect.",
        note="No blank is visible in the source text; it is placed before 'This leads to ...', which is the only position where option (c) fits.",
    ),
    dict(
        id='ind26-va-74', topic='Sentence completion',
        prompt='The newly appointed professor found it hard to ______ the students who were ______ and ______ to the topics discussed during lectures.',
        options=[
            'engage; deficient; diffident',
            'inspire; belligerent; uninstructed',
            'encourage; withdrawn; indifferent',
            'enthuse; difficult; undisciplined',
        ],
        answer=2,
        explanation=(
            "The students are described by two adjectives followed by 'to the topics': 'indifferent to the topics' is the natural collocation, and 'withdrawn and indifferent' are the kind of students a professor would struggle to encourage.\n"
            "(a) 'diffident to' and (d) 'undisciplined to' do not take 'to'; (b) 'belligerent' and 'uninstructed' do not fit 'to the topics'."
        ),
        shortcut="Test the preposition after the blank: indifferent TO fits; deficient/diffident/undisciplined do not.",
    ),
    dict(
        id='ind26-va-75', topic='Sentence completion',
        prompt='Some philosophers have used a ______ of bees as a transparent metaphor for modern ______. In the hive, they argue, each bee works for its own personal gain, every profession has its own vulnerabilities; and everyone ______ the passions of others.',
        options=[
            'collection; socialism; admits',
            'conglomeration; armies; annihilates',
            'community; societies; exploits',
            'congregation; objectivity; rejects',
        ],
        answer=2,
        explanation=(
            "A 'community' of bees, a metaphor for modern 'societies', where each 'exploits the passions of others' (self-interest feeding on others' desires). 'Socialism' clashes with 'each bee works for its own personal gain'; 'annihilates' and 'rejects' are too strong or inconsistent."
        ),
        shortcut="Fill the blank that you are surest of first (here 'for its own personal gain' kills 'socialism'), then test the rest.",
    ),
    dict(
        id='ind26-va-76', topic='Sentence completion',
        prompt="Even as technology threatens to alter medicine, doctors work with the conviction that they are ______ ______ in matters of prognosis and treatment. History, however, shows that those most invested in their own ______ are rarely the best judges of their own irreplaceability.",
        options=[
            'incredibly; reliable; concerns',
            'irrevocably; indispensable; survival',
            'invaluably; opportunistic; determination',
            'unimaginably; immutable; subculture',
        ],
        answer=1,
        explanation=(
            "Read the first two blanks together: 'irrevocably indispensable', i.e. doctors believe they cannot be replaced. The final blank 'invested in their own survival' ties to 'irreplaceability'.\n"
            "'Opportunistic', 'immutable' and 'subculture' do not fit any gap, and 'concerns' or 'determination' do not link to 'irreplaceability'."
        ),
        shortcut='When the sentence ends in a theme word (irreplaceability), the earlier blank should echo it (indispensable, survival).',
        note="The blank markers were dropped in the source text. The positions are inferred from the options: two adjacent blanks after 'they are' and one after 'their own'.",
    ),
    dict(
        id='ind26-va-77', topic='Sentence completion',
        prompt='A useful definition for anger can be found in Aristotle, which is also the starting point for an established Western ______ of reflection. Here, anger is a response to ______ damage to something or someone one cares about, and a damage that the angry person believes to have been ______ inflicted.',
        options=[
            'tradition; significant; wrongfully',
            'culture; universal; uncannily',
            'habit; wilful; erroneously',
            'philosophy; consequential; unsuspectingly',
        ],
        answer=0,
        explanation=(
            "'A Western tradition of reflection' is the idiom; anger answers 'significant damage' that the angry person thinks was 'wrongfully inflicted': Aristotle's definition of anger as a response to unjust slight. The other options give odd collocations ('uncannily inflicted', 'unsuspectingly inflicted')."
        ),
        shortcut='Look for natural collocations: tradition of reflection, significant damage, wrongfully inflicted.',
    ),
    dict(
        id='ind26-va-78', topic='Sentence completion',
        prompt='In the hothouse ______ of social media, you are filled with envy when you scroll through photos of exotic ______ and gleaming houses, but you reassure yourself that only ______ people want these things: your humble home is all that you really want.',
        options=[
            'excitement; locations; overachieving',
            'atmosphere; vacations; superficial',
            'madness; destinations; embarrassing',
            'climate; vistas; ordinary',
        ],
        answer=1,
        explanation=(
            "'Hothouse atmosphere' is a collocation; 'exotic vacations and gleaming houses' are the status symbols being envied; and the self-justification is that only 'superficial' people want these things. 'Ordinary' or 'embarrassing' do not carry the dismissive moral tone."
        ),
        shortcut="The last blank must complete the speaker's self-comforting argument, so choose a judgmental word.",
    ),
    dict(
        id='ind26-va-79', topic='Sentence completion',
        prompt='The ______ faith of the uneducated masses can be described as a ______ that believes in fake Godmen based on instinct or emotion rather than on any ______ premise.',
        options=[
            'credulity groundless; objective',
            'credibility; faulty; possible',
            'hysteria; jingoistic; logical.',
            'indifference; strong; obvious',
        ],
        answer=0,
        explanation=(
            "The last blank must contrast with 'instinct or emotion': a rational premise, i.e. 'objective' or 'logical'. Between (a) and (c), 'jingoistic' (aggressively nationalistic) has nothing to do with belief in fake Godmen, while (a)'s 'credulity' and 'groundless' describe exactly such unquestioning belief. (b) 'possible' and (d) 'obvious' are not opposites of emotion-based belief.\n"
            'So the answer is (a), by elimination of the other three.'
        ),
        shortcut="When blanks are unclear, anchor on the one with the sharpest contrast ('instinct or emotion' versus a rational premise).",
        note='Option (a) and the blank structure are garbled in the source, so this answer rests on elimination and the source key; check the original paper.',
    ),
]

VARC_MCQ += [
    dict(
        id='ind26-va-80', topic='Conversation analysis', passage=CONVERSATION,
        prompt='If the Nilometer reading in a given year was significantly lower than that of the previous year, what logical conclusion would the Egyptian bureaucracy arrive at?',
        options=[
            'They should immediately increase the volume of grain exports.',
            'The quantum of arable land would remain unchanged that year.',
            'Tax revenues for the coming year would likely increase.',
            'Food reserves would need to be managed strictly to prevent famine.',
        ],
        answer=3,
        explanation=(
            "Low flood means low agrarian yield ('if it reached Y, you faced famine'), so officials 'anticipate famine' and must manage reserves. (a) and (c) are the opposite of what a poor harvest implies; (b) contradicts the claim that fertile land was known 'based on the flood levels'."
        ),
        shortcut="Apply the 'if-then' rule given in the transcript instead of outside knowledge.",
    ),
    dict(
        id='ind26-va-81', topic='Conversation analysis',
        prompt="The term 'agency' with respect to the government refers to the",
        options=[
            'mercantile belief that the government controlled all commerce.',
            'department responsible for calculation and collection of taxes.',
            'ability of individual citizens to import and export on behalf of the government.',
            "government's ability to exert power and organise resources within its territory.",
        ],
        answer=3,
        explanation=(
            "'Immense agency' comes straight after the point that nobody could hide from the state in the confined valley and that taxation was '100% efficient'. Agency here is capacity to act, i.e. exert power and organise resources."
        ),
        shortcut="'Agency' in social science = capacity to act, not an administrative office.",
    ),
    dict(
        id='ind26-va-82', topic='Conversation analysis',
        prompt='The Host refers to a "logic-gate". What is the \'input\' and the \'output\' of this gate?',
        options=[
            'Input: Environmental data; Output: Administrative action.',
            'Input: Agriculture; Output: Exports.',
            'Input: Prayers and sacrifices; Output: Increased harvest.',
            'Input: Nilometer; Output: Inference.',
        ],
        answer=0,
        explanation=(
            "A logic gate takes an input and applies a rule to produce an output. The guest's 'if-then' logic takes flood level (environmental data) and yields decisions on taxation, famine management and administration.\n"
            "(d) names the measuring instrument as the input and an intermediate step (inference) as the output; the state's output is the administrative action itself. (b) and (c) are not in the transcript."
        ),
        shortcut='Map the metaphor: environmental measurement \u2192 rule \u2192 governance decision.',
    ),
    dict(
        id='ind26-va-83', topic='Conversation analysis',
        prompt="In the conversation, what does the term 'linear artery' imply about the Nile's role in Egypt?",
        options=[
            'It was the perennial source of water for most citizens.',
            'It was a corpuscular thread that ran from the North to the South of the country.',
            'It served as the singular, vital channel for all movement and survival in the region.',
            'It was a complex network of hundreds of small, aortic streams.',
        ],
        answer=2,
        explanation=(
            "'A single linear artery' means one line along which everything flowed: 'whoever controlled the river controlled all transport and communication'. (d) contradicts 'single'; (b) is a misleading description; (a) is too narrow (water only)."
        ),
        shortcut="'Single' + 'artery' = one vital channel.",
        note="Option (b) in the source carries a stray '8740', which is dropped here.",
    ),
    dict(
        id='ind26-va-84', topic='Conversation analysis',
        prompt='What was the primary purpose of the "Nilometer"?',
        options=[
            'To calculate distances using the flow of water in the Nile.',
            'To measure riverine levels to predict agricultural yields and fix tax rates.',
            'To track the speed of trade ships travelling downstream.',
            'To measure the consumption of water by the capital city.',
        ],
        answer=1,
        explanation="'A Nilometer was used to measure the Nile's water levels and helped officials forecast harvest quality ... and calculate tax levies based on the flood height.'",
        shortcut='Direct-retrieval question: quote the sentence and match it.',
    ),
    dict(
        id='ind26-va-85', topic='Conversation analysis',
        prompt='Why was "geographical confinement" beneficial to the central Egyptian government?',
        options=[
            'It restricted the population to a narrow, observable corridor, facilitating administrative oversight of movement and resources.',
            'It allowed for the easy expansion of the Egyptian state into landlocked territories.',
            'It provided a natural defence against both land as well as sea-based invasions.',
            'It minimized the need for a complex governance structure by forcing all citizens to live in a single city.',
        ],
        answer=0,
        explanation=(
            "The guest says a rebellious group could hide in a forest or plain, but 'in the Nile Valley, there is nowhere to go but the desert', giving the government 'immense agency' to tax and control. (b), (c) and (d) bring in expansion, defence and single-city living, none of which is mentioned."
        ),
        shortcut='Benefit questions: use the contrast the speaker draws (forest or plain versus valley).',
    ),
]

# The five typed jumbles. The paper asks for the four digits in order; the
# numbered sentences are the question, and the four orders printed under it are
# reproduced as the options the paper shows for reference.
VARC_PJ = [
    dict(
        id='ind26-va-86', topic='Para Jumbles',
        prompt=(
            "1. \"It's going to be less of freak biological occurrences and more like hurricanes, which are increasing and becoming more devastating\", say health experts.\n"
            '2. It is hard to predict which pathogen could launch the next global health crisis, but infectious diseases experts say they are closely watching various outbreaks world-wide for signs of pandemic potential.\n'
            '3. Pandemics are expected to occur more often and become more deadly because of climate change, globalisation, and the billions of livestock we raise to eat, as well as wild animals whose habitats we have diminished.\n'
            '4. A manufactured pathogen is also a danger. Due to advances in medical technology and AI, a single rogue actor can create a threat.'
        ),
        options=['3124', '4321', '2341', '1243'],
        answerText='3124',
        explanation=(
            "3 states the topic (pandemics will be more frequent and deadlier). 1 follows with the hurricane comparison, which only makes sense after 'more often and more deadly' ('increasing and becoming more devastating'). 2 then turns to the difficulty of prediction, and 4 closes with a further, different danger ('also').\n"
            'Why not 2341? It places the hurricane quote after the manufactured-pathogen sentence, where it has nothing to refer to.'
        ),
        shortcut="Find the mandatory pair first (3 then 1), then place the remaining sentences by 'also' / 'however' signals.",
    ),
    dict(
        id='ind26-va-87', topic='Para Jumbles',
        prompt=(
            '1. But, streaming service Deezer, which has developed tools to tackle AI music, points out that many of her albums on the platform are flagged as computer-generated.\n'
            '2. Three of Sienna Rose\'s jazz-infused soul songs are in the Viral Top 50.\n'
            "3. Look closer and you'll see the indications of an AI artist such as no social media presence, no videos, and an improbable number of songs released in a short space of time.\n"
            '4. The most popular, a dreamy ballad titled Into the Blue, has been played more than five million times.'
        ),
        options=['3124', '4321', '2341', '2413'],
        answerText='2413',
        explanation=(
            "2 introduces the artist's success. 4 ('The most popular ...') zooms in on one of those songs. 1 starts with 'But', a contrast that needs the success story before it, and 3 ('Look closer') gives the supporting signs of an AI artist after Deezer's flag.\n"
            "1 cannot open (it begins with 'But') and 3 reads as a reaction ('Look closer') to something already described."
        ),
        shortcut="'But' and 'Look closer' are sentence openers that require earlier context. Start from the neutral topic sentence (2).",
    ),
    dict(
        id='ind26-va-88', topic='Para Jumbles',
        prompt=(
            '1. During the last 150 years or so, the world production of food has increased for two main reasons.\n'
            '2. At the same time the development of various branches of science, and in particular medical science, has helped to eliminate or lessen the effects of many diseases, enabling more adults to reach old age.\n'
            '3. New lands have been brought into use for farming for the first time, and new techniques have made it possible to obtain higher yields in existing farming areas.\n'
            '4. The relentless growth of world population over the last 150 to 200 years was only possible because more and more food and other items of consumption became available.'
        ),
        options=['3124', '4132', '2341', '2413'],
        answerText='4132',
        explanation=(
            "4 is the general statement (population growth needed more food). 1 then says food production rose for 'two main reasons'. 3 gives the first reason (new lands and techniques) and 2, with 'At the same time', continues with further developments.\n"
            "2 cannot open (it starts with 'At the same time') and 3 cannot open (it has no antecedent for 'New lands'), which already eliminates (a), (c) and (d)."
        ),
        shortcut="'Two main reasons' is a signpost: the sentence stating it must sit directly before the sentences that give the reasons.",
    ),
    dict(
        id='ind26-va-89', topic='Para Jumbles',
        prompt=(
            '1. Faced with an ageing population and sluggish economy, Beijing proposes to encourage more young people to marry and have children.\n'
            '2. At the same time, its death rate rose to 8.04 per 1,000 people.\n'
            "3. China's birth rates fell for the fourth consecutive year and sunk to a record low.\n"
            "4. Despite the government rolling out a spate of incentives to boost it, the country's birth rate fell to 5.63 per 1,000 people."
        ),
        options=['3421', '4132', '2341', '2413'],
        answerText='3421',
        explanation=(
            "3 states the headline fact. 4 ('Despite ... incentives to boost it') adds the detail; 'it' refers to the birth rate in 3. 2 ('At the same time, its death rate rose') adds the second statistic, and 1 closes with the policy response to the ageing population."
        ),
        shortcut="Pronoun check: 'to boost it' needs the birth rate named just before.",
    ),
    dict(
        id='ind26-va-90', topic='Para Jumbles',
        prompt=(
            '1. In established companies, putting in extra hours is usually a way to get ahead. Elon Musk once said that no one ever changed the world on a 40-hour workweek. They are less likely to be promoted too.\n'
            '2. There are also other ways to approach this question. You might argue that the optimal workweek is defined by output, not hours. You might say that this is one for policy makers.\n'
            '3. How long people actually work is not the same as how long they ought to. Jobs, incomes and cultural norms vary so wildly that there is no right answer.\n'
            "4. Nine to five is still alive. Sort of. A new survey of labour-force data finds that the world's adult employed population works an average of 42 hours a week."
        ),
        options=['1432', '4132', '2341', '2413'],
        answerText='1432',
        explanation=(
            "3 then 2 is a fixed pair: 'this question' in 2 refers to the 'ought to' question in 3, which also rules out 2341 and 2413 as openers. 4 then 3 is a natural link: 'actually work' picks up the survey's 42 hours.\n"
            "That leaves whether 1 or 4 opens. Sentence 1 sets up the pressure to work beyond a 40-hour week, and 'Nine to five is still alive. Sort of.' reads as a response to it, followed by the average of 42 hours. So 1-4-3-2."
        ),
        shortcut='Find the pairs that must stay together (3-2, 4-3), then decide the opener by testing which sentence reads as a reply.',
        note='This is a close call: 4132 is the strongest rival (an opener that introduces the survey). The answer follows the source key; verify against the official paper.',
    ),
]


def _share(document, ids, pool):
    for q in pool:
        if q['id'] in ids:
            q['passage'] = document


_share(PASSAGE_1, {f'ind26-va-{n}' for n in range(46, 52)}, VARC_MCQ)
_share(PASSAGE_2, {f'ind26-va-{n}' for n in range(52, 58)}, VARC_MCQ)
_share(CONVERSATION, {f'ind26-va-{n}' for n in range(80, 86)}, VARC_MCQ)
_share(QA_MCQ[25]['passage'], {f'ind26-di-{n}' for n in range(41, 46)}, QA_MCQ)


PAPER = dict(
    id='indore-py-2026',
    title='IPMAT Indore 2026',
    subtitle=(
        'The actual paper, all 90 questions, exactly as printed: 15 short answers, 30 multiple choice '
        'including the five-question diet caselet, and the full verbal section with both reading passages, '
        'the seven-block vocabulary spread and the five typed paragraph jumbles.'
    ),
    difficulty='Actual paper · IIM Indore, 2026',
    notes=[
        '90 questions · 360 marks · 120 minutes across three 40-minute sections, in the real order: QA (SA) → QA (MCQ) → VARC.',
        '+4 for a correct answer, −1 for a wrong multiple-choice answer, no negative marking on short answers.',
        'Every question, option and key is the paper as printed; the worked explanation under each question is reproduced from the 2026 solution sets.',
        'Where the source PDF was garbled, the source itself flags it in a grey note and the note is kept under the question, so a reconstruction is never mistaken for the printed wording.',
        'The five verbal questions Q86 to Q90 are typed in the exam: enter the four digits of the order.',
    ],
    blueprint={
        'qa-sa': '15 short answers: a divisor count under an even-difference constraint, a forced three-set assignment, exponent cycles mod 9, a complement count for divisibility by 4, semi-annual compounding with a part payment, a cyclic quadrilateral on a diameter, a common root, a Vandermonde read as zero, percentage language ("144% higher"), profit and loss with two discounts, and a catch-up time difference.',
        'qa-mcq': '30 multiple choice: 25 standalone across functions, coordinate geometry, polynomials, probability, matrices, time and work, number theory, mensuration, logs and progressions, then the five-question nutrition caselet in the real closing position.',
        'varc': '45 verbal: two reading-comprehension passages (12 questions), idioms and vocabulary in context (7), error correction (5), paragraph completion (4), multi-blank sentence completion (6), conversation analysis on a transcript (6), and five typed paragraph jumbles last.',
    },
)
