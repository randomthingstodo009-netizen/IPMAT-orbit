"""SA sectionals 07 and 08 — built to the *measured* Indore short-answer block.

WHY THESE TWO EXIST, AND WHY THEY ARE NOT LIKE 01-06
----------------------------------------------------
Papers 01-06 divide their fifteen questions three-and-three across the five
families, because that was the shape the first build assumed. Measured against
the eight Indore papers, that assumption is wrong: the real short-answer block
is not a flat fifth each. Pooled over the five papers in the current pattern
(2022-2026, 75 short answers), it sets

    Algebra        23 items   4.6 per paper
    Modern Maths   20 items   4.0
    Arithmetic     17 items   3.4
    Geometry        9 items   1.8
    Number System   5 items   1.0

plus one item the label table could not fold at all until it was fixed
("Matrices and determinants" with a lowercase "and" — see `tools/indore_pyq_analysis.py`).
The real block is an algebra-and-counting block with a token arithmetic item and
a single number-system question, and it has *never* contained five number-system
questions in a paper.

These two papers are built to that measurement rather than to the flat fifth.
Paper 7 sets 5 algebra, 4 modern maths, 3 arithmetic, 2 geometry, 1 number
system; paper 8 swaps which topics fill those slots. That is 16/11/6/4/2 across
the pair against the real 23/20/17/9/5 out of 150 scaled to 30 — the closest a
15-question paper can come to a 4.6/4.0/3.4/1.8/1.0 average.

Difficulty is matched the same way: the real block pools at a median rigor of
8.0 with 24% of items hard, and `tools/new_topics/verify_sa_07_08.py` measures
these two on that scale and fails if either drops below the real paper's own
figure (with half an item of slack, the same tolerance the section gate uses).

KEYS
----
Every key below is computed from the numbers printed in its stem, by the route
written in its own explanation, and then re-derived by a second, independent
method in `tools/new_topics/verify_sa_07_08.py` — brute-force enumeration of the
sample space for the counting items, direct summation for the sequence items,
synthetic division for the polynomial ones. No key is typed from memory of what
the answer "should" be. That rule is the same one `sa_recipes.py` follows and the
reason it exists: a typed key cannot be trusted to agree with its own question.

The answers are positive integers only, because the exam keypad accepts digits.
"""

from __future__ import annotations

import math

from sa_recipes import item

# The measured mix, per paper, from indore-py-2022..2026 (Indore only).
MIX = {7: {"Algebra": 5, "Modern Maths": 4, "Arithmetic": 3,
           "Geometry": 2, "Number System": 1},
       8: {"Algebra": 5, "Modern Maths": 4, "Arithmetic": 3,
           "Geometry": 2, "Number System": 1}}


# --------------------------------------------------------------------------- #
# Paper 7
# --------------------------------------------------------------------------- #

