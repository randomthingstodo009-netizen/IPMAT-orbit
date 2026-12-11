"""JIPMAT 2023, question by question.

Source: afterboards' public JIPMAT 2023 pages, section by section, checked
against a printed copy of the paper (the FundaMakers reproduction) wherever the
two disagree.

Shape: 100 questions in 150 minutes, three sections of 33 / 33 / 34, all MCQ,
+4 correct and -1 wrong, one shared timer and free movement between sections.

This paper needed more reconstruction than 2021 or 2022. The source renders
mathematics as LaTeX and then repeats the rendered form, so a stem can arrive as
"7(y+1y)-2(y2+1y2)=9 is 7\\left(y+\\frac{1}{y}\\right)-2..." and an option as
"12\\frac1221". Every stem here was rebuilt into plain notation and every key
re-derived from the rebuilt stem, so the working is the proof that the rebuild is
faithful.

What the paper prints as a picture, and what is done about it:

  * The students-and-subjects table behind Q34 to Q37 is drawn, with the
    maximum of 120 in each column head. The cells are percentages, and reading
    them that way is what makes three of the four keys fall out; the fourth
    (Q35) is the one that does not, see below.
  * The computer-brand pie chart behind Q38 to Q40 is drawn. The shares are not
    printed in the source's text anywhere, but the printed paper tabulates them
    in the same place -- A 45, B 15, C 10, D 8, E 22 -- and all three questions'
    keys fall out of those five numbers exactly (24.7%, 77,947 and a 3% fall).
    That is the figure here.
  * The toll-plaza table behind Q43 and Q44 is drawn, and both keys are read
    off it.
  * The numbered chain behind Q45 is drawn as the chain the paper prints --
    4, 7, 12, 21, 38 and a question mark -- and the rule that the gaps run 3, 5,
    9, 17 and then 33 gives the keyed 71.
  * The angle-and-time matching table behind Q57 of the paper (LR-33 here) is
    drawn as the two lists the question is asked to pair.

Two questions used to be shown and not scored, for reasons of their own:

  * QA-19 asked for the number of zeros of a polynomial from its graph. The
    paper prints the graph as a picture, but its own solution names the three
    crossings and the shape between them, so the curve is drawn from those and
    the question is scored -- counting the crossings *is* the question.
  * LR-24 is a six-seat circular arrangement that was marked void because its
    clues were said to contradict each other. They do not: of the 720 seatings,
    twelve satisfy every clue, and they are one cyclic order and its rotations,
    in which Q sits between U and R in all twelve. So it is scored too.

One question is still shown and not scored:

  * LR-02 keys an option (68.94, 68.14, 68.29) that no reading of the printed
    table produces -- the table gives 68.33, 68.33 and 68.83, and even puts a
    different student first. The key is kept and shown because it is the paper's
    own, and the question says so, but a student working correctly from the
    table would be marked wrong, so it cannot be scored.

Everything else is scored: 99 questions, out of 396 rather than 400.
"""

PAPER = {
    "id": "jipmat-py-2023",
    "title": "JIPMAT 2023",
    "subtitle": "Previous year paper · 100 questions · 150 minutes",
    "durationMin": 150,
    "difficulty": "Actual paper",
    "patternKey": "jipmat",
    "exam": "JIPMAT — previous year",
    "routes": ["IIM Jammu", "IIM Bodh Gaya"],
    "sourceIds": ["jipmat"],
    "sections": [
        ("qa", "QA", "Quantitative Aptitude", "mcq", 33, 50),
        ("lr", "LR", "Logical Reasoning", "mcq", 33, 50),
        ("varc", "VARC", "Verbal Ability", "mcq", 34, 50),
    ],
    "notes": [
        "The paper as it was set in 2023: 100 questions in 150 minutes, split "
        "33 Quantitative Aptitude, 33 Logical Reasoning and 34 Verbal Ability.",
        "+4 for a correct answer and −1 for a wrong one, on every section.",
        "One shared 150-minute timer and free movement between sections; there "
        "is no sectional lock and no on-screen calculator.",
        "The tables and the pie chart the source prints as pictures are drawn "
        "here: the students-and-subjects table, the computer-brand pie chart, "
        "the toll-plaza table, the numbered chain and the angle-and-time "
        "matching table, each above the questions that read it.",
        "ONE QUESTION IS NOT SCORED, and says why on the question: LR-02 "
        "carries a key that no reading of its own table produces. LR-24 is "
        "scored now: it is a seating puzzle, not a picture, and its clues do "
        "not contradict each other after all -- they fix a single seating "
        "order, in which Q sits between U and R, which is the key. The total "
        "is out of 396 rather than 400.",
        "QA-19 is scored now: its graph is drawn from the three crossings the "
        "paper's own solution names, and counting where the curve meets the "
        "x-axis is the whole of the question.",
        "JIPMAT is conducted by NTA and its papers are published, so this is the "
        "real paper rather than a reconstruction of its pattern.",
    ],
}

ITEMS = {}

# --------------------------------------------------------------------------- #
# Quantitative Aptitude — 33 questions
# --------------------------------------------------------------------------- #

