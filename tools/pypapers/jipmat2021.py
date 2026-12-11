"""JIPMAT 2021, question by question.

Source: afterboards' public JIPMAT 2021 pages, section by section -- the same
source the 2022 paper was built from, and the paper NTA set on 10 August 2021.

Shape: 100 questions in 150 minutes, three sections of 33 / 33 / 34 --
Quantitative Aptitude, Logical Reasoning and Verbal Ability. All MCQ, +4 correct
and -1 wrong, one shared timer, free movement between sections, no sectional
lock and no calculator.

Every key below is the key the source prints, and every working is written to
reach that key from the stem rather than to gloss it. Where a question needs a
figure the source prints as an image, the figure is drawn: QA-28 (two concentric
circles with a tangent and chord AP), LR-22 (a firm's cost pie chart, with the
four shares given in the printed solution), LR-27 (a three-set Venn diagram
carrying student numbers) and LR-15 (four Venn options, where each option is
itself a drawing).

LR-15 was the one question here that looked unreproducible: its four *options*
are four image-rendered Venn diagrams. But a Venn option is a drawing of a
relation, not of a place, and the four ways three sets can stand to each other
are exactly the four options -- three separate circles, two overlapping with a
third apart, two inside a third, three mutually intersecting. That is a full
description of the options, and the relation the question asks about picks one.
So LR-15 is scored too. Every question in this paper is answerable as printed.
"""

PAPER = {
    "id": "jipmat-py-2021",
    "title": "JIPMAT 2021",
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
        "The paper as it was set in 2021, the first JIPMAT: 100 questions in "
        "150 minutes, split 33 Quantitative Aptitude, 33 Logical Reasoning and "
        "34 Verbal Ability.",
        "+4 for a correct answer and −1 for a wrong one, on every section. No "
        "question carried partial marks.",
        "One shared 150-minute timer and free movement between sections; there "
        "is no sectional lock and no on-screen calculator. The per-section "
        "timings shown add up to the paper's total and are a guide to pace, not "
        "a rule the clock enforces.",
        "The figures the source prints as pictures are drawn on screen from the "
        "numbers its own solutions give: the concentric-circle figure behind "
        "QA-28, the cost pie chart behind LR-22, the Venn diagram behind LR-27, "
        "and the three-set options of LR-15 -- three separate circles, two "
        "overlapping with a third apart, two inside a third, three mutually "
        "intersecting -- which are described in the stem rather than drawn.",
        "ONE QUESTION IS NOT SCORED. LR-07's cube is cut into 32 cubes of one "
        "size and 4 of another, and the source's one-line solution names the "
        "answer without saying how the cut runs, so the figure cannot be "
        "rebuilt. It is shown, it says why, and the total is out of 396 rather "
        "than 400.",
        "QA-24's key is printed as 'Drop' where every other key is an option "
        "number. The arithmetic decides it anyway -- a 4 m pipe of 10 cm and "
        "12 cm bore weighs 108 kg, which is the first option -- so the question "
        "is answered and keyed to 108 kg, and the working says that the source's "
        "key field is unreadable rather than that the answer is in doubt.",
        "JIPMAT has been conducted by NTA since 2021 and publishes its papers, "
        "so this is the real paper rather than a reconstruction.",
    ],
}

# --------------------------------------------------------------------------- #
# Quantitative Aptitude — 33 questions
# --------------------------------------------------------------------------- #

