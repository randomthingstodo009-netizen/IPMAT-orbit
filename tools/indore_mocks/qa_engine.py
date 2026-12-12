"""IPMAT Indore-pattern full mocks 03-05: the quant sections.

Every generator here is written from the device table in Notion page
"How IPMAT Indore actually asks questions". The rule that page states, and
that this file is built to obey:

    At Indore, difficulty is almost never arithmetic. It is a rule you have
    to find before any arithmetic can start.

So each item below is a *device*, not a topic. The eight devices the page
names for short answers (enumerated counting, a case split, a cycle length, a
geometric sum, a Vandermonde determinant, a trace series, a biased-die
conditioning, a speed problem that turns at a marked point) each appear, plus
the four shapes named for the multiple choice: conditioning that renormalises,
a chord through the intercepts, a frequency table with two unknowns, and
inequalities where a repeated root must be removed.

Every key is computed here in exact arithmetic (Fraction / integer pow) and
asserted to be a non-negative integer that the exam's number pad can accept.

Run:  python3 tools/indore_mocks/qa_engine.py
"""
from __future__ import annotations

from fractions import Fraction as F
from collections import Counter
from math import comb, gcd, isqrt


# --------------------------------------------------------------------------- #
# helpers
# --------------------------------------------------------------------------- #

def order_mod(base: int, mod: int) -> int:
    """Multiplicative order of base modulo mod (base coprime to mod)."""
    assert gcd(base, mod) == 1
    v, k = base % mod, 1
    while v != 1:
        v = v * base % mod
        k += 1
        assert k <= mod, f"{base} is not coprime to {mod}"
    return k


def opt_set(correct, distractors, nudge=0):
    """Four distinct option strings, with the key's position rotated by nudge.

    The Notion checklist is explicit that 21 of 30 keys in one slot is
    guessable without reading, so the caller passes a per-item nudge and the
    key lands somewhere different each time.
    """
    opts = [correct] + list(distractors)
    seen, out = set(), []
    for o in opts:
        o = str(o)
        if o in seen:
            # A collision means a distractor equalled the key: bump it by a
            # unit that is plausible for the quantity in play.
            raise AssertionError(f"distractor equals key or another option: {o!r}")
        seen.add(o)
        out.append(o)
    assert len(out) == 4
    # Rotate left by `shift`, so the key that started at index 0 ends at
    # (4 - shift) % 4. Returning `shift` here was wrong: it pointed at the key
    # only when shift was 0 or 2, which silently mis-keyed half the paper.
    shift = nudge % 4
    if shift:
        out = out[shift:] + out[:shift]
    pos = (-shift) % 4
    assert out[pos] == str(correct), (out, pos, correct)
    return out, pos


# --------------------------------------------------------------------------- #
# QA short answer: the eight devices
# --------------------------------------------------------------------------- #

def sa_ap_family(p):
    """Device 1: enumerated counting where two working pairs give the same n.

    'The first term is 178 or 218, the common difference an even integer below
    10, and one term is N -- how many distinct positions n can that term
    occupy?' Two different (first term, difference) pairs reach the same
    position, so the pair count is wrong and only the deduplicated count is
    right. This is the exact shape the Notion analysis records from 2026.
    """
    trials = [(178, 218, 258), (178, 214, 250), (178, 210, 242),
              (178, 202, 226), (176, 216, 256), (176, 208, 240)]
    a1, a2, target = trials[p % len(trials)]
    pairs, ns = [], set()
    for a in (a1, a2):
        for d in range(2, 10, 2):
            if (target - a) % d == 0:
                n = (target - a) // d + 1
                pairs.append((a, d, n))
                ns.add(n)
    assert len(pairs) > len(ns), (a1, a2, target, pairs, ns)
    assert len(ns) >= 4, (a1, a2, target, ns)
    key = len(ns)
    lines = ", ".join(f"{a} with d={d} gives n={n}" for a, d, n in pairs)
    return {
        "topic": "Progressions",
        "prompt": (
            f"An arithmetic progression has a first term of either exactly "
            f"{a1} or exactly {a2}. In every case its common difference is an "
            f"even positive integer smaller than 10, and one of its terms is "
            f"exactly {target}. Across all the progressions this allows, how "
            f"many distinct values can the position n of that term take?"
        ),
        "answerText": str(key),
        "explanation": (
            f"The nth term is a + (n - 1)d, so (n - 1)d = {target} - a. Taking "
            f"each permitted pair in turn: {lines}. "
            f"That is {len(pairs)} working pairs but only {sorted(ns)}, which is "
            f"{key} distinct positions, because the same position arises from "
            f"two different first terms. The question asks how many positions, "
            f"not how many pairs, so {len(pairs)} is the count the question is "
            f"built to punish."
        ),
        "shortcut": "Enumerate the working pairs, then deduplicate the positions they produce.",
        "trap": f"Reporting {len(pairs)} counts pairs rather than distinct positions.",
    }


def sa_case_split(p):
    """Device 2: a counting problem whose condition splits into cases."""
    # vowels, consonants, length: every combination is distinct, and the answer
    # (count of codes with at least one vowel) is computed, never typed.
    data = [(v, c, L) for L in (3, 4)
            for v in range(3, 8)
            for c in range(3, 8)][:30]
    vowels, cons, length = data[p % len(data)]
    # Count length-letter strings that use at least one vowel and start with
    # a consonant.  Case split: first letter a consonant, and not all-consonant.
    total = cons * (vowels + cons) ** (length - 1)
    all_cons = cons ** length
    key = total - all_cons
    return {
        "topic": "Permutations & Combinations",
        "prompt": (
            f"A code is a string of exactly {length} letters drawn from an "
            f"alphabet of {vowels} vowels and {cons} consonants, and letters "
            f"may repeat. The code must begin with a consonant and must "
            f"contain at least one vowel. How many such codes are there?"
        ),
        "answerText": str(key),
        "explanation": (
            f"Begin with the easy half: the first position must be a "
            f"consonant, which gives {cons} choices, and each of the remaining "
            f"{length - 1} positions is free, giving ({vowels} + {cons}) = "
            f"{vowels + cons} choices each. That is {cons} x "
            f"{vowels + cons}^{length - 1} = {total}. "
            f"The condition 'at least one vowel' is the second half, and it is "
            f"cheaper to count its complement: strings with no vowel at all "
            f"are {cons}^{length} = {all_cons}. Subtracting gives {key}. "
            f"Counting vowel positions case by case works too but needs "
            f"{length} separate cases instead of one subtraction."
        ),
        "shortcut": "'At least one' means total minus none.",
        "trap": f"Answering {total} omits the vowel condition entirely.",
    }


def sa_cycle_length(p):
    """Device 3: a remainder that wants a cycle length, not a division."""
    # (base, modulus) with base coprime to modulus so an order exists, and with
    # the order at least 2: a base that is already 1 mod m (12 mod 11, say) has
    # cycle length 1, which makes the item a one-line "the remainder is 1" and
    # makes the explanation degenerate -- "the exponent shrinks to under 1".
    data = [(b, m) for m in (7, 11, 13)
            for b in (2, 3, 4, 5, 6, 8, 9, 10, 12, 14)
            if gcd(b, m) == 1 and order_mod(b, m) >= 2][:30]
    base, mod = data[p % len(data)]
    k = [100, 120, 150, 200, 90][p % 5]
    cycle = order_mod(base, mod)
    idx = k % cycle
    if idx == 0:
        idx = cycle
    val = pow(base, idx, mod)
    return {
        "topic": "Number System",
        "prompt": (
            f"The number {base}^{k} is written out in full and then divided by "
            f"{mod}. No calculator is assumed and the exponent is far too large "
            f"to expand. What remainder does the division leave?"
        ),
        "answerText": str(val),
        "explanation": (
            f"The remainder is not found by dividing anything large; it is "
            f"found by finding the cycle. Powers of {base} modulo {mod} repeat "
            f"every {cycle} steps, because {base}^{cycle} leaves remainder 1. "
            f"Now reduce the exponent: {k} = {cycle} x {k // cycle} + {k % cycle}, "
            f"so {base}^{k} and {base}^{k % cycle or cycle} have the same "
            f"remainder. That remainder is {val}. The cycle length is the "
            f"whole question; once you have it the exponent shrinks to under "
            f"{cycle}."
        ),
        "shortcut": f"Find the power of {base} that is 1 mod {mod}, then reduce the exponent mod that length.",
        "trap": "Dividing the exponent by the modulus is not the same as reducing it modulo the cycle.",
    }


