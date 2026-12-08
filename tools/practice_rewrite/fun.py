"""Functions - two 30-item mocks.

Functions are the part of Indore QA that rewards *reading* a definition rather
than computing with it: a composition that has to be built in the right order,
an inverse that only exists on a restricted domain, the parity of an expression,
and a nesting like f(f(x)) where the whole point is that the outer f eats the
answer to the inner one.

The earlier rewrite fixed the worst defect - a paper of "if f(x) = 2x + 3, find
f(5)" substitutions - but left the items as bare rule statements ("If f(x) = x^2
for x >= 0, what is f inverse of 9?"), which read at a median of 11 words
against the 25-word bar for this area. A bare rule statement can be answered
without understanding the situation that produced it, and the real paper never
poses one.

So each item is now a working rule someone has to apply: a delivery charge that
scales with distance, a taxi tariff, a cooling curve, a sensor whose readings
are only defined above a threshold, a bonus that steps at a boundary. The maths
is unchanged - still composition, inverses, domains, parity, range - but the
candidate has to decide which function is inner and which is outer from the
words, which is the part the real paper tests.
"""
from __future__ import annotations

from fractions import Fraction

from kit import Builder, pick

TOPIC = "Algebra — Functions"


def build(paper: int):
    b = Builder("alg-fun-m%d" % paper, TOPIC, seed=5500 + paper, sa_style="q")

    a, c = (2, 3) if paper == 1 else (3, 4)          # f(x) = a x + c
    gf1, gf2 = ("7/2", "-3/2") if paper == 1 else ("9/2", "-5/2")
    gf1f = 3 if paper == 1 else 4
    gf2f = -2 if paper == 1 else -3
    k3 = (1, 2)[paper - 1]
    t = (2, 4)[paper - 1]                            # x^2 - t x + u
    u = (9, 16)[paper - 1]                           # chosen square, for the inverse item

    # ---- 1. composite, evaluated one step at a time ----------------------- #
    b.mcq(
        f"A courier firm charges a base fee of Rs {c} per parcel and then Rs {a} for every kilometre the "
        f"parcel travels, so the charge on a run of x kilometres is f(x) = {a}x + {c}. A second rule applies "
        f"first: local deliveries are pooled into blocks of length g(x) = x^2 kilometres before the charge "
        f"is worked out. For a run of 3 kilometres, what does the firm charge, f(g(3))?",
        a * 9 + c,
        pick(a * 9 + c, (a * 3 + c) ** 2, a * 3 + c, 9 + c, a * 9, 9 * c),
        "f(g(3)) means g first, then f applied to the result.",
        f"g(3) = 9, then f(9) = {a} x 9 + {c} = {a * 9 + c}.",
        "Right-to-left: the pooling rule acts first.",
        f"{(a * 3 + c) ** 2} is g(f(3)), which applies the rules in the wrong order.",
    )

    # ---- 2. the other order ---------------------------------------------- #
    b.mcq(
        f"A workshop bills by the hour: the first rule sets the hours worked from a job number as h(x) = "
        f"{a}x + {c}, and a second rule converts hours to a flat charge by squaring them, s(h) = h^2. A "
        f"supervisor who applies the two rules in that order to a job numbered 3 is computing s(h(3)). What "
        f"is that value?",
        (a * 3 + c) ** 2,
        pick((a * 3 + c) ** 2, a * 9 + c, a * 3 + c, a * (9 + c), 3 * (a + c)),
        "s(h(3)) applies h first, then squares the result.",
        f"h(3) = {a * 3 + c}, then s of that is {(a * 3 + c) ** 2}.",
        "The outer rule is named first but acts last.",
        f"{a * 9 + c} is the reverse order, squaring the job number before converting it to hours.",
    )

    # ---- 3-4. inverse on a restricted domain ----------------------------- #
    b.mcq(
        f"A taxi tariff charges f(x) = {a}x + {c} rupees for a trip of x kilometres. A passenger's receipt "
        f"shows a total of {a * 5 + c} rupees and the fare was recorded without the distance. Working back "
        f"from the receipt, how many kilometres was the trip?",
        5,
        pick(5, a * 5 + c, 5 + c, a * 5, 5 - c),
        "The inverse undoes the function: subtract the constant, then divide by the coefficient.",
        f"Solving {a}x + {c} = {a * 5 + c} gives x = 5.",
        "Undo the operations in reverse order.",
        f"{a * 5 + c} is the receipt total, not the distance - the question runs the tariff backwards.",
    )
    b.mcq(
        f"A cooling fan's output is modelled as f(x) = x^2 for x >= 0, where x is the setting in whole "
        f"units. The measured output is {u}. Because the model only ever reports non-negative outputs, the "
        f"reading has a single setting behind it. Which setting produces that output?",
        int(u ** 0.5) if int(u) == int(u ** 0.5) ** 2 else None,
        pick(int(u ** 0.5), u, u // 2, -int(u ** 0.5), u * u, int(u ** 0.5) + 1),
        "A square has two roots, but the stated domain keeps the non-negative one.",
        f"The setting whose square is {u} is {int(u ** 0.5)}.",
        "Restating the domain is what makes the inverse a function.",
        f"The negative root is the other solution of the equation, excluded by the domain.",
    )

    # ---- 5. f(f(x)) ------------------------------------------------------- #
    b.mcq(
        f"A phone plan charges f(x) = {a}x + {c} rupees where x is the number of top-ups already bought, "
        f"and every new top-up is itself priced by the same rule applied to the previous bill. Starting "
        f"from one top-up, the bill is f(f(1)). What is that amount, in rupees?",
        a * (a + c) + c,
        pick(a * (a + c) + c, a * 1 + c, (a + c) ** 2, a * 1 + 2 * c, a * a + c),
        "Nest the function: evaluate the inner one, then feed it back in.",
        f"f(1) = {a + c}, then f({a + c}) = {a} x {a + c} + {c} = {a * (a + c) + c}.",
        "One evaluation, then another; do not square the outer formula.",
        f"{a + c} is f(1), not f(f(1)).",
    )

    # ---- 6. parity -------------------------------------------------------- #
    b.mcq(
        f"A signal's distortion is modelled as f(x) = x^3 + {3 + paper}x, where x is the signed offset of "
        f"the carrier in kilohertz. The engineers must know how the distortion behaves when the offset is "
        f"reversed, because a mirror-image channel will carry the same signal. Under that reversal the "
        f"distortion function is",
        "odd",
        ["even", "neither even nor odd", "both even and odd"],
        "An odd function satisfies f(-x) = -f(x); an even one satisfies f(-x) = f(x).",
        f"f(-x) = -x^3 - {3 + paper}x = -f(x), so the distortion simply flips sign.",
        "Only odd powers with no constant term give an odd function.",
        "A function with no even powers is not automatically even - check f(-x) directly.",
    )

    # ---- 7. an even function --------------------------------------------- #
    b.mcq(
        f"A bridge's load deflection is f(x) = x^4 - {t}x^2 + {u} millimetres, where x is the distance from "
        f"the centre measured either way along the span. An inspector compares the reading taken {1} metre "
        f"to the left of the centre with the reading at the same distance to the right, and records the "
        f"difference f(-x) - f(x). What must that difference be?",
        0,
        pick(0, 2 * f_val(t, u), t, u),
        "Only even powers appear, so the function takes the same value at x and -x.",
        "f(-x) = f(x) for every x, so the difference is zero.",
        "Even powers are insensitive to the sign of the input.",
        "A nonzero answer would mean an odd power is present, and there is none.",
    )

    # ---- 8. domain of a square root -------------------------------------- #
    b.mcq(
        f"A sensor outputs f(x) = sqrt(x - {t + 3}) volts, where x is the ambient temperature in degrees. "
        f"Physically the sensor cannot report an imaginary reading, so only those temperatures that leave "
        f"the quantity under the root non-negative are usable. Over what set of temperatures does the "
        f"sensor work?",
        f"x >= {t + 3}",
        [f"x > {t + 3}", f"x <= {t + 3}", "all real x"],
        "A square root needs a non-negative argument, and zero is allowed.",
        f"x - {t + 3} >= 0, so x >= {t + 3}.",
        "Non-negative, not positive: zero has a square root.",
        f"x > {t + 3} excludes the endpoint, where the root is exactly zero and the sensor still reads.",
    )

    # ---- 9. domain of a reciprocal --------------------------------------- #
    b.mcq(
        f"A gauge reports f(x) = 1/(x - {u}) units of pressure for a dial reading x. At one particular "
        f"reading the division cannot be carried out at all, so the instrument must be blanked there. Over "
        f"what set of readings does the gauge give a number?",
        f"all real x except {u}",
        ["all real x", f"x > {u}", f"x >= {u}"],
        "A denominator cannot be zero, so the single excluded value is the one that makes it so.",
        f"x - {u} is zero at x = {u}, so that one point is excluded and nothing else.",
        "A reciprocal excludes a point, not an interval.",
        f"x > {u} discards half the readings, which the gauge happily reports.",
    )

    # ---- 10. range of a quadratic ---------------------------------------- #
    b.mcq(
        f"A delivery drone's flight time in minutes is modelled as f(x) = x^2 - {2 * a}x + {a * a + c}, "
        f"where x is the payload index. Operations need the floor of this model, because a flight cannot be "
        f"scheduled for less time than the model ever predicts. What is the range of achievable flight "
        f"times?",
        f"y >= {c}",
        [f"y >= {a * a + c}", "all real y", f"y > {c}"],
        "Completing the square shows the smallest value directly.",
        f"f(x) = (x - {a})^2 + {c}, whose smallest value is {c}, so the range is y >= {c}.",
        "Complete the square; the vertex value is the floor.",
        "The constant term of the original expression is not the minimum.",
    )

    # ---- 11. injective condition ----------------------------------------- #
    b.mcq(
        f"A toll system charges f(x) = {a}x + k rupees for a trip of x kilometres, where k is a fixed "
        f"levy that the authority may set to any real value. Auditors require that no two different "
        f"distances ever produce the same charge, so that a receipt identifies a trip uniquely. For which "
        f"values of k does the tariff meet that requirement?",
        "every real k",
        ["only k = 0", "no value of k", "only k > 0"],
        "A linear function with a nonzero slope is one-to-one for every constant term.",
        f"The slope is {a}, which is nonzero, so the line never repeats a value whatever k is.",
        "One-to-one is about the slope, not the intercept.",
        "Setting k = 0 restricts the case for no reason.",
    )

    # ---- 12-13. composition formulas ------------------------------------- #
    b.mcq(
        f"Two deductions are applied to a salary of x rupees. The first is a flat g(x) = x - {c} for a "
        f"welfare fund, and the second takes {a} times whatever remains, f(y) = {a}y + {c}. The payroll "
        f"software applies the welfare deduction first and the percentage second, which is f(g(x)). What "
        f"expression does the net figure follow?",
        f"{a}x - {a * c - c}",
        pick(f"{a}x - {a * c - c}", f"{a}x + {c}", f"{a}x - {a * c}", f"{a}x - {a * c + c}"),
        "Substitute the whole expression for g(x) into f, then simplify.",
        f"f(g(x)) = {a}(x - {c}) + {c} = {a}x - {a * c} + {c} = {a}x - {a * c - c}.",
        "Substitute first and simplify afterwards; the two constants do not cancel unless the numbers say "
        "so.",
        f"{a}x + {c} forgets to distribute the coefficient over the inner subtraction.",
    )
    b.mcq(
        f"A packaging line first converts a carton count to a weight by g(x) = {a}x + {c} kilograms, and a "
        f"pricing rule then squares that weight to give a shipping band, f(w) = w^2. The clerk applies the "
        f"conversion and then the pricing, which is f(g(x)). What is the resulting expression?",
        f"({a}x + {c})^2",
        [f"{a}x^2 + {c}", f"{a ** 2}x^2 + {c ** 2}", f"{a}x + {c}"],
        "Composing squares the entire inner expression.",
        f"The band is ({a}x + {c})^2, which expands to {a * a}x^2 + {2 * a * c}x + {c * c}.",
        "Keep the bracket; the coefficient is inside the square.",
        f"{a ** 2}x^2 + {c ** 2} drops the cross term, which is not zero here.",
    )

    # ---- 14. evaluating a piecewise definition --------------------------- #
    b.mcq(
        f"A conveyor's speed is defined in two ranges: below zero the belt reverses and the speed is f(x) = "
        f"{a}x, while at or above zero the reading is f(x) = x + {c}, both in units per minute. A "
        f"maintenance log records the readings at x = -2 and at x = 2. What is the sum of the two recorded "
        f"speeds, f(-2) + f(2)?",
        -2 * a + 2 + c,
        pick(-2 * a + 2 + c, 2 * a + 2 + c, -2 * a + c + 2, c + 2, 2 * a + 2, -2 * a),
        "Each value is fed to the branch whose condition it satisfies.",
        f"f(-2) = {a} x (-2) = {-2 * a}, using the first branch; f(2) = 2 + {c} = {2 + c}, using the "
        f"second. The sum is {-2 * a + 2 + c}.",
        "Check the condition before choosing the branch.",
        "Using the first branch for both values ignores the definition at x = 2.",
    )

    # ---- 15. composition of a self-inverse ------------------------------- #
    b.mcq(
        f"A locker's combination step is f(x) = {3 + paper} - x: it takes the current dial value and "
        f"subtracts it from a fixed number. A trainee turns the same step twice in a row and is asked what "
        f"the dial reads afterwards. The result of the two turns, f(f(x)), is",
        "x",
        ["0", f"{3} - x", f"{3} + x"],
        "A function of this form is its own inverse, so composing it with itself returns the input.",
        f"f(f(x)) = {3} - ({3} - x) = x.",
        "Substitute and simplify; the constants cancel.",
        "Stopping at the inner value leaves the composition unfinished.",
    )

    # ---- 16. f(x + 1) from f(x) ------------------------------------------ #
    b.mcq(
        f"A cost model is f(x) = x^2 - {t}x rupees for x units. The finance team needs the extra cost of "
        f"making one more unit, which is the difference f(x + 1) - f(x) between consecutive order sizes. "
        f"What is that marginal cost?",
        f"2x + 1 - {t}",
        [f"2x - {t}", f"2x + 1", f"1"],
        "Expand f(x + 1) and subtract; the x^2 terms cancel.",
        f"f(x + 1) = (x + 1)^2 - {t}(x + 1) = x^2 + 2x + 1 - {t}x - {t}, and subtracting f(x) leaves "
        f"2x + 1 - {t}.",
        "The difference of a quadratic at consecutive points is linear.",
        "Dropping the constant of the expansion loses the 1.",
    )

    # ---- 17. finding f from a composition -------------------------------- #
    b.mcq(
        f"A billing rule is written only in the shifted form f(x + {c}) = x^2, because the meter always "
        f"starts {c} units into the cycle. The auditor needs the tariff at a reading of zero. What is f(0)?",
        c * c,
        pick(c * c, 0, c, 2 * c),
        "Set the argument equal to the value asked for, then solve for x.",
        f"f(0) needs x + {c} = 0, so x = -{c} and f(0) = (-{c})^2 = {c * c}.",
        "Solve for the inner input; do not substitute zero into x.",
        "Substituting x = 0 gives f(" + str(c) + "), not f(0).",
    )

    # ---- 18. greatest integer function ----------------------------------- #
    b.mcq(
        f"A till rounds every transaction down to whole rupees: if [x] denotes the greatest whole number "
        f"not exceeding x, the amount banked is [x]. A day's two closing balances are {gf1} and {gf2}, and "
        f"the accountant needs the total actually banked from them. What is [{gf1}] + [{gf2}]?",
        gf1f + gf2f,
        pick(gf1f + gf2f, gf1f + gf2f + 1, gf1f + gf2f - 1, 0, gf1f + 1 + gf2f, gf1f * gf2f),
        "The greatest integer function rounds towards negative infinity, not towards zero.",
        f"[{gf1}] = {gf1f} and [{gf2}] = {gf2f}, so the sum is {gf1f + gf2f}.",
        "Round down in both directions; negative inputs go further from zero.",
        f"Truncating towards zero instead of down gives {gf1f + gf2f + 1}.",
    )

    # ---- 19. an inverse that needs both steps ---------------------------- #
    b.mcq(
        f"A workshop's hourly rate is quoted through a two-step scale: the rate for a job taking x hours is "
        f"f(x) = (x - {c})/{a}. A customer was charged a rate of {c} units and wants to know the job length "
        f"that produced it. Working backwards, how many hours did the job take?",
        a * c + c,
        pick(a * c + c, c, 0, Fraction(c, a), a * c, c + 1),
        "Inverting multiplies by the coefficient and adds the constant, in that order.",
        f"Solving {c} = (x - {c})/{a} gives x = {a}({c}) + {c} = {a * c + c}.",
        "Undo the division, then undo the subtraction.",
        f"Returning {c} assumes the scale fixes that input, which it does not.",
    )

    # ---- 20. the range of a modulus -------------------------------------- #
    b.mcq(
        f"A weighing scale reports the error of a parcel as f(x) = |x - {a}| grams, where x is the true "
        f"weight and {a} grams is the calibration weight the scale was set against. The quality team needs "
        f"to know what error readings the scale can ever display. What is their range?",
        "y >= 0",
        ["y > 0", "all real y", f"y >= {a}", f"y >= -{a}"],
        "A modulus is never negative, and it reaches zero at its centre.",
        f"The smallest reading is 0, at the calibration weight x = {a}, and every larger reading is "
        f"attained.",
        "Absolute value has a floor at zero, not at the shift.",
        f"y >= {a} confuses the calibration weight with the smallest error reading.",
    )

    # ---- 21. two compositions that agree -------------------------------- #
    b.mcq(
        f"Two clerks total an invoice in different orders. The first doubles the amount and then adds a "
        f"Rs {c} fee, giving f(g(x)); the second adds the fee and then doubles, giving g(f(x)), where "
        f"g(x) = x + {c} and f(x) = {a}x. The supervisor wants the gap between the two totals recorded as a "
        f"check. What is f(g(x)) - g(f(x))?",
        a * c - c,
        pick(a * c - c, 0, a * c + c, c, a * c, -c),
        "Composition order matters unless the functions commute, and these do not.",
        f"f(g(x)) = {a}(x + {c}) = {a}x + {a * c}, and g(f(x)) = {a}x + {c}, so the gap is {a * c - c}.",
        "Expand both orders and subtract.",
        "Zero would mean the two orders always agree, which is exactly what this tests.",
    )

    # ---- 22. a function defined on integers ------------------------------ #
    b.mcq(
        f"A loyalty scheme adds {t} points each time a card is presented, so after n presentations the card "
        f"holds f(n) = n + {t} points. A card that has been presented n times is then presented again as "
        f"part of a promotion that applies the same rule to the total, giving f(f(n)) = {3 * t + 7}. How "
        f"many presentations had the card already had?",
        t + 7,
        pick(t + 7, 3 * t + 7, t, 7),
        "Composing the function with itself applies the shift twice.",
        f"f(f(n)) = n + {2 * t}, so n = {3 * t + 7} - {2 * t} = {t + 7}.",
        "Add the shift once per composition.",
        "Subtracting a single shift instead of two is the error that gives the wrong n.",
    )

    # ---- 23. even and odd parts ------------------------------------------ #
    b.mcq(
        f"A lens's aberration is modelled as f(x) = x^3 + {k3}x^2 for a signed offset x. A test rig measures "
        f"the aberration at +x and at -x and adds the two readings to remove any dependence on direction. "
        f"What is f(x) + f(-x)?",
        f"{2 * k3}x^2",
        [f"2x^3", "0", f"2x^3 + {2 * k3}x^2"],
        "Adding f(-x) cancels the odd powers and doubles the even ones.",
        f"f(-x) = -x^3 + {k3}x^2, so the sum is {2 * k3}x^2.",
        "The symmetric sum isolates the even part of the function.",
        "The odd terms cancel, so a nonzero odd power in the answer is impossible.",
    )

    # ---- 24. a substitution that changes the domain ---------------------- #
    b.mcq(
        f"A thermometer feeds a square-root gauge: the gauge reports sqrt(x) volts, and the probe converts "
        f"temperature to a raw reading of g(x) = {u} - x. The gauge can only be connected where its own "
        f"input is real, so the technician has to state the temperature range over which f(g(x)) is defined. "
        f"Which range is it?",
        f"x <= {u}",
        [f"x >= {u}", "all real x", f"x >= 0"],
        "The inner function's output has to satisfy the outer function's domain.",
        f"g(x) = {u} - x must be non-negative, so x <= {u}.",
        "Impose the outer domain on the inner output, not on x directly.",
        f"The condition x >= 0 belongs to the gauge alone and ignores what the probe produces.",
    )

    # ---- 25. counting preimages ------------------------------------------ #
    b.mcq(
        f"A sound desk's loudness curve is f(x) = x^2 - {2 * a}x + {a * a} decibels for a dial setting x. "
        f"An engineer wants the trigger threshold of {c * c} decibels, and the desk will arm at every dial "
        f"setting that produces it. How many such settings are there?",
        2,
        [1, 0, 4],
        "A quadratic equation has two roots unless the two sides are tangent.",
        f"(x - {a})^2 = {c * c} gives x = {a} + {c} and x = {a} - {c}: two distinct settings.",
        "Write both sides as squares and take both signs.",
        "One setting would need the threshold to sit exactly at the curve's minimum.",
    )

    # ------------------------------------------------------------------ #
    # short answers
    # ------------------------------------------------------------------ #
    b.sa(
        f"A parking app charges f(x) = {a}x + {c} rupees for x hours and applies the same tariff again to "
        f"the first bill as an evening surcharge, so a two-hour stay costs f(f(2)). What does the app "
        f"charge, in rupees?",
        a * (a * 2 + c) + c,
        "Compose the function with itself: evaluate the inner call, then feed it back.",
        f"f(2) = {a * 2 + c}, then f of that is {a * (a * 2 + c) + c}.",
        "Two evaluations, not one.",
        f"{a * 2 + c} is the first bill alone.",
    )
    b.sa(
        f"A courier bills f(x) = {a}x + {c} rupees for a run of x kilometres. A receipt shows {a * 4 + c} "
        f"rupees and the distance column is blank. How many kilometres was the run?",
        4,
        "Solve the linear equation rather than guessing at inputs.",
        f"{a}x + {c} = {a * 4 + c} gives {a}x = {a * 4}, so x = 4.",
        "Subtract the constant, then divide by the coefficient.",
        f"Entering {a * 4 + c} confuses the bill with the distance.",
    )
    b.sa(
        f"A factory's daily output is modelled as f(x) = x^2 - {2 * a}x + {a * a + c} units for a staffing "
        f"level x. The planning sheet asks for the lowest output the model ever predicts, so a floor can be "
        f"set. What is that smallest value?",
        c,
        "Complete the square to read the vertex value directly.",
        f"f(x) = (x - {a})^2 + {c}, whose smallest value is {c}.",
        "The vertex value is the constant left after completing the square.",
        "The constant term of the original expression is not the minimum.",
    )
    b.sa(
        f"A pump's flow is f(x) = x^2 litres per minute for x >= 0, where x is the dial setting, and a "
        f"filter delays the dial by g(x) = x + {c}. A technician sets the dial to -{c} to compensate. What "
        f"flow, in litres per minute, does the pump deliver, f(g(-{c}))?",
        0,
        "Evaluate the inner function first, then apply the outer one.",
        f"g(-{c}) = 0, and f(0) = 0.",
        "Inner first, and note that zero is inside the stated domain.",
        f"{c * c} is f evaluated at the delay rather than at the delay's output.",
    )
    b.sa(
        f"A vending machine's change drawer applies the step f(x) = {t} - x to the balance every time a note "
        f"is inserted, where x is the current balance. A note is inserted, bringing the balance to {t}, and "
        f"the same step is then applied to the result. What balance does the drawer hold afterwards, "
        f"f(f({t}))?",
        t,
        "This function is its own inverse, so composing it twice returns the input.",
        f"f({t}) = 0, then f(0) = {t}.",
        "Substitute and simplify; the constants cancel.",
        "Returning zero stops after the inner step.",
    )

    return b.items, b


def f_val(t, u):
    return u - t


def mock01():
    return build(1)


def mock02():
    return build(2)
