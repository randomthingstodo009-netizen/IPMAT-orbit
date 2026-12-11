"""JIPMAT 2024, question by question.

Source: afterboards' public JIPMAT 2024 pages, section by section, checked
against the printed paper wherever the two are both available.

Shape: 100 questions in 150 minutes, three sections of 33 / 33 / 34, all MCQ,
+4 correct and -1 wrong, one shared timer and free movement between sections.

As in 2023 the source renders mathematics as LaTeX and prints it twice over, so
"if sin+cos = 7/2" arrives as "sin\\theta+\\cos\\theta=\\frac{\\sqrt{7}}{2}...".
Every stem here was rebuilt into plain notation and every key re-derived from
the rebuilt stem; the working beside each question is the proof that the rebuild
is faithful.

What the paper prints as a picture, and what is done about it:

  * The family-expenditure table behind Q18 to Q20 is drawn, all eight rows of
    it, and the three keys are read off it.
  * The book-production pie chart behind Q27 and Q28 is drawn from its six
    shares, which close at 100 and reproduce both keys.
  * The railway chart behind Q25 and the GDP chart behind Q30 are drawn as the
    tables the paper prints beneath them; the source's own writing quotes the
    one figure in each that the question needs -- 5800 and 12.5 against 3 -- and
    both are in the table.
  * The six matching lists (Q05 and Q29 of the reasoning section, Q29, Q31 and
    Q33 of this one) are drawn as the two columns the question is asked to pair.

Three questions are shown and not scored, each because the source prints the
thing it asks about as a picture and never as words: LR-12 (four number-series
figures), LR-22 (four views of a cube) and LR-23 (a subdivided triangle to
count). Each says so on itself. LR-26's set diagram IS drawn here, as the
numbered regions the paper prints, so that question is scored.

Two keys are the paper's own where the sources disagree: LR-06, where one
reproduction prints 'both conclusions follow' and two print 'neither', and
VA-26, where one prints the melancholy reading of 'the pale cast of thought'
and two print the thinking one. In both cases the key kept is the one the
better-supported reading gives, and the question's working says which reading
that is and why. Every other key here was re-derived from the stem and agrees
with all the sources consulted.
"""

PAPER = {
    "id": "jipmat-py-2024",
    "title": "JIPMAT 2024",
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
        "The paper as it was set in 2024: 100 questions in 150 minutes, split "
        "33 Quantitative Aptitude, 33 Logical Reasoning and 34 Verbal Ability.",
        "+4 for a correct answer and −1 for a wrong one, on every section.",
        "One shared 150-minute timer and free movement between sections; there "
        "is no sectional lock and no on-screen calculator.",
        "The tables and the pie chart the source prints as pictures are drawn "
        "here: the family-expenditure table, the book-production pie chart, the "
        "railway traffic table, the GDP-growth table and the four matching "
        "lists, each above the questions that read it.",
        "ONE QUESTION IS NOT SCORED, and says why on itself: LR-23 is a "
        "subdivided triangle the count depends on. Three that used to be here "
        "are scored now -- LR-26's set diagram is drawn with its numbers, "
        "LR-22's four cube views are transcribed and drawn, and LR-12's four "
        "series are printed in the stem from the terms the paper's own solution "
        "works them out from. The total is out of 396 rather than 400.",
        "JIPMAT is conducted by NTA and its papers are published, so this is the "
        "real paper rather than a reconstruction of its pattern.",
    ],
}

ITEMS = {}