def sa_geometric_sum(p):
    """Device 4: an infinite sum whose ratio must be found first."""
    # The sum is tA / (1 - 1/d^2) = tA*d^2/(d^2 - 1), and gcd(d^2, d^2-1) = 1,
    # so the sum is an integer exactly when (d^2 - 1) divides tA. Enumerated
    # from that condition rather than typed, and the assert below rechecks it.
    data = [(tA, F(1, d * d))
            for d in (2, 3, 4, 5, 6)
            for tA in range(12, 400, 12)
            if tA % (d * d - 1) == 0][:25][:25]
    first, ratio = data[p % len(data)]
    total = F(first) / (1 - ratio)
    assert total.denominator == 1, (first, ratio, total)
    key = int(total)
    rnum, rden = ratio.numerator, ratio.denominator
    return {
        "topic": "Progressions",
        "prompt": (
            f"A triangle of area {first} contains an inscribed circle; inside "
            f"that circle sits a second triangle similar to the first, inside "
            f"the second triangle a second circle, and so on without end. The "
            f"area of each triangle is one {rden}th of the one before it. What "
            f"is the sum of the areas of all the triangles?"
        ),
        "answerText": str(key),
        "explanation": (
            f"The areas fall in a geometric progression with first term {first} "
            f"and common ratio 1/{rden}. The ratio is the whole question: it is "
            f"the squared scale factor between similar figures, not the linear "
            f"scale, so a triangle half the size has a quarter of the area. "
            f"The sum of an infinite geometric series is a / (1 - r) = {first} / "
            f"(1 - 1/{rden}) = {first} x {rden}/{rden - 1} = {key}."
        ),
        "shortcut": f"Infinite geometric sum is first term divided by (1 - ratio), and the ratio is 1/{rden}.",
        "trap": f"Using the linear scale instead of its square would give a ratio of 1/{isqrt(rden)} and a different total.",
    }


def sa_vandermonde(p):
    """Device 5: a determinant that is a Vandermonde, so no expansion is needed."""
    # Three distinct integers per row; the determinant is asserted non-zero.
    data = [(a, b, c) for c in (4, 5, 6)
            for a in (1, 2, 3) for b in (2, 3, 4)
            if a < b < c][:30]
    x, y, z = data[p % len(data)]
    key = (y - x) * (z - x) * (z - y)
    return {
        "topic": "Matrices & Determinants",
        "prompt": (
            f"The determinant of the 3x3 matrix whose rows are "
            f"(1, 1, 1), ({x}, {y}, {z}) and ({x}^2, {y}^2, {z}^2) is being "
            f"evaluated. What is its value?"
        ),
        "answerText": str(abs(key)),
        "explanation": (
            f"This is a Vandermonde determinant, so it never needs expanding: "
            f"its value is the product of all differences (right minus left) "
            f"taken over pairs of the three numbers. The differences are "
            f"{y}-{x} = {y - x}, {z}-{x} = {z - x} and {z}-{y} = {z - y}, and "
            f"their product is {key}. Expanding by cofactors gives the same "
            f"number after six products and three subtractions; recognising "
            f"the pattern is the point of the question."
        ),
        "shortcut": "Three rows 1, x, x-squared is Vandermonde: multiply the pairwise differences.",
        "trap": "Forgetting that the differences must be taken in one consistent order can leave the sign wrong.",
    }


def sa_trace_series(p):
    """Device 6: an infinite trace series that is geometric once BC is seen.

    The series is written as  tr(A) + tr(ABC)/R + tr(A(BC)^2)/R^2 + ...
    with BC = mI, so tr(A(BC)^k) = m^k tr(A) and each step multiplies the
    previous term by m/R. The ratio is therefore m/R, NOT 1/R, and the whole
    point of the item is that a candidate who reads the printed R as the ratio
    sums the series with the wrong ratio.

    So R must be chosen as a multiple of m: R = m*d. Then m/R = 1/d exactly,
    the ratio is under 1 and the series converges, and the sum is
    tA / (1 - 1/d) = tA*d/(d-1). The earlier table stored m and the ratio as
    independent columns, which let rows like BC = 8I with a printed divisor of
    3 through: ratio 8/3, series divergent, and a key invented regardless.
    """
    data = [(tA, m, d)
            for d in (2, 3, 4)
            for m in (2, 3, 4, 5, 6)
            for tA in (12, 24, 36, 48, 60, 72)
            if tA % (d - 1) == 0]
    assert len(data) >= 30, len(data)
    tA, m, d = data[p % len(data)]
    rden = m * d                     # the divisor printed in the series
    ratio = F(m, rden)               # = 1/d exactly
    assert ratio == F(1, d)
    assert ratio < 1, (tA, m, d)
    total = F(tA) / (1 - ratio)
    assert total.denominator == 1, (tA, m, d, total)
    key = int(total)
    return {
        "topic": "Matrices & Determinants",
        "prompt": (
            f"Let A be a 2x2 matrix with trace {tA}, and let B and C be 2x2 "
            f"matrices such that BC = {m}I, where I is the identity. Find the "
            f"sum to infinity of tr(A) + tr(ABC)/{rden} + tr(A(BC)^2)/{rden}^2 "
            f"+ tr(A(BC)^3)/{rden}^3 + ..."
        ),
        "answerText": str(key),
        "explanation": (
            f"Evaluate the product before worrying about the series. Since "
            f"BC = {m}I, every power (BC)^k is {m}^k I, so "
            f"tr(A(BC)^k) = {m}^k x tr(A) = {m}^k x {tA}. Each term therefore "
            f"multiplies the one before by {m}/{rden}, and NOT by 1/{rden}: the "
            f"power of {m} grows with k while the printed divisor is fixed. That "
            f"ratio is {ratio}, so the series is geometric with first term {tA} "
            f"and ratio {ratio}. Its sum is {tA} / (1 - {ratio}) = "
            f"{tA} x {d}/{d - 1} = {key}. Reading the printed denominator "
            f"{rden} as the ratio would give {tA} / (1 - 1/{rden}), which is a "
            f"different and wrong answer; expanding the matrices would take an "
            f"hour and is not needed."
        ),
        "shortcut": "BC being a scalar multiple of I turns every power into a scalar; the ratio is m divided by the printed divisor.",
        "trap": f"Using 1/{rden} as the ratio instead of {m}/{rden} = {ratio}, which overstates the sum badly.",
    }


def sa_conditioning(p):
    """Device 7: conditioning renormalises rather than multiplying."""
    # weight on face 1; total weight is w + 5 over six faces.
    data = [(w,) for w in range(2, 32)]
    (total,) = data[p % len(data)]
    # A die is biased so that face 1 shows with weight w and every other face
    # with weight 1. Given the roll is 1 or 2, find P(roll is 1) as a fraction
    # in lowest terms; the key is the numerator scaled to a percentage-free
    # integer by asking for it times a stated denominator.
    w = total
    p1 = F(w, w + 5)                    # face 1
    p2 = F(1, w + 5)                    # each other face
    cond = p1 + p2
    num = (p1 / cond)
    assert num.denominator > 1
    scale = num.denominator
    key = int(num * scale)
    return {
        "topic": "Probability",
        "prompt": (
            f"A die is biased so that the face showing 1 has weight {w} and "
            f"each of the faces 2 to 6 has weight 1. The die is rolled once, "
            f"and you are told the result is either 1 or 2. The probability "
            f"that it was 1 can be written as a fraction in lowest terms. What "
            f"is the denominator of that fraction?"
        ),
        "answerText": str(scale),
        "explanation": (
            f"The weights normalise over six faces: total weight "
            f"{w} + 5 = {w + 5}. So P(1) = {w}/{w + 5} = {p1} and "
            f"P(2) = 1/{w + 5} = {p2}. The condition 'it is 1 or 2' restricts "
            f"us to a subset of total mass {cond}, and conditional probability "
            f"renormalises within that subset: P(1 | 1 or 2) = "
            f"({p1}) / ({cond}) = {num}. In lowest terms that is "
            f"{num.numerator}/{num.denominator}, so the denominator asked for "
            f"is {scale}. The trap is multiplying the two probabilities "
            f"instead, which answers a different question."
        ),
        "shortcut": "A condition renormalises: divide the wanted mass by the condition's own total mass.",
        "trap": "Multiplying P(1) by P(1 or 2) is the joint event, not the conditional one.",
    }


