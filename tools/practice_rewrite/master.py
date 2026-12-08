"""Algebra Master Mock 02 - the cumulative revision paper.

This set exists to re-ask the six Algebra pillars after a candidate has worked
through the topic sets, so every question is a *recombination*, not a copy: the
log question is not the one from the log paper, and the quadratic is not the one
from the quadratic paper, but each is the shape that paper established.

What it replaces was worse than a copy. Twenty of its thirty questions were
literally the first three or four items of the six topic sets, pulled by id, so
a candidate who had just finished those sets recognised two thirds of the paper
at sight and could answer from memory without doing any algebra. The remaining
ten were topic-set short answers pulled the same way. It was a revision paper in
name only - there was nothing to revise *with*.

The old paper also had a structural problem the shelf did not show: it borrowed
alg-lin-m1-q26 and alg-lin-m1-q27 from the linear paper, which meant those two
questions counted against the linear paper's equation budget and appeared in
two sets at once. It now owns its questions, under its own prefix.
"""
from __future__ import annotations

from fractions import Fraction

from kit import Builder, pick

# 20 multiple choice, 10 short answer, interleaved so the candidate meets a
# short answer every third question rather than in a block at the end.
EXPECT = (30, 10)
# One paper, not a pair: there is a single master mock on the shelf.
PAPERS = 1