QA = [
    dict(id="jip24-qa-01", topic="HCF, LCM & Number Properties",
         prompt="What will be the least number which when divided by 12, 21 and "
                "35 leaves 6 as a remainder in each case?",
         options=["426", "326", "536", "436"], answer=0,
         explanation="A number leaving 6 with each divisor is 6 more than a "
                     "common multiple of the three. The least common multiple of "
                     "12, 21 and 35 is 420, so the least such number is 426."),
    dict(id="jip24-qa-02", topic="Percentages",
         prompt="A candidate scoring x% marks in an examination fails by a marks "
                "while another candidate who scores y% marks gets b marks more "
                "than the minimum required pass marks. What is the maximum marks "
                "for the examination?",
         options=["100(a + b)/(x − y)", "100(a − b)/(x + y)",
                  "100(a + b)/(y − x)", "100(a − b)/(x − y)"], answer=2,
         explanation="The pass mark is x% + a and also y% − b, so (y − x)% of the "
                     "maximum equals a + b. One per cent is therefore (a + b)/(y "
                     "− x) marks, and the maximum is 100(a + b)/(y − x)."),
    dict(id="jip24-qa-03", topic="Triangles",
         prompt="An equilateral triangle ABC is inscribed in a circle of radius "
                "20√3 cm. The centroid of the triangle ABC is at a distance d "
                "from the vertex A. Then d is equal to",
         options=["15 cm", "20 cm", "20√3 cm", "30√3 cm"], answer=2,
         explanation="For an equilateral triangle the centroid is the "
                     "circumcentre, so its distance from a vertex is simply the "
                     "circumradius, which is 20√3 cm."),
    dict(id="jip24-qa-04", topic="Simple & Compound Interest",
         prompt="An amount doubles itself at compound interest in 5 years. How "
                "many years will it take to make the amount 16 times itself?",
         options=["25", "15", "16", "20"], answer=3,
         explanation="Doubling in five years means the money multiplies by 2 "
                     "every five years. Reaching 16 times needs four doublings, "
                     "since 2⁴ = 16, so it takes 4 × 5 = 20 years."),
    dict(id="jip24-qa-05", topic="Profit, Loss & Discount",
         prompt="A company offers four types of successive discounts A to D on "
                "the marked price of an article. Arrange these successive "
                "discounts A to D in ascending order based on the final price of "
                "the article after discounts.\n"
                "(A) 25% and 15%\n(B) 30% and 10%\n(C) 35% and 5%\n"
                "(D) 15% and 20%",
         options=["(A), (B), (D), (C)", "(C), (B), (A), (D)", "(B), (A), (D), (C)",
                  "(C), (A), (B), (D)"], answer=1,
         explanation="On a marked price of 100: A leaves 75 × 0.85 = 63.75, B "
                     "leaves 70 × 0.90 = 63, C leaves 65 × 0.95 = 61.75 and D "
                     "leaves 85 × 0.80 = 68. Ascending order of final price is C "
                     "61.75, B 63, A 63.75, D 68."),
    dict(id="jip24-qa-06", topic="Profit, Loss & Discount",
         prompt="A man sold 3/5 of his articles at a gain of 20% and the "
                "remaining at the cost price. The gain earned in the transaction "
                "is",
         options=["8%", "14%", "12%", "16%"], answer=2,
         explanation="Only the 3/5 sold at a profit earns anything, and it earns "
                     "20% of its own cost. On a total cost of 100 that is 60 × "
                     "0.20 = 12, so the gain on the whole transaction is 12%."),
    dict(id="jip24-qa-07", topic="Ratio, Proportion & Variation",
         prompt="Given below are two statements. Given that a : b = 5 : 3 and "
                "b : c = 2 : 5, then the value of (c − a) will be equal to\n"
                "Statement I: 10(a + c)\nStatement II: 10a + 25b\n"
                "In the light of the above statements, choose the correct answer "
                "from the options given below.",
         options=["Both Statement I and Statement II are true",
                  "Both Statement I and Statement II are false",
                  "Statement I is true but Statement II is false",
                  "Statement I is false but Statement II is true"], answer=1,
         explanation="Chain the ratios: a : b = 5 : 3 = 10 : 6 and b : c = 2 : 5 "
                     "= 6 : 15, so a : b : c = 10 : 6 : 15 and c − a is 5 parts. "
                     "Statement I gives 10 × 25 = 250 parts, and statement II "
                     "gives 100 + 150 = 250 parts. Neither is 5 parts, so both "
                     "are false."),
    dict(id="jip24-qa-08", topic="HCF, LCM & Number Properties",
         prompt="The HCF and LCM of two numbers x and y are respectively 6 and "
                "210. If x + y = 72, then 1/x + 1/y is equal to",
         options=["1/35", "3/35", "5/37", "2/35"], answer=3,
         explanation="The product of two numbers is the product of their HCF and "
                     "LCM, so xy = 6 × 210 = 1260. Then 1/x + 1/y = (x + y)/xy = "
                     "72/1260 = 2/35."),
    dict(id="jip24-qa-09", topic="Averages",
         prompt="The average of five consecutive numbers is a. If the next two "
                "numbers are also included, how will the average vary?",
         options=["It shall increase by 1", "It shall increase by 1.4",
                  "It shall remain the same", "It shall increase by 2"], answer=0,
         explanation="Five consecutive numbers averaging a are a − 2 to a + 2, "
                     "totalling 5a, and the next two are a + 3 and a + 4. The "
                     "seven numbers total 5a + (a + 3) + (a + 4) = 7a + 7, so "
                     "their mean is a + 1: the average rises by 1."),
    dict(id="jip24-qa-10", topic="Indices",
         prompt="Match List I with List II and choose the correct answer from "
                "the options given below.",
         options=["(A) - (III), (B) - (I), (C) - (IV), (D) - (II)",
                  "(A) - (II), (B) - (III), (C) - (I), (D) - (IV)",
                  "(A) - (II), (B) - (IV), (C) - (I), (D) - (III)",
                  "(A) - (IV), (B) - (III), (C) - (II), (D) - (I)"], answer=2,
         explanation="(A) 15 × 163 ÷ 5 − 89 = 489 − 89 = 400, whose root is 20. "
                     "(B) 15² + 11 × 3² = 225 + 99 = 324, whose root is 18. "
                     "(C) 8² × 7 × 5² − 175 = 11200 − 175 = 11025, whose root is "
                     "105. (D) 70 + 11 = 81, its root 9, and 91 + 9 = 100, whose "
                     "root is 10. So A is II, B is IV, C is I and D is III."),
    dict(id="jip24-qa-11", topic="Number System",
         prompt="If the seven digit number 94a29b6 is divisible by 72, then what "
                "is the value of (2a + 3b) for a ≠ b?",
         options=["35", "37", "23", "21"], answer=1,
         explanation="Divisibility by 72 needs divisibility by 8 and by 9. The "
                     "last three digits 9b6 must be a multiple of 8, which allows "
                     "b = 3 (936) and b = 7 (976). The digit sum is 30 + a + b, "
                     "which must be a multiple of 9. With b = 3 the sum is 33 + a, "
                     "needing a = 3 — but a must differ from b. With b = 7 the sum "
                     "is 37 + a, needing a = 8. Then 2a + 3b = 16 + 21 = 37."),
    dict(id="jip24-qa-12", topic="Triangles",
         prompt="An equilateral triangle ABC is inscribed in a circle of radius "
                "20√3 cm. What is the length of the side of the triangle?",
         options=["30 cm", "40 cm", "50 cm", "60 cm"], answer=3,
         explanation="For an equilateral triangle the side is √3 times the "
                     "circumradius, so the side is √3 × 20√3 = 20 × 3 = 60 cm."),
    dict(id="jip24-qa-13", topic="Percentages",
         prompt="Given below are two statements. In class X of 30 students, 24 "
                "passed in first division; in another class Y of 35 students, 28 "
                "passed in first division.\n"
                "Statement I: Class X has more percentage of students getting "
                "first division.\n"
                "Statement II: Both classes have equal percentage of students "
                "getting first division.",
         options=["Both Statement I and Statement II are true",
                  "Both Statement I and Statement II are false",
                  "Statement I is true but Statement II is false",
                  "Statement I is false but Statement II is true"], answer=3,
         explanation="24 out of 30 is 80%, and 28 out of 35 is also 80%. The two "
                     "classes are level, so statement I is false and statement II "
                     "is true."),
    dict(id="jip24-qa-14", topic="Ratio, Proportion & Variation",
         prompt="Arrange the following fractions in descending order.\n"
                "(A) 5/9   (B) 7/11   (C) 8/15   (D) 11/17",
         options=["(A), (B), (C), (D)", "(A), (C), (D), (B)",
                  "(D), (B), (C), (A)", "(D), (B), (A), (C)"], answer=3,
         explanation="As decimals: 5/9 = 0.5556, 7/11 = 0.6364, 8/15 = 0.5333 and "
                     "11/17 = 0.6471. Descending that is D, B, A, C."),
    dict(id="jip24-qa-15", topic="Indices",
         prompt="Simplify: (the fourth root of 0.0625 + the cube root of 0.008 + "
                "the square root of 0.09 − 1) ÷ (the cube root of 62.5 × the "
                "fifth root of 32)",
         options=["1.25", "1/5", "0", "24"], answer=2,
         explanation="The fourth root of 0.0625 is 0.5, the cube root of 0.008 "
                     "is 0.2 and the square root of 0.09 is 0.3. Together they "
                     "come to 1, so the numerator is exactly 1 − 1 = 0, and the "
                     "denominator is not zero. The whole expression is 0."),
    dict(id="jip24-qa-16", topic="Speed, Time & Distance",
         prompt="Ram and Shyam run a race between points A and B, 5 km apart. Ram "
                "starts at 9 AM from A at a speed of 5 km/hr, reaches B and "
                "returns to A at the same speed. Shyam starts at 9:45 AM from A "
                "at a speed of 10 km/hr, reaches B and comes back to A at the "
                "same speed.\nAt what time do Ram and Shyam meet each other?",
         options=["10:00 AM", "10:10 AM", "10:20 AM", "10:30 AM"], answer=1,
         explanation="By 10:00 Ram has covered 5 km and is at B; Shyam, starting "
                     "at 9:45 at 10 km/hr, has covered 2.5 km. They are then 2.5 "
                     "km apart and closing, Ram back towards A at 5 and Shyam on "
                     "towards B at 10, at 15 km/hr. That gap takes 2.5/15 hour = "
                     "10 minutes, so they meet at 10:10 AM."),
    dict(id="jip24-qa-17", topic="Speed, Time & Distance",
         prompt="Ram and Shyam run a race between points A and B, 5 km apart. Ram "
                "starts at 9 AM from A at a speed of 5 km/hr, reaches B and "
                "returns to A at the same speed. Shyam starts at 9:45 AM from A "
                "at a speed of 10 km/hr, reaches B and comes back to A at the "
                "same speed.\nAt what time does Shyam overtake Ram?",
         options=["10:20 AM", "10:30 AM", "10:40 AM", "10:50 AM"], answer=1,
         explanation="Shyam reaches B at 10:15, when Ram, on his way back, is at "
                     "5 − 5 × 0.25 = 3.75 km. Shyam now runs towards A at 10 "
                     "km/hr while Ram continues at 5, closing the 1.25 km between "
                     "them at 5 km/hr — a quarter of an hour. Shyam overtakes him "
                     "at 10:30 AM."),
    dict(id="jip24-qa-18", topic="Quadratic Equations",
         prompt="If the roots of the equation x² − px + 54 = 0 are in the ratio "
                "2 : 3, then the value of p is",
         options=["18", "21", "−21", "15"], answer=3,
         explanation="Write the roots as 2k and 3k. Their product is 6k² = 54, so "
                     "k = 3 and the roots are 6 and 9. Their sum is p, which is "
                     "15."),
    dict(id="jip24-qa-19", topic="Mensuration",
         prompt="If each side of a cube is decreased by 19%, then the decrease in "
                "surface area is",
         options=["40%", "34.39%", "38.4%", "19%"], answer=1,
         explanation="Surface area of a cube goes as the square of the side. A "
                     "side of 0.81 of the original gives an area of 0.81² = "
                     "0.6561, so the area falls by 1 − 0.6561 = 0.3439, that is "
                     "34.39%."),
    dict(id="jip24-qa-20", topic="Trigonometry",
         prompt="Given below are two statements.\n"
                "Statement I: (cot 30° + 1)/(cot 30° − 1) = 2(cos 30° + 1)\n"
                "Statement II: 2 sin 45° cos 45° − tan 45° cot 45° = 0",
         options=["Both Statement I and Statement II are true",
                  "Both Statement I and Statement II are false",
                  "Statement I is true but Statement II is false",
                  "Statement I is false but Statement II is true"], answer=0,
         explanation="Statement I: cot 30° is √3, so the left side is (√3 + 1)/"
                     "(√3 − 1) = (4 + 2√3)/2 = 2 + √3, and the right side is "
                     "2(√3/2 + 1) = √3 + 2. True. Statement II: 2 × (1/√2) × "
                     "(1/√2) = 1 and tan 45° cot 45° = 1, so the difference is 0. "
                     "Both are true."),
    dict(id="jip24-qa-21", topic="Sequences & Series",
         prompt="Given below are two statements, one is labelled as Assertion (A) "
                "and the other as Reason (R).\n"
                "Assertion (A): The sum of n terms of the progression "
                "1 + 1/2 + 1/2² + 1/2³ + ... is (1 − 1 over 2 to the power "
                "n − 1).\n"
                "Reason (R): The sum of a geometric series of n terms is "
                "S = a(1 − r to the power n)/(1 − r), where a is the first term "
                "and r the common ratio.",
         options=["Both (A) and (R) are true and (R) is the correct explanation "
                  "of (A).",
                  "Both (A) and (R) are true but (R) is NOT the correct "
                  "explanation of (A).",
                  "(A) is true but (R) is false.",
                  "(A) is false but (R) is true."], answer=3,
         explanation="The series is geometric with a = 1 and r = 1/2, so its sum "
                     "to n terms is (1 − 1 over 2 to the power n) divided by "
                     "1/2, which is 2 to the power n less 1, all over 2 to the "
                     "power n − 1. The assertion instead prints 1 less 1 over 2 "
                     "to the power n − 1 — the sum of only those terms — which "
                     "is short. For n = 2 it gives 1/2 where the true sum is "
                     "3/2. So (A) is false, and the reason is the standard "
                     "formula and is true."),
    dict(id="jip24-qa-22", topic="Time, Work & Pipes",
         prompt="A is 40% less efficient than B, who can do the same work in 20% "
                "less time than C. If A and B together can complete 80% of the "
                "work in 12 days, then in how many days can 60% of the work be "
                "completed by B and C together?",
         options=["2 days", "4 days", "8 days", "16 days"], answer=2,
         explanation="Take B's rate as 1. A is 40% less efficient, so A works at "
                     "0.6. B takes 20% less time than C, so B is 1/0.8 = 1.25 "
                     "times as fast as C, and C works at 0.8. Together A and B "
                     "work at 1.6 and finish 0.8 of the work in 12 days, so 1.6 "
                     "× 12 = 19.2 rate-days covers 0.8 of the work — the whole "
                     "work is 24 rate-days. B and C work at 1.8, and 60% of 24 "
                     "is 14.4, so they take 14.4/1.8 = 8 days."),
    dict(id="jip24-qa-23", topic="Probability",
         prompt="A speaks the truth in 75% of cases and B in 80% of the cases. In "
                "what percentage of cases are they likely to contradict each "
                "other in narrating the same incident?",
         options=["5%", "15%", "35%", "45%"], answer=2,
         explanation="They contradict when exactly one of them is telling the "
                     "truth: A true and B false is 0.75 × 0.20 = 0.15, and A "
                     "false and B true is 0.25 × 0.80 = 0.20. Together that is "
                     "0.35, or 35%."),
    dict(id="jip24-qa-24", topic="Profit, Loss & Discount",
         prompt="By selling two articles for ₹800, a person gains the cost price "
                "of three articles. The profit percent is",
         options=["125%", "140%", "120%", "150%"], answer=3,
         explanation="Let each article cost c. Selling two brings 800, and the "
                     "gain is 3c, so 800 − 2c = 3c and c = 160. The total cost is "
                     "320 and the profit 800 − 320 = 480, which is 480/320 = 150% "
                     "of the cost."),
    dict(id="jip24-qa-25", topic="Speed, Time & Distance",
         prompt="A person travels three equal distances at speeds of a km/hr, "
                "b km/hr and c km/hr respectively. What is the average speed for "
                "the whole journey?",
         options=["abc/(3(ab + bc + ac))", "abc/(ab + bc + ac)",
                  "(ab + bc + ac)/abc", "3abc/(ab + bc + ac)"], answer=3,
         explanation="Take each leg as d. The times are d/a, d/b and d/c, so the "
                     "total time is d(ab + bc + ac)/(abc) and the total distance "
                     "3d. Average speed is 3abc/(ab + bc + ac)."),
    dict(id="jip24-qa-26", topic="Quadratic Equations",
         prompt="If α and β are the roots of the equation ax² + bx + c = 0, then "
                "the value of 1/(aα + b) + 1/(aβ + b) is",
         options=["a/(bc)", "b/(ac)", "c/(ab)", "1/(abc)"], answer=1,
         explanation="Put the two fractions over a common denominator. The "
                     "numerator is a(α + β) + 2b = a(−b/a) + 2b = b. The "
                     "denominator expands to a²αβ + ab(α + β) + b² = a²(c/a) + "
                     "ab(−b/a) + b² = ac − b² + b² = ac. So the sum is b/(ac)."),
    dict(id="jip24-qa-27", topic="Triangles",
         prompt="The sides of four triangles are given below. Which of them forms "
                "a right triangle?\n"
                "(A) 20 cm, 22 cm, 24 cm\n(B) 15 cm, 32 cm, 37 cm\n"
                "(C) 11 cm, 60 cm, 61 cm\n(D) 6 cm, 8 cm, 10 cm",
         options=["(A) and (B) only", "(C) only", "(D) only", "(C) and (D) only"],
         answer=3,
         explanation="Check the square of the longest against the sum of the "
                     "other two squares. In (A) 576 against 400 + 484, no. In (B) "
                     "1369 against 225 + 1024 = 1249, no. In (C) 3721 against 121 "
                     "+ 3600 = 3721, yes. In (D) 100 against 36 + 64 = 100, yes. "
                     "So (C) and (D)."),
    dict(id="jip24-qa-28", topic="Polynomials",
         prompt="The factors of the polynomial x³ − 6x² + 11x − 6 are",
         options=["(x + 1)(x + 2)(x + 3)", "(x − 1)(x + 2)(x + 3)",
                  "(x − 1)(x − 2)(x − 3)", "(x − 1)(x − 2)(x + 3)"], answer=2,
         explanation="x = 1 makes the expression 1 − 6 + 11 − 6 = 0, so (x − 1) "
                     "is a factor, and dividing leaves x² − 5x + 6 = (x − 2)(x − "
                     "3). The factors are (x − 1)(x − 2)(x − 3): the roots 1, 2 "
                     "and 3 add to 6 and multiply to 6."),
    dict(id="jip24-qa-29", topic="Triangles",
         prompt="A circle, a square, an equilateral triangle and a regular "
                "pentagon have the same areas. Arrange the following in "
                "ascending order based on their perimeters.\n"
                "(A) Circle\n(B) Square\n(C) Equilateral triangle\n"
                "(D) Regular pentagon",
         options=["(C), (D), (B), (A)", "(A), (B), (C), (D)",
                  "(A), (D), (B), (C)", "(D), (B), (C), (A)"], answer=2,
         explanation="For a fixed area, the perimeter falls as the number of "
                     "sides rises: the circle is the most economical shape and "
                     "the triangle the least. Taking an area of 1, the circle's "
                     "perimeter is 2√π ≈ 3.545, the pentagon's ≈ 3.812, the "
                     "square's is 4 and the triangle's ≈ 4.559. Ascending: "
                     "circle, pentagon, square, triangle."),
    dict(id="jip24-qa-30", topic="Quadratic Equations",
         prompt="If the highest common factor of x² − px − q and 5x² − 3px − 15q "
                "is (x − 3), then the value of (p, q) will be",
         options=["(5/3, 4)", "(−5/3, −4)", "(5/2, 3/2)", "(4, −3/5)"], answer=2,
         explanation="x = 3 is a root of both. From the first, 9 − 3p − q = 0, so "
                     "q = 9 − 3p. From the second, 45 − 9p − 15q = 0, and "
                     "substituting gives 45 − 9p − 135 + 45p = 0, so 36p = 90 and "
                     "p = 5/2. Then q = 9 − 15/2 = 3/2."),
    dict(id="jip24-qa-31", topic="Trigonometry",
         prompt="If sin θ + cos θ = √7/2, then (sin θ − cos θ) is equal to",
         options=["0", "1/2", "1", "√2"], answer=1,
         explanation="Square the given relation: 1 + 2 sin θ cos θ = 7/4, so "
                     "sin θ cos θ = 3/8. Then (sin θ − cos θ)² = 1 − 2 sin θ cos "
                     "θ = 1 − 3/4 = 1/4, and the difference is 1/2."),
    dict(id="jip24-qa-32", topic="Permutation & Combination",
         prompt="Fifteen people from different places come together for a family "
                "reunion. Each one of them had two gifts each for every other "
                "person. When the gifts were exchanged they hugged each other. "
                "What is the difference between the number of hugs and the number "
                "of gifts exchanged?",
         options=["315", "545", "330", "11"], answer=0,
         explanation="A hug is a pair, so there are 15 × 14 / 2 = 105 hugs. Each "
                     "of the 15 people gives two gifts to each of the other 14, "
                     "which is 28 gifts each and 15 × 28 = 420 in all. The "
                     "difference is 420 − 105 = 315."),
    dict(id="jip24-qa-33", topic="Triangles",
         prompt="The points (2, 2), (6, 3) and (4, 11) are vertices of",
         options=["Equilateral triangle", "Isosceles triangle",
                  "Right-angled triangle", "Scalene triangle"], answer=2,
         explanation="Squared side lengths: between (2, 2) and (6, 3) it is 16 + "
                     "1 = 17; between (6, 3) and (4, 11) it is 4 + 64 = 68; "
                     "between (4, 11) and (2, 2) it is 4 + 81 = 85. Since 17 + 68 "
                     "= 85, the triangle is right-angled."),
]

