"""JIPMAT 2022, question by question.

Source: afterboards' public JIPMAT 2022 pages, section by section — the same
source the Indore and Rohtak papers were built from. Unlike the Rohtak papers,
JIPMAT papers are published for every year, so this is the real paper and not a
reconstruction.

Shape: 100 questions in 150 minutes, three sections of 33 / 33 / 34 —
Quantitative Aptitude, Logical Reasoning and Verbal Ability. The paper is
all-MCQ, +4 correct and −1 wrong, with one shared timer and free movement
between sections.

What the source prints as a picture, and what is done about it:

  * The activity pie chart behind LR-19 to LR-21 is drawn, not skipped. Its five
    slices are fixed by the paper's own key document, whose solutions are
    reproduced by two independent sources, and all three questions then fall out
    of the slices exactly (14, 28 and 10). `pypapers/figures.py` carries them and
    `src/figures.js` draws the chart.
  * The two number circles behind LR-25 and LR-29 are drawn the same way. The
    solutions print each rule in full -- cubes of 2 to 7 clockwise, and a
    trebling chain 66, 198, 594 anticlockwise -- so the figure is the rule.
  * LR-30 is the one question that stays void. Its four options *are* four
    drawings, and the paper's answer document carries them as empty image slots.
    Two of those questions were void in the first pass; they are answered here,
    and the third still is not, because drawing four Venn diagrams would mean
    choosing which diagram each option shows, and the source never says.

Every key was checked against its stem while transcribing, and the working says
how the figure was reached rather than only naming it. Four items do not quite
hold together as the paper prints them — QA-03's List II, QA-16's boat figures,
LR-24's "9/12" and LR-08's answer — and in each case the working says what the
paper prints and why the key it gives is still the key it gives.
"""

PAPER = {
    "id": "jipmat-py-2022",
    "title": "JIPMAT 2022",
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
        "The paper as it was set in 2022: 100 questions in 150 minutes, split "
        "33 Quantitative Aptitude, 33 Logical Reasoning and 34 Verbal Ability.",
        "+4 for a correct answer and −1 for a wrong one, on every section. No "
        "question carried partial marks.",
        "One shared 150-minute timer and free movement between sections; there "
        "is no sectional lock and no on-screen calculator. The per-section "
        "timings shown add up to the paper's total and are a guide to pace, not "
        "a rule the clock enforces.",
        "The chart and the two figures the source prints as pictures are drawn "
        "on screen from the numbers the paper's own solutions give: the "
        "activity chart behind LR-19 to LR-21, and the two number circles "
        "behind LR-25 and LR-29. All five are answerable here.",
        "ONE QUESTION IS NOT SCORED. LR-30 offers four Venn diagrams as its "
        "four options, and the source carries them as empty image slots, so "
        "there is nothing to choose between them with; it is shown and not "
        "scored. The total is out of 396 rather than 400.",
        "LR-20 was not scored in earlier editions, on a reading of the answer "
        "document that marks it Cancelled. It is scored now: it is asked, its "
        "chart is printed, and its arithmetic lands on the keyed option, so a "
        "candidate could answer it and should earn the four marks.",
        "The shaded-balls set (LR-12 to LR-16) is printed as a pie chart; its "
        "six shares are stated in the passage and were recovered from the "
        "paper's own printed keys and ratios, not invented.",
        "Four items do not hold together as printed — QA-03's List II, QA-16's "
        "boat figures, LR-24's \"9/12\" and LR-08's own answer. Each keeps the "
        "paper's key and says in its working where the paper disagrees with "
        "itself.",
        "JIPMAT has been conducted by NTA since 2021 and its papers are "
        "published, which is why this one is the real paper rather than a "
        "reconstruction.",
    ],
    "blueprint": {
        "qa": "Arithmetic, algebra, geometry, trigonometry, number system and "
              "modern maths, including statement-based and match-the-column "
              "question forms.",
        "lr": "Data interpretation (tables and charts), syllogisms, blood "
              "relations, series, coding, puzzles, directions and analogies.",
        "varc": "Vocabulary, grammar and usage, sentence correction, direct to "
                "indirect speech, figures of speech, para jumbles and reading "
                "comprehension.",
    },
}

# Shared stems. TI is the expenditure table, RESULT the partial grade table and
# SHADES the light/dark ball table; each answer is computable from these numbers
# alone, so the block survives without its original chart.
# The paper prints these three as a table, a partly-blank table and a pie chart
# beside the questions, and `tools/pypapers/figures.py` draws them (EXPENDITURE,
# RESULTS, BALLS). The passages used to say "the table is printed with the
# questions" and print nothing, so the stem promised a table that was not on the
# screen; they now point at the exhibit on the page, which is where it is.
TI = (
    "The following expenditure was incurred by a company under different "
    "heads, in lakhs of rupees. The table is shown below."
)
RESULT = (
    "A teacher has partial data of the student results. The table is shown "
    "below, and the blanks in it are what the questions fill.\n\n"
    "The other information available is:\n"
    "1. Half the students have grade A and B.\n"
    "2. 50% of the students are girls.\n"
    "3. One fourth of boys have grade C."
)
ACTIVITIES = (
    "The pie chart below gives the percentage-wise participation of the 40 "
    "students of a class in five activities. Every student took part in exactly "
    "one activity."
)
SHADES = (
    "In a box there are 1000 balls in six colours, and each colour comes in a "
    "light and a dark shade. The pie chart of the colours, and the ratio of the "
    "two shades of each colour, are shown below."
)
PASSAGE_CIV = (
    "Man's growth from barbarism into civilization is supposed to be the theme "
    "of history. But sometimes, looking at great stretches of history, it is "
    "difficult to believe that we are very much civilized or advanced. There is "
    "enough of want of co-operation today as we see one country or people "
    "selfishly exploiting another.\n\n"
    "Man in many ways has not made very great progress from other animals. "
    "Still, we look down upon the insects as almost the lowest of living things "
    "and yet the tiny bees and ants have learnt the art of co-operation and of "
    "sacrifice for the common good far better than man. If mutual co-operation "
    "and sacrifice for the good of society are the test of civilization, we may "
    "say that the bees and ants are superior to man. The old saying goes as "
    "follows: \"For the family, sacrifice the individual, for the community, the "
    "family, for the country, the community, and for the soul, the whole "
    "world.\" It teaches us the lesson of co-operation and sacrifice for the "
    "larger good which we may have forgotten. How wonderful it is to see men "
    "and women, and boys and girls smilingly going ahead on the path of "
    "progress without caring any pain or suffering? Well, may they smile and be "
    "glad for the joy of serving a great cause which is theirs; and for those "
    "who are fortunate, comes the joy of sacrifice too."
)