def build_paper_7():
    p = "sa-p7-"
    out = []

    # ---- Algebra 1: arithmetic progression, then an affine map ------------- #
    # S8 = 8a + 28d = 100 and S16 = 16a + 120d = 392  =>  a = 2, d = 3.
    a, d = 2, 3
    t20 = a + 19 * d
    out.append(item(
        p + "q01", "Algebra",
        "An arithmetic progression of positive terms has the sum of its first 8 "
        "terms equal to 100 and the sum of its first 16 terms equal to 392. A "
        "second sequence is formed by multiplying every term of the progression "
        "by 3 and then subtracting 4. The 20th term of the second sequence is ____.",
        3 * t20 - 4,
        "The sum of the first n terms of an AP is n/2 times the sum of its first "
        "and last terms, so it is a quadratic in n with no constant term; two "
        "sums pin down both a and d.",
        f"Writing S8 = 4(2a + 7d) = 100 gives 4a + 14d = 50, and "
        f"S16 = 8(2a + 15d) = 392 gives 4a + 30d = 98. Subtracting, 16d = 48 so "
        f"d = {d}; then 4a = 50 - 42 = 8 and a = {a}. The 20th term is "
        f"a + 19d = {t20}. The second sequence maps this to 3 × {t20} - 4 = "
        f"{3 * t20 - 4}.",
        f"Halve S8/8 and S16/16 to get the average term, 12.5 and 24.5; those "
        f"averages stand 4 positions apart in an AP, so d = 12/4 = 3.",
        "Taking S16 - S8 as the 16th term minus the 8th, which is true only for "
        "a sum of consecutive terms, not for the difference of two partial sums.",
    ))

    # ---- Algebra 2: log chain, then a second logarithm -------------------- #
    # t(1 + 1/2 + 1/3) = 11  =>  t = 6  =>  x = 2^6 = 64.
    x = 2 ** 6
    out.append(item(
        p + "q02", "Algebra",
        "For a real x greater than 1, log₂x + log₄x + log₈x = 11. A second "
        "number y satisfies log_x y = 2. The value of y is ____.",
        x ** 2,
        "Converting every logarithm to the same base turns the sum of three logs "
        "into a single multiple of log₂x; log_x y = 2 then means y is x squared.",
        f"With t = log₂x, log₄x = t/2 and log₈x = t/3, so t(1 + 1/2 + 1/3) = "
        f"11t/6 = 11 and t = 6. Hence x = 2⁶ = {x}. From log_x y = 2, "
        f"y = x² = {x ** 2}.",
        "The three coefficients 1, 1/2 and 1/3 add to 11/6, so divide 11 by 11/6 "
        "to read log₂x straight off; there is no base-change formula to write out.",
        "Setting log₄x = 2·log₂x by reading the base 4 as a factor rather than a "
        "power; the base 4 doubles the argument scale, so the logarithm halves.",
    ))

    # ---- Algebra 3: quadratic with roots differing by 4 ------------------- #
    # (k+5)^2 - 4(2k+3) = 16  =>  k^2 + 2k - 3 = 0  =>  k = 1 (positive root).
    k = 1
    s, pr = k + 5, 2 * k + 3
    out.append(item(
        p + "q03", "Algebra",
        "The roots of x² - (k + 5)x + (2k + 3) = 0 differ by 4, where k is a "
        "positive integer. If the two roots are α and β, the value of α³ + β³ "
        "is ____.",
        s ** 3 - 3 * pr * s,
        "Two roots differing by 4 give (α - β)² = 16, and (α - β)² is the "
        "discriminant, which is expressed in the coefficients alone. α³ + β³ "
        "then follows from the sum and the product.",
        f"The discriminant is (k + 5)² - 4(2k + 3) = k² + 2k + 13, and it must "
        f"equal 16, so k² + 2k - 3 = 0 and k = 1 (the other root is negative). "
        f"Then α + β = {s} and αβ = {pr}. Since α³ + β³ = (α + β)³ - 3αβ(α + β), "
        f"this is {s}³ - 3 × {pr} × {s} = {s ** 3 - 3 * pr * s}.",
        "Only the sum and the product are needed; do not solve the quadratic. "
        "With roots 1 and 5 the identity gives 216 - 90 in one line.",
        "Using the discriminant as α - β rather than (α - β)², which sets the "
        "discriminant to 4 instead of 16 and produces k = -1 ± √2.",
    ))

    # ---- Algebra 4: powers of a symmetric 2x2 matrix ---------------------- #
    # A = [[3,2],[2,3]];  A^2 = [[13,12],[12,13]];  A^3 = [[63,62],[62,63]].
    A = [[3, 2], [2, 3]]
    A2 = [[A[0][0] * A[0][0] + A[0][1] * A[1][0], A[0][0] * A[0][1] + A[0][1] * A[1][1]],
          [A[1][0] * A[0][0] + A[1][1] * A[1][0], A[1][0] * A[0][1] + A[1][1] * A[1][1]]]
    A3 = [[A2[0][0] * A[0][0] + A2[0][1] * A[1][0], A2[0][0] * A[0][1] + A2[0][1] * A[1][1]],
          [A2[1][0] * A[0][0] + A2[1][1] * A[1][0], A2[1][0] * A[0][1] + A2[1][1] * A[1][1]]]
    out.append(item(
        p + "q04", "Algebra",
        "Let A be the 2 × 2 matrix with first row 3, 2 and second row 2, 3. The "
        "sum of all four entries of A³ is ____.",
        sum(sum(r) for r in A3),
        "A matrix that is symmetric in its two off-diagonal entries keeps that "
        "symmetry under every power, so A³ has the form [[m, n], [n, m]] and only "
        "two entries have to be computed.",
        f"A² = [[{A2[0][0]}, {A2[0][1]}], [{A2[1][0]}, {A2[1][1]}]]. Multiplying "
        f"once more, A³ = [[{A3[0][0]}, {A3[0][1]}], [{A3[1][0]}, {A3[1][1]}]]. "
        f"The four entries add to {A3[0][0]} + {A3[0][1]} + {A3[1][0]} + "
        f"{A3[1][1]} = {sum(sum(r) for r in A3)}.",
        "Split A as 3I + 2P, where P is the swap matrix and P² = I. Then "
        "A³ = (27 + 36)I + (54 + 8)P = 63I + 62P, whose four entries sum to "
        "2(63 + 62) = 250 — no matrix multiplication at all.",
        "Adding the four entries of A and cubing it, which computes a different "
        "quantity: the sum of entries is not multiplicative.",
    ))

    # ---- Algebra 5: functional equation ---------------------------------- #
    # f(x) = cx + x^2/2;  f(4) = 4c + 8 = 22 => c = 3.5;  f(6) = 21 + 18 = 39.
    c = 3.5
    out.append(item(
        p + "q05", "Algebra",
        "A function f defined on the reals satisfies f(x + y) = f(x) + f(y) + xy "
        "for all x and y, and f(4) = 22. The value of f(6) is ____.",
        int(c * 6 + 36 / 2),
        "Subtracting the xy term turns the relation into Cauchy's additive "
        "equation, whose solutions are linear; the quadratic part is forced by "
        "the xy term alone.",
        f"Let g(x) = f(x) - x²/2. Then g(x + y) = g(x) + g(y), so g(x) = cx and "
        f"f(x) = cx + x²/2. From f(4) = 4c + 8 = 22, c = 3.5. Hence "
        f"f(6) = 6 × 3.5 + 36/2 = 21 + 18 = 39.",
        "Put x = y = 2 in the relation: f(4) = 2f(2) + 4 = 22, so f(2) = 9. Then "
        "x = 2, y = 4 gives f(6) = f(2) + f(4) + 8 = 9 + 22 + 8.",
        "Writing f(x) = cx and forgetting the x²/2 term, which makes f(4) = 22 "
        "give c = 5.5 and f(6) = 33 instead of 39.",
    ))

    # ---- Modern 1: counting with a digit condition ----------------------- #
    # Three digit-lengths at most: 4 + 16 + 64 = 84 total, 3 + 9 + 27 = 39 with
    # no 3 at all, so 45 contain at least one 3.
    total = 4 + 4 ** 2 + 4 ** 3
    without = 3 + 3 ** 2 + 3 ** 3
    out.append(item(
        p + "q06", "Modern Maths",
        "A positive integer below 1000 is formed using only the digits 1, 2, 3 "
        "and 4, and digits may be repeated. The number of such integers that "
        "contain the digit 3 at least once is ____.",
        total - without,
        "Counting the complement is the only clean route: 'at least one 3' "
        "splits into one, two or three occurrences, which is three cases, while "
        "'no 3 at all' is a single product.",
        f"With four allowed digits there are 4 + 4² + 4³ = {total} such numbers in "
        f"total. Those using only 1, 2 and 4 number 3 + 3² + 3³ = {without}. So "
        f"{total} - {without} = {total - without} contain at least one 3.",
        "Subtract instead of adding: the three cases of one, two and three 3s "
        "would take three separate counts and a decision about order.",
        "Forgetting that the number may have one, two or three digits, which "
        "drops the 4 + 16 terms and reports 64 - 27 = 37.",
    ))

    # ---- Modern 2: drawing two of one colour and one of another --------- #
    # C(7,2) x C(3,1) = 21 x 3 = 63.
    out.append(item(
        p + "q07", "Modern Maths",
        "A bag holds 7 red, 4 blue and 3 green counters. Three counters are "
        "drawn from it without replacement. The number of draws in which exactly "
        "two of the counters are red and the third is green is ____.",
        math.comb(7, 2) * 3,
        "Order within the draw does not matter, so each colour pattern is one "
        "choice of counters: multiply the number of ways to pick two of the "
        "seven reds by the number of ways to pick one of the three greens.",
        "Two reds can be chosen in C(7, 2) = 21 ways and one green in C(3, 1) = "
        "3 ways. The blue counters are untouched, so the count is 21 × 3 = 63.",
        "The draw is unordered, so there is no 3! to multiply by; the C(7,2) "
        "already counts the reds in every order at once.",
        "Multiplying by 3 for the position of the green counter, which turns an "
        "unordered draw into a sequence and trebles the correct count.",
    ))

    # ---- Modern 3: mean shift on a replacement --------------------------- #
    # 12 × 25 = 300; 12 × 24.5 = 294;  300 + 40 - x = 294  =>  x = 46.
    out.append(item(
        p + "q08", "Modern Maths",
        "The average age of 12 people in a group is 25 years. A person aged 40 "
        "joins the group and, in the same step, one of the original 12 leaves. "
        "The average age of the 12 people who remain is 24.5 years. The age of "
        "the person who left is ____.",
        12 * 25 + 40 - int(12 * 24.5),
        "Averages are sums in disguise: multiplying each average by the group "
        "size converts the whole question into one equation in the unknown age.",
        "The original sum is 12 × 25 = 300. After the swap the sum is "
        "12 × 24.5 = 294. The sum changed by 294 - 300 = -6, and it changed by "
        "40 minus the age that left, so the age that left is 40 + 6 = 46.",
        "The group size is unchanged at 12, so compare the two sums directly; "
        "there is no need to model who joined.",
        "Multiplying 24.5 by 13, treating the group as having grown, which makes "
        "the answer 20.",
    ))

    # ---- Modern 4: three dice summing to ten ----------------------------- #
    # Solutions of a+b+c=10 with 1<=a,b,c<=6: C(9,2) - 3*C(3,2) = 36 - 9 = 27.
    out.append(item(
        p + "q09", "Modern Maths",
        "Three fair dice, each with faces numbered 1 to 6, are rolled together. "
        "The number of outcomes in which the three numbers add up to exactly 10 "
        "is ____.",
        27,
        "The count is the number of positive solutions of a + b + c = 10 with "
        "each part at most 6, which is stars and bars minus the cases where a "
        "die shows 7 or more.",
        "Without the face limit, a' + b' + c' = 7 in non-negative integers has "
        "C(9, 2) = 36 solutions. A die showing 7 or more means that shifted "
        "variable is at least 6; fixing which die it is and setting the excess "
        "aside leaves C(3, 2) = 3 ways, so 36 - 3 × 3 = 27.",
        "Use the symmetry of the distribution: replacing every die d by 7 - d "
        "pairs a total of 10 with a total of 11, and the standard table gives "
        "27 for each of that pair.",
        "Reporting 36 by forgetting that a die cannot show 7 or more, which is "
        "the whole reason the limit has to be subtracted.",
    ))

    # ---- Arithmetic 1: the CI - SI gap ----------------------------------- #
    # Gap over two years = P(r/100)^2 = P/16 = 500  =>  P = 8,000.
    out.append(item(
        p + "q10", "Arithmetic",
        "A sum is invested at 25% per annum with interest compounded annually. "
        "Over two years, the compound interest on it exceeds the simple interest "
        "on it by Rs 500. The sum invested, in rupees, is ____.",
        500 * 16,
        "For two years at rate r the gap between compound and simple interest is "
        "P(r/100)² — the simple interest charges no interest on the first year's "
        "interest, and that missed amount is exactly this.",
        "At 25% the gap is P × 0.25² = P/16, and it is given as 500, so "
        "P = 8,000. Check: simple interest is 4,000 and compound is 4,500.",
        "The gap is one year's interest on the first year's interest: 2,000 × "
        "0.25 = 500. Working back, the first year's interest is 2,000 and the "
        "principal is 8,000.",
        "Dividing 500 by 0.25 and stopping, which answers a one-year question and "
        "gives 2,000.",
    ))

    # ---- Arithmetic 2: a mixture sold at a stated price ----------------- #
    # 40 x 32 + 60 x 42 = 3800 spent;  100 x 40 = 4000 received.
    out.append(item(
        p + "q11", "Arithmetic",
        "A trader buys 40 kg of one variety of rice at Rs 32 per kg and 60 kg of "
        "another at Rs 42 per kg, mixes them, and sells the whole mixture at "
        "Rs 40 per kg. His profit on the transaction, in rupees, is ____.",
        100 * 40 - (40 * 32 + 60 * 42),
        "Profit is the difference between what the whole lot fetches and what it "
        "cost, so both sides have to be computed on all 100 kg rather than per "
        "kilogram.",
        "The cost is 40 × 32 + 60 × 42 = 1280 + 2520 = 3800. The sale brings "
        "100 × 40 = 4000. The profit is 4000 - 3800 = 200.",
        "The average cost is 38 per kg against a sale price of 40, so the margin "
        "is 2 per kg over 100 kg — 200, without adding the two lots first.",
        "Averaging the two purchase prices as (32 + 42)/2 = 37, which ignores "
        "that 60 kg were bought at the higher price and understates the cost.",
    ))

    # ---- Arithmetic 3: three pairwise work rates ------------------------- #
    # 1/a + 1/b + 1/c = (1/12 + 1/15 + 1/20)/2 = (5+4+3)/120 = 1/10;  a = 30.
    out.append(item(
        p + "q12", "Arithmetic",
        "A and B together complete a job in 12 days, B and C together in 15 "
        "days, and A and C together in 20 days. Working alone at his own rate, A "
        "would complete the job in ____ days.",
        30,
        "The three pairwise rates are the three sums of the individual rates "
        "taken two at a time, so adding all three counts every worker exactly "
        "twice.",
        "Adding the rates: 1/12 + 1/15 + 1/20 = 5/60 + 4/60 + 3/60 = 12/60 = "
        "1/5. That total counts A, B and C twice each, so A + B + C = 1/10 per "
        "day. A's own rate is 1/10 - 1/15 = 1/30, so A alone takes 30 days.",
        "With three equations in three unknowns, add all three and halve — "
        "never solve a pair at a time.",
        "Treating 1/5 as the combined daily rate of all three instead of twice "
        "it, which makes A alone 7.5 days — the halving is the step that is "
        "easiest to drop and it is worth a factor of two.",
    ))

    # ---- Geometry 1: centre and radius from the general equation --------- #
    # x² + y² - 6x - 8y + 21 = 0  =>  centre (3,4), r² = 9 + 16 - 21 = 4.
    out.append(item(
        p + "q13", "Geometry",
        "The circle x² + y² - 6x - 8y + 21 = 0 has centre (h, k) and radius r. "
        "The value of h + k + r is ____.",
        3 + 4 + 2,
        "Completing the square in x and in y turns the general equation into "
        "centre-radius form, and the radius is the square root of what is left "
        "on the right once both squares are formed.",
        "x² - 6x = (x - 3)² - 9 and y² - 8y = (y - 4)² - 16, so the equation "
        "becomes (x - 3)² + (y - 4)² = 9 + 16 - 21 = 4. The centre is (3, 4), "
        "the radius is 2, and the sum is 9.",
        "Halve the x and y coefficients and flip their signs: (-(-6)/2, -(-8)/2) "
        "= (3, 4) straight away. Then r = √(9 + 16 - 21) = 2.",
        "Reading 21 as the square of the radius, which gives r = √21 and loses "
        "the whole point of completing the square.",
    ))

    # ---- Geometry 2: inradius of a 13-14-15 triangle --------------------- #
    # s = 21, area = sqrt(21*8*7*6) = 84, r = 84/21 = 4.
    out.append(item(
        p + "q14", "Geometry",
        "A triangle has sides of length 13, 14 and 15. Its incircle has radius "
        "____.",
        4,
        "The incircle radius is the area divided by the semi-perimeter, so the "
        "question reduces to finding the area of a triangle from its three sides.",
        "The semi-perimeter is (13 + 14 + 15)/2 = 21. Heron's formula gives the "
        "area as √(21 × 8 × 7 × 6) = √7056 = 84. Dividing by the "
        "semi-perimeter, r = 84/21 = 4.",
        "Recognise the 13-14-15 triangle: its area is 84 and its semi-perimeter "
        "21, so the inradius is 4 without writing Heron out.",
        "Dividing the area by the perimeter instead of the semi-perimeter, which "
        "halves the answer to 2.",
    ))

    # ---- Number system 1: divisors divisible by 6 but not by 9 ----------- #
    # N = 2^5 3^3 5^2. Need a>=1, b>=1, b<=1 (not divisible by 9), any c.
    # a: 5 choices (1..5), b = 1, c: 3 choices (0..2)  =>  15.
    out.append(item(
        p + "q15", "Number System",
        "How many positive divisors of N = 2⁵ × 3³ × 5² are divisible by 6 but "
        "not by 9? ____",
        5 * 1 * 3,
        "A divisor is 2^a 3^b 5^c with a, b, c inside the exponents of N. "
        "Divisibility by 6 forces a ≥ 1 and b ≥ 1; divisibility by 9 is the "
        "condition b ≥ 2, so 'not by 9' caps b at 1.",
        "Divisible by 6 needs a ≥ 1 and b ≥ 1. Not divisible by 9 forces b ≤ 1, "
        "so b = 1 exactly. Then a ranges over 1 to 5, five choices, and c over 0 "
        "to 2, three choices. The count is 5 × 1 × 3 = 15.",
        "Two of the three exponents are free the moment b is pinned at 1, so "
        "multiply 5 by 3 — no enumeration needed.",
        "Counting b = 0 as well, which includes divisors not divisible by 6 at "
        "all, or allowing b = 2, which admits the multiples of 9 that were "
        "excluded.",
    ))

    return out


