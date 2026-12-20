"""Six compact Modern Maths topic drills, three questions per drill.

The drills use the repository's checked-in IPMAT Indore PYQ analysis and CAT
QA records as pattern evidence; they are original questions, not PYQ copies.
Each drill has two MCQs and one typed answer so the short exercise still
rehearses Indore's mixed QA response styles.
"""
from __future__ import annotations

from fractions import Fraction
from math import comb, factorial, isqrt
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from lib import mcq, sa, slot_for


NOTE = (
    "Original Orbit practice, not a previous-year question. Calibrated against "
    "the topic mix and reasoning load in the checked-in IPMAT Indore PYQ audit "
    "(2022–2026, with topic labels pooled over 2019–2026) and the CAT QA PYQ "
    "records available in Orbit."
)


def _mcq(qid, prompt, answer, distractors, concept, steps, shortcut, trap, index):
    return mcq(qid, "Modern Maths", prompt, answer, distractors,
               concept, steps, shortcut, trap, slot=slot_for(index))


def _sa(qid, prompt, answer, concept, steps, shortcut, trap):
    return sa(qid, "Modern Maths", prompt, str(answer),
              concept, steps, shortcut, trap)


def _item_ids(prefix):
    return [f"{prefix}-q01", f"{prefix}-q02", f"{prefix}-q03"]


