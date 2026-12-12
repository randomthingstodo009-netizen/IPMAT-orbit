"""Short answers of the shapes IPMAT Indore actually asks there.

The 2026 short-answer section is not the hardest part of the paper — it is the
easiest. Five arithmetic items, four of algebra, one of geometry, one of number
system, four of miscellaneous maths, and a three-question data-arrangement set.
(IIM Indore's 2026-31 admission procedure fixes the 15 / 30 / 45 shape and the
+4 / 0 / -1 marking; the topic split comes from the published analyses of the
2025 and 2026 papers.)

The builders in `qa_engine.py` supplied eight "device" items — the shapes that
made 2026 memorable — and graded all fifteen `hard`. That is not the paper:
short answers carry no negative marking, so the section rewards time spent per
question rather than selection, and an all-hard section trains the wrong
attempt strategy for it. Eight devices also cannot fill fifteen slots without
repeating themselves, and the old papers did exactly that.

Every key below is computed in integers or exact Fractions and asserted to be a
non-negative integer that the number pad accepts. Every row table was filtered
until it satisfied its own divisibility constraint, so no generator relies on a
hand-picked coincidence.
"""
from __future__ import annotations

import math
from fractions import Fraction as F


def _item(topic, prompt, key, explanation, shortcut, trap, difficulty, tags=()):
    """A short-answer item in the bank's shape, with the key already str'd."""
    key = int(key)
    assert key >= 0 and str(key).isdigit(), (topic, key)
    return {
        "topic": topic,
        "prompt": prompt,
        "answerText": str(key),
        "explanation": explanation,
        "shortcut": shortcut,
        "trap": trap,
        "difficulty": difficulty,
        "tags": [topic, *tags],
    }


# --------------------------------------------------------------------------- #
# arithmetic: five of the fifteen, the section's centre of gravity
# --------------------------------------------------------------------------- #

PERCENT_ROWS = [(20, 25), (25, 20), (10, 40), (40, 10), (50, 20), (20, 50),
                (12, 25), (25, 12), (30, 10), (10, 30), (15, 20), (8, 25)]


def sa_percentage(p):
    """Successive percentage change. Easy: two multiplications, one base rule."""
    rows = PERCENT_ROWS[p % len(PERCENT_ROWS):] + PERCENT_ROWS[:p % len(PERCENT_ROWS)]
    for up, down in rows:
        for step in range(15):
            start = 200 * (3 + (p + step) % 15)
            after = F(start * (100 + up), 100)
            if after.denominator != 1:
                continue
            final = after * F(100 - down, 100)
            if final.denominator != 1:
                continue
            key = int(final)
            if key == start:
                # (25, 20) and its mirror leave the price unchanged; a question
                # whose answer is the marked price teaches nothing.
                continue
            return _item(
                "Arithmetic — Percentages",
                f"A shopkeeper marks a shirt at Rs {start}. During a sale he "
                f"raises the marked price by {up}% and then, on the raised "
                f"price, offers a {down}% discount. What does a customer "
                f"finally pay, in rupees?",
                key,
                f"The two changes act on different bases, so they do not simply "
                f"cancel. Raising Rs {start} by {up}% gives {start} x "
                f"{100 + up}/100 = {int(after)}. The {down}% discount applies "
                f"to {int(after)}, not to {start}: {int(after)} x "
                f"{100 - down}/100 = {key}. The equivalent single multiplier is "
                f"({100 + up}/100) x ({100 - down}/100) = "
                f"{F(100 + up, 100) * F(100 - down, 100)}, so the sale price "
                f"differs from the marked price by Rs {key - start}.",
                f"Two successive changes multiply: ({100 + up}) x "
                f"({100 - down}) / 10000.",
                f"Taking the {down}% discount on Rs {start} instead of on "
                f"{int(after)}, which gives {start - start * down // 100}.",
                "Easy",
                ("successive change", "discount"))
    raise AssertionError("no valid percentage row")  # unreachable with the table


PROFIT_ROWS = [(20, 15, 7), (25, 10, 9), (15, 12, 6), (30, 20, 10),
               (40, 25, 12), (10, 4, 5), (50, 30, 16), (24, 16, 8)]