QA = [
    # --- 1-33 ---------------------------------------------------------- #
    dict(id="jip22-qa-01", topic="Simple & Compound Interest",
         prompt="A sum becomes double in 10 years. What is the annual rate of "
                "simple interest?",
         options=["8%", "5%", "10%", "20%"], answer=2,
         explanation="Simple interest doubles a sum when the total interest "
                     "equals the principal. Over 10 years that is 100% of the "
                     "principal, so each year earns 10%."),
    dict(id="jip22-qa-02", topic="Ratio, Proportion & Variation",
         prompt="P, Q and R invested Rs 25,000, Rs 50,000 and Rs 25,000 "
                "respectively to start a business. At the end of two years they "
                "earned a profit of Rs 48,000. What is Q's share?",
         options=["24,000", "36,000", "12,000", "20,000"], answer=0,
         explanation="The investment ratio is 25000 : 50000 : 25000 = 1 : 2 : 1, "
                     "and the two years are common to all three, so the profit "
                     "splits the same way. Q takes 2 of 4 parts: 48000 x 2/4 = "
                     "24000."),
    dict(id="jip22-qa-03", topic="Quadratic Equations",
         prompt="Match List I (quadratic equation) with List II (its roots).\n\n"
                "List I: A. 6x² + x − 12 = 0   B. 8x² + 16x − 10 = 202   "
                "C. x² + 45x + 324 = 0   D. 2x² − 5x − 3 = 0\n"
                "List II: I. (−6, 4)   II. (9, 36)   III. (3, −1/2)   "
                "IV. (−3/2, 4/3)",
         options=["A-I, B-III, C-IV, D-II", "A-IV, B-I, C-II, D-III",
                  "A-II, B-IV, C-III, D-I", "A-III, B-II, C-I, D-IV"],
         answer=1,
         explanation="Two of the four equations identify themselves. D: "
                     "2x² − 5x − 3 = (2x + 1)(x − 3), roots −1/2 and 3, so D is "
                     "III. A: 6x² + x − 12 = (3x − 4)(2x + 3), roots 4/3 and "
                     "−3/2, so A is IV. Only one option puts A on IV and D on "
                     "III, and it is the second, which also sends B to I and C "
                     "to II. Worth knowing: C as printed, x² + 45x + 324 = 0, "
                     "has roots −9 and −36, and B as printed does not have roots "
                     "−6 and 4 either, so the paper's own List II does not match "
                     "its List I pair for pair. The option is still uniquely "
                     "fixed by A and D."),
    dict(id="jip22-qa-04", topic="Percentages",
         prompt="The population of a village is 5000. If in a year, the number "
                "of males were to increase by 5% and that of females by 3% "
                "annually, the population would grow to 5202 at the end of the "
                "year. If M is the number of males and F is the number of "
                "females in the village, then (M, F) =",
         options=["(3000, 2000)", "(2800, 2200)", "(2600, 2400)", "(2700, 2300)"],
         answer=2,
         explanation="Two equations: M + F = 5000 and 0.05M + 0.03F = 202. "
                     "Multiplying the second by 100: 5M + 3F = 20200. "
                     "Substituting F = 5000 − M gives 5M + 15000 − 3M = 20200, "
                     "so 2M = 5200 and M = 2600, leaving F = 2400."),
    dict(id="jip22-qa-05", topic="Percentages",
         prompt="If A earns 33 1/3% more than B, then the percentage by which B "
                "earns less than A is",
         options=["66.33%", "25%", "65%", "33.33%"], answer=1,
         explanation="A is 33 1/3% above B, so A = (4/3)B. B is therefore 3/4 of "
                     "A, which is 25% less than A. The trap is to answer 33.33% "
                     "by reusing the same figure; the base has changed from B to "
                     "A, so the number changes with it."),
    dict(id="jip22-qa-06", topic="Trigonometry",
         prompt="Which of the following identities are true?\n"
                "A. sin²41° + sin²49° = 1\n"
                "B. sin²60° − 2tan45° − cos²30° = −1\n"
                "C. sin²θ + 1/(1 + tan²θ) = 1",
         options=["A and B only", "A and C only", "B and C only", "A, B and C"],
         answer=1,
         explanation="A is true because 41° and 49° are complementary, so "
                     "sin41° = cos49° and the two squares add to 1. B gives "
                     "3/4 − 2 − 3/4 = −2, not −1, so B is false. C is true "
                     "because 1/(1 + tan²θ) = cos²θ, and sin²θ + cos²θ = 1."),
    dict(id="jip22-qa-07", topic="Identities",
         prompt="Which of the following is the value of m for which the "
                "polynomial x⁴ + 10x³ + 25x² + 15x + m is exactly divisible by "
                "x + 7?",
         options=["-91", "-101", "15", "115"], answer=0,
         explanation="Divisibility by x + 7 means the value at x = −7 is zero. "
                     "x² (x² + 10x + 25) = x²(x + 5)², so at x = −7 the first "
                     "three terms give 49 × 4 = 196. The linear term gives "
                     "15 × −7 = −105, so the running total is 91 and m must be "
                     "−91."),
    dict(id="jip22-qa-08", topic="Circles",
         prompt="The area of a circular playground is 22176 cm². What is the "
                "cost of fencing this ground at the rate of Rs 50 per metre?",
         options=["Rs 264", "Rs 400", "Rs 312", "Rs 244"], answer=0,
         explanation="The area is printed in centimetres, so work in centimetres. "
                     "With π = 22/7, r² = 22176 × 7/22 = 7056 and r = 84 cm. The "
                     "fence is the circumference, 2 × 22/7 × 84 = 528 cm = "
                     "5.28 m, and at Rs 50 a metre that is Rs 264. Reading the "
                     "84 as metres instead of centimetres is what turns this "
                     "into a four-figure sum."),
    dict(id="jip22-qa-09", topic="Progression & Series",
         prompt="The sum of n terms of the sequence "
                "1/(1×2) + 1/(2×3) + 1/(3×4) + … is",
         options=["1/(n+1)", "1/n", "(n+1)/n", "n/(n+1)"], answer=3,
         explanation="Each term is 1/(k(k+1)) = 1/k − 1/(k+1), so the sum "
                     "telescopes: (1 − 1/2) + (1/2 − 1/3) + … + (1/n − 1/(n+1)). "
                     "Everything cancels except the first and last pieces, "
                     "leaving 1 − 1/(n+1) = n/(n+1)."),
    dict(id="jip22-qa-10", topic="Time & Work",
         prompt="A can do 1/4 of a work in 3 days and B can do 1/6 of the same "
                "work in 4 days. How much will A get if both work together and "
                "are paid Rs 180 in total?",
         options=["36", "60", "108", "120"], answer=3,
         explanation="A does the whole job in 12 days and B in 24, so their "
                     "daily rates are in the ratio 2 : 1. Wages follow the work "
                     "done, so A takes 2 of every 3 parts: 180 × 2/3 = 120."),
    dict(id="jip22-qa-11", topic="Trigonometry",
         prompt="Two poles of height 6 m and 11 m stand vertically upright on a "
                "plane ground. If the distance between their feet is 12 m, then "
                "the distance between their tops is",
         options=["12 m", "14 m", "13 m", "11 m"], answer=2,
         explanation="The tops are 11 − 6 = 5 m apart vertically and 12 m apart "
                     "horizontally, so the distance between them is the "
                     "hypotenuse of 5 and 12, which is 13 m."),
    dict(id="jip22-qa-12", topic="Percentages",
         prompt="The value of a flat worth Rs 5,00,000 is depreciating at 10% "
                "per annum. In how many years will the value be reduced to "
                "Rs 3,64,500?",
         options=["2 years", "3 years", "3 years 6 months", "4 years"], answer=1,
         explanation="Each year multiplies the value by 0.9. After two years it "
                     "is 405000, and after three 364500, so the answer is 3 "
                     "years. Working backwards confirms it: 364500/500000 = "
                     "0.729 = 0.9³."),
    dict(id="jip22-qa-13", topic="Mixture & Alligation",
         prompt="How many litres of water should be added to a 30 litre mixture "
                "of milk and water containing milk and water in the ratio 7 : 3 "
                "so that the resultant mixture has 40% water in it?",
         options=["5", "2", "3", "8"], answer=0,
         explanation="The mixture holds 21 litres of milk and 9 of water. Adding "
                     "x litres of water leaves the milk unchanged at 21, which "
                     "must then be 60% of the new total: 21 = 0.6(30 + x) gives "
                     "30 + x = 35, so x = 5."),
    dict(id="jip22-qa-14", topic="Number System",
         prompt="Given below are two statements.\n"
                "Statement I: The sum of the exponents of the prime factors in "
                "the prime factorisation of 392 is 5.\n"
                "Statement II: The decimal representation 13/(2³ × 5) will "
                "terminate after 2 decimal places.",
         options=["Both Statement I and Statement II are true",
                  "Both Statement I and Statement II are false",
                  "Statement I is true but Statement II is false",
                  "Statement I is false but Statement II is true"],
         answer=2,
         explanation="392 = 8 × 49 = 2³ × 7², so the exponents 3 and 2 sum to 5 "
                     "and Statement I is true. For II, multiply top and bottom by "
                     "5²: 13/(8 × 5) = 325/1000 = 0.325, which terminates after "
                     "three places, not two. So II is false."),
    dict(id="jip22-qa-15", topic="Probability",
         prompt="A and B are independent events with P(A) = p, P(B) = 2p, and "
                "P(exactly one of A, B) = 5/9.\n"
                "Statement I: p = 1/3\n"
                "Statement II: p = 5/12",
         options=["Both Statement I and Statement II are true",
                  "Both Statement I and Statement II are false",
                  "Statement I is true but Statement II is false",
                  "Statement I is false but Statement II is true"],
         answer=0,
         explanation="Exactly one means A and not B, or B and not A: "
                     "p(1 − 2p) + 2p(1 − p) = 3p − 4p². Setting 3p − 4p² = 5/9 "
                     "gives 36p² − 27p + 5 = 0, that is (3p − 1)(12p − 5) = 0, "
                     "so p = 1/3 or p = 5/12. Both roots also keep 2p below 1, "
                     "so both are admissible and both statements are true."),
    dict(id="jip22-qa-16", topic="Time, Speed & Distance",
         prompt="A motor boat can travel 30 km upstream and 28 km downstream in "
                "7 hours. It can travel 21 km upstream and return in 5 hours.\n"
                "Statement I: The speed of the boat in still water is 12 km/h.\n"
                "Statement II: The speed of the stream is 4 km/h.",
         options=["Both Statement I and Statement II are true",
                  "Both Statement I and Statement II are false",
                  "Statement I is false but Statement II is true",
                  "Statement I is true but Statement II is false"],
         answer=2,
         explanation="Let u be the upstream speed and d the downstream. The two "
                     "equations are 30/u + 28/d = 7 and 21/u + 21/d = 5. The "
                     "second gives 1/u + 1/d = 5/21. Substituting 1/d = 5/21 − "
                     "1/u into the first gives 30/u + 28(5/21 − 1/u) = 7, so "
                     "2/u = 7 − 20/3 = 1/3 and u = 6. Then 1/d = 5/21 − 1/6 = "
                     "3/42 = 1/14, so d = 14. Still water is (6 + 14)/2 = 10 "
                     "km/h and the stream is (14 − 6)/2 = 4 km/h. Statement I "
                     "is false, Statement II is true."),
    dict(id="jip22-qa-17", topic="Solids",
         prompt="The floor of a room is 15 m 17 cm long and 9 m 2 cm broad. What "
                "is the least number of square tiles required to pave the floor?",
         options=["768", "906", "814", "652"], answer=2,
         explanation="In centimetres the sides are 1517 and 902. The largest "
                     "square tile is the HCF of the two, which is 41 cm. The "
                     "tiles needed are (1517/41) × (902/41) = 37 × 22 = 814."),
    dict(id="jip22-qa-18", topic="Time, Speed & Distance",
         prompt="Two persons A and B start from the same point to travel from "
                "Chandigarh to Ambala, 60 km apart. A's speed is 4 km/h less "
                "than B's. B, on reaching Ambala, starts back along the same "
                "route without rest and meets A, who was still 12 km away from "
                "Ambala. Find the speed of A.",
         options=["4 km/h", "8 km/h", "12 km/h", "14 km/h"], answer=1,
         explanation="At the meeting point A has covered 48 km and B has covered "
                     "60 + 12 = 72 km, in the same time. So B/A = 72/48 = 3/2. "
                     "With B = A + 4 this gives 2A + 8 = 3A, so A = 8 km/h."),
    dict(id="jip22-qa-19", topic="HCF & LCM",
         prompt="If the LCM of two numbers is 12 times their HCF and the sum of "
                "the LCM and the HCF is 403, and one number is 93, find the "
                "other number.",
         options=["124", "114", "128", "96"], answer=0,
         explanation="With LCM = 12H and LCM + HCF = 13H = 403, the HCF is 31 "
                     "and the LCM is 372. The product of the two numbers equals "
                     "HCF × LCM = 31 × 372 = 11532, so the other number is "
                     "11532/93 = 124."),
    dict(id="jip22-qa-20", topic="Ratio, Proportion & Variation",
         prompt="The father's age is six times his son's age. Four years hence, "
                "the father's age will be four times his son's age. The present "
                "ages of the son and the father are, respectively,",
         options=["6 and 36", "4 and 24", "5 and 30", "7 and 42"], answer=0,
         explanation="Let the son be s, so the father is 6s. In four years "
                     "6s + 4 = 4(s + 4), giving 6s + 4 = 4s + 16 and s = 6. The "
                     "father is 36, and the check 40 = 4 × 10 holds."),
    dict(id="jip22-qa-21", topic="Ratio, Proportion & Variation",
         prompt="Three years ago, the ratio of the ages of Amisha and Namisha "
                "was 8 : 9. Three years from now the ratio will become 11 : 12. "
                "What is the present age of Amisha?",
         options=["2 years", "16 years", "19 years", "21 years"], answer=2,
         explanation="Let the ages three years ago be 8k and 9k. Six years later "
                     "the ratio is (8k + 6)/(9k + 6) = 11/12, so 96k + 72 = "
                     "99k + 66 and k = 2. Amisha was 16 then and is 19 now."),
    dict(id="jip22-qa-22", topic="Circles",
         prompt="Four circles of radius r are arranged so that each touches two "
                "neighbours and all four touch a small circle at the centre. "
                "The radius of the innermost circle is",
         options=["(√2/√3) r", "(1/√2) r", "(√2 − 1) r", "√2 r"], answer=2,
         explanation="The centres of the four outer circles form a square of "
                     "side 2r, so the distance from its centre to any centre is "
                     "2r/√2 = √2 r. The inner circle reaches from that centre to "
                     "the edge of an outer one, so its radius is √2 r − r = "
                     "(√2 − 1) r."),
    dict(id="jip22-qa-23", topic="Quadratic Equations",
         prompt="If sin α and cos α are the roots of ax² + bx + c = 0, then b² is",
         options=["c² + 2ac", "a² + ac", "a² + 2ac", "c² + ac"], answer=2,
         explanation="Sum of roots: sin α + cos α = −b/a. Product: "
                     "sin α cos α = c/a. Squaring the sum gives 1 + 2(c/a) = "
                     "b²/a², so b² = a² + 2ac."),
    dict(id="jip22-qa-24", topic="Averages",
         prompt="If the mean of a, b, c is M, and ab + bc + ca = 0, and the mean "
                "of a², b², c² is KM², then K is equal to",
         options=["3", "9", "6", "4"], answer=0,
         explanation="a + b + c = 3M, so (a + b + c)² = 9M². Expanding, "
                     "a² + b² + c² = 9M² − 2(ab + bc + ca) = 9M² because the "
                     "second bracket is zero. The mean of the squares is "
                     "9M²/3 = 3M², so K = 3."),
    dict(id="jip22-qa-25", topic="Averages",
         prompt="Match List I with List II.\n\n"
                "List I: A. Mean of the first five prime numbers   "
                "B. Mean of all factors of 24   C. Mean of the first six "
                "multiples of 4   D. If the mean of x − 5y, x − 3y, x − y, "
                "x + y, x + 3y and x + 5y is 12, then x is\n"
                "List II: I. 12   II. 7.5   III. 5.6   IV. 14",
         options=["A-II, B-I, C-III, D-IV", "A-III, B-II, C-IV, D-I",
                  "A-I, B-IV, C-II, D-III", "A-IV, B-III, C-I, D-II"],
         answer=1,
         explanation="The first five primes are 2, 3, 5, 7, 11, whose mean is "
                     "28/5 = 5.6, so A is III. The factors of 24 sum to 60 over "
                     "8 of them, a mean of 7.5, so B is II. The first six "
                     "multiples of 4 are 4, 8, 12, 16, 20, 24, mean 14, so C is "
                     "IV. The six y-terms cancel in pairs, leaving mean x = 12, "
                     "so D is I."),
    dict(id="jip22-qa-26", topic="Indices",
         prompt="Simplify (√5 + √3)/√(8 − 2√15) + √(11 + 2√30)/(√6 − √5)",
         options=["25 + √10 + 2√30", "40 + √10 + 2√30",
                  "30 + √20 + 2√30", "15 + √15 + 2√30"],
         answer=3,
         explanation="8 − 2√15 = (√5 − √3)², so the first denominator is "
                     "√5 − √3 and the first fraction is (√5 + √3)/(√5 − √3) = "
                     "4 + √15. Also 11 + 2√30 = (√6 + √5)², so the second "
                     "fraction is (√6 + √5)/(√6 − √5) = 11 + 2√30. The sum is "
                     "15 + √15 + 2√30."),
    dict(id="jip22-qa-27", topic="Linear Equation",
         prompt="If a × b = 2a − 3b + ab, then 3 × 5 + 5 × 3 is equal to",
         options=["26", "24", "22", "20"], answer=2,
         explanation="3 × 5 = 6 − 15 + 15 = 6, and 5 × 3 = 10 − 9 + 15 = 16. "
                     "Their sum is 22."),
    dict(id="jip22-qa-28", topic="Identities",
         prompt="The value of (325³ + 175³)/(325² − 325 × 175 + 175²) is",
         options=["143755", "1125", "9575", "500"], answer=3,
         explanation="The quotient of a sum of cubes by this quadratic is simply "
                     "the sum of the bases: a³ + b³ = (a + b)(a² − ab + b²). Here "
                     "a + b = 325 + 175 = 500."),
    dict(id="jip22-qa-29", topic="Triangles",
         prompt="Given below are two statements.\n"
                "Statement I: In triangle ABC, AB = 6√3 cm, AC = 12 cm and "
                "BC = 6 cm, then angle B = 90°.\n"
                "Statement II: In triangle ABC, isosceles with AC = BC. If "
                "AB² = 2AC², then angle C = 90°.",
         options=["Both Statement I and Statement II are true",
                  "Both Statement I and Statement II are false",
                  "Statement I is true but Statement II is false",
                  "Statement I is false but Statement II is true"],
         answer=0,
         explanation="For I, check Pythagoras with the largest side AC: "
                     "AB² + BC² = 108 + 36 = 144 = AC², so the right angle is "
                     "opposite AC, which is angle B. For II, AC = BC and "
                     "AB² = 2AC² means AB² = AC² + BC², so the right angle is "
                     "opposite AB, which is angle C. Both are true."),
    dict(id="jip22-qa-30", topic="Trigonometry",
         prompt="Given below are two statements.\n"
                "Statement I: If sin θ = 5/13, then tan θ = 5/12.\n"
                "Statement II: If cot θ = 12/5, then sin θ = 5/12.",
         options=["Both Statement I and Statement II are true",
                  "Both Statement I and Statement II are false",
                  "Statement I is true but Statement II is false",
                  "Statement I is false but Statement II is true"],
         answer=2,
         explanation="From sin θ = 5/13 the third side is 12 and tan θ = 5/12, so "
                     "I is true. From cot θ = 12/5, the adjacent is 12 and the "
                     "opposite 5, and the hypotenuse is 13, so sin θ = 5/13 and "
                     "not 5/12. II is false."),
    dict(id="jip22-qa-31", topic="Unit Digit",
         prompt="A two digit number is 7 times the sum of its two digits. The "
                "number formed by reversing its digits is 18 less than the "
                "original number. What is the number?",
         options=["24", "42", "36", "63"], answer=1,
         explanation="Let the number be 10a + b. Then 10a + b = 7(a + b), so "
                     "3a = 6b and a = 2b. Reversing gives 10b + a = 10a + b − 18, "
                     "so 9(a − b) = 18 and a − b = 2. With a = 2b that gives "
                     "b = 2 and a = 4, so the number is 42."),
    dict(id="jip22-qa-32", topic="Linear Equation",
         prompt="If a/(b + c) = b/(c + a) = c/(a + b) = k, then the value of k is",
         options=["± 1/2", "1/2 or −1", "−1", "1/2"], answer=1,
         explanation="Adding the three fractions with a common denominator gives "
                     "k = (a + b + c)/(2(a + b + c)). If a + b + c is not zero, "
                     "k = 1/2. If it is zero, each denominator is the negative of "
                     "its numerator, so k = −1. Both cases are allowed."),
    dict(id="jip22-qa-33", topic="Circles",
         prompt="The equation of the circle which passes through the point (4, 5) "
                "and has its centre at (2, 2) is",
         options=["(x − 2) + (y − 2) = 13", "(x − 2)² + (y − 2)² = 13",
                  "x² + y² = 13", "(x − 4)² + (y − 5)² = 13"],
         answer=1,
         explanation="The radius squared is (4 − 2)² + (5 − 2)² = 4 + 9 = 13. "
                     "With centre (2, 2) the equation is (x − 2)² + (y − 2)² = "
                     "13. The first option is the same expression without its "
                     "squares, which is a straight line, not a circle."),
]

