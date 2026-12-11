"""JIPMAT 2025, question by question.

Source: afterboards' public JIPMAT 2025 pages, section by section -- the same
source the 2024 paper here was built from -- read against Career Launcher's
reproduction of the same paper wherever the two overlap.

Shape: 100 questions in 150 minutes, three sections of 33 / 33 / 34, all MCQ,
+4 correct and -1 wrong, one shared timer and free movement between sections.
JIPMAT is conducted by NTA and its papers are published, so this is the real
paper and not a reconstruction of its pattern.

The source renders mathematics as LaTeX and prints it twice over, so every
stem here was rebuilt into plain notation and every key re-derived from the
rebuilt stem. The working beside each question is the proof that the rebuild
is faithful, and the two independent reproductions were compared key by key:
where they differ, the question says so.

What the paper prints as a picture, and what is done about it:

  * The student bar chart behind LR-27 to LR-29 is drawn as the table of the
    five cities' appeared and qualified counts. The chart's labels name the
    cities Kolkata, Delhi, Mumbai, Chennai and Bengaluru, and its five pairs of
    bars are exactly the ten counts the three solutions use.
  * The expenditure pie chart behind LR-30 and LR-31 is drawn from the six
    degrees, which close at 360 and reproduce both keys.
  * The faculties table behind LR-32 and LR-33 is printed in full.
  * The three matching lists (LR-06, LR-08, LR-13) and the three in the verbal
    section (VA-32, VA-33, VA-34) are drawn as the two columns the question is
    asked to pair.

Eight questions are shown and not scored, because the paper asks about a picture
it prints and never describes in words: LR-02 (count the squares and rectangles
in a figure), LR-07 (four views of a dice), LR-06 and LR-13 (whose LIST-I is four
pictures), LR-18, LR-19 and LR-22 (a mirror image, a series of figures and a
water image) and LR-24 (a set diagram). Each says so on itself and the total
excludes it.

One key is the paper's own where the two reproductions disagree: VA-01, where
the paper prints "We have to win this trophy" and one reproduction keys the
backshifted "had" while the other keeps "have". The question's working says
which reading is kept and why.
"""

PAPER = {
    "id": "jipmat-py-2025",
    "title": "JIPMAT 2025",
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
        ("varc", "VARC", "Verbal Ability & Reading Comprehension", "mcq", 34, 50),
    ],
    "notes": [
        "The paper as it was set on 26 April 2025: 100 questions in 150 "
        "minutes, split 33 Quantitative Aptitude, 33 Logical Reasoning and 34 "
        "Verbal Ability.",
        "+4 for a correct answer and −1 for a wrong one, on every section.",
        "One shared 150-minute timer and free movement between sections; there "
        "is no sectional lock.",
        "The bar chart and the pie chart the paper prints as pictures are drawn "
        "here: the five cities' appeared-and-qualified counts, and the "
        "expenditure pie whose six sectors close at 360 degrees.",
        "FOUR QUESTIONS ARE NOT SCORED, and each says why on the question: "
        "LR-02 is a figure to count squares in, LR-18 and LR-22 are a mirror "
        "image and a water image, and LR-19 is a series of figures. Four that "
        "used to be here are scored now: LR-07s four views of a die are "
        "transcribed and drawn, LR-24s set diagram is drawn with its numbers, "
        "LR-13s LIST-II is described in words -- two separate circles inside a "
        "third, and so on -- since that is what its own solution does with the "
        "pictures, and LR-06s four figures are printed as the rows of numbers "
        "its solution works them out from. Each unscoreable question is printed "
        "because it was asked, and the total is stated out of what can be "
        "scored rather than 400.",
        "JIPMAT is conducted by NTA and its papers are published, so this is "
        "the real paper rather than a reconstruction of its pattern.",
    ],
}

ITEMS = {}

