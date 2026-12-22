"""Replace the retired easy-floor short answers in Indore Mocks 03–08 and 10.

The 2025–26 papers contain 0–7% easy short answers, not the 40% that an old
mock-writing rule required. These are original, multi-step replacements drawn
from the patterns in docs/indore-pyq-analysis.md: reverse percentage chains,
mean updates, equal-distance motion, symmetric roots, conditioned counting,
and geometry with a hidden relation. Two easy items per affected paper remain
as bankable starts; the rest of each section is brought back toward the paper.

Each record is keyed to the stable question ID so a rebuild cannot silently
lose a replacement or put it in a different mock.
"""
from __future__ import annotations

REPLACEMENTS = {
    "ind1-sa-01": {
        "topic": "Arithmetic — Percentages",
        "prompt": ("An article costs Rs 1000. Its marked price is 25% above cost. "
                   "A sale applies two successive discounts, first 10% and then "
                   "20%. What is the percentage loss on the cost price?"),
        "answerText": "10",
        "explanation": ("Take cost as Rs 1000. The marked price is Rs 1250; after "
                        "the first discount it is Rs 1125, and after the second it "
                        "is Rs 900. The final price is Rs 100 below cost, so the "
                        "loss is 10% of cost."),
    },
    "ind1-sa-05": {
        "topic": "Arithmetic — Averages",
        "prompt": ("The mean of 18 observations is 24. Two observations, 19 and 31, "
                   "are replaced by x and x + 8, and the mean rises by 2. What is x?"),
        "answerText": "39",
        "explanation": ("The original total is 18 × 24 = 432. A rise of 2 in the "
                        "mean adds 18 × 2 = 36, so the new total is 468. The two "
                        "new observations sum to 2x + 8, while the old pair summed "
                        "to 50: 432 − 50 + 2x + 8 = 468, giving x = 39."),
    },
    "ind1-sa-06": {
        "topic": "Arithmetic — Speed, Time & Distance",
        "prompt": ("A driver covers the first half of a route at 30 km/h and the "
                   "second half at 60 km/h. A 12-minute stop is included in a total "
                   "elapsed time of 3 hours. How long is the entire route, in km?"),
        "answerText": "112",
        "explanation": ("If the total route length is D, each half is D/2. The "
                        "driving time is therefore D/60 + D/120 = D/40 hours. The "
                        "stop takes 12/60 = 1/5 hour, so D/40 + 1/5 = 3. Hence "
                        "D = 112 km."),
    },
    "ind1-sa-08": {
        "topic": "Algebra — Linear Equations",
        "prompt": ("Three pens and two notebooks cost Rs 94; two pens and five "
                   "notebooks cost Rs 136. If p and n are the respective prices of "
                   "one pen and one notebook, what is 5p − 2n?"),
        "answerText": "50",
        "explanation": ("The equations are 3p + 2n = 94 and 2p + 5n = 136. "
                        "Eliminating n gives p = 18, and then n = 20. Therefore "
                        "5p − 2n = 90 − 40 = 50."),
    },
    "ind1-sa-09": {
        "topic": "Algebra — Quadratics & Polynomials",
        "prompt": ("The roots α and β of x² − 7x + 1 = 0 are not to be solved "
                   "individually. What is α⁶ + β⁶?"),
        "answerText": "103682",
        "explanation": ("Each root r satisfies r² = 7r − 1, so the power sums "
                        "Sₙ = αⁿ + βⁿ obey Sₙ = 7Sₙ₋₁ − Sₙ₋₂. Starting with "
                        "S₀ = 2 and S₁ = 7 gives S₂ = 47, S₃ = 322, S₄ = 2207, "
                        "S₅ = 15127 and S₆ = 103682."),
        "shortcut": ("Multiply the quadratic equation by successive powers of "
                     "each root to get one recurrence for both power sums."),
        "trap": ("Using (α + β)⁶ alone ignores the mixed terms and does not "
                 "equal α⁶ + β⁶."),
    },
    "ind2-sa-01": {
        "topic": "Arithmetic — Percentages",
        "prompt": ("Two articles are sold for the same Rs 400 each. The first is "
                   "sold at a 25% profit and the second at a 20% loss. By how many "
                   "rupees does the cost price of the second exceed that of the "
                   "first?"),
        "answerText": "180",
        "explanation": ("For the first article, Rs 400 is 125% of cost, so its "
                        "cost is Rs 320. For the second, Rs 400 is 80% of cost, so "
                        "its cost is Rs 500. The difference is Rs 180."),
    },
    "ind2-sa-05": {
        "topic": "Arithmetic — Averages",
        "prompt": ("The mean of 15 scores is 64. Scores 52 and 71 are replaced by "
                   "x and x + 7, raising the mean to 66. Find x."),
        "answerText": "73",
        "explanation": ("The total rises by 15 × 2 = 30. The old pair totals 123 "
                        "and the new pair totals 2x + 7, so 2x + 7 − 123 = 30. "
                        "Hence x = 73."),
    },
    "ind2-sa-07": {
        "topic": "Arithmetic — Speed, Time & Distance",
        "prompt": ("A vehicle travels two equal legs at 12 km/h and 18 km/h, then "
                   "stops for 10 minutes. The full journey takes 310 minutes. How "
                   "many kilometres does it travel?"),
        "answerText": "72",
        "explanation": ("Subtract the 10-minute stop: the driving time is 300 "
                        "minutes, or 5 hours. If each leg is d km, then d/12 + "
                        "d/18 = 5, so 5d/36 = 5 and d = 36. The total distance "
                        "is 2d = 72 km."),
    },
    "ind2-sa-09": {
        "topic": "Algebra — Quadratics & Polynomials",
        "prompt": ("If α and β are the roots of x² − 10x + 1 = 0, what is "
                   "α⁴ + β⁴? Do not solve for either root."),
        "answerText": "9602",
        "explanation": ("Vieta gives α + β = 10 and αβ = 1. Thus α² + β² = "
                        "10² − 2 = 98, and α⁴ + β⁴ = (α² + β²)² − 2(αβ)² = "
                        "98² − 2 = 9602."),
    },
    "ind3-sa-01": {
        "topic": "Arithmetic — Profit & Loss",
        "prompt": ("A trader buys two articles at the same cost price. He gains "
                   "40% on one and loses 20% on the other. The combined gain is "
                   "Rs 600. What was the cost price of each article?"),
        "answerText": "3000",
        "explanation": ("If each article costs C, the two selling prices total "
                        "1.4C + 0.8C = 2.2C, against a total cost of 2C. The gain "
                        "is 0.2C = 600, so C = Rs 3000."),
    },
    "ind3-sa-05": {
        "topic": "Arithmetic — Interest (SI & CI)",
        "prompt": ("At 8% per annum, the difference between compound interest "
                   "and simple interest for two years is Rs 64. Find the principal."),
        "answerText": "10000",
        "explanation": ("For two years, the excess of compound over simple "
                        "interest is the interest on the first year's interest: "
                        "P × (8/100)² = 0.0064P. Setting this to 64 gives "
                        "P = Rs 10,000."),
    },
    "ind3-sa-06": {
        "topic": "Arithmetic — Averages",
        "prompt": ("The mean of 18 numbers is 24. Removing one number x leaves "
                   "17 numbers with mean 23. If a number y is then added to those "
                   "17 numbers to make the mean of all 18 numbers equal to 25, "
                   "what is y − x?"),
        "answerText": "18",
        "explanation": ("The original sum is 432, so x = 432 − 17 × 23 = 41. "
                        "The new total must be 18 × 25 = 450; the 17 retained "
                        "numbers sum to 391, so y = 59. Therefore y − x = 18."),
    },
    "ind3-sa-08": {
        "topic": "Algebra — Linear Equations",
        "prompt": ("Three pens and four notebooks cost Rs 96. Five pens and two "
                   "notebooks cost Rs 90. If p and n are the unit prices, what is "
                   "the cost of four pens and three notebooks?"),
        "answerText": "93",
        "explanation": ("Solving 3p + 4n = 96 and 5p + 2n = 90 gives p = 12 and "
                        "n = 15. The requested bundle costs 4 × 12 + 3 × 15 = 93."),
    },
    "ind6-sa-04": {
        "topic": "Arithmetic — Profit & Loss",
        "prompt": ("Two articles have the same cost price. One is sold at a 20% "
                   "profit and the other at a 10% loss. The combined gain is "
                   "Rs 600. What is the cost price of each article?"),
        "answerText": "6000",
        "explanation": ("If each costs C, the net gain is 0.20C − 0.10C = 0.10C. "
                        "Since that gain is Rs 600, C = Rs 6000."),
    },
    "ind6-sa-05": {
        "topic": "Arithmetic — Interest (SI & CI)",
        "prompt": ("A sum is invested at 10% per annum, compounded annually. "
                   "After three years, the compound interest exceeds the simple "
                   "interest by Rs 310. Find the principal."),
        "answerText": "10000",
        "explanation": ("For three years at 10%, compound interest is "
                        "0.331P and simple interest is 0.300P. Their difference "
                        "is 0.031P = 310, giving P = Rs 10,000."),
    },
    "ind6-sa-07": {
        "topic": "Arithmetic — Speed, Time & Distance",
        "prompt": ("A courier travels two equal legs at 24 km/h and 36 km/h and "
                   "stops for 15 minutes. The total elapsed time is 265 minutes. "
                   "Find the total distance travelled."),
        "answerText": "120",
        "explanation": ("Driving time is 265 − 15 = 250 minutes = 25/6 hours. "
                        "If each leg is d km, then d/24 + d/36 = 5d/72 = 25/6, "
                        "so d = 60 km. Total distance is 120 km."),
    },
    "ind6-sa-08": {
        "topic": "Algebra — Linear Equations",
        "prompt": ("Three pens and four notebooks cost Rs 96, while five pens "
                   "and two notebooks cost Rs 90. If their unit prices are p and n, "
                   "what is 2p + 5n?"),
        "answerText": "99",
        "explanation": ("Solving 3p + 4n = 96 and 5p + 2n = 90 gives p = 12 and "
                        "n = 15. Hence 2p + 5n = 24 + 75 = 99."),
    },
    "ind6-sa-09": {
        "topic": "Algebra — Quadratics & Polynomials",
        "prompt": ("The roots α and β of x² − 5x + 3 = 0 are not to be found "
                   "individually. What is α⁴ + β⁴?"),
        "answerText": "343",
        "explanation": ("Vieta gives α + β = 5 and αβ = 3. First, α² + β² = "
                        "25 − 6 = 19. Then α⁴ + β⁴ = 19² − 2(3²) = 361 − 18 = 343."),
    },
    "ind6-sa-11": {
        "topic": "Geometry — Triangles & Similarity",
        "prompt": ("A right triangle has legs 9 cm and 12 cm. A similar triangle "
                   "has perimeter 84 cm. What is its area in square centimetres?"),
        "answerText": "294",
        "explanation": ("The original hypotenuse is 15, so its perimeter is 36. "
                        "The scale factor is 84/36 = 7/3. The original area is 54, "
                        "and areas scale by the square of the factor: "
                        "54 × (7/3)² = 294."),
    },
    "ind7-sa-03": {
        "topic": "Arithmetic — Mixtures & Alligation",
        "prompt": ("A 40-litre mixture contains milk and water in the ratio 3:1. "
                   "How many litres of water must be added so that the ratio of "
                   "milk to water becomes 3:2?"),
        "answerText": "10",
        "explanation": ("Initially there are 30 litres of milk and 10 litres of "
                        "water. For a 3:2 ratio, 30 litres of milk must correspond "
                        "to 20 litres of water, so add 10 litres."),
    },
    "ind7-sa-04": {
        "topic": "Arithmetic — Interest",
        "prompt": ("A sum invested at compound interest, compounded annually, doubles "
                   "in three years. At the same annual rate, by what percentage "
                   "does it grow in six years?"),
        "answerText": "300",
        "explanation": ("If the amount doubles in each three-year period, after "
                        "six years it is four times the principal. The increase is "
                        "three times the principal, or 300%."),
    },
    "ind7-sa-09": {
        "topic": "Geometry — Polygons",
        "prompt": ("Each interior angle of a regular polygon is five times its "
                   "exterior angle. How many sides does it have?"),
        "answerText": "12",
        "explanation": ("An interior angle and its exterior angle sum to 180°. "
                        "If the exterior angle is e, then 5e + e = 180°, so e = 30°. "
                        "The exterior angles sum to 360°, giving 360/30 = 12 sides."),
    },
    "ind7-sa-10": {
        "topic": "Number System — Divisors",
        "prompt": ("A number is 2⁴ × 3³ × 5². How many of its positive divisors "
                   "are perfect squares but not perfect cubes?"),
        "answerText": "11",
        "explanation": ("For a square divisor, the exponents of 2, 3 and 5 can be "
                        "0,2,4; 0,2; and 0,2 respectively, giving 3 × 2 × 2 = 12. "
                        "A divisor among these is also a cube only when each "
                        "exponent is a multiple of 6; within these ranges only "
                        "(0,0,0) qualifies. Exclude 1: 12 − 1 = 11."),
    },
    "ind8-sa-01": {
        "topic": "Arithmetic — Percentages",
        "prompt": ("A shirt is marked at Rs 1240. A customer receives a 25% "
                   "discount, followed by a further 20% discount on the reduced "
                   "price. How many rupees less than the marked price does the "
                   "customer pay?"),
        "answerText": "496",
        "explanation": ("After the discounts the price is 1240 × 0.75 × 0.80 = "
                        "Rs 744. The reduction from the marked price is 1240 − 744 = "
                        "Rs 496."),
    },
    "ind8-sa-02": {
        "topic": "Arithmetic — Simple Interest",
        "prompt": ("On a principal invested for two years at 8% per annum, interest "
                   "compounded annually exceeds simple interest by Rs 48. Find "
                   "the principal."),
        "answerText": "7500",
        "explanation": ("For two years the difference is interest on the first "
                        "year's interest: P × (8/100)² = 0.0064P. Thus "
                        "0.0064P = 48 and P = Rs 7500."),
    },
    "ind8-sa-03": {
        "topic": "Geometry — Circles",
        "prompt": ("Two parallel chords of a circle have lengths 16 cm and 12 cm. "
                   "They lie on the same side of the centre, and the distance "
                   "between them is 2 cm. Find the radius of the circle."),
        "answerText": "10",
        "explanation": ("Let the distances of the longer and shorter chords from "
                        "the centre be x and x + 2. Their half-lengths are 8 and 6, "
                        "so r² = x² + 64 = (x + 2)² + 36. Hence 4x = 24, x = 6, "
                        "and r² = 100; therefore r = 10 cm."),
    },
    "ind8-sa-05": {
        "topic": "Algebra — Functions",
        "prompt": ("Let f(x) = x² − 2 and g(x) = x + 1. Find "
                   "f(g(−3)) + g(f(2))."),
        "answerText": "5",
        "explanation": ("g(−3) = −2, so f(g(−3)) = f(−2) = 2. Also "
                        "f(2) = 2 and g(f(2)) = 3. The sum is 5."),
    },
    "ind10-sa-01": {
        "topic": "Arithmetic — Averages",
        "prompt": ("The mean of seven numbers is 18. One number is removed, "
                   "leaving six numbers with mean 16. What number must be added "
                   "to those six numbers to make the mean of the resulting seven "
                   "numbers equal to 20?"),
        "answerText": "44",
        "explanation": ("The six retained numbers sum to 6 × 16 = 96. A mean of "
                        "20 for seven numbers requires a total of 140, so the "
                        "added number is 140 − 96 = 44."),
    },
    "ind10-sa-02": {
        "topic": "Arithmetic — Percentages",
        "prompt": ("After a 25% increase and then a 10% reduction, an item's "
                   "price is Rs 900. What was its original price?"),
        "answerText": "800",
        "explanation": ("The combined multiplier is 1.25 × 0.90 = 1.125. If the "
                        "original price is P, then 1.125P = 900, so P = Rs 800."),
    },
    "ind10-sa-03": {
        "topic": "Geometry — Coordinate Geometry",
        "prompt": ("A line cuts the positive coordinate axes at A(a,0) and B(0,b) "
                   "and passes through (1,2). It is given that 1/a + 1/b = "
                   "3/4. What is the area of triangle OAB?"),
        "answerText": "4",
        "explanation": ("The intercept form gives 1/a + 2/b = 1. Subtracting "
                        "1/a + 1/b = 3/4 gives 1/b = 1/4, so b = 4; then "
                        "1/a = 1/2, so a = 2. The triangle's area is "
                        "ab/2 = 2 × 4/2 = 4."),
    },
    "ind10-sa-04": {
        "topic": "Arithmetic — Percentages",
        "prompt": ("A listed price is reduced by successive discounts of 10% and "
                   "20%. The customer pays Rs 2160. What was the listed price?"),
        "answerText": "3000",
        "explanation": ("The final price is 0.9 × 0.8 = 0.72 of the listed price. "
                        "Thus the listed price is 2160/0.72 = Rs 3000."),
    },
}

def apply(items: list[dict], paper: int) -> None:
    """Replace one paper's named short answers, failing if an ID went missing."""
    by_id = {item["id"]: item for item in items}
    wanted = {qid: spec for qid, spec in REPLACEMENTS.items()
              if qid.startswith(f"ind{paper}-sa-")}
    missing = sorted(set(wanted) - set(by_id))
    if missing:
        raise SystemExit("short-answer replacement IDs missing from build: " + ", ".join(missing))
    for qid, spec in wanted.items():
        item = by_id[qid]
        for key, value in spec.items():
            item[key] = value
        item["difficulty"] = "Moderate"