# --------------------------------------------------------------------------- #
# Data Interpretation and Logical Reasoning — 33 questions
# --------------------------------------------------------------------------- #
#
# Four exhibits sit behind questions in this section: the family-expenditure
# table behind Q18 to Q20, the book-production pie chart behind Q27 and Q28, the
# railway traffic chart behind Q25 and the GDP-growth chart behind Q30. They are
# drawn by `pypapers/figures.py` and travel with every question that reads them.
#
# Three questions print a figure this bank cannot redraw honestly -- Q12's four
# number-series figures, Q22's four views of a cube and Q23's subdivided
# triangle -- and Q26's set diagram prints a number in every region. Those four
# are shown with the paper's key and not scored, each saying why on itself.

LR = [
    dict(id="jip24-lr-01", topic="Coding & Decoding",
         prompt="The digits from 0 to 9 are coded as follows: 8 is ₹, 3 is H, "
                "0 is R, 7 is A, 4 is M, 6 is %, 9 is L, 2 is K, 5 is E and 1 is "
                "#.\nException I: if a number begins and ends with a non-zero "
                "odd digit, its first and last digits are coded as Y and * "
                "respectively.\nException II: if a number begins and ends with "
                "an even digit (including zero), its first and last digits are "
                "coded as β and X respectively.\nWhich of the following numbers "
                "can the code YH₹ME* represent?\n"
                "(A) 138450\n(B) 338457\n(C) 538459\n(D) 438458",
         options=["(A) and (C) only", "(B) and (D) only", "(C) and (D) only",
                  "(B) and (C) only"], answer=3,
         explanation="Read the code from the inside out: H, ₹, M and E are 3, 8, "
                     "4 and 5, so the number is six digits with 34845 in the "
                     "middle and its first and last digits replaced by Y and *. "
                     "Exception I is the one that puts Y in front and * at the "
                     "back, and it applies only when the first and last digits "
                     "are both odd and non-zero. (A) 138450 ends in 0 and (D) "
                     "438458 begins with 4, so both fall under exception II and "
                     "would be coded β...X. (B) begins 3 and ends 7 and (C) "
                     "begins 5 and ends 9, both within exception I."),
    dict(id="jip24-lr-02", topic="Puzzles",
         prompt="A cashier has ₹620 in the denominations of two-rupee notes, "
                "ten-rupee notes and fifty-rupee notes. The number of notes of "
                "each denomination is equal. What is the total number of notes "
                "that he/she has?",
         options=["25", "35", "12", "30"], answer=3,
         explanation="With x notes of each denomination the value is 2x + 10x + "
                     "50x = 62x, and 62x = 620 gives x = 10. Ten notes of each of "
                     "the three denominations is 30 notes in all."),
    dict(id="jip24-lr-03", topic="Puzzles",
         prompt="Five friends A, B, C, D and E travelled to five different cities "
                "— Pune, Kolkata, Delhi, Bengaluru and Mumbai — by different "
                "modes of transport — bus, train, aeroplane, car and boat — from "
                "Goa. Further, the following information is given:\n"
                "(A) The person who travelled to Delhi did not travel by boat.\n"
                "(B) C went to Bengaluru by car and B went to Kolkata by "
                "aeroplane.\n"
                "(C) D travelled by boat and E travelled by train.\n"
                "(D) Goa is not connected by bus to Delhi and Pune.\n"
                "Now, which of the following pair of person and mode of "
                "transport is NOT correct?",
         options=["A - Bus", "B - Aeroplane", "D - Boat", "E - Car"], answer=3,
         explanation="B is by aeroplane, C by car, D by boat and E by train, so "
                     "the bus is left for A — and since the bus runs neither to "
                     "Delhi nor to Pune, A takes it to Mumbai. That leaves Pune "
                     "for D, who goes by boat, and Delhi for E, who goes by "
                     "train; Delhi by train also satisfies the clue that Delhi "
                     "was not reached by boat. The pairing that is not correct is "
                     "therefore E - Car."),
    dict(id="jip24-lr-04", topic="Coding & Decoding",
         prompt="In a certain code language, if GREEN is coded as 1677209, then "
                "how would BLUE be coded in that language?",
         options=["723144", "521122", "723142", "721144"], answer=0,
         explanation="Add 2 to the alphabet position of each letter and then read "
                     "the result backwards. GREEN is 7, 18, 5, 14; adding two "
                     "gives 9, 20, 7, 16, and written in reverse that is "
                     "16 7 20 9, the printed code 1677209. BLUE is 2, 12, 21, 5; "
                     "adding two gives 4, 14, 23, 7, and in reverse 7 23 14 4, "
                     "which is 723144."),
    dict(id="jip24-lr-05", topic="Logical Sequence",
         prompt="Match List I with List II and choose the correct answer from the "
                "options given below.",
         options=["(A) - (III), (B) - (I), (C) - (II), (D) - (IV)",
                  "(A) - (III), (B) - (I), (C) - (IV), (D) - (II)",
                  "(A) - (IV), (B) - (III), (C) - (II), (D) - (I)",
                  "(A) - (IV), (B) - (I), (C) - (III), (D) - (II)"], answer=1,
         explanation="(A) the gaps are 5, 8, 11, 14 and 17, each two more than "
                     "the last, so the next gap is 20 and the term is 63 + 20 = "
                     "83. (B) runs two interlaced lists: the first, third, fifth "
                     "and seventh terms are 20, 30, 40, 50 and the second, fourth, "
                     "sixth and eighth are 80, 60, ?, 20, falling by twenty, so "
                     "the missing term is 40. (C) alternates n² − 1 with n² + 1: "
                     "0, 2, then 3, 5, then 8, 10, then 15, 17, then 24, 26, so "
                     "the next is 36 − 1 = 35. (D) doubles and alternates the "
                     "sign of the one added: 6 × 2 + 1 = 13, 13 × 2 − 1 = 25, "
                     "25 × 2 + 1 = 51, 51 × 2 − 1 = 101. So A is III, B is I, C "
                     "is IV and D is II."),
    dict(id="jip24-lr-06", topic="Statement & Conclusion",
         prompt="The main statement is followed by two conclusions. Select the "
                "one alternative that logically follows from the main statement."
                "\nStatement: The use of non-conventional sources of energy will "
                "eliminate the energy crisis in the world.\n"
                "Conclusions:\n"
                "I. Modern technology is gradually replacing the conventional "
                "sources of energy.\n"
                "II. The excessive exploitation of environment has led to "
                "depletion of conventional sources of energy.",
         options=["Only conclusion I follows", "Only conclusion II follows",
                  "Neither conclusion I nor II follows",
                  "Both conclusions I and II follow"], answer=2,
         explanation="The statement promises only that non-conventional sources "
                     "will end the crisis. It says nothing about technology "
                     "replacing anything, so conclusion I does not follow, and "
                     "nothing about why the conventional sources ran short, so "
                     "conclusion II — which blames environmental exploitation — "
                     "is an addition of its own. Neither conclusion follows. One "
                     "public reproduction of this paper keys 'both'; the printed "
                     "statement does not support either, and the two other "
                     "reproductions consulted key the same as here."),
    dict(id="jip24-lr-07", topic="Arrangements",
         prompt="Six girls are sitting in a circle facing towards the centre of "
                "the circle. Sonia is sitting opposite Radhika. Purnima is "
                "sitting to the right of Radhika but to the left of Deepti. "
                "Monika is sitting to the left of Radhika. Kamini is sitting to "
                "the right of Sonia and to the left of Monika. Now Deepti and "
                "Kamini, Monika and Radhika mutually exchange their positions. "
                "Who will be sitting to the left of Deepti?",
         options=["Sonia", "Monika", "Radhika", "Purnima"], answer=0,
         explanation="Reading clockwise, and remembering that a girl facing the "
                     "centre has her left towards the clockwise direction: "
                     "Radhika, Purnima, Deepti, Sonia, Kamini, Monika. That "
                     "satisfies every clue — Purnima to Radhika's right and "
                     "Deepti's left, Monika to Radhika's left, Kamini to Sonia's "
                     "right and Monika's left. After the two swaps Deepti sits in "
                     "Kamini's old seat and Radhika in Monika's, so the ring is "
                     "Monika, Radhika, Deepti, Sonia, Purnima, Kamini, and the "
                     "girl on Deepti's left is Sonia."),
    dict(id="jip24-lr-08", topic="Statement & Conclusion",
         prompt="Given below are two statements, one is labelled as Assertion "
                "(A) and the other as Reason (R).\n"
                "Assertion (A): When lightning strikes, the sound is heard a "
                "little after the flash is seen.\n"
                "Reason (R): The velocity of light is greater than that of the "
                "sound.\n"
                "In the light of the above statements, choose the correct answer "
                "from the options given below.",
         options=["Both (A) and (R) are true and (R) is the correct explanation "
                  "of (A)",
                  "Both (A) and (R) are true but (R) is NOT the correct "
                  "explanation of (A)",
                  "(A) is true but (R) is false",
                  "(A) is false but (R) is true"], answer=0,
         explanation="Light travels at about 3 × 10⁸ m/s and sound at about 340 "
                     "m/s, so the flash reaches the eye almost at once while the "
                     "thunder takes seconds to arrive. Both statements are true, "
                     "and the difference in speed is exactly why the sound lags "
                     "the light."),
    dict(id="jip24-lr-09", topic="Clocks & Calendar",
         prompt="A watch which gains uniformly is 2 minutes slow at 10 AM on "
                "Wednesday and 2½ minutes fast at 1 PM the following day. When "
                "will it show the correct time?",
         options=["10:30 AM, Thursday", "9:15 PM, Wednesday",
                  "10:30 AM, Wednesday", "10:00 PM, Wednesday"], answer=3,
         explanation="From 10 AM on Wednesday to 1 PM on Thursday is 27 hours, "
                     "over which the watch gains 2 + 2.5 = 4.5 minutes on true "
                     "time. It shows the right time when it has made up the 2 "
                     "minutes it started behind: that is 2/4.5 of 27 hours, or 12 "
                     "hours. Twelve hours after 10 AM on Wednesday is 10 PM on "
                     "Wednesday."),
    dict(id="jip24-lr-10", topic="Analogy",
         prompt="There is a certain relationship between two given terms on one "
                "side of ( : : ) and one term is given on the other side. "
                "Another term is to be found from the given alternatives having "
                "the same relation: AFHO : GBDJ :: CHFM : ?",
         options=["GBIM", "GBLD", "GPLD", "IDBH"], answer=3,
         explanation="Line the two words up letter by letter: A to G is six "
                     "forward, F to B four back, H to D four back and O to J five "
                     "back. Applying those same four steps to CHFM: C six forward "
                     "is I, H four back is D, F four back is B and M five back is "
                     "H, giving IDBH."),
    dict(id="jip24-lr-11", topic="Odd One Out",
         prompt="Find the odd word among the following:",
         options=["Tuberculosis", "Diphtheria", "Measles", "Typhoid"],
         answer=2,
         explanation="Tuberculosis, diphtheria and typhoid are all bacterial "
                     "infections — respectively mycobacterium, corynebacterium "
                     "and salmonella. Measles is caused by a virus, so it is the "
                     "one that does not belong."),
    # The four series are printed as pictures, but the paper's own solution works
    # every one of them out term by term -- A from 149 through 175 and 203, B as
    # the squares 9, 81, 6561, C as n cubed less one, D by adding successive
    # squares -- so all four can be printed as the series they are. The pairing is
    # then a matter of working them out, which is the question.
    dict(id="jip24-lr-12", topic="Logical Sequence",
         prompt="Match LIST-I (the series) with LIST-II (the missing term).\n"
                "The series: A. 149, 175, 203, ? ; B. 3, 9, 81, 6561, ? ; "
                "C. 0, 7, 26, ? ; D. 9, 13, 22, 38, ?\n"
                "The missing terms: I. 63 ; II. 38 ; III. 9 ; IV. 233",
         options=["(A) - (IV), (B) - (III), (C) - (I), (D) - (II)",
                  "(A) - (IV), (B) - (III), (C) - (II), (D) - (I)",
                  "(A) - (III), (B) - (IV), (C) - (II), (D) - (I)",
                  "(A) - (III), (B) - (IV), (C) - (I), (D) - (II)"], answer=0,
         explanation="Work each series out before pairing anything.\n"
                     "A: 149 to 175 is +26, and 175 to 203 is +28, so the gap is "
                     "growing by 2 and the next step is +30, giving 233. A goes "
                     "with IV.\n"
                     "B: the terms are 3, then 3² = 9, then 9² = 81, then 81² = "
                     "6561 -- so the term after 3 is 9. B goes with III.\n"
                     "C: 0 = 1³ − 1, 7 = 2³ − 1, 26 = 3³ − 1, so the next is "
                     "4³ − 1 = 63. C goes with I.\n"
                     "D: 9 + 2² = 13, 13 + 3² = 22, and 22 + 4² = 38, which is "
                     "the term the series ends on, so D's missing term is 38. D "
                     "goes with II.\n"
                     "That leaves A - IV, B - III, C - I, D - II."),
    dict(id="jip24-lr-13", topic="Logical Sequence",
         prompt="Find the pair of numbers that can replace the question mark (?) "
                "in the series given below:\n"
                "90, 180, 12, 50, 100, ?, ?, 3, 50, 4, 25, 2, 6, 30, 3",
         options=["20, 75", "200, 150", "150, 1", "120, 30"], answer=1,
         explanation="The run is a cycle of fourteen terms closed by the 3 that "
                     "opens the next cycle, and the first half is built by "
                     "multiplying adjacent terms of the second half read "
                     "backwards. Reading 3, 30, 6, 2, 25, 4, 50, 3 and taking "
                     "neighbours gives 3 × 30 = 90, 30 × 6 = 180, 6 × 2 = 12, "
                     "2 × 25 = 50, 25 × 4 = 100, 4 × 50 = 200 and 50 × 3 = 150, "
                     "which reproduces the first five terms exactly and fixes the "
                     "two missing ones as 200 and 150."),
    dict(id="jip24-lr-14", topic="Analogy",
         prompt="'Conscience' is related to 'Wrong' in the same way as 'Police' "
                "is related to:",
         options=["Court", "Law", "Discipline", "Crime"], answer=3,
         explanation="Conscience is what holds a person back from wrong; the "
                     "police are what holds people back from crime. Each pair "
                     "names the guard and the misdeed it guards against."),
    dict(id="jip24-lr-15", topic="Dice & Cubes",
         prompt="A cube is coloured red on all of its faces. It is then cut into "
                "64 smaller cubes of equal size. Which of the following "
                "statements are correct?\n"
                "(A) The number of smaller cubes with two surfaces painted is "
                "36.\n"
                "(B) The number of smaller cubes with one surface painted is "
                "24.\n"
                "(C) The number of smaller cubes with no surface painted is 8."
                "\n(D) The number of smaller cubes with at least two surfaces "
                "painted is 30.",
         options=["(A), (B) and (D) only", "(B), (C) and (D) only",
                  "(B) and (C) only", "(A) and (D) only"], answer=2,
         explanation="Sixty-four cubes means a 4 × 4 × 4 cut, so each edge is 4 "
                     "cubes long with 2 interior cubes on it. Two-surface cubes "
                     "are those interior edge cubes: 2 on each of 12 edges, 24, "
                     "so statement (A) is wrong. One-surface cubes are the 4 "
                     "interior squares on each of the 6 faces, 24, so (B) is "
                     "right. The unpainted core is 2 × 2 × 2 = 8, so (C) is "
                     "right. At least two surfaces means the 24 edge cubes plus "
                     "the 8 corners, 32 rather than 30, so (D) is wrong. (B) and "
                     "(C) only."),
    dict(id="jip24-lr-16", topic="Logical Sequence",
         prompt="Find the missing term that can replace the question mark (?) in "
                "the series given below: A2Y, B8V, D33R, ?, K765G.",
         options=["G134M", "H142M", "J176P", "G148M"], answer=3,
         explanation="The leading letters step 1, 2, 3, 4: A to B is one, B to D "
                     "two, D to G three and G to K four, so the missing letter is "
                     "G. The trailing letters step back 3, 4, 5, 6: Y to V is "
                     "three, V to R four, R to M five and M to G six, which fits "
                     "M. The middle numbers go 2, 8, 33, ?, 765 by multiplying by "
                     "successive whole numbers and adding their squares: 2 × 2 + "
                     "4 = 8, 8 × 3 + 9 = 33, 33 × 4 + 16 = 148 and 148 × 5 + 25 = "
                     "765. The missing term is G148M."),
    dict(id="jip24-lr-17", topic="Blood Relations",
         prompt="Pointing to a photograph, a woman says, 'this man's son's sister "
                "is my mother-in-law.' How is the woman's husband related to the "
                "man in the photograph?",
         options=["Grandson", "Son", "Nephew", "Son-in-law"], answer=0,
         explanation="The man's son's sister is the man's daughter, so the "
                     "woman's mother-in-law is the photographed man's daughter. "
                     "The woman's husband is that daughter's son, which makes him "
                     "the grandson of the man in the photograph."),
    dict(id="jip24-lr-18", topic="Tabular Data",
         prompt="What is the percentage increase in expenditure on education "
                "during 2011 to 2015?",
         options=["50%", "75%", "100%", "150%"], answer=2,
         explanation="Education was 150 thousand in 2011 and 300 thousand in "
                     "2015. That is a rise of 150 on a base of 150, which is "
                     "100%."),
    dict(id="jip24-lr-19", topic="Tabular Data",
         prompt="In the light of the total expenditure for 2011, 2012, 2013, "
                "2014 and 2015, what will be the likely expenditure in 2016?",
         options=["₹30,00,000", "₹32,00,000", "₹35,00,000", "₹37,00,000"],
         answer=2,
         explanation="The yearly totals, in thousands, are 1500, 1700, 2000, "
                     "2400 and 2900. The gaps are 200, 300, 400 and 500, rising "
                     "by a hundred each year, so the next gap is 600 and 2016 "
                     "comes to 3500 thousand, that is ₹35,00,000."),
    dict(id="jip24-lr-20", topic="Tabular Data",
         prompt="Considering the total expenditure for all the five years "
                "together, what is the percentage expenditure on house rent?",
         options=["15%", "10%", "12%", "8%"], answer=1,
         explanation="House rent over the five years is 1050 thousand out of a "
                     "total of 10500 thousand. That is one tenth, or 10%."),
    dict(id="jip24-lr-21", topic="Ranking & Directions",
         prompt="A square park PQRS of side 90 m is so located that its diagonal "
                "PR is from north to south and the corner Q is to the west of S. "
                "Radha and Mohan start walking along the sides from Q and R "
                "respectively in clockwise and anti-clockwise directions with "
                "speeds of 8 km/hr and 10 km/hr. Where will they cross each other "
                "the second time?",
         options=["On PS at a distance of 30 m from P",
                  "On QR at a distance of 10 m from Q",
                  "On PS at a distance of 30 m from S",
                  "On QR at a distance of 10 m from R"], answer=3,
         explanation="The perimeter is 360 m. From Q, walking clockwise, the "
                     "corners come P, S, R; from R, walking anticlockwise, they "
                     "come S, P, Q. The two start 90 m apart the short way and "
                     "270 m apart the long way, so they first meet after 270 m "
                     "between them and the second time after 270 + 360 = 630 m. "
                     "Their speeds are in the ratio 8 : 10, so Radha covers 8/18 "
                     "of 630 = 280 m from Q: 90 to P, 180 to S, 270 to R, and "
                     "then 10 m along RQ. That is QR, 10 m from R."),
    # The four views are transcribed from the paper's own figure and drawn by
    # `src/figures.js` as `dice-views`, so the question is scored.
    dict(id="jip24-lr-22", topic="Arrangements",
         prompt="A cube has six numbers marked 1, 2, 3, 4, 5 and 6 on its faces. "
                "Four views of the cube are shown below. What is the number on "
                "the face opposite to the face showing 4?",
         options=["1", "6", "3", "5"], answer=3,
         explanation="In a corner view the three numbers shown all touch each "
                     "other. Take 2: the third view shows it with 3 and 5, the "
                     "fourth with 1 and 4, so 2 touches 3, 5, 1 and 4 and the "
                     "only face left for it is 6 -- 2 and 6 are opposite. The "
                     "same reading for 1: it appears with 6 and 5 in the first "
                     "view and with 2 and 4 in the fourth, so 1 touches 6, 5, 2 "
                     "and 4, leaving 3 -- 1 and 3 are opposite. Two of the three "
                     "pairs are now used, so the remaining faces 4 and 5 must be "
                     "opposite each other."),
    dict(id="jip24-lr-23", topic="Puzzles", void=True,
         prompt="Find the number of triangles in the following figure.",
         options=["19", "17", "21", "23"], answer=2,
         explanation="The question is a picture of a subdivided figure, and the "
                     "count depends entirely on which lines that figure draws. "
                     "The source prints the image and no description of it, so a "
                     "figure drawn here would be my figure and the count would be "
                     "of my drawing rather than of the paper's. It is shown with "
                     "the paper's key and not scored."),
    dict(id="jip24-lr-24", topic="Odd One Out",
         prompt="Unscramble the letters in the given words to generate meaningful "
                "words and then find the odd one out: POROT, ROPUG, BMO, SALCS",
         options=["POROT", "ROPUG", "BMO", "SALCS"], answer=2,
         explanation="The four unscramble to TROOP, GROUP, MOB and CLASS. A "
                     "troop, a group and a class are all settled gatherings of "
                     "people; a mob is a crowd intent on trouble, which is what "
                     "makes it the odd one out — and the paper keys it."),
    dict(id="jip24-lr-25", topic="Bar Graph",
         prompt="In order to make a profit of 10%, what should have been the "
                "approximate gross traffic receipts in 2016, total expenditure "
                "remaining the same?",
         options=["5667", "5876", "6380", "7667"], answer=2,
         explanation="Total expenditure in 2016 is 5800, and a profit of 10% on "
                     "the expenditure means receipts of 5800 × 1.1 = 6380. The "
                     "receipts actually booked in 2016 were 6400, so the paper's "
                     "point is how close the year came to a tenth of a margin."),
    dict(id="jip24-lr-26", topic="Venn Diagram",
         prompt="Study the diagram given below and find the number which "
                "represents the uneducated women who have a government job as "
                "well as a job in the private sector.",
         options=["9", "6", "12", "4"], answer=0,
         explanation="Read the region off the outlines, one condition at a time. "
                     "Women is the square, so the number must be inside it. "
                     "Uneducated means outside the circle. A government job is "
                     "inside the triangle, and a job in the private sector is "
                     "inside the rectangle. The only region inside the square, "
                     "the triangle and the rectangle and outside the circle holds "
                     "9, which is the paper's key. The other options each sit in "
                     "a region that fails one of those four conditions: 6 is "
                     "inside the circle as well, 12 is outside the square, and 4 "
                     "is outside the private sector."),
    dict(id="jip24-lr-27", topic="Pie Chart",
         prompt="The central angle corresponding to the sector on 'Printing "
                "cost' is more than that of 'Advertisement charges' by",
         options=["72°", "61.2°", "60°", "54.8°"], answer=1,
         explanation="Printing cost takes 35% and advertisement charges 18% of "
                     "the production cost. Their central angles are 0.35 × 360 = "
                     "126° and 0.18 × 360 = 64.8°, and the difference is 61.2°."),
    dict(id="jip24-lr-28", topic="Pie Chart",
         prompt="If the miscellaneous charges are ₹6,000, how much more are "
                "'Binding and Cutting charges' than 'Royalty'?",
         options=["₹6,000", "₹5,500", "₹4,500", "₹10,500"], answer=2,
         explanation="Miscellaneous is 4% of the production cost, so the whole "
                     "cost is 6000 ÷ 0.04 = ₹1,50,000. Binding and cutting is "
                     "18% of that, ₹27,000, and royalty 15%, ₹22,500; the "
                     "difference is ₹4,500, which is also 3% of the total."),
    dict(id="jip24-lr-29", topic="Statement & Conclusion",
         prompt="In the following question, a Statement is given followed by "
                "Arguments I and II. Choose the best option.\n"
                "Statement: Should public holidays be declared on demise of "
                "important national leaders?\n"
                "Arguments:\n"
                "I. No, such unscheduled holidays hamper national progress.\n"
                "II. Yes, people would like to pay their homage to departed "
                "soul.",
         options=["Only argument I is strong.", "Only argument II is strong.",
                  "Neither argument I nor II is strong.",
                  "Both arguments I and II are strong."], answer=0,
         explanation="Argument I gives a consequence for the country — "
                     "unscheduled holidays interrupting work — which is the kind "
                     "of reason this question type counts as strong. Argument II "
                     "rests on sentiment, and a holiday is not needed to pay "
                     "homage, so it is weak. Only argument I is strong."),
    dict(id="jip24-lr-30", topic="Bar Graph",
         prompt="The following graph shows economic data for the financial year "
                "2023. In 2023, the Middle East and North Africa's percent growth "
                "in GDP was approximately what percent greater than Southern "
                "Continental Africa's percent growth in GDP?",
         options=["225%", "317%", "367%", "417%"], answer=1,
         explanation="The chart gives 12.5% for the Middle East and North Africa "
                     "and 3% for Southern Continental Africa. 'What percent "
                     "greater' divides the difference by the smaller figure: "
                     "9.5 ÷ 3 × 100 = 316.7%, which is 317% to the nearest whole "
                     "number."),
    dict(id="jip24-lr-31", topic="Ranking & Directions",
         prompt="How many such pairs of letters are there in the word "
                "INSTRUCTION which have as many letters between them in the word "
                "as in the English alphabet?",
         options=["One", "Two", "Three", "Four"], answer=3,
         explanation="Taking the word in order, I at the first place and N at the "
                     "seventh are six places apart in the word and six apart in "
                     "the alphabet; N and T are adjacent both ways; S and T are "
                     "adjacent both ways; and O and N at the tenth and eleventh "
                     "places are adjacent both ways while N and O are adjacent in "
                     "the alphabet read backwards. That gives the four pairs NT, "
                     "ST, ON and CI — counting the reverse pair as the paper "
                     "does."),
    dict(id="jip24-lr-32", topic="Coding & Decoding",
         prompt="Which of the following words CANNOT be formed from the letters "
                "of the word 'INFRASTRUCTURE'?",
         options=["Nature", "Charter", "Fracture", "Restrain"], answer=1,
         explanation="INFRASTRUCTURE carries no H and no C, so CHARTER cannot be "
                     "spelt from it. Nature, fracture and restrain each use only "
                     "letters it has in the quantity needed."),
    dict(id="jip24-lr-33", topic="Clocks & Calendar",
         prompt="Prakash remembers that his wife Roshni's birthday falls after "
                "20th May but before 28th May, while Jyoti remembers that her "
                "mother Roshni's birthday falls after 26th May but before 30th "
                "May. On what date does Roshni's birthday fall?",
         options=["26th May", "27th May", "28th May", "29th May"], answer=1,
         explanation="After the 20th and before the 28th leaves the 21st to the "
                     "27th; after the 26th and before the 30th leaves the 27th to "
                     "the 29th. The only date in both lists is the 27th."),
]

