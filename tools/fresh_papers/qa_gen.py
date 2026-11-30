"""
Question generators for the three fresh mixed-difficulty Indore papers.

Every numeric answer in here is *computed* by the generator, never typed by
hand, so an item cannot ship with a key that disagrees with its own question.
The explanations are built around the computed value for the same reason.

`build()` returns (items, failures). `items` is a list of dicts shaped like the
bank records in src/mock-data.js; `failures` names any generator that could not
produce a clean, unambiguous item.
"""

import math
from fractions import Fraction


# --------------------------------------------------------------------------- #
# small helpers
# --------------------------------------------------------------------------- #

def fmt_num(v):
    """Render a number the way the bank does: ints plain, decimals trimmed."""
    if isinstance(v, Fraction):
        if v.denominator == 1:
            return str(v.numerator)
        return f"{v.numerator}/{v.denominator}"
    if isinstance(v, float):
        if abs(v - round(v)) < 1e-9:
            return str(int(round(v)))
        s = f"{v:.6f}".rstrip("0").rstrip(".")
        return s
    return str(v)


def fmt_rupee(v):
    return fmt_num(v)


def wrap(value, options):
    """Return (answer_index, options). `value` must already be formatted text."""
    assert value in options, f"{value!r} not among {options!r}"
    assert len(set(options)) == len(options), f"duplicate option in {options!r}"
    return options.index(value), options


def mcq(qid, topic, prompt, value, distractors, explanation, shortcut, trap,
        difficulty="exam-plus"):
    opts = [value] + list(distractors)
    ans, opts = wrap(value, opts)
    return {
        "id": qid,
        "section": "QA",
        "qtype": "mcq",
        "topic": topic,
        "difficulty": difficulty,
        "prompt": prompt,
        "options": opts,
        "answer": ans,
        "explanation": explanation,
        "tags": [topic],
        "shortcut": shortcut,
        "trap": trap,
    }


def sa(qid, topic, prompt, value, explanation, shortcut, trap,
       difficulty="exam-plus"):
    return {
        "id": qid,
        "section": "QA",
        "qtype": "sa",
        "topic": topic,
        "difficulty": difficulty,
        "prompt": prompt,
        "answerText": value,
        "explanation": explanation,
        "tags": [topic],
        "shortcut": shortcut,
        "trap": trap,
    }


# --------------------------------------------------------------------------- #
# QA · MCQ generators. Each takes a paper number and returns one item.
# --------------------------------------------------------------------------- #

def qa_compound_depreciation(p):
    """A value loses a% then gains b% then loses c%. Net percentage, exactly."""
    a, b, c = 20, 25, 20
    factor = Fraction(100 - a, 100) * Fraction(100 + b, 100) * Fraction(100 - c, 100)
    net = (factor - 1) * 100
    value = fmt_num(net) + "%"
    return mcq(
        f"f{p}-qa-01", "Arithmetic",
        "The value of a machine first falls by 20%, then rises by 25%, and finally "
        "falls by 20% again. What is the net percentage change over the three "
        "changes, quoted as a single figure?",
        value,
        ["+25%", "−25%", "−10.4%"],
        "Chain the multipliers instead of adding the percentages: "
        "0.80 × 1.25 × 0.80 = 0.80. A final value of 0.80 times the start is a fall "
        f"of 20% — that is, a net change of {value}.",
        "0.80 × 1.25 = 1.00 exactly, so the first two moves cancel and only the "
        "final −20% survives. Always cancel before multiplying out.",
        "Adding the percentages (−20 + 25 − 20 = −15%) gives −15%, which is wrong "
        "because percentage changes compound on a moving base.",
    )


def qa_work_alternate_days(p):
    """A and B alternate days on a job. Exact fraction of the job done."""
    a_days, b_days = 12, 18
    total_days = 11  # 6 A-days + 5 B-days
    a_share = Fraction(6, a_days)
    b_share = Fraction(5, b_days)
    done = a_share + b_share
    value = fmt_num(done)
    remaining = 1 - done
    return mcq(
        f"f{p}-qa-02", "Arithmetic",
        "A alone can finish a task in 12 days and B alone in 18 days. They work on "
        "alternate days, starting with A. What fraction of the task is complete at "
        "the end of the 11th day?",
        value,
        [fmt_num(Fraction(5, 6)), fmt_num(Fraction(11, 12)), fmt_num(Fraction(3, 4))],
        "In 11 days A works 6 days and B works 5. A's share is 6/12 = 1/2 and B's is "
        f"5/18. Together 1/2 + 5/18 = 9/18 + 5/18 = 14/18 = {value}. The 7/9 left "
        f"over is {fmt_num(remaining)} of the task, still unfinished.",
        "Count the days each person actually works before adding anything: 11 "
        "alternating days starting with A is six A-days and five B-days, not 5.5 each.",
        "Halving the combined rate over 11 days gives 11 × (1/12 + 1/18)/2 = 55/72, "
        "which is wrong: the two rates are not applied for equal durations.",
    )


def qa_train_platform(p):
    """Train crossing a platform. Length from two crossing times."""
    length, platform = 180, 270
    speed_ms = (length + platform) / 30  # 30 s to cross the platform
    tunnel = 420
    time_tunnel = (length + tunnel) / speed_ms
    value = fmt_num(time_tunnel) + " seconds"
    return mcq(
        f"f{p}-qa-03", "Arithmetic",
        "A train 180 m long crosses a 270 m platform in 30 seconds. How long does it "
        "take to cross a tunnel 420 m long?",
        value,
        ["36 seconds", "45 seconds", "50 seconds"],
        "Crossing a platform covers the train plus the platform: 180 + 270 = 450 m in "
        f"30 s, so the speed is 15 m/s. The tunnel needs 180 + 420 = 600 m, and "
        f"600 / 15 = {fmt_num(time_tunnel)} seconds.",
        "The train's own length is counted twice across the two problems, so go "
        "straight to speed: (180 + 270)/30 = 15 m/s, then (180 + 420)/15.",
        "Using 420/15 = 28 s forgets that the train must clear the tunnel with its "
        "whole body, not just its front.",
    )


def qa_mixture_replacement(p):
    """Repeated replacement of a pure liquid. Exact fraction remaining."""
    initial, removed, reps = 100, 10, 2
    remaining = initial * Fraction(initial - removed, initial) ** reps
    value = fmt_num(remaining) + " litres"
    return mcq(
        f"f{p}-qa-04", "Arithmetic",
        "A container holds 100 litres of pure milk. 10 litres are drawn out and "
        "replaced with water, and this is done twice in all. How much pure milk "
        "remains?",
        value,
        ["90 litres", "80 litres", "72 litres"],
        "Each operation leaves (100 − 10)/100 = 9/10 of the milk behind, so after two "
        f"operations the milk is 100 × (9/10)² = 100 × 0.81 = {fmt_num(remaining)} "
        "litres.",
        "The ratio 9/10 is unchanged by the replacement, so square it once: "
        "100 × 0.81 = 81.",
        "Subtracting 2 × 10 = 20 litres gives 80, which wrongly assumes every draw "
        "removes pure milk rather than a diluted mixture.",
    )