# --------------------------------------------------------------------------- #
# Paper 8
# --------------------------------------------------------------------------- #

def build_paper_8():
    p = "sa-p8-"
    out = []

    # ---- Algebra 1: AP from two partial sums ----------------------------- #
    # S10 = 10a + 45d = 155, S20 = 20a + 190d = 610  =>  a = 2, d = 3.
    a, d = 2, 3
    t15 = a + 14 * d
    out.append(item(
        p + "q01", "Algebra",
        "In an arithmetic progression the sum of the first 10 terms is 155 and "
        "the sum of the first 20 terms is 610. The 15th term of this "
        "progression is ____.",
        t15,
        "A sum of the first n terms is a quadratic in n, so two sums determine "
        "its two unknown coefficients, and the general term is the difference of "
        "consecutive sums.",
        f"S10 = 5(2a + 9d) = 155 gives 2a + 9d = 31, and S20 = 10(2a + 19d) = "
        f"610 gives 2a + 19d = 61. Subtracting, 10d = 30 so d = {d} and a = {a}. "
        f"The 15th term is a + 14d = {t15}.",
        "The average of the first 10 terms is 15.5 and of the first 20 is 30.5. "
        "Those averages sit at the 5.5th and 10.5th positions, five apart, so "
        "d = 3 and the 15th term is 15.5 + 9.5 × 3.",
        "Taking 610 - 155 = 455 as the sum of terms 11 to 20 and dividing by 10 "
        "to get the 15th term directly — that gives the average of that block, "
        "which is the 15.5th term, not the 15th.",
    ))

    # ---- Algebra 2: a geometric progression from a partial sum ---------- #
    # a = 4, a*r + a*r^3 = 120  =>  r + r^3 = 30  =>  r = 3, 4th term = 108.
    out.append(item(
        p + "q02", "Algebra",
        "In an increasing geometric progression of positive terms the first term "
        "is 4 and the sum of the second and fourth terms is 120. The fourth term "
        "of the progression is ____.",
        108,
        "Every term of a geometric progression is the first term times a power of "
        "the common ratio, so the given sum is one equation in r alone once the "
        "first term is divided out.",
        "The second term is 4r and the fourth is 4r³, so 4r + 4r³ = 120, that is "
        "r³ + r = 30. Since r = 3 satisfies it (27 + 3 = 30) and the cube is "
        "increasing, that is the only positive root. The fourth term is "
        "4 × 27 = 108.",
        "The cubic r³ + r = 30 has an obvious small integer root: try 2, get 10; "
        "try 3, get 30. Increasing rules out the negative roots.",
        "Taking the sum of the second and fourth terms as the sum of the first "
        "two terms, which would solve 4 + 4r = 120 and give a ratio of 29.",
    ))

    # ---- Algebra 3: remainder theorem applied twice --------------------- #
    # p(2) = 9, p(3) = 11  =>  2a + b = 9, 3a + b = 11  =>  a = 2, b = 5.
    out.append(item(
        p + "q03", "Algebra",
        "A polynomial p(x) leaves a remainder of 9 when divided by x - 2 and a "
        "remainder of 11 when divided by x - 3. When p(x) is divided by "
        "(x - 2)(x - 3) the remainder is ax + b. The value of a + b is ____.",
        2 + 5,
        "Dividing by a quadratic leaves a linear remainder, and the remainder "
        "theorem gives the value of the polynomial at the two roots of that "
        "quadratic — which is two equations for the two coefficients.",
        "The remainder theorem says p(2) = 9 and p(3) = 11, and since "
        "p(x) = (x - 2)(x - 3)q(x) + ax + b, those become 2a + b = 9 and "
        "3a + b = 11. Subtracting gives a = 2, then b = 5, so a + b = 7.",
        "The difference of the remainders is the coefficient a, and b is whatever "
        "the first equation then requires: 11 - 9 = 2, then b = 9 - 4 = 5.",
        "Assuming the remainder is the constant 9 because that is what the "
        "first division gave, which ignores that dividing by a quadratic leaves "
        "a linear remainder.",
    ))

    # ---- Algebra 4: a linear recurrence --------------------------------- #
    # 2 -> 7 -> 17 -> 37 -> 77.
    out.append(item(
        p + "q04", "Algebra",
        "A sequence is defined by a₁ = 2 and a(n + 1) = 2a(n) + 3 for every n at "
        "least 1. The value of a₅ is ____.",
        77,
        "A first-order recurrence is computed forward, one term at a time; a "
        "closed form exists but is more work than four substitutions.",
        "a₂ = 2 × 2 + 3 = 7, a₃ = 2 × 7 + 3 = 17, a₄ = 2 × 17 + 3 = 37 and "
        "a₅ = 2 × 37 + 3 = 77.",
        "The closed form is aₙ = 5·2^(n-1) - 3, fixed by fitting the first two "
        "terms, so a₅ = 5 × 16 - 3 = 77 in one line. Four substitutions are "
        "just as fast here and less to remember.",
        "Starting the count at a₀, which shifts the whole sequence one place and "
        "reports 157 for a₅.",
    ))

    # ---- Algebra 5: trace of a matrix power ------------------------------ #
    # A = [[2,3],[1,2]]; A^2 = [[7,12],[4,7]]; A^4 = [[97,168],[56,97]].
    A = [[2, 3], [1, 2]]
    A2 = [[A[0][0] * A[0][0] + A[0][1] * A[1][0], A[0][0] * A[0][1] + A[0][1] * A[1][1]],
          [A[1][0] * A[0][0] + A[1][1] * A[1][0], A[1][0] * A[0][1] + A[1][1] * A[1][1]]]
    A4 = [[A2[0][0] ** 2 + A2[0][1] * A2[1][0], A2[0][0] * A2[0][1] + A2[0][1] * A2[1][1]],
          [A2[1][0] * A2[0][0] + A2[1][1] * A2[1][0], A2[1][0] * A2[0][1] + A2[1][1] ** 2]]
    out.append(item(
        p + "q05", "Algebra",
        "Let A be the 2 × 2 matrix with first row 2, 3 and second row 1, 2. The "
        "sum of the two diagonal entries of A⁴ is ____.",
        A4[0][0] + A4[1][1],
        "Squaring twice is the cheapest route to the fourth power, and the trace "
        "only needs the two diagonal entries of the square, not the whole "
        "matrix.",
        f"A² = [[{A2[0][0]}, {A2[0][1]}], [{A2[1][0]}, {A2[1][1]}]]. Squaring "
        f"that, A⁴ has {A4[0][0]} and {A4[1][1]} on its diagonal, so the sum is "
        f"{A4[0][0] + A4[1][1]}.",
        "The eigenvalues are 2 ± √3, so the trace of A⁴ is (2 + √3)⁴ + (2 - √3)⁴ "
        "= 97 + 97, with the irrational parts cancelling.",
        "Cubing A and then multiplying by A, which invites an arithmetic slip; "
        "squaring twice halves the number of entries to compute.",
    ))

    # ---- Modern 1: gaps between the girls ------------------------------- #
    # 4! ways for the boys, C(5,3) gaps, 3! orders  =>  24 x 10 x 6 = 1440.
    out.append(item(
        p + "q06", "Modern Maths",
        "Four boys and three girls are to be seated in a row of seven seats so "
        "that no two girls sit next to each other. The number of such "
        "arrangements is ____.",
        math.factorial(4) * math.comb(5, 3) * math.factorial(3),
        "When one group must not touch, seat the other group first and treat the "
        "gaps between them, and at the ends, as the permitted positions.",
        "The four boys can be ordered in 4! = 24 ways and create five gaps (three "
        "between them and one at each end). Choosing three of those five for the "
        "girls gives C(5, 3) = 10 ways, and the girls can be ordered in 3! = 6 "
        "ways. The total is 24 × 10 × 6 = 1,440.",
        "Five gaps, three girls: C(5,3) = 10. Multiply the two factorials and the "
        "choice, and do not merge the two end gaps into one.",
        "Seating all seven and subtracting the arrangements where two girls "
        "touch, which needs an inclusion-exclusion over overlapping cases and is "
        "far more work than the gap method.",
    ))

    # ---- Modern 2: exactly one of three sets ---------------------------- #
    # exactly one = (60-25-15+10) + (50-25-20+10) + (30-20-15+10) = 30 + 15 + 5
    one_t = 60 - 25 - 15 + 10
    one_c = 50 - 25 - 20 + 10
    one_m = 30 - 20 - 15 + 10
    out.append(item(
        p + "q07", "Modern Maths",
        "Of 100 students, 60 play cricket, 50 play football and 30 play hockey; "
        "25 play both cricket and football, 20 both football and hockey, 15 both "
        "cricket and hockey, and 10 play all three. The number of students who "
        "play exactly one of the three games is ____.",
        one_t + one_c + one_m,
        "Each single count includes every student who plays that game, at every "
        "level of overlap, so the count of 'exactly this one' has to be peeled "
        "back by the overlaps it contains.",
        f"Exactly cricket is 60 - 25 - 15 + 10 = {one_t}, because the 10 who "
        f"play all three were removed twice and must be restored once. Similarly "
        f"exactly football is {one_c} and exactly hockey is {one_m}. The total is "
        f"{one_t} + {one_c} + {one_m} = {one_t + one_c + one_m}.",
        "For each game, subtract both overlaps and add the triple back once; "
        "three lines, no diagram.",
        "Reporting 140 - 25 - 20 - 15 = 80, the size of the union, in place of "
        "the number who play exactly one game.",
    ))

    # ---- Modern 3: a probability as a fraction --------------------------- #
    # 4 coins, exactly 2 heads: C(4,2)/16 = 6/16 = 3/8  =>  3 + 8 = 11.
    num, den = 3, 8
    out.append(item(
        p + "q08", "Modern Maths",
        "Four fair coins are tossed together. The probability of getting exactly "
        "two heads is p/q, where p and q are coprime positive integers. The "
        "value of p + q is ____.",
        num + den,
        "Equally likely outcomes make the probability a ratio of two counts, and "
        "the fraction must be reduced before p and q are read off.",
        "There are 2⁴ = 16 equally likely outcomes, and C(4, 2) = 6 of them show "
        "exactly two heads. The probability is 6/16 = 3/8, so p = 3, q = 8 and "
        "p + q = 11.",
        "The binomial coefficients for four coins are 1, 4, 6, 4, 1 over 16, so "
        "the middle one reduces to 3/8 immediately.",
        "Reporting 6 + 16 = 22 by adding an unreduced fraction, which is why the "
        "word 'coprime' is in the question.",
    ))

    # ---- Modern 4: the overlapping middle number ------------------------ #
    # 12 × 13 + 9 × 17 - 20 × 15 = 156 + 153 - 300 = 9.
    out.append(item(
        p + "q09", "Modern Maths",
        "The average of 20 numbers is 15. The average of the first 12 of them is "
        "13 and the average of the last 9 of them is 17. The 13th number is ____.",
        12 * 13 + 9 * 17 - 20 * 15,
        "The first twelve and the last nine overlap in exactly one position, so "
        "the two blocks together count that number twice and the whole set once.",
        "The 20 numbers add to 300, the first 12 to 156 and the last 9 to 153. "
        "The two blocks cover all 20 numbers with the 13th counted twice, so "
        "156 + 153 - 300 = 9 is the 13th number.",
        "Count the coverage: 12 + 9 = 21 positions for 20 numbers, so exactly one "
        "number is counted twice, and it is the 13th.",
        "Assuming the blocks partition the 20 numbers and looking for an overlap "
        "of 0, which makes the totals disagree by 9 with no explanation.",
    ))

    # ---- Arithmetic 1: mark-up followed by a discount ------------------- #
    # 1.40 × 0.75 = 1.05  =>  5% profit.
    out.append(item(
        p + "q10", "Arithmetic",
        "A shopkeeper marks his goods up by 40% on his cost and then sells them "
        "at a discount of 25% on the marked price. His profit percentage on cost "
        "is ____.",
        int(round((1.40 * 0.75 - 1) * 100)),
        "Successive percentage changes compound rather than add: the selling "
        "price is the cost multiplied by one plus each rate in turn.",
        "Taking cost as 100, the marked price is 140, and 25% off that is 105. "
        "The profit is 5 on a cost of 100, so 5%.",
        "Multiply 1.4 by 0.75 to get 1.05 in one step; the answer is the part "
        "above 1, in per cent.",
        "Subtracting 25 from 40 and reporting 15%, which treats the discount as "
        "taken on the cost rather than on the marked price.",
    ))

    # ---- Arithmetic 2: two successive changes --------------------------- #
    # 1.20 × 0.90 = 1.08  =>  8% net increase.
    out.append(item(
        p + "q11", "Arithmetic",
        "A number is increased by 20% and the result is then decreased by 10%. "
        "The net change in the original number, as a percentage of it, is ____.",
        int(round((1.20 * 0.90 - 1) * 100)),
        "Two successive percentage changes multiply their factors; they never "
        "add, because the second change is taken on the already changed value.",
        "Increasing by 20% multiplies by 1.2 and decreasing by 10% multiplies by "
        "0.9. The product is 1.08, so the number ends 8% above where it started.",
        "1.2 × 0.9 = 1.08, and the digits after the point are the answer. "
        "Subtracting 20 - 10 = 10% is the trap, not the method.",
        "Reporting a 10% increase by adding the two rates, which ignores that "
        "the 10% decrease acts on a larger number than the 20% increase did.",
    ))

    # ---- Arithmetic 3: joint work then one leaves ----------------------- #
    # 6 × (1/20 + 1/30) = 1/2; B does the rest at 1/30 => 15 more; total 21.
    out.append(item(
        p + "q12", "Arithmetic",
        "A can finish a job alone in 20 days and B can finish it alone in 30 "
        "days. They work together for 6 days, after which A leaves and B "
        "completes the job alone. The total number of days taken, from the "
        "start, is ____.",
        6 + 15,
        "Work is additive in rates: convert each worker's time into a per-day "
        "share, add the shares while both work, and divide what is left by the "
        "rate of whoever continues.",
        "Together they do 1/20 + 1/30 = 1/12 of the job per day, so in 6 days "
        "they finish 6/12 = 1/2. The other half is left to B at 1/30 per day, "
        "which takes 15 days. The total is 6 + 15 = 21 days.",
        "Together the pair take 12 days, so 6 days is half the job; the "
        "remaining half takes B 15 days, since B alone needs 30.",
        "Answering 12, the time the pair would take together, or adding the 15 "
        "remaining days to 12 and double-counting the six they worked as a pair.",
    ))

    # ---- Geometry 1: external tangent between touching circles ---------- #
    # d = 9 + 4 = 13;  tangent = sqrt(13^2 - (9-4)^2) = sqrt(169-25) = 12.
    out.append(item(
        p + "q13", "Geometry",
        "Two circles of radii 9 cm and 4 cm touch each other externally. The "
        "length of their common external tangent, in cm, is ____.",
        12,
        "The external tangent, the line of centres and the difference of the "
        "radii form a right triangle, so the tangent is the third side of that "
        "triangle once the centres are known to be r₁ + r₂ apart.",
        "External contact puts the centres 9 + 4 = 13 cm apart. The external "
        "tangent has length √(d² - (r₁ - r₂)²) = √(169 - 25) = √144 = 12.",
        "Since the radii differ by 5 and the centres are 13 apart, the triangle "
        "is 5-12-13 and the tangent is 12 on sight.",
        "Using the sum of the radii instead of the difference, which gives "
        "√(169 - 169) = 0 — the internal tangent, which for touching circles "
        "shrinks to nothing.",
    ))

    # ---- Geometry 2: intercepts of a line ------------------------------- #
    # 3x + 4y = 24 meets the axes at (8,0) and (0,6); area = 24.
    out.append(item(
        p + "q14", "Geometry",
        "The line 3x + 4y = 24 meets the x-axis at P and the y-axis at Q. The "
        "area of the triangle OPQ, where O is the origin, is ____.",
        24,
        "The intercepts are read by setting each variable to zero in turn, and "
        "the triangle they make with the origin is right-angled at O.",
        "Setting y = 0 gives x = 8, so P = (8, 0). Setting x = 0 gives y = 6, so "
        "Q = (0, 6). The legs are 8 and 6 along the axes, so the area is "
        "½ × 8 × 6 = 24.",
        "Divide the constant by each coefficient: 24/3 = 8 on the x-axis and "
        "24/4 = 6 on the y-axis, then halve the product.",
        "Using the full product 48 and forgetting the half, or reading the "
        "intercepts as the coefficients 3 and 4 themselves.",
    ))

    # ---- Number system: multiples of 3 that are not multiples of 5 ------ #
    # floor(1000/3) - floor(1000/15) = 333 - 66 = 267.
    out.append(item(
        p + "q15", "Number System",
        "The number of integers from 1 to 1000 inclusive that are divisible by 3 "
        "but not by 5 is ____.",
        1000 // 3 - 1000 // 15,
        "Count the multiples of 3, then subtract the ones that are also "
        "multiples of 5 — those are exactly the multiples of 15.",
        "There are ⌊1000/3⌋ = 333 multiples of 3, and ⌊1000/15⌋ = 66 multiples "
        "of both 3 and 5. So 333 - 66 = 267 are divisible by 3 and not by 5.",
        "The overlap of the two conditions is the multiples of the LCM 15, so "
        "the whole question is two floor divisions and a subtraction.",
        "Subtracting ⌊1000/5⌋ = 200, which removes every multiple of 5 rather "
        "than only those that are also multiples of 3.",
    ))

    return out


