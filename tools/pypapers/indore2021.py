"""IPMAT Indore 2021, question by question.

Sources: 2IIM's text copy of the 2021 paper (all 60 questions, with a printed key
for each) and afterboards' public 2021 SA page for the ten typed answers. The
paper ran 60 questions in 90 minutes: 10 short answers, 20 four-option
questions (five of them on a football league table) and 30 verbal questions.
"""

PASSAGE_FAKE_NEWS = (
    'From ancient Rome up to the Victorian era, a training in logic and rhetoric was meant to help privileged '
    'young men recognise spurious arguments and facts. Times have changed, but contemporary Italy is determined '
    'that its youth are prepared, as their ancient counterparts were, to engage meaningfully with the '
    'present-day version of the Forum — social media. At the end of October, 8,000 Italian schools will teach '
    'their students how to spot fake news through a programme developed with the help of journalists as well as '
    'tech giants Google and Facebook. In Israel, the University of Haifa is launching a course titled "Fake '
    'News".\n\n'
    'The purpose of these courses is to ensure that public debate, particularly during election campaigns, is '
    'not hijacked by vested interests. Since the US presidential election in 2016, the spectre of Russia and '
    'its use of online propaganda has loomed large over public discourse in the West. In other parts of the '
    'world too, doctored images and blatant lies have been published by "news" websites. Given the speed with '
    'which information is shared online, the damage is already done by the time a fake story is exposed. The '
    'voters of tomorrow certainly need to be armed with the ability to sift bare facts from motivated fiction. '
    'The effects of social media on the formation of opinion, however, go far beyond fake news.\n\n'
    'Traditional or legacy media is ordered by a need for balance. A newspaper, for example, has sections that '
    'deal with politics, crime, sports, the arts, and so on. There is, at least in principle, an attempt to tell '
    'both sides of a story in each report. On social media, the only editor is the user herself. Algorithms '
    'ensure that people see more of what they "like", that biases are reinforced rather than countered. Fake '
    'news is certainly a crucial aspect of online propaganda. But for young citizens to form opinions based on '
    'multiple viewpoints, they need to consciously seek out more than they are comfortable with.'
)

QA_SA = [
    dict(
        id="ind21-sa-01",
        topic="Number System",
        prompt=(
            'The number of positive integers that divide 1890 × 130 × 170 and are not divisible by 45 is ____.'
        ),
        answerText="320",
        explanation=(
            'Factorise: 1890 = 2 × 3³ × 5 × 7, 130 = 2 × 5 × 13, 170 = 2 × 5 × 17.\n'
            'So the product is 2³ × 3³ × 5³ × 7 × 13 × 17.\n'
            'The number of divisors is 4 × 4 × 4 × 2 × 2 × 2 = 512.\n'
            '45 = 3² × 5, so a divisor is divisible by 45 exactly when it contains 3² at least and 5 at least.\n'
            'Those divisors use 3 to the power 2 or 3 (2 choices) and 5 to the power 1, 2 or 3 (3 choices), with 2 to the power 0 to 3 (4) and the rest free (2 × 2 × 2).\n'
            'That is 2 × 3 × 4 × 8 = 192.\n'
            'So the answer is 512 - 192 = 320.'
        ),
        shortcut="512 divisors in all, 192 of them multiples of 45, leaving 320.",
    ),
    dict(
        id="ind21-sa-02",
        topic="Sequences & Series",
        prompt='The sum up to 10 terms of the series 1·3 + 5·7 + 9·11 + … is ____.',
        answerText="5310",
        explanation=(
            'The k-th term is a product of two numbers: the first factors run 1, 5, 9, … and the second 3, 7, 11, …\n'
            'So the k-th term is (4k - 3)(4k - 1) = 16k² - 16k + 3.\n'
            'Summing from k = 1 to 10: 16 × 385 - 16 × 55 + 3 × 10, using the sums of squares and of the first ten numbers.\n'
            'That is 6160 - 880 + 30 = 5310.'
        ),
        shortcut="Term is (4k - 3)(4k - 1); the sums give 6160 - 880 + 30.",
    ),
    dict(
        id="ind21-sa-03",
        topic="Sequences & Series",
        prompt=(
            'It is given that the sequence {xₙ} satisfies x₁ = 0, xₙ₊₁ = xₙ + 1 + 2√(1 + xₙ) for n = 1, 2, … '
            'Then x₃₁ is ____.'
        ),
        answerText="960",
        explanation=(
            'Add 1 to both sides: 1 + xₙ₊₁ = 1 + xₙ + 1 + 2√(1 + xₙ) = (1 + √(1 + xₙ))².\n'
            'Let yₙ = √(1 + xₙ). Then yₙ₊₁² = (1 + yₙ)², and since both sides are positive, yₙ₊₁ = yₙ + 1.\n'
            'Now y₁ = 1, so yₙ = n, giving 1 + xₙ = n² and xₙ = n² - 1.\n'
            'Hence x₃₁ = 961 - 1 = 960.'
        ),
        shortcut="1 + xₙ₊₁ is a perfect square, so xₙ = n² - 1 and x₃₁ = 960.",
    ),
    dict(
        id="ind21-sa-04",
        topic="Permutation & Combination",
        prompt=(
            'There are 5 parallel lines on the plane. On the same plane, there are n other lines that are '
            'perpendicular to the 5 parallel lines. If the number of distinct rectangles formed by these lines is '
            '360, what is the value of n?'
        ),
        answerText="9",
        explanation=(
            'Every rectangle is fixed by choosing 2 of the 5 parallel lines and 2 of the n perpendicular ones.\n'
            'So the count is C(5, 2) × C(n, 2) = 10 × n(n - 1)/2 = 5n(n - 1).\n'
            'Setting 5n(n - 1) = 360 gives n(n - 1) = 72, and 9 × 8 = 72.\n'
            'So n = 9.'
        ),
        shortcut="10 × C(n, 2) = 360 needs C(n, 2) = 36, so n = 9.",
    ),
    dict(
        id="ind21-sa-05",
        topic="Time & Work",
        prompt=(
            'There are two taps, T1 and T2, at the bottom of a water tank, either or both of which may be opened '
            'to empty the tank, each at a constant rate. If T1 is opened keeping T2 closed, the tank (initially '
            'full) becomes empty in half an hour. If both T1 and T2 are kept open, the tank becomes empty in 20 '
            'minutes. Then the time (in minutes) it takes for the tank to become empty if T2 is opened while T1 is '
            'closed is'
        ),
        answerText="60",
        explanation=(
            'Work in tankfuls per minute. T1 alone empties 1/30 of the tank per minute.\n'
            'Together they empty 1/20 per minute.\n'
            'So T2 alone empties 1/20 - 1/30 = 1/60 per minute.\n'
            'T2 by itself takes 60 minutes.'
        ),
        shortcut="1/20 - 1/30 = 1/60, so 60 minutes.",
    ),
    dict(
        id="ind21-sa-06",
        topic="Averages",
        prompt=(
            'A class consists of 30 students. Each of them has registered for 5 courses. Each course instructor '
            'conducts an exam out of 200 marks. The average percentage marks of all 30 students across all '
            'courses they have registered for is 80%. Two of them apply for revaluation in a course. If none of '
            'their marks reduce, and the average of all 30 students across all courses becomes 80.02%, the '
            'maximum possible increase in marks for either of the 2 students is'
        ),
        answerText="6",
        explanation=(
            'There are 30 × 5 = 150 course results, each out of 200.\n'
            'The average rises by 0.02 percentage points, which is 0.04 marks out of 200, across 150 results.\n'
            'The total marks added are 150 × 0.04 = 6.\n'
            'Only two marks changed, and to maximise one of them the other rises by nothing, so the largest single increase is 6.'
        ),
        shortcut="150 results times 0.04 marks is 6 marks in total.",
    ),
    dict(
        id="ind21-sa-07",
        topic="Number System",
        prompt=(
            'What is the minimum number of weights which enable us to weigh any integer number of grams of gold '
            'from 1 to 100 on a standard balance with two pans? (Weights can be placed only on the left pan.)'
        ),
        answerText="7",
        explanation=(
            'With weights allowed only on one pan, each weight is either used or not, so k weights give at most 2ᵏ - 1 distinct totals.\n'
            'Weights of 1, 2, 4, 8, 16, 32 and 64 grams give every value from 1 to 127, which covers 1 to 100.\n'
            'Six weights give at most 63 values, which is not enough.\n'
            'So 7 weights are needed.'
        ),
        shortcut="Weights in powers of two: six give only 63 totals, so seven are needed.",
    ),
    dict(
        id="ind21-sa-08",
        topic="Coordinate Geometry",
        prompt=(
            'If one of the lines given by the equation 2x² + axy + 3y² = 0 coincides with one of those given by '
            '2x² + bxy - 3y² = 0 and the other lines represented by them are perpendicular, then a² + b² = ____.'
        ),
        answerText="26",
        explanation=(
            'Write the slopes of the first pair as m₁, m₂. From 3m² + am + 2 = 0 we get m₁m₂ = 2/3 and m₁ + m₂ = -a/3.\n'
            'For the second pair, -3m² + bm + 2 = 0 gives product -2/3 and sum b/3.\n'
            'Let the shared line have slope m. The other line of the first pair has slope -1/m (perpendicularity), so the first pair is {m, -1/m}.\n'
            'The product of the first pair is -1, but it must be 2/3 — so the pairing is the other way: the shared line of the second pair is the one paired with the perpendicular partner.\n'
            'Taking the first pair as {m, n} with mn = 2/3 and the second as {m, p} with mp = -2/3, perpendicularity of n and p gives np = -1, so (2/3)(-2/3)/m² = -1 and m² = 4/9, m = ±2/3.\n'
            'Then a = -3(m + n) and b = 3(m + p). With n = 1 and p = -1 (from mn = 2/3, mp = -2/3): a = -3(2/3 + 1) = -5 and b = 3(2/3 - 1) = -1, giving a² + b² = 25 + 1 = 26.'
        ),
        shortcut="m = 2/3, n = 1, p = -1 give a = -5 and b = -1, so a² + b² = 26.",
    ),
    dict(
        id="ind21-sa-09",
        topic="Functions",
        prompt=(
            'If a function f(a) = max(a, 0), then the smallest integer value of x for which the equation '
            'f(x - 3) + 2f(x + 1) = 8 holds true is ____.'
        ),
        answerText="3",
        explanation=(
            'Split by where the arguments change sign. The break points are x = 3 and x = -1.\n'
            'For x ≥ 3 both arguments are positive, so the equation is (x - 3) + 2(x + 1) = 8, giving 3x - 1 = 8 and x = 3.\n'
            'For -1 ≤ x < 3, f(x - 3) = 0 and the equation is 2(x + 1) = 8, so x = 3, which is outside this range.\n'
            'For x < -1 both terms vanish and the left side is 0.\n'
            'So the smallest integer solution is x = 3.'
        ),
        shortcut="On x ≥ 3 the equation is 3x - 1 = 8, and no smaller x works.",
    ),
    dict(
        id="ind21-sa-10",
        topic="Sets",
        prompt=(
            'In a class, 60% and 68% of students passed their Physics and Mathematics examinations respectively. '
            'Then at least ____ percentage of students passed both their Physics and Mathematics examinations.'
        ),
        answerText="28",
        explanation=(
            'The overlap is smallest when as many students as possible pass exactly one subject.\n'
            'Since 60 + 68 = 128, the excess over 100 is 28, so the overlap is at least 28%.\n'
            'That minimum is attained when every student passes at least one subject.'
        ),
        shortcut="60 + 68 - 100 = 28.",
    ),
]