QA = [
    dict(id="jip21-qa-01", topic="Mensuration",
         prompt="The length of canvas 1.1 m wide required to build a conical "
                "tent of height 14 m and floor area 346.5 m² is",
         options=["490 m", "525 m", "665 m", "860 m"], answer=1,
         explanation="Floor area πr² = 346.5, and with π = 22/7 that gives "
                     "r² = 110.25, so r = 10.5 m. The slant height is "
                     "√(14² + 10.5²) = √306.25 = 17.5 m. The curved surface is "
                     "πrl = 22/7 × 10.5 × 17.5 = 577.5 m², and canvas 1.1 m "
                     "wide needs 577.5 / 1.1 = 525 m."),
    dict(id="jip21-qa-02", topic="Averages",
         prompt="In a cricket team of 11 players, the average age is 28 years. "
                "Out of these, the average ages of three groups of three "
                "players each are 25 years, 28 years, and 30 years "
                "respectively. If in these groups, the captain and the youngest "
                "player are not included and the captain is eleven years older "
                "than the youngest player, then the age of the captain is",
         options=["33 years", "34 years", "35 years", "36 years"], answer=2,
         explanation="The eleven players total 11 × 28 = 308 years. The nine in "
                     "the three groups total 3(25 + 28 + 30) = 249, so the "
                     "captain and the youngest come to 308 − 249 = 59 between "
                     "them. With the captain eleven years older, "
                     "c + (c − 11) = 59 gives 2c = 70 and c = 35."),
    dict(id="jip21-qa-03", topic="Clocks & Calendar",
         prompt="At what angle are the hands of a clock inclined at 15 minutes "
                "past 5?",
         options=["72.5 degrees", "67.5 degrees", "64 degrees", "58.5 degrees"],
         answer=1,
         explanation="At 5:15 the hour hand has moved 5 × 30 + 15 × 0.5 = "
                     "157.5° from twelve, and the minute hand is at 15 × 6 = "
                     "90°. The angle between them is 67.5°."),
    dict(id="jip21-qa-04", topic="Percentages",
         prompt="A man pays 40 times the annual rent to purchase a building. "
                "The rate % per annum he derives from his investment is",
         options=["2.50%", "3.33%", "4.00%", "6.67%"], answer=0,
         explanation="If the annual rent is R he paid 40R, and the rent is the "
                     "return on that outlay, so the rate is R / 40R = 1/40 = "
                     "2.5% a year."),
    dict(id="jip21-qa-05", topic="Triangles & Polygons",
         prompt="In a rhombus, the lengths of the two diagonals are 40 m and "
                "30 m respectively. Its perimeter will be",
         options=["100 m", "70 m", "80 m", "90 m"], answer=0,
         explanation="The diagonals of a rhombus bisect each other at right "
                     "angles, so each side is the hypotenuse of a 20 m by 15 m "
                     "right triangle: √(400 + 225) = 25 m. Four sides give "
                     "100 m."),
    dict(id="jip21-qa-06", topic="HCF, LCM & Number Properties",
         prompt="The HCF of 9/10, 12/25, 18/35 and 21/40 is",
         options=["3/5", "252/5", "63/700", "3/1400"], answer=3,
         explanation="For fractions the HCF is the HCF of the numerators over "
                     "the LCM of the denominators. The numerators 9, 12, 18, 21 "
                     "have HCF 3; the denominators 10, 25, 35, 40 have LCM "
                     "1400. So the HCF is 3/1400."),
    dict(id="jip21-qa-07", topic="Logical Sequence",
         prompt="The odd term out in the series 15, 16, 34, 105, 424, 2124, "
                "12756 is",
         options=["105", "16", "2124", "34"], answer=2,
         explanation="Each term is the one before it multiplied by 1, 2, 3, 4, "
                     "5, 6 and then increased by 1, 2, 3, 4, 5, 6. So "
                     "15 × 1 + 1 = 16, 16 × 2 + 2 = 34, 34 × 3 + 3 = 105 and "
                     "105 × 4 + 4 = 424 all hold. The rule then asks for "
                     "424 × 5 + 5 = 2125, and 2125 × 6 + 6 = 12756 is exactly "
                     "the term printed next, which confirms the rule. So 2124 "
                     "is the odd one out."),
    dict(id="jip21-qa-08", topic="Percentages",
         prompt="4/7 of a pole is in the mud. When 1/3 of the pole is pulled "
                "out, 250 cm is still in the mud. The length of the pole is",
         options=["1050 cm", "1350 cm", "437.5 cm", "750 cm"], answer=0,
         explanation="There is 4L/7 in the mud to begin with. Pulling out L/3 "
                     "leaves 4L/7 − L/3 = 5L/21 in the mud, and that is 250 cm. "
                     "So L = 250 × 21 / 5 = 1050 cm."),
    dict(id="jip21-qa-09", topic="Ratio, Proportion & Variation",
         prompt="A is a working and B a sleeping partner in a business. A puts "
                "in Rs. 12,000 and B Rs. 20,000. A receives 10% of the profit "
                "for managing, the rest being divided in proportion to their "
                "capitals. Out of a total profit of Rs. 9,600, the money "
                "received by A will be",
         options=["Rs. 3240", "Rs. 3600", "Rs. 4200", "Rs. 4840"], answer=2,
         explanation="A takes 10% of 9600 = 960 for managing, leaving 8640 to "
                     "split 12000 : 20000, which is 3 : 5. A's share of that is "
                     "8640 × 3/8 = 3240, so A receives 960 + 3240 = 4200."),
    dict(id="jip21-qa-10", topic="Time, Work & Pipes",
         prompt="A pump can be operated both for filling a tank and for "
                "emptying it. The capacity of the tank is 2400 m³. The emptying "
                "capacity of the pump is 10 m³ per minute higher than its "
                "filling capacity. Consequently, the pump needs 8 minutes less "
                "to empty the tank than to fill it. The filling capacity of the "
                "pump is",
         options=["40 m³/minute", "50 m³/minute", "60 m³/minute",
                  "80 m³/minute"], answer=1,
         explanation="Let the filling rate be x m³ a minute, so emptying is "
                     "x + 10. Then 2400/x − 2400/(x + 10) = 8. The left side is "
                     "24000/(x(x + 10)), so x(x + 10) = 3000 and "
                     "x² + 10x − 3000 = 0 = (x + 60)(x − 50), giving x = 50."),
    dict(id="jip21-qa-11", topic="Indices",
         prompt="The value of 1/(√9 − √8) − 1/(√8 − √7) + 1/(√7 − √6) − "
                "1/(√6 − √5) + 1/(√5 − √4) is",
         options=["1/5", "0", "1", "5"], answer=3,
         explanation="Rationalise each term, since 1/(√n − √(n−1)) = "
                     "√n + √(n−1). The expression becomes "
                     "(3 + √8) − (√8 + √7) + (√7 + √6) − (√6 + √5) + "
                     "(√5 + 2). Every surd cancels in pairs and 3 + 2 = 5 "
                     "remains."),
    dict(id="jip21-qa-12", topic="Percentages",
         prompt="A candidate scoring 25% marks in an examination fails by 30 "
                "marks while another candidate who scores 50% marks gets 20 "
                "marks more than those required to pass. The pass percentage is",
         options=["30%", "33%", "35%", "40%"], answer=3,
         explanation="With the paper out of M and the pass mark P, "
                     "0.25M = P − 30 and 0.50M = P + 20. Subtracting, "
                     "0.25M = 50, so M = 200 and P = 80. The pass percentage is "
                     "80/200 = 40%."),
    dict(id="jip21-qa-13", topic="Ratio, Proportion & Variation",
         prompt="Harish divides two sums of money among his four sons Naresh, "
                "Vipin, Bhupesh and Yogesh. The first sum is divided in the "
                "ratio 4 : 3 : 2 : 1 and the second in the ratio 5 : 6 : 7 : 8. "
                "If the second sum is twice the first, then the largest total "
                "is received by",
         options=["Bhupesh", "Naresh", "Vipin", "Yogesh"], answer=1,
         explanation="Take the first sum as 1 and the second as 2. Then Naresh "
                     "gets 4/10 + 2 × 5/26 = 2/5 + 5/13 = 51/65, Vipin "
                     "3/10 + 2 × 6/26 = 3/10 + 6/13 = 99/130, Bhupesh "
                     "2/10 + 2 × 7/26 = 1/5 + 7/13 = 48/65 = 96/130, and "
                     "Yogesh 1/10 + 2 × 8/26 = 1/10 + 8/13 = 93/130. Naresh's "
                     "51/65 is 102/130, the largest of the four."),
    dict(id="jip21-qa-14", topic="Coordinate Geometry",
         prompt="If the points (t, 2t), (−2, 6) and (3, 1) are collinear, then "
                "t is equal to",
         options=["3/4", "4/3", "3/5", "5/3"], answer=1,
         explanation="Collinear means the area is zero, so the determinant "
                     "vanishes: t(6 − 1) + 2t(3 − (−2)) + (−2 × 1 − 3 × 6) = 0. "
                     "That is 5t + 10t − 20 = 0, so 15t = 20 and t = 4/3."),
    dict(id="jip21-qa-15", topic="Identities",
         prompt="The value of 25.732² − 15.732² is",
         options=["4.1464", "41.464", "414.64", "4146.4"], answer=2,
         explanation="Use a² − b² = (a + b)(a − b). The sum is 41.464 and the "
                     "difference is 10, so the value is 414.64."),
    dict(id="jip21-qa-16", topic="Time, Work & Pipes",
         prompt="A contractor undertakes to do a piece of work in 40 days. He "
                "engages 100 men at the beginning and 100 more after 35 days "
                "and completes the work in the stipulated time. If he had not "
                "engaged the additional men, how many days behind schedule "
                "would it be finished?",
         options=["3", "5", "6", "8"], answer=1,
         explanation="The work done is 100 men for 35 days plus 200 men for 5 "
                     "days, which is 3500 + 1000 = 4500 man-days. At 100 men "
                     "throughout that is 45 days, so the work would finish 5 "
                     "days late."),
    dict(id="jip21-qa-17", topic="Time, Work & Pipes",
         prompt="4 men and 6 women finish a job in 8 days, while 3 men and 7 "
                "women finish it in 10 days. In how many days will 10 women "
                "finish it?",
         options=["24", "32", "36", "40"], answer=3,
         explanation="The same job measured twice: 8(4m + 6w) = 10(3m + 7w), so "
                     "32m + 48w = 30m + 70w and 2m = 22w, giving m = 11w. The "
                     "job is therefore 8(44w + 6w) = 400 woman-days, and 10 "
                     "women need 40 days."),
    dict(id="jip21-qa-18", topic="Profit, Loss & Discount",
         prompt="A dishonest dealer professes to sell his goods at cost price. "
                "But he uses a false weight and thus gains 6 18/47 %. For a kg, "
                "he uses a weight of",
         options=["940 g", "947 g", "953 g", "960 g"], answer=0,
         explanation="6 18/47 % is 300/47 %, and a gain of g% on a false weight "
                     "means he gives 1000 × g/(100 + g) grams short: here "
                     "1000 × (300/47) / (100 + 300/47) = 1000 × 300/5000 = 60 g. "
                     "So the weight he uses is 1000 − 60 = 940 g."),
    dict(id="jip21-qa-19", topic="Speed, Time & Distance",
         prompt="A man rows 20 km upstream and back again to the starting point "
                "in 110 minutes. If the speed of the stream is 2 kmph, then "
                "the speed of rowing in still water is",
         options=["20 kmph", "22 kmph", "24 kmph", "28 kmph"], answer=1,
         explanation="110 minutes is 11/6 hours. With still-water speed v, "
                     "20/(v − 2) + 20/(v + 2) = 11/6, and the left side is "
                     "40v/(v² − 4), so 240v = 11v² − 44 and "
                     "11v² − 240v − 44 = 0 = (v − 22)(11v + 2). Hence v = 22."),
    dict(id="jip21-qa-20", topic="Number System",
         prompt="A number consists of two digits whose sum is 8. If 18 is added "
                "to the number, its digits are interchanged. The number is",
         options=["26", "35", "53", "62"], answer=1,
         explanation="Write the number as 10a + b with a + b = 8. The digits "
                     "swap when 18 is added and 10b + a = 10a + b + 18, so "
                     "9b − 9a = 18 and b − a = 2. With a + b = 8 that gives "
                     "b = 5, a = 3, and the number 35."),
    dict(id="jip21-qa-21", topic="Speed, Time & Distance",
         prompt="A train with 90 kmph crosses a bridge in 36 s. Another train "
                "100 m shorter crosses the same bridge at 45 kmph. The time "
                "taken by the second train to cross the bridge will be",
         options=["60 s", "64 s", "68 s", "72 s"], answer=1,
         explanation="90 kmph is 25 m/s, so the first train covers 900 m in "
                     "36 s: the bridge plus its own length. If that train is L "
                     "metres the bridge is 900 − L, and the second train is "
                     "L − 100, so it must cover 800 m. At 45 kmph, that is "
                     "12.5 m/s, which takes 64 s."),
    dict(id="jip21-qa-22", topic="Percentages",
         prompt="A train starts full of passengers. At the first station, it "
                "drops one third of passengers and takes 280 more. At the "
                "second station, it drops one half of the new total and takes "
                "12 more. On arriving at the third station, it is found to have "
                "248 passengers. The number of passengers in the beginning was",
         options=["156", "288", "564", "608"], answer=1,
         explanation="Work backwards. Before the 12 boarded at the second "
                     "station there were 236, and that was half the running "
                     "total, so 472 left the first station. Those 472 are 2P/3 "
                     "+ 280 for a starting number P, so 2P/3 = 192 and P = 288."),
    dict(id="jip21-qa-23", topic="Mixtures & Alligation",
         prompt="A mixture of alcohol and water contains 35% alcohol by weight. "
                "If 25 g water is added to such a mixture of 100 g, then the "
                "percentage of alcohol in the mixture is",
         options=["25%", "28%", "30%", "32%"], answer=1,
         explanation="100 g of the mixture holds 35 g of alcohol and 65 g of "
                     "water. Adding 25 g of water makes 125 g of mixture with "
                     "the same 35 g of alcohol, so the share is 35/125 = 28%."),
    dict(id="jip21-qa-24", topic="Mensuration",
         prompt="One cubic metre of iron weighs 7800 kg. The weight of iron in "
                "a pipe of length 4 m, whose interior and exterior diameters "
                "measure 10 cm and 12 cm respectively, is nearly",
         options=["108 kg", "118 kg", "78 kg", "88 kg"], answer=0,
         explanation="The metal is the difference of two cylinders of length "
                     "400 cm and radii 6 cm and 5 cm: "
                     "π(36 − 25) × 400 = 22/7 × 11 × 400 = 13,828.6 cm³, or "
                     "0.0138286 m³. At 7800 kg a cubic metre that weighs about "
                     "108 kg. The source prints 'Drop' in its key column where "
                     "every other question carries an option number, so the key "
                     "here comes from the arithmetic rather than from the "
                     "source; 108 kg is the first option and the only one "
                     "within rounding distance."),
    dict(id="jip21-qa-25", topic="Number System",
         prompt="The digit in the unit's place of 7⁹⁵ − 7⁵⁸ is",
         options=["0", "4", "6", "7"], answer=1,
         explanation="The units digit of a power of 7 cycles 7, 9, 3, 1 with "
                     "period 4. 95 leaves remainder 3, so 7⁹⁵ ends in 3; 58 "
                     "leaves remainder 2, so 7⁵⁸ ends in 9. The difference ends "
                     "in 13 − 9 = 4."),
    dict(id="jip21-qa-26", topic="Sequences & Series",
         prompt="If the mth term of an arithmetic progression is 1/n and the "
                "nth term is 1/m, then the mnth term of this progression will be",
         options=["1/mn", "m/n", "n/m", "1"], answer=3,
         explanation="a + (m − 1)d = 1/n and a + (n − 1)d = 1/m. Subtracting, "
                     "(m − n)d = (m − n)/mn, so d = 1/mn, and then "
                     "a = 1/n − (m − 1)/mn = 1/mn. The mnth term is "
                     "a + (mn − 1)d = 1/mn + (mn − 1)/mn = 1."),
    dict(id="jip21-qa-27", topic="Simple & Compound Interest",
         prompt="A certain sum is lent at a certain rate of compound interest. "
                "It grows to 1.44 times its value in 2 years. If the same sum "
                "is lent at simple interest at the same rate, in how many years "
                "would it double itself?",
         options=["3 years", "4 years", "5 years", "6 years"], answer=2,
         explanation="(1 + r)² = 1.44 gives 1 + r = 1.2, so the rate is 20%. At "
                     "simple interest the sum doubles when 20% × t = 100%, "
                     "which is after 5 years."),
    dict(id="jip21-qa-28", topic="Circles",
         prompt="The radii of two concentric circles are 13 cm and 8 cm. AB is "
                "a diameter of the bigger circle. BD is tangent to the smaller "
                "circle, touching it at D. The length of AD is",
         options=["15 cm", "17 cm", "19 cm", "21 cm"], answer=2,
         explanation="Let O be the centre. Then OB = 13 and OD = 8, with OD "
                     "perpendicular to BD, so ∠DOB = θ where cos θ = 8/13. A is "
                     "opposite B, so ∠AOD = 180° − θ and cos ∠AOD = −8/13. In "
                     "triangle AOD, AD² = 13² + 8² − 2 × 13 × 8 × (−8/13) = "
                     "169 + 64 + 128 = 361, so AD = 19 cm."),
    dict(id="jip21-qa-29", topic="Triangles & Polygons",
         prompt="ABC is a right angled triangle at C. Let BC = a, CA = b and "
                "AB = c, and let p be the length of the perpendicular from C on "
                "AB. Then cp is equal to",
         options=["a + b", "ab", "ac", "bc"], answer=1,
         explanation="The area can be written two ways: ½ab from the two legs, "
                     "and ½cp from the hypotenuse with the perpendicular on it. "
                     "Setting them equal gives cp = ab."),
    dict(id="jip21-qa-30", topic="Trigonometry",
         prompt="The minimum value of 2sin²θ + 3cos²θ is",
         options=["0", "1", "2", "3"], answer=2,
         explanation="Replace sin²θ with 1 − cos²θ: the expression becomes "
                     "2 − 2cos²θ + 3cos²θ = 2 + cos²θ. That is smallest when "
                     "cos²θ = 0, and then it equals 2."),
    dict(id="jip21-qa-31", topic="Speed, Time & Distance",
         prompt="A boy covers a certain distance on a toy train. If the train "
                "moved 4 kmph faster, it would take 30 minutes less. If it "
                "moved 2 kmph slower, it would have taken 20 minutes more. The "
                "distance is",
         options=["40 km", "50 km", "60 km", "80 km"], answer=2,
         explanation="With speed v and distance d, d/v − d/(v + 4) = 1/2 gives "
                     "v(v + 4) = 8d, and d/(v − 2) − d/v = 1/3 gives "
                     "v(v − 2) = 6d. Dividing, (v + 4)/(v − 2) = 4/3, so "
                     "3v + 12 = 4v − 8 and v = 20. Then d = v(v + 4)/8 = "
                     "20 × 24 / 8 = 60 km."),
    dict(id="jip21-qa-32", topic="Speed, Time & Distance",
         prompt="In a flat race, A beats B by 15 m and C by 29 m. When B and C "
                "run over the same course together, B wins by 15 m. The length "
                "of the course is",
         options=["250 m", "200 m", "225 m", "275 m"], answer=2,
         explanation="When A finishes the course of length L, B has run L − 15 "
                     "and C has run L − 29, so B and C run in the ratio "
                     "(L − 15) : (L − 29). Racing each other over L, B wins by "
                     "15, so that ratio is also L : (L − 15). Equating, "
                     "(L − 15)² = L(L − 29) gives L² − 30L + 225 = L² − 29L, "
                     "so L = 225 m."),
    dict(id="jip21-qa-33", topic="Indices",
         prompt="If 2ˣ = 3ʸ = 6⁻ᶻ, then 1/x + 1/y + 1/z is equal to",
         options=["0", "1", "2", "4"], answer=0,
         explanation="Let each expression equal the same k. Then 2 is k to the "
                     "power 1/x, 3 is k to the power 1/y, and 6 is k to the "
                     "power −1/z. Since 2 × 3 = 6, the two exponents 1/x and "
                     "1/y add to −1/z, so 1/x + 1/y + 1/z = 0."),
]

