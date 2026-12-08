"""The two ten-question drill sets: Algebra & Functions, and Modern Maths.

These are the short sets at the top of their areas, and they were the worst of
the 27. Nine of the ten Algebra items were the same generated template - "three
positive integers P, Q and R satisfy P : Q = a : b, Q : R = c : d, P is at
least ..., P + Q + R is a multiple of ..." - with different numbers, and the
Modern Maths set was the same template again with urns instead of integers. The
template itself is fine; 175 items in the bank use it. Using it nine times in a
ten-item shelf is not.

So these sets become what a drill is actually for: ten different skills, all
short, all answerable in under a minute, each one a shape the full papers use.

The Algebra drill covers the four topics the full papers cover - linear
systems, quadratics, sequences - plus the ratio manipulation and the matrix
question that were the only genuinely varied items in the original.

The Modern Maths drill covers what "modern maths" means in the Indore syllabus:
permutations and combinations, probability, set inclusion-exclusion, matrices,
and the binomial term the original set already had.
"""
from __future__ import annotations

from fractions import Fraction
from math import comb, factorial

from kit import Builder, pick

DRILL = 10

# verify.py's default is a 30-item paper with five short answers; a drill is
# ten multiple-choice items, and this is how the module says so.
EXPECT = (DRILL, 0)