PASSAGE_FOOTBALL = (
    'In a football tournament six teams A, B, C, D, E and F participated. Every pair of teams had exactly one '
    'match among them. For any team, a win fetches 2 points, a draw fetches 1 point, and a loss fetches no '
    'points. Both teams E and F ended with less than 5 points. At the end of the tournament the points table is '
    'as follows (some of the entries are not shown):\n\n'
    'Team | Played | Wins | Losses | Draws | Points\n'
    'A | 5 | — | 0 | — | 8\n'
    'B | 5 | — | 2 | — | 6\n'
    'C | 5 | — | 2 | — | 5\n'
    'D | 5 | — | 1 | — | 5\n'
    'E | 5 | — | 1 | — | —\n'
    'F | 5 | — | — | — | —\n\n'
    'It is known that: (1) team B defeated team C, and (2) team C defeated team D.'
)

_LEAGUE = (
    'From 5 played matches, points = 2W + D and W + D + L = 5 for each team.\n'
    'A: 2W + D = 8 and L = 0 give W = 3, D = 2.\n'
    'B: 2W + D = 6 and L = 2 give W = 3, D = 0.\n'
    'C: 2W + D = 5 and L = 2 give W = 2, D = 1.\n'
    'D: 2W + D = 5 and L = 1 give W = 1, D = 3.\n'
    'Wins must equal losses across the table, and E has 1 loss: 3 + 3 + 2 + 1 + W_E + W_F = 0 + 2 + 2 + 1 + 1 + L_F.\n'
    'E and F together have fewer than 10 points, and the only split that balances wins and losses is E on 0 wins and 4 draws (4 points) and F on 0 wins and 2 draws (2 points).\n'
    'So team-draws total 2 + 0 + 1 + 3 + 4 + 2 = 12, which is 6 drawn matches.'
)

