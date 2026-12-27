/* Orbit — the QA formula sheet.
 *
 * The whole of Quantitative Aptitude, in the same order and under the same
 * names as the Practice shelf: area -> topic -> formulas. A student revising
 * "Percentages" before a paper opens "Percentages" here and finds the same
 * seven words at the top of the card they are about to start.
 *
 * Every entry is three things: the formula itself (`f`), the sentence that says
 * when to reach for it (`w`), and one worked micro-example (`ex`) with real
 * numbers — because a formula you cannot picture is a formula you will not
 * recognise behind an exam's wording.
 *
 * Deliberately data, not markup. `src/formulas.js` renders it, so nothing here
 * has to be reformatted to be read, tested or extended.
 *
 * Notation used throughout, stated once so the entries can stay short:
 *   × ÷ are used rather than * /,  ^ is a power,  √ is a root
 *   a/b is a fraction, C(n,r) a combination, n! a factorial
 *   r% means r per cent, i.e. r/100 as a multiplier
 */
window.ORBIT_QA_FORMULAS = {
  version: 1,
  built: '2026-11-07',
  /* Two chips on the Algebra shelf ("Algebra Advanced", "Algebra & Functions")
     are aggregates of several sheets topics rather than single topics. Opening
     formulas from either one shows the whole Algebra area, which is the honest
     answer, and this list is what tells the tests that is intended. */
  areaAggregates: ['Algebra Advanced', 'Algebra & Functions'],
  areas: [
    {
      key: 'Arithmetic',
      name: 'Arithmetic',
      blurb: 'Percentages, profit, interest, motion and mixtures — the area that carries the most marks and rewards speed.',
      video: {
        title: 'CAT 2026 Arithmetic Marathon: 50+ Must-Solve Questions',
        channel: 'iQuanta',
        instructor: 'Nikhil Goyal',
        note: 'Complete-area question marathon · 6h · all 8 Arithmetic topics · 67.6k views / 803 likes',
        url: 'https://www.youtube.com/watch?v=2cApHi-CUak'
      },
      additionalVideos: [
        {
          title: 'Arithmetic One Shot | Complete Revision for CAT 2026',
          channel: 'Arun Sharma',
          instructor: 'Arun Sharma Sir',
          note: 'Complete-area revision lecture · 8h 45m · chapter timestamps · 30.4k views / 368 likes',
          url: 'https://www.youtube.com/watch?v=sjgsnLSZXLI'
        }
      ],
      topics: [
        {
          key: 'Percentages',
          name: 'Percentages',
          blurb: 'Everything that turns a percentage into a multiplier, and back again.',
          video: {
            title: "IPMAT 2024 Rapid Revision | Quantitative Ability #1 | Percentage",
            channel: 'SuperGrads by Toprankers',
            note: "Rapid revision · 1h 36m · 11.1k views / 392 likes",
            url: "https://www.youtube.com/watch?v=a1rX9tLREPA"
          },
          formulas: [
            { f: 'x% = x/100', w: 'The definition, and the only conversion you need to start any percentage question.', ex: '36% = 36/100 = 0.36' },
            { f: 'x% of N = (x × N)/100', w: '"Of" means multiply. Do the cancel first, never the long division.', ex: '15% of 240 = (15 × 240)/100 = 36' },
            { f: 'B as a % of A = (B/A) × 100', w: 'The "what per cent of" wording, which is a division, not a multiplication.', ex: '45 as a % of 180 = 45/180 × 100 = 25%' },
            { f: 'Fraction → % : multiply by 100.  % → fraction: divide by 100', w: 'Convert before you decide on a method; the fractions worth memorising are below.', ex: '3/8 = 37.5%    ·    62.5% = 5/8' },
            { f: 'Memorise: 1/2 = 50%, 1/3 = 33.33%, 1/4 = 25%, 1/5 = 20%, 1/6 = 16.67%, 1/7 = 14.28%, 1/8 = 12.5%, 1/9 = 11.11%, 1/11 = 9.09%, 1/12 = 8.33%, 1/16 = 6.25%', w: 'These ten conversions remove most of the arithmetic in a percentage paper.', ex: '12.5% of 384 = (1/8) × 384 = 48' },
            { f: '% change = ((New − Old)/Old) × 100', w: 'The base is always the ORIGINAL value. Taking the new value as the base is the most common error in the section.', ex: 'Price 250 → 300: change = 50/250 × 100 = 20%, not 16.67%' },
            { f: 'Increase by r% ⇒ multiply by (1 + r/100).  Decrease by r% ⇒ multiply by (1 − r/100)', w: 'The multiplier form. Once you have it, successive changes are just multiplication.', ex: 'A 15% rise then a 20% fall: 1.15 × 0.80 = 0.92, i.e. 8% down' },
            { f: 'Successive changes a% then b%: net % = a + b + ab/100', w: 'Two changes on the same base. The ab/100 term carries the change-on-the-change.', ex: '20% up then 10% up: 20 + 10 + 2 = 32%' },
            { f: 'Up a% then down b%: net = a − b − ab/100', w: 'Same formula with a negative sign on b. Note the sign of the cross term.', ex: '25% up then 25% down: 25 − 25 − 6.25 = −6.25%, a loss' },
            { f: 'Up p% then down p% ⇒ net loss of p²/100 %', w: 'A permanent loss, whatever p is. Never a return to the original price.', ex: '20% up, 20% down ⇒ 4% loss' },
            { f: 'Chain of changes: Final = Initial × (1 ± a/100)(1 ± b/100)(1 ± c/100)', w: 'Three or more changes. Multiply the multipliers; ignore the intermediate values.', ex: '₹800 after +10%, −25%, +20% ⇒ 800 × 1.10 × 0.75 × 1.20 = ₹792' },
            { f: 'If A is r% more than B, B is 100r/(100 + r) % less than A', w: 'The "more than / less than" reversal, asked in almost every percentage set.', ex: 'A is 25% more than B ⇒ B is 100×25/125 = 20% less than A' },
            { f: 'If A is r% less than B, B is 100r/(100 − r) % more than A', w: 'The mirror of the rule above.', ex: 'A is 20% less than B ⇒ B is 100×20/80 = 25% more than A' },
            { f: 'Price rises r% ⇒ consumption must fall by 100r/(100 + r) % to keep the bill unchanged', w: 'The classic "expenditure constant" trade-off between price and quantity.', ex: 'Sugar up 25% ⇒ cut use by 100×25/125 = 20%' },
            { f: 'Price falls r% ⇒ consumption can rise by 100r/(100 − r) %', w: 'Same idea when the price moves down and quantity absorbs the gain.', ex: 'Price down 20% ⇒ use 100×20/80 = 25% more' },
            { f: 'Expenditure = Price × Consumption; % change in expenditure = a + b + ab/100', w: 'Any two-of-three question on price, quantity and total spend.', ex: 'Price +20%, consumption −10% ⇒ spend +20 −10 −2 = +8%' },
            { f: 'If x% of A = y% of B then A : B = y : x', w: 'Converts a percentage equality straight into a ratio, skipping the algebra.', ex: '30% of A = 45% of B ⇒ A : B = 45 : 30 = 3 : 2' },
            { f: 'Two-candidate election: winner has x% of valid votes, won by d votes ⇒ total valid = 100d/(2x − 100)', w: 'The margin is the difference between the two shares, so it is (x − (100 − x))% = (2x − 100)% of the total.', ex: 'Winner 58%, margin 6400 votes ⇒ total = 100 × 6400/16 = 40,000' },
            { f: 'Election with invalid votes: valid = total × (100 − ν)/100, then apply the shares to the valid count', w: 'Two-step questions hide the invalid-vote filter before the margin.', ex: '50,000 votes, 8% invalid, winner 55% ⇒ valid 46,000, margin 9.2% = 4232' },
            { f: 'Fail in A = p%, fail in B = q%, fail in both = r% ⇒ pass in both = 100 − (p + q − r) %', w: 'Set arithmetic wearing a percentage costume. Draw the two circles.', ex: '40% fail A, 30% fail B, 10% both ⇒ 100 − 60 = 40% pass both' },
            { f: 'Population after n years = P(1 + r/100)^n;  after n years of decline = P(1 − r/100)^n', w: 'Repeat growth at a fixed rate. Count the years from the wording carefully.', ex: 'P = 8000, 5% p.a., 2 years ⇒ 8000 × 1.1025 = 8820' },
            { f: 'Side of a square up x% ⇒ area up 2x + x²/100 %', w: 'Area is a product of two lengths, so it behaves like two successive changes.', ex: 'Side +10% ⇒ area +21%' },
            { f: 'Edge of a cube up x% ⇒ volume up 3x + 3x²/100 + x³/10000 %', w: 'Three successive changes, one per dimension.', ex: 'Edge +10% ⇒ volume +33.1%' },
            { f: 'Radius up x% ⇒ circle area up 2x + x²/100 %; sphere volume up 3x + 3x²/100 + x³/10000 %', w: 'The same rule applied to the curved figures.', ex: 'r +20% ⇒ area +44%, volume +72.8%' },
            { f: 'A number increased by x% then decreased by x% returns to (1 − x²/10000) of itself', w: 'The multiplier version of the up-then-down rule, useful when the number is unknown.', ex: '65 × 1.2 × 0.8 = 62.4' },
            { f: 'A is x% of B and B is y% of C ⇒ A = (xy/100)% of C', w: 'Percentages of percentages multiply, they do not add.', ex: '40% of 50% of 900 = 0.4 × 0.5 × 900 = 180' },
            { f: 'Numerator up a% and denominator down b%: fraction becomes (a + b + ab/100)% larger', w: 'A fraction is a ratio, so it takes both changes; use the multiplier (100 + a)/(100 − b).', ex: '3/4 with numerator +20% and denominator −10% ⇒ 1.20/0.90 = 1.333, so +33.3%' },
            { f: 'Percentage points vs per cent: a rate moving 12% → 15% has risen 3 percentage points but 25%', w: 'Exams use the two phrases to test whether you read the base. Percentage-point questions do not multiply by 100 again.', ex: 'Literacy 60% → 66%: +6 percentage points, +10% relative' }
          ]
        },
        {
          key: 'Profit & Loss',
          name: 'Profit & Loss',
          blurb: 'Cost price, marked price, discount, and the dishonest-dealer variants that IPMAT likes.',
          video: {
            title: "Profit Loss - Part 1 | Arithmetic | Quantitative Ability | CAT",
            channel: "Unacademy CAT · Ronak Shah",
            note: "Full-topic concepts + practice · 1h 05m · 72.9k views / 1.9k likes",
            url: "https://www.youtube.com/watch?v=6tEuI2apKn8"
          },
          formulas: [
            { f: 'Profit = SP − CP;  Profit% = (Profit/CP) × 100', w: 'Profit per cent is always on cost price unless the question says "on selling price".', ex: 'CP 400, SP 500 ⇒ profit 100, profit% = 25%' },
            { f: 'Loss = CP − SP;  Loss% = (Loss/CP) × 100', w: 'Same base, cost price. A loss per cent can never exceed 100 (you cannot lose more than you paid).', ex: 'CP 500, SP 400 ⇒ loss 20%' },
            { f: 'SP = CP(1 + P/100);  SP = CP(1 − L/100)', w: 'The multiplier form; use it whenever two articles or two years are chained.', ex: 'CP 640 at 12.5% profit ⇒ 640 × 1.125 = 720' },
            { f: 'CP = 100 × SP/(100 + P) and CP = 100 × SP/(100 − L)', w: 'Going backwards from the selling price. The denominator changes with the sign.', ex: 'SP 660 at 10% profit ⇒ CP = 66000/110 = 600' },
            { f: 'SP = MP(1 − d/100)', w: 'Discount is always on the marked price, never on the cost price.', ex: 'MP 1200, 15% off ⇒ SP = 1020' },
            { f: 'MP to give P% profit after d% discount: MP = CP(100 + P)/(100 − d)', w: 'The mark-up needed. Most "what should he mark it at" questions are this line.', ex: 'CP 500, want 20% profit after 20% discount ⇒ MP = 600/0.8 = 750' },
            { f: 'Mark-up m% and discount d%: profit% = m − d − md/100', w: 'Mark-up and discount are successive percentage changes on the cost price.', ex: 'Mark up 40%, discount 25% ⇒ 40 − 25 − 10 = 5% profit' },
            { f: 'Discount % = (MP − SP)/MP × 100', w: 'The definition, worth writing down because questions give the discount in rupees.', ex: 'MP 800, SP 680 ⇒ 15% discount' },
            { f: 'Successive discounts a% then b%: single equivalent = a + b − ab/100', w: 'The same successive-change formula, with both signs negative.', ex: '20% and 10% ⇒ 30 − 2 = 28%' },
            { f: 'Three discounts a, b, c ⇒ net = 100 − (100 − a)(100 − b)(100 − c)/10000 %', w: 'Two or more "off" tags on one label. Multiply the paying factors.', ex: '10%, 20%, 25% ⇒ 0.9 × 0.8 × 0.75 = 0.54, so 46% off' },
            { f: 'Two articles, same SP, one at +x% and one at −x% ⇒ overall loss of x²/100 %', w: 'A guaranteed loss however large the selling price. The bigger absolute loss sits on the article sold at a loss.', ex: 'SP ₹990 each at ±10% ⇒ loss 1%' },
            { f: 'Two articles, same CP, sold at +a% and −b% ⇒ net% = (a − b)/2', w: 'The cost prices carry equal weight, so the profit percentages simply average.', ex: '+20% and −10% ⇒ net 5%' },
            { f: 'Profit equal to x% of SP ⇒ profit% on CP = 100x/(100 − x)', w: 'The "profit is 20% of the selling price" wording, which is a different number from 20% of cost.', ex: 'Profit = 20% of SP ⇒ 25% on CP' },
            { f: 'Loss equal to y% of SP ⇒ loss% on CP = 100y/(100 + y)', w: 'The mirror of the rule above.', ex: 'Loss = 10% of SP ⇒ 1000/110 = 9.09% on CP' },
            { f: 'Dishonest dealer using w grams in place of 1000 g, selling at cost: gain% = (1000 − w)/w × 100', w: 'Short weight sold at the honest price. The denominator is what he actually gives.', ex: 'Uses 900 g ⇒ gain 100/900 × 100 = 11.11%' },
            { f: 'Uses w grams AND adds a profit of p%: total gain% = [(1000/w)(1 + p/100) − 1] × 100', w: 'Both cheats at once — the most common two-step version.', ex: '900 g at 10% profit ⇒ (1.1111 × 1.1 − 1) = 22.22%' },
            { f: '"Buy n get m free" ⇒ effective discount = m/(n + m) × 100', w: 'Turns a freebie into the discount it really is.', ex: 'Buy 4 get 1 ⇒ 20% off' },
            { f: 'Articles bought at ₹x for n and sold at ₹y for m: profit% = (ny/(mx) − 1) × 100', w: 'The "x for ₹n" wording, where the units are bundles not single pieces.', ex: '6 for ₹5, sold 5 for ₹6 ⇒ (36/25 − 1) = 44%' },
            { f: 'If SP of n articles = CP of m articles, profit% = (m − n)/n × 100', w: 'A quick identity when the same money buys different counts.', ex: 'SP of 8 = CP of 10 ⇒ 25% profit' },
            { f: 'Break-even: SP = CP, so profit% = 0 and the loss is exactly the fixed cost', w: 'For the "how many units to break even" question, set revenue = cost and solve for the count.', ex: 'Fixed ₹2000, margin ₹50/unit ⇒ 40 units' },
            { f: 'Cost price of a free item: a "2 free on 10" offer reduces effective CP to 10/12 of list', w: 'Resale questions need the real cost per unit, not the sticker price.', ex: 'Buy 10 get 2 free at ₹60 each ⇒ ₹50 per unit' },
            { f: 'Profit% on the whole transaction = (Total SP − Total CP)/Total CP × 100', w: 'For a basket of articles, never average the individual profit percentages.', ex: 'CP 200 @ +10% and CP 300 @ −5% ⇒ (220 + 285 − 500)/500 = 1%' }
          ]
        },
        {
          key: 'SI & CI',
          name: 'SI & CI',
          blurb: 'Simple and compound interest, instalments, population growth and the CI − SI difference.',
          video: {
            title: "Simple Interest & Compound Interest for IPMAT, JIPMAT & CUET | From Basics to Advanced",
            channel: "Learn4Exam",
            note: "Full-topic class · 1h 34m · 2.0k views / 54 likes",
            url: "https://www.youtube.com/watch?v=SDQDwDu2UE4"
          },
          formulas: [
            { f: 'SI = PRT/100', w: 'Simple interest, where the interest never earns interest. T in years; if T is in months, use T/12.', ex: 'P 8000, R 7.5%, T 3 y ⇒ 8000 × 7.5 × 3/100 = 1800' },
            { f: 'A = P(1 + RT/100)', w: 'Amount under simple interest. Equivalent to P + SI.', ex: 'P 5000, 8%, 2 y ⇒ 5000 × 1.16 = 5800' },
            { f: 'CI: A = P(1 + R/100)^T,  CI = A − P', w: 'Compound interest. The bracket is the yearly multiplier; the exponent is the number of compounding periods.', ex: 'P 10,000, 10%, 2 y ⇒ 10,000 × 1.21 = 12,100, so CI = 2100' },
            { f: 'Half-yearly: rate R/2, periods 2T.  Quarterly: rate R/4, periods 4T', w: 'The compounding frequency changes BOTH the rate and the count. Halving only the rate is the standard mistake.', ex: 'P 10,000, 10% half-yearly, 1 y ⇒ 10,000(1.05)² = 11,025' },
            { f: 'Monthly: rate R/12, periods 12T', w: 'The same rule pushed to twelve periods a year.', ex: '12% monthly on 10,000 for a year ⇒ 10,000(1.01)¹² = 11,268.25' },
            { f: 'CI − SI for 2 years = P(R/100)²', w: 'The difference is the interest on the first year\'s interest, so it depends on P and R but not on T beyond 2.', ex: 'P 20,000, 5% ⇒ 20,000 × 0.0025 = 50' },
            { f: 'CI − SI for 3 years = P(R/100)²(3 + R/100)', w: 'The three-year difference picks up the second-order term.', ex: 'P 10,000, 10% ⇒ 100 × 3.1 = 310' },
            { f: 'CI − SI for 2 years is also SI × R/200', w: 'Useful when the question supplies the simple interest rather than the principal.', ex: 'SI = 2000, R = 10% ⇒ difference 100' },
            { f: 'Amounts A₁ and A₂ at times t₁ and t₂ (CI): rate r = (A₂/A₁)^(1/(t₂−t₁)) − 1', w: 'Recovers the rate from two amounts without knowing the principal.', ex: '4840 in 2 y, 5324 in 3 y ⇒ ratio 1.1 ⇒ 10%' },
            { f: 'Sum becomes n times in t years (CI) ⇒ it becomes n^k in kt years', w: 'Powers of the same multiplier. Very common as a one-line question.', ex: 'Triples in 5 y ⇒ 9× in 10 y, 27× in 15 y' },
            { f: 'Rate to double (CI): r = (2^(1/t) − 1) × 100', w: 'Exact doubling rate. The rule of 72 gives an approximation only.', ex: 'Doubles in 5 y ⇒ r ≈ 14.87%' },
            { f: 'Rule of 72: years to double ≈ 72/r', w: 'A mental estimate for multiple-choice options that are far apart.', ex: 'At 8% ≈ 9 years' },
            { f: 'Different rates in different years (CI): A = P(1 + r₁/100)(1 + r₂/100)(1 + r₃/100)', w: 'Variable-rate questions. Multiply the year multipliers in order.', ex: '10% then 20% ⇒ 10,000 → 13,200' },
            { f: 'CI instalments (annual, equal): P = x/(1 + r/100) + x/(1 + r/100)² + … ;  x = P·r(1 + r)^n / ((1 + r)^n − 1)', w: 'The EMI formula. Each instalment is discounted to today at compound interest.', ex: 'P 10,000, 10%, 2 y ⇒ x ≈ 5761.90' },
            { f: 'SI instalments (n equal yearly payments): P(1 + nr) = x[n + r·n(n−1)/2]', w: 'The loan grows to P(1 + nr) and the earlier instalments earn interest until the last one is paid.', ex: 'P 6450, 10%, 2 y ⇒ 7740 = 2.1x ⇒ x ≈ 3685.71' },
            { f: 'Depreciation at r% p.a.: value after n years = P(1 − r/100)^n', w: 'The mirror of growth. Machines, cars and populations that shrink.', ex: '₹80,000 at 10% ⇒ 64,800 after 2 y' },
            { f: 'Growth then decline: multiply (1 + a/100)(1 − b/100)', w: 'Two years of unequal change, in either order.', ex: '+20% then −20% ⇒ 0.96 of the start' },
            { f: 'Simple interest for t years = interest for 1 year × t', w: 'A time-saving identity: SI is exactly linear in time, CI is not.', ex: 'SI for 5 y at 6% = 30% of P' },
            { f: 'If a sum doubles in t years at SI, rate = 100/t', w: 'Simple interest doubles means the interest equals the principal.', ex: 'Doubles in 12.5 y ⇒ 8%' },
            { f: 'Rate of interest = (SI × 100)/(P × T)', w: 'Rearranged SI, for the "find the rate" wording.', ex: 'SI 720 on 6000 in 3 y ⇒ 4%' },
            { f: 'Two parts of a sum at different rates: split P into x and P − x so that x·r₁ = (P − x)·r₂ for equal interest', w: 'The equal-interest split question.', ex: '₹10,000 at 6% and 4% equal interest ⇒ 4000 and 6000' }
          ]
        },
        {
          key: 'Time, Speed & Distance',
          name: 'Time, Speed & Distance',
          blurb: 'Motion, trains, boats, races and clocks — all of it built on three letters.',
          video: {
            title: "Time Speed Distance Class 1 for IPMAT, JIPMAT & CUET | From Basics to Advanced",
            channel: "Learn4Exam",
            note: 'Full-topic class · concepts + PYQs · 1h 26m · 1.0k views / 19 likes',
            url: "https://www.youtube.com/watch?v=KV6BKf3gkKQ"
          },
          formulas: [
            { f: 'Speed = Distance/Time; Distance = Speed × Time; Time = Distance/Speed', w: 'The base relation. Write the units before substituting; they are where these questions are lost.', ex: '60 km in 45 min = 60/(45/60) = 80 km/h' },
            { f: '1 km/h = 5/18 m/s;  1 m/s = 18/5 km/h', w: 'The conversion used in every train question. Multiply by 5/18 going to m/s.', ex: '72 km/h = 20 m/s' },
            { f: 'Same distance: if speeds are a : b, times are b : a', w: 'Distance is fixed, so speed and time are inversely proportional.', ex: 'Speeds 3:4 ⇒ times 4:3' },
            { f: 'Speed becomes a/b of the original ⇒ time becomes b/a of the original', w: 'A single ratio change, useful for "he would have been 20 minutes earlier" wordings.', ex: 'Speed 3/4 of usual ⇒ time 4/3, i.e. 33% more' },
            { f: 'Average speed (equal distances) = 2xy/(x + y)', w: 'The harmonic mean. Correct only when the two distances are equal.', ex: '30 and 60 km/h each way ⇒ 40 km/h, not 45' },
            { f: 'Average speed = Total distance / Total time', w: 'The only universally true average. For unequal times, add times, never average speeds.', ex: '1 h at 40, 2 h at 70 ⇒ 180/3 = 60 km/h' },
            { f: 'Average speed for three equal distances = 3xyz/(xy + yz + zx)', w: 'The three-term harmonic mean.', ex: '10, 20, 30 ⇒ 180/11 ≈ 16.36 km/h' },
            { f: 'Late by t₁ at speed v₁, early by t₂ at speed v₂: D = v₁v₂(t₁ + t₂)/(v₂ − v₁)', w: 'The "reaches the station late / early" question, in one line. Put both lags in the same unit before substituting.', ex: '20 km/h late 5 min, 25 km/h early 10 min ⇒ 20×25×0.25 ÷ 5 = 25 km' },
            { f: 'Two bodies moving towards each other: time to meet = D/(a + b); the meeting point is at a·D/(a + b) from the first', w: 'Relative speed adds, and the distances split in the ratio of the speeds.', ex: 'D 300, 40 and 60 ⇒ 3 h, meeting 120 km from the first' },
            { f: 'Two bodies in the same direction: time to meet = D/|a − b|', w: 'Relative speed subtracts; the faster one closes the gap.', ex: 'Gap 50 km, 70 vs 60 ⇒ 5 h' },
            { f: 'Train crossing a pole: t = L/v.  Crossing a platform: t = (L + P)/v', w: 'A pole has zero length. A platform is added to the train.', ex: '200 m at 20 m/s ⇒ 10 s for a pole, 20 s for a 200 m platform' },
            { f: 'Two trains, opposite directions: t = (L₁ + L₂)/(v₁ + v₂). Same direction: (L₁ + L₂)/(v₁ − v₂)', w: 'The relative-speed rule applied to the combined length.', ex: '150 m + 250 m at 30 + 20 m/s ⇒ 8 s' },
            { f: 'Boat: downstream speed = u + v, upstream = u − v', w: 'u is still-water speed, v is the stream.', ex: 'u 12, v 4 ⇒ 16 down, 8 up' },
            { f: 'Still-water speed u = (downstream + upstream)/2;  stream v = (downstream − upstream)/2', w: 'Recovers both from the two timings.', ex: '18 and 10 ⇒ u = 14, v = 4' },
            { f: 'Same distance down and up: total time = D/(u + v) + D/(u − v)', w: 'The round trip. Its average speed is (u² − v²)/u.', ex: 'D 48, u 12, v 4 ⇒ 3 + 6 = 9 h' },
            { f: 'Race: A beats B by d metres ⇒ when A runs L, B runs L − d, so vA : vB = L : (L − d)', w: 'Converts a "beats by" result into a speed ratio.', ex: '100 m, beats by 10 m ⇒ 10 : 9' },
            { f: 'A beats B by t seconds ⇒ B takes t seconds longer over the same distance', w: 'The time form of the same fact.', ex: 'A 10 s, wins by 2 s ⇒ B 12 s' },
            { f: 'A gives B a start of d metres ⇒ B has d metres less to run', w: 'A head start, not a handicap in time.', ex: '200 m race, 20 m start ⇒ B runs 180' },
            { f: 'Circular track, opposite directions: meet every C/(v₁ + v₂)', w: 'The circumference divided by the relative speed.', ex: 'C 600 m, 4 and 6 m/s ⇒ 60 s apart' },
            { f: 'Circular track, same direction: first meet at C/|v₁ − v₂|, then the faster has gained one full lap', w: 'The faster runner must gain exactly one lap.', ex: 'C 600, 7 and 4 ⇒ 200 s' },
            { f: 'Circular track, three runners: all meet at the LCM of their individual lap times', w: 'Simultaneous meetings are an LCM problem, not a speed problem.', ex: '40 s, 60 s, 90 s ⇒ 360 s' },
            { f: 'Escalator: speed with the flow = steps/T_up, against = steps/T_down; the escalator\u2019s own speed is half their sum', w: 'Treat it exactly as a stream question: your walking speed and the escalator\u2019s speed add or subtract.', ex: '60 steps: 20 s up, 60 s down ⇒ 3 and 1 steps/s ⇒ escalator 1 step/s, you 2' },
            { f: 'Angle between clock hands = |30H − 5.5M| degrees', w: 'H is the hour on the dial, M the minutes. If the result exceeds 180, subtract from 360.', ex: '3:40 ⇒ |90 − 220| = 130°' },
            { f: 'Clock hands coincide every 65 5/11 minutes; are opposite every 65 5/11 minutes; are at right angles every 32 8/11 minutes', w: 'The relative speed is 5.5° per minute, and 360/5.5 = 65 5/11.', ex: 'They next coincide 5 5/11 min after 12:05' },
            { f: 'Faulty clock gaining g minutes per day: correct time = shown × 1440/(1440 ± g)', w: 'The ratio of the two rates, applied to elapsed time.', ex: 'Gains 5 min/day: shows 24 h 5 min when 24 h have passed' },
            { f: 'Speed of a train from a man walking: relative speed = L/t, then add or subtract his speed', w: 'The "train overtakes a walking man" variant.', ex: 'L 180 m in 9 s ⇒ 20 m/s relative; man 2 m/s ⇒ train 22 m/s' }
          ]
        },
        {
          key: 'Time & Work',
          name: 'Time & Work',
          blurb: 'Efficiency, pipes and cisterns, and the alternate-day variants.',
          video: {
            title: "Time and Work in One Shot | IPMAT + JIPMAT 2026 Quants",
            channel: "IPMAT Wallah",
            note: "Exam-focused concepts + PYQ-based practice, six timestamped questions · 1h 25m 43s · 12,687 views / 235 likes · stats snapshot: 18 Dec 2026",
            url: "https://www.youtube.com/watch?v=z_A_yp1NKzo"
          },
          formulas: [
            { f: 'Work = Rate × Time;  one day\'s work = 1/n if a job takes n days', w: 'The unitary form. Everything else in this topic is this line, rearranged.', ex: 'A job in 12 days ⇒ 1/12 per day' },
            { f: 'A in a days, B in b days, together: 1/a + 1/b = 1/T, so T = ab/(a + b)', w: 'The two-worker formula. Learn the product-over-sum shape; it saves a step every time.', ex: '6 and 12 ⇒ 72/18 = 4 days' },
            { f: 'A alone in a, B alone in b, together in T ⇒ a = bT/(b − T), b = aT/(a − T)', w: 'Going backwards from the combined time.', ex: 'Together 4, B alone 12 ⇒ A alone 6' },
            { f: 'Efficiency ∝ 1/time. If A is k times as efficient as B, A takes 1/k of B\'s time', w: 'The efficiency wording and the time wording are inverses. Do the inversion first, then substitute.', ex: 'A twice as efficient as B ⇒ efficiency 2:1, time 1:2; if B takes 20 days, A takes 10' },
            { f: 'M₁D₁H₁/W₁ = M₂D₂H₂/W₂', w: 'The men-days-hours chain for two work situations. Every "how many more men" question is this.', ex: '12 men × 8 days = 96 man-days for the job ⇒ 16 men need 96/16 = 6 days' },
            { f: 'Work done = (number of workers) × (days) × (hours/day) × (efficiency)', w: 'The expanded chain; useful when efficiency differs between groups.', ex: '5 men × 6 d × 8 h × 1.2 = 288 man-hours' },
            { f: 'Pipes: inlet adds 1/a per hour, outlet subtracts 1/b. Together: 1/a − 1/b', w: 'Negative work. Keep the signs before you invert.', ex: 'Fills in 6 h, drains in 9 h ⇒ 1/6 − 1/9 = 1/18, so 18 h' },
            { f: 'Two inlets and one outlet: 1/a + 1/b − 1/c', w: 'Three-term pipe question; the outlet can dominate and the tank never fills.', ex: '4, 6 in; 12 out ⇒ 1/4 + 1/6 − 1/12 = 1/3, so 3 h' },
            { f: 'Alternate days: work in 2 days = 1/a + 1/b; find the number of pairs, then the remainder', w: 'Never halve the combined time — the workers do not share every day.', ex: 'A 10 d, B 15 d: 1/10 + 1/15 = 1/6 per pair ⇒ 5 pairs = 5/6 in 10 d, then A does 1/6 at 1/10 ⇒ 11⅔ days' },
            { f: 'A leaves after k days: work done = k(1/a + 1/b), remainder done by B alone', w: 'The "A left, B finished" pattern, in two steps.', ex: 'Together 1/12 per day; after 4 days 1/3 done, B alone does 2/3 at 1/20 ⇒ 13⅓ d' },
            { f: 'Wages ∝ work done; for the same job, wages ∝ efficiency, so inversely to individual times', w: 'Money follows output, not hours. Split the wage in the ratio of the work each did.', ex: 'A 6 d, B 12 d: A does 2/3 of the job ⇒ 2:1' },
            { f: 'If A and B together take T and A alone takes a, B alone = aT/(a − T)', w: 'The subtraction version. The answer must be longer than the combined time.', ex: 'Together 3, A alone 4 ⇒ 12 days' },
            { f: 'LCM method: take total work = LCM of all times, convert each worker to units per day', w: 'Removes every fraction from the paper. The fastest route in a timed section.', ex: 'A 6 d, B 4 d ⇒ work 12 units: A 2/day, B 3/day, together 5/day ⇒ 2.4 d' },
            { f: 'Work done in n days = n × (combined rate). Fraction remaining = 1 − that', w: 'Tracks a multi-worker job day by day.', ex: 'Rate 1/8 for 3 days ⇒ 5/8 left' },
            { f: 'Wage share = work done by that worker ÷ total work', w: 'The proportional split once the job is complete; count days worked, not days available.', ex: 'A alone 6 d works 3 days (= 1/2), B alone 10 d works 5 days (= 1/2) ⇒ equal shares' },
            { f: 'Two-part jobs: (rate₁ × days₁) + (rate₂ × days₂) = 1', w: 'Use it when a second worker joins or a worker speeds up part of the way through.', ex: 'A alone 12 d; A works all 8 days with B ⇒ A does 8/12 = 2/3, B does 1/3 in 8 d ⇒ B alone 24 d' },
            { f: 'A is 25% more efficient than B ⇒ time ratio A:B = 4:5', w: 'Convert any efficiency percentage into a time ratio by inverting.', ex: 'B 20 days ⇒ A 16' },
            { f: 'Number of days for a group = total work / (group rate); adding one worker adds that worker\'s rate', w: 'For "how many men are needed" questions, set up the rate sum and solve.', ex: 'Rates 1/12 and 1/18 ⇒ third worker needs 1/36 to finish in 6 days' },
            { f: 'Efficiency in people: if m men do a job in d days, one man does it in md days', w: 'Converts any "m men in d days" statement into a single rate you can combine with another.', ex: '6 men in 10 days ⇒ one man needs 60 days ⇒ rate 1/60' },
            { f: 'Men and women: if a men or b women can finish in t days, then 1 man = (b/a) women in rate', w: 'The equivalence converts a mixed gang into one kind of worker before adding rates.', ex: '3 men or 5 women in 20 days ⇒ 1 man = 5/3 women ⇒ 2 men + 3 women = 19/3 women-…' },
            { f: 'Mixed gang: workers × days is the same for each group, so m₁d₁ = m₂d₂ for the same job', w: 'The constancy of man-days, which is the whole of every "how many men" question.', ex: '8 men in 15 days = 12 men in 10 days' },
            { f: 'Leak in a tank: inlet fills in a, leak empties in b separately; together the net rate is 1/a − 1/b', w: 'Signs before inversion. If the leak is slower, the tank still fills, more slowly.', ex: 'Fills in 4 h, leaks in 12 h ⇒ 1/4 − 1/12 = 1/6, so 6 h' },
            { f: 'Pipe opened late: fill at rate r₁ for t₁, then r₁ + r₂ until full; solve r₁t₁ + (r₁ + r₂)t₂ = 1', w: 'The two-stage pipe problem, which needs the elapsed time on each rate.', ex: 'A alone 8 h; A runs 2 h, then A + B finish in 2 more ⇒ B alone 8 h' }
          ]
        },
        {
          key: 'AMA',
          name: 'Averages, Mixtures & Alligation',
          // The shelf labels this area's topic "AMA"; the sheet spells it out.
          // Both names must reach the same topic, or the practice button would
          // open an empty view.
          alias: ['AMA'],
          blurb: 'Averages, weighted means, replacement, and the alligation cross.',
          videos: [
            {
              title: 'Averages for IPMAT, JIPMAT & CUET | From Basics to Advanced',
              channel: 'Learn4Exam',
              subject: 'Averages',
              note: 'Complete topic class · concepts + questions · 1h 33m · 1.2k views / 33 likes',
              url: 'https://www.youtube.com/watch?v=wsCd6gTI8g8'
            },
            {
              title: '5 Varieties of Mixture Problems | 10 Important Questions | CAT & IPMAT',
              channel: 'Unacademy CAT · Ronak Shah',
              subject: 'Mixtures & Alligation',
              note: '5 core problem types + 10 questions · 34m · 96.0k views / 2.1k likes',
              url: 'https://www.youtube.com/watch?v=888mZGb_gHk'
            }
          ],
          formulas: [
            { f: 'Average = Sum/n;  Sum = Average × n', w: 'The definition, and the second half is the one that solves most questions.', ex: 'Avg 42 over 15 items ⇒ sum 630' },
            { f: 'Weighted average = (n₁x₁ + n₂x₂ + …)/(n₁ + n₂ + …)', w: 'Groups of different sizes. The weights are the counts, not the values.', ex: '20 boys at 60, 30 girls at 70 ⇒ (1200 + 2100)/50 = 66' },
            { f: 'Combined mean of two groups = (n₁x̄₁ + n₂x̄₂)/(n₁ + n₂)', w: 'The same formula written with the group means, which is how it is usually given.', ex: 'Means 50 and 70, sizes 40 and 60 ⇒ 62' },
            { f: 'Every value increased by k ⇒ the average increases by k; every value multiplied by k ⇒ the average multiplies by k', w: 'Shift and scale. Lets you ignore the constant part of a long list.', ex: 'Average of (2xᵢ + 5) = 2(mean) + 5' },
            { f: 'Adding a member: new average = (old sum + new value)/(n + 1)', w: 'For "a teacher joins and the average rises" wording, work with sums, never with the averages alone.', ex: '9 students average 15 (sum 135); a teacher makes it 16 over 10 ⇒ 160 − 135 = 25 years' },
            { f: 'Replacing a member: change in sum = (change in average) × n', w: 'The difference between the outgoing and incoming value equals n times the average shift.', ex: '25 people, average up 1.2 ⇒ new person is 30 older' },
            { f: 'Increase x replaces y in n members, average changes by d ⇒ x − y = nd', w: 'The replacement rule in the form exam questions actually use it.', ex: '25 people, average rises 1.2 ⇒ the newcomer is 25 × 1.2 = 30 years older' },
            { f: 'Sum of deviations from the mean = 0', w: 'Use it to check an average you have computed, or to solve for one missing value.', ex: 'Deviations +7, −3, +1, −5 must balance to 0' },
            { f: 'Average of first n natural numbers = (n + 1)/2', w: 'Consecutive numbers average to the middle term.', ex: '1 to 99 ⇒ 50' },
            { f: 'Average of first n odd numbers = n;  first n even numbers = n + 1', w: 'Two results worth carrying in memory for speed.', ex: 'First 50 odd numbers average 50' },
            { f: 'Average of n consecutive terms of an AP = (first + last)/2 = the middle term', w: 'True for any evenly spaced list, not only 1..n.', ex: '7, 11, 15, 19, 23 ⇒ 15' },
            { f: 'Average of squares 1²..n² = (n + 1)(2n + 1)/6;  of cubes = n(n + 1)²/4', w: 'For the series-average questions.', ex: 'Squares to 10 average 38.5' },
            { f: 'Average speed for two equal distances = 2xy/(x + y)', w: 'The harmonic mean; identical to the speed formula, and asked as an "average" question.', ex: '40 and 60 ⇒ 48' },
            { f: 'New average when a value is added twice / removed: adjust the sum, then redivide', w: 'Any change to the list changes the sum, never the count you forgot to update.', ex: 'Sum 480 over 12; remove 60 ⇒ 420/11 = 38.18' },
            { f: 'Alligation: (quantity of cheaper)/(quantity of dearer) = (dearer − mean)/(mean − cheaper)', w: 'Mixing two things of known price to hit a target price. Cross-subtract, never cross-divide.', ex: '₹30 and ₹45 to make ₹35 ⇒ (45 − 35):(35 − 30) = 2:1' },
            { f: 'Alligation with three components: apply it pairwise to the two that straddle the mean first', w: 'Three-way mixtures are reduced to two two-way ones.', ex: '₹20, ₹30, ₹45 to make ₹32 ⇒ combine 20 and 30 first' },
            { f: 'Replacement: after n operations removing x from V, milk left = V(1 − x/V)^n', w: 'Repeated removal-and-refill. The fraction removed stays constant while the quantity shrinks.', ex: 'V 40, remove 4, thrice ⇒ 40(0.9)³ = 29.16 L' },
            { f: 'Alligation from the final ratio: mean = (n₁x₁ + n₂x₂)/(n₁ + n₂) rearranged for the unknown', w: 'When the quantities are known and the resulting concentration is given.', ex: '3 L at 20% and 2 L at 45% ⇒ 30%' },
            { f: 'Mixing with water: if the mixture is p% milk, the milk : water ratio is p : (100 − p)', w: 'Turns a percentage into a ratio before alligation.', ex: '72% milk ⇒ 72 : 28 = 18 : 7' },
            { f: 'Dilution to a target concentration: V₁c₁ = V₂c₂', w: 'Adding pure solvent keeps the solute fixed and raises the volume.', ex: '200 mL of 40% diluted to 25% ⇒ 320 mL' },
            { f: 'Alligation from three components: mix the two that lie either side of the target first, then mix the result with the third', w: 'A three-way mixture is always two two-way ones; doing it in one cross does not work.', ex: '₹20, ₹30, ₹45 to reach ₹32: 20 and 30 combine, then the blend meets 45' },
            { f: 'Repeated dilution with replacement: final concentration = initial × (1 − x/V)ⁿ', w: 'The same formula as the milk-and-water replacement, written as a concentration.', ex: 'V 50 L, remove 5 L three times ⇒ 0.9³ = 72.9% of the original' },
            { f: 'Average of a mixture = (Σ quantity × strength) / Σ quantity', w: 'The weighted mean of concentrations, which is what alligation is solving for.', ex: '3 L at 20% and 2 L at 45% ⇒ 150/5 = 30%' }
          ]
        },
        {
          key: 'Ratio, Proportion & Partnership',
          name: 'Ratio, Proportion & Partnership',
          blurb: 'Ratios, proportions, variation, ages and the capital × time rule for partnerships.',
          video: {
            title: "Complete Ratio, Proportion & Variation in One Shot | CAT 2026 Quant Marathon",
            channel: "Unacademy CAT · Ravi Sir",
            subject: "Ratio & Proportion",
            note: "Ratio, proportion & variation one-shot · partnership not specifically covered · 3h 32m · 26.0k views / 490 likes",
            url: "https://www.youtube.com/watch?v=PQUEcVAS8yk"
          },
          formulas: [
            { f: 'a : b = a/b;  duplicate ratio a² : b²;  sub-duplicate √a : √b;  sub-triplicate a^(1/3) : b^(1/3)', w: 'The named ratio operations, which appear as a one-mark definition question.', ex: 'Duplicate of 2:3 is 4:9' },
            { f: 'a : b = c : d ⇔ ad = bc', w: 'The cross-product test, and the way to solve for an unknown in a proportion.', ex: '3:4 = x:20 ⇒ 4x = 60 ⇒ x = 15' },
            { f: 'Continued proportion a : b = b : c ⇒ b² = ac, so b = √(ac)', w: '"Mean proportional" wording. b sits between the two.', ex: '4 and 9 ⇒ b = 6' },
            { f: 'Third proportional to a and b is b²/a', w: 'A different question from the mean proportional — read which one is asked.', ex: '3 and 6 ⇒ 12' },
            { f: 'If a/b = c/d then (a + b)/(a − b) = (c + d)/(c − d)', w: 'Componendo and dividendo. Turns a ratio equation into a linear one.', ex: '(x+3)/(x−3) = 5/2 ⇒ x = 7' },
            { f: 'If a/b = c/d = e/f = k then (pa + qc + re)/(pb + qd + rf) = k', w: 'Adding numerators and denominators preserves the ratio. Very fast for three-part questions.', ex: '2/3 = 4/6 ⇒ 6/9 = 2/3' },
            { f: 'Combining a : b and b : c ⇒ a : b : c by making b common (LCM of the two b values)', w: 'The standard three-term ratio build.', ex: '2:3 and 4:5 ⇒ 8 : 12 : 15' },
            { f: 'Dividing a total T in the ratio a : b : c: shares are Ta/(a+b+c), Tb/(a+b+c), Tc/(a+b+c)', w: 'The partition formula, used in every "divide the money" question.', ex: '₹2400 in 3:4:5 ⇒ 600, 800, 1000' },
            { f: 'Partnership profit ratio = (capital × time) ratio', w: 'Money and months both count. A partner who joins late earns only for the months he was in.', ex: 'A 10,000 for 12 m, B 20,000 for 6 m ⇒ 120 : 120 ⇒ equal' },
            { f: 'Sleeping partner gets a fixed share first; the rest is divided by capital × time', w: 'Two-stage partnership. Do the deduction before the ratio.', ex: 'Salary ₹6000 to B first, then 3:2 on the remainder' },
            { f: 'Ages: present ratio a : b; after n years the ratio becomes (a + n) : (b + n)', w: 'Keep the same multiplier x on both sides and solve.', ex: '4:5 now, 5:6 in 5 years ⇒ x = 5, ages 20 and 25' },
            { f: 'Ages ratio before n years (a − n) : (b − n); the difference between ages stays constant', w: 'The constant difference is the fastest handle on age questions.', ex: 'Difference 2x stays 2x at every point in time' },
            { f: 'Two numbers in the ratio a : b, difference d ⇒ numbers are ad/(b − a) and bd/(b − a)', w: 'The "difference is d" variant.', ex: 'Ratio 3:5, difference 12 ⇒ 18 and 30' },
            { f: 'Addition/subtraction from both terms: the ratio of the amounts added is the ratio of the changes in proportion', w: 'Set up (a + k) : (b + k) and solve cross-multiplied.', ex: '3:4 with 2 added to each ⇒ 5:6' },
            { f: 'Direct variation y ∝ x ⇒ y = kx.  Inverse variation y ∝ 1/x ⇒ y = k/x', w: 'The two variation statements, and their constant of proportionality.', ex: 'y ∝ x with y = 12 at x = 3 ⇒ k = 4' },
            { f: 'Joint variation y ∝ xz ⇒ y = kxz', w: 'Two drivers at once, used in work and geometry word problems.', ex: 'Area of a triangle varies jointly with base and height' },
            { f: 'Coins: if the numbers of ₹1, ₹2, ₹5 coins are in ratio a : b : c, value ratio is a : 2b : 5c', w: 'Number ratio and value ratio are different questions — this converts between them.', ex: 'Counts 2:3:4 ⇒ values 2:6:20' },
            { f: 'If a : b = 2 : 3 then a = 2x, b = 3x — always substitute the multiplier, never the ratio numbers', w: 'The single habit that prevents most ratio errors.', ex: 'Sum 40 ⇒ 5x = 40 ⇒ x = 8, so 16 and 24' }
          ]
        }
      ]
    },
    {
      key: 'Algebra',
      name: 'Algebra',
      blurb: 'Equations, quadratics, inequalities, logs and sequences — where most of the reasoning marks sit.',
      topics: [
        {
          key: 'Linear Equations & Systems',
          name: 'Linear Equations & Systems',
          blurb: 'One variable, two variables, consistency, and the word problems that hide behind them.',
          formulas: [
            { f: 'ax + b = 0 ⇒ x = −b/a (a ≠ 0)', w: 'The simplest linear equation. Isolate, then divide by the coefficient.', ex: '5x − 20 = 0 ⇒ x = 4' },
            { f: 'Two equations a₁x + b₁y = c₁ and a₂x + b₂y = c₂: unique solution ⇔ a₁/a₂ ≠ b₁/b₂', w: 'The consistency test, asked as a definition question far more often than it is needed for solving.', ex: '2x + 3y = 5 and 4x + 5y = 9 ⇒ 2/4 ≠ 3/5, so unique' },
            { f: 'Infinitely many solutions ⇔ a₁/a₂ = b₁/b₂ = c₁/c₂. No solution ⇔ a₁/a₂ = b₁/b₂ ≠ c₁/c₂', w: 'Same coefficients but a different constant means parallel lines.', ex: '3x + 6y = 9 and x + 2y = 3 ⇒ the same line ⇒ infinite' },
            { f: 'Elimination: multiply to make the coefficient of one variable equal, then subtract', w: 'The workhorse method when the numbers are ugly but the coefficients are nearly equal.', ex: '2x + 3y = 12, 4x + 3y = 18 ⇒ subtract: 2x = 6 ⇒ x = 3, y = 2' },
            { f: 'Cramer\'s rule: x = (c₁b₂ − c₂b₁)/(a₁b₂ − a₂b₁), y = (a₁c₂ − a₂c₁)/(a₁b₂ − a₂b₁)', w: 'Determinant form of the solution, and the fastest route when the coefficients are small integers.', ex: 'x + y = 5, 2x − y = 1 ⇒ x = 2, y = 3' },
            { f: 'Three equations in three unknowns: eliminate one variable twice, leaving a 2 × 2 system', w: 'Always eliminate the same variable from both pairs, or the new system is useless.', ex: 'x + y + z = 6, x − y = 2, y − z = 1 ⇒ (4, 2, 3)' },
            { f: 'Homogeneous pair ax + by = 0, cx + dy = 0 has a non-trivial solution ⇔ ad − bc = 0', w: 'The "non-zero solution" wording; a zero determinant is the condition.', ex: 'x + 2y = 0, 3x + 6y = 0 ⇒ 1×6 − 2×3 = 0, so a non-trivial solution exists' },
            { f: 'Number word problems: two-digit number = 10a + b; reversing gives 10b + a; the difference is 9(a − b)', w: 'The digit-sum and reversal family. The 9× difference is a shortcut worth carrying.', ex: '73 − 37 = 36 = 9 × 4' },
            { f: 'Sum of digits and the number give two equations; solve for a and b', w: 'The standard two-digit question, set up once and reused.', ex: 'Number 10a + b with a + b = 9 and 10a + b = 8a + …' },
            { f: 'Age problems: write every age relative to the same base year', w: 'Two equations, one for "now" and one for "n years ago / later".', ex: 'Father 4× son now, 2× in 12 years ⇒ 12 and 48' },
            { f: 'Work with a fraction of the whole: let the total be x and translate each clause into an equation', w: 'The "one-third of a number exceeds one-fourth by 3" family.', ex: 'x/3 − x/4 = 3 ⇒ x = 36' },
            { f: 'If x + 1/x = k then x² + 1/x² = k² − 2 and x³ + 1/x³ = k³ − 3k', w: 'Symmetric expressions. Every "find the value of" question in this family is one of these three.', ex: 'x + 1/x = 3 ⇒ x² + 1/x² = 7, x³ + 1/x³ = 18' },
            { f: '(x + y)² = x² + 2xy + y²;  (x − y)² = x² − 2xy + y²;  x² − y² = (x + y)(x − y)', w: 'The three identities that appear in every algebra paper, usually disguised.', ex: '57² − 43² = (100)(14) = 1400' },
            { f: 'x³ + y³ = (x + y)(x² − xy + y²);  x³ − y³ = (x − y)(x² + xy + y²)', w: 'Sum and difference of cubes. Recognise the pattern instead of expanding.', ex: '27 + 125 = 3³ + 5³ = 8 × 19 = 152' },
            { f: '(x + y + z)² = x² + y² + z² + 2(xy + yz + zx)', w: 'Three-variable expansion, needed for the "given the sum and the sum of squares" question.', ex: 'x + y + z = 0 ⇒ x² + y² + z² = −2(xy + yz + zx)' },
            { f: 'If x + y + z = 0 then x³ + y³ + z³ = 3xyz', w: 'A very fast result when the condition appears in the question.', ex: '1 + 2 − 3 = 0 ⇒ 1 + 8 − 27 = −18 = 3(1)(2)(−3)' }
          ]
        },
        {
          key: 'Quadratics & Polynomials',
          name: 'Quadratics & Polynomials',
          blurb: 'Roots, discriminants, symmetric functions and the remainder theorem.',
          formulas: [
            { f: 'ax² + bx + c = 0 ⇒ x = [−b ± √(b² − 4ac)]/2a', w: 'The quadratic formula. Factorise first when the coefficients are small — it is faster and safer.', ex: '2x² − 7x + 3 = 0 ⇒ x = 3 or 1/2' },
            { f: 'Discriminant D = b² − 4ac; D > 0 two distinct real, D = 0 equal real, D < 0 no real roots', w: 'The nature-of-roots test, in one line.', ex: 'x² + 4x + 4 has D = 0, so a repeated root −2' },
            { f: 'Sum of roots α + β = −b/a;  product αβ = c/a', w: 'Vieta\'s relations. Almost every "find the value of" question uses only these two.', ex: '2x² − 5x + 3: sum 5/2, product 3/2' },
            { f: 'α² + β² = (α + β)² − 2αβ', w: 'The most-asked symmetric expression. All the others reduce to it.', ex: 'Sum 5, product 6 ⇒ 25 − 12 = 13' },
            { f: 'α³ + β³ = (α + β)³ − 3αβ(α + β)', w: 'The cubic symmetric sum.', ex: 'Sum 5, product 6 ⇒ 125 − 90 = 35' },
            { f: 'α² − β² = (α − β)(α + β) and (α − β)² = (α + β)² − 4αβ', w: 'Difference of roots squared; gives |α − β| without solving.', ex: 'Sum 5, product 6 ⇒ (α − β)² = 1, so |α − β| = 1' },
            { f: '1/α + 1/β = (α + β)/αβ', w: 'The reciprocal-sum family, which is asked at least once per paper.', ex: 'Sum 5, product 6 ⇒ 5/6' },
            { f: 'Equation from known roots: x² − (sum)x + (product) = 0', w: 'The reverse construction, needed whenever roots are given as expressions.', ex: 'Roots 3 and −5 ⇒ x² + 2x − 15 = 0' },
            { f: 'Equation whose roots are the reciprocals: cx² + bx + a = 0', w: 'Swap the coefficients. A one-line answer.', ex: '2x² − 5x + 3 ⇒ 3x² − 5x + 2' },
            { f: 'Equation whose roots are k times the originals: a x² + kb x + k²c = 0', w: 'Scaling the roots scales the coefficients in a fixed pattern.', ex: 'Roots doubled from x² − 5x + 6 ⇒ x² − 10x + 24' },
            { f: 'Maximum / minimum of ax² + bx + c is at x = −b/(2a); the value there is c − b²/(4a)', w: 'The vertex. Minimum if a > 0, maximum if a < 0 — check the sign before answering.', ex: 'x² − 4x + 7 has minimum 3 at x = 2' },
            { f: 'If α and β are roots of ax² + bx + c = 0, the equation with roots α + k, β + k is a(x − k)² + b(x − k) + c = 0', w: 'Shifted roots, obtained by replacing x with x − k.', ex: 'Roots of x² − 5x + 6 shifted by 2 ⇒ x² − 9x + 20' },
            { f: 'Common root condition for two quadratics: the common root satisfies a₁b₂ − a₂b₁ … ; equal roots condition is D = 0 on the difference', w: 'Two quadratics with a common root have (c₁a₂ − c₂a₁)² = (b₁c₂ − b₂c₁)(a₁b₂ − a₂b₁).', ex: 'x² + ax + b and x² + bx + a share a root ⇒ a + b + 1 = 0' },
            { f: 'Remainder theorem: p(x) ÷ (x − a) leaves remainder p(a)', w: 'Substitute, do not divide. The fastest remaining-marks method in the section.', ex: 'p(x) = x³ − 3x + 2 at x = 2 ⇒ 8 − 6 + 2 = 4' },
            { f: 'Factor theorem: (x − a) is a factor ⇔ p(a) = 0', w: 'The factor test. Also the way to find an unknown coefficient.', ex: 'x³ − 4x² + x + k has x = 2 as a root ⇒ 8 − 16 + 2 + k = 0 ⇒ k = 6' },
            { f: 'Remainder on division by (ax + b) is p(−b/a)', w: 'The linear divisor that is not monic.', ex: 'p(x) = 2x³ + x − 5 divided by (2x − 1) ⇒ p(1/2) = −4' },
            { f: 'For a cubic ax³ + bx² + cx + d: α + β + γ = −b/a, αβ + βγ + γα = c/a, αβγ = −d/a', w: 'Vieta for three roots, asked as a symmetric-expression question.', ex: 'x³ − 6x² + 11x − 6 ⇒ roots 1, 2, 3' },
            { f: 'Product of roots of a quadratic = constant/leading; for ax² + bx + c, both roots positive ⇒ −b/a > 0 and c/a > 0', w: 'The sign test on roots, without solving.', ex: 'x² − 5x + 6: sum 5 > 0, product 6 > 0 ⇒ both roots positive' },
            { f: 'If the roots are in ratio m : n, then m n b² = (m + n)² ac', w: 'A specific exam favourite for "roots are in the ratio 2:3" questions.', ex: 'Roots in ratio 1:2 ⇒ 2b² = 9ac' },
            { f: 'Perfect-square condition: b² = 4ac makes ax² + bx + c a perfect square', w: 'Used to find an unknown that makes an expression a perfect square.', ex: 'x² + kx + 9 is a perfect square ⇒ k² = 36 ⇒ k = ±6' },
            { f: 'Number of real roots of a polynomial = number of sign changes handled case by case; for quadratics, always the discriminant', w: 'For IPMAT-level polynomials, reduce to a quadratic by substitution before counting roots.', ex: 'x⁴ − 5x² + 4 = 0 ⇒ y² − 5y + 4 ⇒ y = 1, 4 ⇒ four real roots' },
            { f: 'Remainder on division by a quadratic (x − a)(x − b): the remainder is linear, mx + c, found by substituting x = a and x = b', w: 'The quadratic-divisor remainder, which the simple remainder theorem cannot do in one step.', ex: 'p(x) = x³ − 2x + 4 by (x − 1)(x − 2): solve p(1) and p(2) for m and c' },
            { f: 'Both roots positive: sum > 0 and product > 0 with D ≥ 0. Roots of opposite sign: product < 0', w: 'The sign tests on the roots, needed for "find k so the roots are of opposite sign" questions.', ex: 'x² − kx + 4 with opposite-sign roots ⇒ 4 < 0, impossible; check the constant' },
            { f: 'If the coefficients of a quadratic are rational and one root is p + √q, the other is p − √q', w: 'The conjugate-pair rule, which fixes the other root without solving.', ex: 'Root 2 + √3 ⇒ the other is 2 − √3, so the equation is x² − 4x + 1 = 0' },
            { f: 'A quadratic has equal roots ⇔ D = 0 ⇔ it is a perfect square', w: 'The double-root condition, and the reason a tangent to a parabola gives one intersection.', ex: 'x² + kx + 9 has equal roots ⇒ k = ±6' }
          ]
        },
        {
          key: 'Inequalities & Modulus',
          name: 'Inequalities & Modulus',
          blurb: 'The rules that flip, and the intervals that answer them.',
          formulas: [
            { f: 'Multiplying or dividing an inequality by a negative number reverses the sign', w: 'The single rule that decides whether the answer is right. Everything else here is bookkeeping.', ex: '−2x > 6 ⇒ x < −3' },
            { f: 'a < x < b means x ∈ (a, b);  a ≤ x ≤ b means [a, b]', w: 'The interval notation used in every answer option.', ex: '−1 < x ≤ 4 ⇒ (−1, 4]' },
            { f: '|x| = a (a ≥ 0) ⇒ x = ±a.  |x| < a ⇒ −a < x < a.  |x| > a ⇒ x < −a or x > a', w: 'The three modulus cases. Write both branches before solving either.', ex: '|2x − 3| < 5 ⇒ −1 < x < 4' },
            { f: '|x − a| < r means x is within distance r of a: (a − r, a + r)', w: 'The distance reading of modulus, which turns word problems into intervals.', ex: '|x − 7| ≤ 2 ⇒ 5 ≤ x ≤ 9' },
            { f: '|x| + |y| ≥ |x + y|, with equality when x and y have the same sign', w: 'The triangle inequality; the equality condition is the examinable part.', ex: '|3| + |−5| = 8 > |−2|' },
            { f: '|x| = |y| ⇔ x = ±y', w: 'Two equations from one modulus equation; never square and lose a branch.', ex: '|x − 2| = |x + 4| ⇒ x = −1' },
            { f: 'Quadratic inequality: bring everything to one side, find the roots, then test the sign in each interval', w: 'The sign-scheme method. A positive leading coefficient gives "outside" for > 0 and "between" for < 0.', ex: 'x² − 5x + 6 > 0 ⇒ x < 2 or x > 3' },
            { f: 'ax² + bx + c > 0 for all x ⇔ a > 0 and D < 0', w: 'The "always positive" condition, and its mirror "always negative" (a < 0, D < 0).', ex: 'x² + kx + 4 > 0 for all x ⇒ k² < 16 ⇒ −4 < k < 4' },
            { f: '(x − a)(x − b) < 0 with a < b ⇒ a < x < b', w: 'The factored form, which is faster than expanding.', ex: '(x − 1)(x − 4) < 0 ⇒ 1 < x < 4' },
            { f: 'Rational inequality: move everything to one side, factor numerator and denominator, mark critical points, test signs', w: 'Never cross-multiply an inequality by an expression whose sign you do not know.', ex: '(x − 1)/(x + 2) > 0 ⇒ x < −2 or x > 1' },
            { f: 'AM ≥ GM ≥ HM for positive numbers, with equality only when all numbers are equal', w: 'The master inequality. Most "minimum value" questions are AM-GM in disguise.', ex: 'x + 4/x ≥ 2√4 = 4 for x > 0' },
            { f: 'For a fixed sum, the product is largest when the numbers are equal; for a fixed product, the sum is smallest when they are equal', w: 'The applied form of AM ≥ GM, used for rectangles of maximum area.', ex: 'Perimeter 40 ⇒ max area is a 10 × 10 square, 100' },
            { f: 'a² + b² ≥ 2ab, with equality at a = b', w: 'The two-variable case, and the identity behind completing the square.', ex: 'x² + 1/x² ≥ 2' },
            { f: 'If a > b and c > d then a + c > b + d (but not a − c > b − d)', w: 'Inequalities add, they do not subtract. This is a favourite trap.', ex: '5 > 3 and 4 > 1 ⇒ 9 > 4 (true), 1 > 2 (false)' },
            { f: 'Maximum of a fraction with a fixed numerator: minimise the denominator, and check the domain', w: 'Domain restrictions decide the answer more often than calculus does.', ex: '6/(x² + 3) is largest at x = 0, value 2' },
            { f: 'Wavy-curve method: plot all roots of the numerator and denominator on a number line, alternate signs from the right', w: 'Works for any number of factors once each is linear with a positive leading coefficient.', ex: '(x + 1)(x − 2)(x − 5) < 0 ⇒ x < −1 or 2 < x < 5' },
            { f: 'If a > 1 then log_a x < log_a y ⇔ x < y; if 0 < a < 1 the inequality reverses', w: 'The log inequality rule. The base decides the direction, and dropping the log without checking the base is the trap.', ex: 'log₂ x < 3 ⇒ x < 8, with x > 0' },
            { f: 'For |x − a| + |x − b| the minimum value is |a − b|, attained for every x between a and b', w: 'The modulus-sum minimum, a standard "least value" question.', ex: '|x − 2| + |x − 7| ≥ 5, attained for 2 ≤ x ≤ 7' },
            { f: 'Square-root inequalities: √(f(x)) < g(x) requires f(x) ≥ 0 AND g(x) > 0 before squaring', w: 'Squaring without the two conditions adds solutions that the original never had.', ex: '√(x − 1) < 3 ⇒ 1 ≤ x < 10' },
            { f: 'Sum of two positive quantities is minimised when they are equal (for a fixed product)', w: 'The applied AM ≥ GM form, used for "minimum of x + k/x" types.', ex: 'x + 16/x ≥ 8 for x > 0' }
          ]
        },
        {
          key: 'Logs, Surds & Indices',
          name: 'Logs, Surds & Indices',
          blurb: 'Laws of indices, the three log laws, and rationalising surds.',
          formulas: [
            { f: 'aᵐ × aⁿ = aᵐ⁺ⁿ;  aᵐ ÷ aⁿ = aᵐ⁻ⁿ;  (aᵐ)ⁿ = aᵐⁿ', w: 'The index laws. Everything in logarithms is these three read backwards.', ex: '2³ × 2⁴ = 2⁷ = 128' },
            { f: 'a⁰ = 1 (a ≠ 0);  a⁻ⁿ = 1/aⁿ;  a^(1/n) = ⁿ√a', w: 'The three definitions that turn a negative or fractional index into arithmetic.', ex: '27^(−2/3) = 1/9' },
            { f: '(ab)ⁿ = aⁿbⁿ;  (a/b)ⁿ = aⁿ/bⁿ', w: 'Distributing a power over a product, needed before combining bases.', ex: '(4 × 25)^(1/2) = 2 × 5 = 10' },
            { f: 'If aᵐ = aⁿ then m = n (a > 0, a ≠ 1)', w: 'The equating-powers move, and the reason bases must be made the same first.', ex: '2^(x+1) = 8 ⇒ 2^(x+1) = 2³ ⇒ x = 2' },
            { f: 'logₐ(xy) = logₐx + logₐy', w: 'Products become sums. The most-used log law.', ex: 'log 2 + log 5 = log 10 = 1' },
            { f: 'logₐ(x/y) = logₐx − logₐy', w: 'Quotients become differences.', ex: 'log 8 − log 2 = log 4' },
            { f: 'logₐ(xⁿ) = n logₐx', w: 'Powers come down. Use it to solve any equation with x in an exponent.', ex: 'log 8 = 3 log 2' },
            { f: 'logₐ1 = 0 and logₐa = 1', w: 'The two fixed points; also the quickest sanity check on a computed log.', ex: 'log₅1 = 0, log₇7 = 1' },
            { f: 'Change of base: logₐb = log b / log a (any common base)', w: 'Needed whenever the bases differ within one equation.', ex: 'log₂5 = log 5/log 2 ≈ 2.322' },
            { f: 'logₐb = 1/log_b a', w: 'The reciprocal relation, which collapses many "log with reciprocal bases" sums.', ex: 'log₂3 × log₃2 = 1' },
            { f: 'a^(logₐx) = x and logₐ(aˣ) = x', w: 'The inverse pair. The fastest way through exponential equations.', ex: '3^(log₃7) = 7' },
            { f: 'logₐb × log_b c = logₐc', w: 'The telescoping product, which turns a long chain into a single log.', ex: 'log₂3 × log₃5 = log₂5' },
            { f: '√a × √b = √(ab);  √a/√b = √(a/b)', w: 'Surd multiplication, valid for positive radicands.', ex: '√8 × √2 = √16 = 4' },
            { f: 'Rationalise 1/(√a + √b) by multiplying by (√a − √b)/(√a − √b)', w: 'The conjugate. Also the standard first move on a surd equation.', ex: '1/(√5 + √2) = (√5 − √2)/3' },
            { f: '√(a ± 2√b) = √x ± √y where x + y = a and xy = b', w: 'Denesting a surd. Only applies when the cross term is exactly 2√b.', ex: '√(7 + 4√3) = 2 + √3' },
            { f: 'If x = (a + √b)/c is a root, so is its conjugate (a − √b)/c', w: 'Irrational roots occur in conjugate pairs, and the same is true of complex roots.', ex: 'x² − 2x − 1 = 0 ⇒ 1 ± √2' },
            { f: 'Comparing surds: square both, or raise both to the LCM of the indices', w: 'A comparison question quietly rewards one line of algebra.', ex: '√3 vs ∛5 ⇒ cube both: 3^1.5 = 5.196 vs 5 ⇒ √3 is larger' },
            { f: 'log of a number less than 1 is negative; log of 1 is 0; the log function is increasing for base > 1', w: 'The behaviour check that eliminates wrong options.', ex: 'log₁₀ 0.01 = −2' },
            { f: 'log_b a · log_c b · log_a c = 1', w: 'The cyclic product, a one-line answer whenever three logs with rotated bases are multiplied.', ex: 'log₂3 × log₃5 × log₅2 = 1' },
            { f: 'If log_a b = x then a^x = b; always convert the log equation to its exponential form before solving', w: 'The conversion that turns an unfamiliar log equation into a familiar power equation.', ex: 'log₂ 8 = 3 ⇔ 2³ = 8' },
            { f: 'Sum of logs with the same base = log of the product; difference = log of the quotient', w: 'The two laws in the direction they are usually needed — collapsing a sum into one log.', ex: 'log 2 + log 3 + log 5 = log 30' }
          ]
        },
        {
          key: 'Advanced Algebra',
          name: 'Advanced Algebra',
          blurb: 'Binomial theorem, inequalities, logs in depth, complex numbers and the manipulation tricks CAT leans on.',
          formulas: [
            { f: '(a + b)^n = Σ C(n, k) a^(n−k) b^k for k = 0 to n', w: 'The binomial theorem. The fastest route to one coefficient without expanding.', ex: '(x + 2)^5 term in x³ is C(5,2) x³ 2² = 40x³' },
            { f: 'General term: T(k+1) = C(n, k) a^(n−k) b^k', w: 'Term from position, and the way to find the term independent of x.', ex: 'Independent term of (x + 1/x)^6 ⇒ k = 3, C(6,3) = 20' },
            { f: 'C(n,0) + C(n,1) + … + C(n,n) = 2^n', w: 'The sum of all binomial coefficients, asked directly.', ex: 'n = 6 ⇒ 64' },
            { f: 'C(n,0) − C(n,1) + C(n,2) − … = 0 for n ≥ 1', w: 'The alternating sum, which is why the odd and even coefficients are equal.', ex: 'Sum of even-indexed = sum of odd-indexed = 2^(n−1)' },
            { f: 'C(n,0) + C(n,2) + C(n,4) + … = 2^(n−1)', w: 'The even-indexed sum; the odd-indexed sum is the same.', ex: 'n = 5 ⇒ 16' },
            { f: 'C(n, r) is greatest at r = n/2 for even n, and at r = (n−1)/2, (n+1)/2 for odd n', w: 'The largest-coefficient question.', ex: 'n = 8 ⇒ greatest at r = 4' },
            { f: 'Number of terms in (a + b)^n is n + 1; in (a + b + c)^n it is C(n+2, 2)', w: 'The term counts, which appear as a standalone question.', ex: '(x + y + z)^4 has C(6,2) = 15 terms' },
            { f: 'C(n, r) + C(n, r+1) = C(n+1, r+1)', w: 'Pascal, in the direction that collapses a sum of neighbouring coefficients.', ex: 'C(5,2) + C(5,3) = C(6,3) = 20' },
            { f: 'C(n, r)/C(n, r−1) = (n − r + 1)/r', w: 'The coefficient ratio, the fast way to find where the coefficients stop growing.', ex: 'C(9,4)/C(9,3) = 6/4' },
            { f: 'Number of non-negative integer solutions of x₁ + … + xᵣ = n is C(n + r − 1, r − 1)', w: 'Stars and bars in its algebraic dress.', ex: 'x + y + z = 5 ⇒ C(7,2) = 21' },
            { f: 'Number of positive integer solutions of x₁ + … + xᵣ = n is C(n − 1, r − 1)', w: 'The at-least-one version.', ex: 'a + b + c = 5, all positive ⇒ C(4,2) = 6' },
            { f: 'AM ≥ GM ≥ HM with equality only at equality of all terms', w: 'The master inequality; almost every maximum or minimum at this level is this line.', ex: 'a + b ≥ 2√ab' },
            { f: 'If x + 1/x = k then x² + 1/x² = k² − 2, x³ + 1/x³ = k³ − 3k, x⁴ + 1/x⁴ = k⁴ − 4k² + 2', w: 'The symmetric-power ladder, which recurs with k given as a surd.', ex: 'k = 3 ⇒ 7, 18, 47' },
            { f: 'If x + y + z = xyz then x = tan A etc. give A + B + C = 180°', w: 'The substitution that turns a symmetric algebraic condition into a triangle identity.', ex: 'x + y + z = xyz for tan values' },
            { f: 'Complex: i² = −1; (a + ib)(c + id) = (ac − bd) + i(ad + bc)', w: 'The multiplication rule, needed before any modulus or argument question.', ex: '(1 + 2i)(3 − i) = 5 + 5i' },
            { f: 'Modulus and conjugate: |z|² = z z̄ = a² + b²', w: 'The identity that turns a division into a multiplication by the conjugate.', ex: 'z = 3 + 4i ⇒ |z| = 5' },
            { f: 'Argument: z = r(cos θ + i sin θ) with r = |z| and tan θ = b/a', w: 'The polar form, and de Moivre follows from it.', ex: '1 + i ⇒ r = √2, θ = 45°' },
            { f: 'De Moivre: (cos θ + i sin θ)^n = cos nθ + i sin nθ', w: 'Powers of a complex number, and the way to read nth roots.', ex: '(cos 30° + i sin 30°)^6 = cos 180° = −1' },
            { f: 'nth roots of unity: 1 + ω + ω² + … + ω^(n−1) = 0 and the roots multiply to (−1)^(n+1)', w: 'The cube-root identity 1 + ω + ω² = 0 is asked by name.', ex: 'ω³ = 1 ⇒ 1 + ω + ω² = 0' },
            { f: 'Sum of n terms of a GP with |r| < 1 is a/(1 − r), and repeated infinity gives R = Σ rᵏ', w: 'The infinite-sum result, which reappears inside AGP and probability questions.', ex: 'Σ (1/3)ᵏ from 1 = 1/2' },
            { f: 'Log in depth: a^(log_a x) = x; log_a(b·c) = log_a b + log_a c; log_a b = 1/log_b a', w: 'The three that combine into almost every manipulation question.', ex: 'log_2 3 · log_3 8 = log_2 8 = 3' },
            { f: 'Number of positive integral solutions with constraints uses stars and bars after substituting a variable', w: 'x + y + z ≤ 10 becomes x + y + z + s = 10 with s the slack.', ex: 'Introduce a slack variable for each inequality and count' },
            { f: 'If a/b = c/d = e/f = k then (pa + qc + re)/(pb + qd + rf) = k', w: 'The ratio identity, used to simplify a fraction of sums.', ex: 'All equal to 2 ⇒ the combined fraction is 2' }
          ]
        },
        {
          key: 'Sequences & Series',
          name: 'Sequences & Series',
          blurb: 'AP, GP, HP, AGP, means and the standard summations.',
          formulas: [
            { f: 'AP: nth term aₙ = a + (n − 1)d', w: 'The one formula that solves most AP questions; d is the common difference.', ex: '3, 7, 11, … ⇒ a₁₀ = 3 + 9(4) = 39' },
            { f: 'AP sum: Sₙ = n/2 [2a + (n − 1)d] = n/2 (first + last)', w: 'Two forms; the second is faster when the first and last terms are known.', ex: '1 + 3 + … + 99 = 50/2 (1 + 99) = 2500' },
            { f: 'Number of terms in an AP: n = (last − first)/d + 1', w: 'Count before you sum; an off-by-one here is the most common arithmetic slip in the topic.', ex: 'From 5 to 45 step 4 ⇒ n = 11' },
            { f: 'Three terms in AP: a − d, a, a + d. Four terms: a − 3d, a − d, a + d, a + 3d', w: 'The symmetric choice that makes the sum trivial. Always set up this way when the sum is given.', ex: 'Three terms summing to 30 ⇒ middle term 10' },
            { f: 'nth term from the end of an AP = last − (n − 1)d', w: 'For "the 5th term from the end" wording.', ex: '20 terms 2..59: 5th from the end is 59 − 4(3) = 47' },
            { f: 'If a, b, c are in AP then 2b = a + c; the arithmetic mean of a and c is (a + c)/2', w: 'The AM condition; also the way to insert means between two numbers.', ex: 'Insert 3 AMs between 2 and 18 ⇒ d = 4' },
            { f: 'Sum of first n natural numbers = n(n + 1)/2', w: 'The single most-used series identity in the section.', ex: '1 to 50 ⇒ 1275' },
            { f: 'Sum of first n odd numbers = n²;  sum of first n even numbers = n(n + 1)', w: 'Both are AP sums worth memorising.', ex: '1 + 3 + … + 19 = 100' },
            { f: 'Sum of squares = n(n + 1)(2n + 1)/6;  sum of cubes = [n(n + 1)/2]²', w: 'For series questions built from squares or cubes.', ex: '1² + … + 10² = 385' },
            { f: 'GP: nth term aₙ = a r^(n − 1)', w: 'r is the common ratio, which may be negative or fractional.', ex: '2, 6, 18, … ⇒ a₅ = 2 × 3⁴ = 162' },
            { f: 'GP sum: Sₙ = a(rⁿ − 1)/(r − 1) for r ≠ 1; Sₙ = na when r = 1', w: 'Check r = 1 separately or the denominator vanishes.', ex: '2 + 6 + 18 + 54 = 2(81 − 1)/2 = 80' },
            { f: 'Infinite GP with |r| < 1: S∞ = a/(1 − r)', w: 'The converging sum. State why |r| < 1 if the question asks for it.', ex: '8 + 4 + 2 + … = 16' },
            { f: 'If a, b, c are in GP then b² = ac; the geometric mean of a and c is √(ac)', w: 'The GM condition, and the inspection test for a GP.', ex: '4, 6, 9 ⇒ 36 = 36, so in GP' },
            { f: 'Inserting n geometric means between a and b: r = (b/a)^(1/(n+1))', w: 'The GP analogue of inserting arithmetic means.', ex: 'Two GMs between 3 and 24 ⇒ r = 2 ⇒ 6 and 12' },
            { f: 'HP: reciprocals are in AP; the nth term is 1/(a + (n − 1)d) of the reciprocal sequence', w: 'There is no direct HP sum formula at this level — convert to AP first.', ex: '1, 1/3, 1/5, … ⇒ reciprocals 1, 3, 5 in AP' },
            { f: 'Harmonic mean of a and b = 2ab/(a + b)', w: 'The third mean, and the formula behind average speed over equal distances.', ex: 'HM of 3 and 6 is 4' },
            { f: 'AM × HM = GM² for two numbers', w: 'The relation between the three means, asked as a one-line question.', ex: 'AM 5, HM 3.2 ⇒ GM = 4' },
            { f: 'AM ≥ GM ≥ HM, with equality only when the numbers are equal', w: 'The ordering, and the equality condition that decides "minimum" questions.', ex: '5, 6, 7: AM 6 > GM 5.94 > HM 5.89' },
            { f: 'AGP (a, (a + d)r, (a + 2d)r², …): Sₙ found by writing S − rS and subtracting', w: 'The subtract-the-shifted-sum trick, which turns an AGP into a GP plus a small remainder.', ex: '1 + 2x + 3x² + … ⇒ S = 1/(1 − x)² for |x| < 1' },
            { f: 'Arithmetic mean of two numbers m and n inserted as p means: each gap is (n − m)/(p + 1)', w: 'The insertion formula, in the form that avoids counting errors.', ex: 'Means between 5 and 25, five of them ⇒ gap = 20/6' },
            { f: 'Sum of n terms of a sequence defined by aₙ = aₙ₋₁ + f(n) is found by telescoping', w: 'Recurrence relations in IPMAT are almost always telescoping sums.', ex: 'aₙ₊₁ − aₙ = 2n with a₁ = 1 ⇒ aₙ = n² − n + 1' },
            { f: 'If a, b, c are in AP, then a + c = 2b; if in GP, ac = b²; if in HP, 2/ac = 1/a + 1/c', w: 'The three conditions side by side — the pattern of the question decides which to apply.', ex: 'Checking 2, 4, 8: 2(4) ≠ 10, but 4² = 16 ✓, so GP' },
            { f: 'Sum of an infinite AGP: S∞ = a/(1 − r) + dr/(1 − r)²', w: 'The closed form when the question asks for an infinite arithmetico-geometric series.', ex: '1 + 2/3 + 3/9 + … with a = 1, d = 1, r = 1/3 ⇒ 9/4' },
            { f: 'If a, b, c are in AP and also in GP then a = b = c', w: 'The equality case, asked as "prove the three numbers are equal".', ex: 'AM = GM only when the numbers coincide' },
            { f: 'Sum of n terms of a GP from the kth term = a r^(k − 1) (r^(n−k+1) − 1)/(r − 1)', w: 'The partial sum starting anywhere, not just at the first term.', ex: 'Sum of terms 3 to 7 of a GP is the whole sum minus the first two' },
            { f: 'Number of terms in a GP: n = log(last/first)/log r + 1', w: 'Recovers the count from the first and last terms, which is what the sum formula needs.', ex: 'First 3, last 768, r = 2 ⇒ n = 9' }
          ]
        },
        {
          key: 'Functions & Extrema',
          name: 'Functions & Extrema',
          blurb: 'Domain, range, composition, inverses, and finding the largest or smallest value.',
          formulas: [
            { f: 'Domain of √(f(x)) is f(x) ≥ 0; domain of 1/f(x) is f(x) ≠ 0; domain of log f(x) is f(x) > 0', w: 'The three restrictions. Take their intersection when several appear at once.', ex: '√(x − 2)/(x − 5): x ≥ 2 and x ≠ 5' },
            { f: 'f(g(x)) means apply g first, then f', w: 'Order matters, and f(g(x)) is generally not g(f(x)).', ex: 'f(x) = x², g(x) = x + 1 ⇒ f(g(2)) = 9, g(f(2)) = 5' },
            { f: 'Inverse: swap x and y, then solve for y. f⁻¹ exists only if f is one-one and onto', w: 'The monotonicity test is quicker than the algebra for "does the inverse exist".', ex: 'f(x) = 3x + 2 ⇒ f⁻¹(x) = (x − 2)/3' },
            { f: 'f(f⁻¹(x)) = x and f⁻¹(f(x)) = x on the appropriate domains', w: 'The verification identity, and the fastest way to check an inverse you found.', ex: 'f(2) = 8 ⇒ f⁻¹(8) = 2' },
            { f: 'Even function: f(−x) = f(x). Odd function: f(−x) = −f(x)', w: 'Symmetry tests. x² is even, x³ is odd, and most functions are neither.', ex: 'x² + cos x is even; x³ + x is odd' },
            { f: 'Graph shifts: f(x − a) moves right by a; f(x) + b moves up by b; −f(x) reflects in the x-axis; f(−x) reflects in the y-axis', w: 'Transformations, which questions test by asking for the equation of a moved graph.', ex: 'y = (x − 3)² is y = x² moved 3 right' },
            { f: '|f(x)| reflects the negative part above the x-axis; f(|x|) discards the left half and mirrors the right', w: 'Two different operations that look alike on the page.', ex: '|x − 2| touches the axis at x = 2' },
            { f: 'For a quadratic ax² + bx + c, the extremum is at x = −b/2a, and its value is c − b²/4a', w: 'The most reliable extremum tool at this level.', ex: '2x² − 8x + 11 has minimum 3 at x = 2' },
            { f: 'For a rational function of the form (ax² + bx + c)/(dx² + ex + f), the range is found by setting y = f(x) and requiring a real root', w: 'The discriminant-in-y method, which beats calculus for range questions.', ex: 'y = x/(x² + 1) has range [−½, ½]' },
            { f: 'AM-GM for extrema: for positive x, x + k/x ≥ 2√k', w: 'Faster than calculus whenever the expression is a sum of a term and its reciprocal.', ex: 'x + 9/x ≥ 6 for x > 0' },
            { f: 'If f(x) = ax + b, then f(f(x)) = a²x + ab + b; iterating n times gives aⁿx + b(aⁿ − 1)/(a − 1)', w: 'Iterated linear functions, which IPMAT asks as a "find fⁿ(1)" question.', ex: 'f(x) = 2x + 1 ⇒ f(f(1)) = 7' },
            { f: 'Greatest integer function [x]: the largest integer ≤ x. [x + n] = [x] + n for integer n', w: 'The step function, recognisable by its square brackets. {x} = x − [x] is the fractional part.', ex: '[3.7] = 3, {3.7} = 0.7' },
            { f: 'Number of solutions of f(x) = g(x) is the number of intersection points of their graphs', w: 'The graphical reading, which is often the only tractable method.', ex: 'x² = 2ˣ has three intersections' },
            { f: 'Monotonic functions: f′(x) > 0 means increasing; for non-calculus questions, check f(x₁) < f(x₂) whenever x₁ < x₂', w: 'The definition of increasing, used to decide invertibility.', ex: 'eˣ is increasing, so it has an inverse' },
            { f: 'Composite of even and odd: even∘even is even, odd∘odd is odd, even∘odd is even', w: 'The parity rules, asked as a quick identification question.', ex: '(x²)³ is even' },
            { f: 'If f(x + y) = f(x) + f(y), then f is linear, f(0) = 0, and f(nx) = nf(x)', w: 'Functional equations of the Cauchy type, which almost always have f(x) = kx as the solution.', ex: 'f(5) = 5f(1)' }
          ]
        }
      ]
    },
    {
      key: 'Geometry',
      name: 'Geometry',
      blurb: 'Triangles, circles, polygons, coordinates, mensuration and heights — every figure IPMAT draws.',
      topics: [
        {
          key: 'Triangles & Similarity',
          name: 'Triangles & Similarity',
          blurb: 'Angles, congruence, similarity ratios, centres and the special lines.',
          formulas: [
            { f: 'Angle sum of a triangle = 180°; exterior angle = sum of the two interior opposite angles', w: 'The two angle facts that unlock most triangle diagrams.', ex: 'Exterior 110° ⇒ the two opposite interior angles sum to 110°' },
            { f: 'Area = ½ × base × height;  Area = ½ ab sin C', w: 'The sine form is the one that works when no height is drawn.', ex: 'a = 6, b = 8, C = 30° ⇒ ½ × 6 × 8 × ½ = 12' },
            { f: 'Heron: Area = √[s(s − a)(s − b)(s − c)], s = (a + b + c)/2', w: 'Three sides and no height. Also useful as a check on any other method.', ex: 'Sides 13, 14, 15 ⇒ s = 21, area = 84' },
            { f: 'Area = rs, where r is the inradius and s the semi-perimeter', w: 'The inradius form; rearrange it to find r = Area/s.', ex: 'Area 84, s 21 ⇒ r = 4' },
            { f: 'Area = abc/(4R), where R is the circumradius', w: 'The circumradius form, asked as "find R".', ex: '3, 4, 5 right triangle: area 6 ⇒ R = 60/24 = 2.5' },
            { f: 'Similar triangles: corresponding sides are proportional and areas are in the ratio of the squares', w: 'The single most useful line in the topic. If sides are in ratio k, areas are in k².', ex: 'Sides 2:3 ⇒ areas 4:9' },
            { f: 'Volume of similar solids is in the ratio of the cubes of corresponding lengths', w: 'For "similar" 3-D questions, and the common error is to answer with the square.', ex: '2:3 in length ⇒ 8:27 in volume' },
            { f: 'Basic proportionality (Thales): a line parallel to one side divides the other two sides in the same ratio', w: 'The BPT condition, which is also how you prove two triangles similar.', ex: 'D on AB, DE ∥ BC, AD/DB = 2/3 ⇒ AE/EC = 2/3' },
            { f: 'Midpoint theorem: the segment joining the midpoints of two sides is parallel to the third and half its length', w: 'The fastest way to a length when the diagram has midpoints.', ex: 'BC = 14 ⇒ midsegment 7' },
            { f: 'Pythagoras: a² + b² = c² for a right triangle; the converse also holds', w: 'The test for a right angle when three sides are given.', ex: '9, 12, 15 ⇒ 81 + 144 = 225' },
            { f: 'Pythagorean triples: (3,4,5), (5,12,13), (7,24,25), (8,15,17), (9,40,41), (20,21,29) and any multiple', w: 'Recognising a triple saves the algebra in speed questions.', ex: '6, 8, 10 is 2 × (3,4,5)' },
            { f: 'Altitude to the hypotenuse: h = ab/c, and the two segments satisfy h² = (segment₁)(segment₂)', w: 'The right-triangle altitude relations, a favourite of IPMAT.', ex: 'Legs 6, 8, hypotenuse 10 ⇒ h = 4.8, segments 3.6 and 6.4' },
            { f: 'Median lengths: m_a = ½√(2b² + 2c² − a²)', w: 'Apollonius\' theorem; needed when the question gives medians instead of sides.', ex: 'Sides 4, 5, 6 ⇒ median to side 4 is ½√(100 + 72 − 16) = ½√(156)' },
            { f: 'Centroid divides each median in the ratio 2 : 1 from the vertex', w: 'Always 2:1, never 1:2 — read which end the question measures from.', ex: 'Median 18 ⇒ 12 from the vertex, 6 from the side' },
            { f: 'Incentre: the angle bisectors meet here; ∠BIC = 90° + A/2', w: 'The incentre angle formula, asked directly as a one-mark question.', ex: 'A = 60° ⇒ ∠BIC = 120°' },
            { f: 'Circumcentre: perpendicular bisectors meet here; the angle at the centre is twice the angle at the circumference', w: 'For a right triangle the circumcentre is the midpoint of the hypotenuse.', ex: 'Right triangle ⇒ R = hypotenuse/2' },
            { f: 'Orthocentre: the altitudes meet here; in a right triangle it is the right-angled vertex', w: 'The third centre, and the one whose position depends on the triangle type.', ex: 'Right triangle at B ⇒ orthocentre is B' },
            { f: 'Angle bisector theorem: BD/DC = AB/AC', w: 'Splits the opposite side in the ratio of the adjacent sides.', ex: 'AB 6, AC 9, BC 15 ⇒ BD = 6, DC = 9' },
            { f: 'Triangle inequality: the sum of any two sides exceeds the third', w: 'The test for whether a triangle exists, and for the range of a third side.', ex: 'Sides 4 and 7 ⇒ the third is between 3 and 11' },
            { f: 'Equilateral triangle: area = (√3/4)a², height = (√3/2)a, inradius a/(2√3), circumradius a/√3', w: 'The whole set, because questions mix them.', ex: 'a = 6: area 9√3, height 3√3, R = 2√3' },
            { f: 'In an isosceles right triangle with legs a: hypotenuse a√2, area a²/2', w: 'The 45-45-90 shape, which turns up in every mensuration paper.', ex: 'Legs 5 ⇒ hypotenuse 5√2' },
            { f: '30-60-90 triangle with hypotenuse 2a: sides a, a√3, 2a', w: 'The other standard triangle; identify it before using trigonometry.', ex: 'Short side 4 ⇒ sides 4, 4√3, 8' },
            { f: 'Sine rule: a/sin A = b/sin B = c/sin C = 2R', w: 'Any triangle where you know an angle and its opposite side. Also gives the circumradius at a glance.', ex: 'a = 7, A = 30° ⇒ 2R = 14 ⇒ R = 7' },
            { f: 'Cosine rule: a² = b² + c² − 2bc cos A', w: 'Two sides and the included angle, or all three sides and no angle. The only way to find an angle from three sides.', ex: 'b = 5, c = 8, A = 60° ⇒ a² = 25 + 64 − 40 = 49 ⇒ a = 7' },
            { f: 'Right triangle radii: inradius r = (a + b − c)/2, circumradius R = c/2 (c the hypotenuse)', w: 'Two one-line results that save the full area/inradius detour.', ex: '6-8-10 ⇒ r = 2, R = 5' },
            { f: 'Stewart: for a cevian d to side a splitting it into m and n: b²m + c²n = a(d² + mn)', w: 'Any median, altitude or angle-bisector length in one formula; the median case is the Apollonius theorem.', ex: 'Median to side 6 in a 4-5-6 triangle: m = n = 3, solve for d' },
            { f: 'Angle bisector length: l² = bc[1 − a²/(b + c)²]', w: 'The length of the bisector itself, distinct from where it cuts the opposite side.', ex: 'b = 6, c = 9, a = 10 ⇒ l² = 54(1 − 100/225)' },
            { f: 'Two triangles on the same base and between the same parallels have equal area', w: 'The equal-area theorem, which is the standard route to proving an area relation in a diagram.', ex: 'Any apex sliding along a line parallel to the base keeps the area fixed' },
            { f: 'Ratio of areas of two triangles with the same height = ratio of their bases; with the same base = ratio of their heights', w: 'The comparison rule that avoids computing either area.', ex: 'Bases 3:5, same height ⇒ areas 3:5' }
          ]
        },
        {
          key: 'Circles & Tangency',
          name: 'Circles & Tangency',
          blurb: 'Chords, tangents, cyclic quadrilaterals and the tangent-secant powers.',
          formulas: [
            { f: 'Circumference = 2πr;  area = πr²', w: 'The two base formulas; π ≈ 22/7 or 3.14 depending on the numbers given.', ex: 'r = 7 ⇒ circumference 44, area 154' },
            { f: 'Length of an arc = (θ/360) × 2πr;  area of a sector = (θ/360) × πr²', w: 'θ in degrees. Keep the fraction as the question gives it.', ex: 'θ = 90°, r = 14 ⇒ arc 22, sector 154' },
            { f: 'Area of a segment = sector area − triangle area', w: 'The minor segment is always smaller than the sector; subtract the right triangle.', ex: 'θ = 90°, r = 7 ⇒ 38.5 − 24.5 = 14' },
            { f: 'Perpendicular from the centre to a chord bisects the chord', w: 'The bisecting theorem, used to build a right triangle with r and half-chord.', ex: 'r = 13, chord 24 ⇒ distance from centre 5' },
            { f: 'Equal chords are equidistant from the centre, and subtend equal angles there', w: 'The chord-distance rule, usually asked as an equality.', ex: 'Two chords both 8 units from the centre ⇒ equal lengths' },
            { f: 'Angle at the centre = 2 × angle at the circumference on the same arc', w: 'The inscribed-angle theorem, and the reason a semicircle\'s angle is 90°.', ex: 'Angle at centre 120° ⇒ inscribed 60°' },
            { f: 'Angle in a semicircle is 90°', w: 'The most useful single corollary: look for the diameter in the diagram.', ex: 'AB a diameter, C on the circle ⇒ ∠ACB = 90°' },
            { f: 'Angles in the same segment are equal', w: 'Lets you move an angle across a chord without any construction.', ex: 'Two points on the same arc give equal inscribed angles' },
            { f: 'Cyclic quadrilateral: opposite angles sum to 180°', w: 'The test for concyclicity and the standard "find the missing angle" step.', ex: 'One angle 70° ⇒ the opposite is 110°' },
            { f: 'Tangent is perpendicular to the radius at the point of contact', w: 'Every tangent question starts with this right angle.', ex: 'Tangent from an external point with radius 5 and distance 13 ⇒ tangent 12' },
            { f: 'Tangent length from an external point = √(d² − r²)', w: 'The right-triangle move, and the only formula needed for two-tangent questions.', ex: 'd = 17, r = 8 ⇒ 15' },
            { f: 'Two tangents from an external point are equal in length and subtend equal angles at the centre', w: 'The symmetry result that halves many diagrams.', ex: 'Tangents 15 each from a point, symmetric about the line to the centre' },
            { f: 'Tangent–chord (alternate segment): the angle between a tangent and a chord equals the angle in the alternate segment', w: 'The theorem that converts a tangent angle into an inscribed one.', ex: 'Tangent-chord angle 65° ⇒ the alternate segment angle is 65°' },
            { f: 'Direct common tangent length = √(d² − (r₁ − r₂)²)', w: 'Two circles, outer tangents. The difference of radii appears here.', ex: 'd = 13, radii 5 and 3 ⇒ √(169 − 4) = √165' },
            { f: 'Transverse common tangent length = √(d² − (r₁ + r₂)²)', w: 'Inner tangents, where the sum of radii appears and the circles must not overlap.', ex: 'd = 13, radii 5 and 3 ⇒ √(169 − 64) = √105' },
            { f: 'Two circles touching externally: d = r₁ + r₂. Internally: d = |r₁ − r₂|', w: 'The tangency conditions, used to decide the configuration before writing anything.', ex: 'Radii 7 and 4 touching outside ⇒ d = 11' },
            { f: 'Common chord of two intersecting circles has length 2√(r² − x²) where x is the distance from the centre', w: 'The radical-axis length, found by dropping a perpendicular and using Pythagoras.', ex: 'r = 5, x = 3 ⇒ chord 8' },
            { f: 'Concentric circles: area between them = π(R² − r²)', w: 'The annulus. Factor the difference of squares before substituting.', ex: 'R = 10, r = 6 ⇒ 64π' },
            { f: 'Ptolemy (cyclic quadrilateral): AC × BD = AB × CD + BC × AD', w: 'A fast route to a diagonal length in a cyclic quadrilateral.', ex: 'Sides 3, 4, 5, 6 in order ⇒ diagonals by the formula' },
            { f: 'Triangle inradius r = Area/s; circumradius R = abc/(4 × Area)', w: 'The two radii of a triangle, and the way to switch between them.', ex: 'Equilateral side a ⇒ r = a/(2√3), R = a/√3, so r : R = 1 : 2' }
          ]
        },
        {
          key: 'Quadrilaterals & Polygons',
          name: 'Quadrilaterals & Polygons',
          blurb: 'Parallelograms, rhombi, trapeziums and the interior-angle formulas for any polygon.',
          formulas: [
            { f: 'Rectangle: area = lb, perimeter = 2(l + b), diagonal = √(l² + b²)', w: 'The base figure; the diagonal is a Pythagorean triple more often than not.', ex: '12 × 5 ⇒ diagonal 13' },
            { f: 'Square: area = a², perimeter = 4a, diagonal = a√2', w: 'The diagonal form is what questions actually use, because it is irrational.', ex: 'a = 6 ⇒ diagonal 6√2' },
            { f: 'Parallelogram: area = base × height = ab sin θ; perimeter = 2(a + b)', w: 'The height is perpendicular to the base, not the slant side.', ex: 'a = b = 5, θ = 30° ⇒ area 12.5' },
            { f: 'Parallelogram: diagonals bisect each other; sum of squares of diagonals = 2(a² + b²)', w: 'The diagonal identity, useful when the diagonals are given instead of the sides.', ex: 'Sides 6, 8 with diagonals d₁, d₂ ⇒ d₁² + d₂² = 200' },
            { f: 'Rhombus: area = ½ d₁ d₂ = a² sin θ; diagonals are perpendicular bisectors', w: 'Two forms; the diagonal one is faster whenever both diagonals are given.', ex: 'Diagonals 12 and 16 ⇒ area 96, side 10' },
            { f: 'Rhombus side from diagonals: a = ½√(d₁² + d₂²)', w: 'The half-diagonals form a right triangle with the side as hypotenuse.', ex: 'd₁ = 12, d₂ = 16 ⇒ a = 10' },
            { f: 'Trapezium: area = ½(a + b)h, where a and b are the parallel sides', w: 'The average of the parallel sides times the height.', ex: 'Parallel sides 8 and 12, height 5 ⇒ 50' },
            { f: 'Isosceles trapezium: non-parallel sides equal, base angles equal, diagonals equal', w: 'The symmetry properties, which are what "prove it is isosceles" questions test.', ex: 'Base angles 70° ⇒ the other pair 110°' },
            { f: 'Kite: area = ½ d₁ d₂, with the diagonals perpendicular; one diagonal bisects the other', w: 'The diagonal form is the only area formula you need for a kite.', ex: 'Diagonals 10 and 18 ⇒ 90' },
            { f: 'Sum of interior angles of an n-gon = (n − 2) × 180°', w: 'The master polygon formula. Everything else is a special case.', ex: 'Hexagon ⇒ 4 × 180 = 720°' },
            { f: 'Each interior angle of a regular n-gon = (n − 2) × 180°/n; each exterior = 360°/n', w: 'The regular-polygon pair; the exterior sum is always 360°.', ex: 'Regular hexagon ⇒ interior 120°, exterior 60°' },
            { f: 'Number of diagonals of an n-gon = n(n − 3)/2', w: 'A counting formula in disguise, and a regular one-mark question.', ex: 'Octagon ⇒ 8 × 5/2 = 20' },
            { f: 'Sum of exterior angles of any convex polygon = 360°', w: 'Independent of n, which is why "find the number of sides" questions use it.', ex: 'Exterior angle 24° ⇒ 15 sides' },
            { f: 'Regular polygon: area = ½ × perimeter × apothem; also n × (½ a² sin(360/n))', w: 'The apothem form is the fastest for a regular polygon when the apothem is given.', ex: 'Regular hexagon side 6: apothem 3√3 ⇒ area 54√3' },
            { f: 'Regular hexagon of side a: area = (3√3/2)a², and its longest diagonal is 2a', w: 'The hexagon is six equilateral triangles, which is the quickest derivation.', ex: 'a = 4 ⇒ area 24√3' },
            { f: 'Circle inscribed in a square of side a: r = a/2; square inscribed in a circle: a = r√2', w: 'The two "inscribed" relations, which decide which figure\'s parameter to use.', ex: 'Square side 10 ⇒ incircle r 5, circumcircle R 5√2' },
            { f: 'Circle inscribed in an equilateral triangle: r = a/(2√3); circumscribed: R = a/√3', w: 'Both radii of the equilateral triangle, in ratio 1:2.', ex: 'a = 6√3 ⇒ r = 3, R = 6' },
            { f: 'Mid-points of the sides of any quadrilateral joined in order form a parallelogram', w: 'Varignon\'s theorem, and its area is half the quadrilateral\'s.', ex: 'Quadrilateral area 80 ⇒ Varignon parallelogram 40' },
            { f: 'In a quadrilateral, the line joining the midpoints of the diagonals is parallel to the line joining the midpoints of two opposite sides', w: 'A rarer but examinable result in the "quadrilateral with midpoints" family.', ex: 'Applies to any quadrilateral, not only parallelograms' }
          ]
        },
        {
          key: 'Advanced Geometry',
          name: 'Advanced Geometry',
          blurb: 'Ceva and Menelaus, the Euler line, tangency, Apollonius, and the theorems CAT reaches for.',
          formulas: [
            { f: 'Ceva: for cevians AD, BE, CF concurrent, (BD/DC)(CE/EA)(AF/FB) = 1', w: 'The concurrency test for three lines through the vertices, and the standard proof tool.', ex: 'All three medians give 1 · 1 · 1 = 1' },
            { f: 'Menelaus: for a line cutting the sides (extended), (BD/DC)(CE/EA)(AF/FB) = −1', w: 'The collinearity test; the sign is what separates it from Ceva.', ex: 'Midpoints collinear with a vertex line give −1' },
            { f: 'Stewart: b²m + c²n = a(d² + mn) for a cevian d dividing side a into m and n', w: 'The general cevian formula, of which Apollonius (a median) is the special case.', ex: 'Median: m = n = a/2 ⇒ d² = (2b² + 2c² − a²)/4' },
            { f: 'Euler line: centroid, circumcentre and orthocentre are collinear with OG : GH = 1 : 2', w: 'The collinearity and ratio, asked as a one-line fact.', ex: 'OG 3 ⇒ GH 6' },
            { f: 'Euler: R ≥ 2r, with equality only for the equilateral triangle', w: 'The inequality behind "which triangle has R = 2r".', ex: 'Equilateral of side a: R = a/√3, r = a/(2√3)' },
            { f: 'Distance between O and I: OI² = R² − 2Rr', w: 'Euler\'s formula for the triangle, used to find OI from the two radii.', ex: 'R = 5, r = 2 ⇒ OI² = 25 − 20 = 5' },
            { f: 'Area of a triangle from its medians: (4/3)√[s(s − m₁)(s − m₂)(s − m₃)]', w: 'When the medians, not the sides, are given.', ex: 'Medians 3, 4, 5 ⇒ s = 6, area = (4/3)√(6·3·2·1) = 8' },
            { f: 'Apollonius: the locus of points P with PA/PB = k is a circle for k ≠ 1, and the perpendicular bisector for k = 1', w: 'The circle of Apollonius, a favourite locus question.', ex: 'PA = 2PB ⇒ a circle whose diameter splits AB in the ratio 2:1 internally and externally' },
            { f: 'Power of a point: PA · PB = PC · PD = PT² for two secants and a tangent from P', w: 'The secant-tangent relation, which turns most circle-length questions into one equation.', ex: 'Tangent 6 ⇒ PA · PB = 36' },
            { f: 'Tangent–secant distance: PT² = PO² − r²', w: 'The length of the tangent from an external point, via Pythagoras.', ex: 'PO 10, r 6 ⇒ PT 8' },
            { f: 'Two circles: d > r₁ + r₂ disjoint; d = r₁ + r₂ externally tangent; |r₁ − r₂| < d < r₁ + r₂ intersect; d = |r₁ − r₂| internally tangent; d < |r₁ − r₂| one inside', w: 'The five position cases, as a single ordered test.', ex: 'r 5 and 3, d 2 ⇒ internally tangent' },
            { f: 'Common chord length = 2√(r₁² − x₁²) where x₁ is the distance from the first centre to the chord', w: 'The radical axis, found by dropping the perpendicular.', ex: 'r 5, x 3 ⇒ chord 8' },
            { f: 'Simson line: the feet of the perpendiculars from a point on the circumcircle to the three sides are collinear', w: 'The collinearity theorem, asked as a definition or a diagram proof.', ex: 'A point on the circumcircle always gives three collinear feet' },
            { f: 'Nine-point circle radius = R/2, and it passes through the three midpoints, three altitude feet and three midpoints of AH, BH, CH', w: 'The nine-point circle facts, usually one mark each.', ex: 'R = 10 ⇒ nine-point radius 5' },
            { f: 'Incentre and excentre: exradius r_a = Area/(s − a)', w: 'The three exradii, and the relation 1/r = 1/r_a + 1/r_b + 1/r_c is not generally true — use r_a = Δ/(s − a).', ex: 'Area 84, s 21, a 7 ⇒ r_a = 84/14 = 6' },
            { f: 'For a cyclic quadrilateral, the area is √[(s − a)(s − b)(s − c)(s − d)] by Brahmagupta', w: 'The cyclic version of Heron, and the maximum-area quadrilateral for given sides.', ex: 'Sides 3, 4, 5, 6 ⇒ s = 9, area ≈ 18.97' },
            { f: 'Ptolemy: for a cyclic quadrilateral, AC · BD = AB · CD + BC · AD', w: 'The diagonal product, and the test for cyclicity when the diagonals are known.', ex: 'Rectangle a by b: diagonals d each ⇒ d² = a² + b²' },
            { f: 'For a tangential quadrilateral, a + c = b + d', w: 'The Pitot condition for a circle inscribed in a quadrilateral.', ex: 'Sides 3, 4, 5, 4 in order ⇒ 3 + 5 = 4 + 4' },
            { f: 'Mass points: at a cevian intersection, the masses balance so that the ratios of the segments give the masses', w: 'The technique that solves Ceva-style ratio questions without algebra.', ex: 'A point dividing a median 2:1 carries masses 1:2 at the ends' }
          ]
        },
        {
          key: 'Coordinate Geometry',
          name: 'Coordinate Geometry',
          blurb: 'Distances, sections, slopes, lines, and the circle equation.',
          formulas: [
            { f: 'Distance between (x₁, y₁) and (x₂, y₂) = √[(x₂ − x₁)² + (y₂ − y₁)²]', w: 'The base formula; most questions are this plus one simplification.', ex: '(1, 2) to (4, 6) ⇒ 5' },
            { f: 'Distance of (x, y) from the origin = √(x² + y²)', w: 'The special case used for "a point on a circle" questions.', ex: '(3, 4) ⇒ 5' },
            { f: 'Midpoint = ((x₁ + x₂)/2, (y₁ + y₂)/2)', w: 'The average of the coordinates, per axis.', ex: '(2, 3) and (6, 7) ⇒ (4, 5)' },
            { f: 'Section formula (m : n internally) = ((mx₂ + nx₁)/(m + n), (my₂ + ny₂)/(m + n))', w: 'Weights are crossed. The point closer to A gets the larger share of A.', ex: 'Ratio 2:1 between (1, 1) and (4, 7) ⇒ (3, 5)' },
            { f: 'External division (m : n) = ((mx₂ − nx₁)/(m − n), (my₂ − ny₁)/(m − n))', w: 'A minus sign instead of a plus; read "externally" carefully.', ex: 'Ratio 2:1 external ⇒ (7, 13)' },
            { f: 'Centroid of a triangle = ((x₁ + x₂ + x₃)/3, (y₁ + y₂ + y₃)/3)', w: 'The simple average of the three vertices.', ex: '(0,0), (6,0), (0,9) ⇒ (2, 3)' },
            { f: 'Slope m = (y₂ − y₁)/(x₂ − x₁) = tan θ', w: 'The slope is the tangent of the angle with the positive x-axis.', ex: '(1, 2) to (3, 8) ⇒ 3' },
            { f: 'Line: y = mx + c (slope-intercept); y − y₁ = m(x − x₁) (point-slope); x/a + y/b = 1 (intercepts)', w: 'The three forms. Pick the one whose data the question supplies.', ex: 'Through (2, 3) with slope 4 ⇒ y = 4x − 5' },
            { f: 'General form ax + by + c = 0 has slope −a/b', w: 'The conversion a question usually needs before it can compare slopes.', ex: '3x + 4y − 7 = 0 ⇒ slope −3/4' },
            { f: 'Two-point form: (y − y₁)/(x − x₁) = (y₂ − y₁)/(x₂ − x₁)', w: 'When both points are given and neither the slope nor the intercept.', ex: 'Through (1, 2) and (3, 8) ⇒ y = 3x − 1' },
            { f: 'Parallel lines: equal slopes, m₁ = m₂. Perpendicular lines: m₁m₂ = −1', w: 'The two conditions, and the source of half the marks in coordinate geometry.', ex: 'Slope 2 ⇒ perpendicular slope −½' },
            { f: 'Angle between two lines: tan θ = |(m₂ − m₁)/(1 + m₁m₂)|', w: 'The angle formula; the absolute value keeps θ acute.', ex: 'm₁ = 1, m₂ = 2 ⇒ tan θ = 1/3' },
            { f: 'Distance from a point to a line: |ax₁ + by₁ + c|/√(a² + b²)', w: 'The perpendicular distance, and the way to find the height of a triangle given its sides as lines.', ex: '(1, 2) to 3x + 4y − 5 = 0 ⇒ |3 + 8 − 5|/5 = 1.2' },
            { f: 'Distance between parallel lines ax + by + c₁ = 0 and ax + by + c₂ = 0 = |c₁ − c₂|/√(a² + b²)', w: 'The gap between two parallels, asked as "the distance between the lines".', ex: 'Same coefficients with constants 5 and 2 ⇒ 3/√(a² + b²)' },
            { f: 'Area of a triangle from coordinates = ½|x₁(y₂ − y₃) + x₂(y₃ − y₁) + x₃(y₁ − y₂)|', w: 'The determinant form. The absolute value means the order of the vertices does not matter.', ex: '(0,0), (4,0), (0,3) ⇒ 6' },
            { f: 'Collinearity of three points ⇔ the triangle area is 0 ⇔ the slopes of two segments are equal', w: 'Three tests for one result; use whichever data you have.', ex: '(1,1), (2,2), (3,3) are collinear' },
            { f: 'Circle: (x − h)² + (y − k)² = r²; general x² + y² + 2gx + 2fy + c = 0 with centre (−g, −f), r = √(g² + f² − c)', w: 'Standard and general forms. Complete the square to switch between them.', ex: 'x² + y² − 4x − 6y + 9 = 0 ⇒ centre (2, 3), r = 2' },
            { f: 'Tangent to a circle at (x₁, y₁): replace x² by xx₁ and y² by yy₁ (T = 0 form)', w: 'The fastest tangent equation, avoiding the discriminant entirely.', ex: 'x² + y² = 25 at (3, 4) ⇒ 3x + 4y = 25' },
            { f: 'Line y = mx + c is a tangent to x² + y² = r² ⇔ c² = r²(1 + m²)', w: 'The tangency condition, asked as "find the slope of the tangent".', ex: 'r = 5, m = 3/4 ⇒ c = ±(25/4)' },
            { f: 'A point moves so that its distance from two fixed points is equal ⇒ a perpendicular bisector', w: 'A locus statement, which is how "describe the locus" questions are answered.', ex: 'Equidistant from (0,0) and (4,0) ⇒ x = 2' },
            { f: 'Foot of the perpendicular from (x₁, y₁) to ax + by + c = 0: (x₁ − aD/(a²+b²), y₁ − bD/(a²+b²)) where D = ax₁ + by₁ + c', w: 'The perpendicular foot, needed for the shortest distance, the image, and the reflected point.', ex: '(1, 2) to 3x + 4y − 5 = 0: D = 6 ⇒ foot (1 − 18/25, 2 − 24/25)' },
            { f: 'Image (reflection) of a point in a line: the foot, continued by the same vector — P′ = 2F − P', w: 'The reflection question, which is the foot of the perpendicular doubled.', ex: 'P (1, 2) reflected in x-axis ⇒ (1, −2)' },
            { f: 'Line through (x₁, y₁) parallel to ax + by + c = 0: a(x − x₁) + b(y − y₁) = 0', w: 'Same coefficients, new constant. Faster than finding the slope.', ex: 'Parallel to 2x + 3y = 7 through (1, 1) ⇒ 2x + 3y = 5' },
            { f: 'Line perpendicular to ax + by + c = 0 through (x₁, y₁): b(x − x₁) − a(y − y₁) = 0', w: 'Swap the coefficients and flip a sign; no slope algebra needed.', ex: 'Perpendicular to 2x + 3y = 7 through (1, 1) ⇒ 3x − 2y = 1' },
            { f: 'Incentre from coordinates = (aA + bB + cC)/(a + b + c), weights being the opposite side lengths', w: 'The incentre formula; the weights are the sides opposite each vertex, not the coordinates themselves.', ex: '(0,0), (4,0), (0,3) with sides 3, 4, 5 ⇒ incentre at (1, 1)' },
            { f: 'Circumcentre: equidistant from all three vertices, so solve two perpendicular bisectors together', w: 'The construction, stated as the equation pair you actually solve.', ex: 'Right triangle ⇒ the midpoint of the hypotenuse' },
            { f: 'Area of a quadrilateral from coordinates: split into two triangles with the shoelace formula', w: 'No quadrilateral area formula is needed; two applications of the triangle formula always work.', ex: 'Split along the diagonal through the two known vertices' },
            { f: 'Three lines a₁x + b₁y + c₁ = 0 etc. are concurrent ⇔ the determinant of their coefficients is 0', w: 'The concurrency test, asked as "find k so that the three lines meet".', ex: 'A zero determinant is the condition, with the constants in the third column' },
            { f: 'Angle bisectors of two lines: (a₁x + b₁y + c₁)/√(a₁² + b₁²) = ±(a₂x + b₂y + c₂)/√(a₂² + b₂²)', w: 'Both bisectors come from the two signs; the one containing a given point is chosen by testing it.', ex: 'Two lines through the origin give the pair of bisectors' },
            { f: 'A point on the x-axis: (x, 0). On the y-axis: (0, y). Midpoint of a segment on an axis lies on the other axis when the endpoints are symmetric', w: 'The axis conditions, which turn many locus questions into one substitution.', ex: 'Midpoint of (2, 3) and (4, −3) is (3, 0), on the x-axis' }
          ]
        },
        {
          key: '2D Mensuration',
          name: '2D Mensuration',
          blurb: 'Perimeters and areas of every plane figure, plus the paths and borders built on them.',
          formulas: [
            { f: 'Perimeter of a rectangle = 2(l + b); area = lb', w: 'The reference pair. Almost every word problem is a rectangle in disguise.', ex: 'l = 9, b = 4 ⇒ perimeter 26, area 36' },
            { f: 'Perimeter of a square = 4a; area = a²', w: 'Both scale linearly in a for the perimeter, quadratically for the area.', ex: 'a = 7 ⇒ perimeter 28, area 49' },
            { f: 'Area of a triangle = ½ × base × height', w: 'The base must be perpendicular to the height drawn.', ex: 'Base 12, height 7 ⇒ 42' },
            { f: 'Circumference = 2πr; area = πr²; diameter = 2r', w: 'Switch between radius and diameter before substituting — the commonest slip in the topic.', ex: 'd = 14 ⇒ r = 7, area 154' },
            { f: 'Area of a parallelogram = base × height', w: 'Not base × slant side; the height is the perpendicular gap.', ex: 'Base 10, height 4 ⇒ 40' },
            { f: 'Area of a rhombus = ½ d₁ d₂', w: 'The diagonal form, which needs no angle or height.', ex: 'Diagonals 8 and 10 ⇒ 40' },
            { f: 'Area of a trapezium = ½(sum of parallel sides) × height', w: 'Average the parallel sides, then multiply the height between them.', ex: '6 and 10 parallel, height 8 ⇒ 64' },
            { f: 'Area of a regular polygon = ½ × perimeter × apothem', w: 'The apothem is the perpendicular from the centre to a side.', ex: 'Pentagon, perimeter 40, apothem 5.5 ⇒ 110' },
            { f: 'Area of a sector = (θ/360)πr²; arc length = (θ/360)2πr', w: 'Sector and arc are the same fraction of the whole, so one fraction serves both.', ex: 'θ = 120°, r = 6 ⇒ sector 12π, arc 4π' },
            { f: 'Area of a segment = sector − triangle', w: 'The minor segment, always smaller than the sector.', ex: 'Quarter circle r = 7 ⇒ sector 38.5, triangle 24.5, segment 14' },
            { f: 'Perimeter of a sector = arc + 2r', w: 'Forgetting the two straight sides is the classic error in "perimeter of a sector".', ex: 'r = 7, arc 11 ⇒ perimeter 25' },
            { f: 'Area of a ring (annulus) = π(R² − r²)', w: 'A path around a circle; the difference of squares simplifies the arithmetic.', ex: 'R = 8, r = 6 ⇒ 28π' },
            { f: 'Path around a rectangle of width w: area = 2w(l + b) + 4w²', w: 'The extra 4w² counts the four corners once each instead of twice.', ex: '12 × 8 field, 1 m path ⇒ 40 + 4 = 44' },
            { f: 'Path inside a rectangle of width w: area = 2w(l + b) − 4w²', w: 'The inner path subtracts the corners because they are counted twice.', ex: '12 × 8 room, 1 m border ⇒ 40 − 4 = 36' },
            { f: 'Two paths crossing at right angles through a rectangle: remaining area = (l − w₁)(b − w₂)', w: 'The crossing square is counted twice; subtracting both widths once each fixes it.', ex: '20 × 15 with a 2 m and a 3 m path ⇒ 18 × 12 = 216' },
            { f: 'Area between two concentric squares = difference of the two squares', w: 'A border around a square, straight arithmetic.', ex: 'Outer side 10, inner 8 ⇒ 36' },
            { f: 'Scaling: if lengths scale by k, areas scale by k²', w: 'The rule behind every "if the radius is doubled, the area becomes" question.', ex: 'Radius doubles ⇒ area ×4' },
            { f: 'Ratio of areas of two circles = ratio of the squares of the radii (or of the diameters)', w: 'A one-line answer when the question gives a ratio of circumferences.', ex: 'Radii 3:5 ⇒ areas 9:25' },
            { f: 'Perimeter: a wire bent from one shape into another keeps its length constant', w: 'The conservation trick in "a wire is bent into a circle" questions.', ex: 'Square side 11 ⇒ wire 44 ⇒ circle r = 7' },
            { f: 'Maximum area for a given perimeter is a circle; for a given perimeter and a rectangle, it is a square', w: 'The extremal result that decides several "maximum area" questions.', ex: 'Perimeter 40 ⇒ square side 10 gives area 100' },
            { f: 'Area of a sector in terms of arc length: ½ × arc × r', w: 'The fastest sector formula when the arc length is given.', ex: 'Arc 10, r = 6 ⇒ 30' },
            { f: 'Number of rotations of a wheel over a distance = distance / circumference', w: 'The rolling-wheel question, in one line.', ex: 'Distance 880 m, r = 0.7 m ⇒ 880/4.4 = 200' },
            { f: 'Perimeter of a regular n-gon of side a = na; area = (1/4)na² cot(180°/n)', w: 'The closed form for any regular polygon, from which the hexagon and octagon cases follow.', ex: 'Regular octagon of side 4: perimeter 32, area ≈ 77.3' },
            { f: 'Area swept by a wheel in one rotation = circumference × width', w: 'The road-roller question, distinct from the number-of-rotations question.', ex: 'r = 0.5 m, width 1.5 m ⇒ 3.3 m² per rotation' }
          ]
        },
        {
          key: '3D Mensuration',
          name: '3D Mensuration',
          blurb: 'Cubes, cuboids, cylinders, cones, spheres and the solids made from them.',
          formulas: [
            { f: 'Cube: volume = a³, surface area = 6a², diagonal = a√3', w: 'The three cube formulas; the body diagonal is the one that is usually forgotten.', ex: 'a = 5 ⇒ volume 125, area 150, diagonal 5√3' },
            { f: 'Cuboid: volume = lbh, total surface area = 2(lb + bh + hl), diagonal = √(l² + b² + h²)', w: 'The cuboid set; the diagonal is Pythagoras applied twice.', ex: '3 × 4 × 12 ⇒ volume 144, diagonal 13' },
            { f: 'Cuboid lateral surface area = 2h(l + b)', w: 'The four sides only, without the lid and floor — what "cost of painting the walls" needs.', ex: 'l 10, b 8, h 5 ⇒ 180' },
            { f: 'Cylinder: volume = πr²h, curved surface = 2πrh, total surface = 2πr(r + h)', w: 'Read whether the question wants the curved or the total surface, since the difference is 2πr².', ex: 'r = 7, h = 10 ⇒ volume 1540, curved 440' },
            { f: 'Cone: volume = (1/3)πr²h, curved surface = πrl, total surface = πr(r + l), where l = √(r² + h²)', w: 'The slant height l is not h. Compute l first.', ex: 'r = 3, h = 4 ⇒ l = 5, volume 12π, curved 15π' },
            { f: 'Frustum: volume = (πh/3)(R² + Rr + r²); curved surface = π(R + r)l', w: 'A cone with the top sliced off — a bucket, a glass, a lamp shade.', ex: 'R = 4, r = 2, h = 6 ⇒ (π/2)(16 + 8 + 4) = 14π' },
            { f: 'Sphere: volume = (4/3)πr³, surface area = 4πr²', w: 'The two sphere formulas, and the reason its surface equals four circles.', ex: 'r = 3 ⇒ volume 36π, area 36π' },
            { f: 'Hemisphere: volume = (2/3)πr³, curved surface = 2πr², total surface = 3πr²', w: 'The total surface includes the flat circular face — the usual trap.', ex: 'r = 7 ⇒ volume 718.67, total surface 462' },
            { f: 'Hollow cylinder: volume = π(R² − r²)h', w: 'A pipe or a tube; the cross-section is an annulus.', ex: 'R = 5, r = 4, h = 10 ⇒ 90π' },
            { f: 'Prism: volume = base area × height; lateral surface = perimeter of base × height', w: 'Any constant cross-section, not just a rectangle.', ex: 'Triangular base area 12, height 9 ⇒ volume 108' },
            { f: 'Pyramid: volume = (1/3) × base area × height; lateral surface = ½ × perimeter × slant height', w: 'The cone and pyramid share the 1/3 factor.', ex: 'Square base side 6, height 4 ⇒ volume 48' },
            { f: 'Diagonal of a room / box = √(l² + b² + h²)', w: 'The longest pole that fits; the standard "longest rod" question.', ex: 'Room 8 × 6 × 10 ⇒ diagonal √200 = 10√2' },
            { f: 'Scaling: lengths k, areas k², volumes k³', w: 'One rule covering every "if the radius is tripled" question across 3-D.', ex: 'Radius triples ⇒ volume ×27' },
            { f: 'Sphere inscribed in a cylinder: volume ratio 2 : 3 (sphere : cylinder)', w: 'The classic Archimedes result, and a favourite one-mark question.', ex: 'Sphere r, cylinder r and h = 2r ⇒ 4/3πr³ vs 2πr³' },
            { f: 'Cone, hemisphere and cylinder of equal radius and height: volume ratio 1 : 2 : 3', w: 'The stacked-solids ratio; useful for arrangement questions.', ex: 'r = h ⇒ 1/3 : 2/3 : 1' },
            { f: 'Melting and recasting: volume is conserved', w: 'Every "melted into small spheres" question is one volume equation.', ex: 'Cylinder r 3, h 8 → spheres r 0.5: 72π / (π/6) = 432 spheres' },
            { f: 'Water flowing through a pipe: volume per second = πr² × speed', w: 'The rate question needs the cross-section in the same units as the speed.', ex: 'r = 0.05 m, speed 2 m/s ⇒ π(0.0025)(2) = 0.0157 m³/s' },
            { f: 'Wetted surface of a cylinder on its side = 2r × length (per unit) and the volume it holds = πr²L', w: 'For tank and half-filled vessel questions.', ex: 'r = 1 m, L = 5 m ⇒ holds 5π m³' },
            { f: 'Number of smaller cubes from a large cube = (side ratio)³; cubes with paint on exactly k faces follow the standard counts', w: 'A cube cut into n³ unit cubes: 3 faces 8, 2 faces 12(n − 2), 1 face 6(n − 2)², 0 faces (n − 2)³.', ex: 'n = 4: 8, 24, 24, 8 = 64 total' },
            { f: 'Cone cut parallel to the base: the small cone is similar to the whole, with the ratio of the heights', w: 'Sets the radius of the cut circle before any frustum formula is needed.', ex: 'Cone height 12 cut 4 from the top ⇒ small cone 1/3 scale ⇒ radius 1/3 of the base' },
            { f: 'Sphere in a cylinder and cylinder in a sphere: the volume and surface ratios follow from the single radius', w: 'The two classic inscribed-solid ratios, both worth recognising.', ex: 'Cylinder inscribed in a sphere of radius r: height 2r, volume 2πr³' },
            { f: 'Length of the longest rod in a rectangular room = √(l² + b² + h²)', w: 'The diagonal, which is the answer to the "longest ladder/pole" question.', ex: '10 × 8 × 6 room ⇒ diagonal √200' }
          ]
        },
        {
          key: 'Trigonometry & Heights',
          name: 'Trigonometry & Heights',
          blurb: 'Ratios, standard angles, identities, and the height-and-distance cases.',
          formulas: [
            { f: 'sin θ = opposite/hypotenuse, cos θ = adjacent/hypotenuse, tan θ = opposite/adjacent', w: 'The definitions, relative to the angle you are actually using.', ex: '3-4-5 triangle with θ opposite 3 ⇒ sin θ = 3/5' },
            { f: 'cosec θ = 1/sin θ, sec θ = 1/cos θ, cot θ = 1/tan θ', w: 'The three reciprocals; recognising them saves a step.', ex: 'sin θ = 0.6 ⇒ cosec θ = 5/3' },
            { f: 'tan θ = sin θ/cos θ;  cot θ = cos θ/sin θ', w: 'The quotient identities, which convert every expression into sines and cosines.', ex: 'tan 45° = 1/1 = 1' },
            { f: 'Standard values: sin 0/30/45/60/90 = 0, ½, 1/√2, √3/2, 1', w: 'Read down the sine row and back up the cosine row; the table is one row, not five.', ex: 'cos 60° = sin 30° = ½' },
            { f: 'tan 30° = 1/√3, tan 45° = 1, tan 60° = √3', w: 'The three tan values that appear in every height question.', ex: 'tan 45° = 1 means height = distance' },
            { f: 'sin²θ + cos²θ = 1', w: 'The master identity; every other identity follows from it.', ex: 'sin θ = 3/5 ⇒ cos θ = 4/5' },
            { f: '1 + tan²θ = sec²θ;  1 + cot²θ = cosec²θ', w: 'The two derived identities, obtained by dividing the master identity.', ex: 'tan θ = 3/4 ⇒ sec θ = 5/4' },
            { f: 'sin(90° − θ) = cos θ; cos(90° − θ) = sin θ; tan(90° − θ) = cot θ', w: 'Complementary angles. Any sum of sines and cosines simplifies with these.', ex: 'sin 20° + sin 70° turns into sin 20° + cos 20°' },
            { f: 'sin(180° − θ) = sin θ; cos(180° − θ) = −cos θ', w: 'The second-quadrant signs; the ASTC rule in practice.', ex: 'sin 150° = sin 30° = ½' },
            { f: 'sin 2θ = 2 sin θ cos θ', w: 'The double angle that converts a product into a sum and back.', ex: 'sin 60° = 2 sin 30° cos 30°' },
            { f: 'cos 2θ = cos²θ − sin²θ = 1 − 2sin²θ = 2cos²θ − 1', w: 'Three equivalent forms; choose the one that matches what the question gives.', ex: 'cos 60° = 1 − 2(¼) = ½' },
            { f: 'tan 2θ = 2tan θ/(1 − tan²θ)', w: 'The double angle for tan, used to solve equations in tan.', ex: 'tan θ = ½ ⇒ tan 2θ = 1/(3/4) = 4/3' },
            { f: 'sin(A + B) = sin A cos B + cos A sin B;  cos(A + B) = cos A cos B − sin A sin B', w: 'The addition formulas, from which all the others follow.', ex: 'sin 75° = sin 45° cos 30° + cos 45° sin 30°' },
            { f: 'sin(A − B), cos(A − B) and tan(A ± B) follow the same pattern with the sign changed', w: 'Only tan needs the formula written separately: (tan A ± tan B)/(1 ∓ tan A tan B).', ex: 'tan 15° = (1 − 1/√3)/(1 + 1/√3)' },
            { f: 'sin A + sin B = 2 sin((A + B)/2) cos((A − B)/2)', w: 'Sum to product, needed when the question gives a sum rather than a product.', ex: 'sin 70° + sin 10° = 2 sin 40° cos 30°' },
            { f: 'sin²θ + cos²θ = 1 ⇒ max of sin θ cos θ is ½, at θ = 45°', w: 'The extremal value, which appears in "maximum value of" questions.', ex: 'sin 45° cos 45° = ½' },
            { f: 'Height and distance, one observation: h = d tan θ', w: 'The base case. tan of the elevation angle is height over horizontal distance.', ex: 'd = 30, θ = 45° ⇒ h = 30' },
            { f: 'Two observations from the same points on a level line, h = d·tanα·tanβ/(tanα − tanβ)', w: 'The standard two-angle problem when the two observation points are a distance d apart', ex: 'α = 45°, β = 30°, d = 20 ⇒ h = 20 × (1 × 0.577)/(1 − 0.577) ≈ 27.3' },
            { f: 'Angle of elevation increases as you walk towards the tower; angle of depression equals the elevation from the top', w: 'The symmetry that lets you reuse one angle for both observations.', ex: 'Top sees the base at 30° ⇒ the base sees the top at 30°' },
            { f: 'Observer height matters: the height of the tower from a window = (distance) tan(elevation) + observer height', w: 'The window and lighthouse variants both need this addition.', ex: 'Window at 10 m, distance 20 m, elevation 45° ⇒ tower 30 m' },
            { f: 'Two towers of heights h₁ and h₂, angle of elevation of the top of one from the top of the other uses the difference in heights', w: 'The "from the top of one tower to the top of the other" question.', ex: 'Depression angle 30°, horizontal gap 30 m ⇒ difference in heights 10√3' },
            { f: 'Shadow length = h / tan(elevation); a shadow doubles when the elevation falls from 45° to about 26.5°', w: 'Shadow questions are inverse-tangent questions.', ex: 'h = 20, elevation 30° ⇒ shadow 20√3' },
            { f: 'A ladder against a wall: cos θ = base/ladder, sin θ = height/ladder', w: 'The ladder is the hypotenuse in every one of these', ex: 'Ladder 10, base 6 ⇒ height 8, and sin θ = 0.8' },
            { f: 'a sin θ + b cos θ lies between −√(a² + b²) and +√(a² + b²)', w: 'The range of a linear combination, which is the whole of most "maximum value" trigonometry questions.', ex: '3 sin θ + 4 cos θ lies between −5 and 5' },
            { f: 'Maximum of a sin θ + b cos θ = √(a² + b²), at tan θ = a/b', w: 'The extremal value and where it occurs, both asked directly.', ex: 'sin θ + √3 cos θ has maximum 2 at θ = 30°' },
            { f: 'If A + B + C = 180° then sin(A + B) = sin C, cos(A + B) = −cos C, tan(A + B) = −tan C', w: 'The triangle identities, which convert a sum of two angles into the third.', ex: 'In a triangle, sin(A + B) = sin C' },
            { f: 'If A + B + C = 180°: sin²A + sin²B + sin²C = 2 + 2cos A cos B cos C', w: 'The conditional identity asked most often in this family.', ex: 'Equilateral: 3(3/4) = 2 + 2(1/8) = 2.25 ✓' },
            { f: 'Eliminating θ: from x = a sec θ, y = b tan θ use sec²θ − tan²θ = 1 to get x²/a² − y²/b² = 1', w: 'The elimination method, which is how a parametric pair becomes an equation.', ex: 'x = 2 sec θ, y = 3 tan θ ⇒ x²/4 − y²/9 = 1' }
          ]
        }
      ]
    },
    {
      key: 'Number System',
      name: 'Number System',
      blurb: 'Divisibility, remainders, factors, HCF-LCM and digits — the arithmetic that decides speed.',
      topics: [
        {
          key: 'Number System & Sets',
          name: 'Number System & Sets',
          blurb: 'The classification of numbers, and the set counting inside it.',
          formulas: [
            { f: 'Natural numbers ℕ = 1, 2, 3, …; whole numbers = 0, 1, 2, …; integers ℤ = …, −1, 0, 1, …', w: 'The classification definitions, asked as a direct one-mark question.', ex: '0 is a whole number and an integer, not a natural number' },
            { f: 'Rational p/q with q ≠ 0 and p, q integers; irrational cannot be written as a fraction', w: 'The rational/irrational split; √2, √3, π and e are irrational.', ex: '0.75 is rational (3/4); √2 is not' },
            { f: 'Every terminating decimal is rational; a recurring decimal is rational with denominator 9, 99, 999 …', w: 'The conversion rule for recurring decimals.', ex: '0.333… = 3/9 = 1/3; 0.272727… = 27/99 = 3/11' },
            { f: 'Prime: exactly two distinct factors. 1 is neither prime nor composite. 2 is the only even prime', w: 'The three facts that decide most "which of these is prime" questions.', ex: '91 = 7 × 13, so not prime' },
            { f: 'Sum of even numbers is even; sum of two odds is even; product of two odds is odd', w: 'The parity rules, which answer "which of these must be even" questions without computing.', ex: 'odd × odd = odd; odd + odd = even' },
            { f: '|A ∪ B| = |A| + |B| − |A ∩ B|', w: 'Two-set inclusion–exclusion. Draw the two circles before substituting.', ex: 'n(A) = 40, n(B) = 30, both = 10 ⇒ union 60' },
            { f: '|A ∪ B ∪ C| = Σ|A| − Σ|A ∩ B| + |A ∩ B ∩ C|', w: 'Three-set inclusion–exclusion, and the signs alternate.', ex: 'Each 50, each pair 20, all three 5 ⇒ 150 − 60 + 5 = 95' },
            { f: 'Only A = |A| − |A ∩ B| − |A ∩ C| + |A ∩ B ∩ C|', w: 'The "only one" region, which is what most questions ask for.', ex: 'A 50, pairs 20, triple 5 ⇒ only A = 15' },
            { f: 'Exactly two = Σ|A ∩ B| − 3|A ∩ B ∩ C|', w: 'A different quantity from "at least two"; read the wording carefully.', ex: 'Pairs sum 60, triple 5 ⇒ exactly two = 45' },
            { f: 'At least one = total − none', w: 'The complement route, usually much shorter than inclusion–exclusion.', ex: 'Out of 100, 12 fail all ⇒ at least one = 88' },
            { f: 'Number of subsets of an n-element set = 2ⁿ; proper subsets = 2ⁿ − 1; non-empty = 2ⁿ − 1', w: 'The subset counts, a standard one-line question.', ex: 'n = 5 ⇒ 32 subsets, 31 proper' },
            { f: 'Number of subsets with exactly r elements = C(n, r)', w: 'The selector question, answered by a combination.', ex: 'Subsets of size 3 from 6 elements ⇒ 20' },
            { f: 'A set with n elements has 2ⁿ subsets, each either in or out — the same argument gives 2ⁿ ordered choices for n independent yes/no decisions', w: 'The counting principle behind "how many passwords" questions.', ex: '5 true/false questions ⇒ 32 answer patterns' },
            { f: 'De Morgan: (A ∪ B)′ = A′ ∩ B′ and (A ∩ B)′ = A′ ∪ B′', w: 'The complement rules, asked as a direct identification question.', ex: 'Neither A nor B = complement of (A ∪ B)' },
            { f: 'Divisibility by 2: last digit even. By 4: last two digits divisible by 4. By 8: last three digits divisible by 8', w: 'The powers-of-2 rules read from the right.', ex: '71,632: last two digits 32 ⇒ divisible by 4' },
            { f: 'Divisibility by 3 or 9: digit sum divisible by 3 or 9', w: 'The digit-sum rules are the fastest tests in the whole topic.', ex: '47,235 digit sum 21 ⇒ divisible by 3, not by 9' },
            { f: 'Divisibility by 5: last digit 0 or 5. By 11: alternating digit sum divisible by 11', w: 'The 5 and 11 rules, in the form used in "find the missing digit" questions.', ex: '9,071: (9 + 7) − (0 + 1) = 15, not divisible by 11' },
            { f: 'Divisibility by 7, 11, 13: group the digits in threes from the right and take the alternating difference', w: 'Because 7 × 11 × 13 = 1001, three-digit blocks work for all three at once.', ex: '1,001,000: blocks 1 | 001 | 000 ⇒ 1 − 1 + 0 = 0, divisible by 1001' },
            { f: 'A number is divisible by 6 if divisible by both 2 and 3; by 12 if by both 3 and 4; by 15 if by both 3 and 5', w: 'Composite rules are the intersection of their coprime factor rules.', ex: 'Divisible by 2 and 3 ⇒ divisible by 6' },
            { f: 'Divisibility by 11 for three-digit numbers: a − b + c must be 0 or 11', w: 'The short form for a three-digit ABC.', ex: '352: 3 − 5 + 2 = 0, divisible by 11' },
            { f: 'Sum of the first n natural numbers = n(n + 1)/2; sum of their squares and cubes follow the standard formulas', w: 'Number-system papers reuse the series sums from Sequences.', ex: 'Sum 1 to 20 = 210' },
            { f: 'Unit digit of a product depends only on the unit digits of the factors', w: 'A speed rule for "find the unit digit of the product" questions.', ex: '7³ × 3⁷: unit digits 3 and 7 ⇒ 1' }
          ]
        },
        {
          key: 'Divisors & Primes',
          name: 'Divisors & Primes',
          alias: ['Primes & Factorisation'],
          blurb: 'Prime factorisation, and the number, sum and product of divisors.',
          formulas: [
            { f: 'Every integer > 1 has a unique prime factorisation: N = p₁^a · p₂^b · p₃^c …', w: 'Everything in this topic is read off this one line.', ex: '360 = 2³ × 3² × 5' },
            { f: 'Number of divisors = (a + 1)(b + 1)(c + 1)', w: 'Add one to each exponent and multiply. Counts both 1 and N.', ex: '360 ⇒ 4 × 3 × 2 = 24 divisors' },
            { f: 'Number of odd divisors = product of the exponents of the odd primes, plus one each', w: 'Drop the 2 completely before applying the formula.', ex: '360 = 2³ × 3² × 5 ⇒ odd divisors 3 × 2 = 6' },
            { f: 'Number of even divisors = total divisors − odd divisors', w: 'The subtraction route, and the quickest one.', ex: '360 ⇒ 24 − 6 = 18' },
            { f: 'Sum of divisors = [(p₁^(a+1) − 1)/(p₁ − 1)] × [(p₂^(b+1) − 1)/(p₂ − 1)] × …', w: 'A geometric series per prime; multiply the results.', ex: '360 ⇒ 15 × 13 × 6 = 1170' },
            { f: 'Product of all divisors = N^(number of divisors / 2)', w: 'Divisors pair up to multiply to N, so the product is N to the half-count.', ex: 'N = 12, six divisors ⇒ 12³ = 1728' },
            { f: 'Divisors pair (d, N/d); exactly one unpaired divisor when N is a perfect square, and it is √N', w: 'The reason perfect squares have an odd number of divisors — the switching-locker problem.', ex: '36 has 9 divisors, odd, because 6 pairs with itself' },
            { f: 'Number of ways to write N as a product of two factors = divisors/2, rounded up', w: 'The "in how many ways can N be written as a × b" wording.', ex: 'N = 36 ⇒ 5 pairs' },
            { f: 'Number of ways to express N as the difference of two squares relates to the divisors above 2 and of like parity', w: 'For "N = a² − b²" questions, factor as (a + b)(a − b) and match parities.', ex: 'N = 15 ⇒ 4² − 1² = 8² − 7², two ways' },
            { f: 'Primes up to n: use the sieve; π(100) = 25', w: 'Worth knowing the counts at 50 (15) and 100 (25) for eliminating options fast.', ex: 'Primes between 90 and 100: only 97' },
            { f: 'Composite numbers up to n = n − (primes up to n) − 1', w: 'The complement of the prime count, remembering 1 is neither.', ex: 'Up to 50: 50 − 15 − 1 = 34 composites' },
            { f: 'A number is a perfect square ⇔ every exponent in its factorisation is even', w: 'The test for "make it a perfect square by multiplying by the smallest number".', ex: '108 = 2² × 3³ ⇒ multiply by 3 ⇒ 324 = 18²' },
            { f: 'A number is a perfect cube ⇔ every exponent is a multiple of 3', w: 'The cube analogue, used in the same "smallest multiplier" family.', ex: '72 = 2³ × 3² ⇒ multiply by 3 ⇒ 216 = 6³' },
            { f: 'Number of trailing zeros of n! = [n/5] + [n/25] + [n/125] + …', w: 'Zeros come in pairs of 2 and 5, and 5 is scarcer. This is the count of 5s.', ex: '100! ⇒ 20 + 4 = 24 zeros' },
            { f: 'Highest power of prime p in n! = [n/p] + [n/p²] + [n/p³] + …', w: 'Legendre\'s formula, the general version of the trailing-zero count.', ex: 'Power of 3 in 50! = 16 + 5 + 1 = 22' },
            { f: 'Number of divisors of n! is found from the exponents of all primes up to n, each plus one, multiplied', w: 'The formula applied to a factorial; list the primes first.', ex: '10! = 2⁸3⁴5²7 ⇒ 9 × 5 × 3 × 2 = 270' },
            { f: 'If N = p^a then the number of divisors is a + 1; the smallest number with exactly k divisors is found by distributing k into factors in decreasing order', w: 'The reverse divisor question, which needs the exponents assigned to primes in decreasing order.', ex: 'Exactly 6 divisors ⇒ 2² × 3 = 12' },
            { f: 'Twin primes differ by 2: (3,5), (5,7), (11,13), (17,19), (29,31)', w: 'Recognising the pairs avoids trial division.', ex: '(41, 43) are twin primes' },
            { f: 'Coprime numbers share no prime factor; their HCF is 1', w: 'The definition, used in the divisor-counting-with-a-condition questions.', ex: '8 and 15 are coprime' },
            { f: 'Number of integers up to n coprime to n = Euler\'s totient φ(n) = n(1 − 1/p₁)(1 − 1/p₂)…', w: 'The count of numbers with HCF 1 against n; also the "how many are not divisible by 2 or 3" question.', ex: 'φ(36) = 36 × ½ × ⅔ = 12' }
          ]
        },
        {
          key: 'Remainders & Cyclicity',
          name: 'Remainders & Cyclicity',
          blurb: 'Modular arithmetic, the remainder theorem for numbers, and the four-step cycle of units digits.',
          formulas: [
            { f: 'Dividend = divisor × quotient + remainder, with 0 ≤ remainder < divisor', w: 'The definition, and the reason a remainder is never negative in the final answer.', ex: '47 = 5 × 9 + 2' },
            { f: '(a + b) mod m = (a mod m + b mod m) mod m', w: 'Remainders can be added before reducing. The rule behind every shortcut here.', ex: '38 + 47 mod 5 ⇒ 3 + 2 = 5 ⇒ 0' },
            { f: '(a × b) mod m = (a mod m × b mod m) mod m', w: 'Remainders can be multiplied before reducing, which is what makes large powers tractable.', ex: '38 × 47 mod 5 ⇒ 3 × 2 = 6 ⇒ 1' },
            { f: '(a^n) mod m = ((a mod m)^n) mod m', w: 'Reduce the base first, always. It turns a 200-digit problem into a small one.', ex: '7¹⁰⁰ mod 5 = 2¹⁰⁰ mod 5' },
            { f: 'Negative remainder: if r is the remainder, a remainder of m − r is the same as −r', w: 'Choosing the smaller of r and −|m − r| often collapses the arithmetic.', ex: '17 mod 5 = 2 = −3; so 17² mod 5 = (−3)² = 9 ⇒ 4' },
            { f: 'Units digit cycle of 2: 2, 4, 8, 6 (period 4)', w: 'Divide the exponent by 4 and read the remainder; remainder 0 means the fourth element.', ex: '2⁷³: 73 mod 4 = 1 ⇒ units digit 2' },
            { f: 'Units digit cycle of 3: 3, 9, 7, 1 (period 4)', w: 'Same method as for 2.', ex: '3⁸²: 82 mod 4 = 2 ⇒ units digit 9' },
            { f: 'Units digit cycle of 7: 7, 9, 3, 1 (period 4); of 8: 8, 4, 2, 6 (period 4)', w: 'Every base other than 0, 1, 5, 6 has period 4 or 2.', ex: '7⁴⁵: 45 mod 4 = 1 ⇒ units digit 7' },
            { f: 'Units digit cycle of 4: 4, 6 (period 2); of 9: 9, 1 (period 2)', w: 'Even exponents give the second element, odd exponents the first.', ex: '4⁹⁹ is odd exponent ⇒ units digit 4' },
            { f: 'Numbers ending in 0, 1, 5, 6 keep their units digit for every power', w: 'The fixed points, which are usually the fastest options to eliminate.', ex: '6¹⁰⁰ ends in 6' },
            { f: 'Fermat: a^(p − 1) ≡ 1 mod p for prime p and a not divisible by p', w: 'Reduces a huge exponent modulo a prime in one step.', ex: '2¹⁰⁰ mod 101 = 2^(100 mod 100) = 1' },
            { f: 'Euler: a^φ(m) ≡ 1 mod m when a and m are coprime', w: 'The general version, needed when the modulus is composite.', ex: '3^φ(10) = 3⁴ = 81 ≡ 1 mod 10' },
            { f: 'Remainder of a power modulo m uses the cycle length of a modulo m, usually φ(m) or a divisor of it', w: 'Compute the cycle once by hand for small moduli; it is almost always short.', ex: 'Powers of 3 mod 7 cycle 3, 2, 6, 4, 5, 1' },
            { f: 'Divisibility by 9: N ≡ digit sum mod 9; by 3: N ≡ digit sum mod 3', w: 'The digit-sum rule read as a remainder statement.', ex: '4,721: digit sum 14 ⇒ remainder 5 mod 9' },
            { f: 'Divisibility by 11: N ≡ alternating digit sum mod 11', w: 'The 11-rule as a remainder, useful for large numbers.', ex: '91,807: (9 + 8 + 7) − (1 + 0) = 23 ⇒ remainder 1 mod 11' },
            { f: 'If a number leaves remainder r on division by d, then kN leaves remainder kr mod d', w: 'Scaling a remainder, which underlies every "same remainder" question.', ex: 'N ≡ 3 mod 7 ⇒ 5N ≡ 15 ≡ 1 mod 7' },
            { f: 'Numbers leaving the same remainder r on division by d form an AP with first term r (or d + r) and common difference d', w: 'The set-up for "the least number that leaves remainder 3 with 5, 7 and 9".', ex: 'Remainder 3 with 5 and 7 ⇒ 3, 38, 73, …' },
            { f: 'A number leaving remainders r₁, r₂, r₃ with divisors d₁, d₂, d₃: if the differences dᵢ − rᵢ are equal, the number is LCM − that difference', w: 'The "same shortfall" shortcut, much faster than solving congruences.', ex: 'Remainders 4, 5, 6 with 5, 6, 7 ⇒ shortfall 1 ⇒ LCM − 1 = 209' },
            { f: 'Remainder of a sum or product of large factorials: use Wilson for (p − 1)! ≡ −1 mod p', w: 'Wilson\'s theorem, the tool for factorial remainders with a prime modulus.', ex: '10! mod 11 = −1 = 10' },
            { f: 'A number is divisible by 7, 11 or 13 using three-digit blocks from the right with alternating signs', w: 'The same 1001 trick as in divisibility; here it is written as a remainder.', ex: 'N = 4,235,104: blocks 4 | 235 | 104 ⇒ 4 − 235 + 104 = −127 ⇒ remainder 5 mod 11' },
            { f: 'Last two digits of a power: reduce mod 100; the cycle length divides 20 for bases coprime to 100', w: 'The last-two-digits question, which needs a longer cycle than the units digit.', ex: '7⁴ = 2401, so 7⁴ᵏ ends in 01' },
            { f: 'Remainder of a fraction expressed as (a/b) mod m is found by multiplying a by the modular inverse of b', w: 'A division inside modular arithmetic needs an inverse, not an ordinary divide.', ex: '(3/7) mod 11 = 3 × 8 = 24 ≡ 2, since 7 × 8 ≡ 1 mod 11' }
          ]
        },
        {
          key: 'HCF & LCM',
          name: 'HCF & LCM',
          blurb: 'The two divisors that govern grouping, tiling and simultaneous events.',
          formulas: [
            { f: 'HCF × LCM = product of the two numbers', w: 'True for exactly two positive integers. The most-tested identity in the topic.', ex: 'HCF 6, LCM 36 ⇒ product 216' },
            { f: 'HCF is the product of the COMMON prime factors with the LOWEST powers; LCM with the HIGHEST powers', w: 'Read both off the same factorisation instead of computing them separately.', ex: '24 = 2³×3, 36 = 2²×3² ⇒ HCF 12, LCM 72' },
            { f: 'HCF divides both numbers and so divides their difference and their sum', w: 'The reason the Euclidean algorithm works, and a fast test on options.', ex: 'HCF(48, 18) divides 30 and 66' },
            { f: 'Euclidean algorithm: HCF(a, b) = HCF(b, a mod b), repeated until the remainder is 0', w: 'The fastest HCF for large numbers with no visible factors.', ex: 'HCF(1071, 462) ⇒ 1071 = 2×462 + 147 ⇒ … ⇒ 21' },
            { f: 'For more than two numbers, HCF × LCM = product holds only for two numbers', w: 'A rule constantly misapplied; for three numbers, compute pairwise or by factorisation.', ex: '12, 18, 24: HCF 6, LCM 72, product 5184 ≠ 432' },
            { f: 'Coprime numbers have HCF 1; their LCM is the product', w: 'The definition in its useful form.', ex: '8 and 15 ⇒ HCF 1, LCM 120' },
            { f: 'Fractions: HCF = HCF of numerators / LCM of denominators; LCM = LCM of numerators / HCF of denominators', w: 'The crossed rule for fractions — numerators and denominators go opposite ways.', ex: 'HCF(2/3, 4/9) = 2/9' },
            { f: 'HCF of decimals: remove the decimal points, find the HCF, then restore the smallest number of decimal places', w: 'The restoration step is the one that is usually missed.', ex: 'HCF(0.6, 0.9) = 0.3' },
            { f: 'Largest number dividing a, b and c leaving the same remainder r in each case = HCF(a − b, b − c, c − a)', w: 'The "largest divisor leaving the same remainder" question.', ex: '62, 132, 237 with the same remainder ⇒ HCF(70, 105, 175) = 35' },
            { f: 'Largest number dividing a, b, c leaving remainders r₁, r₂, r₃ = HCF(a − r₁, b − r₂, c − r₃)', w: 'Subtract the remainder first, then take the HCF.', ex: 'Remainders 2, 3, 4 from 30, 45, 60 ⇒ HCF(28, 42, 56) = 14' },
            { f: 'Least number which when divided by a, b, c leaves the same remainder r = LCM(a, b, c) + r', w: 'The "+r" version, and its mirror "leaves a shortfall" version.', ex: 'Remainder 5 with 6, 8, 10 ⇒ 120 + 5 = 125' },
            { f: 'Least number leaving remainders that all fall short by k = LCM − k', w: 'The shortfall form, usually the faster of the two.', ex: 'Short by 3 with 6, 8, 10 ⇒ 117' },
            { f: 'Smallest number divisible by a, b, c is their LCM', w: 'The plainest use of LCM, and the base for the versions above.', ex: 'LCM(4, 6, 9) = 36' },
            { f: 'Greatest number of identical groups from a and b items = HCF(a, b)', w: 'Grouping word problems: the answer is always the HCF.', ex: '48 pens, 36 pencils ⇒ 12 groups of 4 and 3' },
            { f: 'Largest square tile that tiles an l × b floor exactly = HCF(l, b); number of tiles = lb/HCF²', w: 'A classic geometry-shaped HCF question.', ex: '96 × 60 ⇒ tile 12, tiles 40' },
            { f: 'Smallest square that can be tiled by l × b rectangles of one orientation = LCM(l, b) as the side', w: 'The LCM twin of the tiling question.', ex: 'Rectangles 4 × 6 ⇒ square side 12' },
            { f: 'Bells ringing at intervals a, b, c ring together after LCM(a, b, c)', w: 'The simultaneous-events question; the answer is always an LCM.', ex: 'Intervals 6, 8, 10 min ⇒ every 120 minutes' },
            { f: 'Traffic lights / runners meeting at the starting point: LCM of the lap times', w: 'The circular-track version of the same idea.', ex: 'Laps 40 s, 60 s, 90 s ⇒ 360 s' },
            { f: 'If two numbers are in the ratio a : b, then HCF = k and the numbers are ak, bk, with LCM = abk', w: 'The ratio-and-HCF question in one line.', ex: 'Ratio 3:4, HCF 5 ⇒ 15 and 20, LCM 60' },
            { f: 'HCF of two numbers divides their sum, difference and any linear combination', w: 'The property that makes option-elimination possible.', ex: 'HCF 7 of two numbers ⇒ their sum is a multiple of 7' }
          ]
        },
        {
          key: 'Advanced Number Theory',
          name: 'Advanced Number Theory',
          blurb: 'Totients, Wilson, Euler and Chinese remainder, Legendre, unit digits and the divisibility machinery CAT pushes to.',
          formulas: [
            { f: 'Euler totient: φ(n) = n(1 − 1/p₁)(1 − 1/p₂)…', w: 'Counts the numbers up to n that are coprime to n.', ex: 'φ(36) = 36(1 − 1/2)(1 − 1/3) = 12' },
            { f: 'If n = p₁^a₁ p₂^a₂ … then φ(n) = n ∏(1 − 1/pᵢ), and for a prime p, φ(p) = p − 1', w: 'The prime factorisation form, which is the version you actually compute with.', ex: 'φ(100) = 100(1/2)(4/5) = 40' },
            { f: 'Euler: if gcd(a, n) = 1 then a^φ(n) ≡ 1 (mod n)', w: 'The generalisation of Fermat, and the way to shrink a huge exponent.', ex: '3^40 mod 100: φ = 40 ⇒ 3^40 ≡ 1' },
            { f: 'Fermat: if p is prime and gcd(a, p) = 1 then a^(p−1) ≡ 1 (mod p)', w: 'The prime-modulus case, which is Euler with φ(p) = p − 1.', ex: '2^100 mod 101 ≡ 1' },
            { f: 'Wilson: for a prime p, (p − 1)! ≡ −1 (mod p)', w: 'The factorial congruence; the fast way to reduce a factorial mod a prime.', ex: '10! mod 11 ≡ −1 ≡ 10' },
            { f: 'Chinese remainder: coprime moduli m₁, m₂ give a unique solution mod m₁m₂', w: 'Two congruences with different moduli, solved by substitution.', ex: 'x ≡ 2 (mod 3), x ≡ 3 (mod 5) ⇒ x ≡ 8 (mod 15)' },
            { f: 'Legendre: the exponent of prime p in n! is ⌊n/p⌋ + ⌊n/p²⌋ + ⌊n/p³⌋ + …', w: 'The trailing-zero and prime-power engine; every "how many zeros" question is this.', ex: 'Exponent of 5 in 100! is 20 + 4 = 24' },
            { f: 'Number of trailing zeros in n! = min(exponent of 2, exponent of 5) in n!, which is the exponent of 5', w: 'The shortcut that follows from 2s always outnumbering 5s.', ex: '100! has 24 trailing zeros' },
            { f: 'Number of factors of N = p₁^a₁ p₂^a₂ … is (a₁ + 1)(a₂ + 1)…', w: 'The divisor count, and the base of most of the divisor questions.', ex: '360 = 2³ 3² 5 ⇒ 4 · 3 · 2 = 24 factors' },
            { f: 'Sum of factors = ∏ (p^(a+1) − 1)/(p − 1)', w: 'The divisor sum, including the factor 1 and N itself.', ex: 'σ(12) = (2³ − 1)(3² − 1)/(1 · 2) = 7 · 4 = 28' },
            { f: 'Product of factors = N^(number of factors / 2)', w: 'The pairing trick; works because divisors come in pairs multiplying to N.', ex: 'Factors of 36 multiply to 36^4.5' },
            { f: 'Number of ways to write N as a product of two factors = d(N)/2 rounded up; as a product of two coprime factors = 2 to the power (number of distinct primes − 1)', w: 'The unordered-pair counts, which is where most students double count.', ex: 'N with 3 distinct primes ⇒ 4 coprime pairs' },
            { f: 'Number of ways to write N as a sum of two squares comes from the prime factorisation: primes ≡ 3 (mod 4) must appear to an even power', w: 'The sum-of-two-squares criterion, a standard higher-level question.', ex: 'N = 50 = 2 · 5² ⇒ 1 + 4 + 9 + 36 ⇒ 1² + 7² = 5² + 5²' },
            { f: 'Unit digit cyclicity: the last digit of aⁿ repeats with period 4 for 2, 3, 7, 8 and period 2 for 4, 9, and period 1 for 0, 1, 5, 6', w: 'The cycle length by base digit, which is the whole unit-digit method.', ex: '7^99 ⇒ 99 mod 4 = 3 ⇒ last digit 3' },
            { f: 'Divisibility by 7: double the last digit, subtract from the rest, repeat', w: 'The one rule that is not a digit sum, and the one most often got wrong.', ex: '343 ⇒ 34 − 6 = 28 ⇒ divisible by 7' },
            { f: 'Divisibility by 11: (sum of odd places) − (sum of even places) is 0 or a multiple of 11', w: 'The alternating digit sum.', ex: '2728 ⇒ (2 + 2) − (7 + 8) = −11 ⇒ divisible' },
            { f: 'Divisibility by 8: last three digits divisible by 8. By 4: last two digits. By 3 and 9: digit sum', w: 'The power-of-2 and digit-sum family, collected in one place.', ex: '51,208 ⇒ last three 208 ⇒ divisible by 8' },
            { f: 'Highest power of a prime p dividing n! is Σ⌊n/pᵏ⌋; the highest power of n in m! uses the same sum on all its primes and takes the minimum', w: 'The generalised version, which is the usual "largest k such that 6^k divides 100!" question.', ex: '6 = 2 · 3: exponent of 3 in 100! is 48, so k = 48' },
            { f: 'Number of primes up to n is approximately n/ln n', w: 'The prime-counting estimate; enough for an estimation question, not for an exact count.', ex: 'n = 1000 ⇒ about 145' },
            { f: 'A number is a perfect square if and only if every exponent in its prime factorisation is even', w: 'The test that turns "smallest n to make 2^3·3^5·5 a square" into arithmetic.', ex: '2^3 3^5 5 ⇒ multiply by 2 · 3 · 5 = 30' },
            { f: 'The sum of the first n odd numbers is n²', w: 'The identity used in difference-of-squares and pattern questions.', ex: '1 + 3 + 5 + 7 = 16' },
            { f: 'gcd(a, b) · lcm(a, b) = a · b, and for more than two numbers it does not hold', w: 'The relation, plus the warning about the three-number case.', ex: '12, 18 ⇒ 6 · 36 = 216 = 12 · 18' },
            { f: 'Number of times the digit d appears from 1 to N — count by position: full cycles of 10, plus the remainder', w: 'The digit-counting method, which replaces writing all the numbers out.', ex: 'Digit 7 in 1 to 100 appears 20 times' }
          ]
        },
        {
          key: 'Digits & Bases',
          name: 'Digits & Bases',
          blurb: 'Digit sums, reversals, counting digits, and conversion between number bases.',
          formulas: [
            { f: 'A two-digit number = 10a + b, with a from 1 to 9 and b from 0 to 9', w: 'The representation every digit question starts from.', ex: '57 = 10(5) + 7' },
            { f: 'Reversing the digits changes the number by 9(a − b)', w: 'The classic shortcut; every reversal question is this one line.', ex: '73 − 37 = 36 = 9(7 − 3)' },
            { f: 'The sum of a two-digit number and its reverse is 11(a + b), always divisible by 11', w: 'A guaranteed multiple of 11, so options that are not multiples of 11 are out.', ex: '57 + 75 = 132 = 11 × 12' },
            { f: 'Digit sum of a number ≡ the number mod 9', w: 'The relationship behind the casting-out-nines check.', ex: '4,739 ≡ 23 ≡ 5 mod 9' },
            { f: 'A number and its reverse have the same digit sum, so the same remainder on division by 9', w: 'The reason the reversal questions often mention divisibility by 9.', ex: 'Both 84 and 48 leave remainder 3' },
            { f: 'Number of digits in N = [log₁₀ N] + 1', w: 'The logarithm form, much faster than counting for large numbers.', ex: '2¹⁰⁰ has [100 log 2] + 1 = [30.10] + 1 = 31 digits' },
            { f: 'Number of integers from a to b inclusive = b − a + 1', w: 'The off-by-one that decides whether an answer is right.', ex: 'From 12 to 40 ⇒ 29 numbers' },
            { f: 'Number of n-digit numbers = 9 × 10^(n − 1)', w: 'The count of all numbers with exactly n digits.', ex: 'Three-digit numbers: 900' },
            { f: 'Number of times a digit d appears from 1 to N: count it position by position (units, tens, hundreds)', w: 'The positional count, far safer than listing.', ex: 'The digit 7 from 1 to 100 appears 20 times' },
            { f: 'Number of zeros at the end of a product = number of 10s = min(count of 2s, count of 5s)', w: 'The trailing-zero count, applied to products as well as factorials.', ex: '25 × 8 × 125 ⇒ 5³ × 2³ × 5² ⇒ 125 (three zeros)' },
            { f: 'Base b to decimal: value = Σ dᵢ bⁱ', w: 'The positional expansion, which is the definition of a base.', ex: '(1011)₂ = 8 + 0 + 2 + 1 = 11' },
            { f: 'Decimal to base b: divide repeatedly by b and read the remainders bottom-up', w: 'The standard conversion algorithm.', ex: '13 to base 2 ⇒ 1101' },
            { f: 'A number in base b has digits 0 to b − 1; the largest digit present tells you the minimum possible base', w: 'The shortcut for "the number (2304)ₓ is in base x" questions.', ex: '(2304)ₓ requires x ≥ 5' },
            { f: 'Any number with an even count of digits equal to its reverse is divisible by 11', w: 'A divisibility consequence of the alternating digit sum.', ex: '1,221 ⇒ 1221/11 = 111' },
            { f: 'Divisibility by 11: alternating sum of digits is 0 or a multiple of 11', w: 'The rule in its working form, used for missing-digit questions.', ex: '5,071: (5 + 7) − (0 + 1) = 11 ⇒ divisible by 11' },
            { f: 'Repunits and repeating decimals: 0.ababab… = ab/99; 0.abcabc… = abc/999', w: 'The repeating block over as many 9s as it has digits.', ex: '0.454545… = 45/99 = 5/11' },
            { f: 'Sum of the digits of a number minus the number is always a multiple of 9', w: 'The identity behind "find the error in this calculation" questions.', ex: '82 − 10 = 72, a multiple of 9' },
            { f: 'A number with an odd number of digits equals its reverse only if it is a palindrome', w: 'The definition used in "how many palindromes between" questions.', ex: '12321 is a palindrome' },
            { f: 'Number of palindromes with n digits = 9 × 10^(⌈n/2⌉ − 1)', w: 'Choose the first half freely, then the second half is forced.', ex: 'Four-digit palindromes: 9 × 10 = 90' },
            { f: 'Cyclic-number fact: 1/7 = 0.142857…, whose multiples are rotations of the same six digits', w: 'A recurring set-piece in digit questions.', ex: '2/7 = 0.285714…, 3/7 = 0.428571…' }
          ]
        },
        {
          key: 'Set Counting',
          name: 'Set Counting',
          blurb: 'Inclusion–exclusion with real numbers, and the region-by-region method.',
          formulas: [
            { f: '|A ∪ B| = |A| + |B| − |A ∩ B|', w: 'Two sets; the intersection is counted twice in the sum and must come out once.', ex: '60 students, 35 play cricket, 30 football, 15 both ⇒ 50 play at least one' },
            { f: 'Neither = total − |A ∪ B|', w: 'The complement, which is what many questions actually ask for.', ex: '60 total, 50 in the union ⇒ 10 play neither' },
            { f: 'Exactly one only = |A ∪ B| − |A ∩ B|', w: 'A different count from "at least one" — the wording decides.', ex: 'Union 50, both 15 ⇒ exactly one 35' },
            { f: 'Three sets: |A ∪ B ∪ C| = |A| + |B| + |C| − |A∩B| − |B∩C| − |C∩A| + |A∩B∩C|', w: 'The signs alternate; get the +back at the end right.', ex: '40 + 35 + 30 − 12 − 10 − 8 + 4 = 79' },
            { f: 'Region "only A" = |A| − |A∩B| − |A∩C| + |A∩B∩C|', w: 'The most-asked region in three-set questions.', ex: 'A 40, pairs 12 and 8, triple 4 ⇒ only A 24' },
            { f: 'Region "exactly A and B" = |A∩B| − |A∩B∩C|', w: 'The pair region minus the triple, which is contained in it.', ex: 'Pair 12, triple 4 ⇒ exactly two 8' },
            { f: 'Number in exactly two sets = |A∩B| + |B∩C| + |C∩A| − 3|A∩B∩C|', w: 'Each pair region includes the triple, and there are three of them.', ex: 'Pairs 12, 10, 8, triple 4 ⇒ 30 − 12 = 18' },
            { f: 'For three sets covering the whole universe, fill from the triple outwards: triple first, then the pair-only regions, then the single-only regions', w: 'The filling order that makes the Venn diagram solvable without algebra.', ex: 'Given the total and the triple, everything else follows' },
            { f: 'Exactly one set = sum of the three "only" regions', w: 'The count most "exactly one language" questions want.', ex: 'Only A 24, only B 18, only C 14 ⇒ 56' },
            { f: 'If every pair has the same intersection and the triple is given, the regions are determined by subtraction alone', w: 'The symmetric case, which IPMAT prefers because it is quick.', ex: 'All pairs 10, triple 3 ⇒ each exactly-two is 7' },
            { f: 'Number of elements in at least one of n sets: inclusion–exclusion with alternating signs', w: 'The general form, worth knowing the sign pattern.', ex: 'Alternate +, −, + for one, two, three sets' },
            { f: 'Complements: |(A ∪ B)′| = total − |A ∪ B|; |(A ∩ B)′| = total − |A ∩ B|', w: 'The two complement counts, often written as "neither" and "not both".', ex: 'Total 100, both 20 ⇒ not both 80' },
            { f: 'Maximum possible |A ∩ B| = min(|A|, |B|); minimum possible = max(0, |A| + |B| − total)', w: 'The extremal intersection question — maximise the overlap or minimise it.', ex: '|A| = 60, |B| = 50, total 100 ⇒ both between 10 and 50' },
            { f: 'If every student studies at least one subject, then |A ∪ B| = total', w: 'The "at least one" condition eliminates the neither region, which simplifies everything.', ex: 'Total 100, union 100 ⇒ neither = 0' },
            { f: 'Counting with "only" wording: translate each sentence into a region before writing any equation', w: 'Most errors in this topic are reading errors, not arithmetic errors.', ex: '"15 read only the paper" means the region with no overlap' },
            { f: 'Handshake and pairing counts: C(n, 2) pairs from n items', w: 'A set-counting question in disguise; the same formula as combinations.', ex: '10 people ⇒ 45 handshakes' }
          ]
        }
      ]
    },
    {
      key: 'Modern Maths',
      name: 'Modern Maths',
      blurb: 'Permutations, probability, statistics, matrices, functions and the hybrid questions that mix them.',
      topics: [
        {
          key: 'Permutations & Combinations',
          name: 'Permutations & Combinations',
          blurb: 'Arrangements, selections, circular order, gaps and derangements.',
          formulas: [
            { f: 'Fundamental principle: m ways for one task and n for another ⇒ mn ways for both', w: 'Multiply along the choices, add across the alternatives. This single rule generates the topic.', ex: '3 shirts and 4 trousers ⇒ 12 outfits' },
            { f: 'n! = n(n − 1)(n − 2) … 1, with 0! = 1', w: 'The factorial; 0! = 1 is a definition, not a mistake.', ex: '5! = 120' },
            { f: 'Permutations: ⁿPᵣ = n!/(n − r)!', w: 'Order matters. Choose and arrange r from n.', ex: '⁵P₃ = 60' },
            { f: 'Combinations: ⁿCᵣ = n!/[r!(n − r)!]', w: 'Order does not matter. This is the selection formula.', ex: '⁵C₃ = 10' },
            { f: 'ⁿCᵣ = ⁿC₍ₙ₋ᵣ₎;  ⁿCᵣ + ⁿC₍ᵣ₋₁₎ = ⁿ⁺¹Cᵣ', w: 'The symmetry and the Pascal identity, both used to shorten sums.', ex: '⁷C₂ = ⁷C₅ = 21' },
            { f: 'ⁿPᵣ = ⁿCᵣ × r!', w: 'Arrange each selection. The reason permutations are always larger.', ex: '⁵C₃ × 3! = 10 × 6 = 60 = ⁵P₃' },
            { f: 'Arrangements of n items with p, q, r identical: n!/(p! q! r!)', w: 'The repeated-letter formula, the one behind "how many words from BANANA".', ex: 'BANANA ⇒ 6!/(3! 2!) = 60' },
            { f: 'Circular arrangements of n distinct items = (n − 1)!', w: 'A circle has no fixed starting point, so one item is pinned.', ex: '5 people round a table ⇒ 24' },
            { f: 'Circular arrangements of n items with a necklace (both rotations and reflections identical) = (n − 1)!/2', w: 'The necklace and garland variants, where mirror images coincide.', ex: '6 beads ⇒ 5!/2 = 60' },
            { f: 'Gap method: arrange n items with k others not together ⇒ arrange the n first, then place the k in the n + 1 gaps', w: 'The "no two together" family. The gaps include both ends.', ex: '3 men, 2 women not together ⇒ 3! × ⁴P₂ = 72' },
            { f: 'Items always together: treat the group as one unit, then arrange inside the unit', w: 'The bundling method; multiply by the internal arrangements.', ex: '4 people with 2 together ⇒ 3! × 2! = 12' },
            { f: 'At least one = total − none', w: 'The complement is almost always the shorter route for "at least".', ex: 'Selections with at least one woman = ⁵C₃ − ³C₃ = 9' },
            { f: 'Distribution of n distinct items into r distinct groups with fixed sizes n₁…nᵣ = n!/(n₁! n₂! … nᵣ!)', w: 'Distinct groups are labelled, so no division by r!', ex: '5 people into groups of 3 and 2 ⇒ 10' },
            { f: 'Distribution into r identical groups = n!/(n₁! … nᵣ!) ÷ (number of groups of equal size)!', w: 'Identical groups lose the label, so divide out the repeats.', ex: '4 people into two equal pairs ⇒ 3' },
            { f: 'Identical items into distinct boxes: ⁿ⁺ʳ⁻¹C₍ᵣ₋₁₎ (stars and bars)', w: 'The standard "distribute n identical sweets among r children" formula.', ex: '10 sweets among 3 ⇒ ⁹C₂ = 36' },
            { f: 'Identical items into distinct boxes, at least one each: ⁿ⁻¹C₍ᵣ₋₁₎', w: 'The positive-integer version of stars and bars.', ex: '10 sweets, 3 children, at least one each ⇒ ⁹C₂ with 1 pre-allocated ⇒ ⁹C₂' },
            { f: 'Number of ways to answer n true/false questions = 2ⁿ; to choose exactly r = ⁿCᵣ', w: 'The binary-counting question, and the selector question beside it.', ex: '8 questions ⇒ 256 answer sheets' },
            { f: 'Number of diagonals of an n-gon = n(n − 3)/2 = number of pairs of vertices minus the n sides', w: 'A combination count with a subtraction.', ex: 'Hexagon ⇒ 9 diagonals' },
            { f: 'Number of triangles from n points with no three collinear = ⁿC₃; subtract the collinear triples otherwise', w: 'The counting-by-picking question, and its collinear correction.', ex: '7 points, 3 collinear ⇒ 35 − 1 = 34' },
            { f: 'Handshakes among n people = ⁿC₂', w: 'Every pair shakes once, so it is a selection, not an arrangement.', ex: '12 people ⇒ 66' },
            { f: 'Number of functions from a set of m elements to one of n = nᵐ', w: 'Each input independently picks an output.', ex: '3 inputs, 2 outputs ⇒ 8 functions' },
            { f: 'Number of one–one functions from m elements into n (m ≤ n) = ⁿPₘ', w: 'Injections, which is a permutation count.', ex: '3 into 5 ⇒ 60' },
            { f: 'Derangements: !n = n![1 − 1/1! + 1/2! − … + (−1)ⁿ/n!]; !3 = 2, !4 = 9, !5 = 44', w: 'The "nobody gets their own" count. Learning the first five values is usually enough.', ex: '4 letters into 4 envelopes, none correct ⇒ 9' },
            { f: 'Rank of a word in a dictionary: count words starting with each smaller letter first, at each position', w: 'The dictionary-order question, done position by position, never by listing.', ex: 'Rank of "CAB" among ABC permutations = 5' },
            { f: 'Sum of all numbers formed from n given digits (each used once) = (sum of digits) × (n − 1)! × (111…1 n times)', w: 'The sum-of-arrangements shortcut.', ex: 'Digits 1, 2, 3 ⇒ 6 × 2 × 111 = 1332' },
            { f: 'Arrangements with up to r from n distinct items = ⁿP₁ + ⁿP₂ + … + ⁿPᵣ', w: 'The "at most r letters" wording, summed term by term.', ex: '3 letters, at most 2 ⇒ 3 + 6 = 9' },
            { f: 'Selected at least one from each of two categories: total − (all from first) − (all from second)', w: 'The inclusion–exclusion form of "at least one from each".', ex: '2 from 3 men and 2 women, at least one each ⇒ 3 × 2 = 6' }
          ]
        },
        {
          key: 'Probability',
          name: 'Probability',
          blurb: 'Classical probability, the addition and multiplication theorems, conditional probability and Bayes.',
          formulas: [
            { f: 'P(E) = favourable outcomes / total equally likely outcomes', w: 'The classical definition. Check that the outcomes really are equally likely first.', ex: 'A die: P(even) = 3/6 = ½' },
            { f: '0 ≤ P(E) ≤ 1; P(E) + P(E′) = 1', w: 'The bounds and the complement, which turns a hard probability into an easy one.', ex: 'P(at least one six) = 1 − P(no six)' },
            { f: 'P(A ∪ B) = P(A) + P(B) − P(A ∩ B)', w: 'Mutually exclusive events drop the last term, but only when the events really are disjoint.', ex: 'P(A) = 0.5, P(B) = 0.4, P(A∩B) = 0.2 ⇒ union 0.7' },
            { f: 'Mutually exclusive: P(A ∩ B) = 0. Independent: P(A ∩ B) = P(A)P(B)', w: 'Two properties constantly confused — exclusive is about overlap, independent about influence.', ex: 'Two coin tosses are independent, not exclusive' },
            { f: 'P(A ∩ B) = P(A) × P(B|A)', w: 'The multiplication theorem, the workhorse of without-replacement draws.', ex: 'Two aces from a deck = 4/52 × 3/51 = 1/221' },
            { f: 'P(A′ ∩ B′) = 1 − P(A) − P(B) + P(A ∩ B)', w: 'The "neither" probability, which is usually what the options test.', ex: 'P(A) 0.5, P(B) 0.4, both 0.2 ⇒ neither 0.3' },
            { f: 'Conditional: P(A|B) = P(A ∩ B)/P(B)', w: 'The definition, and the reason the sample space shrinks to B.', ex: 'P(ace | black card) = 2/26 = 1/13' },
            { f: 'Bayes: P(A|B) = P(B|A)P(A) / [P(B|A)P(A) + P(B|A′)P(A′)]', w: 'Updating a prior with evidence; the "test accuracy" and "defective machine" questions.', ex: 'Machine A makes 60% at 2% defective, B 40% at 5% ⇒ P(defect) = 0.032' },
            { f: 'Law of total probability: P(B) = Σ P(B|Aᵢ)P(Aᵢ)', w: 'The denominator of Bayes, computed first and stored.', ex: 'Two machines: 0.6(0.02) + 0.4(0.05) = 0.032' },
            { f: 'Independent events: P(A and B) = P(A)P(B); P(neither) = (1 − P(A))(1 − P(B))', w: 'The independence shortcut, valid only when the question says independent.', ex: 'P(hit) ¼ both: at least one = 1 − (¾)² = 7/16' },
            { f: 'At least one of n independent trials = 1 − (1 − p)ⁿ', w: 'The complement route, far faster than adding the cases.', ex: 'Three tosses: at least one head = 1 − ⅛ = ⅞' },
            { f: 'Exactly r successes in n trials: ⁿCᵣ pʳ (1 − p)^(n − r)', w: 'The binomial probability — needed as soon as "exactly" appears.', ex: 'Exactly 2 heads in 4 tosses = 6 × (½)⁴ = 6/16' },
            { f: 'Dice: two dice give 36 outcomes; the sums 2 to 12 have frequencies 1, 2, 3, 4, 5, 6, 5, 4, 3, 2, 1', w: 'The distribution worth memorising; it answers most dice questions by inspection.', ex: 'P(sum 7) = 6/36 = 1/6' },
            { f: 'Cards: 52 cards, 4 suits, 13 ranks; face cards 12; aces 4', w: 'The counts that every card question assumes.', ex: 'P(a king) = 4/52 = 1/13' },
            { f: 'Without replacement: denominators shrink by one each draw', w: 'The most common setting-up error. With replacement, the denominator stays fixed.', ex: 'Two reds: 26/52 × 25/51' },
            { f: 'With replacement: P = pⁿ for n identical draws', w: 'Independent repetitions; the same fraction each time.', ex: 'Three heads = (½)³ = ⅛' },
            { f: 'Odds in favour a : b ⇒ P = a/(a + b); odds against a : b ⇒ P = b/(a + b)', w: 'The odds conversion, and the two are not the same thing.', ex: 'Odds against 3:2 ⇒ P = 2/5' },
            { f: 'For n objects split into groups drawn without replacement, P = (product of the favourable combinations)/(total combinations)', w: 'The hypergeometric count in combination form; safer than sequential multiplication.', ex: '3 red from 4 red, 5 blue: ⁴C₃ × ⁵C₀ / ⁹C₃' },
            { f: 'Selection with at least one from a category = 1 − probability of none from it', w: 'The complement again, and the reason "at least one" is easy.', ex: 'At least one woman from 3 chosen out of 4 men, 3 women = 1 − ⁴C₃/⁷C₃' },
            { f: 'Geometric probability = favourable length or area / total length or area', w: 'The continuous case, which appears with points on a segment or in a square.', ex: 'A point on a 10 cm rod within 3 cm of an end ⇒ 6/10' },
            { f: 'Probability that two numbers chosen at random are coprime ≈ 6/π² ≈ 0.608', w: 'A known constant worth recognising in a competitive-exam option set.', ex: 'Exact counts are used when the numbers are small, this constant when they are not' },
            { f: 'Expected number of trials until the first success = 1/p', w: 'The expectation of a geometric distribution, asked in "how many attempts on average" form.', ex: 'p = ¼ ⇒ 4 trials on average' },
            { f: 'P(at least one) = 1 − P(none); P(exactly one) = P(A) + P(B) − 2P(A ∩ B)', w: 'The two most confused counts, and the formula for each.', ex: 'P(A) 0.5, P(B) 0.4, both 0.2 ⇒ exactly one = 0.5' },
            { f: 'P(A ∩ B) = P(A) + P(B) − P(A ∪ B)', w: 'Rearranged addition theorem, used when the union is known and the overlap is asked.', ex: 'Union 0.7, singles 0.5 and 0.4 ⇒ both 0.2' },
            { f: 'Bayes with three causes: P(Aᵢ|B) = P(B|Aᵢ)P(Aᵢ) / Σ P(B|Aⱼ)P(Aⱼ)', w: 'The three-machine or three-box version, which is the usual exam form.', ex: 'Denominator is the total probability across all three causes' }
          ]
        },
        {
          key: 'Statistics & Averages',
          name: 'Statistics & Averages',
          blurb: 'Mean, median, mode, range, variance and the effect of shifting the data.',
          formulas: [
            { f: 'Mean = Σx/n', w: 'The arithmetic mean, and the base from which every other statistic in this topic is a deviation.', ex: '4, 7, 9, 12 ⇒ 8' },
            { f: 'Median: middle value when odd n; mean of the two middle values when even n', w: 'Sort the data first — unsorted data is the commonest source of a wrong median.', ex: '3, 5, 8, 9, 11 ⇒ 8' },
            { f: 'Mode = the most frequent value; a set can have several modes or none', w: 'The only average that applies to non-numeric data.', ex: '2, 3, 3, 4, 7 ⇒ mode 3' },
            { f: 'Range = largest − smallest', w: 'A measure of spread, not of centre; questions often pair it with the mean.', ex: 'Largest 19, smallest 4 ⇒ 15' },
            { f: 'Variance σ² = Σ(xᵢ − x̄)²/n', w: 'The population variance, the average squared deviation.', ex: '2, 4, 6: mean 4, variance = (4 + 0 + 4)/3 = 8/3' },
            { f: 'Standard deviation σ = √variance', w: 'Back in the original units, which is why questions ask for the SD rather than the variance.', ex: 'Variance 9 ⇒ SD 3' },
            { f: 'Shortcut variance = Σx²/n − (Σx/n)²', w: 'The computational form, much faster than subtracting deviations one at a time.', ex: 'Σx² 30, n 3, mean 4 ⇒ 10 − 16, checked against the direct value' },
            { f: 'Shifting every value by k: the mean and median shift by k, the SD and variance do not change', w: 'The shift rule; it is why an SD question can ignore a constant added to every term.', ex: 'Add 5 to all ⇒ mean up 5, SD unchanged' },
            { f: 'Multiplying every value by k: mean, median and SD multiply by k; variance by k²', w: 'The scale rule, and the trap of forgetting the variance uses k².', ex: 'Double all ⇒ mean ×2, variance ×4' },
            { f: 'New mean of the combined set = (n₁x̄₁ + n₂x̄₂)/(n₁ + n₂)', w: 'The weighted mean of two groups, the most-asked statistics question.', ex: 'Groups 20 at 50 and 30 at 60 ⇒ 56' },
            { f: 'Sum of deviations from the mean = 0', w: 'A correctness check that costs nothing.', ex: '+3, −1, −2 sum to 0' },
            { f: 'Mean of an AP is its middle term; median of an AP is also its middle term', w: 'For symmetric data the two coincide, which shortens many questions.', ex: '5, 10, 15, 20, 25 ⇒ mean = median = 15' },
            { f: 'For symmetric data mean = median; if mean > median the data is skewed right', w: 'The skew test, often asked as a one-line interpretation.', ex: 'Mean 45, median 38 ⇒ right skew' },
            { f: 'Mean of a frequency distribution = Σfᵢxᵢ/Σfᵢ', w: 'The grouped mean, where the frequencies are the weights.', ex: 'Values 2, 5 with frequencies 3, 7 ⇒ 4.1' },
            { f: 'Median of grouped data = L + [(n/2 − cf)/f] × h', w: 'The interpolation formula used when data is in classes.', ex: 'Class 20–30, cf 12, f 8, n 40 ⇒ 20 + (8/8) × 10 = 30' },
            { f: 'Mode of grouped data = L + [(f₁ − f₀)/(2f₁ − f₀ − f₂)] × h', w: 'The modal class interpolation.', ex: 'Modal class 30–40 with neighbours 6 and 4 ⇒ 30 + (4/6) × 10' },
            { f: 'Coefficient of variation = (SD/mean) × 100', w: 'The relative spread, used to compare two datasets with different means.', ex: 'SD 6, mean 60 ⇒ 10%' },
            { f: 'Quartile deviation = (Q₃ − Q₁)/2; interquartile range = Q₃ − Q₁', w: 'The spread measures that ignore the extremes.', ex: 'Q₁ 14, Q₃ 30 ⇒ range 16, deviation 8' },
            { f: 'Adding a new observation equal to the mean leaves the variance unchanged', w: 'A neat property that turns a long computation into an observation.', ex: 'Mean 10, add 10 ⇒ variance unchanged' },
            { f: 'Variance of the first n natural numbers = (n² − 1)/12', w: 'A standard result for the 1..n dataset.', ex: 'n = 5 ⇒ 24/12 = 2' },
            { f: 'For two values a and b: mean = (a + b)/2, variance = ((a − b)/2)²', w: 'The two-value case, which appears in "the SD of two numbers is" questions.', ex: '4 and 8 ⇒ mean 6, variance 4, SD 2' },
            { f: 'Combined variance: σ² = [n₁(σ₁² + d₁²) + n₂(σ₂² + d₂²)]/(n₁ + n₂), where dᵢ are the gaps between each group mean and the combined mean', w: 'The two-group SD question, where ignoring the mean gap is the standard error.', ex: 'Two groups with means 40 and 50, SDs 4 and 5, sizes 20 each ⇒ combined SD ≈ 7.07' },
            { f: 'Mean deviation about the mean = Σ|xᵢ − x̄|/n; about the median it is smallest', w: 'The mean absolute deviation, and the property that makes the median the best centre for it.', ex: '2, 4, 6 about the mean 4 ⇒ (2 + 0 + 2)/3 = 4/3' },
            { f: 'Weighted mean = Σwᵢxᵢ/Σwᵢ', w: 'The general form of every average with unequal importance, from marks to mixtures.', ex: 'Marks 60, 70 with weights 2, 3 ⇒ 66' },
            { f: 'Adding a constant to every observation leaves the SD unchanged; multiplying by k multiplies the SD by |k|', w: 'The two invariance rules, which answer most SD questions without computing anything.', ex: 'Change every score x to 2x + 5 ⇒ SD doubles' }
          ]
        },
        {
          key: 'Matrices & Determinants',
          name: 'Matrices & Determinants',
          blurb: 'Order, properties, determinants, inverses, trace and eigenvalues for 2×2 and 3×3.',
          formulas: [
            { f: 'A matrix of order m × n has m rows and n columns; a square matrix has m = n', w: 'The order convention, needed before any multiplication is attempted.', ex: 'A 2 × 3 matrix has six entries' },
            { f: 'Addition and subtraction require the same order; add entry by entry', w: 'Matrices of different orders simply cannot be added.', ex: 'Two 2 × 2 matrices add term by term' },
            { f: 'Multiplication AB is defined when columns of A = rows of B; the product has order (rows of A) × (columns of B)', w: 'The order test, the one rule that decides whether a product exists.', ex: 'A 2×3 times B 3×4 ⇒ product 2×4' },
            { f: 'Matrix multiplication is associative and distributive but NOT commutative', w: 'AB ≠ BA in general — a favourite true/false statement.', ex: 'Rotation and reflection matrices do not commute' },
            { f: 'Transpose: (Aᵀ)ᵢⱼ = Aⱼᵢ; (AB)ᵀ = BᵀAᵀ', w: 'The reverse order in the product rule is the bit that is tested.', ex: 'A 2×3 transposes to 3×2' },
            { f: 'Symmetric: Aᵀ = A. Skew-symmetric: Aᵀ = −A, which forces the diagonal to be 0', w: 'The two symmetry definitions and the diagonal consequence.', ex: 'A skew-symmetric 3×3 has trace 0' },
            { f: 'Identity matrix I: 1 on the diagonal, 0 elsewhere; AI = IA = A', w: 'The multiplicative identity, and the matrix version of multiplying by 1.', ex: 'I₂ times any 2×2 gives that matrix' },
            { f: 'Determinant of a 2×2: |A| = ad − bc', w: 'The base determinant, and the source of invertibility.', ex: 'A = [[2, 3], [1, 4]] ⇒ 8 − 3 = 5' },
            { f: 'Determinant of a 3×3: expand along any row or column, alternating signs', w: 'Expansion by cofactors; choose the row with the most zeros.', ex: 'Expanding along a row with two zeros reduces to one 2×2' },
            { f: 'det(AB) = det(A)det(B); det(Aᵀ) = det(A); det(kA) = kⁿ det(A) for n × n', w: 'The determinant properties, all three of which appear as direct questions.', ex: 'det(2A) for a 3×3 with det A = 5 ⇒ 8 × 5 = 40' },
            { f: 'If any row or column is all zeros, or two rows are identical or proportional, det = 0', w: 'The vanishing tests, which let you answer without expanding.', ex: 'Two identical rows ⇒ determinant 0' },
            { f: 'Inverse exists ⇔ det(A) ≠ 0; A⁻¹ = adj(A)/det(A)', w: 'The invertibility condition and the formula.', ex: 'A with det 5 ⇒ A⁻¹ = adj(A)/5' },
            { f: 'For 2×2, A⁻¹ = (1/(ad − bc)) [[d, −b], [−c, a]]', w: 'Swap the diagonal, negate the off-diagonal, divide by the determinant.', ex: 'det 5 ⇒ inverse is the swapped matrix over 5' },
            { f: '(AB)⁻¹ = B⁻¹A⁻¹; (Aᵀ)⁻¹ = (A⁻¹)ᵀ', w: 'The reversal rule for inverses, mirroring the transpose rule.', ex: 'Order reverses when inverting a product' },
            { f: 'Adjoint: transpose of the cofactor matrix; A · adj(A) = det(A) · I', w: 'The defining identity of the adjoint, and the fastest route to an inverse.', ex: 'A adj(A) = 5I when det A = 5' },
            { f: 'Trace = sum of the diagonal entries = sum of the eigenvalues', w: 'The trace–eigenvalue identity, and a quick check on any eigenvalues you find.', ex: 'Diagonal 2, 3 ⇒ trace 5, so eigenvalues sum to 5' },
            { f: 'Eigenvalues of a 2×2: λ² − (trace)λ + det = 0', w: 'The characteristic equation, in the form that needs no determinant expansion.', ex: 'trace 5, det 6 ⇒ λ = 2, 3' },
            { f: 'Cayley–Hamilton: every square matrix satisfies its own characteristic equation', w: 'Used to reduce powers of a matrix without multiplying.', ex: 'A² − 5A + 6I = 0 for eigenvalues 2 and 3' },
            { f: 'Solving AX = B: X = A⁻¹B, provided A is invertible', w: 'The matrix form of a linear system, and the link back to simultaneous equations.', ex: 'A 2×2 system solved as X = A⁻¹B' },
            { f: 'Rank = number of non-zero rows in the row-reduced form; the system is consistent when rank(A) = rank(A|B)', w: 'The consistency test in matrix language.', ex: 'Full rank ⇒ a unique solution' },
            { f: 'Determinant of a diagonal or triangular matrix = product of the diagonal entries', w: 'The shortcut that avoids expansion for triangular matrices.', ex: 'Triangular with diagonal 2, 3, 4 ⇒ 24' }
          ]
        },
        {
          key: 'Functions & Graphs',
          name: 'Functions & Graphs',
          blurb: 'The graphs worth recognising on sight, and the algebra that moves them.',
          formulas: [
            { f: 'A function maps each input to exactly one output; a vertical line meets its graph once', w: 'The vertical-line test, which distinguishes a function from a relation.', ex: 'A circle is not a function of x' },
            { f: 'Linear y = mx + c: a straight line, slope m, intercept c', w: 'The base graph; every other one is compared to it.', ex: 'y = 2x + 1 crosses the y-axis at 1' },
            { f: 'Quadratic y = ax² + bx + c: a parabola opening up if a > 0, down if a < 0', w: 'The sign of a decides the direction; the vertex decides the extreme value.', ex: 'y = x² − 4x + 3 opens up, vertex (2, −1)' },
            { f: 'Modulus y = |x|: a V-shape with its corner at the origin', w: 'Recognising the V is enough for most graph questions.', ex: 'y = |x − 2| has its corner at (2, 0)' },
            { f: 'Reciprocal y = 1/x: a hyperbola with the axes as asymptotes', w: 'The graph never touches either axis.', ex: 'y = 1/(x − 1) shifts the hyperbola one right' },
            { f: 'Exponential y = aˣ for a > 1 rises; for 0 < a < 1 it falls; it always passes through (0, 1)', w: 'The shape and the fixed point together identify the graph.', ex: 'y = 2ˣ and y = 2⁻ˣ are mirror images in the y-axis' },
            { f: 'Logarithm y = log x is the reflection of y = aˣ in the line y = x', w: 'Inverse graphs are reflections; the domain of the log is x > 0.', ex: 'y = ln x crosses the x-axis at x = 1' },
            { f: 'Square root y = √x is defined for x ≥ 0 and is always non-negative', w: 'The domain and range both matter in these questions.', ex: 'y = √(x − 3) starts at x = 3' },
            { f: 'Greatest integer y = [x] is a step graph, flat between integers and jumping at each one', w: 'The staircase, recognised by its jumps.', ex: 'y = [x] is 2 for 2 ≤ x < 3' },
            { f: 'Transformations: f(x − a) right a, f(x) + b up b, f(−x) mirror in y-axis, −f(x) mirror in x-axis', w: 'The four moves, applied to any base graph.', ex: 'y = (x + 3)² − 2 is a parabola moved 3 left and 2 down' },
            { f: 'y = |f(x)| reflects the part of f below the x-axis above it', w: 'Distinct from f(|x|), which discards the left half.', ex: 'y = |x² − 4| has a bump above the axis between −2 and 2' },
            { f: 'Composition of graphs: f(g(x)) is defined only where g(x) is in the domain of f', w: 'Domain restrictions compose too, and they are usually what the question tests.', ex: 'f(x) = √x, g(x) = x − 3 ⇒ f(g(x)) needs x ≥ 3' },
            { f: 'Even graphs are symmetric about the y-axis; odd graphs have rotational symmetry about the origin', w: 'Symmetry identifies the graph without plotting.', ex: 'y = x⁴ is even; y = x⁵ is odd' },
            { f: 'Number of intersections of y = f(x) and y = g(x) = number of solutions of f(x) = g(x)', w: 'The graphical reading of an equation, often the only tractable method.', ex: 'y = x and y = sin x meet once at the origin in one period' },
            { f: 'Increasing function: f(x₁) < f(x₂) whenever x₁ < x₂, so its graph always rises left to right', w: 'The monotonicity test, used for invertibility.', ex: 'y = 2x + 3 is increasing everywhere' },
            { f: 'Domain of a square root of a quadratic: solve the quadratic inequality inside', w: 'Ties two topics together; the inequality is the whole question.', ex: 'y = √(x² − 4) ⇒ x ≤ −2 or x ≥ 2' },
            { f: 'Range of a quadratic over a closed interval: check the vertex AND both endpoints', w: 'The endpoint check is what most solutions omit.', ex: 'y = x² − 4x on [0, 5]: values 0, −4, 5 ⇒ range [−4, 5]' },
            { f: 'Composite of a function with its inverse gives the identity line y = x', w: 'The inverse relationship stated in graph language.', ex: 'f(f⁻¹(x)) = x for every x in the codomain' }
          ]
        },
        {
          key: 'Advanced Modern Maths',
          name: 'Advanced Modern Maths',
          blurb: 'Conditional probability, Bayes, the distribution toolkit, expectation algebra and the P&C cases CAT actually asks.',
          formulas: [
            { f: 'Conditional probability: P(A | B) = P(A ∩ B)/P(B)', w: 'The base of every "given that" question.', ex: 'Two aces drawn ⇒ P(second ace | first ace) = 3/51' },
            { f: 'Bayes: P(A | B) = P(B | A)P(A)/[P(B | A)P(A) + P(B | A′)P(A′)]', w: 'The reversed conditional; the whole of the disease-test and bag-switch family.', ex: 'Test 99% sensitive, 1% false positive, 1% prevalence ⇒ P(disease | positive) = 1/2' },
            { f: 'Independent events: P(A ∩ B) = P(A)P(B); mutually exclusive: P(A ∩ B) = 0', w: 'The two words that students swap; independence concerns multiplication, exclusivity concerns overlap.', ex: 'Fair coin twice ⇒ P(HT) = 1/4' },
            { f: 'P(A ∪ B) = P(A) + P(B) − P(A ∩ B)', w: 'The addition rule, and the correction term is the whole point.', ex: 'P(A) = 0.5, P(B) = 0.4, both 0.2 ⇒ union 0.7' },
            { f: 'Complement: P(at least one) = 1 − P(none)', w: 'The phrase "at least one" is a cue for the complement, not for adding cases.', ex: 'Two dice, at least one six ⇒ 1 − (5/6)² = 11/36' },
            { f: 'Binomial: P(X = r) = C(n, r) pʳ (1 − p)^(n−r), mean np, variance np(1 − p)', w: 'Fixed trials, two outcomes, constant p — the distribution to name in a question like that.', ex: '10 coins, P(3 heads) = C(10,3)/2¹⁰ = 120/1024' },
            { f: 'Expectation: E(aX + b) = aE(X) + b, and Var(aX + b) = a²Var(X)', w: 'The linearity rules, which is how a scaled variable\'s mean and spread are found.', ex: 'E(X) = 4, Var(X) = 9 ⇒ E(2X + 1) = 9, Var = 36' },
            { f: 'E(X + Y) = E(X) + E(Y) always; Var(X + Y) = Var(X) + Var(Y) only when independent', w: 'The addition of means always works; the addition of variances needs independence.', ex: 'Independent ⇒ add variances; not independent ⇒ add the 2Cov term' },
            { f: 'Symmetric difference of mean and median: for a symmetric distribution mean = median = mode; for a positively skewed one mean > median > mode', w: 'The skew relation, given as an empirical fact at this level.', ex: 'Right tail ⇒ mean pulls right' },
            { f: 'Effect of an outlier: the median is unaffected, the mean shifts by (change)/(count)', w: 'The reason median is preferred for income and house-price data.', ex: 'Adding 100 to 10 values raises the mean by 10 and leaves the median' },
            { f: 'New mean and SD on scaling: adding k adds k to the mean and leaves the SD; multiplying by k multiplies both by k', w: 'The transformation rules, a frequent one-line question.', ex: 'Scores ×2 then +5 ⇒ mean 2m + 5, SD 2s' },
            { f: 'Combined mean of two groups: (n₁m₁ + n₂m₂)/(n₁ + n₂), and the combined variance includes the shift of the two means', w: 'The weighted mean, plus why the combined SD is not the average of the SDs.', ex: '20 at mean 60, 30 at mean 70 ⇒ 66' },
            { f: 'Circular arrangement: (n − 1)! for a ring, (n − 1)!/2 for a necklace where reflection counts as the same', w: 'The ring and the necklace, which differ by the flip.', ex: '5 people round a table ⇒ 24; as a necklace ⇒ 12' },
            { f: 'Arrangement with repetition: n!/(p! q! …) for identical items, and nʳ when repetition is allowed', w: 'The two repetition cases, one for identical objects and one for free choice.', ex: 'LETTER ⇒ 6!/2! = 360' },
            { f: 'Distribution of identical objects into distinct boxes: C(n + r − 1, r − 1) unrestricted, C(n − 1, r − 1) with each box non-empty', w: 'Stars and bars, which is also the non-negative solutions formula.', ex: '10 sweets in 4 boxes, each non-empty ⇒ C(9,3) = 84' },
            { f: 'Distribution into distinct boxes with at most one each: C(r, n) · n! = P(r, n)', w: 'The at-most-one case, which is a permutation rather than a combination.', ex: '4 boxes, 6 letters, one each ⇒ P(6,4) = 360' },
            { f: 'Number of subsets of a set of n elements is 2ⁿ; of these, 2ⁿ⁻¹ contain a given element', w: 'The subset count, and the half-that-contain split.', ex: 'n = 5 ⇒ 32, of which 16 contain element a' },
            { f: 'Number of selections of at least one object from p alike of one kind, q of another, r of another is (p + 1)(q + 1)(r + 1) − 1', w: 'The alike-object selection product, a favourite of the harder P&C sets.', ex: '2 red, 3 blue, 1 green ⇒ 3·4·2 − 1 = 23' },
            { f: 'Derangement: D(n) = n![1 − 1/1! + 1/2! − … + (−1)ⁿ/n!], with D(n) ≈ n!/e', w: 'The nothing-in-its-right-place count, which appears as the "wrong envelope" question.', ex: 'D(4) = 9' },
            { f: 'Handshake and round-robin counts: C(n, 2) hands, n(n − 1) matches with home and away', w: 'The pairing counts, one unordered and one ordered.', ex: '10 teams, single round robin ⇒ 45 matches' },
            { f: 'Number of diagonals of an n-gon is C(n, 2) − n', w: 'The diagonal count, which follows from the handshake count.', ex: 'Hexagon ⇒ 15 − 6 = 9' },
            { f: 'Number of rectangles in an m × n grid is C(m + 1, 2) · C(n + 1, 2)', w: 'The grid count, by choosing two vertical and two horizontal lines.', ex: '3 × 3 grid ⇒ 36 rectangles' },
            { f: 'Catalan number: the number of paths that never rise above the diagonal is C(2n, n)/(n + 1)', w: 'The path-counting result that looks like a P&C question and is not.', ex: 'n = 3 ⇒ 5' },
            { f: 'Sum of squares and cubes: Σn² = n(n + 1)(2n + 1)/6, Σn³ = [n(n + 1)/2]²', w: 'The power sums, needed in statistics and in series questions.', ex: '1 to 10 squares ⇒ 385' },
            { f: 'Number of squares in an n × n grid is n² + (n − 1)² + … + 1²', w: 'The square count, as opposed to the rectangle count.', ex: 'n = 3 ⇒ 14' }
          ]
        },
        {
          key: 'Multi-Topic Hybrid',
          name: 'Multi-Topic Hybrid',
          blurb: 'The connections IPMAT actually tests: number theory with probability, averages with sets, algebra with progressions.',
          formulas: [
            { f: 'Probability with counting: P = C(favourable)/C(total) when the selection is unordered', w: 'The bridge between Permutations and Probability; decide ordered or unordered before writing anything.', ex: 'Two cards from 5 red, 3 blue: P(both red) = ⁵C₂/⁸C₂ = 5/14' },
            { f: 'Probability that a number chosen at random up to N is divisible by k = [N/k]/N', w: 'Number theory feeding probability through floor division.', ex: 'Up to 50, divisible by 3 ⇒ 16/50' },
            { f: 'Probability that a randomly chosen two-digit number is a perfect square = squares/90', w: 'Count the objects with the number-theory property, divide by the population.', ex: 'Squares from 16 to 81 ⇒ 7 of them' },
            { f: 'Expected value of a random variable = Σ x·P(x)', w: 'The weighted mean in probability language; ties Statistics to Probability.', ex: 'Die roll ⇒ 3.5' },
            { f: 'Variance of a random variable = Σx²P(x) − (ΣxP(x))²', w: 'The same shortcut as the statistics formula, with probabilities as weights.', ex: 'Fair die: 91/6 − 12.25 ≈ 2.917' },
            { f: 'Weighted average and probability are the same operation: a mean with frequencies is an expectation', w: 'Recognising this turns many "find the average" questions into one line.', ex: 'Marks with frequencies are expected marks' },
            { f: 'If a number is chosen from 1 to n, the average is (n + 1)/2, so the expected sum of two chosen numbers is n + 1', w: 'Averages combined with selection, a common hybrid.', ex: '1 to 10: expected sum of a pair is 11' },
            { f: 'Counting with a constraint uses the multiplication principle; the "at least one" condition then needs the complement', w: 'The algebra of counting, applied to password and code questions.', ex: 'Four-digit codes with at least one repeated digit = 9000 − 4536' },
            { f: 'Number-theory conditions inside a sequence: divisibility of terms follows the AP term formula and the modular rules', w: 'Progressions plus divisors, usually solved by counting congruent terms.', ex: 'How many multiples of 7 between 100 and 500 ⇒ (497 − 105)/7 + 1 = 57' },
            { f: 'Sum of an AP and its average are linked: sum = n × average', w: 'Bridges Sequences and Statistics; often the fastest route to a sum.', ex: '10 terms averaging 25 ⇒ sum 250' },
            { f: 'Roots and coefficients feed inequalities: the sign of a quadratic decides where a function is positive', w: 'Algebra plus inequalities, the standard "for what values is f > 0" question.', ex: 'x² − 5x + 6 > 0 ⇒ x < 2 or x > 3' },
            { f: 'Sets inside counting: |A ∪ B| questions where the elements are numbers with two divisibility properties', w: 'The standard hybrid: divisible by 3 or by 5 is a two-set union.', ex: 'Up to 100, divisible by 3 or 5 ⇒ 33 + 20 − 6 = 47' },
            { f: 'AM-GM inside word problems: maximum area for a fixed perimeter, minimum material for a fixed volume', w: 'The most common "optimisation" hybrid at IPMAT level.', ex: 'Fixed perimeter 40 ⇒ square of side 10 maximises the area' },
            { f: 'Logs and progressions: a GP becomes an AP when you take logarithms', w: 'The link that converts a geometric problem into an arithmetic one.', ex: 'Logs of 1, 10, 100 form 0, 1, 2' },
            { f: 'Mensuration and ratios: if two similar solids have a volume ratio k, their surface area ratio is the square of the cube root of k', w: 'Similarity plus mensuration, asked as "the ratio of their surface areas".', ex: 'Volumes 8:27 ⇒ surfaces 4:9' },
            { f: 'Averages and mixtures: alligation is the weighted-mean formula solved for a ratio', w: 'Recognising alligation as an average makes the topic collapse into one formula.', ex: 'Target 35 from 30 and 45 ⇒ the 2:1 ratio is the weighted mean inverted' }
          ]
        }
      ]
    }
  ]
};


