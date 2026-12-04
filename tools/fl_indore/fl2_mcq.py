"""Paper 02 — Quantitative Ability, multiple choice (25 standalone + one DI caselet of 5).

Keys computed and checked by /tmp/verify_mcq2.py before this file was written.
"""

DI_TABLE = {
    "title": "Campus placements, four cities, one season",
    "note": (
        "The table gives, for each city, the number of students who applied, the number who were called "
        "for interview, and the number who finally received an offer."
    ),
    "columns": ["City", "Applied", "Called for interview", "Offers made"],
    "rows": [
        ["Mumbai", "4000", "1000", "250"],
        ["Pune", "3000", "600", "150"],
        ["Bengaluru", "5000", "1250", "500"],
        ["Hyderabad", "2000", "500", "75"],
    ],
}


def _render_table(table):
    """The caselet is shown as text above its five questions, so the table has to
    live in the passage itself, not in a separate object the app never reads."""
    head = "| " + " | ".join(table["columns"]) + " |"
    rule = "|" + "|".join(" --- " for _ in table["columns"]) + "|"
    body = "\n".join("| " + " | ".join(row) + " |" for row in table["rows"])
    return f"{table['note']}\n\n{head}\n{rule}\n{body}"


PASSAGE = _render_table(DI_TABLE)