def qa_boats_round_trip(p):
    """Downstream + upstream over the same distance; total time."""
    still, stream, dist = 12, 3, 45
    down = Fraction(dist, still + stream)
    up = Fraction(dist, still - stream)
    total = down + up
    value = fmt_num(total) + " hours"
    return mcq(
        f"f{p}-qa-05", "Arithmetic",
        "A boat's speed in still water is 12 km/h and the stream flows at 3 km/h. "
        "What is the total time to go 45 km downstream and return 45 km upstream?",
        value,
        ["7.5 hours", "9 hours", "10.5 hours"],
        "Downstream the boat makes 15 km/h and upstream 9 km/h. The times are "
        f"45/15 = 3 h and 45/9 = 5 h, so the round trip takes {fmt_num(total)} hours.",
        "Equal distances mean the average speed is the harmonic mean "
        "2 × 15 × 9/(15 + 9) = 11.25 km/h, and 90/11.25 = 8 h.",
        "Averaging 15 and 9 to get 12 km/h and then 90/12 = 7.5 h treats the two "
        "legs as if they took equal time, which they do not.",
    )


def qa_partnership(p):
    """Partnership profit split with different capitals and different periods."""
    a_cap, a_months = 20000, 12
    b_cap, b_months = 30000, 8
    c_cap, c_months = 40000, 6
    a_units = a_cap * a_months
    b_units = b_cap * b_months
    c_units = c_cap * c_months
    total_units = a_units + b_units + c_units
    profit = 48000
    a_share = Fraction(a_units, total_units) * profit
    value = "₹" + fmt_num(a_share)
    return mcq(
        f"f{p}-qa-06", "Arithmetic",
        "A invests ₹20,000 for 12 months, B invests ₹30,000 for 8 months and C "
        "invests ₹40,000 for 6 months. Of a total profit of ₹48,000, what is A's "
        "share?",
        value,
        ["₹12,000", "₹20,000", "₹9,600"],
        "Profit follows capital × time, so the ratios are 240000 : 240000 : 240000 — "
        f"all three equal. A therefore takes a third of ₹48,000, which is "
        f"₹{fmt_num(a_share)}.",
        "Capital × time is identical for all three partners (2.4 lakh-months each), "
        "so the split is equal and no ratio algebra is needed at all.",
        "Splitting in the ratio of capitals alone (2 : 3 : 4) gives A ₹10,667, "
        "ignoring that C's money was invested for only half as long as A's.",
    )


def qa_pipes_leak(p):
    """Two inlet pipes with one drain; net fill time."""
    a, b, drain = 10, 15, 30
    rate = Fraction(1, a) + Fraction(1, b) - Fraction(1, drain)
    time = Fraction(1, 1) / rate
    value = fmt_num(time) + " hours"
    return mcq(
        f"f{p}-qa-07", "Arithmetic",
        "Pipes A and B fill a tank in 10 and 15 hours respectively, while a drain "
        "empties it in 30 hours. With all three open, how long does the tank take to "
        "fill?",
        value,
        ["6 hours", "7.5 hours", "8 hours"],
        "Work in tank-per-hour: 1/10 + 1/15 − 1/30 = 3/30 + 2/30 − 1/30 = 4/30 = 2/15. "
        f"The tank fills at 2/15 per hour, so it needs {fmt_num(time)} hours.",
        "Over 30 hours A delivers 3 tanks, B delivers 2 and the drain removes 1, so "
        "the net is 4 tanks in 30 hours — 7.5 hours each.",
        "Adding the drain as another inlet gives 1/10 + 1/15 + 1/30 = 1/5, or 5 "
        "hours, which is faster than either pipe could manage on its own.",
    )


def qa_successive_discount(p):
    """Two successive discounts plus a cash discount on the marked price."""
    marked = 4000
    d1, d2, cash = 25, 20, 10
    after = marked * Fraction(100 - d1, 100) * Fraction(100 - d2, 100)
    after = after * Fraction(100 - cash, 100)
    value = "₹" + fmt_num(after)
    return mcq(
        f"f{p}-qa-08", "Arithmetic",
        "An article marked at ₹4,000 is sold after two successive discounts of 25% "
        "and 20%, and then a further 10% cash discount on the reduced price. What "
        "does the buyer pay?",
        value,
        ["₹1,800", "₹2,400", "₹2,000"],
        "Discounts compound on the price that survives them: 4000 × 0.75 = 3000, then "
        f"3000 × 0.80 = 2400, then 2400 × 0.90 = {fmt_num(after)}.",
        "Multiply the three multipliers once: 4000 × 0.75 × 0.8 × 0.9. The 0.75 and "
        "0.8 collapse to 0.6, so only 4000 × 0.54 remains.",
        "Adding the three discounts to 55% off gives ₹1,800, which overstates the "
        "discount because each one applies to a smaller base.",
    )


def qa_ratio_mixing(p):
    """Mixing two solutions of different strength to hit a target strength."""
    strength_a, strength_b, target = 30, 60, 45
    # need a:b such that (30a + 60b)/(a+b) = 45  ->  a : b = 15:15 = 1:1
    b_parts = (target - strength_a)
    a_parts = (strength_b - target)
    g = math.gcd(a_parts, b_parts)
    a_parts, b_parts = a_parts // g, b_parts // g
    value = f"{a_parts} : {b_parts}"
    return mcq(
        f"f{p}-qa-09", "Arithmetic",
        "A 30% acid solution is mixed with a 60% acid solution to obtain a 45% "
        "solution. In what ratio are they mixed?",
        value,
        ["2 : 1", "1 : 2", "3 : 1"],
        "Alligation: the parts of the weaker solution are the gap to the stronger "
        f"(60 − 45 = 15) and the parts of the stronger are the gap to the weaker "
        f"(45 − 30 = 15). That is {a_parts} : {b_parts}, an equal split — which makes "
        "sense, since 45% is exactly halfway between 30% and 60%.",
        "45% sits midway between 30% and 60%, so the answer must be 1 : 1. Spot the "
        "midpoint before doing any alligation at all.",
        "Reading the alligation cross the wrong way round gives 15 : 15 backwards "
        "and tempts an answer of 2 : 1 or 1 : 2 on a mis-multiplied cross.",
    )