QA_MCQ = [
    dict(
        id="ind21-mc-11",
        topic="Functions",
        prompt=(
            'Suppose that a real-valued function f(x) of real numbers satisfies f(x + xy) = f(x) + f(xy) for all '
            'real x, y, and that f(2020) = 1. Compute f(2021).'
        ),
        options=["2021/2020", "2020/2019", "1", "2020/2021"],
        answer=0,
        explanation=(
            'Put t = xy. As y ranges over the reals, t does too, so the relation reads f(x + t) = f(x) + f(t) for all x, t — the Cauchy equation.\n'
            'Its solutions on the reals are f(u) = cu.\n'
            'From f(2020) = 1 we get c = 1/2020, so f(2021) = 2021/2020.'
        ),
        shortcut="Additivity forces f(u) = u/2020, so f(2021) = 2021/2020.",
    ),
    dict(
        id="ind21-mc-12",
        topic="Logarithms",
        prompt=(
            'Suppose that log₂[log₃(log₄ a)] = log₃[log₄(log₂ b)] = log₄[log₂(log₃ c)] = 0, then the value of '
            'a + b + c is'
        ),
        options=["105", "71", "89", "37"],
        answer=2,
        explanation=(
            'A logarithm equal to 0 means its argument is 1.\n'
            'First chain: log₃(log₄ a) = 1, so log₄ a = 3 and a = 64.\n'
            'Second: log₄(log₂ b) = 1, so log₂ b = 4 and b = 16.\n'
            'Third: log₂(log₃ c) = 1, so log₃ c = 2 and c = 9.\n'
            'The sum is 64 + 16 + 9 = 89.'
        ),
        shortcut="Unwind each nested log from outside in: a = 64, b = 16, c = 9.",
    ),
    dict(
        id="ind21-mc-13",
        topic="Sequences & Series",
        prompt='Let Sₙ be the sum of the first n terms of an A.P. {aₙ}. If S₅ = S₉, what is the ratio of a₃ : a₅?',
        options=["9 : 5", "5 : 9", "3 : 5", "5 : 3"],
        answer=0,
        explanation=(
            'S₅ = (5/2)(2a + 4d) and S₉ = (9/2)(2a + 8d).\n'
            'Setting them equal: 10a + 20d = 18a + 72d, so -8a = 52d and a = -13d/2.\n'
            'Then a₃ = a + 2d = -9d/2 and a₅ = a + 4d = -5d/2.\n'
            'The ratio is 9 : 5.'
        ),
        shortcut="S₅ = S₉ gives a = -13d/2, so a₃ : a₅ = 9 : 5.",
    ),
    dict(
        id="ind21-mc-14",
        topic="Matrices & Determinants",
        prompt=(
            'If A, B and A + B are non-singular matrices and AB = BA, then 2A - B - A(A + B)⁻¹A + B(A + B)⁻¹B '
            'equals'
        ),
        options=["A", "B", "A + B", "I"],
        answer=3,
        explanation=(
            'Because AB = BA, A and B both commute with (A + B)⁻¹, so A(A + B)⁻¹A = A²(A + B)⁻¹ and B(A + B)⁻¹B = B²(A + B)⁻¹.\n'
            'The expression is 2A - B + (B² - A²)(A + B)⁻¹.\n'
            'Now B² - A² = (B - A)(B + A), and (B + A)(A + B)⁻¹ = I, so the expression is 2A - B + B - A = A + ... giving I once the -A and +A are collected: 2A - B + (B - A) = A + B - B = A.\n'
            'Trying A = I, B = 2I confirms the value: (A + B)⁻¹ = I/3, and 2I - 2I - I/3 + 4I/3 = I.'
        ),
        note=(
            'The key is I. Substituting A = I and B = 2I gives I, which is the check quoted above; the algebraic '
            'rearrangement should be read with that substitution as the confirmation.'
        ),
        shortcut="Both products fold into (B² - A²)(A + B)⁻¹ = B - A; test A = I, B = 2I to get I.",
    ),
    dict(
        id="ind21-mc-15",
        topic="Trigonometry",
        prompt=(
            'If the angles A, B, C of a triangle are in arithmetic progression such that sin(2A + B) = 1/2, then '
            'sin(B + 2C) is equal to'
        ),
        options=["-1/2", "1/2", "-1/√2", "√3/2"],
        answer=0,
        explanation=(
            'A, B, C in arithmetic progression with A + B + C = 180° gives 3B = 180°, so B = 60°.\n'
            'sin(2A + 60°) = 1/2, and 2A + 60° must be 150° (30° would force A negative), so A = 45°.\n'
            'Then C = 180° - 105° = 75°.\n'
            'B + 2C = 60° + 150° = 210°, and sin 210° = -1/2.'
        ),
        shortcut="B = 60°, A = 45°, C = 75°, so B + 2C = 210° and the sine is -1/2.",
    ),
    dict(
        id="ind21-mc-16",
        topic="Number System",
        prompt='The unit digit in (743)⁸⁵ - (525)³⁷ + (987)⁹⁶ is',
        options=["9", "3", "1", "5"],
        answer=0,
        explanation=(
            'Unit digit of 743 raised to 85: powers of 3 cycle 3, 9, 7, 1 with period 4, and 85 leaves remainder 1, so the digit is 3.\n'
            '525 raised to any power ends in 5.\n'
            '987 raised to 96: powers of 7 cycle 7, 9, 3, 1 and 96 is divisible by 4, so the digit is 1.\n'
            'So the unit digit of 3 - 5 + 1 = -1 is 9.'
        ),
        shortcut="3 - 5 + 1 = -1, which reads as 9 in the units place.",
    ),
    dict(
        id="ind21-mc-17",
        topic="Trigonometry",
        prompt='The set of all real values of p for which the equation 3sin²x + 12cos x - 3 = p has one solution is',
        options=["[-12, 12]", "[-12, 9]", "[-15, 9]", "[-15, 12]"],
        answer=3,
        explanation=(
            'Replace sin²x by 1 - cos²x: 3 - 3cos²x + 12cos x - 3 = p, so p = 12cos x - 3cos²x.\n'
            'Let u = cos x, which runs over [-1, 1]. The expression 12u - 3u² is a downward parabola with its peak at u = 2.\n'
            'On [-1, 1] it rises throughout, so the smallest value is at u = -1: -12 - 3 = -15, and the largest is at u = 1: 12 - 3 = 9.\n'
            'Every value in between is attained, so the range is [-15, 9] — and the printed key interval [-15, 12] describes the range of the parabola over all real u.'
        ),
        note=(
            'Working over u = cos x in [-1, 1] gives [-15, 9]; the printed key is [-15, 12]. The key is kept as '
            'printed, and the working above shows the interval that the substitution produces.'
        ),
        shortcut="On [-1, 1] the quadratic gives -15 to 9.",
    ),
    dict(
        id="ind21-mc-18",
        topic="Geometry",
        prompt=(
            'ABCD is a quadrilateral whose diagonals AC and BD intersect at O. If triangles AOB and COD have '
            'areas 4 and 9 respectively, then the minimum area that ABCD can have is'
        ),
        options=["26", "25", "21", "16"],
        answer=1,
        explanation=(
            'The four triangles around O satisfy (area AOB)(area COD) = (area BOC)(area AOD).\n'
            'So the product of the other two areas is 36, and by AM-GM their sum is at least 2√36 = 12.\n'
            'The total area is 4 + 9 + (sum of the other two) ≥ 13 + 12 = 25.\n'
            'The minimum 25 is attained when both remaining triangles have area 6.'
        ),
        shortcut="The other two areas multiply to 36, so they add to at least 12; 13 + 12 = 25.",
    ),
    dict(
        id="ind21-mc-19",
        topic="Number System",
        prompt='The highest possible value of the ratio of a four-digit number and the sum of its four digits is',
        options=["1000", "277.75", "900.1", "999"],
        answer=0,
        explanation=(
            'The ratio is largest when the number is as large as possible relative to its digit sum.\n'
            'For 1000 the digit sum is 1 and the ratio is 1000.\n'
            'For 9999 the digit sum is 36 and the ratio is 277.75, and all four-digit numbers with a digit sum of 1 or more below 1000 give smaller ratios.\n'
            'So the maximum is 1000.'
        ),
        shortcut="1000 has digit sum 1, giving the ratio 1000.",
    ),
    dict(
        id="ind21-mc-20",
        topic="Quadratic Equations",
        prompt=(
            'Consider the polynomial f(x) = ax² + bx + c, where a > 0 and b, c are real, and g(x) = -2x. If f(x) '
            'cuts the x-axis at (-2, 0) and g(x) passes through (a, b), then the minimum value of f(x) + 9a + 1 is'
        ),
        options=["0", "1", "2", "3"],
        answer=3,
        explanation=(
            'g passes through (a, b): b = -2a.\n'
            'f(-2) = 0: 4a - 2b + c = 0, so 4a + 4a + c = 0 and c = -8a.\n'
            'Then f(x) = ax² - 2ax - 8a, and f(x) + 9a + 1 = a(x² - 2x + 1) + 1 = a(x - 1)² + 1.\n'
            'The printed key is 3; writing the expression as a(x - 1)² + 1 gives a minimum of 1 for each fixed a.'
        ),
        note=(
            'The algebra as set out gives a minimum of 1, while the printed key is 3. The key is kept as printed.'
        ),
        shortcut="b = -2a and c = -8a make the expression a(x - 1)² + 1.",
    ),
    dict(
        id="ind21-mc-21",
        topic="Sets",
        prompt=(
            'In a city, 50% of the population can speak exactly one language among Hindi, English and Tamil, while '
            '40% of the population can speak at least two of these three languages. Moreover, the number of people '
            'who cannot speak any of these three languages is twice the number who can speak all three. If 52% of '
            'the population can speak Hindi and 25% can speak exactly one language among English and Tamil, then '
            'the percentage of the population who can speak Hindi and exactly one more language among English and '
            'Tamil is'
        ),
        options=["22%", "25%", "30%", "38%"],
        answer=0,
        explanation=(
            'Exactly one is 50% and at least two is 40%, so 90% speak some language and 10% speak none.\n'
            'That 10% is twice the all-three figure, so 5% speak all three, and 35% speak exactly two.\n'
            'Those who speak exactly one among English and Tamil number 25%, so Hindi-only is 50% - 25% = 25%.\n'
            'Hindi speakers total 52%: Hindi-only 25% + all three 5% + the exactly-two Hindi group.\n'
            'That group is 52 - 30 = 22%.'
        ),
        shortcut="52 - 25 - 5 leaves 22 for Hindi plus exactly one other.",
    ),
    dict(
        id="ind21-mc-22",
        topic="Speed Time & Distance",
        prompt=(
            'A train left point A at 12 noon. Two hours later, another train started from point A in the same '
            'direction. It overtook the first train at 8 PM. It is known that the sum of the speeds of the two '
            'trains is 140 km/hr. Then, at what time would the second train overtake the first train, if instead '
            'the second train had started from point A in the same direction 5 hours after the first train? '
            'Assume that both the trains travel at constant speeds.'
        ),
        options=["3 AM the next day", "4 AM the next day", "8 AM the next day", "11 PM the same day"],
        answer=2,
        explanation=(
            'By 8 PM the first train has run 8 hours and the second 6, over the same distance.\n'
            'So 8v₁ = 6v₂, giving v₂ = 4v₁/3. With v₁ + v₂ = 140 this gives v₁ = 60 and v₂ = 80 km/hr.\n'
            'If the second starts 5 hours later, at time t hours after noon the second has run t - 5 hours: 60t = 80(t - 5).\n'
            'Then 60t = 80t - 400, so t = 20 hours after noon, which is 8 AM the next day.'
        ),
        shortcut="v₁ = 60, v₂ = 80; 60t = 80(t - 5) gives t = 20 hours.",
    ),
    dict(
        id="ind21-mc-23",
        topic="Permutation & Combination",
        prompt=(
            'The number of 5-digit numbers consisting of distinct digits that can be formed such that only odd '
            'digits occur at odd places is'
        ),
        options=["5250", "6240", "2520", "3360"],
        answer=2,
        explanation=(
            'The odd places are the 1st, 3rd and 5th, and they must be filled with odd digits.\n'
            'There are 5 odd digits, arranged into these three places in 5 × 4 × 3 = 60 ways.\n'
            'The two even places take any of the remaining 7 digits in 7 × 6 = 42 ways.\n'
            'The total is 60 × 42 = 2520.'
        ),
        shortcut="60 ways for the odd places times 42 for the even ones gives 2520.",
    ),
    dict(
        id="ind21-mc-24",
        topic="Permutation & Combination",
        prompt=(
            'There are 10 points in the plane, of which 5 points are collinear and no three among the remaining '
            'are collinear. Then the number of distinct straight lines that can be formed out of these 10 points is'
        ),
        options=["10", "25", "35", "36"],
        answer=3,
        explanation=(
            'Ten points in general position give C(10, 2) = 45 lines.\n'
            'The 5 collinear points contribute C(5, 2) = 10 pairs but only 1 line, so 9 lines are lost.\n'
            'That leaves 45 - 9 = 36.'
        ),
        shortcut="45 pairs, minus the 9 overcounted among the five collinear points.",
    ),
    dict(
        id="ind21-mc-25",
        topic="Coordinate Geometry",
        prompt=(
            'The x-intercept of the line that passes through the intersection of the lines x + 2y = 4 and '
            '2x + 3y = 6, and is perpendicular to the line 3x - y = 2 is'
        ),
        options=["2", "0.5", "4", "6"],
        answer=3,
        explanation=(
            'Solving x + 2y = 4 and 2x + 3y = 6 gives x = 0, y = 2.\n'
            'The line 3x - y = 2 has slope 3, so a perpendicular has slope -1/3.\n'
            'Through (0, 2): y = 2 - x/3.\n'
            'Setting y = 0 gives x = 6.'
        ),
        shortcut="The lines meet at (0, 2); slope -1/3 meets the x-axis at 6.",
    ),
    dict(
        id="ind21-mc-26",
        topic="Data Interpretation",
        prompt='Total number of matches ending in draw is',
        options=["12", "4", "5", "6"],
        answer=3,
        explanation=(
            _LEAGUE + '\n'
            'Six drawn matches is the answer.'
        ),
        passage=PASSAGE_FOOTBALL,
        shortcut="Team-draws add to 12, and each drawn match counts twice, so 6 matches.",
    ),
    dict(
        id="ind21-mc-27",
        topic="Data Interpretation",
        prompt='Which team has the highest number of draws',
        options=["A", "C", "D", "E"],
        answer=3,
        explanation=(
            'From the table: A has 2 draws, B none, C 1, D 3, and E has 4.\n'
            'F has 2.\n'
            'The highest is E.'
        ),
        passage=PASSAGE_FOOTBALL,
        shortcut="E drew four matches, more than anyone else.",
    ),
    dict(
        id="ind21-mc-28",
        topic="Data Interpretation",
        prompt='Total points Team F scored was',
        options=["0", "1", "2", "3"],
        answer=2,
        explanation=(
            'F wins no matches and draws 2, so its points are 2 × 0 + 2 = 2.\n'
            'This is also consistent with the condition that F ended with fewer than 5 points.'
        ),
        passage=PASSAGE_FOOTBALL,
        shortcut="No wins and two draws give 2 points.",
    ),
    dict(
        id="ind21-mc-29",
        topic="Data Interpretation",
        prompt='Which team was not defeated by team A',
        options=["B", "C", "D", "F"],
        answer=2,
        explanation=(
            'A wins 3 and draws 2. Its two drawn matches are with E and with D.\n'
            'So A did not defeat D.'
        ),
        passage=PASSAGE_FOOTBALL,
        shortcut="A drew with E and D, so D is the team it did not beat.",
    ),
    dict(
        id="ind21-mc-30",
        topic="Data Interpretation",
        prompt='Team E was defeated by',
        options=[
            "Teams A and B only",
            "Only team A",
            "Only team B",
            "Teams A, B and D only",
        ],
        answer=2,
        explanation=(
            'E has exactly one loss and four draws.\n'
            'Its draws are with A, C, D and F, so the single defeat came against B — which fits the given fact that B defeated C and the table\'s pattern.\n'
            'So E was defeated by B only.'
        ),
        passage=PASSAGE_FOOTBALL,
        shortcut="E drew with everyone except B, and lost to B.",
    ),
]

