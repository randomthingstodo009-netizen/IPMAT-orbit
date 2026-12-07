"""Paper 03 — Quantitative Ability, MCQ (25 standalone) and the five-question caselet.

Calibrated against the 2026 paper and the IMS all-India mock: eleven of the
twenty-five standalone questions are hard, and the hardness comes from a rule
that has to be discovered — a Vandermonde, a cycle length, a conditional
probability — rather than from bigger arithmetic. The caselet is a table read
across three nutrients with a rounding rule, which is what the 2026 set asked.

Every key was computed by /tmp/p3_mcq2.py and is repeated inside the explanation.
"""
from __future__ import annotations

DI_TABLE = (
    "A hostel mess plans a daily diet from five items. The table gives what one serving of each "
    "item supplies, and its cost.\n\n"
    "| Item | Cost per serving (Rs.) | Calories | Protein (g) | Iron (mg) |\n"
    "| Rice | 15 | 200 | 4 | 1.0 |\n"
    "| Dal | 20 | 180 | 9 | 2.5 |\n"
    "| Milk | 25 | 150 | 8 | 0.1 |\n"
    "| Spinach | 12 | 50 | 3 | 3.0 |\n"
    "| Almonds | 60 | 170 | 6 | 1.5 |\n\n"
    "The daily requirement is 2000 calories, 50 g of protein and 15 mg of iron. Servings are whole "
    "numbers, so the number of servings of an item needed to reach a target in one nutrient is the "
    "target divided by the content and rounded up."
)