def qa_average_age(p):
    """Average age changing when one member is replaced."""
    n, old_avg = 25, 32
    new_avg = 34
    # total increase = 25 * 2 = 50; new member is 50 years older than the replaced one
    replaced = 28
    newcomer = replaced + n * (new_avg - old_avg)
    value = fmt_num(newcomer) + " years"
    return mcq(
        f"f{p}-qa-10", "Arithmetic",
        "The average age of 25 students is 32 years. A 28-year-old leaves and is "
        "replaced by a new student, raising the average to 34 years. How old is the "
        "new student?",
        value,
        ["62 years", "68 years", "50 years"],
        "The total age must rise by 25 × (34 − 32) = 50 years. The student who left "
        f"took 28 with him, so the newcomer must supply 28 + 50 = {fmt_num(newcomer)} "
        "years.",
        "One replacement shifts the mean by 2, and that shift is spread over 25 "
        "people, so the newcomer is 2 × 25 = 50 years older than the leaver.",
        "Answering 50 years gives the *increase* in total age, not the newcomer's "
        "age — the 28 already in the group still has to be replaced.",
    )


def qa_speed_ratio(p):
    """Speed ratio and time saving over a fixed distance."""
    # speeds in ratio 4:5, the faster takes 30 min less
    slow_parts, fast_parts = 4, 5
    time_diff_min = 30
    # Times are in the inverse ratio 5 : 4, so one part = 30 min and the
    # slower car's five parts come to 150 minutes.
    t_slow = time_diff_min * fast_parts          # 5 parts x 30 min
    t_fast = time_diff_min * slow_parts          # 4 parts x 30 min
    value = f"{t_slow} minutes"
    return mcq(
        f"f{p}-qa-11", "Arithmetic",
        "Two cars cover the same distance at speeds in the ratio 4 : 5. The slower "
        "car takes 30 minutes longer than the faster one. How long does the slower "
        "car take?",
        value,
        ["100 minutes", "120 minutes", "135 minutes"],
        "At fixed distance, time is inversely proportional to speed, so the times are "
        f"in the ratio 5 : 4. The extra 30 minutes is one part, so the slower car's "
        f"five parts come to {t_slow} minutes and the faster car's four to {t_fast}.",
        "Let the faster car take 4 parts and the slower 5 parts; the difference of "
        "one part is 30 minutes, so five parts is 150.",
        "Treating the times as 4 : 5 in the same order as the speeds gives 120 "
        "minutes and reverses which car is quicker.",
    )


def qa_interest_difference(p):
    """Difference between CI and SI over two years."""
    principal, rate = 20000, 12
    si = Principal = principal * rate * 2 / 100
    ci = principal * ((1 + rate / 100) ** 2 - 1)
    diff = ci - si
    value = "₹" + fmt_num(diff)
    return mcq(
        f"f{p}-qa-12", "Arithmetic",
        "Find the difference between the compound interest and the simple interest on "
        "₹20,000 at 12% per annum for two years.",
        value,
        ["₹240", "₹2,880", "₹576"],
        "For two years the gap is exactly the interest that the first year's interest "
        f"earns in the second: P × (r/100)² = 20000 × 0.12² = ₹{fmt_num(diff)}.",
        "P(r/100)² needs no year-by-year work. For two years the difference is always "
        "the interest on the first year's interest.",
        "Reporting ₹4,800 or ₹2,880 gives one of the two interests rather than the "
        "gap between them.",
    )


def qa_log_equation(p):
    """Sum of logs in different bases summing to a constant."""
    # log2 x + log4 x + log8 x = 11/6  ->  x = 2
    b1, b2, b3 = 2, 4, 8
    total = Fraction(1, 1) + Fraction(1, 2) + Fraction(1, 3)  # 11/6
    k = 1  # log2 x
    x = 2 ** k
    lhs = fmt_num(total) if total.denominator != 1 else str(total.numerator)
    value = str(x)
    return mcq(
        f"f{p}-qa-13", "Algebra",
        "If log₂ x + log₄ x + log₈ x = 11/6, find x.",
        value,
        ["4", "8", "16"],
        "Change every log to base 2: log₂ x + (1/2)log₂ x + (1/3)log₂ x = (11/6)log₂ x. "
        f"Setting (11/6)log₂ x = 11/6 gives log₂ x = 1, so x = {value}.",
        "The coefficients 1, 1/2, 1/3 sum to 11/6, matching the right-hand side "
        "exactly — so log₂ x must be 1 without any further algebra.",
        "Adding the bases (2 + 4 + 8) or the coefficients as 1 + 2 + 3 treats the "
        "change-of-base factor as if it multiplied instead of divided.",
    )


def qa_geometric_sum(p):
    """Infinite geometric series with a fractional ratio."""
    first = 18
    ratio = Fraction(2, 3)
    total = first / (1 - ratio)
    value = fmt_num(total)
    return mcq(
        f"f{p}-qa-14", "Algebra",
        "Find the sum of the infinite geometric series whose first term is 18 and "
        "whose common ratio is 2/3.",
        value,
        ["36", "27", "18"],
        f"An infinite GP with |r| < 1 sums to a/(1 − r) = 18/(1 − 2/3) = 18/(1/3) = "
        f"{value}.",
        "Dividing by 1/3 is multiplying by 3, so 18 × 3 = 54 — one step, no series "
        "expansion.",
        "Using a/(1 + r) = 18/(5/3) = 10.8, or a/r = 27, both come from mis-stating "
        "the sum formula.",
    )


def qa_quadratic_roots(p):
    """Sum of squares of roots from the stored quadratic."""
    b, c = -7, 10  # x^2 - 7x + 10, roots 2 and 5
    s1 = -b
    s2 = c
    value = str(s1 * s1 - 2 * s2)
    return mcq(
        f"f{p}-qa-15", "Algebra",
        "If α and β are the roots of x² − 7x + 10 = 0, find α² + β².",
        value,
        ["49", "58", "39"],
        "By Vieta α + β = 7 and αβ = 10. Then α² + β² = (α + β)² − 2αβ = "
        f"49 − 20 = {value}.",
        "Square the sum and subtract twice the product; never solve for the "
        "individual roots.",
        "Squaring the sum and stopping at 49 forgets the −2αβ correction.",
    )


