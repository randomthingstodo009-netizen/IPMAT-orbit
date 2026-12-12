"""Exam Mock 07 — the quant half, authored to the 2026 shape at IMS level.

Why this file exists
--------------------
The four shipped mocks are dealt from a stock of nineteen short-answer shapes
and eighteen multiple-choice templates. That stock cannot fill a fifth paper
without reprinting the other four, which is the defect `mock_clone_gate.py`
measures. So this paper's forty-five quant questions are written out here.

The two inputs
--------------
They disagree, so here is how the disagreement was settled.

* The real Indore papers 2022-2026 set the SHAPE: fifteen short answers, thirty
  multiple choice, five of those one caselet. Its short-answer section is the
  easiest of the three, and it is arithmetic-led (5 arithmetic, 4 algebra, 1
  geometry, 1 number system, 4 modern in 2026).

* The IMS mock supplied for reference sets the LEVEL. Its short answers are
  binomial-theorem terms, reciprocal-root sums, infinite matrix traces, integer
  logarithms and a prime-valued quartic -- a notch above what IIM Indore prints.
  Its multiple choice runs to telescoping series, cyclic-circle limits and
  integral-valued inequalities.

  That mock's own short-answer section is algebra-heavy: eight of fifteen,
  against the real paper's four. Following it exactly would rehearse a paper IIM
  Indore does not set, so its topics are kept and its balance is not. Where IMS
  puts algebra in a slot the real paper fills with arithmetic, the slot keeps an
  arithmetic question written at IMS difficulty instead.

The area spread is therefore the 2026 paper's, and every item is graded against
IMS's questions rather than the paper's.

Not a transcription
-------------------
The IMS paper is copyrighted coaching material. Nothing here reproduces its
text. What is borrowed is the calibration -- the kind of question, the level of
machinery, the way the wrong answers are built. Where a device is suggested by a
question IMS uses (a reciprocal-root sum, a matrix trace, a two-graph caselet),
the numbers, wording and working are new, and every key is computed.

Every key is recomputed from its own prompt by `tools/verify_mock07.py`, which
shares no code with this file.
"""
from __future__ import annotations

from fractions import Fraction


# --------------------------------------------------------------------------- #
# item constructors
# --------------------------------------------------------------------------- #

def sa(i, topic, difficulty, prompt, key, explanation, shortcut, trap):
    """One short answer, answerable with digits only."""
    assert str(key).isdigit(), (i, key)
    return {
        "id": f"ind7-sa-{i:02d}",
        "section": "qa-sa",
        "qtype": "sa",
        "topic": topic,
        "difficulty": difficulty,
        "prompt": prompt,
        "answerText": str(key),
        "explanation": explanation,
        "shortcut": shortcut,
        "trap": trap,
        "tags": [topic],
    }


def mcq(i, topic, difficulty, prompt, options, key, explanation,
        shortcut, trap, passage=None):
    """One multiple choice. `key` indexes `options`; positions are balanced later."""
    # Options are text in the bank -- every consumer lowercases them for the
    # duplicate check and prints them as labels -- so numbers are stringified
    # here rather than at each of the thirty call sites.
    options = [str(o) for o in options]
    assert len(options) == 4, (i, options)
    assert len({o.strip() for o in options}) == 4, (i, options)
    # Four different strings is not four different answers: "5/14" and "10/28"
    # are the same number written twice, and this paper shipped that pair until
    # `audit_bank.py` refused it. Compare the values, not the spellings.
    values = set()
    for o in options:
        try:
            values.add(Fraction(o.strip()))
        except (ValueError, ZeroDivisionError):
            values.add(o.strip())
    assert len(values) == 4, (i, "two options are the same amount", options)
    assert 0 <= key < 4, (i, key)
    item = {
        "id": f"ind7-mcq-{i:02d}",
        "section": "qa-mcq",
        "qtype": "mcq",
        "topic": topic,
        "difficulty": difficulty,
        "prompt": prompt,
        "options": list(options),
        "answer": key,
        "explanation": explanation,
        "shortcut": shortcut,
        "trap": trap,
        "tags": [topic],
    }
    if passage is not None:
        item["passage"] = passage
    return item


# --------------------------------------------------------------------------- #
# Short answers — 15
#
# 2026 spread: arithmetic 5, algebra 4, geometry 1, number system 1, modern 4.
# 3 Hard of 15 = 20%, inside the 10-35% level band.
# --------------------------------------------------------------------------- #