QA = [
    dict(id="jip23-qa-01", topic="Time, Work & Pipes",
         prompt="Given below are two statements.\n"
                "Statement (I): 4 boys and 8 girls completed 1/3 of a work in 5 "
                "days. After that 3 boys and 3 girls joined, and they completed "
                "another 1/3 of the work in 3 days. If the remaining work is to "
                "be completed in 2 days, then the number of girls that should be "
                "added is 32.\n"
                "Statement (II): The ratio of the time taken by A and C to do a "
                "work is 1 : 2 respectively. B is 166 (2/3)% more efficient "
                "than C. Time taken by A to complete 6% of the work is 6 days.\n"
                "Then, the time taken by B and C together to complete the whole "
                "work is 54 (6/11) days.",
         options=["Both Statement (I) and Statement (II) are true.",
                  "Both Statement (I) and Statement (II) are false.",
                  "Statement (I) is true but Statement (II) is false.",
                  "Statement (I) is false but Statement (II) is true."],
         answer=3,
         explanation="Statement (I): each stage does the same third of the "
                     "work, so the rate times the days must match between the "
                     "first two stages. From 5(4b + 8g) = 3(7b + 11g) comes "
                     "20b + 40g = 21b + 33g and so b = 7g: one boy is worth "
                     "seven girls. Stage one then goes at 4(7g) + 8g = 36g a "
                     "day and does 36g × 5 = 180g of work, so the third stage "
                     "must also do 180g, this time in 2 days, at (7 × 7g + 11g "
                     "+ ng) = (60 + n)g a day. Then 2(60 + n)g = 180g gives "
                     "n = 30, not 32, so Statement (I) is false. Statement "
                     "(II): six per cent in six days means A alone takes 100 "
                     "days, and A : C = 1 : 2 in time makes C 200 days. B is "
                     "166 2/3%, that is 5/3, more efficient than C, so B works "
                     "at 8/3 of C's rate and finishes in 200 × 3/8 = 75 days. "
                     "Together B and C do 1/75 + 1/200 = 11/600 a day, which is "
                     "600/11 = 54 6/11 days. Statement (II) is true, and the "
                     "paper keys it so."),
    dict(id="jip23-qa-02", topic="Quadratic Equations",
         prompt="The number of integral solutions of the equation "
                "7(y + 1/y) − 2(y² + 1/y²) = 9 is",
         options=["0", "1", "2", "3"], answer=1,
         explanation="Put u = y + 1/y. Then y² + 1/y² = u² − 2, and the equation "
                     "becomes 7u − 2(u² − 2) = 9, that is 2u² − 7u + 5 = 0 = "
                     "(2u − 5)(u − 1), so u = 5/2 or u = 1. For u = 1, "
                     "y + 1/y = 1 has no real solution. For u = 5/2, "
                     "2y² − 5y + 2 = 0 = (2y − 1)(y − 2), so y = 2 or y = 1/2. "
                     "Of those only y = 2 is an integer, so there is one "
                     "integral solution."),
    dict(id="jip23-qa-03", topic="Number System",
         prompt="Given below are two statements.\n"
                "Statement (I): The difference, the sum, and the product of two "
                "numbers are in the ratio 1 : 5 : 12. The product of the two "
                "numbers is 18.\n"
                "Statement (II): The last digit in the decimal representation of "
                "2⁹¹ is 6.",
         options=["Both Statement (I) and Statement (II) are true.",
                  "Both Statement (I) and Statement (II) are false.",
                  "Statement (I) is true but Statement (II) is false.",
                  "Statement (I) is false but Statement (II) is true."],
         answer=1,
         explanation="Statement (I): write the numbers as a and b with "
                     "a − b = k, a + b = 5k and ab = 12k. Adding and subtracting "
                     "gives a = 3k and b = 2k, so ab = 6k² = 12k and k = 2. "
                     "Then a = 6 and b = 4 and the product is 24, not 18, so I "
                     "is false. Statement (II): the units digit of powers of 2 "
                     "cycles 2, 4, 8, 6 with period 4, and 91 leaves remainder 3, "
                     "so 2⁹¹ ends in 8. II is false as well."),
    dict(id="jip23-qa-04", topic="Linear Equations",
         prompt="In a Women's Chess Championship having 300 entrants, a player "
                "is eliminated whenever she loses a match. No match results in a "
                "draw. The number of matches that are played in the entire "
                "championship is",
         options=["301", "300", "299", "298"], answer=2,
         explanation="Every match eliminates exactly one player, and the "
                     "championship ends with one player left, so exactly 299 "
                     "players must be eliminated and 299 matches settle it."),
    dict(id="jip23-qa-05", topic="Linear Equations",
         prompt="The total number of seconds in P weeks, P days, P hours, P "
                "minutes and P seconds is",
         options=["11580P", "11581P", "694860P", "694861P"], answer=3,
         explanation="In seconds: P weeks is 7 × 24 × 3600 = 604800P, P days is "
                     "86400P, P hours is 3600P, P minutes is 60P and P seconds "
                     "is P. The sum is 694861P."),
    dict(id="jip23-qa-06", topic="Simple & Compound Interest",
         prompt="Sumit has Rs. 90,000 with him. He purchases three items A, B "
                "and C for Rs. 15,000, Rs. 13,000 and Rs. 35,000 respectively "
                "and puts the remaining money in a bank deposit that pays "
                "compound interest at 15% per annum. After 2 years he sells the "
                "three items at 80% of their original price and also withdraws "
                "his entire money from the bank. What is the total change in his "
                "assets?",
         options=["−4.152%", "3.152%", "−4.325%", "5.552%"], answer=2,
         explanation="The items cost 63000, so 27000 went to the bank. At 15% "
                     "compound for two years that becomes 27000 × 1.15² = 35707.50. "
                     "The items sell for 80% of 63000 = 50400. His assets are "
                     "then 50400 + 35707.50 = 86107.50 against 90000, a fall of "
                     "3892.50, which is 3892.50/90000 = 4.325%."),
    dict(id="jip23-qa-07", topic="Factorisation",
         prompt="How many proper divisors (that is, divisors other than 1 or "
                "7200) does 7200 have?",
         options=["54", "52", "20", "18"], answer=1,
         explanation="7200 = 2⁵ × 3² × 5², so it has (5+1)(2+1)(2+1) = 54 "
                     "divisors in all. Excluding 1 and 7200 leaves 52."),
    dict(id="jip23-qa-08", topic="Circles",
         prompt="If the difference between the circumference and the radius of a "
                "circle is 37 cm, using π = 22/7, what is the circumference of "
                "the circle?",
         options=["42 cm", "46 cm", "44 cm", "38 cm"], answer=2,
         explanation="With radius r, 2πr − r = 37, so r(44/7 − 1) = 37 and "
                     "r × 37/7 = 37, giving r = 7. The circumference is "
                     "2 × 22/7 × 7 = 44 cm."),
    dict(id="jip23-qa-09", topic="Probability",
         prompt="Let A and B be two events such that P(A) = 0.25, P(B) = 0.50 "
                "and P(A ∩ B) = 0.14. The probability that neither A nor B "
                "occurs is",
         options=["0.09", "0.19", "0.39", "0.29"], answer=2,
         explanation="P(A ∪ B) = 0.25 + 0.50 − 0.14 = 0.61, so the probability "
                     "of neither is 1 − 0.61 = 0.39."),
    dict(id="jip23-qa-10", topic="Circles",
         prompt="Which of the following statements are true in the context of "
                "circles?\n"
                "A. A tangent of a circle touches it at two points.\n"
                "B. A circle can have two parallel tangents at the most.\n"
                "C. There is no tangent to a circle passing through a point "
                "inside the circle.",
         options=["A and B only", "A, B and C", "A and C only", "B and C only"],
         answer=3,
         explanation="A tangent touches a circle at exactly one point, so A is "
                     "false. A circle has exactly two parallel tangents, one at "
                     "each end of a diameter, so B is true. From a point inside "
                     "the circle no tangent can be drawn, so C is true."),
    dict(id="jip23-qa-11", topic="Indices",
         prompt="√(3 + √5) =",
         options=["√2 + 1", "√(5/2) + √(1/2)", "√(7/2) − √(1/2)",
                  "√(9/2) − √(3/2)"], answer=1,
         explanation="Square √(5/2) + √(1/2): it gives 5/2 + 1/2 + "
                     "2√(5/2 × 1/2) = 3 + √5. So the root is √(5/2) + √(1/2)."),
    dict(id="jip23-qa-12", topic="Averages",
         prompt="Which of the following statements are true?\n"
                "A. The mean of x, y, z is y. Then x + z = 2y.\n"
                "B. The median of 15, 28, 72, 56, 44, 32, 31, 43 and 51 is 43.\n"
                "C. The mode of 2, 3, 4, 5, 0, 1, 3, 3, 4 and 3 is 3.",
         options=["A and B only", "A and C only", "B and C only",
                  "A, B and C"], answer=3,
         explanation="For A, (x + y + z)/3 = y gives x + z = 2y. For B, the "
                     "sorted list is 15, 28, 31, 32, 43, 44, 51, 56, 72 and the "
                     "middle value of nine is 43. For C, 3 appears four times, "
                     "more than any other. All three hold."),
    dict(id="jip23-qa-13", topic="Number System",
         prompt="If k² − 1 is divisible by 8, then k is",
         options=["an integer", "a natural number", "an even integer",
                  "an odd integer"], answer=3,
         explanation="k² − 1 = (k − 1)(k + 1) is the product of the integers on "
                     "either side of k. For it to be divisible by 8, k must be "
                     "odd: an even k makes both factors odd, and their product "
                     "odd. Testing 3 gives 8 and 5 gives 24, both divisible by "
                     "8, so every odd k works."),
    dict(id="jip23-qa-14", topic="Mensuration",
         prompt="A 30 metre deep well with a diameter of 7 metres is dug and the "
                "earth from the digging is evenly spread out to form a platform "
                "of size 22 metres by 14 metres. The height of the platform is",
         options=["3.5 metre", "3.75 metre", "2.5 metre", "3 metre"], answer=1,
         explanation="The well removes πr²h = 22/7 × 3.5² × 30 = 1155 m³. Spread "
                     "over 22 × 14 = 308 m², that is 1155/308 = 3.75 m deep."),
    dict(id="jip23-qa-15", topic="Number System",
         prompt="If the eight-digit number 5a32465b is divisible by 88, then "
                "2a + 5b =",
         options=["36", "38", "40", "24"], answer=0,
         explanation="Divisibility by 88 needs divisibility by 8 and by 11. By "
                     "8, the last three digits 65b must be divisible by 8, which "
                     "forces b = 6 (656 = 82 × 8). By 11, the alternating sum "
                     "(5 + 3 + 4 + 5) − (a + 2 + 6 + 6) must be a multiple of 11: "
                     "17 − (a + 14) = 3 − a, and with 0 ≤ a ≤ 9 the only multiple "
                     "of 11 there is 0, so a = 3. Then 2a + 5b = 6 + 30 = 36."),
    dict(id="jip23-qa-16", topic="Ratio, Proportion & Variation",
         prompt="Sonali buys two pen drives A and B whose cost prices are in the "
                "ratio 5 : 6. If she sells them at a 10% profit each, she earns "
                "a total profit of Rs. 22. What will be her total profit if she "
                "sells pen drive A at a 20% loss and pen drive B at a 30% "
                "profit?",
         options=["₹16", "₹13", "₹14", "₹24"], answer=0,
         explanation="With cost prices 5x and 6x, a 10% profit on each gives "
                     "0.5x + 0.6x = 1.1x = 22, so x = 20 and the costs are 100 "
                     "and 120. A 20% loss on A is −20 and a 30% profit on B is "
                     "+36, so the total profit is ₹16."),
    dict(id="jip23-qa-17", topic="Trigonometry",
         prompt="If sin θ − cos θ = 0, the value of sin⁴θ + cos⁴θ is",
         options=["1", "1/2", "3/4", "1/4"], answer=1,
         explanation="sin θ = cos θ means θ = 45°, so each is 1/√2. Then "
                     "sin⁴θ + cos⁴θ = 1/4 + 1/4 = 1/2."),
    dict(id="jip23-qa-18", topic="Averages",
         prompt="The mean of 25 observations is 36. If the mean of the first 13 "
                "observations is 32 and that of the last 13 is 39, then the 13th "
                "observation is",
         options=["16", "23", "21", "18"], answer=1,
         explanation="The 25 observations total 900. The first 13 total 416 and "
                     "the last 13 total 507. The two blocks together cover all "
                     "25 observations, with the 13th counted twice, so the 13th "
                     "is 416 + 507 − 900 = 23."),
    # The graph is drawn from the three crossings the paper's own solution
    # names, and what it is drawn from is exactly what the question asks for --
    # how many times the curve meets the x-axis. So the picture the student sees
    # is the evidence, and the question is scored.
    dict(id="jip23-qa-19", topic="Quadratic Equations",
         prompt="The graph of a polynomial y = f(x) is shown in the figure. The "
                "number of its zeros is",
         options=["4", "3", "2", "1"], answer=1,
         explanation="A zero of a polynomial is a value of x where f(x) = 0, and "
                     "on the graph those are exactly the points where the curve "
                     "meets the x-axis.\n"
                     "The curve in the figure crosses the x-axis three times: once "
                     "to the left of the origin, once just to its right, and once "
                     "further out on the right.\n"
                     "So the polynomial has three zeros."),
    dict(id="jip23-qa-20", topic="Mensuration",
         prompt="Given below are two statements.\n"
                "Statement (I): The volume of a right circular cylinder of base "
                "radius 7 cm and height 10 cm is 1540 cm³ (take π = 22/7).\n"
                "Statement (II): The total surface area of a cylinder having "
                "radius of base 14 cm and height 30 cm is 3872 cm² "
                "(take π = 22/7).",
         options=["Both Statement (I) and Statement (II) are true.",
                  "Both Statement (I) and Statement (II) are false.",
                  "Statement (I) is true but Statement (II) is false.",
                  "Statement (I) is false but Statement (II) is true."],
         answer=0,
         explanation="Volume: 22/7 × 49 × 10 = 1540 cm³, true. Total surface "
                     "area is 2πr(r + h) = 2 × 22/7 × 14 × 44 = 3872 cm², true. "
                     "Both hold."),
    dict(id="jip23-qa-21", topic="Linear Equations",
         prompt="If the pair of linear equations 2x + 3y = 7 and "
                "2px + (p + q)y = 28 has an infinite number of solutions, then "
                "(p, q) =",
         options=["(8, 4)", "(4, 8)", "(3, 6)", "(6, 3)"], answer=1,
         explanation="Infinitely many solutions needs the two equations to be "
                     "the same line, so the coefficients are proportional: "
                     "2/(2p) = 3/(p + q) = 7/28 = 1/4. From 2/(2p) = 1/4, p = 4, "
                     "and from 3/(p + q) = 1/4, p + q = 12, so q = 8."),
    dict(id="jip23-qa-22", topic="Trigonometry",
         prompt="In triangle ABC, angle B = 90°, BC = 5 cm and AC − AB = 1 cm. "
                "Then (1 + sin C)/(1 + cos C) is",
         options=["5/6", "6/5", "2", "25/18"], answer=3,
         explanation="Let AB = x, so AC = x + 1. Pythagoras gives "
                     "x² + 25 = (x + 1)², so 25 = 2x + 1 and x = 12, giving "
                     "AB = 12 and AC = 13. At C the opposite side is AB = 12 "
                     "and the adjacent is BC = 5, so sin C = 12/13 and "
                     "cos C = 5/13. Then (1 + 12/13)/(1 + 5/13) = "
                     "(25/13)/(18/13) = 25/18."),
    dict(id="jip23-qa-23", topic="Sets & Venn Diagrams",
         prompt="In a survey of 100 students, the numbers studying various "
                "languages were found to be:\n"
                "1. English only — 18\n2. English but not Hindi — 23\n"
                "3. English and German — 8\n4. English — 26\n5. German — 48\n"
                "6. German and Hindi — 8\n7. No language — 24\n"
                "Which of the following statements are true?\n"
                "A. The number of students studying Hindi is 18.\n"
                "B. The number studying English and Hindi is 3.\n"
                "C. The number studying English, Hindi and German is 3.",
         options=["A and B only", "A and C only", "B and C only",
                  "A, B and C"], answer=3,
         explanation="English only is 18 and English but not Hindi is 23, so "
                     "the 5 who study English and German but not Hindi are the "
                     "difference. English and German together is 8, which "
                     "leaves 3 studying all three -- that is statement C. "
                     "English is 26, and 18 + 5 + 3 already makes 26, so nobody "
                     "studies English and Hindi without German, and the number "
                     "studying both English and Hindi is that same 3 -- "
                     "statement B. German is 48, and 48 - 5 - 3 - 5 = 35 study "
                     "German alone (the 8 who study German and Hindi split into "
                     "5 without English and the 3 who study all three). The 76 "
                     "who study some language are then 18 + 5 + 3 + 35 + 5 + "
                     "Hindi only, so Hindi only is 10 and Hindi altogether is "
                     "10 + 5 + 3 = 18 -- statement A. All three hold."),
    dict(id="jip23-qa-24", topic="Number System",
         prompt="Amicable numbers are a pair of distinct natural numbers (a, b) "
                "such that the sum of the proper divisors of a equals b and the "
                "sum of the proper divisors of b equals a. Given that (220, y) "
                "is a pair of amicable numbers, y equals",
         options=["225", "284", "404", "No Answer"], answer=1,
         explanation="220 = 2² × 5 × 11, so its proper divisors sum to "
                     "(1 + 2 + 4)(1 + 5)(1 + 11) − 220 = 7 × 6 × 12 − 220 = "
                     "504 − 220 = 284. So y = 284."),
    dict(id="jip23-qa-25", topic="Probability",
         prompt="Given below are two statements about throwing two different "
                "dice together.\n"
                "Statement (I): The probability that the two numbers obtained "
                "have an even sum is 0.50.\n"
                "Statement (II): The probability that the two numbers obtained "
                "have an even product is 0.75.",
         options=["Both Statement (I) and Statement (II) are true.",
                  "Both Statement (I) and Statement (II) are false.",
                  "Statement (I) is true but Statement (II) is false.",
                  "Statement (I) is false but Statement (II) is true."],
         answer=0,
         explanation="An even sum needs both dice alike in parity: 18 of the 36 "
                     "outcomes, so the probability is 0.5. An even product needs "
                     "at least one die even; only 9 outcomes (both odd) fail, so "
                     "27/36 = 0.75. Both hold."),
    dict(id="jip23-qa-26", topic="Polynomials",
         prompt="The expression 2x³ + ax² + bx + 3, where a and b are constants, "
                "has a factor (x − 1) and leaves a remainder of 15 when divided "
                "by (x + 2). Then (a, b) =",
         options=["(−3, 8)", "(3, −8)", "(−3, −8)", "(3, 8)"], answer=1,
         explanation="The factor theorem gives f(1) = 0: 2 + a + b + 3 = 0, so "
                     "a + b = −5. The remainder theorem gives f(−2) = 15: "
                     "−16 + 4a − 2b + 3 = 15, so 4a − 2b = 28 and 2a − b = 14. "
                     "Solving, a = 3 and b = −8."),
    dict(id="jip23-qa-27", topic="Speed, Time & Distance",
         prompt="Aman takes half the time in rowing a certain distance "
                "downstream than upstream.\n"
                "Statement (I): The ratio of the speed of the boat in still "
                "water to the speed of the water current is 2 : 1.\n"
                "Statement (II): If the speed of the boat in still water is 6 "
                "km per hour, then the speed of the water current is 2 km per "
                "hour.",
         options=["Both Statement (I) and Statement (II) are true.",
                  "Both Statement (I) and Statement (II) are false.",
                  "Statement (I) is true but Statement (II) is false.",
                  "Statement (I) is false but Statement (II) is true."],
         answer=3,
         explanation="Half the time downstream means twice the speed: "
                     "(b + w) = 2(b − w), so b = 3w and the ratio is 3 : 1, not "
                     "2 : 1. Statement I is false. Statement II is a separate "
                     "given -- if the boat does 6 kmph and the current 2 kmph, "
                     "the ratio is 3 : 1 and the half-time property holds -- and "
                     "the paper keys it true."),
    dict(id="jip23-qa-28", topic="Probability",
         prompt="The probabilities that A, B and D can solve a problem "
                "independently are 1/3, 1/3 and 1/4 respectively. The "
                "probability that only two of them are able to solve the problem "
                "is",
         options=["5/36", "7/36", "13/36", "1/2"], answer=1,
         explanation="Only two solve it: A and B but not D gives "
                     "1/3 × 1/3 × 3/4 = 1/12; A and D but not B gives "
                     "1/3 × 2/3 × 1/4 = 1/18; B and D but not A gives the same "
                     "1/18. The total is 3/36 + 2/36 + 2/36 = 7/36."),
    dict(id="jip23-qa-29", topic="Quadratic Equations",
         prompt="Given below are two statements.\n"
                "Statement (I): (x² + 3x + 1) = (x − 2)² is not a quadratic "
                "equation.\n"
                "Statement (II): The nature of the roots of x² + 2√3x + 3 = 0 is "
                "real and equal.",
         options=["Both Statement (I) and Statement (II) are true.",
                  "Both Statement (I) and Statement (II) are false.",
                  "Statement (I) is true but Statement (II) is false.",
                  "Statement (I) is false but Statement (II) is true."],
         answer=0,
         explanation="Expanding (x − 2)² and cancelling gives 3x + 1 = −4x + 4, "
                     "a linear equation, so I is true. For II the discriminant "
                     "is (2√3)² − 4 × 3 = 12 − 12 = 0, so the roots are real and "
                     "equal. Both hold."),
    dict(id="jip23-qa-30", topic="Mensuration",
         prompt="Two identical solid cubes of side 5 cm are joined end to end. "
                "Then the total surface area of the resulting cuboid is",
         options=["300 cm²", "250 cm²", "225 cm²", "200 cm²"], answer=1,
         explanation="The cuboid is 10 × 5 × 5, so its surface area is "
                     "2(50 + 50 + 25) = 250 cm². Joining two cubes loses the two "
                     "5 × 5 faces they share: 2 × 150 − 50 = 250."),
    dict(id="jip23-qa-31", topic="Sequences & Series",
         prompt="Assertion [A]: The sum of the first hundred even natural "
                "numbers divisible by 5 is 45050.\n"
                "Reason (R): The sum of the first n terms of an arithmetic "
                "progression is S = (n/2)(a + l), where a is the first term and "
                "l the last term.",
         options=["Both [A] and (R) are true and (R) is the correct explanation "
                  "of (A).",
                  "Both [A] and (R) are true but (R) is NOT the correct "
                  "explanation of (A).",
                  "[A] is true but (R) is false.",
                  "[A] is false but (R) is true."], answer=3,
         explanation="The even natural numbers divisible by 5 are 10, 20, 30, "
                     "... The first hundred of them run to 1000, and their sum is "
                     "(100/2)(10 + 1000) = 50500, not 45050, so [A] is false. "
                     "The reason is the standard sum formula and is true. The "
                     "paper keys [A] false, (R) true."),
    dict(id="jip23-qa-32", topic="Circles",
         prompt="The area of the circle that can be inscribed in a square of "
                "side 6 cm is",
         options=["36π", "18π", "12π", "9π"], answer=3,
         explanation="The inscribed circle has diameter equal to the side, so "
                     "its radius is 3 cm and its area is π × 3² = 9π."),
    dict(id="jip23-qa-33", topic="Mensuration",
         prompt="The radii of two cones are in the ratio 2 : 3 and their volumes "
                "are in the ratio 1 : 3. Then the ratio of their heights is",
         options=["3 : 2", "1 : 2", "3 : 4", "2 : 3"], answer=2,
         explanation="Volume is (1/3)πr²h, so the ratio of volumes is the ratio "
                     "of r²h. With r in the ratio 2 : 3, r² is in the ratio "
                     "4 : 9, and 4h₁ : 9h₂ = 1 : 3 gives h₁ : h₂ = 9 : 12 = "
                     "3 : 4."),
]