def build_algebra():
    b = Builder("alg-drill", "Algebra & Functions", seed=3300, sa_style="q")
    # A ten-item set has no room for a separate short-answer block, so the
    # builder's record() - which wants five short answers in thirty - is not
    # used here. These are ten multiple-choice items.
    #
    # Ten different skills, one item each, and every stem states the job the
    # number is for. A drill is allowed to be short; it is not allowed to be a
    # lookup, so each stem still fixes a situation, gives the data and asks for
    # a derived quantity - the same shape as the paper, in fewer words.
    a1, b1, c1, a2, b2, c2 = 4, 7, 47, 3, 5, 34
    det = a1 * b2 - b1 * a2
    x = Fraction(c1 * b2 - b1 * c2, det)
    y = Fraction(a1 * c2 - c1 * a2, det)

    # ---- 1. linear system ------------------------------------------------ #
    b.mcq(
        f"A workshop bills {a1}x + {b1}y = {c1} for one job and {a2}x + {b2}y = {c2} for a second, "
        f"where x is the charge per hour and y the charge per part, both in hundreds of rupees. "
        f"The owner needs the product xy for a variance note. What is xy?",
        x * y,
        pick(x * y, x + y, Fraction(x, y), x - y),
        "Solve the system once, then answer whatever the question asks - here the product.",
        f"Elimination gives x = {x} and y = {y}, so xy = {x * y}.",
        "With a determinant of this size the values are small integers, so solve rather than estimate.",
        "Reporting x + y answers the sum, which is the more familiar question.",
    )

    # ---- 2. ratio chain -------------------------------------------------- #
    p, q = 5, 7
    r = 4
    b.mcq(
        f"A paint mixer fixes the pigments P and Q in the ratio P : Q = {p} : {q}, and a second "
        f"note gives Q : R = {q} : {r} for the third pigment. The batch sheet needs the direct "
        f"ratio P : R so the recipe can be scaled. What is P : R?",
        f"{p} : {r}",
        [f"{p} : {q}", f"{q} : {r}", f"{p * q} : {r * q}"],
        "Chain the ratios through the shared middle term; Q already matches in both.",
        f"P : Q = {p} : {q} and Q : R = {q} : {r}, so P : R = {p} : {r}.",
        "When the middle term already agrees, read the two outer terms off directly.",
        "Multiplying the ratios is right in general but double-counts Q when it already cancels.",
    )

    # ---- 3. quadratic roots ---------------------------------------------- #
    s_, p_ = 11, 24
    b.mcq(
        f"A range table lists two launch angles a and b, in degrees, as the roots of "
        f"x^2 - {s_}x + {p_} = 0. The officer needs the sum of their squares to complete the "
        f"firing note. What is a^2 + b^2?",
        s_ * s_ - 2 * p_,
        pick(s_ * s_ - 2 * p_, s_ * s_, (s_ - 8) ** 2, 2 * p_),
        "a^2 + b^2 = (a + b)^2 - 2ab, and Vieta supplies both.",
        f"a + b = {s_} and ab = {p_}, so a^2 + b^2 = {s_ * s_} - {2 * p_} = {s_ * s_ - 2 * p_}.",
        "Sum and product only; the roots are 3 and 8 but they are not needed.",
        "Squaring the sum alone overcounts by 2ab.",
    )

    # ---- 4. matrix rank -------------------------------------------------- #
    b.mcq(
        "A quality sheet records three test vectors whose rows are all multiples of the first row "
        "(1, 2, 3). Only independent rows carry information, so the analyst has to state the rank "
        "of that 3 x 3 matrix. What is the rank?",
        1,
        pick(1, 2, 3, 0),
        "The rank is the number of linearly independent rows.",
        "Every row is a scalar multiple of (1, 2, 3), so there is one independent row and the rank is 1.",
        "Rows that are multiples carry no new information, however many of them there are.",
        "Rank 3 would need three independent rows, and none of the others adds anything.",
    )

    # ---- 5. matrix power ------------------------------------------------- #
    n_pow = 14
    b.mcq(
        f"A transmission matrix A is 2 x 2 with a(1,2) = 3 and every other entry zero. The service "
        f"manual quotes the a(1,2) entry of (I + A)^{n_pow}, so the technician has to work it out "
        f"before signing the sheet. What is that entry?",
        3 * n_pow,
        pick(3 * n_pow, 3 ** n_pow, n_pow, 2 * n_pow),
        "A nilpotent matrix squares to zero, so the binomial expansion stops after the linear term.",
        f"(I + A)^{n_pow} = I + {n_pow}A, because every higher power of A vanishes. The entry is "
        f"{n_pow} x 3 = {3 * n_pow}.",
        "Check A^2 first: if it is zero, the expansion is just two terms.",
        f"{3 ** n_pow} assumes the power applies to the entry, which is not how matrix powers work.",
    )

    # ---- 6. AP sum ------------------------------------------------------- #
    n_ap, d_ap = 12, 5
    start = 4
    last = start + (n_ap - 1) * d_ap
    b.mcq(
        f"A savings scheme opens with a deposit of {start} hundred rupees, and every later deposit "
        f"rises by {d_ap} hundred rupees on the one before. The bank needs the total of the first "
        f"{n_ap} deposits, in hundreds. What is that total?",
        Fraction(n_ap * (start + last), 2),
        pick(Fraction(n_ap * (start + last), 2), last, start * n_ap, n_ap * d_ap),
        "Sum is the count times the average of the first and last terms.",
        f"The last term is {last}, so the sum is {n_ap} x ({start} + {last})/2 = "
        f"{Fraction(n_ap * (start + last), 2)}.",
        "Average the ends and multiply by the count.",
        f"Multiplying the first term by the count gives {start * n_ap}, which ignores the growth.",
    )

    # ---- 7. inequalities -------------------------------------------------- #
    # A situation rather than a bare quadratic: the drill keeps the same skill
    # as the inequalities set, at the register the paper uses.
    k_ = 6
    b.mcq(
        f"A courier firm pays each rider a fixed {2 * k_} hundred rupees a month and then loses 4 "
        f"hundred rupees for every hour a rider stands idle. The rider's monthly take, in hundreds, "
        f"is h^2 - {2 * k_}h + {k_ * k_ - 4} after h idle hours. For how many whole-number values of "
        f"h is that take negative?",
        3,
        pick(3, 4, 5, 2),
        "The take is a monic quadratic, so it is negative strictly between its two roots.",
        f"The expression factors as (h - {k_ + 2})(h - {k_ - 2}), so it is negative for {k_ - 2} < h < "
        f"{k_ + 2}. The whole numbers there are {k_ - 1}, {k_} and {k_ + 1}: three of them.",
        "Factor, then count only the hours strictly inside the interval.",
        "Including the roots adds two, and at them the take is exactly zero rather than negative.",
    )

    # ---- 8. logarithm ---------------------------------------------------- #
    b.mcq(
        "A two-stage amplifier is rated at log base 2 of 8 in the first stage and log base 2 of 4 in "
        "the second, both against the same base. The chain's combined gain is the sum of the two "
        "logarithms. What is log base 2 of 8 plus log base 2 of 4?",
        5,
        pick(5, 32, 12, 6),
        "Same base, so the logarithms add by multiplying the arguments.",
        "log base 2 of 8 is 3 and log base 2 of 4 is 2, so the sum is 5.",
        "Read each logarithm off as an exponent, then add.",
        "Multiplying the arguments gives 32, which is the value the sum of logs describes, not the sum itself.",
    )

    # ---- 9. functions ---------------------------------------------------- #
    b.mcq(
        "A pricing rule f(x) = 2x + 1 is applied to the discount step g(x) = x^2, so the clerk works "
        "out f of g of 2 for every order over the monthly quota. What is f(g(2))?",
        9,
        pick(9, 25, 5, 4),
        "Composition is right to left: g acts first.",
        "g(2) = 4, then f(4) = 9.",
        "Inner function first.",
        "25 is g(f(2)), which is the other order.",
    )

    # ---- 10. discriminant condition -------------------------------------- #
    b.mcq(
        "A plant's cost curve is x^2 - 6x + c, in lakhs, for a batch size x. The works manager wants "
        "the one value of c at which the curve just touches the axis, leaving a repeated root. "
        "What is c?",
        9,
        pick(9, 6, 3, 36),
        "Exactly one real root means the discriminant is zero.",
        "36 - 4c = 0, so c = 9.",
        "Halve the middle coefficient and square it.",
        "3 is half the coefficient, which is the root itself once c = 9, not the value of c.",
    )

    return b.items, b


