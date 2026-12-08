"""Logarithms - two 30-item mocks.

Logarithms are 6.7% of the Indore QA census, higher than any topic except DI and
geometry, and the real items are almost never "evaluate log 8 base 2". They are
change of base, an equation that only becomes linear after taking logs, or a
count of trailing zeros - which is a logarithm question in disguise.

The previous version of this file knew that and still wrote "What is log_8(4096)?".
Its shapes were right and its register was wrong: a median of eight words, three
of them the whole question. These sets keep the same manipulation set - the
laws, change of base, domain restrictions, the quadratic in disguise, trailing
zeros - but every one arrives inside a situation that has to be read before the
logarithm appears: a savings account compounding quarterly, a rumour spreading
between hostels, a culture of bacteria on a growth curve, a signal decaying over
distance, a phone screen's pixel count, a chemical dilution series.

Every answer is an exact whole number or a simple fraction, so all sixty are
checkable by hand, and nothing here is copied from a previous-year paper.
"""
from __future__ import annotations

import math
from fractions import Fraction

from kit import Builder, pick

TOPIC = "Algebra — Logarithms"


def digits_of(n: int, base: int = 10) -> int:
    d = 0
    while n > 0:
        d += 1
        n //= base
    return d


def build(paper: int):
    b = Builder("alg-log-m%d" % paper, TOPIC, seed=6500 + paper, sa_style="q")
    o = paper - 1

    # ---- 1. compounding: how many quarters to double ---------------------- #
    rate, need = [(25, 16), (50, 8)][o]
    quarters = 0
    v = 100
    while v < need * 100:
        v = v * (100 + rate) // 100
        quarters += 1
    b.mcq(
        f"A savings scheme credits interest at {rate}% of the balance at the end of every quarter, and "
        f"the interest stays in the account. Starting from a deposit of 100 rupees, after how many "
        f"completed quarters does the balance first reach at least {need} times the original deposit?",
        quarters,
        pick(quarters, quarters + 1, quarters - 1, need, rate // 5, 2 * quarters),
        "Each quarter multiplies the balance by the same factor, so the question is how many multiplications "
        "are needed to reach the target ratio.",
        f"After q quarters the balance is 100 x {Fraction(100 + rate, 100)}^q, so the ratio is "
        f"{Fraction(100 + rate, 100)}^q. Taking logs, q must satisfy q x log({Fraction(100 + rate, 100)}) "
        f">= log {need}; the first whole q that works is {quarters}.",
        "Take logs of both sides and round up, rather than compounding by hand quarter by quarter.",
        f"{quarters - 1} quarters gets to {Fraction((100 + rate) ** (quarters - 1), 100 ** (quarters - 1))} "
        f"of the original, which is still short of {need}.",
    )

    # ---- 2. a rumour doubling: exponent arithmetic ----------------------- #
    start, target = [(4, 256), (3, 192)][o]
    steps = int(round(math.log(target / start, 2)))
    b.mcq(
        f"A rumour starts with {start} students in a hostel. Each day every student who already knows it "
        f"tells two new students, so the number who know it doubles every day. After how many days do "
        f"{target} students know the rumour?",
        steps,
        pick(steps, steps + 1, steps - 1, target // start, start, 2 * steps),
        "Repeated doubling is a power: after d days the count is the starting number times 2 to the d.",
        f"{start} x 2^d = {target}, so 2^d = {target // start} and d = log base 2 of {target // start} = "
        f"{steps}.",
        "Divide the target by the starting number first, then ask what power of two that ratio is.",
        f"{target // start} is the ratio, not the number of days - the days are its logarithm.",
    )

    # ---- 3. change of base, stated as a ratio ---------------------------- #
    a3, b3, n3 = [(2, 8, 64), (3, 9, 81)][o]
    ratio3 = int(round(math.log(b3, a3)))
    b.mcq(
        f"Two laboratories report the strength of a sample on different scales: one gives log base {a3} "
        f"of the strength, the other log base {b3}. For a sample of strength {n3}, how many times the "
        f"base-{b3} reading is the base-{a3} reading?",
        ratio3,
        pick(ratio3, digits_of(n3), b3 // a3, n3 // b3, ratio3 + 1, ratio3 - 1),
        "Change of base divides one logarithm by the logarithm of the new base in the old base.",
        f"The base-{a3} reading is {digits_of(n3)}, and log base {a3} of {b3} is {ratio3}. Change of base "
        f"divides the old reading by {ratio3} to give the base-{b3} one, so the old reading is {ratio3} "
        f"times the new one.",
        "A larger base always gives a smaller logarithm, and the divisor is the logarithm of the new base.",
        f"{digits_of(n3)} is the base-{a3} reading itself, not the ratio between the two readings.",
    )

    # ---- 4. pH of a dilution --------------------------------------------- #
    conc, base_ph = [(4, 5), (5, 6)][o]
    b.mcq(
        f"The acidity of a solution is reported as pH, defined as minus the base-10 logarithm of its "
        f"hydrogen-ion concentration in moles per litre. A solution is diluted by a factor of 10^"
        f"{conc}, which divides the concentration by that factor. If its pH was {base_ph} before the "
        f"dilution, what is its pH afterwards?",
        base_ph + conc,
        pick(base_ph + conc, base_ph - conc, base_ph, conc, 10 - base_ph, base_ph + 2 * conc),
        "Dividing the concentration by a power of ten subtracts that power from the logarithm, and the pH "
        "carries a minus sign.",
        f"The new concentration is the old one over 10^{conc}, so the new log is old log - {conc}. Since "
        f"pH is minus that log, the pH rises by {conc}: {base_ph} + {conc} = {base_ph + conc}.",
        "A tenfold dilution moves pH by exactly one, so a factor of 10^"
        f"{conc} moves it by {conc}.",
        f"{base_ph - conc} has the sign of the change the wrong way round.",
    )

    # ---- 5. trailing zeros of a factorial -------------------------------- #
    nzero = [20, 25][o]
    zeros = 0
    p = 5
    while p <= nzero:
        zeros += nzero // p
        p *= 5
    b.mcq(
        f"A publishing house sets a page number on every page of a {nzero}-page catalogue, starting from "
        f"page 1. A digit 0 is printed once for every page whose number ends in zero. How many zeros "
        f"appear as the final digit of a page number?",
        zeros,
        pick(zeros, zeros + 1, nzero // 5, nzero // 10, nzero, zeros - 1),
        "A trailing zero comes from a factor of ten, so count the factors of five - there are always more "
        "twos than fives.",
        f"There are {nzero // 5} multiples of five up to {nzero}, and among those {nzero // 25} are "
        f"multiples of 25 and contribute a second five, giving {zeros} in all.",
        "Count multiples of 5, then of 25, then of 125 - not just multiples of 10.",
        f"{nzero // 10} counts multiples of ten, which misses the zeros contributed by a second factor of "
        f"five.",
    )

    # ---- 6. how many digits a screen's pixels need ----------------------- #
    px = [(1024, 1024), (512, 2048)][o]
    total = px[0] * px[1]
    digs = digits_of(total)
    b.mcq(
        f"A display panel has {px[0]} rows of {px[1]} pixels. Each pixel is addressed by a number, and "
        f"the address is stored in decimal. How many decimal digits does the largest address need?",
        digs,
        pick(digs, digs + 1, digs - 1, 7, px[0] // 100, px[1] // 100),
        "The number of decimal digits of N is one more than the integer part of log base 10 of N.",
        f"{px[0]} x {px[1]} = {total}, and log base 10 of {total} lies between {digs - 1} and {digs}, so "
        f"the address needs {digs} digits.",
        "Count digits by taking the integer part of the base-10 logarithm and adding one.",
        f"{digs - 1} is the exponent in scientific notation, which is one less than the digit count.",
    )

    # ---- 7. domain of a logarithm in a formula --------------------------- #
    a7, b7 = [(4, 9), (5, 11)][o]
    less7 = b7 - a7 - 1
    b.mcq(
        f"A cost model uses the expression log(x - {a7}) + log({b7} - x). Both logarithms must be defined "
        f"for the model to produce a value. How many whole-number values of x are allowed?",
        less7,
        pick(less7, less7 + 2, b7 - a7, b7, a7, less7 + 1),
        "Both arguments must be strictly positive, which puts x strictly between the two numbers - and "
        "neither end is allowed because one argument would be zero there.",
        f"x - {a7} > 0 gives x > {a7}, and {b7} - x > 0 gives x < {b7}. The whole numbers strictly "
        f"between are {a7 + 1} to {b7 - 1}, which is {less7} values.",
        "Strict on both sides, so subtract the two ends from the count.",
        f"Counting both ends gives {less7 + 2}, but at each end one logarithm is undefined.",
    )

    # ---- 8. solving an exponential equation from a doubling story -------- #
    k8 = [5, 4][o]
    b.mcq(
        f"A colony of bacteria triples every hour. A biologist records that after h hours the colony "
        f"holds 3^{k8 + 2} bacteria, having started from a single bacterium. What is h?",
        k8 + 2,
        pick(k8 + 2, k8, k8 + 1, 3 * k8, 3 ** k8),
        "If the count triples every hour and starts at one, the count after h hours is 3 to the h - so the "
        "exponent in the report is the number of hours.",
        f"After h hours the count is 3^h, and the report says 3^{k8 + 2}, so h = {k8 + 2}.",
        "Read the exponent directly; there is nothing to compute once the base matches.",
        f"{3 ** k8} is the number of bacteria at hour {k8}, not the hour itself.",
    )

    # ---- 9. signal loss over distance ------------------------------------ #
    k9, start9 = [(3, 8), (2, 16)][o]
    b.mcq(
        f"A signal's strength is modelled as log base 2 of its intensity in suitable units. Every {k9} "
        f"kilometres of cable halves the intensity. If the strength at the transmitter reads {start9}, what "
        f"does it read after {k9 * 4} kilometres?",
        start9 - 4,
        pick(start9 - 4, start9 - k9, 4, start9 // 2, start9 - 1, start9 + 4),
        "Halving the intensity subtracts one from the base-2 logarithm, so count the halvings and subtract "
        "them.",
        f"{k9 * 4} km is {k9 * 4 // k9} halvings, each costing one unit of strength, so the reading falls "
        f"from {start9} to {start9 - 4}.",
        "Count halvings, not kilometres: each halving is worth exactly one unit.",
        f"{start9 // 2} halves the reading itself rather than subtracting one per halving.",
    )

    # ---- 10. an equation that needs the laws first ----------------------- #
    b10 = [5, 3][o]
    x10 = 2 * b10
    b.mcq(
        f"A puzzle asks for the number x for which log base 2 of x equals log base 2 of {b10} plus one. "
        f"What is x?",
        x10,
        pick(x10, b10 + 1, b10, b10 ** 2, 2 * b10 + 1, x10 + 2),
        "Adding one to a base-2 logarithm doubles its argument, because one is log base 2 of 2.",
        f"log base 2 of x = log base 2 of {b10} + log base 2 of 2 = log base 2 of {2 * b10}, so x = "
        f"{x10}.",
        "Write the 1 as a logarithm in the same base before combining.",
        f"{b10 + 1} adds the numbers; the logarithm of a product is the sum of logarithms.",
    )

    # ---- 11. halving time and fractions ---------------------------------- #
    k11 = [3, 4][o]
    b.mcq(
        f"Radioactive material loses half its mass every {k11} days. After {k11 * 3} days, what fraction "
        f"of the original mass remains? Give the answer as 1 over a whole number.",
        f"1/{2 ** 3}",
        pick(f"1/{2 ** 3}", f"1/{3 ** 3}", f"1/{2 ** 2}", f"1/{k11}", f"1/{2 ** 4}"),
        "Each half-life removes exactly half, so the fraction left is one half raised to the number of "
        "half-lives.",
        f"{k11 * 3} days is {3} half-lives, so the mass left is (1/2)^3 = 1/{2 ** 3} of the original.",
        "Divide the elapsed time by the half-life to count the halvings.",
        f"1/{3 ** 3} treats the half-life as a third; the count of halvings is what gets cubed, not the "
        f"half-life.",
    )

    # ---- 12. first whole number past a threshold ------------------------- #
    base12 = [2, 3][o]
    thresh = [5, 4][o]
    first12 = base12 ** thresh + 1
    b.mcq(
        f"A bonus scheme pays out once the base-{base12} logarithm of a sales figure exceeds {thresh}. "
        f"Sales are counted in whole units. What is the smallest whole-number sales figure that triggers "
        f"the bonus?",
        first12,
        pick(first12, base12 ** thresh, thresh, base12 * thresh, first12 + 1, base12 ** (thresh + 1)),
        "The logarithm exceeds the threshold precisely when the figure exceeds the base raised to that "
        "threshold.",
        f"log base {base12} of x > {thresh} means x > {base12}^{thresh} = {base12 ** thresh}, so the "
        f"smallest whole number is {first12}.",
        "Strict inequality, so step one past the power.",
        f"{base12 ** thresh} is exactly at the threshold, not past it.",
    )

    # ---- 13. a quadratic in disguise ------------------------------------- #
    r13a, r13b = [(2, 3), (3, 5)][o]
    b.mcq(
        f"The number of years a fund has been running is t. Its growth index is (log t)^2 - "
        f"{r13a + r13b}(log t) + {r13a * r13b}, and the fund is reviewed at the whole-number values of t "
        f"for which the index falls to zero. What is log base 10 of the product of those values of t?",
        r13a + r13b,
        pick(r13a + r13b, r13a * r13b, r13b - r13a, r13a, 2 * (r13a + r13b), 10),
        "The index is a quadratic in log t, so it vanishes when log t takes either root - and the log of "
        "the product is the sum of those roots.",
        f"The roots in log t are {r13a} and {r13b}, so log of the product of the two values of t is "
        f"{r13a} + {r13b} = {r13a + r13b}.",
        "The sum of the roots is the coefficient of the middle term, so no roots need finding.",
        f"{r13a * r13b} is the root of the *product of the t values*, which is a different quantity.",
    )

    # ---- 14. doubling to a stated multiple -------------------------------- #
    mult, hours14 = [(8, 2), (16, 4)][o]
    b.mcq(
        f"A town's population doubles every {hours14} years. In how many years does the population grow "
        f"to {mult} times its present size?",
        hours14 * int(round(math.log(mult, 2))),
        pick(hours14 * int(round(math.log(mult, 2))), hours14 * mult, mult, hours14 * 2,
             hours14 * int(round(math.log(mult, 2))) + hours14, mult * 2),
        "Repeated doubling is a power of two, so the number of doublings is the base-2 logarithm of the "
        "growth multiple.",
        f"{mult} = 2^{int(round(math.log(mult, 2)))}, so {int(round(math.log(mult, 2)))} doublings are "
        f"needed, and at {hours14} years each that is {hours14 * int(round(math.log(mult, 2)))} years.",
        "Count doublings first - the years are a multiplication on top of that count.",
        f"{hours14 * mult} multiplies the multiple by the doubling time instead of taking its logarithm.",
    )

    # ---- 15. comparing two bases ----------------------------------------- #
    a15, b15, n15 = [(2, 4, 30), (3, 9, 40)][o]
    # The larger base gives the smaller logarithm, and the ratio of the two
    # readings is a whole number of times, so the question has one answer.
    ratio15 = int(round(math.log(b15, a15)))
    b.mcq(
        f"Two candidates compare log base {a15} of {n15} with log base {b15} of {n15} for the same number. "
        f"One of them is larger than the other. How many times the smaller reading is the larger one?",
        ratio15,
        pick(ratio15, ratio15 + 1, ratio15 - 1, b15 - a15, n15, 2 * ratio15),
        "A larger base gives a smaller logarithm for the same number, and the two differ by exactly the "
        "logarithm of one base in the other.",
        f"log base {b15} of {n15} = log base {a15} of {n15} / log base {a15} of {b15}, and "
        f"log base {a15} of {b15} = {ratio15}. So the smaller reading is the larger one divided by "
        f"{ratio15}, and the larger is {ratio15} times the smaller.",
        "Express the larger base as a power of the smaller - the exponent is the whole ratio.",
        f"{ratio15 + 1} is one more than the exact ratio; the readings differ by a factor of "
        f"{ratio15}, not {ratio15 + 1}.",
    )

    # ---- 16. digits of a power ------------------------------------------- #
    base16, exp16 = [(2, 10), (2, 5)][o]
    digs16 = digits_of(base16 ** exp16)
    b.mcq(
        f"A computer stores a counter that doubles with every tick, starting from 1. After {exp16} ticks "
        f"the counter holds 2^{exp16}. How many decimal digits does that counter value have?",
        digs16,
        pick(digs16, digs16 + 1, digs16 - 1, exp16, 2 * digs16, 10),
        "The digit count of a number is one more than the integer part of its base-10 logarithm.",
        f"2^{exp16} = {base16 ** exp16}, and 10^{digs16 - 1} < {base16 ** exp16} < 10^{digs16}, so the "
        f"value has {digs16} decimal digits.",
        "Compare against the powers of ten either side of the value.",
        f"{digs16 - 1} is the exponent of the power of ten below the value, which is one less than the "
        f"digit count.",
    )

    # ---- 17. dilution series --------------------------------------------- #
    dil16, steps17 = [(2, 3), (5, 2)][o]
    b.mcq(
        f"A chemist dilutes a sample by a factor of {dil16} at each step, and repeats the dilution "
        f"{steps17} times. By what factor has the original strength been divided in the end?",
        dil16 ** steps17,
        pick(dil16 ** steps17, dil16 * steps17, steps17 ** dil16, dil16 ** (steps17 - 1), dil16 + steps17),
        "Repeated multiplication by the same factor is a power, and the exponent counts the steps.",
        f"{dil16}^{steps17} = {dil16 ** steps17}, so the sample is {dil16 ** steps17} times weaker.",
        "The exponent counts the steps; the base is the dilution factor.",
        f"{dil16 * steps17} multiplies the factor by the number of steps instead of raising it to that "
        f"power.",
    )

    # ---- 18. an inequality on a logarithm -------------------------------- #
    base18, lim18, top18 = [(2, 5, 100), (3, 3, 100)][o]
    bar18 = base18 ** lim18
    excellent18 = top18 - bar18
    b.mcq(
        f"A quality scale is defined as log base {base18} of a measurement, and a product is graded "
        f"excellent once that scale passes {lim18}. Measurements are whole numbers from 1 to {top18}. "
        f"How many of them are graded excellent?",
        excellent18,
        pick(excellent18, bar18, top18, excellent18 - 1, lim18, top18 - excellent18),
        "The scale passes the threshold strictly above the base raised to that threshold, so count the "
        "measurements above that cut-off.",
        f"log base {base18} of x passes {lim18} only when x > {bar18}. From 1 to {top18} that leaves "
        f"{bar18 + 1} upwards, which is {excellent18} measurements.",
        "Find the cut-off, then count from one past it to the end of the range.",
        f"{bar18} is the cut-off itself, all of which fail the strict inequality.",
    )

    # ---- 19. a log equation with a product ------------------------------- #
    p19 = [2, 3][o]
    b.mcq(
        f"A web page's traffic is modelled as log base 10 of t, where t is the number of visits in "
        f"thousands. A campaign runs until the traffic reading is {p19 + 1}. At what number of thousands "
        f"of visits does the campaign stop?",
        10 ** (p19 + 1),
        pick(10 ** (p19 + 1), p19 + 1, 10 * (p19 + 1), (p19 + 1) ** 10, 10 ** p19,
             10 ** (p19 + 2)),
        "Undoing a base-10 logarithm means raising ten to the reading.",
        f"log base 10 of t = {p19 + 1} means t = 10^{p19 + 1} = {10 ** (p19 + 1)} thousand visits.",
        "Ten to the power of the reading, not ten times it.",
        f"{10 * (p19 + 1)} multiplies instead of exponentiating.",
    )

    # ---- 20. the characteristic ------------------------------------------ #
    val20 = [(5000, 3), (80000, 4)][o]
    b.mcq(
        f"A logistics firm measures a warehouse's throughput and reports the integer part of its base-10 "
        f"logarithm. A warehouse moving {val20[0]} units a day is reported as which integer?",
        val20[1],
        pick(val20[1], val20[1] + 1, val20[1] - 1, val20[0] // 1000, len(str(val20[0]))),
        "The integer part of a base-10 logarithm is the digit count minus one, because it counts the powers "
        "of ten the number clears.",
        f"{val20[0]} lies between 10^{val20[1]} and 10^{val20[1] + 1}, so its logarithm lies between "
        f"{val20[1]} and {val20[1] + 1} and its integer part is {val20[1]}.",
        "Count the digits and subtract one - that is the integer part.",
        f"{len(str(val20[0]))} is the digit count, one more than the integer part of the logarithm.",
    )

    # ---- 21. growth factor over several periods -------------------------- #
    g21, per21 = [(3, 4), (2, 5)][o]
    b.mcq(
        f"A subscription base grows by a factor of {g21} every {per21} months. By what factor has it "
        f"grown after {per21 * 3} months?",
        g21 ** 3,
        pick(g21 ** 3, g21 * 3, 3 ** g21, g21 ** 2, g21 + 3, g21 * per21),
        "Each period multiplies the base by the same factor, so the growth is that factor raised to the "
        "number of periods.",
        f"{per21 * 3} months is 3 periods, so the base has grown by {g21}^3 = {g21 ** 3}.",
        "Divide the elapsed time by the period first, then raise the factor to that count.",
        f"{g21 * 3} multiplies the factor by the number of periods rather than exponentiating.",
    )

    # ---- 22. difference between two readings ------------------------------ #
    # n is a power of the larger base, so both readings are whole numbers and
    # their difference is a clean integer - no fraction that can reduce onto the key.
    a22, b22, n22 = [(2, 4, 64), (3, 9, 81)][o]
    r_hi = int(round(math.log(n22, a22)))
    r_lo = int(round(math.log(n22, b22)))
    b.mcq(
        f"Two students report the same quantity on different scales: one writes log base {a22} of {n22}, "
        f"the other writes log base {b22} of {n22}. Their teacher wants the gap between the two readings. "
        f"What is the difference between them?",
        r_hi - r_lo,
        pick(r_hi - r_lo, r_hi, r_hi + r_lo, int(round(math.log(b22, a22))), n22 // r_hi, r_lo),
        "Change of base: the larger base gives the smaller logarithm, and the ratio between the readings is "
        "the logarithm of the larger base in the smaller one.",
        f"log base {a22} of {n22} = {r_hi} and log base {b22} of {n22} = {r_lo}, so the gap is "
        f"{r_hi - r_lo}.",
        "Both readings are exponents; compare the exponents, not the numbers.",
        f"{r_hi} is the first reading alone, not the gap between the two.",
    )

    # ---- 23. the same value from two bases ------------------------------- #
    b23 = [3, 4][o]
    b.mcq(
        f"A puzzle asks for the whole number n for which log base {b23} of n equals 2. What is n?",
        b23 ** 2,
        pick(b23 ** 2, 2 * b23, b23 + 2, b23 ** 3, 2 ** b23),
        "Undo the logarithm by raising the base to the value it equals.",
        f"log base {b23} of n = 2 means n = {b23}^2 = {b23 ** 2}.",
        "Base to the power of the reading - never the reading times the base.",
        f"{2 * b23} multiplies the base by the reading instead of exponentiating.",
    )

    # ---- 24. logarithm of a root ---------------------------------------- #
    b24, sq24 = [(3, 9), (2, 4)][o]
    b.mcq(
        f"A signal's amplitude is {sq24}^{b24}, and an engineer logs it as a power of {sq24}. What is the "
        f"exponent she writes down?",
        b24,
        pick(b24, b24 * 2, b24 ** 2, sq24, 1, b24 + 1),
        "Taking a logarithm in the base undoes the exponent - the log of a power is the exponent itself.",
        f"log base {sq24} of {sq24}^{b24} = {b24}, so she writes {b24}.",
        "The base and the value share the same base number, so the exponent passes straight through.",
        f"{b24 * 2} doubles the exponent, which is what squaring the amplitude would do.",
    )

    # ---- 25. doublings needed to clear a target -------------------------- #
    b25 = [2, 5][o]
    target25 = 16
    doublings25 = 5  # 2^4 = 16 is not "exceeds"; 2^5 = 32 is
    b.mcq(
        f"A strain of yeast doubles its mass every {b25} hours, starting from 1 gram. What is the least "
        f"whole number of doublings after which the mass first exceeds {target25} grams?",
        doublings25,
        pick(doublings25, doublings25 - 1, doublings25 + 1, target25, 4, 2 * doublings25),
        "Each doubling multiplies the mass by two, so the mass after d doublings is 2 to the d - and 16 is "
        "itself a power of two, so clearing it needs one more doubling than reaching it.",
        f"2^4 = {target25} exactly, which does not exceed {target25}, so 2^5 = {2 * target25} is the "
        f"first mass past it: {doublings25} doublings.",
        "Exceeding an exact power of two needs one doubling more than reaching it.",
        f"{doublings25 - 1} doublings lands on {target25} exactly, which is equal to the target rather "
        f"than more than it.",
    )

    # ======================= short answers ================================ #
    b.sa(
        f"A rumour reaches {start} students on the first day of term. Every day after that the number who "
        f"have heard it doubles. After how many days, counted from the first day, do {target} students "
        f"know it?",
        steps,
        "Repeated doubling is a power of two, so divide out the starting number and take the base-2 "
        "logarithm.",
        f"{target}/{start} = {target // start} = 2^{steps}, so {steps} doublings are needed and the count "
        f"is reached on day {steps}.",
        "Divide first, then take the logarithm.",
        f"{target // start} is the multiple, not the number of days.",
    )
    b.sa(
        f"A sample's acidity is reported as minus the base-10 logarithm of its concentration. Dividing "
        f"the concentration by 10^{conc} changes the reading by how many units?",
        conc,
        "Dividing by a power of ten subtracts that power from the logarithm, and the minus sign turns the "
        "subtraction into an addition.",
        f"The logarithm falls by {conc}, so minus the logarithm rises by {conc}.",
        "A tenfold dilution is one unit, so 10^"
        f"{conc} is {conc} units.",
        f"{base_ph - conc} has the sign reversed.",
    )
    b.sa(
        f"A display has {px[0]} rows of {px[1]} pixels, and each pixel carries a decimal address. How "
        f"many digits does the largest address need?",
        digs,
        "The digit count of a number is one more than the integer part of its base-10 logarithm.",
        f"{px[0]} x {px[1]} = {total}, which has {digs} digits.",
        "Compare the pixel count against the powers of ten either side of it.",
        f"{digs - 1} is the exponent below the value, not the digit count.",
    )
    b.sa(
        f"A warehouse moving {val20[0]} units a day reports the integer part of the base-10 logarithm of "
        f"its throughput. What integer does it report?",
        val20[1],
        "The integer part of the base-10 logarithm is the digit count less one.",
        f"{val20[0]} has {len(str(val20[0]))} digits, so the integer part is {val20[1]}.",
        "Count the digits and subtract one.",
        f"{len(str(val20[0]))} is the digit count.",
    )
    b.sa(
        f"A culture grows by a factor of {g21} every {per21} hours. By what factor has it grown after "
        f"{per21 * 2} hours?",
        g21 ** 2,
        "Each period multiplies by the same factor, so raise it to the number of periods.",
        f"{per21 * 2} hours is 2 periods, so the growth factor is {g21}^2 = {g21 ** 2}.",
        "Divide the elapsed time by the period, then exponentiate.",
        f"{g21 * 2} multiplies instead of exponentiating.",
    )

    return b.items, b


def mock01():
    return build(1)


def mock02():
    return build(2)