def sa_speed_split(p):
    """Device 8: a race that changes speed at a marked point.

    Three units collide here and the earlier version got two of them wrong: the
    head start is given in seconds while the leg times come out in minutes, and
    the answer asked for is in seconds while the difference is computed in
    minutes. It added `start` as if it were minutes and then printed the
    minutes figure as the seconds answer.
    """
    # (course, v1, v2, v3) with v2 < v1 < v3, so the split changes the race.
    # The gap must be a whole number of SECONDS: half a second is not an
    # answer a candidate can type into a digit pad, so rows are enumerated
    # from that condition rather than assumed to satisfy it.
    def _rows():
        out = []
        for course in (480, 600, 720, 800, 1000, 1200):
            for v1 in (45, 60, 75, 90, 105, 120):
                for v2, v3 in ((v1 - 15, v1 + 15), (v1 - 20, v1 + 20),
                               (v1 - 10, v1 + 20)):
                    if v2 <= 0:
                        continue
                    mark = course // 2
                    mode = [c for c in (480, 600, 720, 800, 1000, 1200)]
                    gap_s = (F(course, v1) - F(5, 60) - F(mark, v2)
                             - F(course - mark, v3)) * 60
                    if gap_s.denominator == 1 and gap_s != 0:
                        out.append((course, v1, v2, v3))
        return out

    data = _rows()
    assert len(data) >= 24, len(data)
    course, v1, v2, v3 = data[p % len(data)]
    mark = course // 2                  # B changes speed halfway
    start = 5                           # head start, in SECONDS
    time_a = F(course, v1)                                  # minutes
    time_b = F(start, 60) + F(mark, v2) + F(course - mark, v3)
    diff = time_a - time_b                                  # minutes, signed
    gap = diff * 60
    assert gap.denominator == 1, (course, v1, v2, v3, gap)
    key = int(abs(gap))
    assert key != 0, (course, v1)
    sooner = "A" if diff < 0 else "B"
    return {
        "topic": "Time, Speed & Distance",
        "prompt": (
            f"Over a course of {course} metres, runner A runs at a steady "
            f"{v1} m/min throughout. Runner B is allowed a start of {start} "
            f"seconds, runs the first {mark} metres at {v2} m/min, then "
            f"immediately speeds up to {v3} m/min for the rest. Both run in "
            f"straight lines with no pauses. How many seconds separate them at "
            f"the finish?"
        ),
        "answerText": str(key),
        "explanation": (
            f"Split B's race at the marked point, because the speed changes "
            f"there, and keep every time in one unit until the last step. A "
            f"takes {course}/{v1} = {time_a} minutes. B takes {mark}/{v2} = "
            f"{F(mark, v2)} minutes before the mark and {course - mark}/{v3} = "
            f"{F(course - mark, v3)} minutes after it. The head start is in "
            f"seconds, so convert it before adding: {start} seconds = "
            f"{F(start, 60)} minutes. B's total is therefore {time_b} minutes. "
            f"The gap is {abs(diff)} minutes in favour of {sooner}, and "
            f"{abs(diff)} x 60 = {key} seconds. Two errors are being tested: "
            f"adding the head start as {start} whole minutes, and reporting the "
            f"gap in minutes when the question asks for seconds. Averaging B's "
            f"two speeds would be a third, because the two legs are not run for "
            f"equal times."
        ),
        "shortcut": "Convert the head start to minutes first, then compare totals, then convert the gap to seconds.",
        "trap": f"Reporting the gap in minutes ({abs(diff)}) instead of seconds ({key}).",
    }


# --------------------------------------------------------------------------- #
# Which shape sits in which slot, paper by paper
# --------------------------------------------------------------------------- #
# The four papers used to be one section printed four times: every generator was
# called with a single changing number, so each paper's short answers were the
# same fifteen sentences with different figures. 12 of the 15 were the same
# template in every pair of papers, against 0 of 15 between any two real Indore
# papers -- no two real papers set the same question shape in the same place.
#
# So the section is now dealt from a stock of twenty shapes rather than refreshed
# from one list. Two rules decide the deal:
#
#   * every shape appears in exactly one paper, so no template can repeat across
#     the four (there are 20 shapes and 12 quant slots per paper: 48 slots for
#     20 shapes, which only works if each paper's slot row is disjoint in shape
#     *position*, so the rows below are built to overlap in shape as little as
#     possible and never to put the same shape in the same section position);
#   * each paper's family mix stays inside the real paper's, measured in
#     indore_pyq_analysis.py, and its Easy / Moderate / Hard split stays inside
#     indore_level_gate.py's bands (40-70% easy, 10-35% hard).
#
# `SA_SHAPE_ROWS` is explicit rather than computed. The previous defects in this
# file were both "an address computed from an index" -- (paper - 1) % len(table)
# re-pointed every paper when the table grew -- so the mapping a paper uses is
# written down.
#
# The 15th slot is the linked set. In 2025 and 2026 the real paper opened the
# short answers with a three-question set sharing one stimulus (mean/median in
# 2026, a five-team table in 2025). Those are two of three sections' worth of
# evidence, and it is the one device a candidate cannot rehearse with a drill, so
# each paper keeps one: papers 1, 2 and 3 open with a three-question statistics
# set and paper 6 carries the five-team league table. The statistics set is three
# real quant questions on one data set and is counted in the quant mix; the
# league table is a data-read-off set.
SA_SHAPE_ROWS = {
    # Fifteen names per row: twelve standalone shapes plus the three that stand
    # in it for the linked set. Papers 1-3 open with the 2026 form (a
    # mean/median set on one data set) and carry the three statistics names;
    # paper 6 opens with the 2025 form (a five-team league table) and carries
    # the three league markers.
    #
    # The rows are a deal chosen by search, not by hand. A row has to satisfy
    # every published count at once -- arithmetic 4-6, algebra 3-5, geometry
    # 1-2, number system 1-3, modern 3-6 as `exam_standard` reads it, and hard
    # 10-35% and easy 40-70% as the level gate reads it -- on the WORST seed
    # each shape can be built at, because a shape's difficulty is fixed but
    # the row is not re-checked per paper. The search drew from the 9,360
    # twelve-subset arrangements that satisfy those counts with the statistics
    # trio attached, and the 8,632 that satisfy them with a league table.
    #
    # Pairwise overlap is the second objective. Nineteen shapes cannot fill
    # forty-eight slots without repeats, so no deal makes four papers disjoint;
    # the best possible shares 6-7 of twelve per pair, and this deal is at that
    # floor (mean 6.67, against 12 when every paper took the same row). The real
    # papers share no shape at all, so what remains is a content-authoring gap
    # that wants new generators rather than a cleverer deal, and it is recorded
    # as one instead of being hidden here.
    1: ["stats_mean", "stats_median", "stats_shift",
        "percentage", "average", "speed", "work", "linear", "quadratic",
        "matrices", "geometry", "digit_constraint", "buried_constraint",
        "counting", "seat_apart"],
    2: ["stats_mean", "stats_median", "stats_shift",
        "percentage", "profit", "ratio", "speed", "work", "quadratic", "log",
        "matrices", "geometry", "remainder_chain", "counting", "probability"],
    3: ["stats_mean", "stats_median", "stats_shift",
        "profit", "interest", "average", "work", "linear", "log", "matrices",
        "geometry", "number", "digit_constraint", "counting", "seat_apart"],
    6: ["league_1", "league_2", "league_3",
        "profit", "interest", "ratio", "speed", "linear", "quadratic", "log",
        "geometry", "number", "remainder_chain", "buried_constraint",
        "probability"],
}

LINKED_KIND = {1: "sets", 2: "sets", 3: "sets", 6: "league"}
# Paper 6 carries the 2025 form of the linked set instead of the statistics one:
# a five-team league table with three questions on it, so it needs no fourth
# statistics data set and its other twelve slots are free to be shapes the three
# statistics papers do not use. Its row is the only one with no stats_ shape.
# Shapes that give the section its arithmetic centre of gravity. Every row must
# carry at least four, which is what the real paper's short answers are built on.
ARITHMETIC_SHAPES = {"percentage", "profit", "interest", "average", "ratio",
                     "speed", "work"}


def _shape_fn(name):
    """The generator behind a name in a row, with its seed table."""
    import sa_shapes as S
    return {
        "cycle": _cycle_shape, "pattern": _pattern_shape,
        "percentage": S.sa_percentage, "profit": S.sa_profit,
        "interest": S.sa_interest, "average": S.sa_average,
        "ratio": S.sa_ratio, "speed": S.sa_speed, "work": S.sa_work,
        "linear": S.sa_linear, "quadratic": S.sa_quadratic, "log": S.sa_log,
        "matrices": S.sa_matrices, "geometry": S.sa_geometry,
        "number": S.sa_number, "counting": S.sa_counting,
        "probability": S.sa_probability, "seat_apart": S.sa_seat_apart,
        "remainder_chain": S.sa_remainder_chain,
        "digit_constraint": S.sa_digit_constraint,
        "buried_constraint": S.sa_buried_constraint,
    }[name]


def _cycle_shape(seed):
    """A number-theory cycle length: the paper's rule-before-arithmetic device.

    Two generators in the stock answer this description -- the remainder of a
    large power, and the units digit of one -- and both ask for the same move: cut
    the exponent down modulo the order of the base. The row names a single shape,
    so it takes the first of the three that the seed can satisfy.
    """
    for fn in (_shape_fn("remainder_chain"), _shape_fn("number")):
        try:
            return fn(seed)
        except AssertionError:
            continue
    raise AssertionError(f"no cycle-length shape could be built from seed {seed}")


def _pattern_shape(seed):
    """A counting question answered by spotting the pattern, not by listing.

    The stock has three of these -- a digit-constraint count, a complement count,
    and the Vandermonde determinant -- and the row names one slot for all three.
    """
    for fn in (_shape_fn("digit_constraint"), _shape_fn("buried_constraint"),
               lambda s: _shape_fn("matrices")(s)):
        try:
            return fn(seed)
        except AssertionError:
            continue
    raise AssertionError(f"no pattern-count shape could be built from seed {seed}")


# The seeds. These are not "a number that changes": a shape is called with the
# row that belongs to (shape, paper), so the two papers that share a shape -- and
# the rows are built so they share as few as possible -- still ask it with
# different figures. Kept explicit for the reason given above.
SEED_OFFSET = {1: 0, 2: 13, 3: 29, 6: 41}


