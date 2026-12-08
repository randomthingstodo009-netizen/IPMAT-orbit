"""Functions - two 30-item mocks.

Functions are the part of Indore QA that rewards *reading* a definition rather
than computing with it: a composition that has to be built in the right order,
an inverse that only exists on a restricted domain, the parity of an expression,
and a nesting like f(f(x)) where the whole point is that the outer f eats the
answer to the inner one.

The set this replaces cycled "if f(x) = 2x + 3, find f(5)" - a substitution, not
a functions question. Nothing here can be answered by substituting one number
into one formula: every item needs either a definition to be read, a domain to
be respected, or two functions to be combined.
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
        f"If f(x) = {a}x + {c} and g(x) = x^2, what is f(g(3))?",
        a * 9 + c,
        pick(a * 9 + c, (a * 3 + c) ** 2, a * 3 + c, 9 + c, a * 9, 9 * c),
        "f(g(3)) means g first, then f applied to the result.",
        f"g(3) = 9, then f(9) = {a} x 9 + {c} = {a * 9 + c}.",
        "Right-to-left: the inner function acts first.",
        f"{(a * 3 + c) ** 2} is g(f(3)), which is a different composition.",
    )

    # ---- 2. the other order ---------------------------------------------- #
    b.mcq(
        f"If f(x) = {a}x + {c} and g(x) = x^2, what is g(f(3))?",
        (a * 3 + c) ** 2,
        pick((a * 3 + c) ** 2, a * 9 + c, a * 3 + c, a * (9 + c), 3 * (a + c)),
        "g(f(3)) applies f first, then squares the result.",
        f"f(3) = {a * 3 + c}, then g of that is {(a * 3 + c) ** 2}.",
        "Left function outermost: f acts first here.",
        f"{a * 9 + c} is the reverse composition f(g(3)).",
    )

    # ---- 3-4. inverse on a restricted domain ----------------------------- #
    b.mcq(
        f"If f(x) = {a}x + {c}, what is f inverse of {a * 5 + c}?",
        5,
        pick(5, a * 5 + c, 5 + c, a * 5, 5 - c),
        "The inverse undoes the function: subtract the constant, then divide by the coefficient.",
        f"Solving y = {a}x + {c} for x gives x = (y - {c})/{a}; at y = {a * 5 + c}, x = 5.",
        "Undo the operations in reverse order.",
        f"{a * 5 + c} is the input, not the output - the inverse question swaps them.",
    )
    b.mcq(
        f"If f(x) = x^2 for x >= 0, what is f inverse of {u}?",
        int(u ** 0.5) if int(u) == int(u ** 0.5) ** 2 else None,
        pick(int(u ** 0.5), u, u // 2, -int(u ** 0.5), u * u, int(u ** 0.5) + 1),
        "A square has two roots, but the stated domain keeps the non-negative one.",
        f"f inverse of {u} is the non-negative number whose square is {u}, which is {int(u ** 0.5)}.",
        "Restating the domain is what makes the inverse a function.",
        f"The negative root is the other solution of the equation, excluded by the domain.",
    )

    # ---- 5. f(f(x)) ------------------------------------------------------- #
    b.mcq(
        f"If f(x) = {a}x + {c}, what is f(f(1))?",
        a * (a + c) + c,
        pick(a * (a + c) + c, a * 1 + c, (a + c) ** 2, a * 1 + 2 * c, a * a + c),
        "Nest the function: evaluate the inner one, then feed it back in.",
        f"f(1) = {a + c}, then f({a + c}) = {a} x {a + c} + {c} = {a * (a + c) + c}.",
        "One evaluation, then another; do not square the outer formula.",
        f"{a + c} is f(1), not f(f(1)).",
    )

    # ---- 6. parity -------------------------------------------------------- #
    b.mcq(
        f"If f(x) = x^3 + {3 + paper} x, then f is",
        "odd",
        ["even", "neither even nor odd", "both even and odd"],
        "An odd function satisfies f(-x) = -f(x); an even one satisfies f(-x) = f(x).",
        "f(-x) = -x^3 - 3x = -f(x), so the function is odd.",
        "Only odd powers with no constant term give an odd function.",
        "A function with no even powers is not automatically even - check f(-x) directly.",
    )

    # ---- 7. an even function --------------------------------------------- #
    b.mcq(
        f"If f(x) = x^4 - {t}x^2 + {u}, then f(-x) - f(x) equals",
        0,
        pick(0, 2 * f_val(t, u), t, u),
        "Only even powers appear, so the function takes the same value at x and -x.",
        "f(-x) = f(x) for every x, so the difference is zero.",
        "Even powers are insensitive to the sign of the input.",
        "A nonzero answer would mean an odd power is present, and there is none.",
    )

    # ---- 8. domain of a square root -------------------------------------- #
    b.mcq(
        f"What is the domain of f(x) = sqrt(x - {t + 3})?",
        f"x >= {t + 3}",
        [f"x > {t + 3}", f"x <= {t + 3}", "all real x"],
        "A square root needs a non-negative argument, and zero is allowed.",
        f"x - {t + 3} >= 0, so x >= {t + 3}.",
        "Non-negative, not positive: zero has a square root.",
        f"x > {t + 3} excludes the endpoint, where the root is exactly zero.",
    )

    # ---- 9. domain of a reciprocal --------------------------------------- #
    b.mcq(
        f"What is the domain of f(x) = 1/(x - {u})?",
        f"all real x except {u}",
        ["all real x", f"x > {u}", f"x >= {u}"],
        "A denominator cannot be zero, so the single excluded value is the one that makes it so.",
        f"x - {u} is zero at x = {u}, so that one point is excluded and nothing else.",
        "A reciprocal excludes a point, not an interval.",
        f"x > {u} discards half the line, which the function happily accepts.",
    )

    # ---- 10. range of a quadratic ---------------------------------------- #
    b.mcq(
        f"What is the range of f(x) = x^2 - {2 * a}x + {a * a + c}?",
        f"y >= {c}",
        [f"y >= {a * a + c}", f"all real y", f"y > {c}"],
        "Completing the square shows the smallest value directly.",
        f"f(x) = (x - {a})^2 + {c}, whose smallest value is {c}, so the range is y >= {c}.",
        "Complete the square; the vertex value is the floor.",
        "The constant term of the original expression is not the minimum.",
    )

    # ---- 11. injective condition ----------------------------------------- #
    b.mcq(
        f"For what value of k is f(x) = {a}x + k a one-to-one function from the reals to the reals?",
        "every real k",
        ["only k = 0", "no value of k", "only k > 0"],
        "A linear function with a nonzero slope is one-to-one for every constant term.",
        f"The slope is {a}, which is nonzero, so the line never repeats a value whatever k is.",
        "One-to-one is about the slope, not the intercept.",
        "Setting k = 0 restricts the case for no reason.",
    )

    # ---- 12-13. composition formulas ------------------------------------- #
    b.mcq(
        f"If f(x) = {a}x + {c} and g(x) = x - {c}, what is f(g(x))?",
        f"{a}x - {a * c} + {c}",
        pick(f"{a}x - {a * c} + {c}", f"{a}x + {c}", f"{a}x - {c}", f"{a}x - {a * c} - {c}"),
        "Substitute the whole expression for g(x) into f, then simplify.",
        f"f(g(x)) = {a}(x - {c}) + {c} = {a}x - {a * c} + {c}.",
        "Substitute first and simplify afterwards; the two constants do not cancel unless the numbers say so.",
        f"{a}x + {c} forgets to distribute the coefficient over the inner subtraction.",
    )
    b.mcq(
        f"If f(x) = x^2 and g(x) = {a}x + {c}, what is f(g(x))?",
        f"({a}x + {c})^2",
        [f"{a}x^2 + {c}", f"{a ** 2}x^2 + {c ** 2}", f"{a}x + {c}"],
        "Composing squares the entire inner expression.",
        f"f(g(x)) = ({a}x + {c})^2, which expands to {a * a}x^2 + {2 * a * c}x + {c * c}.",
        "Keep the bracket; the coefficient is inside the square.",
        f"{a ** 2}x^2 + {c ** 2} drops the cross term, which is not zero here.",
    )

    # ---- 14. evaluating a piecewise definition --------------------------- #
    b.mcq(
        f"A function is defined by f(x) = {a}x for x < 0 and f(x) = x + {c} for x >= 0. What is f(-2) + f(2)?",
        -2 * a + 2 + c,
        pick(-2 * a + 2 + c, 2 * a + 2 + c, -2 * a + c + 2, c + 2, 2 * a + 2, -2 * a),
        "Each value is fed to the branch whose condition it satisfies.",
        f"f(-2) = {a} x (-2) = {-2 * a}, using the first branch; f(2) = 2 + {c} = {2 + c}, using the second. "
        f"The sum is {-2 * a + 2 + c}.",
        "Check the condition before choosing the branch.",
        f"Using the first branch for both values ignores the definition at x = 2.",
    )

    # ---- 15. composition of a self-inverse ------------------------------- #
    b.mcq(
        f"If f(x) = {3 + paper} - x, what is f(f(x))?",
        "x",
        ["0", f"{3} - x", f"{3} + x"],
        "A function of this form is its own inverse, so composing it with itself returns the input.",
        f"f(f(x)) = {3} - ({3} - x) = x.",
        "Substitute and simplify; the constants cancel.",
        "Stopping at the inner value leaves the composition unfinished.",
    )

    # ---- 16. f(x + 1) from f(x) ------------------------------------------ #
    b.mcq(
        f"If f(x) = x^2 - {t}x, what is f(x + 1) - f(x)?",
        f"2x + 1 - {t}",
        [f"2x - {t}", f"2x + 1", f"1"],
        "Expand f(x + 1) and subtract; the x^2 terms cancel.",
        f"f(x + 1) = (x + 1)^2 - {t}(x + 1) = x^2 + 2x + 1 - {t}x - {t}, and subtracting f(x) leaves 2x + 1 - {t}.",
        "The difference of a quadratic at consecutive points is linear.",
        "Dropping the constant of the expansion loses the 1.",
    )

    # ---- 17. finding f from a composition -------------------------------- #
    b.mcq(
        f"If f(x + {c}) = x^2, what is f(0)?",
        c * c,
        pick(c * c, 0, c, 2 * c),
        "Set the argument equal to the value asked for, then solve for x.",
        f"f(0) needs x + {c} = 0, so x = -{c} and f(0) = (-{c})^2 = {c * c}.",
        "Solve for the inner input; do not substitute zero into x.",
        "Substituting x = 0 gives f(" + str(c) + "), not f(0).",
    )

    # ---- 18. greatest integer function ----------------------------------- #
    b.mcq(
        f"If [x] denotes the greatest integer not exceeding x, what is [{gf1}] + [{gf2}]?",
        gf1f + gf2f,
        pick(gf1f + gf2f, gf1f + gf2f + 1, gf1f + gf2f - 1, 0, gf1f + 1 + gf2f, gf1f * gf2f),
        "The greatest integer function rounds towards negative infinity, not towards zero.",
        f"[{gf1}] = {gf1f} and [{gf2}] = {gf2f}, so the sum is {gf1f + gf2f}.",
        "Round down in both directions; negative inputs go further from zero.",
        f"Truncating towards zero instead of down gives {gf1f + gf2f + 1}.",
    )

    # ---- 19. an inverse that needs both steps ---------------------------- #
    b.mcq(
        f"If f(x) = (x - {c})/{a}, what is f inverse of {c}?",
        a * c + c,
        pick(a * c + c, c, 0, Fraction(c, a), a * c, c + 1),
        "Inverting multiplies by the coefficient and adds the constant, in that order.",
        f"Solving y = (x - {c})/{a} gives x = {a}y + {c}; at y = {c} that is {a * c} + {c} = {a * c + c}.",
        "Undo the division, then undo the subtraction.",
        f"Returning {c} assumes f fixes that input, which it does not.",
    )

    # ---- 20. the range of a modulus -------------------------------------- #
    b.mcq(
        f"What is the range of f(x) = |x - {a}|?",
        "y >= 0",
        ["y > 0", "all real y", f"y >= {a}", f"y >= -{a}"],
        "A modulus is never negative, and it reaches zero at its centre.",
        f"The smallest value is 0 at x = {a}, and every larger value is attained.",
        "Absolute value has a floor at zero, not at the shift.",
        f"y >= {a} confuses the centre of the modulus with its minimum value.",
    )

    # ---- 21. two compositions that agree -------------------------------- #
    b.mcq(
        f"If f(x) = {a}x and g(x) = x + {c}, what is f(g(x)) - g(f(x))?",
        a * c - c,
        pick(a * c - c, 0, a * c + c, c, a * c, -c),
        "Composition order matters unless the functions commute, and these do not.",
        f"f(g(x)) = {a}(x + {c}) = {a}x + {a * c}, and g(f(x)) = {a}x + {c}, so the difference is {a * c - c}.",
        "Expand both compositions and subtract.",
        "Zero would mean the two functions commute, which is exactly what this tests.",
    )

    # ---- 22. a function defined on integers ------------------------------ #
    b.mcq(
        f"If f(n) = n + {t} for every integer n, and f(f(n)) = {3 * t + 7}, what is n?",
        t + 7,
        pick(t + 7, 3 * t + 7, t, 7),
        "Composing the function with itself applies the shift twice.",
        f"f(f(n)) = n + {2 * t}, so n = {3 * t + 7} - {2 * t} = {t + 7}.",
        "Add the shift once per composition.",
        "Subtracting a single shift instead of two is the error that gives the wrong n.",
    )

    # ---- 23. even and odd parts ------------------------------------------ #
    b.mcq(
        f"If f(x) = x^3 + {k3} x^2, then f(x) + f(-x) equals",
        f"{2 * k3}x^2",
        [f"2x^3", "0", f"2x^3 + {2 * k3}x^2"],
        "Adding f(-x) cancels the odd powers and doubles the even ones.",
        f"f(-x) = -x^3 + {k3}x^2, so the sum is {2 * k3}x^2.",
        "The symmetric sum isolates the even part of the function.",
        "The odd terms cancel, so a nonzero odd power in the answer is impossible.",
    )

    # ---- 24. a substitution that changes the domain ---------------------- #
    b.mcq(
        f"If f(x) = sqrt(x) and g(x) = {u} - x, for what values of x is f(g(x)) defined?",
        f"x <= {u}",
        [f"x >= {u}", "all real x", f"x >= 0"],
        "The inner function's output has to satisfy the outer function's domain.",
        f"g(x) = {u} - x must be non-negative, so x <= {u}.",
        "Impose the outer domain on the inner output, not on x directly.",
        f"The condition x >= 0 belongs to f alone and ignores what g produces.",
    )

    # ---- 25. counting preimages ------------------------------------------ #
    b.mcq(
        f"How many values of x satisfy x^2 - {2 * a}x + {a * a} = {c * c}?",
        2,
        [1, 0, 4],
        "A quadratic equation has two roots unless the two sides are tangent.",
        f"(x - {a})^2 = {c * c} gives x = {a} + {c} and x = {a} - {c}: two distinct solutions.",
        "Write both sides as squares and take both signs.",
        "One solution would need the right-hand side to be zero.",
    )

    # ------------------------------------------------------------------ #
    # short answers
    # ------------------------------------------------------------------ #
    b.sa(
        f"If f(x) = {a}x + {c}, what is f(f(2))?",
        a * (a * 2 + c) + c,
        "Compose the function with itself: evaluate the inner call, then feed it back.",
        f"f(2) = {a * 2 + c}, then f of that is {a * (a * 2 + c) + c}.",
        "Two evaluations, not one.",
        f"{a * 2 + c} is f(2) alone.",
    )
    b.sa(
        f"If f(x) = {a}x + {c}, for what value of x is f(x) = {a * 4 + c}?",
        4,
        "Solve the linear equation rather than guessing at inputs.",
        f"{a}x + {c} = {a * 4 + c} gives {a}x = {a * 4}, so x = 4.",
        "Subtract the constant, then divide by the coefficient.",
        f"Entering {a * 4 + c} confuses the output with the input.",
    )
    b.sa(
        f"What is the smallest value of f(x) = x^2 - {2 * a}x + {a * a + c}?",
        c,
        "Complete the square to read the vertex value directly.",
        f"f(x) = (x - {a})^2 + {c}, whose smallest value is {c}.",
        "The vertex value is the constant left after completing the square.",
        "The constant term of the original expression is not the minimum.",
    )
    b.sa(
        f"If f(x) = x^2 for x >= 0 and g(x) = x + {c}, what is f(g(-{c}))?",
        0,
        "Evaluate the inner function first, then apply the outer one.",
        f"g(-{c}) = 0, and f(0) = 0.",
        "Inner first, and note that zero is inside the stated domain.",
        f"{c * c} is f evaluated at the shift rather than at g's output.",
    )
    b.sa(
        f"If f(x) = {t} - x, what is f(f({t}))?",
        t,
        "This function is its own inverse, so composing it twice returns the input.",
        f"f({t}) = 0, then f(0) = {t}.",
        "Substitute and simplify; the constants cancel.",
        "Returning zero stops after the inner evaluation.",
    )

    return b.items, b


def f_val(t, u):
    return u - t


def mock01():
    return build(1)


def mock02():
    return build(2)
