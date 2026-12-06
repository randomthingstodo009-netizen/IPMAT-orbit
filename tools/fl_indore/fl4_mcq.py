"""Paper 04 — Quantitative Ability, MCQ (25 standalone) and the five-question caselet.

Every standalone item was chosen against the table in EXAM_PATTERN_INDORE.md:
the distractors are the results of specific wrong first moves, not neighbouring
numbers. Options are authored with the correct answer first and permuted later
by tools/fl_indore/_opts.py at a salt chosen to balance the key positions.

Keys were computed by tools/fl4_keys.py.
"""
from __future__ import annotations

CASE = (
    "A coaching institute tracks one admission cycle across its four branches. The table gives, "
    "for each branch, the number of applications received, the number of students admitted, and "
    "the average score of those admitted.\n\n"
    "| Branch | Applications | Admitted | Average score of admitted |\n"
    "| Indore | 1200 | 240 | 72 |\n"
    "| Bhopal | 900 | 150 | 68 |\n"
    "| Pune | 1500 | 200 | 75 |\n"
    "| Jaipur | 600 | 90 | 60 |\n\n"
    "Anything asked 'per hundred applications' is answered to one decimal place."
)

ITEMS = [
    # ---------------- standalone 1-25 ----------------
    dict(
        id="fl4-mc-01", section="qa-mcq", qtype="mcq", topic="Functions — Recurrence",
        difficulty="Hard",
        prompt=(
            "A sequence is defined by f(1) = 2 and f(n + 1) = 3f(n) + 1 for every positive integer n. "
            "The value of f(5) is"
        ),
        options=["202", "203", "244", "182"],
        answer=0,
        explanation=(
            "Iterate, or find the closed form. Iterating: f(1) = 2, f(2) = 7, f(3) = 22, f(4) = 67, "
            "f(5) = 202.\n"
            "The closed form comes from shifting by a constant: adding 1/2 to both sides turns the "
            "recurrence into g(n+1) = 3g(n) where g(n) = f(n) + 1/2. Then g(5) = 3⁴ g(1) = 81 x 2.5 "
            "= 202.5, so f(5) = 202.\n"
            "Answer: 202."
        ),
        shortcut=(
            "A recurrence of the form f(n+1) = a f(n) + b is geometric once you shift by the fixed "
            "point b/(a - 1). Here the fixed point is -1/2."
        ),
        trap=(
            "An off-by-one on the number of steps: reaching f(5) from f(1) takes four applications "
            "of the rule, so the multiplier is 3⁴ and not 3⁵."
        ),
    ),
    dict(
        id="fl4-mc-02", section="qa-mcq", qtype="mcq", topic="Algebra — Symmetric Identities",
        difficulty="Hard",
        prompt=(
            "If a + b + c = 0 and a² + b² + c² = 14, then a⁴ + b⁴ + c⁴ equals"
        ),
        options=["98", "196", "49", "112"],
        answer=0,
        explanation=(
            "From a + b + c = 0 we get ab + bc + ca = -(a² + b² + c²)/2 = -7, because "
            "(a + b + c)² = a² + b² + c² + 2(ab + bc + ca).\n"
            "Now a² + b² + c² = 14, so squaring it gives a⁴ + b⁴ + c⁴ = 14² - 2(a²b² + b²c² "
            "+ c²a²).\n"
            "And a²b² + b²c² + c²a² = (ab + bc + ca)² - 2abc(a + b + c) = 49 - 0 = 49.\n"
            "So a⁴ + b⁴ + c⁴ = 196 - 2(49) = 98.\n"
            "Answer: 98."
        ),
        shortcut=(
            "With a zero sum, symmetric sums collapse: ab + bc + ca is minus half the squares, and "
            "the last term of the squared-pairs identity vanishes because a + b + c = 0."
        ),
        trap=(
            "Answering 196, which is (a² + b² + c²)². That counts the cross terms "
            "2(a²ᵇ² + ...) which have to be subtracted, not ignored."
        ),
    ),
    dict(
        id="fl4-mc-03", section="qa-mcq", qtype="mcq", topic="Matrices — Cayley-Hamilton",
        difficulty="Hard",
        prompt=(
            "If A is the 2 x 2 matrix with rows (1, 2) and (3, 4), then A² - 5A + 2I equals"
        ),
        options=["4I", "2I", "the zero matrix", "5I"],
        answer=0,
        explanation=(
            "For a 2 x 2 matrix, Cayley-Hamilton says A² - (trace)A + (det)I = 0.\n"
            "The trace is 1 + 4 = 5 and the determinant is 1x4 - 2x3 = -2, so A² - 5A - 2I = 0.\n"
            "Therefore A² = 5A + 2I, and A² - 5A + 2I = (5A + 2I) - 5A + 2I = 4I.\n"
            "Answer: 4I."
        ),
        shortcut=(
            "Do not square the matrix. Read the trace and determinant off it, use Cayley-Hamilton, "
            "and the answer is the difference between the constants."
        ),
        trap=(
            "Answering the zero matrix because the expression looks like the Cayley-Hamilton "
            "polynomial. The polynomial has -2I, and the question has +2I, so the two constants are "
            "both present."
        ),
    ),
    dict(
        id="fl4-mc-04", section="qa-mcq", qtype="mcq", topic="Number System — Valuation",
        difficulty="Hard",
        prompt=(
            "The largest integer n for which 2ⁿ divides 3 raised to the power 1024, minus 1, is"
        ),
        options=["12", "11", "10", "1024"],
        answer=0,
        explanation=(
            "Use the standard result that 3 raised to an even power, minus 1, is divisible by 8 but "
            "not by 16.\n"
            "More precisely, for a = 3 the exponent of 2 in aᵏ - 1 is 2 plus the exponent of 2 in k, "
            "when k is even.\n"
            "Here k = 1024 = 2¹⁰, so the exponent of 32 in the factorisation is 10, and the total "
            "exponent of 2 is 2 + 10 = 12.\n"
            "Answer: 12."
        ),
        shortcut=(
            "Lifting the exponent: for odd a and even k, v2(aᵏ - 1) = v2(a² - 1) + v2(k) = 3 + "
            "v2(k)."
        ),
        trap=(
            "Answering 1024 by assuming the exponent of the power carries straight into the "
            "valuation. The value grows only logarithmically in the exponent."
        ),
    ),
    dict(
        id="fl4-mc-05", section="qa-mcq", qtype="mcq", topic="Geometry — Circles",
        difficulty="Medium",
        prompt=(
            "Two circles of radii 9 cm and 4 cm touch each other externally. The length of their "
            "common external tangent, in cm, is"
        ),
        options=["12", "13", "√65", "15"],
        answer=0,
        explanation=(
            "The centres are 9 + 4 = 13 cm apart.\n"
            "For a common external tangent, the difference of the radii forms a right triangle with "
            "the tangent: length² = d² - (r1 - r2)².\n"
            "That is 169 - 25 = 144, so the length is 12 cm.\n"
            "Answer: 12."
        ),
        shortcut=(
            "External tangent uses the difference of the radii, internal tangent uses the sum. Here "
            "the numbers 5, 12, 13 form a right triangle at once."
        ),
        trap=(
            "Using the sum of the radii, 13, in place of the difference. That computes the internal "
            "tangent length, √(169 - 169) = 0, or with the sum inside the square root gives "
            "√65."
        ),
    ),
    dict(
        id="fl4-mc-06", section="qa-mcq", qtype="mcq", topic="Probability — Conditional",
        difficulty="Hard",
        prompt=(
            "Three fair coins are tossed. Given that at least one of them shows a head, the "
            "probability that exactly two show heads is"
        ),
        options=["3/7", "1/2", "3/8", "2/7"],
        answer=0,
        explanation=(
            "There are 8 equally likely outcomes. The condition 'at least one head' excludes only "
            "the all-tails outcome, leaving 7.\n"
            "Outcomes with exactly two heads: HHT, HTH, THH, which is 3.\n"
            "So the conditional probability is 3/7.\n"
            "Answer: 3/7."
        ),
        shortcut=(
            "Conditioning changes the denominator, not the numerator. Count the excluded outcomes "
            "and subtract one from eight."
        ),
        trap=(
            "Answering 3/8, which ignores the condition. The whole point of the wording is that the "
            "sample space has shrunk to 7."
        ),
    ),
    dict(
        id="fl4-mc-07", section="qa-mcq", qtype="mcq", topic="Arithmetic — Mixtures",
        difficulty="Medium",
        prompt=(
            "Two vessels contain milk and water in the ratios 3 : 2 and 4 : 1. Equal quantities from "
            "the two vessels are mixed. The ratio of milk to water in the mixture is"
        ),
        options=["7 : 3", "5 : 2", "20 : 9", "3 : 1"],
        answer=0,
        explanation=(
            "Take one litre from each vessel. In the first, milk is 3/5 L and water 2/5 L. In the "
            "second, milk is 4/5 L and water 1/5 L.\n"
            "The mixture holds 3/5 + 4/5 = 7/5 L of milk and 2/5 + 1/5 = 3/5 L of water.\n"
            "The ratio is 7 : 3.\n"
            "Answer: 7 : 3."
        ),
        shortcut=(
            "Equal quantities means you can average the fractions directly. Averaging the ratios "
            "themselves is the mistake; averaging the milk fractions is right."
        ),
        trap=(
            "Averaging the ratios as 3:2 and 4:1 to get 3.5 : 1.5, or multiplying components to get "
            "20 : 9. Ratios are not numbers and cannot be averaged as pairs."
        ),
    ),
    dict(
        id="fl4-mc-08", section="qa-mcq", qtype="mcq", topic="Time and Work",
        difficulty="Hard",
        prompt=(
            "A and B together finish a job in 20 days. They work together for 8 days, then A leaves "
            "and B finishes the remaining work alone in 24 days. The number of days A alone would "
            "take is"
        ),
        options=["40", "30", "60", "25"],
        answer=0,
        explanation=(
            "Together A and B complete 1/20 of the job per day, so in 8 days they complete 8/20 = "
            "2/5.\n"
            "The remaining 3/5 takes B alone 24 days, so B's rate is (3/5)/24 = 1/40 per day.\n"
            "Then A's rate is 1/20 - 1/40 = 1/40 per day, so A alone also takes 40 days.\n"
            "Answer: 40."
        ),
        shortcut=(
            "Find the survivor's rate from the leftover work, then subtract it from the joint rate. "
            "Do not set up two unknowns when one subtraction does the job."
        ),
        trap=(
            "Assuming A is faster than B because A left first and answering 30 or 25. The arithmetic "
            "here gives both men the same rate, which is why the answer repeats the 40."
        ),
    ),
    dict(
        id="fl4-mc-09", section="qa-mcq", qtype="mcq", topic="Series — Telescoping",
        difficulty="Medium",
        prompt=(
            "The sum of 1/(1x2) + 1/(2x3) + 1/(3x4) + ... + 1/(99x100) is"
        ),
        options=["99/100", "98/99", "100/101", "1"],
        answer=0,
        explanation=(
            "Each term splits by partial fractions: 1/(k(k+1)) = 1/k - 1/(k+1).\n"
            "The sum telescopes to (1 - 1/2) + (1/2 - 1/3) + ... + (1/99 - 1/100) = 1 - 1/100 = "
            "99/100.\n"
            "Answer: 99/100."
        ),
        shortcut=(
            "A telescoping sum collapses to its first half-term minus its last half-term. Nothing in "
            "the middle survives."
        ),
        trap=(
            "Stopping at the second-to-last term's index, which gives 98/99. The last term is "
            "1/(99x100), so the surviving piece is 1/100."
        ),
    ),
    dict(
        id="fl4-mc-10", section="qa-mcq", qtype="mcq", topic="Logarithms — Change of Base",
        difficulty="Hard",
        prompt=(
            "The product of log base 2 of 3, log base 3 of 4, log base 4 of 5, and so on up to log "
            "base 63 of 64, equals"
        ),
        options=["6", "5", "64", "63"],
        answer=0,
        explanation=(
            "Writing each term as ln(next)/ln(current), the product telescopes: every intermediate "
            "logarithm cancels with the one before it.\n"
            "What survives is ln(64)/ln(2) = log base 2 of 64 = 6.\n"
            "Answer: 6."
        ),
        shortcut=(
            "A chain of logarithms whose bases are the previous arguments always collapses to a "
            "single logarithm from the first base to the last argument."
        ),
        trap=(
            "Counting the number of terms as 62 and answering 63, or assuming a 63-term product must "
            "be enormous. The product of these logarithms is bounded and small."
        ),
    ),
    dict(
        id="fl4-mc-11", section="qa-mcq", qtype="mcq", topic="Combinatorics — Arrangements",
        difficulty="Hard",
        prompt=(
            "The number of arrangements of the letters of the word INDORE in which no two vowels are "
            "adjacent is"
        ),
        options=["144", "576", "288", "432"],
        answer=0,
        explanation=(
            "The word has 6 distinct letters: vowels I, O, E and consonants N, D, R.\n"
            "Arrange the three consonants first: 3! = 6 ways. This creates four gaps — before the "
            "first consonant, between the pairs, and after the last.\n"
            "Placing the three vowels one per gap keeps them apart, so choose 3 of the 4 gaps and "
            "order the vowels in them: C(4, 3) x 3! = 4 x 6 = 24.\n"
            "Total: 6 x 24 = 144.\n"
            "Answer: 144."
        ),
        shortcut=(
            "For 'no two adjacent', arrange the other letters first and pour the restricted ones "
            "into the gaps. Here three consonants open four gaps for three vowels."
        ),
        trap=(
            "Subtracting the all-together case from 720 to get 576. That counts arrangements where "
            "at least two vowels touch, which is a much weaker condition than no two touching."
        ),
    ),
    dict(
        id="fl4-mc-12", section="qa-mcq", qtype="mcq", topic="Sets",
        difficulty="Easy",
        prompt=(
            "In a class of 60 students, 35 like cricket, 30 like hockey and 20 like both. The number "
            "of students who like neither is"
        ),
        options=["15", "10", "20", "25"],
        answer=0,
        explanation=(
            "By inclusion and exclusion, the number who like at least one is 35 + 30 - 20 = 45.\n"
            "So 60 - 45 = 15 like neither.\n"
            "Answer: 15."
        ),
        shortcut="Add the two groups, subtract the overlap once, then subtract from the total.",
        trap=(
            "Subtracting the overlap twice, or forgetting to subtract it at all and answering 5. The "
            "overlap is counted in both 35 and 30, so it must come out exactly once."
        ),
    ),
    dict(
        id="fl4-mc-13", section="qa-mcq", qtype="mcq", topic="Averages",
        difficulty="Medium",
        prompt=(
            "The average age of five members of a family is 30 years. A member aged 50 leaves the "
            "family and a new member joins, after which the average age falls to 28. The age of the "
            "new member is"
        ),
        options=["40", "30", "45", "35"],
        answer=0,
        explanation=(
            "The original total is 5 x 30 = 150. The new total is 5 x 28 = 140.\n"
            "The total fell by 10, and the outgoing member was 50, so the incoming member is 50 - 10 "
            "= 40.\n"
            "Answer: 40."
        ),
        shortcut=(
            "Work with totals, not averages. The change in the total equals the difference between "
            "the person who left and the person who joined."
        ),
        trap=(
            "Answering 30 by taking the average of the old and new family averages. Averages do not "
            "average when the count is unchanged; totals do."
        ),
    ),
    dict(
        id="fl4-mc-14", section="qa-mcq", qtype="mcq", topic="Coordinate Geometry — Reflection",
        difficulty="Medium",
        prompt=(
            "The image of the point (3, 4) under reflection in the line x + y = 0 is"
        ),
        options=["(-4, -3)", "(-3, -4)", "(4, 3)", "(3, -4)"],
        answer=0,
        explanation=(
            "Reflection in the line y = -x swaps the coordinates and changes both signs: (a, b) goes "
            "to (-b, -a).\n"
            "So (3, 4) goes to (-4, -3).\n"
            "Check: the midpoint of (3, 4) and (-4, -3) is (-0.5, 0.5), which satisfies x + y = 0, "
            "and the joining segment has slope 7/7 = 1, perpendicular to the line's slope of -1.\n"
            "Answer: (-4, -3)."
        ),
        shortcut=(
            "For reflection in y = -x, swap and negate both. For reflection in y = x, just swap."
        ),
        trap=(
            "Answering (-3, -4), which is the reflection in y = x followed by negation of both, not "
            "the swap the line demands."
        ),
    ),
    dict(
        id="fl4-mc-15", section="qa-mcq", qtype="mcq", topic="Trigonometry — Equations",
        difficulty="Hard",
        prompt=(
            "The number of solutions of 2 sin² x - 3 sin x + 1 = 0 in the interval 0 < x < 2π is"
        ),
        options=["2", "4", "3", "1"],
        answer=2,
        explanation=(
            "Write u = sin x. The equation is 2u² - 3u + 1 = 0, which factors as (2u - 1)(u - 1) = 0, "
            "so u = 1/2 or u = 1.\n"
            "In 0 < x < 2π, sin x = 1/2 at x = π/6 and x = 5π/6.\n"
            "sin x = 1 at x = π/2 only, since 0 and 2π are excluded by the open interval.\n"
            "That is three solutions in total, so the answer is 3.\n"
            "Answer: 3."
        ),
        shortcut=(
            "Factor in sin x first, then count on the circle. Each value strictly between -1 and 1 "
            "gives two solutions, and each of ±1 gives one."
        ),
        trap=(
            "Counting two solutions for sin x = 1 as well, which double-counts x = π/2, or including "
            "the endpoints of the interval where sin x = 0."
        ),
    ),
    dict(
        id="fl4-mc-16", section="qa-mcq", qtype="mcq", topic="Progressions — GP",
        difficulty="Medium",
        prompt=(
            "In a geometric progression the third term is 12 and the sixth term is 96. The sum of "
            "the first eight terms is"
        ),
        options=["765", "510", "380", "760"],
        answer=0,
        explanation=(
            "96/12 = 8 = r³, so r = 2. Then the third term is a r² = 4a = 12, giving a = 3.\n"
            "The sum of eight terms is a(r⁸ - 1)/(r - 1) = 3(256 - 1)/1 = 765.\n"
            "Answer: 765."
        ),
        shortcut=(
            "Dividing two given terms removes the first term and leaves a power of the ratio, so the "
            "ratio falls out first."
        ),
        trap=(
            "Using r³ = 8 to conclude r = 8/3, or summing seven terms. The eighth term alone "
            "contributes 3 x 128 = 384."
        ),
    ),
    dict(
        id="fl4-mc-17", section="qa-mcq", qtype="mcq", topic="Number System — HCF and LCM",
        difficulty="Easy",
        prompt=(
            "The HCF of two numbers is 12 and their LCM is 336. If one of the numbers is 84, the "
            "other is"
        ),
        options=["48", "36", "56", "42"],
        answer=0,
        explanation=(
            "For any two numbers, HCF x LCM = product of the numbers.\n"
            "So 12 x 336 = 84 x k, giving k = 4032/84 = 48.\n"
            "Check: HCF(84, 48) = 12 and LCM(84, 48) = 336.\n"
            "Answer: 48."
        ),
        shortcut=(
            "HCF x LCM = product is the fastest route whenever two of the four quantities are given."
        ),
        trap=(
            "Dividing the LCM by the HCF to get 28 and then guessing a multiple of 12 near it. The "
            "rule is about the product of the numbers, not about the two statistics."
        ),
    ),
    dict(
        id="fl4-mc-18", section="qa-mcq", qtype="mcq", topic="Indices — Magnitude",
        difficulty="Hard",
        prompt=(
            "The number of digits in the decimal representation of 2 raised to the power 50 is"
        ),
        options=["16", "15", "17", "14"],
        answer=0,
        explanation=(
            "A number N has d digits where d = floor(log base 10 of N) + 1.\n"
            "log base 10 of 2⁵⁰ = 50 x 0.30103 = 15.0515.\n"
            "So the number has floor(15.0515) + 1 = 16 digits.\n"
            "Answer: 16."
        ),
        shortcut=(
            "Estimate with 2¹⁰ = 1024, roughly 10³. Then 2⁵⁰ = (2¹⁰)⁵ is about 10¹⁵, and "
            "because each factor of 1024 is 2.4 per cent above 1000, five of them push past 10¹⁵ "
            "into the 16-digit range."
        ),
        trap=(
            "Answering 15 by rounding the logarithm down and forgetting the plus one. Or answering "
            "17 by treating 2⁵⁰ as larger than it is."
        ),
    ),
    dict(
        id="fl4-mc-19", section="qa-mcq", qtype="mcq", topic="Mensuration — Recasting",
        difficulty="Medium",
        prompt=(
            "A solid cylinder of radius 6 cm and height 10 cm is melted and recast into spheres of "
            "radius 3 cm. The number of spheres formed is"
        ),
        options=["10", "12", "8", "9"],
        answer=0,
        explanation=(
            "Volume of the cylinder is pi x 36 x 10 = 360 pi.\n"
            "Volume of one sphere is (4/3) pi x 27 = 36 pi.\n"
            "So the number of spheres is 360/36 = 10.\n"
            "Answer: 10."
        ),
        shortcut=(
            "Recasting questions are pure volume conservation, and the factor of pi cancels "
            "immediately. Compare 36 x 10 with (4/3) x 27."
        ),
        trap=(
            "Using the surface area instead of the volume, or forgetting the 4/3 and getting 13 "
            "spheres from 360/27."
        ),
    ),
    dict(
        id="fl4-mc-20", section="qa-mcq", qtype="mcq", topic="Algebra — Modulus",
        difficulty="Hard",
        prompt=(
            "The number of real values of x satisfying the equation |x - 2| + |x + 3| = 5 is"
        ),
        options=["infinitely many", "1", "2", "0"],
        answer=0,
        explanation=(
            "The sum of distances from x to 2 and to -3 is at least the distance between 2 and -3, "
            "which is 5.\n"
            "Equality holds exactly when x lies between the two points, that is for every x in "
            "[-3, 2].\n"
            "That is a whole interval, so there are infinitely many real solutions.\n"
            "Answer: infinitely many."
        ),
        shortcut=(
            "Read a sum of moduli as a sum of distances. Equality with the distance between the "
            "points happens on the segment joining them, not at a point."
        ),
        trap=(
            "Solving the two linear cases and reporting 2 solutions. The cases give the endpoints of "
            "the interval, and every interior point also satisfies the equation."
        ),
    ),
    dict(
        id="fl4-mc-21", section="qa-mcq", qtype="mcq", topic="Matrices — Determinants",
        difficulty="Medium",
        prompt=(
            "If A is a 3 x 3 matrix with determinant 5, then the determinant of 2A is"
        ),
        options=["40", "10", "15", "80"],
        answer=0,
        explanation=(
            "Multiplying a 3 x 3 matrix by the scalar 2 multiplies every one of its three rows by 2, "
            "and a determinant is linear in each row.\n"
            "So det(2A) = 2³ x det(A) = 8 x 5 = 40.\n"
            "Answer: 40."
        ),
        shortcut="For an n x n matrix, det(kA) = kⁿ det(A). The exponent is the order, not one.",
        trap=(
            "Answering 10 by multiplying the determinant by 2 once. Each row contributes a factor of "
            "2, and there are three rows."
        ),
    ),
    dict(
        id="fl4-mc-22", section="qa-mcq", qtype="mcq", topic="Arithmetic — Compound Interest",
        difficulty="Medium",
        prompt=(
            "A sum of money doubles itself in 5 years at compound interest. In how many years will it "
            "become eight times itself?"
        ),
        options=["15", "10", "20", "25"],
        answer=0,
        explanation=(
            "Doubling once takes 5 years, and 8 = 2³, so the money must triple its doubling.\n"
            "Three doubling periods of 5 years each give 15 years.\n"
            "Answer: 15."
        ),
        shortcut=(
            "Under compound growth, the number of doublings adds. Eight times is three doublings, so "
            "multiply the doubling time by three."
        ),
        trap=(
            "Scaling linearly from the money instead: eight times the money in 8 x 5 = 40 years, or "
            "confusing 8 times with 3 times and answering 10."
        ),
    ),
    dict(
        id="fl4-mc-23", section="qa-mcq", qtype="mcq", topic="Ratio and Proportion",
        difficulty="Easy",
        prompt=(
            "If a : b = 2 : 3 and b : c = 4 : 5, then a : c equals"
        ),
        options=["8 : 15", "2 : 5", "3 : 5", "5 : 8"],
        answer=0,
        explanation=(
            "Make b common. The first ratio gives b = 3k, the second gives b = 4m, so take the LCM "
            "of 3 and 4, which is 12.\n"
            "Then a : b : c = 8 : 12 : 15, so a : c = 8 : 15.\n"
            "Answer: 8 : 15."
        ),
        shortcut=(
            "Chain the ratios by making the shared term equal, then read off the two ends."
        ),
        trap=(
            "Multiplying the two ratios term by term to get 8 : 15 by luck is fine, but cancelling "
            "the 3 and 4 to 3 : 5 or 2 : 5 is not: b occupies different positions in the two ratios."
        ),
    ),
    dict(
        id="fl4-mc-24", section="qa-mcq", qtype="mcq", topic="Statistics — Mean",
        difficulty="Medium",
        prompt=(
            "The mean of five numbers is 20. When one number is removed, the mean of the remaining "
            "four is 22. The number removed is"
        ),
        options=["12", "8", "15", "20"],
        answer=0,
        explanation=(
            "The original total is 5 x 20 = 100.\n"
            "The remaining total is 4 x 22 = 88.\n"
            "So the number removed is 100 - 88 = 12.\n"
            "Answer: 12."
        ),
        shortcut=(
            "Two means and two counts give two totals; the removed value is their difference."
        ),
        trap=(
            "Answering 2, the difference of the means, without scaling each mean by its own count."
        ),
    ),
    dict(
        id="fl4-mc-25", section="qa-mcq", qtype="mcq", topic="Geometry — Polygons",
        difficulty="Easy",
        prompt=(
            "The number of diagonals of a polygon with 12 sides is"
        ),
        options=["54", "66", "72", "60"],
        answer=0,
        explanation=(
            "Every pair of vertices defines either a side or a diagonal. There are C(12, 2) = 66 "
            "pairs.\n"
            "Twelve of those pairs are the sides themselves, so the diagonals number 66 - 12 = 54.\n"
            "Answer: 54."
        ),
        shortcut=(
            "Use n(n - 3)/2 directly: 12 x 9 / 2 = 54."
        ),
        trap=(
            "Answering 66, which counts every pair of vertices including the twelve sides. The "
            "formula n(n - 3)/2 already removes the sides."
        ),
    ),
    # ---------------- caselet 26-30 ----------------
    dict(
        id="fl4-mc-26", section="qa-mcq", qtype="mcq", topic="Data Interpretation — Selectivity",
        difficulty="Medium", passage=CASE,
        prompt=(
            "Across all four branches together, the number of applications per student admitted, to "
            "one decimal place, is"
        ),
        options=["6.2", "6.7", "7.2", "7.6"],
        answer=0,
        explanation=(
            "Total applications are 1200 + 900 + 1500 + 600 = 4200.\n"
            "Total admitted are 240 + 150 + 200 + 90 = 680.\n"
            "The ratio is 4200/680 = 6.176..., which rounds to 6.2.\n"
            "Answer: 6.2."
        ),
        shortcut=(
            "Add the columns first, divide once. Averaging the four per-branch ratios would weight a "
            "small branch as heavily as a large one."
        ),
        trap=(
            "Averaging the four branch-level ratios 5.0, 6.0, 7.5 and 6.7 to get about 6.3, or "
            "rounding 6.176 up to 6.2 correctly but starting from the wrong totals."
        ),
    ),
    dict(
        id="fl4-mc-27", section="qa-mcq", qtype="mcq", topic="Data Interpretation — Weighted Mean",
        difficulty="Medium", passage=CASE,
        prompt=(
            "The average score of all admitted students across the four branches, weighted by the "
            "number admitted, is closest to"
        ),
        options=["70.4", "68.8", "72.1", "74.0"],
        answer=0,
        explanation=(
            "Multiply each branch's average score by its admitted count: 240 x 72 = 17280, 150 x 68 "
            "= 10200, 200 x 75 = 15000, 90 x 60 = 5400.\n"
            "The total is 47880, and the admitted total is 680.\n"
            "47880/680 = 70.41, which to one decimal place is 70.4.\n"
            "Answer: 70.4."
        ),
        shortcut=(
            "A weighted mean is a ratio of totals. Never average the four scores equally, because "
            "Indore admitted nearly three times as many as Jaipur."
        ),
        trap=(
            "The unweighted mean of 72, 68, 75 and 60 is 68.75, which is one of the options. It is "
            "the answer to a question nobody asked."
        ),
    ),
    dict(
        id="fl4-mc-28", section="qa-mcq", qtype="mcq", topic="Data Interpretation — Percentage",
        difficulty="Medium", passage=CASE,
        prompt=(
            "The percentage of applications admitted at Bhopal exceeds the corresponding percentage "
            "at Pune by approximately"
        ),
        options=["3.3 percentage points", "6.0 percentage points", "1.5 percentage points",
                 "8.3 percentage points"],
        answer=0,
        explanation=(
            "Bhopal: 150/900 = 16.67 per cent. Pune: 200/1500 = 13.33 per cent.\n"
            "Bhopal is the higher of the two, and the gap is 16.67 - 13.33 = 3.34 percentage "
            "points.\n"
            "Answer: 3.3 percentage points."
        ),
        shortcut=(
            "Percentage points are differences of percentages, not percentage changes. Compute each "
            "rate, then subtract the smaller from the larger."
        ),
        trap=(
            "Reporting a relative change of 25 per cent between the two rates, which measures "
            "something else entirely, or taking the difference in the wrong direction and calling "
            "it negative."
        ),
    ),
    dict(
        id="fl4-mc-29", section="qa-mcq", qtype="mcq", topic="Data Interpretation — Ratio",
        difficulty="Easy", passage=CASE,
        prompt=(
            "The number admitted at Indore, set against the number admitted at Jaipur, is in the "
            "ratio"
        ),
        options=["8 : 3", "3 : 8", "4 : 3", "8 : 5"],
        answer=0,
        explanation=(
            "Indore admitted 240 and Jaipur admitted 90.\n"
            "240 : 90 divides by 30 to give 8 : 3.\n"
            "Answer: 8 : 3."
        ),
        shortcut="Divide both counts by their HCF, which is 30 here.",
        trap=(
            "Reading the application counts 1200 and 600 instead of the admitted counts, which would "
            "give 2 : 1."
        ),
    ),
    dict(
        id="fl4-mc-30", section="qa-mcq", qtype="mcq", topic="Data Interpretation — Combined",
        difficulty="Medium", passage=CASE,
        prompt=(
            "If Bhopal's admitted count rose by 20 per cent while its applications stayed the same, "
            "its new admission rate would be approximately"
        ),
        options=["20.0%", "16.7%", "18.4%", "22.5%"],
        answer=0,
        explanation=(
            "Bhopal currently admits 150 of 900, a rate of 16.67 per cent.\n"
            "A 20 per cent rise in admissions gives 150 x 1.2 = 180 admitted.\n"
            "The new rate is 180/900 = 20 per cent.\n"
            "Answer: 20.0%."
        ),
        shortcut=(
            "When applications are unchanged, the rate scales by the same factor as the admissions: "
            "16.67 x 1.2 = 20."
        ),
        trap=(
            "Adding 20 percentage points to 16.67 to get 36.7, or reporting 16.7 because the "
            "applications did not change. The rate must move when the numerator moves."
        ),
    ),
]