def sa_profit(p):
    """A gain on one article and a loss on another, netted. Easy."""
    up, down, unit = PROFIT_ROWS[p % len(PROFIT_ROWS)]
    gap = up - down
    if (100 * unit) % gap:
        unit = gap * (unit // gap + 1)
    cp = 100 * unit // gap
    assert cp * gap == 100 * unit, (up, down, unit, cp)
    assert cp * up % 100 == 0 and cp * down % 100 == 0, (cp, up, down)
    profit = cp * up // 100
    loss = cp * down // 100
    assert profit - loss == unit, (profit, loss, unit)
    return _item(
        "Arithmetic — Profit & Loss",
        f"A trader sells two articles, each of which cost him the same amount. "
        f"On the first he makes a {up}% profit and on the second a {down}% "
        f"loss. Altogether the two sales leave him Rs {unit} ahead. What is "
        f"the cost price of one article, in rupees?",
        cp,
        f"Both percentages are taken on the same cost price x, so the gain is "
        f"{up}x/100 and the loss is {down}x/100; netting them is a subtraction "
        f"because one is a gain and the other a loss: ({up} - {down})x/100 = "
        f"{gap}x/100. Setting that equal to Rs {unit} gives x = {cp}. Check: "
        f"profit {cp} x {up}/100 = {profit}, loss {cp} x {down}/100 = {loss}, "
        f"and {profit} - {loss} = {unit}.",
        f"Both percentages sit on the same cost price, so the net is "
        f"({up} - {down})% of it.",
        f"Dividing by {up + down} instead of {gap}, which treats the loss as "
        f"another gain.",
        "Easy",
        ("profit and loss", "net gain"))


INTEREST_ROWS = [(12000, 10), (8000, 5), (15000, 8), (10000, 12),
                 (6000, 15), (20000, 10), (9000, 20), (25000, 4)]


def sa_interest(p):
    """Compound minus simple interest over two years. Easy."""
    principal, rate = INTEREST_ROWS[p % len(INTEREST_ROWS)]
    si = principal * rate * 2 // 100
    ci = principal * (100 + rate) ** 2 // 10000 - principal
    diff = ci - si
    assert diff == principal * rate * rate // 10000, (principal, rate)
    return _item(
        "Arithmetic — Interest (SI & CI)",
        f"Rs {principal} is invested at {rate}% per annum. What is the "
        f"difference, in rupees, between the compound interest and the simple "
        f"interest earned in two years?",
        diff,
        f"Over two years the two methods disagree in exactly one place: the "
        f"second year's compound interest is also charged on the first year's "
        f"interest. Year-one interest is {principal} x {rate}/100 = "
        f"{principal * rate // 100}, so the extra is {rate}% of that, which is "
        f"{principal * rate // 100} x {rate}/100 = {diff}. In one line the "
        f"difference is P(r/100)^2. For the record: simple interest {si}, "
        f"compound interest {ci}.",
        f"P(r/100)^2 for two years — the gap is interest on the first year's "
        f"interest.",
        f"Answering {ci}, the compound interest itself, rather than the "
        f"difference between the two totals.",
        "Easy",
        ("compound interest", "difference"))


AVERAGE_ROWS = [(10, 40), (8, 50), (12, 25), (15, 30), (20, 60), (25, 16),
                (6, 44), (9, 38)]


def sa_average(p):
    """A mean that falls because one observation fell. Easy."""
    n, mean = AVERAGE_ROWS[p % len(AVERAGE_ROWS)]
    drop = 4 * n                                  # so the mean falls evenly
    new_mean = mean - drop // n
    assert new_mean > 0, (n, mean, drop)
    old = 100 + 10 * (p % 4)
    new = old - drop
    assert new > 0, (old, drop)
    return _item(
        "Arithmetic — Averages",
        f"The average of a list of {n} numbers is {mean}. One of the numbers in "
        f"the list, which was {old}, is replaced by {new} and no other number "
        f"changes. What is the average of the list after the replacement?",
        new_mean,
        f"The mean falls by the change in the number divided by the count, "
        f"not by the change itself: {old} - {new} = {drop}, spread over {n} "
        f"numbers, is a fall of {drop}/{n} = {drop // n}. So the new average "
        f"is {mean} - {drop // n} = {new_mean}. The long way agrees: the old "
        f"total was {n} x {mean} = {n * mean}, the new total is "
        f"{n * mean - drop}, and its average is {new_mean}.",
        f"Fall in mean = (fall in one number) / (number of observations).",
        f"Answering {drop}, the fall in the number, instead of the fall in "
        f"the mean.",
        "Easy",
        ("averages", "mean shift"))


SPEED_ROWS = []
for _a in range(10, 101, 5):
    for _b in range(_a + 5, 131, 5):
        if (2 * _a * _b) % (_a + _b):
            continue
        for _d in (60, 120, 180):
            if _d * 60 % _a == 0 and _d * 60 % _b == 0:
                SPEED_ROWS.append((_a, _b, _d))
                break


def sa_speed(p):
    """Average speed over two equal distances. Easy, and a classic trap."""
    a, b, d = SPEED_ROWS[p % len(SPEED_ROWS)]
    avg = 2 * a * b // (a + b)
    t1, t2 = d * 60 // a, d * 60 // b
    assert F(2 * d) / F(t1 + t2, 60) == avg, (a, b, d, avg)
    return _item(
        "Arithmetic — Speed, Time & Distance",
        f"A cyclist covers the first {d} km of a trip at {a} km/h and the "
        f"next {d} km at {b} km/h. What is the average speed for the whole "
        f"trip, in km/h?",
        avg,
        f"The two distances are equal, so the average speed is the harmonic "
        f"mean 2ab/(a + b) = 2 x {a} x {b} / ({a} + {b}) = {avg} km/h. Check "
        f"it on the times: {d} km at {a} km/h takes {t1} minutes and {d} km "
        f"at {b} km/h takes {t2}, so {2 * d} km takes {t1 + t2} minutes, "
        f"which is {2 * d} / {(t1 + t2) / 60:g} = {avg} km/h.",
        "Equal distances: average speed is the harmonic mean 2ab/(a + b).",
        f"Answering {(a + b) / 2:g} km/h, the plain average of the two "
        f"speeds, which ignores that the slow half takes longer.",
        "Easy",
        ("average speed",))


RATIO_ROWS = [(3, 4, 2), (5, 7, 3), (4, 5, 4), (7, 9, 2), (2, 3, 5),
              (5, 8, 6), (9, 11, 4), (6, 7, 3)]


def sa_ratio(p):
    """A ratio that changes when the same amount is added to both. Moderate.

    The added amount has to be stated in the stem. An earlier version of this
    generator kept it in the explanation only ("the question gives that amount
    as 50"), which made the item unanswerable: a candidate reading the stem
    sees "the same amount" and has nothing to solve with. Three papers shipped
    that defect before an explanation-versus-stem lint caught it.
    """
    a, b, k = RATIO_ROWS[p % len(RATIO_ROWS)]
    unit = 10 + 5 * (p % 7)
    x, y = a * unit, b * unit
    added = k * unit
    assert F(x + added, y + added) == F(a + k, b + k), (a, b, k, unit)
    return _item(
        "Arithmetic — Ratio, Proportion & Variation",
        f"Two numbers are in the ratio {a} : {b}. When {added} is added to "
        f"each of them, the ratio becomes {a + k} : {b + k}. What is the "
        f"smaller of the two original numbers?",
        x,
        f"Write the originals as {a}x and {b}x. The same amount is added to "
        f"both, so the ratio's parts rise by the same number on each side: "
        f"from {a} : {b} to {a + k} : {b + k} is {k} parts added to each side. "
        f"The stem gives that amount as {added}, so one part is "
        f"{added}/{k} = {unit}, and the originals are {a} x {unit} = {x} and "
        f"{b} x {unit} = {y}. Check: {x} + {added} = {x + added} and "
        f"{y} + {added} = {y + added}, which are in the ratio "
        f"{a + k} : {b + k}.",
        f"Equal additions to both sides move both parts by the same number — "
        f"scale on that.",
        f"Adding {k} rather than {added}, i.e. treating the ratio's parts as "
        f"the numbers themselves.",
        "Moderate",
        ("ratio",))


WORK_ROWS = []
for _a in range(4, 31):
    for _b in range(4, 41):
        if _a == _b:
            continue
        _t = F(1) / (F(1, _a) + F(1, _b))
        if _t.denominator != 1:
            continue
        _t = int(_t)
        _w = _t // 2
        if _w < 1:
            continue
        _rest = 1 - F(_w, _t)
        if (_rest * _a).denominator != 1 or _rest * _a < 1:
            continue
        WORK_ROWS.append((_a, _b, _t, _w, int(_rest * _a)))


def sa_work(p):
    """Two rates together, then one stops. Moderate."""
    a, b, together, worked, days_a = WORK_ROWS[p % len(WORK_ROWS)]
    done = F(worked, together)
    rest = 1 - done
    assert days_a * F(1, a) == rest, (a, b, together, worked, days_a)
    return _item(
        "Arithmetic — Time & Work",
        f"A can finish a job in {a} days and B in {b} days. They work "
        f"together for {worked} day{'s' if worked != 1 else ''}, then B "
        f"leaves and A finishes the job alone. In how many more days does A "
        f"finish it?",
        days_a,
        f"Together they finish 1/{together} of the job in a day — finding that "
        f"rate is the whole first step. In {worked} day"
        f"{'s' if worked != 1 else ''} they finish {worked}/{together} = "
        f"{done} of it, leaving {rest}. A alone does 1/{a} a day, so the "
        f"remainder takes {rest} / (1/{a}) = {days_a} day"
        f"{'s' if days_a != 1 else ''}.",
        f"Add the rates to get the working-together rate, then use A's own "
        f"rate on what is left.",
        f"Reporting the whole job's duration rather than the days worked "
        f"after B leaves.",
        "Moderate",
        ("time and work",))


# --------------------------------------------------------------------------- #
# algebra: four of the fifteen
# --------------------------------------------------------------------------- #

LINEAR_ROWS = []
for _a in range(2, 7):
    for _b in range(2, 7):
        for _c in range(2, 7):
            for _d in range(2, 7):
                _det = _a * _d - _b * _c
                if _det <= 0:
                    continue
                for _x in (5, 8, 10, 12, 15, 20):
                    for _y in (4, 6, 9, 11, 14, 18):
                        _r1, _r2 = _a * _x + _b * _y, _c * _x + _d * _y
                        # keep the numbers a paper might print, and keep the
                        # two totals distinct so neither equation is redundant
                        if not (30 <= _r1 <= 300 and 30 <= _r2 <= 300):
                            continue
                        if _r1 == _r2:
                            continue
                        LINEAR_ROWS.append((_a, _b, _c, _d, _r1, _r2))
LINEAR_ROWS = LINEAR_ROWS[::37][:40]


def sa_linear(p):
    """Two unknowns from a situation with no equations written out. Easy."""
    a, b, c, d, r1, r2 = LINEAR_ROWS[p % len(LINEAR_ROWS)]
    det = a * d - b * c
    assert det != 0, (a, b, c, d)
    x = F(r1 * d - b * r2, det)
    y = F(a * r2 - c * r1, det)
    assert x.denominator == 1 and y.denominator == 1 and x > 0 and y > 0, \
        (a, b, c, d, r1, r2, x, y)
    x, y = int(x), int(y)
    assert (a * x + b * y, c * x + d * y) == (r1, r2), "row does not check"
    return _item(
        "Algebra — Linear Equations",
        f"{a} pens and {b} notebooks cost Rs {r1} together. {c} pens and "
        f"{d} notebooks cost Rs {r2} together. What is the price of one pen, "
        f"in rupees?",
        x,
        f"Call the pen price x and the notebook price y: {a}x + {b}y = {r1} "
        f"and {c}x + {d}y = {r2}. Multiplying the first by {d} and the second "
        f"by {b} makes the y-terms equal, and subtracting leaves "
        f"({a * d} - {c * b})x = {r1 * d} - {r2 * b}, so {det}x = "
        f"{r1 * d - b * r2} and x = {x}. A notebook is then {y}, and both "
        f"statements check: {a} x {x} + {b} x {y} = {r1}.",
        f"Equalise one coefficient across the two equations, then subtract.",
        f"Solving for the notebook and reporting {y}, the other price.",
        "Easy",
        ("simultaneous equations",))


QUAD_ROWS = []
for _a in (1, 2, 3, 4, 5):
    for _b in (-2, -3, -4, -5, -6, -7, -8, -9, -10, -12):
        for _c in range(1, 16):
            _s = F(-_b, _a)
            _pr = F(_c, _a)
            _v = _s * _s - 2 * _pr
            if _v.denominator == 1 and _v > 0 and _b * _b - 4 * _a * _c >= 0:
                QUAD_ROWS.append((_a, _b, _c))
                break
        else:
            continue


def sa_quadratic(p):
    """A symmetric expression in the roots. Easy once the formula is known."""
    a, b, c = QUAD_ROWS[p % len(QUAD_ROWS)]
    s, prod = F(-b, a), F(c, a)
    val = s * s - 2 * prod
    assert val.denominator == 1 and val > 0, (a, b, c, val)
    val = int(val)
    disc = b * b - 4 * a * c
    real = "both roots are real" if disc >= 0 else "the roots are complex"
    lead = "" if a == 1 else str(a)
    return _item(
        "Algebra — Quadratics & Polynomials",
        f"The quadratic equation {lead}x^2 {'-' if b < 0 else '+'} {abs(b)}x "
        f"{'+' if c > 0 else '-'} {abs(c)} = 0 has two roots, p and q. Without "
        f"solving for p and q, what is the value of p^2 + q^2?",
        val,
        f"Read the two symmetric sums straight off the coefficients: "
        f"p + q = {s} and pq = {prod}. Then p^2 + q^2 = (p + q)^2 - 2pq = "
        f"({s})^2 - 2 x {prod} = {val}. No root has to be found — which is "
        f"the point, because the roots here are irrational. (Discriminant "
        f"{disc}: {real}.)",
        "p^2 + q^2 = (p + q)^2 - 2pq; every symmetric expression is a formula "
        "in the sum and the product.",
        "Solving for the roots first and carrying two surds through the "
        "arithmetic.",
        "Easy",
        ("roots", "sum and product"))


# (base, a, b, m) for  log_base(a x) - log_base(b) = m,  i.e. a x = b * base^m.
# `a` divides b * base^m so every key is a whole number, and a != b so the
# quotient rule cannot be skipped by cancelling.
LOG_ROWS = []
for _base in (2, 3, 4, 5):
    for _m in (2, 3, 4):
        for _a in (2, 3, 4, 5):
            for _b in (3, 5, 6, 7):
                if _a == _b:
                    continue
                _num = _b * _base ** _m
                if _num % _a == 0 and _num // _a >= 2:
                    LOG_ROWS.append((_base, _a, _b, _m))


def sa_log(p):
    """Two logarithms combined into one equation, then unpeeled. Moderate.

    A single log_b(kx) = m is one exponent rule and one division, which is
    school arithmetic rather than a paper item. Combining a sum and a
    difference of two logs forces the product and quotient rules before any
    exponent appears, which is the two-step shape the paper uses.
    """
    base, a, b, m = LOG_ROWS[p % len(LOG_ROWS)]
    num = base ** m
    # log_b(a x) - log_b(b) = m  =>  a x / b = base^m  =>  x = b * base^m / a
    x = b * num // a
    assert a * x == b * num, (base, a, b, m, x)
    return _item(
        "Algebra — Logarithms",
        f"If the logarithm to the base {base} of the quantity {a}x, minus the "
        f"logarithm to the base {base} of {b}, equals {m}, what is the value "
        f"of x?",
        x,
        f"The difference of two logarithms with the same base is the logarithm "
        f"of the quotient, so the left side collapses to "
        f"log_{base}({a}x / {b}) = {m}. A logarithm is an exponent, so "
        f"{a}x / {b} = {base}^{m} = {num}, giving {a}x = {b} x {num} = "
        f"{b * num} and x = {x}. The step that catches people is that the "
        f"quotient rule has to be applied before the exponent is unpacked; "
        f"taking {base}^{m} first and then treating {b} as a subtraction "
        f"gives a different answer.",
        f"log_b(U) - log_b(V) = log_b(U/V): collapse two logs into one before "
        f"exponentiating.",
        f"Unpacking the first logarithm on its own and then subtracting "
        f"{b}, which treats a difference of logs as a difference of arguments.",
        "Moderate",
        ("logarithms", "product rule"))


# --------------------------------------------------------------------------- #
# geometry: one of the fifteen
# --------------------------------------------------------------------------- #

GEOMETRY_ROWS = [(6, 8), (9, 12), (5, 12), (8, 15), (7, 24), (10, 24), (12, 16)]


def sa_geometry(p):
    """Area under a similarity. Easy: area scales as the square."""
    a, b = GEOMETRY_ROWS[p % len(GEOMETRY_ROWS)]
    assert a * b % 2 == 0
    area = a * b // 2
    k = p % 3 + 2
    new_area = area * k * k
    return _item(
        "Geometry — Triangles & Similarity",
        f"A right-angled triangle has legs of {a} cm and {b} cm. A second "
        f"triangle is similar to it, and each side of the second is {k} times "
        f"the corresponding side of the first. What is the area of the second "
        f"triangle, in square centimetres?",
        new_area,
        f"The first area is {a} x {b}/2 = {area} square centimetres. Under a "
        f"similarity of ratio {k}, lengths multiply by {k} and area, being a "
        f"product of two lengths, multiplies by {k}^2 = {k * k}: {area} x "
        f"{k * k} = {new_area}. The same figure comes from the new legs, "
        f"{a * k} and {b * k}, whose half-product is {new_area}.",
        "Area scales as the square of the length ratio.",
        f"Multiplying the area by {k} rather than {k * k}, giving {area * k}.",
        "Easy",
        ("similarity", "area scaling"))


# --------------------------------------------------------------------------- #
# number system: one of the fifteen
# --------------------------------------------------------------------------- #

NUMBER_ROWS = [(7, 4), (3, 4), (9, 2), (2, 4), (8, 4), (4, 2), (6, 1), (5, 1)]


def sa_number(p):
    """A units digit that has to be worked twice before it can be combined.

    This asked for the units digit of one power -- one cycle, one reduction,
    nothing to write down, and rigor 3-4 in a section that has to average 8.
    It now asks for the units digit of a PRODUCT of two large powers whose
    cycles differ, so both cycles have to be found and the two digits
    multiplied.
    """
    base1, cycle1 = NUMBER_ROWS[p % len(NUMBER_ROWS)]
    base2, cycle2 = NUMBER_ROWS[(p + 3) % len(NUMBER_ROWS)]
    k1 = 20 + 7 * (p % 7)
    k2 = 33 + 5 * (p % 5)
    d1 = pow(base1, k1 % cycle1 or cycle1, 10)
    d2 = pow(base2, k2 % cycle2 or cycle2, 10)
    last = (d1 * d2) % 10
    trail1 = ", ".join(f"{base1}^{i} ends in {pow(base1, i, 10)}"
                       for i in range(1, cycle1 + 1))
    trail2 = ", ".join(f"{base2}^{i} ends in {pow(base2, i, 10)}"
                       for i in range(1, cycle2 + 1))
    return _item(
        "Number System",
        f"A number is formed as the product of {base1} to the power {k1} and "
        f"{base2} to the power {k2}. Neither power can be written out. What is "
        f"the units digit of their product?",
        last,
        f"Work each factor separately. The units digits of powers of {base1} "
        f"repeat every {cycle1}: {trail1}. Since {k1} leaves {k1 % cycle1} on "
        f"division by {cycle1}, {base1}^{k1} ends in {d1}. The units digits of "
        f"powers of {base2} repeat every {cycle2}: {trail2}, and {k2} leaves "
        f"{k2 % cycle2}, so {base2}^{k2} ends in {d2}. The product ends in the "
        f"units digit of {d1} x {d2} = {d1 * d2}, which is {last}.",
        f"Reduce each exponent modulo its own cycle before multiplying; the two "
        f"cycles need not be the same length.",
        f"Multiplying the two bases and then reducing the exponent once, which "
        f"ignores that {base1} and {base2} have different cycles.",
        "Moderate",
        ("unit digit", "cycles", "product"))
    

# --------------------------------------------------------------------------- #
# miscellaneous: four of the fifteen
# --------------------------------------------------------------------------- #

COUNTING_ROWS = [(5, 2), (6, 2), (7, 3), (8, 3), (4, 2), (6, 3), (5, 3), (7, 2)]


def _nonadjacent(n, k):
    """Seat n distinct people in a row so that none of k named people touch.

    Place the other n-k people first: (n-k)! orders, creating n-k+1 gaps
    (before the first, between neighbours, after the last). The k people must
    take k different gaps, one person per gap, which needs n-k+1 >= k, and
    once the gaps are chosen they can be ordered in k! ways. So the count is
    C(n-k+1, k) * k! * (n-k)!.

    The generator used to answer n! - k!(n-k+1)!, i.e. it subtracted only the
    "all k together" block. That is a valid complement for k = 2, because
    "the pair is adjacent" is one event; for k >= 3 it is not, since a
    seating with exactly two of the three adjacent is subtracted once
    although it is forbidden, and the same seating is also double counted by
    the block argument. For n=8, k=3 the old code said 36000 where the truth
    is 14400; for n=5, k=3 it said 84 where the truth is 12.
    """
    if n - k + 1 < k:
        return 0
    return math.comb(n - k + 1, k) * math.factorial(k) * math.factorial(n - k)


def check_nonadjacent_against_brute():
    """Enumerate small rows and confirm _nonadjacent exactly."""
    import itertools
    fails = []
    for n, k in ((4, 2), (5, 2), (5, 3), (6, 2), (6, 3)):
        brute = 0
        for perm in itertools.permutations(range(n)):
            block = perm[:k]
            if all(abs(a - b) != 1 for a, b in itertools.combinations(block, 2)):
                brute += 1
        if brute != _nonadjacent(n, k):
            fails.append((n, k, brute, _nonadjacent(n, k)))
    return fails


def sa_counting(p):
    """Arrangements with a pairwise restriction, by gapped insertion. Hard."""
    n, k = COUNTING_ROWS[p % len(COUNTING_ROWS)]
    others_fact = math.factorial(n - k)
    gap_choices = math.comb(n - k + 1, k)
    key = _nonadjacent(n, k)
    assert key > 0

    # Build the gap picture for the worked explanation.
    gaps = n - k + 1
    inside = math.factorial(k)
    together = math.factorial(k) * math.factorial(n - k + 1)
    naive = math.factorial(n) - together
    return _item(
        "Permutations & Combinations",
        f"{n} students are to be seated in a row of {n} chairs. A particular "
        f"group of {k} students refuses to sit next to one another — that is, "
        f"no two of the {k} may be adjacent. In how many ways can the seating "
        f"be done?",
        key,
        f"Do not start from {n}! and subtract. 'No two of the {k} adjacent' "
        f"is not the complement of one block, so subtracting "
        f"{together} from {math.factorial(n)} gives {naive}, which is wrong. "
        f"Build the seating the other way. Seat the other {n - k} students "
        f"first: {n - k}! = {others_fact} orders. They leave {gaps} gaps — "
        f"one before the first student, one after the last, and one between "
        f"each neighbouring pair. The {k} restricted students must occupy "
        f"{k} different gaps, one per gap, which can be chosen in "
        f"C({gaps}, {k}) = {gap_choices} ways, and within those gaps they can "
        f"be ordered in {k}! = {inside} ways. So the total is "
        f"{gap_choices} x {inside} x {others_fact} = {key}.",
        f"Seat the unrestricted people first, then drop the restricted ones "
        f"into gaps: it turns 'not adjacent' into 'one per gap'.",
        f"Subtracting the single-block count gives {naive}; that over-counts "
        f"the forbidden seatings where only two of the {k} touch.",
        "Hard",
        ("restrictions", "gaps", "counting"))


# --------------------------------------------------------------------------- #
# devices: counting and de-duplication with the constraint buried in the
# wording. These are what the Notion analysis calls the Indore shape -- "a rule
# you have to find before any arithmetic can start" -- and they are the reason
# the section can be made a notch harder than the 2026 paper without changing
# its topic mix.
# --------------------------------------------------------------------------- #

def sa_buried_constraint(p):
    """Count the integers in a range that satisfy a condition stated obliquely.

    Three passes over a range that has to be built rather than counted, which
    is the point: the arithmetic is trivial once the condition is read
    correctly, and every wrong reading lands on a tempting number.
    """
    rows = [
        (100, 400, 7, 3), (50, 300, 6, 4), (200, 500, 9, 5), (75, 350, 4, 3),
        (150, 600, 8, 3), (80, 320, 5, 2), (120, 480, 11, 3), (60, 360, 9, 4),
        (240, 720, 12, 5), (90, 400, 7, 2),
    ]
    lo, hi, k, extra = rows[p % len(rows)]
    total = hi - lo + 1
    # Integers in the range that are NOT multiples of k and NOT multiples of
    # extra. Counting from the complement with two filters is the real paper's
    # device; one filter is a single subtraction.
    def in_range(m):
        return hi // m - (lo - 1) // m
    mults_k = in_range(k)
    mults_x = in_range(extra)
    both = in_range(k * extra // __import__("math").gcd(k, extra))
    banned = mults_k + mults_x - both
    key = total - banned
    assert key > 0, (lo, hi, k, extra, key)
    return _item(
        "Number System",
        f"In the range {lo} to {hi}, both ends included, a number is to be "
        f"tested against two divisors at once, {k} and {extra}. How many numbers "
        f"in that range leave a non-zero remainder under both divisions, that "
        f"is, are divisible by neither {k} nor {extra}?",
        key,
        f"The range holds {hi} - {lo} + 1 = {total} integers. Counting the "
        f"multiples by listing them is avoidable: the multiples of {k} up to "
        f"{hi} number floor({hi}/{k}) = {hi // k}, and those below {lo} number "
        f"floor(({lo} - 1)/{k}) = {(lo - 1) // k}. The difference, {mults_k}, is "
        f"the count inside the range. The same count for {extra} is {mults_x}. "
        f"The integers divisible by both are the multiples of their least common "
        f"multiple, which number {both}, and those have been taken out twice. So "
        f"the divisible count is {mults_k} + {mults_x} - {both} = {banned}, and "
        f"the integers divisible by neither are {total} - {banned} = {key}.",
        f"Count the multiples inside a range as floor(hi/{k}) - "
        f"floor((lo-1)/{k}); never multiply an average density by the width.",
        f"Adding the two counts, {mults_k} + {mults_x} = {mults_k + mults_x}, "
        f"which double-counts the {both} multiples of {k * extra // __import__('math').gcd(k, extra)}.",
        "Hard",
        ("counting", "number system", "dedup"))


def sa_digit_constraint(p):
    """Count numbers in a range that contain a digit -- by the complement."""
    rows = [(1, 999, 7), (1, 999, 3), (100, 999, 5), (1, 499, 4),
            (1, 999, 9), (200, 799, 2)]
    lo, hi, bad = rows[p % len(rows)]
    avoids = sum(1 for x in range(lo, hi + 1) if str(bad) not in str(x))
    total = hi - lo + 1
    key = total - avoids
    assert key > 0
    return _item(
        "Number System",
        f"How many integers from {lo} to {hi}, both included, contain the "
        f"digit {bad} at least once when written in decimal?",
        key,
        f"Counting the numbers that do contain {bad} directly means "
        f"separating positions, and a number like {bad}{bad} then gets counted "
        f"twice. Count the complement. Of the {total} integers in the range, "
        f"{avoids} are written without the digit {bad} anywhere, so "
        f"{total} - {avoids} = {key} contain it at least once.",
        f"When a question says 'at least one', count the numbers that avoid "
        f"the thing and subtract from the total.",
        f"Adding the count with {bad} in the units place to the count with "
        f"{bad} in the tens place, which double counts {bad}{bad}.",
        "Hard",
        ("counting", "number system", "complement"))


def sa_remainder_chain(p):
    """A remainder question where the modulus has to be built from the wording."""
    rows = [(3, 7, 2024), (2, 9, 2025), (5, 11, 2023), (4, 13, 2026),
            (7, 10, 2024), (6, 7, 2025)]
    rate, mod, year = rows[p % len(rows)]
    key = pow(rate, year, mod)
    cycle = 1
    v = rate % mod
    while pow(rate, cycle, mod) != 1:
        cycle += 1
        if cycle > mod + 2:
            break
    return _item(
        "Number System",
        f"A number leaves remainder {rate} when divided by {mod}. What "
        f"remainder does its {year}th power leave when divided by {mod}?",
        key,
        f"The base reduces to {rate} modulo {mod}, so the question is the "
        f"remainder of {rate}^{year} modulo {mod}. The powers of {rate} modulo "
        f"{mod} repeat with period {cycle}: "
        f"{', '.join(f'{rate}^{i} = {pow(rate, i, mod)}' for i in range(1, min(cycle, 5) + 1))}"
        f". Since {year} leaves remainder {year % cycle} on division by "
        f"{cycle}, the answer is the same as {rate}^{year % cycle or cycle}, "
        f"which is {key}.",
        f"Reduce the exponent modulo the period of the base, not modulo the "
        f"modulus.",
        f"Reducing {year} modulo {mod} instead of modulo the period {cycle}, "
        f"which lands on the wrong power.",
        "Hard",
        ("number system", "cycles", "remainders"))


def sa_perc_reverse(p):
    """Two percentage moves that cancel: the second rate has to be solved for.

    Arithmetic in topic, but not arithmetic in method -- the answer is a rate
    that cannot be read off either step, and the tempting wrong answer (the
    other step's rate) is exactly the number a candidate reaches by assuming
    percentages add. That is the notch above the paper's own percentage items.
    """
    # d = 100u/(100+u) must be a whole number, i.e. (100+u) divides 10000.
    # Only seven rises leave a whole-number reduction, so the caller indexes
    # this table by paper rather than by a shared offset -- otherwise two
    # papers land on the same row and the bank's duplicate gate refuses.
    rows = [(u, 0) for u in (25, 100, 150, 300, 400, 525, 900)]
    rows = [r for r in rows
            if (100 * r[0]) % (100 + r[0]) == 0]
    up, _ = rows[p % len(rows)]
    # price rises by up%, then falls by d%, ending where it began:
    # (1 + up/100)(1 - d/100) = 1  =>  d = 100 * up / (100 + up)
    key = F(100 * up, 100 + up)
    assert key.denominator == 1, (up, key)
    key = key.numerator
    return _item(
        "Arithmetic — Percentages",
        f"The price of an article is increased by {up}%, and the new price is "
        f"then reduced by a single percentage so that the price returns to "
        f"exactly where it started. What is the percentage of the reduction?",
        key,
        f"Percentages do not add, so the reduction is not {up}%. Write the two "
        f"moves as multipliers: the increase makes the price "
        f"1 + {up}/100 = {F(100 + up, 100)}, and the reduction multiplies that "
        f"by (1 - d/100). Returning to the starting price means the product is "
        f"1, so 1 - d/100 = {F(100, 100 + up)}, giving d/100 = "
        f"{F(up, 100 + up)} and d = {key}%. Because the rise was taken on a "
        f"smaller base than the fall, the fall percentage is always the "
        f"smaller of the two.",
        f"A rise of r% is undone by a fall of 100r/(100+r)%: invert the "
        f"multiplier, do not negate it.",
        f"Answering {up}%, which assumes the two percentages cancel by "
        f"adding to zero.",
        "Hard",
        ("percentages", "reverse", "multipliers"))


def sa_seat_apart(p):
    """Seat n people so that none of k named people touch: gapped insertion.

    Kept as its own generator (rather than folded into sa_counting) because it
    is the shape the paper's short-answer section is built around: the rule has
    to be found before any arithmetic starts, and the obvious method -- count
    everything and subtract the block -- is wrong for k >= 3.
    """
    # Distinct (n, k) pairs, so no two papers trip the bank's duplicate gate.
    rows = [(6, 2), (7, 3), (8, 3), (5, 3), (7, 2), (6, 3), (9, 4)]
    # An explicit map. These rows were read by `p % 6` and callers pass
    # paper * 2 + 1, so paper 6 -- whose call is 13 -- landed on exactly the row
    # paper 3 used. Appending a seventh row does not fix that on its own:
    # 13 mod 7 is still a row someone else already prints. The three shipped
    # mocks keep rows 3, 5 and 1; paper 6 takes row 6.
    n, k = rows[{3: 3, 5: 5, 7: 1, 13: 6}.get(p, p % len(rows))]
    key = math.comb(n - k + 1, k) * math.factorial(k) * math.factorial(n - k)
    naive = math.factorial(n) - math.factorial(k) * math.factorial(n - k + 1)
    return _item(
        "Permutations & Combinations",
        f"{n} people are to be seated in a row of {n} chairs. A group of {k} "
        f"of them will not sit in adjacent chairs, and no two members of the "
        f"group may be adjacent to each other. In how many ways can the "
        f"seating be done?",
        key,
        f"Build the row instead of correcting it. Seat the other {n - k} "
        f"people first: {n - k}! = {math.factorial(n - k)} orders, which leave "
        f"{n - k + 1} gaps. The {k} members of the group must take {k} "
        f"different gaps, one person per gap, which is "
        f"C({n - k + 1}, {k}) = {math.comb(n - k + 1, k)} ways, and they can be "
        f"ordered inside their gaps in {k}! = {math.factorial(k)} ways. The "
        f"product is {key}. Subtracting the single-block count gives {naive} "
        f"instead, and that is wrong for {k} >= 3: it leaves in every seating "
        f"where exactly two of the group touch.",
        f"Seat the unrestricted people first, then place the restricted ones "
        f"one per gap.",
        f"Subtracting {math.factorial(k) * math.factorial(n - k + 1)} from "
        f"{math.factorial(n)} gives {naive}, which treats 'no two adjacent' as "
        f"the complement of one block.",
        "Hard",
        ("counting", "seating", "gaps"))


PROB_ROWS = [(3, 2, 2), (4, 2, 2), (5, 3, 2), (4, 3, 2), (6, 3, 2), (5, 4, 3)]


def sa_probability(p):
    """Conditional probability on a small space, by complement. Moderate."""
    red, blue, draw = PROB_ROWS[p % len(PROB_ROWS)]
    total = math.comb(red + blue, draw)
    none = math.comb(blue, draw)
    frac = F(total - none, total)
    key = frac.numerator
    assert frac.numerator < frac.denominator, (red, blue, draw)
    return _item(
        "Probability",
        f"A bag holds {red} red and {blue} blue balls. {draw} balls are drawn "
        f"at random, without replacement. The probability that at least one of "
        f"them is red, written in its lowest terms, has what numerator?",
        key,
        f"Count the complement, because 'at least one red' has more cases "
        f"than 'no red'. There are C({red + blue}, {draw}) = {total} equally "
        f"likely draws, and C({blue}, {draw}) = {none} of them keep every ball "
        f"blue. So the probability is ({total} - {none})/{total} = {frac}, "
        f"whose numerator is {key}.",
        "'At least one' is one minus 'none of them'.",
        f"Counting the draws with exactly one red and forgetting the ones "
        f"with two.",
        "Moderate",
        ("conditional", "complement"))


MATRIX_ROWS = []
for _r1 in [(2, 3), (5, 1), (1, 2), (4, 1), (3, 2), (6, 1), (4, 3), (5, 2)]:
    for _r2 in [(1, 2), (2, 3), (3, 1), (4, 1), (1, 5), (2, 4), (3, 4), (5, 1)]:
        _det = _r1[0] * _r2[1] - _r1[1] * _r2[0]
        if _det > 0:
            MATRIX_ROWS.append((_r1, _r2, _det))


def sa_matrices(p):
    """A determinant of a product under a scalar multiple. Moderate.

    "What is det(kA)" is one rule and one multiplication. Asking for
    det(2A) x det(B^-1) x det(A) needs three rules -- the scalar power, the
    product rule and the inverse rule -- and the order they are applied in
    does not change the answer, which is what makes it a fair two-minute item
    rather than a recall test.
    """
    (a, b), (c, d), det = MATRIX_ROWS[p % len(MATRIX_ROWS)]
    k = 2 + p % 2
    det_b = det + (2 + p % 5)          # an unrelated but stated determinant
    # det(kA) * det(B^-1) * det(A) = k^2 det(A) * (1/det_b) * det(A)
    # choose det_b dividing k^2 det^2 exactly
    while (k * k * det * det) % det_b:
        det_b += 1
    key = (k * k * det * det) // det_b
    assert (k * k * det * det) % det_b == 0
    return _item(
        "Matrices & Determinants",
        f"A is the 2 x 2 matrix with first row ({a}, {b}) and second row "
        f"({c}, {d}), and B is an invertible 2 x 2 matrix with determinant "
        f"{det_b}. What is the value of det({k}A) x det(B inverse) x det(A)?",
        key,
        f"Three rules in sequence. det(A) = {a} x {d} - {b} x {c} = "
        f"{a * d} - {b * c} = {det}. Scaling every entry by {k} multiplies "
        f"the determinant by {k}^2 = {k * k}, so det({k}A) = {k * k * det}. "
        f"The inverse's determinant is the reciprocal, 1/{det_b}. The product "
        f"is therefore {k * k * det} x (1/{det_b}) x {det} = {key}.",
        f"det(kA) = k^n det(A), det(B inverse) = 1/det(B), and determinants "
        f"multiply under matrix multiplication.",
        f"Scaling the determinant by {k} instead of {k}^2, which answers "
        f"{k * det * det // det_b if (k * det * det) % det_b == 0 else str(k * det) + ' x det(A)/det(B)'}.",
        "Moderate",
        ("determinant", "scalar multiple", "inverse"))


# --------------------------------------------------------------------------- #
# the data-arrangement set: three linked short answers on one grid
# --------------------------------------------------------------------------- #
# 2026 carried a three-question arrangement in the short-answer section, and
# this repo's mocks had none. Each set below was found by exhaustive search over
# all 120 floor orderings and is the ONLY ordering its clues permit, so the set
# has a single answer key rather than a debate.

FLOOR_GRIDS = [
    {
        "people": ("Amit", "Bela", "Chirag", "Divya", "Esha"),
        "floors": (3, 2, 1, 5, 4),
        "clues": ("Amit lives exactly two floors above Chirag. Amit lives "
                  "immediately above Bela. Divya lives exactly two floors "
                  "above Amit."),
        "tests": (("two", 0, 2), ("adj", 0, 1), ("two", 3, 0)),
    },
    {
        "people": ("Ravi", "Sana", "Tarun", "Uma", "Varun"),
        "floors": (1, 5, 4, 3, 2),
        "clues": ("Tarun lives exactly two floors above Varun. Uma lives "
                  "exactly two floors above Ravi. Varun does not live on the "
                  "ground floor. Sana lives above Tarun."),
        "tests": (("two", 2, 4), ("two", 3, 0), ("not1", 4), ("above", 1, 2)),
        "extra": "Varun does not live on the ground floor.",
    },
    {
        "people": ("Jaya", "Karan", "Lata", "Manav", "Nisha"),
        "floors": (2, 3, 5, 1, 4),
        "clues": ("Jaya lives above Manav. Jaya does not live on the top "
                  "floor. Lata lives exactly two floors above Karan. Karan "
                  "lives above Jaya."),
        "tests": (("above", 0, 3), ("nottop", 0), ("two", 2, 1), ("above", 1, 0)),
    },
    {
        "people": ("Pooja", "Qadir", "Rohan", "Sneha", "Vikram"),
        "floors": (4, 1, 3, 5, 2),
        "clues": ("Sneha lives on the top floor. Pooja lives exactly two "
                  "floors above Vikram. Sneha lives above Pooja. Rohan lives "
                  "exactly two floors below Sneha."),
        "tests": (("on", 3, 5), ("two", 0, 4), ("above", 3, 0), ("two", 3, 2)),
    },
    {
        "people": ("Aarav", "Bhavna", "Chetan", "Deepa", "Farhan"),
        "floors": (1, 4, 2, 5, 3),
        "clues": ("Bhavna lives immediately above Farhan. Aarav lives on the "
                  "ground floor. Deepa lives exactly two floors above Farhan. "
                  "Chetan lives immediately above Aarav."),
        "tests": (("adj", 1, 4), ("on", 0, 1), ("two", 3, 4), ("adj", 2, 0)),
    },
    # A sixth grid, appended. Five grids and (paper - 1) wrapped paper 6 back
    # onto the first, reprinting paper 1's three-floor question. The clues state
    # exactly the tests below: Olga on top, Seema on 3, Naveen immediately above
    # Priti -- and those three pin one grid out of 120, checked by
    # _orderings_satisfying in the module-level assertion.
    {
        "people": ("Naveen", "Olga", "Priti", "Rahul", "Seema"),
        "floors": (2, 5, 1, 4, 3),
        "clues": ("Olga lives on the top floor. Seema lives on floor 3. Naveen "
                  "lives immediately above Priti."),
        "tests": (("on", 1, 5), ("on", 4, 3), ("adj", 0, 2)),
    },
]


def _passes(test, floors):
    kind = test[0]
    if kind == "on":
        return floors[test[1]] == test[2]
    if kind == "adj":                      # person a immediately above b
        return floors[test[1]] == floors[test[2]] + 1
    if kind == "two":                      # person a exactly two floors above b
        return floors[test[1]] == floors[test[2]] + 2
    if kind == "above":
        return floors[test[1]] > floors[test[2]]
    if kind == "not1":
        return floors[test[1]] != 1
    if kind == "nottop":
        return floors[test[1]] != 5
    raise ValueError(kind)


def _orderings_satisfying(grid):
    from itertools import permutations
    return [order for order in permutations(range(1, 6))
            if all(_passes(t, order) for t in grid["tests"])]


for _g in FLOOR_GRIDS:
    # The printed floors and the printed clues must describe the same grid...
    assert all(_passes(t, _g["floors"]) for t in _g["tests"]), _g["people"]
    # ...and that grid must be the only one the clues allow.
    _sols = _orderings_satisfying(_g)
    assert len(_sols) == 1, ("clues do not pin one grid: "
                             + " ".join(_g["people"]) + f" ({len(_sols)})")


def sa_arrangement(p):
    """Three short answers on one floor grid, as the 2026 paper printed them."""
    # An explicit map, so the five grids that shipped keep their papers and
    # the fourth paper takes the sixth. A modulo alone sent paper 6 to grid 0.
    grid = FLOOR_GRIDS[{0: 0, 1: 1, 2: 2, 5: 5}.get(p, p % len(FLOOR_GRIDS))]
    people = grid["people"]
    floors = {person: floor for person, floor in zip(people, grid["floors"])}
    assert _orderings_satisfying(grid) == [grid["floors"]], grid["people"]
    grid_text = ", ".join(f"floor {fl}: {person}"
                          for person, fl in sorted(floors.items(),
                                                   key=lambda kv: kv[1]))
    stem = (f"Five people — {', '.join(people[:-1])} and {people[-1]} — live "
            f"on the five floors of a building numbered 1 (ground) to 5 "
            f"(top), one person to a floor. {grid['clues']}")
    first = people[0]
    # Pick the partner with the widest separation, so "how many floors between"
    # has an answer worth reasoning about rather than a bare zero.
    second = max(people[1:], key=lambda person: abs(floors[person] - floors[first]))
    gap = abs(floors[first] - floors[second])
    tag = f"arrangement-{grid['people'][0].lower()}"

    q1 = _item(
        "Logical Reasoning — Arrangement",
        f"{stem}\n\nWhich floor does {first} live on?",
        floors[first],
        f"The clues pin exactly one arrangement. Placing {first} from the "
        f"first clue and filling the rest against the other two gives "
        f"{grid_text}. So {first} lives on floor {floors[first]}.",
        "Place the fixed clue first, then fill floor by floor.",
        f"Reading 'two floors above' as two positions away in the list rather "
        f"than two floor numbers apart; {second} is on floor "
        f"{floors[second]}.",
        "Moderate",
        ("arrangement", "set of 3"))
    q2 = _item(
        "Logical Reasoning — Arrangement",
        f"{stem}\n\nHow many floors lie strictly between the floor {first} "
        f"lives on and the floor {second} lives on?",
        gap - 1,
        f"The grid is {grid_text}, so {first} is on {floors[first]} and "
        f"{second} on {floors[second]}. The floors strictly between them are "
        f"{gap - 1} in number — the difference of the floor numbers counts one "
        f"endpoint that 'between' excludes.",
        "Once the grid is fixed, every sub-question is a read-off.",
        f"Answering {gap}, the difference of the floor numbers, which counts "
        f"one endpoint.",
        "Easy",
        ("arrangement", "set of 3"))
    q3 = _item(
        "Logical Reasoning — Arrangement",
        f"{stem}\n\nWhat is the sum of the floor numbers of {first} and "
        f"{second}?",
        floors[first] + floors[second],
        f"From {grid_text}: {first} is on {floors[first]} and {second} on "
        f"{floors[second]}, so the sum is {floors[first] + floors[second]}. "
        f"The arrangement is worth fixing once and reading three times, which "
        f"is what the paper's own grouped questions reward.",
        "Solve the grid once; three questions then read off it.",
        f"Using the gap between them ({gap}) in place of the two floor "
        f"numbers.",
        "Easy",
        ("arrangement", "set of 3"))
    for q in (q1, q2, q3):
        q["set"] = tag
    return [q1, q2, q3]