/* Curated public lesson links for the Learn → QA video cards. */
(function () {
  const lessonData = { areas: JSON.parse(JSON.stringify(window.ORBIT_QA_FORMULAS.areas)) };
  window.ORBIT_QA_VIDEO_LESSONS = lessonData;
  const areas = Object.fromEntries(lessonData.areas.map(area => [area.key, area]));
  const video = (title, channel, note, url, subject) => ({ title, channel, note, url, subject });
  const playlistWatch = (id, playlist) => `https://www.youtube.com/watch?v=${id}&list=${playlist}`;

  const arithmeticList = 'PLxyv2AaZ_Odvel88eTOp-6f0RKmQpIlWL';
  const algebraList = 'PLxyv2AaZ_Odt_ajPQuZz5Zu1ev6SocYuB';
  const ipmatGeometryList = 'PLxyv2AaZ_Odsyx38HvJP_IxvvE_svrwAe';
  const geometryList = 'PLG4bwc5fquziUvO3dlzG0MW9vqi3epud4';
  const numberList = 'PLxyv2AaZ_Odu5M6MLRUtpsehDtZV4B5xe';
  const ipmatQuantPractice = 'PLxyv2AaZ_OdtWQwfISL4yEvtj0sX-5-19';
  const modernList = 'PLlxE9WKuvDj8AeQ_874zt_n2YhQdk5R4B';
  const pcList = 'PLG4bwc5fquzio-ijSv5E5ijVMXe64ardb';

  Object.assign(areas.Arithmetic, {
    videoLabel: 'IPMAT Arithmetic foundations and practice',
    video: video('IPMAT Arithmetic & Quantitative Aptitude Playlist', 'iQuanta', 'IPMAT-focused arithmetic and quant lessons; use the area topics to select a focused class', `https://www.youtube.com/playlist?list=${arithmeticList}`),
    additionalVideos: [
      video('IPMAT Indore Quantitative Aptitude | 250 Practice Questions', 'iQuanta', 'Mixed IPMAT Quant practice across topics; question solutions, not a substitute for topic instruction', `https://www.youtube.com/playlist?list=${ipmatQuantPractice}`, 'IPMAT mixed-topic practice'),
      video('CAT 2026 Arithmetic Marathon: 50+ Must-Solve Questions', 'iQuanta', 'Six-hour CAT-level mixed arithmetic practice; supplementary depth, not IPMAT-targeted instruction', 'https://www.youtube.com/watch?v=2cApHi-CUak', 'CAT-level supplementary'),
      video('Arithmetic One Shot | Complete Revision for CAT 2026', 'Arun Sharma', 'Long-form CAT revision across arithmetic topics; supplementary only, not an IPMAT course', 'https://www.youtube.com/watch?v=sjgsnLSZXLI', 'CAT-level supplementary')
    ]
  });

  Object.assign(areas.Algebra, {
    videoLabel: 'Complete IPMAT Algebra lesson series',
    video: video('IPMAT Quantitative Aptitude Playlist | Algebra Complete', 'iQuanta', '39-video IPMAT Algebra course · concepts from basics through functions, progressions and binomial theorem', playlistWatch('1T92Ht3ytSw', algebraList)),
    additionalVideos: [video('CAT 2026 Algebra Marathon 4-Hour Non-Stop (Part 2)', 'Rodha', '4h 8m marathon · quadratics, functions, logarithms, inequalities, progressions and CAT-level practice; supplementary, not IPMAT-specific', 'https://www.youtube.com/watch?v=xY9b9gGk_vA', 'CAT-level supplementary')]
  });
  const algebra = areas.Algebra.topics;
  algebra.find(t => t.key === 'Linear Equations & Systems').video = video('IPMAT Algebra 1 | Linear Equations', 'iQuanta', 'IPMAT lesson 1 · concepts and worked questions', playlistWatch('1T92Ht3ytSw', algebraList), 'Linear equations & systems');
  algebra.find(t => t.key === 'Quadratics & Polynomials').video = video('IPMAT Algebra 1 | Quadratic Equations', 'iQuanta', 'Topic lesson · quadratic equations and roots', playlistWatch('XC3kcNT74sI', algebraList), 'Quadratics & polynomials');
  algebra.find(t => t.key === 'Inequalities & Modulus').videos = [
    video('IPMAT Algebra 8 | Linear Inequalities', 'iQuanta', 'Topic lesson · linear inequalities', playlistWatch('JY8-3LRUhak', algebraList), 'Inequalities'),
    video('IPMAT Algebra 12 | Quadratic Modulus Function', 'iQuanta', 'Topic lesson · modulus functions and inequalities', playlistWatch('2SAIEMM80H0', algebraList), 'Modulus')
  ];
  algebra.find(t => t.key === 'Logs, Surds & Indices').videos = [
    video('IPMAT Logarithms | Quantitative Aptitude', 'iQuanta', 'Topic lesson · logarithm laws and examples', playlistWatch('dXz2MOO5lpc', algebraList), 'Logarithms'),
    video('IPMAT Quantitative Aptitude | Indices & Surds', 'iQuanta', 'Topic lesson · indices and surds', playlistWatch('67r-ALRjLZ4', algebraList), 'Indices & surds')
  ];
  algebra.find(t => t.key === 'Advanced Algebra').videos = [
    video('IPMAT Algebra | Binomial Theorem', 'iQuanta', 'Topic lesson · binomial theorem', playlistWatch('bibFrok4XZI', algebraList), 'Binomial theorem'),
    video('CAT 2026 Algebra Marathon 4-Hour Non-Stop (Part 2)', 'Rodha', 'Advanced revision and CAT-level practice across equations, inequalities, functions, logs and progressions', 'https://www.youtube.com/watch?v=xY9b9gGk_vA', 'Advanced algebra')
  ];
  algebra.find(t => t.key === 'Sequences & Series').video = video('IPMAT Algebra 20 | Sequence and Series', 'iQuanta', 'Topic lesson · sequences and series', playlistWatch('e1t7D13UT5Y', algebraList), 'Sequences & series');
  algebra.find(t => t.key === 'Functions & Extrema').videos = [
    video('IPMAT Algebra 17 | Functions', 'iQuanta', 'Topic lesson · functions for IPMAT Indore', playlistWatch('9jruz7XarBI', algebraList), 'Functions'),
    video('IPMAT Algebra 15 | Maxima & Minima based on AM-GM', 'iQuanta', 'Topic lesson · maxima and minima', playlistWatch('0QTC3q9WnBw', algebraList), 'Extrema')
  ];

  Object.assign(areas.Geometry, {
    videoLabel: 'IPMAT Geometry lesson series',
    video: video('IPMAT Geometry Playlist', 'iQuanta', 'Topic-organized Geometry playlist for IPMAT preparation; use the topic cards below for focused lessons', `https://www.youtube.com/playlist?list=${ipmatGeometryList}`),
    additionalVideos: [
      video('CAT 2026 Ultimate Geometry Marathon | Important Questions & Tricks', 'iQuanta', '8h 20m CAT-level revision and practice; supplementary breadth, not an IPMAT-specific course', 'https://www.youtube.com/watch?v=Ti_cjhVupOY', 'CAT-level supplementary'),
      video('Geometry for CAT 2027 | Complete Quant Course', 'Rodha', '49-video CAT-level course · triangles, circles, quadrilaterals, mensuration and advanced practice; supplementary depth', playlistWatch('rUI1bbCvk7E', geometryList), 'CAT-level supplementary')
    ]
  });
  const geometry = areas.Geometry.topics;
  geometry.find(t => t.key === 'Triangles & Similarity').video = video('Triangles 6 | Similarity Rules & Ratios', 'Rodha', 'Geometry course lesson · triangle similarity and ratios', playlistWatch('GAWnMfYzQKQ', geometryList), 'Triangles & similarity');
  geometry.find(t => t.key === 'Circles & Tangency').video = video('Circles 3 | Secants, Tangents & Chords', 'Rodha', 'Geometry course lesson · circle theorems, secants and tangents', playlistWatch('BAlO-DvSWic', geometryList), 'Circles & tangency');
  geometry.find(t => t.key === 'Quadrilaterals & Polygons').video = video('Quadrilaterals 3 | Trapezium & Area Questions', 'Rodha', 'Geometry course lesson · quadrilateral properties and area problems', playlistWatch('Dy4_ESXGjeY', geometryList), 'Quadrilaterals & polygons');
  geometry.find(t => t.key === 'Advanced Geometry').video = video('Advance Level Questions of Geometry 1', 'Rodha', 'Advanced geometry problem-solving session', playlistWatch('33L3-kimS8I', geometryList), 'Advanced geometry');
  geometry.find(t => t.key === 'Coordinate Geometry').video = video('Geometry Practice 3 | Coordinate Geometry & Medians', 'Rodha', 'Geometry course lesson · coordinate geometry practice', playlistWatch('NXlFmkHm0N0', geometryList), 'Coordinate geometry');
  geometry.find(t => t.key === '2D Mensuration').video = video('Quadrilaterals 3 | Trapezium & Area Questions', 'Rodha', 'Area-focused 2D geometry lesson · trapezium and quadrilateral problems', playlistWatch('Dy4_ESXGjeY', geometryList), '2D mensuration');
  geometry.find(t => t.key === '3D Mensuration').videos = [
    video('Mensuration 1 | Prisms, Pyramids & Spheres', 'Rodha', '3D mensuration · solids and volume/surface-area concepts', playlistWatch('HhtLt2JZKu4', geometryList), '3D mensuration'),
    video('Mensuration 2 | Cubes, Cuboids & Shortest Distance', 'Rodha', '3D mensuration · cubes, cuboids and spatial questions', playlistWatch('jQmPUysLjlg', geometryList), '3D mensuration')
  ];
  geometry.find(t => t.key === 'Trigonometry & Heights').videos = [
    video('Triangles 10 | Sine & Cosine Rules', 'Rodha', 'Geometry course lesson · sine rule and cosine rule', playlistWatch('c_Abx1YkGbE', geometryList), 'Trigonometry'),
    video('Heights & Distances and Trigonometry (CAT/CMAT/GRE/GMAT)', 'Career Launcher', 'Focused concept lesson · heights, distances and trigonometry', 'https://www.youtube.com/watch?v=UTbMIUnHH94', 'Heights & distances')
  ];

  Object.assign(areas['Number System'], {
    videoLabel: 'Complete Number System lesson series',
    video: video('IPMAT Number System Playlist | Quantitative Aptitude', 'iQuanta', '27-video IPMAT course · number types, divisibility, factors, remainders, factorials and HCF/LCM', playlistWatch('I79xtbZYuoA', numberList)),
    additionalVideos: [video('IPMAT Indore 2026 Number System Mega Marathon', 'iQuanta', 'Complete-area revision session · Number System concepts and questions', playlistWatch('8FbG4MT_pdU', numberList))]
  });
  const numbers = areas['Number System'].topics;
  numbers.find(t => t.key === 'Number System & Sets').video = video('IPMAT Number System 1 | Classification of Numbers', 'iQuanta', 'Foundations lesson · natural, whole, integer, rational and irrational numbers', playlistWatch('I79xtbZYuoA', numberList), 'Number System');
  numbers.find(t => t.key === 'Divisors & Primes').video = video('IPMAT Number System 9 | Factors of a Number', 'iQuanta', 'Topic lesson · factors, divisors and prime factorisation', playlistWatch('PF4CTxp51yc', numberList), 'Divisors & primes');
  numbers.find(t => t.key === 'Remainders & Cyclicity').videos = [
    video('IPMAT Number System 5 | Remainders', 'iQuanta', 'Topic lesson · remainders and modular reasoning', playlistWatch('ZRCOGtMqPhQ', numberList), 'Remainders'),
    video('IPMAT Number System 11 | Unit Digit and Cyclicity', 'iQuanta', 'Topic lesson · repeating cycles and unit digits', playlistWatch('3sU6OCs4N-8', numberList), 'Cyclicity')
  ];
  numbers.find(t => t.key === 'HCF & LCM').video = video('IPMAT Number System 14 | HCF and LCM', 'iQuanta', 'Topic lesson · highest common factor and least common multiple', playlistWatch('x8gE82_AdqQ', numberList), 'HCF & LCM');
  numbers.find(t => t.key === 'Advanced Number Theory').videos = [
    video('IPMAT Number System 6 | Euler Remainder Theorem', 'iQuanta', 'Advanced lesson · Euler theorem and modular arithmetic', playlistWatch('tuHvcqGxDJo', numberList), 'Advanced number theory'),
    video('IPMAT Number System 7 | Chinese Remainder Theorem', 'iQuanta', 'Advanced lesson · Chinese remainder theorem', playlistWatch('XJ_gkM4OWL8', numberList), 'Advanced number theory')
  ];
  numbers.find(t => t.key === 'Digits & Bases').videos = [
    video('IPMAT Number System 11 | Unit Digit and Cyclicity', 'iQuanta', 'Digit patterns and cyclicity', playlistWatch('3sU6OCs4N-8', numberList), 'Digits'),
    video('Base System | Quant Number System', 'MBA Wallah', 'Focused lesson · number bases and place value', 'https://www.youtube.com/watch?v=C1i-1Hb6Osk', 'Number bases')
  ];
  numbers.find(t => t.key === 'Set Counting').video = video('Overlapping Sets 1 | Quant Modern Maths', 'MBA Wallah', 'Topic lesson · two-set and three-set counting with Venn diagrams', playlistWatch('7UynLIXbgmM', modernList), 'Set counting');

  Object.assign(areas['Modern Maths'], {
    videoLabel: 'Mixed IPMAT Quant practice',
    video: video('IPMAT Indore Quantitative Aptitude | 250 Practice Questions', 'iQuanta', 'Mixed IPMAT Quant question bank; useful for applied practice, not a sequenced Modern Maths concept course', `https://www.youtube.com/playlist?list=${ipmatQuantPractice}`),
    additionalVideos: [
      video('Overlapping Sets 1 | Quant Modern Maths', 'MBA Wallah', 'Broader Modern Maths topic series with sets, statistics, P&C, progressions and probability; not IPMAT-specific', playlistWatch('7UynLIXbgmM', modernList), 'Broader Quant concepts'),
      video('Permutations, Combinations and Probability | Complete Quant Course', 'Rodha', '24-video CAT-level course · counting, arrangements, distributions, circular permutations and probability; supplementary depth', playlistWatch('8kvqSY1-W5Y', pcList), 'CAT-level supplementary')
    ]
  });
  const modern = areas['Modern Maths'].topics;
  modern.find(t => t.key === 'Permutations & Combinations').video = video('Permutations and Combinations 1 | Fundamental Principle of Counting', 'Rodha', 'Complete course begins with counting basics, then builds through arrangements and selections', playlistWatch('8kvqSY1-W5Y', pcList), 'Permutations & combinations');
  modern.find(t => t.key === 'Probability').video = video('Probability 1 | Basics, Coin Tosses and Odds', 'Rodha', 'Probability course lesson · fundamentals, coin tosses and odds', playlistWatch('b6hmLsjbA7E', pcList), 'Probability');
  modern.find(t => t.key === 'Statistics & Averages').video = video('Statistics | Meaning of Mean, Median and Mode', 'MBA Wallah', 'Topic lesson · core statistics and averages', playlistWatch('DAHZ_oiWrNI', modernList), 'Statistics & averages');
  modern.find(t => t.key === 'Matrices & Determinants').video = video('Matrices and Determinants Full Course | From Scratch', 'Matrices & Determinants lesson', 'Concept course · matrix operations, determinants and inverses', 'https://www.youtube.com/watch?v=rK0C6Kyizg0', 'Matrices & determinants');
  modern.find(t => t.key === 'Functions & Graphs').video = video('Functions & Graphs for CAT and IPMAT | Part 1', 'Aptitude360', 'Focused lesson · functions and graphs from basics to advanced', 'https://www.youtube.com/watch?v=QGpPNEY67Vc', 'Functions & graphs');
  modern.find(t => t.key === 'Advanced Modern Maths').videos = [
    video('Probability 2 | Graphical and Geometric Probability', 'Rodha', 'Advanced probability applications and problem-solving', playlistWatch('1KYf9l1wGTY', pcList), 'Advanced probability'),
    video('IPMAT Algebra | Binomial Theorem', 'iQuanta', 'Related advanced counting expansion and coefficient methods', playlistWatch('bibFrok4XZI', algebraList), 'Binomial theorem')
  ];
  modern.find(t => t.key === 'Multi-Topic Hybrid').videos = [
    video('Permutations and Combinations 19 | Different to Different Distribution', 'Rodha', 'Mixed counting applications · a useful bridge between counting and probability', playlistWatch('9iQKD66yQzY', pcList), 'Hybrid counting'),
    video('IPMAT Number System Mega Marathon | Complete Quant Revision', 'iQuanta', 'Broad Number System revision to pair with the mixed-topic practice in this lesson', playlistWatch('8FbG4MT_pdU', numberList), 'Number-theory crossover')
  ];

  // Add verified, question-led alternatives where a topic benefits from worked practice.
  // Counts are dated snapshots, not quality ratings; lesson scope is stated explicitly.
  const snapshot = 'Stats snapshot: 18 Dec 2026';
  const checked = (base, duration, views, likes, scope) => `${base} · ${duration} · ${views.toLocaleString('en-IN')} views / ${likes.toLocaleString('en-IN')} likes · ${scope} · ${snapshot}`;
  const addTopicVideo = (areaName, topicName, item) => {
    const topic = areas[areaName].topics.find(entry => entry.key === topicName);
    topic.videos = [...(topic.videos || (topic.video ? [topic.video] : [])), item];
  };

  addTopicVideo('Arithmetic', 'Percentages', video(
    'Percentages For IPMAT 2027 Exam Preparation | Percentage - 02 | IPMAT Exam Preparation | Quants',
    'IPMAT Wallah', checked('IPMAT-focused concepts + practice questions and PYQ trends', '1h 01m 15s', 2263, 43, 'exam-focused lesson, not a complete percentages course'),
    'https://www.youtube.com/watch?v=xey-CPgeYw0', 'Percentages · inverse and successive change'));
  addTopicVideo('Arithmetic', 'Time, Speed & Distance', video(
    'Speed, Distance & Time | IPMAT Crash Course Demo Lec 01 | Quants for IPMAT 2026',
    'IPMAT Wallah', checked('Exam-oriented concepts, shortcuts and ten timestamped questions', '1h 57m', 6394, 160, 'IPMAT-focused demo lesson with worked practice'),
    'https://www.youtube.com/watch?v=f8G4qAx88Yo', 'Speed, distance & time'));
  addTopicVideo('Algebra', 'Functions & Extrema', video(
    "IPMAT Indore PYQ's | QA | Topic-Wise (2019–25) | Algebra - Functions #ipmatprep #ipm #ipmat2026",
    'GOAT IPM', checked('Seven years of topic-wise IPMAT Indore function PYQs', '1h 02m 50s', 877, 35, 'PYQ walkthrough; not a fundamentals course'),
    'https://www.youtube.com/watch?v=EPPT3-Y7SHc', 'Functions · IPMAT Indore PYQs'));

  areas.Geometry.additionalVideos.push(video(
    'Geometry & Mensuration All PYQs for IPMAT 27 | Part 3 | IPMAT Indore + JIPMAT + Rohtak + Kozhikode',
    'RODHA - IPMAT', checked('19 timestamped previous-year questions with step-by-step explanations', '1h 10m 53s', 291, 10, 'multi-exam PYQ walkthrough; low engagement snapshot is context only'),
    'https://www.youtube.com/watch?v=W8MfqB-yKKI', 'Geometry & mensuration PYQs'));

  addTopicVideo('Number System', 'Divisors & Primes', video(
    'IPMAT Number System Playlist 10 | Factors Practice | IPMAT Quantitative Aptitude',
    'iQuanta', checked('Number types and factor-focused worked practice; includes rational/irrational, prime/composite and decimal-to-fraction questions', '58m 46s', 4259, 96, 'IPMAT-focused topic practice'),
    'https://www.youtube.com/watch?v=gPziDmV8qQg', 'Factors & number types'));

  addTopicVideo('Modern Maths', 'Permutations & Combinations', video(
    'Marathon on Permutations & Combinations Probability for CAT 2021 and IPMAT | Ronak Shah',
    'MBA Express by Unacademy', checked('Long-form concepts across permutations, combinations and probability', '5h 45m 25s', 1436, 77, 'older CAT/IPMAT multi-exam foundation; not IPMAT-specific PYQs'),
    'https://www.youtube.com/watch?v=PP0GPiGJ-tE', 'P&C + probability foundation'));
})();