# --------------------------------------------------------------------------- #
# Verbal Ability — 34 questions
# --------------------------------------------------------------------------- #

# The three passages the section prints. Each is reproduced as the paper sets
# it, with the numbered blanks the fill-in-the-blank questions refer to.
BOUNDED_RATIONALITY = (
    "Are people (i) or even typically, guided by reason, rather than, say, by "
    "passion or impulse? If the norms of rational behaviour are not followed by "
    "people in their actual behaviour, how can we seek the same answer to two "
    "rather different questions: what would be rational for a person to do? And "
    "what would the person actually do? Shouldn't the economists who make such "
    "double use of maximisation — whether through explicit reasoning (ii) by "
    "implicit presumption — be invited to apply their minds to this?\n\n"
    "A number of economists have indeed paid attention to systematic departures "
    "from rationality in actual choices made by people. One argument that has "
    "been invoked, in a line of reasoning proposed by Herbert Simon, goes by the "
    "name of bounded rationality. It concerns the possibility that people may "
    "not, in all cases, look for fully (iii) choices because of their inability "
    "to be sufficiently focussed. There is considerable evidence, powerfully "
    "presented, for example, (iv) Kahneman, Slovic and Tversky, that people may "
    "fail to understand adequately the nature of the uncertainty."
)

CRITICISM = (
    "Literary criticism does not necessarily have to choose between textual or "
    "verbal and contextual study. The distinction between the two types of "
    "linguistic meaning is seen at two levels, formal and textual. Formal meaning "
    "in poetry is the level at which stylistic patterns occur but these are not "
    "restricted to mere form.\n\n"
    "Panini discusses, in a few sutras scattered over his works, the influence of "
    "the concept of language in various spheres of suffixes, primary and "
    "secondary derivatives and compounds. Poetics is also indebted to grammar for "
    "the terms 'Jati' (genus), 'Kriya' (action), 'Guna' (quality) and 'Dravya' "
    "(individual/substance) which it uses in connection with certain poetic "
    "figures or while dealing with the expressive function of words.\n\n"
    "Literary criticism, in the Sanskrit tradition, has been understood to be a "
    "sastra by which is meant any systematic, well-formulated body of knowledge. "
    "A 'sastraic' exposition is supposed to involve inquiry into the nature of "
    "substance, nature of language and the validity of critical statements. Thus, "
    "a basic understanding of the grammatical and philosophical issues is a "
    "prerequisite for the understanding of critical questions."
)