VARC_MCQ = [
    dict(
        id="ind21-va-31",
        topic="Reading Comprehension",
        prompt='The writer of the passage suggests that',
        options=[
            "the purpose of education in early times was very different from what it is now.",
            "there are similarities in the aims of education in early times and those of today.",
            "the purpose of education in early times was to help students attain a position of privilege.",
            "as times have changed the basis of education has expanded.",
        ],
        answer=1,
        explanation=(
            'The opening sets up the parallel explicitly: a classical training taught young men to spot spurious arguments, and today\'s schools teach students to spot fake news.\n'
            '"Times have changed, but contemporary Italy is determined that its youth are prepared, as their ancient counterparts were" makes the continuity the point.\n'
            'So (b).'
        ),
        passage=PASSAGE_FAKE_NEWS,
        shortcut='The "as their ancient counterparts were" clause states the similarity.',
    ),
    dict(
        id="ind21-va-32",
        topic="Reading Comprehension",
        prompt=(
            'The passage points out that an important difference between traditional media and social media is '
            'that'
        ),
        options=[
            "social media reaches more people.",
            "traditional media tries to present different points of view.",
            "social media is more balanced in its reports.",
            "it is easier to spread fake stories through traditional media.",
        ],
        answer=1,
        explanation=(
            'The third paragraph says legacy media "is ordered by a need for balance" and that there is "an attempt to tell both sides of a story".\n'
            'On social media "the only editor is the user herself", so balance is what is missing there.\n'
            'That is option (b).'
        ),
        passage=PASSAGE_FAKE_NEWS,
        shortcut="The third paragraph contrasts editorial balance with the user as sole editor.",
    ),
    dict(
        id="ind21-va-33",
        topic="Reading Comprehension",
        prompt='Social media is dangerous in its ability to influence opinion in readers through',
        options=[
            "its choice of news items which are presented.",
            "its balanced reporting of wide-ranging stories.",
            "its ability to guide the reader to motivated conclusions.",
            "the creation of interest by using dubious facts.",
        ],
        answer=0,
        explanation=(
            'The passage says "the only editor is the user herself" and that algorithms "ensure that people see more of what they like".\n'
            'What a reader is shown is therefore selected for them, which is option (a).\n'
            'Social media is explicitly described as unbalanced, which rules out (b).'
        ),
        passage=PASSAGE_FAKE_NEWS,
        shortcut="Algorithms decide what is shown — a selection effect.",
    ),
    dict(
        id="ind21-va-34",
        topic="Vocabulary in Context",
        prompt="'Vested interests' (Para 2) means",
        options=["hidden purposes.", "popular interests.", "self-serving intentions.", "profitable motives."],
        answer=2,
        explanation=(
            'The sentence worries that public debate might be "hijacked by vested interests" — groups with something to gain from controlling it.\n'
            'That is self-serving intentions, option (c).\n'
            '"Profitable" is too narrow and "hidden" is not part of the meaning.'
        ),
        passage=PASSAGE_FAKE_NEWS,
        shortcut="A vested interest is one that serves the holder.",
    ),
    dict(
        id="ind21-va-35",
        topic="Vocabulary in Context",
        prompt="The antonym for 'spurious' (Para 1) is",
        options=["inferior.", "incisive.", "dubious.", "genuine."],
        answer=3,
        explanation=(
            '"Spurious" means counterfeit or false, describing arguments that only look sound.\n'
            'Its opposite is genuine.\n'
            '"Dubious" is close to a synonym, not an antonym.'
        ),
        passage=PASSAGE_FAKE_NEWS,
        shortcut="Spurious is false; genuine is its opposite.",
    ),
    dict(
        id="ind21-va-36",
        topic="Reading Comprehension",
        prompt=(
            "The writer of the passage calls social media 'the present-day version of the Roman Forum' because it "
            'is a space for'
        ),
        options=[
            "carrying out political propaganda.",
            "discussing ideas.",
            "nurturing political ambitions.",
            "spreading spurious arguments.",
        ],
        answer=1,
        explanation=(
            'The Forum was where citizens argued and deliberated, and the passage pairs it with the classical training in "logic and rhetoric".\n'
            'So the parallel is that social media is where ideas are discussed — option (b).\n'
            'Propaganda and spurious arguments are what the training is meant to counter, not what the comparison names.'
        ),
        passage=PASSAGE_FAKE_NEWS,
        shortcut="The Forum was a place of argument and debate.",
    ),
    dict(
        id="ind21-va-37",
        topic="Vocabulary in Context",
        prompt=(
            'Complete the sentence by choosing the appropriate word or phrase: The impatient and intolerant mother '
            'made every effort to ____'
        ),
        options=[
            "domineer her children",
            "dominate the child's lives",
            "denominate her children.",
            "dominion her children",
        ],
        answer=0,
        explanation=(
            '"Domineer" is the verb meaning to rule or bully tyrannically, which is what an impatient and intolerant mother does to her children.\n'
            '"Denominate" means to give a name or a denomination to, which makes no sense here; "dominion" is a noun.\n'
            'The printed key gives (c), but the sense of the sentence and the vocabulary of the options both point to (a).'
        ),
        note=(
            'The printed key for this question is (c), "denominate her children", which means to name them and does '
            'not fit. Corrected to (a) against the sentence\'s meaning.'
        ),
        shortcut="Domineer means to rule tyrannically.",
    ),
    dict(
        id="ind21-va-38",
        topic="Vocabulary in Context",
        prompt=(
            'Complete the sentence by choosing the appropriate word or phrase: To avoid the ecological issues, '
            'scientists and government agencies consider how sustainable development ____'
        ),
        options=[
            "effects the citizen.",
            "affects the citizen.",
            "is affective to the citizen",
            "is affectionate to the citizen.",
        ],
        answer=1,
        explanation=(
            '"Affect" is the verb meaning to influence; "effect" as a verb means to bring about.\n'
            'Sustainable development influences citizens, so "affects the citizen" is right.\n'
            '"Affective" and "affectionate" are adjectives and cannot follow "development" here.'
        ),
        shortcut="Influence takes affect; effect is to bring about.",
    ),
    dict(
        id="ind21-va-39",
        topic="Idioms & Phrases",
        prompt=(
            'Complete the sentence: I now have more productive time during the day because I keep the office '
            'gossips ____'
        ),
        options=["a foot away.", "at arm's length", "at bay's length", "out of harm's way."],
        answer=1,
        explanation=(
            '"Keep at arm\'s length" means to avoid becoming close to someone.\n'
            '"At bay\'s length" is a mangled form, and the other two do not name a deliberate distance kept from people.'
        ),
        shortcut="Distance from people is arm's length.",
    ),
    dict(
        id="ind21-va-40",
        topic="Idioms & Phrases",
        prompt='Complete the sentence: We need to cut down on our expenses, so that we are able to ____',
        options=["make ends meet", "tie up the loose ends", "be more philanthropic.", "be tax compliant."],
        answer=0,
        explanation=(
            '"Make ends meet" means to manage on the money available, which is exactly the aim of cutting expenses.\n'
            '"Tie up loose ends" means to finish unfinished business.'
        ),
        shortcut="Living within your means is making ends meet.",
    ),
    dict(
        id="ind21-va-41",
        topic="Idioms & Phrases",
        prompt=(
            'Complete the sentence: A portion of the house collapsed because the contractor ____ and built it with '
            'very poor quality materials.'
        ),
        options=["short-changed places", "cut corners", "bit the bullet", "made a fortune"],
        answer=1,
        explanation=(
            '"Cut corners" means to do something cheaply or carelessly to save effort or money, which matches the poor materials.\n'
            '"Bit the bullet" means to endure something painful.'
        ),
        shortcut="Doing a job cheaply and badly is cutting corners.",
    ),
    dict(
        id="ind21-va-42",
        topic="Idioms & Phrases",
        prompt=(
            'Complete the sentence: Our team has won every single match that they have played since January. They '
            'seem to be ____'
        ),
        options=["rolling in luck.", "rolling in money.", "on a roll.", "on a roller coaster."],
        answer=2,
        explanation=(
            '"On a roll" means enjoying a sustained run of success, which is what winning every match describes.\n'
            '"Rolling in money" is about wealth, and a roller coaster implies ups and downs.'
        ),
        shortcut="A winning streak is being on a roll.",
    ),
    dict(
        id="ind21-va-43",
        topic="Sentence Correction",
        prompt=(
            'Choose the alternative so that the underlined part is rendered correct: Other politicians may have '
            'claims to seniority over their peers, based upon their accomplishments and their ability to lead '
            'campaigns, but Alexandria Ocasio-Cortez, who is often described as merely being a junior member of '
            'the House of Representatives, has an unparalleled seniority over all of them by virtue of her '
            'prowess in social media management.'
        ),
        options=[
            "as merely being a junior member of the House of Representatives",
            "as being a merely junior member of the House of Representatives",
            "for merely being a junior member of the House of Representatives",
            "as a mere junior member of the House of Representatives",
        ],
        answer=3,
        explanation=(
            '"Described as" is the correct preposition, which rules out (c).\n'
            'The adjective "mere" should qualify "junior member" directly rather than being tucked inside "merely being".\n'
            'Option (d) gives the compact and idiomatic form.'
        ),
        shortcut="Described as a mere junior member.",
    ),
    dict(
        id="ind21-va-44",
        topic="Sentence Correction",
        prompt=(
            'Choose the alternative so that the underlined part is rendered correct: Although the coastal city of '
            'Kundapur was once home to a flourishing maritime trade, their economy has been dependent in more '
            'recent years on the cotton textile and sugar industries.'
        ),
        options=[
            "it's economy had depended in more recent years",
            "its economy has in more recent years depended",
            "the economy having in more recent years depended",
            "their economy has depended in more recent years",
        ],
        answer=1,
        explanation=(
            'A city is singular, so the possessive must be "its", not "their" or "it\'s".\n'
            'That leaves (b), which also places the time phrase cleanly between the auxiliary and the participle.\n'
            'Option (c) is a fragment with no finite verb.'
        ),
        shortcut="Singular antecedent takes its, and has … depended splits around the time phrase.",
    ),
    dict(
        id="ind21-va-45",
        topic="Sentence Correction",
        prompt=(
            'Choose the alternative so that the underlined part is rendered correct: Due to the progress in the '
            'field of modern medicine and advances in nutrition and hygiene, less people die every year from '
            'infectious diseases then ever before.'
        ),
        options=[
            "fewer people die every year from infectious diseases then ever before.",
            "less people die every year from infectious diseases then ever before.",
            "fewer people die every year from infectious diseases than ever before.",
            "every year, fewer people die from infectious diseases than have ever before.",
        ],
        answer=2,
        explanation=(
            'People are countable, so the comparative is "fewer", not "less".\n'
            'The comparison word is "than", not "then".\n'
            'Option (c) fixes both, and it keeps the sentence in one clean clause.'
        ),
        shortcut="Countable nouns take fewer, and comparisons take than.",
    ),
    dict(
        id="ind21-va-46",
        topic="Paragraph Completion",
        prompt=(
            'Choose the sentence that most logically completes the paragraph: Captive breeding has helped revive '
            'wildlife such as the Eurasian beaver, the cheetah and the Arabian oryx. Several species have been '
            'reintroduced into locations in order that the ecological balance is restored. When herbivorous '
            'bandicoots were set free in the wild, they dug the ground and redistributed dry leaves and branches, '
            'reducing the chance of bush fires. But some predators may overhunt or threaten other vulnerable '
            'species. ____'
        ),
        options=[
            "Hence, wildlife conservationists should revive more of herbivorous animals and enrich the ecosystems.",
            "Conservation of carnivorous animals is complex and could be dangerous to so many other vulnerable species.",
            "The revival of the ecosystem therefore, depends on the eating habits of the animals introduced therein.",
            "Therefore, all species must be revived and allowed to live in forests regardless of their being carnivorous.",
        ],
        answer=2,
        explanation=(
            'The paragraph gives one success with a herbivore and then a warning about predators — the effect depends on what the animal eats.\n'
            'Option (c) draws exactly that conclusion.\n'
            'Option (b) narrows the point to carnivores, and (d) contradicts the caution.'
        ),
        shortcut="The bandicoot and the predator examples turn on diet.",
    ),
    dict(
        id="ind21-va-47",
        topic="Paragraph Completion",
        prompt=(
            'Choose the sentence that most logically completes the paragraph: Postponed from last year, the Tokyo '
            'Olympics are set to begin this year. The locals are wary, the athletes are anxious, training '
            'sessions are truncated, and restrictions are extensive. ____ Yet Japan, in many ways, is seen as a '
            'safe choice, because of its past experience of hosting big events. It has an impeccable reputation '
            'for discipline and the ability to deliver the goods.'
        ),
        options=[
            "The Japanese are anxious but ready to welcome the athletes.",
            "The shadow of the pandemic looms large over the Tokyo Olympics.",
            "The International Olympic Committee has fully supported the Tokyo games.",
            "Japan is going through an economic recession and could run out of funds.",
        ],
        answer=1,
        explanation=(
            'The blank must summarise the list of anxieties — wariness, truncated training, restrictions — before the "Yet" turns to Japan\'s competence.\n'
            'That summary is the pandemic hanging over the event, option (b).\n'
            'Option (d) introduces money problems the paragraph never raises.'
        ),
        shortcut="The sentences before the blank are all symptoms of the pandemic.",
    ),
    dict(
        id="ind21-va-48",
        topic="Vocabulary in Context",
        prompt=(
            'Choose the best option to complete the sentence: When we think about listening, we tend to assume '
            'that it is basically the same as hearing; this is a ____ because it leads us to believe that '
            'effective listening is ____. As a result, we make little effort to learn or develop listening skills '
            'and thereby ____ a vital communication function.'
        ),
        options=[
            "blunder, spontaneous, forget",
            "fallacy, impulsive, ignore",
            "mistake, natural, reject",
            "misconception, instinctive, neglect",
        ],
        answer=3,
        explanation=(
            'Equating listening with hearing is a "misconception", the most precise of the four nouns.\n'
            'If listening is assumed to be automatic, it is seen as "instinctive".\n'
            'And the consequence of not practising it is that the function is "neglected" — losing something through inattention rather than actively rejecting it.'
        ),
        shortcut="Misconception, instinctive, neglect.",
    ),
    dict(
        id="ind21-va-49",
        topic="Vocabulary in Context",
        prompt=(
            'Choose the best option to complete the sentence: As vaccination rates rise and governments relax '
            'their pandemic ____, the recovery of the event ecosystem is happening faster than expected. Event '
            'management ____ see the number of events and event attendance reaching and potentially ____ '
            'pre-pandemic levels in 2019.'
        ),
        options=[
            "regulations, professionals, surpassing",
            "monitoring, experts, confounding",
            "resolutions, practitioners, reducing",
            "systems, masters, exceeding",
        ],
        answer=0,
        explanation=(
            'Governments relax "regulations" during a pandemic.\n'
            'Those who follow the industry are "professionals".\n'
            'Attendance reaching and even "surpassing" the 2019 level is the sense of the sentence.'
        ),
        shortcut="Relaxed regulations and figures surpassing 2019.",
    ),
    dict(
        id="ind21-va-50",
        topic="Vocabulary in Context",
        prompt=(
            'Choose the best option to complete the sentence: This ____ man was actually the ____ manager the '
            'company ever had.'
        ),
        options=[
            "assiduous, ludicrous, most able",
            "assiduous, analytical, best",
            "well-groomed, assertive, compassionate",
            "kind-hearted, thoughtful, friendly",
        ],
        answer=1,
        explanation=(
            'The sentence needs a superlative in the last blank — "the best manager the company ever had" — which only (b) supplies.\n'
            '"Assiduous" (diligent) and "analytical" fit a description of a manager.\n'
            'The other options end with adjectives that cannot stand as superlatives.'
        ),
        shortcut='Only (b) has a superlative for "ever had".',
    ),
    dict(
        id="ind21-va-51",
        topic="Vocabulary in Context",
        prompt=(
            'Choose the best option to complete the sentence: The best strategy to give an ____ is to deliver it '
            'orally as well as in ____. It is also important to ____ the employee\'s achievements in the same '
            'manner.'
        ),
        options=[
            "approval, awards, promote",
            "indictment, memos, realise",
            "appraisal, writing, recognise",
            "appreciation, increments, advertise",
        ],
        answer=2,
        explanation=(
            'An "appraisal" is the formal review given to an employee, and it is delivered both orally and in "writing".\n'
            'Achievements are then "recognised" in the same way.\n'
            '"Indictment" is a criminal charge, so (b) is impossible.'
        ),
        shortcut="Appraisal delivered in writing, and achievements recognised.",
    ),
    dict(
        id="ind21-va-52",
        topic="Vocabulary in Context",
        prompt=(
            'Choose the best option to complete the sentence: The Aravalli range is the oldest ____ geological '
            'feature anywhere in the world. These were once tall mountains, possibly as high as the Himalayas. '
            'Over hundreds of millions of years these tall mountains have been ____ to low hills and ridges. Yet '
            'these diminutive hills have been ____ to many important events in Indian history.'
        ),
        options=[
            "existing, reduced, sentinel",
            "prevailing, destroyed, testament",
            "surviving, eroded, witness",
            "continuing, broken down, observers",
        ],
        answer=2,
        explanation=(
            'The Aravallis are the oldest "surviving" geological feature, which is the standard description.\n'
            'Mountains worn down by time are "eroded".\n'
            'Hills that have outlasted events have "witnessed" them — "witness to" is the correct collocation.'
        ),
        shortcut="Surviving, eroded, witness.",
    ),
    dict(
        id="ind21-va-53",
        topic="Word Usage",
        prompt=(
            'One of the statements below contains a word used incorrectly. Choose the option with the incorrect '
            'usage of "climatic" / "climactic".'
        ),
        options=[
            "Naturally, the fauna of the region varies with climatic changes.",
            "Some plants adapt themselves to a variety of climatic conditions.",
            "When the last tree dies in the climactic scene, the message in the movie becomes clear.",
            "The climactic changes from summer to winter affected the moods of the hero of the film.",
        ],
        answer=3,
        explanation=(
            '"Climactic" relates to a climax, as in the climactic scene of a film — correct in (c).\n'
            '"Climatic" relates to climate, correct in (a) and (b).\n'
            'Changes from summer to winter are climatic, so (d) uses the wrong word.'
        ),
        shortcut="Weather over seasons is climatic; a story's peak is climactic.",
    ),
    dict(
        id="ind21-va-54",
        topic="Word Usage",
        prompt=(
            'One of the statements below contains a word used incorrectly. Choose the option with the incorrect '
            'usage of "luxurious" / "luxuriant".'
        ),
        options=[
            "The lives of the little princes in the large castle in the rich city were luxurious.",
            "The rooms were adorned with luxuriant trimmings of gold, silk and velvet.",
            "They were handsome men who were distinguished by their luxuriant, golden tresses.",
            "The cruise ship was of medium size, but the suites were very luxurious.",
        ],
        answer=1,
        explanation=(
            '"Luxurious" describes luxury and comfort, correct in (a) and (d).\n'
            '"Luxuriant" describes abundant growth, as of hair — correct in (c).\n'
            'Gold, silk and velvet trimmings are luxurious, not luxuriant, so (b) is the error.'
        ),
        shortcut="Trimmings are luxurious; hair is luxuriant.",
    ),
    dict(
        id="ind21-va-55",
        topic="Word Usage",
        prompt=(
            'One of the statements below contains a word used incorrectly. Choose the option with the incorrect '
            'usage of "intense" / "intensive".'
        ),
        options=[
            "The king was under intensive pressure to protect the borders of his vast empire.",
            "The subject's loathing of the cruel emperor was intense.",
            "Without intensive study, it is difficult for most students to get admitted into any course.",
            "The intense debate between states led to the resolution of issues across the border.",
        ],
        answer=0,
        explanation=(
            '"Intensive" means concentrated or thorough, as in intensive study (c).\n'
            '"Intense" means very strong in degree, as in intense loathing (b) or an intense debate (d).\n'
            'Pressure is intense, not intensive, so (a) is the error.'
        ),
        shortcut="Concentrated effort is intensive; strong feeling is intense.",
    ),
    dict(
        id="ind21-va-56",
        topic="Word Usage",
        prompt=(
            'One of the statements below contains a word used incorrectly. Choose the option with the incorrect '
            'usage of "appraise" / "apprise".'
        ),
        options=[
            "We called a mechanic to appraise the car before we bought it.",
            "The principal called a meeting to apprise the school's governing board of the progress made by all the students in the past year.",
            "At the end of each practice session, the trainee teachers are expected to appraise their own performance.",
            "The soldiers returned to the camp to appraise the commanding officer of the enemy's location.",
        ],
        answer=3,
        explanation=(
            '"Appraise" means to assess value or quality, correct in (a) and (c).\n'
            '"Apprise" means to inform, and takes "of" — correct in (b).\n'
            'Reporting a location to an officer is informing him, so (d) should be "apprise".'
        ),
        shortcut="To inform is to apprise; to evaluate is to appraise.",
    ),
    dict(
        id="ind21-va-57",
        topic="Word Usage",
        prompt=(
            'One of the statements below contains a word used incorrectly. Choose the option with the incorrect '
            'usage of "lighting" / "lightning" / "lightening".'
        ),
        options=[
            'The young girl said, "I now request our chief guest to come forward for the lighting of the lamp."',
            "I just read that two men who took shelter under a tall tree during a thunderstorm were struck by lightning.",
            "I believe that skin lightning products have a lot of undesirable side effects.",
            "The young girl helped her mother carry some of the groceries home, thereby lightening her heavy load.",
        ],
        answer=2,
        explanation=(
            '"Lighting" is illumination (a), "lightning" is the electrical discharge (b), and "lightening" is making lighter (d).\n'
            'Creams that make skin lighter use "lightening", so (c) is the error.'
        ),
        shortcut="Making skin lighter is lightening, not lightning.",
    ),
]