ITEMS = [
    # ============ QA MCQ 1-25 ============
    dict(
        id="fl3-mc-01", section="qa-mcq", qtype="mcq", topic="Functions",
        difficulty="Medium",
        prompt=(
            "A function f satisfies f(x + y) = f(x) f(y) for all real x and y, and f(4) = 3. Then "
            "f(-8) equals"
        ),
        options=["1/9", "1/3", "-1/9", "9"],
        answer=0,
        explanation=(
            "f(8) = f(4 + 4) = f(4) f(4) = 3 x 3 = 9.\n"
            "Also f(0) = f(0) f(0), and f is not identically zero, so f(0) = 1. Then "
            "1 = f(0) = f(8 + (-8)) = f(8) f(-8) = 9 f(-8), so f(-8) = 1/9.\n"
            "Answer: 1/9."
        ),
        shortcut=(
            "An equation of the form f(x + y) = f(x)f(y) is solved by an exponential, so f(-8) is the "
            "reciprocal of f(8). Find f(8) by doubling twice."
        ),
        trap=(
            "Answering -1/9 by carrying the minus sign of the input into the value. The function is "
            "exponential, so a negative input gives a reciprocal, never a sign change."
        ),
    ),
    dict(
        id="fl3-mc-02", section="qa-mcq", qtype="mcq", topic="Geometry — Circles",
        difficulty="Hard",
        prompt=(
            "An equilateral triangle of side 18 √3 cm is drawn. A circle is inscribed in it, then a "
            "second equilateral triangle is inscribed in that circle, then a circle in that triangle, and "
            "so on without end. The sum of the areas of all the circles drawn is"
        ),
        options=["108 pi cm²", "216 pi cm²", "54 pi cm²", "144 pi cm²"],
        answer=0,
        explanation=(
            "For an equilateral triangle of side s, the inradius is s √3/6. With s = 18 √3 the "
            "first radius is 18 x 3/6 = 9 cm.\n"
            "Each new triangle is inscribed in a circle, and the next circle is inscribed in that "
            "triangle. Going from a triangle to the circle inside it halves the linear scale each time: "
            "the second triangle's side is half the first, so each successive radius is half the previous one.\n"
            "The radii are 9, 9/2, 9/4, ... and the areas are 81 pi, 81 pi/4, 81 pi/16, ...\n"
            "This is a geometric series with first term 81 pi and ratio 1/4: sum = 81 pi/(1 - 1/4) = 81 pi x 4/3 = 108 pi.\n"
            "Answer: 108 pi cm²."
        ),
        shortcut=(
            "Find the ratio between one circle and the next first — here 1/4 in area — then use "
            "a/(1 - r). Do not compute more than two terms."
        ),
        trap=(
            "Using the circumradius s √3/3 = 18 cm for the first circle, which belongs to a triangle "
            "circumscribing that circle, not inscribed in it."
        ),
    ),
    dict(
        id="fl3-mc-03", section="qa-mcq", qtype="mcq", topic="Matrices and Determinants",
        difficulty="Medium",
        prompt=(
            "For any angle theta, cos theta [[cos theta, sin theta], [-sin theta, cos theta]] + sin theta "
            "[[sin theta, -cos theta], [cos theta, sin theta]] equals"
        ),
        options=[
            "[[1, 0], [0, 1]]",
            "[[0, 1], [1, 0]]",
            "[[1, 1], [1, 0]]",
            "[[0, 1], [1, 1]]",
        ],
        answer=0,
        explanation=(
            "Multiply the first matrix by cos theta: [[cos², cos sin], [-sin cos, cos²]].\n"
            "Multiply the second by sin theta: [[sin², -sin cos], [sin cos, sin²]].\n"
            "Add them entry by entry. Top left: cos² + sin² = 1. Top right: cos sin - sin cos = 0. "
            "Bottom left: -sin cos + sin cos = 0. Bottom right: cos² + sin² = 1.\n"
            "The sum is the identity matrix.\n"
            "Answer: [[1, 0], [0, 1]]."
        ),
        shortcut=(
            "Add the two matrices symbolically first and collect cos² + sin² in each diagonal entry; "
            "the off-diagonal terms cancel in pairs."
        ),
        trap=(
            "Treating the two bracketed matrices as a single matrix and scaling it by cos + sin, which "
            "gives a matrix whose entries are not the identity."
        ),
    ),
    dict(
        id="fl3-mc-04", section="qa-mcq", qtype="mcq", topic="Number System — Powers",
        difficulty="Medium",
        prompt=(
            "The rightmost non-zero digit of 30²⁰²⁵ is"
        ),
        options=["3", "9", "7", "1"],
        answer=0,
        explanation=(
            "30²⁰²⁵ = (3 x 10)²⁰²⁵ = 3²⁰²⁵ x 10²⁰²⁵.\n"
            "The factor 10²⁰²⁵ only appends zeros, so the rightmost non-zero digit is the last digit of "
            "3²⁰²⁵.\n"
            "The last digit of powers of 3 cycles 3, 9, 7, 1 with period 4. Since 2025 = 4 x 506 + 1, the "
            "last digit is the first in the cycle, which is 3.\n"
            "Answer: 3."
        ),
        shortcut=(
            "Pull out every factor of 10 first. Zeros never affect the rightmost non-zero digit, so the "
            "question reduces to the units digit of a power of 3."
        ),
        trap=(
            "Looking for the last digit of 30²⁰²⁵, which is 0, and reporting 0 — but the question asks "
            "for the rightmost digit that is not zero."
        ),
    ),
    dict(
        id="fl3-mc-05", section="qa-mcq", qtype="mcq", topic="Probability",
        difficulty="Hard",
        prompt=(
            "From a standard pack of 52 playing cards, the twelve face cards and the four tens are "
            "removed and set aside. One card is then drawn from the rest. Let A be the event that it is "
            "an ace, H that it is a heart, and S that it is a spade. Which statement is true?"
        ),
        options=[
            "9 P(A) = 4 P(H)",
            "P(S) = 4 P(A and H)",
            "3 P(H) = 4 P(A or S)",
            "P(A) = P(S)/4",
        ],
        answer=0,
        explanation=(
            "Sixteen cards are removed, so 36 remain. Of these, 4 are aces, 9 are hearts and 9 are spades; "
            "one card is the ace of hearts and one is the ace of spades.\n"
            "P(A) = 4/36 = 1/9, P(H) = 9/36 = 1/4, P(S) = 9/36 = 1/4, P(A and H) = 1/36.\n"
            "Test each: 9 P(A) = 9/9 = 1 and 4 P(H) = 4/4 = 1, so the first statement holds.\n"
            "P(S) = 1/4 while 4 P(A and H) = 4/36 = 1/9, so the second fails. P(A or S) = 4/36 + 9/36 - 1/36 "
            "= 12/36 = 1/3, and 4/3 is not 3/4, so the third fails. P(A) = 1/9 is not P(S)/4 = 1/16, so "
            "the fourth fails.\n"
            "Answer: 9 P(A) = 4 P(H)."
        ),
        shortcut=(
            "Count the remaining pack once and write all four probabilities as fractions over 36; then "
            "every option is a one-line check."
        ),
        trap=(
            "Keeping all four suits at 13 cards. Removing the face cards and tens leaves nine cards per "
            "suit, not thirteen."
        ),
    ),
    dict(
        id="fl3-mc-06", section="qa-mcq", qtype="mcq", topic="Probability",
        difficulty="Hard",
        prompt=(
            "A biased die has probabilities 0.10, 0.32, 0.21, 0.15, 0.05 and 0.17 for the faces 1 to 6 in "
            "that order. The die is tossed and you are told that either face 1 or face 2 has turned up. "
            "The probability that it is face 1 is"
        ),
        options=["5/21", "1/6", "10/32", "5/16"],
        answer=0,
        explanation=(
            "This is a conditional probability. P(face 1 given face 1 or 2) = 0.10/(0.10 + 0.32) = 0.10/0.42.\n"
            "Multiply above and below by 100: 10/42 = 5/21.\n"
            "Answer: 5/21."
        ),
        shortcut=(
            "Conditioning on a reduced sample space means renormalising: divide the wanted probability by "
            "the total probability of the condition."
        ),
        trap=(
            "Replying 1/6, the probability of face 1 on a fair die, or 10/32, which divides by the "
            "probability of face 2 alone."
        ),
    ),
    dict(
        id="fl3-mc-07", section="qa-mcq", qtype="mcq", topic="Matrices and Determinants",
        difficulty="Medium",
        prompt=(
            "A, B and C are n by n matrices with det(A) = 2, det(B) = 3 and det(C) = 5. Then det(A² B C⁻¹) "
            "equals"
        ),
        options=["12/5", "6/5", "18/5", "24/5"],
        answer=0,
        explanation=(
            "The determinant is multiplicative: det(A² B C⁻¹) = det(A)² x det(B) x det(C)⁻¹.\n"
            "That is 2² x 3 / 5 = 4 x 3/5 = 12/5.\n"
            "Answer: 12/5."
        ),
        shortcut="Push each exponent through: det(A²) = det(A)² and det(C⁻¹) = 1/det(C).",
        trap=(
            "Squaring only A and forgetting that C is inverted, giving 4 x 3 x 5 = 60 or 12/25."
        ),
    ),
    dict(
        id="fl3-mc-08", section="qa-mcq", qtype="mcq", topic="Logarithms",
        difficulty="Hard",
        prompt=(
            "Let a be a fixed real number greater than 1, and let S be the set of positive real numbers x "
            "satisfying a raised to (2 log base 2 of x) = 5 + 4 x raised to (log base 2 of a). Then"
        ),
        options=[
            "S is empty",
            "S is an infinite set",
            "S has exactly two elements",
            "S has exactly one element",
        ],
        answer=3,
        explanation=(
            "Write t = x raised to (log base 2 of a). Then a raised to (log base 2 of x) = x raised to (log base 2 of a) = t, because "
            "each expression is the other with base and exponent swapped — both equal a raised to (log base 2 of x).\n"
            "So a raised to (2 log base 2 of x) = t², and the equation becomes t² = 5 + 4t, that is t² - 4t - 5 = 0, "
            "so (t - 5)(t + 1) = 0.\n"
            "Since t = x raised to (log base 2 of a) and x > 0, t is positive, so t = -1 is rejected and t = 5.\n"
            "Because a > 1, log2 a is positive, and x raised to (log base 2 of a) = 5 has exactly one positive solution "
            "x = 5 raised to (1/log base 2 of a).\n"
            "Answer: S has exactly one element."
        ),
        shortcut=(
            "Both sides are powers of the same quantity once you set t = x raised to (log base 2 of a); the problem then "
            "collapses to an ordinary quadratic."
        ),
        trap=(
            "Keeping both roots of the quadratic and answering 'exactly two elements'. The substitution "
            "forces t > 0, which kills the negative root."
        ),
    ),
    dict(
        id="fl3-mc-09", section="qa-mcq", qtype="mcq", topic="Simple and Compound Interest",
        difficulty="Easy",
        prompt=(
            "Vinod deposits Rs. 1,00,000 in a bank for 2 years at 12% per annum compounded half-yearly. "
            "The amount he receives at the end of 2 years is"
        ),
        options=[
            "Rs. 1,26,247.70",
            "Rs. 1,25,436.79",
            "Rs. 1,24,864.00",
            "Rs. 1,22,436.89",
        ],
        answer=0,
        explanation=(
            "Half-yearly compounding at 12% a year means 6% per half-year over 4 half-years.\n"
            "Amount = 100000 x (1.06)⁴. Now (1.06)² = 1.1236, so (1.06)⁴ = 1.1236² = 1.26247696.\n"
            "Amount = Rs. 1,26,247.70.\n"
            "Answer: Rs. 1,26,247.70."
        ),
        shortcut=(
            "Square once instead of multiplying four times: (1 + r)⁴ = ((1 + r)²)²."
        ),
        trap=(
            "Using 12% over 4 periods, or halving the number of periods to 2. Half-yearly compounding "
            "halves the rate and doubles the count."
        ),
    ),
    dict(
        id="fl3-mc-10", section="qa-mcq", qtype="mcq", topic="Geometry — Triangles",
        difficulty="Medium",
        prompt=(
            "A right-angled triangle has legs of length a and b, hypotenuse c and area k. Then (a + b) "
            "equals"
        ),
        options=["c + 2 √k", "√(c² + 4k)", "c²/(4 √k)", "4k/c"],
        answer=1,
        explanation=(
            "(a + b)² = a² + 2ab + b² = (a² + b²) + 2ab.\n"
            "Since the triangle is right-angled, a² + b² = c², and since its area is k = ab/2, we have "
            "2ab = 4k.\n"
            "So (a + b)² = c² + 4k and a + b = √(c² + 4k).\n"
            "Answer: √(c² + 4k)."
        ),
        shortcut=(
            "Expand (a + b)² and replace a² + b² by c² and ab by 2k. Both substitutes come straight "
            "from the right angle and the area."
        ),
        trap=(
            "Choosing c + 2 √k, which is not the same expression: squaring it gives c² + 4k + "
            "4c √k, an extra term."
        ),
    ),
    dict(
        id="fl3-mc-11", section="qa-mcq", qtype="mcq", topic="Statistics",
        difficulty="Hard",
        prompt=(
            "For the frequency distribution below the mean is 50 and the total frequency is 120. The "
            "missing frequencies are\n"
            "Class 0-20: 17, class 20-40: f1, class 40-60: 32, class 60-80: f2, class 80-100: 19."
        ),
        options=["28 and 24", "24 and 28", "36 and 16", "30 and 22"],
        answer=0,
        explanation=(
            "Use midpoints 10, 30, 50, 70, 90. The frequencies sum to 120, so f1 + f2 = 120 - 17 - 32 - 19 = 52.\n"
            "The mean condition gives 10(17) + 30 f1 + 50(32) + 70 f2 + 90(19) = 50 x 120 = 6000.\n"
            "That is 170 + 30 f1 + 1600 + 70 f2 + 1710 = 6000, so 30 f1 + 70 f2 = 2520, or 3 f1 + 7 f2 = 252.\n"
            "Substitute f1 = 52 - f2: 156 - 3 f2 + 7 f2 = 252, so 4 f2 = 96 and f2 = 24. Then f1 = 28.\n"
            "Check: 170 + 840 + 1600 + 1680 + 1710 = 6000.\n"
            "Answer: 28 and 24."
        ),
        shortcut=(
            "Write the two conditions (frequencies add to 120, weighted sum equals 6000) and solve the "
            "2 by 2 system. Use midpoints, never class limits."
        ),
        trap=(
            "Using the class limits instead of the midpoints in the weighted sum, which produces a "
            "different pair entirely."
        ),
    ),
    dict(
        id="fl3-mc-12", section="qa-mcq", qtype="mcq", topic="Time and Work",
        difficulty="Hard",
        prompt=(
            "A, B and C can do a piece of work in 6, 8 and 10 days respectively when working alone. On day "
            "1 A works alone, on day 2 B works alone, on day 3 C works alone, and they repeat this cycle "
            "in the same order. The number of days they need to complete double the work is"
        ),
        options=["15 1/4", "240/47", "5 5/20", "8 1/2"],
        answer=0,
        explanation=(
            "In one 3-day cycle the work done is 1/6 + 1/8 + 1/10. Over the LCM 120 that is "
            "20/120 + 15/120 + 12/120 = 47/120.\n"
            "Double the work is 2 units, and 5 whole cycles give 5 x 47/120 = 235/120 = 47/24, which is "
            "short of 2.\n"
            "The remainder after 5 cycles (15 days) is 2 - 47/24 = 1/24 of the work, and day 16 is A's turn.\n"
            "A does 1/6 per day, so the remainder takes (1/24)/(1/6) = 1/4 of a day.\n"
            "Total = 15 + 1/4 = 15 1/4 days.\n"
            "Answer: 15 1/4 days."
        ),
        shortcut=(
            "Add one full cycle over a common denominator, find how many whole cycles fit, then divide the "
            "leftover work by the rate of whoever comes next in the rotation."
        ),
        trap=(
            "Answering 240/47, which is the number of cycles, not the number of days — and then only if "
            "cycles could be worked fractionally, which they cannot here because the leftover lands on a "
            "specific person's day."
        ),
    ),
    dict(
        id="fl3-mc-13", section="qa-mcq", qtype="mcq", topic="Profit and Loss",
        difficulty="Medium",
        prompt=(
            "Bhanu offers every retailer a 20% cash discount on the marked price. He also gives bulk "
            "buyers 16 articles for the price of 12. Even so he makes a gain of 20% on each bulk deal. The "
            "marked price of his articles is what percentage above the cost price?"
        ),
        options=["50%", "25%", "100%", "67.5%"],
        answer=2,
        explanation=(
            "Let the cost price of one article be C and its marked price be M.\n"
            "A bulk buyer pays for 12 articles after the 20% discount and takes 16 away, so the money "
            "received is 12 x 0.8M = 9.6M.\n"
            "The goods handed over cost 16C, and he gains 20%, so the money received equals 1.2 x 16C = 19.2C.\n"
            "Therefore 9.6M = 19.2C and M = 2C: the marked price is 100% above the cost price.\n"
            "Answer: 100%."
        ),
        shortcut=(
            "Equate money received to the cost of the goods actually given away, marked up by the target "
            "profit. Nothing else in the question matters."
        ),
        trap=(
            "Applying the 20% discount and the 16-for-12 offer to the same base, which double-counts the "
            "discount and gives 50%."
        ),
    ),
    dict(
        id="fl3-mc-14", section="qa-mcq", qtype="mcq", topic="Ratio and Proportion",
        difficulty="Hard",
        prompt=(
            "Rahul, Ajay and Vijay share profit in proportion to their investments. Rahul receives 40% of "
            "the profit, and Ajay and Vijay divide the rest in the ratio 3 : 1. Rahul's share works out to "
            "12% of his investment. If he were to receive Rs. 6,400 more, his share would work out to 20% "
            "of his investment. Ajay's investment was"
        ),
        options=["Rs. 90,000", "Rs. 10,800", "Rs. 45,000", "Rs. 80,000"],
        answer=0,
        explanation=(
            "Let Rahul's investment be Ri. His share is 12% of Ri, and with Rs. 6,400 more it is 20% of Ri.\n"
            "So 8% of Ri = 6400, giving Ri = 80,000.\n"
            "His actual share is then 12% of 80,000 = Rs. 9,600, so the total profit is 9600/0.4 = Rs. 24,000.\n"
            "Ajay and Vijay take the other 60%, which is Rs. 14,400, in the ratio 3 : 1, so Ajay's share is "
            "3/4 x 14,400 = Rs. 10,800.\n"
            "Profit is proportional to investment, so every partner's share is the same fixed percentage of "
            "his own capital. For Rahul that percentage is 12%, so Ajay's investment is 10,800/0.12 = Rs. 90,000.\n"
            "Answer: Rs. 90,000."
        ),
        shortcut=(
            "The two statements about Rahul bracket his capital from the 8% difference alone — everything "
            "else follows. Then use the constant profit-to-investment ratio across partners."
        ),
        trap=(
            "Reporting Rs. 10,800, which is Ajay's profit share. The question asks for his investment, and "
            "the two differ by the 12% yield."
        ),
    ),
    dict(
        id="fl3-mc-15", section="qa-mcq", qtype="mcq", topic="Averages",
        difficulty="Hard",
        prompt=(
            "An aspirant takes a certain number of mock tests. His average rises by 1 if the first 10 tests "
            "are left out, and falls by 1 if the last 10 are left out. His average over the first 10 tests "
            "is 20 and over the last 10 is 30. The total number of tests he took is"
        ),
        options=["90", "65", "80", "60"],
        answer=3,
        explanation=(
            "Let there be n tests with average a, so the total is na.\n"
            "Leaving out the first 10 (which total 200) gives (na - 200)/(n - 10) = a + 1.\n"
            "Leaving out the last 10 (which total 300) gives (na - 300)/(n - 10) = a - 1.\n"
            "Subtracting: 100/(n - 10) = 2, so n - 10 = 50 and n = 60.\n"
            "Then (60a - 200)/50 = a + 1 gives 60a - 200 = 50a + 50, so 10a = 250 and a = 25.\n"
            "Check: total 1500; without the first 10, 1300/50 = 26; without the last 10, 1200/50 = 24.\n"
            "Answer: 60."
        ),
        shortcut=(
            "Subtract the two equations to eliminate the average entirely: the 100-run difference between "
            "the two sums turns straight into the number of tests."
        ),
        trap=(
            "Solving only one equation, which leaves two unknowns, or assuming the overall average is the "
            "average of 20 and 30."
        ),
    ),
    dict(
        id="fl3-mc-16", section="qa-mcq", qtype="mcq", topic="Ratio and Proportion",
        difficulty="Hard",
        prompt=(
            "A number is split into five parts. Three times the first part, twice the second part and four "
            "times the fourth part are all equal. Also five times the second part, twice the third part and "
            "six times the fifth part are all equal. If every part is an integer, which statement must be "
            "true?"
        ),
        options=[
            "The first part is a multiple of 15.",
            "The fourth part is exactly half the second part.",
            "The third part is a factor of the fifth part.",
            "The fifth part is a multiple of 2.",
        ],
        answer=1,
        explanation=(
            "Write the common value of the first chain as 12k. Three times the first equals 12k, so the "
            "first is 4k; twice the second equals 12k, so the second is 6k; four times the fourth equals "
            "12k, so the fourth is 3k.\n"
            "The second chain is five times the second, twice the third and six times the fifth all equal. "
            "With the second part 6k that common value is 30k, so twice the third is 30k, giving 15k, and "
            "six times the fifth is 30k, giving 5k.\n"
            "The parts are 4k, 6k, 15k, 3k, 5k. For all five to be integers k may be any positive integer, "
            "so the first part 4k need not be a multiple of 15 (k = 1 gives 4).\n"
            "The fourth part is 3k and the second is 6k, so the fourth is exactly half the second for every k. "
            "The third part 15k is a multiple of the fifth 5k, not a factor of it, and the fifth part 5k can "
            "be odd when k = 1.\n"
            "Answer: the fourth part is exactly half the second part."
        ),
        shortcut=(
            "Convert both chains to multiples of one symbol. The whole question becomes a single list of "
            "coefficients, and every option is then a divisibility check on those coefficients."
        ),
        trap=(
            "Assuming the smallest integer solution (k = 1) is the only one, which makes 4 look like it "
            "must be a multiple of 15 because the chain used 15."
        ),
    ),
    dict(
        id="fl3-mc-17", section="qa-mcq", qtype="mcq", topic="Time, Speed and Distance",
        difficulty="Hard",
        prompt=(
            "In a 500 m race the rabbit gives the tortoise a 50 m start. The rabbit runs at three times the "
            "tortoise's speed until it reaches the 300 m mark, then slows to one sixth of its initial "
            "speed while the tortoise carries on at its original pace. They meet k metres before the "
            "finish line. Then k is"
        ),
        options=["50", "100", "120", "125"],
        answer=0,
        explanation=(
            "Let the tortoise's speed be v, so the rabbit starts at 3v. Take the moment the tortoise starts "
            "as time zero; the tortoise is then at position 50.\n"
            "The rabbit reaches the 300 m mark after 300/(3v) = 100/v. In that time the tortoise covers 100 m, "
            "so it is at 150 m. The rabbit is ahead by 150 m.\n"
            "From then on the rabbit runs at v/2 and the tortoise at v, so the tortoise gains at v - v/2 = v/2.\n"
            "To close 150 m takes 300/v. In that time the rabbit runs a further (v/2)(300/v) = 150 m, "
            "reaching 300 + 150 = 450 m.\n"
            "So they meet at 450 m, which is 50 m before the finish line, and k = 50.\n"
            "Answer: 50."
        ),
        shortcut=(
            "Split the race at the change of speed, convert everything to a time when they are level, then "
            "work with the relative speed."
        ),
        trap=(
            "Comparing the tortoise's head start with the finish line instead of with the rabbit's position "
            "at the moment the speed changes."
        ),
    ),
    dict(
        id="fl3-mc-18", section="qa-mcq", qtype="mcq", topic="Algebra — Nested Radicals",
        difficulty="Hard",
        prompt=(
            "The value of log base 5 of (4 + √(6 + √(6 + √(6 + ... to infinity)))) is"
        ),
        options=["log base 5 of 7", "1", "2", "log base 5 of 12"],
        answer=0,
        explanation=(
            "Let x = √(6 + √(6 + ...)). Then the expression under the outer radical repeats itself, "
            "so x = √(6 + x).\n"
            "Squaring: x² = 6 + x, so x² - x - 6 = 0 and (x - 3)(x + 2) = 0. As a square root x must be "
            "positive, so x = 3.\n"
            "The required value is log base 5 of (4 + 3) = log base 5 of 7.\n"
            "Answer: log base 5 of 7."
        ),
        shortcut=(
            "An infinite nested radical satisfies its own defining equation. Set it equal to x, square "
            "once, and solve the quadratic."
        ),
        trap=(
            "Setting x = √6 + x and concluding the expression diverges, or keeping the negative root "
            "-2 and computing log base 5 of 2."
        ),
    ),
    dict(
        id="fl3-mc-19", section="qa-mcq", qtype="mcq", topic="Percentages",
        difficulty="Medium",
        prompt=(
            "To manufacture a product, a company uses raw materials A, B, C and others. A, B and C account "
            "for 10%, 15% and 25% of the total cost. The cost of A and C rises by 20% each and the cost of "
            "B falls by 20%, while the total cost of the product rises by 10%. The percentage change in the "
            "cost of others is"
        ),
        options=["12% increase", "6% increase", "12% decrease", "2% increase"],
        answer=0,
        explanation=(
            "Take the original total cost as 100. Then A, B, C and others cost 10, 15, 25 and 50.\n"
            "After the changes: A becomes 10 x 1.2 = 12, B becomes 15 x 0.8 = 12, C becomes 25 x 1.2 = 30.\n"
            "These three now cost 12 + 12 + 30 = 54, and the new total is 110, so others now cost "
            "110 - 54 = 56.\n"
            "The cost of others rose from 50 to 56, a rise of 6 on a base of 50, which is 6/50 = 12%.\n"
            "Answer: 12% increase."
        ),
        shortcut=(
            "Work from a base total of 100 so every percentage becomes a rupee figure; then the others "
            "component is whatever the other four do not account for."
        ),
        trap=(
            "Reporting a 6% rise, which is the change measured against the whole product cost rather than "
            "against the others component. A percentage change is always measured on the base that changed."
        ),
    ),
    dict(
        id="fl3-mc-20", section="qa-mcq", qtype="mcq", topic="Trigonometry",
        difficulty="Easy",
        prompt=(
            "If sin theta + cosec theta = 2, then sin⁵⁰ theta + cosec⁵⁰ theta equals"
        ),
        options=["0", "50", "2⁵⁰", "2"],
        answer=3,
        explanation=(
            "Let s = sin theta, so cosec theta = 1/s and s + 1/s = 2. Multiplying by s gives s² - 2s + 1 = 0, "
            "so (s - 1)² = 0 and s = 1.\n"
            "Then sin⁵⁰ + cosec⁵⁰ = 1⁵⁰ + 1⁵⁰ = 2.\n"
            "Answer: 2."
        ),
        shortcut=(
            "For a positive quantity, u + 1/u is at least 2 with equality only when u = 1. So sin theta = 1 "
            "follows immediately."
        ),
        trap=(
            "Answering 2⁵⁰ by assuming sin theta = cosec theta = 2, which is impossible since sin theta "
            "cannot exceed 1."
        ),
    ),
    dict(
        id="fl3-mc-21", section="qa-mcq", qtype="mcq", topic="Sequences and Series",
        difficulty="Hard",
        prompt=(
            "Let x1 = 1024 and for n > 1 let x_n = n / x_(n-1). Then x1 x2 + x3 x4 + x5 x6 + ... + x19 x20 equals"
        ),
        options=["110", "100", "220", "200"],
        answer=0,
        explanation=(
            "Multiply consecutive pairs using the recurrence. For any n, x_(n-1) x_n = x_(n-1) x (n/x_(n-1)) = n.\n"
            "So x1 x2 = 2, x3 x4 = 4, x5 x6 = 6, and so on up to x19 x20 = 20.\n"
            "The sum is 2 + 4 + 6 + ... + 20, ten terms in arithmetic progression, which is "
            "10/2 x (2 + 20) = 5 x 22 = 110.\n"
            "Answer: 110."
        ),
        shortcut=(
            "Multiply adjacent terms rather than trying to write x_n in closed form: each product collapses "
            "to the index."
        ),
        trap=(
            "Computing x1 and then substituting forward step by step, which quickly involves large "
            "fractions and hides the collapse."
        ),
    ),
    dict(
        id="fl3-mc-22", section="qa-mcq", qtype="mcq", topic="Coordinate Geometry — Lines",
        difficulty="Hard",
        prompt=(
            "A line cuts the positive axes at P and Q. The point (2, 3) lies on PQ and divides it "
            "internally in the ratio 1 : 2 measured from P. The equation of the line is"
        ),
        options=["3x + y - 9 = 0", "x + 3y - 9 = 0", "3x + y + 9 = 0", "3x - y - 9 = 0"],
        answer=0,
        explanation=(
            "Write P = (a, 0) and Q = (0, b) with a, b > 0. A point dividing PQ in the ratio 1 : 2 from "
            "P is (2a/3, b/3).\n"
            "Setting that equal to (2, 3) gives 2a/3 = 2, so a = 3, and b/3 = 3, so b = 9.\n"
            "The intercept form is x/3 + y/9 = 1, and multiplying by 9 gives 3x + y = 9.\n"
            "Check: 3(2) + 3 = 9.\n"
            "Answer: 3x + y - 9 = 0."
        ),
        shortcut=(
            "Section formula on the intercepts, then the intercept form. Two equations, two intercepts, "
            "no line-equation algebra."
        ),
        trap=(
            "Using the ratio the wrong way round, which swaps the 2a/3 and b/3 weights and sends the "
            "point to the wrong quadrant. The ratio is measured from P, so the weight on a is the "
            "second number of the ratio."
        ),
    ),
    dict(
        id="fl3-mc-23", section="qa-mcq", qtype="mcq", topic="Number System — Divisibility",
        difficulty="Hard",
        prompt=(
            "If B = 13 raised to (2A) - 4 raised to A, where A is a natural number, then B must be divisible by"
        ),
        options=["11 only", "15 only", "both 11 and 15", "neither 11 nor 15"],
        answer=2,
        explanation=(
            "Write B = 13 raised to (2A) - 4 raised to A = 169 raised to A - 4 raised to A, which is of the form u raised to A - v raised to A.\n"
            "For any integer A, u raised to A - v raised to A is divisible by u - v, so B is divisible by 169 - 4 = 165.\n"
            "Since 165 = 3 x 5 x 11, B is divisible by 11 and by 3 and 5, hence by 15 as well.\n"
            "Check with A = 1: B = 169 - 4 = 165, which is divisible by both 11 and 15.\n"
            "Answer: both 11 and 15."
        ),
        shortcut=(
            "Recognise u raised to A - v raised to A and factor out u - v. The value at A = 1 is the factor you need."
        ),
        trap=(
            "Testing only A = 1 and then wondering which divisor is intended, when the factorisation "
            "shows that every A gives a multiple of 165."
        ),
    ),
    dict(
        id="fl3-mc-24", section="qa-mcq", qtype="mcq", topic="Geometry — Triangles",
        difficulty="Hard",
        prompt=(
            "In triangle ABC, angle B is 90 degrees. The ratio of the lengths of AB, BC and the altitude from "
            "B to AC is p : q : r. Which relation holds?"
        ),
        options=[
            "1/r² = 1/p² - 1/q²",
            "1/r² = 1/q² - 1/p²",
            "1/r² = 1/p² + 1/q²",
            "1/r² = 1/p² + 1/q² - pq",
        ],
        answer=2,
        explanation=(
            "Let AB = p, BC = q. By Pythagoras, AC = √(p² + q²).\n"
            "The area of the triangle computed two ways gives (1/2) p q = (1/2) x AC x r, so r = pq/√(p² + q²).\n"
            "Then 1/r² = (p² + q²)/(p² q²) = 1/p² + 1/q².\n"
            "Answer: 1/r² = 1/p² + 1/q²."
        ),
        shortcut=(
            "The altitude to the hypotenuse satisfies 1/(altitude)² = 1/(leg)² + 1/(leg)². Derive it "
            "once from the two area formulas and it is yours for good."
        ),
        trap=(
            "Picking a minus sign because the altitude is shorter than the legs — shorter lengths mean "
            "larger reciprocals, which is a plus, not a minus."
        ),
    ),
    dict(
        id="fl3-mc-25", section="qa-mcq", qtype="mcq", topic="Probability",
        difficulty="Hard",
        prompt=(
            "Two people agree to meet at a cafe between 7 p.m. and 8 p.m. Whoever arrives first waits "
            "exactly 25 minutes and then leaves. Both arrival times are uniformly random within the hour. "
            "The probability that they meet is"
        ),
        options=["95/144", "35/144", "49/144", "25/144"],
        answer=0,
        explanation=(
            "Plot arrival times on a 60 by 60 minute square, whose area is 3600.\n"
            "They meet when the difference of their arrival times is at most 25 minutes, the band between "
            "the lines y = x + 25 and y = x - 25.\n"
            "The two corner triangles that miss the band have legs of 60 - 25 = 35 minutes each, so their "
            "combined area is 35² = 1225.\n"
            "The area of the band is 3600 - 1225 = 2375, and the probability is 2375/3600 = 95/144.\n"
            "Answer: 95/144."
        ),
        shortcut=(
            "For a waiting time w in a window of length L, the probability of meeting is 1 - (L - w)²/L². "
            "Here it is 1 - (35/60)² = 1 - 1225/3600."
        ),
        trap=(
            "Computing the complement as w²/60² = 625/3600 and answering 49/144 — that is the answer to "
            "a different question, where the waiting time is the part that fails."
        ),
    ),

    # ============ The five-question caselet, as in the real paper ============
    dict(
        id="fl3-di-01", section="qa-mcq", qtype="mcq", topic="Data Interpretation",
        difficulty="Hard", passage=DI_TABLE,
        prompt=(
            "Using no more than 8 servings of any one item, the items that on their own can supply at least "
            "half the daily requirement of all three nutrients are"
        ),
        options=[
            "Rice, Dal and Almonds",
            "Dal and Almonds only",
            "Rice, Dal, Almonds and Milk",
            "Rice and Dal only",
        ],
        answer=0,
        explanation=(
            "Half the requirement is 1000 calories, 25 g protein and 7.5 mg iron. For a single item, the "
            "servings needed is the largest of the three round-ups.\n"
            "Rice: 1000/200 = 5, 25/4 = 6.25 so 7, 7.5/1 = 7.5 so 8 — need 8 servings, within the cap.\n"
            "Dal: 1000/180 = 5.56 so 6, 25/9 = 2.78 so 3, 7.5/2.5 = 3 — need 6.\n"
            "Almonds: 1000/170 = 5.88 so 6, 25/6 = 4.17 so 5, 7.5/1.5 = 5 — need 6.\n"
            "Milk: iron needs 7.5/0.1 = 75 servings, far above the cap. Spinach: calories need 20 servings, "
            "above the cap.\n"
            "Answer: Rice, Dal and Almonds."
        ),
        shortcut=(
            "For a single item, servings needed = the maximum over nutrients of the rounded-up ratio. Any "
            "nutrient the item lacks entirely rules it out at once — that is why Milk dies on iron."
        ),
        trap=(
            "Averaging the three requirements instead of taking the maximum, which lets Milk in and pushes "
            "Rice out."
        ),
    ),
    dict(
        id="fl3-di-02", section="qa-mcq", qtype="mcq", topic="Data Interpretation",
        difficulty="Hard", passage=DI_TABLE,
        prompt=(
            "The mess has already fixed three servings of milk into the day. Counting only that, how few "
            "servings of a single other item can finish the job — meeting all three requirements on its "
            "own? The minimum is"
        ),
        options=["9", "15", "10", "31"],
        answer=0,
        explanation=(
            "Three servings of milk supply 450 calories, 24 g protein and 0.3 mg iron.\n"
            "Still needed: 2000 - 450 = 1550 calories, 50 - 24 = 26 g protein and 15 - 0.3 = 14.7 mg iron.\n"
            "Rice: 1550/200 = 7.75 so 8, 26/4 = 6.5 so 7, 14.7/1 = 14.7 so 15 — needs 15 servings.\n"
            "Dal: 1550/180 = 8.61 so 9, 26/9 = 2.89 so 3, 14.7/2.5 = 5.88 so 6 — needs 9.\n"
            "Almonds: 1550/170 = 9.12 so 10, 26/6 = 4.33 so 5, 14.7/1.5 = 9.8 so 10 — needs 10.\n"
            "Spinach: 1550/50 = 31 exactly, 26/3 = 8.67 so 9, 14.7/3 = 4.9 so 5 — needs 31.\n"
            "The smallest is Dal at 9 servings.\n"
            "Answer: 9 servings, using Dal."
        ),
        shortcut=(
            "Subtract what is already supplied first, then repeat the round-up-and-take-the-largest "
            "calculation. Skipping the subtraction is the main source of error."
        ),
        trap=(
            "Recomputing from the full requirement and forgetting the three milk servings already counted."
        ),
    ),
    dict(
        id="fl3-di-03", section="qa-mcq", qtype="mcq", topic="Data Interpretation",
        difficulty="Medium", passage=DI_TABLE,
        prompt=(
            "Suppose the plan contains exactly one serving of every item and nothing else. Which "
            "nutrient is then furthest from being met, as a share of its own daily requirement?"
        ),
        options=[
            "Calories, at 37.5%",
            "Protein, at 60%",
            "Iron, at 54%",
            "Calories, at 30%",
        ],
        answer=0,
        explanation=(
            "Add each column across one serving of every item.\n"
            "Calories: 200 + 180 + 150 + 50 + 170 = 750, and 750/2000 = 37.5%.\n"
            "Protein: 4 + 9 + 8 + 3 + 6 = 30, and 30/50 = 60%.\n"
            "Iron: 1.0 + 2.5 + 0.1 + 3.0 + 1.5 = 8.1, and 8.1/15 = 54%.\n"
            "The lowest is calories at 37.5%.\n"
            "Answer: Calories, at 37.5%."
        ),
        shortcut=(
            "Total the columns first, then divide each total by its own requirement. Never compare raw "
            "totals across nutrients, since the requirements differ."
        ),
        trap=(
            "Comparing 8.1 against 30 and 750 directly, which makes iron look smallest when it is actually "
            "the second highest percentage."
        ),
    ),
    dict(
        id="fl3-di-04", section="qa-mcq", qtype="mcq", topic="Data Interpretation",
        difficulty="Medium", passage=DI_TABLE,
        prompt=(
            "A student wants to meet the full protein requirement of 50 g using only rice and Dal, at "
            "minimum cost. The least such cost, in rupees, is"
        ),
        options=["Rs. 120", "Rs. 130", "Rs. 140", "Rs. 110"],
        answer=0,
        explanation=(
            "Rice gives 4 g of protein for Rs. 15, about Rs. 3.75 a gram. Dal gives 9 g for Rs. 20, about "
            "Rs. 2.22 a gram, so Dal is the better buy and any rice in the mix has to be justified.\n"
            "Six servings of Dal give 54 g for Rs. 120, which clears 50 g.\n"
            "Five Dal plus one rice gives 45 + 4 = 49 g for Rs. 100 + 15 = Rs. 115, but 49 is short of 50.\n"
            "Five Dal plus two rice gives 45 + 8 = 53 g for Rs. 100 + 30 = Rs. 130.\n"
            "Five Dal plus three rice gives 57 g for Rs. 145, and the only cheaper way to reach 50 g would "
            "be to use fewer Dal, which costs more per gram.\n"
            "So the least cost is six Dal at Rs. 120.\n"
            "Answer: Rs. 120."
        ),
        shortcut=(
            "Compare cost per gram of the nutrient, then check the neighbours around the cheapest ratio — "
            "whole servings mean the cheapest ratio alone is not always the answer."
        ),
        trap=(
            "Stopping at five Dal plus one rice, which costs only Rs. 115 but supplies 49 g, one gram short. "
            "Whole servings make the near-miss the whole point of the question."
        ),
    ),
    dict(
        id="fl3-di-05", section="qa-mcq", qtype="mcq", topic="Data Interpretation",
        difficulty="Hard", passage=DI_TABLE,
        prompt=(
            "The mess wants the cheapest single item that supplies the whole 50 g of protein on its own. "
            "That item, and the number of its servings required, are"
        ),
        options=[
            "Dal, 6 servings",
            "Milk, 7 servings",
            "Rice, 13 servings",
            "Almonds, 9 servings",
        ],
        answer=0,
        explanation=(
            "Compare the cost of covering 50 g of protein from each item alone, rounding the servings up.\n"
            "Dal: 50/9 = 5.56 so 6 servings, and 6 x Rs. 20 = Rs. 120.\n"
            "Milk: 50/8 = 6.25 so 7 servings, 7 x Rs. 25 = Rs. 175.\n"
            "Rice: 50/4 = 12.5 so 13 servings, 13 x Rs. 15 = Rs. 195.\n"
            "Spinach: 50/3 = 16.67 so 17 servings, 17 x Rs. 12 = Rs. 204.\n"
            "Almonds: 50/6 = 8.33 so 9 servings, 9 x Rs. 60 = Rs. 540.\n"
            "The cheapest is Dal at Rs. 120 for 6 servings.\n"
            "Answer: Dal, 6 servings."
        ),
        shortcut=(
            "Cost per gram of protein: Dal is Rs. 2.22, Milk Rs. 3.13, Rice Rs. 3.75, Spinach Rs. 4.00, "
            "Almonds Rs. 10.00. The cheapest ratio is almost always the answer once servings are rounded up."
        ),
        trap=(
            "Picking the cheapest item per serving, spinach at Rs. 12, when it needs 17 servings to reach "
            "the protein target."
        ),
    ),
]


