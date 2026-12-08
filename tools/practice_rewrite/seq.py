"""Sequences and Series - two 30-item mocks.

The set this replaces cycled "the sum of an AP is ..., find the nth term" with
different numbers. Sequences are 4.4% of the Indore QA census, and the marks
there come from four distinct places: recognising which progression a
description implies, moving between the nth term and the sum without a formula
slip, the special sums (squares, cubes) that also appear in number-system
questions, and the convergence condition for an infinite GP.

Each of those gets its own block here, with the parameters chosen so the
arithmetic is exact rather than rounded.
"""
from __future__ import annotations

from fractions import Fraction

from kit import Builder, pick

TOPIC = "Algebra — Sequences & Series"


def build(paper: int):
    b = Builder("alg-seq-m%d" % paper, TOPIC, seed=8800 + paper, sa_style="q")

    # Parameters. Every progression is built from integers, so no answer needs
    # rounding, and the two papers never share a value.
    a0, d0 = (3, 4) if paper == 1 else (5, 6)          # AP first term, difference
    g0, r0 = (2, 3) if paper == 1 else (3, 2)          # GP first term, ratio
    n0 = 7 + paper

    # ---- 1-2. nth term of an AP ------------------------------------------ #
    b.mcq(
        f"A workshop's output grows by a fixed step each day: the first day it makes {a0} hundred "
        f"units and every day after adds {d0} hundred more. The production log needs the figure for "
        f"day {n0}, in hundreds, so the supervisor can plan the despatch. What is the {n0}th term "
        f"of that progression?",
        a0 + (n0 - 1) * d0,
        pick(a0 + (n0 - 1) * d0, a0 + n0 * d0, a0 * d0, a0 + d0),
        "The nth term of an AP is the first term plus (n - 1) differences.",
        f"{a0} + ({n0} - 1) x {d0} = {a0} + {(n0 - 1) * d0} = {a0 + (n0 - 1) * d0}.",
        "Count the differences, not the terms: from the first to the nth there are n - 1 of them.",
        f"Using {n0} differences gives {a0 + n0 * d0}, which is the (n+1)th term.",
    )
    b.mcq(
        f"A maintenance schedule ends with the {n0}th service at {a0 + (n0 - 1) * d0} hundred "
        f"kilometres, and the fleet adds {d0} hundred kilometres between services. The planner needs "
        f"the distance at which the first service was due, which is the first term of that "
        f"progression. What is it?",
        a0,
        pick(a0, a0 + d0, a0 - d0, a0 + (n0 - 1) * d0, a0 - 2 * d0),
        "Work backwards from the nth term, subtracting n - 1 differences.",
        f"{a0 + (n0 - 1) * d0} - {(n0 - 1) * d0} = {a0}.",
        "Subtract (n - 1) differences from the nth term.",
        "Adding a difference lands one step past the first term.",
    )

    # ---- 3. sum of an AP -------------------------------------------------- #
    S = Fraction(n0 * (2 * a0 + (n0 - 1) * d0), 2)
    b.mcq(
        f"A savings scheme pays {a0} hundred rupees in the first month, and the payout rises by "
        f"{d0} hundred rupees every month, so the first three months are {a0}, {a0 + d0} and "
        f"{a0 + 2 * d0}. The bank needs the total paid over the first {n0} months, in hundreds. What "
        f"is the sum of those {n0} terms?",
        S,
        pick(S, a0 + (n0 - 1) * d0, n0 * a0, S + n0, S - d0 * n0),
        "The sum of an AP is the number of terms times the average of the first and last.",
        f"The last term is {a0 + (n0 - 1) * d0}, so the sum is {n0} x ({a0} + {a0 + (n0 - 1) * d0})/2 = {S}.",
        "Average the ends and multiply by the count; there is no need for the formula with 2a.",
        f"Multiplying the first term by the count gives {n0 * a0}, which is the sum only when the difference is zero.",
    )

    # ---- 4. number of terms ---------------------------------------------- #
    last = a0 + (n0 - 1) * d0
    b.mcq(
        f"A conveyor's slots are numbered {a0}, {a0 + d0}, and so on up to {last}, with every slot a "
        f"fixed {d0} apart from the one before. The storekeeper must count the slots before ordering "
        f"labels. How many terms are in the progression {a0}, {a0 + d0}, ..., {last}?",
        n0,
        pick(n0, n0 + 1, n0 - 1, last // d0, n0 + 2),
        "The number of terms is one more than the number of differences.",
        f"({last} - {a0})/{d0} = {n0 - 1} differences, so there are {n0} terms.",
        "Differences plus one.",
        f"Using {n0 + 1} counts the steps rather than the terms.",
    )

    # ---- 5-6. a GP's term and its sum ------------------------------------ #
    b.mcq(
        f"A culture starts with {g0} hundred cells, and the count multiplies by {r0} every hour, so "
        f"the hourly counts form a geometric progression. The lab report needs the count after four "
        f"multiplications, which is the 5th term. What is it, in hundreds?",
        g0 * r0 ** 4,
        pick(g0 * r0 ** 4, g0 * r0 ** 5, g0 * r0, g0 + 4 * r0),
        "The nth term of a GP is the first term times r to the power n - 1.",
        f"{g0} x {r0}^4 = {g0} x {r0 ** 4} = {g0 * r0 ** 4}.",
        "The exponent is one less than the term number.",
        f"{g0 * r0 ** 5} uses the fifth power, which is the sixth term.",
    )
    gsum = Fraction(g0 * (r0 ** 4 - 1), r0 - 1)
    b.mcq(
        f"A deposit of {g0} hundred rupees goes into a scheme that multiplies the balance by "
        f"{r0} at the end of each year. The depositor wants the total credited over the first 4 "
        f"years, before the interest is compounded away. What is the sum of the first 4 terms of "
        f"that progression?",
        gsum,
        pick(gsum, g0 * r0 ** 4, gsum + g0, g0 * 4, gsum - g0, g0 * r0 ** 3),
        "The sum of a GP is the first term times (r^n - 1)/(r - 1).",
        f"{g0} x ({r0 ** 4} - 1)/({r0} - 1) = {g0} x {Fraction(r0 ** 4 - 1, r0 - 1)} = {gsum}.",
        "Write out the four terms and add when the count is small.",
        f"{g0 * 4} is the sum only when the ratio is one.",
    )

    # ---- 7. infinite GP --------------------------------------------------- #
    inf = 4 + paper
    b.mcq(
        f"A ball is dropped from {inf} hundred centimetres and each bounce carries it one third of "
        f"the height before, so the bounce heights form a geometric series with ratio 1/3. The "
        f"physicist needs the total of that infinite series to size the mat. What is its sum?",
        Fraction(inf, 1 - Fraction(1, 3)),
        pick(Fraction(inf, 1 - Fraction(1, 3)), inf, inf * 3, Fraction(inf, 3)),
        "An infinite GP converges when the ratio is below one in modulus, and its sum is a/(1 - r).",
        f"{inf}/(1 - 1/3) = {inf}/(2/3) = {Fraction(inf, 1 - Fraction(1, 3))}.",
        "Divide by one minus the ratio; the series is finite even though it has infinitely many terms.",
        f"{inf * 3} multiplies instead of dividing by (1 - r).",
    )

    # ---- 8. convergence condition ---------------------------------------- #
    b.mcq(
        f"A signal's successive echoes are 1, {'r' if paper == 1 else '2r'}, "
        f"{'r^2' if paper == 1 else '4r^2'}, and so on without end. The engineer must know for which "
        f"values of r the total echo energy stays finite, that is, for what values of r the series "
        f"1 + {'r' if paper == 1 else '2r'} + {'r^2' if paper == 1 else '4r^2'} + ... converges?",
        "-1 / 2 < r < 1 / 2" if paper == 2 else "-1 < r < 1",
        ["r > 0", "r < 1", "0 < r < 1"] if paper == 1
        else ["-1 < r < 1", "r < 1 / 2", "r > 0"],
        "An infinite geometric series converges exactly when the modulus of the ratio is below one.",
        f"The ratio here is {'r' if paper == 1 else '2r'}, so the condition is "
        f"{'-1 < r < 1' if paper == 1 else '-1 < 2r < 1, that is -1/2 < r < 1/2'}; outside that the "
        "terms do not shrink to zero.",
        "The condition applies to the actual ratio of the series, not to the symbol r.",
        "Restricting to positive r loses the negative ratios between -1 and 0, which also converge.",
    )

    # ---- 9-10. the special sums ------------------------------------------ #
    b.mcq(
        f"A tiler lays square panels whose sides are 1, 2, 3 and so on up to {n0} units, using one "
        f"panel of each size. The order sheet needs the total number of unit squares across all the "
        f"panels, which is the sum of the first {n0} squares. What is it?",
        n0 * (n0 + 1) * (2 * n0 + 1) // 6,
        pick(n0 * (n0 + 1) * (2 * n0 + 1) // 6,
             n0 * (n0 + 1) // 2,
             n0 ** 2,
             n0 * (n0 + 1) * (2 * n0 + 1) // 3),
        "The sum of the first n squares is n(n+1)(2n+1)/6.",
        f"{n0} x {n0 + 1} x {2 * n0 + 1} / 6 = {n0 * (n0 + 1) * (2 * n0 + 1) // 6}.",
        "Divide by six, not by three.",
        f"The triangular number {n0 * (n0 + 1) // 2} is the sum of the first n integers, not of their squares.",
    )
    b.mcq(
        f"A foundry casts cubes of side 1, 2, 3 and so on up to {n0} units, one of each size, and "
        f"the whole batch is melted down. The weighbridge needs the total volume, which is the sum "
        f"of the first {n0} cubes. What is it?",
        (n0 * (n0 + 1) // 2) ** 2,
        pick((n0 * (n0 + 1) // 2) ** 2, n0 * (n0 + 1) * (2 * n0 + 1) // 6, n0 ** 3, n0 * (n0 + 1) // 2),
        "The sum of the first n cubes is the square of the sum of the first n integers.",
        f"({n0 * (n0 + 1) // 2})^2 = {(n0 * (n0 + 1) // 2) ** 2}.",
        "Square the triangular number directly.",
        f"{n0 ** 3} is the last cube alone, not the sum of all of them.",
    )

    # ---- 11. common difference from two terms ---------------------------- #
    ta, tb = 5, 13 + paper
    b.mcq(
        f"A taxi meter reads {a0 + 2 * d0} hundred rupees at the 3rd kilometre and "
        f"{a0 + (tb - 1) * d0} hundred rupees at the {tb}th, with a fixed fare step per kilometre. "
        f"The inspector needs that step to check the meter for the fare board. What is the common "
        f"difference?",
        Fraction((a0 + (tb - 1) * d0) - (a0 + 2 * d0), tb - 3),
        pick(Fraction((a0 + (tb - 1) * d0) - (a0 + 2 * d0), tb - 3),
             (a0 + (tb - 1) * d0) - (a0 + 2 * d0),
             tb - 3,
             Fraction((a0 + (tb - 1) * d0) - (a0 + 2 * d0), tb - 2)),
        "Between two terms the difference in values is the number of steps times the common difference.",
        f"({a0 + (tb - 1) * d0} - {a0 + 2 * d0}) / ({tb} - 3) = {Fraction((a0 + (tb - 1) * d0) - (a0 + 2 * d0), tb - 3)}.",
        "Subtract the term numbers to get the number of steps, then divide.",
        f"The raw value difference ignores the number of steps between the terms.",
    )

    # ---- 12. three terms in AP ------------------------------------------- #
    b.mcq(
        f"A shop's three weekly takings are in arithmetic progression with first and last week "
        f"symmetric about the middle one, and together they come to {3 * (a0 + d0)} hundred rupees. "
        f"The auditor only needs the middle week to predict the fourth. What is that middle number?",
        a0 + d0,
        pick(a0 + d0, a0 + 2 * d0, 3 * (a0 + d0), a0),
        "Symmetric notation for three terms in AP makes the middle one a third of the sum.",
        f"Writing them as a - d, a, a + d gives 3a = {3 * (a0 + d0)}, so the middle is {a0 + d0}.",
        "The middle term of three is always the average.",
        f"{3 * (a0 + d0)} is the whole sum, not one of the three.",
    )

    # ---- 13. AM and GM ---------------------------------------------------- #
    p_, q_ = (4, 16) if paper == 1 else (9, 25)
    b.mcq(
        f"Two positive readings from a gauge have arithmetic mean {(p_ + q_) // 2} and geometric "
        f"mean {int(p_ ** 0.5) * int(q_ ** 0.5)}. The calibration note needs how far apart the two "
        f"readings sit, so the spread can be quoted. What is the difference between them?",
        q_ - p_,
        pick(q_ - p_, (p_ + q_) // 2, q_ + p_, int(p_ ** 0.5) * int(q_ ** 0.5)),
        "The sum comes from the arithmetic mean and the product from the geometric mean, and the "
        "difference follows from (a - b)^2 = (a + b)^2 - 4ab.",
        f"The sum is {p_ + q_} and the product {p_ * q_}, so (a - b)^2 = {(p_ + q_) ** 2} - "
        f"{4 * p_ * q_} = {(q_ - p_) ** 2} and the difference is {q_ - p_}.",
        "Recover the sum and the product first; the difference is one subtraction away.",
        "The arithmetic mean is the average of the two numbers, not their gap.",
    )

    # ---- 14. multiply the progressions ----------------------------------- #
    b.mcq(
        f"A relay team's stage times form an arithmetic progression: the 4th stage takes "
        f"{a0 + 3 * d0} minutes and the 9th takes {a0 + 8 * d0}. The coach has to predict the 13th "
        f"stage to set the split chart. What is the 13th term?",
        a0 + 12 * d0,
        pick(a0 + 12 * d0, a0 + 13 * d0, a0 + 9 * d0, a0 + 3 * d0 + a0 + 8 * d0),
        "Each step past a known term adds one common difference.",
        f"The 13th term is the 9th plus 4 differences: {a0 + 8 * d0} + {4 * d0} = {a0 + 12 * d0}.",
        "Count the steps between the two term numbers and add that many differences.",
        "Adding the two known terms mixes positions 4 and 9 into a meaningless sum.",
    )

    # ---- 15. sum of the first n natural numbers -------------------------- #
    tot = n0 * (n0 + 1) // 2
    b.mcq(
        f"A caretaker numbers the seats in a small hall from 1 to {n0} and then sticks a label on "
        f"each. The stationer needs the total of those numbers to work out the label stock. What is "
        f"the sum of all integers from 1 to {n0}?",
        tot,
        pick(tot, n0 + 1, n0 * n0, tot - n0),
        "The sum of the first n integers is n(n+1)/2.",
        f"{n0} x {n0 + 1} / 2 = {tot}.",
        "Average the ends and multiply by the count.",
        f"{n0 * n0} is larger by exactly {tot - n0 * n0} for this n.",
    )

    # ---- 16. sum of a finite GP ------------------------------------------ #
    b.mcq(
        f"A rumour spreads so that every hour the number of people who know it is {r0} times the "
        f"number an hour earlier, starting from {g0} hundred people. The press office needs the "
        f"count after two hours, which is the third term of that progression. What is it?",
        g0 * r0 ** 2,
        pick(g0 * r0 ** 2, g0 * r0, g0 + 2 * r0, g0 * r0 ** 3),
        "Two multiplications by the ratio take the first term to the third.",
        f"{g0} x {r0} x {r0} = {g0 * r0 ** 2}.",
        "Count the multiplications: the third term has two of them.",
        f"{g0 * r0} is the second term; {g0 * r0 ** 3} is the fourth.",
    )

    # ---- 17. an AP inside a word problem --------------------------------- #
    b.mcq(
        f"A theatre is built with {a0} seats in the front row, and each row behind it has {d0} more "
        f"seats than the row in front. The ticketing desk needs the seat count of the {n0}th row "
        f"before it can price that block. How many seats are in it?",
        a0 + (n0 - 1) * d0,
        pick(a0 + (n0 - 1) * d0, a0 + n0 * d0, a0 * n0, n0 * d0),
        "A constant increase per row is an arithmetic progression with the first row as its first term.",
        f"{a0} + {n0 - 1} x {d0} = {a0 + (n0 - 1) * d0}.",
        "The first row already has the base value, so there are n - 1 increases.",
        f"{n0 * d0} counts only the increases.",
    )

    # ---- 18. total over all rows ----------------------------------------- #
    b.mcq(
        f"Continuing that theatre: with {a0} seats in the front row and {d0} more in every row "
        f"behind, the fire officer must certify the capacity of the first {n0} rows. How many seats "
        f"are in those rows altogether?",
        S,
        pick(S, a0 + (n0 - 1) * d0, a0 * n0, S - a0),
        "The total of a fixed number of arithmetic rows is the count times the average of the first and last.",
        f"{n0} x ({a0} + {a0 + (n0 - 1) * d0})/2 = {S}.",
        "Average the first and last row, then multiply by the number of rows.",
        f"{a0 * n0} assumes every row has as few seats as the first.",
    )

    # ---- 19. ratio from two GP terms ------------------------------------- #
    b.mcq(
        f"A chemical reaction multiplies its product by the same factor every hour, and two "
        f"consecutive readings of the yield are {g0 * r0 ** 2} and {g0 * r0 ** 3} grams. The technician has to state the hourly "
        f"multiplier for the batch record. What is the common ratio of that progression?",
        r0,
        pick(r0, g0 * r0, Fraction(g0 * r0 ** 3, g0 * r0 ** 2) + 1, r0 ** 2),
        "In a GP any term divided by the one before it is the common ratio.",
        f"{g0 * r0 ** 3} / {g0 * r0 ** 2} = {r0}.",
        "Divide the later by the earlier, whatever the terms are.",
        "Subtracting instead of dividing treats it as an AP.",
    )

    # ---- 20. a sequence given by a rule ---------------------------------- #
    b.mcq(
        f"A machine is set to {a0} hundred units in its first shift and its output is stepped up by "
        f"{d0} hundred units every shift, so t(1) = {a0} and t(n + 1) = t(n) + {d0} for n >= 1. The "
        f"works order needs the output of shift {n0}. What is t({n0})?",
        a0 + (n0 - 1) * d0,
        pick(a0 + (n0 - 1) * d0, a0 + n0 * d0, a0 * d0 ** (n0 - 1), a0 + d0),
        "A constant increment per step is exactly the definition of an AP.",
        f"t({n0}) = {a0} + {n0 - 1} x {d0} = {a0 + (n0 - 1) * d0}.",
        "Recognise the recurrence as arithmetic and apply the nth-term form.",
        f"Multiplying the difference each time would be geometric growth, not this.",
    )

    # ---- 21. geometric recurrence ---------------------------------------- #
    b.mcq(
        f"A strain of bacteria is counted at {g0} hundred cells in the first hour and multiplies by "
        f"{r0} every hour, so t(1) = {g0} and t(n + 1) = {r0} t(n) for n >= 1. The lab sheet needs "
        f"the count at hour 4. What is t(4)?",
        g0 * r0 ** 3,
        pick(g0 * r0 ** 3, g0 * r0 ** 4, g0 + 3 * r0, g0 * r0),
        "A constant multiplier per step is a geometric progression.",
        f"t(4) = {g0} x {r0}^3 = {g0 * r0 ** 3}.",
        "Three multiplications from the first term to the fourth.",
        f"{g0 + 3 * r0} treats the recurrence as additive.",
    )

    # ---- 22. sum of an AP given its ends -------------------------------- #
    b.mcq(
        f"A stockroom's racks hold {a0} boxes in the first and {a0 + (n0 - 1) * d0} in the last, "
        f"with the counts stepping evenly across the {n0} racks in between. The audit needs the total "
        f"box count of those racks. What is the sum of all the terms?",
        S,
        pick(S, (a0 + a0 + (n0 - 1) * d0) * n0, n0 * (a0 + (n0 - 1) * d0), S - n0),
        "With the ends and the count known, the sum is count times the average of the ends.",
        f"{n0} x ({a0} + {a0 + (n0 - 1) * d0})/2 = {S}.",
        "Average and multiply; the difference is not needed.",
        "Forgetting the half gives twice the sum.",
    )

    # ---- 23. which progression -------------------------------------------- #
    b.mcq(
        f"Three quarterly sales figures for a shop are {a0}, {a0 + d0} and {a0 + 3 * d0} hundred "
        f"units. Before forecasting the fourth quarter, the analyst must classify how those three "
        f"figures move, so the right model is fitted. The numbers {a0}, {a0 + d0}, {a0 + 3 * d0} form",
        "neither an AP nor a GP",
        ["an AP", "a GP", "both an AP and a GP"],
        "An AP needs equal differences; a GP needs equal ratios. Neither holds here.",
        f"The differences are {d0} and {2 * d0}, which differ; the ratios are "
        f"{Fraction(a0 + d0, a0)} and {Fraction(a0 + 3 * d0, a0 + d0)}, which also differ.",
        "Check the differences first, then the ratios, rather than assuming.",
        "The first two terms being in AP does not make three terms an AP.",
    )

    # ---- 24. sum of an AP with a fractional difference ------------------- #
    dd = Fraction(1, 2)
    a_frac = 2 if paper == 1 else 3
    n_frac = 10 if paper == 1 else 12
    sum_frac = Fraction(n_frac * (2 * a_frac + (n_frac - 1) * dd), 2)
    b.mcq(
        f"A machine's hourly waste starts at {a_frac} hundred grams and climbs by half a hundred "
        f"gram an hour, giving the readings {a_frac}, {a_frac + dd}, {a_frac + 2 * dd}, and so on. The "
        f"plant manager needs the total waste over the first {n_frac} hours. What is the sum of "
        f"those terms?",
        sum_frac,
        pick(sum_frac, sum_frac + n_frac, a_frac * n_frac, sum_frac - n_frac),
        "The AP sum formula handles fractional differences without change.",
        f"The last term is {a_frac + (n_frac - 1) * dd}, so the sum is {n_frac} x "
        f"({a_frac} + {a_frac + (n_frac - 1) * dd})/2 = {sum_frac}.",
        "Average the ends and multiply by the count; fractions do not change the method.",
        f"Multiplying the first term by the count gives {a_frac * n_frac}, which ignores the growth.",
    )

    # ---- 25. counting multiples ------------------------------------------ #
    mult = 7
    upper = mult * n0
    b.mcq(
        f"A printer is set to stamp only the page numbers that are multiples of {mult}, and the run "
        f"goes from page {mult} to page {upper} inclusive. The operator must know how many stamps "
        f"the toner will have to make. How many multiples of {mult} are there in that range?",
        n0,
        pick(n0, n0 + 1, n0 - 1, mult, n0 + 3),
        "The multiples form an AP with difference equal to the multiplier; count how many fit.",
        f"{upper}/{mult} = {n0}, and the division counts them because they start at {mult}.",
        "Divide the upper bound by the multiplier and add one if zero is included - here it is not.",
        f"{mult} is the step size, not the count.",
    )

    # ------------------------------------------------------------------ #
    # short answers
    # ------------------------------------------------------------------ #
    b.sa(
        f"A courier's route times form an arithmetic progression: the leg numbered {n0 + 2} takes "
        f"{a0 + (n0 + 1) * d0} minutes and the leg numbered {n0 - 1} takes {a0 + (n0 - 2) * d0}. The "
        f"dispatcher needs the per-leg step to rebuild the whole schedule. What is its common "
        f"difference?",
        Fraction((a0 + (n0 + 1) * d0) - (a0 + (n0 - 2) * d0), 3),
        "Between two terms the value difference is the number of steps times the common difference.",
        f"({a0 + (n0 + 1) * d0} - {a0 + (n0 - 2) * d0})/3 = {Fraction((a0 + (n0 + 1) * d0) - (a0 + (n0 - 2) * d0), 3)}.",
        "Subtract the term numbers to get the number of steps, then divide.",
        "Using the value difference directly ignores that three steps separate the terms.",
    )
    b.sa(
        f"A farmer plants {g0} hundred saplings in the first year and raises the planting by a "
        f"factor of {r0} every year after, so the yearly totals form a geometric progression. The "
        f"grant claim needs the total planted over the first {n0} years. What is the sum of those "
        f"{n0} terms?",
        Fraction(g0 * (r0 ** n0 - 1), r0 - 1),
        "The sum of a finite GP is the first term times (r^n - 1)/(r - 1).",
        f"{g0} x ({r0 ** n0} - 1)/({r0} - 1) = {Fraction(g0 * (r0 ** n0 - 1), r0 - 1)}.",
        "Use the formula rather than adding the terms one at a time.",
        "Using r^(n-1) instead of r^n gives the sum of the first n - 1 terms.",
    )
    b.sa(
        f"A theatre numbers its odd rows 1, 3, 5 and so on, and each odd row carries that many seats, "
        f"up to the first {n0} odd numbers. The booking desk needs the seat total of those rows. What "
        f"is the sum of the first {n0} odd numbers?",
        n0 * n0,
        "The sum of the first n odd numbers is n squared.",
        f"{n0}^2 = {n0 * n0}.",
        "Count the odd numbers, not their values: the answer is the square of the count.",
        f"The sum of the first {n0} even numbers would be {n0 * (n0 + 1)} instead.",
    )
    b.sa(
        f"A pendulum's swings shorten geometrically, and the total distance it travels before "
        f"stopping is {2 * inf} centimetres from a first swing of {inf} centimetres. The physics "
        f"teacher has to quote the ratio between successive swings. What is the common ratio?",
        Fraction(1, 2),
        "The infinite sum is a/(1 - r), so the ratio follows from the sum and the first term.",
        f"{inf}/(1 - r) = {2 * inf} gives 1 - r = 1/2, so r = 1/2.",
        "Rearrange a/(1 - r) for r rather than guessing.",
        "A ratio of 2 would make the series diverge.",
    )
    b.sa(
        f"A welder's output starts at {a0} hundred joints in the first week and rises by {d0} "
        f"hundred a week, so successive weeks give {a0}, {a0 + d0}, {a0 + 2 * d0}, and so on. The "
        f"supervisor has been set a target of {S} hundred joints and must report the first week by "
        f"which the running total clears it. How many terms are needed before the sum first exceeds "
        f"{S}?",
        n0 + 1,
        "Solve the sum formula as an inequality in n, then take the first integer that clears it.",
        f"The sum of the first {n0} terms is exactly {S}, so {n0} terms only reach the target; the first "
        f"count whose sum is strictly above it is {n0 + 1}.",
        "Compute the sum for successive n rather than inverting the quadratic by hand.",
        "Stopping at the n whose sum equals the target leaves the inequality unsatisfied.",
    )

    return b.items, b


def mock01():
    return build(1)


def mock02():
    return build(2)