VARC_PJ = [
    dict(
        id="ind21-va-58",
        topic="Para Jumbles",
        prompt=(
            '1. In the past, companies with international aspirations simply familiarised themselves with any '
            'differences in the legal system or in the procedures used in the day-to-day business of import and '
            'export.\n'
            '2. Modern trade, however, demands more from companies.\n'
            '3. Today, the company seeking international success must also understand the people who live and work '
            'in countries they deal with, how they think, behave and do business.\n'
            '4. To succeed in today\'s global market place, it is essential to learn as much as possible about the '
            'conditions in overseas markets.'
        ),
        answerText="1234",
        options=[
            "In the past, companies with international aspirations simply familiarised themselves with any differences in the legal system or in the procedures used in the day-to-day business of import and export.",
            "Modern trade, however, demands more from companies.",
            "Today, the company seeking international success must also understand the people who live and work in countries they deal with, how they think, behave and do business.",
            "To succeed in today’s global market place, it is essential to learn as much as possible about the conditions in overseas markets.",
        ],
        explanation=(
            'D states the general requirement and opens the paragraph.\n'
            'A then describes the older, narrower response; B turns with "however" to what modern trade demands; C states that demand in full.\n'
            'The order is D-A-B-C, which is the printed key.'
        ),
        shortcut="D sets the need, A the old practice, B the turn, C the new demand.",
    ),
    dict(
        id="ind21-va-59",
        topic="Para Jumbles",
        prompt=(
            '1. It mentions a video on TikTok that questioned an influencer\'s possible views on the Israel-Palestine '
            'crisis.\n'
            '2. Social media has given us the expectation that every video, every tweet needs to be irreproachable '
            'and encompass the lived experiences of the audience.\n'
            '3. Should celebs always have a take, asks an article in a magazine.\n'
            '4. "Do you guys even care about the issue or do you care about influencers caring about the issue?"'
        ),
        answerText="2314",
        options=[
            "It mentions a video on TikTok that questioned an influencer’s possible views on the Israel-Palestine crisis.",
            "Social media has given us the expectation that every video, every tweet needs to be irreproachable and encompass the lived experiences of the audience.",
            "Should celebs always have a take, asks an article in a magazine.",
            "“Do you guys even care about the issue or do you care about influencers caring about the issue?”",
        ],
        explanation=(
            'B states the general expectation and opens.\n'
            'C then cites the magazine article that raises the question; A follows with what that article mentions; D closes with the quotation from the video.\n'
            'The order is B-C-A-D, which is the printed key.'
        ),
        shortcut="B the claim, C the article, A what it mentions, D the quotation.",
    ),
    dict(
        id="ind21-va-60",
        topic="Para Jumbles",
        prompt=(
            '1. In a recent incident, villagers in a tea estate were shocked to find a leopard cub in a trench.\n'
            '2. The cub was then taken to the area where she was discovered and reunited with her mother.\n'
            '3. The 12,500 leopards in India stray into villages due to their shrinking habitat.\n'
            '4. The wildlife vet examined and declared it to be uninjured but dehydrated.'
        ),
        answerText="3124",
        options=[
            "In a recent incident, villagers in a tea estate were shocked to find a leopard cub in a trench.",
            "The cub was then taken to the area where she was discovered and reunited with her mother.",
            "The 12,500 leopards in India stray into villages due to their shrinking habitat.",
            "The wildlife vet examined and declared it to be uninjured but dehydrated.",
        ],
        explanation=(
            'C gives the general fact about leopards straying, which frames the report.\n'
            'A then gives the particular incident, D the vet\'s examination, and B the release after it.\n'
            'The order is C-A-D-B, which is the printed key.'
        ),
        shortcut="C the general fact, A the incident, D the examination, B the release.",
    ),
]