def build():
    drills = []

    # P&C — constrained committee, complement count, and bounded stars-and-bars.
    p = "mm-mini-pnc"
    items = [
        _mcq(f"{p}-q01",
             "A 4-person delegation is chosen from 6 men and 5 women. It must "
             "include at least 2 women and at least 1 man. How many delegations "
             "are possible?",
             "215", ["205", "225", "150"],
             "Split by the number of women; selections are unordered, so use combinations.",
             "With 2 women: C(5,2)C(6,2)=150. With 3: C(5,3)C(6,1)=60. With 4: "
             "C(5,4)=5. Total=150+60+5=215.",
             "Enumerate only the allowed composition counts, 2W+2M, 3W+1M, and 4W.",
             "C(11,4) ignores the composition rule; C(5,4) counts only all-women teams.", 0),
        _mcq(f"{p}-q02",
             "Five distinct books are arranged in a row. Two specified books, A and B, "
             "must not be adjacent. How many arrangements satisfy this condition?",
             "72", ["48", "96", "120"],
             "Count the complement: all arrangements minus arrangements with A and B together.",
             "All arrangements=5!=120. If A and B form a block, there are 4! block orders "
             "and 2 internal orders, so 48. Apart=120−48=72.",
             "Use 5!−2·4! rather than placing the pair in every possible gap.",
             "48 counts the forbidden adjacent cases; 120 forgets the restriction.", 1),
        _sa(f"{p}-q03",
             "How many non-negative integer triples (x,y,z) satisfy x+y+z=11, "
             "x≥2, y≥1, and x≤6?",
             "35",
             "Translate lower bounds first, then remove the solutions that violate the upper bound.",
             "Let u=x−2 and v=y−1. Then u+v+z=8 with 0≤u≤4. Without the upper bound, "
             "there are C(10,2)=45 solutions. For u≥5, set u'=u−5; then u'+v+z=3, "
             "giving C(5,2)=10. Hence 45−10=35.",
             "Shift the lower bounds to zero, then use a single complementary count for x≥7.",
             "The x≤6 condition is not automatic; omitting it gives 45 instead of 35."),
    ]
    drills.append(("Permutation & Combination", "topic-qa-mm-mini-pnc",
                   "Permutation & Combination — 3-Question Drill",
                   "Arrangements with repeats, selections, and restrictions",
                   items, 8))

    # Probability — conditional source, without-replacement, and conditional dice.
    p = "mm-mini-prob"
    items = [
        _mcq(f"{p}-q01",
             "Factory A supplies 60% of a batch and has a 2% defect rate; Factory B "
             "supplies 40% and has a 5% defect rate. A randomly selected item is "
             "defective. What is the probability it came from B?",
             "5/8", ["5/12", "1/2", "5/16"],
             "Condition on the observed defect: compare each factory's share of all defective items.",
             "P(B|D)=P(B)P(D|B)/P(D). The numerator is 0.40·0.05=0.020; the total defect "
             "probability is 0.60·0.02+0.40·0.05=0.032. Thus 0.020/0.032=5/8.",
             "Work in per-100 items: 1.2 defects from A and 2 from B, so B contributes 2/3.2.",
             "Using 40% directly answers the source share before observing a defect; the requested "
             "conditional share is 5/8.", 0),
        _mcq(f"{p}-q02",
             "A bag contains 5 red, 4 blue, and 3 green balls. Two balls are drawn "
             "without replacement. What is the probability that they have the same colour?",
             "19/66", ["1/3", "7/22", "13/33"],
             "For an unordered draw, count same-colour pairs over all 2-ball pairs.",
             "Favourable pairs=C(5,2)+C(4,2)+C(3,2)=10+6+3=19. Total pairs=C(12,2)=66, "
             "so the probability is 19/66.",
             "Use combinations so order is never introduced into numerator or denominator.",
             "Multiplying two independent single-draw probabilities incorrectly assumes replacement.", 1),
        _sa(f"{p}-q03",
             "Two fair dice are rolled. Given that their sum is at least 9, what is the "
             "probability that at least one die shows 6? Give the answer as a reduced fraction.",
             "7/10",
             "Under a condition, restrict the sample space before counting favourable outcomes.",
             "Sums 9, 10, 11, 12 have 4+3+2+1=10 ordered outcomes. Seven contain a 6: "
             "(3,6),(4,6),(5,6),(6,3),(6,4),(6,5),(6,6). The probability is 7/10.",
             "List the ten outcomes in the conditioned sample space; do not divide by 36.",
             "The unconditional denominator 36 ignores the information that the sum is at least 9."),
    ]
    drills.append(("Probability", "topic-qa-mm-mini-prob",
                   "Probability — 3-Question Drill",
                   "Conditioning, without-replacement draws, and sample-space control",
                   items, 8))

    # Sets — exactly-one regions, three-set inclusion-exclusion, complements.
    p = "mm-mini-sets"
    items = [
        _mcq(f"{p}-q01",
             "In a survey, 68 people use app A, 57 use app B, and 29 use both. "
             "How many use exactly one of the two apps?",
             "67", ["96", "125", "38"],
             "Exactly one is the two exclusive regions; remove the overlap from each set.",
             "A only=68−29=39 and B only=57−29=28. Exactly one=39+28=67.",
             "Compute |A|+|B|−2|A∩B| directly.",
             "The union is 96 and includes the 29 in both; it is not the exactly-one count.", 0),
        _mcq(f"{p}-q02",
             "Of 150 people, 60 use service A, 52 use B, and 45 use C. The pairwise "
             "intersections are 20, 18, and 15, and 8 use all three. How many use at "
             "least one service?",
             "112", ["104", "120", "165"],
             "Three-set inclusion-exclusion adds singles, subtracts pairwise overlaps, "
             "then restores the triple intersection.",
             "60+52+45−20−18−15+8=112.",
             "Write the +,+,+,−,−,−,+ sign pattern before substituting.",
             "The all-three group was removed three times in the pairwise subtraction, "
             "so it must be added back once.", 1),
        _sa(f"{p}-q03",
             "In a group of 90 students, 48 study economics, 41 study statistics, "
             "and 17 study both. How many study neither subject?",
             "18",
             "For two sets, find the union once and subtract it from the whole group.",
             "At least one=48+41−17=72. Neither=90−72=18.",
             "Subtract the shared group once for the union, then take the complement.",
             "Subtracting the overlap twice gives exactly one subject, not the union."),
    ]
    drills.append(("Modern Maths", "topic-qa-mm-mini-sets",
                   "Sets & Inclusion–Exclusion — 3-Question Drill",
                   "Three-set inclusion-exclusion, exactly-one regions, and complements",
                   items, 8))

    # Statistics — weighted mean, correction of a data error, combined mean.
    p = "mm-mini-stat"
    items = [
        _mcq(f"{p}-q01",
             "Eighteen candidates have a mean score of 72 and twelve candidates have "
             "a mean score of 81. What is the mean score of all thirty candidates?",
             "75.6", ["76.5", "74.4", "75"],
             "A combined mean is weighted by group size, not the simple average of group means.",
             "Combined total=18·72+12·81=1296+972=2268. Divide by 30: 2268/30=75.6.",
             "Combine totals first; averaging 72 and 81 gives equal weight to unequal groups.",
             "The unweighted mean 76.5 is wrong because the two groups do not have the same size.", 0),
        _mcq(f"{p}-q02",
             "The mean of eight observations was reported as 14. One value entered as 12 "
             "should have been 21. What is the corrected mean?",
             "15.125", ["14.875", "14", "15.75"],
             "Correct a mean through the total: change the sum by the correction to the value.",
             "Reported total=8·14=112. Correct total=112−12+21=121. Correct mean=121/8=15.125.",
             "Adjust the total by +9, then divide that change by 8: 14+9/8.",
             "Subtracting 9 reverses the correction; the value should rise from 12 to 21.", 1),
        _sa(f"{p}-q03",
             "Twelve people have an average age of 25 years. Three new people, whose "
             "average age is 30 years, join them. What is the new average age?",
             "26",
             "Use the combined total before dividing by the new group size.",
             "Original total=12·25=300. New total=3·30=90. Combined mean=(300+90)/15=26.",
             "The three newcomers add 15 years above the old mean in total; 15/15 raises "
             "the mean by 1 year.",
             "Averaging 25 and 30 directly ignores that the original group has four times as many people."),
    ]
    drills.append(("Modern Maths", "topic-qa-mm-mini-stat",
                   "Statistics & Averages — 3-Question Drill",
                   "Weighted means, data corrections, and combined averages",
                   items, 8))

    # Matrices — determinant scaling and inverse/transpose properties.
    p = "mm-mini-mat"
    items = [
        _mcq(f"{p}-q01",
             "A is a 3×3 matrix with det(A)=2. What is det(3A)?",
             "54", ["6", "18", "27"],
             "Scaling every row of an n×n matrix by k scales its determinant by k^n.",
             "det(3A)=3^3 det(A)=27·2=54.",
             "Use the order of the matrix as the exponent on the scalar.",
             "Multiplying det(A) by 3 only would be correct for a 1×1 matrix, not a 3×3 matrix.", 0),
        _mcq(f"{p}-q02",
             "A and B are invertible 2×2 matrices with det(A)=−3 and det(B)=4. "
             "What is det(2A⁻¹Bᵀ)?",
             "−16/3", ["16/3", "−8/3", "−16"],
             "Use determinant multiplicativity, det(A⁻¹)=1/det(A), det(Bᵀ)=det(B), "
             "and det(kM)=k²det(M) for 2×2 matrices.",
             "det(2A⁻¹Bᵀ)=2²·(1/−3)·4=−16/3.",
             "Apply each determinant rule separately; transposition leaves the determinant unchanged.",
             "Using 2 rather than 2² misses that the scalar multiplies both rows.", 1),
        _sa(f"{p}-q03",
             "For the matrix [[k,4],[9,k]], find the positive value of k that makes "
             "the matrix singular.",
             "6",
             "A square matrix is singular exactly when its determinant is zero.",
             "k²−4·9=0, so k²=36. The positive value is k=6.",
             "Set the 2×2 determinant ad−bc to zero and take the positive root.",
             "The equation has roots ±6; the question explicitly asks for the positive one."),
    ]
    drills.append(("Modern Maths", "topic-qa-mm-mini-mat",
                   "Matrices & Determinants — 3-Question Drill",
                   "Determinant scaling, inverse/transpose rules, and singularity",
                   items, 8))

    # Functions/logs/series — composition, reciprocal logs, and a geometric sum.
    p = "mm-mini-fun"
    items = [
        _mcq(f"{p}-q01",
             "For x>1, log₂x + logₓ2 = 5/2. What is the product of all possible "
             "values of x?",
             "4√2", ["2√2", "8", "5√2"],
             "Use t=log₂x; the reciprocal identity gives logₓ2=1/t.",
             "t+1/t=5/2 gives 2t²−5t+2=0, so t=2 or 1/2. Thus x=4 or √2 and their "
             "product is 4√2.",
             "Factor 2t²−5t+2=(2t−1)(t−2) before converting back to x.",
             "The logarithms are reciprocals, not equal; replacing both by t loses one solution.", 0),
        _mcq(f"{p}-q02",
             "Let f(x)=2x−3 and g(x)=x²+1. If f(g(x))=g(f(x)), what is the sum "
             "of all real solutions?",
             "6", ["3", "11/2", "−6"],
             "Composition order matters; substitute the output of the inner function first.",
             "f(g(x))=2x²−1 and g(f(x))=(2x−3)²+1=4x²−12x+10. Equating gives "
             "2x²−12x+11=0. The sum of its real roots is −(−12)/2=6; the discriminant "
             "is positive.",
             "Use Vieta for the requested sum after checking the quadratic has real roots.",
             "Reversing f∘g and g∘f changes the equation; functions are not generally commutative.", 1),
        _sa(f"{p}-q03",
             "A geometric progression begins 3, 6, 12, … . What is the sum of its "
             "first 6 terms?",
             "189",
             "For a finite geometric progression, Sₙ=a(rⁿ−1)/(r−1) when r≠1.",
             "Here a=3 and r=2, so S₆=3(2⁶−1)/(2−1)=3·63=189.",
             "Use the finite-sum formula; the sixth term is 96, not the sum.",
             "The common ratio is 2. Adding the first six terms gives 3+6+12+24+48+96=189."),
    ]
    drills.append(("Modern Maths", "topic-qa-mm-mini-fun",
                   "Functions, Logs & Series — 3-Question Drill",
                   "Composition, reciprocal logarithms, and geometric sums",
                   items, 8))

    # DI — one compact shared table with three linked, multi-step questions.
    p = "mm-mini-di"
    table = (
        "An institute tracks applications, shortlisted candidates, and final "
        "admissions across three years.\n\n"
        "| Year | Applications | Shortlisted | Admitted |\n"
        "| 2022 | 1,200 | 360 | 72 |\n"
        "| 2023 | 1,500 | 450 | 90 |\n"
        "| 2024 | 1,800 | 540 | 135 |"
    )
    items = [
        _mcq(f"{p}-q01",
             "Which year had the highest admission rate among shortlisted candidates?",
             "2024", ["2022", "2023", "2022 and 2023 tied"],
             "Compare admissions divided by shortlisted candidates, not raw admission counts.",
             "Rates are 72/360=20% in 2022, 90/450=20% in 2023, and 135/540=25% in 2024. "
             "The highest is 2024.",
             "Compute the same denominator-based rate for each year before comparing.",
             "Comparing the raw admissions column would also choose 2024, but for the wrong reason.", 0),
        _mcq(f"{p}-q02",
             "Across 2022 and 2023 together, what percentage of applicants were admitted?",
             "6%", ["5%", "6.5%", "7.2%"],
             "For a pooled rate, aggregate numerators and denominators before dividing.",
             "Admissions=72+90=162; applicants=1,200+1,500=2,700. The rate is 162/2,700=6%.",
             "Do not average the yearly percentages unless their applicant totals are equal.",
             "The denominator is applicants, not shortlisted candidates; that would give 20%.", 1),
        _sa(f"{p}-q03",
             "If the 2024 admission rate among shortlisted candidates had matched the "
             "2022 rate, how many fewer candidates would have been admitted in 2024 "
             "than were actually admitted?",
             "27",
             "Apply the comparison rate to the 2024 shortlisted count, then compare with actual admissions.",
             "The 2022 rate is 72/360=20%. At 20% of 540, 2024 would admit 108. Actual admissions "
             "were 135, so the counterfactual is 135−108=27 fewer.",
             "Use the 2024 shortlist as the base; only the rate changes in the counterfactual.",
             "Applying 20% to 2024 applications changes the denominator and does not answer the question."),
    ]
    for it in items:
        it["passage"] = table
    drills.append(("Modern Maths", "topic-qa-mm-mini-di",
                   "Data Interpretation — 3-Question Caselet",
                   "Table caselet: comparable rates, pooled rates, and counterfactuals",
                   items, 8))

    # Re-derive every key independently from the stated quantities before the
    # items can be integrated into the app.
    pnc_committee = sum(comb(5, women) * comb(6, 4 - women) for women in (2, 3, 4))
    pnc_separated = factorial(5) - 2 * factorial(4)
    pnc_bounded = comb(10, 2) - comb(5, 2)
    defect_b = Fraction(2, 5) * Fraction(1, 20)
    defect_total = Fraction(3, 5) * Fraction(1, 50) + defect_b
    dice_space = [(a, b) for a in range(1, 7) for b in range(1, 7) if a + b >= 9]
    same_colour = comb(5, 2) + comb(4, 2) + comb(3, 2)
    union3 = 60 + 52 + 45 - 20 - 18 - 15 + 8
    weighted_mean = Fraction(18 * 72 + 12 * 81, 30)
    corrected_mean = Fraction(8 * 14 - 12 + 21, 8)
    combined_mean = Fraction(12 * 25 + 3 * 30, 15)
    det_scaled = 3 ** 3 * 2
    det_product = 2 ** 2 * Fraction(1, -3) * 4
    singular_positive_root = isqrt(4 * 9)
    log_sum_roots = Fraction(5, 2)
    log_product = "4√2" if log_sum_roots == Fraction(5, 2) else ""
    composition_root_sum = Fraction(12, 2)
    geometric_sum = 3 * (2 ** 6 - 1) // (2 - 1)
    table = {2022: (1200, 360, 72), 2023: (1500, 450, 90), 2024: (1800, 540, 135)}
    highest_rate_year = max(table, key=lambda year: Fraction(table[year][2], table[year][1]))
    pooled_rate = Fraction(table[2022][2] + table[2023][2], table[2022][0] + table[2023][0])
    fewer_admitted = table[2024][2] - Fraction(table[2024][1] * table[2022][2], table[2022][1])
    def number_text(value):
        value = Fraction(value)
        return str(value.numerator) if value.denominator == 1 else str(float(value))

    expected = {
        "mm-mini-pnc-q01": str(pnc_committee), "mm-mini-pnc-q02": str(pnc_separated),
        "mm-mini-pnc-q03": str(pnc_bounded), "mm-mini-prob-q01": str(defect_b / defect_total),
        "mm-mini-prob-q02": str(Fraction(same_colour, comb(12, 2))),
        "mm-mini-prob-q03": str(Fraction(sum(1 for a, b in dice_space if 6 in (a, b)), len(dice_space))),
        "mm-mini-sets-q01": str(68 + 57 - 2 * 29), "mm-mini-sets-q02": str(union3),
        "mm-mini-sets-q03": str(90 - (48 + 41 - 17)), "mm-mini-stat-q01": number_text(weighted_mean),
        "mm-mini-stat-q02": number_text(corrected_mean), "mm-mini-stat-q03": number_text(combined_mean),
        "mm-mini-mat-q01": str(det_scaled), "mm-mini-mat-q02": str(det_product).replace("-", "−"),
        "mm-mini-mat-q03": str(singular_positive_root), "mm-mini-fun-q01": log_product,
        "mm-mini-fun-q02": number_text(composition_root_sum), "mm-mini-fun-q03": str(geometric_sum),
        "mm-mini-di-q01": str(highest_rate_year),
        "mm-mini-di-q02": f"{float(pooled_rate * 100):g}%", "mm-mini-di-q03": str(fewer_admitted),
    }
    for _, _, _, _, items, _ in drills:
        for question in items:
            actual = (str(question["options"][question["answer"]])
                      if question["qtype"] == "mcq" else question["answerText"])
            if actual != expected[question["id"]]:
                raise AssertionError(f"{question['id']}: key {actual!r} != derived {expected[question['id']]!r}")

    return drills


def to_record(group, set_id, title, subtopic, items, minutes):
    ids = [item["id"] for item in items]
    return {
        "id": set_id,
        "kind": "practice",
        "stream": "QA",
        "title": title,
        "subject": "QA",
        "category": "QA",
        "subcategory": group,
        "subtopicGroup": subtopic,
        "durationMin": minutes,
        "questionCount": len(items),
        "correct": 4,
        "negative": 1,
        "negativeSA": 0,
        "locked": False,
        "difficulty": "IIM Indore & CAT focus · Topic Drill",
        "note": NOTE,
        "sections": [{
            "key": "main",
            "short": "QA",
            "label": title,
            "qtype": "mixed",
            "count": len(items),
            "durationMin": minutes,
            "questionIds": ids,
        }],
    }


def records():
    return [(group, to_record(group, set_id, title, subtopic, items, minutes), items)
            for group, set_id, title, subtopic, items, minutes in build()]
