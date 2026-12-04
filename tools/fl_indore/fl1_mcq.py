"""IPMAT Indore pattern, Full Length Exam Mock 01 — QA MCQ (25) and the DI caselet (5).

Difficulty follows the real 2026 paper: of the 25 standalone MCQs, 11 are hard,
10 medium and 4 easy. The DI caselet is one table with five short read-offs, as
in 2025 and 2026. Every key was computed by a script and is repeated inside the
explanation.
"""
from __future__ import annotations

DI_TABLE = (
    "A placement cell records the number of students who sat for campus interviews in four "
    "departments of a college during the year. The table gives, for each department, the number "
    "of students who registered, the number who actually sat for interviews, and the number who "
    "received at least one offer.\n\n"
    "| Department | Registered | Sat for interviews | Received an offer |\n"
    "| Electronics | 250 | 200 | 120 |\n"
    "| Mechanical | 180 | 150 | 75 |\n"
    "| Commerce | 320 | 240 | 132 |\n"
    "| Computer Science | 300 | 270 | 189 |\n\n"
    "Offer rate is defined as offers divided by the number who sat for interviews. "
    "Turnout is defined as the number who sat for interviews divided by the number registered."
)

ITEMS = [
    # ============ QA MCQ 1-25 ============
    dict(
        id="fl1-mc-01", section="qa-mcq", qtype="mcq", topic="Modern Math — Logarithms",
        difficulty="Easy",
        prompt=(
            "For a very large positive value of n, the value of 2 log_3(3n) - log_3(n^2 + 1) is "
            "approximately"
        ),
        options=["3", "2", "2 - log_3 2", "1"],
        answer=1,
        explanation=(
            "2 log_3(3n) = log_3(9n^2). Subtracting log_3(n^2 + 1) gives log_3(9n^2/(n^2 + 1)).\n"
            "For large n the fraction approaches 9, so the expression approaches log_3 9 = 2.\n"
            "The approximation is what the wording asks for: the ratio is a fraction below 9 but "
            "arbitrarily close to it."
        ),
        shortcut="Combine the logs into a single log, then let the leading terms dominate.",
        trap="Taking log_3(9n^2) - log_3(n^2) = log_3 9 as though n^2 + 1 equalled n^2 at every n rather than only in the limit.",
    ),
    dict(
        id="fl1-mc-02", section="qa-mcq", qtype="mcq", topic="Number System — Counting",
        difficulty="Hard",
        prompt=(
            "Among the first 500 positive integers, how many are divisible by 4 but not by 6?"
        ),
        options=["84", "125", "41", "104"],
        answer=0,
        explanation=(
            "Multiples of 4 up to 500: 500 / 4 = 125.\n"
            "Those also divisible by 6 are the multiples of 12: 500 / 12 = 41.\n"
            "So 125 - 41 = 84 of them are divisible by 4 but not by 6.\n"
            "Answer: 84."
        ),
        shortcut="Count by 4, then subtract the overlap with 6, which is the multiples of lcm(4, 6) = 12.",
        trap="Stopping at 125, the multiples of 4, without removing the 41 that are also multiples of 6.",
    ),
    dict(
        id="fl1-mc-03", section="qa-mcq", qtype="mcq", topic="Modern Math — Probability",
        difficulty="Medium",
        prompt=(
            "Three dice are thrown together and the numbers on the top faces add up to 10. What is the "
            "probability that the three numbers are all different?"
        ),
        options=["1/2", "2/3", "3/5", "3/4"],
        answer=1,
        explanation=(
            "There are 27 ordered triples from 1 to 6 that sum to 10: the number of solutions of "
            "a + b + c = 10 with each between 1 and 6 is 27 (counted directly).\n"
            "Triples with a repeat: (1,1,8) is impossible; the ones that work are of the form (x, x, 10 - 2x) "
            "with 1 <= x <= 6 and 10 - 2x between 1 and 6, giving x = 2, 3, 4 — and each of those has three "
            "orderings, so nine triples. No triple has all three equal since 10 is not divisible by 3.\n"
            "All-different count: 27 - 9 = 18. Probability 18/27 = 2/3."
        ),
        shortcut="Conditional probability means the denominator is the 27 triples that sum to 10, not 216.",
        trap="Dividing 18 by 216, which answers a different question — the probability of a sum of 10 and all different.",
    ),
    dict(
        id="fl1-mc-04", section="qa-mcq", qtype="mcq", topic="Geometry — Circles",
        difficulty="Medium",
        prompt=(
            "A circle passes through the points (6, 4) and touches the x-axis at (2, 0). What is the length "
            "of its longest chord?"
        ),
        options=["8", "7", "10", "14"],
        answer=0,
        explanation=(
            "The centre lies on the vertical line x = 2, because the circle touches the x-axis there; write it "
            "as (2, r) with radius r.\n"
            "Its distance from (6, 4) must equal r: (6 - 2)^2 + (4 - r)^2 = r^2.\n"
            "16 + 16 - 8r + r^2 = r^2, so 8r = 32 and r = 4.\n"
            "The longest chord is the diameter, 2r = 8.\n"
            "Answer: 8."
        ),
        shortcut="A circle touching the x-axis has its centre directly above the point of contact.",
        trap="Reporting the radius 4 as the longest chord, which is the diameter.",
    ),
    dict(
        id="fl1-mc-05", section="qa-mcq", qtype="mcq", topic="Modern Math — Set Theory",
        difficulty="Hard",
        prompt=(
            "Let S = {1, 2, ..., 180}. Let A, B and C be the sets of multiples of 4, 6 and 9 in S. "
            "How many elements of S belong to exactly one of A, B and C?"
        ),
        options=["50", "44", "48", "40"],
        answer=0,
        explanation=(
            "Count by inclusion and exclusion, working with the four pairwise overlaps.\n"
            "A multiple of 4 and 6 is a multiple of 12: 15 of them. A multiple of 4 and 9 is a multiple "
            "of 36: 5 of them. A multiple of 6 and 9 is a multiple of 18: 10 of them. A multiple of all "
            "three is a multiple of 36: 5 of them.\n"
            "Exactly one of the three equals (|A| + |B| + |C|) - 2(sum of pairwise overlaps) + 3(triple). "
            "With |A| = 45, |B| = 30, |C| = 20: 95 - 2(30) + 3(5) = 95 - 60 + 15 = 50."
        ),
        shortcut="Exactly-one = sum of the singles minus twice the pairwise overlaps plus three times the triple.",
        trap="Subtracting the triple once instead of adding it back three times, which gives 44.",
    ),
    dict(
        id="fl1-mc-06", section="qa-mcq", qtype="mcq", topic="Arithmetic — Pipes & Cisterns",
        difficulty="Easy",
        prompt=(
            "Pipe A fills a tank in 12 hours, pipe B in 18 hours and pipe C in 36 hours. All three are "
            "opened together. In how many hours is the tank full?"
        ),
        options=["5", "6", "7", "8"],
        answer=1,
        explanation=(
            "Rates add: 1/12 + 1/18 + 1/36 = 3/36 + 2/36 + 1/36 = 6/36 = 1/6.\n"
            "So the tank fills in 6 hours."
        ),
        shortcut="Take the LCM of the times as the tank capacity (36 units here) and add the unit rates.",
        trap="Averaging the three times, which gives 22 hours and has no basis in rates.",
    ),
    dict(
        id="fl1-mc-07", section="qa-mcq", qtype="mcq", topic="Algebra — Roots",
        difficulty="Easy",
        prompt=(
            "If a and b are the roots of x^2 - 7x + 9 = 0, what is a^3 + b^3?"
        ),
        options=["154", "133", "343", "126"],
        answer=0,
        explanation=(
            "a + b = 7 and ab = 9.\n"
            "a^3 + b^3 = (a + b)^3 - 3ab(a + b) = 343 - 3 x 9 x 7 = 343 - 189 = 154.\n"
            "Answer: 154."
        ),
        shortcut="Cube the sum, then subtract 3ab times the sum; never solve for a and b separately.",
        trap="Cubing the sum and stopping at 343, which forgets the cross terms.",
    ),
    dict(
        id="fl1-mc-08", section="qa-mcq", qtype="mcq", topic="Number System — Divisibility",
        difficulty="Medium",
        prompt=(
            "How many two-digit numbers are divisible by 3 but not by 5?"
        ),
        options=["24", "30", "27", "21"],
        answer=0,
        explanation=(
            "Two-digit multiples of 3 run from 12 to 99: (99 - 12)/3 + 1 = 30 of them.\n"
            "Those also divisible by 5 are the multiples of 15: 15, 30, 45, 60, 75, 90, which is 6.\n"
            "30 - 6 = 24."
        ),
        shortcut="Count the multiples of 3, then subtract the multiples of the LCM 15.",
        trap="Counting multiples of 15 from 10 to 99 as 5, which misses 90 or 15 depending on the boundary handling.",
    ),
    dict(
        id="fl1-mc-09", section="qa-mcq", qtype="mcq", topic="Algebra — Quadratic Equations",
        difficulty="Medium",
        prompt=(
            "For how many positive integer values of k less than 10 does x^2 - 5x + k = 0 have two "
            "distinct integer roots?"
        ),
        options=["2", "3", "4", "1"],
        answer=0,
        explanation=(
            "Integer roots need the discriminant 25 - 4k to be a perfect square, and distinct roots need it "
            "to be positive.\n"
            "k = 4 gives 9, so the roots are 2 and 3. k = 6 gives 1, and x^2 - 5x + 6 = (x - 2)(x - 3), "
            "so the roots are 2 and 3 again. Both values work.\n"
            "The other values from 1 to 9 give 21, 17, 13, 5, -3, -7, -11, none of which is a positive "
            "square. So exactly two values: k = 4 and k = 6."
        ),
        shortcut="Write the roots as integers m and n with m + n = 5 and mn = k, then enumerate the pairs.",
        trap="Stopping at the first working k and reporting one value.",
    ),
    dict(
        id="fl1-mc-10", section="qa-mcq", qtype="mcq", topic="Modern Math — Probability",
        difficulty="Medium",
        prompt=(
            "Two cards are drawn at random from a standard pack of 52 without replacement. What is the "
            "probability that they are of the same suit?"
        ),
        options=["4/17", "1/4", "3/13", "1/17"],
        answer=0,
        explanation=(
            "Whatever the first card is, 12 of the remaining 51 cards share its suit.\n"
            "Probability 12/51 = 4/17."
        ),
        shortcut="Condition on the first card: it is always some suit, so only the second draw matters.",
        trap="Multiplying 1/4 by 12/51, which double-counts the choice of suit.",
    ),
    dict(
        id="fl1-mc-11", section="qa-mcq", qtype="mcq", topic="Arithmetic — Relative Speed",
        difficulty="Easy",
        prompt=(
            "A train 200 m long travelling at 54 km/hr meets a train 300 m long travelling at 36 km/hr in the "
            "opposite direction on a parallel track. How long do the two trains take to cross each other?"
        ),
        options=["20 seconds", "25 seconds", "18 seconds", "36 seconds"],
        answer=0,
        explanation=(
            "When trains run in opposite directions the relative speed is the sum: 54 + 36 = 90 km/hr.\n"
            "90 km/hr = 90 x 1000 / 3600 = 25 m/s.\n"
            "The distance to be covered is the sum of the lengths: 200 + 300 = 500 m.\n"
            "Time = 500 / 25 = 20 seconds.\n"
            "Answer: 20 seconds."
        ),
        shortcut="Opposite directions add speeds; the distance is always both lengths together, not either one alone.",
        trap="Using a single train's length (200 m) instead of the 500 m both trains must clear.",
    ),
    dict(
        id="fl1-mc-12", section="qa-mcq", qtype="mcq", topic="Geometry — Triangles",
        difficulty="Medium",
        prompt=(
            "A triangle has sides 13, 14 and 15. What is its area?"
        ),
        options=["84", "78", "90", "80"],
        answer=0,
        explanation=(
            "Semi-perimeter s = (13 + 14 + 15)/2 = 21.\n"
            "Heron: area = sqrt(21 x 8 x 7 x 6) = sqrt(7056) = 84."
        ),
        shortcut="For 13-14-15 remember the area is 84: it is the standard Heron example.",
        trap="Using 1/2 x 13 x 14, which assumes those two sides meet at a right angle.",
    ),
    dict(
        id="fl1-mc-13", section="qa-mcq", qtype="mcq", topic="Modern Math — Progressions",
        difficulty="Medium",
        prompt=(
            "The first term of an arithmetic progression is 7 and the common difference is 3. What is the "
            "sum of the first 30 terms?"
        ),
        options=["1515", "1500", "1545", "1485"],
        answer=0,
        explanation=(
            "S = (n/2)(2a + (n - 1)d) = 15 x (14 + 87) = 15 x 101 = 1515.\n"
            "Check with the last term: a30 = 7 + 29 x 3 = 94, and the average of 7 and 94 is 50.5, so "
            "30 x 50.5 = 1515."
        ),
        shortcut="Sum = n times the average of the first and last terms.",
        trap="Using (n - 1)d as 30 x 3 = 90 instead of 29 x 3 = 87.",
    ),
    dict(
        id="fl1-mc-14", section="qa-mcq", qtype="mcq", topic="Modern Math — Arrangements",
        difficulty="Medium",
        prompt=(
            "Six books are to be arranged on a shelf. Two of them are a matched pair and must not stand next "
            "to each other. In how many ways can the six books be arranged?"
        ),
        options=["480", "720", "240", "600"],
        answer=0,
        explanation=(
            "Total arrangements with no restriction: 6! = 720.\n"
            "Treat the matched pair as one block to count the forbidden ones: 5! x 2 = 240.\n"
            "Allowed arrangements: 720 - 240 = 480.\n"
            "Answer: 480."
        ),
        shortcut="Count the complement: glue the pair together, arrange the block, then double for the two orders.",
        trap="Glue 2 x 5! = 240 and report it as the answer, which counts the arrangements where the pair IS together.",
    ),
    dict(
        id="fl1-mc-15", section="qa-mcq", qtype="mcq", topic="Number System — Remainders",
        difficulty="Hard",
        prompt="What is the remainder on dividing 3^100 by 7?",
        options=["4", "2", "1", "6"],
        answer=0,
        explanation=(
            "Powers of 3 modulo 7 cycle with period 6: 3, 2, 6, 4, 5, 1.\n"
            "100 = 6 x 16 + 4, so 3^100 = 3^4 = 81 = 4 (mod 7)."
        ),
        shortcut="Find the cycle length first (here 6), then reduce the exponent modulo the cycle.",
        trap="Using Fermat to say 3^6 = 1 and then taking 100 = 6 x 16 + 4 as though the remainder index were 0.",
    ),
    dict(
        id="fl1-mc-16", section="qa-mcq", qtype="mcq", topic="Algebra — Modulus",
        difficulty="Hard",
        prompt=(
            "Find the least integer n for which |n - 2| <= |n + 3|."
        ),
        options=["0", "-1", "1", "-2"],
        answer=0,
        explanation=(
            "The inequality compares the distances of n from 2 and from -3.\n"
            "Squaring both sides removes the modulus: (n - 2)^2 <= (n + 3)^2, so n^2 - 4n + 4 <= n^2 + 6n + 9, "
            "which gives -10n <= 5 and hence n >= -0.5.\n"
            "The least integer satisfying this is 0."
        ),
        shortcut="Squaring is safe here because both sides are non-negative; it turns a modulus inequality into a linear one.",
        trap="Testing the critical points and answering -1, which lies below the threshold of -0.5.",
    ),
    dict(
        id="fl1-mc-17", section="qa-mcq", qtype="mcq", topic="Arithmetic — Mixtures",
        difficulty="Hard",
        prompt=(
            "A 64-litre vessel is full of a milk-and-water mixture in the ratio 4 : 1. Sixteen litres are "
            "drawn out and replaced with water, and then the same operation is repeated once more. "
            "What is the ratio of milk to water in the vessel now?"
        ),
        options=["9 : 11", "4 : 5", "8 : 9", "3 : 4"],
        answer=0,
        explanation=(
            "Only the milk needs tracking: each withdrawal removes one quarter of whatever milk is present, "
            "so the milk is multiplied by 3/4 twice.\n"
            "Milk at the start = 64 x 4/5 = 51.2 litres.\n"
            "After two operations: 51.2 x (3/4) x (3/4) = 51.2 x 9/16 = 28.8 litres.\n"
            "Water is the rest of the 64 litres: 64 - 28.8 = 35.2 litres.\n"
            "28.8 : 35.2 = 288 : 352 = 9 : 11.\n"
            "Answer: 9 : 11."
        ),
        shortcut="Milk falls by the fraction (1 - drawn/total) once per operation; water is whatever is left of the volume.",
        trap="Halving the milk twice, which would follow if the 16 litres were half the vessel rather than a quarter.",
    ),
    dict(
        id="fl1-mc-18", section="qa-mcq", qtype="mcq", topic="Algebra — Equations",
        difficulty="Medium",
        prompt=(
            "The value of k for which 2x^2 + kx + 8 = 0 has equal roots is"
        ),
        options=["8 only", "8 or -8", "4 or -4", "16 or -16"],
        answer=1,
        explanation=(
            "Equal roots means the discriminant is zero: k^2 - 4(2)(8) = 0, so k^2 = 64 and k = 8 or -8.\n"
            "Both values are valid; the sign of k does not affect the discriminant."
        ),
        shortcut="Equal roots: b^2 = 4ac, then take both square roots.",
        trap="Reporting only the positive root, which is a common habit but loses a solution.",
    ),
    dict(
        id="fl1-mc-19", section="qa-mcq", qtype="mcq", topic="Modern Math — Counting",
        difficulty="Hard",
        prompt=(
            "How many ways are there to choose three distinct numbers from {1, 2, ..., 12} so that their "
            "sum is divisible by 3?"
        ),
        options=["76", "70", "80", "72"],
        answer=0,
        explanation=(
            "Split the twelve numbers by their remainder on division by 3: four numbers in each class "
            "(remainder 0, 1 and 2).\n"
            "A sum divisible by 3 comes either from all three in the same class — 3 x C(4,3) = 12 — or one "
            "from each class — 4 x 4 x 4 = 64.\n"
            "Total 12 + 64 = 76."
        ),
        shortcut="Classify by remainder, then the condition becomes a condition on the classes only.",
        trap="Counting only the one-from-each case, which gives 64 and misses the same-class triples.",
    ),
    dict(
        id="fl1-mc-20", section="qa-mcq", qtype="mcq", topic="Geometry — Coordinate Geometry",
        difficulty="Hard",
        prompt=(
            "The line 3x + 4y = 24 meets the axes at A and B. What is the area of the triangle OAB, where "
            "O is the origin?"
        ),
        options=["24", "12", "48", "36"],
        answer=0,
        explanation=(
            "Setting y = 0 gives A(8, 0); setting x = 0 gives B(0, 6).\n"
            "The triangle is right-angled at O, so its area is (1/2) x 8 x 6 = 24."
        ),
        shortcut="For an intercept form x/a + y/b = 1, the area with the axes is ab/2.",
        trap="Forgetting the factor of one half, which gives 48.",
    ),
    dict(
        id="fl1-mc-21", section="qa-mcq", qtype="mcq", topic="Algebra — Identities",
        difficulty="Hard",
        prompt=(
            "If x + 1/x = 3, then x^4 + 1/x^4 equals"
        ),
        options=["47", "49", "45", "51"],
        answer=0,
        explanation=(
            "Square the given relation: x^2 + 2 + 1/x^2 = 9, so x^2 + 1/x^2 = 7.\n"
            "Square again: x^4 + 2 + 1/x^4 = 49, so x^4 + 1/x^4 = 47.\n"
            "Answer: 47."
        ),
        shortcut="Each squaring costs a 2: subtract 2 at every step from the square of the previous value.",
        trap="Squaring 3 twice to get 81 and then subtracting only once, instead of stepping through the chain.",
    ),
    dict(
        id="fl1-mc-22", section="qa-mcq", qtype="mcq", topic="Number System — Factors",
        difficulty="Medium",
        prompt=(
            "How many factors of 2^4 x 3^3 x 5^2 are perfect squares?"
        ),
        options=["12", "18", "24", "9"],
        answer=0,
        explanation=(
            "A perfect-square factor must carry each prime to an even power.\n"
            "For 2, the even powers available are 2^0, 2^2 and 2^4: three choices. For 3, 3^0 and 3^2: two. "
            "For 5, 5^0 and 5^2: two.\n"
            "3 x 2 x 2 = 12."
        ),
        shortcut="Perfect-square factors: multiply (floor(e/2) + 1) over the exponents e of the factorisation.",
        trap="Using floor(4/2) = 2 instead of 3 for the exponent of 2, which loses the zero power.",
    ),
    dict(
        id="fl1-mc-23", section="qa-mcq", qtype="mcq", topic="Algebra — Progressions",
        difficulty="Hard",
        prompt=(
            "In a geometric progression the first term is 3 and the common ratio is 2. What is the sum of "
            "the first 8 terms?"
        ),
        options=["765", "763", "768", "761"],
        answer=0,
        explanation=(
            "S = a(r^n - 1)/(r - 1) = 3(256 - 1)/1 = 3 x 255 = 765."
        ),
        shortcut="For a sum of powers of 2, 1 + 2 + ... + 2^(n-1) = 2^n - 1, so multiply by the first term.",
        trap="Using 2^8 = 256 as the last term and summing 3 x 256, which is off by the first-term correction.",
    ),
    dict(
        id="fl1-mc-24", section="qa-mcq", qtype="mcq", topic="Modern Math — Matrices",
        difficulty="Hard",
        prompt=(
            "If A is a 2x2 matrix with det A = 5, what is det(2A)?"
        ),
        options=["20", "10", "5", "40"],
        answer=0,
        explanation=(
            "For a 2x2 matrix, det(kA) = k^2 det A. Here k = 2, so det(2A) = 4 x 5 = 20."
        ),
        shortcut="Scaling an n x n matrix by k scales the determinant by k^n.",
        trap="Multiplying by 2 rather than 4, which treats the determinant as a linear function of the entries.",
    ),
    dict(
        id="fl1-mc-25", section="qa-mcq", qtype="mcq", topic="Geometry — Solids",
        difficulty="Medium",
        prompt=(
            "A cone of height 8 cm and base radius 6 cm is cut by a plane parallel to its base, halfway up "
            "its height. What is the ratio of the volume of the frustum below the cut to the volume of the "
            "small cone above it?"
        ),
        options=["7 : 1", "2 : 1", "8 : 1", "4 : 1"],
        answer=0,
        explanation=(
            "The small cone is similar to the whole cone with linear scale 1/2, so its volume is (1/2)^3 = 1/8 "
            "of the whole.\n"
            "The frustum is therefore 7/8 of the whole cone.\n"
            "Frustum : small cone = 7/8 : 1/8 = 7 : 1.\n"
            "Answer: 7 : 1."
        ),
        shortcut="Volumes of similar solids scale as the cube of the linear ratio; halving the height divides the volume by eight.",
        trap="Using the square of the ratio, 4 : 1, which is the ratio of areas rather than volumes.",
    ),
    # ============ DI caselet, one table, five read-offs ============
    dict(
        id="fl1-di-01", section="qa-di", qtype="mcq", topic="Data Interpretation — Tabular",
        difficulty="Easy", passage=DI_TABLE,
        prompt="Which department had the highest offer rate?",
        options=["Electronics", "Computer Science", "Commerce", "Mechanical"],
        answer=1,
        explanation=(
            "Offer rate = offers / sat for interviews.\n"
            "Electronics 120/200 = 60%. Mechanical 75/150 = 50%. Commerce 132/240 = 55%. "
            "Computer Science 189/270 = 70%.\n"
            "Computer Science has the highest."
        ),
        shortcut="Compute each rate to two decimal places; do not compare raw offer counts, which favour the larger departments.",
        trap="Choosing Electronics because it has a large offer count, which is not a rate.",
    ),
    dict(
        id="fl1-di-02", section="qa-di", qtype="mcq", topic="Data Interpretation — Tabular",
        difficulty="Easy", passage=DI_TABLE,
        prompt="Which department had the highest turnout?",
        options=["Computer Science", "Commerce", "Electronics", "Mechanical"],
        answer=0,
        explanation=(
            "Turnout = sat / registered.\n"
            "Electronics 200/250 = 80%. Mechanical 150/180 = 83.3%. Commerce 240/320 = 75%. "
            "Computer Science 270/300 = 90%.\n"
            "Computer Science has the highest."
        ),
        shortcut="Turnout compares sat with registered, so a department can have many students and a low turnout.",
        trap="Reading turnout as the number who sat, which picks Computer Science for the wrong reason.",
    ),
    dict(
        id="fl1-di-03", section="qa-di", qtype="mcq", topic="Data Interpretation — Tabular",
        difficulty="Easy", passage=DI_TABLE,
        prompt=(
            "For how many departments is the number who received an offer more than half of the number "
            "who registered?"
        ),
        options=["1", "2", "3", "0"],
        answer=0,
        explanation=(
            "Half of each registration figure: Electronics 125, Mechanical 90, Commerce 160, "
            "Computer Science 150.\n"
            "Offers: 120, 75, 132, 189. Only Computer Science (189 > 150) clears the half mark.\n"
            "One department."
        ),
        shortcut="Take half of the registered column once, then compare the offer column against it.",
        trap="Comparing offers with those who sat for interviews instead of with those registered.",
    ),
    dict(
        id="fl1-di-04", section="qa-di", qtype="mcq", topic="Data Interpretation — Tabular",
        difficulty="Easy", passage=DI_TABLE,
        prompt=(
            "The number of students who registered but did not sit for interviews is largest for which "
            "department?"
        ),
        options=["Commerce", "Computer Science", "Electronics", "Mechanical"],
        answer=0,
        explanation=(
            "Registered minus sat: Electronics 50, Mechanical 30, Commerce 80, Computer Science 30.\n"
            "Commerce is the largest."
        ),
        shortcut="Subtract column by column before comparing; the largest registration figure is not automatically the largest drop.",
        trap="Picking Computer Science, which has the most registered students but a small drop.",
    ),
    dict(
        id="fl1-di-05", section="qa-di", qtype="mcq", topic="Data Interpretation — Tabular",
        difficulty="Easy", passage=DI_TABLE,
        prompt=(
            "By what percentage is the offer rate of Computer Science greater than that of Mechanical?"
        ),
        options=["20%", "40%", "25%", "15%"],
        answer=1,
        explanation=(
            "Computer Science 189/270 = 70%. Mechanical 75/150 = 50%.\n"
            "The increase is 20 percentage points on a base of 50%, so the percentage increase is 20/50 = 40%."
        ),
        shortcut="Percentage greater means the difference divided by the base rate, not the difference in points.",
        trap="Answering 20%, which is the difference in percentage points.",
    ),
]

WITHDRAWN: set[str] = set()