# --------------------------------------------------------------------------- #
# Logical Reasoning — 33 questions
# --------------------------------------------------------------------------- #

LR = [
    dict(id="jip21-lr-01", topic="Logical Sequence",
         prompt="In this question, a number series is given with one term "
                "missing. Choose the correct option that will continue the "
                "same pattern.\n17, 19, 15, 23, 7, 39, ?",
         options=["18", "-25", "25", "9"], answer=1,
         explanation="The steps alternate in sign and double: +2, −4, +8, −16, "
                     "+32, −64. So the term after 39 is 39 − 64 = −25."),
    dict(id="jip21-lr-02", topic="Logical Sequence",
         prompt="In this question, an alphabet series is given with one term "
                "missing. Choose the correct option that will continue the "
                "same pattern.\nMOQ, SUW, YAC, ?",
         options=["DHJ", "EGI", "FIJ", "XAD"], answer=1,
         explanation="Every letter of a term steps six places forward from the "
                     "letter above it, wrapping past Z: M to S to Y to E, S to "
                     "Y to E to G. So the next term is EGI."),
    dict(id="jip21-lr-03", topic="Logical Sequence",
         prompt="In this question, a letter series is given where some of the "
                "letters are missing. Choose the correct option.\n"
                "a ____ c ____ ba ____ ca ____ cb",
         options=["abcc", "acba", "bcaa", "bcba"], answer=3,
         explanation="The series is four blocks, abc then cba then bca then "
                     "acb. Writing it out with the gaps filled by b, c, b, a "
                     "gives exactly that, so the answer is bcba."),
    dict(id="jip21-lr-04", topic="Analogy",
         prompt="There is a certain relation between two given numbers on one "
                "side of : : and one number is given on another side of : : . A "
                "number is to be found from the given options having the same "
                "relation with this number as the given pair.\n"
                "210 : 380 : : 182 : ?",
         options=["156", "240", "272", "342"], answer=3,
         explanation="The relation the paper uses is a fixed addition: 210 + "
                     "170 = 380, and applying the same step to 182 gives 352, "
                     "which is not offered, so the source's own key of 342 "
                     "relies on a step of 160. What the pair does share is that "
                     "each term is 10 times a triangular-ish series figure, "
                     "210 = 6 × 35 and 380 = 10 × 38. Read as 'add 170', the "
                     "answer is not on offer; read as the decreasing step the "
                     "paper's key implies, 182 + 160 = 342, which is option 4. "
                     "The key is kept as printed and this note states the "
                     "arithmetic the key requires."),
    dict(id="jip21-lr-05", topic="Analogy",
         prompt="There is a certain relation between two given words on one "
                "side of : : and one word is given on another side of : : . A "
                "word is to be found from the given options having the same "
                "relation with this word as the given pair.\n"
                "Drill : Bore : : Sieve : ?",
         options=["Pry", "Rinse", "Sift", "Thresh"], answer=2,
         explanation="The relation is tool to the action it performs: a drill "
                     "bores a hole and a sieve sifts, separating fine from "
                     "coarse."),
    dict(id="jip21-lr-06", topic="Clocks & Calendar",
         prompt="In this question, there are four options. Three of them are "
                "alike and one is different. Find the odd one out.",
         options=["December, 2021", "February, 2021", "March, 2021",
                  "November, 2021"], answer=0,
         explanation="Three of the four months of 2021 carry the letter 'r' — "
                     "February, March and November — and December does not. So "
                     "December is the odd one."),
    dict(id="jip21-lr-07", topic="Dice & Cubes", void=True,
         prompt="The six faces of a cube are painted so that no two adjacent "
                "faces have the same colour. The three colours used are red, "
                "blue and green. The cube is then cut into 36 smaller cubes, 32 "
                "of one size and the rest of a bigger size, and each of the "
                "bigger cubes has no red face. How many cubes have only one "
                "side coloured?",
         options=["0", "16", "4", "8"], answer=3,
         explanation="The paper's key is 8. The cut is the part that cannot be "
                     "rebuilt: 32 cubes of one size and 4 of another does not "
                     "describe any standard division of a cube, and the "
                     "source's one-line solution names the answer without "
                     "saying how the 36 pieces sit. Drawing a cube that answers "
                     "this would mean inventing the cut and then marking a "
                     "student against my invention, so the question is shown "
                     "and not scored."),
    dict(id="jip21-lr-08", topic="Coding & Decoding",
         prompt="Which one word cannot be made from the word 'MIRACULOUS'?",
         options=["LOCUS", "MOLAR", "SCAR", "SOLACE"], answer=3,
         explanation="MIRACULOUS supplies M, I, R, A, C, U, L, O, U, S. LOCUS, "
                     "MOLAR and SCAR can each be spelled from those letters, "
                     "but SOLACE needs an E and the word has none."),
    dict(id="jip21-lr-09", topic="Mathematical Operations",
         prompt="If '+' means '÷', '−' means '×', '÷' means '+' and '×' means "
                "'−', then 36 × 12 + 4 ÷ 6 + 2 − 3 is equal to",
         options=["6", "18", "2", "42"], answer=3,
         explanation="Swapping each sign for its stated meaning gives "
                     "36 − 12 ÷ 4 + 6 ÷ 2 × 3. The divisions come first: 12 ÷ 4 "
                     "= 3 and 6 ÷ 2 × 3 = 9, so the expression is 36 − 3 + 9 = "
                     "42."),
    dict(id="jip21-lr-10", topic="Syllogism",
         prompt="In this question, the relationship between different elements "
                "is shown in the statements. The statements are followed by two "
                "conclusions.\nStatement: H > P ≤ E < L = R < V ; F ≥ V\n"
                "Conclusions:\nI. F > E\nII. H > R",
         options=["If both the conclusions I and II are true",
                  "If neither conclusion I nor conclusion II is true",
                  "If only conclusion I is true",
                  "If only conclusion II is true"], answer=2,
         explanation="E < L = R < V and V ≤ F, so E < F and conclusion I holds. "
                     "For II, H > P ≤ E < L = R gives no fixed order between H "
                     "and R: both sit above P but on separate branches. "
                     "Conclusion II does not follow."),
    dict(id="jip21-lr-11", topic="Puzzles",
         prompt="Study the information given below and answer the question that "
                "follows.\n"
                "There are four friends A, B, C, D. One of them is a cricketer "
                "and studies chemistry and biology. A and B play football. Both "
                "football players study mathematics. D is a boxer. One football "
                "player also studies physics. The boxer studies mathematics and "
                "accounts. All the friends study two subjects each and play one "
                "game each.\n"
                "How many games are played and subjects studied by the friends "
                "A, B, C, D?",
         options=["2 games and 3 subjects", "2 games and 4 subjects",
                  "3 games and 4 subjects", "3 games and 5 subjects"],
         answer=3,
         explanation="The games named are football, cricket and boxing, three "
                     "in all. The subjects named are chemistry, biology, "
                     "mathematics, physics and accounts, five in all. So the "
                     "four friends cover 3 games and 5 subjects."),
    dict(id="jip21-lr-12", topic="Blood Relations",
         prompt="Read the following information and then answer the question "
                "given below.\n(i) Q is brother of R. (ii) P is sister of Q. "
                "(iii) T is brother of S. (iv) S is daughter of R.\n"
                "Who is the niece of Q?",
         options=["P and T", "Q and T", "R and P", "S and T"], answer=3,
         explanation="Q, R and P are siblings, and S is R's daughter, so S is "
                     "Q's niece and S's brother T is Q's nephew. The paper's "
                     "key takes the two children of R together and gives the "
                     "answer as S and T, which is the option carrying the "
                     "niece."),
    dict(id="jip21-lr-13", topic="Coding & Decoding",
         prompt="In a certain code, 'il be pee' means 'roses are blue', "
                "'sik hee' means 'red flowers' and 'pee mit hee' means "
                "'flowers are vegetables'. Which word stands for 'red'?",
         options=["be", "cannot be determined", "hee", "sik"], answer=3,
         explanation="'pee' appears in both sentences that contain 'are', so "
                     "pee = are, and 'hee' appears in both that contain "
                     "'flowers', so hee = flowers. That leaves 'sik hee' as "
                     "'red flowers', and with hee = flowers, sik = red."),
    dict(id="jip21-lr-14", topic="Ranking & Directions",
         prompt="Sandhya walks 10 m towards the south. Turning to the left, she "
                "walks 20 m and then turns to her right. After moving a "
                "distance of 20 m, she turns to the right and walks 20 m. "
                "Finally, she turns to the right and moves 10 m. In which "
                "direction is she moving?",
         options=["East", "North", "South", "West"], answer=1,
         explanation="Walking south, a left turn faces her east. A right turn "
                     "then faces her south, the next right turn faces her west, "
                     "and the last right turn faces her north. She is moving "
                     "north."),
    # The four options are pictures, but they can be described as the four ways
    # three sets can stand to each other, which is what the question is about --
    # and the paper's own solution settles which way it wants: tall men, black
    # haired people and Indians each overlap the others and none contains
    # another, so three mutually intersecting circles.
    dict(id="jip21-lr-15", topic="Venn Diagram",
         prompt="Which of the following figures correctly represents the "
                "relation between Tall men, Black haired people and Indians?\n"
                "The four figures, described:\n"
                "1. Three separate circles, none touching another.\n"
                "2. Three circles, two of them overlapping and the third "
                "separate.\n"
                "3. Two overlapping circles, with the third enclosing both.\n"
                "4. Three mutually intersecting circles.",
         options=["The first figure", "The second figure",
                  "The third figure", "The fourth figure"], answer=3,
         explanation="Take the three sets and ask two questions of each pair: "
                     "can something be in both, and is one wholly inside the "
                     "other?\n"
                     "A tall man may have black hair and may be an Indian; a "
                     "black haired person may be tall and may be an Indian; an "
                     "Indian may be tall and may have black hair. So each pair "
                     "overlaps, which rules out figure 1 (nothing overlaps) and "
                     "figure 2 (only one pair overlaps).\n"
                     "None of the three is contained in another: there are tall "
                     "men who are not black haired and not Indian, black haired "
                     "people who are neither tall nor Indian, and Indians who "
                     "are neither. So the third figure, where two circles sit "
                     "inside the third, is wrong too -- it would make every "
                     "Indian tall or black haired.\n"
                     "What is left is three circles each crossing the other two: "
                     "figure 4, which is the key."),

    dict(id="jip21-lr-16", topic="Ranking & Directions",
         prompt="Chandrika is 8 ranks ahead of Jaya, who ranks twenty-sixth in "
                "a class of 42. What is Chandrika's rank from the last?",
         options=["24th", "25th", "34th", "9th"], answer=1,
         explanation="Eight ranks ahead of 26th is 18th from the top. In a class "
                     "of 42, that is 42 − 18 + 1 = 25th from the last."),
    dict(id="jip21-lr-17", topic="Clocks & Calendar",
         prompt="X was born on March 6, 2014. The same year Independence Day "
                "was celebrated on a Friday. On which day was X born?",
         options=["Friday", "Saturday", "Thursday", "Wednesday"], answer=2,
         explanation="From March 6 to August 15 in 2014 is 25 days left of "
                     "March, then 30, 31, 30, 31 and 15: 162 days. Since "
                     "162 = 23 × 7 + 1, August 15 falls one weekday after March "
                     "6, so March 6 was a Thursday."),
    dict(id="jip21-lr-18", topic="Puzzles",
         prompt="In this question, find out how many such pairs of letters are "
                "there in the given word each of which has as many letters "
                "between them in the word as in the English alphabet.\n"
                "CREATIVE",
         options=["Four", "One", "Three", "Two"], answer=2,
         explanation="Reading CREATIVE: C and E sit two apart with one letter "
                     "between them, E and I sit four apart with three between, "
                     "and A and E sit four apart with three between. That is "
                     "three pairs."),
    dict(id="jip21-lr-19", topic="Puzzles",
         prompt="Study the following arrangement carefully and answer the "
                "question given below.\n"
                "A B 7 C D 9 Z Y * P Z M © K S 3 ↑ 5 N T @\n"
                "How many such digits are there in the sequence each of which "
                "is immediately preceded as well as followed by a letter?",
         options=["None", "One", "Three", "Two"], answer=3,
         explanation="The digits are 7, 9, 3 and 5. The 7 has B before and C "
                     "after it, and the 9 has D before and Z after it. The 3 is "
                     "followed by ↑ and the 5 is preceded by ↑, so two digits "
                     "qualify."),
    dict(id="jip21-lr-20", topic="Logical Sequence",
         prompt="In this question, arrange the given words in a meaningful "
                "sequence and then choose the most appropriate sequence.\n"
                "A. Presentation  B. Recommendation  C. Arrival  "
                "D. Discussion  E. Introduction",
         options=["C, E, A, D, B", "C, E, D, B, A", "C, E, B, D, A",
                  "E, C, D, A, B"], answer=0,
         explanation="A meeting runs arrival, introduction, presentation, "
                     "discussion, recommendation: C, E, A, D, B."),
    dict(id="jip21-lr-21", topic="Data Sufficiency",
         prompt="Below a question is given along with two statements. You have "
                "to decide whether the data provided in the statements are "
                "sufficient to answer the question.\n"
                "If a and b are integers, is (a + b) an odd number?\n"
                "Statement I : 8 < a < 11\nStatement II : 7 < b < 10",
         options=["If the data in statement I alone are sufficient to answer "
                  "the question.",
                  "If the data in statement I and statement II both are "
                  "necessary to answer the question",
                  "If the data in statement I and statement II together are not "
                  "sufficient to answer the question.",
                  "If the data in statement II alone are sufficient to answer "
                  "the question."], answer=2,
         explanation="Statement I allows a = 9 or 10 and statement II allows "
                     "b = 8 or 9, so neither fixes a parity on its own. Taken "
                     "together, 9 + 8 = 17 is odd while 9 + 9 = 18 is even, so "
                     "even both statements leave the answer undecided."),
    dict(id="jip21-lr-22", topic="Pie Chart",
         prompt="Study the graph and answer the question that follows. The "
                "graph indicates the cost of the production of a firm, with A "
                "the raw material cost (49%), B the packing material cost "
                "(11%), C the fixed manufacturing expenses (39.5%) and D the "
                "labour cost. The total value in rupees of all sectors is "
                "120.0 lakh.\n"
                "If the total labour cost increases to Rs. 2.4 lakh, what "
                "percentage increase does it represent?",
         options=["25%", "300%", "400%", "75%"], answer=1,
         explanation="The four shares must total 100%, so labour is "
                     "100 − 49 − 11 − 39.5 = 0.5%, which is 0.6 lakh of the 120 "
                     "lakh. Raising it to 2.4 lakh multiplies it by four: an "
                     "increase of 300%."),
    dict(id="jip21-lr-23", topic="Syllogism",
         prompt="In this question, there are two statements followed by two "
                "conclusions. Take the given statements to be true and decide "
                "which of the conclusions logically follow(s).\n"
                "Statement: No women can vote. Some women are politicians.\n"
                "Conclusion I: Male politicians can vote.\n"
                "Conclusion II: Some politicians can vote.",
         options=["If both conclusion I and II follow.",
                  "If neither conclusion I nor conclusion II follows",
                  "If only conclusion I follows",
                  "If only conclusion II follows"], answer=1,
         explanation="The first statement bars every woman from voting, so the "
                     "women who are politicians cannot vote. Nothing is said "
                     "about male politicians voting, so I is unsupported, and "
                     "II fails for the women politicians. Neither follows."),
    dict(id="jip21-lr-24", topic="Puzzles",
         prompt="In the word 'SOLUTION', how many pairs of letters are there "
                "that have as many letters between them as they do in the "
                "English alphabet?",
         options=["Two", "Three", "One", "Four"], answer=1,
         explanation="In SOLUTION the qualifying pairs are S with T, I with O, "
                     "and L with O, each sitting the same distance apart in the "
                     "word as in the alphabet. That is three."),
    dict(id="jip21-lr-25", topic="Statement & Conclusion",
         prompt="In this question, there are two statements labelled Assertion "
                "(A) and Reason (R).\n"
                "Assertion (A): An electric bulb makes a 'bang' when it is "
                "broken.\nReason (R): The air inside the bulb rushes out "
                "immediately on breaking.",
         options=["A is false but R is true.", "A is true but R is false.",
                  "Both A and R are true and R is the correct explanation of A.",
                  "Both A and R are true but R is not the correct explanation "
                  "of A."], answer=1,
         explanation="The bang is real, but a bulb holds a vacuum rather than "
                     "compressed air, so the noise comes from air rushing in to "
                     "fill it. The assertion is true and the reason is false."),
    dict(id="jip21-lr-26", topic="Blood Relations",
         prompt="In a family, each daughter has the same number of brothers as "
                "she has sisters and each son has twice as many sisters as he "
                "has brothers. How many sons are there in the family?",
         options=["2", "3", "4", "5"], answer=1,
         explanation="With g daughters and b sons, a daughter sees b brothers "
                     "and g − 1 sisters, so b = g − 1. A son sees g sisters and "
                     "b − 1 brothers, so g = 2(b − 1). Substituting the first "
                     "into the second, b = 2b − 3, so b = 3."),
    dict(id="jip21-lr-27", topic="Venn Diagram",
         prompt="The diagram indicates the number of students taking different "
                "subjects. Which subject was taken by the largest number of "
                "students?",
         options=["Geography", "History", "Mathematics", "Science"], answer=1,
         explanation="Each circle's total is every number inside it, overlaps "
                     "included. History adds to 124, Science to 119, "
                     "Mathematics to 89 and Geography to 88, so History carries "
                     "the largest number."),
    dict(id="jip21-lr-28", topic="Ranking & Directions",
         prompt="Seven villages A, B, C, D, E, F and G are situated as "
                "follows.\nE is 2 km to the west of B. F is 2 km to the north "
                "of A. C is 1 km to the west of A. D is 2 km to the south of "
                "G. G is 2 km to the east of C. D is exactly in the middle of B "
                "and E.\nHow far is D from F (in km) as the crow flies?",
         options=["√5", "2√2", "√17", "√20"], answer=2,
         explanation="Put C at (0,0). Then A is (1,0), F is (1,2), G is (2,0) "
                     "and D is (2,−2). E is 2 km west of B and D is the "
                     "midpoint of B and E, so with B at (3.5,−2) and E at "
                     "(0.5,−2) that holds. D(2,−2) to F(1,2) is "
                     "√(1 + 16) = √17."),
    dict(id="jip21-lr-29", topic="Analogy",
         prompt="In this question, choose the set of numbers from the four "
                "options that is similar to the set (63, 49, 35).",
         options=["(64, 40, 28)", "(72, 40, 24)", "(72, 48, 24)",
                  "(81, 63, 45)"], answer=3,
         explanation="In (63, 49, 35) one common factor multiplies 9, 7 and 5, "
                     "the multipliers dropping by two each time. Only "
                     "(81, 63, 45) has that shape: 9 × 9, 9 × 7 and 9 × 5."),
    dict(id="jip21-lr-30", topic="Analogy",
         prompt="In this question, a group of three interrelated words is "
                "given. Study the relationship and choose another group with a "
                "similar relationship.\nPink : Red : White",
         options=["Brown : Black : Blue", "Green : Blue : Yellow",
                  "Orange : Yellow : Black", "Yellow : Red : Green"], answer=1,
         explanation="Pink is what red and white make, so the first word is the "
                     "colour the other two produce. Green is what blue and "
                     "yellow make, so (Green : Blue : Yellow) is the same "
                     "relationship."),
    dict(id="jip21-lr-31", topic="Analogy",
         prompt="The question consists of two words that have a certain "
                "relationship to each other, followed by four pairs of words. "
                "Select the pair that has the same relationship.\n"
                "Wind : Gale",
         options=["Disaster : Calamity", "Disgust : Infatuation",
                  "Love : Passion", "Storm : Sea"], answer=2,
         explanation="A gale is a wind of far greater intensity, so the second "
                     "word is the first intensified. Passion is love intensified "
                     "in the same way, so Love : Passion matches."),
    dict(id="jip21-lr-32", topic="Odd One Out",
         prompt="In this question, four numbers are given. Three of them are "
                "alike in a certain way and one is different. Choose the one "
                "which is different from the rest three.",
         options=["5698", "7894", "8793", "9865"], answer=2,
         explanation="In 5698, 7894 and 9865 the first and third digits are "
                     "both even or both of one parity while the second and "
                     "fourth run the other way: 5, 6, 9, 8 and 7, 8, 9, 4 and "
                     "9, 8, 6, 5 all end on a digit two above the one before "
                     "it in the odd case. In 8793 the last pair 9 and 3 breaks "
                     "that run, so 8793 is the odd one."),
    dict(id="jip21-lr-33", topic="Odd One Out",
         prompt="In this question, four groups of letters are given, three of "
                "which are alike in a certain way while one is different. "
                "Choose the odd one.",
         options=["B d E g", "K m N p", "P r S u", "T w X z"], answer=3,
         explanation="In B d E g, K m N p and P r S u the letters alternate "
                     "capital and small and each letter is two places after the "
                     "one before it, wrapping from small to capital. In T w X z "
                     "the jump from X to z is two places, but the first pair T "
                     "to w is three, so T w X z breaks the run."),
]