def short_answers():
    out = []

    # 1 · arithmetic · Easy ------------------------------------------------ #
    mark, up, down = 1600, 25, 20
    raised = mark * (100 + up) // 100
    sold = raised * (100 - down) // 100
    assert Fraction(mark * (100 + up) * (100 - down), 10000) == sold
    out.append(sa(
        1, "Arithmetic — Percentages", "Moderate",
        f"A trader marks up a bicycle at Rs {mark}. During a festival he raises "
        f"the marked price by {up}% and then offers a discount of {down}% on the "
        f"raised price. What does the bicycle finally sell for, in rupees?",
        sold,
        f"The two percentages act on different amounts, so they do not cancel. "
        f"The raised price is {mark} x {100 + up}/100 = {raised}. The discount "
        f"falls on that raised price, not on {mark}: {raised} x "
        f"{100 - down}/100 = {sold}. The single factor is "
        f"{100 + up} x {100 - down} over 10000, and {mark} times that is {sold}.",
        "Successive changes multiply: (100 + a)(100 - b)/10000 in one step.",
        f"Applying both percentages to {mark} and answering "
        f"{mark * (100 + up - down) // 100}."))

    # 2 · arithmetic · Moderate -------------------------------------------- #
    # Three rates at once: two filling, one draining at half of the slower
    # filler, and a tank that does not start empty. The first version started
    # the tank half full, which put the answer at 4.5 hours in a section that
    # only accepts whole numbers, and the key rounded it down to 4. Starting
    # one third full keeps every number exact: the net rate is 1/9 an hour and
    # two thirds of a tank remains, so the time is 6 hours.
    fill_a, fill_b = 12, 18
    drain = 2 * fill_b          # half of B's rate, expressed as a fill time
    net = Fraction(1, fill_a) + Fraction(1, fill_b) - Fraction(1, drain)
    assert net == Fraction(1, 9), net
    remaining = Fraction(2, 3)
    hours = remaining / net
    assert hours == 6, hours
    out.append(sa(
        2, "Arithmetic — Time & Work", "Moderate",
        f"Pipe A fills a tank in {fill_a} hours and pipe B fills it in "
        f"{fill_b} hours. A drain empties the tank at half the rate of pipe B. "
        f"All three are opened together on a tank that is already one third "
        f"full. How many hours pass before the tank is full?",
        int(hours),
        f"In one hour A adds 1/{fill_a} of the tank and B adds 1/{fill_b}. The "
        f"drain runs at half of B's rate, which is 1/{drain}, and it is taken "
        f"away: 1/{fill_a} + 1/{fill_b} - 1/{drain} = "
        f"{Fraction(1, fill_a)} + {Fraction(1, fill_b)} - "
        f"{Fraction(1, drain)} = {net} of the tank an hour. The tank is one "
        f"third full, so {remaining} of it remains, and at {net} an hour that "
        f"takes {remaining} / {net} = {hours} hours.",
        "Add the rates with the drain negative, then divide the volume still "
        "missing by the net rate.",
        f"Using the whole tank as the volume to fill and answering "
        f"{Fraction(1) / net}, which ignores the third already there."))

    # 3 · arithmetic · Easy ------------------------------------------------ #
    # The original asked for the water to be added to reach 3 : 2 from 3 : 1,
    # a two-stage scale. With genuinely easy items needed, this is the straight
    # alligation step: the ratio of two components against their total.
    milk = 30
    out.append(sa(
        3, "Arithmetic — Mixtures & Alligation", "Easy",
        f"A can holds 40 litres in which milk and water are in the ratio 3 : 1. "
        f"How many litres of milk does the can hold?",
        milk,
        f"The ratio 3 : 1 makes 3 + 1 = 4 parts, and those 4 parts are 40 "
        f"litres, so one part is 10 litres. Milk is three parts, so it accounts "
        f"for 3 x 10 = {milk} litres, and the remaining 10 litres are water.",
        "Add the parts of the ratio, divide the total by that, then multiply.",
        f"Reporting one part, 10, which is the water and not the milk."))

    # 4 · arithmetic · Easy ------------------------------------------------ #
    # The compound-minus-simple version is two interests and a subtraction:
    # rigorous, but not easy, and the SA section has to keep easy items in it.
    # This is plain simple interest, one product and one division.
    principal, rate, years = 8000, 10, 2
    si = principal * rate * years // 100
    assert si == 1600
    out.append(sa(
        4, "Arithmetic — Interest", "Easy",
        f"Rs {principal} is lent at {rate}% simple interest a year for {years} "
        f"years. How much interest, in rupees, is earned in total?",
        si,
        f"Simple interest does not compound, so it is principal times rate times "
        f"time over 100: {principal} x {rate} x {years} / 100 = {si} rupees. The "
        f"same {principal * rate // 100} is earned each year and there are "
        f"{years} years, giving {si}.",
        "Simple interest is P x R x T / 100, applied to the original sum.",
        f"Compounding the second year and answering "
        f"{principal * ((100 + rate) ** 2) // 10000 - principal}."))

    # 5 · arithmetic · Hard ------------------------------------------------ #
    fast, slow, lead = 8, 6, 200
    catch = Fraction(lead, fast - slow)
    assert catch.denominator == 1
    out.append(sa(
        5, "Arithmetic — Time, Speed & Distance", "Moderate",
        f"On a long straight road P cycles at {fast} m/s and Q at {slow} m/s in "
        f"the same direction. P starts {lead} m behind Q. After how many seconds "
        f"does P draw level with Q?",
        int(catch),
        f"P gains on Q at {fast} - {slow} = {fast - slow} m/s, and must make up "
        f"{lead} m. That takes {lead}/{fast - slow} = {int(catch)} seconds. As a "
        f"check, P covers {fast} x {int(catch)} = {fast * int(catch)} m in that "
        f"time and Q covers {slow} x {int(catch)} = {slow * int(catch)} m; the "
        f"difference is {lead} m, the original gap.",
        "Time to close a gap = gap / relative speed.",
        f"Dividing the gap by P's own speed, as if Q stood still."))

    # 6 · algebra · Moderate ----------------------------------------------- #
    # Was p + q and pq into p^2 + q^2, one substitution. Now the roots are only
    # known up to an order and a difference, so the candidate has to use the sum
    # and the difference together.
    sum_r, diff_r = 9, 5
    big, small = Fraction(sum_r + diff_r, 2), Fraction(sum_r - diff_r, 2)
    assert big * small == 14 and big ** 2 + small ** 2 == 53
    out.append(sa(
        6, "Algebra — Quadratic Equations", "Moderate",
        f"The two roots p and q of a quadratic satisfy p + q = {sum_r} and "
        f"p - q = {diff_r}, with p the larger. Find the value of "
        f"p^2 + q^2 - pq.",
        int(big ** 2 + small ** 2 - big * small),
        f"Adding the two relations gives 2p = {sum_r + diff_r}, so p = "
        f"{big}, and subtracting gives 2q = {sum_r - diff_r}, so q = {small}. "
        f"Then p^2 + q^2 = {big ** 2} + {small ** 2} = "
        f"{big ** 2 + small ** 2} and pq = {big * small}, so the answer is "
        f"{big ** 2 + small ** 2} - {big * small} = "
        f"{int(big ** 2 + small ** 2 - big * small)}. The shortcut is that "
        f"p^2 + q^2 = ((p+q)^2 + (p-q)^2)/2, which needs no individual roots.",
        "Halve the sum and difference of the two relations to get the roots, or "
        "combine the relations directly.",
        f"Using p^2 + q^2 = (p+q)^2 - 2pq with pq unknown, or answering "
        f"{big ** 2 + small ** 2} and forgetting the pq term."))

    # 7 · algebra · Moderate ----------------------------------------------- #
    # Was a single base change. Now two base changes and an exponent to undo.
    x7 = 243
    # log_9(243) = 2.5 and 0.5 log_3(243) = 2.5, so the left side is 6.
    assert Fraction(5, 2) + Fraction(5, 2) + 1 == 6
    out.append(sa(
        7, "Algebra — Logarithms", "Moderate",
        f"A positive number x satisfies log base 9 of x, plus one half of log "
        f"base 3 of x, plus 1, equals 6. Find x.",
        x7,
        f"Put both logarithms over base 3. Since 9 = 3^2, log base 9 of x is "
        f"(1/2) log base 3 of x, so the equation reads (1/2)L + (1/2)L + 1 = 6, "
        f"where L is log base 3 of x. That gives L = 5, so x = 3^5 = {x7}. "
        f"Check: log base 9 of {x7} is 5/2 = 2.5, one half of log base 3 of "
        f"{x7} is 5/2 = 2.5, and 2.5 + 2.5 + 1 = 6.",
        "Convert every logarithm to the smallest base; the two halves then add "
        "to a whole one.",
        f"Reading the equation as (3/2)L = 6 and answering 3^4 = 81."))

    # 8 · algebra · Hard --------------------------------------------------- #
    # Reading tr(A^2) off two products and adding 2det(A) is one substitution
    # once A^2 is formed. This adds a second matrix and asks for a difference
    # that cannot be got from A alone, so both squares and both determinants
    # have to be formed before anything can be subtracted.
    a11, a12, a21, a22 = 5, 2, 7, 3
    b11, b12, b21, b22 = 4, 1, 6, 2
    trA2 = a11 ** 2 + a12 * a21 + a21 * a12 + a22 ** 2
    trB2 = b11 ** 2 + b12 * b21 + b21 * b12 + b22 ** 2
    detA = a11 * a22 - a12 * a21
    detB = b11 * b22 - b12 * b21
    assert (trA2, trB2, detA, detB) == (62, 32, 1, 2), (trA2, trB2, detA, detB)
    key8 = (trA2 + 2 * detA) - (trB2 + 2 * detB)
    assert key8 == 28, key8
    out.append(sa(
        8, "Algebra — Matrices", "Hard",
        f"A is the 2 x 2 matrix whose rows are ({a11}, {a12}) and ({a21}, {a22}); "
        f"B is the matrix whose rows are ({b11}, {b12}) and ({b21}, {b22}). For "
        f"each matrix form the trace of its square, then add twice its "
        f"determinant. By how much does the figure for A exceed the figure for "
        f"B?",
        key8,
        f"Squaring A: the top-left entry of A^2 is {a11}x{a11} + {a12}x{a21} = "
        f"{a11 ** 2 + a12 * a21}, and the bottom-right is {a21}x{a12} + "
        f"{a22}x{a22} = {a21 * a12 + a22 ** 2}, so the trace of A^2 is "
        f"{trA2}. The determinant of A is {a11}x{a22} - {a12}x{a21} = "
        f"{a11 * a22} - {a12 * a21} = {detA}, so A's figure is {trA2} + "
        f"{2 * detA} = {trA2 + 2 * detA}. For B the top-left entry of B^2 is "
        f"{b11 ** 2 + b12 * b21} and the bottom-right is "
        f"{b21 * b12 + b22 ** 2}, giving a trace of {trB2}; the determinant is "
        f"{b11}x{b22} - {b12}x{b21} = {detB}, so B's figure is {trB2} + "
        f"{2 * detB} = {trB2 + 2 * detB}. The difference is "
        f"{trA2 + 2 * detA} - {trB2 + 2 * detB} = {key8}.",
        "The trace of A^2 is the sum of the two diagonal entries of A^2, each a "
        "sum of two products; the determinant is the cross difference.",
        f"Using tr(A)^2 = (trace of A)^2 = {a11 + a22}^2 = {(a11 + a22) ** 2}, "
        f"which is not the trace of A^2 because it silently adds 2det(A)."))

    # 9 · geometry · Easy --------------------------------------------------- #
    # The hexagon-in-a-circle version wanted six times a half r-squared sine 60,
    # trigonometry on top of a formula, while carrying the label Easy. This asks
    # for the interior angle of a regular polygon: one formula, applied once.
    sides = 9
    angle = (sides - 2) * 180 // sides
    assert angle == 140
    out.append(sa(
        9, "Geometry — Polygons", "Easy",
        f"A regular polygon has {sides} sides. What is the size of each interior "
        f"angle, in degrees?",
        angle,
        f"The interior angles of any polygon with n sides add to (n - 2) x 180, "
        f"so here they add to {sides - 2} x 180 = {(sides - 2) * 180} degrees. A "
        f"regular polygon divides that equally, so each angle is "
        f"{(sides - 2) * 180} / {sides} = {angle} degrees.",
        "Interior angles sum to (n - 2) x 180; divide by n when regular.",
        f"Using the exterior angle, {360 // sides} degrees, which is the turn at "
        f"each corner rather than the interior angle."))

    # 10 · number system · Moderate ---------------------------------------- #
    # The >100 filter made this a list-and-check after the formula. It is now
    # the formula alone, which is a bankable item: factorise, halve each
    # exponent, multiply.
    N = 2 ** 4 * 3 ** 3 * 5 ** 2
    sq = [d for d in range(1, N + 1)
          if N % d == 0 and round(d ** 0.5) ** 2 == d]
    assert len(sq) == 12, len(sq)
    out.append(sa(
        10, "Number System — Divisors", "Easy",
        f"A number is written in prime powers as 2^4 x 3^3 x 5^2. How many of "
        f"its divisors are perfect squares?",
        len(sq),
        f"A divisor is a perfect square exactly when every exponent in it is "
        f"even. The exponent of 2 may be 0, 2 or 4 (three choices), the "
        f"exponent of 3 may be 0 or 2 (two), and the exponent of 5 may be 0 or 2 "
        f"(two). So there are 3 x 2 x 2 = {len(sq)} square divisors: "
        f"{', '.join(map(str, sq))}.",
        "Halve each exponent and add one; multiply the three counts.",
        f"Counting divisors with all exponents from 0 to the maximum, which "
        f"gives 5 x 4 x 3 = 60 and includes the non-squares."))

    # 11 · modern · Easy --------------------------------------------------- #
    hours = [11, 12, 13, 14, 15, 19, 21]
    n = len(hours)
    mean = Fraction(sum(hours), n)
    median = hours[n // 2]
    assert mean.denominator == 1, mean
    assert int(mean) - median == 1
    out.append(sa(
        11, "Statistics — Mean & Median", "Moderate",
        f"Seven shops reported daily footfall as "
        f"{', '.join(str(v) for v in hours[:-1])} and {hours[-1]}. By how much "
        f"does the mean exceed the median, in customers?",
        int(mean) - median,
        f"Seven values in order are {', '.join(map(str, hours))}, so the median "
        f"is the fourth, {median}. Their sum is {sum(hours)}, so the mean is "
        f"{sum(hours)}/7 = {mean}. The mean exceeds the median by {int(mean)} - "
        f"{median} = {int(mean) - median}.",
        "For seven ordered values the median is simply the fourth; the mean "
        "needs only the sum.",
        f"Taking the fourth value of the list as printed rather than in order."))

    # 12 · modern · Easy ---------------------------------------------------- #
    # The inclusion-exclusion version needs a lowest common denominator and a
    # complement. This is one intersection from a stated overlap, which is the
    # easy end of the same topic.
    total, french, german, both = 60, 32, 27, 11
    neither = total - (french + german - both)
    assert neither == 12
    out.append(sa(
        12, "Set Theory — Sets & Counting", "Easy",
        f"In a class of {total} students, {french} study French, {german} study "
        f"German, and {both} study both. How many study neither language?",
        neither,
        f"Students who study at least one language number {french} + {german} - "
        f"{both} = {french + german - both}, because the {both} who study both "
        f"have been counted twice and must be taken out once. The rest of the "
        f"class, {total} - {french + german - both} = {neither}, study neither.",
        "Add the two sets, subtract the overlap, then subtract from the total.",
        f"Answering {total - french - german}, which leaves the overlap counted "
        f"twice and gives {total - french - german}."))

    # 13 · modern · Hard --------------------------------------------------- #
    # Cards: red or picture. 26 red, 12 picture, 6 red picture.
    red, picture, both_cards, deck = 26, 12, 6, 52
    fav = red + picture - both_cards
    frac = Fraction(fav, deck)
    assert frac == Fraction(8, 13), frac
    out.append(sa(
        13, "Probability", "Moderate",
        f"One card is drawn at random from a standard pack of {deck}. Four "
        f"suits of thirteen, and the picture cards are the jack, queen and king. "
        f"What is the probability that the card is red or a picture card? Give "
        f"the numerator plus the denominator of the answer in its lowest terms.",
        frac.numerator + frac.denominator,
        f"There are {red} red cards and {picture} picture cards, but {both_cards} "
        f"of them -- the red picture cards -- are counted twice, so the "
        f"favourable count is {red} + {picture} - {both_cards} = {fav}. The "
        f"probability is {fav}/{deck} = {frac} in lowest terms, and "
        f"{frac.numerator} + {frac.denominator} = "
        f"{frac.numerator + frac.denominator}.",
        "Count the overlap out: P(A or B) = P(A) + P(B) - P(A and B).",
        f"Adding {red}/{deck} and {picture}/{deck} and getting 19/26."))

    # 14 · modern · Hard ---------------------------------------------------- #
    # Counting the matches and dividing the points shortfall was one division
    # once the all-wins baseline was seen. The teams are now split into two
    # divisions that play all their own matches plus a stated number across, so
    # the match count has to be built in two pieces before the points total can
    # be used at all.
    top, bottom, cross = 5, 4, 3
    win_pts, draw_pts = 3, 1
    within = top * (top - 1) // 2 + bottom * (bottom - 1) // 2
    matches = within + cross
    all_wins = matches * win_pts
    total_pts = 51
    drawn = (all_wins - total_pts) // (win_pts - 2 * draw_pts)
    assert (within, matches, all_wins) == (16, 19, 57), (within, matches)
    assert 2 * matches <= total_pts <= all_wins, (matches, total_pts)
    assert drawn == 6, drawn
    assert all_wins - drawn * (win_pts - 2 * draw_pts) == total_pts
    out.append(sa(
        14, "Logical Reasoning — Tournament", "Hard",
        f"A league has {top} teams in one division and {bottom} in another. Every "
        f"team plays every other team in its own division once, and exactly "
        f"{cross} further matches are played between teams in different "
        f"divisions. A win is worth {win_pts} points and a draw {draw_pts} point "
        f"to each side, and every scheduled match was played. The points awarded "
        f"across the whole league summed to {total_pts}. How many matches were "
        f"drawn?",
        drawn,
        f"Within a division of n teams the matches number n(n-1)/2, so the "
        f"{top}-team division contributes {top * (top - 1) // 2} and the "
        f"{bottom}-team division {bottom * (bottom - 1) // 2}, which is "
        f"{within}. Adding the {cross} cross-division matches gives {matches} "
        f"matches in all. If every one had been won outright the league would "
        f"have awarded {matches} x {win_pts} = {all_wins} points. A drawn match "
        f"awards {2 * draw_pts} points instead of {win_pts}, so it costs "
        f"{win_pts - 2 * draw_pts} against that baseline. The shortfall is "
        f"{all_wins} - {total_pts} = {all_wins - total_pts}, so there were "
        f"{all_wins - total_pts} drawn matches. Check: {matches - drawn} wins "
        f"and {drawn} draws give {matches - drawn} x {win_pts} + {drawn} x "
        f"{2 * draw_pts} = {total_pts}.",
        "Build the match count in pieces first; a draw costs one point against "
        "the all-wins baseline, so the shortfall is the number of draws.",
        f"Treating all {top + bottom} teams as one division and counting "
        f"{(top + bottom) * (top + bottom - 1) // 2} matches, which ignores the "
        f"two-division structure."))

    # 15 · modern · Easy --------------------------------------------------- #
    # A quadratic sequence read off two gaps; one rule, one continuation.
    seq = [k * k + 2 * k for k in range(1, 10)]     # 3, 8, 15, ... 99
    assert seq[:5] == [3, 8, 15, 24, 35], seq
    out.append(sa(
        15, "Sequences & Series", "Easy",
        f"A sequence begins {', '.join(map(str, seq[:5]))} and continues by the "
        f"same rule, in which the gap between consecutive terms grows by 2 each "
        f"time. What is the eighth term?",
        seq[7],
        f"The gaps are {', '.join(str(seq[k + 1] - seq[k]) for k in range(4))}, "
        f"and each gap is 2 more than the one before, so the gaps after these "
        f"are {seq[5] - seq[4]}, {seq[6] - seq[5]} and {seq[7] - seq[6]}. "
        f"Continuing the terms: {', '.join(map(str, seq[:8]))}. The eighth term "
        f"is {seq[7]}. In closed form the nth term is n^2 + 2n, and "
        f"8^2 + 2 x 8 = {seq[7]}.",
        "Second differences constant at 2 means an n^2 rule, here n^2 + 2n.",
        f"Adding 2 to each term instead of to each gap, which gives "
        f"{seq[4] + 2} instead of {seq[7]}."))

    return out


# --------------------------------------------------------------------------- #
# Multiple choice — 30, the last five on one caselet
# --------------------------------------------------------------------------- #

CASELET = (
    "The table gives six months of output and cost for a small unit.\n\n"
    "The six rows are the whole record. 'Units' are finished pieces that passed "
    "inspection; 'rejected' units were made but cannot be sold. Where a question "
    "asks for a whole number of units or whole rupees, round UP to the next "
    "whole number."
)


def multiple_choice():
    import math as _m
    from math import comb, factorial
    out = []

    # ---- recovered from the built paper, 1 to 14 ------------------------- #
    # A bad splice while editing item 15 removed these from this file. They are
    # restored from the built paper verbatim, so the keys and the wording are
    # exactly what the paper already carried.
    out.append(mcq(
        1, "Arithmetic — Profit & Loss", "Easy",
        "A wholesale trader buys an article for Rs 720 and adds a margin of 25% on his cost before passing it to a retailer, who sells it on without changing the price. What does the customer pay, in rupees?",
        ["180", "745", "960", "900"], 3,
        "The trader's margin is 25% of his own cost of 720, which is 720 x 25/100 = 180. The customer pays 720 + 180 = 900, and the retailer adds nothing.",
        "Selling price = cost x (100 + margin%)/100.",
        "Adding 25 rupees rather than 25% of the cost."))

    out.append(mcq(
        2, "Arithmetic — Ratio & Proportion", "Moderate",
        "A school of 480 students admits boys and girls in the fixed ratio 5 : 7, and every place is taken. How many girls are on the rolls?",
        ["280", "200", "40", "440"], 0,
        "The ratio divides the intake into 5 + 7 equal parts, so one part is 480/12 = 40. The girls take 7 of those parts, which is 7 x 40 = 280.",
        "Total divided by the sum of the ratio terms gives one part.",
        "Reporting the number of boys, 200, which is the other share."))

    out.append(mcq(
        3, "Arithmetic — Profit & Loss", "Moderate",
        "A shopkeeper stocked goods worth Rs 1500 and, in a clearance, sold the entire lot at a loss of 20%. To recover what he paid, he must raise his takings by what percentage of the money he actually took?",
        ["30%", "25%", "20%", "15%"], 1,
        "At a 20% loss the takings are 1500 x 80/100 = 1200. He is short by 1500 - 1200 = 300, and the shortfall is measured against the takings, not the cost: 300/1200 = 1/4, which is 25%. Losing a fifth of the cost is not cured by gaining a fifth of the takings.",
        "A loss of a/b on cost needs a gain of a/(b-a) on the takings.",
        "Answering 20% back, because the two bases differ."))

    out.append(mcq(
        4, "Arithmetic — Averages", "Easy",
        "A coach records the shirt numbers of the first 20 players to report, and by coincidence the numbers are exactly 1 to 20, each once. What is the average of those numbers?",
        ["11", "20", "10.5", "10"], 2,
        "The numbers run from 1 to 20 with a constant gap of 1, so their average is the mean of the two extremes: (1 + 20)/2 = 21/2. Check by summing: 20 x 21/2 = 210, and dividing by 20 gives 21/2.",
        "For an evenly spaced run the average is the mean of the first and last.",
        "Answering 10, the middle of 1 to 19, or 11, the middle of 1 to 21."))

    out.append(mcq(
        5, "Algebra — Identities", "Moderate",
        "A positive number x satisfies x + 1/x = 4. Two quantities follow from it: x^2 + 1/x^2 and x^3 + 1/x^3. Without solving for x, by how much does the second exceed the first, and what is their sum?",
        ["14 and 66", "38 and 52", "52 and 66", "38 and 66"], 3,
        "Square the relation: (x + 1/x)^2 = x^2 + 2 + 1/x^2, so x^2 + 1/x^2 = 16 - 2 = 14. For the cube, x^3 + 1/x^3 = (x + 1/x)^3 - 3(x + 1/x) = 64 - 12 = 52. The cube exceeds the square by 38 and the two add to 66.",
        "x^3 + 1/x^3 = (x + 1/x)^3 - 3(x + 1/x); the square is needed on the way but is not the answer.",
        "Stopping at the square, 14, which the question asks for only as part of the answer."))

    out.append(mcq(
        6, "Algebra — Sequences & Series", "Hard",
        "A student is asked to add the terms 1/(1x2), 1/(2x3), 1/(3x4) and so on up to and including 1/(9x10). The answer, in lowest terms, is which of the following?",
        ["9/10", "1", "8/9", "10/11"], 0,
        "Write each term as a difference: 1/(n(n+1)) = 1/n - 1/(n+1). Every 1/(n+1) then cancels the next 1/n, so the whole sum collapses to 1 - 1/10 = 9/10. Writing out the first few terms makes the pattern clear: 1/2 + 1/6 + 1/12, and the running total is always one minus the last term.",
        "Partial fractions turn the sum into a difference of the two ends.",
        "Answering 1, which is the limit of the series and not its 9th partial sum."))

    out.append(mcq(
        7, "Algebra — Indices", "Moderate",
        "The equation 2^(x+1) multiplied by 4^x equals 128 has exactly one real solution. What is x?",
        ["4", "2", "3", "1"], 1,
        "Put everything over base 2: 4^x = 2^(2x), and 128 = 2^7. The left side is then 2^(x+1+2x) = 2^(3x+1), so 3x + 1 = 7 and x = 2. Check: 2^3 x 4^2 = 8 x 16 = 128.",
        "Reduce every power to a single base, then equate the exponents.",
        "Writing 4^x as 2^x, which gives 2x + 1 = 7 and x = 3."))

    out.append(mcq(
        8, "Algebra — Functions", "Moderate",
        "A function is defined for all real t by f(t) = t^2 - 5t + 6. Two values are wanted: f applied twice at 2, written f(f(2)), and f at 3. What is f(f(2)) - f(3)?",
        ["-2", "-4", "6", "0"], 2,
        "f(2) = 4 - 10 + 6 = 0, and then f(f(2)) = f(0) = 0 - 0 + 6 = 6. Separately f(3) = 9 - 15 + 6 = 0. The difference is 6 - 0 = 6. The inner value has to be computed before it can be fed back in, which is the whole point of a composition.",
        "Evaluate inside out: f(2) first, then feed that value back into f.",
        "Answering 0, which is f(2) - f(3) and ignores the composition."))

    out.append(mcq(
        9, "Algebra — Identities", "Easy",
        "Two positive numbers a and b satisfy a + b = 10 and a^3 + b^3 = 370. What is the value of ab?",
        ["1000", "370", "30", "21"], 3,
        "Rearranged, a^3 + b^3 = (a + b)^3 - 3ab(a + b), so 370 = 1000 - 3ab x 10. The correction term is therefore 1000 - 370 = 630, and ab = 630/(3 x 10) = 21. The pair is 3 and 7, and 27 + 343 = 370 confirms both.",
        "a^3 + b^3 = (a + b)^3 - 3ab(a + b), solved for ab.",
        "Answering 1000, which is (a + b)^3 and not a^3 + b^3."))

    out.append(mcq(
        10, "Algebra — Linear Equations", "Moderate",
        "The two digits of a two-digit number differ by 3, and the number itself is four times the sum of its digits. What is the number?",
        ["36", "63", "39", "45"], 0,
        "Write the number as 10a + b with b the larger digit, so b - a = 3. The second condition is 10a + b = 4(a + b), which gives 6a = 3b, so b = 2a. Substituting into b - a = 3 gives 2a - a = 3, so a = 3 and b = 6. The number is 36, and check: its digits differ by 3 and 4 x 9 = 36.",
        "A two-digit number is 10a + b; write both conditions in a and b before solving either.",
        "Answering 63, the same digits reversed, which fails the second condition: 4 x 9 is 36, not 63."))

    out.append(mcq(
        11, "Algebra — Ratio & Proportion", "Hard",
        "Three positive quantities a, b and c are such that a is to b as 3 is to 4, and b is to c as 8 is to 9. In its lowest terms, the ratio of a to c is",
        ["8 : 9", "2 : 3", "1 : 2", "3 : 4"], 1,
        "Scale the first ratio so that b matches: a : b = 3 : 4 = 6 : 8, and with b : c = 8 : 9 the 8 lines up, giving a : b : c = 6 : 8 : 9. Hence a : c = 6 : 9 = 2 : 3. Multiplying the two given ratios gives the same thing: 3/4 x 8/9 = 2/3.",
        "Chain ratios by making the shared term equal in both.",
        "Multiplying 3 by 8 and 4 by 9 without reducing, and answering 24 : 36."))

    out.append(mcq(
        12, "Algebra — Logarithms", "Moderate",
        "A student is asked to add three logarithms: log base 2 of 8, log base 3 of 9, and log base 5 of 1. The sum is",
        ["4", "14", "5", "6"], 2,
        "log base 2 of 8 is 3, because 2^3 = 8. log base 3 of 9 is 2, because 3^2 = 9. log base 5 of 1 is 0, because every base raised to 0 gives 1. The sum is 3 + 2 + 0 = 5.",
        "Ask what power the base needs; the log of 1 is always 0.",
        "Adding the arguments 8, 9 and 1 to get 18."))

    out.append(mcq(
        13, "Geometry — Circles", "Moderate",
        "The circle x^2 + y^2 - 10x - 24y + 25 = 0 lies tangent to the x-axis. What is the length of its radius?",
        ["13", "5", "25", "12"], 3,
        "Complete the squares: (x - 5)^2 + (y - 12)^2 = 5^2 + 12^2 - 25 = 144. The centre is (5, 12) and the radius is the root of 144, which is 12. It is tangent to the x-axis because the radius equals the distance from the centre to that axis, 12.",
        "Centre (h, k), radius root(h^2 + k^2 - c); tangency means r equals the distance to the axis.",
        "Taking root 169 = 13, which ignores the constant term."))

    out.append(mcq(
        14, "Geometry — Triangles", "Hard",
        "A triangle has sides of 13 cm, 14 cm and 15 cm. A circle is inscribed in it, touching all three sides. What is the radius of that circle, in centimetres?",
        ["4", "3", "5", "6"], 0,
        "Heron's formula gives s = (13 + 14 + 15)/2 = 21, and the area is the root of 21 x 8 x 7 x 6 = root(7056), which is 84. The inradius is area divided by s: 84/21 = 4.",
        "Inradius = area / semiperimeter, so find the area first.",
        "Using the circumradius rule and answering 65/8."))

    # 15 · modern · Easy --------------------------------------------------- #
    # The quadratic sequence wanted the gaps read off and continued. This is the
    # arithmetic case, one formula, and it is the easy item the MCQ band needs.
    a1, gap, want = 7, 6, 12
    nth = a1 + (want - 1) * gap
    assert nth == 73
    out.append(mcq(
        15, "Sequences & Series", "Easy",
        f"An arithmetic progression starts at {a1} and increases by {gap} at "
        f"each step. What is its {want}th term?",
        [str(nth), str(a1 + want * gap), str(nth - gap), str(gap * want)], 0,
        f"The nth term is first + (n - 1) x common difference, so the {want}th "
        f"term is {a1} + {want - 1} x {gap} = {a1} + {(want - 1) * gap} = "
        f"{nth}. There are {want - 1} steps from the first term to the {want}th, "
        f"not {want}.",
        "The nth term is a + (n-1)d; the number of steps is one fewer than the "
        "term number.",
        f"Taking {want} steps instead of {want - 1} and answering "
        f"{a1 + want * gap}."))

    # 16 · number system · Moderate ---------------------------------------- #
    def vp(n, p):
        tot, qq = 0, n // p
        while qq:
            tot += qq
            qq //= p
        return tot
    fives = vp(100, 5)
    assert fives == 24
    out.append(mcq(
        16, "Number System — Factorials", "Moderate",
        f"Written out in full, 100! is the product of every whole number from 1 to "
        f"100. What is the largest power of 5 that divides it exactly?",
        ["24", "20", "25", "16"], 0,
        f"Count the factors of 5: floor(100/5) = {100 // 5} multiples of 5, plus "
        f"floor(100/25) = {100 // 25} extra 5s from the multiples of 25, plus "
        f"floor(100/125) = 0. The total is {fives}, because each multiple of 25 "
        f"carries a second 5 and has to be counted twice.",
        "Legendre's formula: the sum of floor(100/5^k) over k >= 1.",
        f"Answering {100 // 5}, which counts each multiple of 25 only once."))

    # 17 · number system · Hard -------------------------------------------- #
    tail = pow(7, 2023, 100)
    assert tail == 43
    out.append(mcq(
        17, "Number System — Remainders", "Hard",
        f"The powers of 7 are written down in order and only the final two digits "
        f"of each are kept. What are the last two digits of 7 raised to the power "
        f"2023?",
        ["43", "49", "01", "07"], 0,
        f"The last two digits of successive powers of 7 run 07, 49, 43, 01 and "
        f"then repeat with period 4. Since 2023 = 4 x 505 + 3, the required power "
        f"sits third in the cycle, which is {tail:02d}.",
        "Find the cycle length in the last two digits, then reduce the exponent "
        "modulo it.",
        f"Reducing 2023 modulo 4 to 3 but reading the cycle from the zeroth power, "
        f"which gives 49."))

    # 18 · number system · Moderate ---------------------------------------- #
    # Was "add the HCF and LCM of 12 and 18", one formula. Now the HCF and LCM
    # are given and the second number has to be recovered and checked.
    hcf, lcm, one = 6, 180, 36
    other = hcf * lcm // one
    assert hcf * lcm == one * other, "HCF x LCM = product"
    out.append(mcq(
        18, "Number System — HCF & LCM", "Moderate",
        f"Two positive integers have highest common factor 6 and lowest common "
        f"multiple 180. One of them is 36. What is the other?",
        [str(other), "45", "72", "24"], 0,
        f"The product of two numbers equals the product of their highest common "
        f"factor and their lowest common multiple, so the pair multiplies to "
        f"{hcf} x {lcm} = {hcf * lcm}. The known number is {one}, so the other "
        f"is {hcf * lcm}/{one} = {other}. Check that pair: {one} and {other} "
        f"share the factor {_m.gcd(one, other)} and have the multiple "
        f"{one * other // _m.gcd(one, other)}, which agree with the question.",
        "HCF x LCM = product of the two numbers; recover the unknown by "
        "dividing.",
        f"Stopping at 30, which is the product divided by the OTHER number and "
        f"looks right because 36 and 30 do have HCF 6."))

    # 19 · modern · Moderate ----------------------------------------------- #
    # Was 8 x 7 x 6 x 5 x 4 with nothing to exclude. Now a restriction forces
    # the candidate to count the complement or condition on the end letter.
    perm = factorial(8) // factorial(8 - 5)
    # Two vowels, so the forbidden count carries a factor of two. The first
    # version dropped it and keyed 5880 instead of 5040; brute force over
    # itertools.permutations confirmed 5040.
    first_fixed = 2 * (factorial(7) // factorial(7 - 4))
    allowed = perm - first_fixed
    assert (perm, first_fixed, allowed) == (6720, 1680, 5040), (perm, first_fixed, allowed)
    out.append(mcq(
        19, "Permutation & Combination", "Moderate",
        f"A code is built from five of the eight distinct letters on a dial, no "
        f"letter used more than once, and the first letter of the code may not be "
        f"a vowel. Two of the eight letters are vowels. How many codes are "
        f"possible?",
        [str(allowed), str(perm), str(first_fixed), str(allowed + 6)], 0,
        f"With no restriction the codes number 8 x 7 x 6 x 5 x 4 = {perm}. The "
        f"forbidden ones start with a vowel: 2 choices for the first letter, then "
        f"7 x 6 x 5 x 4 = {first_fixed // 2} for the rest, which is 2 x "
        f"{first_fixed // 2} = {first_fixed} in all. Subtracting gives {perm} - "
        f"{first_fixed} = "
        f"{allowed}. Counting the complement is the only manageable route here; "
        f"conditioning on the first letter directly takes four separate cases.",
        "Count all the codes, then subtract the ones the restriction forbids.",
        f"Answering {perm}, which includes the codes that begin with a vowel."))

    # 20 · modern · Easy --------------------------------------------------- #
    total_ways = comb(7, 3)
    no_women = comb(4, 3)
    ways = total_ways - no_women
    assert ways == 31
    out.append(mcq(
        20, "Permutation & Combination", "Easy",
        f"A committee of three is chosen from a group of four men and three "
        f"women, and it must contain at least one woman. In how many ways can the "
        f"committee be made up?",
        [str(ways), str(total_ways), "18", str(4 * comb(3, 2))], 0,
        f"Count the complement. All committees of three from seven number "
        f"{total_ways}; the all-male ones number {no_women}. Subtracting gives "
        f"{total_ways} - {no_women} = {ways}.",
        "'At least one' is nearly always total minus none.",
        f"Answering {total_ways}, which still includes the all-male committees."))

    # 21 · modern · Hard --------------------------------------------------- #
    na, nb, nab = 20, 15, 7
    n_union = na + nb - nab
    assert n_union == 28
    out.append(mcq(
        21, "Set Theory — Sets & Counting", "Hard",
        f"In a survey of 40 households, {na} keep a dog, {nb} keep a cat, and "
        f"{nab} keep both. Every household was surveyed. How many keep neither a "
        f"dog nor a cat?",
        [str(40 - n_union), str(n_union), str(40 - na - nb), str(nab)], 0,
        f"Households keeping at least one pet number {na} + {nb} - {nab} = "
        f"{n_union}, the {nab} being counted in both terms and so subtracted once. "
        f"Of the 40 surveyed, 40 - {n_union} = {40 - n_union} keep neither.",
        "Union first, then subtract from the total.",
        f"Answering {40 - na - nb}, which subtracts the overlap twice."))

    # 22 · modern · Moderate ----------------------------------------------- #
    # Was "probability the two dice total 9", one enumeration. Now a conditional
    # over a stated total, which needs the sample space restricted first.
    pairs = [(x, y) for x in range(1, 7) for y in range(1, 7)]
    given = [p for p in pairs if p[0] + p[1] in (7, 8)]
    hits = [p for p in given if p[0] == p[1]]
    pr22 = Fraction(len(hits), len(given))
    assert len(given) == 11 and len(hits) == 1
    out.append(mcq(
        22, "Probability", "Moderate",
        f"Two fair dice are rolled and a friend tells you, truthfully, that the "
        f"total is either 7 or 8. Given only that, what is the probability that "
        f"the two numbers showing are equal?",
        [str(pr22), "1/6", "2/11", "1/2"], 0,
        f"Restrict the sample space first. Totals of 7 or 8 arise in 6 + 5 = "
        f"{len(given)} ordered ways, not in 36. Of those {len(given)}, the only "
        f"one with equal numbers is (4, 4), since 7 has no equal split. So the "
        f"probability is {len(hits)}/{len(given)} = {pr22}.",
        "A conditional question is two counts: the surviving outcomes, then the "
        "favourable ones among them.",
        f"Answering 1/6, which is the chance of a double over all 36 outcomes "
        f"and ignores the information given."))

    # 23 · modern · Moderate ----------------------------------------------- #
    both_red = Fraction(comb(5, 2), comb(8, 2))
    assert both_red == Fraction(5, 14)
    out.append(mcq(
        23, "Probability", "Moderate",
        f"A bag holds 5 red and 3 blue balls, and two are taken out one after the "
        f"other without putting the first back. What is the probability that both "
        f"are red?",
        ["5/14", "25/64", "5/8", "5/16"], 0,
        f"Choosing two red from five can be done in {comb(5, 2)} ways and any two "
        f"from eight in {comb(8, 2)}, so the probability is {comb(5, 2)}/"
        f"{comb(8, 2)} = {both_red}. Drawn in sequence it is 5/8 x 4/7, the same "
        f"number, because the bag is one ball shorter for the second draw.",
        "Without replacement, the second draw has one fewer of each colour.",
        f"Answering 25/64, which is the with-replacement answer."))

    # 24 · modern · Moderate ----------------------------------------------- #
    out.append(mcq(
        24, "Statistics — Variance", "Moderate",
        f"A set of measurements has a standard deviation of 6. Every measurement "
        f"is then increased by 10, and the new set is analysed as it stands. What "
        f"is its standard deviation?",
        ["6", "16", "4", "60"], 0,
        f"Shifting every value by the same amount shifts the mean by the same "
        f"amount, so each value's distance from the mean is unchanged and the "
        f"spread is unchanged. The standard deviation stays 6.",
        "Adding a constant moves the mean and never the spread.",
        f"Adding 10 and answering 16."))

    # 25 · arithmetic · Easy ----------------------------------------------- #
    # Averaging the two speeds is one substitution, but it presupposes the
    # average trick. This asks for a downstream speed from the still-water speed
    # and the current: a single addition, an item to bank.
    still, current = 13, 4
    down = still + current
    assert down == 17
    out.append(mcq(
        25, "Arithmetic — Boats & Streams", "Easy",
        f"A boat's own speed in still water is {still} km an hour, and the river "
        f"flows at {current} km an hour. What is the boat's speed going "
        f"downstream, in kilometres an hour?",
        [str(down), str(still - current), str(current), str(still)], 0,
        f"Going downstream the current pushes the boat along, so the two speeds "
        f"add: {still} + {current} = {down} km an hour. Going upstream they "
        f"would subtract, giving {still - current}.",
        "Downstream adds the current; upstream subtracts it.",
        f"Subtracting and answering {still - current}, which is the upstream "
        f"speed."))

    # ---- the caselet: five questions on one table ------------------------ #
    # The real paper's caselet questions measure 12 to 14 on rigor: each asks
    # for a derived quantity, names the two or three columns that feed it, and
    # states the rounding rule it wants applied. The first draft of these five
    # asked a single read-off each and measured 6, which is a data question a
    # candidate can answer without reading the table twice.
    rows = [("January", 1200, 60, 40),
            ("February", 1450, 50, 38),
            ("March", 1100, 100, 45),
            ("April", 1600, 40, 42),
            ("May", 1350, 90, 36),
            ("June", 1500, 75, 44)]
    table = "\n".join(["Month | Units made | Rejected | Cost per unit made (Rs)"] +
                      [f"{m} | {made} | {rej} | {c}" for m, made, rej, c in rows])

    def good(r):
        return r[1] - r[2]

    outlay = sum(made * c for _, made, _, c in rows)
    total_good = sum(good(r) for r in rows)
    per = -(-outlay // total_good)
    best = max(rows, key=lambda r: Fraction(good(r), r[1]))
    worst_rate = min(rows, key=lambda r: Fraction(good(r), r[1]))
    april_may = sum(made * c for m, made, _, c in rows if m in ("April", "May"))
    april_may_good = sum(good(r) for r in rows if r[0] in ("April", "May"))

    # 26 — the spread of the six passing rates, expressed against the best one.
    gap = Fraction(good(best), best[1]) - Fraction(good(worst_rate), worst_rate[1])
    rel = gap / Fraction(good(best), best[1])
    assert gap == Fraction(29, 440), gap
    out.append(mcq(
        26, "Data Interpretation", "Hard",
        "The works manager wants a single number for how uneven the six months "
        "were. He defines the spread as the passing rate of the best month minus "
        "the passing rate of the worst month, each rate being passed units over "
        "units made. He then wants that spread expressed as a percentage of the "
        "best month's own rate, which tells him how much of the good performance "
        "the bad month gives away. What figure should he be given, to one decimal "
        "place?",
        [f"{float(rel) * 100:.1f}%", f"{float(gap) * 100:.1f}%",
         f"{float(Fraction(good(worst_rate), worst_rate[1])) * 100:.1f}%",
         "3.2%"], 0,
        "The six passing rates are "
        + "; ".join(f"{m_} {good((m_, a, b, c))}/{a} = "
                    f"{float(Fraction(good((m_, a, b, c)), a)) * 100:.1f}%"
                    for m_, a, b, c in rows)
        + f". The best is {best[0]} at "
          f"{float(Fraction(good(best), best[1])) * 100:.1f}% and the worst is "
          f"{worst_rate[0]} at "
          f"{float(Fraction(good(worst_rate), worst_rate[1])) * 100:.1f}%. The "
          f"spread is {float(gap) * 100:.1f} percentage points, and as a share "
          f"of the best rate it is {float(gap) * 100:.1f}/"
          f"{float(Fraction(good(best), best[1])) * 100:.1f} = "
          f"{float(rel) * 100:.1f}%.",
        "A spread in percentage points and a spread as a share of a rate are "
        "different numbers; divide once more for the second.",
        "Reporting the 6.6 percentage-point spread as though it were already the "
        "share.",
        passage=CASELET + "\n\n" + table))

    # 27 — cost per passed unit for two months together, against the whole
    per_am = -(-april_may // april_may_good)
    out.append(mcq(
        27, "Data Interpretation", "Hard",
        "April and May are to be reviewed as one period, because the same "
        "supervisor ran both. What was the cost per unit that passed inspection "
        "across those two months taken together, rounded UP to the next whole "
        "rupee, and how does it compare with the same figure for all six "
        "months?",
        [f"{per_am} against {per} for the half year",
         f"{april_may // april_may_good} against {per} for the half year",
         f"{per_am} against {april_may // april_may_good} for the half year",
         f"{per} against {per_am} for the half year"], 0,
        f"April and May together made 1600 + 1350 = {1600 + 1350} units at a "
        f"cost of 1600 x 42 + 1350 x 36 = {april_may}, and the units passing "
        f"were 1560 + 1260 = {april_may_good}. The cost per passed unit is "
        f"{april_may}/{april_may_good} = "
        f"{float(Fraction(april_may, april_may_good)):.4f}, which rounds UP to "
        f"{per_am}. For all six months the same division gives "
        f"{float(Fraction(outlay, total_good)):.4f}, which rounds UP to {per}, "
        f"so the two months sit slightly above the half year.",
        "Add the outlays and add the passed counts, then divide once; never "
        "average the two monthly figures.",
        "Averaging the two monthly costs per unit, which gives 39 and is lower "
        "than either month's own figure for the period.",
        passage=CASELET + "\n\n" + table))

    # 28 — the all-wins baseline: what the outlay would have been if rejects cost
    # nothing, as a percentage of the actual outlay
    reject_cost = sum(rej * c for _, _, rej, c in rows)
    share_pct = Fraction(reject_cost, outlay)
    out.append(mcq(
        28, "Data Interpretation", "Moderate",
        "The accountant argues that rejects are pure waste, and wants them "
        "valued at the month's own cost per unit made. What was the cost of the "
        "rejected units over the six months, as a percentage of the total outlay "
        "to the nearest whole per cent?",
        [f"{round(float(share_pct) * 100)}%", "4%", "9%", "12%"], 0,
        "Each month's rejects are charged at that month's own cost: "
        + " + ".join(f"{rej} x {c}" for _, _, rej, c in rows)
        + f" = {reject_cost}. The total outlay is the sum of made x cost, "
          f"{outlay}. The share is {reject_cost}/{outlay} = "
          f"{float(share_pct):.4f}, which is {round(float(share_pct) * 100)}% to "
          f"the nearest whole per cent.",
        "Charge the rejects at their own month's rate, never the average rate.",
        "Dividing by the passed units instead of by the whole outlay.",
        passage=CASELET + "\n\n" + table))

    # 29 — two different denominators for the same outlay, and the gap between
    # them. The manager quotes cost per unit MADE; the useful figure is cost per
    # unit PASSED. Both are one division; the answer is their difference.
    total_made = sum(made for _, made, _, _ in rows)
    per_made = Fraction(outlay, total_made)
    gap_per = Fraction(-(-outlay // total_good)) - Fraction(-(-outlay // total_made))
    out.append(mcq(
        29, "Data Interpretation", "Hard",
        "Two figures are put to the board. The first is the half-year outlay "
        "divided by every unit made. The second is the same outlay divided by "
        "every unit that passed inspection. Both are rounded UP to the next whole "
        "rupee before they are quoted, and the board asks for the difference "
        "between the two quoted figures rather than between the exact ones. What "
        "is that difference, in rupees?",
        ["2", "0", "4", "7"], 0,
        f"Units made across the six months come to {total_made} and units that "
        f"passed to {total_good}. The outlay is {outlay}. Against made units it "
        f"is {outlay}/{total_made} = {float(per_made):.4f}, which rounds UP to "
        f"{-(-outlay // total_made)}. Against passed units it is {outlay}/"
        f"{total_good} = {float(Fraction(outlay, total_good)):.4f}, which rounds "
        f"UP to {-(-outlay // total_good)}. The difference is 2 rupees, and it "
        f"is the whole cost of the rejects spread over the units that survived.",
        "Both figures share the numerator; only the denominator changes, so "
        "compare the two divisions directly.",
        "Reporting 0, on the assumption that the rejected units are a rounding "
        "detail.",
        passage=CASELET + "\n\n" + table))

    # 30 — a target rather than a comparison: work backwards from a stated cost
    # per passed unit to the outlay that would deliver it.
    target = 40
    allowed = target * total_good
    cut = outlay - allowed
    out.append(mcq(
        30, "Data Interpretation", "Hard",
        "The board sets a rule for next year: the half-year outlay divided by the "
        "units that pass inspection must be no more than 40 rupees, with the same "
        "six months, the same made counts and the same pass counts as this year. "
        "Working from this year's outlay, by how many rupees would the outlay have "
        "had to fall for the rule to be met, and how much larger is that reduction "
        "than the one a careless reading of the rule, using units made instead of "
        "units passed, would ask for?",
        [f"{cut:,}", f"{cut - 1500:,}", f"{cut + 2500:,}", f"{outlay - target * total_made:,}"],
        0,
        f"The rule is a ceiling on outlay divided by passed units, so the largest "
        f"outlay that satisfies it is {target} x {total_good} = {allowed}. This "
        f"year's outlay is {outlay}, so the reduction needed is {outlay} - "
        f"{allowed} = {cut}. Note the denominator: the ceiling is per PASSED "
        f"unit, not per unit made, and dividing by {total_made} would give "
        f"{outlay - target * total_made:,} instead.",
        "Turn a cost ceiling into a maximum outlay first (ceiling x passed "
        "units), then subtract.",
        f"Using made units as the denominator and answering "
        f"{outlay - target * total_made:,}.",
        passage=CASELET + "\n\n" + table))

    return out