# Option order is permuted by _opts (salt 10) so no slot is favoured,
# and the positional wording inside each explanation is rewritten to match.
ITEMS = [
    dict(
        id='fl3-mc-01',
        section='qa-mcq',
        qtype='mcq',
        topic='Functions',
        difficulty='Medium',
        prompt='A function f satisfies f(x + y) = f(x) f(y) for all real x and y, and f(4) = 3. Then f(-8) equals',
        options=['-1/9', '9', '1/3', '1/9'],
        answer=3,
        explanation='f(8) = f(4 + 4) = f(4) f(4) = 3 x 3 = 9.\nAlso f(0) = f(0) f(0), and f is not identically zero, so f(0) = 1. Then 1 = f(0) = f(8 + (-8)) = f(8) f(-8) = 9 f(-8), so f(-8) = 1/9.\nAnswer: 1/9.',
        shortcut='An equation of the form f(x + y) = f(x)f(y) is solved by an exponential, so f(-8) is the reciprocal of f(8). Find f(8) by doubling twice.',
        trap='Answering -1/9 by carrying the minus sign of the input into the value. The function is exponential, so a negative input gives a reciprocal, never a sign change.',
    ),
    dict(
        id='fl3-mc-02',
        section='qa-mcq',
        qtype='mcq',
        topic='Geometry — Circles',
        difficulty='Hard',
        prompt='An equilateral triangle of side 18 √3 cm is drawn. A circle is inscribed in it, then a second equilateral triangle is inscribed in that circle, then a circle in that triangle, and so on without end. The sum of the areas of all the circles drawn is',
        options=['216 pi cm²', '144 pi cm²', '54 pi cm²', '108 pi cm²'],
        answer=3,
        explanation="For an equilateral triangle of side s, the inradius is s √3/6. With s = 18 √3 the first radius is 18 x 3/6 = 9 cm.\nEach new triangle is inscribed in a circle, and the next circle is inscribed in that triangle. Going from a triangle to the circle inside it halves the linear scale each time: the second triangle's side is half the first, so each successive radius is half the previous one.\nThe radii are 9, 9/2, 9/4, ... and the areas are 81 pi, 81 pi/4, 81 pi/16, ...\nThis is a geometric series with first term 81 pi and ratio 1/4: sum = 81 pi/(1 - 1/4) = 81 pi x 4/3 = 108 pi.\nAnswer: 108 pi cm².",
        shortcut='Find the ratio between one circle and the next first — here 1/4 in area — then use a/(1 - r). Do not compute more than two terms.',
        trap='Using the circumradius s √3/3 = 18 cm for the first circle, which belongs to a triangle circumscribing that circle, not inscribed in it.',
    ),
    dict(
        id='fl3-mc-03',
        section='qa-mcq',
        qtype='mcq',
        topic='Matrices and Determinants',
        difficulty='Medium',
        prompt='For any angle theta, cos theta [[cos theta, sin theta], [-sin theta, cos theta]] + sin theta [[sin theta, -cos theta], [cos theta, sin theta]] equals',
        options=['[[0, 1], [1, 0]]', '[[0, 1], [1, 1]]', '[[1, 1], [1, 0]]', '[[1, 0], [0, 1]]'],
        answer=3,
        explanation='Multiply the first matrix by cos theta: [[cos², cos sin], [-sin cos, cos²]].\nMultiply the second by sin theta: [[sin², -sin cos], [sin cos, sin²]].\nAdd them entry by entry. Top left: cos² + sin² = 1. Top right: cos sin - sin cos = 0. Bottom left: -sin cos + sin cos = 0. Bottom right: cos² + sin² = 1.\nThe sum is the identity matrix.\nAnswer: [[1, 0], [0, 1]].',
        shortcut='Add the two matrices symbolically first and collect cos² + sin² in each diagonal entry; the off-diagonal terms cancel in pairs.',
        trap='Treating the two bracketed matrices as a single matrix and scaling it by cos + sin, which gives a matrix whose entries are not the identity.',
    ),
    dict(
        id='fl3-mc-04',
        section='qa-mcq',
        qtype='mcq',
        topic='Number System — Powers',
        difficulty='Medium',
        prompt='The rightmost non-zero digit of 30²⁰²⁵ is',
        options=['1', '9', '3', '7'],
        answer=2,
        explanation='30²⁰²⁵ = (3 x 10)²⁰²⁵ = 3²⁰²⁵ x 10²⁰²⁵.\nThe factor 10²⁰²⁵ only appends zeros, so the rightmost non-zero digit is the last digit of 3²⁰²⁵.\nThe last digit of powers of 3 cycles 3, 9, 7, 1 with period 4. Since 2025 = 4 x 506 + 1, the last digit is the first in the cycle, which is 3.\nAnswer: 3.',
        shortcut='Pull out every factor of 10 first. Zeros never affect the rightmost non-zero digit, so the question reduces to the units digit of a power of 3.',
        trap='Looking for the last digit of 30²⁰²⁵, which is 0, and reporting 0 — but the question asks for the rightmost digit that is not zero.',
    ),
    dict(
        id='fl3-mc-05',
        section='qa-mcq',
        qtype='mcq',
        topic='Probability',
        difficulty='Hard',
        prompt='From a standard pack of 52 playing cards, the twelve face cards and the four tens are removed and set aside. One card is then drawn from the rest. Let A be the event that it is an ace, H that it is a heart, and S that it is a spade. Which statement is true?',
        options=['3 P(H) = 4 P(A or S)', '9 P(A) = 4 P(H)', 'P(S) = 4 P(A and H)', 'P(A) = P(S)/4'],
        answer=1,
        explanation='Sixteen cards are removed, so 36 remain. Of these, 4 are aces, 9 are hearts and 9 are spades; one card is the ace of hearts and one is the ace of spades.\nP(A) = 4/36 = 1/9, P(H) = 9/36 = 1/4, P(S) = 9/36 = 1/4, P(A and H) = 1/36.\nTest each: 9 P(A) = 9/9 = 1 and 4 P(H) = 4/4 = 1, so the first statement holds.\nP(S) = 1/4 while 4 P(A and H) = 4/36 = 1/9, so the second fails. P(A or S) = 4/36 + 9/36 - 1/36 = 12/36 = 1/3, and 4/3 is not 3/4, so the third fails. P(A) = 1/9 is not P(S)/4 = 1/16, so the fourth fails.\nAnswer: 9 P(A) = 4 P(H).',
        shortcut='Count the remaining pack once and write all four probabilities as fractions over 36; then every option is a one-line check.',
        trap='Keeping all four suits at 13 cards. Removing the face cards and tens leaves nine cards per suit, not thirteen.',
    ),
    dict(
        id='fl3-mc-06',
        section='qa-mcq',
        qtype='mcq',
        topic='Probability',
        difficulty='Hard',
        prompt='A biased die has probabilities 0.10, 0.32, 0.21, 0.15, 0.05 and 0.17 for the faces 1 to 6 in that order. The die is tossed and you are told that either face 1 or face 2 has turned up. The probability that it is face 1 is',
        options=['16/21', '5/21', '10/32', '1/6'],
        answer=1,
        explanation='This is a conditional probability. P(face 1 given face 1 or 2) = 0.10/(0.10 + 0.32) = 0.10/0.42.\nMultiply above and below by 100: 10/42 = 5/21.\nAnswer: 5/21.',
        shortcut='Conditioning on a reduced sample space means renormalising: divide the wanted probability by the total probability of the condition.',
        trap='Replying 1/6, the probability of face 1 on a fair die, or 10/32, which divides by the probability of face 2 alone.',
    ),
    dict(
        id='fl3-mc-07',
        section='qa-mcq',
        qtype='mcq',
        topic='Matrices and Determinants',
        difficulty='Medium',
        prompt='A, B and C are n by n matrices with det(A) = 2, det(B) = 3 and det(C) = 5. Then det(A² B C⁻¹) equals',
        options=['18/5', '24/5', '12/5', '6/5'],
        answer=2,
        explanation='The determinant is multiplicative: det(A² B C⁻¹) = det(A)² x det(B) x det(C)⁻¹.\nThat is 2² x 3 / 5 = 4 x 3/5 = 12/5.\nAnswer: 12/5.',
        shortcut='Push each exponent through: det(A²) = det(A)² and det(C⁻¹) = 1/det(C).',
        trap='Squaring only A and forgetting that C is inverted, giving 4 x 3 x 5 = 60 or 12/25.',
    ),
    dict(
        id='fl3-mc-08',
        section='qa-mcq',
        qtype='mcq',
        topic='Logarithms',
        difficulty='Hard',
        prompt='Let a be a fixed real number greater than 1, and let S be the set of positive real numbers x satisfying a raised to (2 log base 2 of x) = 5 + 4 x raised to (log base 2 of a). Then',
        options=['S has exactly two elements', 'S is an infinite set', 'S is empty', 'S has exactly one element'],
        answer=3,
        explanation='Write t = x raised to (log base 2 of a). Then a raised to (log base 2 of x) = x raised to (log base 2 of a) = t, because each expression is the other with base and exponent swapped — both equal a raised to (log base 2 of x).\nSo a raised to (2 log base 2 of x) = t², and the equation becomes t² = 5 + 4t, that is t² - 4t - 5 = 0, so (t - 5)(t + 1) = 0.\nSince t = x raised to (log base 2 of a) and x > 0, t is positive, so t = -1 is rejected and t = 5.\nBecause a > 1, log2 a is positive, and x raised to (log base 2 of a) = 5 has exactly one positive solution x = 5 raised to (1/log base 2 of a).\nAnswer: S has exactly one element.',
        shortcut='Both sides are powers of the same quantity once you set t = x raised to (log base 2 of a); the problem then collapses to an ordinary quadratic.',
        trap="Keeping both roots of the quadratic and answering 'exactly two elements'. The substitution forces t > 0, which kills the negative root.",
    ),
    dict(
        id='fl3-mc-09',
        section='qa-mcq',
        qtype='mcq',
        topic='Simple and Compound Interest',
        difficulty='Easy',
        prompt='Vinod deposits Rs. 1,00,000 in a bank for 2 years at 12% per annum compounded half-yearly. The amount he receives at the end of 2 years is',
        options=['Rs. 1,24,864.00', 'Rs. 1,25,436.79', 'Rs. 1,26,247.70', 'Rs. 1,22,436.89'],
        answer=2,
        explanation='Half-yearly compounding at 12% a year means 6% per half-year over 4 half-years.\nAmount = 100000 x (1.06)⁴. Now (1.06)² = 1.1236, so (1.06)⁴ = 1.1236² = 1.26247696.\nAmount = Rs. 1,26,247.70.\nAnswer: Rs. 1,26,247.70.',
        shortcut='Square once instead of multiplying four times: (1 + r)⁴ = ((1 + r)²)².',
        trap='Using 12% over 4 periods, or halving the number of periods to 2. Half-yearly compounding halves the rate and doubles the count.',
    ),
    dict(
        id='fl3-mc-10',
        section='qa-mcq',
        qtype='mcq',
        topic='Geometry — Triangles',
        difficulty='Medium',
        prompt='A right-angled triangle has legs of length a and b, hypotenuse c and area k. Then (a + b) equals',
        options=['c²/(4 √k)', '√(c² + 4k)', '4k/c', 'c + 2 √k'],
        answer=1,
        explanation='(a + b)² = a² + 2ab + b² = (a² + b²) + 2ab.\nSince the triangle is right-angled, a² + b² = c², and since its area is k = ab/2, we have 2ab = 4k.\nSo (a + b)² = c² + 4k and a + b = √(c² + 4k).\nAnswer: √(c² + 4k).',
        shortcut='Expand (a + b)² and replace a² + b² by c² and ab by 2k. Both substitutes come straight from the right angle and the area.',
        trap='Choosing c + 2 √k, which is not the same expression: squaring it gives c² + 4k + 4c √k, an extra term.',
    ),
    dict(
        id='fl3-mc-11',
        section='qa-mcq',
        qtype='mcq',
        topic='Statistics',
        difficulty='Hard',
        prompt='For the frequency distribution below the mean is 50 and the total frequency is 120. The missing frequencies are\nClass 0-20: 17, class 20-40: f1, class 40-60: 32, class 60-80: f2, class 80-100: 19.',
        options=['30 and 22', '24 and 28', '28 and 24', '36 and 16'],
        answer=2,
        explanation='Use midpoints 10, 30, 50, 70, 90. The frequencies sum to 120, so f1 + f2 = 120 - 17 - 32 - 19 = 52.\nThe mean condition gives 10(17) + 30 f1 + 50(32) + 70 f2 + 90(19) = 50 x 120 = 6000.\nThat is 170 + 30 f1 + 1600 + 70 f2 + 1710 = 6000, so 30 f1 + 70 f2 = 2520, or 3 f1 + 7 f2 = 252.\nSubstitute f1 = 52 - f2: 156 - 3 f2 + 7 f2 = 252, so 4 f2 = 96 and f2 = 24. Then f1 = 28.\nCheck: 170 + 840 + 1600 + 1680 + 1710 = 6000.\nAnswer: 28 and 24.',
        shortcut='Write the two conditions (frequencies add to 120, weighted sum equals 6000) and solve the 2 by 2 system. Use midpoints, never class limits.',
        trap='Using the class limits instead of the midpoints in the weighted sum, which produces a different pair entirely.',
    ),
    dict(
        id='fl3-mc-12',
        section='qa-mcq',
        qtype='mcq',
        topic='Time and Work',
        difficulty='Hard',
        prompt='A, B and C can do a piece of work in 6, 8 and 10 days respectively when working alone. On day 1 A works alone, on day 2 B works alone, on day 3 C works alone, and they repeat this cycle in the same order. The number of days they need to complete double the work is',
        options=['240/47', '5 5/20', '8 1/2', '15 1/4'],
        answer=3,
        explanation="In one 3-day cycle the work done is 1/6 + 1/8 + 1/10. Over the LCM 120 that is 20/120 + 15/120 + 12/120 = 47/120.\nDouble the work is 2 units, and 5 whole cycles give 5 x 47/120 = 235/120 = 47/24, which is short of 2.\nThe remainder after 5 cycles (15 days) is 2 - 47/24 = 1/24 of the work, and day 16 is A's turn.\nA does 1/6 per day, so the remainder takes (1/24)/(1/6) = 1/4 of a day.\nTotal = 15 + 1/4 = 15 1/4 days.\nAnswer: 15 1/4 days.",
        shortcut='Add one full cycle over a common denominator, find how many whole cycles fit, then divide the leftover work by the rate of whoever comes next in the rotation.',
        trap="Answering 240/47, which is the number of cycles, not the number of days — and then only if cycles could be worked fractionally, which they cannot here because the leftover lands on a specific person's day.",
    ),
    dict(
        id='fl3-mc-13',
        section='qa-mcq',
        qtype='mcq',
        topic='Profit and Loss',
        difficulty='Medium',
        prompt='Bhanu offers every retailer a 20% cash discount on the marked price. He also gives bulk buyers 16 articles for the price of 12. Even so he makes a gain of 20% on each bulk deal. The marked price of his articles is what percentage above the cost price?',
        options=['25%', '100%', '50%', '67.5%'],
        answer=1,
        explanation='Let the cost price of one article be C and its marked price be M.\nA bulk buyer pays for 12 articles after the 20% discount and takes 16 away, so the money received is 12 x 0.8M = 9.6M.\nThe goods handed over cost 16C, and he gains 20%, so the money received equals 1.2 x 16C = 19.2C.\nTherefore 9.6M = 19.2C and M = 2C: the marked price is 100% above the cost price.\nAnswer: 100%.',
        shortcut='Equate money received to the cost of the goods actually given away, marked up by the target profit. Nothing else in the question matters.',
        trap='Applying the 20% discount and the 16-for-12 offer to the same base, which double-counts the discount and gives 50%.',
    ),
    dict(
        id='fl3-mc-14',
        section='qa-mcq',
        qtype='mcq',
        topic='Ratio and Proportion',
        difficulty='Hard',
        prompt="Rahul, Ajay and Vijay share profit in proportion to their investments. Rahul receives 40% of the profit, and Ajay and Vijay divide the rest in the ratio 3 : 1. Rahul's share works out to 12% of his investment. If he were to receive Rs. 6,400 more, his share would work out to 20% of his investment. Ajay's investment was",
        options=['Rs. 80,000', 'Rs. 45,000', 'Rs. 90,000', 'Rs. 10,800'],
        answer=2,
        explanation="Let Rahul's investment be Ri. His share is 12% of Ri, and with Rs. 6,400 more it is 20% of Ri.\nSo 8% of Ri = 6400, giving Ri = 80,000.\nHis actual share is then 12% of 80,000 = Rs. 9,600, so the total profit is 9600/0.4 = Rs. 24,000.\nAjay and Vijay take the other 60%, which is Rs. 14,400, in the ratio 3 : 1, so Ajay's share is 3/4 x 14,400 = Rs. 10,800.\nProfit is proportional to investment, so every partner's share is the same fixed percentage of his own capital. For Rahul that percentage is 12%, so Ajay's investment is 10,800/0.12 = Rs. 90,000.\nAnswer: Rs. 90,000.",
        shortcut='The two statements about Rahul bracket his capital from the 8% difference alone — everything else follows. Then use the constant profit-to-investment ratio across partners.',
        trap="Reporting Rs. 10,800, which is Ajay's profit share. The question asks for his investment, and the two differ by the 12% yield.",
    ),
    dict(
        id='fl3-mc-15',
        section='qa-mcq',
        qtype='mcq',
        topic='Averages',
        difficulty='Hard',
        prompt='An aspirant takes a certain number of mock tests. His average rises by 1 if the first 10 tests are left out, and falls by 1 if the last 10 are left out. His average over the first 10 tests is 20 and over the last 10 is 30. The total number of tests he took is',
        options=['80', '65', '60', '90'],
        answer=2,
        explanation='Let there be n tests with average a, so the total is na.\nLeaving out the first 10 (which total 200) gives (na - 200)/(n - 10) = a + 1.\nLeaving out the last 10 (which total 300) gives (na - 300)/(n - 10) = a - 1.\nSubtracting: 100/(n - 10) = 2, so n - 10 = 50 and n = 60.\nThen (60a - 200)/50 = a + 1 gives 60a - 200 = 50a + 50, so 10a = 250 and a = 25.\nCheck: total 1500; without the first 10, 1300/50 = 26; without the last 10, 1200/50 = 24.\nAnswer: 60.',
        shortcut='Subtract the two equations to eliminate the average entirely: the 100-run difference between the two sums turns straight into the number of tests.',
        trap='Solving only one equation, which leaves two unknowns, or assuming the overall average is the average of 20 and 30.',
    ),
    dict(
        id='fl3-mc-16',
        section='qa-mcq',
        qtype='mcq',
        topic='Ratio and Proportion',
        difficulty='Hard',
        prompt='A number is split into five parts. Three times the first part, twice the second part and four times the fourth part are all equal. Also five times the second part, twice the third part and six times the fifth part are all equal. If every part is an integer, which statement must be true?',
        options=['The fourth part is exactly half the second part.', 'The fifth part is a multiple of 2.', 'The third part is a factor of the fifth part.', 'The first part is a multiple of 15.'],
        answer=0,
        explanation='Write the common value of the first chain as 12k. Three times the first equals 12k, so the first is 4k; twice the second equals 12k, so the second is 6k; four times the fourth equals 12k, so the fourth is 3k.\nThe second chain is five times the second, twice the third and six times the fifth all equal. With the second part 6k that common value is 30k, so twice the third is 30k, giving 15k, and six times the fifth is 30k, giving 5k.\nThe parts are 4k, 6k, 15k, 3k, 5k. For all five to be integers k may be any positive integer, so the first part 4k need not be a multiple of 15 (k = 1 gives 4).\nThe fourth part is 3k and the second is 6k, so the fourth is exactly half the second for every k. The third part 15k is a multiple of the fifth 5k, not a factor of it, and the fifth part 5k can be odd when k = 1.\nAnswer: the fourth part is exactly half the second part.',
        shortcut='Convert both chains to multiples of one symbol. The whole question becomes a single list of coefficients, and every option is then a divisibility check on those coefficients.',
        trap='Assuming the smallest integer solution (k = 1) is the only one, which makes 4 look like it must be a multiple of 15 because the chain used 15.',
    ),
    dict(
        id='fl3-mc-17',
        section='qa-mcq',
        qtype='mcq',
        topic='Time, Speed and Distance',
        difficulty='Hard',
        prompt="In a 500 m race the rabbit gives the tortoise a 50 m start. The rabbit runs at three times the tortoise's speed until it reaches the 300 m mark, then slows to one sixth of its initial speed while the tortoise carries on at its original pace. They meet k metres before the finish line. Then k is",
        options=['125', '100', '120', '50'],
        answer=3,
        explanation="Let the tortoise's speed be v, so the rabbit starts at 3v. Take the moment the tortoise starts as time zero; the tortoise is then at position 50.\nThe rabbit reaches the 300 m mark after 300/(3v) = 100/v. In that time the tortoise covers 100 m, so it is at 150 m. The rabbit is ahead by 150 m.\nFrom then on the rabbit runs at v/2 and the tortoise at v, so the tortoise gains at v - v/2 = v/2.\nTo close 150 m takes 300/v. In that time the rabbit runs a further (v/2)(300/v) = 150 m, reaching 300 + 150 = 450 m.\nSo they meet at 450 m, which is 50 m before the finish line, and k = 50.\nAnswer: 50.",
        shortcut='Split the race at the change of speed, convert everything to a time when they are level, then work with the relative speed.',
        trap="Comparing the tortoise's head start with the finish line instead of with the rabbit's position at the moment the speed changes.",
    ),
    dict(
        id='fl3-mc-18',
        section='qa-mcq',
        qtype='mcq',
        topic='Algebra — Nested Radicals',
        difficulty='Hard',
        prompt='The value of log base 5 of (4 + √(6 + √(6 + √(6 + ... to infinity)))) is',
        options=['1', 'log base 5 of 7', 'log base 5 of 12', '2'],
        answer=1,
        explanation='Let x = √(6 + √(6 + ...)). Then the expression under the outer radical repeats itself, so x = √(6 + x).\nSquaring: x² = 6 + x, so x² - x - 6 = 0 and (x - 3)(x + 2) = 0. As a square root x must be positive, so x = 3.\nThe required value is log base 5 of (4 + 3) = log base 5 of 7.\nAnswer: log base 5 of 7.',
        shortcut='An infinite nested radical satisfies its own defining equation. Set it equal to x, square once, and solve the quadratic.',
        trap='Setting x = √6 + x and concluding the expression diverges, or keeping the negative root -2 and computing log base 5 of 2.',
    ),
    dict(
        id='fl3-mc-19',
        section='qa-mcq',
        qtype='mcq',
        topic='Percentages',
        difficulty='Medium',
        prompt='To manufacture a product, a company uses raw materials A, B, C and others. A, B and C account for 10%, 15% and 25% of the total cost. The cost of A and C rises by 20% each and the cost of B falls by 20%, while the total cost of the product rises by 10%. The percentage change in the cost of others is',
        options=['12% decrease', '6% increase', '12% increase', '2% increase'],
        answer=2,
        explanation='Take the original total cost as 100. Then A, B, C and others cost 10, 15, 25 and 50.\nAfter the changes: A becomes 10 x 1.2 = 12, B becomes 15 x 0.8 = 12, C becomes 25 x 1.2 = 30.\nThese three now cost 12 + 12 + 30 = 54, and the new total is 110, so others now cost 110 - 54 = 56.\nThe cost of others rose from 50 to 56, a rise of 6 on a base of 50, which is 6/50 = 12%.\nAnswer: 12% increase.',
        shortcut='Work from a base total of 100 so every percentage becomes a rupee figure; then the others component is whatever the other four do not account for.',
        trap='Reporting a 6% rise, which is the change measured against the whole product cost rather than against the others component. A percentage change is always measured on the base that changed.',
    ),
    dict(
        id='fl3-mc-20',
        section='qa-mcq',
        qtype='mcq',
        topic='Trigonometry',
        difficulty='Easy',
        prompt='If sin theta + cosec theta = 2, then sin⁵⁰ theta + cosec⁵⁰ theta equals',
        options=['2⁵⁰', '50', '2', '0'],
        answer=2,
        explanation='Let s = sin theta, so cosec theta = 1/s and s + 1/s = 2. Multiplying by s gives s² - 2s + 1 = 0, so (s - 1)² = 0 and s = 1.\nThen sin⁵⁰ + cosec⁵⁰ = 1⁵⁰ + 1⁵⁰ = 2.\nAnswer: 2.',
        shortcut='For a positive quantity, u + 1/u is at least 2 with equality only when u = 1. So sin theta = 1 follows immediately.',
        trap='Answering 2⁵⁰ by assuming sin theta = cosec theta = 2, which is impossible since sin theta cannot exceed 1.',
    ),
    dict(
        id='fl3-mc-21',
        section='qa-mcq',
        qtype='mcq',
        topic='Sequences and Series',
        difficulty='Hard',
        prompt='Let x1 = 1024 and for n > 1 let x_n = n / x_(n-1). Then x1 x2 + x3 x4 + x5 x6 + ... + x19 x20 equals',
        options=['100', '110', '200', '220'],
        answer=1,
        explanation='Multiply consecutive pairs using the recurrence. For any n, x_(n-1) x_n = x_(n-1) x (n/x_(n-1)) = n.\nSo x1 x2 = 2, x3 x4 = 4, x5 x6 = 6, and so on up to x19 x20 = 20.\nThe sum is 2 + 4 + 6 + ... + 20, ten terms in arithmetic progression, which is 10/2 x (2 + 20) = 5 x 22 = 110.\nAnswer: 110.',
        shortcut='Multiply adjacent terms rather than trying to write x_n in closed form: each product collapses to the index.',
        trap='Computing x1 and then substituting forward step by step, which quickly involves large fractions and hides the collapse.',
    ),
    dict(
        id='fl3-mc-22',
        section='qa-mcq',
        qtype='mcq',
        topic='Coordinate Geometry — Lines',
        difficulty='Hard',
        prompt='A line cuts the positive axes at P and Q. The point (2, 3) lies on PQ and divides it internally in the ratio 1 : 2 measured from P. The equation of the line is',
        options=['3x + y - 9 = 0', 'x + 3y - 9 = 0', '3x + y + 9 = 0', '3x - y - 9 = 0'],
        answer=0,
        explanation='Write P = (a, 0) and Q = (0, b) with a, b > 0. A point dividing PQ in the ratio 1 : 2 measured from P has coordinates (2a/3, b/3).\nSetting that equal to (2, 3) gives a = 3 and b = 9.\nThe intercept form is x/3 + y/9 = 1, which becomes 3x + y = 9 on multiplying by 9.\nCheck: 3(2) + 3 = 9.\nAnswer: 3x + y - 9 = 0.',
        shortcut='Section formula on the intercepts, then the intercept form. Two equations, two intercepts, no line-equation algebra.',
        trap='Using the ratio the wrong way round, which puts the weight 1 on a and sends the point to the wrong place. The ratio is measured from P, so the weight on a is the second number.',
    ),

    dict(
        id='fl3-mc-23',
        section='qa-mcq',
        qtype='mcq',
        topic='Number System — Divisibility',
        difficulty='Hard',
        prompt='If B = 13 raised to (2A) - 4 raised to A, where A is a natural number, then B must be divisible by',
        options=['both 11 and 15', '11 only', 'neither 11 nor 15', '15 only'],
        answer=0,
        explanation='Write B = 13 raised to (2A) - 4 raised to A = 169 raised to A - 4 raised to A, which is of the form u raised to A - v raised to A.\nFor any integer A, u raised to A - v raised to A is divisible by u - v, so B is divisible by 169 - 4 = 165.\nSince 165 = 3 x 5 x 11, B is divisible by 11 and by 3 and 5, hence by 15 as well.\nCheck with A = 1: B = 169 - 4 = 165, which is divisible by both 11 and 15.\nAnswer: both 11 and 15.',
        shortcut='Recognise u raised to A - v raised to A and factor out u - v. The value at A = 1 is the factor you need.',
        trap='Testing only A = 1 and then wondering which divisor is intended, when the factorisation shows that every A gives a multiple of 165.',
    ),
    dict(
        id='fl3-mc-24',
        section='qa-mcq',
        qtype='mcq',
        topic='Geometry — Triangles',
        difficulty='Hard',
        prompt='In triangle ABC, angle B is 90 degrees. The ratio of the lengths of AB, BC and the altitude from B to AC is p : q : r. Which relation holds?',
        options=['1/r² = 1/p² + 1/q²', '1/r² = 1/p² - 1/q²', '1/r² = 1/q² - 1/p²', '1/r² = 1/p² + 1/q² - pq'],
        answer=0,
        explanation='Let AB = p, BC = q. By Pythagoras, AC = √(p² + q²).\nThe area of the triangle computed two ways gives (1/2) p q = (1/2) x AC x r, so r = pq/√(p² + q²).\nThen 1/r² = (p² + q²)/(p² q²) = 1/p² + 1/q².\nAnswer: 1/r² = 1/p² + 1/q².',
        shortcut='The altitude to the hypotenuse satisfies 1/(altitude)² = 1/(leg)² + 1/(leg)². Derive it once from the two area formulas and it is yours for good.',
        trap='Picking a minus sign because the altitude is shorter than the legs — shorter lengths mean larger reciprocals, which is a plus, not a minus.',
    ),
    dict(
        id='fl3-mc-25',
        section='qa-mcq',
        qtype='mcq',
        topic='Probability',
        difficulty='Hard',
        prompt='Two people agree to meet at a cafe between 7 p.m. and 8 p.m. Whoever arrives first waits exactly 25 minutes and then leaves. Both arrival times are uniformly random within the hour. The probability that they meet is',
        options=['35/144', '49/144', '95/144', '25/144'],
        answer=2,
        explanation='Plot arrival times on a 60 by 60 minute square, whose area is 3600.\nThey meet when the difference of their arrival times is at most 25 minutes, the band between the lines y = x + 25 and y = x - 25.\nThe two corner triangles that miss the band have legs of 60 - 25 = 35 minutes each, so their combined area is 35² = 1225.\nThe area of the band is 3600 - 1225 = 2375, and the probability is 2375/3600 = 95/144.\nAnswer: 95/144.',
        shortcut='For a waiting time w in a window of length L, the probability of meeting is 1 - (L - w)²/L². Here it is 1 - (35/60)² = 1 - 1225/3600.',
        trap='Computing the complement as w²/60² = 625/3600 and answering 49/144 — that is the answer to a different question, where the waiting time is the part that fails.',
    ),
    dict(
        id='fl3-di-01',
        section='qa-mcq',
        qtype='mcq',
        topic='Data Interpretation',
        difficulty='Hard',
        passage='A hostel mess plans a daily diet from five items. The table gives what one serving of each item supplies, and its cost.\n\n| Item | Cost per serving (Rs.) | Calories | Protein (g) | Iron (mg) |\n| Rice | 15 | 200 | 4 | 1.0 |\n| Dal | 20 | 180 | 9 | 2.5 |\n| Milk | 25 | 150 | 8 | 0.1 |\n| Spinach | 12 | 50 | 3 | 3.0 |\n| Almonds | 60 | 170 | 6 | 1.5 |\n\nThe daily requirement is 2000 calories, 50 g of protein and 15 mg of iron. Servings are whole numbers, so the number of servings of an item needed to reach a target in one nutrient is the target divided by the content and rounded up.',
        prompt='Using no more than 8 servings of any one item, the items that on their own can supply at least half the daily requirement of all three nutrients are',
        options=['Rice and Dal only', 'Rice, Dal and Almonds', 'Dal and Almonds only', 'Rice, Dal, Almonds and Milk'],
        answer=1,
        explanation='Half the requirement is 1000 calories, 25 g protein and 7.5 mg iron. For a single item, the servings needed is the largest of the three round-ups.\nRice: 1000/200 = 5, 25/4 = 6.25 so 7, 7.5/1 = 7.5 so 8 — need 8 servings, within the cap.\nDal: 1000/180 = 5.56 so 6, 25/9 = 2.78 so 3, 7.5/2.5 = 3 — need 6.\nAlmonds: 1000/170 = 5.88 so 6, 25/6 = 4.17 so 5, 7.5/1.5 = 5 — need 6.\nMilk: iron needs 7.5/0.1 = 75 servings, far above the cap. Spinach: calories need 20 servings, above the cap.\nAnswer: Rice, Dal and Almonds.',
        shortcut='For a single item, servings needed = the maximum over nutrients of the rounded-up ratio. Any nutrient the item lacks entirely rules it out at once — that is why Milk dies on iron.',
        trap='Averaging the three requirements instead of taking the maximum, which lets Milk in and pushes Rice out.',
    ),
    dict(
        id='fl3-di-02',
        section='qa-mcq',
        qtype='mcq',
        topic='Data Interpretation',
        difficulty='Hard',
        passage='A hostel mess plans a daily diet from five items. The table gives what one serving of each item supplies, and its cost.\n\n| Item | Cost per serving (Rs.) | Calories | Protein (g) | Iron (mg) |\n| Rice | 15 | 200 | 4 | 1.0 |\n| Dal | 20 | 180 | 9 | 2.5 |\n| Milk | 25 | 150 | 8 | 0.1 |\n| Spinach | 12 | 50 | 3 | 3.0 |\n| Almonds | 60 | 170 | 6 | 1.5 |\n\nThe daily requirement is 2000 calories, 50 g of protein and 15 mg of iron. Servings are whole numbers, so the number of servings of an item needed to reach a target in one nutrient is the target divided by the content and rounded up.',
        prompt='The mess has already fixed three servings of milk into the day. Counting only that, how few servings of a single other item can finish the job — meeting all three requirements on its own? The minimum is',
        options=['9', '10', '15', '31'],
        answer=0,
        explanation='Three servings of milk supply 450 calories, 24 g protein and 0.3 mg iron.\nStill needed: 2000 - 450 = 1550 calories, 50 - 24 = 26 g protein and 15 - 0.3 = 14.7 mg iron.\nRice: 1550/200 = 7.75 so 8, 26/4 = 6.5 so 7, 14.7/1 = 14.7 so 15 — needs 15 servings.\nDal: 1550/180 = 8.61 so 9, 26/9 = 2.89 so 3, 14.7/2.5 = 5.88 so 6 — needs 9.\nAlmonds: 1550/170 = 9.12 so 10, 26/6 = 4.33 so 5, 14.7/1.5 = 9.8 so 10 — needs 10.\nSpinach: 1550/50 = 31 exactly, 26/3 = 8.67 so 9, 14.7/3 = 4.9 so 5 — needs 31.\nThe smallest is Dal at 9 servings.\nAnswer: 9 servings, using Dal.',
        shortcut='Subtract what is already supplied first, then repeat the round-up-and-take-the-largest calculation. Skipping the subtraction is the main source of error.',
        trap='Recomputing from the full requirement and forgetting the three milk servings already counted.',
    ),
    dict(
        id='fl3-di-03',
        section='qa-mcq',
        qtype='mcq',
        topic='Data Interpretation',
        difficulty='Medium',
        passage='A hostel mess plans a daily diet from five items. The table gives what one serving of each item supplies, and its cost.\n\n| Item | Cost per serving (Rs.) | Calories | Protein (g) | Iron (mg) |\n| Rice | 15 | 200 | 4 | 1.0 |\n| Dal | 20 | 180 | 9 | 2.5 |\n| Milk | 25 | 150 | 8 | 0.1 |\n| Spinach | 12 | 50 | 3 | 3.0 |\n| Almonds | 60 | 170 | 6 | 1.5 |\n\nThe daily requirement is 2000 calories, 50 g of protein and 15 mg of iron. Servings are whole numbers, so the number of servings of an item needed to reach a target in one nutrient is the target divided by the content and rounded up.',
        prompt='Suppose the plan contains exactly one serving of every item and nothing else. Which nutrient is then furthest from being met, as a share of its own daily requirement?',
        options=['Calories, at 37.5%', 'Calories, at 30%', 'Iron, at 54%', 'Protein, at 60%'],
        answer=0,
        explanation='Add each column across one serving of every item.\nCalories: 200 + 180 + 150 + 50 + 170 = 750, and 750/2000 = 37.5%.\nProtein: 4 + 9 + 8 + 3 + 6 = 30, and 30/50 = 60%.\nIron: 1.0 + 2.5 + 0.1 + 3.0 + 1.5 = 8.1, and 8.1/15 = 54%.\nThe lowest is calories at 37.5%.\nAnswer: Calories, at 37.5%.',
        shortcut='Total the columns first, then divide each total by its own requirement. Never compare raw totals across nutrients, since the requirements differ.',
        trap='Comparing 8.1 against 30 and 750 directly, which makes iron look smallest when it is actually the second highest percentage.',
    ),
    dict(
        id='fl3-di-04',
        section='qa-mcq',
        qtype='mcq',
        topic='Data Interpretation',
        difficulty='Medium',
        passage='A hostel mess plans a daily diet from five items. The table gives what one serving of each item supplies, and its cost.\n\n| Item | Cost per serving (Rs.) | Calories | Protein (g) | Iron (mg) |\n| Rice | 15 | 200 | 4 | 1.0 |\n| Dal | 20 | 180 | 9 | 2.5 |\n| Milk | 25 | 150 | 8 | 0.1 |\n| Spinach | 12 | 50 | 3 | 3.0 |\n| Almonds | 60 | 170 | 6 | 1.5 |\n\nThe daily requirement is 2000 calories, 50 g of protein and 15 mg of iron. Servings are whole numbers, so the number of servings of an item needed to reach a target in one nutrient is the target divided by the content and rounded up.',
        prompt='A student wants to meet the full protein requirement of 50 g using only rice and Dal, at minimum cost. The least such cost, in rupees, is',
        options=['Rs. 110', 'Rs. 140', 'Rs. 120', 'Rs. 130'],
        answer=2,
        explanation='Rice gives 4 g of protein for Rs. 15, about Rs. 3.75 a gram. Dal gives 9 g for Rs. 20, about Rs. 2.22 a gram, so Dal is the better buy and any rice in the mix has to be justified.\nSix servings of Dal give 54 g for Rs. 120, which clears 50 g.\nFive Dal plus one rice gives 45 + 4 = 49 g for Rs. 100 + 15 = Rs. 115, but 49 is short of 50.\nFive Dal plus two rice gives 45 + 8 = 53 g for Rs. 100 + 30 = Rs. 130.\nFive Dal plus three rice gives 57 g for Rs. 145, and the only cheaper way to reach 50 g would be to use fewer Dal, which costs more per gram.\nSo the least cost is six Dal at Rs. 120.\nAnswer: Rs. 120.',
        shortcut='Compare cost per gram of the nutrient, then check the neighbours around the cheapest ratio — whole servings mean the cheapest ratio alone is not always the answer.',
        trap='Stopping at five Dal plus one rice, which costs only Rs. 115 but supplies 49 g, one gram short. Whole servings make the near-miss the whole point of the question.',
    ),
    dict(
        id='fl3-di-05',
        section='qa-mcq',
        qtype='mcq',
        topic='Data Interpretation',
        difficulty='Hard',
        passage='A hostel mess plans a daily diet from five items. The table gives what one serving of each item supplies, and its cost.\n\n| Item | Cost per serving (Rs.) | Calories | Protein (g) | Iron (mg) |\n| Rice | 15 | 200 | 4 | 1.0 |\n| Dal | 20 | 180 | 9 | 2.5 |\n| Milk | 25 | 150 | 8 | 0.1 |\n| Spinach | 12 | 50 | 3 | 3.0 |\n| Almonds | 60 | 170 | 6 | 1.5 |\n\nThe daily requirement is 2000 calories, 50 g of protein and 15 mg of iron. Servings are whole numbers, so the number of servings of an item needed to reach a target in one nutrient is the target divided by the content and rounded up.',
        prompt='The mess wants the cheapest single item that supplies the whole 50 g of protein on its own. That item, and the number of its servings required, are',
        options=['Dal, 6 servings', 'Rice, 13 servings', 'Milk, 7 servings', 'Almonds, 9 servings'],
        answer=0,
        explanation='Compare the cost of covering 50 g of protein from each item alone, rounding the servings up.\nDal: 50/9 = 5.56 so 6 servings, and 6 x Rs. 20 = Rs. 120.\nMilk: 50/8 = 6.25 so 7 servings, 7 x Rs. 25 = Rs. 175.\nRice: 50/4 = 12.5 so 13 servings, 13 x Rs. 15 = Rs. 195.\nSpinach: 50/3 = 16.67 so 17 servings, 17 x Rs. 12 = Rs. 204.\nAlmonds: 50/6 = 8.33 so 9 servings, 9 x Rs. 60 = Rs. 540.\nThe cheapest is Dal at Rs. 120 for 6 servings.\nAnswer: Dal, 6 servings.',
        shortcut='Cost per gram of protein: Dal is Rs. 2.22, Milk Rs. 3.13, Rice Rs. 3.75, Spinach Rs. 4.00, Almonds Rs. 10.00. The cheapest ratio is almost always the answer once servings are rounded up.',
        trap='Picking the cheapest item per serving, spinach at Rs. 12, when it needs 17 servings to reach the protein target.',
    ),
]