ITEMS = [
    # ---------------------------------------------------------------- modern maths 8
    dict(
        id="fl2-mc-01", section="qa-mcq", qtype="mcq", topic="Number System — Factorials",
        difficulty="Medium",
        prompt="How many trailing zeros does 100! have?",
        options=["24", "20", "25", "12"],
        answer=0,
        explanation=(
            "Each trailing zero needs a factor of 10, which needs a 2 and a 5; the 5s are scarcer.\n"
            "Multiples of 5 up to 100: 20. Multiples of 25 add one more each: 4. Multiples of 125: none.\n"
            "So 20 + 4 = 24 trailing zeros.\nAnswer: 24."
        ),
        shortcut="Keep dividing the number by 5 and add the quotients; stop when the quotient is zero.",
        trap="Dividing by 5 once and answering 20, which misses the extra 5 inside each multiple of 25.",
    ),
    dict(
        id="fl2-mc-02", section="qa-mcq", qtype="mcq", topic="Arithmetic — Percentages",
        difficulty="Medium",
        prompt=(
            "A shopkeeper marks an article 50% above cost and then allows successive discounts of 20% and "
            "15%. What is his profit as a percentage of cost?"
        ),
        options=["2%", "10%", "5%", "no profit"],
        answer=0,
        explanation=(
            "Take cost as 100, so the marked price is 150.\n"
            "150 x 0.80 x 0.85 = 150 x 0.68 = 102.\n"
            "The profit is 2 on a cost of 100, so 2%.\nAnswer: 2%."
        ),
        shortcut="Multiply the two discount factors together first, then apply the single net factor.",
        trap="Adding 20 and 15 to get 35 and subtracting from 50, which suggests a 15% profit.",
    ),
    dict(
        id="fl2-mc-03", section="qa-mcq", qtype="mcq", topic="Modern Math — Permutations",
        difficulty="Easy",
        prompt=(
            "All the three-digit numbers formed from the digits 1, 2 and 3, using each digit exactly once, "
            "are added. What is the sum?"
        ),
        options=["1332", "1233", "1221", "1443"],
        answer=0,
        explanation=(
            "There are 3! = 6 such numbers.\n"
            "Each digit appears twice in the hundreds place, twice in the tens and twice in the units.\n"
            "Sum = 2 x (1 + 2 + 3) x (100 + 10 + 1) = 2 x 6 x 111 = 1332.\nAnswer: 1332."
        ),
        shortcut="Sum of digits times (n-1)! times the repunit 111 for three digits.",
        trap="Using 3! as the multiplier for every place value, which triples the answer to 3996.",
    ),
    dict(
        id="fl2-mc-04", section="qa-mcq", qtype="mcq", topic="Algebra — Polynomials",
        difficulty="Easy",
        prompt="If P(x) = x^3 + 2x^2 - 5x + 7, what is P(2)?",
        options=["13", "11", "15", "9"],
        answer=0,
        explanation=(
            "P(2) = 8 + 2(4) - 5(2) + 7.\n"
            "That is 8 + 8 - 10 + 7 = 13.\nAnswer: 13."
        ),
        shortcut="Substitute in the order of the powers and keep a running total.",
        trap="Reading -5x as -5 + 2 rather than -10, which shifts the answer by 8.",
    ),
    dict(
        id="fl2-mc-05", section="qa-mcq", qtype="mcq", topic="Number System — Counting",
        difficulty="Hard",
        prompt=(
            "How many integers from 1 to 1000 inclusive are divisible by none of 2, 3 or 5?"
        ),
        options=["266", "267", "265", "250"],
        answer=0,
        explanation=(
            "By inclusion-exclusion, the count divisible by at least one of 2, 3, 5 is\n"
            "500 + 333 + 200 - 166 - 100 - 66 + 33 = 734.\n"
            "So 1000 - 734 = 266 are divisible by none.\nAnswer: 266."
        ),
        shortcut="Count the complement in one pass; the triple overlap must be added back once.",
        trap="Subtracting the pair overlaps without adding the all-three overlap back, which gives 233.",
    ),
    dict(
        id="fl2-mc-06", section="qa-mcq", qtype="mcq", topic="Arithmetic — Work & Time",
        difficulty="Hard",
        prompt=(
            "A alone can finish a job in 10 days and B alone in 15 days. They work on alternate days, starting "
            "with A. In how many days is the job finished?"
        ),
        options=["12", "11", "13", "10"],
        answer=0,
        explanation=(
            "In two days, one by A and one by B, they finish 1/10 + 1/15 = 3/30 + 2/30 = 5/30 = 1/6 of the job.\n"
            "After ten days, five such pairs are done: 5/6 of the job, leaving 1/6.\n"
            "Day eleven is A's, and A does 1/10, leaving 1/6 - 1/10 = 5/30 - 3/30 = 2/30 = 1/15.\n"
            "Day twelve is B's, and B does exactly 1/15, so the job finishes on day twelve.\nAnswer: 12."
        ),
        shortcut="Work in two-day blocks of 1/6, then check the leftover against the next day's rate.",
        trap="Dividing the whole job by the two-day rate and reporting 6, which counts pairs rather than days.",
    ),
    dict(
        id="fl2-mc-07", section="qa-mcq", qtype="mcq", topic="Arithmetic — Interest",
        difficulty="Medium",
        prompt=(
            "What is the difference between the compound interest and the simple interest on 10,000 at 10% "
            "per annum for two years?"
        ),
        options=["100", "110", "90", "200"],
        answer=0,
        explanation=(
            "Simple interest for two years: 10,000 x 10% x 2 = 2000.\n"
            "Compound interest: 10,000 x 1.1^2 - 10,000 = 12,100 - 10,000 = 2100.\n"
            "The difference is 100.\nAnswer: 100."
        ),
        shortcut="For two years the gap is P x (r/100)^2, here 10,000 x 0.01 = 100.",
        trap="Comparing interest for one year with interest for two, which doubles the gap.",
    ),
    dict(
        id="fl2-mc-08", section="qa-mcq", qtype="mcq", topic="Modern Math — Progressions",
        difficulty="Easy",
        prompt="What is the sum of the first 20 terms of the arithmetic progression 3, 7, 11, ...?",
        options=["820", "800", "840", "760"],
        answer=0,
        explanation=(
            "First term 3, common difference 4.\n"
            "S20 = 20/2 x (2 x 3 + 19 x 4) = 10 x (6 + 76) = 820.\nAnswer: 820."
        ),
        shortcut="Use n/2 times (first plus last), and the last term is 3 + 19 x 4 = 79.",
        trap="Using 20 terms of difference but forgetting to double the first term, which gives 800.",
    ),
    # ---------------------------------------------------------------- algebra 6
    dict(
        id="fl2-mc-09", section="qa-mcq", qtype="mcq", topic="Modern Math — Probability",
        difficulty="Easy",
        prompt="Two fair dice are rolled. What is the probability that the total is 10 or more?",
        options=["1/6", "1/9", "1/4", "5/36"],
        answer=0,
        explanation=(
            "Totals of 10, 11 and 12 occur in 3 + 2 + 1 = 6 ordered pairs.\n"
            "So the probability is 6/36 = 1/6.\nAnswer: 1/6."
        ),
        shortcut="Count downwards from double six: 1, 2, 3 for totals 12, 11, 10.",
        trap="Counting only the total of 10, which gives 3/36 = 1/12.",
    ),
    dict(
        id="fl2-mc-10", section="qa-mcq", qtype="mcq", topic="Arithmetic — Boats & Streams",
        difficulty="Medium",
        prompt=(
            "A boat rows 45 km downstream and 45 km back upstream. Its speed in still water is 12 km/hr and "
            "the stream flows at 3 km/hr. How many hours does the whole trip take?"
        ),
        options=["8", "7", "9", "10"],
        answer=0,
        explanation=(
            "Downstream speed 15 km/hr, so the outward leg takes 45/15 = 3 hours.\n"
            "Upstream speed 9 km/hr, so the return takes 45/9 = 5 hours.\n"
            "Total 8 hours.\nAnswer: 8."
        ),
        shortcut="Add the two times rather than averaging the speeds, since the distances are equal but times are not.",
        trap="Using 12 km/hr for both legs, which gives 7.5 hours.",
    ),
    dict(
        id="fl2-mc-11", section="qa-mcq", qtype="mcq", topic="Geometry — Coordinate Geometry",
        difficulty="Easy",
        prompt=(
            "What is the area of the triangle with vertices (0, 0), (6, 0) and (2, 8)?"
        ),
        options=["24", "48", "12", "36"],
        answer=0,
        explanation=(
            "The base along the x-axis is 6 units and the height is the y-coordinate 8.\n"
            "Area = 1/2 x 6 x 8 = 24.\nAnswer: 24."
        ),
        shortcut="Take the side lying on an axis as the base; the height is then the other vertex's distance from it.",
        trap="Applying the shoelace formula without the half, which gives 48.",
    ),
    dict(
        id="fl2-mc-12", section="qa-mcq", qtype="mcq", topic="Modern Math — Logarithms",
        difficulty="Medium",
        prompt="What is the value of log_5 125 + log_2 (1/8)?",
        options=["0", "6", "1", "-6"],
        answer=0,
        explanation=(
            "log_5 125 = 3 because 5^3 = 125.\n"
            "log_2 (1/8) = -3 because 2^-3 = 1/8.\n"
            "Their sum is 0.\nAnswer: 0."
        ),
        shortcut="Convert each logarithm to the exponent it names; the two turn out to be opposites.",
        trap="Treating the second logarithm as +3 and answering 6.",
    ),
    dict(
        id="fl2-mc-13", section="qa-mcq", qtype="mcq", topic="Arithmetic — Interest",
        difficulty="Medium",
        prompt=(
            "At simple interest of 8% per annum, in how many years does a sum become three times itself?"
        ),
        options=["25", "12.5", "20", "24"],
        answer=0,
        explanation=(
            "To become three times itself the sum must earn interest equal to twice the principal.\n"
            "At 8% a year that takes 200 / 8 = 25 years.\nAnswer: 25."
        ),
        shortcut="Years = (multiple - 1) x 100 / rate.",
        trap="Using a multiple of 2 rather than 3, which halves the answer to 12.5.",
    ),
    dict(
        id="fl2-mc-14", section="qa-mcq", qtype="mcq", topic="Geometry — Polygons",
        difficulty="Easy",
        prompt="What is the measure of each interior angle of a regular hexagon?",
        options=["120 degrees", "108 degrees", "135 degrees", "144 degrees"],
        answer=0,
        explanation=(
            "The interior angles of an n-gon sum to (n - 2) x 180, here 4 x 180 = 720.\n"
            "Each angle of a regular hexagon is 720 / 6 = 120 degrees.\nAnswer: 120 degrees."
        ),
        shortcut="Exterior angle is 360/n = 60, and the interior is its supplement, 120.",
        trap="Reporting the exterior angle 60, or using 108 which belongs to the pentagon.",
    ),
    dict(
        id="fl2-mc-15", section="qa-mcq", qtype="mcq", topic="Number System — HCF & LCM",
        difficulty="Easy",
        prompt=(
            "The product of two positive integers is 2160 and their HCF is 12. What is their LCM?"
        ),
        options=["180", "150", "240", "216"],
        answer=0,
        explanation=(
            "For any two positive integers, HCF x LCM = product.\n"
            "So LCM = 2160 / 12 = 180.\nAnswer: 180."
        ),
        shortcut="Divide the product by the HCF; never factorise both numbers.",
        trap="Multiplying instead of dividing, which gives 25,920.",
    ),
    # ---------------------------------------------------------------- number, geometry, arithmetic
    dict(
        id="fl2-mc-16", section="qa-mcq", qtype="mcq", topic="Geometry — Circles",
        difficulty="Medium",
        prompt=(
            "A regular hexagon has side 6 cm. What is the area of its circumscribed circle, in square "
            "centimetres?"
        ),
        options=["36 pi", "18 pi", "12 pi", "72 pi"],
        answer=0,
        explanation=(
            "In a regular hexagon the circumradius equals the side, so r = 6 cm.\n"
            "Area = pi r^2 = 36 pi.\nAnswer: 36 pi."
        ),
        shortcut="A regular hexagon is six equilateral triangles, so the distance from centre to vertex is the side.",
        trap="Using the apothem 3 sqrt 3 as the radius, which gives 27 pi.",
    ),
    dict(
        id="fl2-mc-17", section="qa-mcq", qtype="mcq", topic="Modern Math — Derangements",
        difficulty="Hard",
        prompt=(
            "Five letters are placed at random into five addressed envelopes, one letter per envelope. In how "
            "many arrangements does no letter reach its own envelope?"
        ),
        options=["44", "120", "76", "96"],
        answer=0,
        explanation=(
            "This is the number of derangements of five objects.\n"
            "D5 = 5! x (1 - 1/1! + 1/2! - 1/3! + 1/4! - 1/5!) = 120 x (11/30) = 44.\nAnswer: 44."
        ),
        shortcut="Nearest integer to 5!/e, which is 44.",
        trap="Answering 120 - 5 = 115 by removing only the all-correct case, or 120 - 76, which double-counts.",
    ),
    dict(
        id="fl2-mc-18", section="qa-mcq", qtype="mcq", topic="Arithmetic — Averages",
        difficulty="Easy",
        prompt="What is the average of the first 20 positive integers?",
        options=["10.5", "10", "11", "20"],
        answer=0,
        explanation=(
            "The sum of the first 20 positive integers is 20 x 21 / 2 = 210.\n"
            "The average is 210 / 20 = 10.5.\nAnswer: 10.5."
        ),
        shortcut="For the first n integers the average is (n + 1)/2, here 21/2.",
        trap="Answering 10, which is half of 20 but not the mean of 1 to 20.",
    ),
    dict(
        id="fl2-mc-19", section="qa-mcq", qtype="mcq", topic="Geometry — Triangles",
        difficulty="Easy",
        prompt="A triangle has sides 9 cm, 12 cm and 15 cm. What is its area in square centimetres?",
        options=["54", "108", "90", "72"],
        answer=0,
        explanation=(
            "9^2 + 12^2 = 81 + 144 = 225 = 15^2, so the triangle is right-angled at the 9 and 12 sides.\n"
            "Area = 1/2 x 9 x 12 = 54.\nAnswer: 54."
        ),
        shortcut="Spot the 3-4-5 multiple and skip Heron entirely.",
        trap="Multiplying the legs without halving, which gives 108.",
    ),
    dict(
        id="fl2-mc-20", section="qa-mcq", qtype="mcq", topic="Geometry — Polygons",
        difficulty="Medium",
        prompt="How many diagonals does a convex decagon have?",
        options=["35", "40", "45", "30"],
        answer=0,
        explanation=(
            "Each of the 10 vertices joins 7 others that are not itself or its two neighbours: 70 pairs.\n"
            "Each diagonal is counted twice, so there are 35.\nAnswer: 35."
        ),
        shortcut="Use n(n - 3)/2, here 10 x 7 / 2.",
        trap="Using n(n - 1)/2 = 45, which counts sides as diagonals.",
    ),
    dict(
        id="fl2-mc-21", section="qa-mcq", qtype="mcq", topic="Algebra — Functions",
        difficulty="Hard",
        prompt=(
            "The function f satisfies f(x) + 2f(1/x) = 3x for every non-zero x. What is f(2)?"
        ),
        options=["-1", "2", "1", "-2"],
        answer=0,
        explanation=(
            "Write the relation at x = 2: f(2) + 2f(1/2) = 6.\n"
            "Write it at x = 1/2: f(1/2) + 2f(2) = 3/2.\n"
            "From the second, f(1/2) = 3/2 - 2f(2). Substituting into the first: f(2) + 3 - 4f(2) = 6.\n"
            "So -3f(2) = 3 and f(2) = -1.\nAnswer: -1."
        ),
        shortcut="Two substitutions, x and 1/x, give two linear equations; eliminate the unwanted value.",
        trap="Solving the pair but losing the sign when dividing by -3, which gives 1.",
    ),
    dict(
        id="fl2-mc-22", section="qa-mcq", qtype="mcq", topic="Number System — Divisibility",
        difficulty="Easy",
        prompt="How many three-digit numbers are divisible by 7?",
        options=["128", "127", "129", "142"],
        answer=0,
        explanation=(
            "The smallest is 105 = 7 x 15 and the largest is 994 = 7 x 142.\n"
            "The count is 142 - 15 + 1 = 128.\nAnswer: 128."
        ),
        shortcut="Divide 100 and 999 by 7, take the floor of each, and subtract.",
        trap="Subtracting the two multipliers without adding 1, which gives 127.",
    ),
    dict(
        id="fl2-mc-23", section="qa-mcq", qtype="mcq", topic="Modern Math — Cubes",
        difficulty="Hard",
        prompt=(
            "A 4x4x4 cube is painted on all six faces and then cut into 64 unit cubes. How many unit cubes "
            "have exactly two painted faces?"
        ),
        options=["24", "16", "32", "8"],
        answer=0,
        explanation=(
            "A unit cube with exactly two painted faces lies on an edge but not at a corner.\n"
            "Each of the 12 edges carries 4 - 2 = 2 such cubes.\n"
            "So the count is 12 x 2 = 24.\nAnswer: 24."
        ),
        shortcut="Twelve edges times (n - 2) for an n x n x n cube.",
        trap="Using all 4 cubes per edge, which double-counts the corners and gives 48.",
    ),
    dict(
        id="fl2-mc-24", section="qa-mcq", qtype="mcq", topic="Arithmetic — Ratio",
        difficulty="Medium",
        prompt="If a : b = 2 : 3 and b : c = 4 : 5, what is a : c?",
        options=["8 : 15", "2 : 5", "3 : 5", "5 : 8"],
        answer=0,
        explanation=(
            "Make b common: a : b = 8 : 12 and b : c = 12 : 15.\n"
            "Then a : c = 8 : 15.\nAnswer: 8 : 15."
        ),
        shortcut="Multiply the a-term of the first ratio by the c-term of the second and pair with b's terms.",
        trap="Multiplying 2 by 5 and 3 by 4 without first making b common, which scrambles the pairing.",
    ),
    dict(
        id="fl2-mc-25", section="qa-mcq", qtype="mcq", topic="Arithmetic — Interest",
        difficulty="Easy",
        prompt="What is the simple interest on 5000 at 6% per annum for 3 years?",
        options=["900", "300", "950", "1800"],
        answer=0,
        explanation=(
            "Simple interest = P x r x t / 100 = 5000 x 6 x 3 / 100.\n"
            "That is 900.\nAnswer: 900."
        ),
        shortcut="Find one year's interest, 300, and multiply by the number of years.",
        trap="Reporting one year's interest of 300 instead of three years' worth.",
    ),
    # ---------------------------------------------------------------- DI caselet, always last
    dict(
        id="fl2-di-01", section="qa-di", qtype="mcq", topic="Data Interpretation — Table",
        difficulty="Easy", passage=PASSAGE,
        prompt=(
            "In which city was the proportion of applicants who were called for interview the lowest?"
        ),
        options=["Pune", "Mumbai", "Bengaluru", "Hyderabad"],
        answer=0,
        explanation=(
            "Call rates: Mumbai 1000/4000 = 25%, Pune 600/3000 = 20%, Bengaluru 1250/5000 = 25%, "
            "Hyderabad 500/2000 = 25%.\n"
            "Pune at 20% is the lowest.\nAnswer: Pune."
        ),
        shortcut="Three cities share the same 25% call rate, so only Pune needs checking.",
        trap="Choosing Hyderabad because its applicant pool is smallest, which says nothing about the rate.",
    ),
    dict(
        id="fl2-di-02", section="qa-di", qtype="mcq", topic="Data Interpretation — Table",
        difficulty="Hard", passage=PASSAGE,
        prompt=(
            "In which city was the proportion of candidates called for interview who received an offer the "
            "highest?"
        ),
        options=["Bengaluru", "Mumbai", "Pune", "Hyderabad"],
        answer=0,
        explanation=(
            "Offers per candidate called: Mumbai 250/1000 = 25%, Pune 150/600 = 25%, "
            "Bengaluru 500/1250 = 40%, Hyderabad 75/500 = 15%.\n"
            "Bengaluru is highest at 40%.\nAnswer: Bengaluru."
        ),
        shortcut="Compare offers against the called column, not against applicants, since the question names the called group.",
        trap="Dividing by applicants instead of called candidates, which ranks Bengaluru first for the wrong reason and understates the others.",
    ),
    dict(
        id="fl2-di-03", section="qa-di", qtype="mcq", topic="Data Interpretation — Table",
        difficulty="Medium", passage=PASSAGE,
        prompt=(
            "The number of offers made in Mumbai was what percentage of the number of candidates called for "
            "interview in Mumbai?"
        ),
        options=["25%", "20%", "16%", "40%"],
        answer=0,
        explanation=(
            "Mumbai made 250 offers to 1000 candidates who were called.\n"
            "250 / 1000 = 25%.\nAnswer: 25%."
        ),
        shortcut="Read the two Mumbai cells straight from the table and divide.",
        trap="Dividing by the 4000 applicants to get 6.25%, which answers a different question.",
    ),
    dict(
        id="fl2-di-04", section="qa-di", qtype="mcq", topic="Data Interpretation — Table",
        difficulty="Hard", passage=PASSAGE,
        prompt=(
            "If Hyderabad had called the same proportion of its applicants for interview as Mumbai did, how "
            "many more candidates would it have called?"
        ),
        options=["0", "200", "250", "100"],
        answer=0,
        explanation=(
            "Mumbai's call rate is 1000/4000 = 25%.\n"
            "At 25% Hyderabad would have called 0.25 x 2000 = 500 candidates.\n"
            "It actually called 500, so the increase is 0.\nAnswer: 0."
        ),
        shortcut="Check the actual call rate first: Hyderabad is already at 500/2000, which is 25%.",
        trap="Assuming a small applicant pool means a low call rate and inventing an increase.",
    ),
    dict(
        id="fl2-di-05", section="qa-di", qtype="mcq", topic="Data Interpretation — Table",
        difficulty="Medium", passage=PASSAGE,
        prompt=(
            "What percentage of all the applicants across the four cities received an offer? Give the value "
            "as a percentage of total applicants, correct to one decimal place."
        ),
        options=["7.0%", "6.5%", "7.5%", "6.0%"],
        answer=0,
        explanation=(
            "Total applicants = 4000 + 3000 + 5000 + 2000 = 14,000.\n"
            "Total offers = 250 + 150 + 500 + 75 = 975.\n"
            "975 / 14,000 = 6.96%, which rounds to 7.0%.\nAnswer: 7.0%."
        ),
        shortcut="Add both columns first, then divide once; do not average the four city percentages.",
        trap="Averaging the four city rates of 6.25, 5, 10 and 3.75, which gives 6.25% and ignores the city sizes.",
    ),
]

WITHDRAWN = set()