THINKERS = (
    "All great thinkers live and move on a high plane of thought. It is only "
    "there they can breathe freely. It is only in contact with spirits like "
    "themselves they can live harmoniously and attain that serenity which comes "
    "from ideal companionship. I have always thought that the strongest argument "
    "in favour of the Baconian theory was, that no man, however indubitable his "
    "genius, could have written the plays and sonnets that have come down to us "
    "under Shakespeare's name who had not the liberal education of Bacon. How "
    "this habit of intercourse with the gods makes one impatient of mere men. The "
    "magnificent ideals that have ever haunted the human mind, and given us our "
    "highest proofs of a future immortality by reason of the impossibility of "
    "their fulfillment here, are splintered into atoms by contact with life's "
    "realities. Hence comes our sublime discontent. It may be spiritual or "
    "intellectual pride that is engendered on the high plane of intellectual "
    "life. But whatever it is, it becomes inevitable. A habitual meditation on "
    "the vast problems that underline human life, and are knit into human "
    "destinies. It is easy to understand, therefore, why such thinkers fly to the "
    "solitude of their own thoughts, or the silent companionship of the "
    "immortals; and if they care to present their views in prose or verse to the "
    "world, that these views take a sombre and melancholy setting from \"the pale "
    "cast of thought\" in which they were engendered."
)

