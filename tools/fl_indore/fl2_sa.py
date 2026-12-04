"""Paper 02 — Quantitative Ability, short-answer section.

Every key below was computed by a script before the item was written; the
recomputation harness is /tmp/verify_sa2.py.
"""

ITEMS = [
    dict(
        id="fl2-sa-01", section="qa-sa", qtype="sa", topic="Arithmetic — Profit & Loss",
        difficulty="Medium",
        prompt=(
            "A trader marks his goods 50% above cost and then allows two successive discounts of 20% "
            "and 15%. What is his net profit or loss as a percentage of cost?"
        ),
        answerText="2",
        explanation=(
            "Take cost as 100. The marked price is 150.\n"
            "After a 20% discount: 150 x 0.80 = 120.\n"
            "After a further 15% discount: 120 x 0.85 = 102.\n"
            "Profit = 102 - 100 = 2, which is 2% of cost.\nAnswer: 2."
        ),
        shortcut="Successive discounts multiply: 0.8 x 0.85 = 0.68, and 150 x 0.68 = 102.",
        trap="Adding the two discounts to 35% and subtracting from the markup, which gives 15% instead of 2%.",
    ),
    dict(
        id="fl2-sa-02", section="qa-sa", qtype="sa", topic="Arithmetic — Mixtures",
        difficulty="Hard",
        prompt=(
            "An 84-litre vessel contains milk and water in the ratio 5 : 2. Twenty-one litres of the mixture "
            "are drawn off and replaced by water. How many litres of water are in the vessel now?"
        ),
        answerText="39",
        explanation=(
            "Milk = 84 x 5/7 = 60 litres and water = 84 x 2/7 = 24 litres initially.\n"
            "Drawing 21 litres, a quarter of the vessel, takes out 15 litres of milk and 6 of water.\n"
            "Water left = 24 - 6 = 18, and then 21 litres of water are added: 18 + 21 = 39.\n"
            "Answer: 39."
        ),
        shortcut="Removing a quarter takes a quarter of the water too, so scale 24 by 3/4 and then add the 21 litres.",
        trap="Forgetting that the 21 litres drawn off contained water as well as milk, which understates the final water.",
        
    ),
    dict(
        id="fl2-sa-03", section="qa-sa", qtype="sa", topic="Number System — Divisors",
        difficulty="Easy",
        prompt="How many positive divisors does 2^5 x 3^4 x 5 have?",
        answerText="60",
        explanation=(
            "A divisor picks an exponent for each prime: 0 to 5 for 2, 0 to 4 for 3, and 0 or 1 for 5.\n"
            "So the count is 6 x 5 x 2 = 60.\nAnswer: 60."
        ),
        shortcut="Add one to each exponent in the prime factorisation and multiply.",
        trap="Multiplying the exponents themselves, 5 x 4 x 1 = 20, instead of the incremented ones.",
    ),
    dict(
        id="fl2-sa-04", section="qa-sa", qtype="sa", topic="Number System — Remainders",
        difficulty="Medium",
        prompt="What remainder does 3^50 leave when divided by 7?",
        answerText="2",
        explanation=(
            "Powers of 3 modulo 7 repeat with period 6: 3, 2, 6, 4, 5, 1.\n"
            "50 = 6 x 8 + 2, so 3^50 has the same remainder as 3^2.\n"
            "3^2 = 9 leaves remainder 2.\nAnswer: 2."
        ),
        shortcut="Find the cycle length of the base modulo the divisor, then reduce the exponent modulo that length.",
        trap="Reducing 50 modulo 7 to get 1 and answering 3, which uses the wrong cycle.",
    ),
    dict(
        id="fl2-sa-05", section="qa-sa", qtype="sa", topic="Modern Math — Combinations",
        difficulty="Hard",
        prompt=(
            "A committee of four is to be chosen from six men and five women. In how many ways can it be "
            "formed so that it includes at least two women?"
        ),
        answerText="215",
        explanation=(
            "Count by the number of women: exactly 2 gives C(5,2) x C(6,2) = 10 x 15 = 150.\n"
            "Exactly 3 gives C(5,3) x C(6,1) = 10 x 6 = 60.\n"
            "Exactly 4 gives C(5,4) = 5.\n"
            "Total 150 + 60 + 5 = 215.\nAnswer: 215."
        ),
        shortcut="Subtract from the unrestricted 330 the cases with zero or one woman: 15 + 100 = 115.",
        trap="Counting 'at least two' as exactly two, which gives 150 and ignores the larger committees.",
    ),
    dict(
        id="fl2-sa-06", section="qa-sa", qtype="sa", topic="Modern Math — Probability",
        difficulty="Easy",
        prompt=(
            "Two fair dice are rolled. What is the number of outcomes in which the two numbers shown add up "
            "to exactly 8?"
        ),
        answerText="5",
        explanation=(
            "Favourable ordered pairs: (2,6), (3,5), (4,4), (5,3), (6,2).\n"
            "That is 5 outcomes out of 36.\nAnswer: 5."
        ),
        shortcut="List the smaller die first and count upwards until the pair would exceed the target.",
        trap="Counting (4,4) twice by treating the dice as distinguishable in the wrong way, which gives 6.",
    ),
    dict(
        id="fl2-sa-07", section="qa-sa", qtype="sa", topic="Modern Math — Progressions",
        difficulty="Easy",
        prompt=(
            "An infinite geometric series has first term 4 and common ratio 1/3. What is its sum?"
        ),
        answerText="6",
        explanation=(
            "For a ratio strictly between -1 and 1 the sum is a / (1 - r).\n"
            "Here 4 / (1 - 1/3) = 4 / (2/3) = 6.\nAnswer: 6."
        ),
        shortcut="Divide the first term by the fraction of each term that is not carried forward.",
        trap="Using a / (1 + r) = 3, which is the formula for the wrong sign of the ratio.",
    ),
    dict(
        id="fl2-sa-08", section="qa-sa", qtype="sa", topic="Algebra — Roots",
        difficulty="Hard",
        prompt=(
            "The roots of x^2 + 2x - 15 = 0 are a and b. What is the value of a^2 + b^2?"
        ),
        answerText="34",
        explanation=(
            "The roots are 3 and -5, so a + b = -2 and ab = -15.\n"
            "a^2 + b^2 = (a + b)^2 - 2ab = 4 - 2(-15) = 4 + 30 = 34.\n"
            "Checking directly: 9 + 25 = 34.\nAnswer: 34."
        ),
        shortcut="Square the sum and subtract twice the product; no need to find the roots.",
        trap="Squaring the sum and stopping at 4, which omits the cross term entirely.",
    ),
    dict(
        id="fl2-sa-09", section="qa-sa", qtype="sa", topic="Geometry — Triangles",
        difficulty="Easy",
        prompt="A triangle has base 16 cm and the corresponding height 9 cm. What is its area in square centimetres?",
        answerText="72",
        explanation=(
            "Area = 1/2 x base x height = 1/2 x 16 x 9.\n"
            "That is 8 x 9 = 72 square centimetres.\nAnswer: 72."
        ),
        shortcut="Halve whichever factor is even before multiplying.",
        trap="Forgetting the half and reporting 144.",
    ),
    dict(
        id="fl2-sa-10", section="qa-sa", qtype="sa", topic="Modern Math — Matrices",
        difficulty="Medium",
        prompt=(
            "A is a 2x2 matrix with determinant 6. What is the determinant of the adjoint of A?"
        ),
        answerText="6",
        explanation=(
            "For an n x n matrix, det(adj A) = (det A)^(n-1).\n"
            "With n = 2 that exponent is 1, so det(adj A) = det A = 6.\nAnswer: 6."
        ),
        shortcut="In two dimensions the adjoint carries the same determinant as the matrix itself.",
        trap="Squaring the determinant to 36, which is the rule for n = 3.",
    ),
    dict(
        id="fl2-sa-11", section="qa-sa", qtype="sa", topic="Modern Math — Determinants",
        difficulty="Easy",
        prompt=(
            "What is the determinant of the 3x3 diagonal matrix with diagonal entries 3, 4 and 5?"
        ),
        answerText="60",
        explanation=(
            "A diagonal matrix has a determinant equal to the product of its diagonal entries.\n"
            "3 x 4 x 5 = 60.\nAnswer: 60."
        ),
        shortcut="For triangular and diagonal matrices the determinant is the product down the diagonal.",
        trap="Adding the diagonal entries to 12 instead of multiplying them.",
    ),
    dict(
        id="fl2-sa-12", section="qa-sa", qtype="sa", topic="Arithmetic — Pipes & Cisterns",
        difficulty="Hard",
        prompt=(
            "Pipe A alone fills a tank in 12 hours and pipe B alone in 18 hours. Both are opened together; "
            "after 4 hours pipe A is closed. How many more hours does B take to fill the tank?"
        ),
        answerText="8",
        explanation=(
            "In one hour together they fill 1/12 + 1/18 = 3/36 + 2/36 = 5/36 of the tank.\n"
            "In 4 hours they fill 20/36 = 5/9, leaving 4/9.\n"
            "B fills 1/18 per hour, so it needs (4/9) x 18 = 8 hours.\nAnswer: 8."
        ),
        shortcut="Work in thirty-sixths: five units an hour, twenty used, sixteen left, and B adds two an hour.",
        trap="Applying B's rate to the whole tank instead of the remaining 4/9.",
    ),
    dict(
        id="fl2-sa-13", section="qa-sa", qtype="sa", topic="Modern Math — Set Theory",
        difficulty="Easy",
        prompt=(
            "In a class of 45 students, 28 like tea, 24 like coffee and 10 like both. How many like neither?"
        ),
        answerText="3",
        explanation=(
            "By inclusion-exclusion the number liking at least one is 28 + 24 - 10 = 42.\n"
            "Neither = 45 - 42 = 3.\nAnswer: 3."
        ),
        shortcut="Add the two groups, subtract the overlap once, then subtract from the class size.",
        trap="Forgetting to subtract the overlap, which gives 45 - 52 and a negative count.",
    ),
    dict(
        id="fl2-sa-14", section="qa-sa", qtype="sa", topic="Arithmetic — Averages",
        difficulty="Medium",
        prompt=(
            "A car covers 240 km at 60 km/hr and returns over the same distance at 40 km/hr. What is its "
            "average speed for the whole journey, in km/hr?"
        ),
        answerText="48",
        explanation=(
            "Outward time = 240/60 = 4 hours and return time = 240/40 = 6 hours.\n"
            "Total distance 480 km in 10 hours, so the average is 48 km/hr.\nAnswer: 48."
        ),
        shortcut="For equal distances the average speed is the harmonic mean, 2ab/(a + b).",
        trap="Averaging 60 and 40 to get 50, which ignores that the slower leg takes longer.",
    ),
    dict(
        id="fl2-sa-15", section="qa-sa", qtype="sa", topic="Number System — Powers",
        difficulty="Hard",
        prompt="What are the last two digits of 7^2026?",
        answerText="49",
        explanation=(
            "The last two digits of powers of 7 repeat every 4 steps: 07, 49, 43, 01.\n"
            "2026 = 4 x 506 + 2, so the last two digits are those of 7^2.\n"
            "7^2 = 49.\nAnswer: 49."
        ),
        shortcut="Take the exponent modulo 4 and read the second entry of the cycle.",
        trap="Taking 2026 modulo 2 because the base is odd, which lands on the wrong entry.",
    ),
]