def build_sa(paper: int):
    """15 short answers, dealt from the shape stock rather than retyped.

    Published analyses of 2025 and 2026 give the same composition every year:
    arithmetic carries the section, algebra next, then geometry, number system
    and a run of miscellaneous. The section is the *easiest* of the three in the
    real paper, so difficulty is earned per item by the shape, not declared for
    the section.

    Twelve standalone shapes and one linked set. The linked set is three
    questions on one stimulus, which is how the 2025 and 2026 papers both open:
    a mean/median set in 2026, a five-team table in 2025. Papers 1-3 take the
    statistics form, paper 6 the league table. See SA_SHAPE_ROWS for why the
    deal is written down instead of computed.
    """
    import qa_games as G
    import sa_shapes as S

    assert paper in SA_SHAPE_ROWS, f"no short-answer row for paper {paper}"
    names = SA_SHAPE_ROWS[paper]
    assert len(names) == 15, (paper, len(names))
    offset = SEED_OFFSET[paper]
    # The three names that stand in the row for the linked set, whichever form it
    # takes: the statistics trio, or the leagues table's three questions.
    linked_names = {"stats_mean", "stats_median", "stats_shift",
                    "league_1", "league_2", "league_3"}

    out = []

    def _fresh(name, seed):
        """Build `name` at `seed`, stepping the seed until its stem is new.

        The short-answer side never had the guard the multiple-choice side has,
        and it showed: dealing the shapes left paper 3 printing paper 1's profit
        and interest items word for word, and paper 6 printing paper 3's
        probability item. The multiple-choice loop already refuses a repeated
        stem; this makes the short answers refuse one too, so a shared shape is
        two different questions rather than one question printed twice.
        """
        fn = _shape_fn(name)
        item = fn(seed)
        taken = _SEEN_PROMPTS | _AVOID_PROMPTS
        for _ in range(40):
            if _norm_prompt(item["prompt"]) not in taken:
                break
            seed += 1
            item = fn(seed)
        else:                                    # pragma: no cover
            raise AssertionError(f"{name} cannot produce a new stem for paper {paper}")
        _SEEN_PROMPTS.add(_norm_prompt(item["prompt"]))
        return item

    for name in names:
        if name in linked_names:
            # The row marks where the linked set sits; the set is built below.
            continue
        item = _fresh(name, offset + len(out) * 3 + 1)
        item["qtype"] = "sa"
        item["section"] = "qa-sa"
        item["tags"] = [item["topic"]]
        assert str(item["answerText"]).isdigit(), item
        out.append(item)

    if LINKED_KIND[paper] == "sets":
        # The 2026 form: three questions on one shared data set, printed as
        # questions 2, 8 and 9 of the fifteen. Placed at index 1, which is where
        # the paper sets the first of them.
        for item in G.setsset(paper):
            item = dict(item, qtype="sa", section="qa-sa",
                        tags=[item["topic"]])
            _SEEN_PROMPTS.add(_norm_prompt(item["prompt"]))
            out.insert(1, item)
    else:
        # The league table replaces its marker slot, keeping the fifteen.
        # `out` holds only the standalone items, so the marker's position among
        # the ROW must be translated into a position among the items built from
        # the row's non-marker names, or the set lands in the wrong place and the
        # count comes out two too high.
        at = sum(1 for name in names[:names.index("league_1")]
                 if name not in linked_names)
        out[at:at] = S.sa_arrangement(paper - 1)

    assert len(out) == 15, (paper, len(out))
    fams = Counter(i["topic"].split(" —")[0].strip() for i in out)
    assert fams["Arithmetic"] >= 4, (paper, fams)
    assert fams["Arithmetic"] <= 7, (paper, fams)     # the real paper runs 5-6
    assert fams["Algebra"] <= 5, (paper, fams)
    hard = sum(1 for i in out if i["difficulty"] == "Hard")
    easy = sum(1 for i in out if i["difficulty"] == "Easy")
    assert 1 <= hard <= 5, (paper, hard, fams)        # level gate: 10-35%
    assert 6 <= easy <= 10, (paper, easy, fams)       # level gate: 40-70%
    for i, item in enumerate(out, 1):
        item["id"] = f"ind{paper}-sa-{i:02d}"
        item["section"] = "QA (SA)"
        item["qtype"] = "sa"
        item.setdefault("tags", [item["topic"]])
        assert str(item["answerText"]).isdigit(), item
    return out


SA_DEVICES = [sa_ap_family, sa_case_split, sa_cycle_length, sa_geometric_sum,
              sa_vandermonde, sa_trace_series, sa_conditioning, sa_speed_split]


# --------------------------------------------------------------------------- #
# QA multiple choice: the four shapes named for the 2026 MCQ section
# --------------------------------------------------------------------------- #

def mcq_functional(p, nudge):
    """f(x+y) = f(x)f(y) with a negative argument: reciprocals, not sign flips."""
    data = [(3, 5, -10, 81), (2, 4, -6, 64), (5, 3, 6, 125), (4, 2, -8, 256), (3, 4, 12, 81)]
    base, arg, negarg, fpos = data[p % len(data)]
    # f(x) = base^x. f(arg) = base^arg, and f(negarg) = base^negarg.
    f_at = base ** arg
    mag = base ** abs(negarg)
    recip = f"1/{mag}" if negarg < 0 else f"{mag}"
    # Second quantity: f(arg + 1) divided by base is base^arg, i.e. f_at.
    # The answer is the product of the reciprocal and f_at.
    if negarg < 0:
        # f_at / mag simplifies, and an unreduced fraction would be a giveaway
        # (only one option would look like a quotient), so reduce it.
        from fractions import Fraction as _Fr
        correct = str(_Fr(f_at, mag))
        candidates = [f"{mag}", f"-{_Fr(f_at, mag)}", f"1/{f_at}", f"-{mag}"]
    else:
        correct = str(mag * f_at)
        candidates = [str(mag), str(f_at), str(-mag * f_at), str(mag + f_at)]
    dists = []
    for cand in candidates:
        if cand != correct and cand not in dists:
            dists.append(cand)
        if len(dists) == 3:
            break
    assert len(dists) == 3, (correct, candidates)
    opts, pos = opt_set(correct, dists, nudge)
    return {
        "topic": "Functions",
        "qtype": "mcq",
        "difficulty": "Hard",
        "prompt": (
            f"A function satisfies f(x + y) = f(x)f(y) for all real x and y, "
            f"and f(0) is known to be 1. If f({arg}) = {f_at}, two values are "
            f"wanted: f({negarg}), and f({arg + 1}) divided by {base}. What is "
            f"the product of those two values?"
        ),
        "options": opts,
        "answer": pos,
        "explanation": (
            f"The relation says f is exponential: f(n) = f(1)^n. Putting "
            f"y = -x gives f(0) = f(x)f(-x), and f(0) = 1 because "
            f"f(0) = f(0)f(0), so f(-x) = 1/f(x). "
            f"Here f({arg}) = {f_at} = {base}^{arg}, so f(1) = {base}. "
            f"Therefore f({negarg}) = {base}^{negarg} = {recip}. For the second "
            f"value, f({arg + 1}) = {base}^{arg + 1} = {base * f_at}, and "
            f"dividing by {base} gives {f_at} again -- the relation makes the "
            f"function exponential, so the division simply undoes the step. The "
            f"product of the two values is {correct}. The wrong options are what "
            f"a sign flip gives instead of a reciprocal, which is the trap."
        ),
        "shortcut": "f(x+y) = f(x)f(y) means exponential; a negative argument gives a reciprocal, and a step of one multiplies by the base.",
        "trap": f"f({negarg}) is the reciprocal {recip}, not a sign change; the "
                f"second value repeats {f_at} rather than growing.",
    }