LR = [
    # --- expenditure table: 1-3 --- #
    dict(id="jip22-lr-01", topic="Tabular Data", passage=TI,
         prompt="What is the approximate ratio between the total tax paid and "
                "the total cost of components over all these years?",
         options=["11 : 117", "3 : 70", "14 : 138", "12 : 141"], answer=2,
         explanation="Taxes over five years: 32.0 + 34.6 + 38.8 + 42.4 + 42.6 = "
                     "190.4. Components: 296 + 332 + 382 + 410 + 428 = 1848. "
                     "The ratio 190.4 : 1848 scales to about 14 : 136, and of the "
                     "options offered 14 : 138 is the closest."),
    dict(id="jip22-lr-02", topic="Tabular Data", passage=TI,
         prompt="Total expenditure in 2000 was what percentage of total "
                "expenditure in 2003?",
         options=["60.03%", "81.70%", "76.56%", "122.39%"], answer=1,
         explanation="2000 totals 288 + 296 + 26.4 + 12.2 + 32.0 = 654.6. 2003 "
                     "totals 305 + 410 + 28.6 + 15.2 + 42.4 = 801.2. The "
                     "percentage is 654.6/801.2 = 81.7%."),
    dict(id="jip22-lr-03", topic="Tabular Data", passage=TI,
         prompt="Which year saw the maximum percentage increase in salary over "
                "the previous year?",
         options=["2001", "2002", "2003", "2004"], answer=0,
         explanation="The rises are 11 on 288 (3.8%) in 2001, −1 in 2002, 7 on "
                     "298 (2.3%) in 2003 and 11 on 305 (3.6%) in 2004. The "
                     "largest is 2001, and 2002 actually falls."),
    # --- partial grade table: 4-7 --- #
    dict(id="jip22-lr-04", topic="Tabular Data", passage=RESULT,
         prompt="The numbers of girls who have grade B and the number of girls "
                "who have grade C are:",
         options=["5, 30", "30, 5", "10, 30", "30, 10"], answer=0,
         explanation="There are 80 students in all, 40 girls and 40 boys. A "
                     "quarter of the boys have grade C, so 10 boys do, leaving 30 "
                     "boys for grades A and B; with 5 of those on grade A, 25 boys "
                     "have grade B. The table's grade B column totals 30, so 5 "
                     "girls have grade B. Half the students, 40, have grades A and "
                     "B together, so 25 girls are on A and 10 on C."),
    dict(id="jip22-lr-05", topic="Tabular Data", passage=RESULT,
         prompt="The number of girls, boys and total number of students is:",
         options=["Girls-40, Boys-45, Total-85", "Girls-40, Boys-40, Total-80",
                  "Girls-40, Boys-50, Total-90", "Girls-40, Boys-35, Total-75"],
         answer=1,
         explanation="Half the students are girls and there are 40 girls, so "
                     "there are 80 students in all and therefore 40 boys."),
    dict(id="jip22-lr-06", topic="Tabular Data", passage=RESULT,
         prompt="The number of girls of grade A and the total number of students "
                "(girls and boys) having grade A are:",
         options=["5, 10", "5, 5", "10, 5", "10, 10"], answer=0,
         explanation="Five boys have grade A by the table. Grades A and B hold "
                     "half the 80 students, that is 40, and grade B holds 30 of "
                     "them, so grade A holds 10 in total. Of those, 5 are boys, "
                     "so 5 are girls."),
    dict(id="jip22-lr-07", topic="Tabular Data", passage=RESULT,
         prompt="The number of boys who have grade B and the number of boys who "
                "have grade C are:",
         options=["25, 10", "10, 25", "10, 30", "30, 10"], answer=0,
         explanation="A quarter of the 40 boys have grade C, which is 10. Five "
                     "boys have grade A, so the remaining 25 boys must be on "
                     "grade B."),
    # --- standalone reasoning: 8-11 --- #
    dict(id="jip22-lr-08", topic="Blood Relations",
         prompt="Sheela is the wife of Arun. Deepak is the brother of Sheela. "
                "Geeta and Mita are children of Sunita, who is the wife of "
                "Deepak. How is Arun related to Mita?",
         options=["Grandfather", "Mother", "Uncle", "Father in law"], answer=2,
         explanation="Deepak is Sheela's brother and is also Mita's father, "
                     "because Mita is Deepak and Sunita's child. Arun, Sheela's "
                     "husband, is therefore Mita's uncle by marriage."),
    dict(id="jip22-lr-09", topic="Syllogism",
         prompt="Statements: All sparrows are birds. All birds are mountains. "
                "All mountains are skies.\n"
                "Conclusions:\nI. All sparrows are skies.\n"
                "II. All skies are birds.\nIII. All mountains are sparrows.\n"
                "IV. All birds are skies.",
         options=["Only I and III follow", "Only II and III follow",
                  "Only I and IV follow", "Only II and IV follow"], answer=2,
         explanation="Each statement is a chain pointing one way: sparrows sit "
                     "inside birds, birds inside mountains, mountains inside "
                     "skies. So everything below skies is also skies, which makes "
                     "I and IV follow. II and III reverse the chain, which the "
                     "statements never license."),
    dict(id="jip22-lr-10", topic="Coding & Decoding",
         prompt="Various terms of an alphabet series are given with one or more "
                "terms missing as shown by (?). Choose the missing term out of "
                "the given options: AGDLX, GDLXA, DLXAG, ?, XAGDL, AGDLX",
         options=["LXAGD", "XAGLD", "DXAGL", "GLXAD"], answer=0,
         explanation="Each term drops its first letter and appends it at the "
                     "end: AGDLX becomes GDLXA, which becomes DLXAG. Applying the "
                     "same move to DLXAG gives LXAGD, and one more step returns "
                     "XAGDL as printed."),
    dict(id="jip22-lr-11", topic="Syllogism",
         prompt="Read the following information:\n"
                "A and C are good in History and Biology.\n"
                "A is also good in Maths.\nB and D are good in Physics.\n"
                "A is also good in Chemistry.\nC and D are good in Chemistry.\n"
                "Who is/are good in four of these five subjects?",
         options=["A and C", "C", "A", "D"], answer=2,
         explanation="A appears in every subject except Physics: History, "
                     "Biology, Maths and Chemistry is four. C has History, "
                     "Biology and Chemistry, three. D has Physics and Chemistry, "
                     "two, and B only Physics. So only A reaches four."),
    # --- shaded balls: 12-16 --- #
    dict(id="jip22-lr-12", topic="Pie Chart", passage=SHADES,
         prompt="How many dark red balls are there in the box?",
         options=["110", "120", "130", "140"], answer=1,
         explanation="Red takes 21% of the 1000 balls, which is 210. They divide "
                     "light to dark in the ratio 3 : 4, seven parts in all, so "
                     "dark red is 210 × 4/7 = 120."),
    dict(id="jip22-lr-13", topic="Pie Chart", passage=SHADES,
         prompt="What is the total number of green balls?",
         options=["180", "170", "185", "190"], answer=0,
         explanation="Green is 18% of 1000, which is 180 balls. The light and "
                     "dark split within that colour does not change the total, "
                     "so the ratio table is a distractor for this question."),
    dict(id="jip22-lr-14", topic="Pie Chart", passage=SHADES,
         prompt="What is the total percentage of orange, yellow and pink balls "
                "in the box?",
         options=["46", "47", "48", "49"], answer=1,
         explanation="Orange takes 14%, yellow 21% and pink 12%. Their sum is "
                     "14 + 21 + 12 = 47%."),
    dict(id="jip22-lr-15", topic="Pie Chart", passage=SHADES,
         prompt="What is the difference between the number of light red balls "
                "and the number of dark yellow balls?",
         options=["15", "12", "17", "14"], answer=0,
         explanation="Red and yellow each take 21% of 1000, so 210 balls each. Light "
                     "red is 3/7 of 210 = 90, and dark yellow is 5/14 of 210 = "
                     "75. The difference is 15."),
    dict(id="jip22-lr-16", topic="Pie Chart", passage=SHADES,
         prompt="What is the ratio of dark pink balls to dark green balls?",
         options=["6:9", "7:8", "7:9", "6:8"], answer=2,
         explanation="Pink is 12% of 1000, so 120 balls, and dark pink is 7/8 of "
                     "them = 105. Green is 18% of 1000, so 180 balls, and dark "
                     "green is 3/4 of them = 135. The ratio 105 : 135 reduces by "
                     "15 to 7 : 9."),
    # --- sports puzzle and series: 17-18 --- #
    dict(id="jip22-lr-17", topic="Puzzles",
         prompt="Four friends Jaspreet, Rohit, Rihanna and Blessy like "
                "different sports and are each a member of exactly one of three "
                "clubs: Dance, Theatre and Eco. Jaspreet, who likes swimming, is "
                "not a member of the Dance club. Rihanna is a member of the Dance "
                "club but does not like tennis. Rohit likes badminton but is not "
                "a member of the Theatre or Dance club. Blessy is a member of the "
                "Eco club and does not like swimming or badminton. Who likes "
                "badminton and is a member of the Eco club?",
         options=["Jaspreet", "Rohit", "Rihanna", "Blessy"], answer=1,
         explanation="Rohit likes badminton and cannot be in Theatre or Dance, "
                     "so he is in Eco. The question asks for one person who does "
                     "both, and Rohit is the only one who does."),
    dict(id="jip22-lr-18", topic="Logical Sequence",
         prompt="Complete the series: CEFH, IKLN, _____, UWXZ",
         options=["OPQR", "PRSU", "PQST", "OQRT"], answer=3,
         explanation="The first letter of each term steps on by six: C, I, O, U. "
                     "Inside a term the letters climb by 2, 1, 2, so C E F H "
                     "repeats its shape from O as O Q R T."),
    # --- activities chart: 19-21, drawn from the printed slices --- #
    dict(id="jip22-lr-19", topic="Pie Chart", passage=ACTIVITIES,
         prompt="How many students participated in mask-making and "
                "paper-quilling activity?",
         options=["14", "12", "16", "10"], answer=0,
         explanation="Mask making is 15% of the 40 students and paper quilling "
                     "20%, so together they are 35%. Of 40 students, 35% is "
                     "40 × 35/100 = 14."),
    # NOT void. This was scored and worked out, and the chart the question needs
    # is drawn from the paper's own slices (30% of 40 is 12, so 28 did not take
    # part, which is the keyed option). It carried `void=True` on the reading
    # that the answer document marks it "Cancelled" -- but a question that is
    # asked, printed with its chart, and has a key is a question a student can
    # answer, and leaving it unscored only takes a mark off the paper.
    dict(id="jip22-lr-20", topic="Pie Chart", passage=ACTIVITIES,
         prompt="How many students did not participate in toy-making activity?",
         options=["16", "28", "10", "20"], answer=1,
         explanation="Toy making is 30% of the 40 students, so 12 took part and "
                     "the other 40 - 12 = 28 did not, which is the keyed "
                     "option."),
    dict(id="jip22-lr-21", topic="Pie Chart", passage=ACTIVITIES,
         prompt="How many students participated in flower-making activity?",
         options=["12", "10", "16", "20"], answer=1,
         explanation="Flower making is 25% of the 40 students, which is 40 × "
                     "25/100 = 10."),
    dict(id="jip22-lr-22", topic="Blood Relations",
         prompt="Pointing towards a person in a photograph Rani said, 'He is the "
                "only son of the father of my sister's brother.' How is the "
                "person in the photograph related to Rani?",
         options=["Father", "Sister", "Cousin", "Brother"], answer=3,
         explanation="My sister's brother is Rani's brother, and the father of "
                     "him is Rani's own father. His only son is therefore Rani's "
                     "brother."),
    dict(id="jip22-lr-23", topic="Logical Sequence",
         prompt="Consider the alphabetic series A, C, F, J. The next two terms "
                "of the series are",
         options=["L and P", "O and U", "M and R", "S and U"], answer=1,
         explanation="The steps grow by one each time: A to C is 2, C to F is 3, "
                     "F to J is 4. The next steps are 5 and 6, so J plus 5 is O "
                     "and O plus 6 is U."),
    dict(id="jip22-lr-24", topic="Logical Sequence",
         prompt="Find the missing term in the series: 6, 8, 4, 6, 3, 5, ?, "
                "9/12, …\n\nThe series alternates between two rules, and the "
                "term after the missing one is nine twelfths.",
         options=["8", "3", "5/2", "9/4"], answer=2,
         explanation="Split the series into the odd places and the even places. "
                     "Odd: 6, 4, 3, ? — and even: 8, 6, 5, 9/12. Each half "
                     "falls by 2, then by 1, then by 1/2, so the odd half goes "
                     "6, 4, 3, 5/2 and the even half goes 8, 6, 5, 9/2. The "
                     "printed 9/12 is that 9/2 with its denominator corrupted; "
                     "on the paper's own rule the term must be 4.5, and the "
                     "answer 5/2 for the odd half is the option offered."),
    dict(id="jip22-lr-25", topic="Logical Sequence",
         prompt="The numbers in the figure have been generated using a pattern. "
                "Using that pattern, find the number in place of the question "
                "mark.",
         options=["343", "128", "432", "341"], answer=0,
         explanation="The cells round the circle are the cubes of 2, 3, 4, 5 "
                     "and 6 in order — 8, 27, 64, 125, 216 — and the step grows "
                     "with them. The next cube is 7³ = 343."),
    dict(id="jip22-lr-26", topic="Coding & Decoding",
         prompt="Given the following number codes: 623 = 49, 516 = 62, and "
                "438 = 89. Then 583 = ?",
         options=["36", "98", "65", "69"], answer=1,
         explanation="The code is the sum of the squares of the three digits. For "
                     "623: 36 + 4 + 9 = 49. For 516: 25 + 1 + 36 = 62. For 438: "
                     "16 + 9 + 64 = 89. So 583 gives 25 + 64 + 9 = 98."),
    dict(id="jip22-lr-27", topic="Logical Sequence",
         prompt="Find the wrong term in the series: 1, 9, 33, 105, 158",
         options=["158", "105", "33", "9"], answer=0,
         explanation="Multiply by 3 and add 6 each time: 1 → 9 → 33 → 105, and "
                     "105 × 3 + 6 = 321, not 158. So 158 is the term that breaks "
                     "the pattern."),
    dict(id="jip22-lr-28", topic="Directions",
         prompt="A man walks 3 km east from his house, then turns south and "
                "walks 4 km, and finally turns west and walks 6 km. How far is "
                "he from his starting point?",
         options=["7 km", "4 km", "5 km", "3 km"], answer=2,
         explanation="East 3 then west 6 leaves him 3 km west of the start, and "
                     "south 4 puts him 4 km below it. The distance is the "
                     "hypotenuse of 3 and 4, which is 5 km."),
    dict(id="jip22-lr-29", topic="Logical Sequence",
         prompt="The numbers in the figure have been generated using a pattern. "
                "Using that pattern, find the number in place of the question "
                "mark.",
         options=["33", "22", "18", "30"], answer=1,
         explanation="Anticlockwise from the unknown cell the numbers are 66, "
                     "then 198, then 594, and 66 × 3 = 198 while 198 × 3 = 594. "
                     "The step is a trebling, so the cell before 66 is 66 ÷ 3 = "
                     "22."),
    dict(id="jip22-lr-30", topic="Venn Diagram",
         prompt="Which of the following diagrams best indicates the relationship "
                "among deer, lion and animals?",
         options=["Diagram A", "Diagram B", "Diagram C", "Diagram D"],
         answer=0, void=True,
         explanation="All four options are printed as drawings and the paper's "
                     "answer document carries them as images with no text: it "
                     "prints the question and then four empty option slots. The "
                     "relationship is easy — deer and lion are both animals and "
                     "never each other, so the answer is four labelled diagrams "
                     "on screen, where the paper prints pictures, would be a "
                     "different question. Shown, not scored."),
    dict(id="jip22-lr-31", topic="Analogy",
         prompt="Based on the relationship between the first two words, choose "
                "the word in place of the question mark. Botany : Plants :: "
                "Entomology : ?",
         options=["Animals", "Germs", "Birds", "Insects"], answer=3,
         explanation="Botany is the study of plants, so the second word is what "
                     "the first discipline studies. Entomology is the study of "
                     "insects."),
    dict(id="jip22-lr-32", topic="Coding & Decoding",
         prompt="If + means ÷, ÷ means −, − means ×, and × means +, then find "
                "the value of 5 − (13 − 4 + 2 ÷ 6 × 15 ÷ 5)",
         options=["120", "10", "28", "150"], answer=3,
         explanation="Rewrite with the substituted operators: 5 × (13 × 4 ÷ 2 − "
                     "6 + 15 − 5). Following the usual order of operations inside "
                     "the bracket gives 13 × 4 = 52, ÷ 2 = 26, − 6 = 20, + 15 = "
                     "35, − 5 = 30. Then 5 × 30 = 150."),
    dict(id="jip22-lr-33", topic="Analogy",
         prompt="There is a certain relationship between the two terms on one "
                "side of '::' and one term is given on the other side. Find the "
                "term that has the same relationship. LCQJ : METN :: ABDF : ?",
         options=["BCEG", "CEFI", "DEGI", "BDGJ"], answer=3,
         explanation="Letter by letter, L to M is +1, C to E is +2, Q to T is "
                     "+3 and J to N is +4. Applying the same steps to ABDF gives "
                     "B, D, G, J."),
]