def build_modern():
    b = Builder("mdr-drill", "Modern Maths", seed=3301, sa_style="q")

    # ---- 1. permutations ------------------------------------------------ #
    b.mcq(
        "A hotel has 5 numbered rooms and 5 guests to place, one per room. The receptionist needs "
        "the number of distinct ways the guests can be assigned to rooms before printing the "
        "allocation sheet. In how many ways can 5 people be seated in 5 numbered chairs?",
        factorial(5),
        pick(factorial(5), 5 * 5, comb(5, 2), factorial(4)),
        "Distinct people in distinct chairs is a permutation: n! for n people.",
        "5! = 120.",
        "Multiply down from 5: 5 x 4 x 3 x 2 x 1.",
        "5 squared treats each chair as an independent choice, which double-counts.",
    )

    # ---- 2. combinations ------------------------------------------------ #
    b.mcq(
        "A firm must send 3 of its 7 auditors to a client site, and which three are chosen matters "
        "but the order they are listed in does not. The staffing log needs the number of possible "
        "teams. A committee of 3 is chosen from 7 people; in how many ways can it be chosen?",
        comb(7, 3),
        pick(comb(7, 3), 7 * 6 * 5, comb(7, 2), factorial(3)),
        "A committee has no internal order, so this is a combination.",
        f"7 choose 3 = 7 x 6 x 5 / 6 = {comb(7, 3)}.",
        "Divide by 3! to remove the orderings the committee does not have.",
        "7 x 6 x 5 counts every committee six times, once per ordering.",
    )

    # ---- 3. probability, without replacement ---------------------------- #
    b.mcq(
        "A dealer draws two cards one after another from a standard 52-card deck and does not put "
        "the first back. The buyer wants the chance that both cards are aces before agreeing a "
        "price. Two cards are drawn one after another from a standard 52-card deck without "
        "replacement; what is the probability that both are aces?",
        "4/52 x 3/51",
        ["4/52 x 4/51", "4/52 x 1/51", "4/52 x 4/52"],
        "The second draw happens with one ace and one card already gone.",
        "The first card is an ace with probability 4/52, and the second with 3/51.",
        "Both the numerator and the denominator shrink.",
        "Replacing the first card would keep 4/52 for the second, and that is a different question.",
    )

    # ---- 4. inclusion-exclusion ----------------------------------------- #
    b.mcq(
        "In a class of 40 students, 25 take mathematics, 20 take physics and 8 take both. The "
        "timetable office has to know how many take neither subject before it can open a third "
        "section. How many take neither?",
        40 - (25 + 20 - 8),
        pick(40 - (25 + 20 - 8), 25 + 20 - 8, 5, 2),
        "Inclusion-exclusion counts the overlap twice, so subtract it once.",
        "The union is 25 + 20 - 8 = 37, so 3 study neither.",
        "Add the two sets, subtract the overlap, then subtract from the total.",
        "37 is the number who study at least one, which is the complement of what is asked.",
    )

    # ---- 5. arrangements with repetition -------------------------------- #
    b.mcq(
        "A sign-maker has the five letters of LEVEL, each cut once, and must try every distinct "
        "ordering of them to pick a design. Two of the letters repeat, so some orderings look the "
        "same. How many distinct arrangements are there of the letters in the word LEVEL?",
        Fraction(factorial(5), factorial(2) * factorial(2)),
        pick(Fraction(factorial(5), factorial(2) * factorial(2)), factorial(5), 5 * 4 * 3, factorial(3)),
        "Dividing by the factorial of each repeat count removes the arrangements that look identical.",
        "5 letters with L twice and E twice, so 5!/(2! x 2!) = 30.",
        "Count the letters, then divide by each repeated letter's factorial.",
        "5! treats the two Ls and the two Es as distinct, counting each arrangement four times.",
    )

    # ---- 6. binomial term ----------------------------------------------- #
    b.mcq(
        "An actuary expands (x + 2)^4 to read off the cubic term's coefficient for a risk model. "
        "The x^3 term arises when the 2 is taken from exactly one bracket. In the expansion of "
        "(x + 2)^4, what is the coefficient of x^3?",
        4 * 2,
        pick(4 * 2, 4, 2 ** 4, 6),
        "The coefficient of x^3 comes from choosing the constant once from four brackets.",
        "The term is C(4,1) x x^3 x 2 = 8x^3, so the coefficient is 8.",
        "The binomial coefficient is the count of brackets and the power is the constant's exponent.",
        "16 is the constant term, which comes from choosing 2 in all four brackets.",
    )

    # ---- 7. independent events ------------------------------------------ #
    b.mcq(
        "Two fair dice are rolled at a fairground stall, and the prize is paid when the two faces "
        "add to 7. The stallholder must price the game, so the chance of a win is needed first. "
        "Two fair dice are rolled; what is the probability that the total is 7?",
        "6/36",
        ["7/36", "1/12", "6/12"],
        "Independent rolls: count the favourable pairs out of all 36.",
        "The pairs summing to 7 are (1,6), (2,5), (3,4) and their reversals: 6 of them, so 6/36.",
        "There are more pairs than the number itself because order matters.",
        "1/12 would be the answer for a single die yielding one specific value.",
    )

    # ---- 8. matrix multiplication --------------------------------------- #
    b.mcq(
        "A data analyst multiplies a 2 x 3 table by a 3 x 4 table to build a summary. Before doing "
        "the arithmetic, the spreadsheet has to be told what shape the result will take. If A is "
        "2 x 3 and B is 3 x 4, what is the order of the matrix AB?",
        "2 x 4",
        ["3 x 3", "2 x 3", "3 x 4"],
        "The product is defined when the inner dimensions agree, and its order is outer by outer.",
        "A's rows are 2 and B's columns are 4, and the shared 3 disappears, giving 2 x 4.",
        "Outer dimensions, provided the inner ones match.",
        "3 x 4 is B's own order, which the product does not inherit.",
    )

    # ---- 9. counting with a restriction ---------------------------------- #
    b.mcq(
        "A ticket printer issues three-digit numbers that use only odd digits and never repeat a "
        "digit. The operator must know how many tickets the run will contain before setting the "
        "roll. How many three-digit numbers have all digits odd and no digit repeated?",
        5 * 4 * 3,
        pick(5 * 4 * 3, 5 * 5 * 5, 5 * 4, 9 * 8 * 7),
        "Five odd digits, and each place needs one that has not been used.",
        "5 choices for the hundreds, 4 for the tens and 3 for the units: 60.",
        "Multiply down from five; the restriction removes one choice per step.",
        "With repetition allowed the answer would be 125.",
    )

    # ---- 10. probability of a complement --------------------------------- #
    b.mcq(
        "A bag holds 3 red and 5 blue counters, and a promoter draws two without replacing the "
        "first. The prize is paid if at least one counter is red, so the odds have to be set from "
        "that chance. A bag has 3 red and 5 blue balls; two are drawn without replacement. What "
        "is the probability that at least one is red?",
        "1 - (5/8 x 4/7)",
        ["3/8 x 2/7", "3/8 + 3/8", "5/8 x 4/7"],
        "'At least one' is usually fastest as one minus 'none'.",
        "The chance of no red is 5/8 x 4/7 = 20/56, so the answer is 1 - 20/56 = 36/56.",
        "Complement first whenever the question says at least one.",
        "3/8 x 2/7 is the chance that both are red, which is a different event.",
    )

    return b.items, b


SUBTITLES = {
    "drill-modern": "Permutations, probability, sets, matrices, the binomial expansion",
}


def drill_record(builder, set_id, template):
    """The practice record for a ten-item drill.

    kit.record() insists on thirty items and five short answers, which is right
    for a topic mock and wrong for a drill. A drill is the *same shape of record*
    as its eleven neighbours on the shelf - no difficulty label, no marking
    scheme, just a title, a subtitle and one section - so this keeps the existing
    record and swaps only the question order. Inventing the missing fields would
    give these two rows a different schema from every other drill.
    """
    import copy
    rec = copy.deepcopy(template)
    rec["subtitle"] = SUBTITLES.get(set_id, rec.get("subtitle", ""))
    rec["sections"][0]["questionIds"] = [i["id"] for i in builder.items]
    rec["sections"][0]["count"] = len(rec["sections"][0]["questionIds"])
    rec["questionCount"] = len(rec["sections"][0]["questionIds"])
    return rec


def mock_algebra():
    return build_algebra()


def mock01():
    return build_algebra()


def mock02():
    return build_modern()


def mock_modern():
    return build_modern()
