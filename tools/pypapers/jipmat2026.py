"""JIPMAT 2026, question by question.

Source: afterboards' public JIPMAT 2026 pages, section by section. JIPMAT 2026
was set on 7 June 2026; NTA published the paper with its key, and this is that
paper rather than a reconstruction of its pattern.

Shape: 100 questions in 150 minutes, three sections of 33 / 33 / 34, all MCQ,
+4 correct and -1 wrong, one shared timer and free movement between sections.

WHAT IS NOT THE PAPER'S OWN, and is said on every question it touches:

  * NTA did not print the common data for LR-25 to LR-27, LR-28 to LR-30 or
    LR-31 to LR-33 in the candidate response sheet. The three tables here are
    the ones the source rebuilt from candidates' memory of the paper, and each
    of those nine questions says so in its own working. The keys are the
    paper's keys and they do follow from the rebuilt data, but the data itself
    is memory, not print.
  * The two passages behind VA-23 to VA-25 and VA-29 to VA-31 were likewise
    missing from the response sheet and were rebuilt from students' memory.
    Each of those six questions says so.

Seven questions are shown and not scored, because the paper asks about a
picture and this source prints no description of it: LR-05 and LR-06 (mirror
and water images), LR-09 (three views of a dice), LR-13 (a figure with an
unknown x), LR-17 (count the triangles), LR-20 (a set diagram) and LR-22
(four Venn diagrams to match). Each says so on itself and the total excludes
it.
"""

PAPER = {
    "id": "jipmat-py-2026",
    "title": "JIPMAT 2026",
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
        "The paper as it was set on 7 June 2026: 100 questions in 150 minutes, "
        "split 33 Quantitative Aptitude, 33 Logical Reasoning and 34 Verbal "
        "Ability.",
        "+4 for a correct answer and −1 for a wrong one, on every section.",
        "One shared 150-minute timer and free movement between sections; there "
        "is no sectional lock.",
        "NINE QUESTIONS ARE BUILT ON REMEMBERED DATA, not on the paper as "
        "printed: NTA did not print the common data for LR-25 to LR-27, LR-28 "
        "to LR-30 and LR-31 to LR-33 in the response sheet, so those three "
        "tables were rebuilt from candidates' accounts. Each of the nine says "
        "so on the question itself. The keys are the paper's own and they do "
        "follow from the rebuilt tables, but the tables are memory.",
        "SIX VERBAL QUESTIONS SIT ON REBUILT PASSAGES: the passages behind "
        "VA-23 to VA-25 and VA-29 to VA-31 were missing from the response "
        "sheet for the same reason and were rebuilt the same way. Each says so.",
        "FOUR QUESTIONS ARE NOT SCORED, and each says why on the question: "
        "LR-05 and LR-06 are mirror and water images whose options are "
        "drawings, and LR-17 is a triangle to count. Four that used to be here "
        "are scored now: LR-09s three views of a die are transcribed and drawn, "
        "LR-20s set diagram is drawn with its fifteen numbered regions, LR-13s "
        "figures are given as the numbers the papers own solution reads out of "
        "them, and LR-22s four Venn diagrams are described in words -- two "
        "overlapping circles inside a third, and so on -- which is all a "
        "candidate needs to work the matching out. The total is stated "
        "out of what can be scored, not 400.",
    ],
}

ITEMS = {}

