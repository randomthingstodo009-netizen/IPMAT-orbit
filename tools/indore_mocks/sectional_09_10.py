"""Two more Indore sectional QA (MCQ) papers, 09 and 10, each with a caselet.

Why these exist
---------------
The shelf held eight MCQ sectionals. Papers 07 and 08 are the only ones built
the way a real section is built -- 25 standalone items plus the five-question
data caselet that closes the real block -- and paper 07 ran to 32% hard against
the real block's 19%, which is the "hard for the wrong reasons" defect: it took
the level from long stems rather than from the kind of question the paper asks.
Paper 08 then fell to 20%, close to the real block. Neither is a *deliberate*
setting of the dial.

These two papers set it deliberately: the target is the real MCQ block raised
by one notch, and the notch is applied where the real paper applies its own
difficulty -- one extra condition on an otherwise ordinary question -- not by
lengthening stems.

    paper 9    25 standalone + one 5-question caselet   45 minutes
    paper 10   25 standalone + one 5-question caselet

Both caselets are new tables in shapes the shelf did not have:

    paper 9    five retail branches: footfall, conversion rate, average bill
    paper 10   five plants: units produced, defect rate, selling price

and every caselet question is a derived figure or a threshold -- revenue, a
share of a total, a weighted average, a comparison between two branches --
rather than a cell read-off, because that is what the real 2023-2026 caselets
ask.

How the level is set
--------------------
`tools/indore_pyq_analysis.py` measures every surface with `rigor()` and gates a
sectional against the real MCQ block (median 7.0, 19% hard). This paper aims one
notch above that, and the notch is a measured share of items carrying a second
condition, not a feeling. The check prints each paper as its own surface, so a
drift is visible per paper instead of hidden in a pool.

Every key is computed from the numbers in its own prompt. Two independent
checks re-derive the ten caselet keys from the drawn table:

    tools/di_tables/verify_tables.py     via a device per table shape
"""

from __future__ import annotations

from fractions import Fraction

PAPERS = {}


# --------------------------------------------------------------------------- #
# formatting and construction helpers, matching the bank's conventions
# --------------------------------------------------------------------------- #

def fnum(v):
    """Render a number the way the bank does: ints plain, fractions as a/b."""
    if isinstance(v, Fraction):
        return str(v.numerator) if v.denominator == 1 else f"{v.numerator}/{v.denominator}"
    if isinstance(v, float):
        if abs(v - round(v)) < 1e-9:
            return str(int(round(v)))
        return f"{v:.6f}".rstrip("0").rstrip(".")
    return str(v)


def mcq(i, topic, prompt, options, key, explanation, shortcut, trap,
        passage=None, difficulty="exam-plus"):
    options = [str(o) for o in options]
    assert len(options) == 4, (i, options)
    assert len({" ".join(o.split()) for o in options}) == 4, (i, "duplicate text", options)
    values = set()
    for o in options:
        try:
            values.add(Fraction(o.strip().replace(" ", "").replace(",", "")))
        except (ValueError, ZeroDivisionError):
            values.add(" ".join(o.lower().split()))
    assert len(values) == 4, (i, "two options are the same amount", options)
    assert 0 <= key < 4, (i, key)
    item = {
        "id": i,
        "topic": topic,
        "qtype": "mcq",
        "prompt": prompt,
        "options": options,
        "answer": key,
        "explanation": explanation,
        "shortcut": shortcut,
        "trap": trap,
        "section": "QA",
        "difficulty": difficulty,
        "tags": [topic.split("—")[0].strip()],
    }
    if passage is not None:
        item["passage"] = passage
    return item


def _table_text(rowhead, cols, rows):
    """The grid as pipe rows: the form tools/di_tables/extract.py reads."""
    lines = [" | ".join([rowhead] + list(cols))]
    for name, vals in rows.items():
        lines.append(" | ".join([name] + [str(v) for v in vals]))
    return "\n".join(lines)


# --------------------------------------------------------------------------- #
# Paper 9 — five retail branches
# --------------------------------------------------------------------------- #
#
# Footfall, the share of it that converted, and the average bill. Revenue is
# footfall x conversion x bill, so no answer is a cell: every one is a product,
# a share of a total, or a comparison between two rows.

BRANCH = {
    "Branch A": (2400, 18, 1250),
    "Branch B": (1800, 24, 980),
    "Branch C": (3000, 15, 1600),
    "Branch D": (1500, 30, 750),
    "Branch E": (2100, 21, 1100),
}
BRANCH_ROWHEAD = "Branch"


def branch_passage():
    return (
        "A retail chain reports one month of trading at five of its branches. "
        "The table gives, for each branch, the footfall recorded in the month, "
        "the share of that footfall which converted into a sale, in per cent, "
        "and the average bill value of a sale, in rupees. A branch's revenue "
        "for the month is its footfall multiplied by its conversion rate and "
        "then by its average bill.\n\n"
        + _table_text(BRANCH_ROWHEAD,
                      ["Footfall", "Conversion (per cent)", "Average bill (Rs)"],
                      BRANCH)
    )


# --------------------------------------------------------------------------- #
# Paper 10 — five plants
# --------------------------------------------------------------------------- #
#
# Units produced, the share of them that came out defective, and the selling
# price of a good unit. The value of a plant's output is its *good* units
# priced, which is the extra step the paper's own caselets take.

PLANT = {
    "Plant P": (12000, 2, 450),
    "Plant Q": (9000, 4, 520),
    "Plant R": (15000, 3, 380),
    "Plant S": (7500, 6, 600),
    "Plant T": (10500, 1, 410),
}
PLANT_ROWHEAD = "Plant"


def plant_passage():
    return (
        "A manufacturer runs five plants. The table gives, for each plant, the "
        "units produced in a month, the share of those units that came out "
        "defective, in per cent, and the selling price of one good unit, in "
        "rupees. A plant's realisable value is the value of its good units "
        "only, that is, of the units which are not defective.\n\n"
        + _table_text(PLANT_ROWHEAD,
                      ["Units produced", "Defective (per cent)", "Price per good unit (Rs)"],
                      PLANT)
    )


# --------------------------------------------------------------------------- #
# Paper 9
# --------------------------------------------------------------------------- #