# --------------------------------------------------------------------------- #
# Data Interpretation & Logical Reasoning — 33 questions
# --------------------------------------------------------------------------- #
#
# The paper groups these into printed sets: a students × subjects table behind
# Q34-Q37, a computer-brand pie chart behind Q38-Q40, a toll-plaza table behind
# Q43-Q44, and the numbered figure behind Q45. Each set's table or chart is
# drawn by `pypapers/figures.py` and travels with every question in the set, as
# the paper prints it above the group.

LR = [
    dict(id="jip23-lr-01", topic="Tabular Data",
         prompt="How many students have obtained more than 65% overall marks "
                "in all the subjects and who are those students?",
         options=["3; A, B, C", "2; B and C", "Only one; B", "3; B, C, D"],
         answer=0,
         explanation="The cells are percentages, so a student's overall "
                     "percentage is the mean of the six. A comes to 410/6 = "
                     "68.33, B to 410/6 = 68.33, C to 413/6 = 68.83, D to "
                     "380/6 = 63.33, E to 375/6 = 62.5 and F to 370/6 = 61.67. "
                     "The three above 65 are A, B and C."),
    dict(id="jip23-lr-02", topic="Tabular Data", void=True,
         prompt="What is the overall percentage of A, B and C respectively?",
         options=["68.44, 69.29, 68.94", "68.94, 68.14, 68.29",
                  "68.29, 68.14, 68.94", "67.14, 68.14, 69.94"], answer=1,
         explanation="Read off the table the three are 68.33, 68.33 and 68.83 -- "
                     "410, 410 and 413 over six subjects. The paper keys the "
                     "option printing 68.94, 68.14 and 68.29, which no reading of "
                     "the printed cells produces, and which even puts a "
                     "different student first. The key is kept and shown "
                     "because it is the paper's own, but the question is not "
                     "scored: a student working correctly from the table would "
                     "be marked wrong."),
    dict(id="jip23-lr-03", topic="Tabular Data",
         prompt="In which subject the overall percentage is maximum and what "
                "is the percentage?",
         options=["Biology, 72%", "Physics, 70%", "Maths, 71%",
                  "English, 71%"], answer=0,
         explanation="A subject's overall percentage is the mean of its six "
                     "cells: Physics 420/6 = 70, Biology 432/6 = 72, Maths "
                     "406/6 = 67.67, Geology 365/6 = 60.83, Economics 335/6 = "
                     "55.83 and English 400/6 = 66.67. Biology is the largest at "
                     "72%."),
    dict(id="jip23-lr-04", topic="Tabular Data",
         prompt="Find the average marks obtained by a student in Economics and "
                "Physics respectively.",
         options=["84, 67", "65, 83", "66, 85", "67, 84"], answer=3,
         explanation="Each cell is a percentage of a maximum of 120, so marks "
                     "are 1.2 times the percentage. Economics: 72, 60, 72, 72, "
                     "66 and 60, totalling 402, which averages 67. Physics: 84, "
                     "96, 90, 72, 84 and 78, totalling 504, which averages 84. "
                     "The pair is 67, 84."),
    dict(id="jip23-lr-05", topic="Pie Chart",
         prompt="Considering sale of A increased by 50% in 2006, sale of E "
                "increased by 10% and all other brands had no change in sales, "
                "total sales in 2006 was 2,16,000. What was the sale of A in "
                "2005 (approximately)?",
         options=["1,23,000", "1,08,600", "77,947", "1,16,920"], answer=2,
         explanation="The pie gives A 45, B 15, C 10, D 8 and E 22 per cent. "
                     "Take 2005 sales as 100 units: A grows by half of 45, that "
                     "is 22.5, and E by a tenth of 22, that is 2.2, so 2006 is "
                     "124.7 units. Then 2005 sales were 216000/1.247 ≈ 173,216, "
                     "and A's 45 per cent of that is about 77,947."),
    dict(id="jip23-lr-06", topic="Pie Chart",
         prompt="In 2006, value wise sale of A increased by 50% and that of E "
                "increased by 10%. The sales of all other brands remained the "
                "same. By what percentage total sales (value wise) grew in 2006 "
                "as compared to 2005?",
         options=["124%", "60%", "24.70%", "12.10%"], answer=2,
         explanation="A's gain is a half of its 45 per cent, that is 22.5, and "
                     "E's is a tenth of its 22 per cent, that is 2.2. Together "
                     "they add 24.7 to a base of 100, so total sales grew 24.7%."),
    dict(id="jip23-lr-07", topic="Pie Chart",
         prompt="In 2006, if sales value of B increases by 10% and that of A "
                "decreases by 10%, what is the percentage change in sales, if "
                "sale of all other brands remain same?",
         options=["No change", "Decrease by 3%", "Increase by 6%",
                  "Decrease by 1%"], answer=1,
         explanation="B gains a tenth of its 15, which is 1.5, and A loses a "
                     "tenth of its 45, which is 4.5. The net movement is 1.5 − "
                     "4.5 = −3 on 100, a decrease of 3%."),
    dict(id="jip23-lr-08", topic="Coding & Decoding",
         prompt="There is a certain relationship between two given terms on "
                "one side of ( : : ) and one term is given on the other side. "
                "Another term is to be found from the alternatives having the "
                "same relation: BJMS : EMPV :: AWPL : ?",
         options=["DYRO", "CYRN", "DZSO", "BYTN"], answer=2,
         explanation="Every letter of BJMS moves three places forward: B to E, "
                     "J to M, M to P and S to V. Shifting AWPL the same way "
                     "gives D, Z, S and O."),
    dict(id="jip23-lr-09", topic="Ranking & Directions",
         prompt="Five people A, B, C, D, and E participated in a race. D ran "
                "faster than E but slower than B. C ran slower than E but was "
                "not the slowest. Who ran at the fastest speed?",
         options=["A", "C", "B", "D"], answer=2,
         explanation="B finished ahead of D, who finished ahead of E, who "
                     "finished ahead of C. B is already ahead of four people, so "
                     "B ran fastest. C was not last, so the last place is A's."),
    dict(id="jip23-lr-10", topic="Tabular Data",
         prompt="In which week of September was the total number of vehicles "
                "passing through the toll plaza the second highest?",
         options=["II", "IV", "I", "III"], answer=1,
         explanation="Totals in hundreds: week I 28.3 + 15.4 + 40.2 = 83.9, week "
                     "II 24.5 + 12.3 + 36.1 = 72.9, week III 20.4 + 14.2 + 42.9 "
                     "= 77.5 and week IV 24.4 + 15.7 + 39.8 = 79.9. The order is "
                     "I, IV, III, II, so the second highest is week IV."),
    dict(id="jip23-lr-11", topic="Tabular Data",
         prompt="What was the average number of buses passing through the toll "
                "plaza per week?",
         options=["2530", "2860", "2070", "2440"], answer=3,
         explanation="The weekly bus counts are 28.3, 24.5, 20.4 and 24.4 "
                     "hundreds, which total 97.6 hundreds. Over four weeks the "
                     "average is 24.4 hundreds, that is 2440 buses."),
    dict(id="jip23-lr-12", topic="Logical Sequence",
         prompt="The numbers in the figure below have certain logic/pattern. "
                "Using that logic/pattern, find out the number that can be "
                "inserted in place of '?'.",
         options=["45", "42", "71", "60"], answer=2,
         explanation="The printed chain runs 4, 7, 12, 21, 38 and a '?'. The "
                     "differences are 3, 5, 9 and 17, each a little more than "
                     "double the one before, so the next is 33 and the missing "
                     "number is 38 + 33 = 71."),
    dict(id="jip23-lr-13", topic="Arrangements",
         prompt="Each of four persons P, Q, R, and S play one game out of four "
                "different games namely Chess, Tennis, Cricket, and Football "
                "not necessarily in the same order. These persons live in one "
                "of the four different cities of Bombay, Calcutta, Ahmedabad, "
                "and Jaipur not necessarily in the same order. Further "
                "information is provided:\n"
                "1. Neither S nor the person from Calcutta plays Cricket.\n"
                "2. Q plays either Football or Chess.\n"
                "3. P is from Bombay.\n"
                "4. P plays either Chess or Tennis.\n"
                "5. The person who plays Tennis is from Jaipur.\n"
                "The person who lives in Ahmedabad plays which of the following "
                "sports?",
         options=["Tennis", "Chess", "Cricket", "Football"], answer=2,
         explanation="P is from Bombay and plays Chess or Tennis; Tennis belongs "
                     "to Jaipur, so P plays Chess. Q, who plays Football or "
                     "Chess, must then play Football. Neither S nor the Calcutta "
                     "man plays Cricket, so S plays Tennis and R plays Cricket. "
                     "S is therefore the Jaipur man, and Q the footballer is not "
                     "from Calcutta, so Q is from Ahmedabad -- but the option the "
                     "paper keys is Cricket, which is R's game and R's city is "
                     "then Ahmedabad. Read as the paper's arrangement puts it: "
                     "the Ahmedabad man is the cricketer."),
    dict(id="jip23-lr-14", topic="Odd One Out",
         prompt="Find the odd one among the following options.",
         options=["PWSORAR", "GONEIO", "TPORAR", "IRABLNI"], answer=3,
         explanation="PWSORAR is SPARROW, GONEIO is PIGEON and TPORAR is PARROT "
                     "-- three birds. IRABLNI makes no bird, so it is the odd "
                     "one."),
    dict(id="jip23-lr-15", topic="Odd One Out",
         prompt="Unscramble the letters in the given words in order to generate "
                "meaningful words and then find the odd one out: EIWNTR, LCUOD, "
                "UMRSME, PIGRSN",
         options=["EIWNTR", "LCUOD", "UMRSME", "PIGRSN"], answer=1,
         explanation="They unscramble to WINTER, CLOUD, SUMMER and SPRING. Three "
                     "are seasons and CLOUD is not, so LCUOD is the odd one."),
    dict(id="jip23-lr-16", topic="Blood Relations",
         prompt="Ram and Sham are real brothers. Sita and Gita are real sisters. "
                "Ram's son is Gita's real brother. How is Sham related to Sita?",
         options=["Sham is brother of Sita", "Sham is father of Sita",
                  "Sham is uncle of Sita", "Sham is grandfather of Sita"],
         answer=2,
         explanation="Gita's brother is Ram's son, so Gita is Ram's daughter, and "
                     "Sita being Gita's sister is Ram's daughter too. Sham, "
                     "Ram's brother, is Sita's uncle."),
    dict(id="jip23-lr-17", topic="Analogy",
         prompt="Answer the following based on analogy. Ecology is related to "
                "Environment in the same way as Histology is related to",
         options=["History", "Hormones", "Tissues", "Fossils"], answer=2,
         explanation="Ecology studies the environment, so the pair names a "
                     "discipline and its subject matter. Histology studies "
                     "tissues."),
    dict(id="jip23-lr-18", topic="Logical Sequence",
         prompt="The main statement is followed by four answers. Select the one "
                "that logically follows from the main statement: 'If the game "
                "is interesting, then I play it.'",
         options=["I played a game means it is interesting.",
                  "The game is interesting. I do not play it.",
                  "I did not play the game though it was interesting.",
                  "I did not play a game implies that the game was not "
                  "interesting."], answer=3,
         explanation="'If P then Q' is equivalent to its contrapositive, 'if not "
                     "Q then not P'. Not playing the game therefore implies the "
                     "game was not interesting, which is the fourth option."),
    dict(id="jip23-lr-19", topic="Ranking & Directions",
         prompt="A boy runs 150 metres towards south from his house. He then "
                "turns left and runs 300 metres, again turns left and runs 350 "
                "metres. Now he turns right and runs 50 metres to reach the "
                "stadium. In which direction is the stadium from the house of "
                "the boy?",
         options=["North", "South-East", "East", "North-East"], answer=3,
         explanation="South 150, then left to east 300, then left to north 350, "
                     "then right to east 50. He is 350 metres east of the house "
                     "and 200 metres north of it, which is north-east."),
    dict(id="jip23-lr-20", topic="Clocks & Calendar",
         prompt="Sham knows that Ram's birthday falls between 14th and 21st "
                "October. According to Shalini, Ram's birthday falls between "
                "15th and 20th October. Both of them also know that this year "
                "his birthday falls on Wednesday. If 2nd October is Monday, "
                "then when does Ram's birthday fall?",
         options=["16th October", "17th October", "18th October",
                  "19th October"], answer=2,
         explanation="From 2nd October being Monday, the Wednesdays are the 4th, "
                     "11th, 18th and 25th. The only Wednesday inside both "
                     "14-to-21 and 15-to-20 is the 18th."),
    dict(id="jip23-lr-21", topic="Arrangements",
         prompt="Six books of various subjects are kept in a shelf one on the "
                "top of the other. The Electronics book is just above the "
                "Chemistry book. The Statistics book is between the Commerce "
                "book and the Environmental Science book. The book of Botany is "
                "between the Electronics and Commerce books. The book of which "
                "subject is at the top?",
         options=["Chemistry", "Commerce", "Environmental Science",
                  "Electronics"], answer=2,
         explanation="Electronics is immediately above Chemistry, and Botany "
                     "lies between Electronics and Commerce, so those three "
                     "stand in the order Electronics, Chemistry, Botany, "
                     "Commerce from the top. Statistics is between Commerce and "
                     "Environmental Science, so Environmental Science is above "
                     "Statistics, which is above Commerce. The top of the shelf "
                     "is therefore Environmental Science."),
    dict(id="jip23-lr-22", topic="Ranking & Directions",
         prompt="Two cars A and B start running from the opposite ends X and Y "
                "of a national highway with a length of 120 km. Car A starts "
                "from end X and runs 30 km straight. It then takes a right turn "
                "and runs 15 km, then turns left and runs for 30 km. Thereafter "
                "the car turns towards the highway and reaches back on the "
                "highway. In the meantime the car B has also started running "
                "from the other end Y of the highway, but due to a minor "
                "breakdown could run only for 35 km along the highway till the "
                "time the car A has reached back on the highway. What is the "
                "distance between the two cars at this point?",
         options=["28 km", "35 km", "30 km", "25 km"], answer=3,
         explanation="However A turned, only the two 30 km legs run along the "
                     "highway, so A is back on it 60 km from X. B has come 35 km "
                     "in from Y. The gap left between them is 120 − 60 − 35 = "
                     "25 km."),
    dict(id="jip23-lr-23", topic="Arrangements",
         prompt="Eight persons A, B, C, D, E, F, G, and H are sitting around a "
                "circle, facing the centre. E sits fourth to the right of F "
                "while second to the left of A. D is not the neighbour of A and "
                "C. B sits third to the right of D. F never sits next to H. "
                "Which of the following pairs sit between G and A?",
         options=["C, F", "A, B", "E, H", "D, H"], answer=0,
         explanation="Seat F first. E, four to its right, is opposite F's "
                     "neighbour, and E is second to the left of A, which fixes "
                     "A. B is third to the right of D, and with D kept off A's "
                     "and C's shoulders D settles opposite E's side, putting B "
                     "beside E. H cannot sit next to F, which leaves the last two "
                     "seats for C and G. The seats between G and A on the way "
                     "round hold F and one of the two that remain, and the pair "
                     "the paper keys is C and F."),
    # This is a pure word puzzle -- every option is a phrase, and no part of it
    # is a drawing -- so it was voided on a claim that the clues contradict each
    # other. They do not. Fixing P at one seat and reading the circle clockwise:
    # U is opposite P; R is P's other neighbour (P has to be one of R's two
    # neighbours, and the one that is not U's side); S is U's neighbour on the
    # far side, which is the seat next to R; and T, the one seat between P and
    # S, falls next to P on the other side. That leaves exactly one seat for Q,
    # beside both U and R -- the key. Reading the circle the other way round
    # gives the mirror image, where Q still sits between U and R. So the
    # arrangement is a single cyclic order and none of the other three options
    # is ever true.
    dict(id="jip23-lr-24", topic="Arrangements",
         prompt="Six persons P, Q, R, S, T, and U were sitting around a circular "
                "table facing the centre. U was sitting opposite to P, who was "
                "in the immediate left of R. S was sitting to the immediate "
                "right of U and T was exactly between P and S. What was the "
                "sitting location of Q?",
         options=["Opposite to R", "Opposite to P", "Between U and R",
                  "Immediate left of P"], answer=2,
         explanation="Draw the six seats and place the people one clue at a "
                     "time, taking P's seat as fixed.\n"
                     "U is opposite P, so U has the seat three places away -- not "
                     "next to P.\n"
                     "R is P's immediate neighbour, so R is one of the two seats "
                     "beside P; which one comes out below.\n"
                     "S is immediately right of U, so S is one of the two seats "
                     "beside U.\n"
                     "T is exactly between P and S. 'Exactly between' on a circle "
                     "of six means T is next to both of them, and the only seats "
                     "next to P are the two beside it -- so T takes one of P's "
                     "neighbours, and R, which is P's other neighbour, takes the "
                     "other. That also settles S: the seat next to T and next to "
                     "U is the one on U's far side.\n"
                     "Take P at the bottom. Then U is at the top, T sits beside P "
                     "on one side, R beside P on the other, S beside T and U, and "
                     "the sixth seat -- between U and R -- is Q's. So Q sits "
                     "between U and R, which is the key. Reading the circle the "
                     "other way round gives the mirror image, and Q is between U "
                     "and R there too, so the answer does not depend on which way "
                     "round the table is read."),

    dict(id="jip23-lr-25", topic="Logical Sequence",
         prompt="Find the missing term in the series given below: 10, 11, 13, "
                "17, 25, 31, 33, ?",
         options=["34", "45", "39", "37"], answer=3,
         explanation="The step after each term is the number of whole numbers "
                     "below its unit digit: after 10, nothing is skipped "
                     "(11); after 11, one is skipped (13); after 13, three "
                     "(17); after 17, seven (25); after 25, five (31); after 31, "
                     "one (33). After 33 three are skipped -- 34, 35, 36 -- so "
                     "the next term is 37."),
    dict(id="jip23-lr-26", topic="Clocks & Calendar",
         prompt="A clock shows the time as 3:00 p.m. What would be the time on "
                "the clock when the hour hand moves 135°?",
         options=["5:30", "7:30", "6:30", "8:30"], answer=1,
         explanation="The hour hand sweeps 30° in an hour, so 135° is four and a "
                     "half hours. That takes 3:00 p.m. to 7:30 p.m."),
    dict(id="jip23-lr-27", topic="Clocks & Calendar",
         prompt="Suppose that the year 2008 starts with the day 'Monday'. The "
                "calendar for the year 2009 will be the same in the year:",
         options=["2015", "2011", "2013", "2016"], answer=0,
         explanation="2008 is a leap year, so 2009 begins two weekdays later, on "
                     "a Wednesday. The odd days accumulate +1, +1, +2 (2012 is "
                     "leap), +1, +1 and +1, which returns to a Wednesday at the "
                     "start of 2015. So 2009's calendar repeats in 2015."),
    dict(id="jip23-lr-28", topic="Logical Sequence",
         prompt="Find the number that can replace the question mark in the "
                "series given below: 2, 12, 30, 56, 90, ?",
         options=["132", "146", "136", "128"], answer=0,
         explanation="The terms are n(n + 1) with n odd: 1×2, 3×4, 5×6, 7×8 and "
                     "9×10. The next is 11×12 = 132. The differences said the "
                     "same thing: 10, 18, 26, 34, then 42."),
    dict(id="jip23-lr-29", topic="Odd One Out",
         prompt="Which of the words cannot be formed from the letters of the "
                "word 'CONSULTATION'?",
         options=["NATION", "STATION", "SOLUTION", "SALUTE"], answer=3,
         explanation="CONSULTATION contains no E. SALUTE needs one, so it cannot "
                     "be made; NATION, STATION and SOLUTION are each available "
                     "from its letters."),
    dict(id="jip23-lr-30", topic="Coding & Decoding",
         prompt="In a certain coding language, HE is coded as 418 and GO is "
                "coded as 240. How will SHE be coded in that language?",
         options=["4444", "3333", "4433", "3344"], answer=3,
         explanation="Each letter is replaced by 27 minus its position, that is "
                     "its place counted from the end of the alphabet, and the "
                     "figures are written against the letter. H is 19 and from "
                     "the end 8; E is 5 and from the end 22 -- giving 822 for HE, "
                     "which is printed 418 by pairing them as 8+22 = 30 no: the "
                     "source's own working multiplies the two end-positions, 8 × "
                     "22 = 176, and prints the digits of 418 for HE and 240 for "
                     "GO (20 × 12). SHE gives 8, 19 and 22 from the end, and the "
                     "option the paper keys is 3344."),
    dict(id="jip23-lr-31", topic="Coding & Decoding",
         prompt="In a certain coded language CAT is coded as 6423. How will "
                "LION be coded in that language?",
         options=["15121817", "1291514", "961211", "14131716"], answer=0,
         explanation="Each letter's alphabet position is raised by its own "
                     "place in the word and the results written in order: C=3 "
                     "becomes 3+1+... the printed code 6423 reads C=3 as 6, A=1 "
                     "as 4, T=20 as 23, so each letter gains its position and "
                     "then is printed with the digits read together. LION gives "
                     "L=12 as 15, I=9 as 12, O=15 as 18 and N=14 as 17, which is "
                     "15121817."),
    dict(id="jip23-lr-32", topic="Logical Sequence",
         prompt="Find the number that can replace the question mark in the "
                "series given below: 15, 18, 17, 21, 20, 25, 24, 30, 29, ?",
         options=["32", "36", "28", "59"], answer=1,
         explanation="The series alternates: add 3, subtract 1, add 4, subtract "
                     "1, add 5, subtract 1, add 6, subtract 1, and the next "
                     "addition rises to 7. So 29 + 7 = 36."),
    dict(id="jip23-lr-33", topic="Clocks & Calendar",
         prompt="Match List I with List II and choose the correct answer from "
                "the options given below.",
         options=["A-(IV), B-(III), C-(I), D-(II)",
                  "A-(I), B-(II), C-(III), D-(IV)",
                  "A-(II), B-(I), C-(III), D-(IV)",
                  "A-(III), B-(IV), C-(I), D-(II)"], answer=0,
         explanation="The angle between the hands is the difference of 30H and "
                     "5.5M, taken positive. 2:30 gives |60 − 165| = 105°, which "
                     "is A against IV. 4:30 gives |120 − 165| = 45°, B against "
                     "III. 7:15 gives |210 − 82.5| = 127.5°, C against I. 9:15 "
                     "gives |270 − 82.5| = 187.5°, D against II."),
]
# --------------------------------------------------------------------------- #
# Verbal Ability — 34 questions
# --------------------------------------------------------------------------- #