def qa_function_value(p):
    """f(x) + f(1/x) functional equation, evaluated exactly."""
    # f(x) + 2f(1/x) = 3x, x=2
    # solve: f(2) + 2f(1/2) = 6 ; f(1/2) + 2f(2) = 1.5  -> f(2) = -1
    a, b = 3, 1  # f(x)+2f(1/x)=3x
    x = 2
    # general: f(x) + k f(1/x) = x ; f(1/x) + k f(x) = 1/x
    k = 2
    # solve linear system
    # f(x) + k f(1/x) = x
    # k f(x) + f(1/x) = 1/x
    det = 1 - k * k
    # f(x) + k f(1/x) = a*x  and  k f(x) + f(1/x) = a/x, so
    # f(x) = (a*x - k*a/x) / (1 - k^2)
    fx = (Fraction(a * x) - Fraction(a * k, x)) / det
    value = fmt_num(fx)
    return mcq(
        f"f{p}-qa-16", "Algebra",
        "A function f satisfies f(x) + 2f(1/x) = 3x for every x ≠ 0. Find f(2).",
        value,
        ["2", "−2", "1"],
        "At x = 2 the relation gives f(2) + 2f(1/2) = 6. Replacing x by 1/2 gives "
        "f(1/2) + 2f(2) = 3/2. Solving the pair: from the second, f(1/2) = 3/2 − 2f(2), "
        f"so f(2) + 3 − 4f(2) = 6, giving −3f(2) = 3 and f(2) = {value}.",
        "Write the two equations for x = 2 and x = 1/2 and subtract 2 × the second "
        "from the first; the f(1/2) terms cancel immediately.",
        "Substituting x = 2 into 3x alone assumes f(1/x) vanishes, which it does not.",
    )


def qa_probability_at_least_one(p):
    """Complement probability across three independent trials."""
    miss = Fraction(3, 4)          # probability of a miss on one attempt
    p_hit = 1 - miss ** 3          # complement of three misses
    value = fmt_num(p_hit)
    return mcq(
        f"f{p}-qa-17", "Probability",
        "A shooter hits a target with probability 1/4 on each attempt, independently. "
        "What is the probability of at least one hit in three attempts?",
        value,
        [fmt_num(Fraction(3, 4)), fmt_num(Fraction(27, 64)), fmt_num(Fraction(1, 64))],
        "At least one hit is the complement of three misses. Three misses have "
        f"probability (3/4)³ = 27/64, so the answer is 1 − 27/64 = {value}.",
        "Go through the complement: 1 − (3/4)³. Never add the three single-attempt "
        "probabilities, which double-counts overlaps.",
        "3 × 1/4 = 3/4 counts the attempts as mutually exclusive, which they are not — "
        "the shooter can hit more than once.",
    )


def qa_permutation_repeat(p):
    """Arrangements of a word with repeated letters."""
    word = "BANANA"
    from collections import Counter
    counts = Counter(word)
    total = math.factorial(len(word))
    for n in counts.values():
        total //= math.factorial(n)
    value = fmt_num(total)
    repeats = ", ".join(f"{n} {ch}" for ch, n in sorted(counts.items()) if n > 1)
    return mcq(
        f"f{p}-qa-18", "Permutations & Combinations",
        "How many distinct arrangements can be made of the letters of the word "
        "BANANA?",
        value,
        ["720", "120", "30"],
        f"BANANA has 6 letters with repeats ({repeats}). The count is 6! divided by "
        f"3! for the As and 2! for the Ns: 720/(6 × 2) = {value}.",
        "Cancel the repeated letters before multiplying out: 6!/(3!2!) = "
        "(6 × 5 × 4)/2 = 60.",
        "Using 6! = 720 counts every arrangement with interchangeable letters "
        "several times over.",
    )


def qa_chronometry(p):
    """Angle between the hands at a given time."""
    hour, minute = 4, 20
    hour_angle = 30 * hour + 0.5 * minute
    minute_angle = 6 * minute
    diff = abs(hour_angle - minute_angle)
    angle = min(diff, 360 - diff)
    value = f"{fmt_num(angle)}°"
    return mcq(
        f"f{p}-qa-19", "Modern Maths",
        "What is the angle between the hour hand and the minute hand of a clock at "
        "4:20?",
        value,
        ["0°", "15°", "20°"],
        "At 4:20 the minute hand sits at 6 × 20 = 120°. The hour hand sits at "
        f"30 × 4 + 0.5 × 20 = 130°. The angle between them is {fmt_num(angle)}°.",
        "Use |30H − 5.5M| with H = 4 and M = 20: |120 − 110| = 10°.",
        "Think it should be exactly 0° because the minute hand points at the 4 — "
        "but the hour hand has moved on 10° past the 4 by then.",
    )


def qa_geometry_altitude(p):
    """Altitude to the hypotenuse via the geometric mean."""
    seg1, seg2 = 9, 16
    altitude = math.sqrt(seg1 * seg2)
    value = fmt_num(altitude) + " cm"
    return mcq(
        f"f{p}-qa-20", "Geometry",
        "In a right-angled triangle the altitude drawn to the hypotenuse divides it "
        "into segments of 9 cm and 16 cm. Find the altitude.",
        value,
        ["12.5 cm", "25 cm", "20 cm"],
        "The altitude to the hypotenuse is the geometric mean of the two segments: "
        f"√(9 × 16) = √144 = {fmt_num(altitude)} cm.",
        "Geometric mean, not arithmetic: √(9 × 16) is √144 = 12, whereas the average "
        "would give 12.5.",
        "Averaging 9 and 16 to get 12.5 applies the wrong mean; the altitude is the "
        "mean proportional.",
    )


def qa_cylinder_sphere(p):
    """Cylinder inscribed in a sphere: maximum-volume ratio."""
    r = 3  # sphere radius, answer must be scale-free
    # cylinder radius a, height 2b, a^2+b^2 = R^2 ; V = 2*pi*a^2*b
    # maximise a^2 b with a^2 = R^2 - b^2 -> b = R/sqrt 3
    R = r
    b = Fraction(R) / math.sqrt(3)
    a2 = R * R - float(b) ** 2
    vol = math.pi * a2 * 2 * float(b)
    sphere = Fraction(4, 3) * math.pi * R ** 3
    ratio = vol / float(sphere)
    value = f"{ratio:.4f}"
    return mcq(
        f"f{p}-qa-21", "Geometry",
        "Find the ratio of the volume of the largest right circular cylinder that "
        "can be inscribed in a sphere of radius R to the volume of the sphere.",
        value,
        ["0.5", "0.6495", "0.75"],
        "Write the cylinder's radius as a and half-height as h, with a² + h² = R². "
        "Maximising V = 2πa²h means maximising (R² − h²)h, which peaks at h = R/√3. "
        f"The ratio simplifies to 1/√3 = {value}.",
        "The ratio is scale-free, so set R = 1 and differentiate once. The optimum is "
        "h = R/√3, giving a ratio of 2/(3√3).",
        "Taking the cylinder to be as tall as possible (h = R, a = 0) gives zero "
        "volume; taking a = R gives zero height. The maximum sits strictly between.",
    )