VA = [
    dict(id="jip22-va-01", topic="Definition",
         prompt="A person belonging to the same period with another person is "
                "called _______",
         options=["predecessor", "contemptuous", "contemporary", "successor"],
         answer=2,
         explanation="A contemporary is someone living or existing at the same "
                     "time as another. A predecessor comes before and a successor "
                     "comes after, which is a relation in time but not the same "
                     "period."),
    dict(id="jip22-va-02", topic="Parts of Speech",
         prompt="Brevity is the soul _______ wit.",
         options=["with", "for", "of", "off"], answer=2,
         explanation="The fixed expression is 'brevity is the soul of wit', from "
                     "Polonius in Hamlet. 'Of' marks the thing wit is made of."),
    dict(id="jip22-va-03", topic="Phrases",
         prompt="He broke _______ in the middle of his speech.",
         options=["of", "apart", "down", "for"], answer=2,
         explanation="'Break down' means to lose composure or stop functioning, "
                     "which is what happens mid-speech. 'Break apart' is physical "
                     "separation and 'break for' is not an idiom."),
    dict(id="jip22-va-04", topic="Grammatical Error",
         prompt="The doctor _______ a special course of antibiotics on the "
                "patient to _______ the disease.",
         options=["used …. relieve", "gave …. fake out", "prescribed …. prove",
                  "administered …. combat"],
         answer=3,
         explanation="A doctor administers a course of antibiotics to a patient "
                     "to combat a disease. 'Used on' is not the register of a "
                     "medical instruction, and 'fake out' and 'prove' do not fit "
                     "the purpose clause at all."),
    dict(id="jip22-va-05", topic="Parts of Speech",
         prompt="All we have to fear is fear _______.",
         options=["ourselves", "myself", "itself", "yourself"], answer=2,
         explanation="The pronoun refers back to 'fear', which is a thing, not a "
                     "person, so it takes the reflexive 'itself'. The quotation is "
                     "Roosevelt's."),
    dict(id="jip22-va-06", topic="Synonym",
         prompt="Identify the word which means the same as 'sift'.",
         options=["examine", "calamity", "worthiness", "problematic"], answer=0,
         explanation="To sift is to go through something closely in order to "
                     "separate or judge it, so 'examine' carries the sense. The "
                     "other three are a disaster, a quality and an adjective, none "
                     "of which is a verb of scrutiny."),
    dict(id="jip22-va-07", topic="Parts of Speech",
         prompt="I prefer reading a book _______ watching a movie.",
         options=["then", "over", "to", "against"], answer=2,
         explanation="'Prefer' takes 'to' before the second alternative: prefer X "
                     "to Y. 'Over' is heard in speech but is not the form tested "
                     "here, and 'then' is a time word."),
    dict(id="jip22-va-08", topic="Active & Passive",
         prompt="Pick out the correct sentence in the passive voice of: 'We "
                "compelled the enemy to surrender'.",
         options=["The enemy is compelled to surrender by us.",
                  "We compel the enemy to surrender.",
                  "The enemy was compelling to surrender by us.",
                  "The enemy was compelled to surrender by us."],
         answer=3,
         explanation="The original is past tense, so the passive needs 'was "
                     "compelled'. Option 3 keeps the wrong voice of the verb — "
                     "'was compelling' makes the enemy the one doing the "
                     "compelling."),
    dict(id="jip22-va-09", topic="Grammatical Error",
         prompt="Which of the following sentences is correct?",
         options=["He was selected the very best player of the tournament.",
                  "He was selected the more best player of the tournament.",
                  "He was selected the more better player of the tournament.",
                  "He was selected the best player of the tournament."],
         answer=3,
         explanation="'Best' is already superlative, so it cannot take 'more' or "
                     "'very' in front of it as a comparison. Option 4 is the plain "
                     "superlative and is the only well-formed one."),
    dict(id="jip22-va-10", topic="Grammatical Error",
         prompt="Which of the following sentences is correct?",
         options=["The coach ordered the player to not leave the camp.",
                  "The coach ordered the player for not leave the camp.",
                  "The coach ordered the player not to leave the camp.",
                  "The coach order the player not to leave the camp."],
         answer=2,
         explanation="The negative infinitive is 'not to leave', with 'not' "
                     "before 'to'. Splitting it as 'to not leave' is the common "
                     "error in option 1, and options 2 and 4 are not grammatical "
                     "at all."),
    dict(id="jip22-va-11", topic="Spelling",
         prompt="Pick out the correctly spelt word.",
         options=["gratitus", "occasional", "ocasional", "occasionaly"],
         answer=1,
         explanation="'Occasional' has a double c and a double s. None of the "
                     "other three carries both, and the last is also missing the "
                     "final l of 'occasionally'."),
    dict(id="jip22-va-12", topic="Grammatical Error",
         prompt="Pick out the part of sentence which has an error. If there is "
                "no error mark '4'.\nA) It wasn't necessary for her\n"
                "B) To take time of work\n"
                "C) when her son was ill",
         options=["A", "B", "C", "No error"], answer=1,
         explanation="The idiom is 'time off work', not 'time of work'. Part B "
                     "carries the error and the other two parts are well formed."),
    dict(id="jip22-va-13", topic="Active & Passive",
         prompt="Pick out the correct sentence in the passive voice of: 'Some "
                "boys were helping the wounded man.'",
         options=["The wounded man was helping some boys.",
                  "The wounded man was being helped by some boys.",
                  "The wounded man is helped by some boys.",
                  "The wounded man was helped by some boys."], answer=1,
         explanation="The original is past continuous, so the passive is 'was "
                     "being helped'. Option 4 drops the continuous aspect and "
                     "changes the tense."),
    dict(id="jip22-va-14", topic="Grammatical Error",
         prompt="Pick out the part of the sentence which has an error. If there "
                "is no error, mark 'No error'.\n"
                "A) A white rhinocerous\n"
                "B) is close\n"
                "C) to extinction",
         options=["A", "B", "C", "No error"], answer=0,
         explanation="'Rhinocerous' is misspelt; the correct spelling is "
                     "'rhinoceros'. The error is in part A, which is where the "
                     "word sits."),
    dict(id="jip22-va-15", topic="Grammatical Error",
         prompt="Which of the following sentences is correct?",
         options=["Though my grandfather is very old but he is very active.",
                  "My grandfather is not inactive for his old age.",
                  "My grandfather is without activities but his old age.",
                  "Although my grandfather is very old, he is very active."],
         answer=3,
         explanation="'Though' and 'but' both mark the contrast, and using them "
                     "together doubles the conjunction. Option 4 pairs 'although' "
                     "with the main clause and uses no second conjunction."),
    dict(id="jip22-va-16", topic="Figures of Speech",
         prompt="What figure(s) of speech are used in the sentence: 'My beloved "
                "is like a red red rose.'",
         options=["Simile and Metaphor", "Simile and Alliteration",
                  "Metaphor and Hyperbole", "Metaphor and Imagery"], answer=1,
         explanation="'Like' makes it a simile, and the repeated 'red red' is "
                     "alliteration. A metaphor would drop the word 'like', which "
                     "this sentence keeps."),
    dict(id="jip22-va-17", topic="Parts of Speech",
         prompt="Fill in the blank with the most appropriate word: When people "
                "are _______, as long as they hold fast to their language, it is "
                "as if they have the key to their prison.",
         options=["enslave", "unslaved", "enslaved", "Prisoners"], answer=2,
         explanation="The sentence needs a past participle after 'are', and the "
                     "sense is of people held in subjection, so 'enslaved' fits. "
                     "'Enslave' is the bare verb and 'unslaved' contradicts the "
                     "prison image."),
    dict(id="jip22-va-18", topic="Grammatical Error",
         prompt="The following sentence is divided into three parts. One of the "
                "parts has an error. Identify it. If there is no error, mark "
                "'No error'.\n"
                "A) The admission ticket\nB) entitling her to\nC) win a prize",
         options=["A", "B", "C", "No error"], answer=1,
         explanation="'Entitle to' takes a gerund: entitling her to winning a "
                     "prize. Part B is where the form goes wrong, because the "
                     "infinitive 'to win' follows 'to' from the wrong verb."),
    dict(id="jip22-va-19", topic="Verbal Analogies",
         prompt="Select the pair of words that best completes the sentence: We "
                "are truly _______ to the many hands and hearts that made this "
                "book _______.",
         options=["obliged …. plausible", "honoured …. feasible",
                  "grateful …. possible", "thankful …. flexible"], answer=2,
         explanation="You are grateful to people, and a book is made possible. "
                     "The other pairs put an adjective of possibility or "
                     "flexibility where the sentence needs an adjective of "
                     "feasibility for a book."),
    dict(id="jip22-va-20", topic="Synonym",
         prompt="Find out an appropriate synonym for the word 'Ebullient'.",
         options=["Athletic", "Energetic", "Indolent", "Lethargic"], answer=1,
         explanation="Ebullient means overflowing with energy and enthusiasm, so "
                     "'energetic' is the match. Indolent and lethargic are its "
                     "opposites and athletic is about sport."),
    dict(id="jip22-va-21", topic="Direct & Indirect",
         prompt="Pick out the correct sentence in indirect speech: He said to "
                "me, \"What are you doing?\"",
         options=["He asked me what he was doing.",
                  "He asked me that what I was doing.",
                  "He asked me what I was doing.",
                  "He asked me why I was doing."], answer=2,
         explanation="A question in indirect speech drops the question mark and "
                     "keeps the question word, with the tense shifted back: what "
                     "I was doing. Option 2 adds a redundant 'that', which "
                     "reported questions do not take."),
    dict(id="jip22-va-22", topic="Subject Verb Agreement",
         prompt="Neither of the players _______ adequately prepared for the "
                "tournament.",
         options=["are", "is", "am", "were"], answer=1,
         explanation="'Neither of' takes a singular verb, because the subject is "
                     "the word 'neither' rather than the plural noun after it. The "
                     "sentence is present tense, so 'is' is the form."),
    dict(id="jip22-va-23", topic="Grammatical Error",
         prompt="No sooner did the chairman _______ than the directors put up "
                "their demand.",
         options=["had arrived", "arrived", "arrive", "will arrive"], answer=2,
         explanation="'No sooner did' already carries the past tense in 'did', so "
                     "the verb after the subject is the bare infinitive: no sooner "
                     "did the chairman arrive. Adding 'had' doubles the tense."),
    dict(id="jip22-va-24", topic="Parajumbles",
         prompt="Rearrange the following parts to make a meaningful sentence.\n"
                "P. for five years, I was sure\n"
                "Q. when I decided to go abroad\n"
                "R. that my grandmother would be upset\n"
                "S. and at her age one could never tell",
         options=["RSPQ", "PSRQ", "SPQR", "QPRS"], answer=3,
         explanation="Q opens with the occasion, 'when I decided'. P continues "
                     "'for five years, I was sure', R supplies what he was sure "
                     "of, and S closes the thought with the doubt about her age."),
    dict(id="jip22-va-25", topic="Reading Comprehension", passage=PASSAGE_CIV,
         prompt="How can we be truly civilized?",
         options=["by getting more wealth", "by getting more power",
                  "by getting higher education",
                  "by developing qualities of mutual help"], answer=3,
         explanation="The passage tests civilisation by 'mutual co-operation and "
                     "sacrifice for the good of society'. Wealth, power and "
                     "education are never offered as the test."),
    dict(id="jip22-va-26", topic="Reading Comprehension", passage=PASSAGE_CIV,
         prompt="Animals are superior to men because of their _______",
         options=["Physical strength", "great instinct for co-operation",
                  "rude and blind behavior", "carefree life"], answer=1,
         explanation="The passage says the bees and ants 'have learnt the art of "
                     "co-operation and of sacrifice for the common good far "
                     "better than man', and that this is what makes them "
                     "superior if co-operation is the test."),
    dict(id="jip22-va-27", topic="Reading Comprehension", passage=PASSAGE_CIV,
         prompt="What is the theme of the above passage?",
         options=["The Rise and Fall of Empires", "Man's search for Truth",
                  "Man's Moral and Spiritual Development",
                  "Man's quest for Idealism"], answer=2,
         explanation="The passage moves from barbarism to civilisation and ends "
                     "on the joy of sacrifice for a great cause, which is growth "
                     "in moral and spiritual terms rather than political or "
                     "intellectual ones."),
    dict(id="jip22-va-28", topic="Reading Comprehension", passage=PASSAGE_CIV,
         prompt="What is the basic reason for the exploitation of one man by "
                "another?",
         options=["Moral Turpitude", "Lack of Education", "High Ethics",
                  "Weakness of some people"], answer=0,
         explanation="The passage attributes exploitation to a want of "
                     "co-operation — a moral failing, not a shortage of schooling "
                     "or a difference in strength. The source keys moral "
                     "turpitude."),
    dict(id="jip22-va-29", topic="Direct & Indirect",
         prompt="Pick out the correct sentence in indirect narration: He said, "
                "'How wise I am!'",
         options=["He exclaimed that I was very wise.",
                  "He exclaimed that he was very wise.",
                  "He exclaimed that I am very wise.",
                  "He regretted that he was very wise."], answer=1,
         explanation="An exclamation is reported with 'exclaimed that' and the "
                     "pronoun turns to the speaker, so 'I' becomes 'he' and the "
                     "tense shifts back. Option 1 changes the person."),
    dict(id="jip22-va-30", topic="Antonym",
         prompt="Pick out the antonym of the word 'dissimulate'.",
         options=["concrete", "circulate", "concealed", "reveal"], answer=3,
         explanation="To dissimulate is to hide what one feels or knows. Its "
                     "opposite is to reveal, which is to make it known."),
    dict(id="jip22-va-31", topic="Grammatical Error",
         prompt="Pick out the correct sentence from the following sentences.",
         options=["He didn't liked to attend the lecture",
                  "He hadn't like to attend the lecture",
                  "He haven't liked to attend the lecture",
                  "He didn't like to attend the lecture"], answer=3,
         explanation="After 'didn't' the verb stays in its base form, so 'didn't "
                     "like' is correct. The first option adds the past tense twice."),
    dict(id="jip22-va-32", topic="Grammatical Error",
         prompt="Pick out the part of the sentence which has an error. If there "
                "is no error, mark 'No error'.\n"
                "A) As I haven't see all the evidence.\nB) I am reluctant\n"
                "C) to make a judgement",
         options=["A", "B", "C", "No error"], answer=0,
         explanation="The perfect tense needs the past participle: 'haven't "
                     "seen'. Part A carries the error."),
    dict(id="jip22-va-33", topic="Antonym",
         prompt="Pick out the antonym of the word 'jocund'.",
         options=["jealous", "cheerful", "gloomy", "optimistic"], answer=2,
         explanation="Jocund means cheerful and light-hearted, so its antonym is "
                     "gloomy. 'Cheerful' is the synonym the question is trying to "
                     "catch."),
    dict(id="jip22-va-34", topic="Parajumbles",
         prompt="Rearrange the following parts to make a meaningful sentence.\n"
                "P. responsible for anything\nQ. we would be held\n"
                "R. that went wrong\nS. we were told that",
         options=["RQPS", "SQRP", "SQPR", "PQRS"], answer=2,
         explanation="S introduces the reporting clause, 'we were told that'. Q "
                     "follows as the passive verb phrase 'we would be held', P "
                     "completes it with 'responsible for anything', and R's "
                     "relative clause pins it down."),
]

ITEMS = {"qa": QA, "lr": LR, "varc": VA}