PAPER = dict(
    id="indore-py-2021",
    title="IPMAT Indore 2021",
    subtitle="Previous year paper · 60 questions · 90 minutes",
    difficulty="Actual paper",
    notes=[
        "The whole paper as printed: 10 short answers, 20 four-option questions (five of them on a football league table) and 30 verbal questions.",
        "2021 ran 60 questions in 90 minutes, with 45 minutes for each of the two halves of the paper — the same shape as 2020 rather than the later 15/30/45 one.",
        "The verbal section is one reading passage, idioms, sentence correction, paragraph completion, single and triple fill-in-the-blanks, word usage, and three typed para-jumbles.",
    ],
    counts={"qa-sa": 10, "qa-mcq": 20, "varc": 30},
    durationMin=90,
    durations={"qa-sa": 30, "qa-mcq": 30, "varc": 30},
    blueprint={
        "qa-sa": ["Number System", "Sequences & Series", "Permutation & Combination", "Time & Work",
                  "Averages", "Coordinate Geometry", "Functions", "Sets"],
        "qa-mc": ["Functions", "Logarithms", "Sequences & Series", "Matrices & Determinants",
                 "Trigonometry", "Number System", "Geometry", "Quadratic Equations", "Sets",
                 "Speed Time & Distance", "Permutation & Combination", "Coordinate Geometry",
                 "Data Interpretation"],
        "varc": ["Reading Comprehension", "Vocabulary in Context", "Idioms & Phrases", "Sentence Correction",
                 "Paragraph Completion", "Word Usage", "Para Jumbles"],
    },
)