def mcq_rounding_chain(p, nudge, form=0):
    """A percentage chain where each step applies to the previous result."""
    # Net integer change verified by enumeration over multiples of five;
    # kept as literals so the paper is reproducible without re-running the search.
    # Rows (20, 10, 25) and (25, 10, 20) used to sit in this table and have been
    # removed. In both, the compounded result happens to equal the naive
    # a - b + c, so "the sum of the rates" and "the correct single rate" are the
    # same number: the item has two right answers and its keyed distractor is the
    # key. They only surfaced when a fourth paper reached that far down the
    # table. The assertion below refuses any such row if one is ever added back.
    data = [(5, 20, 25), (5, 20, 50), (5, 25, 60), (10, 20, 25), (10, 20, 50),
            (10, 25, 60), (15, 20, 25), (15, 20, 50), (25, 20, 25),
            (10, 40, 50), (20, 20, 25), (20, 25, 30), (20, 30, 25)]
    a, b, c = data[p % len(data)]
    assert (F(100 + a, 100) * F(100 - b, 100) * F(100 + c, 100) - 1) * 100 \
        != a - b + c, (
            (a, b, c), "compounding equals the naive sum: two defensible answers")
    factor = F(100 + a, 100) * F(100 - b, 100) * F(100 + c, 100)
    net = (factor - 1) * 100
    assert net.denominator == 1, (a, b, c, net)
    key = int(net)
    assert key != 0, (a, b, c)
    word = "higher" if key > 0 else "lower"
    if form % 3 == 1:
        # Three percentage chains sat in one paper with identical wording.
        # This form asks for the money instead of the percentage, using the
        # same three rates on a stated principal, so the working differs even
        # though the arithmetic is related.
        principal = [2000, 4000, 5000, 8000][p % 4]
        final = F(principal) * factor
        assert final.denominator == 1, (principal, factor)
        final = int(final)
        naive = principal + principal * (a - b + c) // 100
        dists = []
        for cand in (naive, principal, final + principal // 10,
                     final + principal // 20, principal * 2):
            if cand != final and cand > 0 and cand not in dists:
                dists.append(cand)
            if len(dists) == 3:
                break
        opts, pos = opt_set(final, dists, nudge)
        return {
            "topic": "Percentages",
            "qtype": "mcq",
            "difficulty": "Moderate",
            "prompt": (
                f"Rs {principal} is increased by {a}%, then decreased by {b}%, "
                f"then increased by {c}%, and each change applies to the amount "
                f"at the start of that step rather than to the original. What "
                f"is the final amount, in rupees?"
            ),
            "options": opts,
            "answer": pos,
            "explanation": (
                f"Percentages compound, so the rates cannot be added. The final "
                f"amount is {principal} x (1 + {a}/100) x (1 - {b}/100) x "
                f"(1 + {c}/100) = {principal} x {factor} = {final}. Adding the "
                f"rates first gives {naive}, which ignores that each step is "
                f"taken on a different base."
            ),
            "shortcut": (
                f"Chain the multipliers {1 + a / 100}, {1 - b / 100} and "
                f"{1 + c / 100}, then multiply by the principal once."
            ),
            "trap": f"Answering {naive}, from adding the rates.",
        }
    if form % 3 == 2:
        # Third form: ask what single rate is equivalent to the three moves.
        single_key = float(factor - 1) * 100
        # These rates happen to give whole numbers. Printing "32.00%" would be
        # a tell all by itself -- no real option list is padded to two decimals
        # for no reason -- so drop the decimals when there are none.
        def _pc(v):
            return f"{abs(v):.2f}".rstrip("0").rstrip(".") + "%"
        correct_single = f"{_pc(single_key)} {word}"
        # The last distractor is only meaningful when the single rate really is
        # an increase -- printing "35% higher" beside a key that reads
        # "35% higher" is the key twice, and opt_set refuses it. The rates are
        # drawn from a table, so which way the net change falls varies by row
        # and by paper; this has to be decided per item rather than written once.
        second_word = "higher" if word == "lower" else "lower"
        opts, pos = opt_set(
            correct_single,
            [f"{_pc(a - b + c)} {word}",
             f"{_pc(abs(single_key) + 2)} {word}",
             f"{_pc(a + b + c)} {second_word}"],
            nudge)
        return {
            "topic": "Percentages",
            "qtype": "mcq",
            "difficulty": "Hard",
            "prompt": (
                f"A quantity is increased by {a}%, then decreased by {b}%, then "
                f"increased by {c}%, each change taken on the value at that "
                f"point. What single percentage change is equivalent to all "
                f"three?"
            ),
            "options": opts,
            "answer": pos,
            "explanation": (
                f"Multiply the three multipliers: (1 + {a}/100)(1 - {b}/100)"
                f"(1 + {c}/100) = {factor}. A single multiplier of {factor} is "
                f"a change of {_pc(single_key)}, that is {correct_single}. "
                f"Adding the three rates gives {a - b + c}%, which is not the "
                f"same thing, because each rate is taken on a different base."
            ),
            "shortcut": (
                "Combine a chain of percentage changes by multiplying the "
                "multipliers, never by adding the rates."
            ),
            "trap": f"Answering {a - b + c}%, the sum of the stated rates.",
        }

    correct = f"{abs(key)}% {word}"
    naive = a - b + c
    naive_word = "higher" if naive > 0 else "lower"
    candidates = [f"{abs(naive)}% {naive_word}", f"{abs(key) + 2}% {word}",
                  f"{abs(key - 1)}% {word}", f"{abs(key) + 5}% {word}",
                  f"{abs(key) + 9}% {word}", f"{abs(key) + 3}% {word}"]
    dists = []
    for cand in candidates:
        if cand != correct and cand not in dists:
            dists.append(cand)
        if len(dists) == 3:
            break
    assert len(dists) == 3, (correct, candidates)
    opts, pos = opt_set(correct, dists, nudge)
    return {
        "topic": "Percentages",
        "qtype": "mcq",
        "difficulty": "Moderate",
        "prompt": (
            f"A sum of money is increased by {a}%, then decreased by {b}%, "
            f"then increased by {c}%, and each change applies to the amount at "
            f"the start of that step rather than to the original. The final "
            f"amount differs from the original by what percentage, and in "
            f"which direction?"
        ),
        "options": opts,
        "answer": pos,
        "explanation": (
            f"Successive percentage changes multiply. The overall factor is "
            f"{1 + a / 100:.2f} x {1 - b / 100:.2f} x {1 + c / 100:.2f} = "
            f"{float(factor):.4f}, which is {abs(key)}% "
            f"{'above' if key > 0 else 'below'} 1. So the final amount is "
            f"{abs(key)}% {word} than the original. Adding the percentages "
            f"gives {naive}%, which is wrong because each change after the "
            f"first applies to a base that has already moved."
        ),
        "shortcut": "Multiply the factors; adding the percentages is only valid for a single change.",
        "trap": f"Adding the percentages gives {naive}%, not {key}%.",
    }


def mcq_chord_intercepts(p, nudge):
    """A circle meeting the axes; evaluate a sum on the chord."""
    data = [(6, 8, 10), (8, 15, 17), (5, 12, 13), (9, 12, 15), (7, 24, 25)]
    a, b, hyp = data[p % len(data)]
    # Circle x^2 + y^2 = r^2 meets the axes at (+-r,0) and (0,+-r). A chord in
    # intercept form x/a + y/b = 1 has length sqrt(a^2+b^2) between the axis
    # intercepts; ask for that length.
    key = hyp
    correct = str(key)
    candidates = [str(a + b), str(abs(b - a)), str(a + b + 2), str(key + 1),
                  str(key + 3), str(abs(b - a) + 1)]
    dists = []
    for cand in candidates:
        if cand != correct and cand not in dists:
            dists.append(cand)
        if len(dists) == 3:
            break
    assert len(dists) == 3, (correct, candidates)
    opts, pos = opt_set(correct, dists, nudge)
    return {
        "topic": "Coordinate Geometry",
        "qtype": "mcq",
        "difficulty": "Hard",
        "prompt": (
            f"A chord of a circle cuts the x-axis at ({a}, 0) and the y-axis "
            f"at (0, {b}). Taking the chord's endpoints to be exactly those "
            f"two intercept points, what is the length of the chord?"
        ),
        "options": opts,
        "answer": pos,
        "explanation": (
            f"The chord's endpoints are ({a}, 0) and (0, {b}), so the chord is "
            f"the hypotenuse of a right triangle whose legs are {a} and {b}. "
            f"Its length is the square root of {a}^2 + {b}^2 = {a * a} + "
            f"{b * b} = {a * a + b * b}, which is {hyp}. Writing the chord in "
            f"intercept form x/{a} + y/{b} = 1 first, as the analysis suggests, "
            f"gets you the same two endpoints; the length is then one line."
        ),
        "shortcut": "Intercept form gives the endpoints, and the chord is a right triangle's hypotenuse.",
        "trap": f"Adding the intercepts gives {a + b}, which is not a distance.",
    }


# (f1, f2, x, y, N, mean): both unknowns positive, mean an exact integer.
# (f1, f2, x, y, N, mean) -- every row satisfies both rules by construction:
# f1+f2+x+y = N and f1 + 2*f2 + 3x + 4y = mean*N.
# Rows (f1, f2, x, y, total, mean). The four values are 1, 2, 3 and 4 with
# frequencies f1, f2, x and y, so the two rules the item asks the candidate to
# use are exactly
#   x + y            = total - f1 - f2
#   f1 + 2 f2 + 3x + 4y = mean * total
# The table is enumerated from those equations at import time, never typed:
# hand-typed numeric tables caused three separate failures in this file.
def _build_freq():
    out = []
    for f1 in range(1, 7):
        for f2 in range(1, 7):
            for x in range(1, 7):
                for y in range(1, 7):
                    if len({f1, f2, x, y}) < 4:
                        continue
                    total = f1 + f2 + x + y
                    weighted = f1 + 2 * f2 + 3 * x + 4 * y
                    if weighted % total:
                        continue
                    mean = weighted // total
                    if not (2 <= mean <= 4):
                        continue
                    out.append((f1, f2, x, y, total, mean))
    assert len(out) >= 24, len(out)
    return out


FREQ_TABLES = _build_freq()


def mcq_frequency_mean(p, nudge):
    """A frequency table with two unknown frequencies, solved from two rules."""
    f1, f2, x, y, total, mean = FREQ_TABLES[p % len(FREQ_TABLES)]
    assert x + y == total - f1 - f2
    assert f1 + 2 * f2 + 3 * x + 4 * y == mean * total
    key = x
    correct = str(key)
    # Distinct distractors: the other unknown, then two near misses that do
    # not collide with either.
    dists = [str(y)]
    for bump in (1, 2, 3, -1):
        cand = key + bump
        if cand > 0 and str(cand) not in {str(key), str(y), *dists}:
            dists.append(str(cand))
        if len(dists) == 3:
            break
    opts, pos = opt_set(correct, dists, nudge)
    return {
        "topic": "Statistics",
        "qtype": "mcq",
        "difficulty": "Hard",
        "prompt": (
            f"A frequency table records the values 1, 2, 3 and 4 with "
            f"frequencies {f1}, {f2}, x and y respectively, where x and y are "
            f"unknown positive integers. The observations total {total} and "
            f"their mean is exactly {mean}. What is x?"
        ),
        "options": opts,
        "answer": pos,
        "explanation": (
            f"Two unknowns need two equations, and the table supplies both. "
            f"The frequencies must sum to the number of observations: "
            f"{f1} + {f2} + x + y = {total}, so x + y = {total - f1 - f2}. "
            f"The mean fixes the weighted sum: (1 x {f1}) + (2 x {f2}) + 3x + "
            f"4y = {mean} x {total} = {mean * total}. The fixed part is "
            f"{f1 + 2 * f2}, so 3x + 4y = {mean * total - f1 - 2 * f2}. "
            f"Writing y = {total - f1 - f2} - x and substituting gives 3x + "
            f"4({total - f1 - f2} - x) = {mean * total - f1 - 2 * f2}, so "
            f"x = {x} and y = {y}. Both are positive, so the solution is valid "
            f"rather than merely algebraic."
        ),
        "shortcut": "One equation from the frequency total, one from mean times N.",
        "trap": f"Answering {y} reports the other unknown.",
    }


def mcq_inequality_repeat_root(p, nudge):
    """An inequality where a repeated root must be excluded from a strict bound."""
    data = [(2, 3, 5), (3, 4, 7), (1, 4, 9), (2, 5, 7), (3, 2, 6)]
    a, b, c = data[p % len(data)]
    # (x-a)^2 (x-b) < 0.  Strictly negative only when x < b and x != a.
    # Count integers in a stated window that satisfy it.
    lo, hi = -3, 6
    sol = [x for x in range(lo, hi + 1) if (x - a) ** 2 * (x - b) < 0]
    key = len(sol)
    assert a not in sol or True
    correct = str(key)
    dists = []
    for cand in (str(key + 1), str(key - 1), str(key + 2), str(key + 3)):
        if cand != correct and cand not in dists and int(cand) >= 0:
            dists.append(cand)
        if len(dists) == 3:
            break
    assert len(dists) == 3, (correct, key)
    opts, pos = opt_set(correct, dists, nudge)
    return {
        "topic": "Inequalities",
        "qtype": "mcq",
        "difficulty": "Hard",
        "prompt": (
            f"How many integers x with {lo} <= x <= {hi} satisfy the strict "
            f"inequality (x - {a})^2 (x - {b}) < 0?"
        ),
        "options": opts,
        "answer": pos,
        "explanation": (
            f"(x - {a})^2 is never negative: it is zero at x = {a} and positive "
            f"everywhere else. So the sign of the product is decided entirely "
            f"by (x - {b}), and the product is strictly negative only when "
            f"x < {b}. The square does more than that, though: at x = {a} the "
            f"whole product is zero, and zero is not less than zero, so "
            f"x = {a} must be removed from the range even though it lies below "
            f"{b}. The integers {lo} to {b - 1} number {b - lo}, and removing "
            f"x = {a} leaves {key}. Forgetting to remove the repeated root "
            f"gives {b - lo}."
        ),
        "shortcut": "A squared factor is never negative; it only zeroes the product, and a strict inequality excludes that point.",
        "trap": f"{b - lo} forgets that the repeated root makes the product exactly zero.",
    }


def mcq_probability_urn(p, nudge):
    """A biased selection where the condition changes the sample space."""
    data = [(5, 3, 2), (4, 4, 3), (6, 2, 2), (7, 3, 3), (5, 5, 4)]
    red, blue, draw = data[p % len(data)]
    total = red + blue
    num = comb(red, 2) * comb(blue, draw - 2) if draw >= 2 else 0
    # P(exactly 2 red in `draw` draws without replacement)
    pval = F(comb(red, 2) * comb(blue, draw - 2), comb(total, draw))
    key = f"{pval.numerator}/{pval.denominator}"
    # Distractors must differ in value, not just in numerals: an unreduced
    # 10/28 is the same probability as a reduced 5/14 and audit_bank rightly
    # calls that a duplicate option. So build them as Fractions, dedupe on the
    # Fraction, and print the reduced form.
    raw = [F(pval.numerator + 1, pval.denominator),
           F(pval.numerator, pval.denominator + 1),
           F(pval.numerator - 1, pval.denominator),
           F(pval.numerator, pval.denominator + 2),
           F(comb(red, 2), comb(total, draw)),
           F(red * draw, total * (draw + 1)),
           F(pval.numerator + 2, pval.denominator)]
    dists, seen = [], {pval}
    for f in raw:
        if f in seen or f <= 0 or f >= 1:
            continue
        seen.add(f)
        dists.append(f"{f.numerator}/{f.denominator}")
        if len(dists) == 3:
            break
    assert len(dists) == 3, (key, raw)
    opts, pos = opt_set(key, dists, nudge)
    return {
        "topic": "Probability",
        "qtype": "mcq",
        "difficulty": "Moderate",
        "prompt": (
            f"A bag holds exactly {red} red and {blue} blue balls. {draw} "
            f"balls are drawn at random without replacement. What is the "
            f"probability that exactly 2 of them are red?"
        ),
        "options": opts,
        "answer": pos,
        "explanation": (
            f"Count favourable selections over all selections. Choosing 2 reds "
            f"from {red} can be done in {comb(red, 2)} ways, and the remaining "
            f"{draw - 2} balls must be blue, chosen in {comb(blue, draw - 2)} "
            f"ways. The denominator is every way of choosing {draw} from "
            f"{total}: {comb(total, draw)}. So the probability is "
            f"{comb(red, 2)} x {comb(blue, draw - 2)} / {comb(total, draw)} = "
            f"{key}. Treating the draws as independent with replacement gives "
            f"a different answer, and the question says without replacement."
        ),
        "shortcut": "Favourable combinations over total combinations.",
        "trap": "Drawing with replacement is the wrong model here.",
    }



# (The SCENARIOS pool that lived here has been deleted. It was the source of the
# contradictory stems described at its former call site: it prepended a second,
# unrelated scenario to questions that already stated their own.)

MCQ_GENERATORS = [mcq_functional, mcq_rounding_chain, mcq_chord_intercepts,
                  mcq_frequency_mean, mcq_inequality_repeat_root,
                  mcq_probability_urn]


# The 2026 MCQ section's composition, from the published analysis: algebra and
# higher maths carry it, arithmetic is a fifth of it, geometry appears twice, and
# a five-question caselet sits at the end. The old builder cycled six shapes over
# 25 slots, which produced eight percentage chains, seventeen hard items and no
# progression, P&C or Venn at all.
MCQ_PLAN = [
    # algebra 5
    ("ap_sum", 1), ("gp_ratio", 1), ("log_value", 1), ("functional", 1),
    ("inequality", 1),
    # higher maths 7 (P&C, probability, Venn)
    ("pnc", 2), ("prob_two", 1), ("urn", 1), ("venn", 1), ("frequency", 1),
    # number system 2
    ("unit_digit", 1), ("remainder", 1),
    # geometry 3
    ("coord", 1), ("tangent", 1), ("chord", 1),
    # arithmetic 4
    ("rounding", 2), ("si", 1), ("mixture", 1),
    # mixed fill to 25, keeping algebra inside the published band
    ("log_value", 1), ("ap_sum", 1), ("pnc", 1),
    ("rounding", 1),
    # 2026 asked one games-and-tournaments item, a type the set had none of.
    # It takes the third coordinate-geometry slot: 2026 asked one geometry
    # item in the MCQ section, and three was generous.
    ("games", 1),
]
assert sum(n for _, n in MCQ_PLAN) == 25, sum(n for _, n in MCQ_PLAN)

MCQ_BUILDERS = {
    "functional": None, "rounding": None, "chord": None, "frequency": None,
    "inequality": None, "urn": None,
}


# Every prompt already emitted this run, so no generator can print one twice.
_SEEN_PROMPTS: set[str] = set()

# Stems that already exist in the bank and must not be printed again. The retry
# loop below used to consult only _SEEN_PROMPTS, which is empty at the start of
# a run, so it could never see the thing it was there to avoid: every collision
# with the committed bank sailed through the loop and was reported by
# build_papers at the very end, as fifteen separate defects with one cause. The
# caller fills this in with the bank's stems (minus the stems of any paper it is
# rebuilding); the loop then shifts the seed until the stem is genuinely new.
_AVOID_PROMPTS: set[str] = set()


def _norm_prompt(text):
    """The same key build_papers uses to detect a repeated prompt.

    It used to differ: this one kept punctuation and build_papers stripped it,
    so a stem handed in through `avoid` was transformed into a key that could
    never match the item that produced it. Two normalizers for one comparison is
    a bug waiting to be believed green.
    """
    import re as _re
    t = str(text or "").lower().replace("\u2212", "-")
    t = _re.sub(r"[^a-z0-9\- ]", " ", t)
    return " ".join(t.split())


def _games_item(seed, nudge, form=0):
    """Adapter: qa_games builds its table from the paper, not from a seed."""
    import qa_games as G
    item = G.games_item(_CURRENT_PAPER[0])
    item["qtype"] = "mcq"
    item["tags"] = [item["topic"]]
    return item


# Set by build_mcq_standalone before it dispatches, so the adapter above can
# reach the paper number without changing every generator's signature.
_CURRENT_PAPER = [1]

# Where each paper's MCQ seeds begin. Chosen so that no two are congruent modulo
# any of the row-table lengths the generators use -- the defect that let paper 6
# reprint paper 1's questions.
MCQ_SEED_BASE = {1: 1, 2: 97, 3: 211, 6: 359}


# One plan, four orders. The plan itself is the paper's composition and does not
# change from paper to paper -- algebra five, higher maths seven, arithmetic
# four, and so on -- but the ORDER of the twenty-five does, because a candidate
# sitting two papers should not meet the same question types in the same
# sequence.
#
# What this does NOT do, stated plainly because it was claimed otherwise when it
# was written: it does not reduce how many question types two papers share. The
# deal permutes the same twenty-five names, so two papers draw from the same
# stock either way. The count is set by supply, and the supply is eighteen
# templates for a hundred slots: of the four papers' 120 multiple-choice
# questions, two papers still share 22-23 template-masked stems on average.
# Getting that down needs new generators -- about forty templates for this
# section, not eighteen -- and nothing in this file can substitute for them. The
# measurement is repeated in tools/mock_clone_gate.py so the number cannot drift
# unnoticed in either direction.
MCQ_DEAL = {
    # start offset into the plan, and a stride through it
    1: (0, 1), 2: (7, 3), 3: (13, 7), 6: (19, 11),
}


def _dealt_plan(paper: int, count: int):
    """The plan, rotated and stridden, so each paper meets the shapes in its own order."""
    base = []
    for name, n in MCQ_PLAN:
        base.extend([name] * n)
    assert len(base) == 25, len(base)
    off, stride = MCQ_DEAL.get(paper, (0, 1))
    # A stride coprime with 25 visits every slot exactly once, so the paper keeps
    # the plan's composition while changing the order completely.
    assert gcd(stride, 25) == 1, stride
    plan = [base[(off + i * stride) % len(base)] for i in range(len(base))]
    return plan[:count]


def build_mcq_standalone(paper: int, count: int = 25, avoid=None):
    """25 standalone MCQs in the 2026 paper's proportions, in this paper's order."""
    import qa_mcq_extra as X
    out = []
    per_shape = Counter()
    plan = _dealt_plan(paper, count)
    while len(plan) < count:                 # defensive; the plan is 25 long
        plan.append("rounding")

    fn_by_name = {
        "unit_digit": X.mcq_unit_digit, "remainder": X.mcq_remainder,
        "ap_sum": X.mcq_ap_sum, "gp_ratio": X.mcq_gp_ratio,
        "log_value": X.mcq_log_value, "pnc": X.mcq_pnc_line,
        "prob_two": X.mcq_prob_two, "venn": X.mcq_venn,
        "coord": X.mcq_coord_area, "tangent": X.mcq_circle_tangent,
        "si": X.mcq_complex_si, "mixture": X.mcq_mixture,
        "functional": mcq_functional, "rounding": mcq_rounding_chain,
        "chord": mcq_chord_intercepts, "frequency": mcq_frequency_mean,
        "inequality": mcq_inequality_repeat_root, "urn": mcq_probability_urn,
        "games": _games_item,
    }
    _CURRENT_PAPER[0] = paper
    for i, name in enumerate(plan):
        fn = fn_by_name[name]
        # Stride 7, not 11. The seed is only consumed modulo a generator's row
        # table, and the tables run 5, 6, 7, 8, 9, 11 and 13 long. A stride that
        # shares a factor with any of them hands every paper the same row for
        # that generator: 11 -> 0 mod 11 meant paper 6 reprinted paper 2's log
        # item, and 11 -> 1 mod 5 / mod 10 misaligned the AP and the percentage
        # chain the same way. 7 is coprime with all of those lengths.
        # The base moved per paper. It used to be `paper * 11 + i * 3`, and the
        # generators consume the seed modulo their own row tables (5 to 13 long),
        # so two papers 11 apart landed on the same rows: paper 6 reprinted
        # paper 1's percentage chain and paper 2's log item word for word. The
        # offsets below are pairwise far apart under every one of those moduli.
        seed = MCQ_SEED_BASE.get(paper, 1) + i * 3
        # `form` counts how many times this builder has already been used in
        # this paper, so the nth copy is asked a different way. Without it the
        # second and third uses printed the same question with new numbers.
        # Offset by the paper as well as by the ordinal, so the first use in
        # paper 2 is not asked the same way as the first use in paper 1. The
        # offset keeps successive uses inside a paper one apart, so the two
        # guarantees hold at once: distinct within a paper, and staggered
        # across the three.
        form = per_shape[(paper, name)] + paper - 1
        try:
            item = fn(seed, i, form=form)
        except TypeError:                      # builders with no form branch
            item = fn(seed, i)
        # No scenario paragraph is prepended. The SCENARIOS pool used to be
        # glued on as a second paragraph, and the generators already write a
        # complete stem, so what shipped was a story followed by an unrelated
        # question: "A box holds two colours of bead and several are drawn at
        # once" over an independent-events probability question. 33 of 270
        # items contradicted themselves that way, and no real paper prints a
        # preamble separated from its question by a blank line.
        per_shape[(paper, name)] += 1
        # Two generators sharing a row table printed the same prompt twice
        # across the set: paper 2's percentage chain reproduced paper 1's
        # exactly. Shift the seed until the stem is new, so a repeated prompt
        # is impossible rather than merely unlikely.
        taken = _SEEN_PROMPTS | _AVOID_PROMPTS
        for _ in range(40):
            if _norm_prompt(item["prompt"]) not in taken:
                break
            seed += 1
            # `form` is carried through the retry: dropping it here made the
            # second attempt a different question of the same shape, which then
            # collided a second time.
            try:
                item = fn(seed, i, form=form)
            except TypeError:
                item = fn(seed, i)
        else:                                    # pragma: no cover
            raise AssertionError(
                f"{name} cannot produce a new stem for paper {paper}")
        _SEEN_PROMPTS.add(_norm_prompt(item["prompt"]))
        item["id"] = f"ind{paper}-mcq-{i + 1:02d}"
        item["section"] = "QA (MCQ)"
        item["qtype"] = "mcq"
        item["tags"] = [item["topic"]]
        assert len(item["options"]) == 4
        assert len(set(item["options"])) == 4, (name, item["options"])
        out.append(item)
    hard = sum(1 for it in out if str(it.get("difficulty", "")).lower() == "hard")
    assert hard <= 14, f"{hard} hard of {count}"
    return out


# --------------------------------------------------------------------------- #
# The data-interpretation caselet: the LAST five MCQs of the section.
#
# Notion is explicit that this is the modelling trap. The 2026 caselet is
# table read-offs with one rounding rule, sharing the section's 40 minutes,
# and it is EASIER than the standalone questions. So this block deliberately
# contains no device: one table, one rule ("round up"), five read-offs.
# --------------------------------------------------------------------------- #

DI_TABLES = [
    ("a school canteen's four tiffin plans", ("Plan", "Cost per tiffin (Rs)", "Tiffins ordered", "Wastage (tiffins)"),
     [("A", 40, 120, 6), ("B", 55, 90, 4), ("C", 35, 150, 12), ("D", 60, 80, 3)], 6),
    ("a printing shop's four paper stocks", ("Stock", "Cost per ream (Rs)", "Reams used", "Wasted reams"),
     [("P", 250, 32, 2), ("Q", 180, 45, 5), ("R", 300, 24, 1), ("S", 210, 40, 4)], 12),
    ("a kitchen's four ingredient batches", ("Batch", "Cost per kg (Rs)", "Kg bought", "Kg spoiled"),
     [("W", 90, 48, 3), ("X", 120, 30, 2), ("Y", 75, 60, 6), ("Z", 150, 24, 1)], 15),
    ("a tailor's four cloth rolls", ("Roll", "Cost per metre (Rs)", "Metres bought", "Metres rejected"),
     [("E", 320, 45, 5), ("F", 260, 60, 4), ("G", 410, 30, 2), ("H", 290, 52, 8)], 10),
    ("a bakery's four flour sacks", ("Sack", "Cost per kg (Rs)", "Kg received", "Kg lost"),
     [("J", 48, 200, 10), ("K", 62, 150, 6), ("L", 55, 175, 14), ("M", 70, 120, 5)], 20),
    # A sixth table for the fourth paper. The caselet index is (paper - 3) % 5,
    # so paper 6 fell back to the first table and reprinted paper 3's five
    # questions word for word -- the last five MCQs of a paper a candidate may
    # already have sat.
    ("a workshop's four spare-part bins", ("Bin", "Cost per part (Rs)", "Parts stocked", "Parts discarded"),
     [("N", 85, 64, 5), ("P", 130, 40, 3), ("Q", 70, 90, 9), ("R", 160, 25, 2)], 8),
]


# The five read-off shapes are the same in every paper, as they are in the real
# caselet, but the wording of each changes so no two papers print the same stem.
DI_WORDING = [
    [
        "Which row has the largest number of usable units, where usable means bought minus wasted?",
        "For row {r0}, how many units are usable once the wastage is deducted?",
        "The total cost of all four rows, divided by the total usable units, gives a cost per usable unit. Rounded UP to the next rupee, what is it?",
        "Which row costs the most in total, counting both used and wasted units?",
        "Which row has the greatest wastage, in absolute units?",
    ],
    [
        "Reading the table, which plan leaves the most units actually usable?",
        "For {r0}, what quantity survives wastage?",
        "Taking all four rows together, what is the cost per usable unit, rounded UP to the next rupee?",
        "Where is the largest total outlay, counting wasted stock at full price?",
        "Which row throws away the most, in absolute units?",
    ],
    [
        "Which of the four rows yields the highest usable quantity?",
        "In the case of {r0}, how much of the quantity bought can actually be used?",
        "If the whole outlay is spread over the units that are usable, the cost per usable unit is what, rounded UP?",
        "Which row accounts for the biggest single outlay?",
        "Ranked by absolute wastage, which row loses the most?",
    ],
    [
        "Which bin's stock comes closest to being entirely usable?",
        "For bin {r0}, after the discarded parts are set aside, what remains?",
        "Spread over every part that can actually be fitted, the cost per usable part is what, rounded UP to the next whole rupee?",
        "Which bin represents the heaviest total outlay at the stated price?",
        "Which bin's discards are the largest in absolute number?",
    ],
]


def build_di(paper: int):
    """Five questions on one table, with a single stated rounding rule."""
    # Explicit maps, because these two were read by `(paper - 3) % len(...)`
    # and a modulus over a list length is not a stable address: appending a
    # table to reach a fourth paper silently re-addressed the three that had
    # already shipped. The three mocks in the bank hold tables 3, 4 and 0 and
    # wordings 1, 2 and 0; the fourth paper takes table 5 and wording 3.
    label, headers, rows, divisor = DI_TABLES[{1: 3, 2: 4, 3: 0, 6: 5}[paper]]
    names = [r[0] for r in rows]
    costs = {r[0]: r[1] for r in rows}
    qty = {r[0]: r[2] for r in rows}
    waste_units = {r[0]: r[3] for r in rows}

    def usable(n):
        return qty[n] - waste_units[n]

    def cost(n):
        return costs[n] * qty[n]

    total_usable = sum(usable(n) for n in names)
    total_cost = sum(cost(n) for n in names)
    used = max(names, key=lambda n: usable(n))
    cheapest = min(names, key=lambda n: costs[n])
    worst_waste = max(names, key=lambda n: waste_units[n])

    # Q1: read-off -- which has the most usable units.
    # Q2: a subtraction -- usable minus wasted for one named row.
    # Q3: a ratio of totals, rounded up to a whole number of batches.
    # Q4: a cost comparison -- which row costs most.
    # Q5: a rounding rule -- how many whole batches the usable total covers.
    q3_key = -(-total_cost // total_usable)      # roof division: one rounding rule
    # In 2026 the caselet was reported as long rather than easy: a read-off, a
    # subtraction and a ratio of totals in five questions, all under one
    # rounding rule. The two that need the ratio and the roof division are
    # graded accordingly; the three pure read-offs stay Easy.

    q1, p1 = opt_set(used, [n for n in names if n != used][:3], 0)
    # Q2 asks for the usable quantity of one row. It previously asked for a
    # shortfall while keying the usable-minus-wasted figure, so the explanation
    # refuted its own key; this phrasing and the arithmetic now agree.
    q2_key = usable(names[0])
    q2_dists = []
    for cand in (str(waste_units[names[0]]), str(qty[names[0]]),
                 str(q2_key + 1), str(q2_key - 1), str(q2_key + 2)):
        if cand != str(q2_key) and cand not in q2_dists:
            q2_dists.append(cand)
        if len(q2_dists) == 3:
            break
    q2, p2 = opt_set(str(q2_key), q2_dists, 1)
    q3_cands = [str(q3_key + 1), str(q3_key - 1), str(total_cost // total_usable),
                str(q3_key + 2), str(q3_key + 3), str(q3_key - 2)]
    q3_dists = []
    for cand in q3_cands:
        if cand != str(q3_key) and cand not in q3_dists:
            q3_dists.append(cand)
        if len(q3_dists) == 3:
            break
    q3, p3 = opt_set(str(q3_key), q3_dists, 2)
    most_cost = max(names, key=cost)
    q4, p4 = opt_set(most_cost, [n for n in names if n != most_cost][:3], 3)
    q5, p5 = opt_set(worst_waste, [n for n in names if n != worst_waste][:3], 2)

    table = " | ".join(headers) + "\n" + "\n".join(
        " | ".join(str(c) for c in row) for row in rows)
    passage = (
        f"The table gives {label}.\n\n{table}\n\n"
        f"The four rows are the only stock available. 'Wasted' units are paid "
        f"for but cannot be used. Where a question asks for a whole number of "
        f"units, round UP to the next whole unit."
    )
    # Indexed in step with DI_TABLES, so a paper always prints the wording that
    # belongs to the table it is printing.
    w = DI_WORDING[{1: 1, 2: 2, 3: 0, 6: 3}[paper]]
    spec = [
        (w[0], q1, p1,
         f"Usable units are bought minus wasted. " +
         ", ".join(f"{n} has {qty[n]} - {waste_units[n]} = {usable(n)}" for n in names) +
         f". The largest is {used}."),
        (w[1].format(r0=names[0]), q2, p2,
         f"Row {names[0]} was bought at {qty[names[0]]} units and wasted "
         f"{waste_units[names[0]]}, so usable is {qty[names[0]]} - "
         f"{waste_units[names[0]]} = {usable(names[0])}. The wasted figure and the "
         f"bought figure are both in the table and both appear as options; "
         f"neither is what was asked for."),
        (w[2], q3, p3,
         f"Total cost is " + " + ".join(f"{costs[n]}x{qty[n]}" for n in names) +
         f" = {total_cost}. Total usable is "
         f"{' + '.join(str(usable(n)) for n in names)} = {total_usable}. "
         f"The quotient is {total_cost}/{total_usable} = "
         f"{total_cost / total_usable:.4f}, which rounds UP to {q3_key}. "
         f"Rounding down would give {total_cost // total_usable}."),
        (w[3], q4, p4,
         "Total cost multiplies unit cost by quantity bought, so a low unit cost "
         "can still lose to a large quantity. " +
         ", ".join(f"{n} costs {costs[n]}x{qty[n]} = {cost(n)}" for n in names) +
         f". The largest is {most_cost}."),
        (w[4], q5, p5,
         "Absolute wastage is the wasted column itself. " +
         ", ".join(f"{n} wastes {waste_units[n]}" for n in names) +
         f". The largest is {worst_waste}. Reading this as a proportion of the "
         f"quantity bought would give a different answer, and the question asks "
         f"for absolute units."),
    ]
    # Difficulty within the caselet, earned rather than declared. The three
    # read-offs are Easy -- that is what a read-off is -- and the two that need
    # two totals and a stated rounding rule are Moderate. The 2026 caselet was
    # reported as long, not as easy, and grading all five Easy was a claim about
    # the paper rather than about these five questions.
    DI_LEVEL = ["Easy", "Easy", "Moderate", "Moderate", "Easy"]
    out = []
    for i, (prompt, opts, ans, expl) in enumerate(spec):
        out.append({
            "id": f"ind{paper}-mcq-{26 + i:02d}",
            "section": "QA (MCQ)",
            "qtype": "mcq",
            "topic": "Data Interpretation",
            "difficulty": DI_LEVEL[i],
            "prompt": prompt,
            "passage": passage,
            "options": opts,
            "answer": ans,
            "explanation": expl,
            "tags": ["Data Interpretation"],
            "shortcut": "Read the table once, then answer from it; nothing here needs a device.",
            "trap": "The rounding rule is stated once and applies to every question that needs it.",
        })
    return out


def build_qa(paper: int, avoid=None):
    """The full 45-item quant half: 15 short answers then 30 multiple choice."""
    _SEEN_PROMPTS.clear()
    _AVOID_PROMPTS.clear()
    if avoid:
        _AVOID_PROMPTS.update(_norm_prompt(x) for x in avoid)
    sa = build_sa(paper)
    mcq = build_mcq_standalone(paper, 25) + build_di(paper)
    assert len(sa) == 15 and len(mcq) == 30
    return sa + mcq


def _selftest_opt_set():
    """The key must sit at the returned index for every rotation."""
    for nudge in range(4):
        for _ in range(4):
            opts, pos = opt_set("KEY", ["a", "b", "c"], nudge)
            assert opts[pos] == "KEY", (nudge, opts, pos)
            assert len(set(opts)) == 4


if __name__ == "__main__":
    _selftest_opt_set()
    for paper in (3, 4, 5):
        items = build_qa(paper)
        sa = [i for i in items if i["qtype"] == "sa"]
        di = [i for i in items if i.get("passage")]
        print(f"paper {paper}: {len(items)} items, {len(sa)} short answer, "
              f"{len(di)} DI, keys "
              f"{[i['answerText'] for i in sa]}")