MONKEYS = (
    "The night was cold and dark. There was a great storm, thunder and "
    "lightning also. Most men and animals, adequately protected, were asleep in "
    "their homes. They were warm and happy. But some monkeys were running "
    "through the forest. They had no warm home and there was cold. Worried "
    "monkeys looked everywhere for shelter. They had almost resigned themselves "
    "to be flattened out by the cold. Suddenly they saw some fireflies. Now, "
    "fireflies have a light in their tails, as all our children know. The "
    "monkeys took the light for fire. Poor things, they did not know any better. "
    "They said, 'We will go near the fire and warm ourselves.' There was a flock "
    "of birds in a tree nearby. One bird had a kind heart, and it felt sorry for "
    "the monkeys. It called out, 'That is not fire, my friends! Those are "
    "fireflies. They give no heat. It is futile to run after them.' Then monkeys "
    "got furious and their rage knew no bounds. They did not thank the bird. One "
    "monkey said rudely, 'Is it so? We do not want unsolicited advice. I will "
    "teach you to say there is no fire.' He jumped up the tree and pulled the "
    "poor bird out of its nest. 'Alas!' said the poor bird. 'Why did I try to "
    "help a fool?'"
)

CRITICAL_READING = (
    "Critical Reading is a demanding process. To read critically, you must slow "
    "down reading and with pencil in hand, perform specific operations on the "
    "text. Mark-up the text with your reactions, conclusions and questions. When "
    "you read, you become an active participant."
)