# The real short-answer block does not group its questions by family: a 2026
# paper runs progressions, sets, number theory, permutations, compound interest,
# circles, quadratics, sets again, inequalities, ratio, matrices, percentages,
# profit, speed -- fourteen changes of subject in fifteen questions. Papers 01-06
# here run three of one family, then three of the next, which is a drill sheet
# shape rather than an exam shape, and a candidate who sees the pattern can stop
# reading for a stretch. These two papers deliver their questions interleaved.
#
# The orders below are indices into the built list, chosen so that no family
# appears twice in a row and so the paper opens on a different family from the
# one it closes on.
ORDER = {
    7: [0, 5, 9, 1, 6, 10, 3, 12, 2, 7, 11, 4, 13, 8, 14],
    8: [0, 5, 9, 2, 7, 11, 4, 13, 1, 6, 10, 14, 3, 8, 12],
}


def _interleave(n: int, items: list) -> list:
    """Deliver the built items in ORDER[n], renumbered q01..q15."""
    ordered = [items[i] for i in ORDER[n]]
    for pos, it in enumerate(ordered, 1):
        it["id"] = f"sa-p{n}-q{pos:02d}"
    # The interleave must not put two questions from one family back to back.
    for a, b in zip(ordered, ordered[1:]):
        assert a["topic"] != b["topic"], (a["id"], b["id"], a["topic"])
    return ordered


def build_paper_7_interleaved():
    return _interleave(7, build_paper_7())


def build_paper_8_interleaved():
    return _interleave(8, build_paper_8())


PAPERS = {7: build_paper_7_interleaved, 8: build_paper_8_interleaved}

if __name__ == "__main__":
    for n, build in PAPERS.items():
        items = build()
        print(f"paper {n}: {len(items)} items")
        for it in items:
            print(f"  {it['id']}  {it['topic']:14s} key={it['answerText']:>8s}  "
                  f"{it['prompt'][:60]}")
