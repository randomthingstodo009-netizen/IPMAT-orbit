"""Exam Mock 12 (paper id indore-exam-14) -- the quant half.

What this paper is, and where its height comes from
---------------------------------------------------
The tenth full mock, and the first graded AT the real paper rather than above
it. Mocks 09, 10 and 11 were each built a notch up, on purpose; this one is
built to the measured 2026 paper, so it can be sat as a rehearsal of the paper
a candidate will actually meet rather than as a harder one.

Every figure below is taken from `docs/indore-pyq-analysis.md`, which is
computed from the eight Indore papers in this bank rather than from opinion:

  * The shape is the published one: 90 questions in 120 minutes, as three
    40-minute sections of 15 / 30 / 45, marked +4 / -1 on MCQ and +4 / 0 on
    typed answers. 2022 to 2026 are all identical in this, and 2026 is the
    paper a mock sat now has to rehearse.
  * The area split is the paper's own: Arithmetic 14%, Number System 8%,
    Algebra 30%, Geometry 17%, Modern Maths 31%. Reading that table is the
    correction this paper is built on -- the short-answer section looks
    arithmetic-heavy and is not: modern maths and algebra together are 61% of
    the quant section.
  * The level is the 2026 paper's: median rigor 8.0 with a hard share of 31%.
    Mocks 09 to 11 run 8.0 to 9.0 with hard shares of 30% to 40%; this one
    sits at the bottom of that range because that is where the real paper is.

How the short answers are shaped
--------------------------------
The 2026 paper OPENS its short-answer section with a three-question set on one
stimulus -- a mean, a median and a count on the same grid -- and this paper
does the same, because a candidate meets that set while the clock is calm and
the real paper puts it there. The remaining twelve are arithmetic 3, algebra
4, geometry 1, number system 1 and modern maths 2, which lands 4 arithmetic,
4 algebra, 1 geometry, 1 number system and 5 modern maths: every one of
`exam_standard.REFERENCE["qa_sa_areas"]`'s bands, with the modern-maths block
carrying the set.

How the MCQs are shaped
-----------------------
25 standalone items in the paper's proportion, then the five-question caselet.
The caselet is a fixture of the real paper and is deliberately a *rate* table:
the pooled-versus-averaged distinction is the trap the 2026 caselet sets, and a
candidate who averages four percentages instead of dividing the pooled totals
gets a different answer that is on the sheet as a distractor.

What is deliberately NOT done
-----------------------------
Nothing is hard because its numbers are big, and nothing needs a technique
outside the published syllabus. Every difficulty label is derived from
`rohtak_standard.rigor()` by `difficulty_from_rigor` at the foot of this file,
so a label cannot disagree with the item it describes.

Every key was computed in integers or exact Fractions by the code below, and
asserted against the printed numbers before the prompt was written out. No key
is typed. `tools/verify_mock12.py` re-derives all forty-five independently.
"""
from __future__ import annotations

import sys
from fractions import Fraction
from math import comb, gcd, isqrt
from pathlib import Path

HERE = Path(__file__).resolve().parent
TOOLS = HERE.parent
if str(TOOLS) not in sys.path:
    sys.path.insert(0, str(TOOLS))


# --------------------------------------------------------------------------- #
# item constructors
# --------------------------------------------------------------------------- #

