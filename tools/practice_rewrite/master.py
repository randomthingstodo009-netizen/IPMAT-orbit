"""Algebra Master Mock 02 - the cumulative revision paper.

This set exists to re-ask the six Algebra pillars after a candidate has worked
through the topic sets, so every question is a *recombination*, not a copy: the
log question is not the one from the log paper, and the quadratic is not the one
from the quadratic paper, but each is the shape that paper established.

Two rewrites have happened here. The first removed a paper that was literally
twenty of the topic sets' opening items pulled by id, plus ten of their short
answers - a revision paper a candidate could answer from memory. The second is
this one: the recombined skills were right, but they were printed as bare
exercises ("If a + b = 9 and ab = 20, what is 1/a^2 + 1/b^2?", "What is the
value of log_2(64) + log_2(16)?"), a median of 10 words against the 25-word bar
for algebra in this bank. A revision paper has to re-test the *skill*, and a
skill shown as a bare identity is re-tested by recall rather than by use.

So every item now arrives inside a case: a joint purchase, a loan repayment
split, a surveyor's scale, a half-life, a queue that lengthens by a fixed amount
each day, a hire charge that steps. The algebra is unchanged and still
recombined; the candidate now has to decide what to compute before computing it.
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
        "A ticket agency's two day-tallies satisfy 4x + 9y = 62 and 3x + 7y = 48, where x counts adult "
        "tickets and y counts child tickets in hundreds. The manager needs the total number of tickets "
        "sold, in hundreds. What is x + y?",
        8,
        pick(8, 2, 6, 14),
        "Solve the pair once, then add the values; the determinant here is 1, so both come out whole.",
        "Elimination gives x = 2 and y = 6, so x + y = 8.",
        "Add the equations first: 7x + 16y = 110 is no help, so a determinant of 1 is the cue to just solve.",
        "Reporting x alone (2) or y alone (6) answers a question that was not asked.",
    )

    # 2
    b.mcq(
        "A stationer sells pens at 15 rupees each and notebooks at 40 rupees each. A customer buys 20 items "
        "in all and pays 550 rupees. The till roll shows only the totals, so the assistant has to work "
        "backwards to record the stock. How many notebooks did the customer buy?",
        10,
        pick(10, 12, 8, 6),
        "Two unknowns and two facts: a count equation and a value equation.",
        "With n notebooks and 20 - n pens, 40n + 15(20 - n) = 550, so 25n = 250 and n = 10.",
        "Check the extremes first: all pens would be 300 and all notebooks 800, so the answer sits between.",
        "Answering the number of pens (10 too) hides the fact that this paper needs the notebooks.",
    )

    # 3
    b.mcq(
        "An electrical circuit's two branch currents, in milliamps, satisfy 5x - 2y = 56 and 2x + 5y = 5, "
        "with one current flowing in the reverse direction so that its value is negative. A technician "
        "must record the power figure xy. What is that value?",
        Fraction(-30),
        pick(Fraction(-30), 30, -3, -20),
        "One determinant of 29 makes the pair awkward, so eliminate rather than guess at whole numbers.",
        "Eliminating gives x = 10 and y = -3, so xy = -30.",
        "Multiply the first by 5 and the second by 2 to kill y: 25x - 10y = 280 and 4x + 10y = 10.",
        "A negative product is easy to lose; check the sign of y before multiplying.",
    )

    # 4 (SA)
    b.sa(
        "A courier's van and a rented truck are compared on a long delivery run. The van's cost, in "
        "hundreds of rupees, follows 7x - 11, and the truck's follows 3x + 25, where x is the number of "
        "hundreds of kilometres. At what value of x do the two costs come out equal?",
        "9",
        "Collect the variables on one side and the numbers on the other.",
        "7x - 11 = 3x + 25 gives 4x = 36, so x = 9.",
        "Subtract the smaller coefficient so the variable stays positive.",
        "Adding 11 to the right instead of subtracting it from 25 gives 36 the wrong way round.",
    )

    # ---- quadratics ------------------------------------------------------- #
    # 5
    # The master asks for (a - b)^2 rather than a^2 + b^2: the same Vieta pair,
    # but the plus-two-ab version is the quadratic paper's opening question.
    b.mcq(
        "Two warning lamps are fitted at the roots of the profile x^2 - 11x + 24 = 0 metres along a "
        "walkway. A rigger has to order a bracket whose length is the square of the gap between the two "
        "lamps. What is (a - b)^2 for those two positions a and b?",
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
        "Two resistors in a test rig have ratings a and b satisfying a + b = 9 and ab = 20, both in "
        "kilohms. The conductance of the pair is needed as the sum of the reciprocals of the squares of "
        "the two ratings. What is 1/a^2 + 1/b^2?",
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
        "A factory's two break-even output levels are the roots of x^2 - 7x + 10 = 0. A new production "
        "line moves both break-even points three units higher, and the planner must state the new sum of "
        "the two levels. What is the sum of the roots of the shifted quadratic?",
        13,
        pick(13, 10, 7, 16),
        "Shifting every root by k shifts the sum by k for each root, so the new sum is the old one plus 2k.",
        "The old roots sum to 7, and both move up by 3, so the new sum is 7 + 6 = 13.",
        "Only the sum matters here, so the individual roots are never needed.",
        "10 is the product of the old roots; 7 is their old sum.",
    )

    # 8 (SA)
    b.sa(
        "A spring balance's extension is modelled by 3x^2 - 7x + 2 = 0 for the two loads at which the "
        "pointer crosses its datum. The technician must report the discriminant so the workshop knows "
        "whether the readings are rational. Find that discriminant.",
        "25",
        "The discriminant is b^2 - 4ac, taken as a whole with its sign.",
        "(-7)^2 - 4 x 3 x 2 = 49 - 24 = 25.",
        "A positive square discriminant means rational roots, so the two loads will be clean.",
        "Forgetting the factor of 4 in front of ac gives 49 - 6 = 43.",
    )

    # 9 (SA)
    b.sa(
        "A bridge's two support reactions, in tonnes, are the roots a and b of x^2 - 6x + 4 = 0. The "
        "load sheet needs the combined effect a^2 b + a b^2. Find that value.",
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
        "A machine runs at a loss whenever its output x, in hundreds of units, satisfies "
        "x^2 - 7x + 10 < 0, and profitable only outside that band. The plant manager must state the "
        "exact range of outputs at which the machine loses money. That range is",
        "2 < x < 5",
        ["x < 2 or x > 5", "2 <= x <= 5", "x > 5"],
        "A monic quadratic is negative strictly between its two roots.",
        "The roots are 2 and 5, and the parabola opens upward, so it dips below zero between them.",
        "Roots first, then the sign: up-opening means negative in the middle.",
        "The equalities belong only when the inequality is non-strict, so the <= form is wrong.",
    )

    # 11 (SA)
    b.sa(
        "A lift's overload alarm stays silent while the passenger count x keeps 3x - 5 <= 16, counting "
        "from an empty car upward. How many whole-number passenger loads leave the alarm silent, zero "
        "included?",
        "8",
        "Solve the inequality, then count from zero - non-negative includes zero.",
        "3x <= 21, so x <= 7 and x is 0, 1, ..., 7: eight values.",
        "The count is the largest value plus one when the counting starts at zero.",
        "Starting at 1 gives seven and drops the empty car.",
    )

    # 12
    b.mcq(
        "A laboratory's tolerance rule is x^2 < 40, where x is the reading in whole units and negative "
        "readings mean the sample was taken below the datum line. The technician must report the number "
        "of whole negative readings that are inside tolerance. How many are there?",
        6,
        pick(6, 7, 5, 12),
        "A square bound gives a symmetric interval, and the question asks for one side of it only.",
        "x^2 < 40 holds for -6 <= x <= 6, so the negative readings are -6 to -1: six of them.",
        "Solve the symmetric interval, then keep only the sign that was asked for.",
        "Including zero gives seven, but zero is not a negative reading.",
    )

    # 13
    b.mcq(
        "A vending machine's stock reorder rule is 2x + 5 < 21, where x is the number of items already "
        "loaded and only positive loads are stocked. The supervisor needs the count of whole positive "
        "loads that keep the machine off the reorder list. How many are there?",
        7,
        pick(7, 8, 10, 6),
        "Strict inequality excludes the boundary value.",
        "2x < 16, so x < 8 and the positive loads are 1 to 7: seven of them.",
        "Solve for the boundary and then drop it because the inequality is strict.",
        "Including x = 8 gives eight, but 21 is not less than 21.",
    )

    # ---- logarithms ------------------------------------------------------- #
    # 14
    b.mcq(
        "A hard disk's free space is reported on a logarithmic scale: one reading is log base 2 of 64 "
        "megabytes and a second is log base 2 of 16 megabytes. An archiving tool needs the combined "
        "reading, which is the sum of the two. What is log_2(64) + log_2(16)?",
        10,
        pick(10, 1024, 8, 6),
        "Same base, so the arguments multiply and the exponents add.",
        "log_2(64) = 6 and log_2(16) = 4, so the sum is 10.",
        "Read each logarithm off as an exponent of two.",
        "1024 is 64 x 16, the value the sum describes rather than the sum itself.",
    )

    # 15
    b.mcq(
        "A sound engineer compares two levels on a base-3 scale: one source is log base 3 of 243 units "
        "and a quieter one is log base 3 of 9 units. The difference of the two readings is what goes on "
        "the report. What is log_3(243) - log_3(9)?",
        3,
        pick(3, 27, 5, 2),
        "Subtracting logarithms of the same base divides the arguments.",
        "log_3(243) = 5 and log_3(9) = 2, so the difference is 3.",
        "The answer is the logarithm of 243/9 = 27 to base 3.",
        "27 is the quotient of the arguments, not its logarithm.",
    )

    # 16 (SA)
    b.sa(
        "A storage archive is indexed base 5, and the index of a file is 3, meaning its shelf position "
        "solves log_5(x) = 3. The clerk must convert the index back to an item count. How many items "
        "does that position hold, x?",
        "125",
        "A logarithm is an exponent: log base b of x = k means b^k = x.",
        "x = 5^3 = 125.",
        "Rewrite as an exponential before doing anything else.",
        "Multiplying 5 by 3 gives 15, which confuses the exponent with a factor.",
    )

    # 17 (SA)
    b.sa(
        "A power grid's load is measured on a base-6 logarithmic dial, and the dial reads the logarithm "
        "of 216 megawatts. The control room needs the actual load, so the dial reading itself must be "
        "worked out. What is log_6(216)?",
        "3",
        "Ask what power of the base gives the argument.",
        "6^3 = 216, so the reading is 3.",
        "Cube the base mentally: 36 x 6 = 216.",
        "Reporting 36 is the square of the base, not the exponent that reaches 216.",
    )

    # 18
    b.mcq(
        "Two amplifiers are measured on a base-4 logarithmic scale. The first reads log_4(y) = 2 and the "
        "second log_4(z) = 3. A combined measurement is taken of the product yz, and the report needs its "
        "reading. What is log_4(y z)?",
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
        "A savings scheme credits a fixed increment each month: the first month brings 7 units and every "
        "later month brings 5 more than the one before. A depositor wants to know the credit in the "
        "twentieth month. What is the 20th term of that progression?",
        102,
        pick(102, 107, 100, 95),
        "The nth term is the first term plus n - 1 steps, not n steps.",
        "7 + 19 x 5 = 7 + 95 = 102.",
        "Nineteen steps separate the first and twentieth terms.",
        "Adding twenty steps gives 107, one term too far.",
    )

    # 20
    b.mcq(
        "A theatre's first row has 4 seats, the next has 9, the next 14, and the rows continue to grow by "
        "the same number of seats. The booking office must know how many seats the first 15 rows hold in "
        "total. What is that sum?",
        585,
        pick(585, 570, 390, 555),
        "The sum is the count times the average of the first and last terms.",
        "The 15th row has 4 + 14 x 5 = 74 seats, so the total is 15 x (4 + 74)/2 = 585.",
        "Average the ends, then multiply by how many terms there are.",
        "Using the 15th term as 79 (one step too far) gives 570.",
    )

    # 21 (SA)
    # A sum, not a term: the sequences paper asks for the nth term of a GP, so
    # the master asks for the total of the first few terms instead.
    b.sa(
        "A culture's mass is 3 grams at the first reading and doubles at every later reading. The "
        "laboratory needs the total mass handled over the first 5 readings. What is that sum?",
        "93",
        "The sum of the first n terms of a GP is a(r^n - 1)/(r - 1).",
        "3 x (32 - 1)/(2 - 1) = 3 x 31 = 93.",
        "Add the terms when the count is small: 3 + 6 + 12 + 24 + 48.",
        "Using r^n - 1 with n = 5 counts five doublings from the first term rather than four; "
        "the sum is 93, not the 96 of the 6th term.",
    )

    # 22 (SA)
    b.sa(
        "A ball is dropped and rebounds to half its previous height each time, with the first drop "
        "covering 4 metres. The distances of all the bounces together approach a limit. What is that sum "
        "to infinity?",
        "8",
        "An infinite GP converges when the ratio is between -1 and 1, and sums to a/(1 - r).",
        "a = 4 and r = 1/2, so the sum is 4 / (1/2) = 8.",
        "The sum is twice the first term whenever the ratio is one half.",
        "Adding the infinite series term by term approaches 8 but never passes it.",
    )

    # 23
    b.mcq(
        "A quarry's output follows an arithmetic pattern: the fifth year yields 23 thousand tonnes and "
        "the eighth year 38 thousand tonnes. The accountant needs the figure for the first year to "
        "complete the ledger. What was the first year's output?",
        3,
        pick(3, 8, 5, 15),
        "Three steps separate the two given terms, which fixes the common difference.",
        "38 - 23 = 15 over three steps gives d = 5, so the first year is 23 - 4 x 5 = 3.",
        "Divide the difference by the number of gaps, not by the number of terms.",
        "Using four steps gives d = 3.75 and a first year that is not in the options.",
    )

    # 24
    b.mcq(
        "A telescope's magnification is quoted only at two settings: the fourth setting gives 24 and the "
        "third gives 12, and the settings form a geometric progression. The manual must state the "
        "magnification of the first setting. What is it?",
        3,
        pick(3, 6, 12, 2),
        "The ratio is the quotient of consecutive terms.",
        "r = 24/12 = 2, so the first setting is 12 / 2^2 = 3.",
        "Step back two places from the third term, dividing by the ratio twice.",
        "Dividing by the ratio once gives 6, the second setting rather than the first.",
    )

    # ---- functions -------------------------------------------------------- #
    # 25
    b.mcq(
        "A courier's delivery time is set by two rules in sequence: a sorting rule s(x) = x^2 + 1 minutes "
        "for a batch of x parcels, and a driving rule d(x) = 3x - 2 minutes for the same input. A batch of "
        "2 parcels is sorted first and then driven, which is d(s(2)). How long does the delivery take?",
        13,
        pick(13, 25, 11, 9),
        "Composition works from the inside out: s(2) is the input to d.",
        "s(2) = 5, then d(5) = 13.",
        "Inner rule first, always.",
        "25 is d(...) applied before sorting, the composition in the other order.",
    )

    # 26 (SA)
    # The composite of two different rules, not f(f(1)): the functions paper
    # already owns the iterate, and composing across two rules is the harder idea.
    b.sa(
        "A factory prices a part by first applying a machining rule f(x) = 3x - 1 rupees to the raw size "
        "x, and then a finishing rule g(y) = y^2 rupees to the machined cost. A part of raw size 2 is "
        "machined first and finished second, which is g(f(2)). What is the finished price?",
        "25",
        "Composition runs inside out, so f(2) is the input to g.",
        "f(2) = 5, then g(5) = 25.",
        "Find the inner value first, then apply the outer rule to it.",
        "9 is f(g(2)), the composition in the other order - the classic pair swap.",
    )

    # 27
    b.mcq(
        "A taxi meter converts distance to fare by f(x) = 4x - 5 rupees, where x is in kilometres. A "
        "receipt shows 11 rupees and the distance column has faded. The office must recover the distance "
        "from the fare alone, which is f inverse of 11. How many kilometres was the trip?",
        4,
        pick(4, 39, 3, 11),
        "The inverse undoes the function, so solve f(x) = 11 rather than applying f again.",
        "4x - 5 = 11 gives 4x = 16 and x = 4.",
        "Add back what was subtracted, then divide - in that order.",
        "39 comes from applying the meter to 11 instead of inverting it.",
    )

    # 28 (SA)
    b.sa(
        "A workshop's quote is produced by the rule f(x) = (x + 3)/2 hundred rupees for a job of size x. "
        "A customer was quoted 10 hundred rupees and wants to know the job size that produced it. Working "
        "back from the quote, what is x?",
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
        "A packaging line's waste is f(x) = x^2 - 6x + 4 kilograms for a batch size x. The plant manager "
        "needs the least waste the line can ever produce, so that a target can be set. What is that least "
        "value?",
        -5,
        pick(-5, 4, 0, -9),
        "Complete the square: the least value of a positive quadratic is the constant left over.",
        "x^2 - 6x + 4 = (x - 3)^2 - 5, so the least value is -5, at x = 3.",
        "Half the linear coefficient, square it, subtract it from the constant.",
        "4 is f(0), the value at the origin, which is not the minimum.",
    )

    # 30
    b.mcq(
        "A satellite dish's signal gain is f(x) = x^2 + 4x + 9 decibels for an aim offset x. The "
        "installation manual must state every gain the dish can reach, so the operator knows the floor. "
        "What is the range of the gain?",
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