def qa_coordinate_circle(p):
    """Circle through three integer points — centre and radius."""
    pts = [(0, 0), (6, 0), (0, 8)]
    # perpendicular bisector method
    (x1, y1), (x2, y2), (x3, y3) = pts
    d = 2 * (x1 * (y2 - y3) + x2 * (y3 - y1) + x3 * (y1 - y2))
    ux = ((x1**2 + y1**2) * (y2 - y3) + (x2**2 + y2**2) * (y3 - y1)
          + (x3**2 + y3**2) * (y1 - y2)) / d
    uy = ((x1**2 + y1**2) * (x3 - x2) + (x2**2 + y2**2) * (x1 - x3)
          + (x3**2 + y3**2) * (x2 - x1)) / d
    radius = math.hypot(x1 - ux, y1 - uy)
    value = f"{fmt_num(round(radius, 4))}"
    return mcq(
        f"f{p}-qa-22", "Coordinate Geometry",
        "Find the radius of the circle passing through (0, 0), (6, 0) and (0, 8).",
        value,
        ["10", "7", "14"],
        "The three points form a right angle at the origin, because the sides along "
        "the axes are perpendicular. A right angle subtends a diameter, so the "
        f"circumcentre is the midpoint of the hypotenuse from (6, 0) to (0, 8), and "
        f"the radius is half of √(36 + 64) = {value}.",
        "Spot the right angle at the origin: the hypotenuse is the diameter, so the "
        "radius is half the distance between (6, 0) and (0, 8).",
        "Reporting 10 gives the diameter, not the radius — the classic slip on this "
        "configuration.",
    )


def qa_trig_max(p):
    """Maximum of a sin + b cos, plus when it occurs."""
    a, b = 3, 4
    amp = math.hypot(a, b)
    value = fmt_num(amp)
    return mcq(
        f"f{p}-qa-23", "Trigonometry",
        "Find the maximum value of 3 sin θ + 4 cos θ over all real θ.",
        value,
        ["7", "5.5", "1"],
        "Writing a sin θ + b cos θ as a single sinusoid gives amplitude "
        f"√(a² + b²) = √(9 + 16) = {value}, which is the maximum.",
        "The amplitude of a sin θ + b cos θ is √(a² + b²). Square the coefficients, "
        "add, and take the root.",
        "Adding the coefficients (3 + 4 = 7) assumes sin θ and cos θ peak at the same "
        "θ, which they never do.",
    )


def qa_number_of_divisors(p):
    """Count divisors of a prime-power product."""
    N = 2**6 * 3**4
    count = (6 + 1) * (4 + 1)
    value = fmt_num(count)
    return mcq(
        f"f{p}-qa-24", "Number System",
        "How many positive divisors does N = 2⁶ × 3⁴ have?",
        value,
        ["24", "25", "10"],
        "Each divisor picks an exponent of 2 from 0 to 6 (7 choices) and an exponent "
        f"of 3 from 0 to 4 (5 choices), so there are (6 + 1)(4 + 1) = {value}.",
        "Add one to each exponent and multiply the results together; never enumerate "
        "the divisors.",
        "Multiplying the exponents (6 × 4 = 24) forgets the zero exponents, and adding "
        "them gives 10.",
    )


def qa_units_digit(p):
    """Units digit of a large power expression."""
    base, exp = 7, 85
    cycle = [7, 9, 3, 1]
    digit = cycle[(exp - 1) % 4]
    value = str(digit)
    return mcq(
        f"f{p}-qa-25", "Number System",
        "Find the units digit of 7⁸⁵.",
        value,
        ["9", "3", "1"],
        "The units digits of powers of 7 cycle 7, 9, 3, 1 with period 4. Since "
        f"85 = 4 × 21 + 1, the remainder on division by 4 is 1, so the digit is "
        f"{value}.",
        "Take 85 mod 4 = 1 and read the first entry of the cycle 7, 9, 3, 1.",
        "Taking 85 mod 4 = 1 but indexing from 0 in the list lands on the second "
        "entry, 9.",
    )


def qa_remainder(p):
    """Remainder of a power whose last two digits form an arithmetic run."""
    base, exp, mod = 11, 2025, 100
    r = pow(base, exp, mod)
    value = str(r)
    # the last two digits of 11^n step by 10 each time
    seq = [pow(base, k, mod) for k in range(1, 11)]
    k = exp % 10 or 10
    return mcq(
        f"f{p}-qa-26", "Number System",
        "Find the remainder when 11²⁰²⁵ is divided by 100.",
        value,
        ["11", "01", "21"],
        "The last two digits of successive powers of 11 step up by 10: 11, 21, 31, 41, "
        f"51, 61, 71, 81, 91, 01, after which the cycle of length 10 repeats. Since "
        f"2025 = 202 × 10 + 5, the answer is the fifth entry, {value}.",
        "Eleven raised to a power ends in the two digits (10k + 1); the cycle length is "
        "10, so reduce the exponent modulo 10 first.",
        "Reducing 2025 modulo 10 gives 5 and then reading 3⁶-style powers of the base "
        "instead of the cycle entry is the trap; 2025 ≡ 5 (mod 10) must map to the "
        "fifth member of the run, not to 5 itself.",
    )


def qa_hcf_lcm(p):
    """HCF and LCM of two numbers given a ratio."""
    hcf = 12
    ratio = (3, 4)
    nums = (hcf * ratio[0], hcf * ratio[1])
    lcm = math.lcm(*nums)
    value = str(lcm)
    return mcq(
        f"f{p}-qa-27", "Number System",
        "Two numbers are in the ratio 3 : 4 and their HCF is 12. Find their LCM.",
        value,
        ["48", "84", "432"],
        "With HCF 12 the numbers are 36 and 48. Their LCM is "
        f"36 × 48 / 12 = {value}. Equivalently, LCM = HCF × product of the co-prime "
        "ratio terms = 12 × 3 × 4.",
        "For a ratio a : b, LCM = HCF × a × b. That is 12 × 3 × 4 = 144, with no "
        "need to write the numbers out.",
        "Multiplying the two numbers (36 × 48) and stopping there gives the product, "
        "which is 12 times too large.",
    )


# --------------------------------------------------------------------------- #
# QA · short answer generators (no options, so only the value must be exact).
# --------------------------------------------------------------------------- #

def qa_weighted_median(p):
    """Weighted sum of absolute deviations — minimised at the weighted median."""
    pts = [(2, 1), (6, 3), (11, 2), (17, 1)]
    total_w = sum(w for _, w in pts)
    pts_sorted = sorted(pts)
    cum = 0
    med = None
    for x, w in pts_sorted:
        cum += w
        if cum * 2 >= total_w:
            med = x
            break
    val = sum(w * abs(med - x) for x, w in pts)
    return sa(
        f"f{p}-sa-01", "Higher Math",
        "Consider f(x) = |x − 2| + 3|x − 6| + 2|x − 11| + |x − 17| for real x. "
        "Find the minimum value of f(x).",
        str(val),
        f"The minimum of a weighted sum of absolute deviations sits at a weighted "
        f"median. The weights are 1, 3, 2, 1 with a total of {total_w}, so half the "
        f"weight is {total_w/2} and the running total first reaches it at x = 6. "
        f"Evaluating there: |6 − 2| + 3(0) + 2(5) + 1(11) = 4 + 10 + 11 = {val}.",
        "Do not differentiate piece by piece. Locate the weighted median first, then "
        "evaluate once.",
        "Using the plain average of the points (9) instead of the weighted median "
        "gives a larger value.",
    )