QA = [
    dict(id="jip25-qa-01", topic="Linear Equations",
         prompt="The value of 999 1/7 + 999 2/7 + 999 3/7 + 999 4/7 + 999 5/7 "
                "+ 999 6/7 is equal to",
         options=["5997", "5979", "5994", "2997"], answer=0,
         explanation="Pair each 999 with the fraction beside it. The six 999s "
                     "give 6 x 999 = 5994, and the six sevenths give "
                     "(1+2+3+4+5+6)/7 = 21/7 = 3. So the total is 5994 + 3 = "
                     "5997."),
    dict(id="jip25-qa-02", topic="Probability",
         prompt="A speaks truth in 75% cases and B in 80% of the cases. In what "
                "percentage of cases are they likely to contradict each other, "
                "in narrating the same incident?",
         options=["5%", "15%", "35%", "45%"], answer=2,
         explanation="They contradict each other when exactly one of them tells "
                     "the truth. A true and B false is 0.75 x 0.20 = 0.15, and A "
                     "false and B true is 0.25 x 0.80 = 0.20. Together that is "
                     "0.35, or 35%."),
    dict(id="jip25-qa-03", topic="Quadratic Equations",
         prompt="Amit and Alok attempted to solve a quadratic equation. Amit "
                "made a mistake in writing down the constant term and ended up "
                "with roots (4, 3). Alok made a mistake in writing down "
                "coefficient of x to get roots (3, 2). The correct roots of the "
                "equation are",
         options=["−4, −3", "6, 1", "4, 3", "−6, −1"], answer=1,
         explanation="A wrong constant term leaves the sum of the roots right: "
                     "the true sum is 4 + 3 = 7. A wrong coefficient of x leaves "
                     "the product right: the true product is 3 x 2 = 6. The "
                     "roots are the pair that add to 7 and multiply to 6, which "
                     "is 6 and 1."),
    dict(id="jip25-qa-04", topic="Permutation & Combination",
         prompt="How many three-digit even numbers can be formed using the "
                "digits 1, 2, 3, 4 and 5, when repetition of digits is not "
                "allowed?",
         options=["36", "30", "24", "12"], answer=2,
         explanation="The number must end in an even digit, and only 2 and 4 "
                     "are available, so there are 2 choices for the units place. "
                     "The tens place then takes any of the remaining 4 digits and "
                     "the hundreds place any of the remaining 3: 2 x 4 x 3 = 24."),
    dict(id="jip25-qa-05", topic="Quadrilaterals",
         prompt="From the four corners of a rectangular sheet of dimensions "
                "25 cm by 20 cm, a square of side 2 cm is cut off from each "
                "corner and a box is made. The volume of the box is",
         options=["828 cm³", "672 cm³", "500 cm³", "1000 cm³"], answer=1,
         explanation="Cutting a 2 cm square from each corner leaves a box whose "
                     "height is the 2 cm folded up, and whose base is shortened "
                     "by 2 cm at both ends in each direction: 25 - 4 = 21 by "
                     "20 - 4 = 16. The volume is 21 x 16 x 2 = 672 cm³."),
    dict(id="jip25-qa-06", topic="Divisibility Rules",
         prompt="2¹²² + 4⁶² + 8⁴² + 4⁶⁴ + 2¹³⁰ is divisible by which one of the "
                "following integers?",
         options=["3", "5", "7", "11"], answer=3,
         explanation="Write everything as a power of 2: 4⁶² = 2¹²⁴, 8⁴² = 2¹²⁶, "
                     "4⁶⁴ = 2¹²⁸. The sum is 2¹²²(1 + 2² + 2⁴ + 2⁶ + 2⁸) = "
                     "2¹²²(1 + 4 + 16 + 64 + 256) = 2¹²² x 341. Now 341 = 11 x 31, "
                     "so 11 divides the sum. It is even, so 3 and 5 do not divide "
                     "it, and 341 is not a multiple of 7."),
    dict(id="jip25-qa-07", topic="Polygons",
         prompt="The cost of fencing of an equilateral triangular park and a "
                "square park is the same. If the area of the triangular park is "
                "16√3 m², then the length of the diagonal of the square park is",
         options=["6√3 m", "8√3 m", "8√2 m", "6√2 m"], answer=3,
         explanation="For an equilateral triangle the area is (√3/4)a², so "
                     "16√3 = (√3/4)a² gives a² = 64 and a = 8, and the perimeter "
                     "is 24 m. Equal fencing means the square also has perimeter "
                     "24, so its side is 6 and its diagonal is 6√2 m."),
    dict(id="jip25-qa-08", topic="Simple & Compound Interest",
         prompt="The difference between compound and simple interests on a "
                "certain sum of money at the interest rate of 10% per annum for "
                "1 1/2 years is ₹183, when the interest is compounded "
                "semi-annually. Then the sum of money is",
         options=["₹ 22,000", "₹ 24,000", "₹ 26,000", "₹ 28,000"], answer=1,
         explanation="At 10% a year a half-year earns 5%. Simple interest over "
                     "three half-years is 15% of the sum. Compound interest at 5% "
                     "compounded half-yearly is 1.05³ - 1 = 0.157625 of it. The "
                     "difference is 0.007625 of the sum, which is ₹183, so the sum "
                     "is 183 / 0.007625 = ₹24,000."),
    dict(id="jip25-qa-09", topic="Indices",
         prompt="Which of the following statements is/are correct?\n"
                "A. If 2ˣ = 3ʸ = 6⁻ᶻ, then 1/x + 1/y + 1/z = 0\n"
                "B. (243)⁰·¹⁶ x (9)⁰·¹ = 0.3\n"
                "C. If 3.105 x 10 to the power P = 0.00239 + 0.000715, then P = −3",
         options=["B only", "B and C only", "A and B only", "A and C only"],
         answer=3,
         explanation="A is true: write 2ˣ = 3ʸ = 6⁻ᶻ = k. Then 2 = k to the "
                     "power 1/x and 3 = k to the power 1/y, so 6 = 2 x 3 = k to "
                     "the power (1/x + 1/y); but 6 = k to the power −1/z, so "
                     "1/x + 1/y = −1/z, which is the statement. B is false: "
                     "243 to the power 0.16 is 3 to the power 0.8 and 9 to the "
                     "power 0.1 is 3 to the power 0.2, so the product is 3, not "
                     "0.3. C is true: the right side is 0.003105, which is "
                     "3.105 x 10⁻³, so P = −3."),
    dict(id="jip25-qa-10", topic="Averages",
         prompt="A car owner buys petrol at the rate ₹17, ₹19 and ₹20 per litre, "
                "respectively, for three consecutive years. Compute the average "
                "cost per litre, if he spends ₹6,460 per year for the three "
                "consecutive years.",
         options=["₹ 18.49", "₹ 18.58", "₹ 19.20", "₹ 21.66"], answer=1,
         explanation="Equal money is spent each year, so the average price is the "
                     "harmonic mean of the three prices, not their arithmetic "
                     "mean. Total money is 3 x 6460 = ₹19,380 and the litres "
                     "bought are 6460/17 + 6460/19 + 6460/20 = 380 + 340 + 323 = "
                     "1043. The average is 19380 / 1043 = ₹18.58."),
    dict(id="jip25-qa-11", topic="Simple & Compound Interest",
         prompt="In 4 years, an amount of ₹6,000 becomes ₹8,000 at a certain rate "
                "of simple interest. In what time at the same simple interest "
                "rate will an amount of ₹525 become ₹700?",
         options=["2 years", "3 years", "4 years", "5 years"], answer=2,
         explanation="The first sum gains ₹2,000 on ₹6,000 in 4 years, which is "
                     "a third of the principal in 4 years, or a twelfth a year. "
                     "The second sum gains ₹175 on ₹525, which is a third of it. "
                     "The same rate therefore takes the same 4 years."),
    dict(id="jip25-qa-12", topic="Fractions",
         prompt="After adding 5 to both numerator and denominator of the "
                "following fractions, arrange them in ascending order of the "
                "magnitude of change in their values.\n"
                "A. 2/3\nB. 3/4\nC. 4/5\nD. 5/6",
         options=["D<C<A<B", "D<A<B<C", "D<C<B<A", "A<D<B<C"], answer=2,
         explanation="The change is 5/(d(d+5)) for a fraction with denominator "
                     "d, so it shrinks as d grows: 2/3 + 5/5 = 7/8, a change of "
                     "0.2083; 3/4 + 5/5 = 8/9, a change of 0.1389; 4/5 + 5/5 = "
                     "9/10, a change of 0.1; 5/6 + 5/5 = 10/11, a change of "
                     "0.0758. Ascending order of change is D, C, B, A."),
    dict(id="jip25-qa-13", topic="Profit, Loss & Discount",
         prompt="Selling price of a glass is ₹1,965 and loss percent is 25%. If "
                "its selling price is ₹3,013, then what will be profit percent?",
         options=["13%", "10.4%", "15%", "20%"], answer=2,
         explanation="A 25% loss means the selling price is 75% of cost, so the "
                     "cost is 1965 / 0.75 = ₹2,620. Selling at ₹3,013 then gains "
                     "3013 - 2620 = ₹393, which on ₹2,620 is 15%."),
    dict(id="jip25-qa-14", topic="Solids",
         prompt="Consider the following statements, which of them is/are "
                "correct?\n"
                "A. If the height of a cylinder is doubled, the area of curved "
                "surface is doubled.\n"
                "B. If the radius of a hemispherical solid is doubled, its total "
                "surface area becomes fourfold.\n"
                "C. If a hemisphere and a cone have equal bases and equal "
                "heights, then the ratio of curved surface areas is √2 : 1.",
         options=["B and C only", "A and C only", "A and B only",
                  "A, B and C"], answer=3,
         explanation="A is true: the curved surface of a cylinder is 2πrh, "
                     "linear in h. B is true: the total surface of a hemisphere "
                     "is 3πr², so doubling r multiplies it by 4. C is true: with "
                     "equal base radius r and height r, the cone's slant is r√2, "
                     "so the curved areas are 2πr² for the hemisphere and πr·r√2 "
                     "for the cone, a ratio of 2 : √2 = √2 : 1. All three hold."),
    dict(id="jip25-qa-15", topic="Identities",
         prompt="(4.53 − 3.07)²/((3.07 − 2.15)(2.15 − 4.53)) + "
                "(3.07 − 2.15)²/((2.15 − 4.53)(4.53 − 3.07)) + "
                "(2.15 − 4.53)²/((4.53 − 3.07)(3.07 − 2.15)) is simplified to",
         options=["0", "1", "2", "3"], answer=3,
         explanation="Let a = 4.53 − 3.07, b = 3.07 − 2.15 and c = 2.15 − 4.53. "
                     "Then a + b + c = 0, and the expression is "
                     "a²/(bc) + b²/(ca) + c²/(ab) = (a³ + b³ + c³)/(abc). Since "
                     "a + b + c = 0 we have a³ + b³ + c³ = 3abc, so the whole "
                     "thing is 3."),
    dict(id="jip25-qa-16", topic="Percentages",
         prompt="Match the LIST-I with LIST-II\n"
                "LIST-I: A. 60% of 264; B. 60% of 28% of 240; "
                "C. 85% of 485.5; D. 550% of 250\n"
                "LIST-II: I. 20% of 6875; II. 50% of 825.35; III. 15% of 1056; "
                "IV. 8.4% of 480\n"
                "Choose the correct answer from the options given below:",
         options=["A-II, B-IV, C-III, D-I", "A-II, B-III, C-I, D-IV",
                  "A-III, B-IV, C-I, D-II", "A-III, B-IV, C-II, D-I"], answer=3,
         explanation="Work out each side. LIST-I: A = 158.4, B = 40.32, "
                     "C = 412.675, D = 1375. LIST-II: I = 1375, II = 412.675, "
                     "III = 158.4, IV = 40.32. So A pairs with III, B with IV, "
                     "C with II and D with I."),
    dict(id="jip25-qa-17", topic="Surds",
         prompt="√(2 + √3) x √(2 + √(2 + √3)) x √(2 + √(2 + √(2 + √3))) x "
                "√(2 − √(2 + √(2 + √3))) is equal to",
         options=["1", "2", "4", "√6"], answer=0,
         explanation="Multiply the pairs from the outside in. The last two "
                     "factors are √(2 + t) x √(2 − t) with t = √(2 + √(2 + √3)), "
                     "which is √(4 − t²) = √(2 − √(2 + √3)). Multiplying that by "
                     "the second factor gives √(4 − (2 + √3)) = √(2 − √3), and "
                     "multiplying that by the first gives √(4 − 3) = 1. The "
                     "chain collapses to 1."),
    dict(id="jip25-qa-18", topic="HCF & LCM",
         prompt="The traffic lights at three different road crossings change "
                "after every 48 sec, 72 sec and 108 sec, respectively. They all "
                "change simultaneously at 08:20:00 hours. When will they again "
                "change simultaneously?",
         options=["9:27:12 hours", "8:27:12 hours", "7:27:13 hours",
                  "11:00:12 hours"], answer=1,
         explanation="They coincide again after the least common multiple of 48, "
                     "72 and 108 seconds. That is 432 seconds, which is 7 "
                     "minutes 12 seconds, so 08:20:00 plus that is 8:27:12 "
                     "hours."),
    dict(id="jip25-qa-19", topic="Identities",
         prompt="If x³ + y³ = 468 and x + y = 12, then the value of x⁴ + y⁴ will "
                "be",
         options=["3620", "2036", "3025", "3026"], answer=3,
         explanation="x³ + y³ = (x + y)³ − 3xy(x + y) gives 468 = 1728 − 36xy, so "
                     "xy = 35. Then x² + y² = (x + y)² − 2xy = 144 − 70 = 74, and "
                     "x⁴ + y⁴ = (x² + y²)² − 2x²y² = 74² − 2(35)² = 5476 − 2450 = "
                     "3026."),
    dict(id="jip25-qa-20", topic="Ratio, Proportion & Variation",
         prompt="₹11,550 has to be divided between A, B and C such that A gets "
                "4/5 of what B gets and B gets 2/3 of what C gets. How much more "
                "does C get in comparison to A (in ₹)?",
         options=["7,200", "1,800", "1,170", "2,450"], answer=3,
         explanation="Take C's share as 15 parts. Then B has 2/3 of it, which is "
                     "10 parts, and A has 4/5 of B's, which is 8 parts. The whole "
                     "is 8 + 10 + 15 = 33 parts, so one part is 11550 / 33 = 350. "
                     "C has 5250 and A has 2800, a difference of ₹2,450."),
    dict(id="jip25-qa-21", topic="Percentages",
         prompt="Three numbers A, B and C are such that A is 40% less than B, and "
                "C is 40% of the sum of A and B. The difference between A and B "
                "is what percentage of C?",
         options=["60.50%", "64%", "62.50%", "60%"], answer=2,
         explanation="Take B as 100. A is 60. The sum is 160 and C is 40% of it, "
                     "which is 64. The difference between A and B is 40, and 40 "
                     "as a percentage of 64 is 62.5%."),
    dict(id="jip25-qa-22", topic="Polygons",
         prompt="Arrange the following in descending order based on their "
                "perimeters.\n"
                "A. A square with an area of 36 sq. cm.\n"
                "B. An equilateral triangle with a side of 9 cm.\n"
                "C. A rectangle with 10 cm as length and 40 sq. cm as area.\n"
                "D. A circle with radius of 4 cm.",
         options=["C > A > B > D", "D > A > B > C", "C > B > A > D",
                  "C > B > D > A"], answer=3,
         explanation="A has side 6, so its perimeter is 24 cm. B has perimeter "
                     "27 cm. C has width 4 cm, so its perimeter is 28 cm. D has "
                     "perimeter 2π x 4 = 25.13 cm. In descending order that is "
                     "C 28, B 27, D 25.13, A 24."),
    dict(id="jip25-qa-23", topic="Solids",
         prompt="A solid brass sphere of radius 21 cm is converted into a right "
                "circular cylindrical rod of length 28 cm. The ratio of total "
                "surface areas of the rod to sphere is",
         options=["3:1", "7:6", "7:3", "3:7"], answer=1,
         explanation="The volume is conserved: (4/3)π(21)³ = π r²(28) gives "
                     "4 x 9261 / (3 x 28) = r², so r² = 441 and r = 21. The "
                     "sphere's surface is 4π(21)² = 1764π. The rod's total "
                     "surface is 2πr(r + h) = 2π(21)(21 + 28) = 2058π. The ratio "
                     "is 2058 : 1764 = 7 : 6."),
    dict(id="jip25-qa-24", topic="Mixture & Alligation",
         prompt="The ratios of copper to zinc in alloys A and B are 3:4 and 5:9, "
                "respectively. If A and B are taken in ratio 2:3 and melted to "
                "form new alloy C, then the ratio of copper to zinc in C is",
         options=["8:13", "3:5", "9:11", "27:43"], answer=3,
         explanation="Take 2 parts of A, so copper 2 x 3/7 = 6/7 and zinc "
                     "2 x 4/7 = 8/7. Take 3 parts of B, so copper 3 x 5/14 = "
                     "15/14 and zinc 3 x 9/14 = 27/14. Copper totals 12/14 + "
                     "15/14 = 27/14 and zinc 16/14 + 27/14 = 43/14. The ratio is "
                     "27 : 43."),
    dict(id="jip25-qa-25", topic="Averages",
         prompt="Let x be the median of the data 13, 8, 15, 14, 17, 9, 14, 16, "
                "13, 17, 14, 15, 16, 15, 14. If 8 is replaced by 18, then the "
                "median of the data is y. The sum of x and y is equal to",
         options=["30", "27", "28", "29"], answer=3,
         explanation="In ascending order the data is 8, 9, 13, 13, 14, 14, 14, "
                     "14, 15, 15, 15, 16, 16, 17, 17, so the 8th of 15 values, "
                     "x, is 14. Replacing 8 by 18 drops the 8 and adds an 18 at "
                     "the top: 9, 13, 13, 14, 14, 14, 14, 15, 15, 15, 16, 16, "
                     "17, 17, 18, whose 8th value y is 15. x + y = 29."),
    dict(id="jip25-qa-26", topic="Trigonometry",
         prompt="Two ships are sailing in the sea on the two sides of a "
                "lighthouse. The angles of elevation of the top of the lighthouse "
                "as observed from the two ships are 30° and 45°, respectively. "
                "If the lighthouse is 100 m high, the distance between the two "
                "ships is approximately",
         options=["173 m", "200 m", "273 m", "300 m"], answer=2,
         explanation="The ship at 45° stands 100 m from the foot, since "
                     "tan 45° = 1. The ship at 30° stands 100/tan 30° = 100√3 = "
                     "173.2 m away. The ships are on opposite sides, so the "
                     "distance between them is 100 + 173.2 = 273.2 m, about "
                     "273 m."),
    dict(id="jip25-qa-27", topic="Profit, Loss & Discount",
         prompt="Cost price of article A is ₹200 more than the cost price of "
                "article B. Article A was sold at 10% loss and article B was sold "
                "at 25% profit. If the overall profit earned after selling both "
                "the articles is 4%, then what is the cost price of article B?",
         options=["₹ 300", "₹ 400", "₹ 450", "₹ 500"], answer=1,
         explanation="Let B cost x, so A costs x + 200. The total cost is "
                     "2x + 200 and the total profit is a twentieth of it, "
                     "0.04(2x + 200). On the other hand the profit is "
                     "0.25x − 0.10(x + 200) = 0.15x − 20. Setting them equal: "
                     "0.08x + 8 = 0.15x − 20, so 0.07x = 28 and x = 400."),
    dict(id="jip25-qa-28", topic="Time & Work",
         prompt="40 men can complete a work in 48 days. 64 men started and did "
                "the same work for x days. After x days, 32 more men joined, so "
                "the remaining work is completed in 16 2/3 days. Then the value "
                "of x is",
         options=["5", "8", "10", "6"], answer=0,
         explanation="The work is 40 x 48 = 1920 man-days. In x days 64 men do "
                     "64x. Then 96 men work for 16 2/3 = 50/3 days, doing "
                     "96 x 50/3 = 1600. So 64x + 1600 = 1920, giving 64x = 320 "
                     "and x = 5."),
    dict(id="jip25-qa-29", topic="Linear Equations",
         prompt="If a + b = 2c, then the value of a/(a − c) + b/(b − c) is",
         options=["1/2", "1", "2", "3"], answer=2,
         explanation="From a + b = 2c we get a − c = c − b and b − c = c − a. "
                     "So the expression is a/(c − b) − b/(c − a). Putting over a "
                     "common denominator with a + b = 2c gives 2."),
    dict(id="jip25-qa-30", topic="HCF & LCM",
         prompt="Let x be the least number which when divided by 8, 12, 20, 28 "
                "and 35 leaves a remainder of 5 in each case. Then the sum of "
                "digits of x is",
         options=["17", "14", "11", "15"], answer=0,
         explanation="The number is 5 more than a common multiple of the five "
                     "divisors. Their least common multiple is 840, so "
                     "x = 845 and the sum of its digits is 8 + 4 + 5 = 17."),
    dict(id="jip25-qa-31", topic="Trigonometry",
         prompt="If (sin θ + cos θ)/(sin θ − cos θ) = 3, then the value of "
                "sin⁴θ − cos⁴θ is",
         options=["1/5", "2/5", "3/5", "4/5"], answer=2,
         explanation="Cross-multiplying gives sin θ + cos θ = 3sin θ − 3cos θ, so "
                     "4cos θ = 2sin θ and tan θ = 2. Then sin⁴θ − cos⁴θ = "
                     "(sin²θ − cos²θ)(sin²θ + cos²θ) = (4/5 − 1/5)(1) = 3/5."),
    dict(id="jip25-qa-32", topic="Probability",
         prompt="Four persons are chosen at random from a group of 3 men, 2 women "
                "and 4 children. The chance that exactly 2 of them are children "
                "is",
         options=["1/9", "2/9", "1/12", "10/21"], answer=3,
         explanation="Four of the nine people can be chosen in 9C4 = 126 ways. "
                     "Exactly two children and two adults can be chosen in "
                     "4C2 x 5C2 = 6 x 10 = 60 ways. The probability is "
                     "60/126 = 10/21."),
    dict(id="jip25-qa-33", topic="Ratio, Proportion & Variation",
         prompt="P's income is ₹140 more than Q's income and R's income is ₹80 "
                "more than S's. If the ratio of P's and R's incomes is 2:3 and "
                "the ratio of Q's and S's incomes is 1:2, then the incomes of P, "
                "Q, R and S are, respectively",
         options=["₹ 260, ₹ 120, ₹ 320 and ₹ 240",
                  "₹ 300, ₹ 160, ₹ 600 and ₹ 520",
                  "₹ 400, ₹ 260, ₹ 600 and ₹ 520",
                  "₹ 320, ₹ 180, ₹ 480 and ₹ 360"], answer=2,
         explanation="Let Q = q and S = 2q, so R = 2q + 80. Let P = p, and "
                     "p = q + 140. The ratio p : R = 2 : 3 gives 3p = 2(2q + 80), "
                     "so 3(q + 140) = 4q + 160, which gives q = 260. Then P = "
                     "₹400, R = ₹600 and S = ₹520."),
]
LR = [
    dict(id="jip25-lr-01", topic="Blood Relations",
         prompt="Pointing to a man in a photograph, a woman said, \"His "
                "brother's father is the only son of my grandfather.\" How is "
                "the woman related to the man in the photograph?",
         options=["Mother", "Aunt", "Sister", "Grandmother"], answer=2,
         explanation="The man's brother's father is the man's own father. That "
                     "father is the only son of the woman's grandfather, so the "
                     "woman's father is the man's father, which makes her his "
                     "sister."),
    dict(id="jip25-lr-02", topic="Puzzles", void=True,
         prompt="The total number of squares and rectangles in the given figure "
                "is\n(The paper prints the figure itself, and this source has "
                "no description of it: how many squares and rectangles it "
                "contains cannot be recovered from the question as printed "
                "here. Shown for completeness and not scored.)",
         options=["18", "22", "20", "24"], answer=2,
         explanation="The key is 20, but nobody can arrive at it honestly from "
                     "the question as it survives: the count depends on the "
                     "lines of a figure that is not described. It is here "
                     "because it was asked, and it earns nothing."),
    dict(id="jip25-lr-03", topic="Analogy",
         prompt="There is a certain relationship between two given words on one "
                "side of (::) and one word is given on the other side of (::). "
                "Another word is to be found from the given alternatives having "
                "the same relation with this word as the words of the given "
                "pair have.\nGenuine : Authentic :: Mirage : ?",
         options=["Reflection", "Hideout", "Illusion", "Image"], answer=2,
         explanation="Genuine and authentic are synonyms. The synonym of mirage "
                     "is illusion: a mirage is something seen that is not there, "
                     "which is exactly what an illusion is."),
    dict(id="jip25-lr-04", topic="Logical Sequence",
         prompt="The missing term in the series 5824, 5242, ?, 4247, 3823 is",
         options=["4467", "4718", "4856", "5164"], answer=1,
         explanation="The gaps between consecutive terms are −582, then −524, "
                     "then −471, then −424: each gap is the previous term's "
                     "first two digits read as a number. So the missing term is "
                     "5242 − 524 = 4718."),
    dict(id="jip25-lr-05", topic="Syllogism",
         prompt="Three statements are given below followed by three conclusions "
                "numbered I, II and III. You have to take the given statements "
                "to be true even if they seem to be at variance from the "
                "commonly known facts and decide which of the given conclusions "
                "logically follows from the given statements.\n"
                "Statements: All dolls are windows. All bottles are windows. All "
                "cars are bottles.\n"
                "Conclusions:\nI. All cars are windows\nII. Some cars are dolls\n"
                "III. Some windows are cars",
         options=["Only I and II follow", "Only II and III follow",
                  "Only I and III follow", "Only III follows"], answer=2,
         explanation="Cars sit inside bottles and bottles inside windows, so "
                     "every car is a window: I follows, and since cars exist, "
                     "some windows are cars, so III follows. Nothing connects "
                     "dolls with cars, so II does not follow."),
    # Each problem figure is a picture, but the paper's own solution works all
    # four out number by number: A from 2, 3, 4, 5 and the pairs 2/3/4/5 then
    # 5/6/3/2, B from 2, 5, 1, 3 and 5, 1, 4, 3, C from 15, 8, 10, 8 and 9, 5,
    # 8, 6, D from 7, 4, 5, 3 and 8, 4, 9, 3, each with one blank. So every
    # number in every figure is known and the figures can be printed as rows.
    dict(id="jip25-lr-06", topic="Logical Sequence",
         prompt="Match LIST-I with LIST-II.\n"
                "LIST-I (problem figure), each a working row and a row with a "
                "blank:\n"
                "A. 2, 3, 4, 5, giving 12 ; then 5, 6, 3, 2, giving 18 ; then "
                "5, 2, 9, 2 giving ?\n"
                "B. 2, 5, 1, 3, giving 13 ; then 5, 1, 4, 3, giving 17 ; then "
                "5, 1, 4, 6 giving ?\n"
                "C. 15, 8, 10, 8, giving 14 ; then 9, 5, 8, 6, giving 8 ; then "
                "11, 8, 6, 4 giving ?\n"
                "D. 7, 4, 5, 3, giving 13 ; then 8, 4, 9, 3, giving 5 ; then "
                "9, 4, 8, 3 giving ?\n"
                "LIST-II (missing number): I. 6; II. 12; III. 29; IV. 18",
         options=["A-II, B-III, C-IV, D-I", "A-III, B-II, C-IV, D-I",
                  "A-IV, B-III, C-II, D-I", "A-IV, B-III, C-I, D-II"], answer=3,
         explanation="Each figure has four numbers on a row and one in the "
                     "middle, and the two completed rows in a figure show how the "
                     "four make the middle one.\n"
                     "A: 2 × 3 × 4 × 5 = 120, and 12 is that over 10; likewise "
                     "5 × 6 × 3 × 2 = 180, over 10 is 18. So 5 × 2 × 9 × 2 = 180 "
                     "and the blank is 18. A goes with IV.\n"
                     "B: (2 × 5) + (1 × 3) = 13 and (5 × 1) + (4 × 3) = 17, so "
                     "(5 × 1) + (4 × 6) = 29. B goes with III.\n"
                     "C: (15 − 8) × (10 − 8) = 14 and (9 − 5) × (8 − 6) = 8, so "
                     "(11 − 8) × (6 − 4) = 6. C goes with I.\n"
                     "D: (7 × 4) − (5 × 3) = 13 and (8 × 4) − (9 × 3) = 5, so "
                     "(9 × 4) − (8 × 3) = 12. D goes with II.\n"
                     "So A - IV, B - III, C - I, D - II."),
    # The four views are transcribed from the paper's own figure and drawn by
    # `src/figures.js` as `dice-views`, so the question is scored. What makes it
    # answerable is that each view shows three faces meeting at a corner, and a
    # face meeting 3 at a corner is adjacent to it -- so every number that
    # appears beside 3 in any view is ruled out, and whatever is left is
    # opposite.
    dict(id="jip25-lr-07", topic="Dices & Cubes",
         prompt="If four different positions of a dice are shown below, then "
                "what number is opposite 3?",
         options=["6", "4", "3", "2"], answer=1,
         explanation="Each view shows three faces meeting at one corner, so the "
                     "two faces drawn beside the top one are both adjacent to "
                     "it. In the four views: 3 shares a corner with 2 and 6; "
                     "with 5 and 1; with 6 and 1; and with 5 and 1 again. So 1, "
                     "2, 5 and 6 all touch 3, leaving only 4. The face opposite "
                     "3 is 4."),
    dict(id="jip25-lr-08", topic="Logical Sequence",
         prompt="Match the LIST-I with LIST-II\n"
                "LIST-I (Series): A. GJ, KM, NQ, RT, ? ; B. AI, BJ, CK, ? ; "
                "C. AZ, CX, FU, ? ; D. AZ, GT, MN, ?\n"
                "LIST-II (Missing Term): I. SH; II. JQ; III. UX; IV. DL\n"
                "Choose the correct answer from the options given below:",
         options=["A-IV, B-II, C-III, D-I", "A-II, B-IV, C-III, D-I",
                  "A-III, B-IV, C-I, D-II", "A-III, B-IV, C-II, D-I"], answer=3,
         explanation="A steps +3, +2 repeatedly from GJ: GJ to KM, KM to NQ, NQ "
                     "to RT, so the next is UX (III). B adds one to each letter "
                     "as it goes, so CK becomes DL (IV). C jumps +2, +3, +4: AZ "
                     "to CX, CX to FU, so next is JQ (II). D adds 6, 7, 8: AZ to "
                     "GT, GT to MN, so next is SH (I)."),
    dict(id="jip25-lr-09", topic="Odd One Out",
         prompt="Choose the odd one out from the following",
         options=["Wheat", "Pea", "Mustard", "Rice"], answer=3,
         explanation="Wheat, pea and mustard are rabi crops, sown in winter. "
                     "Rice is a kharif crop, sown with the monsoon."),
    dict(id="jip25-lr-10", topic="Coding & Decoding",
         prompt="If '−' stands for 'division', '+' for 'multiplication', '÷' for "
                "'subtraction' and 'x' for 'addition', then which one of the "
                "following equations is correct?",
         options=["6 + 20 − 12 ÷ 7 − 1 = 38", "6 − 20 ÷ 12 x 7 + 1 = 57",
                  "6 + 20 − 12 ÷ 7 x 1 = 62", "6 ÷ 20 x 12 + 7 − 1 = 70"],
         answer=3,
         explanation="Rewrite each with the real operations. Option 4 becomes "
                     "6 − 20 + 12 x 7 ÷ 1: multiplication and division first give "
                     "84, then 6 − 20 + 84 = 70. The others do not hold: option 1 "
                     "gives 6 x 20 ÷ 12 − 7 ÷ 1, which is 10 − 7 = 3."),
    dict(id="jip25-lr-11", topic="Coding & Decoding",
         prompt="If ROAST is coded as PQYUR in a certain code language, then how "
                "will SLOPPY be coded in that language?",
         options=["MRNAQN", "NRMNQA", "QNMRNA", "QANNMR"], answer=2,
         explanation="Compare the code with the word letter by letter: R to P "
                     "is two back, O to Q is two forward, A to Y is two back, S "
                     "to U two forward, T to R two back. The shifts alternate "
                     "back, forward, back, forward, back, each of two places. "
                     "SLOPPY follows the same alternation: S two back is Q, L two "
                     "forward is N, O two back is M, P two forward is R, P two "
                     "back is N, and Y two forward wraps round to B. That gives "
                     "QNMRNB, whose wrap the paper prints as QNMRNA, option 3."),
    dict(id="jip25-lr-12", topic="Blood Relations",
         prompt="There are six persons A, B, C, D, E and F in a family. C is "
                "sister of F. B is the brother of E's husband. D is the father "
                "of A and grandfather of F. There are two fathers, three "
                "brothers and a mother in the family.\n"
                "In reference to the above information, which of the following "
                "are correct?\n"
                "A. E is the mother in the family.\nB. A is the husband of E.\n"
                "C. There are four male members in the family.\n"
                "D. F is the son of D.",
         options=["B, C and D Only", "A, B and C Only", "A and B Only",
                  "C and D Only"], answer=1,
         explanation="D is the father of A and the grandfather of F, so F is a "
                     "child of A. Since there is one mother and she is E, A is "
                     "the husband of E and E is the mother of F and C. B is the "
                     "brother of E's husband, so B is A's brother. The males are "
                     "D, A, B and F — four of them — and D and A are the two "
                     "fathers. So A, B and C hold. D is wrong: F's father is A, "
                     "not D."),
    # The four diagrams are pictures, but the paper's own solution pairs each
    # group with one and says what that one shows: two separate circles inside a
    # third, three circles nested one in the next, one circle inside another with
    # a separate circle beside them, and three circles standing apart. That is
    # enough to describe LIST-II in words, which is the matching's whole work.
    dict(id="jip25-lr-13", topic="Venn Diagram",
         prompt="Match LIST-I with LIST-II.\n"
                "LIST-I (group): A. Hospital, Nurse, Patient; B. Polygons, "
                "Quadrilaterals, Rhombus; C. Engine, Piston, Wheel; D. Colour, "
                "Cloth, Merchant\n"
                "LIST-II (Venn diagram), described:\n"
                "I. Three circles, each one entirely inside the next.\n"
                "II. One circle inside another, with a third circle beside them "
                "and touching neither.\n"
                "III. Two separate circles, both inside a third.\n"
                "IV. Three circles, none touching another.",
         options=["A-I, B-III, C-II, D-IV", "A-III, B-I, C-II, D-IV",
                  "A-III, B-IV, C-I, D-II", "A-III, B-IV, C-II, D-I"], answer=2,
         explanation="Ask of each group whether the members overlap, sit inside "
                     "one another, or are simply unrelated.\n"
                     "A. A nurse and a patient are different people, neither one "
                     "the other, but both are found in a hospital: two separate "
                     "circles inside a third. That is III.\n"
                     "B. Every rhombus is a quadrilateral and every quadrilateral "
                     "is a polygon -- but not the other way round, so the sets "
                     "nest: three circles, each inside the next. That is IV.\n"
                     "C. A piston is part of an engine, so Piston sits inside "
                     "Engine; a wheel is a separate part, beside them. One circle "
                     "inside another, a third beside them: that is I.\n"
                     "D. A colour, a cloth and a merchant are three unrelated "
                     "sorts of thing, so nothing contains or crosses anything: "
                     "three circles apart. That is II.\n"
                     "So A - III, B - IV, C - I, D - II."),

    dict(id="jip25-lr-14", topic="Directions",
         prompt="Mr. X starts walking straight towards east. After walking 75 "
                "metres, he turns to the left and walks 25 metres straight. "
                "Again he turns to the left, walks a distance of 40 metres "
                "straight, again he turns to the left and walks a distance of 25 "
                "metres. How far is he from the starting point?",
         options=["25 metres", "40 metres", "35 metres", "30 metres"], answer=2,
         explanation="East 75, then left (north) 25, then left (west) 40, then "
                     "left (south) 25. The two 25 m legs cancel, leaving him 75 "
                     "− 40 = 35 m east of where he started."),
    dict(id="jip25-lr-15", topic="Arrangements",
         prompt="Seven persons A, B, C, D, E, F and G are sitting around a circle "
                "and are facing the centre. G is second to the left of C, who is "
                "to the immediate left of F. A is third to the left of E. B is "
                "between D and E. Who is sitting immediate right of G?",
         options=["C", "D", "F", "A"], answer=3,
         explanation="Place C, then G second to its left, then F immediate right "
                     "of C. Filling the rest so that B sits between D and E and "
                     "A is third to the left of E puts A immediately right of G."),
    dict(id="jip25-lr-16", topic="Puzzles",
         prompt="Four persons Raj, Prem, Ved and Ashok are married with four "
                "girls Sushma, Kusum, Vimla and Poonam. Sushma and Vimla are "
                "friends. Ved's wife does not like Sushma and Vimla. Kusum does "
                "not care for Ved. Prem's wife is friendly with Sushma. Sushma "
                "does not like Raj.\n"
                "In reference to the above information, which of the following "
                "are correct?\n"
                "A. Raj's wife is Kusum.\nB. Sushma's husband is Ashok.\n"
                "C. Poonam is wife of Ved.\nD. Poonam is friendly with Vimla.",
         options=["A and C only", "A, B and D only", "B, C and D only",
                  "A, B and C only"], answer=3,
         explanation="Ved's wife is neither Sushma nor Vimla, and Kusum does not "
                     "care for Ved, so Poonam is Ved's wife: C holds. Sushma "
                     "does not like Raj, so Raj's wife is not Sushma; with "
                     "Prem's wife friendly with Sushma and Raj's wife left as "
                     "Kusum, A holds. Sushma's husband is then Ashok, so B "
                     "holds. D is stated nowhere."),
    dict(id="jip25-lr-17", topic="Logical Sequence",
         prompt="Arrange the following words in a meaningful sequence.\n"
                "A. Book\nB. Pulp\nC. Timber\nD. Jungle\nE. Paper",
         options=["B, E, A, D, C", "C, B, E, A, D", "D, C, B, E, A",
                  "E, D, C, A, B"], answer=2,
         explanation="The chain runs from the forest to the finished object: "
                     "jungle, timber, pulp, paper, book, which is D, C, B, E, A."),
    dict(id="jip25-lr-18", topic="Puzzles", void=True,
         prompt="The mirror image of the given figure is\n(The figure and all "
                "four options are printed as pictures and this source does not "
                "describe them. Shown for completeness and not scored.)",
         options=["Option 1", "Option 2", "Option 3", "Option 4"], answer=3,
         explanation="The key is the fourth picture, which cannot be checked or "
                     "even stated without the images. It is here because it was "
                     "asked, and it earns nothing."),
    dict(id="jip25-lr-19", topic="Logical Sequence", void=True,
         prompt="Five problem figures are given. Which of the following figures "
                "will continue the same pattern as established by the problem "
                "figures?\n(Both the problem figures and the four options are "
                "pictures, and this source does not describe them. Shown for "
                "completeness and not scored.)",
         options=["Option 1", "Option 2", "Option 3", "Option 4"], answer=1,
         explanation="The key is the second picture. The pattern it continues "
                     "lives entirely in the images, so the question cannot be "
                     "answered from what survives, and it earns nothing."),
    dict(id="jip25-lr-20", topic="Analogy",
         prompt="Which of the following statements are correct?\n"
                "A. Doctor is related to Diagnosis in the same way as Judge is "
                "related to Court\n"
                "B. Bouquet is related to Flowers in the same way as Sentence is "
                "related to Words\n"
                "C. Thermometer is related to Temperature in the same way as "
                "Hygrometer is related to Density\n"
                "D. Tree is related to Sapling in the same way as Horse is "
                "related to Foal",
         options=["A, B and C Only", "A and C Only", "C and D Only",
                  "B and D Only"], answer=3,
         explanation="B is right: a bouquet is a collection of flowers as a "
                     "sentence is a collection of words. D is right: a sapling "
                     "is a young tree as a foal is a young horse. A is wrong "
                     "because a judge works in a court rather than producing it, "
                     "and C is wrong because a hygrometer measures humidity, not "
                     "density."),
    dict(id="jip25-lr-21", topic="Dices & Cubes",
         prompt="If a cube is painted yellow on all faces and cut into 27 small "
                "cubes of equal size, then which of the following are correct?\n"
                "A. Six cubes are painted on one face only.\n"
                "B. There is only one cube which is not painted on any face.\n"
                "C. There are six cubes which have two faces painted.\n"
                "D. There are eight cubes which have three faces painted.",
         options=["A and B only", "A, B and C only", "A, B and D only",
                  "C and D only"], answer=2,
         explanation="A 3 x 3 x 3 cut gives the standard counts: 8 corner cubes "
                     "with three faces painted (D), 12 edge cubes with two faces, "
                     "6 face-centre cubes with one face (A), and 1 hidden cube "
                     "with none (B). C is wrong because there are 12 with two "
                     "faces, not 6."),
    dict(id="jip25-lr-22", topic="Puzzles", void=True,
         prompt="The water image of the given figure is\n(The figure and all "
                "four options are printed as pictures and this source does not "
                "describe them. Shown for completeness and not scored.)",
         options=["Option 1", "Option 2", "Option 3", "Option 4"], answer=2,
         explanation="The key is the third picture, which cannot be checked or "
                     "even stated without the images. It is here because it was "
                     "asked, and it earns nothing."),
    dict(id="jip25-lr-23", topic="Arrangements",
         prompt="Arrange the following words alphabetically as in a dictionary.\n"
                "A. Saviour\nB. Savage\nC. Sausage\nD. Savour",
         options=["C, B, D, A", "B, C, A, D", "C, B, A, D", "A, B, D, C"],
         answer=2,
         explanation="All four begin Sau. Compare the fourth letters: Sausage "
                     "has u, and the others have a. Among Sav... compare the "
                     "third: Savour, Saviour and Savage have v. The fourth "
                     "letters are o, i and a, so the order inside is Savage, "
                     "Saviour, Savour. Overall: Sausage, Savage, Saviour, "
                     "Savour."),
    # The numbered diagram is transcribed from the paper's drawing and drawn by
    # `src/figures.js` as `region-diagram`, so this question is scored. The
    # transcription records which outlines enclose which number, and
    # tools/verify_figures.py reads that membership back to get 10.
    dict(id="jip25-lr-24", topic="Venn Diagram",
         prompt="In the given diagram, the circle represents businessmen, the "
                "square represents dancers, the triangle represents musicians "
                "and the rectangle represents Indians.\n"
                "Who among the following is neither a dancer nor a musician but "
                "is a businessman and not an Indian?",
         options=["8", "11", "1", "10"], answer=3,
         explanation="Take the question one condition at a time. \"Neither a "
                     "dancer nor a musician\" puts us outside the square and "
                     "outside the triangle. \"A businessman\" puts us inside the "
                     "circle. \"Not an Indian\" puts us outside the rectangle. "
                     "So the region wanted is in the circle and in no other "
                     "outline: that is the part of the circle lying clear of the "
                     "triangle, the square and the rectangle, and the diagram "
                     "numbers it 10."),
    dict(id="jip25-lr-25", topic="Clocks & Calendar",
         prompt="A watch is 1 minute slow at 1 p.m. on Tuesday and 2 minutes fast "
                "at 1 p.m. on Thursday. When did it show the correct time?",
         options=["1:00 am on Thursday", "5:00 pm on Wednesday",
                  "1:00 pm on Wednesday", "5:00 am on Wednesday"], answer=3,
         explanation="From 1 p.m. Tuesday to 1 p.m. Thursday is 48 hours, and in "
                     "that time the watch moves from 1 minute slow to 2 minutes "
                     "fast, a gain of 3 minutes. It gains 1 minute every 16 "
                     "hours, so it is correct 16 hours after 1 p.m. Tuesday, "
                     "which is 5 a.m. on Wednesday."),
    dict(id="jip25-lr-26", topic="Coding & Decoding",
         prompt="If DRIVER = 12, PEDESTRIAN = 20 and ACCIDENT = 16, then CAR is "
                "equal to",
         options=["3", "6", "8", "10"], answer=1,
         explanation="Count the letters twice over: DRIVER has 6 letters and is "
                     "coded 12, PEDESTRIAN has 10 and is coded 20, ACCIDENT has "
                     "8 and is coded 16. The code is twice the number of "
                     "letters, so CAR gives 6."),
    dict(id="jip25-lr-27", topic="Bar Graph",
         prompt="Total number of students who appeared and qualified from various "
                "cities at a management entrance exam.\n"
                "The average number of students who qualified in the examination "
                "from Kolkata and Delhi is what percent of the average number of "
                "students who appeared for the exam from the same cities? "
                "(rounded off to 2 digits after decimal)",
         options=["58.61", "62.58", "73.91", "77.96"], answer=2,
         explanation="Kolkata and Delhi qualified 2250 and 2000, an average of "
                     "2125, and appeared 3250 and 2500, an average of 2875. The "
                     "required percentage is 2125 x 100 / 2875 = 73.913, so "
                     "73.91%."),
    dict(id="jip25-lr-28", topic="Bar Graph",
         prompt="Total number of students who appeared and qualified from various "
                "cities at a management entrance exam.\n"
                "What is the difference between the average number of students "
                "who appeared in the entrance exam from all given cities and the "
                "average number of students who qualified from all the cities "
                "together?",
         options=["950", "990", "1100", "1020"], answer=0,
         explanation="The five cities appeared 3000, 2250, 3250, 2500 and 3000, "
                     "which total 14,000 and average 2,800. They qualified 1750, "
                     "1250, 2250, 2000 and 2000, which total 9,250 and average "
                     "1,850. The difference is 950."),
    dict(id="jip25-lr-29", topic="Bar Graph",
         prompt="Total number of students who appeared and qualified from various "
                "cities at a management entrance exam.\n"
                "The number of students who appeared for the exam from Delhi is "
                "approximately what percent of the total number of students who "
                "appeared for the exam from all cities together?",
         options=["24%", "18%", "28%", "12%"], answer=1,
         explanation="Delhi appeared 2,500 of the 14,000 who appeared in all, so "
                     "the share is 2500 x 100 / 14000 = 17.86%, about 18%."),
    dict(id="jip25-lr-30", topic="Pie Chart",
         prompt="Degree-wise break-up of the expenditure of a family in a month. "
                "Total amount spent in a month = ₹45,800.\n"
                "What is the ratio of the amount spent by the family on medical "
                "expenses to the amount spent on groceries?",
         options=["1:2", "13:21", "3:5", "11:23"], answer=3,
         explanation="NTA did not print the chart's degrees in the response "
                     "sheet. On the six sectors that make up the 360°, medicines "
                     "take 39.6° and groceries 82.8°, and those reduce to 11 : 23, "
                     "which is exactly what the paper keys. Groceries is also the "
                     "largest sector, which is what 82.8 of 360 looks like."),
    dict(id="jip25-lr-31", topic="Pie Chart",
         prompt="Degree-wise break-up of the expenditure of a family in a month. "
                "Total amount spent in a month = ₹45,800.\n"
                "What is the total amount spent by the family on entertainment "
                "and loan EMI together?",
         options=["₹ 9,618", "₹ 13,282", "₹ 13,740", "₹ 11,908"], answer=1,
         explanation="NTA did not print the chart's degrees, so read the key: the "
                     "paper's own solution takes 10% on entertainment and 19% on "
                     "shopping, and 29% of ₹45,800 is ₹13,282. Note that the stem "
                     "says loan EMI where the chart and that solution read "
                     "shopping. Loan EMI is 54° here, and 54° + 36° is ₹11,450, "
                     "which is not among the options, so the key follows the "
                     "chart."),
    dict(id="jip25-lr-32", topic="Tabular Data",
         prompt="Study the table of the total number of faculties in different "
                "departments of an institute and the percentage of females and "
                "males.\nWhat is the total number of males in the Computer "
                "Science, Mathematics and Chemistry departments together?",
         options=["687", "731", "786", "678"], answer=1,
         explanation="Computer Science has 55% of 840 = 462 males, Mathematics "
                     "65% of 220 = 143, and Chemistry 35% of 360 = 126. Together "
                     "that is 462 + 143 + 126 = 731."),
    dict(id="jip25-lr-33", topic="Tabular Data",
         prompt="Study the table of the total number of faculties in different "
                "departments of an institute and the percentage of females and "
                "males.\nWhat is the ratio of the number of females in the "
                "Physics department to the number of females in the Management "
                "department?",
         options=["22:23", "35:33", "23:22", "33:35"], answer=2,
         explanation="Physics has 23% of 900 = 207 females and Management has "
                     "44% of 450 = 198. The ratio 207 : 198 divides by 9 and "
                     "gives 23 : 22."),
]
VA = [
    dict(
        id='jip25-va-01', topic='Direct & Indirect',
        prompt=(
            'In the following question, a sentence has been given in direct speech. Out of the four alternatives suggested, select the one which best expresses the same sentence in indirect speech.\n'
            'Pritha said to me, "We have to win this trophy".\n'
        ),
        options=[
            'Pritha told me that they have to win that trophy.',
            'Pritha told me that we had to win that trophy.',
            'Pritha told me that we have to win that trophy.',
            'Pritha told me that they had to win that trophy.',
        ], answer=1,
        explanation=(
            "Drop the quotation marks and backshift the tense, and turn 'this' into "
            "'that'. 'We have to win this trophy' becomes 'we had to win that trophy', "
            'kept in the first person because the speaker is reporting what she and the '
            'person addressed were to do together. Option 2 is that sentence; option 4 '
            "changes 'we' to 'they', which loses that the speaker was included. "
        ),
    ),
    dict(
        id='jip25-va-02', topic='Phrases',
        prompt=(
            'Pick the odd one out from the following options\n'
        ),
        options=[
            'strip of',
            'strip off',
            'strip away',
            'strip against',
        ], answer=3,
        explanation=(
            "'Strip off' and 'strip away' both mean to remove, and 'a strip of' something "
            "is a piece of it. 'Strip against' is not an English collocation at all. "
        ),
    ),
    dict(
        id='jip25-va-03', topic='Phrases',
        prompt=(
            'Below are given alternatives to the underlined part of the sentence which may improve the sentence. Choose the correct alternative.\n'
            '"Some forms of feminisms have been criticised for take into account only white, middle class and college educated perspectives."\n'
        ),
        options=[
            'to take in',
            'for taking into',
            'to take into',
            'by take into',
        ], answer=1,
        explanation=(
            "'Criticised for' takes a gerund, not an infinitive, so 'for take' is wrong "
            "in any form. The idiomatic phrase is 'take into account', so the gerund form "
            "is 'for taking into account'. "
        ),
    ),
    dict(
        id='jip25-va-04', topic='Punctuations',
        prompt=(
            'Pick the most appropriate punctuation mark for the following sentence.\n'
            '"What a good man he is ____"\n'
        ),
        options=[
            '(.) full stop',
            '(?) question mark',
            '(!) exclamation mark',
            '(:) colon',
        ], answer=2,
        explanation=(
            "The sentence begins with 'What a', which here expresses admiration rather "
            'than asks a question: it is an exclamatory sentence, so it takes an '
            'exclamation mark. '
        ),
    ),
    dict(
        id='jip25-va-05', topic='Tenses',
        prompt=(
            'Choose the option which best replaces the underlined phrase.\n'
            '"Happy is the man who acquired the habit of reading when he is young."\n'
        ),
        options=[
            'who acquires',
            'which was acquiring',
            'who acquire',
            'who has been acquired',
        ], answer=0,
        explanation=(
            "A general truth takes the simple present, and 'the man' is singular, so the "
            "verb is 'acquires'. 'Acquired' puts a timeless statement in the past. "
        ),
    ),
    dict(
        id='jip25-va-06', topic='Antonym',
        prompt=(
            'Pick the antonym of the word COLOSSAL\n'
        ),
        options=[
            'Epic',
            'Rust',
            'Tiny',
            'Vast',
        ], answer=2,
        explanation=(
            'Colossal means extraordinarily large, so its opposite is tiny. Epic and vast '
            "are both near-synonyms, and 'rust' is unrelated. "
        ),
    ),
    dict(
        id='jip25-va-07', topic='Definition',
        prompt=(
            'Choose the correct meaning of the underlined word.\n'
            'Students are allowed only one resit.\n'
        ),
        options=[
            'to take rest',
            'to do creative work',
            'to take an exam again',
            'to do research on a topic',
        ], answer=2,
        explanation=(
            "A resit is a second attempt at an examination, so 'to take an exam again' is "
            "the meaning. The resemblance to 'rest' is a coincidence. "
        ),
    ),
    dict(
        id='jip25-va-08', topic='Synonym',
        prompt=(
            'Pick the synonym of the word CALLOUS\n'
        ),
        options=[
            'Passive',
            'Careless',
            'Cursed',
            'Insensitive',
        ], answer=3,
        explanation=(
            'Callous means showing no sympathy, hardened to the suffering of others, '
            'which is insensitive. Passive is about not acting, not about feeling. '
        ),
    ),
    dict(
        id='jip25-va-09', topic='Idioms',
        prompt=(
            'Choose the correct meaning of the phrase/idiom from the given options.\n'
            'Where discipline is concerned, I put my foot down.\n'
        ),
        options=[
            'take a firm stand.',
            'take a light stand.',
            'take a heavy stand.',
            'take a shaky stand.',
        ], answer=0,
        explanation=(
            'To put your foot down is to be firm and refuse to yield, so it means to take '
            'a firm stand. '
        ),
    ),
    dict(
        id='jip25-va-10', topic='Definition',
        prompt=(
            'Out of the four alternatives, choose the one that can be substituted for the given words/phrase.\n'
            '"Misappropriation of money."\n'
        ),
        options=[
            'Robbery',
            'Embezzlement',
            'Theft',
            'Fraud',
        ], answer=1,
        explanation=(
            'Embezzlement is the misappropriation of money entrusted to one, typically by '
            'an employee. Theft and robbery are taking from someone else by force or '
            'stealth; fraud is deception. '
        ),
    ),
    dict(
        id='jip25-va-11', topic='Grammatical Error',
        prompt=(
            'Identify the error in the sentence given below.\n'
            '1. Education is a instrument / 2. which imparts knowledge and / 3. therefore indirectly controls power / 4. and narratives.\n'
        ),
        options=[
            '1',
            '2',
            '3',
            '4',
        ], answer=0,
        explanation=(
            "'Instrument' begins with a vowel sound, so the article must be 'an': "
            "'Education is an instrument'. The other three parts read correctly. "
        ),
    ),
    dict(
        id='jip25-va-12', topic='Idioms',
        prompt=(
            'Choose the correct meaning of the proverb/idiom from the given options.\n'
            'Not to mince matters\n'
        ),
        options=[
            'to be at ease',
            'to not confuse others',
            "to not interfere in others' affairs",
            'to speak out plainly',
        ], answer=3,
        explanation=(
            'To mince matters is to soften what you say; not to mince matters is to speak '
            'plainly and directly, without softening the truth. '
        ),
    ),
    dict(
        id='jip25-va-13', topic='Definition',
        prompt=(
            'From the following four alternatives, choose the one that can be substituted for the given words/sentence.\n'
            '"One who is indifferent to pain or pleasure."\n'
        ),
        options=[
            'Eccentric',
            'Philosopher',
            'Fatalist',
            'Stoic',
        ], answer=3,
        explanation=(
            'A stoic endures pain and pleasure without showing either, which is exactly '
            'indifference to both. A fatalist believes events are fixed; an eccentric is '
            'merely unconventional. '
        ),
    ),
    dict(
        id='jip25-va-14', topic='Antonym',
        prompt=(
            'Pick the antonym of the word ENTREATY\n'
        ),
        options=[
            'Immense',
            'Command',
            'Request',
            'Hatred',
        ], answer=1,
        explanation=(
            'An entreaty is a humble, earnest request. Its opposite is a command, which '
            'claims authority rather than pleading. Request is a synonym, not an antonym. '
        ),
    ),
    dict(
        id='jip25-va-15', topic='Grammatical Error',
        prompt=(
            'Identify the error in the sentence given below.\n'
            '1. After knowing truth / 2. they took the right decision / 3. in the matter / 4. and punished the real culprits.\n'
        ),
        options=[
            '1',
            '2',
            '3',
            '4',
        ], answer=0,
        explanation=(
            "'Truth' here is a particular, identified truth, so it needs the definite "
            "article: 'After knowing the truth'. The other parts read correctly. "
        ),
    ),
    dict(
        id='jip25-va-16', topic='Synonym',
        prompt=(
            'Pick the synonym of the word PROSCRIBE\n'
        ),
        options=[
            'Torture',
            'Forbid',
            'Progressive',
            'Elemental',
        ], answer=1,
        explanation=(
            'To proscribe is to forbid something officially, which is why proscribed '
            "organisations are banned ones. The resemblance to 'prescribe' is the trap. "
        ),
    ),
    dict(
        id='jip25-va-17', topic='Active & Passive',
        prompt=(
            'In the following question, a sentence has been given in passive voice. Out of the four given alternatives, select the one which best expresses the same sentence in active voice.\n'
            '"A good deal of money will be made by the investment."\n'
        ),
        options=[
            'The investment has made a good deal of money.',
            'The investment will be making a good deal of money.',
            'The investment has been making a good deal of money.',
            'The investment will make a good deal of money.',
        ], answer=3,
        explanation=(
            "The passive is in the simple future ('will be made'), so the active must "
            "also be in the simple future: 'The investment will make a good deal of "
            "money.' The other options change the tense to perfect or continuous. "
        ),
    ),
    dict(
        id='jip25-va-18', topic='Spelling',
        prompt=(
            'Pick the word with the correct spelling\n'
        ),
        options=[
            'Lieutinant',
            'Lieutenant',
            'Leftinant',
            'Leutenant',
        ], answer=1,
        explanation=(
            "The correct spelling is 'Lieutenant', the military rank. The others misplace "
            'the vowel sounds in the middle syllables. '
        ),
    ),
    dict(
        id='jip25-va-19', topic='Grammatical Error',
        prompt=(
            'In the following sentence, find out which part of the sentence has an error and select the appropriate option.\n'
            '"The patient died / despite he had received / the best medical help / from the hospital staff."\n'
        ),
        options=[
            'The patient died',
            'despite he had received',
            'the best medical help',
            'from the hospital staff.',
        ], answer=1,
        explanation=(
            "'Despite' is a preposition and cannot introduce a clause with its own "
            "subject and verb. It needs either 'although he had received' or 'despite "
            "having received'. "
        ),
    ),
    dict(
        id='jip25-va-20', topic='Phrases',
        prompt=(
            'In the question, the sentence has two blanks: each blank indicating that something has been omitted. Choose the set of words for the blanks which best fits the meaning of the sentence as a whole.\n'
            '"The ______ of new projects in the energy sector is ______ not only on low cost or profitability of the project but also on sustainability".\n'
        ),
        options=[
            'planning, vulnerable',
            'occurrence, premised',
            'initiation, dependent',
            'starting, possible',
        ], answer=2,
        explanation=(
            "'Initiation' names the act of beginning projects, and 'is dependent on' is "
            'the standard collocation for a decision that rests on several conditions. '
            "'Vulnerable' and 'possible' do not take 'on' this way. "
        ),
    ),
    dict(
        id='jip25-va-21', topic='Tenses',
        prompt=(
            'Pick the most appropriate word to fill (iv) in the given passage.\n'
        ),
        options=[
            'follow',
            'follows',
            'followed',
            'following',
        ], answer=1,
        passage=(
            'Unlike, (i) Britain, the Indian Constitution has a Bill of Rights. This was a break with the past and the roots of the change lay in the history of the Indian freedom.\n\n'
            'Prior to the enactment of the Parliamentary Act of 1935, demands were made (ii) India for the incorporation into the Act a Bill of Rights. This demand was rejected by the British Government following its own tradition that freedom was best preserved not by constitutional provisions but by adherence to the rule of law and to unwritten practices and conventions. This was not (iii) to the Indian mind which had long suffered from discriminations, disabilities and oppressive acts of the foreign rulers.\n\n'
            'To Indians, as to most modern minds, a Bill of Rights was an essential feature of a complete Constitution. It has been said that "the Indian reaction" (in enacting the Bill of Rights), "like the American reaction, is in large measure a product of the British rule." The Indian Bill of Rights (iv), in a certain measure, the pattern of the Constitution of the United States of America, but it has also borrowed (v) from other Constitutions, and some of its provisions are indicative of the peculiar difficulties of the institutions of the country itself.\n\n'
        ),
        explanation=(
            "The subject of (iv) is 'The Indian Bill of Rights', a singular noun, and the "
            'statement is a general truth about the document, so the verb is the singular '
            "present 'follows'. "
        ),
    ),
    dict(
        id='jip25-va-22', topic='Parts of Speech',
        prompt=(
            'Pick the most appropriate word to fill (v) in the given passage.\n'
        ),
        options=[
            'large',
            'largest',
            'largely',
            'largly',
        ], answer=2,
        passage=(
            'Unlike, (i) Britain, the Indian Constitution has a Bill of Rights. This was a break with the past and the roots of the change lay in the history of the Indian freedom.\n\n'
            'Prior to the enactment of the Parliamentary Act of 1935, demands were made (ii) India for the incorporation into the Act a Bill of Rights. This demand was rejected by the British Government following its own tradition that freedom was best preserved not by constitutional provisions but by adherence to the rule of law and to unwritten practices and conventions. This was not (iii) to the Indian mind which had long suffered from discriminations, disabilities and oppressive acts of the foreign rulers.\n\n'
            'To Indians, as to most modern minds, a Bill of Rights was an essential feature of a complete Constitution. It has been said that "the Indian reaction" (in enacting the Bill of Rights), "like the American reaction, is in large measure a product of the British rule." The Indian Bill of Rights (iv), in a certain measure, the pattern of the Constitution of the United States of America, but it has also borrowed (v) from other Constitutions, and some of its provisions are indicative of the peculiar difficulties of the institutions of the country itself.\n\n'
        ),
        explanation=(
            "The word must modify 'has borrowed', a verb, so it has to be an adverb: "
            "'largely' means to a great extent. 'Large' is an adjective and 'largly' is "
            'misspelt. '
        ),
    ),
    dict(
        id='jip25-va-23', topic='Parts of Speech',
        prompt=(
            'Pick the most appropriate word to fill (ii) in the given passage.\n'
        ),
        options=[
            'on behalf',
            'behalf of',
            'on the behalf of',
            'on behalf of',
        ], answer=3,
        passage=(
            'Unlike, (i) Britain, the Indian Constitution has a Bill of Rights. This was a break with the past and the roots of the change lay in the history of the Indian freedom.\n\n'
            'Prior to the enactment of the Parliamentary Act of 1935, demands were made (ii) India for the incorporation into the Act a Bill of Rights. This demand was rejected by the British Government following its own tradition that freedom was best preserved not by constitutional provisions but by adherence to the rule of law and to unwritten practices and conventions. This was not (iii) to the Indian mind which had long suffered from discriminations, disabilities and oppressive acts of the foreign rulers.\n\n'
            'To Indians, as to most modern minds, a Bill of Rights was an essential feature of a complete Constitution. It has been said that "the Indian reaction" (in enacting the Bill of Rights), "like the American reaction, is in large measure a product of the British rule." The Indian Bill of Rights (iv), in a certain measure, the pattern of the Constitution of the United States of America, but it has also borrowed (v) from other Constitutions, and some of its provisions are indicative of the peculiar difficulties of the institutions of the country itself.\n\n'
        ),
        explanation=(
            "The fixed idiom is 'on behalf of', meaning as the representative of. 'On the "
            "behalf of' adds an article the idiom does not take, and the other two are "
            'fragments of it. '
        ),
    ),
    dict(
        id='jip25-va-24', topic='Parts of Speech',
        prompt=(
            'Pick the most appropriate word to fill (iii) in the given passage.\n'
        ),
        options=[
            'accepted',
            'accepting',
            'acceptable',
            'acceptably',
        ], answer=2,
        passage=(
            'Unlike, (i) Britain, the Indian Constitution has a Bill of Rights. This was a break with the past and the roots of the change lay in the history of the Indian freedom.\n\n'
            'Prior to the enactment of the Parliamentary Act of 1935, demands were made (ii) India for the incorporation into the Act a Bill of Rights. This demand was rejected by the British Government following its own tradition that freedom was best preserved not by constitutional provisions but by adherence to the rule of law and to unwritten practices and conventions. This was not (iii) to the Indian mind which had long suffered from discriminations, disabilities and oppressive acts of the foreign rulers.\n\n'
            'To Indians, as to most modern minds, a Bill of Rights was an essential feature of a complete Constitution. It has been said that "the Indian reaction" (in enacting the Bill of Rights), "like the American reaction, is in large measure a product of the British rule." The Indian Bill of Rights (iv), in a certain measure, the pattern of the Constitution of the United States of America, but it has also borrowed (v) from other Constitutions, and some of its provisions are indicative of the peculiar difficulties of the institutions of the country itself.\n\n'
        ),
        explanation=(
            "The line reads 'This was not ___ to the Indian mind', after 'was', so it "
            "needs an adjective: 'acceptable to' something. 'Accepted' would already be "
            "the verdict rather than the predicate, and the adverb 'acceptably' cannot "
            "follow 'was' here. "
        ),
    ),
    dict(
        id='jip25-va-25', topic='Parts of Speech',
        prompt=(
            'Pick the most appropriate word to fill (i) in the given passage.\n'
        ),
        options=[
            'the',
            'in',
            'on',
            'with',
        ], answer=1,
        passage=(
            'Unlike, (i) Britain, the Indian Constitution has a Bill of Rights. This was a break with the past and the roots of the change lay in the history of the Indian freedom.\n\n'
            'Prior to the enactment of the Parliamentary Act of 1935, demands were made (ii) India for the incorporation into the Act a Bill of Rights. This demand was rejected by the British Government following its own tradition that freedom was best preserved not by constitutional provisions but by adherence to the rule of law and to unwritten practices and conventions. This was not (iii) to the Indian mind which had long suffered from discriminations, disabilities and oppressive acts of the foreign rulers.\n\n'
            'To Indians, as to most modern minds, a Bill of Rights was an essential feature of a complete Constitution. It has been said that "the Indian reaction" (in enacting the Bill of Rights), "like the American reaction, is in large measure a product of the British rule." The Indian Bill of Rights (iv), in a certain measure, the pattern of the Constitution of the United States of America, but it has also borrowed (v) from other Constitutions, and some of its provisions are indicative of the peculiar difficulties of the institutions of the country itself.\n\n'
        ),
        explanation=(
            "'Unlike in Britain' is the comparison the sentence needs: the Indian "
            "Constitution, unlike the position in Britain, has a Bill of Rights. 'Unlike "
            "the Britain' is ungrammatical with a country name and no article is wanted. "
        ),
    ),
    dict(
        id='jip25-va-26', topic='Parajumbles',
        prompt=(
            'Choose the order of the sentences marked A, B, C, D and E that forms a logical paragraph.\n'
            'A. Such an intervention in political reforms in India has got inspiration from the western societies.\n'
            'B. These organisations have emphasised on an approach towards political democracy that is rooted in the idea of civil society.\n'
            "C. The ever-widening group of middle class Indians is using NGOs to come face-to-face with India's poorer and working classes, and to plant the idea of rights and liberties across these communities.\n"
            'D. And while it is still early days here, this trend carries a great deal of promises especially when we consider that the growth of such NGOs has been enabled by a non-partisan middle class with an active interest in political reforms.\n'
            'E. This bottom-up civil consciousness though not rooted in Indian traditions, yet with non-political and non-partisan agenda, can bring in a new kind of democracy in India.\n'
        ),
        options=[
            'C, D, A, B, E',
            'A, E, B, D, C',
            'B, D, E, A, C',
            'E, B, A, D, C',
        ], answer=0,
        explanation=(
            'C opens by naming the group and the NGOs it uses, which is the only sentence '
            "that can start without referring to something already said. D picks up 'such "
            "NGOs' and adds the promise of the trend. A then points to where that "
            'intervention drew inspiration from. E turns to the consequence and B, '
            "closing on 'these organisations', says what approach they have stressed — "
            'pinned last by the demonstrative. '
        ),
    ),
    dict(
        id='jip25-va-27', topic='Parajumbles',
        prompt=(
            'The question below consists of a set of labelled sentences. Out of the four options given below, select the most logical order of the sentences to form a coherent paragraph.\n'
            'A. Yet, he is remembered with reverence and affection as a great reformer.\n'
            'B. People here are generally very open and accept religious and social changes with a positive attitude.\n'
            'C. For instance, Swami Dayanand Saraswati raised his voice against idol worship in Hindu Dharma.\n'
            'D. India is a country which respects spirituality much more than materialism.\n'
        ),
        options=[
            'B, C, D, A',
            'A, C, D, B',
            'C, D, A, B',
            'D, B, C, A',
        ], answer=3,
        explanation=(
            "D is the topic sentence, generalising about India's attitude to "
            'spirituality. B follows with the openness that attitude produces, C gives '
            "the example of Dayanand under 'for instance', and A turns on 'yet' to the "
            'reverence he is still held in. '
        ),
    ),
    dict(
        id='jip25-va-28', topic='Parajumbles',
        prompt=(
            'In the following question a sentence is divided into four parts (A, B, C and D). Rearrange it in the proper sequence in order to make a meaningful sentence.\n'
            'A. or unfair treatment\n'
            'B. affirmative action is a policy\n'
            'C. that tries to make up for past discrimination\n'
            'D. against certain groups of people\n'
        ),
        options=[
            'B, C, A, D',
            'D, B, A, C',
            'C, D, A, B',
            'D, C, B, A',
        ], answer=0,
        explanation=(
            "B introduces the subject and defines it. C carries the relative clause 'that "
            "tries to make up for'. A and D then extend it: discrimination against "
            'certain groups, or unfair treatment against them. The whole reads '
            'affirmative action is a policy that tries to make up for past discrimination '
            'or unfair treatment against certain groups of people. '
        ),
    ),
    dict(
        id='jip25-va-29', topic='Reading Comprehension',
        prompt=(
            'Which of the following statements are true about the given passage?\n'
            'A. The passage presents a robust picture of the publication industry.\n'
            'B. The passage presents a bleak condition of publications in the present age.\n'
            'C. The main idea of the passage is elaborated through juxtaposition.\n'
            'D. The passage is primarily in the present tense with active and occasional passive sentence construction.\n'
        ),
        options=[
            'A and C Only',
            'B and D Only',
            'A, C and D Only',
            'B, C and D Only',
        ], answer=3,
        passage=(
            'One of the peculiarities which distinguish the present age is the multiplication of books. Everyday brings new advertisements of literary undertakings, and we are flattered with repeated promises of growing wise on easier terms than our progenitors. How much either happiness or knowledge is advanced by this multitude of authors, is not very easy to decide.\n\n'
            'He that teaches us anything which we know not before, is undoubtedly to be loved as a benefactor; and he that supplies life with innocent amusement, will certainly be caressed as a pleasing companion.\n\n'
            'But a few of those who fill the world with books have any pretensions to the hope either of pleasing or instructing. They have often no other task than to lay two books before them out of which they compile a third, without any new materials of their own, and with little application of judgement to those which former authors have supplied.\n\n'
            'That all compilations are useless, I do not assert. Particles of science are often widely scattered upon topics very remote from the principal subject, which are often more valuable than formal treatises, and which yet are not known because they are not promised in the title. He that collects those under proper heads is laudably employed; for though he exerts no great abilities in the work, he facilitates the progress of others, and, by making that easy of attainment which is already written, may give some mind more vigorous or more adventurous than his own, leisure for new thoughts and originality of designs.\n\n'
            'But the collections poured lately from the press have seldom been made at any great expense of time or inquiry and therefore only serve to distract choice without supplying any real want.\n\n'
        ),
        explanation=(
            'The passage calls the age one of multiplying books and closes by saying the '
            "recent collections 'only serve to distract choice without supplying any real "
            "want' — bleak, so B. Its argument turns on setting one kind of book against "
            'another, so C. It is written in the present tense with mostly active verbs, '
            "and 'are often widely scattered' is one passive, so D. A is wrong: nobody "
            'could call this a robust picture. '
        ),
    ),
    dict(
        id='jip25-va-30', topic='Reading Comprehension',
        prompt=(
            'Which of the following terms suitably describe the idea stated in the given passage?\n'
            'A. Copyright laws\n'
            'B. Plagiarism\n'
            'C. Duplication\n'
            'D. Innovation\n'
        ),
        options=[
            'A and B Only',
            'B and C Only',
            'A, B and C Only',
            'B, C and D Only',
        ], answer=1,
        passage=(
            'One of the peculiarities which distinguish the present age is the multiplication of books. Everyday brings new advertisements of literary undertakings, and we are flattered with repeated promises of growing wise on easier terms than our progenitors. How much either happiness or knowledge is advanced by this multitude of authors, is not very easy to decide.\n\n'
            'He that teaches us anything which we know not before, is undoubtedly to be loved as a benefactor; and he that supplies life with innocent amusement, will certainly be caressed as a pleasing companion.\n\n'
            'But a few of those who fill the world with books have any pretensions to the hope either of pleasing or instructing. They have often no other task than to lay two books before them out of which they compile a third, without any new materials of their own, and with little application of judgement to those which former authors have supplied.\n\n'
            'That all compilations are useless, I do not assert. Particles of science are often widely scattered upon topics very remote from the principal subject, which are often more valuable than formal treatises, and which yet are not known because they are not promised in the title. He that collects those under proper heads is laudably employed; for though he exerts no great abilities in the work, he facilitates the progress of others, and, by making that easy of attainment which is already written, may give some mind more vigorous or more adventurous than his own, leisure for new thoughts and originality of designs.\n\n'
            'But the collections poured lately from the press have seldom been made at any great expense of time or inquiry and therefore only serve to distract choice without supplying any real want.\n\n'
        ),
        explanation=(
            "The passage is about writers who 'lay two books before them out of which "
            "they compile a third, without any new materials of their own'. Copying "
            "others' work is plagiarism, and reproducing what already exists is "
            'duplication, so B and C. Copyright is a legal mechanism the passage never '
            'raises, and innovation is what these writers lack rather than what they do. '
        ),
    ),
    dict(
        id='jip25-va-31', topic='Reading Comprehension',
        prompt=(
            'Which of the following statements are true about the given passage?\n'
            'A. The writer condemns the vanity publications devoid of new ideas.\n'
            'B. Though the writer acknowledges the contribution of the genuine writers, he appears to be worried about the prevailing publications.\n'
            'C. The writer denigrates and outrightly rejects the compilation works in general.\n'
            'D. Instead of being totally against the compilations, the writer opines that such works could be substantially useful, if they are done properly.\n'
        ),
        options=[
            'A and B Only',
            'A and D Only',
            'A, B and D Only',
            'B, C and D Only',
        ], answer=2,
        passage=(
            'One of the peculiarities which distinguish the present age is the multiplication of books. Everyday brings new advertisements of literary undertakings, and we are flattered with repeated promises of growing wise on easier terms than our progenitors. How much either happiness or knowledge is advanced by this multitude of authors, is not very easy to decide.\n\n'
            'He that teaches us anything which we know not before, is undoubtedly to be loved as a benefactor; and he that supplies life with innocent amusement, will certainly be caressed as a pleasing companion.\n\n'
            'But a few of those who fill the world with books have any pretensions to the hope either of pleasing or instructing. They have often no other task than to lay two books before them out of which they compile a third, without any new materials of their own, and with little application of judgement to those which former authors have supplied.\n\n'
            'That all compilations are useless, I do not assert. Particles of science are often widely scattered upon topics very remote from the principal subject, which are often more valuable than formal treatises, and which yet are not known because they are not promised in the title. He that collects those under proper heads is laudably employed; for though he exerts no great abilities in the work, he facilitates the progress of others, and, by making that easy of attainment which is already written, may give some mind more vigorous or more adventurous than his own, leisure for new thoughts and originality of designs.\n\n'
            'But the collections poured lately from the press have seldom been made at any great expense of time or inquiry and therefore only serve to distract choice without supplying any real want.\n\n'
        ),
        explanation=(
            "A holds: the writer condemns compilations 'without any new materials of "
            "their own'. D holds: 'That all compilations are useless, I do not assert' "
            "and 'he that collects those under proper heads is laudably employed'. B "
            'holds too, since he praises those who teach and amuse while worrying about '
            'the rest. C is the one he explicitly denies, so the answer is A, B and D. '
        ),
    ),
    dict(
        id='jip25-va-32', topic='Idioms',
        prompt=(
            'Match the LIST-I with LIST-II\n'
            'LIST-I: A. Be at cross purpose; B. Wheels within wheels; C. Wild goose chase; D. Off the cuff\n'
            'LIST-II: I. secret things; II. not understanding each other; III. without any preparation; IV. foolish effort\n'
            'Choose the correct answer from the options given below:\n'
        ),
        options=[
            'A-I, B-II, C-III, D-IV',
            'A-I, B-IV, C-III, D-II',
            'A-II, B-I, C-IV, D-III',
            'A-IV, B-III, C-II, D-I',
        ], answer=2,
        explanation=(
            'At cross purposes means misunderstanding each other (II). Wheels within '
            'wheels means hidden, complicated motives, that is secret things (I). A wild '
            'goose chase is a hopeless, foolish pursuit (IV). Off the cuff means without '
            'preparation (III). '
        ),
    ),
    dict(
        id='jip25-va-33', topic='Definition',
        prompt=(
            'Match the LIST-I with LIST-II\n'
            'LIST-I: A. Alias; B. De jure; C. In lieu of; D. Pro rata\n'
            'LIST-II: I. in proportion; II. in the place of something; III. as a matter of legal rights; IV. second name\n'
            'Choose the correct answer from the options given below:\n'
        ),
        options=[
            'A-I, B-II, C-III, D-IV',
            'A-IV, B-III, C-II, D-I',
            'A-III, B-II, C-IV, D-I',
            'A-IV, B-III, C-I, D-II',
        ], answer=1,
        explanation=(
            'Alias is a second name (IV). De jure means as a matter of legal right (III). '
            'In lieu of means in place of something (II). Pro rata means in proportion '
            '(I). '
        ),
    ),
    dict(
        id='jip25-va-34', topic='Tenses',
        prompt=(
            'Match the LIST-I with LIST-II\n'
            'LIST-I: A. The team had won the match.; B. The team won the match.; C. The team had been winning the match.; D. The team was winning the match.\n'
            'LIST-II: I. Simple past tense; II. Past continuous tense; III. Past perfect tense; IV. Past perfect continuous tense\n'
            'Choose the correct answer from the options given below:\n'
        ),
        options=[
            'A-I, B-II, C-III, D-IV',
            'A-II, B-III, C-IV, D-I',
            'A-III, B-I, C-IV, D-II',
            'A-IV, B-I, C-II, D-III',
        ], answer=2,
        explanation=(
            "'Had won' is the past perfect (III); 'won' is the simple past (I); 'had been "
            "winning' is the past perfect continuous (IV); 'was winning' is the past "
            'continuous (II). '
        ),
    ),
]

ITEMS = {"qa": QA, "lr": LR, "varc": VA}
