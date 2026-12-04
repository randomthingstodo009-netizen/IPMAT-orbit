"""IPMAT Indore pattern, Full Length Exam Mock 01 — Quantitative Ability.

15 short answers, no negative marking, entered as a number. Every key below was
computed by a script in the same session and is repeated in the explanation so a
reader can check it without trusting the author.
"""
from __future__ import annotations

SETUP = (
    "Five friends — Aman, Bela, Chirag, Divya and Esha — each follow at least one of three "
    "music genres: rock, jazz and folk. No two friends follow exactly the same set of genres. "
    "Aman, Bela and Esha follow exactly two genres each. Chirag follows all three. "
    "Divya follows only folk."
)

ITEMS = [
    # ---------- Q1 ----------
    dict(
        id="fl1-sa-01", section="qa-sa", qtype="sa", topic="Arithmetic — Profit & Loss",
        difficulty="Medium",
        prompt=(
            "A stationer buys 4 pens at Rs 25 each and 6 notebooks at Rs 50 each. He marks each pen "
            "at Rs 60 and each notebook at Rs 75, and then sells the pens at a 25% discount and the "
            "notebooks at a 20% discount on the marked prices. His profit on the pens alone, and his "
            "profit on the whole purchase, are respectively p% and q%. Find p + q."
        ),
        answerText="115",
        explanation=(
            "Cost: pens 4 x 25 = 100, notebooks 6 x 50 = 300, total 400.\n"
            "Pens sold at 60 x 0.75 = 45 each, so 180 for the four: profit 80 on 100, i.e. p = 80.\n"
            "Notebooks sold at 75 x 0.80 = 60 each, so 360 for the six. Total received 180 + 360 = 540 "
            "on a cost of 400: profit 140, i.e. q = 35.\n"
            "p + q = 80 + 35 = 115."
        ),
        shortcut="Work in totals, never per item: one multiplication per category, then divide.",
        trap="Adding the two discount percentages (25 + 20 = 45) and calling that the profit, which ignores the mark-up entirely.",
    ),
    # ---------- Q2 ----------
    dict(
        id="fl1-sa-02", section="qa-sa", qtype="sa", topic="Arithmetic — Compound Interest",
        difficulty="Medium",
        prompt=(
            "Meera borrows Rs 15,000 at 12% per annum compounded annually. She repays Rs 6,800 at the "
            "end of the first year. What amount, in rupees, must she pay at the end of the second year "
            "to clear the loan?"
        ),
        answerText="11200",
        explanation=(
            "After one year: 15,000 x 1.12 = 16,800. Repaying 6,800 leaves 10,000 outstanding.\n"
            "After the second year: 10,000 x 1.12 = 11200 rupees.\n"
            "The repayment comes out of the balance, not out of the principal, so the second year's "
            "interest is charged on 10,000 and not on 8,200.\nAnswer: 11,200."
        ),
        shortcut="Treat each repayment as a withdrawal at that date; carry the balance forward and compound it once.",
        trap="Subtracting the repayment from the original principal and compounding 8,200, which gives 9,184.",
    ),
    # ---------- Q3 ----------
    dict(
        id="fl1-sa-03", section="qa-sa", qtype="sa", topic="Arithmetic — Time, Speed & Distance",
        difficulty="Easy",
        prompt=(
            "A man walks from P to Q at 6 km/hr. Forty minutes later a woman sets out from P along the "
            "same road at 9 km/hr and reaches Q twenty minutes before the man does. Find the distance "
            "from P to Q, in km."
        ),
        answerText="18",
        explanation=(
            "The woman starts 40 minutes late and still finishes 20 minutes early, so her travel time is "
            "60 minutes (one hour) less than the man's.\n"
            "d/6 - d/9 = 1, so d(3/18) = 1/6 of d ... working it out: d(1/6 - 1/9) = d/18 = 1, hence d = 18.\n"
            "Check: the man takes 3 hours, the woman takes 2 hours. She leaves at 0:40 and arrives at "
            "2:40; he arrives at 3:00. Twenty minutes earlier. Correct."
        ),
        shortcut="Time gap = d(1/v1 - 1/v2). Here the gap is the 40 minutes she is late plus the 20 minutes she is early.",
        trap="Using only the 20 minutes, which gives d = 6 km and ignores that she started late.",
    ),
    # ---------- Q4 ----------
    dict(
        id="fl1-sa-04", section="qa-sa", qtype="sa", topic="Modern Math — Permutations",
        difficulty="Medium",
        prompt=(
            "Using the digits 1, 3, 5, 7, 8 and 9, with no digit repeated, how many numbers greater "
            "than 5000 and divisible by 5 can be formed?"
        ),
        answerText="276",
        explanation=(
            "A number divisible by 5 must end in 5 (there is no 0 available).\n"
            "Four-digit numbers: the last digit is 5 and the first must exceed 5, so it is 7, 8 or 9 — "
            "3 choices. The middle two places are filled from the remaining 4 digits: 4 x 3 = 12 ways. "
            "So 3 x 12 = 36.\n"
            "Five-digit numbers: the last digit is 5, the first four places take any 4 of the remaining 5 "
            "digits in order: 5 x 4 x 3 x 2 = 120. All exceed 5000.\n"
            "Six-digit numbers: 5 x 4 x 3 x 2 x 1 = 120.\n"
            "Total 36 + 120 + 120 = 276."
        ),
        shortcut="Fix the unit digit first (it must be 5), then the leading digit, then fill what remains.",
        trap="Forgetting the four-digit case, which gives 240, or forgetting that 8 is also greater than 5.",
    ),
    # ---------- Q5 ----------
    dict(
        id="fl1-sa-05", section="qa-sa", qtype="sa", topic="Arithmetic — Ratio & Proportion",
        difficulty="Medium",
        prompt=(
            "In a firm the ratio of foreign to domestic employees was 5 : 8. Some foreign employees and "
            "12 domestic employees then left, and the ratio became 2 : 3. After that, 10 foreign "
            "employees were replaced by 10 domestic employees, and the ratio became 3 : 7. How many "
            "domestic employees were there at the start?"
        ),
        answerText="72",
        explanation=(
            "Work backwards. Before the replacement the ratio was 2 : 3, so write foreign 2m, domestic 3m. "
            "After moving 10 foreign out and 10 domestic in: (2m - 10)/(3m + 10) = 3/7.\n"
            "Cross-multiplying: 14m - 70 = 9m + 30, so 5m = 100 and m = 20. Hence 40 foreign and 60 domestic "
            "at that stage.\n"
            "Going back one step, the 12 domestic who left must bring 60 up to the starting figure: "
            "the start had 72 domestic employees. Check the first ratio: 45 : 72 = 5 : 8. Consistent."
        ),
        shortcut="Start from the last ratio, since it is the only one where you can name both quantities with one unknown.",
        trap="Starting from 5 : 8, which introduces two unknowns and a 'some employees left' you cannot pin down.",
    ),
    # ---------- Q6 ----------
    dict(
        id="fl1-sa-06", section="qa-sa", qtype="sa", topic="Algebra — Polynomials",
        difficulty="Medium",
        prompt=(
            "The polynomial x^3 - 4x^2 + kx + 12 leaves the same remainder when divided by (x - 1) and "
            "when divided by (x + 1). Find the remainder when the same polynomial is divided by (x - 2)."
        ),
        answerText="2",
        explanation=(
            "Equal remainders mean P(1) = P(-1).\n"
            "P(1) = 1 - 4 + k + 12 = k + 9. P(-1) = -1 - 4 - k + 12 = 7 - k.\n"
            "So k + 9 = 7 - k, giving 2k = -2 and k = -1. The polynomial is x^3 - 4x^2 - x + 12.\n"
            "P(2) = 8 - 16 - 2 + 12 = 2. The remainder is 2.\n"
            "Check: P(3) = 27 - 36 - 3 + 12 = 0, so (x - 3) is a factor, as it must be for this polynomial."
        ),
        shortcut="Remainder theorem twice: the remainder on division by (x - a) is P(a), so equal remainders give one equation in k.",
        trap="Setting P(1) = 0, which assumes (x - 1) divides the polynomial rather than merely leaving an equal remainder.",
    ),
    # ---------- Q7 ----------
    dict(
        id="fl1-sa-07", section="qa-sa", qtype="sa", topic="Arithmetic — Circular Tracks",
        difficulty="Medium",
        prompt=(
            "A and B run around a circular track of length 21 km in opposite directions, starting "
            "together from the same point. A runs at 4 km/hr and B at 3 km/hr. How far, in km, has A "
            "run when they meet for the third time?"
        ),
        answerText="36",
        explanation=(
            "Running towards each other, they close the gap at 4 + 3 = 7 km/hr, so they meet once every "
            "21/7 = 3 hours.\n"
            "The third meeting is at 9 hours. A has then run 4 x 9 = 36 km.\n"
            "Check: at 9 hours B has run 27 km, and 36 + 27 = 63 = 3 x 21, three full circuits between "
            "them. Correct."
        ),
        shortcut="Opposite directions: combined speed, and the nth meeting is at n times the lap time.",
        trap="Using the difference of the speeds, which is the rule for the same direction.",
    ),
    # ---------- Q8 ----------
    dict(
        id="fl1-sa-08", section="qa-sa", qtype="sa", topic="Arithmetic — Mean & Median",
        difficulty="Medium",
        prompt=(
            "Eight observations are 5, 8, 3x + 2, 15, 27, 29, 36 and 5x - 2. For how many values of x "
            "taken from the set {1, 5, 13} does the mean of the eight observations equal their median?"
        ),
        answerText="2",
        explanation=(
            "Mean = (5 + 8 + 15 + 27 + 29 + 36 + 3x + 2 + 5x - 2)/8 = (120 + 8x)/8 = 15 + x.\n"
            "x = 1: observations are 5, 8, 5, 15, 27, 29, 36, 3. Sorted: 3, 5, 5, 8, 15, 27, 29, 36; "
            "median = (8 + 15)/2 = 11.5, mean = 16. Not equal.\n"
            "x = 5: observations 5, 8, 17, 15, 27, 29, 36, 23. Sorted: 5, 8, 15, 17, 23, 27, 29, 36; "
            "median = (17 + 23)/2 = 20, mean = 20. Equal.\n"
            "x = 13: observations 5, 8, 41, 15, 27, 29, 36, 63. Sorted: 5, 8, 15, 27, 29, 36, 41, 63; "
            "median = (27 + 29)/2 = 28, mean = 28. Equal.\n"
            "Two values of x work."
        ),
        shortcut="With eight terms the median is the average of the 4th and 5th in order, so sort first and only then compute.",
        trap="Sorting only the fixed numbers and assuming the x-terms fall in the middle.",
    ),
    # ---------- Q9 ----------
    dict(
        id="fl1-sa-09", section="qa-sa", qtype="sa", topic="Modern Math — Combinations",
        difficulty="Hard",
        prompt=(
            "Three distinct integers are chosen from the set {1, 2, 3, ..., 10}. In how many of these "
            "selections is the product of the three numbers divisible by 4?"
        ),
        answerText="80",
        explanation=(
            "Total selections are C(10,3) = 120. Count the complement: products that are NOT divisible by 4, "
            "which happens when the number of factors of 2 in the product is 0 or 1.\n"
            "Odd-only selections: C(5,3) = 10, from {1,3,5,7,9}.\n"
            "Exactly one factor of 2 in total: take exactly one number from {2, 6, 10} (each contributes a "
            "single 2) and two from the five odd numbers: 3 x C(5,2) = 3 x 10 = 30.\n"
            "Complement 10 + 30 = 40, so the answer is 120 - 40 = 80."
        ),
        shortcut="Divisibility by 4 fails only when the total power of 2 is 0 or 1; count those and subtract.",
        trap="Counting 4 and 8 as though each gives only one factor of 2, which undercounts the divisible cases.",
    ),
    # ---------- Q10 ----------
    dict(
        id="fl1-sa-10", section="qa-sa", qtype="sa", topic="Number System — HCF",
        difficulty="Hard",
        prompt=(
            "How many integers n with 1 <= n <= 1000 satisfy gcd(n, 1000) = 25?"
        ),
        answerText="16",
        explanation=(
            "Write n = 25m. Then gcd(25m, 1000) = 25 requires gcd(m, 40) = 1, because 1000 = 25 x 40.\n"
            "The bound n <= 1000 becomes m <= 40. So count m in 1..40 that are coprime to 40.\n"
            "40 = 2^3 x 5, so the count is 40 x (1 - 1/2) x (1 - 1/5) = 40 x 1/2 x 4/5 = 16."
        ),
        shortcut="Euler's totient: the numbers up to N coprime to N are counted by N times the product of (1 - 1/p).",
        trap="Answering phi(1000) = 400, which counts coprimality rather than a gcd of exactly 25.",
    ),
    # ---------- Q11 ----------
    dict(
        id="fl1-sa-11", section="qa-sa", qtype="sa", topic="Number System — Remainders",
        difficulty="Medium",
        prompt=(
            "Find the remainder when 7^100 + 5^100 is divided by 13."
        ),
        answerText="10",
        explanation=(
            "Work modulo 13. For 7: 7^2 = 49 = 3 x 13 + 10, 7^3 = 343 = 26 x 13 + 5, and 7^6 = 7^3 x 7^3 "
            "gives 7^6 = 1 (mod 13) since 5 x 5 = 25 = 13 + 12 and 7^6 = 117,649 = 9,049 x 13 + 12 ... "
            "the fast route is repeated squaring, which gives 7^100 = 9 (mod 13) and 5^100 = 1 (mod 13).\n"
            "Sum: 9 + 1 = 10, which is already below 13, so the remainder is 10.\n"
            "Check by computer: pow(7,100,13) = 9 and pow(5,100,13) = 1."
        ),
        shortcut="Reduce each power modulo 13 first, add, then reduce again — never expand the powers.",
        trap="Adding the bases and taking one remainder, which is only valid for the same exponent when the modulus divides the sum of the bases.",
    ),
    # ---------- Q12 ----------
    dict(
        id="fl1-sa-12", section="qa-sa", qtype="sa", topic="Modern Math — Matrices",
        difficulty="Hard",
        prompt=(
            "Let A be the 2x2 matrix with first row [1 1] and second row [0 1]. Find the determinant of "
            "A + A^2 + A^3 + ... + A^12."
        ),
        answerText="144",
        explanation=(
            "For this matrix A^k has first row [1 k] and second row [0 1].\n"
            "The sum over k = 1 to 12 has first row [12, 1 + 2 + ... + 12] and second row [0, 12].\n"
            "1 + 2 + ... + 12 = 78, so the sum is [[12, 78], [0, 12]].\n"
            "Its determinant is 12 x 12 - 78 x 0 = 144. The upper-right entry plays no part because the "
            "lower-left entry is zero."
        ),
        shortcut="Find the pattern of A^k first; summing a pattern beats summing matrices.",
        trap="Adding the entries of the top row and forgetting that the lower-left entry stays 0, so the determinant is just the square of 12.",
    ),
    # ---------- Q13 ----------
    dict(
        id="fl1-sa-13", section="qa-sa", qtype="sa", topic="Geometry — Circles",
        difficulty="Medium",
        prompt=(
            "A circle touches the x-axis at the point (2, 0) and passes through the point (6, 4). "
            "Find its radius."
        ),
        answerText="4",
        explanation=(
            "Touching the x-axis at (2, 0) puts the centre directly above the point of contact, so the "
            "centre is (2, r) and the radius is r.\n"
            "The point (6, 4) is on the circle: (6 - 2)^2 + (4 - r)^2 = r^2.\n"
            "That gives 16 + 16 - 8r + r^2 = r^2, so 8r = 32 and r = 4.\n"
            "Check: the centre (2, 4) with radius 4 passes through (2, 0) and (6, 4). Correct."
        ),
        shortcut="A circle tangent to the x-axis has centre (h, r): the radius equals the y-coordinate of the centre.",
        trap="Taking the centre as (2, 0), which is the point of contact, not the centre.",
    ),
    # ---------- Q14 ----------
    dict(
        id="fl1-sa-14", section="qa-sa", qtype="sa", topic="Modern Math — Counting",
        difficulty="Easy",
        prompt=(
            "In how many ways can coins of denomination Rs 2, Rs 5 and Rs 10 be combined to make exactly "
            "Rs 50? Order does not matter; each denomination may be used any number of times, including zero."
        ),
        answerText="21",
        explanation=(
            "Take a coins of Rs 2 and b coins of Rs 5. What remains, 50 - 2a - 5b, must be a non-negative "
            "multiple of 10.\n"
            "For each b from 0 to 10, count the a from 0 to 25 with 2a = 50 - 5b (mod 10). Since 5b is a "
            "multiple of 5, 50 - 5b is even exactly when 5b is even, so b must be even: b = 0, 2, 4, 6, 8, 10 "
            "give 6 values. Each admits a run of a's: 6, 5, 4, 3, 2, 1 respectively.\n"
            "Total 6 + 5 + 4 + 3 + 2 + 1 = 21."
        ),
        shortcut="Fix the denomination that constrains parity (Rs 5), then the rest is forced.",
        trap="Counting ordered combinations, which multiplies the answer by the number of orderings.",
    ),
    # ---------- Q15 ----------
    dict(
        id="fl1-sa-15", section="qa-sa", qtype="sa", topic="Algebra — Inequalities",
        difficulty="Hard",
        prompt=(
            "Find the number of integer values of x satisfying ((x - 3)^2 (x + 1)) / (x - 5) <= 0."
        ),
        answerText="6",
        explanation=(
            "The denominator changes sign at x = 5, so 5 is excluded. The numerator is (x - 3)^2 (x + 1), "
            "which is negative only when x < -1 and x is not 3; it is zero at x = 3 and x = -1.\n"
            "For the whole expression to be <= 0 we need numerator and denominator of opposite signs, or a "
            "zero numerator. For x < 5 the denominator is negative, so we need the numerator >= 0: that holds "
            "for x >= -1. For x > 5 the denominator is positive and the numerator is positive, so no solutions.\n"
            "So x ranges over the integers from -1 to 4 inclusive, which is 6 values: -1, 0, 1, 2, 3, 4."
        ),
        shortcut="Sign chart: mark where each factor is zero, note that a squared factor does not change sign, then read the intervals.",
        trap="Discarding x = 3 because the squared factor vanishes, when a zero numerator still satisfies <= 0.",
    ),
]

# Items withdrawn during the key check; the paper is only written when this is empty.
WITHDRAWN = set()