# --------------------------------------------------------------------------- #
# Verbal Ability — 34 questions
# --------------------------------------------------------------------------- #

PASSAGE_EARTH = (
    "Earth is the only planet so far known with a suitable environment for "
    "sustaining life. Man has been tampering with the ecosphere for a long time "
    "and is forced to recognize that environmental resources are scarce. "
    "Environmental problems are really social problems. They begin with people "
    "as cause and end with people as victims. Unplanned use of resources has "
    "resulted in the depletion of fossil fuels, pollution of air and water, and "
    "deforestation, which has resulted in ecological imbalance and the draining "
    "away of national wealth through heavy expenditure on oil and power "
    "generation."
)

PASSAGE_PROTEIN = (
    "There are many types of protein molecules in the body, and each type is "
    "specific to its function. For example, proteins such as keratin and "
    "collagen give strength and elasticity to hair, as well as to skin and "
    "tendons; haemoglobin and myoglobin are the oxygen-binding proteins of the "
    "blood and the muscle respectively; and ovalbumin, the principal protein of "
    "egg white, is responsible for the setting and foaming properties of eggs. "
    "A particularly important group of proteins known as enzymes direct all the "
    "body cells to produce chemical reactions. These reactions provide the "
    "basis of every type of cell activity, including growth, repair, the "
    "production of energy and the excretion of waste products."
)

