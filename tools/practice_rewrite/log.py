"""Logarithms - two 30-item mocks.

Logarithms are 6.7% of the Indore QA census, higher than any topic except DI
and geometry, and the real items are almost never "evaluate log 8 base 2". They
are change of base, an equation that only becomes linear after taking logs, or
a count of trailing zeros - which is a logarithm question in disguise.

The set this replaces cycled "find the number of digits of N" eight times. The
shapes here are chosen so the *manipulation* differs, not the numbers: laws of
indices, change of base, solving for the base, domain restrictions, the
logarithm of a product that has to be regrouped first, and the counting
applications.
"""
from __future__ import annotations

import math
from fractions import Fraction

from kit import Builder, pick

TOPIC = "Algebra — Logarithms"


def digits_of(n: int, base: int = 10) -> int:
    """Number of digits of n in the given base."""
    d = 0
    while n > 0:
        d += 1
        n //= base
    return d


def build(paper: int):
    b = Builder("alg-log-m%d" % paper, TOPIC, seed=6500 + paper, sa_style="q")

    # Base pairs chosen so every answer is an exact integer.
    p1, p2 = (2, 3) if paper == 1 else (3, 5)      # exponents
    k = 4 + paper

    # ---- 1. product law, one step ---------------------------------------- #
    b.mcq(
        f"What is the value of log{p1 ** k} + log{p1 ** (k + 2)}? (Both logarithms are to base {p1}.)",
        k + (k + 2),
        pick(2 * k + 2, k * (k + 2), k + 2, 2 * k + 1),
        "The sum of two logarithms with the same base is the logarithm of the product.",
        f"log_{p1}{p1 ** k} = {k} and log_{p1}{p1 ** (k + 2)} = {k + 2}, so the sum is {2 * k + 2}.",
        "Add the exponents; the bases never enter the arithmetic.",
        f"Multiplying the exponents gives {k * (k + 2)}, which is the value of a power, not of a sum of logs.",
    )

    # ---- 2. difference law ------------------------------------------------ #
    b.mcq(
        f"What is the value of log{p2 ** (k + 1)} - log{p2 ** (k - 1)}? (Both to base {p2}.)",
        2,
        pick(2, 2 * k, k, 1),
        "The difference of two logarithms with the same base is the logarithm of the quotient.",
        f"The difference is log_{p2}({p2 ** (k + 1)} / {p2 ** (k - 1)}) = log_{p2}({p2 * p2}) = 2.",
        "Subtract the exponents.",
        f"{2 * k} is what you get by adding instead of subtracting.",
    )

    # ---- 3. power law with a coefficient --------------------------------- #
    b.mcq(
        f"If log_{p1}({p1 ** k}) = x, what is log_{p1}({p1 ** (2 * k)}) in terms of x?",
        f"2x",
        ["x/2", "x^2", "4x"],
        "Raising the argument to a power multiplies the logarithm.",
        f"The second argument is the square of the first, so its logarithm is 2 log_{p1}({p1 ** k}) = 2x.",
        "Squaring an argument doubles the log; it does not square the log.",
        "Squaring x confuses the two different operations.",
    )

    # ---- 4. change of base ----------------------------------------------- #
    b.mcq(
        f"What is the value of log_{p1 ** 2}({p1 ** 8})?",
        4,
        pick(4, 8, 2, 16),
        "A power in the base divides out of the logarithm.",
        f"log_{{a^2}}(a^8) = 8/2 = 4, because the base being squared halves the exponent.",
        "Exponent over base power: 8 divided by 2.",
        f"{8} is the exponent before accounting for the squared base.",
    )

    # ---- 5. product inside one log --------------------------------------- #
    b.mcq(
        f"If log 2 = a and log 5 = b, what is log {200 if paper == 1 else 500} in terms of a and b? "
        "(All logs to base 10.)",
        "a + 2" if paper == 1 else "3 - a",
        ["2a + b", "a + b", "a + 2b"],
        "500 = 5 x 100 or 1000/2, so the logarithm is b + 2, which is 3 - a because a + b = 1.",
        "log 500 = log 5 + 2 log 10 = b + 2, and with b = 1 - a this is 3 - a; the first paper's 200 "
        "is log 2 + 2 = a + 2 and equals 1 + a, so the two papers do not share an answer.",
        "Factor out the power of ten first, then substitute.",
        "Stopping at a + b drops one factor of ten.",
    )

    # ---- 6. solving an exponential equation ------------------------------ #
    eq = p1 ** 4
    b.mcq(
        f"If {p1}^x = {eq}, what is x?",
        4,
        pick(4, p1, eq, 5),
        "Write the right-hand side as a power of the same base, then compare exponents.",
        f"{eq} = {p1}^4, so x = 4.",
        "Factor the target into a power of the base rather than taking logarithms.",
        f"{eq} is the value of the power, not its exponent.",
    )

    # ---- 7. domain restriction ------------------------------------------- #
    b.mcq(
        f"For what values of x is log(x - {k}) defined?",
        f"x > {k}",
        [f"x >= {k}", f"x < {k}", f"x > 0"],
        "A logarithm's argument must be strictly positive.",
        f"x - {k} > 0, so x > {k}. The endpoint itself makes the argument zero, which is undefined.",
        "Strictly greater, not at least.",
        f"x >= {k} includes the value where the argument is zero.",
    )

    # ---- 8. domain of a quadratic argument ------------------------------- #
    a1, a2 = (2, 5) if paper == 1 else (3, 6)
    b.mcq(
        f"For what values of x is log(x^2 - {a1 + a2}x + {a1 * a2}) defined?",
        f"x < {a1} or x > {a2}",
        [f"{a1} < x < {a2}", f"x > {a1}", f"x > {a2}"],
        "The argument must be positive; a monic quadratic is positive outside its roots.",
        f"x^2 - {a1 + a2}x + {a1 * a2} = (x - {a1})(x - {a2}) > 0, which holds outside [{a1}, {a2}].",
        "Outside the roots for a positive leading coefficient.",
        "The interval between the roots makes the argument negative, so the log is undefined there.",
    )

    # ---- 9. log equation reducing to linear ------------------------------ #
    b.mcq(
        f"If log_{p1}(x + {k}) = 2, what is x?",
        p1 ** 2 - k,
        pick(p1 ** 2 - k, p1 ** 2 + k, p1 * 2 - k, p1 ** 2, k - p1 ** 2, p1 ** 2 - 2 * k),
        "Rewrite the logarithmic equation as an exponential one.",
        f"x + {k} = {p1}^2 = {p1 ** 2}, so x = {p1 ** 2 - k}.",
        "Exponentiate first, then isolate x.",
        f"Adding {k} instead of subtracting gives {p1 ** 2 + k}.",
    )

    # ---- 10. two logs equal ---------------------------------------------- #
    b.mcq(
        f"If log_{p1}(x) = log_{p1}({k}) + log_{p1}({p1}), what is x?",
        k * p1,
        pick(k * p1, k + p1, k, p1),
        "Two logs with the same base combine into the log of a product.",
        f"log_{p1}(x) = log_{p1}({k} x {p1}), so x = {k * p1}.",
        "Combine the right side into one log before comparing.",
        "Adding the arguments instead of multiplying them is the usual slip.",
    )

    # ---- 11. digits of a large number ------------------------------------ #
    b.mcq(
        f"How many digits does {10 ** (4 + paper)} x {2 ** 3} have?",
        digits_of(10 ** (4 + paper) * 2 ** 3),
        pick(digits_of(10 ** (4 + paper) * 8), 4 + paper, 4 + paper + 8, 4 + paper + 2),
        "A number is written in scientific form when its leading digits and its power of ten are separated.",
        f"{10 ** (4 + paper)} x 8 = 8 x 10^{4 + paper}, which has {digits_of(10 ** (4 + paper) * 8)} digits.",
        "The digit count is the exponent of ten plus one, as long as the leading factor is below ten.",
        "Adding the exponent to the multiplier confuses a factor with a digit count.",
    )

    # ---- 12. number of digits, general ---------------------------------- #
    b.mcq(
        f"How many digits does 2^{10 + paper} have? (Use log 2 = 0.301.)",
        int(math.floor((10 + paper) * 0.301)) + 1,
        pick(int(math.floor((10 + paper) * 0.301)) + 1,
             int(math.floor((10 + paper) * 0.301)),
             10 + paper, 10 + paper + 1),
        "The number of digits is one more than the integer part of the logarithm.",
        f"log(2^{10 + paper}) = {10 + paper} x 0.301 = {(10 + paper) * 0.301:.3f}, so the number has "
        f"{int(math.floor((10 + paper) * 0.301)) + 1} digits.",
        "Floor the logarithm, then add one.",
        "Forgetting to add one after flooring gives the wrong count by exactly one.",
    )

    # ---- 13. solving a quadratic in disguise ----------------------------- #
    b.mcq(
        f"The roots of (log x)^2 - {a1 + a2}(log x) + {a1 * a2} = 0 are p and q. What is log(pq)?",
        a1 + a2,
        pick(a1 + a2, a1 * a2, 10 ** (a1 + a2), a2 - a1),
        "A quadratic in log x solves for log x, and the roots of the quadratic are log p and log q.",
        f"log x = {a1} or {a2}, so log p + log q = {a1} + {a2} = {a1 + a2}, which is log(pq).",
        "Sum of roots of the quadratic in log x is already log(pq).",
        f"{a1 * a2} is the product of the two logs, which is log p times log q, not their sum.",
    )

    # ---- 14. reciprocal bases -------------------------------------------- #
    b.mcq(
        f"What is log base {p1} of 1/{p1 ** k}?",
        -k,
        pick(-k, k, Fraction(1, k), -1),
        "A reciprocal argument gives the negative of the logarithm.",
        f"1/{p1 ** k} = {p1}^(-{k}), so the logarithm is -{k}.",
        "Invert the sign; the magnitude is the exponent.",
        f"{k} forgets that the argument is a reciprocal.",
    )

    # ---- 15. product of logs with different bases ------------------------ #
    b.mcq(
        f"What is (log base {p1} of {p1 ** 3}) x (log base {p1 ** 3} of {p1})?",
        1,
        pick(1, 3, p1, 9, 2, 4),
        "A logarithm and the logarithm with the base and argument swapped are reciprocals.",
        f"log base {p1} of {p1 ** 3} is 3, and log base {p1 ** 3} of {p1} is 1/3, so the product is 1.",
        "Reciprocal base and argument multiply to one, whatever the numbers are.",
        f"3 is the first factor alone; the second is its reciprocal, not one.",
    )

    # ---- 16. log of a decimal -------------------------------------------- #
    b.mcq(
        f"What is log_10(0.{'001' if paper == 1 else '0001'})?",
        -3 if paper == 1 else -4,
        pick(-3 if paper == 1 else -4, 3 if paper == 1 else 4, Fraction(1, 3), -2),
        "A decimal below one has a negative logarithm, and the count of places gives its size.",
        f"0.{'001' if paper == 1 else '0001'} is 10 to the power {'-3' if paper == 1 else '-4'}, so that "
        "is the logarithm.",
        "Count the places after the decimal point and take the negative.",
        "A positive answer is impossible for an argument below one.",
    )

    # ---- 17. trailing zeros ---------------------------------------------- #
    b.mcq(
        f"How many trailing zeros does {k * 5} factorial have?",
        sum((k * 5) // (5 ** i) for i in range(1, 6)),
        pick(sum((k * 5) // (5 ** i) for i in range(1, 6)),
             (k * 5) // 5,
             (k * 5) // 10,
             sum((k * 5) // (5 ** i) for i in range(1, 6)) + 1),
        "A trailing zero is a factor of ten, so count factors of five - there are always more twos.",
        f"The count is floor({k * 5}/5) + floor({k * 5}/25) = {sum((k * 5) // (5 ** i) for i in range(1, 6))}.",
        "Divide by five, then by twenty-five, and add; stop when the power exceeds the number.",
        f"Dividing by ten counts tens, not the factors of five that make them.",
    )

    # ---- 18. inequality with a log --------------------------------------- #
    b.mcq(
        f"What is the smallest integer x satisfying log_{p1}(x) > {k}?",
        p1 ** k + 1,
        pick(p1 ** k + 1, p1 ** k, p1 * k, p1 ** k - 1),
        "Exponentiate both sides; a base above one preserves the direction.",
        f"x > {p1}^{k} = {p1 ** k}, so the smallest integer is {p1 ** k + 1}.",
        "Strict inequality, so step past the boundary.",
        f"{p1 ** k} makes the two sides equal, not greater.",
    )

    # ---- 19. a log equation with a product ------------------------------- #
    # x(x - k) = base^2 is solved exactly: for base 2 that is x^2 - 3x - 4 = 0,
    # for base 3 it is x^2 - 8x - 9 = 0. Each has one root above k, which the
    # domain condition keeps, and one negative root, which it rejects.
    k = (3, 8)[paper - 1]
    root_b = (4, 9)[paper - 1]
    root_a = root_b - k
    assert root_b > k and 0 < root_a < k, (paper, root_a, k, root_b)
    assert root_b * (root_b - k) == p1 ** 2, (root_b, k, p1 ** 2)
    b.mcq(
        f"If log_{p1}(x) + log_{p1}(x - {k}) = 2 and x > {k}, what is x?",
        root_b,
        pick(root_b, p1 ** 2, k, root_a, root_b + k, p1 ** 2 + k),
        "Combine into one logarithm, exponentiate, then solve the resulting quadratic.",
        f"log_{p1}(x(x - {k})) = 2, so x(x - {k}) = {p1 ** 2}, that is x^2 - {k}x - {p1 ** 2} = 0. "
        f"That factors as (x - {root_b})(x + {-root_a}) = 0, and x > {k} keeps only {root_b}.",
        "Combine first; the log sum becomes a product and the rest is a factorable quadratic.",
        f"The other root, -{root_a}, is negative and outside the domain.",
    )

    # ---- 20. characteristic and mantissa --------------------------------- #
    b.mcq(
        f"If log 3 = 0.4771, what is the integer part of log(3 x 10^{k})?",
        k,
        pick(k, k + 1, 0, 3 * k),
        "Multiplying by a power of ten shifts the integer part of the logarithm.",
        f"log(3 x 10^{k}) = 0.4771 + {k}, whose integer part is {k}.",
        "The fractional part rides along; only the integer part shifts.",
        "Adding one assumes the mantissa carries, which it does not here.",
    )

    # ---- 21. exponential growth ------------------------------------------ #
    b.mcq(
        f"A quantity doubles every hour. By what factor does it grow in {k} hours?",
        2 ** k,
        pick(2 ** k, 2 * k, k ** 2, 2 ** k - 1),
        "Repeated doubling multiplies by two each time.",
        f"After {k} doublings the factor is 2^{k} = {2 ** k}.",
        "Doubling is multiplicative, so the factors compound rather than add.",
        f"{2 * k} treats doubling as addition.",
    )

    # ---- 22. half-life style decay --------------------------------------- #
    b.mcq(
        f"A substance halves every {k} years. What fraction remains after {2 * k} years?",
        "1/4",
        ["1/2", "1/8", "1/16"],
        "Each half-life multiplies the amount by one half.",
        f"{2 * k} years is two half-lives, so the remaining fraction is 1/4.",
        "Count half-lives, then raise one half to that power.",
        "One half is the answer for a single half-life.",
    )

    # ---- 23. comparing logarithms ---------------------------------------- #
    b.mcq(
        f"Which is larger, log_{p1}8 or log_{p2}8?",
        f"log_{p1}8" if p1 < p2 else f"log_{p2}8",
        [f"log_{p2}8" if p1 < p2 else f"log_{p1}8", "They are equal", "Neither is defined"],
        "For a fixed argument above one, a smaller base gives a larger logarithm.",
        f"8 = {p1}^3 = {p2}^{math.log(8, p2):.3f}, and a base closer to one needs more of itself, so the "
        f"smaller base gives the larger logarithm: log_{p1}8.",
        "Smaller base, larger log, once the argument exceeds one.",
        "The bases differ, so the logarithms cannot be equal.",
    )

    # ---- 24. log of a root ----------------------------------------------- #
    half_e = k + 1
    b.mcq(
        f"What is log base {p1} of sqrt({p1 ** (2 * k)}), given that the square root is a power of {p1}?",
        k,
        pick(k, 2 * k, k + 1, p1 * k, 2 * k + 1, k - 1),
        "A square root halves the exponent, and the logarithm then reads the halved exponent off directly.",
        f"{p1 ** (2 * k)} is {p1} to the power {2 * k}, so its square root is {p1} to the power {k}. "
        f"The logarithm is therefore {k}.",
        "Halve the exponent first, then take the logarithm.",
        f"{2 * k} is the exponent of the argument, not of its square root.",
    )

    # ---- 25. change of base to compare ----------------------------------- #
    b.mcq(
        f"What is log_{p1 ** 3}({p1 ** 12})?",
        4,
        pick(4, 12, 3, 36),
        "Divide the argument's exponent by the base's exponent after matching the bases numerically.",
        f"{p1 ** 12} = ({p1 ** 3})^4, so the logarithm is 4.",
        "Express the argument as a power of the base.",
        f"12 is the exponent before the base is reduced to a cube root.",
    )

    # ------------------------------------------------------------------ #
    # short answers
    # ------------------------------------------------------------------ #
    b.sa(
        f"What is log_{p1}({p1 ** k}) + log_{p1}({p1 ** 2})?",
        k + 2,
        "Same base, so the logarithms add by multiplying the arguments.",
        f"{k} + 2 = {k + 2}.",
        "Add the exponents.",
        "Multiplying the exponents answers a different question.",
    )
    b.sa(
        f"If log_{p1}(x) = {k}, what is x?",
        p1 ** k,
        "Exponentiate both sides with the same base.",
        f"x = {p1}^{k} = {p1 ** k}.",
        "Raise the base to the value of the logarithm.",
        "Multiplying the base by the logarithm gives the product, not the power.",
    )
    b.sa(
        f"How many digits does {10 ** (k + 3)} x {p1 ** 2} have?",
        digits_of(10 ** (k + 3) * p1 ** 2),
        "Write the number with a leading factor between one and ten.",
        f"{p1 ** 2} x 10^{k + 3} has {digits_of(10 ** (k + 3) * p1 ** 2)} digits, since the leading factor "
        f"is below ten.",
        "The digit count is the exponent of ten plus one.",
        "Adding the leading factor to the count treats a factor as a digit.",
    )
    b.sa(
        f"How many trailing zeros does {k * 5} factorial have?",
        sum((k * 5) // (5 ** i) for i in range(1, 6)),
        "Trailing zeros come from factors of five, because twos are plentiful.",
        f"floor({k * 5}/5) + floor({k * 5}/25) = {sum((k * 5) // (5 ** i) for i in range(1, 6))}.",
        "Divide by five, then by twenty-five, and add.",
        "Dividing by ten counts the tens instead of the fives that make them.",
    )
    b.sa(
        f"What is the smallest integer x for which log_{p1}(x) > {k}?",
        p1 ** k + 1,
        "Exponentiate, keeping the strict inequality because the base exceeds one.",
        f"x > {p1 ** k}, so the smallest integer is {p1 ** k + 1}.",
        "Strict, so step one past the boundary.",
        "The boundary itself satisfies an equality, not the inequality.",
    )

    return b.items, b


def mock01():
    return build(1)


def mock02():
    return build(2)