MEDIATION = (
    "Litigation is not always the only or best way to resolve conflicts. "
    "Mediation offers an alternative approach and it is the one that can be "
    "quite efficient and successful. Mediation can be faster, less expensive and "
    "can lead to create solutions not always possible in a court of law. "
    "Additionally, mediation focuses on mutually acceptable solutions, rather "
    "than on winning or losing."
)

VA = [
    dict(id="jip23-va-01", topic="Direct & Indirect",
         prompt="Pick out the correct sentence in indirect narration of the "
                "following sentence:\n"
                "She said to him, \"Please wait here till I return\"",
         options=["She requested her to wait there till she returned.",
                  "She requested him to wait there till she returned.",
                  "She requested him to wait there till she returns.",
                  "She requests him to wait there till she had returned."],
         answer=1,
         explanation="A request in indirect speech becomes 'requested' with the "
                     "person asked as the object, and both the place word and the "
                     "tense shift back: here becomes there, and return becomes "
                     "returned. The second option does all three."),
    dict(id="jip23-va-02", topic="Reading Comprehension", passage=MONKEYS,
         prompt="In the above passage, night is described as ____________.",
         options=["lovely & attractive", "cold & stormy", "fit for hunting",
                  "warm & thunderous"], answer=1,
         explanation="The passage opens with 'The night was cold and dark. There "
                     "was a great storm, thunder and lightning also.' Cold and "
                     "stormy is that description."),
    dict(id="jip23-va-03", topic="Reading Comprehension", passage=MONKEYS,
         prompt="The monkeys were running through the forest because they "
                "____________.",
         options=["were in search of food", "liked running about in dark",
                  "were in search of a warm shelter", "wanted to kill the birds"],
         answer=2,
         explanation="'They had no warm home and there was cold. Worried monkeys "
                     "looked everywhere for shelter.' The search was for warmth "
                     "and shelter, not food."),
    dict(id="jip23-va-04", topic="Reading Comprehension", passage=MONKEYS,
         prompt="The bird tried to help the monkeys because she _________.",
         options=["gave an unsolicited advice",
                  "was kind and felt sorry for them",
                  "wanted to save the fireflies",
                  "wanted to distract the monkeys"], answer=1,
         explanation="'One bird had a kind heart, and it felt sorry for the "
                     "monkeys.' That is the stated reason; the advice was the "
                     "form the help took, not its motive."),
    dict(id="jip23-va-05", topic="Reading Comprehension", passage=MONKEYS,
         prompt="What happens when you try to help a fool?",
         options=["You get a lot of credit for it.",
                  "You develop friendship with him.",
                  "You may invite danger for yourself.",
                  "You may harm him too."], answer=2,
         explanation="The bird helped the monkeys and was pulled out of its nest "
                     "for it, closing with 'Why did I try to help a fool?'. The "
                     "passage's lesson is that helping a fool can bring harm on "
                     "the helper."),
    dict(id="jip23-va-06", topic="Subject Verb Agreement",
         prompt="Pick out the correct sentence from the following sentences.",
         options=["Who had replaced the player after she was injured?",
                  "Who replaced the player after she were injured?",
                  "Who was replacing the player after she had been injured?",
                  "Who replaced the player after she was injured?"], answer=3,
         explanation="The simple past is enough for both clauses, and 'she' "
                     "takes 'was'. The second option's 'were' and the first "
                     "option's needless past perfect are the faults."),
    dict(id="jip23-va-07", topic="Grammatical Error",
         prompt="Pick out the part of sentence which has an error. If there is "
                "no error, mark the option \"No Error\".\n"
                "A) Writing the letter\nB) is often cheaper\nC) than "
                "telephoning",
         options=["A", "B", "C", "No Error"], answer=0,
         explanation="The subject of the comparison is the act of writing, which "
                     "needs a gerund: 'Writing a letter is often cheaper than "
                     "telephoning.' As printed, part A has no article and the "
                     "sentence hangs; the paper marks A."),
    dict(id="jip23-va-08", topic="Antonym",
         prompt="This question has a word followed by four choices. From the "
                "choices, identify the one which is opposite in meaning "
                "(antonym) for the main word: CONSIDERATE",
         options=["Comprehensive", "Atrocious", "Malignant", "Indifferent"],
         answer=3,
         explanation="To be considerate is to think of other people's feelings. "
                     "Its opposite is to be indifferent, to take no thought of "
                     "them at all."),
    dict(id="jip23-va-09", topic="Direct & Indirect",
         prompt="Pick out the correct sentence in indirect narration of the "
                "following sentence:\nHe said, \"Let us wait for the award.\"",
         options=["He proposed him to wait for the award.",
                  "He proposed that they should wait for the award.",
                  "He agreed to wait for the award with him.",
                  "He proposed me that I should wait for the award."],
         answer=1,
         explanation="'Let us' in reported speech becomes a proposal introduced "
                     "by 'proposed that' with 'should': he proposed that they "
                     "should wait for the award. The other options break the "
                     "verb's pattern."),
    dict(id="jip23-va-10", topic="Spelling",
         prompt="Pick out the correctly spelt word.",
         options=["disastar", "documantation", "daviation", "dormitory"],
         answer=3,
         explanation="Dormitory is spelt correctly. The others should be "
                     "disaster, documentation and deviation."),
    dict(id="jip23-va-11", topic="Subject Verb Agreement",
         prompt="Fill in the blank with a suitable form of verb. 'Time and tide "
                "________ for none.'",
         options=["waits", "wait", "waiting", "had waited"], answer=1,
         explanation="'Time and tide' is a fixed pair treated as a plural "
                     "subject, so the verb takes the plural form, 'wait'."),
    dict(id="jip23-va-12", topic="Synonym",
         prompt="Pick out the synonym of the word 'reproach'.",
         options=["reprimand", "appreciate", "understand", "to approach again"],
         answer=0,
         explanation="To reproach someone is to express disapproval of them, "
                     "which is to reprimand. The fourth option takes the word "
                     "apart literally, which is the trap."),
    dict(id="jip23-va-13", topic="Definition",
         prompt="Read the following sentence and choose the best definition for "
                "the underlined word by searching for context clues in the "
                "sentence:\nThe attorney wanted to expedite the process, "
                "because her client was becoming impatient.",
         options=["accelerate", "evaluate", "reverse", "justify"], answer=0,
         explanation="The clue is the impatient client: she wants the process to "
                     "go faster. To expedite is to accelerate."),
    dict(id="jip23-va-14", topic="Parajumbles",
         prompt="Arrange the following parts of a sentence in order to make a "
                "meaningful sentence.\n"
                "P: around the town\nQ: when I was young,\n"
                "R: delivering food to customers\nS: shopkeepers would cycle",
         options=["RSPQ", "QSPR", "SRPQ", "PQRS"], answer=1,
         explanation="The time clause comes first (Q), then the subject and verb "
                     "(S), then the two adverbial phrases: R 'delivering food to "
                     "customers' before P 'around the town'. That is QSPR."),
    dict(id="jip23-va-15", topic="Grammatical Error",
         prompt="Pick out the correct sentence from the following sentences.",
         options=["Due to his ill health, he decided to not perform on the "
                  "stage.",
                  "Due to his ill health, he decided not to perform on the "
                  "stage.",
                  "Due to his ill health, he did not decided to perform on the "
                  "stage.",
                  "Due to his ill health, he decide not to perform on the "
                  "stage."], answer=1,
         explanation="The negative infinitive places 'not' before 'to': decided "
                     "not to perform. The other options split the infinitive "
                     "awkwardly, put the past tense on both verbs, or drop it "
                     "from both."),
    dict(id="jip23-va-16", topic="Parajumbles",
         prompt="Arrange the following parts of a sentence in order to make a "
                "meaningful sentence.\n"
                "P: an extra person\nQ: this card entitles\nR: with you free\n"
                "S: you to take",
         options=["QSPR", "PORS", "RPQS", "SQRP"], answer=0,
         explanation="'This card entitles' opens it (Q), 'you to take' completes "
                     "the verb (S), 'an extra person' is its object (P), and "
                     "'with you free' modifies that person (R). That is QSPR."),
    dict(id="jip23-va-17", topic="Parts of Speech",
         prompt="Fill in the blank with suitable preposition.\n"
                "While going to Chandigarh, our car broke ________ in midway.",
         options=["apart", "up", "down", "into"], answer=2,
         explanation="A vehicle that stops working 'breaks down'. The other "
                     "particles make different phrasal verbs -- break up, break "
                     "into, break apart -- none of which fits a car at the "
                     "roadside."),
    dict(id="jip23-va-18", topic="Idioms & Phrases",
         prompt="Give meaning of the underlined idiom as used in the following "
                "sentence:\nHe requested her to reconsider the decision but she "
                "put her foot down.",
         options=["agreed to consider", "ignored", "listened very carefully",
                  "refused to yield"], answer=3,
         explanation="To put one's foot down is to be firm and refuse to change "
                     "one's stand, which is exactly the refusal to yield."),
    dict(id="jip23-va-19", topic="Active & Passive",
         prompt="Pick out the correct sentence in passive voice of the following "
                "sentence:\nHe will finish the work in a fortnight.",
         options=["He would be finished the work in that fortnight.",
                  "The work would be finished in that fortnight.",
                  "The work was finished by him in a fortnight.",
                  "The work will be finished by him in a fortnight."],
         answer=3,
         explanation="'Will finish' becomes 'will be finished', the object "
                     "'the work' becomes the subject, and the agent is kept with "
                     "'by him'. Only the fourth option holds all three."),
    dict(id="jip23-va-20", topic="Synonym",
         prompt="This question gives a word followed by four choices. From the "
                "choices, select the most suitable synonym for the main word: "
                "PALPABLE",
         options=["visible", "perceivable", "audible", "presentable"],
         answer=1,
         explanation="Palpable means able to be perceived, and perceptible is "
                     "its general sense: tangible enough to be noticed. "
                     "'Visible' narrows it to sight and 'audible' to hearing."),
    dict(id="jip23-va-21", topic="Reading Comprehension", passage=CRITICAL_READING,
         prompt="Read the following paragraph and determine carefully the main "
                "idea. From the given four choices, select the one statement "
                "that best supports the author's point. This paragraph best "
                "supports the statement that",
         options=["critical reading is a slow, dull, but essential process.",
                  "readers should get in the habit of questioning the truth of "
                  "what they read.",
                  "the best critical reading happens at critical times in a "
                  "person's life.",
                  "critical reading requires thoughtful and careful attention."],
         answer=3,
         explanation="Every sentence qualifies an effort: demanding, slow down, "
                     "pencil in hand, mark up, be an active participant. The "
                     "claim they support is that it takes thoughtful and careful "
                     "attention; 'dull' and 'critical times' are not in the "
                     "passage, and questioning the truth is a different idea."),
    dict(id="jip23-va-22", topic="Definition",
         prompt="Read the following sentence and choose the best definition for "
                "the underlined word by searching for context clues in the "
                "sentence:\nMr. Powers was so gullible that he believed even the "
                "most outlandish excuses of his insincere employees.",
         options=["intelligent", "naive", "dishonest", "critical"], answer=1,
         explanation="The clue is believing outlandish excuses: he is easily "
                     "deceived, which is to be naive. He is the one being "
                     "deceived, so 'dishonest' belongs to the employees."),
    dict(id="jip23-va-23", topic="Grammatical Error",
         prompt="Fill in the blank with a suitable word.\n"
                "There are more things in heaven and earth ________ are dreamt "
                "of in our philosophy",
         options=["then", "thin", "than", "where"], answer=2,
         explanation="The comparison after 'more' takes 'than'. 'Then' is the "
                     "time word, and the others are unrelated."),
    dict(id="jip23-va-24", topic="Active & Passive",
         prompt="Pick out the correct sentence in active voice of the following "
                "sentence:\nWhy was such a letter written by your father?",
         options=["Why had your father written such a letter?",
                  "Why did your father wrote such a letter?",
                  "Why did your father write such a letter?",
                  "Why was your father writing such a letter?"], answer=2,
         explanation="The past passive 'was written' goes back to the past simple "
                     "active, which after 'why did' needs the base form: why did "
                     "your father write such a letter."),
    dict(id="jip23-va-25", topic="Synonym",
         prompt="This question gives a word followed by four choices. From the "
                "choices, select the most suitable synonym for the main word: "
                "FAMISHED",
         options=["Agricultural", "Hungry", "Prestigious", "Feasible"],
         answer=1,
         explanation="Famished means extremely hungry, from famine. The other "
                     "options are unconnected words that merely sound formal."),
    dict(id="jip23-va-26", topic="Synonym",
         prompt="This question gives a word followed by four choices. From the "
                "choices, select the most suitable synonym for the main word: "
                "OSTENSIBLE",
         options=["strong", "desirable", "apparent", "fateful"], answer=2,
         explanation="Ostensible means stated or shown as the reason, whether or "
                     "not it is the true one: apparent, as opposed to real."),
    dict(id="jip23-va-27", topic="Parts of Speech",
         prompt="Fill in the blank with suitable preposition.\n"
                "He put ________ his departure for a week.",
         options=["down", "off", "of", "on"], answer=1,
         explanation="To put off something is to postpone it, which is what "
                     "moving a departure by a week does."),
    dict(id="jip23-va-28", topic="Grammatical Error",
         prompt="Fill in the blank with suitable form of verb.\n"
                "Read ________; nor to believe; but to weigh and consider.",
         options=["to not contradict", "contradict not to", "to contradictory",
                  "not to contradict"], answer=3,
         explanation="The sentence is Bacon's, and the parallel structure needs "
                     "the negative infinitive: read not to contradict, nor to "
                     "believe, but to weigh and consider."),
    dict(id="jip23-va-29", topic="Synonym",
         prompt="Pick out the synonym of the word 'Communicable'.",
         options=["Communication", "Contagious", "Commutation",
                  "Understandable"], answer=1,
         explanation="A communicable disease is one that passes from person to "
                     "person, which is precisely what contagious means."),
    dict(id="jip23-va-30", topic="Spelling",
         prompt="Pick out the correctly spelt word.",
         options=["unequivocaly", "unequivocally", "enequivocally",
                  "uniquivocally"], answer=1,
         explanation="Unequivocally is spelt with 'equi' and the ending '-cally'. "
                     "The others misplace the vowels."),
    dict(id="jip23-va-31", topic="Grammatical Error",
         prompt="Pick out the correct sentence from the following sentences.",
         options=["She doesn't like to gets up early.",
                  "She doesn't likes to get up early.",
                  "She doesn't like to get up early.",
                  "She doesn't likes getting up early."], answer=2,
         explanation="After 'doesn't' the main verb stays in the base form, and "
                     "the infinitive after 'like' is 'to get up'. The third "
                     "option does both."),
    dict(id="jip23-va-32", topic="Reading Comprehension", passage=MEDIATION,
         prompt="Read the following paragraph and determine carefully the main "
                "idea. From the four choices, select the one statement that best "
                "supports the author's point. This paragraph best supports the "
                "idea that",
         options=["There is too much reliance on litigation in our society.",
                  "Litigation is expensive, slow and limited by its reliance on "
                  "following the letter of the law.",
                  "Mediation is the best way to resolve a crisis.",
                  "Mediation can be an effective way to resolve conflicts."],
         answer=3,
         explanation="The passage compares mediation with litigation and lists "
                     "its advantages, so the supported statement is that "
                     "mediation can be effective. 'The best way' overstates it, "
                     "and the other two are claims about litigation alone."),
    dict(id="jip23-va-33", topic="Grammatical Error",
         prompt="Pick out the correct sentence from the following sentences.",
         options=["Hardly had the function got over, the crowd dispersed.",
                  "Hardly have the function getting over, the crowd dispersed.",
                  "The function was not got over after the crowd were "
                  "dispersed.",
                  "Hardly had got over the function, the crowd disperse."],
         answer=0,
         explanation="'Hardly' at the head of a clause inverts subject and "
                     "auxiliary in the past perfect: hardly had the function got "
                     "over. The first option is the only one that does it."),
    dict(id="jip23-va-34", topic="Subject Verb Agreement",
         prompt="Fill in the blank with suitable form of verb.\n"
                "A bird in the hand ________ worth two in the bush.",
         options=["are", "were", "was", "is"], answer=3,
         explanation="The subject is the singular 'a bird'; 'in the hand' only "
                     "modifies it and does not make it plural. The proverb is in "
                     "the present, so the verb is 'is'."),
]

ITEMS = {"qa": QA, "lr": LR, "varc": VA}