VA = [
    dict(id="jip24-va-01", topic="Punctuation",
         prompt="Pick the most appropriate punctuation mark for the following "
                "sentence:\n\"There goes the bell ___\"",
         options=["(.) full stop", "(?) question mark", "(!) exclamation mark",
                  "(:) colon"], answer=2,
         explanation="The sentence announces something happening just now, with "
                     "the suddenness a bell ringing carries. That is what an "
                     "exclamation mark marks; a full stop would flatten it, there "
                     "is nothing being asked and nothing to introduce."),
    dict(id="jip24-va-02", topic="Tenses",
         prompt="Choose the option which best replaces the underlined phrase in "
                "the following sentence.\n\"In a few minutes' time, when the "
                "clock strikes six I would be waiting here for an hour.\"",
         options=["Shall be waiting on", "Shall have been waiting", "Shall wait",
                  "No improvement"], answer=1,
         explanation="The waiting ends at a point in the future — six o'clock — "
                     "and by then it will have gone on for an hour, which is the "
                     "future perfect continuous: shall have been waiting. 'I would "
                     "be waiting' is conditional, and 'shall wait' says nothing "
                     "about the hour already spent."),
    dict(id="jip24-va-03", topic="Synonym",
         prompt="Which of the following is the synonym of the term "
                "\"HACKNEYED\"?",
         options=["Important", "Horrible", "Clichéd", "Heightened"], answer=2,
         explanation="Hackneyed describes something worn out by overuse, which is "
                     "exactly what clichéd means. Importance, horror and height "
                     "have nothing to do with how often a phrase has been used."),
    dict(id="jip24-va-04", topic="Direct & Indirect",
         prompt="Out of the given options, pick the one which best expresses the "
                "following sentence in indirect speech.\nThe coach said, \"Well "
                "done! You have made me proud.\"",
         options=["The coach applauded and said that he has made him proud.",
                  "The coach applauds and says well done that he had made him "
                  "proud.",
                  "The coach applauded and says well done and that he has made "
                  "him proud.",
                  "The coach applauded and said that he had made him proud."],
         answer=3,
         explanation="An exclamation of praise becomes 'applauded', the reporting "
                     "verb stays in the past, and the present perfect 'have made' "
                     "steps back to the past perfect 'had made'. Only the last "
                     "option keeps all three straight; the others leave a present "
                     "tense inside a past report."),
    dict(id="jip24-va-05", topic="Active & Passive",
         prompt="Pick the active voice of the following sentence:\n\"The "
                "national anthem is being sung by the players.\"",
         options=["The players were singing the national anthem.",
                  "The players are singing the national anthem.",
                  "The players sing the national anthem.",
                  "The players have sung the national anthem."], answer=1,
         explanation="'Is being sung' is present continuous passive, so its active "
                     "form is present continuous: are singing. 'Were singing' "
                     "shifts the tense to the past, and the simple present and "
                     "present perfect change the aspect."),
    dict(id="jip24-va-06", topic="Idioms",
         prompt="The idiom \"a gentleman at large\" means:",
         options=["a man in the crowd", "a man without a job",
                  "a man who runs around", "a man who is generous"], answer=1,
         explanation="'At large' here means unattached to any particular post or "
                     "employment, so a gentleman at large is a man with no job — "
                     "not a generous man and not one simply moving about."),
    dict(id="jip24-va-07", topic="Subject Verb Agreement",
         prompt="Pick the correct option to complete the following sentence:\n"
                "\"All the students and teachers ______ this book.\"",
         options=["likes", "like", "liking", "are like"], answer=1,
         explanation="Two plural nouns joined by 'and' make a plural subject, so "
                     "the verb takes its plural form: the students and teachers "
                     "like this book. 'Likes' would need a singular subject, "
                     "'liking' is not a finite verb, and 'are like' changes the "
                     "meaning to a comparison."),
    dict(id="jip24-va-08", topic="Phrases",
         prompt="Which of the following options is the correct meaning of the "
                "underlined phrase in the following sentence?\n\"Should spending "
                "on the arts be met out of the public purse?\"",
         options=["From the sum collected from public donation.",
                  "From the purse of the art enthusiasts.",
                  "From the money meant to be distributed to the poor and needy.",
                  "From the government money."], answer=3,
         explanation="'The public purse' is the money the public holds "
                     "collectively, which is to say the government's funds — the "
                     "taxpayer's money spent by the state. It is not a donation "
                     "collection and not a welfare fund."),
    dict(id="jip24-va-09", topic="Phrases",
         prompt="Pick the odd one out from the following options.",
         options=["Plan for", "Plan on", "Plan out", "Plan in"], answer=3,
         explanation="'Plan for', 'plan on' and 'plan out' are all established "
                     "phrasal uses — preparing for something, intending "
                     "something, and mapping something out in detail. 'Plan in' "
                     "is not a phrasal verb with a meaning of its own."),
    dict(id="jip24-va-10", topic="One Word Substitution",
         prompt="Pick the best substitute for the following expression:\n\"One "
                "who does not care for literature or art\".",
         options=["Dictator", "Hypocrite", "Philistine", "Primitive"], answer=2,
         explanation="A philistine is a person indifferent or hostile to culture "
                     "and the arts, which is the expression word for word. A "
                     "hypocrite pretends to virtues he lacks, a dictator rules "
                     "absolutely, and primitive describes an early stage of "
                     "development."),
    dict(id="jip24-va-11", topic="Active & Passive",
         prompt="Pick the passive equivalent of the following sentence:\n\"The "
                "taxi will drop you at the airport.\"",
         options=["The taxi at the airport will be dropping you.",
                  "Dropping you at the airport will be done by the taxi.",
                  "The taxi is dropping you at the airport.",
                  "You will be dropped at the airport by the taxi."], answer=3,
         explanation="The object 'you' becomes the subject, the future 'will drop' "
                     "becomes 'will be dropped', and the doer follows in a "
                     "by-phrase: you will be dropped at the airport by the taxi. "
                     "The third option also loses the future tense."),
    dict(id="jip24-va-12", topic="Phrases",
         prompt="Pick the correct meaning of the phrase \"ULTRA VIRES\".",
         options=["Internet virus", "Contagious disease", "Within authority",
                  "Beyond jurisdiction"], answer=3,
         explanation="Ultra vires is Latin for 'beyond the powers'. In law it "
                     "describes an act done outside the authority a body has been "
                     "given, which is the opposite of 'within authority'."),
    dict(id="jip24-va-13", topic="Spelling",
         prompt="Pick the word with the correct spelling.",
         options=["Dicease", "Desease", "Discease", "Disease"], answer=3,
         explanation="The word is spelt d-i-s-e-a-s-e: the prefix dis- plus ease, "
                     "a lack of ease. The other three insert an extra c or drop "
                     "the i."),
    dict(id="jip24-va-14", topic="Antonym",
         prompt="Pick the correct antonym of the term \"DILATE\".",
         options=["Dilute", "Differentiate", "Contract", "Expand"], answer=2,
         explanation="To dilate is to widen or enlarge, so its opposite is to "
                     "contract — to narrow or shrink. 'Expand' is a synonym, "
                     "'dilute' is to weaken by adding liquid, and 'differentiate' "
                     "is to distinguish."),
    dict(id="jip24-va-15", topic="Tenses",
         prompt="Choose the option which best replaces the underlined phrase.\n"
                "When Dr. Sapra came to the school in 1995, Dr. Anand had already "
                "been teaching there since five years.",
         options=["have already been teaching there for five years",
                  "had already been teaching there for five years",
                  "has already been teaching there since five years",
                  "No improvement"], answer=1,
         explanation="Two things are wrong with the phrase as printed: a period "
                     "of time takes 'for' rather than 'since', and the earlier of "
                     "two past actions stays in the past perfect. 'For five "
                     "years' with 'had been teaching' fixes both; the first and "
                     "third options put a present tense into a past sequence, and "
                     "the third keeps 'since'."),
    dict(id="jip24-va-16", topic="Grammatical Error",
         prompt="Identify the error in the sentence given below having three "
                "components marked as (i), (ii), and (iii):\n(i) I was "
                "disappointed (ii) when I came for seeing you last evening (iii) "
                "but could not find you at home.",
         options=["(i)", "(ii)", "(iii)", "(ii) and (iii)"], answer=1,
         explanation="'Came for seeing' is not English: purpose takes the "
                     "infinitive, so it is 'came to see you'. The first and third "
                     "parts read correctly as they stand."),
    dict(id="jip24-va-17", topic="Reading Comprehension",
         passage=BOUNDED_RATIONALITY,
         prompt="Pick the most appropriate word to fill (iii) in the given "
                "passage.",
         options=["rational", "rationale", "rationally", "rationality"],
         answer=0,
         explanation="The blank sits between 'fully' and the noun 'choices', so it "
                     "needs an adjective, and the adjective from the family is "
                     "'rational': fully rational choices. 'Rationale' is a noun "
                     "meaning a set of reasons, 'rationally' is the adverb and "
                     "'rationality' the abstract noun."),
    dict(id="jip24-va-18", topic="Reading Comprehension",
         passage=BOUNDED_RATIONALITY,
         prompt="Pick the most appropriate word to fill (ii) in the given "
                "passage.",
         options=["and", "or", "along", "instead"], answer=1,
         explanation="The sentence contrasts two ways economists use "
                     "maximisation — 'whether through explicit reasoning ... by "
                     "implicit presumption'. The 'whether' pairs with 'or', which "
                     "presents the two as alternatives; 'and' would claim both at "
                     "once."),
    dict(id="jip24-va-19", topic="Reading Comprehension",
         passage=BOUNDED_RATIONALITY,
         prompt="Pick the most appropriate word to fill (i) in the given passage.",
         options=["invariable", "invariably", "invariabily", "invariability"],
         answer=1,
         explanation="The blank modifies the verb 'guided' — are people always "
                     "guided by reason — so it must be the adverb 'invariably'. "
                     "'Invariable' is the adjective, 'invariability' the noun, "
                     "and 'invariabily' is not a spelling."),
    dict(id="jip24-va-20", topic="Reading Comprehension",
         passage=BOUNDED_RATIONALITY,
         prompt="Pick the most appropriate word to fill (iv) in the given "
                "passage.",
         options=["with", "by", "at", "up"], answer=1,
         explanation="The evidence is 'presented ... Kahneman, Slovic and "
                     "Tversky', that is, presented by those three authors, so the "
                     "preposition naming the agents is 'by'."),
    dict(id="jip24-va-21", topic="Reading Comprehension", passage=CRITICISM,
         prompt="Which inquiries are undertaken in 'Sastraic' expositions?\n"
                "(A) Mainly primary and secondary derivatives of compounds\n"
                "(B) Nature of substance\n(C) Stylistic patterns\n"
                "(D) Nature of language\n(E) Validity of critical statements\n"
                "Choose the most appropriate answer from the options given below:",
         options=["(D) and (E) only", "(B), (A), (C) and (D) only",
                  "(B), (D) and (E) only", "(B) and (C) only"], answer=2,
         explanation="The passage names the three inquiries of a sastraic "
                     "exposition outright: 'inquiry into the nature of substance, "
                     "nature of language and the validity of critical statements'. "
                     "Derivatives belong to Panini's grammar and stylistic "
                     "patterns to formal meaning in poetry, so (A) and (C) are "
                     "drawn from elsewhere in the passage."),
    dict(id="jip24-va-22", topic="Reading Comprehension", passage=CRITICISM,
         prompt="As per the passage, which of the following was primarily "
                "discussed by Panini?",
         options=["Terms like 'jati', 'kriya', 'guna' and 'dravya'",
                  "Impact of language on derivative words",
                  "Philosophical issues", "Critical questions"], answer=1,
         explanation="Panini, the passage says, discussed 'the influence of the "
                     "concept of language in various spheres of suffixes, primary "
                     "and secondary derivatives and compounds' — the effect of "
                     "language on derivative words. The four terms are what "
                     "poetics borrowed from grammar, not Panini's subject."),
    dict(id="jip24-va-23", topic="Reading Comprehension", passage=CRITICISM,
         prompt="Which of the following statements are true about the given "
                "passage?\n(A) Literary criticism must use either textual or "
                "contextual study.\n(B) Formal and textual are two levels and "
                "help in ascertaining linguistic meaning.\n(C) Critical "
                "questions cannot be understood without a philosophical and "
                "grammatical understanding.\n(D) Panini has written in a compact "
                "format of Sutras.\n(E) Sanskrit has a tradition of literary "
                "criticism for a long time.\nChoose the most appropriate answer "
                "from the options given below:",
         options=["(A) and (E) only", "(C), (D) and (B) only",
                  "(C) and (B) only", "(B), (C) and (E) only"], answer=3,
         explanation="(A) is the reverse of the passage's opening, which says "
                     "criticism need not choose between the two. (D) reads more "
                     "into 'a few sutras scattered over his works' than the "
                     "passage says: scattered sutras are not a compact format. "
                     "(B) is the passage's second sentence, (C) its last, and (E) "
                     "follows from criticism being a long-established sastra in "
                     "the Sanskrit tradition."),
    dict(id="jip24-va-24", topic="Reading Comprehension", passage=CRITICISM,
         prompt="Which word in the passage is close in meaning to 'being logical "
                "and true'?",
         options=["Inquiry", "Formulated", "Compound", "Validity"], answer=3,
         explanation="Validity is the quality of being logically sound and true, "
                     "and the passage uses it of critical statements — a claim's "
                     "validity is what makes it hold. An inquiry is a "
                     "questioning, and 'formulated' and 'compound' say nothing "
                     "about truth."),
    dict(id="jip24-va-25", topic="Reading Comprehension", passage=THINKERS,
         prompt="According to the author, why do the great thinkers need to "
                "attain and remain at a high plane of thought?\n(A) Because they "
                "want to enjoy harmony and serenity from ideal companionship.\n"
                "(B) Because the experience of greatness makes them impatient of "
                "being ordinary men.\n(C) Because the high plane of intellectual "
                "life instills a spiritual and intellectual pride in them.\n"
                "(D) Because they are apathetic to commoners and solely eager to "
                "attain lofty ideals.\nChoose the most appropriate answer from "
                "the options given below:",
         options=["(A), (B) and (C) only", "(B), (C) and (D) only",
                  "(A), (C) and (D) only", "(A), (B), (C) and (D)"], answer=0,
         explanation="Each of (A), (B) and (C) is said in the passage: serenity "
                     "from ideal companionship, the impatience with 'mere men' "
                     "that intercourse with the gods brings, and the spiritual or "
                     "intellectual pride engendered on that plane. (D) is not "
                     "there — the author describes a preference for high company, "
                     "never an apathy towards ordinary people."),
    dict(id="jip24-va-26", topic="Reading Comprehension", passage=THINKERS,
         prompt="What does the phrase \"THE PALE CAST OF THOUGHT\" mean?",
         options=["State of mind during sickness",
                  "Sudden and quick flash of thoughts",
                  "Unhappy and disillusioned state of mind",
                  "Serious and prolonged thinking"], answer=3,
         explanation="The phrase comes from Hamlet, where the 'pale cast of "
                     "thought' is the pallor that sustained thinking gives to "
                     "resolution. In the passage it names the thinking itself: the "
                     "views are engendered by a habitual meditation and take their "
                     "sombre setting from it, which is serious and prolonged "
                     "thought. Sickness and sudden flashes are the phrase read "
                     "literally; one reproduction of this paper keys the "
                     "melancholy reading instead."),
    dict(id="jip24-va-27", topic="Reading Comprehension", passage=THINKERS,
         prompt="Given below are two statements: One is labelled as Assertion (A) "
                "and the other as Reason (R).\nAssertion (A): The passage "
                "presents a rationale behind the great writers' flight to the "
                "solitude of their thoughts and silent companionship of "
                "immortals.\nReason (R): They do so because they are melancholic "
                "and naturally averse to ordinary humanity and disgust of "
                "unregenerated masses.",
         options=["Both Assertion (A) and Reason (R) are correct and Reason (R) "
                  "is the correct explanation of Assertion (A)",
                  "Both Assertion (A) and Reason (R) are correct but Reason (R) "
                  "is NOT the correct explanation of Assertion (A)",
                  "(A) is correct but (R) is not correct",
                  "(A) is not correct but (R) is correct"], answer=2,
         explanation="The assertion holds: the passage does explain why such "
                     "thinkers withdraw. The reason does not — the passage speaks "
                     "of a preference for ideal companionship and of discontent on "
                     "the intellectual plane, never of disgust at 'unregenerated "
                     "masses', which is a hostility the author does not attribute "
                     "to them. So (A) is correct and (R) is not."),
    dict(id="jip24-va-28", topic="Reading Comprehension", passage=THINKERS,
         prompt="Given below are two statements:\nStatement I: The author upholds "
                "the Baconian theory because, according to him, despite being a "
                "genius, Shakespeare could not write the plays and sonnets that "
                "have come down to us under his name.\nStatement II: He holds "
                "that Bacon was more resourceful than Shakespeare because he had "
                "the liberal education.",
         options=["Both Statement I and Statement II are correct",
                  "Both Statement I and Statement II are incorrect",
                  "Statement I is correct but Statement II is incorrect",
                  "Statement I is incorrect but Statement II is correct"],
         answer=0,
         explanation="The passage gives both at once: the strongest argument for "
                     "the Baconian theory is that 'no man, however indubitable "
                     "his genius' — Shakespeare included — could have written "
                     "these plays 'who had not the liberal education of Bacon'. "
                     "Bacon's education is exactly what is held to make him the "
                     "better-furnished author of the two."),
    dict(id="jip24-va-29", topic="Parts of Speech",
         prompt="Match List I with II and choose the correct answer from the "
                "options given below.",
         options=["(A) - (I), (B) - (II), (C) - (III), (D) - (IV)",
                  "(A) - (II), (B) - (III), (C) - (IV), (D) - (I)",
                  "(A) - (III), (B) - (IV), (C) - (I), (D) - (II)",
                  "(A) - (IV), (B) - (III), (C) - (II), (D) - (I)"], answer=3,
         explanation="In 'All men are mortal' the underlined 'all' qualifies the "
                     "noun men, so it is an adjective. In 'He was all alone' it "
                     "modifies the adjective alone, so it is an adverb. In 'All "
                     "spoke in his favour' it stands in for the people speaking, "
                     "which makes it a pronoun. In 'He lost his all' it is the "
                     "thing lost, a noun."),
    dict(id="jip24-va-30", topic="Parajumbles",
         prompt="Out of the options given below, select the most logical order of "
                "the sentences to form a coherent paragraph.\n(A) For that we "
                "need people who possess not only high skills but high values as "
                "well.\n(B) So the need of the hour is not only skill-based "
                "education but also value-inspired and value-based education.\n"
                "(C) When we talk of investing in education, a question arises as "
                "to what kind of education needs to be given to the "
                "youngsters.\n(D) Our aim is to evolve not only an affluent "
                "society, but an egalitarian, just, humane and compassionate "
                "society.\nChoose the correct answer from the options given "
                "below:",
         options=["(D), (A), (C), (B)", "(A), (C), (B), (D)",
                  "(C), (B), (D), (A)", "(C), (D), (A), (B)"], answer=3,
         explanation="(C) raises the question — what kind of education — and "
                     "opens. (D) supplies the aim, since it is the society we "
                     "want that dictates the answer. (A)'s 'For that' points "
                     "straight back at that aim, and (B)'s 'So the need of the "
                     "hour is' draws the conclusion from the people (A) says we "
                     "need. (B) cannot come before (D), because the point it "
                     "concludes has not yet been made."),
    dict(id="jip24-va-31", topic="Tenses",
         prompt="Match List I with II and choose the correct answer from the "
                "options given below.",
         options=["(A) - (I), (B) - (II), (C) - (III), (D) - (IV)",
                  "(A) - (II), (B) - (III), (C) - (IV), (D) - (I)",
                  "(A) - (II), (B) - (IV), (C) - (I), (D) - (III)",
                  "(A) - (IV), (B) - (III), (C) - (II), (D) - (I)"], answer=2,
         explanation="'I shall speak' is the simple future; 'I shall have spoken' "
                     "is the future perfect, the action complete by a future "
                     "point; 'I shall have been speaking' is the future perfect "
                     "continuous, the action running up to that point; 'I shall be "
                     "speaking' is the future continuous, in progress at that "
                     "point."),
    dict(id="jip24-va-32", topic="Parajumbles",
         prompt="In the following question, a sentence is divided into four parts "
                "(A, B, C and D). Rearrange it in the proper sequence in order to "
                "make a meaningful sentence.\n(A) that is closely related to the "
                "peach tree\n(B) almonds are commonly called nuts\n(C) but they "
                "are actually seeds\n(D) and they come from a tree\nChoose the "
                "correct answer from the options given below:",
         options=["(A), (B), (C), (D)", "(B), (C), (D), (A)",
                  "(C), (D), (A), (B)", "(D), (A), (B), (C)"], answer=1,
         explanation="(B) opens by naming the subject and the name used for it. "
                     "(C) turns on 'but' against 'called' — commonly called nuts, "
                     "but actually seeds. (D) adds where they come from, and (A) "
                     "attaches to 'a tree' and is the only part that can close the "
                     "sentence: almonds are commonly called nuts, but they are "
                     "actually seeds, and they come from a tree that is closely "
                     "related to the peach tree."),
    dict(id="jip24-va-33", topic="Idioms",
         prompt="Match List I with II and choose the correct answer from the "
                "options given below.",
         options=["(A) - (I), (B) - (II), (C) - (III), (D) - (IV)",
                  "(A) - (II), (B) - (III), (C) - (IV), (D) - (I)",
                  "(A) - (III), (B) - (IV), (C) - (I), (D) - (II)",
                  "(A) - (IV), (B) - (III), (C) - (II), (D) - (I)"], answer=3,
         explanation="'Up for grabs' means available for anyone interested; 'make "
                     "hay while the sun shines' means to use opportunities while "
                     "they last; 'go haywire' means to become out of control; and "
                     "'get off lightly' means to be punished less severely than "
                     "expected."),
    dict(id="jip24-va-34", topic="Grammatical Error",
         prompt="Pick the part of the sentence with grammatical "
                "mistakes/errors.\n(A) The economist were of the opinion\n"
                "(B) that the government should give longer times to farmers\n"
                "(C) to pay the loan instead of waiving the entire farm loan\n"
                "(D) as doing so is not good for credit culture",
         options=["(A) and (B) only", "(A) and (C) only", "(B) and (C) only",
                  "(C) and (D) only"], answer=0,
         explanation="(A) pairs a singular subject with a plural verb: it should "
                     "be 'The economists were', or 'The economist was'. (B) counts "
                     "time, which is uncountable here: 'longer time to farmers'. "
                     "(C) and (D) read correctly — to pay the loan rather than "
                     "waive it, because waiving is bad for credit culture."),
]

ITEMS = {"qa": QA, "lr": LR, "varc": VA}