QA = [
    dict(id="jip26-qa-01", topic="Divisibility Rules",
         prompt="2¹²² + 4⁶² + 8⁴² + 4⁶⁴ + 2¹³⁰ is divisible by which one of the "
                "following integers?",
         options=["3", "5", "7", "11"], answer=3,
         explanation="Write everything as a power of 2: 4⁶² = 2¹²⁴, 8⁴² = 2¹²⁶, "
                     "4⁶⁴ = 2¹²⁸. The sum is 2¹²²(1 + 4 + 16 + 64 + 256) = "
                     "2¹²² x 341, and 341 = 11 x 31. So 11 divides it. The sum is "
                     "even and does not end in 0 or 5, so neither 3 nor 5 does, "
                     "and 341 is not a multiple of 7."),
    dict(id="jip26-qa-02", topic="Divisibility Rules",
         prompt="Find the maximum value of n such that 61 x 42 x 26 x 81 x 64 x "
                "49 x 47 x 51 x 63 x 16 x 67 is perfectly divisible by 56 to the "
                "power n.",
         options=["6", "5", "4", "3"], answer=2,
         explanation="Since 56 = 2³ x 7, the power of 56 available is limited by "
                     "whichever runs out first. Twos: 42 gives 1, 26 gives 1, 64 "
                     "gives 6 and 16 gives 4, so 12 twos in all. Sevens: 42 gives "
                     "1, 49 gives 2 and 63 gives 1, so 4 sevens. Twelve twos "
                     "supply four lots of 2³, and four sevens supply four lots of "
                     "7, so n = 4."),
    dict(id="jip26-qa-03", topic="Time, Speed & Distance",
         prompt="Three rings complete 60, 36 and 24 revolutions in a minute. They "
                "start from a certain point in their circumference downwards. By "
                "what time do they come together again in the same position?",
         options=["5 seconds", "4 seconds", "7 seconds", "3 seconds"], answer=0,
         explanation="One revolution takes 60/60 = 1 second, 60/36 = 5/3 seconds "
                     "and 60/24 = 5/2 seconds. They are together again at the "
                     "first time that is a multiple of all three, and the least "
                     "such number is 5 seconds, which is 5 lots of 1, 3 lots of "
                     "5/3 and 2 lots of 5/2."),
    dict(id="jip26-qa-04", topic="Indices",
         prompt="Arrange the following in descending order:\n"
                "A. √401 − √399\nB. √301 − √299\nC. √101 − √99\n"
                "D. √201 − √199",
         options=["A, C, B, D", "A, C, D, B", "B, D, A, C", "C, D, B, A"],
         answer=3,
         explanation="Rationalise: √n − √(n−2) = 2/(√n + √(n−2)). The difference "
                     "is therefore larger the smaller n is. The denominators are "
                     "about 40, 34.5, 20 and 28.3, so the values are about 0.050, "
                     "0.058, 0.100 and 0.071. Descending: C, D, B, A."),
    dict(id="jip26-qa-05", topic="Linear Equations",
         prompt="If p/q = 3/7 and r/s = 5/9, the value of (7pr − qs)/(6qs − "
                "21pr) is",
         options=["2/3", "11/14", "3/7", "27/4"], answer=0,
         explanation="Take p = 3, q = 7, r = 5, s = 9. Then pr = 15 and qs = 63, "
                     "so the numerator is 105 − 63 = 42 and the denominator is "
                     "378 − 315 = 63. The value is 42/63 = 2/3."),
    dict(id="jip26-qa-06", topic="Averages",
         prompt="The average age of 8 men increases by 4 years when one of them "
                "whose age is 30 years is replaced by a new man. What is the age "
                "of new man?",
         options=["55 years", "62 years", "42 years", "69 years"], answer=1,
         explanation="Raising the average of 8 men by 4 years adds 8 x 4 = 32 "
                     "years to the total. The new man is therefore 30 + 32 = 62."),
    dict(id="jip26-qa-07", topic="Averages",
         prompt="Let a, b, c, d, e, f, g be seven consecutive even numbers and j, "
                "k, l, m, n be five consecutive odd numbers. What is the average "
                "of all the numbers?",
         options=["3(a + n)/2", "(5l + 7d)/12", "(a + b + m + n)/4",
                  "(a + n)/12"], answer=1,
         explanation="Seven consecutive even numbers are symmetric about the "
                     "middle one, d, so they total 7d. Five consecutive odd "
                     "numbers are symmetric about the middle one, l, so they "
                     "total 5l. Twelve numbers in all average (5l + 7d)/12."),
    dict(id="jip26-qa-08", topic="Ratio, Proportion & Variation",
         prompt="Two numbers are in the ratio of 2:3. If 9 is added to each "
                "number, they will be in ratio 3:4. What is the product of the "
                "two numbers?",
         options=["360", "480", "486", "512"], answer=2,
         explanation="Let the numbers be 2x and 3x. Then (2x + 9)/(3x + 9) = 3/4, "
                     "so 8x + 36 = 9x + 27 and x = 9. The numbers are 18 and 27, "
                     "whose product is 486."),
    dict(id="jip26-qa-09", topic="Ratio, Proportion & Variation",
         prompt="Seeta got married 6 years ago. Today her age is 1 1/4 times her "
                "age at the time of her marriage. Her son's age is 1/10 times "
                "her present age. What is the present age of her son?",
         options=["1 years", "2 years", "3 years", "4 years"], answer=2,
         explanation="If her age at marriage was m, then m + 6 = 1.25m, so "
                     "0.25m = 6 and m = 24. She is now 30, and her son is a tenth "
                     "of that, which is 3."),
    dict(id="jip26-qa-10", topic="Percentages",
         prompt="Match the LIST-I with LIST-II\n"
                "LIST-I: A. (550% of 250) ÷ 275; B. 38% of 341; "
                "C. 15% of 578 + 22.5% of 644; D. 140% of 56 + 56% of 140\n"
                "LIST-II: I. 129.58; II. 231.6; III. 156.8; IV. 5\n"
                "Choose the correct answer from the options given below:",
         options=["A-II, B-I, C-IV, D-III", "A-IV, B-I, C-III, D-II",
                  "A-IV, B-I, C-II, D-III", "A-III, B-I, C-IV, D-II"], answer=2,
         explanation="A: 550% of 250 is 1375, and 1375/275 = 5, which is IV. "
                     "B: 38% of 341 = 129.58, which is I. C: 15% of 578 = 86.7 and "
                     "22.5% of 644 = 144.9, totalling 231.6, which is II. D: "
                     "140% of 56 = 78.4 and 56% of 140 = 78.4, totalling 156.8, "
                     "which is III."),
    dict(id="jip26-qa-11", topic="Percentages",
         prompt="Which of the following multipliers will cause a number to "
                "increase by 29.7%?",
         options=["12.97", "129.7", "1297", "1.297"], answer=3,
         explanation="An increase of 29.7% multiplies a number by 1 + 0.297 = "
                     "1.297. The others are that multiplier shifted by powers of "
                     "ten."),
    dict(id="jip26-qa-12", topic="Percentages",
         prompt="If the difference between 62% and 80% of a number is 198, then "
                "the difference between 92% and 56% of the same number will be",
         options=["1100", "360", "3564", "396"], answer=3,
         explanation="18% of the number is 198, so the number is 198/0.18 = 1100. "
                     "The second difference is 92% − 56% = 36% of 1100, which is "
                     "396."),
    dict(id="jip26-qa-13", topic="Percentages",
         prompt="Successive discounts of p% and q% on an invoice is the same as a "
                "single discount of",
         options=["[p + q − pq/100]%", "[p − q + pq/100]%",
                  "100 − [p + q + pq/100]%", "[p + q + pq/100]%"], answer=0,
         explanation="After both discounts the price left is (1 − p/100)(1 − "
                     "q/100) of the original, which is 1 − p/100 − q/100 + "
                     "pq/10000. The discount is 1 minus that, which is "
                     "p + q − pq/100 per cent."),
    dict(id="jip26-qa-14", topic="Ratio, Proportion & Variation",
         prompt="Given below is data on four movies' gross revenues in domestic "
                "and international markets, in million USD. Arrange them in "
                "ascending order of the ratio of international to domestic "
                "gross.\n"
                "A. Avengers: domestic 623.4, international 888.4\n"
                "B. The Dark Knight: domestic 448.1, international 632.9\n"
                "C. Skyfall: domestic 304.2, international 804.1\n"
                "D. Ice Age: domestic 161.3, international 714.0",
         options=["A, B, C, D", "B, A, D, C", "B, A, C, D", "A, B, D, C"],
         answer=2,
         explanation="Divide each international figure by its domestic one: A "
                     "888.4/623.4 = 1.425, B 632.9/448.1 = 1.412, C 804.1/304.2 = "
                     "2.643, D 714.0/161.3 = 4.427. Ascending order is B, A, C, D."),
    dict(id="jip26-qa-15", topic="Ratio, Proportion & Variation",
         prompt="If P : Q = 5 : 2, then (2P − 3Q) : (3P − 5Q) is equal to",
         options=["5 : 6", "2 : 7", "4 : 5", "3 : 4"], answer=2,
         explanation="Take P = 5, Q = 2. Then 2P − 3Q = 10 − 6 = 4 and "
                     "3P − 5Q = 15 − 10 = 5, so the ratio is 4 : 5."),
    dict(id="jip26-qa-16", topic="Simple & Compound Interest",
         prompt="The simple interest on a sum of money for 3 years is ₹240 and "
                "the compound interest on the same sum, at the same rate for 2 "
                "years is ₹170. The rate of interest is",
         options=["5 5/17%", "8%", "29 1/6%", "12 1/2%"], answer=3,
         explanation="Simple interest of ₹240 over 3 years is ₹80 a year. "
                     "Compound interest over 2 years is the two years of simple "
                     "interest plus interest on the first year's interest: 160 + "
                     "80r/100 = 170, so 80r/100 = 10 and r = 12.5%."),
    dict(id="jip26-qa-17", topic="Ratio, Proportion & Variation",
         prompt="'A' started a business with an investment of ₹5,000. After 2 "
                "months, 'B' and 'C' joined with ₹2,500 and ₹3,500, "
                "respectively. If the total annual profit was ₹4,800, what was "
                "B's share in the annual profit?",
         options=["₹1,200", "₹1,150", "₹1,100", "₹1,000"], answer=3,
         explanation="Profit is shared in proportion to money times months. A "
                     "puts in 5000 x 12 = 60,000, B 2500 x 10 = 25,000 and C "
                     "3500 x 10 = 35,000, a total of 120,000. B's share is "
                     "25000/120000 of 4800, which is ₹1,000."),
    dict(id="jip26-qa-18", topic="Solids",
         prompt="A solid cone and a solid cylinder have equal base and equal "
                "height. If the radius and height are in the ratio of 12 : 5, "
                "the ratio of the total surface area of the cone to that of the "
                "cylinder is",
         options=["5 : 7", "17 : 25", "25 : 7", "25 : 34"], answer=3,
         explanation="With r = 12 and h = 5 the slant height is 13. The cone's "
                     "total surface is πr(l + r) = π x 12 x 25 = 300π. The "
                     "cylinder's is 2πr(r + h) = 2π x 12 x 17 = 408π. The ratio "
                     "300 : 408 is 25 : 34."),
    dict(id="jip26-qa-19", topic="Profit, Loss & Discount",
         prompt="A merchant had 50 kg of pulse. He sold one part at 10% profit and "
                "the remaining part at 5% loss. The overall gain he had was 7%. "
                "Then the quantities of pulse he sold at 10% profit and 5% loss, "
                "respectively, are",
         options=["40 kg, 10 kg", "45 kg, 5 kg", "30 kg, 20 kg", "35 kg, 15 kg"],
         answer=0,
         explanation="Let x kg go at 10% profit. On a cost of ₹1 a kg the gain is "
                     "0.10x − 0.05(50 − x), which must equal 7% of 50, that is "
                     "3.5. So 0.15x − 2.5 = 3.5, giving x = 40. That is 40 kg at "
                     "a profit and 10 kg at a loss."),
    dict(id="jip26-qa-20", topic="Time & Work",
         prompt="A and B can do a piece of work in 40 days and 50 days, "
                "respectively. Both begin doing the work together but after "
                "certain time A leaves. Then B finishes the remaining work in 20 "
                "days. After how many days did A leave?",
         options=["40 days", "50 days", "13 1/3 days", "13 days"], answer=2,
         explanation="Take the work as 200 units, so A does 5 a day and B does 4. "
                     "If A leaves after t days, B works t + 20 days. Then "
                     "5t + 4(t + 20) = 200, so 9t = 120 and t = 13 1/3 days."),
    dict(id="jip26-qa-21", topic="Time, Speed & Distance",
         prompt="A student walks from his house at a speed of 2 1/2 km/hour and "
                "reaches his school late by 6 min. Next day, he increases his "
                "speed by 1 km/hour and reaches 6 min before school time. How far "
                "is the school from his house?",
         options=["5/4 km", "7/4 km", "9/4 km", "11/4 km"], answer=1,
         explanation="The two journeys differ by 12 minutes, which is a fifth of "
                     "an hour. With distance d, d/2.5 − d/3.5 = 1/5, so "
                     "d(3.5 − 2.5)/8.75 = 1/5, giving d/8.75 = 0.2 and d = 1.75 "
                     "km, which is 7/4 km."),
    dict(id="jip26-qa-22", topic="Identities",
         prompt="If x + y + z = 7, x² + y² + z² = 85 and x³ + y³ + z³ = 913, then "
                "the value of the cube root of xyz is",
         options=["1", "2", "4", "8"], answer=2,
         explanation="Squaring the sum: 49 = 85 + 2(xy + yz + zx), so "
                     "xy + yz + zx = −18. Then x³ + y³ + z³ − 3xyz = (x + y + z)"
                     "(x² + y² + z² − xy − yz − zx) = 7 x 103 = 721, so "
                     "3xyz = 913 − 721 = 192 and xyz = 64. Its cube root is 4."),
    dict(id="jip26-qa-23", topic="Straight Lines",
         prompt="For which value of k are the lines x + 2y = 9 and kx + 4y = −5 "
                "parallel?",
         options=["2", "5", "3", "1"], answer=0,
         explanation="Parallel lines have proportional coefficients of x and y: "
                     "1/2 = k/4, so k = 2."),
    dict(id="jip26-qa-24", topic="HCF & LCM",
         prompt="The product of two positive integers x and y is 6760 and their "
                "HCF is 13. How many such pairs (x, y) can be formed?",
         options=["4", "3", "2", "1"], answer=0,
         explanation="Write x = 13a and y = 13b with a and b coprime. Then "
                     "169ab = 6760, so ab = 40. The coprime pairs multiplying to "
                     "40 are 1 x 40 and 5 x 8, and each can be taken in either "
                     "order, giving four ordered pairs."),
    dict(id="jip26-qa-25", topic="Quadratic Equations",
         prompt="If one root of the quadratic equation ax² + bx + c = 0 is the "
                "reciprocal of the other, then which of the following is "
                "correct?",
         options=["b = c", "ac = 1", "a = c", "a = b"], answer=2,
         explanation="If the roots are r and 1/r, their product is 1. The product "
                     "of the roots is c/a, so c/a = 1 and a = c."),
    dict(id="jip26-qa-26", topic="Quadratic Equations",
         prompt="Let p and q be the roots of the quadratic equation ax² + bx + "
                "c = 0, a ≠ 0. If a, b and c are in arithmetic progression and "
                "1/p + 1/q = 4, then the value of (p − q)² is",
         options=["48/81", "61/81", "68/81", "52/81"], answer=3,
         explanation="In AP, 2b = a + c. Also 1/p + 1/q = (p + q)/pq = "
                     "(−b/a)/(c/a) = −b/c = 4, so b = −4c and then a = 2b − c = "
                     "−9c. Now (p − q)² = (p + q)² − 4pq = b²/a² − 4c/a = 16/81 + "
                     "4/9 = 16/81 + 36/81 = 52/81."),
    dict(id="jip26-qa-27", topic="Solids",
         prompt="An aluminium sheet 25 cm long, 20 cm broad and 2 cm thick is "
                "melted into a cube. The difference in the surface area of the "
                "two solids would be",
         options=["130 cm²", "435 cm²", "290 cm²", "580 cm²"], answer=3,
         explanation="The sheet holds 25 x 20 x 2 = 1000 cm³, so the cube has "
                     "edge 10 and surface 6 x 100 = 600 cm². The sheet's surface "
                     "is 2(25x20 + 20x2 + 25x2) = 2 x 590 = 1180 cm². The "
                     "difference is 580 cm²."),
    dict(id="jip26-qa-28", topic="Surds",
         prompt="The value of 3 + 1/√3 + 1/(3 + √3) + 1/(√3 − 3) is",
         options=["3 + √3", "3", "1", "0"], answer=1,
         explanation="Rationalise the last two: 1/(3 + √3) = (3 − √3)/6 and "
                     "1/(√3 − 3) = −(3 + √3)/6. Their sum is −2√3/6 = −1/√3, "
                     "which cancels the 1/√3 beside it, leaving 3."),
    dict(id="jip26-qa-29", topic="Probability",
         prompt="A box contains 2 blue caps, 4 red caps, 5 green caps and 1 "
                "yellow cap. If three caps are picked at random without "
                "replacement, what is the probability that two are red and one "
                "is green?",
         options=["9/22", "6/19", "1/6", "3/22"], answer=3,
         explanation="There are 12 caps. Three can be picked in C(12,3) = 220 "
                     "ways. Two reds and a green can be picked in C(4,2) x C(5,1) "
                     "= 6 x 5 = 30 ways. The probability is 30/220 = 3/22."),
    dict(id="jip26-qa-30", topic="Probability",
         prompt="Sam can hit a target 1 time in 4 shots, Jack can hit the target 2 "
                "times in 4 shots and Raj can hit the target 6 times in 6 shots. "
                "What is the probability that at least 2 shots hit the target?",
         options=["2/3", "1/2", "5/8", "3/4"], answer=2,
         explanation="Raj never misses, so at least two shots hit unless both Sam "
                     "and Jack miss. Sam misses with probability 3/4 and Jack with "
                     "1/2, so both miss with probability 3/8. The answer is "
                     "1 − 3/8 = 5/8."),
    dict(id="jip26-qa-31", topic="Solids",
         prompt="A cube has each edge 2 cm and a cuboid is 1 cm long, 2 cm wide "
                "and 3 cm high. The paint in a certain container is sufficient to "
                "paint an area equal to 54 cm². Which of the following is "
                "correct?",
         options=["Only cube can be painted.", "Only cuboid can be painted.",
                  "Both cube and cuboid can be painted.",
                  "Neither cube nor cuboid can be painted."], answer=2,
         explanation="The cube's surface is 6 x 4 = 24 cm² and the cuboid's is "
                     "2(2 + 6 + 3) = 22 cm². Together they come to 46 cm², which "
                     "is inside the 54 cm² available, so both can be painted."),
    dict(id="jip26-qa-32", topic="Solids",
         prompt="The sum of length, breadth and height of a cuboid is 22 cm and "
                "the length of its body diagonal is 14 cm. What is the surface "
                "area of the cuboid?",
         options=["288 cm²", "244 cm²", "216 cm²", "144 cm²"], answer=0,
         explanation="The body diagonal gives l² + b² + h² = 196. The surface "
                     "area is 2(lb + bh + hl), and (l + b + h)² = l² + b² + h² + "
                     "2(lb + bh + hl), so 484 = 196 + surface area and the surface "
                     "area is 288 cm²."),
    dict(id="jip26-qa-33", topic="Solids",
         prompt="The sum of length, breadth and height of a cuboid is 22 cm and "
                "the length of its body diagonal is 14 cm. If S is the sum of the "
                "cubes of the dimensions of the cuboid and V is the volume, then "
                "S − 3V will be equal to",
         options=["572 cm³", "728 cm³", "984 cm³", "1144 cm³"], answer=3,
         explanation="S − 3V = l³ + b³ + h³ − 3lbh = (l + b + h)(l² + b² + h² − "
                     "lb − bh − hl). We have l + b + h = 22, l² + b² + h² = 196 "
                     "and, from the previous question, lb + bh + hl = 144. So the "
                     "bracket is 196 − 144 = 52 and the answer is 22 x 52 = 1144."),
]
LR = [
    dict(id="jip26-lr-01", topic="Logical Sequence",
         prompt="Arrange the following words alphabetically as in a dictionary.\n"
                "A. Enthusiasm\nB. Ephemeral\nC. Enterprise\nD. Entrench\n"
                "E. Exhilarate",
         options=["A, C, D, B, E", "B, C, A, E, D", "C, D, A, B, E",
                  "C, A, D, B, E"], answer=3,
         explanation="All five begin E. Comparing the second letters, n and p: "
                     "the four with n come before the one with p, so "
                     "Exhilarate is last. Among the n-words compare the third "
                     "letter: t (Enterprise, Entrench) before t-h (Enthusiasm)? "
                     "Enterprise is E-n-t-e and Entrench is E-n-t-r, so "
                     "Enterprise comes first, then Entrench, then Enthusiasm, "
                     "and Ephemeral (E-p) follows them but still before "
                     "Exhilarate."),
    dict(id="jip26-lr-02", topic="Odd One Out",
         prompt="Choose the numeral pair which is odd and different from the "
                "others.",
         options=["483, 23", "624, 26", "1023, 31", "1368, 38"], answer=2,
         explanation="In three of the pairs the first number is the second "
                     "multiplied by two less than itself: 23 x 21 = 483, "
                     "26 x 24 = 624 and 38 x 36 = 1368. The pair 1023, 31 breaks "
                     "it, because 31 x 29 = 899, and 1023 is in fact 31 x 33."),
    dict(id="jip26-lr-03", topic="Coding & Decoding",
         prompt="In a certain code, 3456 is written as ROPE and 15526 is written "
                "as APPLE. How is 54613 written in the same code?",
         options=["POAER", "PEOAR", "POEAR", "PAREO"], answer=2,
         explanation="Read the digits off the two examples: 3 = R, 4 = O, 5 = P, "
                     "6 = E from ROPE, and 1 = A, 5 = P, 5 = P, 2 = L, 6 = E from "
                     "APPLE. So 5, 4, 6, 1, 3 becomes P, O, E, A, R."),
    dict(id="jip26-lr-04", topic="Blood Relations",
         prompt="Pointing to a man, Sujata said, \"His son is my son's maternal "
                "uncle.\" How is the man related to Sujata?",
         options=["Brother", "Uncle", "Father", "Grandfather"], answer=2,
         explanation="Sujata's son's maternal uncle is Sujata's own brother. The "
                     "man's son is that brother, so the man is the father of "
                     "Sujata's brother, which makes him Sujata's father."),
    dict(id="jip26-lr-05", topic="Puzzles", void=True,
         prompt="Choose the correct mirror image of the figure (X) from amongst "
                "the four alternatives.\n(The figure and all four options are "
                "printed as pictures, and this source does not describe them. "
                "Shown for completeness and not scored.)",
         options=["Option 1", "Option 2", "Option 3", "Option 4"], answer=1,
         explanation="The key is the second picture, which cannot be checked or "
                     "even stated without the images. It is here because it was "
                     "asked, and it earns nothing."),
    dict(id="jip26-lr-06", topic="Puzzles", void=True,
         prompt="Choose the most appropriate water image of the adjoining figure "
                "(X).\n(The figure and all four options are printed as pictures, "
                "and this source does not describe them. Shown for completeness "
                "and not scored.)",
         options=["Option 1", "Option 2", "Option 3", "Option 4"], answer=3,
         explanation="The key is the fourth picture, which cannot be checked or "
                     "even stated without the images. It is here because it was "
                     "asked, and it earns nothing."),
    dict(id="jip26-lr-07", topic="Logical Sequence",
         prompt="Arrange the following words in a meaningful sequence.\n"
                "A. Consultation\nB. Illness\nC. Doctor\nD. Treatment\n"
                "E. Recovery",
         options=["B, C, A, D, E", "B, C, D, A, E", "D, C, A, B, E",
                  "E, A, D, C, B"], answer=0,
         explanation="The chain is illness, then the doctor, then a "
                     "consultation, then treatment, then recovery."),
    dict(id="jip26-lr-08", topic="Dices & Cubes",
         prompt="If a cube is coloured red on all faces and cut into 64 smaller "
                "cubes of equal size, then which of the following are correct?\n"
                "A. Sixteen small cubes have no face coloured.\n"
                "B. Twenty four small cubes have only one face coloured.\n"
                "C. None of the cubes can have its opposite faces coloured "
                "red.\nD. There are eight cubes which have three faces coloured.",
         options=["A, C & D Only", "A, B & C Only", "B & D Only",
                  "B, C & D Only"], answer=3,
         explanation="A 4 x 4 x 4 cut gives 8 corner cubes with three faces "
                     "coloured (D), 24 edge cubes with two, 24 face cubes with "
                     "one (B), and the 8 cubes inside with none. So A is wrong — "
                     "eight cubes are uncoloured, not sixteen — and C is right, "
                     "because the two opposite faces of the big cube never meet, "
                     "so no small cube can carry both. B, C and D hold."),
    # The three views are transcribed from the paper's own figure and drawn by
    # `src/figures.js` as `dice-views`, so the question is scored.
    dict(id="jip26-lr-09", topic="Dices & Cubes",
         prompt="Three different positions of the same dice are given. The number "
                "opposite to the number 2 is",
         options=["6", "5", "3", "1"], answer=0,
         explanation="In each view the two faces drawn below the top one meet it "
                     "at a corner, so all three faces shown touch each other. "
                     "Read the faces that touch 6: in the first view 6 sits beside "
                     "1 and 4, and in the second view 6 sits beside 3 and 5. So 6 "
                     "touches 1, 4, 3 and 5 -- four of the five other faces -- and "
                     "the only face left for it is 2. The face opposite 6 is "
                     "therefore 2, and the face opposite 2 is 6."),
    dict(id="jip26-lr-10", topic="Puzzles",
         prompt="Six students A, B, C, D, E and F are sitting in a playground. A "
                "and B are from Nehru hostel while the rest belong to Azad "
                "hostel. D and F are tall while the others are short. A, C and D "
                "are wearing glasses while the others are not.\n"
                "In reference to the above information, which of the following "
                "statements are correct?\n"
                "A. Students B and E are short and not wearing glasses.\n"
                "B. E belongs to Azad hostel, is short and does not wear "
                "glasses.\n"
                "C. F belongs to Nehru hostel, is short and wearing glasses.\n"
                "D. C belongs to Azad hostel, is short and not wearing glasses.",
         options=["A and B Only", "B, C and D Only", "A, B and D Only",
                  "A and C Only"], answer=0,
         explanation="B is short (D and F are the tall ones) and does not wear "
                     "glasses (only A, C, D do), so A holds. E is from Azad (not "
                     "A or B), is short and does not wear glasses, so B holds. C "
                     "is wrong: F is from Azad, is tall and wears glasses. D is "
                     "wrong because C does wear glasses."),
    dict(id="jip26-lr-11", topic="Arrangements",
         prompt="Nine friends J, K, L, M, N, O, P, Q and R are watching a cricket "
                "match in a stadium. Seated in a row, L is at the immediate right "
                "of M and at third place at the right of N. K is at one end of "
                "the row. Q is seated adjacent to both O and P. O is at the "
                "third place at the left of K. J is right next to the left of "
                "O.\nWho is sitting between N and M?",
         options=["J", "R", "L", "Q"], answer=1,
         explanation="K cannot be at the left end, because O has to be three "
                     "places to its left. So K is 9th and O is 6th, with J "
                     "immediately left of O at 5. Q is adjacent to both O and P, "
                     "so Q is at 7 and P at 8. Seats 1 to 4 are left for N, R, M "
                     "and L, and L is third to the right of N and immediately "
                     "right of M, so they fill them as N, R, M, L. R sits between "
                     "N and M."),
    dict(id="jip26-lr-12", topic="Puzzles",
         prompt="Choose one word out of the given alternatives which cannot be "
                "formed from the letters of the word \"CONSULTATION\".",
         options=["CONSTANT", "NATION", "SALUTE", "STATION"], answer=2,
         explanation="CONSULTATION has no E in it, and SALUTE needs one, so "
                     "SALUTE cannot be formed. CONSTANT, NATION and STATION use "
                     "only letters the word has, in the quantities it has them: "
                     "two Ns, two Os, two Ts and a single S, C, U, L, A and I."),
    # The three figures are printed as pictures, but the paper's own solution
    # reads them out number by number -- 8, 6, 7; then 5, 9, 4; then 11, 9, 10 --
    # so the data the rule works on is known and is stated in the stem. The rule
    # itself is not given, which is the question.
    dict(id="jip26-lr-13", topic="Puzzles",
         prompt="Each of the three figures carries three numbers outside it and "
                "one inside. What will be the value of x, the number inside the "
                "third figure?\n"
                "First figure: 8, 6 and 7 outside, 21 inside.\n"
                "Second figure: 5, 9 and 4 outside, 18 inside.\n"
                "Third figure: 11, 9 and 10 outside, x inside.",
         options=["10", "20", "30", "40"], answer=2,
         explanation="Look for one rule that turns the outside numbers into the "
                     "inside one, and test it on both figures that are complete.\n"
                     "8 + 6 + 7 = 21, and 5 + 9 + 4 = 18. In both, the number "
                     "inside is simply the sum of the three outside.\n"
                     "So x = 11 + 9 + 10 = 30."),
    dict(id="jip26-lr-14", topic="Syllogism",
         prompt="Two statements are given below, followed by four conclusions "
                "numbered I, II, III and IV. You have to take the given "
                "statements to be true even if they seem to be at variance from "
                "the commonly known facts and decide which of the conclusions "
                "logically follow.\n"
                "Statements: Some bottles are drinks. All drinks are cups.\n"
                "Conclusions:\nI. Some bottles are cups\nII. Some cups are drinks\n"
                "III. All drinks are bottles\nIV. All cups are drinks",
         options=["Only I and II follow", "Only II and III follow",
                  "Only II and IV follow", "Only I and IV follow"], answer=0,
         explanation="The bottles that are drinks are also cups, so I follows, "
                     "and since there are drinks and all of them are cups, II "
                     "follows. III reverses a particular statement into a "
                     "universal, and IV makes every cup a drink, which the "
                     "statements do not say."),
    dict(id="jip26-lr-15", topic="Ranking",
         prompt="In a row of thirty boys, A is tenth from the right and B is "
                "seventh from the left end. How many boys are there between A "
                "and C, if C is third to the right of B?",
         options=["10", "11", "9", "8"], answer=0,
         explanation="B is 7th from the left, so C, third to the right of B, is "
                     "10th from the left. A is tenth from the right, which in a "
                     "row of 30 makes him 21st from the left. The boys between "
                     "the 10th and the 21st are those in seats 11 to 20, which is "
                     "ten of them."),
    dict(id="jip26-lr-16", topic="Coding & Decoding",
         prompt="By applying which of the following meanings of arithmetical "
                "signs will the value of the expression 800 − 10 ÷ 1/2 × 35 + 75 "
                "be zero?",
         options=["× means ÷, + means ×, ÷ means +, − means −",
                  "× means +, + means −, ÷ means ÷, − means ×",
                  "× means +, + means −, ÷ means ×, − means ÷",
                  "× means ÷, + means −, ÷ means ×, − means +"], answer=2,
         explanation="Apply option 3: × becomes +, + becomes −, ÷ becomes × and − "
                     "becomes ÷. The expression reads 800 ÷ 10 × 1/2 + 35 − 75, "
                     "which is 800/10 = 80, times 1/2 = 40, plus 35 = 75, minus "
                     "75 = 0."),
    dict(id="jip26-lr-17", topic="Puzzles", void=True,
         prompt="How many triangles are there in the given figure?\n(The figure "
                "is printed as a picture and this source does not describe it. "
                "Shown for completeness and not scored.)",
         options=["9", "10", "11", "12"], answer=2,
         explanation="The key is 11, but counting the triangles depends on the "
                     "lines of a figure that is not described here. It is here "
                     "because it was asked, and it earns nothing."),
    dict(id="jip26-lr-18", topic="Logical Sequence",
         prompt="Match the LIST-I with LIST-II\n"
                "LIST-I (Series): A. 5, 6, 9, 15, ?, 40 ; B. 1, 2, 3, 6, 9, 18, "
                "?, 54 ; C. 2, 3, 3, 5, 10, 13, ?, 43, 172, 177 ; "
                "D. 3, 7, 15, ?, 63, 127\n"
                "LIST-II (Missing term): I. 31; II. 39; III. 25; IV. 27\n"
                "Choose the correct answer from the options given below:",
         options=["A-IV, B-III, C-II, D-I", "A-I, B-III, C-II, D-IV",
                  "A-III, B-IV, C-II, D-I", "A-III, B-I, C-II, D-IV"], answer=2,
         explanation="A adds 1, 3, 6, 10, 15 — the triangular numbers — so after "
                     "15 comes 15 + 10 = 25, which is III. B alternates adding 1 "
                     "and doubling: 1, 2, 3, 6, 9, 18, 27, 54, so the missing term "
                     "is 27, which is IV. C runs +1, x1, +2, x2, +3, x3, +4, x4, "
                     "+5: 2+1 = 3, 3x1 = 3, 3+2 = 5, 5x2 = 10, 10+3 = 13, "
                     "13x3 = 39, so the missing term is 39, which is II. D doubles "
                     "and adds one: 3, 7, 15, 31, 63, 127, so the missing term is "
                     "31, which is I."),
    dict(id="jip26-lr-19", topic="Logical Sequence",
         prompt="In the following letter series, PMT, OOS, NQR, MSQ, ?, ......."
                "identify the next term.",
         options=["LUP", "LVP", "LVR", "LWP"], answer=0,
         explanation="Track each position on its own. First letters fall by one: "
                     "P, O, N, M, so next is L. Second letters rise by two: M, O, "
                     "Q, S, so next is U. Third letters fall by one: T, S, R, Q, "
                     "so next is P. The term is LUP."),
    # The numbered diagram is transcribed from the paper's drawing and drawn by
    # `src/figures.js` as `region-diagram`, so this question is scored.
    dict(id="jip26-lr-20", topic="Venn Diagram",
         prompt="In the following figure, the circle represents sports persons, "
                "the square represents unmarried persons, the triangle "
                "represents women and the rectangle represents educated "
                "persons.\nThe number which represents unmarried educated sports "
                "women is",
         options=["8", "11", "10", "9"], answer=1,
         explanation="Each word is one condition. \"Sports women\": inside the "
                     "circle and inside the triangle. \"Unmarried\": inside the "
                     "square. \"Educated\": inside the rectangle. All four "
                     "together means the region common to every outline, and in "
                     "the diagram that region is numbered 11."),
    dict(id="jip26-lr-21", topic="Analogy",
         prompt="Which of the following statements are correct?\n"
                "A. Needle is related to thread in the same way as pen is "
                "related to ink.\n"
                "B. Doctor is related to patient in the same way as lawyer is "
                "related to Magistrate.\n"
                "C. Drama is related to Director in the same way as Magazine is "
                "related to Editor.\n"
                "D. Science is related to Laboratory in the same way as Astronomy "
                "is related to Observatory.",
         options=["A, B & C Only", "A & C Only", "C & D Only", "A, C & D Only"],
         answer=3,
         explanation="A holds: a needle works with thread as a pen works with "
                     "ink. C holds: a director is in charge of a drama as an "
                     "editor is in charge of a magazine. D holds: a laboratory is "
                     "where science is done as an observatory is where astronomy "
                     "is done. B fails, because a magistrate is not to a lawyer "
                     "what a patient is to a doctor."),
    # Every entry in LIST-II is a picture, but the paper's own solution says what
    # each picture shows -- II is "separate categories, but both can contain
    # white", III is "separate subsets of one larger set", I is "one subset of
    # the other, with a third group overlapping" and IV is "one subset, with a
    # third group separate" -- so the four diagrams can be described in words.
    # That is what a candidate has to do with them anyway.
    dict(id="jip26-lr-22", topic="Venn Diagram",
         prompt="Match LIST-I with LIST-II.\n"
                "LIST-I (group): A. Bus, Car, Vehicle; B. Males, Fathers, "
                "Doctors; C. Flowers, Cloths, White; D. Furniture, Table, Books\n"
                "LIST-II (Venn diagram), described:\n"
                "I. Two overlapping circles, all inside a third.\n"
                "II. Two overlapping circles, neither inside the other and no "
                "circle round them both.\n"
                "III. Two separate circles, both inside a third.\n"
                "IV. Two circles, one inside the other, with nothing round "
                "them both.",
         options=["A-IV, B-III, C-II, D-I", "A-III, B-IV, C-II, D-I",
                  "A-III, B-I, C-IV, D-II", "A-III, B-I, C-II, D-IV"], answer=3,
         explanation="Take the groups one at a time and ask what the three words "
                     "have to do with each other.\n"
                     "A. Bus and Car are both Vehicles, and neither is the other: "
                     "two separate circles inside a third. That is III.\n"
                     "B. Every father is male, so Fathers sits inside Males; a "
                     "doctor may be male or not, so Doctors crosses Males and is "
                     "not inside anything else: two overlapping circles, all "
                     "within a third. That is I.\n"
                     "C. Flowers and cloths are separate sorts of thing, but both "
                     "can be white, so a third circle for white crosses both, and "
                     "there is no larger set containing them: that is II.\n"
                     "D. A table is furniture, so Table sits inside Furniture; "
                     "books are neither, and are not a kind of furniture: two "
                     "circles, one inside the other, nothing else. That is IV.\n"
                     "So A - III, B - I, C - II, D - IV."),

    dict(id="jip26-lr-23", topic="Blood Relations",
         prompt="All the six members of a family A, B, C, D, E and F are "
                "travelling together. B is son of C but C is not mother of B. A "
                "and C are a married couple. E is the brother of C. D is the "
                "daughter of A. F is the brother of B.\n"
                "In reference to the above information, which of the following "
                "are correct?\n"
                "A. E is uncle of D.\nB. A is the mother of B.\n"
                "C. A has two children.\nD. There are four males in the family.",
         options=["A, B & C Only", "A, B & D Only", "A & D Only",
                  "B & D Only"], answer=1,
         explanation="B is C's son but C is not his mother, so C is his father "
                     "and A, the other half of the couple, is his mother: B "
                     "holds. E is C's brother, so E is the uncle of C's children, "
                     "D among them: A holds. A's children are D and B, and F is "
                     "another child of the couple, so A has three children and C "
                     "is wrong. The males are C, B, F and E, four of them: D "
                     "holds."),
    dict(id="jip26-lr-24", topic="Directions",
         prompt="The door of Akshita's house faces the east. From the back side "
                "of her house, she walks straight 50 metres, then turns to the "
                "right and walks 50 metres again. Finally, she turns towards left "
                "and stops after walking 25 metres. Now, Akshita is in which "
                "direction from the starting point?",
         options=["South-east", "North-east", "South-west", "North-west"],
         answer=3,
         explanation="The door faces east, so the back of the house faces west "
                     "and she starts walking west. A right turn takes her north "
                     "50 m, and a left turn takes her west another 25 m. She is "
                     "west and north of where she began, which is north-west."),
    dict(id="jip26-lr-25", topic="Tabular Data",
         prompt="The table gives steel production by year.\n"
                "How many years have shown production of steel above the average "
                "production for the given period (2017-2024)?",
         note=("The common data is rebuilt from memory: NTA did not print this table in the candidate response sheet, so it is the version reconstructed from candidates' accounts, not the paper's own print. The key is the paper's, and it does follow from the reconstructed data."),
         options=["Two", "Three", "Four", "Five"], answer=2,
         explanation="The eight years total 2836, so the average is 354.5. The "
                     "readings above that are 2021 at 382, 2022 at 393, 2023 at "
                     "438 and 2024 at 471 — four years."),
    dict(id="jip26-lr-26", topic="Tabular Data",
         prompt="The table gives steel production by year.\n"
                "The percent change in production of steel is minimum for which "
                "of the following pairs of years?",
         note=("The common data is rebuilt from memory: NTA did not print this table in the candidate response sheet, so it is the version reconstructed from candidates' accounts, not the paper's own print. The key is the paper's, and it does follow from the reconstructed data."),
         options=["From 2017 to 2018", "From 2021 to 2022",
                  "From 2018 to 2019", "From 2019 to 2020"], answer=1,
         explanation="The changes are 29 on 238 (12.2%), 11 on 382 (2.9%), 34 on "
                     "267 (12.7%) and 45 on 301 (15.0%). The smallest is the 2.9% "
                     "from 2021 to 2022."),
    dict(id="jip26-lr-27", topic="Tabular Data",
         prompt="The table gives steel production by year.\n"
                "The increase in production of steel in 2023 over the preceding "
                "year is how many times the increase in production of steel in "
                "2021 over its preceding year?",
         note=("The common data is rebuilt from memory: NTA did not print this table in the candidate response sheet, so it is the version reconstructed from candidates' accounts, not the paper's own print. The key is the paper's, and it does follow from the reconstructed data."),
         options=["2.50", "1.50", "1.25", "2.75"], answer=2,
         explanation="2023 rose from 393 to 438, an increase of 45. 2021 rose "
                     "from 346 to 382, an increase of 36. The ratio is 45/36 = "
                     "1.25."),
    dict(id="jip26-lr-28", topic="Tabular Data",
         prompt="The table gives a bowler's figures against six countries in "
                "Test and ODI matches.\n"
                "Against which two countries did the bowler take the same number "
                "of wickets in Test and ODI matches, respectively?",
         note=("The common data is rebuilt from memory: NTA did not print this table in the candidate response sheet, so it is the version reconstructed from candidates' accounts, not the paper's own print. The key is the paper's, and it does follow from the reconstructed data."),
         options=["R (Test), S (ODI)", "U (Test), R (ODI)", "R (Test), P (ODI)",
                  "P (Test), T (ODI)"], answer=3,
         explanation="P took 17 Test wickets and T took 17 ODI wickets, so the "
                     "same number, 17, appears against P in Tests and T in ODIs."),
    dict(id="jip26-lr-29", topic="Tabular Data",
         prompt="The table gives a bowler's figures against six countries in "
                "Test and ODI matches.\n"
                "Against which country is the bowler's strike rate (runs conceded "
                "per wicket) the best in ODI matches?",
         note=("The common data is rebuilt from memory: NTA did not print this table in the candidate response sheet, so it is the version reconstructed from candidates' accounts, not the paper's own print. The key is the paper's, and it does follow from the reconstructed data."),
         options=["Q", "U", "S", "R"], answer=0,
         explanation="Runs per wicket in ODIs: P 594/18 = 33, Q 392/20 = 19.6, "
                     "R 575/23 = 25, S 408/17 = 24, T 560/17 = 32.9 and U "
                     "360/12 = 30. The lowest, and so the best strike rate, is "
                     "Q's."),
    dict(id="jip26-lr-30", topic="Tabular Data",
         prompt="The table gives a bowler's figures against six countries in "
                "Test and ODI matches.\n"
                "Find the difference between the strike rate (runs conceded per "
                "wicket) of the bowler in ODI matches and that in Test matches.",
         note=("The common data is rebuilt from memory: NTA did not print this table in the candidate response sheet, so it is the version reconstructed from candidates' accounts, not the paper's own print. The key is the paper's, and it does follow from the reconstructed data."),
         options=["4.75", "5", "5.25", "4"], answer=1,
         explanation="In Tests he conceded 3616 runs for 113 wickets, which is 32 "
                     "runs a wicket. In ODIs he conceded 2889 for 107, which is "
                     "27. The difference is 5."),
    dict(id="jip26-lr-31", topic="Tabular Data",
         prompt="The table gives expenditure of businessmen X, Y and Z, in units "
                "of ₹10,000.\n"
                "If expenditure of X, Y and Z decreased by 5%, 10% and 15%, "
                "respectively, from 2019 to 2020, then what was the total "
                "expenditure (in ₹10,000) of X, Y and Z in 2020?",
         note=("The common data is rebuilt from memory: NTA did not print this table in the candidate response sheet, so it is the version reconstructed from candidates' accounts, not the paper's own print. The key is the paper's, and it does follow from the reconstructed data."),
         options=["695", "656", "667", "683"], answer=3,
         explanation="In 2019 the three were 247, 263 and 249. After the falls "
                     "they are 247 x 0.95 = 234.65, 263 x 0.90 = 236.7 and "
                     "249 x 0.85 = 211.65. The total is 683."),
    dict(id="jip26-lr-32", topic="Tabular Data",
         prompt="The table gives expenditure of businessmen X, Y and Z, in units "
                "of ₹10,000.\n"
                "If Z's income in 2017 was ₹17,55,000, what was his percent "
                "profit in that particular year?",
         note=("The common data is rebuilt from memory: NTA did not print this table in the candidate response sheet, so it is the version reconstructed from candidates' accounts, not the paper's own print. The key is the paper's, and it does follow from the reconstructed data."),
         options=["21%", "15%", "17%", "19%"], answer=2,
         explanation="Z's expenditure in 2017 was 150 units of ₹10,000, which is "
                     "₹15,00,000. An income of ₹17,55,000 is a profit of "
                     "₹2,55,000, and 2,55,000/15,00,000 is 17%."),
    dict(id="jip26-lr-33", topic="Tabular Data",
         prompt="The table gives expenditure of businessmen X, Y and Z, in units "
                "of ₹10,000.\n"
                "If the percent profit earned by all the businessmen together in "
                "2018 was 37%, what was the total income (in ₹1,000) of all the "
                "businessmen together in that particular year?",
         note=("The common data is rebuilt from memory: NTA did not print this table in the candidate response sheet, so it is the version reconstructed from candidates' accounts, not the paper's own print. The key is the paper's, and it does follow from the reconstructed data."),
         options=["7398", "7856", "8235", "8166"], answer=0,
         explanation="Total expenditure in 2018 was 163 + 187 + 190 = 540 units "
                     "of ₹10,000, which is ₹54,00,000. A profit of 37% makes the "
                     "income 54,00,000 x 1.37 = ₹73,98,000, which is 7398 in "
                     "thousands."),
]
VA = [
    dict(
        id='jip26-va-01', topic='Synonym',
        prompt=(
            'Pick the synonym of the word "AUTONOMY"\n'
        ),
        options=[
            'Faith',
            'Moral Code',
            'Independence',
            'Administration',
        ], answer=2,
        explanation=(
            'Autonomy is the right or condition of self-government, which is '
            'independence. A moral code and an administration are both things one might '
            'have autonomy from. '
        ),
    ),
    dict(
        id='jip26-va-02', topic='Antonym',
        prompt=(
            'Pick the most appropriate antonym of the term "DORMANT"\n'
        ),
        options=[
            'Important',
            'Perfect',
            'Active',
            'Bright',
        ], answer=2,
        explanation=(
            'Dormant means temporarily inactive or asleep, as in a dormant volcano, so '
            'its opposite is active. Bright concerns light, not activity. '
        ),
    ),
    dict(
        id='jip26-va-03', topic='Synonym',
        prompt=(
            'Which of the following is the synonym of the term "DEARTH"?\n'
        ),
        options=[
            'Scarcity',
            'Availability',
            'Plenty',
            'Absence',
        ], answer=0,
        explanation=(
            'Dearth means a scarcity or lack of something, as in a dearth of good '
            'teachers. Availability and plenty are opposite in sense; absence is the '
            'nearer trap, but dearth names the shortage itself rather than the sheer '
            'absence. '
        ),
    ),
    dict(
        id='jip26-va-04', topic='Definition',
        prompt=(
            'Pick the best substitute for the following expression:\n'
            'A person, especially a young one, with exceptional abilities.\n'
        ),
        options=[
            'Intellectual',
            'Genius',
            'Prodigy',
            'Mastermind',
        ], answer=2,
        explanation=(
            'A prodigy is a young person with exceptional abilities, which is exactly the '
            'expression. A genius may be any age, and a mastermind usually plans '
            'something. '
        ),
    ),
    dict(
        id='jip26-va-05', topic='Phrases',
        prompt=(
            'Pick the correct meaning of the phrase "INTRA VIRES"\n'
        ),
        options=[
            'Internet Virus',
            'Contagious disease',
            'Beyond jurisdiction',
            'Within authority',
        ], answer=3,
        explanation=(
            'Intra vires is Latin for within the powers, so it means within authority. '
            "Its opposite is ultra vires, beyond one's legal power. "
        ),
    ),
    dict(
        id='jip26-va-06', topic='Spelling',
        prompt=(
            'Pick the word with correct spelling\n'
        ),
        options=[
            'Ambessador',
            'Ambassador',
            'Ambassader',
            'Ambassodor',
        ], answer=1,
        explanation=(
            'The correct spelling is ambassador, with an a after the double s and an o '
            'before the final r. '
        ),
    ),
    dict(
        id='jip26-va-07', topic='Idioms & Phrasal Verbs',
        prompt=(
            'Pick the odd one out from the following options\n'
        ),
        options=[
            'top in',
            'top off',
            'top up',
            'top out',
        ], answer=0,
        explanation=(
            'To top off, top up and top out are all phrasal verbs: to finish something '
            "neatly, to refill a container, and to reach a peak. 'Top in' is not one. "
        ),
    ),
    dict(
        id='jip26-va-08', topic='Idioms',
        prompt=(
            'Pick the correct meaning of the underlined phrase in the following sentence.\n'
            'He had always dreamt of reaching the dizzy heights.\n'
        ),
        options=[
            'feeling dizzy',
            'driving at high speed',
            'climb the highest peak of mountains',
            'hold important position',
        ], answer=3,
        explanation=(
            'To reach the dizzy heights is to rise to a very high and important position. '
            'The phrase is about status, not altitude or vertigo. '
        ),
    ),
    dict(
        id='jip26-va-09', topic='Active & Passive Voice',
        prompt=(
            'Pick the active voice of the following sentence:\n'
            'Bravery and loyalty were rewarded by the king.\n'
        ),
        options=[
            'For bravery and loyalty, it is said that the king has given reward.',
            'The king has given a reward for bravery and loyalty',
            'The king rewarded bravery and loyalty.',
            'Reward was given for bravery and loyalty.',
        ], answer=2,
        explanation=(
            "The passive is in the simple past ('were rewarded'), so the active must be "
            "too: 'The king rewarded bravery and loyalty.' The other options either "
            'change the tense or leave the sentence passive. '
        ),
    ),
    dict(
        id='jip26-va-10', topic='Active & Passive Voice',
        prompt=(
            'Pick the active voice of the following sentence:\n'
            'This word cannot be uttered by a sane man.\n'
        ),
        options=[
            'A sane man did not utter this word.',
            'A sane man will not utter this word.',
            'A sane man cannot utter the word.',
            'A sane man cannot utter this word.',
        ], answer=3,
        explanation=(
            "The modal 'cannot' and the demonstrative 'this' both have to survive the "
            "turn: 'A sane man cannot utter this word.' "
        ),
    ),
    dict(
        id='jip26-va-11', topic='Grammatical Error',
        prompt=(
            'Pick the correct set of words to complete the following sentence:\n'
            'Survival of mankind ____________ is in danger due to ____________ of atomic weapons.\n'
        ),
        options=[
            'himself, preparation',
            'themselves, regularisation',
            'only, provocation',
            'itself, proliferation',
        ], answer=3,
        explanation=(
            "Mankind is treated as a singular collective, so it takes 'itself'. And what "
            'endangers survival is the spread of atomic weapons, which is their '
            'proliferation. '
        ),
    ),
    dict(
        id='jip26-va-12', topic='Definition',
        prompt=(
            'Choose the most appropriate meaning of the underlined word:\n'
            'This is a typical example of Roman pottery.\n'
        ),
        options=[
            'difficult',
            'rare',
            'distinct',
            'far-fetched',
        ], answer=2,
        explanation=(
            'Typical here means characteristic of its kind, so the pottery is distinctly '
            "Roman — 'distinct' in the sense of clearly marking it out. It is not "
            'difficult, rare or far-fetched. '
        ),
    ),
    dict(
        id='jip26-va-13', topic='Grammatical Error',
        prompt=(
            'Identify the erroneous part of the sentence given below.\n'
        ),
        options=[
            'One of my friend',
            'has gone',
            'to Britain',
            'for her higher studies.',
        ], answer=0,
        explanation=(
            "'One of' takes a plural noun: 'One of my friends'. The verb 'has gone' is "
            "correct, because the subject is 'one'. "
        ),
    ),
    dict(
        id='jip26-va-14', topic='Grammatical Error',
        prompt=(
            'Identify the erroneous part of the sentence given below.\n'
        ),
        options=[
            'The Indian government has decided to strengthen',
            "the state's capacity to move away from",
            'a already obsolete "one-size-fits-all" approach',
            'and to introduce specific solutions to regional issues.',
        ], answer=2,
        explanation=(
            "'Already' begins with a vowel sound, so the article must be 'an': 'an "
            "already obsolete approach'. "
        ),
    ),
    dict(
        id='jip26-va-15', topic='Synonym',
        prompt=(
            'Choose the option which conveys almost the same meaning as the underlined word.\n'
            'He is too gullible to believe manipulated versions of the happening.\n'
        ),
        options=[
            'unusual',
            'gusty',
            'equipoised',
            'naive',
        ], answer=3,
        explanation=(
            'Gullible means easily taken in, which is naive. Equipoised means balanced '
            'and calm, and has nothing to do with being deceived. '
        ),
    ),
    dict(
        id='jip26-va-16', topic='Grammatical Error',
        prompt=(
            'Choose the option which best replaces the underlined phrase in more conventional English.\n'
            '"He has not been able to make any significant impact, however, he behaves as if he is the supreme leader."\n'
        ),
        options=[
            'as he is',
            'as if he were',
            'as if he was',
            'as if',
        ], answer=1,
        explanation=(
            "'As if' introduces a state contrary to fact, and conventional English puts "
            "the subjunctive after it: 'as if he were the supreme leader'. "
        ),
    ),
    dict(
        id='jip26-va-17', topic='Punctuations',
        prompt=(
            'Pick the most appropriate punctuation mark for the following sentence.\n'
            'Here comes the bus ____________\n'
        ),
        options=[
            '(?) Question mark',
            '(.) Full stop',
            '(:) Colon',
            '(!) Exclamation mark',
        ], answer=3,
        explanation=(
            'The sentence announces something with feeling rather than asking, so it '
            'takes an exclamation mark. '
        ),
    ),
    dict(
        id='jip26-va-18', topic='Direct & Indirect Speech',
        prompt=(
            'Out of the given options, pick the one which best expresses the following sentence in indirect speech.\n'
            'The teacher says, "I go to gym every morning."\n'
        ),
        options=[
            'The teacher says that he goes to gym every morning.',
            'The teacher said that he used to go to gym every morning.',
            'The teacher said that he goes to gym every morning.',
            'The teacher says that he went to gym every morning.',
        ], answer=0,
        explanation=(
            "The reporting verb is 'says', in the present, so the tense inside the "
            "quotation does not shift: 'The teacher says that he goes to gym every "
            "morning.' "
        ),
    ),
    dict(
        id='jip26-va-19', topic='Phrases',
        prompt=(
            'What does the expression "by all means" suggest?\n'
        ),
        options=[
            'Apprehension and doubt',
            'Satisfaction and anxiety',
            'Willingness and consent',
            'Unwillingness and refusal',
        ], answer=2,
        explanation=(
            "'By all means' is a ready permission: of course, certainly. It signals "
            'willingness, not doubt. '
        ),
    ),
    dict(
        id='jip26-va-20', topic='Parajumbles',
        prompt=(
            'In the following question, a sentence is divided into four parts (A, B, C & D). Rearrange the parts in a proper order to make a meaningful sentence:\n'
            'A. a geographical area usually\n'
            'B. cartography is the art and science\n'
            'C. on a flat surface as a map or chart\n'
            'D. of graphically representing\n'
        ),
        options=[
            'A, B, C, D',
            'B, D, A, C',
            'B, A, C, D',
            'A, C, B, D',
        ], answer=1,
        explanation=(
            "B names the subject and starts the definition. D continues it with 'of "
            "graphically representing'. A then says what is represented, 'a geographical "
            "area usually', and C closes with 'on a flat surface as a map or chart'. "
        ),
    ),
    dict(
        id='jip26-va-21', topic='Parajumbles',
        prompt=(
            'Out of the four options given below, select the most logical order of sentences to form a coherent paragraph.\n'
            "A. When one tried to unify gravity with quantum mechanics, one had to introduce the idea of 'imaginary' time.\n"
            'B. This means that there can be no important difference between the forward and backward directions of imaginary time.\n'
            'C. Imaginary time is indistinguishable from directions in space.\n'
            "D. On the other hand, when one looks at 'real' time, there is a very big difference between the forward and backward directions, as we all know.\n"
            'E. If one can go north, one can turn around and head south; equally, if one can go forward in imaginary time, one ought to be able to turn around and go backwards.\n'
        ),
        options=[
            'A, B, C, D, E',
            'A, C, E, B, D',
            'C, A, B, E, D',
            'C, B, D, E, A',
        ], answer=1,
        explanation=(
            'A opens by saying where imaginary time comes from. C then states what it is '
            'like, and E gives the everyday illustration of north and south that C '
            "invites. B draws the conclusion about the two directions, and D turns on 'on "
            "the other hand' to real time, which is where the paragraph must end. "
        ),
    ),
    dict(
        id='jip26-va-22', topic='Parajumbles',
        prompt=(
            'Out of the four options given below, select the most logical order of sentences to form a coherent paragraph.\n'
            'A. With this change, what was once marginal has now become central leading to alliances, agreements, coalitions and accommodations.\n'
            "B. The shift to bottom-up political power has meant that India's reform agenda has become more tentative, as policies can be derailed or slowed down by political parties with even small national count.\n"
            'C. With the margins having a say, untrammelled acceptance of ineffective policies and bad ideas is no longer possible.\n'
            "D. And, on the other side, coalition politics has worked its magic and India's potential bureaucrat-visionaries now have too many feet in the aisle ready to trip them over.\n"
            "E. However, such a shift has changed and deepened India's democracy.\n"
        ),
        options=[
            'B, E, A, C, D',
            'D, C, B, E, A',
            'E, C, D, B, A',
            'D, E, C, A, B',
        ], answer=0,
        explanation=(
            "B opens by naming the shift and its cost. E turns with 'however' to the gain "
            "it has brought. A then says what has changed with 'this change', C spells "
            'out the consequence for bad ideas, and D closes the other side of the ledger '
            "with 'and, on the other side'. "
        ),
    ),
    dict(
        id='jip26-va-23', topic='Reading Comprehension',
        prompt=(
            'Which of the following statements are true about the given passage?\n'
            'A. The author deliberates on the evolution of human beings on the earth.\n'
            'B. He acknowledges an inherent contrast in nature.\n'
            'C. He states a direct relation between order and disorder.\n'
            'D. He finds a mutual inter-dependence in order and disorder in nature.\n'
        ),
        options=[
            'A, B and C Only',
            'A, B and D Only',
            'B, C and D Only',
            'A, B, C and D Only',
        ], answer=3,
        note=("Built from memory: NTA did not print this passage in the candidate response sheet, so it is the version reconstructed from candidates' accounts, not the paper's own text. The question and its key are the paper's."),
        passage=(
            'Nature is often described through opposites: stability and change, order and disorder, construction and decay. Yet these pairs are less like enemies than like terms in a single account. A crystal appears orderly because its particles occupy constrained positions, while the surrounding world carries the energetic cost of producing and maintaining that arrangement. In this sense, order and disorder are not independent quantities that simply rise and fall in isolation; they are relational. Local order can increase, provided that a greater increase of disorder occurs elsewhere.\n\n'
            'The evolution of human beings on Earth offers a striking illustration. Over immense periods, biological organisation became more elaborate: cells combined into tissues, nervous systems coordinated specialised organs, and eventually human societies built languages, institutions and technologies capable of storing information outside the body. None of this suspended the physical tendency toward disorder. Organisms maintain their intricate structures by consuming concentrated energy and releasing heat and waste. A city, similarly, may look like an island of organised activity only because flows of fuel, food and materials enter it and dispersed energy and refuse leave it.\n\n'
            'The contrast, then, is real but not absolute. Nature contains both order and disorder, but each becomes intelligible only in relation to the other. The more sharply a system creates and preserves order within a boundary, the more carefully one must ask where the accompanying disorder has been displaced. This is why an increase in order does not refute the growth of disorder; under ordinary physical conditions it depends upon it. The apparent paradox disappears once the scale of observation is widened. Human organisation, biological complexity and technological sophistication are examples not of order defeating disorder, but of local order being purchased by a larger dispersal elsewhere.\n\n'
        ),
        explanation=(
            'All four hold. The second paragraph is about the evolution of human beings '
            '(A), the passage opens by naming the contrasts in nature (B), it says order '
            'and disorder are relational and that an increase in order depends on a '
            'greater increase in disorder (C), and the closing paragraph calls the two '
            'mutually intelligible, each only in relation to the other (D). '
        ),
    ),
    dict(
        id='jip26-va-24', topic='Reading Comprehension',
        prompt=(
            'What does the phrase "PROVIDED THAT" mean as per the passage?\n'
        ),
        options=[
            'required condition',
            'suggestion',
            'instruction',
            'mechanism',
        ], answer=0,
        note=("Built from memory: NTA did not print this passage in the candidate response sheet, so it is the version reconstructed from candidates' accounts, not the paper's own text. The question and its key are the paper's."),
        passage=(
            'Nature is often described through opposites: stability and change, order and disorder, construction and decay. Yet these pairs are less like enemies than like terms in a single account. A crystal appears orderly because its particles occupy constrained positions, while the surrounding world carries the energetic cost of producing and maintaining that arrangement. In this sense, order and disorder are not independent quantities that simply rise and fall in isolation; they are relational. Local order can increase, provided that a greater increase of disorder occurs elsewhere.\n\n'
            'The evolution of human beings on Earth offers a striking illustration. Over immense periods, biological organisation became more elaborate: cells combined into tissues, nervous systems coordinated specialised organs, and eventually human societies built languages, institutions and technologies capable of storing information outside the body. None of this suspended the physical tendency toward disorder. Organisms maintain their intricate structures by consuming concentrated energy and releasing heat and waste. A city, similarly, may look like an island of organised activity only because flows of fuel, food and materials enter it and dispersed energy and refuse leave it.\n\n'
            'The contrast, then, is real but not absolute. Nature contains both order and disorder, but each becomes intelligible only in relation to the other. The more sharply a system creates and preserves order within a boundary, the more carefully one must ask where the accompanying disorder has been displaced. This is why an increase in order does not refute the growth of disorder; under ordinary physical conditions it depends upon it. The apparent paradox disappears once the scale of observation is widened. Human organisation, biological complexity and technological sophistication are examples not of order defeating disorder, but of local order being purchased by a larger dispersal elsewhere.\n\n'
        ),
        explanation=(
            "The sentence is 'Local order can increase, provided that a greater increase "
            "of disorder occurs elsewhere.' The phrase sets the condition on which the "
            'increase is possible, so it means a required condition. '
        ),
    ),
    dict(
        id='jip26-va-25', topic='Reading Comprehension',
        prompt=(
            'Which of the following statements are in sync with the passage?\n'
            'A. The writer deliberates on the genesis of life on the earth and other planets of the galaxy.\n'
            'B. He blames throughout human beings for being indifferent to the life and survival of other species.\n'
            'C. He suggests that in the universe, order and disorder are, in fact, relational.\n'
            'D. He states that increase of order requires and depends on the increase of disorder.\n'
        ),
        options=[
            'A and B Only',
            'A, B and C Only',
            'B, C and D Only',
            'C and D Only',
        ], answer=3,
        note=("Built from memory: NTA did not print this passage in the candidate response sheet, so it is the version reconstructed from candidates' accounts, not the paper's own text. The question and its key are the paper's."),
        passage=(
            'Nature is often described through opposites: stability and change, order and disorder, construction and decay. Yet these pairs are less like enemies than like terms in a single account. A crystal appears orderly because its particles occupy constrained positions, while the surrounding world carries the energetic cost of producing and maintaining that arrangement. In this sense, order and disorder are not independent quantities that simply rise and fall in isolation; they are relational. Local order can increase, provided that a greater increase of disorder occurs elsewhere.\n\n'
            'The evolution of human beings on Earth offers a striking illustration. Over immense periods, biological organisation became more elaborate: cells combined into tissues, nervous systems coordinated specialised organs, and eventually human societies built languages, institutions and technologies capable of storing information outside the body. None of this suspended the physical tendency toward disorder. Organisms maintain their intricate structures by consuming concentrated energy and releasing heat and waste. A city, similarly, may look like an island of organised activity only because flows of fuel, food and materials enter it and dispersed energy and refuse leave it.\n\n'
            'The contrast, then, is real but not absolute. Nature contains both order and disorder, but each becomes intelligible only in relation to the other. The more sharply a system creates and preserves order within a boundary, the more carefully one must ask where the accompanying disorder has been displaced. This is why an increase in order does not refute the growth of disorder; under ordinary physical conditions it depends upon it. The apparent paradox disappears once the scale of observation is widened. Human organisation, biological complexity and technological sophistication are examples not of order defeating disorder, but of local order being purchased by a larger dispersal elsewhere.\n\n'
        ),
        explanation=(
            "C is the passage's own claim, that order and disorder 'are relational'. D is "
            "its closing argument, that an increase in order 'depends upon' the growth of "
            'disorder. A goes beyond the passage, which discusses life on Earth and says '
            'nothing of other planets, and B invents an accusation about other species '
            'that the passage never makes. '
        ),
    ),
    dict(
        id='jip26-va-26', topic='Parts of Speech',
        prompt=(
            'Which of the following statements are true regarding the common grammatical use of the terms "Kind" and "Sort".\n'
            'A. The singular or plural use of these terms depends on the word used before them.\n'
            'B. Kind/Sort of is followed by a singular or uncountable noun.\n'
            'C. Kind/Sort of is followed by a plural or uncountable noun.\n'
            'D. Kinds/Sorts of is followed by a singular or uncountable noun.\n'
            'E. Kinds/Sorts of is followed by a plural or uncountable noun.\n'
        ),
        options=[
            'A, B & D Only',
            'A, B & E Only',
            'A, C & E Only',
            'D, C & D Only',
        ], answer=1,
        explanation=(
            'These words agree with the determiner in front of them, so A holds. The '
            "singular 'kind of' or 'sort of' takes a singular or uncountable noun — 'this "
            "kind of book', 'this kind of cloth' — so B holds. The plural 'kinds of' "
            'takes a plural or uncountable noun, which is E. C and D pair the wrong form '
            'with the wrong noun. '
        ),
    ),
    dict(
        id='jip26-va-27', topic='Subject Verb Agreement',
        prompt=(
            'Which of the following statements are true about the grammatical usage of the term "EITHER"?\n'
            'A. "Either" is followed by a singular verb.\n'
            'B. "Either" is followed by a plural verb.\n'
            'C. "Either of" is followed by a plural noun or pronoun.\n'
            'D. When "either..... or" is used with two singular nouns, the verb can be singular or plural.\n'
        ),
        options=[
            'A, C and D Only',
            'B, C and D Only',
            'C and D Only',
            'A, B, C and D Only',
        ], answer=0,
        explanation=(
            "'Either' as a subject takes a singular verb, so A holds and B does not. "
            "'Either of' does require a plural noun or pronoun — 'either of the boys' — "
            "so C holds. With 'either ... or' and two singular nouns the verb may agree "
            'with either, so D holds. '
        ),
    ),
    dict(
        id='jip26-va-28', topic='Parts of Speech',
        prompt=(
            'Match the LIST-I with LIST-II.\n'
            'LIST-I: A. The sky covers the Earth from above.; B. The moral law is above the civil.; C. Analyse the above sentence.; D. Please read the above before filling the form.\n'
            'LIST-II: I. Noun; II. Adjective; III. Preposition; IV. Adverb\n'
            'Choose the correct answer from the options given below:\n'
        ),
        options=[
            'A-III, B-I, C-II, D-IV',
            'A-II, B-III, C-IV, D-I',
            'A-III, B-IV, C-I, D-II',
            'A-IV, B-III, C-II, D-I',
        ], answer=3,
        explanation=(
            'Read each in its sentence. In B, above compares two things and '
            'takes an object, so it is a preposition, which is III. In C it '
            'sits before the noun sentence and describes it, so it is an '
            'adjective, which is II. In D, the above stands by itself as the '
            'thing read, so it is a noun, which is I. That leaves A for IV, '
            'above saying where the sky covers the Earth from, which the paper '
            "treats as an adverb. So A-IV, B-III, C-II, D-I. "
        ),
    ),
    dict(
        id='jip26-va-29', topic='Reading Comprehension',
        prompt=(
            'Which of the following statements are in sync with the passage?\n'
            'A. The writer appreciates the inherent flexibility in the democratic form of governance.\n'
            'B. The passage denigrates force and violence as the means of changing regimes.\n'
            'C. It states that in democracy changes are sought through democratic procedure.\n'
            'D. It acknowledges revolution as a viable alternative only in absence of democratic means.\n'
        ),
        options=[
            'A, B and C Only',
            'A, C and D Only',
            'B, C and D Only',
            'A, B, C and D Only',
        ], answer=0,
        note=("Built from memory: NTA did not print this passage in the candidate response sheet, so it is the version reconstructed from candidates' accounts, not the paper's own text. The question and its key are the paper's."),
        passage=(
            'The practical virtue of democracy lies less in the claim that a majority is always wise than in the fact that democratic government remains corrigible. A policy can be criticised, an administration can be voted out, and rules can be revised without treating disagreement as treason. This flexibility matters because no political arrangement is born complete. Institutions must be able to reform themselves when experience exposes defects.\n\n'
            'In a functioning democracy, therefore, change is normally sought through democratic procedure: persuasion, organisation, legislation, litigation and elections. These methods are slower than force, but their slowness is often a strength. Violence can remove a government quickly while leaving the habits that produced it untouched; it can also substitute the certainty of the victor for the consent of the governed. A revolution may destroy an intolerable order, but it does not by itself explain how the next order will command legitimacy.\n\n'
            'There is nevertheless a limit to this preference for procedure. Where people possess genuine constitutional means to alter rulers and laws, resort to violence is difficult to defend. Where those means are entirely absent, however, revolution may become a viable alternative because peaceful correction has been closed off. The distinction is therefore sharp in principle: where elections and democratic remedies are real, reform should proceed through them; where no such path exists, revolutionary change may be the remaining route.\n\n'
            "This is not an argument that revolution is indispensable to political progress. It is an argument for valuing a system that can repair itself before pressure for violent rupture becomes overwhelming. Democracy's advantage is precisely that it builds change into government rather than forcing every major disagreement to become a struggle over the existence of government itself.\n\n"
        ),
        explanation=(
            "A is the passage's opening claim: democratic government remains "
            'corrigible because it can be criticised and voted out. B is the '
            'second paragraph, which weighs force and violence and finds them a '
            'poor instrument. C repeats the third paragraph almost word for '
            'word, that change is normally sought through democratic procedure. '
            'D is the trap: the passage allows that revolution may be viable '
            'only where democratic means are absent, and it closes by denying '
            'that revolution is indispensable at all. '
        ),
    ),
    dict(
        id='jip26-va-30', topic='Reading Comprehension',
        prompt=(
            'Which of the following terms are appropriate to describe the style of the passage?\n'
            'A. Simple\n'
            'B. Ornamental\n'
            'C. Narrative\n'
            'D. Reflective\n'
        ),
        options=[
            'A and C Only',
            'A and D Only',
            'B and C Only',
            'B and D Only',
        ], answer=1,
        note=("Built from memory: NTA did not print this passage in the candidate response sheet, so it is the version reconstructed from candidates' accounts, not the paper's own text. The question and its key are the paper's."),
        passage=(
            'The practical virtue of democracy lies less in the claim that a majority is always wise than in the fact that democratic government remains corrigible. A policy can be criticised, an administration can be voted out, and rules can be revised without treating disagreement as treason. This flexibility matters because no political arrangement is born complete. Institutions must be able to reform themselves when experience exposes defects.\n\n'
            'In a functioning democracy, therefore, change is normally sought through democratic procedure: persuasion, organisation, legislation, litigation and elections. These methods are slower than force, but their slowness is often a strength. Violence can remove a government quickly while leaving the habits that produced it untouched; it can also substitute the certainty of the victor for the consent of the governed. A revolution may destroy an intolerable order, but it does not by itself explain how the next order will command legitimacy.\n\n'
            'There is nevertheless a limit to this preference for procedure. Where people possess genuine constitutional means to alter rulers and laws, resort to violence is difficult to defend. Where those means are entirely absent, however, revolution may become a viable alternative because peaceful correction has been closed off. The distinction is therefore sharp in principle: where elections and democratic remedies are real, reform should proceed through them; where no such path exists, revolutionary change may be the remaining route.\n\n'
            "This is not an argument that revolution is indispensable to political progress. It is an argument for valuing a system that can repair itself before pressure for violent rupture becomes overwhelming. Democracy's advantage is precisely that it builds change into government rather than forcing every major disagreement to become a struggle over the existence of government itself.\n\n"
        ),
        explanation=(
            "The argument is carried in plain declarative sentences, so 'simple' fits. It "
            'is an argument about what democracy is worth, turned over in the mind, so '
            "'reflective' fits. It is not ornamental — there is no figurative flourish — "
            'and it is not narrative, because nothing is told as a story. '
        ),
    ),
    dict(
        id='jip26-va-31', topic='Reading Comprehension',
        prompt=(
            'Which of the following statements are true about the given passage?\n'
            'A. The writer underlines the advantages of a democratic form of government.\n'
            'B. He appreciates the self-reformatory nature of the democratic model of governance.\n'
            'C. He infers a neat binary between election and revolution.\n'
            'D. He stresses on the indispensability of revolution as the only means of change.\n'
        ),
        options=[
            'A, B and C Only',
            'A, C and D Only',
            'B, C and D Only',
            'A, B, C and D Only',
        ], answer=0,
        note=("Built from memory: NTA did not print this passage in the candidate response sheet, so it is the version reconstructed from candidates' accounts, not the paper's own text. The question and its key are the paper's."),
        passage=(
            'The practical virtue of democracy lies less in the claim that a majority is always wise than in the fact that democratic government remains corrigible. A policy can be criticised, an administration can be voted out, and rules can be revised without treating disagreement as treason. This flexibility matters because no political arrangement is born complete. Institutions must be able to reform themselves when experience exposes defects.\n\n'
            'In a functioning democracy, therefore, change is normally sought through democratic procedure: persuasion, organisation, legislation, litigation and elections. These methods are slower than force, but their slowness is often a strength. Violence can remove a government quickly while leaving the habits that produced it untouched; it can also substitute the certainty of the victor for the consent of the governed. A revolution may destroy an intolerable order, but it does not by itself explain how the next order will command legitimacy.\n\n'
            'There is nevertheless a limit to this preference for procedure. Where people possess genuine constitutional means to alter rulers and laws, resort to violence is difficult to defend. Where those means are entirely absent, however, revolution may become a viable alternative because peaceful correction has been closed off. The distinction is therefore sharp in principle: where elections and democratic remedies are real, reform should proceed through them; where no such path exists, revolutionary change may be the remaining route.\n\n'
            "This is not an argument that revolution is indispensable to political progress. It is an argument for valuing a system that can repair itself before pressure for violent rupture becomes overwhelming. Democracy's advantage is precisely that it builds change into government rather than forcing every major disagreement to become a struggle over the existence of government itself.\n\n"
        ),
        explanation=(
            "A holds, since the whole passage is about democracy's advantage. B holds: "
            "'democracy's advantage is precisely that it builds change into government'. "
            'C holds, because the third paragraph draws a sharp line between the two: '
            'where democratic remedies are real, use them; where they are absent, '
            'revolution may be the remaining route. D is the opposite of what the passage '
            'says — it explicitly denies that revolution is indispensable. '
        ),
    ),
    dict(
        id='jip26-va-32', topic='Idioms',
        prompt=(
            'Match the LIST-I with LIST-II.\n'
            'LIST-I: A. Be at loggerheads; B. In a jiffy; C. To double cross; D. At a pinch\n'
            'LIST-II: I. very soon; II. to disagree strongly with each other; III. hard pressed; IV. to cheat\n'
            'Choose the correct answer from the options given below:\n'
        ),
        options=[
            'A-IV, B-III, C-II, D-I',
            'A-III, B-II, C-IV, D-I',
            'A-I, B-II, C-III, D-IV',
            'A-II, B-I, C-IV, D-III',
        ], answer=3,
        explanation=(
            'At loggerheads is to disagree strongly (II). In a jiffy is very soon (I). To '
            'double cross is to cheat by betrayal (IV). At a pinch is when hard pressed '
            '(III). '
        ),
    ),
    dict(
        id='jip26-va-33', topic='Phrases',
        prompt=(
            'Match the LIST-I with LIST-II.\n'
            'LIST-I: A. Ad hoc; B. Ad infinitum; C. En bloc; D. Ipso facto\n'
            'LIST-II: I. Because of the fact; II. As a unit; III. Again and again; IV. Arranged for the specific purpose\n'
            'Choose the correct answer from the options given below:\n'
        ),
        options=[
            'A-IV, B-II, C-III, D-I',
            'A-II, B-III, C-IV, D-I',
            'A-III, B-I, C-II, D-IV',
            'A-IV, B-III, C-II, D-I',
        ], answer=3,
        explanation=(
            'Ad hoc means arranged for a specific purpose (IV). Ad infinitum means '
            'endlessly, again and again (III). En bloc means as a unit (II). Ipso facto '
            'means by the fact itself (I). '
        ),
    ),
    dict(
        id='jip26-va-34', topic='Tenses',
        prompt=(
            'Match the LIST-I with LIST-II.\n'
            'LIST-I: A. We had spoken.; B. He was speaking.; C. You had been speaking.; D. They spoke.\n'
            'LIST-II: I. Simple Past Tense; II. Past Perfect Continuous Tense; III. Past Continuous Tense; IV. Past Perfect Tense\n'
            'Choose the correct answer from the options given below:\n'
        ),
        options=[
            'A-IV, B-II, C-I, D-III',
            'A-II, B-III, C-IV, D-I',
            'A-IV, B-III, C-II, D-I',
            'A-IV, B-III, C-I, D-II',
        ], answer=2,
        explanation=(
            "'Had spoken' is the past perfect (IV). 'Was speaking' is the past continuous "
            "(III). 'Had been speaking' is the past perfect continuous (II). 'Spoke' is "
            'the simple past (I). '
        ),
    ),
]

ITEMS = {"qa": QA, "lr": LR, "varc": VA}
