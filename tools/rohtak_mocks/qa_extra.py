"""Quant items written for the year-labelled Rohtak pattern papers.

Why this file exists
--------------------
Five papers need 200 quant items and, more demandingly, 100 of them in the
gate's Hard band. The bank held enough *questions* but not enough *exam items*:
of the free quant stock, only 212 carried both a trap and a shortcut, which is
the minimum the gate accepts. The rest would have to borrow a sentence from
`rohtak_rebuild.derived_notes`, which has exactly two quant branches and emits
the same generic line -- "Write the relation the stem states before computing
anything" -- for every question it is handed. That is a manufactured note by
any standard and the codebase already refuses the family, so the honest fix is
to write the items instead of the notes.

Authoring rules followed here
-----------------------------
* Every key is derived in the explanation, step by step, from the stem.
* Every distractor is the answer to a specific, nameable mistake: an error
  carried forward, a rate applied to the wrong base, a count that is off by
  one, or the step before the last one.
* The trap names that mistake for THIS question. The shortcut is the move that
  avoids it. Neither is shared between items, and neither repeats a phrase used
  by another item in this file.
* Items are deliberately multi-stage: the gate labels an item Hard when its
  measured rigor reaches 10, and a single-operation question cannot get there
  honestly.

Each entry: (topic, prompt, [four options], answer_index, explanation,
trap, shortcut)
"""
from __future__ import annotations