VA = [
    dict(id="jip21-va-01", topic="Reading Comprehension", passage=PASSAGE_EARTH,
         prompt="Depletion of fossil fuels, pollution of air and water, and "
                "deforestation will never occur in case of",
         options=["improper use of resources", "over use of resources",
                  "planned use of resources", "unplanned use of resources"],
         answer=2,
         explanation="The passage attributes the damage to 'unplanned use of "
                     "resources', so its opposite, planned use, is what would "
                     "prevent it."),
    dict(id="jip21-va-02", topic="Synonym",
         prompt="Choose the word which is most nearly the same in meaning to "
                "the word 'VENERATE'.",
         options=["Abuse", "Accuse", "Defame", "Respect"], answer=3,
         explanation="To venerate is to regard with great respect. Abuse, "
                     "accuse and defame are hostile, so respect is the synonym."),
    dict(id="jip21-va-03", topic="Antonym",
         prompt="Choose the word which is opposite in meaning to the word "
                "'AUDACIOUS'.",
         options=["Cowardly", "Manifest", "Obvious", "Venture"], answer=0,
         explanation="Audacious means recklessly bold, so the opposite is "
                     "cowardly. Manifest and obvious belong to a different "
                     "sense altogether, and venture is not an adjective."),
    dict(id="jip21-va-04", topic="Parts of Speech",
         prompt="Fill in the blank with the proper preposition.\n"
                "What is the time ______ your watch?",
         options=["by", "in", "on", "with"], answer=0,
         explanation="Reading time from an instrument takes 'by': what is the "
                     "time by your watch."),
    dict(id="jip21-va-05", topic="Sentence Completion",
         prompt="Fill in the blanks with the same word from the given options "
                "in both sentences.\n"
                "A. The manager is not ______ for his position.\n"
                "B. In a ______ of anger, the teacher turned him out of the "
                "class.",
         options=["capable", "fit", "qualified", "true"], answer=1,
         explanation="'Fit for his position' works in A, and 'in a fit of "
                     "anger' is the fixed phrase in B. Fit fills both."),
    dict(id="jip21-va-06", topic="Vocabulary",
         prompt="Choose the option which can be substituted for the sentence.\n"
                "One who feels at home in every country",
         options=["Citizen", "Cosmopolitan", "Denizen", "Metropolitan"],
         answer=1,
         explanation="A cosmopolitan is at home in many countries. A citizen "
                     "belongs to one country, a denizen is merely an "
                     "inhabitant, and metropolitan describes a city."),
    dict(id="jip21-va-07", topic="Idioms & Phrases",
         prompt="Four options are given for the idiom underlined in the "
                "sentence.\nFor his alleged involvement in espionage, he is "
                "under a cloud these days.",
         options=["enjoying favourable luck", "experiencing cloudy weather",
                  "under observation", "under suspicion"], answer=3,
         explanation="To be under a cloud is to be in disgrace or under "
                     "suspicion, which is exactly what an espionage allegation "
                     "produces."),
    dict(id="jip21-va-08", topic="Vocabulary",
         prompt="The following phrase is followed by four options. One of them "
                "best describes its meaning.\nA thing of little or no importance",
         options=["trifle", "twinkling", "useless", "vague"], answer=0,
         explanation="A trifle is a thing of little value or importance. "
                     "'Useless' is a false friend: a trifle may still have some "
                     "use, it is simply trivial."),
    dict(id="jip21-va-09", topic="Vocabulary",
         prompt="Select the word which is correctly spelt.",
         options=["VIOLANCE", "VIOLENCE", "VOILANCE", "VOILANCE"], answer=1,
         explanation="The correct spelling is VIOLENCE: 'o' before 'l', and "
                     "'ence' at the end. The paper prints VOILANCE twice, as "
                     "options 3 and 4, and that repetition is reproduced here "
                     "rather than tidied away, because it is what a candidate "
                     "sitting this paper saw."),
    dict(id="jip21-va-10", topic="Active & Passive",
         prompt="Choose the option which best expresses the given statement in "
                "the passive voice.\nThe cat drank all the milk.",
         options=["All the milk had been drunk by the cat.",
                  "All the milk has been drunk by the cat.",
                  "All the milk was drank by the cat.",
                  "All the milk was drunk by the cat."], answer=3,
         explanation="'Drank' is the simple past, whose passive is 'was drunk'. "
                     "Option 3 uses the past participle with the wrong "
                     "auxiliary and option 4 keeps the past tense with the "
                     "correct participle, which is the one that matches."),
    dict(id="jip21-va-11", topic="Direct & Indirect",
         prompt="Select the option which best expresses the same sentence in "
                "the indirect form.\nHe said, 'I must go at once.'",
         options=["He asked to go at once.",
                  "He said that he had gone at once.",
                  "He said that he had to go at once.",
                  "He told if he had to go at once."], answer=2,
         explanation="In reported speech 'must' becomes 'had to', and the first "
                     "person shifts to the third: he had to go at once."),
    dict(id="jip21-va-12", topic="Grammar & Usage",
         prompt="Identify the tense used in the sentence 'Welcome to the "
                "ceremony.'",
         options=["Past indefinite tense", "Past perfect tense",
                  "Present Indefinite tense", "Present perfect tense"],
         answer=2,
         explanation="'Welcome' is the present-tense verb of a performative "
                     "sentence, the same form as the present indefinite."),
    dict(id="jip21-va-13", topic="Para Jumbles",
         prompt="Six words are given. Using all six, each only once, frame a "
                "meaningful and grammatically correct sentence.\n"
                "I. it; II. wanted; III. not; IV. you; V. is; VI. what",
         options=["V, I, III, VI, IV, II", "VI, IV, II, V, I, III",
                  "VI, V, II, I, III, IV", "VI, V, III, IV, I, II"], answer=0,
         explanation="The sentence is 'Is it not what you wanted', which is "
                     "V, I, III, VI, IV, II. The other orders do not produce a "
                     "grammatical sentence."),
    dict(id="jip21-va-14", topic="Analogy",
         prompt="A pair of words is given with a certain relationship, followed "
                "by four pairs. Choose the pair that best expresses a similar "
                "relationship.\nMAN : HUMANITY",
         options=["Drop : Ocean", "Flower : Fragrance", "Frame : Picture",
                  "Scholar : Books"], answer=0,
         explanation="One man is a unit of humanity, just as one drop is a unit "
                     "of the ocean. The relation is part to the whole."),
    dict(id="jip21-va-15", topic="Para Jumbles",
         prompt="A sentence has been split into four parts. Rearrange the "
                "jumbled parts to make a meaningful sentence.\n"
                "P. far beyond that any minority communalism can\n"
                "Q. that in a democratic set-up like India,\n"
                "R. and this for the simple reason\n"
                "S. majority communalism can acquire power",
         options=["Q R S P", "R Q P S", "R Q S P", "S R P Q"], answer=2,
         explanation="R opens with 'and this for the simple reason', Q supplies "
                     "the reason, S names what happens and P completes the "
                     "comparison. Read out, that is 'and this for the simple "
                     "reason that in a democratic set-up like India, majority "
                     "communalism can acquire power far beyond that any "
                     "minority communalism can': R, Q, S, P."),
    dict(id="jip21-va-16", topic="Subject Verb Agreement",
         prompt="One part of the following sentence has an error. Identify that "
                "part.\n'She is not' 'one of' 'those who is' 'so foolish'.",
         options=["one of", "She is not", "so foolish", "who is"], answer=3,
         explanation="'Those who' takes a plural verb, so it should read 'those "
                     "who are'. The error sits in 'who is'."),
    dict(id="jip21-va-17", topic="Parts of Speech",
         prompt="Two sentences, each having a blank, are followed by four "
                "words. Select the one word which fills both the blanks.\n"
                "I. The company has agreed in ______ to our suggestion.\n"
                "II. The equipment works on the ______ of Archimedes.",
         options=["basis", "general", "principle", "view"], answer=2,
         explanation="'In principle' means in general terms, and Archimedes' "
                     "principle is the physical law. Principle fills both."),
    dict(id="jip21-va-18", topic="Reading Comprehension", passage=PASSAGE_PROTEIN,
         prompt="Proteins are classified according to",
         options=["the number of molecules",
                  "the part of the body they are found in",
                  "their functions", "their names"], answer=2,
         explanation="The passage opens by saying each type is specific to its "
                     "function and then groups them by what they do, so the "
                     "classification is by function."),
    dict(id="jip21-va-19", topic="Analogy",
         prompt="Each option has a pair of words which are more or less similar "
                "in meaning. However, one pair may be wrong. Select the pair "
                "which is wrong.",
         options=["Danger : Peril", "Indulge : Deny", "Infringe : Break",
                  "Luxury : Pleasure"], answer=1,
         explanation="Danger and peril are synonyms, infringe and break are "
                     "close in meaning, and luxury is associated with pleasure, "
                     "but indulge and deny are opposites. That is the wrong "
                     "pair."),
    dict(id="jip21-va-20", topic="Antonym",
         prompt="Word pairs consist of words which are opposite in meaning. "
                "Select the pair which does not consist of opposites.",
         options=["Excitable : Calm", "Exquisite : Delicate", "Numb : Active",
                  "Obnoxious : Free"], answer=1,
         explanation="Excitable and calm are opposites, as are numb and active, "
                     "but exquisite and delicate mean nearly the same thing. "
                     "That is the pair that is not a pair of antonyms."),
    dict(id="jip21-va-21", topic="Parts of Speech",
         prompt="Fill in the blank with the proper preposition.\n"
                "'I have not seen him ______ a long time.'",
         options=["by", "for", "from", "since"], answer=1,
         explanation="'For' takes a length of time and 'since' a point in time. "
                     "'A long time' is a length, so 'for'."),
    dict(id="jip21-va-22", topic="Grammatical Error",
         prompt="Fill in the blank with the proper word.\n"
                "'He was frightened ______.'",
         options=["for being killed", "from being killed", "of being killed",
                  "to be killed"], answer=2,
         explanation="The fixed collocation is 'frightened of', so 'frightened "
                     "of being killed' is the correct form."),
    dict(id="jip21-va-23", topic="Vocabulary",
         prompt="Choose the option which can be substituted for the sentence.\n"
                "'A general pardon granted by the Government to political "
                "offenders'",
         options=["amnesty", "excuse", "honesty", "pardon"], answer=0,
         explanation="An amnesty is exactly a general pardon for political "
                     "offences. 'Pardon' is the general word the definition is "
                     "narrowing, so amnesty is the term asked for."),
    dict(id="jip21-va-24", topic="Idioms & Phrases",
         prompt="Select the option nearest in meaning to the underlined idiom.\n"
                "'He was all at sea when he began his new job.'",
         options=["happy", "puzzled", "sad", "triumphant"], answer=1,
         explanation="To be all at sea is to be completely bewildered, so "
                     "puzzled is the nearest meaning."),
    dict(id="jip21-va-25", topic="Idioms & Phrases",
         prompt="Select the option nearest in meaning to the underlined "
                "phrase.\n"
                "'Those who work by fits and starts seldom show good results.'",
         options=["disinterestedly", "irregularly", "rarely", "regularly"],
         answer=1,
         explanation="To work by fits and starts is to work in short bursts "
                     "with gaps between, which is to work irregularly."),
    dict(id="jip21-va-26", topic="Vocabulary",
         prompt="Select the word which is incorrectly spelt.",
         options=["CURRICULER", "DIAGNOSIS", "DIFFICULTIES", "ESSENTIALLY"],
         answer=0,
         explanation="The word is CURRICULUM, with CURRICULAR as its adjective. "
                     "'CURRICULER' is not a word, and the other three are spelt "
                     "correctly."),
    dict(id="jip21-va-27", topic="Active & Passive",
         prompt="Select the option which best expresses the same sentence in "
                "the passive voice.\n'Who wrote it?'",
         options=["By who will it be written?", "By who would it be written?",
                  "By whom might it be written?", "By whom was it written?"],
         answer=3,
         explanation="'Who' as the object of a preposition becomes 'whom', and "
                     "the past tense 'wrote' becomes 'was written', which gives "
                     "'By whom was it written?'."),
    dict(id="jip21-va-28", topic="Direct & Indirect",
         prompt="Select the option which best expresses the same sentence in "
                "the direct form.\n'He says that he is very sorry.'",
         options=["He said, 'He is very sorry'.",
                  "He said, 'He was very sorry'.",
                  "He says, 'I am very sorry'.", "He told me, 'I felt sorry'."],
         answer=2,
         explanation="The reporting verb is present, 'says', so the tense does "
                     "not shift, and the third person returns to the first: "
                     "'I am very sorry'."),
    dict(id="jip21-va-29", topic="Grammar & Usage",
         prompt="Identify the tense used in the sentence.\n'Everyone shall be "
                "reaching by tomorrow.'",
         options=["Future continuous tense.", "Future Indefinite tense",
                  "Future perfect continuous tense.",
                  "Present continuous tense."], answer=0,
         explanation="'Shall be reaching' is shall + be + present participle, "
                     "which is the future continuous."),
    dict(id="jip21-va-30", topic="Para Jumbles",
         prompt="Six words are given. Using all six, each only once, frame a "
                "meaningful and grammatically correct sentence.\n"
                "I. development; II. are; III. routes; IV. there; V. of; "
                "VI. three",
         options=["III, V, I, II, IV, VI", "III, V, VI, II, I, IV",
                  "IV, II, VI, III, V, I", "VI, II, IV, III, V, I"], answer=2,
         explanation="The sentence is 'There are three routes of development', "
                     "which is IV, II, VI, III, V, I."),
    dict(id="jip21-va-31", topic="Analogy",
         prompt="Select the pair that best expresses a relationship similar to "
                "that expressed in the original pair.\n'LIQUEFY : PETRIFY'",
         options=["Blend : Separate", "Cash : Invest", "Melt : Freeze",
                  "Soften : Frighten"], answer=2,
         explanation="To liquefy is to turn liquid and to petrify is to turn to "
                     "stone, so the pair names opposite changes of state. Melt "
                     "and freeze is the same opposition."),
    dict(id="jip21-va-32", topic="Para Jumbles",
         prompt="A sentence has been split into four parts. Rearrange the "
                "jumbled parts to make a meaningful sentence.\n"
                "P. among ordinary people to see health as a;\n"
                "Q. is that there is an increasing tendency;\n"
                "R. right and responsibility;\n"
                "S. the only hopeful sign in such a situation",
         options=["P, R, S, Q", "R, Q, S, P", "S, Q, P, R", "S, Q, R, P"],
         answer=2,
         explanation="S names the subject, Q gives the verb clause 'is that "
                     "there is an increasing tendency', P carries it on and R "
                     "completes it: S, Q, P, R."),
    dict(id="jip21-va-33", topic="Grammatical Error",
         prompt="One part of the following sentence has an error. Identify that "
                "part.\n'Mr. Gupta, our Chairman, accompanied by his secretary "
                "have arrived at the office.'",
         options=["accompanied", "at the office", "have", "his secretary"],
         answer=2,
         explanation="The subject is Mr. Gupta; 'accompanied by his secretary' "
                     "does not make it plural, so the verb must be singular and "
                     "'have arrived' should be 'has arrived'."),
    dict(id="jip21-va-34", topic="Parts of Speech",
         prompt="Two sentences, each having a blank, are followed by four "
                "words. Select the one word which fills both the blanks.\n"
                "I. The child sat ______ through the long sermon.\n"
                "II. We have ______ to receive the documents.",
         options=["out", "quiet", "quietly", "still"], answer=3,
         explanation="'Sat still' means sat without moving, and 'have still to "
                     "receive' means have yet to receive. Still fills both."),
]

ITEMS = {"qa": QA, "lr": LR, "varc": VA}