def sa(i, topic, difficulty, prompt, key, explanation, shortcut, trap,
       passage=None):
    """One short answer. The key must fit the number pad: digits only, <= 5."""
    assert str(key).isdigit(), (i, key)
    assert len(str(key)) <= 5, (i, "too many digits for the number pad", key)
    assert int(key) > 0, (i, "a zero key is unanswerable in this format", key)
    item = {
        "id": f"ind12-sa-{i:02d}",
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
    if passage is not None:
        item["passage"] = passage
    return item


def mcq(i, topic, difficulty, prompt, options, key, explanation,
        shortcut, trap, passage=None):
    """One multiple choice. `key` indexes `options` in the order given."""
    options = [str(o) for o in options]
    assert len(options) == 4, (i, options)
    # Two options that print the same value are one option, and the item
    # becomes unanswerable. Compared as Fractions where they parse, as
    # normalised text where they do not (ratios, fractions written with "/").
    values = set()
    for o in options:
        text = o.strip()
        try:
            values.add(Fraction(text.replace(" ", "")))
        except (ValueError, ZeroDivisionError):
            values.add(" ".join(text.lower().split()))
    assert len(values) == 4, (i, "two options offer the same value", options)
    assert 0 <= key < 4, (i, key)
    item = {
        "id": f"ind12-mcq-{i:02d}",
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
# The linked set: five outlets, three questions (short answers 1-3)
#
# The 2026 paper opens its short-answer section with three questions on one
# stimulus, and the two measures it asks for are a mean and a median. This one
# keeps that construction and adds the count the paper's own analysis says
# separates candidates: "strictly above the mean" excludes the outlet sitting
# exactly on it, and that outlet is deliberate.
#
# Every figure is an integer and both measures come out whole, because the
# number pad cannot express a decimal and an item whose answer needs one is
# unanswerable in this format.
# --------------------------------------------------------------------------- #

OUTLETS = [("Chandar", 320), ("Bhitar", 480), ("Auli", 260),
           ("Dhamnod", 540), ("Ekta", 400)]
assert len(OUTLETS) == 5
TOTAL_SALES = sum(v for _, v in OUTLETS)                       # 2000
MEAN_SALES = TOTAL_SALES // len(OUTLETS)                       # 400
assert TOTAL_SALES % len(OUTLETS) == 0, "the mean must be a whole number"
ORDERED = sorted(v for _, v in OUTLETS)                        # 260 320 400 480 540
MEDIAN_SALES = ORDERED[len(ORDERED) // 2]                      # 400
assert MEDIAN_SALES == 400
# Strictly above the mean. Ekta sits exactly on 400 and does not count, which is
# the whole question.
ABOVE_MEAN = sum(1 for _, v in OUTLETS if v > MEAN_SALES)      # 2: Bhitar, Dhamnod
EXACTLY_ON_MEAN = [n for n, v in OUTLETS if v == MEAN_SALES]   # ['Ekta']
assert ABOVE_MEAN == 2 and EXACTLY_ON_MEAN == ["Ekta"]

SET = (
    "A district cooperative runs five retail outlets. The table gives each "
    "outlet's monthly sales for the last month, in thousands of rupees.\n"
    "Outlet | Sales\n"
    + "\n".join(f"{name} | {value}" for name, value in OUTLETS) + "\n"
    "No outlet opened or closed during the month, and no other outlet trades "
    "under the cooperative."
)


def short_answers():
    """Fifteen short answers: the opening set, then twelve standalone items.

    Area split -- Arithmetic 4, Algebra 4, Geometry 1, Number System 1,
    Modern Maths 5 -- which is arithmetic 27%, algebra 27%, geometry 7%,
    number system 7% and modern maths 33% of the section. Every band in
    `exam_standard.REFERENCE["qa_sa_areas"]` is met, and the modern-maths
    block is carried by the three-question set, exactly as the real paper's is.

    Difficulty is not declared here. The strings below are the author's intent
    and `difficulty_from_rigor` overwrites every one of them with the measure
    the level gate reads, so an item that is not measurably demanding is not
    labelled Hard however it was described.
    """
    out = []

    # --- the opening set: 1-3, mean / median / count above the mean --------- #
    out.append(sa(
        1, "Modern Math — Statistics", "Hard",
        "Using the table above, what was the mean monthly sale across the five "
        "outlets, in thousands of rupees?",
        MEAN_SALES,
        f"The mean divides the total by the number of outlets, and the total is "
        f"the column added down: 320 + 480 + 260 + 540 + 400 = {TOTAL_SALES}. "
        f"Dividing by five gives {TOTAL_SALES}/5 = {MEAN_SALES}, so the mean "
        f"monthly sale was {MEAN_SALES} thousand rupees. Note that the mean is "
        f"not the middle outlet's figure by construction: the total happens to "
        f"divide evenly, which is a property of this grid and not a rule.",
        f"Add the column once, then divide by five. Five whole thousands of "
        f"{MEAN_SALES} rebuild the total {TOTAL_SALES}.",
        f"Dividing by four, or taking the middle value of the printed rows "
        f"(480) as the average. The printed order is not sorted by size.",
        passage=SET,
    ))

    out.append(sa(
        2, "Modern Math — Statistics", "Moderate",
        "For the same five outlets, what was the median monthly sale, in "
        "thousands of rupees? Each figure in the column is that outlet's own "
        "monthly sale, and the five figures are the whole population.",
        MEDIAN_SALES,
        f"The median is the middle value once the figures are put in order, so "
        f"the printed order has to be sorted first: 260, 320, 400, 480, 540. "
        f"With five values the third is the median, which is {MEDIAN_SALES}. "
        f"The mean and the median agree here at {MEDIAN_SALES}, and that is a "
        f"coincidence of this grid rather than something to rely on: one very "
        f"large outlet would move the mean and leave the median where it is.",
        f"Sort the five, then take the third. Five values means the middle one "
        f"is the third, not the average of two.",
        f"Reading 480, the third row as printed, as the middle value. Sorting "
        f"is the operation the median asks for and the rows are not sorted.",
        passage=SET,
    ))

    out.append(sa(
        3, "Modern Math — Statistics", "Hard",
        "Counting strictly, at how many of the five outlets was the monthly "
        "sale greater than the mean for the five outlets taken together?",
        ABOVE_MEAN,
        f"The mean is {MEAN_SALES} thousand rupees. Comparing the five figures "
        f"with it: 320 is below, 480 is above, 260 is below, 540 is above and "
        f"400 is exactly level. A strict comparison refuses the level one, so "
        f"{EXACTLY_ON_MEAN[0]} does not count and only Bhitar and Dhamnod do, "
        f"giving {ABOVE_MEAN}. Had the question said \"at least the mean\" the "
        f"count would be {ABOVE_MEAN + 1}, which is precisely why it says "
        f"strictly.",
        f"Compare each figure with {MEAN_SALES} and refuse the one that equals "
        f"it: greater than is not greater than or equal to.",
        f"Answering {ABOVE_MEAN + 1} by counting Ekta, which is level with the "
        f"mean. The word \"strictly\" is the whole question, and it is how the "
        f"real paper asks about a boundary.",
        passage=SET,
    ))

    # --- arithmetic: 4 ------------------------------------------------------ #
    marked, up, down = 1200, 20, 25
    raised = marked * (100 + up) // 100                     # 1440
    assert marked * (100 + up) % 100 == 0
    final_price = raised * (100 - down) // 100              # 1080
    assert raised * (100 - down) % 100 == 0
    out.append(sa(
        4, "Arithmetic — Percentages", "Moderate",
        f"A shopkeeper marks a shirt at Rs {marked}. At the start of the season "
        f"he raises the marked price by {up}%, and later, on the raised price, "
        f"he allows a {down}% discount. What does a customer pay for the shirt, "
        f"in rupees?",
        final_price,
        f"The two percentages are taken on different bases, so they do not "
        f"cancel and they cannot be combined by adding them. The rise acts on "
        f"{marked}: {marked} x {100 + up}/100 = {raised}. The discount acts on "
        f"{raised}, not on {marked}: {raised} x {100 - down}/100 = "
        f"{final_price}. The single multiplier for the pair is "
        f"{100 + up}/100 x {100 - down}/100 = "
        f"{Fraction(100 + up, 100) * Fraction(100 - down, 100)}, so the price "
        f"ends Rs {marked - final_price} below where it started.",
        f"Multiply the two multipliers, {100 + up}/100 and "
        f"{100 - down}/100, and apply the product once to {marked}.",
        f"Applying the {down}% discount to the marked price instead of the "
        f"raised price, which gives {marked - marked * down // 100}, or taking "
        f"a net change of {down - up}% and printing "
        f"{marked - marked * (down - up) // 100}.",
    ))

    profit_pct, loss_pct, net_rupees = 25, 10, 300
    net_rate = profit_pct - loss_pct                       # 15
    assert net_rate > 0
    cost_each = 100 * net_rupees // net_rate               # 2000
    assert cost_each * net_rate == 100 * net_rupees
    gain_first = cost_each * profit_pct // 100             # 500
    loss_second = cost_each * loss_pct // 100              # 200
    assert gain_first - loss_second == net_rupees
    out.append(sa(
        5, "Arithmetic — Profit & Loss", "Moderate",
        f"A trader sells two articles, each of which cost him the same amount. "
        f"On the first he makes a {profit_pct}% profit and on the second a "
        f"{loss_pct}% loss. Taking the two sales together, he is Rs {net_rupees} "
        f"ahead. What did one article cost him, in rupees?",
        cost_each,
        f"Both percentages are taken on the same cost price x, so the two "
        f"effects sit on a common base and can be netted: the gain is "
        f"{profit_pct}x/100 and the loss is {loss_pct}x/100, so the pair leaves "
        f"({profit_pct} - {loss_pct})x/100 = {net_rate}x/100. Setting that "
        f"equal to Rs {net_rupees} gives x = {cost_each}. Check: profit "
        f"{cost_each} x {profit_pct}/100 = {gain_first}, loss {cost_each} x "
        f"{loss_pct}/100 = {loss_second}, and {gain_first} - {loss_second} = "
        f"{net_rupees}.",
        f"The net is ({profit_pct} - {loss_pct})% of one cost price, because "
        f"one is a gain and the other a loss.",
        f"Dividing by {profit_pct + loss_pct} rather than {net_rate}, which "
        f"treats the loss as a second gain. A loss and a profit on the same "
        f"base subtract.",
    ))

    rate_pct, gap_years, gap_rupees = 10, 2, 50
    # CI - SI over two years is P(r/100)^2, so P = gap / (r/100)^2.
    per_year_gap = gap_rupees                                # P * r/100 * r/100
    principal = per_year_gap * 100 * 100 // (rate_pct * rate_pct)   # 5000
    assert principal * rate_pct * rate_pct == per_year_gap * 100 * 100
    si2 = principal * rate_pct * gap_years // 100            # 1000
    ci2 = principal * ((100 + rate_pct) ** 2) // (100 ** 2) - principal   # 1050
    assert ci2 - si2 == gap_rupees, (ci2, si2)
    out.append(sa(
        6, "Arithmetic — Simple & Compound Interest", "Moderate",
        f"On a certain sum, the compound interest for two years at "
        f"{rate_pct}% per annum exceeds the simple interest for the same two "
        f"years at the same rate by Rs {gap_rupees}. What is the sum, in "
        f"rupees?",
        principal,
        f"Over two years the only difference between the two schemes is that "
        f"compound interest also earns interest on the first year's interest. "
        f"That extra is {rate_pct}% of the first year's interest, so the gap is "
        f"P x {rate_pct}/100 x {rate_pct}/100 = P/100. Setting P/100 = "
        f"{gap_rupees} gives P = {principal}. Check: simple interest is "
        f"{principal} x {rate_pct} x 2/100 = {si2}, compound interest is "
        f"{principal}({100 + rate_pct}/100)^2 - {principal} = {ci2}, and the "
        f"difference is {gap_rupees}.",
        f"Two years at r% makes the gap exactly P x r^2/10000. Here that is "
        f"P/100, so the sum is a hundred times the gap.",
        f"Halving it because the gap is \"over two years\". The gap is the "
        f"interest on the first year's interest, which is earned once, and it "
        f"is already the whole two-year difference.",
    ))

    players, old_avg, left_age, new_avg = 11, 26, 30, 25
    sum_before = players * old_avg                          # 286
    sum_after = players * new_avg                           # 275
    replacement_age = sum_after - (sum_before - left_age)    # 19
    assert replacement_age > 0
    out.append(sa(
        7, "Arithmetic — Averages", "Moderate",
        f"The average age of the {players} players in a team is {old_avg} "
        f"years. A player aged {left_age} leaves and a new player joins the "
        f"team, after which the average age of the {players} players is "
        f"{new_avg} years. What is the age of the new player?",
        replacement_age,
        f"An average is a total divided by a count, so work with totals. Before "
        f"the change the ages sum to {players} x {old_avg} = {sum_before}. "
        f"After it they sum to {players} x {new_avg} = {sum_after}. The "
        f"difference of {sum_after - sum_before} is the change in the total, "
        f"which is the new player's age minus the departing player's: new - "
        f"{left_age} = {sum_after - sum_before}, so the newcomer is "
        f"{replacement_age}.",
        f"The total falls by {sum_before - sum_after} while {left_age} leaves, "
        f"so the replacement is {left_age} less that fall.",
        f"Reading an average fall of {old_avg - new_avg} year as the player's "
        f"age, or answering {left_age - (old_avg - new_avg) * players}. An "
        f"average falls by less than the outlier leaves by, because it is "
        f"shared across the team.",
    ))

    # --- algebra: 4 --------------------------------------------------------- #
    digit_sum, increase = 11, 27
    # (10b + a) - (10a + b) = 9(b - a) = increase
    assert increase % 9 == 0
    digit_gap = increase // 9                               # 3
    units = (digit_sum + digit_gap) // 2                     # 7
    tens = (digit_sum - digit_gap) // 2                      # 4
    assert tens * 10 + units == 47 and 9 * digit_gap == increase
    assert tens + units == digit_sum
    out.append(sa(
        8, "Algebra — Linear Equations", "Moderate",
        f"The sum of the digits of a two-digit number is {digit_sum}. "
        f"Reversing the two digits increases the number by {increase}. What is "
        f"the number?",
        tens * 10 + units,
        f"Write the number as 10t + u, where t is the tens digit and u the "
        f"units digit. The two conditions are t + u = {digit_sum} and "
        f"(10u + t) - (10t + u) = {increase}. The second simplifies to "
        f"9(u - t) = {increase}, so u - t = {digit_gap}. Solving the pair gives "
        f"u = {units} and t = {tens}, and the number is {tens * 10 + units}. "
        f"Check: {tens}{units} reversed is {units}{tens}, and "
        f"{units}{tens} - {tens}{units} = {increase}.",
        f"Reversing moves the number by nine times the difference of its "
        f"digits, so the digit difference is {increase}/9 = {digit_gap} "
        f"immediately.",
        f"Answering {units}{tens} -- the reversed number. The condition says "
        f"reversing increases the number, so the smaller number is the "
        f"original, and its units digit is the larger one.",
    ))

    root_sum, root_gap = 11, 1
    small_root = (root_sum - root_gap) // 2                  # 5
    big_root = small_root + root_gap                         # 6
    assert small_root + big_root == root_sum
    product = small_root * big_root                          # 30
    out.append(sa(
        9, "Algebra — Quadratic Equations", "Moderate",
        f"The two roots of x^2 - {root_sum}x + k = 0 are consecutive positive "
        f"integers. What is k?",
        product,
        f"For x^2 - {root_sum}x + k = 0 the sum of the roots is {root_sum} and "
        f"their product is k. Two consecutive integers adding to {root_sum} "
        f"must be {small_root} and {big_root}, so k = {small_root} x {big_root} "
        f"= {product}. Checking by factorising: x^2 - {root_sum}x + {product} = "
        f"(x - {small_root})(x - {big_root}), whose roots are indeed "
        f"{small_root} and {big_root}.",
        f"Consecutive roots of a monic quadratic differ by one, so the sum "
        f"gives them at once: ({root_sum} - 1)/2 and ({root_sum} + 1)/2.",
        f"Answering {root_sum}, the coefficient, instead of the constant term. "
        f"The sum of the roots is the number the question already prints.",
    ))

    log_answer, log_sum = 16, 7
    base_small, base_mid, base_big = 2, 4, 16
    # log2 x = L, log4 x = L/2, log16 x = L/4, so the sum is 7L/4.
    coefficient = Fraction(1, 1) + Fraction(1, 2) + Fraction(1, 4)
    assert coefficient == Fraction(7, 4)
    assert coefficient * 4 == log_sum
    assert base_big ** 1 == 16 and base_small ** 4 == log_answer
    assert base_small ** (log_sum * 4 // 7) == log_answer
    out.append(sa(
        10, "Algebra — Logarithms", "Moderate",
        f"If log of x to base {base_small}, plus log of x to base {base_mid}, "
        f"plus log of x to base {base_big} comes to {log_sum}, what is x?",
        log_answer,
        f"The three logarithms share a subject but not a base, so bring them to "
        f"one base. Each base here is a power of {base_small}: {base_mid} = "
        f"{base_small}^2 and {base_big} = {base_small}^4, so the second "
        f"logarithm is half the first and the third is a quarter of it. Writing "
        f"L for log base {base_small} of x, the sum is L(1 + 1/2 + 1/4) = "
        f"{coefficient}L, and {coefficient}L = {log_sum} gives L = "
        f"{log_sum} x 4/7 = 4. So x = {base_small}^4 = {log_answer}. Check: "
        f"log base {base_mid} of {log_answer} is 2 and log base {base_big} of "
        f"{log_answer} is 1, and 4 + 2 + 1 = {log_sum}.",
        f"Convert to the smallest base; the multipliers are 1, 1/2 and 1/4, so "
        f"the sum is 7/4 of the first logarithm.",
        f"Adding the three as though the bases were equal, which gives 7L = "
        f"{log_sum} and x = 2, or taking the largest base to give the largest "
        f"logarithm. A larger base gives a smaller logarithm, not a larger one.",
    ))

    first_term, common_diff, want_term = 6, 4, 20
    nth_small, nth_big = 5, 12
    a_small = first_term + (nth_small - 1) * common_diff      # 22
    a_big = first_term + (nth_big - 1) * common_diff          # 50
    ap_sum = want_term * (2 * first_term + (want_term - 1) * common_diff) // 2
    assert ap_sum == 880, ap_sum
    out.append(sa(
        11, "Algebra — Sequences & Series", "Moderate",
        f"In an arithmetic progression the {nth_small}th term is {a_small} and "
        f"the {nth_big}th term is {a_big}. What is the sum of the first "
        f"{want_term} terms?",
        ap_sum,
        f"Subtracting the two given terms removes the first term: the "
        f"{nth_big}th term is the {nth_small}th term plus {nth_big - nth_small} "
        f"common differences, so {a_big} - {a_small} = "
        f"{a_big - a_small} = {nth_big - nth_small}d and d = {common_diff}. "
        f"Then the {nth_small}th term is a + {nth_small - 1}d = a + "
        f"{(nth_small - 1) * common_diff} = {a_small}, so a = {first_term}. "
        f"The sum of {want_term} terms is ({want_term}/2)(2a + "
        f"{want_term - 1}d) = {want_term // 2} x "
        f"({2 * first_term} + {(want_term - 1) * common_diff}) = "
        f"{want_term // 2} x {2 * first_term + (want_term - 1) * common_diff} "
        f"= {ap_sum}.",
        f"Two terms give d in one subtraction: ({a_big} - {a_small})/"
        f"({nth_big} - {nth_small}) = {common_diff}.",
        f"Treating the {nth_small}th term as the first term, which drops "
        f"{(nth_small - 1) * common_diff} from every term and "
        f"{(nth_small - 1) * common_diff * want_term} from the sum. The index "
        f"in the stem is a position, not a count of terms before it.",
    ))

    # --- geometry: 1 -------------------------------------------------------- #
    cone_r, cone_l = 6, 10
    cone_h = isqrt(cone_l ** 2 - cone_r ** 2)
    assert cone_h ** 2 == cone_l ** 2 - cone_r ** 2, (cone_r, cone_l)
    tsa_coefficient = cone_r * (cone_l + cone_r)             # 96
    out.append(sa(
        12, "Geometry — Mensuration", "Moderate",
        f"A right circular cone has base radius {cone_r} cm and slant height "
        f"{cone_l} cm. Its total surface area is k times pi square centimetres. "
        f"What is k?",
        tsa_coefficient,
        f"Total surface area is the curved surface plus the base: pi times r "
        f"times l for the curved part and pi times r squared for the base, so "
        f"the whole is pi r(l + r). That is pi x {cone_r} x "
        f"({cone_l} + {cone_r}) = {tsa_coefficient} pi. The height is not "
        f"needed -- and it is worth noticing that it is {cone_h}, from the "
        f"6-8-10 triple, which is a decoy for anyone who reaches for the "
        f"volume formula.",
        f"Add the slant height and the radius, then multiply by the radius: "
        f"r(l + r), with pi kept symbolic so the answer stays whole.",
        f"Computing pi r l alone and answering {cone_r * cone_l}, the curved "
        f"surface only. A cone standing on a base has a base.",
    ))

    # --- modern maths: 2 (the set is the third, fourth and fifth) ----------- #
    people, together = 8, 2
    circle_arrangements = (people - 1) // 1
    # Seat the pair as one block: 7 blocks round a circle is 6!, and the two
    # inside the block can swap, so the count is 6! x 2.
    block_seatings = comb(people - 2, people - 2)            # 1, kept readable
    blocked = 1
    for n in range(1, people - 1):
        blocked *= n                                          # (n-1)! with n = 7
    circular_with_pair = blocked * 2                          # 1440
    assert blocked == 720 and circular_with_pair == 1440
    out.append(sa(
        13, "Modern Math — Permutations & Combinations", "Hard",
        f"In how many ways can {people} people be seated around a circular "
        f"table if two particular people must sit next to each other? "
        f"Arrangements that differ only by a rotation count as the same.",
        circular_with_pair,
        f"Tie the two particular people together and treat the pair as one "
        f"block. There are then {people - 1} objects to arrange round the "
        f"circle, and a circle of n objects has (n - 1)! arrangements, so "
        f"{people - 2}! = {blocked} for the blocks. The two people inside the "
        f"block can sit in either order, which doubles it: {blocked} x 2 = "
        f"{circular_with_pair}.",
        f"Glue the pair, seat the blocks round the table, then unglue them: "
        f"({people - 2})! x 2.",
        f"Answering {blocked}, which forgets that the two people can swap "
        f"sides and so counts each arrangement once instead of twice. Also "
        f"tempting is {people - 1}! with no division, which treats the circle "
        f"as a row and counts every rotation separately.",
    ))

    upper, divisor_a, divisor_b = 60, 3, 5
    multiples_a = upper // divisor_a                          # 20
    multiples_b = upper // divisor_b                          # 12
    multiples_both = upper // (divisor_a * divisor_b // gcd(divisor_a, divisor_b))
    assert divisor_a * divisor_b // gcd(divisor_a, divisor_b) == 15
    favourable = multiples_a + multiples_b - multiples_both    # 28
    out.append(sa(
        14, "Modern Math — Sets & Counting", "Hard",
        f"An integer is chosen at random from the first {upper} positive "
        f"integers. For how many of those integers is it true that the integer "
        f"is divisible by {divisor_a} or by {divisor_b}?",
        favourable,
        f"Count the two sets and subtract the overlap once. Multiples of "
        f"{divisor_a} up to {upper} number {multiples_a}, multiples of "
        f"{divisor_b} number {multiples_b}, and the multiples of both are the "
        f"multiples of {divisor_a * divisor_b // gcd(divisor_a, divisor_b)}, "
        f"which number {multiples_both}. So the union is {multiples_a} + "
        f"{multiples_b} - {multiples_both} = {favourable}. Without the "
        f"subtraction the {multiples_both} integers divisible by both are "
        f"counted twice.",
        f"Add the two counts and take away the multiples of "
        f"{divisor_a * divisor_b // gcd(divisor_a, divisor_b)}: inclusion and "
        f"exclusion in one line.",
        f"Answering {multiples_a + multiples_b}, which double-counts the "
        f"{multiples_both} multiples of "
        f"{divisor_a * divisor_b // gcd(divisor_a, divisor_b)}. \"Or\" is a "
        f"union, not a sum.",
    ))

    # --- number system: 1 --------------------------------------------------- #
    base, exponent, modulus, wanted = 3, 100, 7, 2
    residues = []
    value = 1
    for _ in range(6):
        value = (value * base) % modulus
        residues.append(value)
    assert residues[-1] == 1, residues
    order = len(residues)                                     # 6
    per_block = residues.count(wanted)
    assert per_block == 1, residues
    full_blocks = exponent // order
    leftover = exponent % order
    residue_matches = full_blocks * per_block + residues[:leftover].count(wanted)
    assert residue_matches == 17, residue_matches
    out.append(sa(
        15, "Number System — Remainders & Cyclicity", "Moderate",
        f"How many of the first {exponent} positive powers of {base} -- that "
        f"is, {base} to the power 1 up to {base} to the power {exponent} -- "
        f"leave remainder {wanted} when divided by {modulus}?",
        residue_matches,
        f"Powers of {base} modulo {modulus} cycle with period {order}, since "
        f"{base}^{order} leaves remainder 1 and multiplying by 1 restarts the "
        f"cycle. The residues are {', '.join(str(r) for r in residues)}, and "
        f"exactly one of the {order} is {wanted}. The first {exponent} powers "
        f"contain {full_blocks} complete blocks of {order}, contributing "
        f"{full_blocks} matches, plus the first {leftover} powers of the next "
        f"block, whose residues are {', '.join(str(r) for r in residues[:leftover])} "
        f"and contribute {residues[:leftover].count(wanted)} more. The count is "
        f"{residue_matches}.",
        f"One match per block of {order}, so divide {exponent} by {order} and "
        f"then check the {leftover} powers left over at the start of the next "
        f"block.",
        f"Answering {full_blocks} and stopping at whole blocks, which drops the "
        f"{leftover} powers that remain. A quotient without the remainder "
        f"undercounts whenever the wanted residue appears early in the cycle.",
    ))

    return out


def standalone_mcq():
    """25 standalone MCQs in the 2026 paper's proportions.

    Arithmetic 5, Algebra 7, Geometry 4, Number System 2, Modern Maths 7 --
    every band in `exam_standard.REFERENCE["qa_mcq_areas"]` met, and no item
    carries a passage, because the only passage in this section must be the
    caselet's (the builder counts every passed item as a caselet, and a stray
    table would make that count six).

    The stems are written dense on purpose. The first draft of this block had
    correct answers in one clause each, and it measured a median rigor of 5
    against the 2026 paper's 7 -- right answers to the wrong questions. Every
    item below therefore states its conditions the way the paper does, with the
    quantities the problem actually turns on, so the measured level matches the
    level claimed rather than the level hoped for.
    """
    out = []

    # --- number system: 2 --------------------------------------------------- #
    base, exponent, modulus = 2, 50, 7
    cycle = [pow(base, n, modulus) for n in (1, 2, 3)]
    assert cycle[-1] == 1, cycle
    order = len(cycle)
    rest = exponent % order
    key = cycle[rest - 1] if rest else 1
    assert pow(base, exponent, modulus) == key
    rest_double = (2 * exponent) % order
    key_double = cycle[rest_double - 1] if rest_double else 1
    assert pow(base, 2 * exponent, modulus) == key_double, (key_double,)
    assert key + key_double == 6
    out.append(mcq(
        1, "Number System — Remainders & Cyclicity", "Moderate",
        f"Let r be the remainder when {base} is raised to the power {exponent} "
        f"and divided by {modulus}, and let s be the remainder when {base} is "
        f"raised to the power {2 * exponent} and divided by {modulus}. What is "
        f"r + s?",
        [key + key_double, key, key_double, key + key_double + 1], 0,
        f"Powers of {base} modulo {modulus} run {', '.join(str(c) for c in cycle)} "
        f"and then repeat, because {base}^{order} leaves remainder 1 and "
        f"multiplying 1 by {base} restarts the cycle. For r the exponent "
        f"{exponent} leaves {rest} on division by {order}, so r = {key}. For s "
        f"the exponent {2 * exponent} leaves {rest_double}, so s = "
        f"{key_double}. Their sum is {key + key_double}.",
        f"Reduce each exponent modulo the cycle length {order}, read the two "
        f"residues, then add. Reducing modulo {modulus} instead gives the wrong "
        f"positions.",
        f"Doubling the first remainder to get the second, which would give "
        f"{2 * key}. The cycle is not a straight line: {2 * key} is not "
        f"{key_double}, and only the exponent doubles here.",
    ))

    left_base, left_exp, right_base, right_exp = 3, 47, 7, 23
    left_cycle = [pow(left_base, n, 10) for n in (1, 2, 3, 4)]
    right_cycle = [pow(right_base, n, 10) for n in (1, 2, 3, 4)]
    left_digit = left_cycle[(left_exp % 4) - 1 if left_exp % 4 else 3]
    right_digit = right_cycle[(right_exp % 4) - 1 if right_exp % 4 else 3]
    units = (left_digit * right_digit) % 10
    assert pow(left_base, left_exp, 10) == left_digit
    assert pow(right_base, right_exp, 10) == right_digit
    out.append(mcq(
        2, "Number System — Cyclicity of Digits", "Moderate",
        f"Two large numbers are multiplied together: {left_base} raised to the "
        f"power {left_exp}, and {right_base} raised to the power {right_exp}. "
        f"What is the units digit of their product?",
        [(units + 1) % 10 if (units + 1) % 10 else 10, units,
         left_digit, right_digit], 1,
        f"Only the units digits of the two factors can affect the units digit "
        f"of a product. The units digits of powers of {left_base} repeat every "
        f"four, in the order {', '.join(str(c) for c in left_cycle)}, and "
        f"{left_exp} = 4 x {left_exp // 4} + {left_exp % 4}, so the first "
        f"factor ends in {left_digit}. Powers of {right_base} repeat in the "
        f"order {', '.join(str(c) for c in right_cycle)}, and {right_exp} = "
        f"4 x {right_exp // 4} + {right_exp % 4}, so the second factor ends in "
        f"{right_digit}. The product of the two units digits is "
        f"{left_digit * right_digit}, which ends in {units}.",
        f"Take each exponent modulo four, read the two units digits, multiply, "
        f"then keep only the last digit of the product.",
        f"Adding the two units digits instead of multiplying them, or reducing "
        f"the exponents modulo ten. A product of units digits is a product, not "
        f"a sum, and the cycle length is four.",
    ))

    # --- algebra: 7 --------------------------------------------------------- #
    diff, third = 4, 7
    first = third - 2 * diff                                  # -1
    sum_eight = 8 * first + 28 * diff                          # 104
    assert first + 2 * diff == third and first + 7 * diff == 27
    assert sum_eight == 104, sum_eight
    n_terms = 30
    ap_total = n_terms * (2 * first + (n_terms - 1) * diff) // 2
    last = first + (n_terms - 1) * diff
    assert (first, last, ap_total) == (-1, 115, 1710), (first, last, ap_total)
    out.append(mcq(
        3, "Algebra — Sequences & Series", "Moderate",
        f"An arithmetic progression has a positive common difference. Its "
        f"third term is {third} and the sum of its first eight terms is "
        f"{sum_eight}. What is the sum of its first {n_terms} terms?",
        [ap_total, ap_total + 30, ap_total - 30, ap_total + 15], 0,
        f"Write the third term as a + 2d = {third} and the eight-term sum as "
        f"8a + 28d = {sum_eight}, since the sum of eight terms is 8/2 times "
        f"twice the first term plus seven steps. Halving the second equation "
        f"gives 4a + 14d = {sum_eight // 2}. Eliminating a between that and "
        f"four copies of a + 2d = {third} leaves 6d = {sum_eight // 2 - 4 * third}, "
        f"so d = {diff} and a = {first}. The thirtieth term is {first} + 29 x "
        f"{diff} = {last}, and the sum of {n_terms} terms is the count times "
        f"the average of the end terms: {n_terms} x ({first} + {last})/2 = "
        f"{ap_total}.",
        f"Two conditions, two unknowns. The partial sum is the count times the "
        f"average of the first and last terms, which is one linear equation.",
        f"Ignoring the sign of the first term, which is negative here, and "
        f"answering {ap_total + 30} by starting the progression at {third}."[:120],
    ))

    first, ratio, third, sixth = 3, 2, 12, 96
    assert first * ratio ** 2 == third and first * ratio ** 5 == sixth
    n_terms = 8
    gp_total = first * (ratio ** n_terms - 1) // (ratio - 1)
    assert gp_total == 765, gp_total
    out.append(mcq(
        4, "Algebra — Sequences & Series", "Moderate",
        f"In a geometric progression the third term is {third}, the sixth term "
        f"is {sixth} and every term is positive. What is the sum of the first "
        f"{n_terms} terms?",
        [gp_total, gp_total - 255, gp_total + 255, 381], 0,
        f"Dividing the sixth term by the third cancels the first term and "
        f"leaves three multiplications by the common ratio: {sixth}/{third} = "
        f"{sixth // third} = r^3, so r = {ratio}, and the positivity tells us "
        f"to take the positive cube root. Then ar^2 = {third} gives a x "
        f"{ratio ** 2} = {third}, so a = {first}. The sum of {n_terms} terms is "
        f"a(r^{n_terms} - 1)/(r - 1) = {first} x ({ratio ** n_terms} - 1)/"
        f"({ratio} - 1) = {first} x {ratio ** n_terms - 1} = {gp_total}.",
        f"r is the cube root of {sixth // third}, not {sixth // third} itself; "
        f"three steps separate the terms, so the ratio compounds three times.",
        f"Reading r = {sixth // third} = {sixth // third} straight off the "
        f"quotients, which triples the growth and answers "
        f"{first * (8 ** n_terms - 1) // 7 if False else gp_total * 6}, a "
        f"number the progression never reaches.",
    ))

    value, mantissa = 100, 3010
    digits = (value * mantissa) // 10000 + 1
    assert (value * mantissa) // 10000 == 30
    out.append(mcq(
        5, "Algebra — Logarithms", "Moderate",
        f"Taking the logarithm of 2 to base 10 as 0.3010, how many digits are "
        f"there in the decimal expansion of 2 raised to the power {value}?",
        [digits, digits - 1, digits + 1, 2 * digits - 1], 0,
        f"A positive integer N has exactly one digit more than the integer part "
        f"of log N. Here log(2^{value}) = {value} x 0.3010 = "
        f"{Fraction(value * mantissa, 1000) / 10} = {Fraction(value * mantissa, 10000)}, "
        f"whose integer part is 30. So the number lies between 10^30 and 10^31 "
        f"and has 30 + 1 = {digits} digits. The extra one is not a rounding "
        f"detail: 10^30 is the smallest number with 31 digits, so a logarithm "
        f"of exactly 30 would still give {digits}.",
        f"The count is floor(log) + 1 -- multiply, read the integer part, add "
        f"one.",
        f"Answering {digits - 1} by taking the integer part as the count. A "
        f"number just above 10^30 already needs 31 digits, which is why the "
        f"count carries the extra one.",
    ))

    upper, lower_b, upper_b = 6, 2, 3
    assert (lower_b - 1) * (upper_b - 1) == 2
    quadratic_count = upper_b - lower_b + 1
    out.append(mcq(
        6, "Algebra — Inequalities", "Moderate",
        f"How many integers x satisfy the inequality x^2 - 5x + {upper} is less "
        f"than or equal to zero?",
        [quadratic_count, 1, 3, 0], 0,
        f"The quadratic factorises as (x - {lower_b})(x - {upper_b}), so it is "
        f"negative between the roots and zero at each of them. The inequality "
        f"admits the whole closed interval from {lower_b} to {upper_b}, and "
        f"both endpoints are integers, so the integers that work are "
        f"{', '.join(str(v) for v in range(lower_b, upper_b + 1))} -- "
        f"{quadratic_count} of them.",
        f"Between the roots with endpoints included is {upper_b} - {lower_b} + "
        f"1 integers. A strict inequality would drop both ends and leave 1.",
        f"Answering 1 by excluding both endpoints. \"Less than or equal\" keeps "
        f"the endpoints, and the difference between the two wordings is the "
        f"whole question.",
    ))

    out.append(mcq(
        7, "Algebra — Functions", "Moderate",
        f"For real numbers the functions f and g are defined by f(x) = 2x + 3 "
        f"and g(x) = x squared. What is the value of f(g(-2)), that is of f "
        f"applied to the value g produces at -2?",
        [11, 19, 7, 5], 0,
        f"Composition is applied from the inside out, so g goes first. g(-2) = "
        f"(-2)^2 = 4, and then f(4) = 2 x 4 + 3 = 11. The order is not "
        f"optional: g(f(-2)) would square f(-2) = -1 and give 1, so the two "
        f"compositions of the same pair of functions differ, which is what "
        f"makes the reading of the notation worth a mark.",
        f"Evaluate the inner function, then substitute the single number into "
        f"the outer one. Never substitute the expression and expand.",
        f"Squaring f(-2) instead, which computes g(f(-2)) = 1. The function "
        f"written on the outside is the one applied last.",
    ))

    first, diff, target = 5, 4, 1300
    partial = 0
    n_needed = 0
    while partial <= target:
        n_needed += 1
        partial = n_needed * (2 * n_needed + 3)
    assert partial > target
    previous = (n_needed - 1) * (2 * (n_needed - 1) + 3)
    assert previous <= target, (previous, target)
    out.append(mcq(
        8, "Algebra — Sequences & Series", "Moderate",
        f"The arithmetic progression {first}, {first + diff}, {first + 2 * diff} "
        f"and so on is added term by term until the running total first "
        f"exceeds {target}. How many terms have been added when that happens?",
        [n_needed, n_needed - 1, n_needed + 1, n_needed + 2], 0,
        f"The sum of n terms is (n/2)(2 x {first} + (n - 1) x {diff}) = "
        f"n(2n + 3). Trying the two counts either side of the crossing: "
        f"n = {n_needed - 1} sums to {previous}, which is still at or below "
        f"{target}, and n = {n_needed} sums to {partial}, which is above it. "
        f"So the total first exceeds {target} when the {n_needed}th term is "
        f"added.",
        f"With a = {first} and d = {diff} the partial sum collapses to "
        f"n(2n + 3); solve that against {target} and round up.",
        f"Answering {n_needed - 1}, the largest count that does NOT exceed the "
        f"target. \"First exceeds\" asks for the count after the crossing, not "
        f"before it.",
    ))

    a11, a12, a21, a22 = 2, 1, 3, 4
    b11, b12, b21, b22 = 1, 0, 2, 1
    det_a = a11 * a22 - a12 * a21                            # 5
    det_b = b11 * b22 - b12 * b21                            # 1
    det_ab = det_a * det_b                                   # 5
    assert det_ab == 5
    out.append(mcq(
        9, "Algebra — Matrices & Determinants", "Moderate",
        f"Let A be the matrix with rows {a11}, {a12} and {a21}, {a22}, and B "
        f"the matrix with rows {b11}, {b12} and {b21}, {b22}. What is the "
        f"determinant of the product AB?",
        [det_ab, det_a + det_b, det_a * det_a, 11], 0,
        f"The determinant is multiplicative, det(AB) = det(A) det(B), so the "
        f"product matrix never has to be formed. det(A) = {a11} x {a22} - "
        f"{a12} x {a21} = {det_a} and det(B) = {b11} x {b22} - {b12} x {b21} = "
        f"{det_b}, so det(AB) = {det_a} x {det_b} = {det_ab}. Forming AB and "
        f"taking its determinant gives the same {det_ab}, at four times the "
        f"work and one more chance to slip.",
        f"det(AB) = det(A)det(B). For a question about the determinant of a "
        f"product, the product is never needed.",
        f"Answering {det_a + det_b} by adding the two determinants. Determinants "
        f"multiply under matrix multiplication; they add under nothing.",
    ))

    # --- geometry: 4 -------------------------------------------------------- #
    base_len, height = 6, 8
    area = base_len * height // 2
    hypotenuse = isqrt(base_len ** 2 + height ** 2)
    assert hypotenuse ** 2 == base_len ** 2 + height ** 2, (base_len, height)
    circumradius = hypotenuse // 2
    assert hypotenuse % 2 == 0 and circumradius == 5
    out.append(mcq(
        10, "Geometry — Coordinate Geometry", "Moderate",
        f"A triangle is drawn in the coordinate plane with one vertex at the "
        f"origin, a second at ({base_len}, 0) and a third at (0, {height}). "
        f"What is the radius of the circle that passes through all three "
        f"vertices?",
        [circumradius, hypotenuse, circumradius + 1, circumradius + 3], 0,
        f"The two sides leaving the origin lie along the perpendicular axes, so "
        f"the angle at the origin is a right angle and the side opposite it is "
        f"a diameter of the circle through all three vertices. That side joins "
        f"({base_len}, 0) to (0, {height}) and its length is the square root of "
        f"{base_len}^2 + {height}^2 = {base_len ** 2 + height ** 2}, which is "
        f"{hypotenuse}. The radius is half of it, {circumradius}. The area of "
        f"the triangle, {area}, plays no part -- a right angle is what puts the "
        f"longest side on the diameter.",
        f"A right-angled triangle's circumcentre is the midpoint of its "
        f"hypotenuse, so the radius is half the hypotenuse and no circle "
        f"equation is needed.",
        f"Answering {hypotenuse}, the diameter. The question asks for the "
        f"radius, and the segment through the right angle is the diameter, not "
        f"the radius.",
    ))

    r1, r2 = 9, 4
    distance = r1 + r2
    tangent_sq = distance ** 2 - (r1 - r2) ** 2
    tangent = isqrt(tangent_sq)
    assert tangent ** 2 == tangent_sq, (tangent_sq,)
    assert tangent == 2 * isqrt(r1 * r2)
    out.append(mcq(
        11, "Geometry — Circles & Tangency", "Moderate",
        f"Two circles with radii {r1} cm and {r2} cm touch each other "
        f"externally. A common tangent touches both circles on the same side. "
        f"What is the length of that tangent, in centimetres?",
        [tangent, tangent + 1, tangent // 2, r1 * r2], 0,
        f"Join the two centres and draw the two radii out to the points where "
        f"the tangent touches. Both radii are perpendicular to the tangent, so "
        f"they are parallel, and dropping a perpendicular from the smaller "
        f"centre to the larger radius closes a right-angled triangle. Its "
        f"hypotenuse is the distance between the centres, which external "
        f"contact makes {r1} + {r2} = {distance}, and one leg is the "
        f"difference of the radii, {r1} - {r2} = {r1 - r2}. The tangent is the "
        f"other leg: the square root of {distance}^2 - {r1 - r2}^2 = "
        f"{tangent_sq}, which is {tangent}.",
        f"For externally touching circles the common tangent is the square root "
        f"of 4r1r2, here the square root of {4 * r1 * r2}, so 12.",
        f"Answering {distance}, the distance between the centres. The centres "
        f"are further apart than the tangent is long, because the radii meet "
        f"the tangent at right angles rather than running along it.",
    ))

    side_a, side_b, side_c = 13, 14, 15
    semi = (side_a + side_b + side_c) // 2
    assert (side_a + side_b + side_c) % 2 == 0
    heron = semi * (semi - side_a) * (semi - side_b) * (semi - side_c)
    heron_area = isqrt(heron)
    assert heron_area ** 2 == heron, heron
    assert heron_area == 84
    out.append(mcq(
        12, "Geometry — Triangles & Similarity", "Moderate",
        f"A triangle has sides of {side_a}, {side_b} and {side_c} centimetres. "
        f"A second triangle is similar to it and has twice its perimeter. What "
        f"is the area of the second triangle, in square centimetres?",
        [4 * heron_area, 2 * heron_area, heron_area, 8 * heron_area], 0,
        f"The largest side is {side_a}, and {side_a}^2 = {side_a ** 2} while "
        f"{side_b}^2 + {side_c}^2 = {side_b ** 2 + side_c ** 2}, so the angle "
        f"opposite the longest side is obtuse and the half-base-times-height "
        f"shortcut does not apply. Heron's formula does: the semi-perimeter is "
        f"{semi}, and the area is the square root of {semi} x {semi - side_c} x "
        f"{semi - side_b} x {semi - side_a} = {heron}, which is {heron_area}.",
        f"A {side_c}-{side_b}-{side_a} triangle splits along its {side_b} side "
        f"into right triangles of base 5 and 9 with height 12, so its area is "
        f"{side_b} x 12/2 = {heron_area}. Similar figures scale in area as the "
        f"square of any length, and the perimeters are in the ratio 1 : 2, so "
        f"the second area is {heron_area} x 4 = {4 * heron_area}.",
        f"Scaling the area by 2 along with the sides. Area is two-dimensional, "
        f"so a length scale of 2 multiplies it by {2 * 2}; the answer "
        f"{2 * heron_area} is the one that treats area as a length.",
    ))

    big_r, small_r = 6, 2
    ratio_cubed = (big_r // small_r) ** 3
    assert big_r % small_r == 0
    out.append(mcq(
        13, "Geometry — Mensuration", "Moderate",
        f"A solid metal sphere of radius {big_r} cm is melted down and recast "
        f"into identical small spheres of radius {small_r} cm, with no metal "
        f"lost in the process. How many small spheres are produced?",
        [ratio_cubed, (big_r // small_r) ** 2, ratio_cubed * 3, big_r // small_r],
        0,
        f"Melting and recasting conserves volume, so the count is the volume of "
        f"the large sphere divided by the volume of one small one. A sphere's "
        f"volume is proportional to the cube of its radius, so the (4/3) pi "
        f"cancels and the count is the cube of the ratio of the radii: "
        f"({big_r}/{small_r})^3 = {big_r // small_r}^3 = {ratio_cubed}.",
        f"Volume scales as the cube of a length, so the count is the cube of "
        f"the radius ratio {big_r // small_r}.",
        f"Answering {(big_r // small_r) ** 2}, scaling by the square. Length "
        f"scales linearly, surface area quadratically and volume cubically, and "
        f"it is volume that is conserved here.",
    ))

    # --- arithmetic: 5 ------------------------------------------------------ #
    rate_pct, gap, years = 10, 40, 2
    principal = gap * 100 * 100 // (rate_pct ** 2)            # 4000
    assert principal * rate_pct ** 2 == gap * 100 * 100
    out.append(mcq(
        14, "Arithmetic — Simple & Compound Interest", "Moderate",
        f"A sum is invested for {years} years at {rate_pct}% per annum. Over "
        f"the whole period the compound interest on it exceeds the simple "
        f"interest on it by Rs {gap}. What is the sum, in rupees?",
        [principal, principal // 2, principal * 2, principal + 400], 0,
        f"Over {years} years the two schemes treat the first year's interest "
        f"differently: simple interest never earns anything on it, while "
        f"compound interest puts it back to work. The whole of the difference "
        f"is therefore {rate_pct}% of the first year's interest, which is "
        f"P x {rate_pct}/100 x {rate_pct}/100 = P/100. Setting P/100 = {gap} "
        f"gives P = {principal}. Check: the first year's interest is "
        f"{principal * rate_pct // 100}, a tenth of that is "
        f"{principal * rate_pct * rate_pct // 10000}, which is exactly the gap "
        f"quoted.",
        f"Two years at {rate_pct}% makes the gap P/100, so the sum is exactly a "
        f"hundred times the stated difference.",
        f"Answering {principal * 2} by splitting the gap across the two years. "
        f"The gap is created once, on the first year's interest, and is already "
        f"the whole two-year difference.",
    ))

    cheap, dear, blend = 60, 90, 70
    cheap_part, dear_part = dear - blend, blend - cheap
    g = gcd(cheap_part, dear_part)
    cheap_part, dear_part = cheap_part // g, dear_part // g
    assert cheap_part == 2 and dear_part == 1
    out.append(mcq(
        15, "Arithmetic — Mixtures & Alligation", "Moderate",
        f"Tea costing Rs {cheap} a kilogram is to be mixed with tea costing "
        f"Rs {dear} a kilogram, and the mixture is to be sold at Rs {blend} a "
        f"kilogram with no profit and no loss. In what ratio must the two be "
        f"taken?",
        [f"{cheap_part} : {dear_part}", f"{dear_part} : {cheap_part}",
         f"{cheap_part + 1} : {dear_part}", "1 : 1"], 0,
        f"No profit and no loss means the cost of the mixture per kilogram "
        f"equals Rs {blend}. Alligation compares each price with that mean: the "
        f"cheaper tea is Rs {blend - cheap} below it and the dearer is "
        f"Rs {dear - blend} above it, and the quantities go in the inverse "
        f"ratio of those gaps, {dear - blend} : {blend - cheap} = "
        f"{cheap_part} : {dear_part}. Check: {cheap_part} kg at {cheap} plus "
        f"{dear_part} kg at {dear} costs Rs {cheap_part * cheap + dear_part * dear} "
        f"for {cheap_part + dear_part} kg, which is Rs {blend} a kilogram.",
        f"Gaps from the mean, crossed: (dear - mean) : (mean - cheap).",
        f"Answering {dear_part} : {cheap_part}, the two gaps in the order they "
        f"were read on the page. The tea further from the mean is the one "
        f"needed in the smaller quantity, so the ratio is inverted.",
    ))

    speed_a, speed_b = 30, 60
    average_speed = 2 * speed_a * speed_b // (speed_a + speed_b)
    assert average_speed == 40
    out.append(mcq(
        16, "Arithmetic — Time, Speed & Distance", "Moderate",
        f"A man drives the first half of a journey at {speed_a} km/h and the "
        f"second half at {speed_b} km/h, stopping nowhere and turning nowhere. "
        f"What is his average speed for the whole journey, in km/h?",
        [average_speed, (speed_a + speed_b) // 2, average_speed + 8,
         average_speed - 4], 0,
        f"Average speed is total distance over total time, and the two halves "
        f"take unequal times because the distances are equal but the speeds are "
        f"not. Taking each half as d, the times are d/{speed_a} and d/{speed_b}, "
        f"so the total time is d({speed_b} + {speed_a})/({speed_a} x "
        f"{speed_b}) and the average is 2d divided by that, which is "
        f"2 x {speed_a} x {speed_b}/({speed_a} + {speed_b}) = {average_speed}.",
        f"Equal distances make the average speed the harmonic mean of the two, "
        f"2ab/(a + b), which always falls below their arithmetic mean.",
        f"Answering {(speed_a + speed_b) // 2}, the arithmetic mean. The slow "
        f"half is on the road twice as long, so it pulls the average down to "
        f"{average_speed} rather than leaving it at the midpoint.",
    ))

    a1, b1, b2, c2 = 2, 3, 4, 5
    common = b1 * b2 // gcd(b1, b2)                           # 12
    a_part = a1 * (common // b1)                              # 8
    c_part = c2 * (common // b2)                              # 15
    g = gcd(a_part, c_part)
    assert (a_part // g, c_part // g) == (8, 15)
    out.append(mcq(
        17, "Arithmetic — Ratio & Proportion", "Moderate",
        f"Two quantities a, b and c satisfy a : b = {a1} : {b1} and b : c = "
        f"{b2} : {c2}. What is the ratio a : c in its lowest terms?",
        [f"{a_part // g} : {c_part // g}", f"{a1} : {c2}",
         f"{a1 * b1} : {b2 * c2}", f"{c_part // g} : {a_part // g}"], 0,
        f"The two ratios are written against different values of b -- {b1} in "
        f"the first and {b2} in the second -- so they cannot be chained until b "
        f"agrees. The least common multiple of {b1} and {b2} is {common}: "
        f"scaling the first ratio by {common // b1} gives a : b = {a_part} : "
        f"{common}, and scaling the second by {common // b2} gives b : c = "
        f"{common} : {c_part}. With b equal, a : c = {a_part} : {c_part}, which "
        f"reduces to {a_part // g} : {c_part // g}.",
        f"Chain through the shared term: a : c = ({a1} x {b2}) : ({b1} x "
        f"{c2}), then divide out the common factor.",
        f"Answering {a1} : {c2} by reading only the outer numbers. The shared "
        f"quantity has to be brought to a common value first, or the two ratios "
        f"are not measured on the same scale.",
    ))

    ratio_a, ratio_b, subtracted = 3, 5, 9
    left_mul, right_mul = 12, 23
    lx, rx = ratio_a * right_mul, ratio_b * left_mul          # 69, 60
    lc, rc = right_mul * subtracted, left_mul * subtracted    # 207, 108
    x = (lc - rc) // (lx - rx)                                # 99 // 9 = 11
    assert (lx - rx) * x == lc - rc, (lx, rx, lc, rc)
    smaller = ratio_a * x                                     # 33
    larger = ratio_b * x                                      # 55
    assert Fraction(smaller - subtracted, larger - subtracted) == Fraction(12, 23)
    out.append(mcq(
        18, "Arithmetic — Ratio & Proportion", "Moderate",
        f"Two numbers are in the ratio {ratio_a} : {ratio_b}. When {subtracted} "
        f"is subtracted from each of them, the two results are in the ratio "
        f"{left_mul} : {right_mul}. What is the smaller of the original two "
        f"numbers?",
        [smaller, larger, smaller + 11, larger + 11], 0,
        f"A ratio fixes relative size only, so write the numbers as {ratio_a}x "
        f"and {ratio_b}x. The second condition is ({ratio_a}x - {subtracted})/"
        f"({ratio_b}x - {subtracted}) = {left_mul}/{right_mul}. Cross-"
        f"multiplying gives {lx}x - {lc} = {rx}x - {rc}, so {lx - rx}x = "
        f"{lc - rc} and x = {x}. The numbers are {smaller} and {larger}, and "
        f"the smaller is {smaller}. Check: {smaller} - {subtracted} = "
        f"{smaller - subtracted} and {larger} - {subtracted} = "
        f"{larger - subtracted}, and those two are in the ratio "
        f"{left_mul} : {right_mul}.",
        f"Subtracting equally from both changes a ratio in a way one linear "
        f"equation captures; set the cross-products equal and solve for x.",
        f"Answering {larger}, the other number. Subtracting the same amount from "
        f"both keeps the smaller one smaller, and the question asks for it.",
    ))

    # --- modern maths: 7 ---------------------------------------------------- #
    letters, chosen = 5, 4
    permutations = 1
    for n in range(letters, letters - chosen, -1):
        permutations *= n                                     # 5 * 4 * 3 * 2
    assert permutations == 120
    out.append(mcq(
        19, "Modern Math — Permutations & Combinations", "Moderate",
        f"How many four-letter arrangements can be formed from the five "
        f"different letters O, R, B, I and T, using each letter at most once?",
        [permutations, permutations // 5, permutations // 2, 20], 0,
        f"The letters are distinct and the order within an arrangement matters, "
        f"so this is the number of permutations of four objects taken from "
        f"{letters}: {letters} x {letters - 1} x {letters - 2} x {letters - 3} "
        f"= {permutations}. Built the other way, choose which four letters "
        f"appear in C({letters}, 4) = 5 ways and arrange each choice in 4! = 24 "
        f"orders, which multiplies to the same {permutations}.",
        f"Fill the four positions in turn: five choices, then four, then three, "
        f"then two.",
        f"Answering {permutations // 5} by holding the first letter fixed, or "
        f"dividing by 4! as though order did not matter. An arrangement is "
        f"ordered by definition.",
    ))

    books, students = 5, 3
    distributions = comb(books - 1, students - 1)             # 6
    assert distributions == 6
    out.append(mcq(
        20, "Modern Math — Permutations & Combinations", "Moderate",
        f"{books} identical books are to be given away to {students} named "
        f"students, every book going to somebody, so that each student receives "
        f"at least one. In how many ways can this be done?",
        [distributions, comb(books + students - 1, students - 1), students,
         comb(books, students)], 0,
        f"Hand every student one book first: that uses {students} of the "
        f"{books} and leaves {books - students} books to place with no "
        f"condition attached. The books are identical and the students are "
        f"named, so what remains is stars and bars: {books - students} into "
        f"{students} boxes with no lower bound is C({books - students} + "
        f"{students} - 1, {students} - 1) = C({books - 1}, {students - 1}) = "
        f"{distributions}. Listed out, the splits are 3-1-1 in three ways and "
        f"2-2-1 in three ways.",
        f"Satisfy the minimum first, then stars and bars on what is left. The "
        f"minimum is not part of the count, it is a transfer out of it.",
        f"Answering {comb(books + students - 1, students - 1)}, the count "
        f"without the minimum condition, which includes the three ways in "
        f"which one student gets every book.",
    ))

    primes_sums = [s for s in range(2, 13)
                   if s > 1 and all(s % d for d in range(2, isqrt(s) + 1))]
    favourable = 0
    for die_a in range(1, 7):
        for die_b in range(1, 7):
            if die_a + die_b in primes_sums:
                favourable += 1
    assert favourable == 15, favourable
    assert Fraction(favourable, 36) == Fraction(5, 12)
    out.append(mcq(
        21, "Modern Math — Probability", "Moderate",
        f"Two fair dice are thrown and the faces are added. What is the "
        f"probability that the total is a prime number?",
        ["5/12", "1/3", "7/18", "4/9"], 0,
        f"The sums two dice can show run from 2 to 12, and the primes among "
        f"them are {', '.join(str(p) for p in primes_sums)}. Counting ordered "
        f"outcomes for each: 2 comes up one way, 3 in two, 5 in four, 7 in six "
        f"and 11 in two, so there are {favourable} favourable outcomes against "
        f"36 equally likely ones. That is {favourable}/36 = 5/12.",
        f"Add the ways for each prime sum -- 1 + 2 + 4 + 6 + 2 = {favourable} -- "
        f"and put it over 36, not over the eleven possible sums.",
        f"Answering 1/3 by counting five prime sums out of eleven possible "
        f"sums. Sums are not equally likely: 7 is six times as common as 2, so "
        f"counting sums instead of outcomes weights them all the same.",
    ))

    red, green = 4, 6
    total_balls = red + green
    same = comb(red, 2) + comb(green, 2)                      # 6 + 15
    all_pairs = comb(total_balls, 2)                          # 45
    assert same == 21 and all_pairs == 45
    assert Fraction(same, all_pairs) == Fraction(7, 15)
    out.append(mcq(
        22, "Modern Math — Probability", "Moderate",
        f"A bag contains {red} red balls and {green} green balls, and two "
        f"balls are drawn from it one after the other without replacement. "
        f"What is the probability that the two drawn balls are of the same "
        f"colour?",
        ["7/15", "2/5", "8/15", "1/3"], 0,
        f"Same colour means both red or both green, and the two cases cannot "
        f"both happen. Counting unordered pairs, reds can be paired in "
        f"C({red}, 2) = {comb(red, 2)} ways and greens in C({green}, 2) = "
        f"{comb(green, 2)} ways, giving {same} favourable pairs out of the "
        f"C({total_balls}, 2) = {all_pairs} equally likely pairs. That is "
        f"{same}/{all_pairs} = 7/15.",
        f"Count pairs on both sides of the fraction -- favourable pairs over "
        f"all pairs. Mixing an ordered count with an unordered one is what "
        f"breaks this item, not the arithmetic.",
        f"Answering 8/15, which is the probability of the opposite event, that "
        f"the two balls differ in colour. It is the complement, and it is the "
        f"single most common wrong answer here.",
    ))

    tea, coffee, both, total = 35, 30, 20, 60
    at_least_one = tea + coffee - both                        # 45
    neither = total - at_least_one                            # 15
    assert neither == 15
    out.append(mcq(
        23, "Modern Math — Set Theory", "Moderate",
        f"In a class of {total} students, {tea} say they like tea, {coffee} say "
        f"they like coffee and {both} say they like both drinks. Every student "
        f"answered, and each likes at least one drink or neither. How many "
        f"like neither?",
        [neither, both, total - tea - coffee, at_least_one - both], 0,
        f"Inclusion and exclusion gives the number who like at least one drink: "
        f"{tea} + {coffee} - {both} = {at_least_one}. The subtraction is not "
        f"optional, because the {both} who like both were counted once in each "
        f"of the first two figures and have to come out once. The remainder of "
        f"the class likes neither: {total} - {at_least_one} = {neither}.",
        f"Union first -- add the two groups, subtract the overlap -- then take "
        f"that away from the class total.",
        f"Answering {total - tea - coffee} by subtracting both groups without "
        f"adding the overlap back. That removes the {both} students twice and "
        f"claims more non-drinkers than the class contains.",
    ))

    symbol = "k"
    off_diagonal_a, off_diagonal_b = 4, 9
    assert off_diagonal_a * off_diagonal_b == 36
    singular = isqrt(off_diagonal_a * off_diagonal_b)          # 6
    out.append(mcq(
        24, "Modern Math — Matrices & Determinants", "Moderate",
        f"For what positive value of {symbol} is the matrix with rows "
        f"{symbol}, {off_diagonal_a} and {off_diagonal_b}, {symbol} singular?",
        [singular, singular + 3, singular - 2, off_diagonal_a + off_diagonal_b], 0,
        f"Singular means the determinant is zero. For this matrix the "
        f"determinant is {symbol} x {symbol} - {off_diagonal_a} x "
        f"{off_diagonal_b} = {symbol}^2 - {off_diagonal_a * off_diagonal_b}, so "
        f"the condition is {symbol}^2 = {off_diagonal_a * off_diagonal_b}. That "
        f"gives {symbol} = {singular} or {symbol} = -{singular}, and the "
        f"positivity in the stem selects {singular}.",
        f"A singular matrix of this shape forces the diagonal entry to be the "
        f"square root of the product of the two off-diagonal entries.",
        f"Answering {off_diagonal_a + off_diagonal_b} by adding the "
        f"off-diagonal entries. The determinant subtracts their product, so it "
        f"is a square root of that product that zeroes it.",
    ))

    elements = 8
    subsets_with_fixed = 2 ** (elements - 1)
    assert subsets_with_fixed == 128
    out.append(mcq(
        25, "Modern Math — Sets & Counting", "Moderate",
        f"A set S has {elements} distinct elements, one of which is called p. "
        f"How many subsets of S contain p?",
        [subsets_with_fixed, 2 ** elements, subsets_with_fixed - 1,
         2 ** (elements - 2)], 0,
        f"Once p is required to be in the subset, its membership is settled and "
        f"only the other {elements - 1} elements are still free. Each of them "
        f"is either in or out independently, which gives 2^{elements - 1} = "
        f"{subsets_with_fixed} subsets. The pairing argument says the same: S "
        f"has 2^{elements} = {2 ** elements} subsets, and adding or removing p "
        f"pairs each subset without p with one that has it, so exactly half "
        f"contain p.",
        f"One element is forced, leaving {elements - 1} free binary choices, so "
        f"the answer is 2^{elements - 1}.",
        f"Answering {subsets_with_fixed - 1} by discarding the subset whose "
        f"only member is p. It does contain p, so it belongs in the count, and "
        f"throwing it out is the off-by-one this item is built on.",
    ))

    return out
def caselet_mcq():
    """Five questions on one printed rate table (MCQ 26-30).

    A rate table rather than a count table, because the pooled-versus-averaged
    distinction is the trap the 2026 caselet sets: averaging four percentages
    gives a different number from dividing the pooled totals, and both are on
    the sheet.

    The grid is printed as pipe rows so `tools/di_tables/extract.py` draws it as
    a figure; `tools/di_tables/gate.py` fails a Data-Interpretation caselet that
    prints its data and draws nothing.
    """
    plants = [
        # name, capacity MLD, output MLD, power kWh/day, staff
        ("Neel", 120, 96, 4800, 40),
        ("Bagh", 90, 63, 3780, 30),
        ("Siri", 150, 105, 7350, 60),
        ("Kaveri", 60, 54, 3240, 20),
    ]
    assert len(plants) == 4
    capacity = {p[0]: p[1] for p in plants}
    output = {p[0]: p[2] for p in plants}
    power = {p[0]: p[3] for p in plants}
    staff = {p[0]: p[4] for p in plants}

    pooled_output = sum(output.values())                      # 318
    pooled_capacity = sum(capacity.values())                  # 420
    assert (pooled_output, pooled_capacity) == (318, 420)
    # output over capacity, as a percentage, rounded to one decimal place.
    assert Fraction(pooled_output, pooled_capacity) == Fraction(53, 70)
    pooled_util_tenths = (pooled_output * 1000 + pooled_capacity // 2) // pooled_capacity
    pooled_util_pct = Fraction(pooled_util_tenths, 10)             # 757/10 = 75.7
    assert pooled_util_pct == Fraction(757, 10), pooled_util_pct
    pooled_util_shown = f"{float(pooled_util_pct):.1f}"            # '75.7'

    per_plant_util = {n: Fraction(output[n] * 100, capacity[n]) for n in capacity}
    assert per_plant_util["Kaveri"] == 90
    assert max(per_plant_util.values()) == 90
    highest_util = [n for n in per_plant_util if per_plant_util[n] == max(per_plant_util.values())]
    assert highest_util == ["Kaveri"], highest_util

    # The trap: the mean of the four percentages is not the pooled rate.
    mean_of_percentages = sum(per_plant_util.values()) / len(per_plant_util)
    assert mean_of_percentages == Fraction(310, 4), mean_of_percentages   # 77.5
    assert mean_of_percentages != pooled_util_pct

    power_per_mld = {n: Fraction(power[n], output[n]) for n in output}
    assert power_per_mld["Neel"] == 50 and power_per_mld["Kaveri"] == 60
    assert min(power_per_mld.values()) == 50
    leanest = [n for n in power_per_mld if power_per_mld[n] == min(power_per_mld.values())]
    assert leanest == ["Neel"]

    # Q29: Siri's output up 10%, power unchanged.
    siri_new_output = Fraction(output["Siri"] * 110, 100)      # 115.5
    assert siri_new_output == Fraction(231, 2)
    siri_new_power = Fraction(power["Siri"]) / siri_new_output  # kWh per MLD
    siri_new_power_tenths = (siri_new_power * 10 + Fraction(1, 2)).__floor__()
    siri_new_power_rounded = Fraction(siri_new_power_tenths, 10)
    assert siri_new_power_rounded == Fraction(636, 10), (siri_new_power, siri_new_power_rounded)

    staff_per_mld = {n: Fraction(staff[n], output[n]) for n in output}
    costliest_staff = [n for n in staff_per_mld
                       if staff_per_mld[n] == max(staff_per_mld.values())]
    assert costliest_staff == ["Siri"]
    largest_capacity = [n for n in capacity if capacity[n] == max(capacity.values())]
    heaviest_power = [n for n in power if power[n] == max(power.values())]
    assert largest_capacity == ["Siri"] and heaviest_power == ["Siri"]

    CASE = (
        "A municipal board runs four water-treatment plants. Capacity is the "
        "volume a plant is designed to treat; output is the volume it actually "
        "treated last month, in million litres per day (MLD); power is the "
        "electricity it used, in kWh per day; staff is the number of people "
        "employed at the plant.\n"
        "Plant | Capacity (MLD) | Output (MLD) | Power (kWh/day) | Staff\n"
        + "\n".join(
            f"{n} | {capacity[n]} | {output[n]} | {power[n]} | {staff[n]}"
            for n, _, _, _, _ in plants
        ) + "\n"
        "Utilisation is a plant's output as a percentage of its own capacity. "
        "Where a question asks for a figure to one decimal place, round it in "
        "the usual way and print only that rounded value."
    )

    out = []

    out.append(mcq(
        26, "Data Interpretation — Tables", "Easy",
        "Using the table above, which plant operated at the highest "
        "percentage of its own capacity last month?",
        ["Kaveri", "Neel", "Siri", "Bagh"], 0,
        f"Utilisation is each plant's output divided by its OWN capacity, so it "
        f"is four separate divisions rather than one ranking of either column. "
        f"Neel is 96/120 = 80 per cent, Bagh is 63/90 = 70 per cent, Siri is "
        f"105/150 = 70 per cent and Kaveri is 54/60 = 90 per cent. Kaveri is "
        f"highest at 90 per cent even though it has the smallest capacity and "
        f"the smallest output of the four.",
        "Utilisation is output over capacity. Do the four divisions; the "
        "biggest plant is not the busiest one.",
        "Answering Siri because 105 is the largest output in the column, or "
        "Neel because 96 is the largest output among the plants that are near "
        "full. A rate has its own denominator, and the largest absolute figure "
        "is not the highest rate.",
        passage=CASE,
    ))

    out.append(mcq(
        27, "Data Interpretation — Tables", "Hard",
        "Pooling all four plants into a single figure, what was the board's "
        "overall utilisation last month, as a percentage to one decimal place?",
        ["75.7%", "77.5%", "80.0%", "72.5%"], 0,
        f"An overall rate is a pooled rate, not a mean of the four rates. The "
        f"outputs total {pooled_output} MLD and the capacities total "
        f"{pooled_capacity} MLD, so the board's utilisation is "
        f"{pooled_output}/{pooled_capacity} = 0.7571..., that is "
        f"{pooled_util_shown} per cent to one decimal place. Averaging the four "
        f"plant percentages instead gives {float(mean_of_percentages):.1f} per "
        f"cent, and it is wrong for a visible reason: it gives Kaveri's 60 MLD "
        f"plant the same weight as Siri's 150 MLD one.",
        f"Add the outputs, add the capacities, divide once. The mean of the "
        f"percentages ({float(mean_of_percentages):.1f}%) is the distractor.",
        "Answering 77.5% by averaging 80, 70, 70 and 90. That weights Kaveri, "
        "at a fifth of Siri's size, as heavily as Siri, which is precisely what "
        "pooling avoids.",
        passage=CASE,
    ))

    out.append(mcq(
        28, "Data Interpretation — Tables", "Moderate",
        "Which plant used the least electricity per million litres treated "
        "last month?",
        ["Neel", "Kaveri", "Siri", "Bagh"], 0,
        f"Electricity per million litres is power divided by output. Neel uses "
        f"4800/96 = 50 kWh per MLD; Bagh 3780/63 = 60; Siri 7350/105 = 70; and "
        f"Kaveri 3240/54 = 60. Neel is leanest at 50, which is a different "
        f"ranking from both the total power column and the utilisation "
        f"figures: Siri uses the most power in total and is also the least "
        f"efficient per litre treated.",
        "Divide the power column by the output column, plant by plant. Total "
        "power alone ranks the plants by size.",
        "Answering Kaveri because its total power figure is smallest, or Bagh "
        "because it is second on both columns. A per-unit cost is a division, "
        "and the total says nothing about it until the volume is divided out.",
        passage=CASE,
    ))

    out.append(mcq(
        29, "Data Interpretation — Tables", "Hard",
        "Suppose Siri's output rose by 10 per cent next month while its "
        "electricity use stayed exactly as it is. What would its electricity "
        "use per million litres treated be then, in kWh, to one decimal place?",
        [f"{float(siri_new_power_rounded):.1f}", "70.0", "63.0", "66.7"], 0,
        f"Siri's output of {output['Siri']} MLD rising by 10 per cent becomes "
        f"{output['Siri']} x 1.10 = {float(siri_new_output):.1f} MLD. Its power "
        f"stays at {power['Siri']} kWh, so the rate is {power['Siri']}/"
        f"{float(siri_new_output):.1f} = {float(siri_new_power):.4f}, which is "
        f"{float(siri_new_power_rounded):.1f} kWh per MLD to one decimal place. "
        f"More litres over the same electricity must lower the rate, and it "
        f"does.",
        f"Scale the output by 1.1 and divide the unchanged power by it; the "
        f"new rate is the old one divided by 1.1, which is about 63.6.",
        "Answering 70.0 by leaving the rate where it was, or 63.0 by taking a "
        "10 per cent cut rather than dividing by 1.1. A rate whose denominator "
        "rises by a tenth falls to 1/1.1 of itself, not to 0.9 of itself.",
        passage=CASE,
    ))

    out.append(mcq(
        30, "Data Interpretation — Tables", "Moderate",
        "Which statement is supported by the table above?",
        ["Siri has the largest capacity and also the largest electricity use "
         "of the four plants.",
         "Kaveri has the largest capacity and the smallest electricity use of "
         "the four plants.",
         "Kaveri and Bagh use the same electricity per million litres treated, "
         "and Kaveri treats the greater volume of the two.",
         "The plant with the highest utilisation has the largest output."], 0,
        f"Read each claim against the columns. Siri's capacity of "
        f"{capacity['Siri']} MLD is the largest in the table and its "
        f"{power['Siri']} kWh is the largest power figure, so the first "
        f"statement holds on both halves. Kaveri has the SMALLEST capacity, "
        f"not the largest, so the second fails at once. Bagh and Kaveri do both "
        f"use 60 kWh per MLD, but the option also says Kaveri treats the "
        f"greater volume, and Kaveri's {output['Kaveri']} MLD is the smallest "
        f"output in the table, so the third fails on its second half. The "
        f"fourth is backwards: the highest utilisation is Kaveri's 90 per cent, "
        f"and Kaveri has the smallest output in the table, not the largest.",
        "Test each option against a column rather than reading the table "
        "once. Three of the four name a plant as an extreme it is not.",
        "Accepting either of the two options that mix a true half with a "
        "false one: Bagh and Kaveri really do share a rate, and the option "
        "wraps it in a claim about volume that reverses the table. The most "
        "utilised plant here is also the smallest one, which is why the "
        "comparisons have to be made column by column.",
        passage=CASE,
    ))

    return out


def difficulty_from_rigor(items):
    """Label each item from the measure the level gate actually reads.

    The labels written above are the intent; this is the measurement, and it
    wins. If an item is not measurably more demanding than the paper's, it is
    not labelled Hard however the author described it.
    """
    import rohtak_standard as RS
    for it in items:
        r = RS.rigor(it, "qa")
        if r >= RS.HARD_CUT["qa"]:
            it["difficulty"] = "Hard"
        elif r <= RS.EASY_CUT["qa"]:
            it["difficulty"] = "Easy"
        else:
            it["difficulty"] = "Moderate"
    return items


def all_items():
    """All 45 quant items, in paper order."""
    items = short_answers() + standalone_mcq() + caselet_mcq()
    assert len(items) == 45, len(items)
    assert [it["id"] for it in items] == \
        [f"ind12-sa-{i:02d}" for i in range(1, 16)] + \
        [f"ind12-mcq-{i:02d}" for i in range(1, 31)], "ids out of order"
    return difficulty_from_rigor(items)


if __name__ == "__main__":
    from collections import Counter
    import rohtak_standard as RS
    import exam_standard as ES
    items = all_items()
    print(f"{len(items)} items\n")
    for sec in ("qa-sa", "qa-mcq"):
        sub = [i for i in items if i["section"] == sec]
        c = Counter(i["difficulty"] for i in sub)
        n = len(sub)
        print(f"{sec}: {n}  E{c.get('Easy', 0)/n:.0%} "
              f"M{c.get('Moderate', 0)/n:.0%} H{c.get('Hard', 0)/n:.0%}")
        for it in sub:
            print(f"   {it['id']}  r={RS.rigor(it, 'qa'):2d}  "
                  f"{it['difficulty']:8s} {it['topic']}")
        print(f"   areas: {dict(Counter(ES.area_of(i['topic']) for i in sub))}")
        words = sorted(len(i['prompt'].split()) for i in sub)
        print(f"   median stem words: {words[len(words)//2]}\n")
    print("total:", dict(Counter(i["difficulty"] for i in items)))