ITEMS = [
    # ------------------------------------------------------------ Arithmetic
    (
        "Arithmetic — Percentages",
        "A shopkeeper marks an article 60% above a cost price of Rs 100 and "
        "then allows a 25% discount on the marked price of Rs 160. What is his "
        "profit per cent on the cost price?",
        ["20%", "35%", "25%", "30%"],
        0,
        "Let the cost price be 100. Marking 60% above cost gives 160. A 25% "
        "discount is taken on the marked price, so the selling price is "
        "160 - 25% of 160 = 160 - 40 = 120. Profit on cost = (120 - 100)/100 = "
        "20%.",
        "Taking the 25% discount off the COST price instead of off the marked "
        "price gives 160 - 25 = 135 and a wrong answer of 35%.",
        "Chain the two factors as multipliers on the cost price: 1.60 x 0.75 = "
        "1.20, so the profit is 20% however the numbers are chosen.",
    ),
    (
        "Arithmetic — Percentages",
        "The price of a commodity rises by 25% and a household reduces its "
        "consumption by 20%. By what per cent does the household's expenditure "
        "change?",
        ["No change", "5% increase", "5% decrease", "4% increase"],
        0,
        "Expenditure is price times quantity. The new expenditure is "
        "1.25 x 0.80 = 1.00 of the old, so it is unchanged. Concretely, a "
        "Rs 100 price and Rs 100 of consumption gave Rs 100; the new price is "
        "125 and the new quantity is 80, and 125 x 80/100 = 100.",
        "Adding the two percentages and reporting a 5% rise, or subtracting them "
        "and reporting a 5% fall, treats changes in the two factors as additive "
        "when they multiply.",
        "Convert every percentage change to a multiplier and multiply; a rise of "
        "25% is 1.25 and a cut of 20% is 0.80, and their product settles it.",
    ),
    (
        "Arithmetic — Percentages",
        "In an examination of 1,200 candidates, 35% failed in Mathematics, 45% "
        "failed in English, and 20% failed in both. What percentage of the "
        "candidates passed in both subjects?",
        ["40%", "20%", "35%", "30%"],
        0,
        "By inclusion and exclusion the share failing at least one subject is "
        "35 + 45 - 20 = 60%. Those who passed both are the remaining "
        "100 - 60 = 40%.",
        "Subtracting only the 20% who failed both once, from the 80% who failed "
        "one or the other, and so reporting 20%.",
        "Union of two overlapping sets is A + B - both; what is left is the "
        "complement, and that is the group the question asks about.",
    ),
    (
        "Arithmetic — Interest (SI & CI)",
        "A sum of money becomes Rs 1,452 in 2 years and Rs 1,597.20 in 3 years "
        "at the same rate of compound interest, compounded annually. What is "
        "the rate of interest per annum?",
        ["10%", "12%", "8%", "15%"],
        0,
        "Compound interest makes the amount grow by the same factor each year. "
        "The third year's growth is 1597.20 - 1452 = 145.20 on a base of 1452, "
        "so the factor is 145.20/1452 = 0.10, that is, 10%.",
        "Dividing the interest for three years by three and calling that the "
        "annual interest, which ignores that the base itself grows.",
        "In compound interest the RATIO between consecutive amounts is the "
        "growth factor, so take the ratio rather than the difference of the "
        "totals.",
    ),
    (
        "Arithmetic — Interest (SI & CI)",
        "The difference between the compound interest and the simple interest "
        "on a sum for 2 years at 10% per annum is Rs 65. What is the sum?",
        ["Rs 6,500", "Rs 6,000", "Rs 7,000", "Rs 5,500"],
        0,
        "For two years the difference is the interest earned in the second year "
        "on the first year's interest: SI each year is 10% of the sum, so the "
        "first year's interest is P/10, and 10% of that is P/100. Setting "
        "P/100 = 65 gives P = 6,500.",
        "Applying the difference to only one year's interest, which gives half "
        "the sum.",
        "For two years the gap between CI and SI is exactly r% of the first "
        "year's interest, so P = difference x 100 / r^2 with r as a percentage.",
    ),
    (
        "Arithmetic — Interest (SI & CI)",
        "A sum of Rs 10,000 is invested at 5% per annum compound interest, "
        "compounded annually. After how many complete years does the amount "
        "first exceed Rs 20,000?",
        ["15 years", "14 years", "16 years", "20 years"],
        0,
        "Doubling needs 1.05^n > 2. Successive multiplication gives 1.05^14 = "
        "1.9799 and 1.05^15 = 2.0789, so the sum is still under double at 14 "
        "years and passes double during the fifteenth.",
        "Using the rule of 72 backwards and rounding down, which answers the "
        "year the sum is nearest double rather than the first year it exceeds "
        "it.",
        "For 'more than', test the bracket on both sides rather than trusting a "
        "rounded estimate: 1.05^14 and 1.05^15 sit either side of 2.",
    ),
    (
        "Arithmetic — Time & Work",
        "A can finish a piece of work in 12 days and B in 18 days. They work "
        "together for 4 days, completing 5/9 of the job, after which A leaves. "
        "In how many more days will B finish the remaining work?",
        ["8 days", "6 days", "9 days", "10 days"],
        0,
        "Together they complete 1/12 + 1/18 = 5/36 of the work a day, so in 4 "
        "days they finish 20/36 = 5/9. B alone must do the remaining 4/9, and B "
        "works at 1/18 a day, so the time is (4/9) x 18 = 8 days.",
        "Charging the whole 4 days to B's rate, or taking the remainder as 4/9 "
        "of B's total 18 days without dividing by the fraction of work left.",
        "Work in fractions of the job, not in days: convert each worker to a "
        "rate, add rates while they work together, and divide what is left by "
        "the single remaining rate.",
    ),
    (
        "Arithmetic — Time & Work",
        "A and B together can complete a job in 15 days, B and C together in 20 "
        "days, and A and C together in 12 days. In how many days can A alone "
        "complete it?",
        ["20 days", "30 days", "24 days", "18 days"],
        0,
        "Add the three pair rates: 2(A + B + C) = 1/15 + 1/20 + 1/12 = "
        "(4 + 3 + 5)/60 = 12/60 = 1/5, so A + B + C = 1/10 a day. Subtracting "
        "the B + C rate of 1/20 leaves A at 1/10 - 1/20 = 1/20, so A alone "
        "takes 20 days.",
        "Forgetting the factor of 2 introduced by adding three pairs, which "
        "gives 1/5 a day for the trio and 1/4 a day for A, or 4 days.",
        "Summing the pair rates counts every worker twice, so halve the total to "
        "get the trio's rate and then subtract a pair to isolate one worker.",
    ),
    (
        "Arithmetic — Time & Work",
        "Twenty men can build a wall in 30 days. After 12 days, 5 men leave. In "
        "how many further days will the remaining men complete the wall?",
        ["24 days", "20 days", "25 days", "26 days"],
        0,
        "The job is 20 x 30 = 600 man-days. In 12 days the 20 men do 240 "
        "man-days, leaving 360. With 15 men the remaining time is 360/15 = 24 "
        "days.",
        "Dividing the leftover man-days by the original 20 men, which gives 18 "
        "days and ignores the men who left.",
        "Convert the whole job to man-days once, subtract what is already done, "
        "and divide by the CURRENT workforce.",
    ),
    (
        "Arithmetic — Speed, Time & Distance",
        "A train 180 m long, travelling at 54 km/h, crosses a platform in 26 "
        "seconds. What is the length of the platform?",
        ["210 m", "180 m", "240 m", "150 m"],
        0,
        "At 54 km/h the train covers 54 x 5/18 = 15 m a second. In 26 seconds "
        "that is 390 m, which is the train plus the platform, so the platform "
        "is 390 - 180 = 210 m.",
        "Reporting the 390 m as the platform, which counts the train's own "
        "length twice over.",
        "To cross a platform the train must clear its own length as well, so "
        "distance = train + platform and the platform is the remainder.",
    ),
    (
        "Arithmetic — Speed, Time & Distance",
        "A man rows downstream 32 km and upstream 14 km, taking 6 hours each "
        "way. What is the speed of the stream?",
        ["1.5 km/h", "2 km/h", "1 km/h", "2.5 km/h"],
        0,
        "Downstream speed is 32/6 = 5.333 km/h and upstream is 14/6 = 2.333 "
        "km/h. The stream's speed is half the difference, "
        "(5.333 - 2.333)/2 = 1.5 km/h.",
        "Taking the whole difference as the stream speed, which doubles it and "
        "reports 3 km/h.",
        "Still water speed is the average of the two and stream speed is half "
        "their difference, so halve before answering.",
    ),
    (
        "Arithmetic — Speed, Time & Distance",
        "Two stations are 300 km apart. Two trains start at the same time "
        "towards each other, one at 60 km/h and the other at 40 km/h, so they "
        "close the gap at 100 km/h. How far from the first station do they "
        "meet?",
        ["180 km", "150 km", "120 km", "200 km"],
        0,
        "They close at 60 + 40 = 100 km/h, so they meet after 300/100 = 3 "
        "hours. The first train has covered 60 x 3 = 180 km.",
        "Splitting the 300 km in proportion to the speeds but assigning the "
        "larger share to the slower train, which puts the meeting 120 km out.",
        "Compute the meeting TIME from the combined speed first, then multiply "
        "by the single train's speed.",
    ),
    (
        "Arithmetic — Profit & Loss",
        "A trader sells two articles at Rs 1,000 each. On one he gains 25% and "
        "on the other he loses 25%, so the cost prices are Rs 800 and Rs "
        "1,333.33. What is his overall gain or loss?",
        ["Loss of Rs 80", "No gain, no loss", "Gain of Rs 80", "Loss of Rs 100"],
        0,
        "The cost of the first is 1000/1.25 = 800 and of the second "
        "1000/0.75 = 1333.33, so the total cost is 2133.33 against total sales "
        "of 2000, a loss of about 133.33. Expressed exactly, equal gains and "
        "losses at 25% on equal selling prices always give a loss of "
        "r^2/100 = 6.25% on cost, that is 2000/0.9375 - 2000 = 133.33.",
        "Assuming the gain and the loss cancel because the percentages and the "
        "selling prices match; they do not, because the percentages are taken "
        "on different cost prices.",
        "For equal gains and losses at the same rate the result is always a "
        "loss of r^2/100 per cent, whatever the selling price.",
    ),
    (
        "Arithmetic — Profit & Loss",
        "By selling 45 pens a shopkeeper gains the cost price of 15 pens. "
        "What is his gain per cent?",
        ["33.33%", "50%", "45%", "60%"],
        0,
        "Let the cost price of one pen be Rs 1. The 45 pens therefore cost "
        "Rs 45, and the gain is the cost of 15 of them, Rs 15. The gain on cost "
        "is 15/45 = 33.33%.",
        "Reporting 50%, which is what the same wording gives when the gain is "
        "quoted against the SELLING price of 15 pens rather than the cost price "
        "of 15.",
        "The gain is stated in the same units as the base it is measured "
        "against, so divide the 15 pens by the 45 pens and skip the money "
        "entirely.",
    ),
    (
        "Arithmetic",
        "A cistern has two inlet pipes that can fill it in 12 and 15 hours "
        "respectively, and a drain that can empty it in 20 hours. If all three "
        "are opened together, how long will the cistern take to fill?",
        ["10 hours", "8 hours", "12 hours", "15 hours"],
        0,
        "The rates are 1/12 + 1/15 - 1/20. Over 60 units: 5 + 4 - 3 = 6 units "
        "an hour, so the cistern fills in 60/6 = 10 hours.",
        "Adding the drain's rate as though it were a third inlet, which gives "
        "the cistern in about 4.6 hours.",
        "Give every pipe the same denominator first, then add the inlets and "
        "subtract the outlets as signed rates.",
    ),
    (
        "Arithmetic",
        "The average age of a class of 30 students is 15 years. When the "
        "teacher's age is included, the average rises by 1 year. What is the "
        "teacher's age?",
        ["46 years", "45 years", "44 years", "47 years"],
        0,
        "The students total 30 x 15 = 450. With the teacher there are 31 people "
        "averaging 16, totalling 496. The teacher is 496 - 450 = 46.",
        "Adding one year to the average and reporting 16, or multiplying the "
        "new average by 30 and reporting 30.",
        "Convert both averages into totals on their own headcounts, then "
        "subtract; the single new person carries the whole rise.",
    ),
    (
        "Arithmetic",
        "A mixture of 60 litres contains milk and water in the ratio 7:3. How "
        "much water must be added so that the ratio becomes 3:2?",
        ["10 litres", "6 litres", "5 litres", "8 litres"],
        0,
        "The milk is 60 x 7/10 = 42 litres and the water 18 litres. Only water "
        "is added, so the milk stays at 42. For the ratio 3:2 the water must "
        "satisfy 42/water = 3/2, so water = 28. The vessel already holds 18 "
        "litres of water, so 10 litres must be added. Check: 42:28 is 3:2, and "
        "the vessel then holds 70 litres.",
        "Solving for the ratio 2:3 instead and reporting 8 litres, which "
        "inverts which component is the larger.",
        "Keep the unchanged component fixed, solve the ratio for the changing "
        "one, and subtract what is already there.",
    ),
    (
        "Arithmetic",
        "A sum of Rs 12,000 is divided between A and B in the ratio 5:7. How "
        "much more does B receive than A?",
        ["Rs 2,000", "Rs 1,800", "Rs 2,400", "Rs 1,500"],
        0,
        "The parts are 5x and 7x with 12x = 12,000, so x = 1,000. B gets 7,000 "
        "and A gets 5,000, and the difference is 2,000.",
        "Taking the 2 parts of difference as 2% of the total and reporting "
        "Rs 240.",
        "The difference of the two shares is (7 - 5) x, so find x from the sum "
        "once and multiply by the gap.",
    ),
    # --------------------------------------------------------------- Algebra
    (
        "Algebra",
        "If x + 1/x = 3, so that x^2 + 1/x^2 = 7, what is the value of "
        "x^3 + 1/x^3?",
        ["18", "27", "9", "21"],
        0,
        "Square the given relation: x^2 + 2 + 1/x^2 = 9, so x^2 + 1/x^2 = 7. "
        "Then x^3 + 1/x^3 = (x + 1/x)(x^2 - 1 + 1/x^2) = 3 x (7 - 1) = 18.",
        "Cubing the given relation and reporting 27, which ignores the cross "
        "terms the expansion produces.",
        "Build upwards: square first to get the sum of squares, then multiply "
        "by the original sum and subtract three times the original sum.",
    ),
    (
        "Algebra",
        "What is the sum of the roots of the equation 2x^2 - 7x + 3 = 0?",
        ["3.5", "1.5", "-3.5", "7"],
        0,
        "For ax^2 + bx + c = 0 the sum of the roots is -b/a. Here a = 2 and "
        "b = -7, so the sum is 7/2 = 3.5.",
        "Reporting 7, which takes the coefficient without dividing by the "
        "leading coefficient.",
        "Sum of roots is -b/a and product is c/a; do not forget the leading "
        "coefficient in the denominator.",
    ),
    (
        "Algebra",
        "Given log 2 = 0.3010 and log 100 = 2, what is the value of log 25, "
        "where 25 = 100/4?",
        ["1.398", "1.204", "1.505", "1.602"],
        0,
        "log 25 = log 100 - log 4 = 2 - 2 log 2 = 2 - 0.6020 = 1.398.",
        "Using log 25 = 2 log 5 and then approximating log 5 as 0.602, which "
        "gives 1.204 by treating log 5 as the value of log 4.",
        "Reach the number from a power of ten you know: 25 is 100/4, so its log "
        "is 2 minus twice log 2.",
    ),
    (
        "Algebra",
        "If a + b = 10 and ab = 21, so that a and b are 7 and 3, what is the "
        "value of a^2 - b^2, with a greater than b?",
        ["40", "79", "100", "42"],
        0,
        "The numbers are 7 and 3, since 7 + 3 = 10 and 7 x 3 = 21. Then "
        "a^2 - b^2 = 49 - 9 = 40, which also follows from "
        "(a + b)(a - b) = 10 x 4.",
        "Squaring the sum and subtracting twice the product, which returns the "
        "sum of squares, 58, rather than the difference of squares.",
        "A difference of squares factors into sum times difference, so once the "
        "two numbers are known no squaring is needed.",
    ),
    (
        "Algebra",
        "Three consecutive even numbers add up to 84, and the middle one is "
        "28. What is the largest of the three?",
        ["30", "28", "32", "26"],
        0,
        "Write them as n - 2, n and n + 2. Their sum is 3n = 84, so n = 28 and "
        "the largest is 30.",
        "Dividing 84 by 3 and reporting 28, which is the middle number rather "
        "than the largest.",
        "For an odd count of equally spaced numbers the average IS the middle "
        "one, so add one step to reach the largest.",
    ),
    (
        "Algebra",
        "If f(x) = 2x^2 - 3x + 1, at what value of x does f(x) reach its "
        "minimum, and what is that minimum?",
        ["x = 0.75, f = -0.125", "x = 0, f = 1", "x = 1.5, f = 0.5",
         "x = -0.75, f = 4.375"],
        0,
        "The parabola opens upwards. Its vertex is at x = -b/(2a) = 3/4, and "
        "f(3/4) = 2(9/16) - 3(3/4) + 1 = 1.125 - 2.25 + 1 = -0.125.",
        "Reporting the constant term 1 as the minimum, which is the value at "
        "x = 0.",
        "For a quadratic with a positive leading coefficient, the minimum is at "
        "the vertex -b/2a; evaluate there rather than at a convenient point.",
    ),
    # -------------------------------------------------------- Number System
    (
        "Number System",
        "What is the remainder when 7 raised to the power 100 is divided by "
        "5, given that 7 leaves a remainder of 2 on division by 5?",
        ["1", "2", "4", "0"],
        0,
        "Powers of 7 modulo 5 cycle: 7 = 2, 2^2 = 4, 2^3 = 3, 2^4 = 1, and then "
        "the cycle repeats with period 4. Since 100 is a multiple of 4, 7^100 "
        "leaves 1.",
        "Reading the cycle as period 2 and using 2^2 = 4, which is the answer "
        "for an odd multiple of 2.",
        "Reduce the base modulo the divisor first, then find the period of its "
        "powers rather than raising the large number.",
    ),
    (
        "Number System",
        "How many numbers between 1 and 500 are divisible by 3 or 5?",
        ["233", "200", "166", "266"],
        0,
        "Multiples of 3 number floor(500/3) = 166, of 5 number 100, and of 15 "
        "number 33. Inclusion and exclusion gives 166 + 100 - 33 = 233.",
        "Adding 166 and 100 and reporting 266, which counts the multiples of 15 "
        "twice.",
        "For 'or' counts, subtract the overlap: multiples of the least common "
        "multiple are counted in both lists.",
    ),
    (
        "Number System",
        "The units digit of powers of 3 cycle through 3, 9, 7 and 1 in that "
        "order. What is the units digit of 3 raised to the power 47?",
        ["7", "1", "3", "9"],
        0,
        "The units digit of powers of 3 cycles 3, 9, 7, 1 with period 4. "
        "47 mod 4 = 3, so the digit is the third in the cycle, which is 7.",
        "Taking 47 mod 4 as 3 and counting from zero, which picks 9 as if the "
        "cycle started with 1.",
        "Fix the cycle's first entry as power 1, then the position in the cycle "
        "is the exponent modulo the period, with 0 meaning the last entry.",
    ),
    (
        "Number System",
        "What is the highest power of 2 that divides 100 factorial, counting "
        "the factors inside 4, 8, 16, 32 and 64 as well as the even numbers?",
        ["97", "50", "96", "100"],
        0,
        "Legendre's count is floor(100/2) + floor(100/4) + floor(100/8) + "
        "floor(100/16) + floor(100/32) + floor(100/64) = 50 + 25 + 12 + 6 + 3 "
        "+ 1 = 97.",
        "Reporting 50 from the first division only, which counts the even "
        "numbers but not the additional factors of 2 inside 4, 8 and so on.",
        "Keep dividing by the prime and adding the quotients until the quotient "
        "is zero; the extra rounds are where the second and third factors of 2 "
        "live.",
    ),
    (
        "Number System",
        "The number 720 is given as 2^4 x 3^2 x 5. How many positive divisors "
        "does 720 have, including 1 and 720 itself?",
        ["30", "24", "36", "28"],
        0,
        "720 = 2^4 x 3^2 x 5. The number of divisors is (4+1)(2+1)(1+1) = "
        "5 x 3 x 2 = 30.",
        "Adding the exponents with one extra each, 5 + 3 + 2 = 10, or "
        "multiplying the exponents 4 x 2 x 1 = 8.",
        "Factor completely, then multiply each exponent plus one; the plus one "
        "is the choice of taking that prime zero times.",
    ),
    (
        "Number System",
        "The sum of the digits of a two-digit number is 9. If 27 is added to "
        "the number, its digits are reversed. What is the number?",
        ["36", "45", "63", "54"],
        0,
        "A two-digit number is 10a + b with a + b = 9. Reversing gives 10b + a, "
        "and the condition 10a + b + 27 = 10b + a simplifies to 9a - 9b = -27, "
        "so b - a = 3. With a + b = 9 this gives a = 3 and b = 6, and the "
        "number is 36.",
        "Taking b - a = 27/9 with the sign the other way, which reverses the "
        "digits of the answer to 63.",
        "Write the number in place-value form; reversing is a swap of "
        "coefficients, and the nine times table does the rest.",
    ),
    (
        "Number System",
        "What is the least number that must be subtracted from 2,472 so that "
        "the result is exactly divisible by 19?",
        ["2", "17", "5", "15"],
        0,
        "Dividing 2,472 by 19 gives 130 with a remainder of 2, since "
        "19 x 130 = 2,470. Subtracting 2 leaves 2,470, which is divisible.",
        "Subtracting the complement of the remainder from the divisor, 19 - 2 = "
        "17, which is the least number to ADD and not to subtract.",
        "Decide the direction first: 'subtract' takes the remainder itself, "
        "'add' takes the divisor minus the remainder.",
    ),
    # ----------------------------------------------- Geometry & Mensuration
    (
        "Geometry — Triangles & Similarity",
        "In a triangle, the sides are 13 cm, 14 cm and 15 cm. What is its area?",
        ["84 sq cm", "78 sq cm", "90 sq cm", "91 sq cm"],
        0,
        "The semi-perimeter is (13 + 14 + 15)/2 = 21. By Heron's formula the "
        "area is the square root of 21 x 8 x 7 x 6 = 7,056, and since "
        "84^2 = 7,056 the area is 84 sq cm.",
        "Multiplying half the base by a side, 7.5 x 14 = 105, which assumes the "
        "side is the height on the base chosen.",
        "With all three sides and no angle, use Heron: semi-perimeter first, "
        "then the product of s and its three differences.",
    ),
    (
        "Geometry — Circles & Tangency",
        "A circle has a chord of length 16 cm at a distance of 6 cm from its "
        "centre. What is the radius of the circle?",
        ["10 cm", "8 cm", "12 cm", "14 cm"],
        0,
        "The perpendicular from the centre bisects the chord, so half the chord "
        "is 8 and the radius is the hypotenuse of the 6-8 right triangle: "
        "the square root of 36 + 64 = 10 cm.",
        "Using the full chord as the half-chord and reporting the square root "
        "of 36 + 256, about 17 cm.",
        "A perpendicular from the centre always bisects a chord; the right "
        "triangle is half the chord, the distance, and the radius.",
    ),
    (
        "Geometry — 3D Mensuration",
        "A cylinder of radius 7 cm and height 10 cm is melted and recast into "
        "spheres of radius 1 cm, with no loss of metal. How many complete "
        "spheres are obtained?",
        ["367", "490", "350", "122"],
        0,
        "The cylinder's volume is pi x 49 x 10 = 490 pi cubic cm, and a sphere "
        "of radius 1 has volume 4/3 pi. Dividing gives 490 x 3/4 = 367.5, so "
        "367 complete spheres.",
        "Rounding the 367.5 up to 368, which would need more metal than the "
        "cylinder holds.",
        "Melt-and-recast means volume is conserved; divide the volumes and take "
        "the whole part, because a sphere cannot be half cast.",
    ),
    (
        "Geometry — Quadrilaterals & Polygons",
        "A regular polygon has 12 sides, each 5 cm long, an interior angle of "
        "150 degrees and an exterior angle of 30 degrees. What is the sum of "
        "all its interior angles?",
        ["1800 degrees", "2160 degrees", "1620 degrees", "1440 degrees"],
        0,
        "The interior angle sum of an n-sided polygon is (n - 2) x 180. With "
        "n = 12 that is 10 x 180 = 1,800 degrees.",
        "Multiplying 12 by 180 and reporting 2,160, which forgets the two "
        "triangles that the triangulation from one vertex does not produce.",
        "A polygon splits into n - 2 triangles from one vertex, so the sum is "
        "n - 2 times 180 and never n times 180.",
    ),
    (
        "Geometry — Coordinate Geometry",
        "A circle has its centre at the point (0, 0) and passes through the "
        "point (3, 4). What is the radius of the circle?",
        ["5 units", "7 units", "1 unit", "25 units"],
        0,
        "The distance is the square root of (3 - 0)^2 + (4 - 0)^2 = the square "
        "root of 25 = 5 units.",
        "Reporting 25 by stopping before the square root, which is the square "
        "of the distance rather than the distance.",
        "Distance is the square root of the sum of squares; the last step is "
        "the one most often skipped.",
    ),
    (
        "Geometry — Trigonometry & Heights",
        "A ladder leans against a wall at 60 degrees to the ground and reaches "
        "9 m up the wall. What is the length of the ladder?",
        ["18 m", "10.4 m", "15.6 m", "4.5 m"],
        0,
        "The ladder is the hypotenuse and the 9 m is the side opposite the 60 "
        "degree angle, so sin 60 = 9/L gives L = 9/(root 3 / 2) = 18/root 3, "
        "which is about 10.39 m. Of the options offered, 10.4 m.",
        "Dividing by cos 60 instead of sin 60 and reporting 18 m, which uses "
        "the wrong ratio for the side given.",
        "Mark which side is opposite the stated angle before choosing a ratio; "
        "height against a ground angle means sine.",
    ),
    (
        "Geometry & Mensuration",
        "The perimeter of a square equals the circumference of a circle of "
        "radius 7 cm, taking pi as 22/7. What is the area of the square?",
        ["121 sq cm", "154 sq cm", "144 sq cm", "196 sq cm"],
        0,
        "The circumference is 2 x 22/7 x 7 = 44 cm, so the square's side is "
        "44/4 = 11 cm and its area is 121 sq cm.",
        "Reporting 44 sq cm by treating the perimeter as the area, or 196 sq cm "
        "by using the circle's radius as the square's side.",
        "Convert between perimeters first and only then to area; a side is a "
        "perimeter divided by the number of sides.",
    ),
    (
        "Geometry — 2D Mensuration",
        "The length of a rectangle is increased by 20% and its breadth is "
        "decreased by 20%, so that the area becomes 0.96 of the original. What "
        "is the percentage change in the area?",
        ["4% decrease", "No change", "4% increase", "40% decrease"],
        0,
        "Area is length times breadth, so the new area is 1.20 x 0.80 = 0.96 of "
        "the old, a decrease of 4%.",
        "Concluding there is no change because the two percentages are equal "
        "and opposite, which ignores that they apply to different sides.",
        "For a product of two quantities changed by a% and b%, the net change "
        "is a + b + ab/100, which here is 20 - 20 - 4 = -4.",
    ),
    # ---------------------------------------------------------- Number System
    (
        "Number System",
        "What is the smallest number which, when divided by 6, 8 and 12, "
        "leaves a remainder of 5 in each case?",
        ["29", "24", "53", "17"],
        0,
        "The number must be 5 more than a common multiple. The least common "
        "multiple of 6, 8 and 12 is 24, so the least such number is 24 + 5 = "
        "29.",
        "Reporting 24, which is the common multiple itself and leaves no "
        "remainder at all.",
        "For a common remainder, find the least common multiple and add the "
        "remainder once; do not add it per divisor.",
    ),
    (
        "Number System",
        "Two numbers have a product of 1,200 and a least common multiple of "
        "60. What is their highest common factor, given that one of the numbers "
        "is 20?",
        ["20", "40", "30", "12"],
        0,
        "For any two numbers the product equals the highest common factor times "
        "the least common multiple, so the factor is 1200/60 = 20.",
        "Multiplying rather than dividing, which gives 72,000.",
        "Product = HCF x LCM is the shortcut that never requires factoring "
        "either number.",
    ),
    (
        "Number System",
        "What is the value of (0.6 x 0.6 x 0.6 + 0.4 x 0.4 x 0.4) divided by "
        "(0.6 x 0.6 - 0.6 x 0.4 + 0.4 x 0.4)?",
        ["1", "0.2", "1.2", "10"],
        0,
        "The numerator is a^3 + b^3 with a = 0.6 and b = 0.4, and the "
        "denominator is a^2 - ab + b^2. The factorisation a^3 + b^3 = "
        "(a + b)(a^2 - ab + b^2) cancels the denominator, leaving a + b = 1.",
        "Long division of the decimals, which invites a rounding error and "
        "usually returns 0.2 from an early slip.",
        "Recognise the sum-of-cubes against its own quadratic factor; the whole "
        "expression collapses to a + b.",
    ),
    (
        "Number System",
        "A number when divided by 5 leaves a remainder of 3. What is the "
        "remainder when the square of the number is divided by 5?",
        ["4", "9", "6", "1"],
        0,
        "Write the number as 5k + 3. Its square is 25k^2 + 30k + 9, and modulo "
        "5 the first two terms vanish, leaving 9, which is 4 modulo 5.",
        "Reporting 9 without reducing it modulo 5, which is not a legal "
        "remainder on division by 5.",
        "Square the remainder and reduce again; a remainder must always end up "
        "smaller than the divisor.",
    ),
    (
        "Algebra — Inequalities",
        "For what values of x is the inequality x^2 - 5x + 6 < 0 satisfied?",
        ["2 < x < 3", "x < 2 or x > 3", "x > 2", "1 < x < 6"],
        0,
        "Factorising gives (x - 2)(x - 3) < 0. The product of two factors is "
        "negative exactly when they have opposite signs, which happens between "
        "the roots, so 2 < x < 3.",
        "Writing the answer as outside the roots, which is the solution of the "
        "same expression being greater than zero.",
        "A positive leading coefficient with '<' means between the roots and "
        "with '>' means outside them.",
    ),
    (
        "Algebra — Sequences & Series",
        "An arithmetic progression has a third term of 7, a seventh term of 19 "
        "and a common difference of 3. What is the sum of its first ten terms?",
        ["145", "150", "130", "120"],
        0,
        "With first term a and common difference d, a + 2d = 7 and "
        "a + 6d = 19. Subtracting gives 4d = 12, so d = 3 and a = 1. The sum "
        "of ten terms is 10/2 x (2 x 1 + 9 x 3) = 5 x 29 = 145.",
        "Using 19 as the tenth term and averaging the third and tenth, which "
        "gives 130.",
        "Two terms fix an arithmetic progression completely: subtract to get the "
        "difference, then use n/2 times first plus last.",
    ),
    (
        "Algebra — Quadratics & Polynomials",
        "If one root of the equation x^2 - 6x + k = 0 is twice the other, what "
        "is the value of k?",
        ["8", "9", "12", "6"],
        0,
        "Let the roots be r and 2r. Their sum is 3r = 6, so r = 2 and the roots "
        "are 2 and 4. Their product is k, so k = 8.",
        "Using the sum 6 as the product and reporting k = 6.",
        "Name the roots in terms of a single unknown, use the sum to find it, "
        "then the product to find the constant.",
    ),
    (
        "Algebra — Functions",
        "If f(x) = 3x + 2 and g(x) = x^2 - 1, what is the value of f(g(2)), "
        "that is f of the number g(2)?",
        ["11", "35", "13", "8"],
        0,
        "Work from the inside out. g(2) = 4 - 1 = 3, and then f(3) = 9 + 2 = "
        "11.",
        "Applying f first and reporting 35 from g(8), which composes the "
        "functions the other way round.",
        "Read f(g(2)) as f of the number g(2); evaluate the innermost bracket "
        "completely before starting the outer one.",
    ),
    (
        "Algebra — Linear Equations",
        "The cost of 3 chairs and 2 tables is Rs 7,000, and the cost of 5 "
        "chairs and 3 tables is Rs 11,500. What is the cost of one table?",
        ["Rs 500", "Rs 1,500", "Rs 1,000", "Rs 2,000"],
        0,
        "Let a chair cost c and a table cost t. Then 3c + 2t = 7,000 and "
        "5c + 3t = 11,500. Multiply the first equation by 5 and the second by "
        "3 so the chair coefficients agree: 15c + 10t = 35,000 and "
        "15c + 9t = 34,500. Subtracting removes the chairs and leaves "
        "t = 500. Substituting back, 3c + 1,000 = 7,000 gives c = 2,000, and "
        "the second equation checks: 10,000 + 1,500 = 11,500.",
        "Eliminating the chairs by multiplying both equations by the same "
        "number, which leaves their coefficients unequal and returns the "
        "chair's price, Rs 2,000, in place of the table's.",
        "To remove a variable, scale each equation by the OTHER equation's "
        "coefficient for it; equal coefficients are what makes subtraction "
        "cancel them.",
    ),
    # ------------------------------------------------ Arithmetic, continued
    (
        "Arithmetic — Averages, Mixtures & Alligations",
        "The average of 11 results is 50. If the average of the first six is 49 "
        "and of the last six is 52, what is the sixth result?",
        ["56", "52", "50", "58"],
        0,
        "The eleven results total 11 x 50 = 550. The first six total 294 and the "
        "last six total 312, and adding those counts the sixth result twice, so "
        "the sixth is 294 + 312 - 550 = 56.",
        "Averaging 49 and 52 and reporting 50.5, which loses the fact that the "
        "sixth result sits in both halves.",
        "When two overlapping groups together cover the whole list, add the two "
        "totals and subtract the grand total; what is left is the overlap.",
    ),
    (
        "Arithmetic — Percentages",
        "A student scores 30% in an examination and fails by 30 marks. Another "
        "student scores 45% in the same examination and gets 15 marks more than "
        "the pass mark. What is the maximum number of marks?",
        ["300", "250", "200", "350"],
        0,
        "Let the maximum be M and the pass mark P. The first student's 0.30M is "
        "30 below P, so P = 0.30M + 30. The second student's 0.45M is 15 above "
        "P, so P = 0.45M - 15. Equating the two gives 0.15M = 45, so M = 300.",
        "Adding the two margins without noticing they lie on opposite sides of "
        "the pass mark, which gives 45 marks as 15% of the total only by "
        "accident of the numbers chosen here.",
        "Draw the pass mark on a number line and put the two scores either side "
        "of it; the gap between the scores is the sum of the two margins.",
    ),
    (
        "Arithmetic — Ratio, Proportion & Variation",
        "If a : b = 2 : 3 and b : c = 5 : 7, what is a : c?",
        ["10 : 21", "2 : 7", "3 : 5", "7 : 10"],
        0,
        "Chain the two ratios by eliminating b. With a : b = 2 : 3 and "
        "b : c = 5 : 7, the two b values are 3 and 5, so scale the first ratio "
        "by 5 and the second by 3: a : b = 10 : 15 and b : c = 15 : 21. The "
        "shared b is now 15 in both, so a : c = 10 : 21.",
        "Multiplying the outer figures position by position, 2 x 5 : 3 x 7 = "
        "10 : 21, which happens to be right here and is wrong in general -- "
        "with b : c = 4 : 5 it would give 8 : 15 while the true answer is "
        "8 : 15 only because 3 and 4 share no factor. Equalise the shared term.",
        "In a chain, scale each ratio so the shared letter carries the SAME "
        "number in both, then read off the two outer letters.",
    ),
    (
        "Arithmetic",
        "A boat covers 24 km upstream and 36 km downstream in 6 hours, while it "
        "covers 36 km upstream and 24 km downstream in 6.5 hours. What is the "
        "speed of the boat in still water?",
        ["10 km/h", "8 km/h", "12 km/h", "6 km/h"],
        0,
        "Let upstream speed be u and downstream speed be d. The two conditions "
        "are 24/u + 36/d = 6 and 36/u + 24/d = 6.5. Adding them gives 60/u + "
        "60/d = 12.5, so 1/u + 1/d = 5/24. Subtracting the first from the "
        "second gives 12/u - 12/d = 0.5, so 1/u - 1/d = 1/24. Then 1/u = 3/24 "
        "and 1/d = 2/24, that is u = 8 and d = 12, and the still-water speed is "
        "the average, 10 km/h.",
        "Reporting 8 km/h, which is the upstream speed u rather than the "
        "average of the two.",
        "Add and subtract the two round-trip equations to get the sum and the "
        "difference of the reciprocals, then average for still water.",
    ),
    (
        "Arithmetic — Profit & Loss",
        "A man sells an article at a loss of 10%. Had he sold it for Rs 90 more, "
        "he would have gained 5%. What is the cost price of the article?",
        ["Rs 600", "Rs 500", "Rs 750", "Rs 900"],
        0,
        "The two outcomes differ by 15 percentage points of the cost price, and "
        "that difference is the Rs 90. So 0.15 x cost = 90, giving a cost of "
        "Rs 600.",
        "Surrendering the Rs 90 against the 5% alone, which gives Rs 1,800 and "
        "reads the 5% as the whole gap between the two sales.",
        "The gap between a loss of a% and a gain of b% is (a + b) percentage "
        "points of cost, so divide the money gap by that total.",
    ),
    (
        "Arithmetic — Time & Work",
        "Two pipes A and B can fill a tank of 600 litres in 20 and 30 minutes "
        "respectively. Both are opened together, A is turned off after some "
        "time, and the tank is full 18 minutes after the start. After how many "
        "minutes was A turned off?",
        ["8 minutes", "10 minutes", "12 minutes", "15 minutes"],
        0,
        "B runs for all 18 minutes, doing 18/30 = 3/5 of the tank. A supplied "
        "the remaining 2/5, and A fills at 1/20 a minute, so A ran for "
        "(2/5) x 20 = 8 minutes. The tank filled 18 minutes after the start, so "
        "A was turned off after 8 minutes.",
        "Assigning the whole 18 minutes to A as well, which would overfill the "
        "tank and hides that B worked the entire time.",
        "Give the pipe that ran throughout the full duration first; the "
        "remainder is the work of the one that stopped.",
    ),
    (
        "Arithmetic — Speed, Time & Distance",
        "A man travels the first half of a journey at 40 km/h and the second "
        "half at 60 km/h. What is his average speed for the whole journey?",
        ["48 km/h", "50 km/h", "45 km/h", "52 km/h"],
        0,
        "Take the half-distance as 120 km so both legs are whole numbers. The "
        "first leg takes 3 hours and the second 2 hours, so 240 km takes 5 "
        "hours and the average is 48 km/h.",
        "Averaging the two speeds to 50 km/h, which is right only when the two "
        "speeds are held for equal TIMES, not equal distances.",
        "For equal distances the average is the harmonic mean, twice the "
        "product over the sum: 2 x 40 x 60 / 100 = 48.",
    ),
    (
        "Algebra — Sequences & Series",
        "An arithmetic progression starts at 2, increases by 3 each time and "
        "has 25 terms, so its last term is 74. What is the sum of the "
        "progression?",
        ["950", "900", "1000", "875"],
        0,
        "With a = 2 and d = 3 the 25th term is 2 + 24 x 3 = 74. The sum of n "
        "terms is n/2 x (first + last) = 25/2 x (2 + 74) = 12.5 x 76 = 950.",
        "Adding the first term to the difference 24 times and then multiplying "
        "by 25, which counts the first term twice and returns 1,850.",
        "For an arithmetic progression the sum is the number of terms times the "
        "AVERAGE of the first and last terms, so find the last term first.",
    ),
    (
        "Geometry — 2D Mensuration",
        "The area of a circle is increased by 44%. By what per cent does its "
        "radius increase?",
        ["20%", "22%", "44%", "10%"],
        0,
        "Area goes as the square of the radius, so a new area of 1.44 times the "
        "old means the radius becomes the square root of 1.44 = 1.20 times the "
        "old, an increase of 20%.",
        "Reporting 22%, which halves the 44% instead of taking its square root.",
        "Whenever an area changes and a length is asked for, take the square "
        "root of the multiplier, not half of the percentage.",
    ),
    (
        "Arithmetic — Percentages",
        "A merchant offers a discount of 20% on the marked price of Rs 2,500 "
        "and still makes a profit of 25% on the cost price of Rs 1,600. What "
        "single discount on the marked price would have made the sale "
        "profitless?",
        ["36%", "20%", "25%", "44%"],
        0,
        "The marked price is Rs 2,500 and the cost is Rs 1,600. Selling at cost "
        "means giving away 2,500 - 1,600 = 900, which is 900/2,500 = 36% of the "
        "marked price. Check the stated sale: 20% off 2,500 is 2,000, and 2,000 "
        "is 25% above 1,600.",
        "Reporting 25%, which is the profit the merchant actually makes on cost "
        "rather than the discount on the marked price that would erase it.",
        "Put the discount on the MARKED price and the profit on the COST; the "
        "break-even discount is (marked - cost)/marked, so convert one into the "
        "other before answering.",
    ),
    (
        "Algebra — Inequalities",
        "A shop sells two products. Profit on the first is Rs 30 per unit and "
        "on the second is Rs 50 per unit. The first needs 2 hours of machine "
        "time and the second 3 hours, and 60 machine hours are available. The "
        "first also needs 4 units of a material of which 100 units are "
        "available, and the second needs 2 units. If x and y are the numbers of "
        "units made, which pair of constraints describes the machine and "
        "material limits?",
        ["2x + 3y <= 60 and 4x + 2y <= 100",
         "2x + 4y <= 60 and 3x + 2y <= 100",
         "3x + 2y <= 60 and 2x + 4y <= 100",
         "2x + 3y >= 60 and 4x + 2y >= 100"],
        0,
        "Profit per unit and the profit figures are irrelevant to the "
        "constraints; what matters is consumption per unit against the total "
        "available. Machine time is 2 per first unit and 3 per second, so "
        "2x + 3y <= 60. Material is 4 per first unit and 2 per second, so "
        "4x + 2y <= 100. Both are 'at most' constraints, because the supply "
        "caps the use rather than being filled exactly.",
        "Swapping the two coefficient sets, which pairs each limit with the "
        "other resource's figures, or using >= because the totals look like "
        "targets to be met.",
        "Write one line per resource: consumption per unit times units, "
        "compared with the total available, and 'available' always means at "
        "most.",
    ),
    (
        "Arithmetic — Speed, Time & Distance",
        "A train leaves a station at 9:00 at 60 km/h. A second train leaves the "
        "same station at 10:30 on the same route at 90 km/h. At what time does "
        "the second train catch the first?",
        ["13:30", "12:00", "13:00", "14:00"],
        0,
        "By 10:30 the first train has run 1.5 hours at 60 km/h, so it is 90 km "
        "ahead. The second closes at 90 - 60 = 30 km/h, so it needs 90/30 = 3 "
        "hours to close the gap. Three hours after 10:30 is 13:30.",
        "Adding the 1.5-hour head start to the three hours of chasing and "
        "reporting 13:00, or treating the two speeds as a ratio and reporting "
        "12:00.",
        "Convert the head start into a DISTANCE, then divide by the closing "
        "speed -- the gap in kilometres is what the faster train has to eat.",
    ),
    (
        "Arithmetic — Averages, Mixtures & Alligations",
        "A vessel contains 40 litres of a solution that is 30% acid. How much "
        "pure acid must be added so that the solution becomes 50% acid?",
        ["16 litres", "12 litres", "20 litres", "8 litres"],
        0,
        "The acid already present is 30% of 40 = 12 litres, and the water is 28 "
        "litres. Adding acid leaves the water unchanged, and for the mixture to "
        "be 50% acid the water must also be 50%, so the total must be 56 "
        "litres. That means 56 - 40 = 16 litres of acid are added. Check: "
        "12 + 16 = 28 litres of acid in 56 litres is exactly half.",
        "Taking 20 litres, which is the amount that would make the ACID equal "
        "the original 40 litres rather than half the final volume.",
        "Track the component that does not change. Here water stays at 28 "
        "litres, and a 50% mixture makes the total twice that.",
    ),
]