def build():
    b = Builder("alg-mst-m02", "Algebra — Master Mock", seed=6600, sa_style="s")

    # ---- linear systems --------------------------------------------------- #
    # 1
    b.mcq(
        "If 4x + 9y = 62 and 3x + 7y = 48, what is x + y?",
        8,
        pick(8, 2, 6, 14),
        "Solve the pair once, then add the values; the determinant here is 1, so both come out whole.",
        "Elimination gives x = 2 and y = 6, so x + y = 8.",
        "Add the equations first: 7x + 16y = 110 is no help, so a determinant of 1 is the cue to just solve.",
        "Reporting x alone (2) or y alone (6) answers a question that was not asked.",
    )

    # 2
    b.mcq(
        "A stationer sells pens at 15 each and notebooks at 40 each. A customer buys 20 items and pays "
        "550 in all. How many notebooks did the customer buy?",
        10,
        pick(10, 12, 8, 6),
        "Two unknowns and two facts: a count equation and a value equation.",
        "With n notebooks and 20 - n pens, 40n + 15(20 - n) = 550, so 25n = 250 and n = 10.",
        "Check the extremes first: all pens would be 300 and all notebooks 800, so the answer sits between.",
        "Answering the number of pens (10 too) hides the fact that this paper needs the notebooks.",
    )

    # 3
    b.mcq(
        "The numbers x and y satisfy 5x - 2y = 56 and 2x + 5y = 5. What is xy?",
        Fraction(-30),
        pick(Fraction(-30), 30, -3, -20),
        "One determinant of 29 makes the pair awkward, so eliminate rather than guess at whole numbers.",
        "Eliminating gives x = 10 and y = -3, so xy = -30.",
        "Multiply the first by 5 and the second by 2 to kill y: 25x - 10y = 280 and 4x + 10y = 10.",
        "A negative product is easy to lose; check the sign of y before multiplying.",
    )

    # 4 (SA)
    b.sa(
        "Solve for x: 7x - 11 = 3x + 25.",
        "9",
        "Collect the variables on one side and the numbers on the other.",
        "4x = 36, so x = 9.",
        "Subtract the smaller coefficient so the variable stays positive.",
        "Adding 11 to the right instead of subtracting it from 25 gives 36 the wrong way round.",
    )

    # ---- quadratics ------------------------------------------------------- #
    # 5
    # The master asks for (a - b)^2 rather than a^2 + b^2: the same Vieta pair,
    # but the plus-two-ab version is the quadratic paper's opening question.
    b.mcq(
        "If a and b are the roots of x^2 - 11x + 24 = 0, what is (a - b)^2?",
        25,
        pick(25, 121, 96, 73),
        "(a - b)^2 = (a + b)^2 - 4ab, so Vieta's sum and product are enough.",
        "a + b = 11 and ab = 24, so (a - b)^2 = 121 - 96 = 25.",
        "The square of the difference is always the square of the sum less four products.",
        "121 - 48 = 73 subtracts only twice the product, which is the (a - b)^2 written with the "
        "wrong coefficient on ab.",
    )

    # 6
    # Not a^3 + b^3: the quadratic paper opens with that identity. This asks for
    # the reciprocal squares, which needs the sum, the product and one division.
    b.mcq(
        "If a + b = 9 and ab = 20, what is 1/a^2 + 1/b^2?",
        Fraction(41, 400),
        pick(Fraction(41, 400), Fraction(9, 20), Fraction(41, 20), Fraction(81, 400)),
        "1/a^2 + 1/b^2 = (a^2 + b^2)/(ab)^2, so both the squared sum and the square of the product "
        "are needed.",
        "a^2 + b^2 = 81 - 40 = 41 and (ab)^2 = 400, so the sum of reciprocal squares is 41/400.",
        "Build the numerator from the sum and the denominator from the product.",
        "9/20 is 1/a + 1/b, the first power rather than the square.",
    )

    # 7
    # A quadratic reconstructed from a shift of its roots: Vieta in the
    # direction the quadratic paper never runs it, since that paper builds the
    # equation from the roots themselves.
    b.mcq(
        "A quadratic has roots that are each 3 more than the roots of x^2 - 7x + 10 = 0. What is the sum "
        "of the roots of that quadratic?",
        13,
        pick(13, 10, 7, 16),
        "Shifting every root by k shifts the sum by k for each root, so the new sum is the old one plus 2k.",
        "The old roots sum to 7, and both move up by 3, so the new sum is 7 + 6 = 13.",
        "Only the sum matters here, so the individual roots are never needed.",
        "10 is the product of the old roots; 7 is their old sum.",
    )

    # 8 (SA)
    b.sa(
        "Find the discriminant of 3x^2 - 7x + 2 = 0.",
        "25",
        "The discriminant is b^2 - 4ac, taken as a whole with its sign.",
        "(-7)^2 - 4 x 3 x 2 = 49 - 24 = 25.",
        "A positive square discriminant means rational roots, so the factors will be clean.",
        "Forgetting the factor of 4 in front of ac gives 49 - 6 = 43.",
    )

    # 9 (SA)
    b.sa(
        "If a and b are the roots of x^2 - 6x + 4 = 0, find a^2 b + a b^2.",
        "24",
        "Factor out ab: a^2 b + a b^2 = ab(a + b).",
        "ab = 4 and a + b = 6, so the value is 24.",
        "Both required quantities are coefficients, so the roots never need to be found.",
        "Adding ab and a + b instead of multiplying them gives 10.",
    )

    # ---- inequalities ----------------------------------------------------- #
    # 10
    # The algebra master's inequality asks for the *solution set* of a quadratic
    # inequality rather than a count, so it is not the inequalities paper's
    # counting question with new roots.
    b.mcq(
        "The inequality x^2 - 7x + 10 < 0 holds exactly when x is in which interval?",
        "2 < x < 5",
        ["x < 2 or x > 5", "2 <= x <= 5", "x > 5"],
        "A monic quadratic is negative strictly between its two roots.",
        "The roots are 2 and 5, and the parabola opens upward, so it dips below zero between them.",
        "Roots first, then the sign: up-opening means negative in the middle.",
        "The equalities belong only when the inequality is non-strict, so the <= form is wrong.",
    )

    # 11 (SA)
    b.sa(
        "How many non-negative integers satisfy 3x - 5 <= 16?",
        "8",
        "Solve the inequality, then count from zero - non-negative includes zero.",
        "3x <= 21, so x <= 7 and x is 0, 1, ..., 7: eight values.",
        "The count is the largest value plus one when the counting starts at zero.",
        "Starting at 1 gives seven and drops x = 0.",
    )

    # 12
    b.mcq(
        "How many negative integers satisfy x^2 < 40?",
        6,
        pick(6, 7, 5, 12),
        "A square bound gives a symmetric interval, and the question asks for one side of it only.",
        "x^2 < 40 holds for -6 <= x <= 6, so the negative values are -6 to -1: six of them.",
        "Solve the symmetric interval, then keep only the sign that was asked for.",
        "Including zero gives seven, but zero is not negative.",
    )

    # 13
    b.mcq(
        "How many positive integers satisfy 2x + 5 < 21?",
        7,
        pick(7, 8, 10, 6),
        "Strict inequality excludes the boundary value.",
        "2x < 16, so x < 8 and the positive integers are 1 to 7: seven of them.",
        "Solve for the boundary and then drop it because the inequality is strict.",
        "Including x = 8 gives eight, but 21 is not less than 21.",
    )

    # ---- logarithms ------------------------------------------------------- #
    # 14
    b.mcq(
        "What is the value of log_2(64) + log_2(16)?",
        10,
        pick(10, 1024, 8, 6),
        "Same base, so the arguments multiply and the exponents add.",
        "log_2(64) = 6 and log_2(16) = 4, so the sum is 10.",
        "Read each logarithm off as an exponent of two.",
        "1024 is 64 x 16, the value the sum describes rather than the sum itself.",
    )

    # 15
    b.mcq(
        "What is the value of log_3(243) - log_3(9)?",
        3,
        pick(3, 27, 5, 2),
        "Subtracting logarithms of the same base divides the arguments.",
        "log_3(243) = 5 and log_3(9) = 2, so the difference is 3.",
        "The answer is the logarithm of 243/9 = 27 to base 3.",
        "27 is the quotient of the arguments, not its logarithm.",
    )

    # 16 (SA)
    b.sa(
        "If log_5(x) = 3, what is x?",
        "125",
        "A logarithm is an exponent: log base b of x = k means b^k = x.",
        "x = 5^3 = 125.",
        "Rewrite as an exponential before doing anything else.",
        "Multiplying 5 by 3 gives 15, which confuses the exponent with a factor.",
    )

    # 17 (SA)
    b.sa(
        "What is log_6(216)?",
        "3",
        "Ask what power of the base gives the argument.",
        "6^3 = 216, so the logarithm is 3.",
        "Cube the base mentally: 36 x 6 = 216.",
        "Reporting 36 is the square of the base, not the exponent that reaches 216.",
    )

    # 18
    b.mcq(
        "If log_4(y) = 2 and log_4(z) = 3, what is log_4(y z)?",
        5,
        pick(5, 6, 4, 7),
        "A product inside one logarithm is the sum of the logarithms.",
        "2 + 3 = 5, so log_4(y z) = 5.",
        "Add the exponents; the base never enters the calculation.",
        "Multiplying 2 and 3 gives 6, but products of arguments add their logarithms.",
    )

    # ---- sequences -------------------------------------------------------- #
    # 19
    b.mcq(
        "An arithmetic progression has first term 7 and common difference 5. What is its 20th term?",
        102,
        pick(102, 107, 100, 95),
        "The nth term is the first term plus n - 1 steps, not n steps.",
        "7 + 19 x 5 = 7 + 95 = 102.",
        "Nineteen steps separate the first and twentieth terms.",
        "Adding twenty steps gives 107, one term too far.",
    )

    # 20
    b.mcq(
        "What is the sum of the first 15 terms of the arithmetic progression 4, 9, 14, ...?",
        585,
        pick(585, 570, 390, 555),
        "The sum is the count times the average of the first and last terms.",
        "The 15th term is 4 + 14 x 5 = 74, so the sum is 15 x (4 + 74)/2 = 585.",
        "Average the ends, then multiply by how many terms there are.",
        "Using the 15th term as 79 (one step too far) gives 570.",
    )

    # 21 (SA)
    # A sum, not a term: the sequences paper asks for the nth term of a GP, so
    # the master asks for the total of the first few terms instead.
    b.sa(
        "A geometric progression has first term 3 and common ratio 2. What is the sum of its first 5 terms?",
        "93",
        "The sum of the first n terms of a GP is a(r^n - 1)/(r - 1).",
        "3 x (32 - 1)/(2 - 1) = 3 x 31 = 93.",
        "Add the terms when the count is small: 3 + 6 + 12 + 24 + 48.",
        "Using r^n - 1 with n = 5 counts five doublings from the first term rather than four; "
        "the sum is 93, not the 96 of the 6th term.",
    )

    # 22 (SA)
    b.sa(
        "What is the sum to infinity of the geometric series 4 + 2 + 1 + ...?",
        "8",
        "An infinite GP converges when the ratio is between -1 and 1, and sums to a/(1 - r).",
        "a = 4 and r = 1/2, so the sum is 4 / (1/2) = 8.",
        "The sum is twice the first term whenever the ratio is one half.",
        "Adding the infinite series term by term approaches 8 but never passes it.",
    )

    # 23
    b.mcq(
        "The 5th term of an arithmetic progression is 23 and its 8th term is 38. What is its first term?",
        3,
        pick(3, 8, 5, 15),
        "Three steps separate the two given terms, which fixes the common difference.",
        "38 - 23 = 15 over three steps gives d = 5, so the first term is 23 - 4 x 5 = 3.",
        "Divide the difference by the number of gaps, not by the number of terms.",
        "Using four steps gives d = 3.75 and a first term that is not in the options.",
    )

    # 24
    b.mcq(
        "The 4th term of a geometric progression is 24 and its 3rd term is 12. What is its first term?",
        3,
        pick(3, 6, 12, 2),
        "The ratio is the quotient of consecutive terms.",
        "r = 24/12 = 2, so the first term is 12 / 2^2 = 3.",
        "Step back two places from the third term, dividing by the ratio twice.",
        "Dividing by the ratio once gives 6, the second term rather than the first.",
    )

    # ---- functions -------------------------------------------------------- #
    # 25
    b.mcq(
        "If f(x) = 3x - 2 and g(x) = x^2 + 1, what is f(g(2))?",
        13,
        pick(13, 25, 11, 9),
        "Composition works from the inside out: g(2) is the input to f.",
        "g(2) = 5, then f(5) = 13.",
        "Inner function first, always.",
        "25 is g(f(2)), which is the composition in the other order.",
    )

    # 26 (SA)
    # The composite of two different rules, not f(f(1)): the functions paper
    # already owns the iterate, and composing across two rules is the harder idea.
    b.sa(
        "If f(x) = 3x - 1 and g(x) = x^2, what is g(f(2))?",
        "25",
        "Composition runs inside out, so f(2) is the input to g.",
        "f(2) = 5, then g(5) = 25.",
        "Find the inner value first, then apply the outer rule to it.",
        "9 is f(g(2)), the composition in the other order - the classic pair swap.",
    )

    # 27
    b.mcq(
        "If f(x) = 4x - 5, what is f inverse of 11?",
        4,
        pick(4, 39, 3, 11),
        "The inverse undoes the function, so solve f(x) = 11 rather than applying f again.",
        "4x - 5 = 11 gives 4x = 16 and x = 4.",
        "Add back what was subtracted, then divide - in that order.",
        "39 comes from applying f to 11 instead of inverting it.",
    )

    # 28 (SA)
    b.sa(
        "If f(x) = (x + 3)/2, what is f inverse of 10?",
        "17",
        "Set the expression equal to the output and solve for the input.",
        "(x + 3)/2 = 10 gives x + 3 = 20 and x = 17.",
        "Multiply by the denominator, then undo the addition.",
        "Dividing by 2 before undoing the addition gives 8.5.",
    )

    # 29
    # A least value found by completing the square, which joins the quadratic and
    # function papers; the domain of a bare square root belongs to the latter.
    b.mcq(
        "What is the least value taken by f(x) = x^2 - 6x + 4?",
        -5,
        pick(-5, 4, 0, -9),
        "Complete the square: the least value of a positive quadratic is the constant left over.",
        "x^2 - 6x + 4 = (x - 3)^2 - 5, so the least value is -5, at x = 3.",
        "Half the linear coefficient, square it, subtract it from the constant.",
        "4 is f(0), the value at the origin, which is not the minimum.",
    )

    # 30
    b.mcq(
        "What is the range of f(x) = x^2 + 4x + 9?",
        "y >= 5",
        ["y >= 9", "y >= 0", "y >= 13"],
        "Complete the square; the vertex fixes the lowest value of a positive quadratic.",
        "x^2 + 4x + 9 = (x + 2)^2 + 5, so the smallest value is 5 and the range is y >= 5.",
        "Halve the linear coefficient, square it, and subtract it from the constant.",
        "9 is f(0), the value at the origin, not the minimum of the function.",
    )

    return b.items, b


def mock01():
    return build()