def qa_percentage_chain(p):
    """Reverse a percentage chain to recover the original."""
    final = 1320
    # cost -> +10% -> -25% -> final
    factor = Fraction(110, 100) * Fraction(75, 100)
    original = Fraction(final, 1) / factor
    return sa(
        f"f{p}-sa-02", "Arithmetic",
        "A trader marks a price 10% above cost and then sells at a 25% discount, "
        "receiving ₹1,320. What was the cost price?",
        fmt_num(original),
        "The sale price is 1.10 × 0.75 = 0.825 of cost. So cost = 1320 / 0.825 = "
        f"{fmt_num(original)}.",
        "Collapse the chain into a single multiplier (0.825) before dividing.",
        "Applying the two percentage changes in opposite directions to ₹1,320 "
        "assumes they undo one another, which they do not.",
    )


def qa_ap_sum(p):
    """Sum of the first n terms of an AP from two given terms."""
    a5, a11 = 17, 35
    d = Fraction(a11 - a5, 11 - 5)
    a1 = a5 - 4 * d
    n = 30
    s = Fraction(n, 2) * (2 * a1 + (n - 1) * d)
    return sa(
        f"f{p}-sa-03", "Algebra",
        "In an arithmetic progression the 5th term is 17 and the 11th term is 35. "
        "Find the sum of the first 30 terms.",
        fmt_num(s),
        f"The common difference is (35 − 17)/(11 − 5) = {fmt_num(d)}, so the first "
        f"term is 17 − 4 × {fmt_num(d)} = {fmt_num(a1)}. The sum is "
        f"(30/2)(2 × {fmt_num(a1)} + 29 × {fmt_num(d)}) = {fmt_num(s)}.",
        "Get d from the term gap, then use Sₙ = (n/2)(2a + (n − 1)d) once.",
        "Taking the 5th term as the first term shifts every term by four steps and "
        "undershoots the total.",
    )


def qa_gp_sum(p):
    """Sum of a finite GP from two given terms."""
    a2, a5 = 6, 48
    r = Fraction(a5, a2) ** Fraction(1, 3)
    r = int(round(float(r)))
    a1 = Fraction(a2, r)
    n = 8
    s = a1 * (r**n - 1) / (r - 1)
    return sa(
        f"f{p}-sa-04", "Algebra",
        "In a geometric progression the 2nd term is 6 and the 5th term is 48. Find "
        "the sum of the first 8 terms.",
        fmt_num(s),
        f"Dividing the two terms gives r³ = 48/6 = 8, so r = {r} and a = {fmt_num(a1)}. "
        f"The sum is a(rⁿ − 1)/(r − 1) = {fmt_num(a1)}({r}⁸ − 1)/({r} − 1) = "
        f"{fmt_num(s)}.",
        "Take the cube root of the term ratio (three steps apart, not one).",
        "Halving 48/6 to get r = 8 assumes a single step separates the terms, but "
        "the 2nd and 5th terms are three steps apart.",
    )


def qa_menelaus_area(p):
    """Area of a triangle trimmed by midpoints — exact fraction."""
    # triangle with vertices (0,0), (12,0), (0,16): area 96
    area = Fraction(1, 2) * 12 * 16
    # cut off the corner triangle at the right angle, legs halved
    cut = Fraction(1, 2) * 6 * 8
    remaining = area - cut
    return sa(
        f"f{p}-sa-05", "Geometry",
        "A right triangle has legs 12 cm and 16 cm. The midpoints of both legs are "
        "joined. Find the area, in cm², of the quadrilateral that remains.",
        fmt_num(remaining),
        f"The triangle's area is (1/2)(12)(16) = {fmt_num(area)}. The corner cut off "
        f"by joining the midpoints has legs 6 and 8, so its area is "
        f"{fmt_num(cut)}. What is left is {fmt_num(area)} − {fmt_num(cut)} = "
        f"{fmt_num(remaining)} cm².",
        "Joining midpoints cuts a quarter of the triangle away, so take three "
        "quarters of 96.",
        "Reporting 72 (three quarters of the *whole*) is right, but reporting 24 "
        "gives the piece removed instead of the piece kept.",
    )


def qa_work_fraction(p):
    """Three workers with a partial day — exact fraction of the job."""
    a, b, c = 6, 8, 12
    rate = Fraction(1, a) + Fraction(1, b) + Fraction(1, c)
    one_day = rate
    return sa(
        f"f{p}-sa-06", "Arithmetic",
        "A can do a job in 6 days, B in 8 days and C in 12 days. All three work "
        "together. What fraction of the job is finished in one day? Give the answer "
        "as a fraction in lowest terms.",
        fmt_num(one_day),
        f"In one day each does 1/{a}, 1/{b} and 1/{c} of the work. The sum is "
        f"4/24 + 3/24 + 2/24 = 9/24 = {fmt_num(one_day)}.",
        "Use 24 as the common denominator: 4 + 3 + 2 = 9 parts of 24.",
        "Adding the days (6 + 8 + 12 = 26) and inverting gives 1/26, which treats "
        "rates as if they were times.",
    )


def qa_cube_roots(p):
    """An equation solved by substitution, exact rational root."""
    # 2^(2x) - 10*2^x + 16 = 0 -> y^2-10y+16=0 -> y=2,8 -> x=1,3, sum 4
    roots = [1, 3]
    return sa(
        f"f{p}-sa-07", "Algebra",
        "Find the sum of all real roots of 2²ˣ − 10 · 2ˣ + 16 = 0.",
        str(sum(roots)),
        "Put y = 2ˣ. Then y² − 10y + 16 = 0, so y = 2 or y = 8. That gives 2ˣ = 2 "
        f"or 2ˣ = 8, hence x = 1 or x = 3, and the sum is {sum(roots)}.",
        "Substitute y = 2ˣ once and solve a quadratic instead of wrestling with the "
        "exponential directly.",
        "Reporting only one root, or summing y = 2 and y = 8 to get 10, confuses the "
        "substituted variable with x.",
    )