def build_paper_9():
    """Sectional QA 09 — retail caselet, then 25 standalone at exam-plus level."""
    out = []
    F = BRANCH
    rev = {k: v[0] * v[1] * v[2] // 100 for k, v in F.items()}
    total = sum(rev.values())
    best = max(rev, key=rev.get)
    worst = min(rev, key=rev.get)
    passage = branch_passage()

    # ---- the caselet, 1 to 5 -------------------------------------------- #
    out.append(mcq(
        "sec-qa-m9-q01", "Data Interpretation",
        "By how much does the revenue of the best-performing branch exceed "
        "that of the weakest?",
        [f"{rev[best] - rev[worst]:,}",
         f"{rev[best]:,}", f"{rev[worst]:,}",
         f"{rev[best] - rev[worst] + 45000:,}"], 0,
        f"The best branch is {best}, at 3,000 x 15% x 1,600 = {rev[best]:,}. "
        f"The weakest is {worst}, at 1,500 x 30% x 750 = {rev[worst]:,}. "
        f"The gap is {rev[best] - rev[worst]:,}.",
        "Revenue is a product of three columns, so compare products and not "
        "the biggest cell in any one column.",
        "Branch D has the highest conversion rate and the lowest revenue; "
        "conversion alone decides nothing.", passage=passage))

    out.append(mcq(
        "sec-qa-m9-q02", "Data Interpretation",
        "How many branches converted at least 18 per cent of their footfall "
        "into sales?",
        ["Four", "Two", "Three", "Five"], 0,
        "Every branch except C is at 18 per cent or above: A is exactly 18, and "
        "B, D and E are at 24, 30 and 21. That is four branches; C is at 15.",
        "Read the conversion column only; footfall is irrelevant to this one.",
        "Treating 'at least 18' as 'more than 18' drops Branch A, which sits "
        "exactly on the threshold.",
        passage=passage))

    share = round(float(Fraction(rev[best], total) * 100))
    out.append(mcq(
        "sec-qa-m9-q03", "Data Interpretation",
        f"What share of the chain's total revenue came from {best}?",
        [f"{share}%", f"{share + 6}%", f"{share - 6}%", "40%"], 0,
        f"The total is {total:,}. {best} contributes {rev[best]:,}, which is "
        f"{float(Fraction(rev[best], total) * 100):.2f} per cent, or {share} "
        f"per cent to the nearest whole number.",
        "Take the total once, then divide; the individual revenues are already "
        "computed for the first question.",
        "Branch C's large footfall and high bill make it feel like more than a "
        "quarter of the chain, but the other four branches together are larger.",
        passage=passage))

    footfall = sum(F[k][0] for k in F)
    out.append(mcq(
        "sec-qa-m9-q04", "Data Interpretation",
        "What was the average revenue earned per unit of footfall, over all "
        "five branches taken together?",
        [f"{round(float(Fraction(total, footfall))):,}", "1,136", "1,250",
         f"{round(float(Fraction(total, footfall))) + 70:,}"], 0,
        f"The chain earned {total:,} in all on a footfall of {footfall:,}. The "
        f"revenue per unit of footfall is {total:,}/{footfall:,} = "
        f"{float(Fraction(total, footfall)):.2f}, or "
        f"{round(float(Fraction(total, footfall))):,} rupees.",
        "Divide the total revenue by the total footfall; the branch figures "
        "cancel out of the middle.",
        "Averaging the five bills, 1,136, ignores footfall altogether, and 1,250 "
        "is only Branch A's own bill.",
        passage=passage))

    new_d = 1500 * 36 * 750 // 100
    out.append(mcq(
        "sec-qa-m9-q05", "Data Interpretation",
        f"If {worst} raised its conversion rate to 36 per cent with its "
        "footfall and bill unchanged, by how much would its revenue rise?",
        [f"{new_d - rev[worst]:,}", f"{new_d:,}", f"{new_d - rev[worst] + 12000:,}",
         "1,12,500"], 0,
        f"{worst} currently earns {rev[worst]:,}. At 36 per cent it would earn "
        f"1,500 x 36/100 x 750 = {new_d:,}. The rise is "
        f"{new_d - rev[worst]:,}.",
        "The revenue moves in exact proportion to the conversion rate: it goes "
        "from 30 to 36, a fifth higher, so the rise is a fifth of 3,37,500.",
        "Multiplying 36 per cent of footfall by the bill answers what the "
        "branch would earn, not by how much it gains.",
        passage=passage))

    # ---- the 25 standalone items ---------------------------------------- #
    out.append(mcq(
        "sec-qa-m9-q06", "Algebra — Quadratic Equations",
        'The two roots of the equation x squared minus 2x plus k equals zero differ by 4. What is the value of k, and what is the smaller root?',
        ['-3 and -1', '-3 and 1', '5 and -1', '3 and 1'], 0,
        'Let the roots be r and r + 4. Their sum is 2, so 2r + 4 = 2 and r = -1, making the roots -1 and 3. Their product is k = -3, so the smaller root is -1.',
        'The sum of the roots is the negative of the x-coefficient, so the difference fixes both roots at once.',
        'Taking the difference as the coefficient gives k = 3, and reading the smaller root as 1 reverses the pair.',
        ))

    out.append(mcq(
        "sec-qa-m9-q07", "Algebra — Functions & Graphs",
        'The function f is defined by f of x equals x squared minus 4x plus 7. What is the least value f takes, and at what value of x does it occur?',
        ['3 at x = 2', '7 at x = 0', '3 at x = -2', '-24 at x = 2'], 0,
        'Complete the square: x^2 - 4x + 7 is (x - 2)^2 + 3. The square is never negative, so the least value is 3, and it occurs at x = 2.',
        'Completing the square reads the minimum straight off the constant term left over.',
        'Reading the constant 7 as the minimum ignores the shift, and -24 is the discriminant rather than a value of the function.',
        ))

    out.append(mcq(
        "sec-qa-m9-q08", "Algebra — Linear Equations",
        'Three numbers add up to 46. The second is three times the first, and the third is 4 more than the second. What is the largest of the three numbers, and what is the smallest?',
        ['22 and 6', '18 and 6', '22 and 18', '28 and 8'], 0,
        'Writing the first as x, the second is 3x and the third is 3x + 4. Their sum is 7x + 4 = 46, so 7x = 42 and x = 6. The numbers are 6, 18 and 22, so the largest is 22 and the smallest 6.',
        'Express all three in terms of the first, solve the single linear equation, then read off the extremes.',
        'Reporting 18 as the largest stops at the second number, and taking the third as 4 times the first gives 28 and 8.',
        ))

    out.append(mcq(
        "sec-qa-m9-q09", "Algebra — Sequences & Series",
        'A sequence has its nth term given by n squared minus 3n plus 5, for n starting at 1. What is the sum of its first six terms, and is the sequence arithmetic?',
        ['58 and no', '56 and no', '58 and yes', '51 and no'], 0,
        'The first six terms are 3, 3, 5, 9, 15 and 23, whose sum is 58. The differences between consecutive terms are 0, 2, 4, 6 and 8, which are not constant, so the sequence is not arithmetic.',
        'Sum the squares, the linear term and the constant separately rather than listing.',
        'Calling it arithmetic gives 56, and listing only five terms gives 51.',
        ))

    out.append(mcq(
        "sec-qa-m9-q10", "Arithmetic — Profit & Loss",
        'A shopkeeper sells two articles at Rs 990 each. On the first he gains 10 per cent, and on the second he loses 10 per cent. What is his overall loss percentage on the two sales taken together?',
        ['1%', '2%', 'No loss', '0.5%'], 0,
        'The first cost 990/1.1 = 900 and the second 990/0.9 = 1,100, so the total cost is 2,000 against a total sale of 1,980. The loss is 20 on 2,000, which is 1 per cent.',
        'Equal selling prices with equal percentage gain and loss give a loss of r^2/100 per cent.',
        'Supposing the gain and the loss cancel ignores that each percentage acts on a different cost.',
        ))

    out.append(mcq(
        "sec-qa-m9-q11", "Number System — Factors",
        'The number 1,080 factors as 2^3 x 3^3 x 5. How many of its factors are divisible by 12 but not by 24?',
        ['6', '12', '18', '9'], 0,
        'A factor divisible by 12 needs at least 2^2 and 3^1, leaving 2 choices for the power of 2, 3 for the power of 3 and 2 for the 5, so 12 factors. Those also divisible by 24 need 2^3, leaving 1 x 3 x 2 = 6. The answer is 12 - 6 = 6.',
        'Count the multiples of 12 that divide it, then remove those also divisible by 24.',
        'Counting all 32 factors answers a different question, and 12 counts those divisible by 24 too.',
        ))

    out.append(mcq(
        "sec-qa-m9-q12", "Geometry — Circles",
        'Two circles of radii 8 cm and 3 cm touch each other internally. What is the distance between their centres, and how does it compare with the same two circles touching externally?',
        ['5 cm, which is 6 cm less', '5 cm, which is 11 cm less', '11 cm, which is 6 cm less', '5 cm, which is 3 cm less'], 0,
        'Circles touching internally have their centres a distance equal to the difference of the radii, 8 - 3 = 5 cm. Externally the distance is the sum, 11 cm, so the internal distance is 6 cm less.',
        'Internal contact uses the difference of the radii and external contact their sum.',
        'Taking the sum for internal contact confuses the two cases, and subtracting the radii twice gives 3 cm less.',
        ))

    out.append(mcq(
        "sec-qa-m9-q13", "Algebra — Quadratic Equations",
        'The two roots of x squared minus 5x plus k equals zero differ by 3, and both roots are positive integers. What are the two roots, and what is k?',
        ['4 and 1; k = 4', '3 and 2; k = 6', '5 and 2; k = 10', '4 and 1; k = 5'], 0,
        'Roots summing to 5 and differing by 3 are 4 and 1, and both are positive integers as required. Their product is k = 4, and checking, x^2 - 5x + 4 factors as (x - 1)(x - 4).',
        'The sum and the difference of the roots fix the pair without any discriminant.',
        'Taking the product as the sum gives k = 5, and 3 and 2 sum to 5 but differ by 1, not 3.',
        ))

    out.append(mcq(
        "sec-qa-m9-q14", "Algebra — Sequences & Series",
        'A geometric progression has first term 5 and a positive common ratio. The sum of its first four terms is 200. What is the common ratio, and what is its fifth term?',
        ['3 and 405', '4 and 1,280', '3 and 135', '2 and 80'], 0,
        'The sum of the first four terms is 5(1 + r + r squared + r cubed) = 200, so 1 + r + r squared + r cubed = 40, which holds at r = 3 since 1 + 3 + 9 + 27 = 40. The fifth term is 5 x 81 = 405.',
        'Try the small positive integers in the quartic; r = 3 fits at once and no formula is needed.',
        'Using the sum formula with r = 4 makes the fourth term 320 and the sum 425, not 200.',
        ))

    out.append(mcq(
        "sec-qa-m9-q15", "Algebra — Logarithms",
        'Taking log 2 as 0.3010 and log 3 as 0.4771, what is the value of log 0.024?',
        ['-1.6199', '-1.6189', '0.6199', '-2.6199'], 0,
        '0.024 = 24/1000 = 2^3 x 3/10^3. So log 0.024 = 3(0.3010) + 0.4771 - 3 = 0.9030 + 0.4771 - 3 = -1.6199.',
        'Write the number as a product of 2s, 3s and a power of ten, then apply the log laws.',
        'Dropping the division by 1,000 gives 1.3801, and using two factors of 10 gives -0.6199.',
        ))

    out.append(mcq(
        "sec-qa-m9-q16", "Modern Maths — Permutation & Combination",
        'A five-letter code is to be formed from the eight letters of the word TRIANGLE, with no letter used twice. How many such codes begin with a vowel and end with a consonant, given that TRIANGLE has 3 vowels and 5 consonants?',
        ['1,800', '900', '2,700', '1,260'], 0,
        'There are 3 choices for the vowel in the first place and 5 for the consonant in the last. The three middle places are then filled from the six letters still unused, in 6 x 5 x 4 = 120 ways. The total is 3 x 120 x 5 = 1,800.',
        'Fill the two constrained ends first, then fill the middle from the six letters left.',
        'Letting the last place take any of the other 7 letters overcounts to 2,520, and 8 x 7 x 6 x 5 ignores both constraints.',
        ))

    out.append(mcq(
        "sec-qa-m9-q17", "Modern Maths — Probability",
        'Two different numbers are chosen at random from the numbers 1 to 6. What is the probability that the product of the two numbers is greater than 12?',
        ['1/3', '2/5', '1/2', '4/15'], 0,
        'There are 15 pairs. The products above 12 come from (3,5), (3,6), (4,5), (4,6) and (5,6), which is five pairs, so the probability is 5/15 = 1/3.',
        'List the pairs by their smaller number; only the rows from 3 upwards survive.',
        'Counting (2,6) and (3,4), whose products are exactly 12, gives 7/15; the question says greater than.',
        ))

    out.append(mcq(
        "sec-qa-m9-q18", "Modern Maths — Set Theory",
        'In a class of 60 students, 30 play only cricket and 20 play only hockey. Every student plays at least one of the two games, and no student plays any other game. How many play both cricket and hockey, and how many play hockey in all?',
        ['10 and 30', '10 and 20', '20 and 30', '15 and 25'], 0,
        'Since nobody plays neither, the class splits into three groups: cricket only, hockey only and both. Both is 60 - 30 - 20 = 10. Hockey in all is the hockey-only group plus the overlap, which is 20 + 10 = 30.',
        'Fill the whole class first to get the overlap, then add the overlap to the hockey-only figure for the hockey total.',
        'Reporting 20 as the hockey total counts only those who play hockey alone and drops the ten who play both.',
        ))

    out.append(mcq(
        "sec-qa-m9-q19", "Geometry — Trigonometry",
        'From a point on level ground the angle of elevation of the top of a tower is 30 degrees. After walking 40 metres straight towards the tower the angle of elevation becomes 60 degrees. What is the height of the tower, and how far is he from the tower at the nearer point?',
        ['20 sqrt 3 m and 20 m', '40 sqrt 3 m and 40 m', '20 m and 20 sqrt 3 m', '20 sqrt 3 m and 40 m'], 0,
        'Let the height be h and the nearer distance be x. Then h = x tan 60 = x sqrt 3, and h = (x + 40) tan 30 = (x + 40)/sqrt 3. Equating, 3x = x + 40, so x = 20 and h = 20 sqrt 3 metres.',
        'Both triangles share the height, so write it twice in terms of the horizontal distance and eliminate it.',
        'Taking 40 sin 60 treats the 40 metres as the hypotenuse, and 40 as the nearer distance forgets the walking.',
        ))

    out.append(mcq(
        "sec-qa-m9-q20", "Geometry — Triangles",
        'A triangle has sides of length 13 cm, 14 cm and 15 cm. What is the length of the altitude drawn to the longest side?',
        ['11.2 cm', '12 cm', '13 cm', '14 cm'], 0,
        "The semi-perimeter is 21, so by Heron's formula the area is the square root of 21 x 8 x 7 x 6, which is 84 square cm. With 15 cm as the base, half the base times the altitude equals 84, so the altitude is 168/15 = 11.2 cm.",
        'Find the area once with Heron, then divide twice the area by the chosen base.',
        'Using the 14 cm side as the base gives 12 cm, which is the altitude to a different side.',
        ))

    out.append(mcq(
        "sec-qa-m9-q21", "Geometry — Mensuration",
        'A cylinder of radius 6 cm and height 18 cm is melted down and recast into cones, each of radius 3 cm and height 4 cm. How many cones are obtained, and what is the total curved surface area of one cone in multiples of pi?',
        ['54 and 15 pi', '54 and 12 pi', '36 and 15 pi', '54 and 24 pi'], 0,
        'The cylinder holds pi x 36 x 18 = 648 pi and one cone holds (1/3) pi x 9 x 4 = 12 pi, so 648/12 = 54 cones. The slant height of each cone is the square root of 9 + 16, which is 5, so the curved surface area is pi x 3 x 5 = 15 pi.',
        'Work in multiples of pi so the volumes cancel, then find the slant height before the curved area.',
        'Using the height instead of the slant height in pi r l gives 12 pi.',
        ))

    out.append(mcq(
        "sec-qa-m9-q22", "Geometry — 2D Mensuration",
        'A rectangle has a perimeter of 68 cm and sides in the ratio 12 to 5. What is the length of its diagonal, and what is its area, in square centimetres?',
        ['26 cm and 240', '13 cm and 240', '26 cm and 480', '24 cm and 120'], 0,
        'The sides sum to 34, so with the ratio 12 : 5 they are 34 x 12/17 = 24 and 34 x 5/17 = 10. The diagonal is the square root of 576 plus 100, which is 26 cm, and the area is 24 x 10 = 240 square cm.',
        'Halve the perimeter for the sum of the sides, scale the ratio to that sum, then apply Pythagoras.',
        'Reporting 480 gives twice the area, which comes from using the half-perimeter as a side.',
        ))

    out.append(mcq(
        "sec-qa-m9-q23", "Geometry — Coordinate Geometry",
        'The points A at (3, -2) and B at (-1, 1) are given. What is the length of AB, what is the midpoint of AB, and what is the slope of the line AB?',
        ['5, (1, -1/2) and -3/4', '5, (2, -3) and -3/4', '5, (1, -1/2) and 3/4', '25, (1, -1/2) and -4/3'], 0,
        'The differences are 4 in x and 3 in y, so AB is the square root of 16 plus 9, which is 5. The midpoint averages the coordinates to (1, -1/2), and the slope is the rise over the run, which is 3/(-4) = -3/4.',
        'Three separate readings from the same two points: Pythagoras, averaging and the ratio of differences.',
        'Reporting 25 gives the square of the length, and 3/4 puts the sign of the slope the wrong way round.',
        ))

    out.append(mcq(
        "sec-qa-m9-q24", "Modern Maths — Probability",
        'A wins a game with probability 6/11 and B wins with probability 5/11, and each game is independent of the others. What is the probability that A wins each of the first six games?',
        ['(6/11)^6', '(6/11)^5 x (5/11)', '6 x (6/11)^5 x (5/11)', '(5/11)^6'], 0,
        'The games are fixed in advance, so there is no choice of position and no binomial coefficient: the answer is the product of six independent probabilities, (6/11)^6.',
        'When the positions are fixed, multiply the probabilities and stop.',
        'Multiplying by 6 as though the single loss could fall anywhere answers a different question.',
        ))

    out.append(mcq(
        "sec-qa-m9-q25", "Modern Maths — Counting",
        'From five men and six women a committee of four is to be formed. In how many ways can this be done so that the committee contains at least two women and at least one man?',
        ['250', '265', '150', '115'], 0,
        'At least two women means two, three or four. Exactly two women: C(6,2) x C(5,2) = 15 x 10 = 150. Exactly three: C(6,3) x C(5,1) = 20 x 5 = 100. Four women would leave no man, which the question forbids. The total is 150 + 100 = 250.',
        'Add the cases by number of women, and drop the all-women case because a man is required.',
        'Ignoring the condition that a man is needed adds the all-women committee and gives 265.',
        ))

    out.append(mcq(
        "sec-qa-m9-q26", "Number System — Factors",
        'A number is written as 2^4 x 3^2 x 5, and it equals 720. How many of its factors are divisible by neither 3 nor 5?',
        ['5', '4', '6', '9'], 0,
        'A factor divisible by neither 3 nor 5 uses no 3 and no 5, so it is a power of 2. The exponent of 2 runs from 0 to 4, which gives five factors: 1, 2, 4, 8 and 16.',
        'Set the exponents of the primes to avoid to zero, then count the exponent choices left.',
        'Reading 2^4 as four factors drops the exponent zero, and counting all 30 factors answers a different question.',
        ))

    out.append(mcq(
        "sec-qa-m9-q27", "Arithmetic — Mixtures & Alligation",
        'How many litres of a 40 per cent acid solution must be mixed with 30 litres of a 70 per cent solution so that the resulting mixture is 50 per cent acid, and what is the total volume then?',
        ['60 litres, 90 in all', '30 litres, 60 in all', '90 litres, 120 in all', '45 litres, 75 in all'], 0,
        'The acid already present is 70 per cent of 30, which is 21 litres. Adding x litres at 40 per cent gives 0.4x + 21 of acid in x + 30 litres, and 0.4x + 21 = 0.5(x + 30) gives 0.1x = 6, so x = 60 and the total is 90 litres.',
        'Write the acid in both the parts and the whole, then solve the one linear equation.',
        'Taking the answer as the final volume reports 90 litres of the 40 per cent solution instead of 60.',
        ))

    out.append(mcq(
        "sec-qa-m9-q28", "Algebra — Inequalities",
        'How many positive integers satisfy both x^2 - 5x + 4 < 0 and x^2 - 9x + 18 > 0?',
        ['1', '0', '2', '4'], 0,
        'The first factors as (x - 1)(x - 4) < 0, so 1 < x < 4 and the candidates are 2 and 3. The second factors as (x - 3)(x - 6) > 0, which holds outside 3 and 6, so 3 is excluded. Only 2 satisfies both.',
        'Solve each inequality as an interval, then intersect the two intervals.',
        'Taking the union of the two solution sets keeps 3, which fails the second inequality.',
        ))

    out.append(mcq(
        "sec-qa-m9-q29", "Arithmetic — Ratio & Proportion",
        'The present ages of A and B are in the ratio 4 : 5. Five years ago their ages were in the ratio 3 : 4. What is the present age of B?',
        ['25', '20', '30', '24'], 0,
        'Write the ages as 4k and 5k. Five years ago (4k - 5)/(5k - 5) = 3/4, so 16k - 20 = 15k - 15 and k = 5. B is therefore 25.',
        'Five years ago subtracts 5 from both ages; the resulting ratio gives one linear equation in k.',
        'Reducing the ratio 4 : 5 to 3 : 4 directly ignores that both ages change by the same five years.',
        ))

    out.append(mcq(
        "sec-qa-m9-q30", "Modern Maths — Probability",
        'A bag holds 4 red, 6 green and 4 blue balls. Two are drawn without replacement. What is the probability that they are of the same colour, and which colour contributes the most to that probability?',
        ['27/91, green', '27/91, red', '3/10, blue', '14/45, green'], 0,
        'The same-colour cases are red-red 12/182, green-green 30/182 and blue-blue 12/182, whose total is 54/182 = 27/91. Green contributes 30/182, the largest share, because there are more green balls than either other colour.',
        'Add the three cases over the common denominator 182 and compare their numerators.',
        'Splitting the probability evenly across the three colours ignores that green is the largest group.',
        ))

    return out


# --------------------------------------------------------------------------- #
# Paper 10
# --------------------------------------------------------------------------- #

def build_paper_10():
    """Sectional QA 10 — plant caselet, then 25 standalone at exam-plus level."""
    out = []
    F = PLANT
    good = {k: (v[0] * (100 - v[1])) // 100 for k, v in F.items()}
    value = {k: good[k] * F[k][2] for k in F}
    total = sum(value.values())
    best = max(value, key=value.get)
    worst = min(value, key=value.get)
    passage = plant_passage()

    # ---- the caselet, 1 to 5 -------------------------------------------- #
    defects = {k: F[k][0] - good[k] for k in F}
    out.append(mcq(
        "sec-qa-m10-q01", "Data Interpretation",
        "How many units were defective across the five plants in the month?",
        ["1,605", "1,500", "1,650", "1,705"], 0,
        f"The defective counts are {', '.join(str(defects[k]) for k in F)}, "
        f"which total {sum(defects.values()):,}.",
        "Each plant's defective share is a percentage of its own output, so the "
        "counts differ even where the rates look similar.",
        "Applying one plant's defect rate to the total output gives a different "
        "figure; each plant has its own rate.",
        passage=passage))

    out.append(mcq(
        "sec-qa-m10-q02", "Data Interpretation",
        "By how much does the realisable value of the strongest plant exceed "
        "that of the weakest?",
        [f"{value[best] - value[worst]:,}", f"{value[best]:,}",
         f"{value[worst]:,}", f"{value[best] - value[worst] + 210000:,}"], 0,
        f"{best} makes {good[best]:,} good units at Rs {F[best][2]} each, so "
        f"{value[best]:,}. {worst} makes {good[worst]:,} good units at "
        f"Rs {F[worst][2]}, so {value[worst]:,}. The gap is "
        f"{value[best] - value[worst]:,}.",
        "Value is good units times price: take the defective share off first, "
        "then price what is left.",
        "Plant R produces the most units and Plant S charges the most per unit, "
        "but neither is the most valuable.",
        passage=passage))

    share = round(float(Fraction(value[best], total) * 100))
    out.append(mcq(
        "sec-qa-m10-q03", "Data Interpretation",
        f"What share of the five plants' total realisable value came from {best}?",
        [f"{share}%", f"{share + 5}%", f"{share - 5}%", f"{share + 10}%"], 0,
        f"The total is {total:,} and {best} contributes {value[best]:,}, which "
        f"is {float(Fraction(value[best], total) * 100):.2f} per cent, or "
        f"{share} per cent to the nearest whole number.",
        "The total is a sum of five products; there is no shortcut past "
        "computing them.",
        "The plant with the largest output, R, is also the largest by value "
        "here, which makes the two questions easy to confuse.",
        passage=passage))

    high_defect = [k for k in F if F[k][1] > 3]
    out.append(mcq(
        "sec-qa-m10-q04", "Data Interpretation",
        "Which plants had a defect rate above 3 per cent?",
        ["Q and S", "S only", "P and T", "Q, R and S"], 0,
        f"The rates are {', '.join(f'{k} {F[k][1]}' for k in F)} per cent, so "
        f"{' and '.join(high_defect)} are above 3. Plant R is exactly 3 and is "
        f"not above it.",
        "Read the defect column against the threshold; production and price do "
        "not enter.",
        f"'Above 3' excludes R, which sits exactly at 3.",
        passage=passage))

    new_s = 7500 * 88 // 100
    out.append(mcq(
        "sec-qa-m10-q05", "Data Interpretation",
        f"If {worst}'s defect rate doubled to 12 per cent at the same output "
        "and price, by how many units would its good output fall?",
        [f"{good[worst] - new_s:,}", f"{new_s:,}", f"{good[worst] - new_s + 150:,}",
         f"{good[worst] - new_s + 900:,}"], 0,
        f"{worst} now makes {good[worst]:,} good units. At a 12 per cent defect "
        f"rate it would make 7,500 x 88/100 = {new_s:,}. The fall is "
        f"{good[worst] - new_s:,} units.",
        "The loss is 6 percentage points of 7,500, that is 450 units.",
        "Computing the new good output answers what the plant would make, not "
        "how much it would lose.",
        passage=passage))

    # ---- the 25 standalone items ---------------------------------------- #
    out.append(mcq(
        "sec-qa-m10-q06", "Algebra — Sequences & Series",
        'The eighth term of an arithmetic progression is 37 and its twelfth term is 57. What is the sum of the first twenty terms of the progression?',
        ['990', '1,390', '1,090', '890'], 0,
        'The eighth term is a + 7d = 37 and the twelfth is a + 11d = 57. Subtracting, 4d = 20 so d = 5, and then a = 37 - 35 = 2. The twentieth term is 2 + 19 x 5 = 97, so the twenty-term sum is 10(2 + 97) = 990.',
        'Two terms a known number of places apart fix the common difference at once; the first term then follows.',
        'Taking 37 as the first term and summing twenty terms from there gives 1,390.',
        ))

    out.append(mcq(
        "sec-qa-m10-q07", "Algebra — Sequences & Series",
        'The third term of a geometric progression is 12 and its sixth term is 96. What is the sum of its first seven terms, all of which are positive?',
        ['381', '189', '765', '192'], 0,
        'The sixth term divided by the third is r^3 = 8, so r = 2, and the first term is 12/4 = 3. The seven terms are 3, 6, 12, 24, 48, 96 and 192, which sum to 381.',
        'The ratio of two terms three places apart is the cube of the common ratio.',
        'Reading r as 8 from the term ratio gives a first term of 12/64 and a sum that is not a whole number.',
        ))

    out.append(mcq(
        "sec-qa-m10-q08", "Algebra — Linear Equations",
        'The pair of equations 3x + 4y = 29 and 2x + 3y = 21 has a unique solution. What is the value of x + y?',
        ['8', '10', '6', '12'], 0,
        'Solving, x = 3 and y = 5, since 3(3) + 4(5) = 29 and 2(3) + 3(5) = 21. The sum is 8.',
        'Subtracting one equation from the other gives x + y = 8 without finding either variable alone.',
        'Adding the equations gives 5x + 7y = 50, which does not isolate the sum.',
        ))

    out.append(mcq(
        "sec-qa-m10-q09", "Algebra — Identities",
        'Two numbers a and b are such that their sum is 10 and their product is 21. What is the value of a squared plus b squared?',
        ['58', '79', '100', '121'], 0,
        'a^2 + b^2 is (a + b)^2 - 2ab, which is 100 - 42 = 58.',
        'The square of the sum overcounts the product by exactly twice the product.',
        'Subtracting the product rather than twice the product gives 79, and squaring the sum alone gives 100.',
        ))

    out.append(mcq(
        "sec-qa-m10-q10", "Algebra — Logarithms",
        'If the logarithm of 4 to the base 3 equals a, what is the logarithm of 64 to the base 3, expressed in terms of a?',
        ['3a', 'a^3', '4a', 'a/3'], 0,
        'Since 64 is 4 cubed, its logarithm is three times the logarithm of 4, which is 3a.',
        'A power inside the logarithm becomes a multiplier outside it.',
        'Reading 4^3 as a^3 confuses the value with its logarithm, and 4a multiplies by the base number instead of by the power.',
        ))

    out.append(mcq(
        "sec-qa-m10-q11", "Arithmetic — Ratio & Proportion",
        'A bag holds red and blue marbles in the ratio 3 to 5. If 20 per cent of the red marbles and 40 per cent of the blue marbles are taken out, what is the ratio of red to blue marbles that remains?',
        ['4 : 5', '1 : 2', '3 : 5', '2 : 3'], 0,
        'Take the bag to hold 300 red and 500 blue. Taking out 20 per cent of the reds leaves 240, and 40 per cent of the blues leaves 300. The remaining ratio is 240 : 300, which is 4 : 5.',
        'Put actual counts on the ratio, because only the proportions matter and the numbers make the removal easy.',
        'Applying one percentage to both colours leaves the ratio at 3 : 5; the two percentages differ.',
        ))

    out.append(mcq(
        "sec-qa-m10-q12", "Algebra — Quadratic Equations",
        'The roots of x squared plus kx plus 12 equals zero differ by 1, and k is negative. What is the value of k?',
        ['-7', '7', '-12', '-1'], 0,
        'If the roots are r and r + 1, then their sum -k equals 2r + 1 and their product 12 equals r(r + 1). Solving r(r + 1) = 12 gives r = 3 or r = -4. The first gives sum 7 and k = -7, the second sum -7 and k = 7. Since k is negative, k = -7.',
        'The product fixes the pair of roots, and the sign of k settles which pair it is.',
        'Ignoring the condition that k is negative picks the other root pair and gives k = 7.',
        ))

    out.append(mcq(
        "sec-qa-m10-q13", "Algebra — Functions & Graphs",
        'The function f is defined by f of x equals 3x minus 2. What is f of f of x, and what is its value at x = 2?',
        ['9x - 8 and 10', '9x - 2 and 16', '6x - 4 and 8', '9x - 8 and 4'], 0,
        'Applying f twice gives 3(3x - 2) - 2, which is 9x - 8. At x = 2 that is 16 - 8 = 10, which agrees with f(2) = 4 and f(4) = 10.',
        'Compose symbolically first, then substitute; the two orders of work agree.',
        'Writing 9x - 2 forgets the second subtraction, and 6x - 4 doubles the coefficient instead of composing.',
        ))

    out.append(mcq(
        "sec-qa-m10-q14", "Arithmetic — Time, Speed & Distance",
        'A man walking at 5 km an hour covers a certain distance in 25 minutes. How long would he take to cover the same distance if he walked at 8 km an hour?',
        ['125/8 minutes', '12 minutes', '16 minutes', '18 minutes'], 0,
        'At 5 km an hour for 25 minutes he covers 5 x 25/60 = 25/12 km. At 8 km an hour that takes (25/12)/8 hours, which is 25/96 hours or 125/8 minutes.',
        'The distance is the same, so the two times are in the inverse ratio of the two speeds.',
        'Scaling 25 minutes by 8/5 instead of by 5/8 gives 40 minutes; the shorter time belongs with the higher speed.',
        ))

    out.append(mcq(
        "sec-qa-m10-q15", "Algebra — Inequalities",
        'How many integers satisfy both x squared minus 6x plus 8 less than zero and x squared minus 7x plus 10 less than zero?',
        ['One', 'Two', 'Three', 'None'], 0,
        'The first factors as (x - 2)(x - 4), negative strictly between 2 and 4. The second factors as (x - 2)(x - 5), negative strictly between 2 and 5. The overlap is 2 < x < 4, and the only integer there is 3, so exactly one integer satisfies both.',
        'Solve each inequality as an interval, then take the overlap of the two intervals.',
        'Counting 2 as a solution because both expressions vanish there gives a count that includes an excluded endpoint.',
        ))

    out.append(mcq(
        "sec-qa-m10-q16", "Modern Maths — Probability",
        'Two cards are drawn at random and without replacement from a standard pack of 52. Given that the first card is a king, what is the probability that the second card is also a king?',
        ['3/51', '4/51', '1/13', '3/52'], 0,
        'The first card being a king removes one king and one card from the pack, so 3 of the remaining 51 cards are kings. The probability is 3/51, which is 1/17.',
        'The draw is without replacement, so both the favourable count and the total fall by one.',
        'Leaving the denominator at 52 gives 3/52, which is the answer with replacement.',
        ))

    out.append(mcq(
        "sec-qa-m10-q17", "Modern Maths — Permutation & Combination",
        'How many distinct arrangements are there of the five letters of the word LEVEL, which has L twice and E twice?',
        ['30', '120', '60', '20'], 0,
        'Five letters with L twice and E twice give 5!/(2! x 2!) = 120/4 = 30 distinct arrangements.',
        'Divide the total arrangements by the repeat of each repeated letter.',
        'Dividing once for L only gives 60, which still counts the two Es as different.',
        ))

    out.append(mcq(
        "sec-qa-m10-q18", "Geometry — Triangles",
        'A triangle has its sides in the ratio 3 to 4 to 5 and its perimeter is 84 cm. What is its area in square centimetres?',
        ['294', '336', '420', '252'], 0,
        'The ratio parts total 12, so one part is 7 cm and the sides are 21, 28 and 35 cm. A 3 : 4 : 5 triangle is right-angled, so its area is half the product of the two shorter sides, 21 x 28/2 = 294.',
        "A triangle in the ratio 3 : 4 : 5 is right-angled, so no Heron's formula is needed.",
        'Taking 28 and 35 as the legs, or forgetting the half, gives 490 or 420.',
        ))

    out.append(mcq(
        "sec-qa-m10-q19", "Geometry — Trigonometry",
        'Angles A and B are acute, with tan A equal to 3/4 and tan B equal to 5/12. What is the value of tan of the sum of A and B?',
        ['56/33', '33/56', '1', '8/9'], 0,
        'tan(A + B) is (tan A + tan B)/(1 - tan A tan B), which is (9/12 + 5/12)/(1 - 15/48) = (14/12)/(33/48) = 56/33.',
        'Put both tangents over 12 first, so the numerator is 14/12 and the arithmetic stays exact.',
        'Adding the two tangents and stopping at 7/6 ignores the denominator of the formula.',
        ))

    out.append(mcq(
        "sec-qa-m10-q20", "Geometry — Circles",
        'A triangle has sides of length 13 cm, 14 cm and 15 cm. Its area, inradius and circumradius are all determined by these three lengths. What is the ratio of the circumradius to the inradius?',
        ['65/32', '65/16', '65/8', '4/65'], 0,
        "By Heron's formula the area is 84 square cm and the semi-perimeter is 21, so the inradius is 84/21 = 4 cm. The circumradius is the product of the three sides over four times the area, which is 2,730/336 = 65/8 cm. The ratio is (65/8) divided by 4, which is 65/32.",
        'Once the area and the semi-perimeter are in hand, one formula gives each radius and the ratio follows.',
        'Dividing the area by the perimeter instead of the semi-perimeter halves the inradius and doubles the ratio.',
        ))

    out.append(mcq(
        "sec-qa-m10-q21", "Geometry — 2D Mensuration",
        'A rectangle is 4 cm longer than it is wide, and its perimeter is 40 cm. What is the area of the rectangle in square centimetres, and how much less is that than the area of a square with the same perimeter?',
        ['96 and 4', '96 and 0', '100 and 4', '84 and 16'], 0,
        'The sides are w and w + 4, so 2(2w + 4) = 40 and w = 8. The sides are 8 and 12, giving an area of 96. A square with perimeter 40 has side 10 and area 100, so the rectangle is 4 square cm smaller.',
        'Halve the perimeter for the sum of the sides, then compare with the square of the same perimeter.',
        "Taking the square's 100 as the rectangle's area gives no difference, and 84 comes from subtracting 4 from each side.",
        ))

    out.append(mcq(
        "sec-qa-m10-q22", "Number System — Factors",
        'What is the sum of all the factors of 72, including 72 itself?',
        ['195', '90', '144', '216'], 0,
        '72 is 2^3 x 3^2, so the sum of its factors is (1 + 2 + 4 + 8)(1 + 3 + 9), which is 15 x 13 = 195.',
        'The sum of the factors is the product of one geometric series for each prime.',
        'Adding only the proper factors gives 123, and counting the factors instead of summing them gives 12.',
        ))

    out.append(mcq(
        "sec-qa-m10-q23", "Number System — Unit Digits",
        'What is the units digit of 13 raised to the power 47?',
        ['7', '3', '9', '1'], 0,
        'The units digit of 13^47 is that of 3^47. The units digits of the powers of 3 run 3, 9, 7, 1 with period 4, and 47 leaves 3, so the digit is the third in that cycle, which is 7.',
        'Drop the tens digit before starting; only the 3 can affect the units digit.',
        'Reading 47 modulo 10 gives 3^7, which also ends in 7 here but for the wrong reason.',
        ))

    out.append(mcq(
        "sec-qa-m10-q24", "Modern Maths — Probability",
        "In a game A wins a round with probability 1/2, B wins with probability 1/4, and with the rest the round is a draw and is replayed. Rounds are independent. What are the probability that A eventually wins, the probability that A wins conditional on the game ending in someone's win, and the probability that the game is decided within the first 3 rounds?",
        ['2/3, 2/3, 63/64', '1/2, 2/3, 63/64', '2/3, 1/2, 63/64', '2/3, 2/3, 15/16'], 0,
        "The draw probability is 1/4, so A eventually wins with (1/2)/(1 - 1/4) = 2/3. Conditional on a decisive round, A's share is (1/2)/(1/2 + 1/4) = 2/3. The game is decided within 3 rounds unless all 3 are draws, so that probability is 1 - (1/4)^3 = 63/64.",
        'Use the geometric series for eventual wins, normalize by the total decisive probability for the conditional part, and use the complement of three consecutive draws for the final part.',
        'The first-round probability 1/2 is not the eventual probability, and 15/16 subtracts only two consecutive draws.'
        ))

    out.append(mcq(
        "sec-qa-m10-q25", "Modern Maths — Counting",
        'A polygon has 54 diagonals. How many sides does it have, and how many diagonals would a polygon with two more sides have?',
        ['12 sides; 77 diagonals', '12 sides; 65 diagonals', '9 sides; 44 diagonals', '14 sides; 77 diagonals'], 0,
        'A polygon with n sides has C(n,2) - n diagonals, which is n(n - 3)/2. Setting this equal to 54 gives n(n - 3) = 108, and n = 12 works since 12 x 9 = 108. A polygon with 14 sides has 14 x 11/2 = 77 diagonals.',
        'Solve n(n - 3)/2 = 54 by trying the nearby integers; the product 108 pins n at once.',
        'Reading n(n - 3) = 54 gives no integer, and using n = 14 for 54 diagonals starts from the wrong polygon.',
        ))

    out.append(mcq(
        "sec-qa-m10-q26", "Modern Maths — Permutation & Combination",
        'How many ways are there to choose four letters from the seven in the word ALGEBRA, which has 7 letters of 6 distinct kinds because A appears twice?',
        ['25', '35', '15', '30'], 0,
        'Choosing four different letters means choosing four of the six distinct kinds: C(6,4) = 15. Choosing both As leaves two places to fill from the other five letters, which is C(5,2) = 10. The total is 25.',
        'Split by whether the repeated letter is used; three As are not available.',
        'Counting C(7,4) = 35 treats the two As as different letters.',
        ))

    out.append(mcq(
        "sec-qa-m10-q27", "Geometry — Circles",
        'From a point 13 cm from the centre of a circle of radius 5 cm, a tangent is drawn to the circle. What is the length of the tangent, and what is the angle between the tangent and the radius at the point of contact?',
        ['12 cm and 90 degrees', '12 cm and 45 degrees', '8 cm and 90 degrees', '18 cm and 90 degrees'], 0,
        'The radius to the point of contact is perpendicular to the tangent, so the triangle has the hypotenuse 13, one leg 5 and the other leg the tangent. Its length is the square root of 169 - 25, which is 12 cm, and the angle at the point of contact is 90 degrees.',
        'A tangent meets the radius at right angles, so Pythagoras applies with the centre-to-point distance as the hypotenuse.',
        'Taking 13 - 5 = 8 subtracts the radii instead of working in the right triangle.',
        ))

    out.append(mcq(
        "sec-qa-m10-q28", "Arithmetic — Ratio & Proportion",
        'A sum of money is divided between P and Q in the ratio 3 to 5. If P receives Rs 1,200 less than Q, what is the total sum of money?',
        ['4,800', '4,000', '5,400', '3,600'], 0,
        'The two shares differ by two parts of the ratio, and those two parts are Rs 1,200, so one part is Rs 600. The total is eight parts, which is Rs 4,800.',
        'The difference in the ratio equals the difference in rupees; scale from one part.',
        'Taking Rs 1,200 as one part makes the total Rs 9,600, double the truth.',
        ))

    out.append(mcq(
        "sec-qa-m10-q29", "Geometry — Coordinate Geometry",
        'A triangle has vertices at (0, 0), (5, 0) and (0, 4). What is its area, and what is the area of the triangle formed by its three midpoints?',
        ['10 and 2.5', '10 and 5', '20 and 5', '9 and 2.25'], 0,
        'The legs of 5 and 4 are perpendicular, so the area is half their product, 10. The midpoint triangle has a quarter of the area of the original, so it is 2.5.',
        'The midpoint triangle always has one quarter of the original area, whatever its shape.',
        'Using the full product 20 gives twice the area, and halving once more for the midpoint triangle is the same mistake.',
        ))

    out.append(mcq(
        "sec-qa-m10-q30", "Modern Maths — Set Theory",
        'In a survey of 500 people, 250 own a car but not a bike, 100 own a bike but not a car, and 100 own neither. How many own both a car and a bike?',
        ['50', '100', '150', '75'], 0,
        'The number owning at least one is 500 - 100 = 400. The two exclusive groups account for 250 + 100 = 350 of them, so the overlap is 400 - 350 = 50.',
        'The three exclusive groups leave the rest of the population as the overlap.',
        'Forgetting to take the neither group off the 500 first gives 100 as the overlap.',
        ))

    return out


PAPERS[9] = build_paper_9
PAPERS[10] = build_paper_10