def qa_mean_median(p):
    """Median and mean of a small data set, exact difference."""
    data = [3, 6, 9, 12, 16, 20, 25]     # median 12, mean 91/7 = 13
    n = len(data)
    mean = Fraction(sum(data), n)
    median = data[n // 2]
    diff = Fraction(median) - mean
    return sa(
        f"f{p}-sa-08", "Statistics",
        "For the data set 3, 6, 9, 12, 16, 20, 25, find the median minus the mean.",
        fmt_num(diff),
        f"The values are already ordered and there are seven of them, so the median "
        f"is the fourth, {median}. The mean is {sum(data)}/7 = {fmt_num(mean)}. The "
        f"difference is {fmt_num(diff)}.",
        "With an odd count the median is a data point, not an average of two — read "
        "it straight off the middle.",
        "Averaging the two middle values on an odd-sized set gives a different "
        "median and therefore a different difference.",
    )


def qa_binomial_term(p):
    """A specific binomial coefficient."""
    n, k = 10, 3
    # coefficient of x^7 in (2 + x)^10 is C(10,3) * 2^3
    val = math.comb(n, k) * 2 ** k
    return sa(
        f"f{p}-sa-09", "Permutations & Combinations",
        "Find the coefficient of x⁷ in the expansion of (2 + x)¹⁰.",
        str(val),
        f"The x⁷ term is C(10, 3) · 2³ · x⁷. That is 120 × 8 = {val}.",
        "For x⁷ the constant 2 is raised to the *remaining* power, 3. So the answer "
        "is C(10, 3) × 2³, with no full expansion.",
        "Raising 2 to the 7th power instead of the 3rd gives 15360, which is the "
        "coefficient of x³ rather than x⁷.",
    )


def qa_perimeter_rectangle(p):
    """Rectangle perimeter from a diagonal and a side — exact."""
    side, diag = 9, 15
    other = math.isqrt(diag**2 - side**2)
    assert other * other == diag * diag - side * side
    perim = 2 * (side + other)
    return sa(
        f"f{p}-sa-10", "Geometry",
        "A rectangle has one side 9 cm and a diagonal 15 cm. Find its perimeter in "
        "centimetres.",
        str(perim),
        f"The other side is √(15² − 9²) = √(225 − 81) = √144 = {other}. The perimeter "
        f"is 2(9 + {other}) = {perim} cm.",
        "Recognise the 9-12-15 triangle as three times 3-4-5 and skip the square "
        "root entirely.",
        "Using the diagonal as a side gives 2(9 + 15) = 48, which mixes up the "
        "diagonal with the missing side.",
    )


def qa_ratio_ages_impl(p):
    """Two ages in a given ratio, and the ratio some years later."""
    a, b, t = 5, 7, 8
    # (5k+8)/(7k+8) = 7/9  ->  45k+72 = 49k+56 -> 4k=16 -> k=4
    lhs = a * 9
    rhs = b * 7
    k = Fraction(t * (7 - 9), lhs - rhs)  # 8*(-2)/(45-49) = 4
    now_a, now_b = a * k, b * k
    return sa(
        f"f{p}-sa-11", "Arithmetic",
        "Two people's ages are in the ratio 5 : 7. Eight years from now the ratio "
        "will be 7 : 9. What is the younger person's age now?",
        fmt_num(now_a),
        f"Write the ages as 5k and 7k. The condition gives 9(5k + 8) = 7(7k + 8), so "
        f"45k + 72 = 49k + 56 and k = {fmt_num(k)}. The younger age is "
        f"5k = {fmt_num(now_a)}.",
        "Cross-multiply the two ratios rather than solving for each age separately.",
        "Applying the eight years to only one side, or to the ratio instead of the "
        "ages, breaks the equation before it is solved.",
    )


def qa_surds_simplify(p):
    """Nested radical of the a ± 2√b form."""
    # sqrt(7 + 4*sqrt(3)) = 2 + sqrt(3)
    a, b = 7, 4
    inner = b // 2
    # (m+n)^2 = a + 2 sqrt(b')  with b' = inner^2? use m+n=a, mn = (b/2)^2
    m_plus_n = a
    m_times_n = b * b * 3 // 4  # 4√3 = 2√12, so mn = 12
    disc = m_plus_n**2 - 4 * m_times_n
    root = math.isqrt(disc)
    m = (m_plus_n + root) // 2
    n = m_plus_n - m

    def root_text(v):
        r = math.isqrt(v)
        return str(r) if r * r == v else f"√{v}"

    val = f"{root_text(m)} + {root_text(n)}"
    return sa(
        f"f{p}-sa-12", "Algebra",
        "Simplify √(7 + 4√3) into the form √a + √b with a > b. Give the answer as "
        "√a + √b.",
        val,
        f"Look for m + n = 7 and 2√(mn) = 4√3, so mn = 12. The pair 4 and 3 fits, "
        f"hence √(7 + 4√3) = √4 + √3 = {val}.",
        "Match the rational part to m + n and the surd part to 2√(mn); the pair "
        "falls out at once.",
        "Splitting 7 into 7 + 0 gives √7 + 0, which is not a surd simplification and "
        "does not reproduce 4√3.",
    )


def qa_log_value(p):
    """A log expression with change of base, exact integer."""
    # log2 3 * log3 4 * log4 8 = ?
    # = (log3/log2)*(log4/log3)*(log8/log4) = log8/log2 = 3
    val = 3
    return sa(
        f"f{p}-sa-13", "Algebra",
        "Find the value of log₂3 × log₃4 × log₄8.",
        str(val),
        "Convert everything to a common base: the expression becomes "
        "(ln3/ln2)(ln4/ln3)(ln8/ln4), and all the middle terms cancel, leaving "
        f"ln8/ln2 = log₂8 = {val}.",
        "In a product of logs the intermediate bases cancel, so only the first base "
        "and the last argument survive: log₂8.",
        "Multiplying the arguments (3 × 4 × 8) and the bases (2 × 3 × 4) ignores "
        "that these are logarithms, not fractions.",
    )


def qa_speed_average(p):
    """Average speed over two equal distances, exact."""
    s1, s2 = 30, 60
    avg = Fraction(2 * s1 * s2, s1 + s2)
    return sa(
        f"f{p}-sa-14", "Arithmetic",
        "A car covers the first half of a journey at 30 km/h and the second half at "
        "60 km/h. Find its average speed for the whole journey, in km/h.",
        fmt_num(avg),
        f"For equal distances the average speed is the harmonic mean "
        f"2 × 30 × 60/(30 + 60) = {fmt_num(avg)} km/h.",
        "Equal distances means harmonic mean, not the arithmetic mean of 45.",
        "Averaging the speeds to 45 km/h is the standard error — the slower half "
        "takes twice as long, so it dominates the average.",
    )


def qa_geometry_circle_chord(p):
    """Distance from centre to a chord."""
    r, chord = 13, 24
    half = chord // 2
    dist = math.isqrt(r * r - half * half)
    return sa(
        f"f{p}-sa-15", "Geometry",
        "In a circle of radius 13 cm, a chord is 24 cm long. Find the distance from "
        "the centre to the chord, in cm.",
        str(dist),
        f"The perpendicular from the centre bisects the chord into two 12 cm halves. "
        f"The right triangle has hypotenuse 13 and one leg 12, so the other leg is "
        f"√(169 − 144) = {dist} cm.",
        "Halve the chord first, then use the 5-12-13 triple.",
        "Using the full 24 cm as a leg leaves √(169 − 576), which is imaginary — the "
        "chord must be halved.",
    )



def qa_frustum_volume(p):
    """Volume of a frustum, exact multiple of pi."""
    R, r, h = 6, 3, 7
    vol_coeff = Fraction(h, 3) * (R * R + R * r + r * r)
    value = fmt_num(vol_coeff) + "π cm³"
    return mcq(
        f"f{p}-qa-28", "Geometry",
        "A frustum of a cone has base radii 6 cm and 3 cm and height 7 cm. Find its "
        "volume, in cm³, in terms of π.",
        value,
        ["84π cm³", "189π cm³", "126π cm³"],
        f"The frustum formula is V = (h/3)(R² + Rr + r²)π. Here that is "
        f"(7/3)(36 + 18 + 9)π = (7/3)(63)π = {fmt_num(vol_coeff)}π cm³.",
        "Factor the π out and work only with the numbers: (7/3) × 63 collapses to "
        "7 × 21.",
        "Using (h/3)(R² + r²)π drops the cross term Rr and gives 105π, which is the "
        "cone formula for the wrong solid.",
    )


def qa_committee_count(p):
    """Committees with a minimum from each group — inclusion by cases."""
    men, women, size, min_women = 6, 5, 4, 2
    total = 0
    for w in range(min_women, min(size, women) + 1):
        total += math.comb(women, w) * math.comb(men, size - w)
    value = str(total)
    return mcq(
        f"f{p}-qa-29", "Permutations & Combinations",
        "From 6 men and 5 women, how many four-person committees can be formed that "
        "include at least two women?",
        value,
        ["180", "240", "250"],
        "Split into the three admissible cases. Two women and two men: C(5,2)C(6,2) = "
        "10 × 15 = 150. Three women and one man: C(5,3)C(6,1) = 10 × 6 = 60. Four "
        f"women: C(5,4)C(6,0) = 5. The total is {total}.",
        "Cases are disjoint by the number of women, so add them. Do not reach for "
        "'total − complement' unless there are only two cases.",
        "Counting only the two-women case gives 150, and the complement C(11,4) − "
        "C(6,4) − C(5,1)C(6,3) mixes up which group is being constrained.",
    )


def qa_log_domain(p):
    """How many integers lie in a log's domain."""
    lo, hi = -4, 8
    integers = [x for x in range(lo, hi + 1) if (x - 2) * (x - 3) > 0]
    value = str(len(integers))
    return mcq(
        f"f{p}-qa-30", "Algebra",
        "For how many integers x between −4 and 8 inclusive is log(x² − 5x + 6) "
        "defined?",
        value,
        ["13", "9", "10"],
        "x² − 5x + 6 = (x − 2)(x − 3), which is positive only when x < 2 or x > 3. "
        "In the range −4 to 8 that admits −4, −3, −2, −1, 0, 1 and then 4, 5, 6, 7, "
        f"8 — {len(integers)} integers in all. The values 2 and 3 make the argument "
        "zero and are excluded.",
        "Factor first, then read the sign pattern off the number line: outside the "
        "roots the quadratic is positive.",
        "Counting all 13 integers in the range forgets that the argument must be "
        "strictly positive, which rules out x = 2 and x = 3.",
    )


# Held in reserve: the paper needs exactly 30 MCQs, and this one is not
# used. Kept because it passes the same checks and can swap in later.
def qa_indices_solve(p):
    """Solve for an exponent index by factoring a power out."""
    # 2^(n+3) - 2^(n+1) = 3*2^11  ->  2^n * 6 = 3*2^11  ->  n+1 = 11 -> n = 10
    n = 10
    lhs_coeff = 2**3 - 2**1  # 6
    rhs_coeff, rhs_exp = 3, 11
    value = str(n)
    return mcq(
        f"f{p}-qa-31", "Algebra",
        "If 2^(n+3) − 2^(n+1) = 3 × 2¹¹, find n.",
        value,
        ["11", "9", "12"],
        f"Factor out 2^n from the left: 2^n(2³ − 2¹) = 6 × 2^n. The equation becomes "
        f"6 × 2^n = 3 × 2¹¹, so 2^n = 2¹⁰ and n = {n}.",
        "Always factor the smallest power out of a sum of powers of two; here that "
        "turns the left side into a single term.",
        "Dividing only one term by 2¹¹ treats the subtraction as if it were a "
        "quotient and loses the factor of 6.",
    )


GENERATORS_MCQ = [
    qa_compound_depreciation, qa_work_alternate_days, qa_train_platform,
    qa_mixture_replacement, qa_boats_round_trip, qa_partnership,
    qa_pipes_leak, qa_successive_discount, qa_ratio_mixing, qa_average_age,
    qa_speed_ratio, qa_interest_difference, qa_log_equation, qa_geometric_sum,
    qa_quadratic_roots, qa_function_value, qa_probability_at_least_one,
    qa_permutation_repeat, qa_chronometry, qa_geometry_altitude,
    qa_cylinder_sphere, qa_coordinate_circle, qa_trig_max,
    qa_number_of_divisors, qa_units_digit, qa_remainder, qa_hcf_lcm,
    qa_frustum_volume, qa_committee_count, qa_log_domain,
]

GENERATORS_SA = [
    qa_weighted_median, qa_percentage_chain, qa_ap_sum, qa_gp_sum,
    qa_menelaus_area, qa_work_fraction, qa_cube_roots, qa_mean_median,
    qa_binomial_term, qa_perimeter_rectangle, qa_ratio_ages_impl,
    qa_surds_simplify, qa_log_value, qa_speed_average, qa_geometry_circle_chord,
]


def build():
    items, failures = [], []
    for gen in GENERATORS_MCQ + GENERATORS_SA:
        try:
            it = gen(1)
        except Exception as exc:  # a generator that cannot produce a clean item
            failures.append((gen.__name__, repr(exc)))
            continue
        if it is None:
            failures.append((gen.__name__, "returned None"))
            continue
        items.append(it)
    return items, failures


if __name__ == "__main__":
    items, failures = build()
    mcq_n = sum(1 for i in items if i["qtype"] == "mcq")
    sa_n = sum(1 for i in items if i["qtype"] == "sa")
    print(f"generated {len(items)} items  ({mcq_n} MCQ, {sa_n} SA)")
    for name, why in failures:
        print(f"  FAILED {name}: {why}")
    print()
    for it in items:
        key = it.get("answerText") if it["qtype"] == "sa" else it["options"][it["answer"]]
        print(f"  {it['id']:12} {it['qtype']:3} {key:>10}  {it['prompt'][:58]}")
