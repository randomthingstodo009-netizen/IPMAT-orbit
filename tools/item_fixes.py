"""Hand-curated repairs for individual items in the Orbit question bank.

Every entry was derived from the question's own passage or statement and then
checked numerically. Where the stored key disagreed with the derivation the key
is corrected; where the derived value was not among the options the options are
rebuilt around it; where the passage itself was unsatisfiable the passage is
replaced.

Fields
  passage      replacement passage (shared by a whole question set)
  prompt       replacement question text
  options      replacement option list
  answer       replacement MCQ index
  answerText   replacement short-answer value
  explanation  replacement worked solution, free of drafting artefacts

Verification harness: tools/check_fixes.py
"""

EXPL = "Key Concept: {concept}\nStep-by-Step Solution: {steps}\nShortcut: {shortcut}\nExam Trap: {trap}"

FIXES = {
    # ================================================================== #
    # roh2-lr-01..05 — the eight-executive seating passage is unsatisfiable
    # (at most six of its eight clues hold in any arrangement).  Replaced with
    # an all-face-the-centre puzzle with a unique solution; seats 1..8 clockwise
    # are P U T R Q V W S.
    # ================================================================== #
                        # ================================================================== #
    # roh3-lr-01..05 — the passage is sound and has a unique solution
    # (seats 1..8 clockwise: Q T P U S V R W) but several keys/options did not
    # match it.
    # ================================================================== #
                    
    # ================================================================== #
    # roh2-lr-11..15 — the eight-student row admts two layouts; the drafting
    # notes assumed the wrong one and two keys followed it.  One extra clue
    # ("I sits at one of the extreme ends") makes the row unique:
    #   I O K L N J H M  (left to right)
    # ================================================================== #
        # ================================================================== #
    # roh3-lr-11..15 — box-stack set.  The passage is sound and determines the
    # stack uniquely; three of the five explanations carried the author's
    # discarded attempt.  Stack, Box 1 (bottom) to 7: Orange, Purple, White,
    # Blue, Yellow, Green, Red.
    # ================================================================== #
                        # ================================================================== #
    # roh3-lr-06..10 — two facing rows, unique solution:
    #   Row 1 (facing south, positions 1-4 left to right): B D A C
    #   Row 2 (facing north, positions 1-4 left to right): F H E G
    #   Opposite pairs: B–F, D–H, A–E, C–G
    # ================================================================== #
    "roh3-lr-06": {
        "explanation": EXPL.format(
            concept="In two facing rows, position i of Row 1 faces position i of Row 2.",
            steps=(
                "A is opposite E and E is not at an end; H is immediately left of E; B is second to the right of A. "
                "Since A faces south, A's right is towards the lower position number, which forces A to position 3 and B to position 1. "
                "G is at an end and C is opposite G, so G is at position 4 and C at position 4 of Row 1. "
                "Row 1 is B, D, A, C and Row 2 is F, H, E, G. "
                "D is at position 2 of Row 1, so its opposite is H at position 2 of Row 2."
            ),
            shortcut="Settle the A–E pair, then use H (left of E) to orient Row 2 and B to orient Row 1.",
            trap="Mirroring Row 2 — people facing north have their right on the opposite side to people facing south.",
        ),
    },
    "roh3-lr-07": {
        "explanation": EXPL.format(
            concept="Opposite seats share a position number across the two rows.",
            steps=(
                "Row 1 is B, D, A, C and Row 2 is F, H, E, G. "
                "B is at position 1 of Row 1, so its opposite is position 1 of Row 2, which is F."
            ),
            shortcut="The four opposite pairs are B–F, D–H, A–E and C–G.",
            trap="Answering H, who is opposite D.",
        ),
    },
    "roh3-lr-08": {
        "explanation": EXPL.format(
            concept="The extreme ends of a row are its first and last positions.",
            steps="Row 1 is B, D, A, C from left to right, so the two ends hold B and C.",
            shortcut="Read the first and last entries of Row 1 only.",
            trap="Reading Row 2, whose ends hold F and G.",
        ),
    },
    "roh3-lr-09": {
        "explanation": EXPL.format(
            concept="For a person facing north, 'right' is towards the higher position number.",
            steps=(
                "Row 2 is F(1), H(2), E(3), G(4). F is at position 1 and faces north, "
                "so second to the right is position 1 + 2 = 3, which holds E."
            ),
            shortcut="1 + 2 = 3.",
            trap="Counting F itself as step one and stopping at H.",
        ),
    },
    "roh3-lr-10": {
        "explanation": EXPL.format(
            concept="For a person facing south, 'left' is towards the higher position number.",
            steps=(
                "Row 1 is B(1), D(2), A(3), C(4). A is at position 3 and faces south, "
                "so its left is towards position 4, which holds C."
            ),
            shortcut="3 + 1 = 4.",
            trap="Using the north-facing rule, which would give D.",
        ),
    },

    # ================================================================== #
    # iimb2-lr-04..05 — the deployment caselet admits three schedules while the
    # questions assume one.  Two extra clues make it unique:
    #   Week 1 Auth, 2 Billing, 3 Engine, 4 Frontend, 5 Cache, 6 Data
    # ================================================================== #
    "iimb2-lr-04": {
        "passage": (
            "Caselet: Six microservices—Auth, Billing, Cache, Data, Engine, and Frontend—are deployed "
            "across six consecutive weeks (Week 1 to Week 6), one service per week.\n"
            "• Auth must be deployed before both Data and Billing.\n"
            "• Cache must be deployed before Data.\n"
            "• Frontend is deployed exactly in Week 4.\n"
            "• Engine must be deployed immediately after Billing.\n"
            "• Data is deployed exactly in Week 6.\n"
            "• Cache is not deployed immediately after Auth.\n"
        ),
        "prompt": "Which service is deployed in Week 2?",
        "options": ["Billing", "Auth", "Cache", "Engine"],
        "answer": 0,
        "explanation": EXPL.format(
            concept="Pin the fixed weeks first, then place the rigid block where it can actually fit.",
            steps=(
                "Frontend is Week 4 and Data is Week 6. "
                "Billing and Engine must be consecutive, and Weeks 1–2, 2–3 and 3–5 are the only consecutive pairs left. "
                "Auth must precede Billing, so Billing cannot be Week 1; Engine cannot be Week 5 (Week 6 is Data) "
                "and cannot be Week 4 (Frontend). The only placement is Billing in Week 2 and Engine in Week 3. "
                "Auth then takes Week 1 and Cache Week 5, which respects Cache before Data and Cache not immediately after Auth."
            ),
            shortcut="Only the pair 2–3 is free and legal once Frontend(4) and Data(6) are fixed.",
            trap="Putting Billing in Week 5, which leaves Engine nowhere to go.",
        ),
    },
    "iimb2-lr-05": {
        "prompt": "How many valid deployment schedules satisfy all the conditions?",
        "options": ["1", "2", "3", "4"],
        "answer": 0,
        "explanation": EXPL.format(
            concept="Count only after every clue has been applied.",
            steps=(
                "Week 4 is Frontend and Week 6 is Data. "
                "Billing and Engine must be consecutive, and the only pair available is Weeks 2–3, so Billing is Week 2 and Engine Week 3. "
                "Auth must precede Billing, so Auth is Week 1; Cache is left for Week 5, which satisfies both remaining clues. "
                "The schedule Auth, Billing, Engine, Frontend, Cache, Data is the only one, so the count is 1."
            ),
            shortcut="Once the block is forced the last two services have a single legal order.",
            trap="Counting the two orderings of Auth and Cache as two schedules when only one obeys the clues.",
        ),
    },

    # ================================================================== #
    # iimb3-lr-05 — every link of the network is saturated at the maximum flow
    # of 27 Gbps, so "which link is NOT saturated" had no correct option.
    # ================================================================== #
    "iimb3-lr-05": {
        "prompt": "What is the maximum amount of data that can be routed from S to T?",
        "options": ["27 Gbps", "24 Gbps", "31 Gbps", "35 Gbps"],
        "answer": 0,
        "explanation": EXPL.format(
            concept="Maximum flow equals the capacity of the minimum cut separating source from sink.",
            steps=(
                "Cut {S} has capacity 15 + 12 = 27 Gbps. Cut {S, A, B} has capacity 10 + 5 + 4 + 8 = 27 Gbps. "
                "Cut {S, A, B, C, D} has capacity 14 + 13 = 27 Gbps, so every minimum cut is 27 Gbps. "
                "A matching routing exists: S→A 15 (10 to C, 5 to D) and S→B 12 (4 to C, 8 to D), "
                "so C→T carries 14 and D→T carries 13, satisfying both terminal links exactly."
            ),
            shortcut="The answer is min(total leaving S, total entering T) = min(27, 27).",
            trap="Answering 31 by adding the outbound links and ignoring the bottleneck into T.",
        ),
    },

    # ================================================================== #
    # iimb3-lr-15 — the original MATRIX→OCVPKA pair followed no single rule.
    # Rewritten with a clean +2 Caesar shift.
    # ================================================================== #
    "iimb3-lr-15": {
        "prompt": "In a certain code language, MATRIX is coded as OCVTKZ. How is VECTOR coded in the same language?",
        "options": ["XGEVQT", "XGDUQT", "XGEVQR", "XFGUQT"],
        "answer": 0,
        "explanation": EXPL.format(
            concept="Letter-shift coding moves every letter a fixed number of places along the alphabet.",
            steps=(
                "M(13)→O(15), A(1)→C(3), T(20)→V(22), R(18)→T(20), I(9)→K(11), X(24)→Z(26): "
                "every letter advances two places. "
                "Applying +2 to VECTOR: V(22)→X(24), E(5)→G(7), C(3)→E(5), T(20)→V(22), O(15)→Q(17), R(18)→T(20), "
                "which spells XGEVQT."
            ),
            shortcut="Check the first and last letters against the options — only XGEVQT matches both.",
            trap="Shifting the last letter one place short, which gives XGEVQR.",
        ),
    },

    # ================================================================== #
    # Caselet arithmetic: keys and options corrected against the passage.
    # ================================================================== #
    "iimb2-qa-05": {
        "explanation": EXPL.format(
            concept="Convert GWh to kWh, price both the old and the new mix, and subtract.",
            steps=(
                "Coal in Q3 is 160 GWh = 160 × 10⁶ kWh at ₹4.50, i.e. ₹720 million. "
                "The replacement is 80 GWh of solar at ₹2.50 (₹200 million) plus 80 GWh of wind at ₹3.00 (₹240 million), "
                "a total of ₹440 million. Savings = 720 − 440 = ₹280 million = ₹2.8 crore."
            ),
            shortcut="160 × 4.5 − 80 × 5.5 = 720 − 440 = 280 (in ₹ million).",
            trap="Reporting 280 as ₹28 crore by skipping the million-to-crore step.",
        ),
    },
    "iimb2-qa-06": {
        "answer": 2,
        "explanation": EXPL.format(
            concept="Trade volume is trades × average trade size, summed over asset classes.",
            steps=(
                "Equities 12,000 × $15,000 = $180M; Futures 8,000 × $40,000 = $320M; "
                "Options 5,000 × $8,000 = $40M; Forex 15,000 × $25,000 = $375M. "
                "Total = 180 + 320 + 40 + 375 = $915 million."
            ),
            shortcut="Work in millions throughout: 180 + 320 + 40 + 375.",
            trap="Using the fixed fees or the slippage percentages instead of the traded value.",
        ),
    },
    "iimb2-qa-07": {
        "explanation": EXPL.format(
            concept="Slippage cost = trade volume × slippage percentage.",
            steps=(
                "Equities: $180M × 0.0004 = $72,000. Futures: $320M × 0.0002 = $64,000. "
                "Options: $40M × 0.0008 = $32,000. Forex: $375M × 0.0001 = $37,500. "
                "The largest is Equities at $72,000 per day."
            ),
            shortcut="Compare volume × rate directly; Forex has the biggest volume but the smallest rate.",
            trap="Ranking by slippage percentage (Options is highest at 0.08%) instead of by cost.",
        ),
    },
    "iimb2-qa-09": {
        "options": ["28.5%", "31.4%", "32.0%", "38.2%"],
        "answer": 1,
        "explanation": EXPL.format(
            concept="Share of total = the class's fixed fees ÷ total fixed fees.",
            steps=(
                "Fixed fees per day: Equities 12,000 × $1.50 = $18,000; Futures 8,000 × $2.00 = $16,000; "
                "Options 5,000 × $1.00 = $5,000; Forex 15,000 × $0.80 = $12,000. Total = $51,000. "
                "Futures share = 16,000/51,000 = 31.37% ≈ 31.4%."
            ),
            shortcut="16/51 is a shade under one third, so the answer is just below 33%.",
            trap="Dividing by the equities figure ($18,000) rather than by the total.",
        ),
    },
    "iimb2-qa-11": {
        "answer": 1,
        "explanation": EXPL.format(
            concept="Total recoveries = sum of (cohort size × recovery rate) over all six cohorts.",
            steps=(
                "18–35: 300 × 90% = 270 and 100 × 70% = 70. "
                "36–55: 250 × 80% = 200 and 150 × 60% = 90. "
                "56–75: 150 × 70% = 105 and 250 × 48% = 120. "
                "Total = 270 + 70 + 200 + 90 + 105 + 120 = 855."
            ),
            shortcut="Every product is a whole number here, so add the six values in one pass.",
            trap="Applying a single blended recovery rate to all 1,200 patients.",
        ),
    },
    "iimb3-qa-04": {
        "options": ["81.5%", "83.5%", "84.1%", "87.2%"],
        "answer": 2,
        "explanation": EXPL.format(
            concept="A combined yield must be weighted by the wafers started at each node, not averaged.",
            steps=(
                "Q1 wafers started: 120 + 100 + 60 + 20 = 300 thousand. "
                "Defect-free: 120 × 0.92 = 110.4; 100 × 0.85 = 85; 60 × 0.75 = 45; 20 × 0.60 = 12, totalling 252.4 thousand. "
                "Overall yield = 252.4/300 = 84.13% ≈ 84.1%."
            ),
            shortcut="The 7nm node carries 40% of the volume, which pulls the result well above the simple average of 78%.",
            trap="Taking the arithmetic mean of 92%, 85%, 75% and 60%.",
        ),
    },
    "iimb3-qa-07": {
        "answer": 0,
        "explanation": EXPL.format(
            concept="GMV = sessions × click-through rate × conversion rate × average order value.",
            steps=(
                "Engine A: 2.5M sessions × 5.2% = 130,000 clicks. "
                "130,000 clicks × 14.5% = 18,850 orders. "
                "18,850 × ₹1,650 = ₹31,102,500 ≈ ₹3.11 crore."
            ),
            shortcut="Multiply the two rates first (0.052 × 0.145 = 0.00754), then apply to sessions × AOV.",
            trap="Applying the conversion rate to sessions instead of to clicks.",
        ),
    },
    "iimb3-qa-11": {
        "options": ["12.4%", "13.7%", "14.8%", "15.6%"],
        "answer": 1,
        "explanation": EXPL.format(
            concept="Portfolio return is the allocation-weighted average of the class returns.",
            steps=(
                "Year 1: 0.40 × 15% + 0.25 × 8% + 0.20 × 6% + 0.15 × 30% "
                "= 6.0 + 2.0 + 1.2 + 4.5 = 13.7%."
            ),
            shortcut="Convert each weight × return straight into percentage points and add.",
            trap="Picking the Year 2 returns, where public equities lost 10% and venture capital lost 25%.",
        ),
    },
    "iimb3-qa-15": {
        "options": ["13.25%", "17.2%", "19.5%", "21.0%"],
        "answer": 0,
        "explanation": EXPL.format(
            concept="Re-weight the Year 3 returns with the proposed allocation.",
            steps=(
                "Public equities 50% at +20% = +10.0; private debt 25% at +9% = +2.25; "
                "real estate 20% at −5% = −1.0; venture capital 5% at +40% = +2.0. "
                "Weighted return = 10.0 + 2.25 − 1.0 + 2.0 = 13.25%."
            ),
            shortcut="Only two weights moved, so compare those two contributions and add them to the unchanged ones.",
            trap="Leaving the original 15% in venture capital instead of the reduced 5%.",
        ),
    },

    # ================================================================== #
    # Arithmetic and algebra items whose keys or options were wrong.
    # ================================================================== #
    "ind2-mcq-02": {
        "options": ["1.2", "1.5", "1.8", "2.4"],
        "answer": 1,
        "explanation": EXPL.format(
            concept="Swap x with 1/x to get a second equation, then solve the pair for f.",
            steps=(
                "Given 2f(x) + 3f(1/x) = 5x + 4/x. Replacing x by 1/x gives 3f(x) + 2f(1/x) = 5/x + 4x. "
                "Multiply the first by 3 and the second by 2, then subtract: "
                "5f(1/x) = 15x + 12/x − (10/x + 8x) = 7x + 2/x, so f(1/x) = (7x + 2/x)/5. "
                "Write y = 1/x, so x = 1/y and f(y) = (7/y + 2y)/5. "
                "At y = 2: f(2) = (3.5 + 4)/5 = 7.5/5 = 1.5."
            ),
            shortcut="Once one of the two unknowns is isolated the other follows by changing variables.",
            trap="Substituting x = 2 into the original equation and treating f(1/2) as zero.",
        ),
    },
    "ind2-mcq-03": {
        "options": ["4", "6", "7", "10"],
        "answer": 2,
        "explanation": EXPL.format(
            concept="Turn the logarithm inequality into a modulus inequality, then count integer squares.",
            steps=(
                "log₂|x² − 7| ≤ 3 means 0 < |x² − 7| ≤ 8, i.e. −8 ≤ x² − 7 ≤ 8 with x² ≠ 7, "
                "so −1 ≤ x² ≤ 15 and x² ≠ 7. Since x² ≥ 0 this is 0 ≤ x² ≤ 15, x² ≠ 7. "
                "Integer squares in range are 0, 1, 4, 9 — none of them equals 7, so the base condition holds. "
                "x² = 0 gives x = 0 (one value); x² = 1, 4, 9 each give two integers, so 1 + 2 + 2 + 2 = 7."
            ),
            shortcut="Count x² values, not x values: 4 squares, one of which is 0.",
            trap="Forgetting that x = 0 is a single solution while every other square contributes two.",
        ),
    },
    "ind2-mcq-05": {
        "prompt": (
            "Let A be a 2×2 matrix satisfying A² − 4A + 3I = O, where O is the zero matrix and I is the identity "
            "matrix. If A⁵ = pA + qI for scalar constants p and q, what is the value of p?"
        ),
        "answer": 1,
        "explanation": EXPL.format(
            concept="Reduce the high power of A using the relation A² = 4A − 3I, and write the result as pA + qI.",
            steps=(
                "A² = 4A − 3I. "
                "A³ = 4A² − 3A = 4(4A − 3I) − 3A = 13A − 12I. "
                "A⁴ = 13A² − 12A = 13(4A − 3I) − 12A = 40A − 39I. "
                "A⁵ = 40A² − 39A = 40(4A − 3I) − 39A = 121A − 120I. "
                "Matching coefficients gives p = 121 and q = −120."
            ),
            shortcut="The coefficients 1, 4, 13, 40, 121 follow aₙ₊₁ = 4aₙ − 3aₙ₋₁.",
            trap="Reading the answer as p + q = 1, which is a different question.",
        ),
    },
    "ind2-mcq-06": {
        "answer": 1,
        "explanation": EXPL.format(
            concept="Count non-negative solutions with stars and bars, then subtract the cases that break the cap.",
            steps=(
                "Give each student one book, then let yᵢ = xᵢ − 1, so y₁ + y₂ + y₃ = 7 with 0 ≤ yᵢ ≤ 4. "
                "Unrestricted solutions: C(9, 2) = 36. "
                "If one yᵢ ≥ 5 the remaining sum is 2, giving C(4, 2) = 6 solutions, and there are 3 choices of variable, "
                "so subtract 18. Two variables cannot both exceed 4 because 5 + 5 > 7. "
                "Answer = 36 − 18 = 18."
            ),
            shortcut="C(9,2) − 3·C(4,2) = 36 − 18.",
            trap="Forgetting that only one student can exceed the cap, and subtracting 3 × 6 twice.",
        ),
    },
    "ind2-mcq-08": {
        "options": ["7.2 hours", "8.0 hours", "9.2 hours", "10.29 hours"],
        "answer": 3,
        "explanation": EXPL.format(
            concept="Add filling rates and subtract the emptying rate, working in tank-per-hour.",
            steps=(
                "A fills at 1/12 per hour, B at 1/18, and C empties at 1/24 per hour. "
                "Net rate = 1/12 + 1/18 − 1/24 = 6/72 + 4/72 − 3/72 = 7/72 per hour. "
                "Time = 72/7 hours ≈ 10.29 hours."
            ),
            shortcut="The LCM of 12, 18 and 24 is 72, so the rates become 6/72, 4/72 and 3/72.",
            trap="Adding the emptying pipe's rate instead of subtracting it, which gives 72/13 ≈ 5.5 hours.",
        ),
    },
    "ind-mcq-14": {
        "options": ["21,600", "25,200", "37,800", "75,600"],
        "answer": 2,
        "explanation": EXPL.format(
            concept="Place the consonants first, then choose gaps so no two vowels are adjacent.",
            steps=(
                "MANAGEMENT has six consonants (M, M, N, N, G, T) and four vowels (A, A, E, E). "
                "The consonants arrange in 6!/(2!·2!) = 180 ways and open seven gaps. "
                "Choose four of those gaps for the vowels — C(7,4) = 35 — and arrange A, A, E, E within them in 4!/(2!·2!) = 6 ways. "
                "Total = 180 × 35 × 6 = 37,800."
            ),
            shortcut="180 × 35 = 6,300 and 6,300 × 6 = 37,800.",
            trap="Treating the repeated letters as distinct, which inflates the count by 2!·2!·2!·2!.",
        ),
    },
    "ind3-qa-02": {
        "explanation": EXPL.format(
            concept="Swap x with 1 − x to obtain a second equation in the same two unknowns.",
            steps=(
                "Given 3f(x) + 2f(1 − x) = 10x + 5. Replacing x with 1 − x gives 3f(1 − x) + 2f(x) = 10(1 − x) + 5 = 15 − 10x. "
                "Multiply the first by 3: 9f(x) + 6f(1 − x) = 30x + 15. "
                "Multiply the second by 2: 4f(x) + 6f(1 − x) = 30 − 20x. "
                "Subtracting gives 5f(x) = 50x − 15, so f(x) = 10x − 3 and f(4) = 40 − 3 = 37."
            ),
            shortcut="The elimination coefficient 3² − 2² = 5 is the divisor, exactly as with swapped-variable function equations.",
            trap="Solving only for f(1 − x) and evaluating it at the wrong point.",
        ),
    },
    "ind3-qa-04": {
        "explanation": EXPL.format(
            concept="Take the cost price as 100 and track revenue share by share.",
            steps=(
                "With cost price 100 the marked price is 140. "
                "60% of goods sell at 140 → 84; 25% sell at 140 × 0.80 = 112 → 28; "
                "the remaining 15% sell at 140 × 0.50 = 70 → 10.5. "
                "Total revenue = 84 + 28 + 10.5 = 122.5 on a cost of 100, a profit of 22.5%."
            ),
            shortcut="Weight the three realised prices by 0.60, 0.25 and 0.15 and compare with 100.",
            trap="Ignoring the 15% remainder, which quietly changes the weights so they no longer sum to 1.",
        ),
    },
    "ind3-qa-06": {
        "explanation": EXPL.format(
            concept="Both roots real and both below 3 needs three conditions: discriminant ≥ 0, axis below 3, and f(3) > 0.",
            steps=(
                "Discriminant: 4k² − 4(k² + k − 5) ≥ 0 ⇒ −4k + 20 ≥ 0 ⇒ k ≤ 5. "
                "Axis: the roots average to k, so k < 3. "
                "Value at the boundary: f(3) = 9 − 6k + k² + k − 5 = k² − 5k + 4 > 0 ⇒ (k − 1)(k − 4) > 0 ⇒ k < 1 or k > 4. "
                "Intersecting k ≤ 5, k < 3 and (k < 1 or k > 4) leaves k < 1. "
                "Check k = 0: x² − 5 = 0 gives roots ±√5 ≈ ±2.24, both below 3. "
                "Check k = 2: f(3) = −2 < 0, so one root exceeds 3."
            ),
            shortcut="f(3) > 0 together with k < 3 is the decisive pair; the discriminant is a harmless upper bound of 5.",
            trap="Keeping k ≤ 5 from the discriminant and dropping the f(3) > 0 condition.",
        ),
    },
    "ind3-qa-08": {
        "explanation": EXPL.format(
            concept="The area of the parallelogram on a and b is |a × b|.",
            steps=(
                "a = (2, 1, −2) and b = (1, 3, 4). "
                "a × b = (1·4 − (−2)·3, (−2)·1 − 2·4, 2·3 − 1·1) = (4 + 6, −2 − 8, 6 − 1) = (10, −10, 5). "
                "|a × b| = √(100 + 100 + 25) = √225 = 15."
            ),
            shortcut="Check the middle component's sign carefully; a slip there gives 15 only by luck, and the magnitude here is a clean square.",
            trap="Using a · b = 2 + 3 − 8 = −3, which gives an area of 3 and appears in no option.",
        ),
    },
    "ind3-qa-12": {
        "explanation": EXPL.format(
            concept="A modulus inequality splits into a double inequality with the same direction.",
            steps=(
                "|2x − 5| ≤ 9 means −9 ≤ 2x − 5 ≤ 9. "
                "Adding 5: −4 ≤ 2x ≤ 14. Dividing by 2: −2 ≤ x ≤ 7. "
                "The integers are −2, −1, 0, 1, 2, 3, 4, 5, 6, 7, which is 10 values."
            ),
            shortcut="Count = 7 − (−2) + 1 = 10.",
            trap="Forgetting to divide the outer limits by 2 as well, which gives the endpoints −9 and 9.",
        ),
    },
    "ind3-qa-21": {
        "explanation": EXPL.format(
            concept="Express both sums in terms of a and r, then eliminate a.",
            steps=(
                "Sum to infinity: a/(1 − r) = 16, so a = 16(1 − r). "
                "Sum of squares: a²/(1 − r²) = 96. "
                "Substituting: 256(1 − r)² / ((1 − r)(1 + r)) = 96 ⇒ 256(1 − r)/(1 + r) = 96. "
                "256 − 256r = 96 + 96r ⇒ 160 = 352r ⇒ r = 5/11."
            ),
            shortcut="Divide the square-sum by the square of the sum: (a²/(1 − r²)) ÷ (a/(1 − r))² = (1 − r)/(1 + r) = 96/256 = 3/8.",
            trap="Using 1 − r² as (1 − r)², which cancels incorrectly and loses a factor of (1 + r).",
        ),
    },
    "ind3-qa-26": {
        "answer": 2,
        "explanation": EXPL.format(
            concept="Total assembly time = Σ (units × assembly hours per unit).",
            steps=(
                "Alpha 40 × 3 = 120; Beta 30 × 4 = 120; Gamma 20 × 5 = 100. "
                "Total = 120 + 120 + 100 = 340 hours."
            ),
            shortcut="Two of the three products are equal (120), so the sum is 240 + 100.",
            trap="Multiplying the 90 total units by a single average time, which no stage of the caselet supports.",
        ),
    },
    "ind3-qa-27": {
        "explanation": EXPL.format(
            concept="Model the 2 : 1 ratio as 2k Alpha and k Beta, then find the tightest capacity bound.",
            steps=(
                "Assembly: 3(2k) + 4(k) = 10k ≤ 600 ⇒ k ≤ 60. "
                "Testing: 2(2k) + 3(k) = 7k ≤ 360 ⇒ k ≤ 51.43. "
                "Packaging: 1(2k) + 1(k) = 3k ≤ 180 ⇒ k ≤ 60. "
                "The binding constraint is Testing, so the largest integer k is 51 Beta units."
            ),
            shortcut="Only testing is tight; check it first and the other two are automatically satisfied.",
            trap="Rounding 51.43 up to 52, which overruns the testing capacity.",
        ),
    },
    "roh2-qa-02": {
        "options": ["13.5 days", "13.67 days", "14 days", "13.25 days"],
        "answer": 1,
        "explanation": EXPL.format(
            concept="With alternate-day work, count whole two-day cycles first and finish the remainder separately.",
            steps=(
                "Work in units of 48: A does 4 per day, B does 3 per day, so a two-day cycle delivers 7 units. "
                "Six cycles deliver 42 units in 12 days, leaving 6 units. "
                "Day 13 is A's turn and adds 4, leaving 2. "
                "B needs 2/3 of a day to add the last 2 units at 3 per day. "
                "Total = 12 + 1 + 2/3 = 13.67 days."
            ),
            shortcut="6 cycles = 42 units; the remainder is 6, which A and B clear in 1 + 2/3 days.",
            trap="Giving the final fraction to A (who would need half a day) instead of to whoever's turn it actually is.",
        ),
    },

    # ================================================================== #
    # ind-mcq-02: the upper limit of the inequality is mis-typeset and does not
    # produce the keyed value; restated so the bound is explicit.
    # ================================================================== #
    "ind-mcq-02": {
        "prompt": (
            "The complete set of real values of x satisfying 2 ≤ x and log₃x < 4 is: "
            "(equivalently, log₂₇8 ≤ log₃x < 4)"
        ),
        "explanation": EXPL.format(
            concept="Convert each log to the same base 3, then read the resulting range of x.",
            steps=(
                "log₂₇8 = ln 8 / ln 27 = 3ln2 / 3ln3 = ln2/ln3 = log₃2, so the left condition is log₃x ≥ log₃2, i.e. x ≥ 2. "
                "The right condition log₃x < 4 means x < 3⁴ = 81. "
                "The logarithm requires x > 0, which x ≥ 2 already covers. "
                "The set is therefore [2, 81)."
            ),
            shortcut="log₃x < 4 ⇔ x < 81, and log₂₇8 = log₃2 ⇔ x ≥ 2.",
            trap="Closing the upper end, which gives [2, 81] and includes a value where the inequality is strict.",
        ),
    },

    # ================================================================== #
    # arith2-mcq-12 and the remaining short-answer items: keys verified, only
    # the drafting notes needed removing.
    # ================================================================== #
    "arith2-mcq-12": {
        "explanation": EXPL.format(
            concept="Three runners coincide when every pairwise lap count is a whole number of laps.",
            steps=(
                "P and Q run the same way, so Q gains on P at 10 − 6 = 4 m/s: they meet every 1200/4 = 300 s. "
                "P and R run opposite ways, closing at 6 + 4 = 10 m/s: they meet every 1200/10 = 120 s. "
                "All three are together at the start again when P has covered whole laps (t multiple of 1200/6 = 200 s), "
                "Q likewise (1200/10 = 120 s) and R likewise (1200/4 = 300 s). "
                "LCM(200, 120, 300) = 600 s, so they coincide again after 600 seconds."
            ),
            shortcut="Take the LCM of each runner's lap time: 200 s, 120 s and 300 s share 600.",
            trap="Taking LCM(120, 300) = 600 by only comparing two of the three runners, which happens to be right here but fails in general.",
        ),
    },
    "ind2-sa-01": {
        "explanation": EXPL.format(
            concept="Clear the fractions and complete the product to use the divisor-counting trick.",
            steps=(
                "36(x + y) = xy rearranges to xy − 36x − 36y = 0. Adding 36² gives (x − 36)(y − 36) = 1296. "
                "Since 1296 = 2⁴·3⁴, it has (4 + 1)(4 + 1) = 25 divisors. "
                "Positive x and y force x > 36 and y > 36, so each divisor d of 1296 gives the pair x = 36 + d, y = 36 + 1296/d. "
                "The condition x ≤ y keeps one member of each divisor pair; as 1296 is a perfect square the pairs number (25 + 1)/2 = 13."
            ),
            shortcut="Number of solutions to 1/x + 1/y = 1/n with x ≤ y is ⌈d(n²)/2⌉.",
            trap="Counting all 25 divisors, which double-counts each (x, y) with its mirror image.",
        ),
    },
    "ind2-sa-02": {
        "explanation": EXPL.format(
            concept="Use the symmetric power identity for the sum of cubes of the roots.",
            steps=(
                "For x³ − 3x² − 4x + 2: α + β + γ = 3, αβ + βγ + γα = −4 and αβγ = −2. "
                "α³ + β³ + γ³ = (α + β + γ)³ − 3(α + β + γ)(αβ + βγ + γα) + 3αβγ "
                "= 27 − 3(3)(−4) + 3(−2) = 27 + 36 − 6 = 57."
            ),
            shortcut="Write the three Vieta values down first; the identity then needs no expansion.",
            trap="Sign errors on the middle term — the product (sum)(sum of pairs) is negative, so it adds.",
        ),
    },
    "ind2-sa-04": {
        "explanation": EXPL.format(
            concept="Use the telescoping identity k·k! = (k + 1)! − k!.",
            steps=(
                "Σ k·k! from k = 1 to 50 telescopes to 51! − 1. "
                "51! contains far more factors of 2 and 5 than needed for 100, so 51! ≡ 0 (mod 100). "
                "The remainder is therefore 0 − 1 ≡ 99 (mod 100)."
            ),
            shortcut="A single application of k·k! = (k + 1)! − k! collapses the whole sum.",
            trap="Reporting 0, forgetting that 51! − 1 leaves a remainder of 99, not 100.",
        ),
    },
    "ind2-sa-06": {
        "explanation": EXPL.format(
            concept="Reduce the exponent modulo the order of 3 modulo 100.",
            steps=(
                "φ(100) = 40, and the order of 3 modulo 100 is 20 because 3²⁰ = (3⁴)⁵ = 81⁵ = (80 + 1)⁵ ≡ 1 (mod 100). "
                "2026 = 20 × 101 + 6, so 3²⁰²⁶ ≡ 3⁶ (mod 100). "
                "3⁶ = 729 ≡ 29 (mod 100)."
            ),
            shortcut="Compute successive squares: 3² = 9, 3⁴ = 81 ≡ −19, then 3⁶ = 81 × 9 = 729 → 29.",
            trap="Reducing the exponent modulo 40 and still arriving at 29, which hides the fact that the true order is 20.",
        ),
    },
    "ind2-sa-12": {
        "explanation": EXPL.format(
            concept="Factor the difference of cubes and supply each factor from the given symmetric data.",
            steps=(
                "(x − y)² = x² + y² − 2xy = 25 − 24 = 1, so |x − y| = 1. "
                "|x³ − y³| = |x − y|·(x² + xy + y²) = 1 × (25 + 12) = 37."
            ),
            shortcut="Only |x − y| and x² + xy + y² are needed — both come straight from the givens.",
            trap="Computing (x + y)² and then using |x + y| in the factorisation, which does not appear there.",
        ),
    },
    "ind2-sa-13": {
        "explanation": EXPL.format(
            concept="The remainder modulo x² + 1 is P(i) written as ai + b.",
            steps=(
                "i²⁰²⁶ = (i²)¹⁰¹³ = (−1)¹⁰¹³ = −1. "
                "i¹⁰¹³ = (i⁴)²⁵³ · i = i. "
                "P(i) = (−1) − 3(i) + 5 = 4 − 3i, so b = 4 and a = −3, giving a + b = 1."
            ),
            shortcut="Reduce the two exponents modulo 4 before doing anything else.",
            trap="Reporting a − b or |a| + b; read the question as a + b, which is 1.",
        ),
    },
    "ind-mcq-16": {
        "explanation": EXPL.format(
            concept="After deleting squares, the n-th term satisfies n = k − ⌊√k⌋.",
            steps=(
                "Terms up to k number k, of which ⌊√k⌋ are squares, so the position of k in the reduced sequence is k − ⌊√k⌋. "
                "Setting this equal to 2026 with ⌊√k⌋ = 45 gives k = 2071. "
                "Since 45² = 2025 < 2071 < 2116 = 46², ⌊√2071⌋ = 45 as required."
            ),
            shortcut="Add the square count straight onto the index: 2026 + 45 = 2071.",
            trap="Using ⌊√2026⌋ = 45 but forgetting to re-check the new k, which is what makes the answer land here.",
        ),
    },
    "roh3-lr-30": {
        "explanation": EXPL.format(
            concept="Read each coded expression as a chain of relationships and check the one the question asks for.",
            steps=(
                "'A # B' means A is the daughter of B, so the left-hand name is the child and the right-hand "
                "name is the parent. We want P to be the grandmother of S, i.e. a chain of two mother-links ending at P. "
                "'S # R # P' reads: S is the daughter of R, and R is the daughter of P. "
                "That makes P the mother of R and the grandmother of S. "
                "The other options either put P at the wrong end ('P # R # S' makes P the child of R) "
                "or use @ ('S @ R # P', 'S # R @ P'), which puts a brother in the chain and breaks the "
                "grandmother relationship."
            ),
            shortcut="Grandmother needs two '#' links in a row, with P on the right: S # R # P.",
            trap="Picking 'P # R # S', which has the right shape but points the relationship the wrong way.",
        ),
    },

    # ================================================================== #
    # varc-hs16..30 — the fifteen verbal items in the Rohtak paper were
    # verbatim copies of items already used in the JIPMAT, Indore, IIMB and
    # DBE papers (same stem, same options), so that paper partly re-ran
    # questions the student had already seen. Each is replaced with fresh
    # content in the same skill area.
    # ================================================================== #
    "varc-hs16": {
        "topic": 'Sentence Completion',
        "prompt": 'Although the reform was _____ in scope, its _____ effects were felt by every household in the district.',
        "options": [
            'narrow; negligible',
            'narrow; far-reaching',
            'sweeping; invisible',
            'temporary; improbable',
        ],
        "answer": 1,
        "explanation": EXPL.format(
            concept="A concessive 'although' clause sets the two halves against each other, so the two blanks must pull in opposite directions.",
            steps="'Although' signals contrast: the reform is limited in one respect but large in its results. 'Narrow; far-reaching' is the only pair that contrasts a restricted scope with consequences that reach every household. 'Narrow; negligible' agrees with itself and contradicts the second half of the sentence, while 'sweeping' and 'temporary' destroy the contrast.",
            shortcut='Find the connector first: although / but / despite means the blanks must be opposites.',
            trap="Choosing a pair that means the same thing — 'although' never allows that.",
        ),
    },

    "varc-hs17": {
        "topic": 'Error Spotting',
        "prompt": 'Identify the grammatically incorrect sentence.',
        "options": [
            'Had the committee met earlier, the delay would have been avoided.',
            'If the committee would have met earlier, the delay would have been avoided.',
            'Were the committee to meet earlier, the delay could be avoided.',
            'Should the committee meet earlier, the delay may be avoided.',
        ],
        "answer": 1,
        "explanation": EXPL.format(
            concept="In a counterfactual conditional the unreal clause takes the past perfect ('had met'); 'would have' belongs in the main clause only.",
            steps="'Had the committee met…', 'Were the committee to meet…' and 'Should the committee meet…' are all standard inverted conditionals. 'If the committee would have met earlier' puts 'would have' inside the if-clause, which is the classic error; the correct form is 'If the committee had met earlier, the delay would have been avoided.'",
            shortcut="Never let 'would have' follow 'if' — the if-clause takes 'had'.",
            trap='Being distracted by the inverted forms, which are correct even though they look unusual.',
        ),
    },

    "varc-hs18": {
        "topic": 'Error Spotting',
        "prompt": 'Identify the grammatically incorrect sentence.',
        "options": [
            'The report, along with its appendices, has been circulated.',
            'Either the assistants or the manager are expected to attend.',
            'The number of complaints has fallen sharply this quarter.',
            'A number of complaints have been received this quarter.',
        ],
        "answer": 1,
        "explanation": EXPL.format(
            concept="With 'either … or' the verb agrees with the subject nearer to it.",
            steps="In 'Either the assistants or the manager are expected to attend' the nearer subject is the singular 'manager', so the verb must be 'is', not 'are'. The other three are correct: 'along with its appendices' does not change the number of 'the report', 'the number' is singular, and 'a number of' takes a plural verb.",
            shortcut='Either/or and neither/nor: look at the noun immediately before the verb.',
            trap='Agreeing with the first noun instead of the nearer one.',
        ),
    },

    "varc-hs19": {
        "topic": 'Error Spotting',
        "prompt": 'Identify the grammatically incorrect sentence.',
        "options": [
            'The cure that has proved effective is being tested further.',
            'The cure, which has proved effective, is being tested further.',
            'A cure that has proved effective is being tested further.',
            'The cure proved effective has been tested further.',
        ],
        "answer": 3,
        "explanation": EXPL.format(
            concept="A relative clause needs a relative pronoun ('that' / 'which') or a pair of commas; a bare participle between noun and verb breaks the sentence.",
            steps="'The cure proved effective has been tested further' puts two predicates back to back with no connector. It needs 'that' or 'which' ('The cure that proved effective…') or commas ('The cure, proved effective, …'). The other three options all supply a proper relative clause.",
            shortcut='Two verbs following one noun with no that/which/whom between them means the sentence is broken.',
            trap='Reading straight past the missing relative pronoun because the meaning is still clear.',
        ),
    },

    "varc-hs20": {
        "topic": 'Sentence Correction',
        "prompt": 'Choose the best version.',
        "options": [
            'No sooner had the bell rung than the students rushed out.',
            'No sooner the bell had rung than the students rushed out.',
            'No sooner had the bell rung when the students rushed out.',
            'No sooner the bell rang than the students rushed out.',
        ],
        "answer": 0,
        "explanation": EXPL.format(
            concept="'No sooner' opening a clause forces inversion (auxiliary before subject) and pairs with 'than', not 'when'.",
            steps="The frame is 'No sooner + had + subject + past participle … than …'. Only 'No sooner had the bell rung than the students rushed out' follows it. Option 2 has no inversion, option 3 uses 'when', and option 4 has neither inversion nor the past perfect.",
            shortcut='No sooner … than, and always invert: no sooner had he left than…',
            trap="Accepting 'when' with 'no sooner'; 'when' belongs with 'hardly' and 'scarcely'.",
        ),
    },

    "varc-hs21": {
        "topic": 'Sentence Correction',
        "prompt": 'Choose the best version.',
        "options": [
            'Neither of the proposals were accepted by the board.',
            'Neither of the proposals was accepted by the board.',
            'Neither of the proposals are accepted by the board.',
            'Neither of the proposal was accepted by the board.',
        ],
        "answer": 1,
        "explanation": EXPL.format(
            concept="'Neither of' is singular, so it takes a singular verb — but the noun after 'of' stays plural.",
            steps="The subject is 'neither', which is singular, so the verb is 'was'; the noun after 'of' remains plural ('proposals'). That gives 'Neither of the proposals was accepted by the board.' Options 1 and 3 use plural verbs, and option 4 makes the noun singular.",
            shortcut='Neither / either / each of + plural noun + singular verb.',
            trap="Letting the plural 'proposals' drag the verb into the plural.",
        ),
    },

    "varc-hs22": {
        "topic": 'Sentence Correction',
        "prompt": 'Choose the best version.',
        "options": [
            'It is essential that he is present at the hearing.',
            'It is essential that he be present at the hearing.',
            'It is essential that he was present at the hearing.',
            'It is essential that he will be present at the hearing.',
        ],
        "answer": 1,
        "explanation": EXPL.format(
            concept="After expressions of necessity or demand ('essential that', 'insist that', 'demand that') formal English uses the subjunctive — the base form of the verb.",
            steps="'It is essential that' triggers the mandative subjunctive, so the verb is 'be' rather than 'is', 'was' or 'will be': 'It is essential that he be present at the hearing.'",
            shortcut='Essential / necessary / vital / insist that + subject + base verb.',
            trap="Writing 'is' because the sentence talks about the present; the subjunctive ignores tense here.",
        ),
    },

    "varc-hs23": {
        "topic": 'Vocabulary',
        "prompt": 'Choose the word closest in meaning to ‘impecunious’.',
        "options": [
            'extremely wealthy',
            'having little or no money',
            'always punctual',
            'careful with detail',
        ],
        "answer": 1,
        "explanation": EXPL.format(
            concept="'Impecunious' joins Latin 'pecunia' (money) with the negative prefix 'im-', so it means short of money.",
            steps='Im- (not) + pecunious (having money) = having little or no money. It describes someone habitually short of funds, not merely thrifty or unlucky for a week.',
            shortcut="Link the root: 'pecunia' = money, so impecunious = penniless.",
            trap="Confusing it with 'peculiar', or reading 'im-' as emphasis rather than negation.",
        ),
    },

    "varc-hs24": {
        "topic": 'Vocabulary',
        "prompt": 'Choose the word closest in meaning to ‘vociferous’.',
        "options": [
            'insisting loudly and forcefully',
            'speaking in a whisper',
            'refusing to speak at all',
            'writing with great precision',
        ],
        "answer": 0,
        "explanation": EXPL.format(
            concept="'Vociferous' joins 'vox/vocis' (voice) with 'ferre' (to carry) — carrying one's voice, i.e. loud and insistent in stating a view.",
            steps='A vociferous protest is one voiced loudly and repeatedly. The word says nothing about whether the protest is right, only that it is loud and insistent.',
            shortcut='Voci- = voice, so vociferous = voice-carrying = loudly insistent.',
            trap="Reading it as 'truthful' or as 'argumentative' rather than simply loud and insistent.",
        ),
    },

    "varc-hs25": {
        "topic": 'Vocabulary',
        "prompt": 'Choose the word closest in meaning to ‘assiduous’.',
        "options": [
            'showing great care and persistence',
            'acting on sudden impulse',
            'lacking any fixed plan',
            'working only when supervised',
        ],
        "answer": 0,
        "explanation": EXPL.format(
            concept="'Assiduous' means showing constant, attentive effort — the opposite of careless or sporadic.",
            steps='An assiduous researcher reads every source and checks every figure. The defining idea is steady, painstaking attention rather than brilliance or speed.',
            shortcut='Assiduous = stays at the desk until the job is done properly.',
            trap="Mistaking it for 'arduous', which describes how hard the work is rather than how diligent the worker is.",
        ),
    },

    "varc-hs26": {
        "topic": 'Vocabulary',
        "prompt": 'Choose the word closest in meaning to ‘eschew’.',
        "options": [
            'deliberately avoid or abstain from',
            'eagerly welcome',
            'carefully imitate',
            'publicly announce',
        ],
        "answer": 0,
        "explanation": EXPL.format(
            concept="'Eschew' means to keep away from something deliberately, usually on principle.",
            steps='A judge who eschews publicity declines interviews and avoids cameras — not from shyness but by choice. The word implies a principled decision to abstain.',
            shortcut='Eschew = shun on principle.',
            trap="Confusing it with 'ensue' or 'chew', which pull the meaning towards following or consuming.",
        ),
    },

    "varc-hs27": {
        "topic": 'Idioms',
        "prompt": 'What does ‘to swallow a bitter pill’ mean?',
        "options": [
            'to accept an unpleasant fact or situation that cannot be changed',
            'to take medicine without water',
            'to speak without thinking',
            'to enjoy an unexpected reward',
        ],
        "answer": 0,
        "explanation": EXPL.format(
            concept='A bitter pill is medicine that has to be taken despite its taste; the idiom transfers that idea to an unwelcome truth or setback.',
            steps='When a company swallows a bitter pill it accepts a loss, a demotion or a public admission of error because there is no alternative. The emphasis falls on reluctant acceptance, not on the unpleasantness itself.',
            shortcut='Bitter pill = unpleasant but unavoidable, so you swallow it anyway.',
            trap='Choosing an option about real medicine, which keeps the literal image and loses the meaning.',
        ),
    },

    "varc-hs28": {
        "topic": 'Tone',
        "prompt": "An editorial describes a rival's forecast as ‘an ambitious reading of the spreadsheet’. The tone is",
        "options": [
            'sceptical and mildly mocking',
            'warmly approving',
            'purely statistical',
            'openly furious',
        ],
        "answer": 0,
        "explanation": EXPL.format(
            concept='Tone comes from the evaluative words a writer chooses, especially when a compliment is applied to something plainly doubtful.',
            steps="'Ambitious' applied to a reading of a spreadsheet is faint praise at best: it implies the forecast reaches further than the figures support, and the understatement carries the mockery. That is sceptical and mildly mocking; the register stays controlled, so it is not furious.",
            shortcut='Faint praise of a doubtful claim signals irony, and irony here means sceptical.',
            trap="Reading 'ambitious' as a genuine compliment and calling the tone approving.",
        ),
    },

    "varc-hs29": {
        "topic": 'Tone',
        "prompt": 'A historian writes that a legend ‘has survived the evidence rather than the scrutiny’. The tone is',
        "options": [
            'wryly dismissive',
            'reverent',
            'indifferent',
            'enthusiastically supportive',
        ],
        "answer": 0,
        "explanation": EXPL.format(
            concept='The tone turns on the contrast between the two nouns: surviving is not the same as withstanding examination.',
            steps='Saying a legend survived the evidence rather than the scrutiny quietly concedes that it exists while denying it any merit. The point is made with a dry twist instead of a shout, so the tone is wryly dismissive.',
            shortcut='When a writer balances two near-synonyms so that one undercuts the other, expect irony.',
            trap='Calling the tone neutral because the sentence contains no openly negative word.',
        ),
    },

        # ================================================================== #
    # koz-qa-25 — was a verbatim copy of lr-s-32 (a DBE paper item), so the
    # same question appeared in two mocks. Replaced with a different
    # data-sufficiency item whose answer is derived below.
    # ================================================================== #
    "koz-qa-25": {
        "prompt": "Is x > 0?\n(1) x³ > x².\n(2) x² > x.",
        "options": [
            "Each statement alone is sufficient.",
            "Both statements together are sufficient, but neither alone is sufficient.",
            "Statement 1 alone is sufficient.",
            "Statement 2 alone is sufficient.",
        ],
        "answer": 2,
        "explanation": EXPL.format(
            concept="Test each statement alone, then only combine them if neither works.",
            steps=(
                "Statement 1: x³ > x², so x²(x − 1) > 0. Because x² > 0 for every x ≠ 0 (and x = 0 makes the "
                "inequality false), dividing by x² is safe and leaves x − 1 > 0, i.e. x > 0. Statement 1 alone is "
                "sufficient.\n"
                "Statement 2: x² > x, so x(x − 1) > 0, which holds for x < 0 or x > 1. That allows both signs "
                "(x = −2 and x = 2 both work), so statement 2 alone is insufficient.\n"
                "Since statement 1 settles the question by itself, the answer is 'Statement 1 alone is sufficient.'"
            ),
            shortcut="x² > 0 always, so an inequality that can be divided by x² is really about the remaining factor.",
            trap="Stopping at 'x²(x − 1) > 0' and worrying about a negative x², which cannot happen.",
        ),
    },

    # ================================================================== #
    # Duplicate-option items: two options were the same value written two
    # ways, so the item had only three distinct choices.
    # ================================================================== #
    "di-koz-2-3": {
        "options": ["1425/1288", "5/4", "3/2", "1425/644"],
        "answer": 0,
        "explanation": EXPL.format(
            concept="Interest income = principal × rate, applied after removing the NPA balance.",
            steps=(
                "Auto loans: 300 × 10% × (1 − 5%) = 28.5 (in ₹ crore of interest). "
                "Personal loans: 200 × 14% × (1 − 8%) = 25.76. "
                "Ratio = 28.5 : 25.76 = 2850 : 2576 = 1425 : 1288."
            ),
            shortcut="Divide both numbers by 2 twice: 2850/2576 → 1425/1288.",
            trap="Using the full principal and ignoring that NPA balances earn no interest, which gives 30 : 28.",
        ),
    },
    "di-koz-3-3": {
        "options": ["97/80", "29/24", "6/5", "97/78"],
        "answer": 0,
        "explanation": EXPL.format(
            concept="Good units = output × (1 − defect rate); rework is a separate question.",
            steps=(
                "Machine B: 600 × 0.97 = 582 good units. "
                "Machine C: 500 × 0.96 = 480 good units. "
                "Ratio = 582 : 480 = 97 : 80."
            ),
            shortcut="Divide both counts by 6: 582/6 = 97 and 480/6 = 80.",
            trap="Adding the reworked units back in, which changes both totals and the ratio.",
        ),
    },
    "roh3-qa-22": {
        "options": ["3/8", "1/4", "11/24", "1/2"],
        "answer": 0,
        "explanation": EXPL.format(
            concept="Count the derangements of four items and divide by all arrangements.",
            steps=(
                "Total arrangements = 4! = 24. "
                "Derangements satisfy D₄ = 4!(1 − 1 + 1/2 − 1/6 + 1/24) = 24 × 9/24 = 9. "
                "Probability = 9/24 = 3/8."
            ),
            shortcut="The derangement sequence is D₁ = 0, D₂ = 1, D₃ = 2, D₄ = 9, so the answer is 9/24.",
            trap="Using 1 − 9/24 = 15/24, which is the probability that at least one letter is correct.",
        ),
    },

    "ind2-mcq-26": {
        "explanation": EXPL.format(
            concept="Reconstruct the six results from the points table, then use the goal tallies to pin the scoreline.",
            steps=(
                "A has 7 points from 2 wins and 1 draw, and D has 2 points from 2 draws and 1 loss. "
                "Since A drew with D, D's other draw must be with B (C has no draws), so A beat B and C, B drew with D, "
                "B beat C, and C beat D. "
                "A conceded exactly 1 goal in three matches and beat B and C; D scored exactly 2 goals in three matches "
                "and lost to C. "
                "If A vs D had been 0–0 then D's two goals would have to come entirely against B, making B–D 2–2; "
                "but then D's goals against B are 2, leaving none for A, and A would have conceded its single goal against B or C, "
                "which contradicts D's tally of 2. "
                "D's two goals split as 1 against A and 1 against B, so A vs D finished 1–1 and B vs D finished 1–1."
            ),
            shortcut="A conceded exactly one goal in the whole tournament and the only drawn match it played was against D.",
            trap="Assuming a draw must be goalless and answering 0–0.",
        ),
    },

    # canonical spelling for the α/β cubic-question prompts
                                        
    "roh3-qa-02": {
        "prompt": (
            "A town's population grows by 15% each year. Today's figure is 92% "
            "of what next year's will be, and next year's figure is projected "
            "at ₹1,38,000. What is the population today?"
        ),
        "options": ["₹1,26,960", "₹1,20,000", "₹11,040", "₹1,58,700"],
        "answer": "₹1,26,960",
        "explanation": (
            "Today's figure is 92% of next year's, so multiply next year's "
            "figure by 0.92: ₹1,38,000 × 0.92 = ₹1,26,960. The 15% growth rate "
            "is not used at all, because the ratio between the two years is "
            "already stated. Dividing ₹1,38,000 by 1.15 gives ₹1,20,000, which "
            "would be right only if today's figure were the base and next "
            "year's the result; the prompt makes next year's figure the base."
        ),
    },

    "roh2-qa-03": {
        "options": ["₹10,00,000", "₹15,00,000", "₹12,00,000", "₹20,00,000"],
        "answer": "₹10,00,000",
        "explanation": (
            "R&D and marketing take 70%, leaving 30%. Administration takes half "
            "of that, 15%, so reserves are the remaining 15%. If 15% is "
            "₹1,50,000, the whole budget is ₹1,50,000 ÷ 0.15 = ₹10,00,000. "
            "₹15,00,000 treats ₹1,50,000 as 10% of the budget instead of 15%, "
            "which drops the administration step out of the chain."
        ),
    },

    "roh3-qa-15": {
        "options": ["13.5 days", "9 days", "12 days", "15 days"],
        "answer": "13.5 days",
        "explanation": (
            "Total work = 12 × 15 = 180 worker-days. In 6 days the crew "
            "completes 72, leaving 108 worker-days. The 8 workers who remain "
            "need 108 ÷ 8 = 13.5 days. The answer is a half day, so an option "
            "of 14 days is wrong by half a day, and 12 days would need 9 "
            "workers."
        ),
    },

    # ================================================================== #
    # roh2-lr-12..15 had been overwritten by critical-reasoning items that kept
    # the seating question ids but not the seating passage, so a row-of-eight
    # set held four argument questions and one seating question. Restored from
    # the solved arrangement I O K L M J H M -> I O K L N J H M.
    # ================================================================== #
                    # ================================================================== #
    # Two QA items whose stored key disagreed with their own working.
    # ================================================================== #
    # Keyed 67.5%, the plain average of 60% and 75%; the weighted share is
    # 0.40(0.60) + 0.60(0.75) = 0.69.
    "roh2-qa-23": {
        "options": ["69%", "67.5%", "72%", "66%"],
        "answer": "69%",
        "explanation": (
            "Graduate men are 0.40 × 0.60 = 0.24 of the staff and graduate women "
            "0.60 × 0.75 = 0.45, giving 0.69, or 69% in all. The two rates apply "
            "to different-sized groups, so they must be weighted by those group "
            "sizes before being added. 67.5% is the plain average of 60% and 75% "
            "and ignores that the women are the larger group."
        ),
    },
    # Keyed "11 cm" for a square side; the side is 11 metres. A circle of
    # radius 7 m has circumference 44 m, so the square side is 11 m.
    "roh2-qa-33": {
        "options": ["11 m", "7 m", "22 m", "5.5 m"],
        "answer": "11 m",
        "explanation": (
            "The same length is bent twice, so the circumference of the circle "
            "equals the perimeter of the square. The circle of radius 7 m has "
            "circumference 2π(7) = 44 m, taking π = 22/7. A square of perimeter "
            "44 m has side 44 ÷ 4 = 11 m. Dividing by 4 is the whole step; 22 m "
            "is what the circumference is mistaken for, and 7 m is the radius "
            "carried across unchanged."
        ),
    },
    "alg-quad-m1-q26": {
        "prompt": "A quality team models a production process whose two break-even levels are the roots α and β of x² − 13x + 36 = 0, in hundreds of units. The report needs the sum of the cubes of the two levels, α³ + β³, because the cost curve uses that combination.",
        "answerText": "793",
    },
    "alg-quad-m1-q27": {
        "prompt": "A quality team models a production process whose two break-even levels are the roots α and β of x² − 5x − 24 = 0, in hundreds of units. The report needs the sum of the cubes of the two levels, α³ + β³, because the cost curve uses that combination.",
        "answerText": "485",
    },
    "alg-quad-m1-q28": {
        "prompt": "A quality team models a production process whose two break-even levels are the roots α and β of x² − 17x + 66 = 0, in hundreds of units. The report needs the sum of the cubes of the two levels, α³ + β³, because the cost curve uses that combination.",
        "answerText": "1547",
    },
    "alg-quad-m1-q29": {
        "prompt": "A quality team models a production process whose two break-even levels are the roots α and β of x² − 20x + 91 = 0, in hundreds of units. The report needs the sum of the cubes of the two levels, α³ + β³, because the cost curve uses that combination.",
        "answerText": "2540",
    },
    "alg-quad-m1-q30": {
        "prompt": "A quality team models a production process whose two break-even levels are the roots α and β of x² − 17x + 60 = 0, in hundreds of units. The report needs the sum of the cubes of the two levels, α³ + β³, because the cost curve uses that combination.",
        "answerText": "1853",
    },
    "alg-quad-m2-q26": {
        "prompt": "A quality team models a production process whose two break-even levels are the roots α and β of x² − 14x + 33 = 0, in hundreds of units. The report needs the sum of the cubes of the two levels, α³ + β³, because the cost curve uses that combination.",
        "answerText": "1358",
    },
    "alg-quad-m2-q27": {
        "prompt": "A quality team models a production process whose two break-even levels are the roots α and β of x² − 4x − 45 = 0, in hundreds of units. The report needs the sum of the cubes of the two levels, α³ + β³, because the cost curve uses that combination.",
        "answerText": "604",
    },
    "alg-quad-m2-q28": {
        "prompt": "A quality team models a production process whose two break-even levels are the roots α and β of x² − 22x + 112 = 0, in hundreds of units. The report needs the sum of the cubes of the two levels, α³ + β³, because the cost curve uses that combination.",
        "answerText": "3256",
    },
    "alg-quad-m2-q29": {
        "prompt": "A quality team models a production process whose two break-even levels are the roots α and β of x² − 25x + 144 = 0, in hundreds of units. The report needs the sum of the cubes of the two levels, α³ + β³, because the cost curve uses that combination.",
        "answerText": "4825",
    },
    "alg-quad-m2-q30": {
        "prompt": "A quality team models a production process whose two break-even levels are the roots α and β of x² − 22x + 105 = 0, in hundreds of units. The report needs the sum of the cubes of the two levels, α³ + β³, because the cost curve uses that combination.",
        "answerText": "3718",
    },

    # ================================================================== #
    # rohtak-06's arithmetic items answered in one line. The questions are
    # sound; the workings never show the step a candidate actually loses marks
    # on, so each now names the method, carries it out, and closes the trap.
    # ================================================================== #
    "roh3-qa-01": {
        "explanation": (
            "For two years the gap between compound and simple interest is the "
            "interest earned on the first year's interest. CI = 12,000 × (1.10² − "
            "1) = ₹2,520 and SI = 12,000 × 0.10 × 2 = ₹2,400, so the gap is "
            "₹120. The quicker route is 12,000 × 0.10 × 0.10 = ₹120, one year's "
            "interest on one year's interest. ₹240 is the trap: it applies the "
            "shortcut as though the money ran for three years."
        ),
    },
    "roh3-qa-03": {
        "explanation": (
            "Twice as efficient means half the time, so A needs 24 ÷ 2 = 12 "
            "days. Turn both into rates: A does 1/12 of the job a day and B does "
            "1/24, and 1/12 + 1/24 = 3/24 = 1/8, so together they finish in 8 "
            "days. The answer is always less than the faster worker's own time, "
            "and 9 days is the trap that comes from adding the two times instead "
            "of adding the rates."
        ),
    },
    "roh3-qa-04": {
        "explanation": (
            "Rates add when they work together and subtract when they oppose. "
            "The inlet fills at 1/6 of the tank an hour and the drain empties at "
            "1/18, so the net rate is 1/6 − 1/18 = 3/18 − 1/18 = 2/18 = 1/9. The "
            "tank fills in 1 ÷ 1/9 = 9 hours. Subtracting the times (6 − 18) "
            "instead of the rates is the trap, and it produces a negative "
            "answer, which should itself be a warning."
        ),
    },
    "roh3-qa-05": {
        "explanation": (
            "Let the number of years be t. The father's age becomes 42 + t and "
            "the son's 12 + t, and the condition says 42 + t = 2(12 + t). "
            "Expanding gives 42 + t = 24 + 2t, so t = 42 − 24 = 18. Substituting "
            "back: in 18 years the father is 60 and the son is 30. Doubling the "
            "father's age is the trap -- it is the son's age that is doubled."
        ),
    },
    "roh3-qa-07": {
        "explanation": (
            "Carry the price through both changes as one product: 1.20 × 0.80 = "
            "0.96, so the final price is 96% of the original. On a ₹500 item "
            "that is ₹480, which is ₹20 below the start. A rise and an equal "
            "fall never cancel, because the fall is taken on the larger, "
            "increased base; answering 'no change' is the trap."
        ),
    },
    "roh3-qa-09": {
        "explanation": (
            "Cost = 2 × 12 + 3 × 12 = ₹60 and the selling price is ₹75, so the "
            "profit is ₹15. Profit percentage is taken on cost, not on selling "
            "price: 15/60 × 100 = 25%. Taking it on the selling price gives 20%, "
            "and that is the trap -- the base of a profit percentage is always "
            "what was paid."
        ),
    },

    "roh3-qa-10": {
        "explanation": "Successive discounts multiply; they never add. The customer pays 0.75 × 0.80 = 0.60 of the marked price, so the equivalent single discount is 40%, not 45%. The 5-point gap is the second discount being taken on the already-reduced price rather than on the marked price, and answering 45% is the trap.",
    },
    "roh3-qa-13": {
        "explanation": "Compound interest compounds the interest itself, so the amount is the principal times 1.05 three times: 8,000 × 1.05 = 8,400, then 8,820, then 9,261. The interest is the amount less the principal, ₹9,261 − ₹8,000 = ₹1,261. Simple interest over the same three years would be 8,000 × 0.05 × 3 = ₹1,200, and the ₹61 difference is precisely the interest on the interest.",
    },
    "roh3-qa-18": {
        "explanation": "The ratio 5 : 7 describes 5 + 7 = 12 equal parts of the total. One part is 96 ÷ 12 = 8, so the smaller number is 5 parts, 5 × 8 = 40, and the larger is 7 × 8 = 56. Checking, 40 + 56 = 96. Taking 5/7 of 96 instead of 5/12 is the trap, and it does not even give a whole number.",
    },
    "roh3-qa-21": {
        "explanation": "Compounding means each year's interest joins the principal. Year one: 5,000 × 0.08 = ₹400, giving ₹5,400. Year two: 5,400 × 0.08 = ₹432, giving ₹5,832. The short way is 5,000 × 1.08² = 5,000 × 1.1664 = ₹5,832. Computing 5,000 × 1.16 stops at 8% of the original sum twice and loses the ₹32 of interest on interest.",
    },
    "roh3-qa-23": {
        "explanation": "Work from totals, not from the individual ages. Five friends averaging 22 account for 5 × 22 = 110 years. Six averaging 21 account for 6 × 21 = 126 years. The sixth friend must therefore account for the difference, 126 − 110 = 16 years. Subtracting the averages (22 − 21 = 1) and applying that to age is the trap, and it cannot produce an age at all.",
    },
    "roh3-qa-28": {
        "explanation": "Convert both taps to rates before adding anything. The first fills 1/12 of the tank an hour and the second 1/18. Together they fill 1/12 + 1/18 = 3/36 + 2/36 = 5/36 an hour, so the tank takes 36/5 = 7 1/5 hours. The answer must be less than the faster tap's 12 hours; adding 12 and 18, or averaging them to 15, both fail that check.",
    },
    "roh3-qa-29": {
        "explanation": "The family's rice bill is price times quantity, and the bill must not rise. If the price falls to 0.8 of what it was, the quantity must rise to 1 ÷ 0.8 = 1.25 of what it was, which is a 25% increase. The 20% figure is the trap: a 20% fall needs a 25% rise to undo it, because the rise is taken on the smaller base.",
    },

    "roh1-lr-01": {
        "explanation": "Place the row left to right in six slots 1 to 6. C is third from the right, which is slot 4. A sits immediately to the left of C, so A is slot 3. B sits second to the right of A: counting two places right from slot 3 puts B in slot 5. D sits at the left end, slot 1. Three slots are now filled and three people remain -- E, F and the gap at slot 2. E does not sit adjacent to B, and the seats adjacent to B in slot 5 are 4 and 6, both already taken, so E can go anywhere left; slot 2 and slot 6 remain, and F takes the other. Either way the row reads D, E, A, C, B, F or D, F, A, C, B, D -- and in both, the two ends are held by D and F. Note that the last clue is what fixes the ends rather than the middle: without it E and F could swap, but the seats at the ends do not move.",
    },

    "roh3-qa-12": {
        "prompt": "A production line packs cartons in batches. Batch one is filled at a steady rate, and the firm's quality rule is that a run is closed only when exactly 80% of the scheduled cartons have been packed. After 12 of the 40 scheduled cartons the line is upgraded and from then on packs 3 cartons a day. The supervisor wants to book the closing date. At the end of which day does the run first reach the 80% mark?",
        "options": ["Day 6", "Day 7", "Day 8", "Day 9"],
        "answer": 1,
        "answerText": "Day 7",
        "explanation": "Two stages, and the second cannot start until the first is costed. Target: 80% of 40 = 0.8 x 40 = 32 cartons. Already packed: 12, so 32 - 12 = 20 remain. At 3 a day that is 20 / 3 = 6 days and 2 cartons, and the run closes at the end of the day on which the target is first reached, so it is day 7, not day 6. Rounding down to 6 leaves 2 cartons short; rounding 6.67 up without asking whether a part-day closes the run is the second error.",
    },
    "roh3-qa-14": {
        "prompt": "A shopkeeper buys an article at a trade price of 600 rupees, marks it up by 20% and then, at a festival sale, gives a single discount of 25% on the marked price. A rival claims the two adjustments cancel out and the article sells at the trade price. What is the selling price, and is the rival right?",
        "options": ["540 rupees, and the rival is right", "600 rupees, and the rival is right", "540 rupees, and the rival is wrong", "660 rupees, and the rival is wrong"],
        "answer": 2,
        "answerText": "540 rupees, and the rival is wrong",
        "shortcut": "Chain the factors: an x% rise multiplies by (1 + x/100) and a y% cut taken on the marked price multiplies by (1 - y/100). Here 1.20 x 0.75 = 0.90, so the article ends 10% below trade price.",
        "trap": "600 rupees is the answer only if the two adjustments cancel. They do not: the 25% comes off the marked-up figure and the 20% went on the cost.",
        "explanation": "Carry the price through both adjustments as one product. The mark-up gives 600 x 1.20 = 720. The discount is then taken on the marked price, not on cost, so the sale price is 720 x 0.75 = 540. In one line that is 600 x 1.20 x 0.75 = 600 x 0.90 = 540. The two factors do not cancel: 0.90 is not 1, because the 25% comes off the larger marked figure while the 20% went on the smaller cost. The article therefore sells 10% below trade price, and the rival is wrong.",
    },
    "roh3-qa-16": {
        "prompt": "A ferry's log records that its downstream speed on a river is 12 km/h and its upstream speed on the same stretch is 8 km/h, measured over the same stretch of bank. A passenger asks how fast the ferry would make the crossing on a still lake, and how fast the river is running. What are those two speeds?",
        "options": ["6 km/h and 2 km/h", "10 km/h and 4 km/h", "20 km/h and 2 km/h", "10 km/h and 2 km/h"],
        "answer": 3,
        "answerText": "10 km/h and 2 km/h",
        "explanation": "Set the still-water speed to b and the current to s. Going downstream the current helps, so b + s = 12. Going upstream it hinders, so b - s = 8. Adding the two equations gives 2b = 20, so b = 10 km/h; subtracting them gives 2s = 4, so s = 2 km/h. The check is that the two speeds straddle the still-water speed equally: 10 + 2 and 10 - 2 as required. Halving the difference gives the stream but not the boat, and quoting 4 km/h for the stream is the same error without the final division.",
    },
            "roh3-qa-20": {
        "prompt": "A fixed deposit of 1,500 rupees earns simple interest at 8% per annum. The bank quotes the maturity value rather than the interest. A clerk works out that the maturity value is 1,860 rupees and writes the deposit period on the form. How many years is it?",
        "options": ["5 years", "2 years", "4 years", "3 years"],
        "answer": 3,
        "answerText": "3 years",
        "explanation": "Simple interest grows by the same amount every year, so the maturity value is P(1 + rt). Here 1,860 = 1,500(1 + 0.08t). Divide both sides by 1,500 to get 1.24 = 1 + 0.08t, so 0.08t = 0.24 and t = 3 years. Check year by year: interest is 1,500 x 0.08 = 120, and 3 x 120 = 360, which takes 1,500 to 1,860. Dividing the whole maturity value by the annual interest, 1,860 / 120 = 15.5, is the trap: it treats the interest as if the principal had to be repaid out of it too.",
    },
    "roh3-qa-26": {
        "prompt": "A sum of 1,500 rupees is placed at a rate of 12% per annum compounded annually. The depositor wants to know the interest alone at the end of two years, because the interest is what gets reinvested elsewhere. What interest is earned?",
        "options": ["381.60 rupees", "360 rupees", "180 rupees", "420 rupees"],
        "answer": 0,
        "answerText": "381.60 rupees",
        "explanation": "Compound interest has to be built year by year because the second year's interest is charged on a larger principal. Year one: 1,500 x 0.12 = 180, taking the balance to 1,680. Year two: 1,680 x 0.12 = 201.60, taking it to 1,881.60. The interest is 1,881.60 - 1,500 = 381.60. The one-line form is 1,500 x (1.12 squared - 1) = 1,500 x 0.2544 = 381.60. Simple interest would have paid 2 x 180 = 360, and the 21.60 difference is the interest earned on the first year's interest.",
    },
    "roh3-qa-34": {
        "prompt": "A cryptography exercise asks for the smallest positive integer that has exactly five distinct prime factors, none of them repeated. A student offers 210 as the answer, arguing that 2 x 3 x 5 x 7 already has four distinct prime factors. What is the correct value?",
        "options": ["420", "210", "2310", "1155"],
        "answer": 2,
        "answerText": "2310",
        "explanation": "To keep the number as small as possible, every prime used must be as small as possible and must appear only once; repeating a prime adds size without adding a new factor. The five smallest distinct primes are 2, 3, 5, 7 and 11, so the number is 2 x 3 x 5 x 7 x 11. Four of those multiply to 210, and 210 x 11 = 2310. 420 is 2 squared x 3 x 5 x 7, which repeats 2 and still has only four distinct primes; 1155 = 3 x 5 x 7 x 11 has four as well, and is larger than 210 besides.",
    },

    "roh3-qa-17": {
        "prompt": "A contractor's gang of 8 workers completes a stretch of trench in 14 days, all working at the same steady rate. A second stretch needs four times as many worker-days of effort as the first. The contractor puts 16 workers on the second stretch. How many days will it take?",
        "options": ["7 days", "28 days", "14 days", "56 days"],
        "answer": 1,
        "answerText": "28 days",
        "explanation": "Convert the first job into worker-days, the only quantity that carries over: 8 x 14 = 112 worker-days. The second stretch needs four times as much effort, so 4 x 112 = 448 worker-days. With 16 workers that is 448 / 16 = 28 days. Two opposite effects are at work and they must both be priced: doubling the gang halves the time for a given job, but this job is four times as large, and four divided by two is two, so the time doubles from 14 to 28. Stopping at the halving gives 7, which is what the trap option offers.",
    },
    "roh3-qa-19": {
        "prompt": "In a class of 60 students, exactly two-thirds play at least one sport. Of the students who play a sport, a quarter also take part in the inter-school chess league, and the rest do not. Chess is not counted as a sport. How many students play neither a sport nor chess?",
        "options": ["15", "10", "20", "30"],
        "answer": 2,
        "answerText": "20",
        "explanation": "The last clause decides the question: chess does not count as a sport, and the chess players are drawn from the students who already play a sport, so chess adds nobody to the count. The number who play a sport is two-thirds of 60 = 40, and everyone outside that 40 plays no sport at all, chess included. That gives 60 - 40 = 20 students. The quarter clause is there to be read carefully: a quarter of 40 is 10, which is how many sports players also play chess, and it changes nothing. Taking the quarter of the whole class, 15, or subtracting the 10 from the 40, answers a question that was not asked.",
    },

    "roh2-lr-10": {
        "explanation": "Number the row from the left and put Meera in slot 9. There are 35 - 9 = 26 children to her right, occupying slots 10 to 35. Her rank from the right counts those 26 plus Meera herself, so it is 26 + 1 = 27. Dropping the +1 counts only the children beyond her and answers 26, which is the option most candidates take; adding the two given numbers, 35 + 9, is the other common slip and produces a rank larger than the row.",
    },

                    
    "roh3-lr-01": {
        "passage": "Eight colleagues—P, Q, R, S, T, U, V and W—sit around a circular table, all facing the centre. Positions are read clockwise.\n• T sits immediately clockwise from Q.\n• P sits immediately clockwise from T.\n• U sits immediately clockwise from P.\n• S sits exactly opposite Q.\n• V sits immediately clockwise from S.\n• R sits immediately clockwise from V.\n",
        "options": ["R", "V", "W", "Q"],
        "answer": 0,
        "answerText": "R",
        "explanation": "Fix Q and read the ring clockwise. The first three conditions make T, P and U three consecutive seats clockwise from Q. S is exactly opposite Q, which is four seats across. V sits immediately clockwise from S and R immediately clockwise from V. The seven conditions leave one seat, which W takes, so the ring clockwise is Q W R V S U P T starting at Q. Exactly one arrangement satisfies all seven, so every question about this ring has a single answer. The question asks who is diametrically opposite P. Opposite means four seats away. P is the third seat after Q, so four clockwise from P is the seventh seat, which is R. The diameters here are Q-U, W-P, R-T and V-S.",
    },
    "roh3-lr-02": {
        "passage": "Eight colleagues—P, Q, R, S, T, U, V and W—sit around a circular table, all facing the centre. Positions are read clockwise.\n• T sits immediately clockwise from Q.\n• P sits immediately clockwise from T.\n• U sits immediately clockwise from P.\n• S sits exactly opposite Q.\n• V sits immediately clockwise from S.\n• R sits immediately clockwise from V.\n",
        "options": ["S", "R", "W", "Q"],
        "answer": 0,
        "answerText": "S",
        "explanation": "Fix Q and read the ring clockwise. The first three conditions make T, P and U three consecutive seats clockwise from Q. S is exactly opposite Q, which is four seats across. V sits immediately clockwise from S and R immediately clockwise from V. The seven conditions leave one seat, which W takes, so the ring clockwise is Q W R V S U P T starting at Q. Exactly one arrangement satisfies all seven, so every question about this ring has a single answer. The question asks who sits immediately clockwise from V. One step forward from V in the ring is S. Reading anticlockwise instead gives R, and that is the offered distractor.",
    },
    "roh3-lr-03": {
        "passage": "Eight colleagues—P, Q, R, S, T, U, V and W—sit around a circular table, all facing the centre. Positions are read clockwise.\n• T sits immediately clockwise from Q.\n• P sits immediately clockwise from T.\n• U sits immediately clockwise from P.\n• S sits exactly opposite Q.\n• V sits immediately clockwise from S.\n• R sits immediately clockwise from V.\n",
        "options": ["3", "2", "4", "5"],
        "answer": 0,
        "answerText": "3",
        "explanation": "Fix Q and read the ring clockwise. The first three conditions make T, P and U three consecutive seats clockwise from Q. S is exactly opposite Q, which is four seats across. V sits immediately clockwise from S and R immediately clockwise from V. The seven conditions leave one seat, which W takes, so the ring clockwise is Q W R V S U P T starting at Q. Exactly one arrangement satisfies all seven, so every question about this ring has a single answer. The question asks how many people sit strictly between T and V counting clockwise from T. T is the last seat and V the fourth, so going clockwise from T passes Q, W and R before reaching V. That is three people. Counting the endpoints as well gives 4, and stopping one short gives 2.",
    },
    "roh3-lr-04": {
        "passage": "Eight colleagues—P, Q, R, S, T, U, V and W—sit around a circular table, all facing the centre. Positions are read clockwise.\n• T sits immediately clockwise from Q.\n• P sits immediately clockwise from T.\n• U sits immediately clockwise from P.\n• S sits exactly opposite Q.\n• V sits immediately clockwise from S.\n• R sits immediately clockwise from V.\n",
        "options": ["V", "R", "U", "W"],
        "answer": 0,
        "answerText": "V",
        "explanation": "Fix Q and read the ring clockwise. The first three conditions make T, P and U three consecutive seats clockwise from Q. S is exactly opposite Q, which is four seats across. V sits immediately clockwise from S and R immediately clockwise from V. The seven conditions leave one seat, which W takes, so the ring clockwise is Q W R V S U P T starting at Q. Exactly one arrangement satisfies all seven, so every question about this ring has a single answer. The question asks who sits diametrically opposite T. T is the last seat in the ring, so four seats from it is the fourth, which V holds. W is opposite P and R is opposite T's neighbour, so neither is across from T.",
    },
    "roh3-lr-05": {
        "passage": "Eight colleagues—P, Q, R, S, T, U, V and W—sit around a circular table, all facing the centre. Positions are read clockwise.\n• T sits immediately clockwise from Q.\n• P sits immediately clockwise from T.\n• U sits immediately clockwise from P.\n• S sits exactly opposite Q.\n• V sits immediately clockwise from S.\n• R sits immediately clockwise from V.\n",
        "options": ["S and V", "Q and P", "T and U", "W and U"],
        "answer": 0,
        "answerText": "S and V",
        "explanation": "Fix Q and read the ring clockwise. The first three conditions make T, P and U three consecutive seats clockwise from Q. S is exactly opposite Q, which is four seats across. V sits immediately clockwise from S and R immediately clockwise from V. The seven conditions leave one seat, which W takes, so the ring clockwise is Q W R V S U P T starting at Q. Exactly one arrangement satisfies all seven, so every question about this ring has a single answer. The question asks which pair occupies adjacent seats. In this ring the adjacent pairs are Q-W, W-R, R-V, V-S, S-U, U-P and P-T. Only S and V appears on that list. The other three options each have at least one person sitting between them: Q and P are three seats apart, T and U are three apart, and W and U are two apart.",
    },

    "roh2-lr-11": {
        "prompt": "A hospital reports that its death rate fell from 4.1 per cent to 3.2 per cent after it introduced a new triage system, and concludes that the system saved lives. Which of the following, if true, most weakens that conclusion?\n\nThe hospital also began redirecting its most severely ill patients to a specialist centre in the same year, so they were never counted in its figures.",
        "options": ["The hospital also began redirecting its most severely ill patients to a specialist centre in the same year, so they were never counted in its figures.", "The triage system was designed by clinicians rather than by administrators.", "The death rate at comparable hospitals fell by a similar amount over the same period.", "The hospital admitted more patients in the year after the change than in the year before it."],
        "answer": 0,
        "answerText": "The hospital also began redirecting its most severely ill patients to a specialist centre in the same year, so they were never counted in its figures.",
        "explanation": "The conclusion reads a falling death rate as a fall in deaths prevented. A death rate is a count divided by the patients the hospital treated, and the weakening case is that the denominator quietly lost its sickest members: once the most severely ill are sent elsewhere, the patients remaining are less likely to die whatever the triage does, so the rate would fall even with the system saving nobody. That breaks the link between the number and the claim. A similar fall at comparable hospitals is suggestive but leaves open that the system was adopted widely for the same good reasons; a rise in admissions changes the denominator but says nothing about severity; and who designed the system is irrelevant to whether it worked.",
        "trap": "A similar fall elsewhere looks like a weakening but does not explain the hospital's own number.",
        "shortcut": "Ask what else changed the denominator before accepting a rate as evidence.",
    },

    "roh2-lr-12": {
        "prompt": "A university reports that graduates of its law school earn 22 per cent more five years after qualifying than graduates of other law schools in the same city, and advertises this as the value of its teaching. Which of the following, if true, most weakens that claim?\n\nIts admission process selects applicants with the highest entrance scores, and entrance score is the strongest single predictor of later earnings.",
        "options": ["The survey response rate among its own graduates was lower than among graduates of the other schools.", "Its admission process selects applicants with the highest entrance scores, and entrance score is the strongest single predictor of later earnings.", "Its fees are higher than those of the other law schools in the city.", "Some of its graduates leave the city within five years of qualifying."],
        "answer": 1,
        "answerText": "Its admission process selects applicants with the highest entrance scores, and entrance score is the strongest single predictor of later earnings.",
        "explanation": "The advertisement treats an earnings gap between schools as a measurement of teaching. The weakening case is selection: if the school admits the applicants who already have the strongest predictor of earnings, then those graduates would have earned more than their peers whether or not the teaching differed, and the gap is evidence about who was admitted rather than about what was taught. That removes the support the claim needs. A lower response rate would blur the figure but does not say which way, higher fees speak to cost rather than earnings, and graduates leaving the city affects all the schools alike rather than separating them.",
        "trap": "A poor response rate looks damaging, but it attacks the measurement rather than the inference from measurement to teaching.",
        "shortcut": "When a group is compared with another, ask how members were selected.",
    },
    "roh2-lr-13": {
        "prompt": "A city reports that recorded burglaries fell by 18 per cent in the year after it installed cameras in three shopping streets, and credits the cameras. Which of the following, if true, most seriously undermines that explanation?\n\nIn the same year the city changed its recording rules so that a break-in counted as burglary only if entry was forced, and most of the fall was in cases where a door or window had been left open.",
        "options": ["In the same year the city changed its recording rules so that a break-in counted as burglary only if entry was forced, and most of the fall was in cases where a door or window had been left open.", "The cameras were installed in streets that already had more police patrols than the rest of the city.", "Some residents said they felt safer after the cameras went up.", "Burglaries rose in a neighbouring city over the same year."],
        "answer": 0,
        "answerText": "In the same year the city changed its recording rules so that a break-in counted as burglary only if entry was forced, and most of the fall was in cases where a door or window had been left open.",
        "explanation": "A fall in recorded burglaries can mean fewer burglaries or a narrower definition, and the explanation offered here is the second: the cases that stopped being counted are exactly the ones the new rule excludes. If that is so, the count fell without any burglar being deterred, so the cameras are credited with an arithmetic change. Cameras in already well-patrolled streets would make the fall harder to attribute but does not explain it away; feeling safer is not a fall at all; and a rise next door, if anything, supports the cameras.",
        "trap": "The neighbouring-city comparison feels like a confound, but the definition change is inside the city's own number.",
        "shortcut": "Ask whether the thing being counted changed before asking why the count moved.",
    },
    "roh2-lr-14": {
        "prompt": "A company's sales of own-brand products rose from 30 to 44 per cent of its total sales after it moved them to shelves at eye level, and its managers conclude that the new placement increased demand. Which of the following, if true, most weakens that conclusion?\n\nIn the same period the company cut the price of its own-brand lines by 20 per cent while holding the branded prices, and own-brand profit per item fell.",
        "options": ["Some customers said they had not noticed the products had moved.", "The company's total sales revenue was broadly flat over the same period.", "In the same period the company cut the price of its own-brand lines by 20 per cent while holding the branded prices, and own-brand profit per item fell.", "The branded suppliers were paid a fixed wholesale price regardless of where their goods sat."],
        "answer": 2,
        "answerText": "In the same period the company cut the price of its own-brand lines by 20 per cent while holding the branded prices, and own-brand profit per item fell.",
        "explanation": "A rising share is consistent with two quite different stories: customers were attracted by where the goods sat, or the goods became cheaper relative to the alternatives. A 20 per cent cut on the own-brand lines while branded prices stood still changes the price ratio by exactly the amount needed to produce a shift in share with no change in preference at all, so the placement cannot be credited from this evidence. Falling profit per item is the second half of the same point. Flat revenue does not discriminate between the two stories; customers not noticing the move is a self-report; and a fixed wholesale price concerns the suppliers, not the shoppers.",
        "trap": "Flat revenue looks relevant, but it is neutral between the two explanations.",
        "shortcut": "Before crediting a visible change, check whether any price changed at the same time.",
    },

    "roh2-lr-01": {
        "passage": "Eight executives—P, Q, R, S, T, U, V and W—sit around a circular table, all facing the centre. Positions are read clockwise.\n• P sits immediately clockwise from S.\n• U sits immediately clockwise from P.\n• T sits immediately clockwise from U.\n• R sits immediately clockwise from T.\n• Q sits immediately clockwise from R.\n• V sits immediately clockwise from Q.\n• W sits immediately clockwise from V.\n",
        "prompt": "Who sits exactly opposite P?",
        "options": ["Q", "W", "T", "S"],
        "answer": 0,
        "answerText": "Q",
        "explanation": "Six of the seven conditions link consecutive seats, so the ring is a single run: starting at S and moving clockwise the order is S, P, U, T, R, Q, V, and W sits immediately clockwise from V, which brings the run back to S. The ring clockwise is therefore P, U, T, R, Q, V, W, S. Read from any other starting point it is the same ring, so the arrangement is fixed. The question asks who is exactly opposite P. On an eight-seat table opposite means four seats away, and four clockwise from P runs U, T, R, Q, so Q is across from P. The other diameters are S-T, U-R and V-W, none of which touches P.",
    },
    "roh2-lr-02": {
        "passage": "Eight executives—P, Q, R, S, T, U, V and W—sit around a circular table, all facing the centre. Positions are read clockwise.\n• P sits immediately clockwise from S.\n• U sits immediately clockwise from P.\n• T sits immediately clockwise from U.\n• R sits immediately clockwise from T.\n• Q sits immediately clockwise from R.\n• V sits immediately clockwise from Q.\n• W sits immediately clockwise from V.\n",
        "prompt": "Who sits third clockwise from S?",
        "options": ["T", "P", "R", "V"],
        "answer": 0,
        "answerText": "T",
        "explanation": "Six of the seven conditions link consecutive seats, so the ring is a single run: starting at S and moving clockwise the order is S, P, U, T, R, Q, V, and W sits immediately clockwise from V, which brings the run back to S. The ring clockwise is therefore P, U, T, R, Q, V, W, S. Read from any other starting point it is the same ring, so the arrangement is fixed. The question asks who is third clockwise from S. S is the last seat in the run, so counting three places clockwise from S passes P and U and lands on T. Counting three places anticlockwise instead gives R, which is the offered distractor.",
    },
    "roh2-lr-03": {
        "passage": "Eight executives—P, Q, R, S, T, U, V and W—sit around a circular table, all facing the centre. Positions are read clockwise.\n• P sits immediately clockwise from S.\n• U sits immediately clockwise from P.\n• T sits immediately clockwise from U.\n• R sits immediately clockwise from T.\n• Q sits immediately clockwise from R.\n• V sits immediately clockwise from Q.\n• W sits immediately clockwise from V.\n",
        "prompt": "Who sits exactly opposite R?",
        "options": ["S", "V", "P", "W"],
        "answer": 0,
        "answerText": "S",
        "explanation": "Six of the seven conditions link consecutive seats, so the ring is a single run: starting at S and moving clockwise the order is S, P, U, T, R, Q, V, and W sits immediately clockwise from V, which brings the run back to S. The ring clockwise is therefore P, U, T, R, Q, V, W, S. Read from any other starting point it is the same ring, so the arrangement is fixed. The question asks who is exactly opposite R. Four seats clockwise from R runs Q, V, W, S, so S sits across from R. V is only two seats from R and W is three, so neither is opposite.",
    },
    "roh2-lr-04": {
        "passage": "Eight executives—P, Q, R, S, T, U, V and W—sit around a circular table, all facing the centre. Positions are read clockwise.\n• P sits immediately clockwise from S.\n• U sits immediately clockwise from P.\n• T sits immediately clockwise from U.\n• R sits immediately clockwise from T.\n• Q sits immediately clockwise from R.\n• V sits immediately clockwise from Q.\n• W sits immediately clockwise from V.\n",
        "prompt": "How many people sit between Q and W when counted clockwise from Q?",
        "options": ["1", "2", "3", "0"],
        "answer": 0,
        "answerText": "1",
        "explanation": "Six of the seven conditions link consecutive seats, so the ring is a single run: starting at S and moving clockwise the order is S, P, U, T, R, Q, V, and W sits immediately clockwise from V, which brings the run back to S. The ring clockwise is therefore P, U, T, R, Q, V, W, S. Read from any other starting point it is the same ring, so the arrangement is fixed. The question asks how many people sit strictly between Q and W counting clockwise from Q. Q is followed clockwise by V, then W, so exactly one person, V, lies between them. Counting the endpoints as well gives 2, which is the offered distractor.",
    },
    "roh2-lr-05": {
        "passage": "Eight executives—P, Q, R, S, T, U, V and W—sit around a circular table, all facing the centre. Positions are read clockwise.\n• P sits immediately clockwise from S.\n• U sits immediately clockwise from P.\n• T sits immediately clockwise from U.\n• R sits immediately clockwise from T.\n• Q sits immediately clockwise from R.\n• V sits immediately clockwise from Q.\n• W sits immediately clockwise from V.\n",
        "prompt": "Which pair are the immediate neighbours of U?",
        "options": ["P and T", "T and R", "Q and V", "W and S"],
        "answer": 0,
        "answerText": "P and T",
        "explanation": "Six of the seven conditions link consecutive seats, so the ring is a single run: starting at S and moving clockwise the order is S, P, U, T, R, Q, V, and W sits immediately clockwise from V, which brings the run back to S. The ring clockwise is therefore P, U, T, R, Q, V, W, S. Read from any other starting point it is the same ring, so the arrangement is fixed. The question asks for U's immediate neighbours. In the ring U is preceded by P and followed by T, so the pair is P and T. T and R are neighbours of each other but not both of U, and Q and V sit on the far side of the table.",
    },

    "roh3-lr-11": {
        "prompt": "A study found that children who ate breakfast every day scored higher on a standard test than children who skipped it. A newspaper concluded that eating breakfast raises test scores. Which of the following, if true, most weakens that conclusion?",
        "options": ["Breakfast cereals vary widely in their sugar content.", "Families that can provide a reliable breakfast also tend to have more books at home, steadier routines and more time to help with homework.", "Some children dislike eating in the morning.", "The test was taken in the morning."],
        "answer": 1,
        "explanation": "The newspaper reads a comparison between two groups as an effect of the one habit that separates them, but the two groups differ in other ways that also raise scores. Option B supplies exactly such a difference: a household that reliably provides breakfast is also the household with books, routine and help with homework, so breakfast is not isolated as the cause. The finding can be true and the conclusion still unsupported. Option A is about cereal quality and affects neither group systematically; option C concerns preference, not performance; option D, if anything, would help the newspaper by making the test a fair test of morning fuel.",
        "trap": "Accepting the correlation because a mechanism sounds plausible. The question asks what weakens the inference from an observed difference to a causal claim, and an alternative explanation does that whatever the mechanism.",
        "shortcut": "Ask what else separates the two groups. The answer that names a second difference correlated with breakfast is the weakening one.",
    },
    "roh3-lr-12": {
        "prompt": "A government reports that the proportion of households owning their home rose from 64 per cent to 68 per cent over a decade, and claims credit for its housing policy. Which of the following, if true, most weakens the government's claim?",
        "options": ["The number of households in the country fell over the decade as the population aged.", "The definition of a household changed in the middle of the decade to count single people living alone as separate households, which mechanically raised the ownership share.", "House prices rose faster than incomes over the decade.", "The government spent more on housing than the previous administration."],
        "answer": 1,
        "explanation": "The claim is that the policy produced the four-point rise. Option B shows the rise can be an artefact of the measurement: if people living alone began to count as separate households, and a lodger or a grown child at home stops counting as part of the parent's household, the property-owning household's share of a larger count of households rises without a single additional home being bought. The numerator is unchanged and the denominator has grown, so the policy need not have done anything. Option A also moves the denominator, but a fall in the number of households would shrink the same count that B expands, so it cannot explain the rise; option C would make ownership harder, which does not show the rise was policy-driven either way; option D is about spending, not about whether spending worked.",
        "trap": "Choosing A because it also mentions households. The direction of the arithmetic matters: a definition change that splits households raises the share, while a fall in household numbers has no such effect on the ratio.",
        "shortcut": "For any claim about a proportion, ask separately what happened to the numerator and to the denominator, and reject options that move the one in the wrong direction.",
    },
    "roh3-lr-13": {
        "prompt": "A study of 2,000 people aged 55 to 70 found that those who drank two cups of coffee a day were less likely to develop a particular heart condition over ten years than those who drank none. Which of the following, if true, most weakens the conclusion that coffee protects the heart?",
        "options": ["Coffee contains caffeine.", "People who already have a heart condition or a family history of one may have been advised to avoid coffee, so the abstainers were the higher-risk group from the start.", "The study did not include people under 55.", "Two cups is a modest amount."],
        "answer": 1,
        "explanation": "A cohort study compares people who chose their own habits, so the groups can differ before the coffee is drunk. Option B is reverse causation operating through medical advice: those told to give up coffee are precisely those already at higher risk, which would produce a lower rate in the coffee drinkers even if coffee did nothing. That is the standard healthy-user problem, and it removes the inference the study wants. Option A states a fact about the drink that no one disputes and implies no mechanism either way; option C limits the population studied but does not bias the comparison inside it; option D is a matter of quantity, and the study already fixed the dose it measured.",
        "trap": "Reading the conclusion as 'coffee is harmless' rather than 'coffee protects'. Only the second claim needs the comparison to be fair before the coffee was chosen.",
        "shortcut": "Ask whether the comparison groups were already different when the study began. Advice-driven self-selection is the usual answer.",
    },
    "roh3-lr-14": {
        "prompt": "A retailer's sales of own-brand goods rose from 30 per cent of its total to 45 per cent in a year in which total sales fell. The retailer says customers are trading down because of the economy. Which of the following, if true, most weakens that explanation?",
        "options": ["The retailer closed twelve of its largest stores during the year.", "The retailer cut the price of own-brand goods and removed three national brands from its shelves.", "Own-brand goods carry a higher margin than national brands.", "Unemployment rose during the year."],
        "answer": 1,
        "explanation": "The retailer's explanation is a shift in customer preference caused by hard times. Option B offers a supply-side cause that produces the same figures with no change in preference at all: cut the price of the own-brand lines and take three national brands off the shelf, and the own-brand share rises because the alternatives became dearer or unavailable, not because shoppers decided to trade down. When one explanation is in the data and the other is in the shoppers' heads, the one in the data is enough to carry the observation. Option A changes store numbers but not the mix inside a store; option C is a fact about margins and says nothing about why the mix moved; option D is consistent with the retailer's story rather than against it.",
        "trap": "Taking D as a weakening option because it describes a bad economy. A fact that supports the explanation cannot weaken it -- check the direction of each option before weighing how strongly it bears.",
        "shortcut": "When a firm credits customer choice, look for a change it made itself. Price and shelf decisions are the retailer's, not the shopper's.",
    },
    "roh3-lr-15": {
        "prompt": "A city reports that cycling injuries rose by 30 per cent in the three years after it built twenty kilometres of protected cycle lanes, and a councillor concludes that the lanes made cycling more dangerous. Which of the following, if true, most weakens the councillor's conclusion?",
        "options": ["Some cyclists ride on the pavement rather than in the lanes.", "The number of people cycling daily more than doubled over the same three years, and injuries per million kilometres cycled fell.", "The city's population grew over the same three years.", "The lanes cost more per kilometre than expected."],
        "answer": 1,
        "explanation": "A rising count of injuries is not a rising risk. If the number of people cycling more than doubled while injuries rose by only thirty per cent, then the share of journeys that ended in injury fell, and the per-kilometre figure confirms it directly. Option B therefore supplies the denominator the councillor's argument leaves out, and with it the conclusion reverses: the lanes coincided with safer cycling. Option A describes a minority behaviour and cuts both ways; option C raises the population but says nothing about exposure among cyclists; option D is about cost and does not bear on safety at all.",
        "trap": "Treating a raw count and a rate as interchangeable. Injuries can rise while risk falls whenever the number of participants rises faster.",
        "shortcut": "Whenever a conclusion compares counts over time, ask what the denominator did. The option that supplies it usually settles the question.",
    },
    "roh-1-rc-A1-1": {
        "trap": "The wrong options here are not random: two of them are the positions the passage sets out to reject, which is what makes them feel familiar while you read. Before weighing anything, put a mark beside the sentence that states the author's own view rather than a view being reported.",
        "shortcut": "Find the sentence where the author stops reporting and starts arguing, and answer from that sentence alone.",
    },
    "roh-1-rc-A1-2": {
        "trap": "A question that asks what the passage says is answered by the text, not by what is true of journalism in general. The distractor that sounds sensible but appears nowhere in the passage is the one to drop first.",
        "shortcut": "Point to the line before you choose; if you cannot, the option is outside the passage.",
    },
    "roh-1-rc-A1-3": {
        "trap": "'Alike in that both' pulls you towards the differences the passage carefully draws. The shared assumption is stated once, in a single sentence, and the two options describing only one of the two responses are the ones built to catch a partial reading.",
        "shortcut": "Look for the sentence containing 'both', and check the option against the whole of it.",
    },
    "roh-1-rc-A1-4": {
        "trap": "An inference question allows only what the passage implies, and the tempting option usually adds a step the author never takes. Keep the claim weaker than the text rather than stronger.",
        "shortcut": "Ask of each option: could a careful reader deny this and still accept every sentence of the passage?",
    },
    "roh-1-rc-A1-5": {
        "trap": "The passage's tone is argued rather than neutral, and an option that reads like a summary of the topic will miss the author's attitude towards it. Match the option to the stance, not to the subject.",
        "shortcut": "Decide first whether the author is for, against or between, then eliminate every option that takes a different side.",
    },
    "roh-1-rc-A1-6": {
        "trap": "This one asks what would follow, so the passage is evidence rather than the answer itself. The strongest-sounding option is usually the one that goes further than the argument licenses.",
        "shortcut": "Take the conclusion the passage actually reaches and look for the option that extends it by the smallest step.",
    },
    "roh-2-rc-A2-2": {
        "trap": "A 'which of the following' question over a long passage rewards locating the paragraph first. Reading every option against the whole passage wastes time and lets a plausible option from another paragraph win.",
        "shortcut": "Fix the paragraph that decides the question, then test options only against that paragraph.",
    },
    "roh-2-rc-A2-3": {
        "trap": "The passage uses a technical term in a specific sense, and one option trades on the everyday sense of the same word. When a term is defined in the text, its definition governs the answer.",
        "shortcut": "Underline the definition when you meet it; questions on that paragraph are usually answered by it.",
    },
    "roh-2-rc-A2-4": {
        "trap": "'Primarily concerned with' asks for the passage's purpose, not its subject. An option that names the topic accurately but misses what the author is doing with it is the standard wrong answer here.",
        "shortcut": "Complete the sentence 'The author is trying to ...' in your own words before reading the options.",
    },
    "roh-2-rc-A2-5": {
        "trap": "In a NOT question every option except the key is supported, so the work is the reverse of usual: confirm three options against the text and let the fourth go. One option here is the direct negation of a sentence the passage writes in the affirmative.",
        "shortcut": "For NOT questions, tick the options the passage does state; the unticked one is the answer.",
    },
    "roh-2-rc-A2-6": {
        "trap": "The final option set mixes a claim the passage makes with a claim it deliberately stops short of. The safe answer keeps the author's qualification intact.",
        "shortcut": "Prefer the option that preserves the passage's own hedge, such as 'suggests' or 'in part'.",
    },
    "roh-3-rc-A3-1": {
        "trap": "The passage distinguishes two things that ordinary usage runs together, and the wrong options merge them again. Track which of the two the question is actually about.",
        "shortcut": "Name the distinction the passage is drawing before you read the options.",
    },
    "roh-3-rc-A3-2": {
        "trap": "Two options here restate the passage's evidence while one states its conclusion. A question about the argument wants the conclusion.",
        "shortcut": "Separate what the passage shows from what it concludes, then check which one the question asks for.",
    },
    "roh-3-rc-A3-3": {
        "trap": "The temptation is to import a familiar objection from outside the passage. The question asks what the passage supports, and an objection the author never addresses cannot be the answer.",
        "shortcut": "Reject any option you cannot tie to a sentence in the passage, however good an objection it makes.",
    },
    "roh-3-rc-A3-4": {
        "trap": "An option that is true in the real world but absent from the text is the most common wrong answer on this kind of question. The passage is the only evidence you may use.",
        "shortcut": "Mark each option with the line that supports it; discard the ones with no line.",
    },
    "roh-3-rc-A3-5": {
        "trap": "The passage weighs a benefit against a cost and does not resolve them. An option that claims the author has settled the matter overstates the text.",
        "shortcut": "Where the passage balances two considerations, the answer usually preserves the balance.",
    },
    "roh-3-rc-A3-6": {
        "trap": "The mechanism in the passage is reward, and the wrong options substitute a different mechanism while keeping the same subject. Watch for options that are about the right topic but the wrong process.",
        "shortcut": "For a question about how something happens, eliminate options that describe a different mechanism, however relevant the topic.",
    },

    "roh-2-rc-A2-1": {
        "trap": "The opening paragraph sets out the problem and the later ones answer it; an option drawn from the framing paragraph describes the question the passage asks rather than the position it reaches.",
        "shortcut": "Skip the opening paragraph when choosing, and answer from the paragraph that draws the conclusion.",
    },
    "roh1-lr-12": {
        "shortcut": "Name the two statistics the two sides are quoting. A mean and a median can both be reported honestly and still tell opposite stories.",
    },
    "roh1-lr-16": {
        "shortcut": "Check whether the groups compared at the end are the groups that were assigned at the start. Any difference in who dropped out breaks the comparison.",
    },
}

# ==================================================================== #
# Late corrections, merged AFTER FIXES so that a later entry always wins.
# The entries above this comment had accumulated duplicate keys -- a second
# "roh1-lr-13" entry silently replaced the first, so a correction written to
# balance an option list lost to an older entry that set only the answer. From
# here on, corrections go in this dict and `apply_fixes` merges it on top.
# ==================================================================== #
FIXES_LATE = {
    "roh1-lr-13": {
        "options": ["Whether other trusts in the region have introduced the same scheduling software and seen the same fall in their one-year waits.", "Whether the trust also changed the definition of a one-year wait during the year, so that more patients were reclassified as under a year.", "Whether the cost of the scheduling system was met from the trust's own capital budget or from a national fund for waiting-list work.", "Whether the trust employs more surgeons per head of population than comparable trusts elsewhere in the country."],
        "answer": 1,
    },
    "roh1-lr-15": {
        "options": ["The poll was conducted online and the magazine printed its own summary of the results alongside a feature on the four brands.", "Only readers who chose to respond were counted, and readers of a gardening magazine are not representative of people who buy secateurs.", "The magazine accepts advertising from garden-tool makers and gave the four brands equal space in the issue in which the poll appeared.", "Four brands is a small number to compare when the market for secateurs contains several dozen makers, most of them imported."],
        "answer": 1,
    },
    "roh1-lr-16": {
        "options": ["Some patients in the placebo group also improved, so the comparison between the arms rests on a difference smaller than the raw scores suggest.", "The patients who could not tolerate the drug left the trial, so the comparison at the end is between patients who tolerated it and a largely unselected placebo group.", "The trial did not last long enough to show whether the painkiller loses its effect after several months of continuous use by the same patients.", "Pain scores are subjective, and patients who expect a new drug to work may report less pain whether or not the drug is doing anything."],
        "answer": 1,
    },
    "roh1-lr-17": {
        "options": ["Its drivers receive regular training in defensive driving and the network has a lower staff turnover than the operators it is compared with.", "The railway runs far fewer train-kilometres than the operators it is being compared with, so no accident is what its exposure would predict.", "The railway has replaced much of its rolling stock over the five years, and the new trains have signalling that the old ones did not.", "The railway carried fewer passengers last year than five years ago, largely because a fare increase moved commuters onto the buses."],
        "answer": 1,
    },
    "roh2-lr-15": {
        "options": ["92 per cent is a high score for any service industry, and scores of that order usually place a firm in the top decile of its sector.", "The population surveyed consists only of customers whose problem was solved on the first call, so the score measures that group rather than customers in general.", "Support calls are expensive to run and the firm has an interest in showing that the calls it does take are resolving problems.", "Some customers prefer email to the telephone and never appear in any figure that is calculated from the calls that are made."],
        "answer": 1,
    },
    "roh2-lr-16": {
        "options": ["The reform is expensive to administer, and no figure is offered for what it will cost to run across the country as a whole.", "The pilot cannot attribute the reduction to the reform, because a second change in the same period provides an equally good explanation.", "One region is not the whole country, and the demand for hospital care varies with age profiles that differ between regions.", "Hospital admissions are hard to measure, and a fall in admissions may reflect a rise in day cases that never reach a ward."],
        "answer": 1,
    },
    "roh2-lr-17": {
        "options": ["Some practices are more harmful than others, and the ones employers are most likely to adopt are the ones that save the most labour.", "The absence of proof of harm is not proof of safety, and the burden of showing that something is safe has been silently reversed.", "The practice may be popular with employees, which tells you something about how it is received but nothing about its effects.", "Employers are not experts in occupational health, and a judgement of safety made from a desk is not the judgement of a clinician."],
        "answer": 1,
    },
    "roh3-lr-11": {
        "options": ["Breakfast cereals vary widely in their sugar content, so some children in the breakfast group were eating a substantially worse diet than others.", "Families that can provide a reliable breakfast also tend to have more books at home, steadier routines and more time to help with homework.", "Some children dislike eating in the morning, and forcing them to eat before school may make the morning less calm than for those who skip it.", "The test was taken in the morning, so the children who had eaten had more recent energy than the children who had eaten nothing."],
        "answer": 1,
    },
    "roh3-lr-12": {
        "options": ["The number of households in the country fell over the decade as the population aged, so the base against which the share is calculated shrank.", "The definition of a household changed in the middle of the decade to count single people living alone as separate households, which mechanically raised the ownership share.", "House prices rose faster than incomes over the decade, which made ownership harder to reach and would, if anything, push the share down.", "The government spent more on housing than the previous administration, which shows that housing was a priority but not that the policy worked."],
        "answer": 1,
    },
    "roh3-lr-13": {
        "options": ["Coffee contains caffeine, and caffeine raises the heart rate, which is at least a plausible route by which coffee might affect the heart.", "People who already have a heart condition or a family history of one may have been advised to avoid coffee, so the abstainers were the higher-risk group from the start.", "The study did not include people under 55, so it says nothing about the age group in which heart conditions most often first appear.", "Two cups is a modest amount, and the result may not hold at the higher intakes found in countries where coffee is drunk all day."],
        "answer": 1,
    },
    "roh3-lr-15": {
        "options": ["Some cyclists ride on the pavement rather than in the lanes, so the lanes are not where the injuries the city counted necessarily happened.", "The number of people cycling daily more than doubled over the same three years, and injuries per million kilometres cycled fell.", "The city's population grew over the same three years, which raises the number of people exposed to every kind of traffic injury.", "The lanes cost more per kilometre than expected, which is a reason to review the programme but not a reason to doubt the injury figures."],
        "answer": 1,
    },
    "roh3-lr-16": {
        "options": ["Some graduates work in law part-time, so the seventy per cent includes people whose connection with the profession is a few hours a week.", "The survey covered only graduates who responded to an emailed questionnaire, and graduates without law jobs were less likely to respond.", "Law salaries vary between cities, and a graduate in a small firm in a low-wage city may be earning less than a graduate elsewhere.", "The university's law programme is the largest in the country, so it produces more graduates than the market for law jobs can absorb."],
        "answer": 1,
    },
    "roh3-lr-17": {
        "options": ["The firm handled more orders in that year than in the previous one, so a rise in complaints would have been the natural outcome.", "The portal requires customers to select a category before submitting a complaint, and complaints that do not fit a category cannot be submitted.", "Some customers prefer to telephone rather than use a portal, and their calls are logged separately from the complaints in the portal.", "The portal was expensive to build, and the firm has an interest in showing the investment has produced an improvement in service."],
        "answer": 1,
    },
    "roh1-varc-01": {
        "options": ["Filled with horror or shock, as if struck by something appalling", "An extremely strong reaction of anger, indignation, or shock at something unjust", "Subject to lasting shock as a result of a disturbing experience or physical injury", "Struck with overwhelming surprise or dismay at something wholly unexpected"],
        "answer": 0,
    },
    "roh2-varc-03": {
        "options": ["A general agreement among the members of a group or between parties", "Express approval of or agreement with a proposal that has been put forward", "A proverb or short statement expressing a general truth about conduct", "An official order revoking or cancelling a law, agreement, or practice"],
        "answer": 0,
    },
    "roh2-varc-10": {
        "options": ["All the future generations of people who are yet to be born", "A large number of people or things gathered together in one place", "A person who lives a solitary life and avoids the company of others", "Money or food given to poor people, in historical or religious usage"],
        "answer": 0,
    },
    "roh3-varc-10": {
        "options": ["A temporary prohibition of an activity, usually imposed until a question is settled", "The quality of being characterized by vigorous activity, energy, and progress", "A person who is new to a subject, activity, or profession and still learning it", "A temporary alliance for combined action between political parties"],
        "answer": 0,
    },
    "roh3-varc-40": {
        "options": ["No error in the sentence as written", "'data' should take a singular verb, 'suggests'", "'collected' should be changed to 'collecting'", "'the trend' should be changed to 'a trend'"],
        "answer": 0,
    },
}

FIXES_LATE.update({
    "roh1-lr-11": {
        "options": ["Road X is the longest road in the county and carries six times the traffic of any other.", "Most accidents on Road X happen at a single junction that was rebuilt last year.", "The council's safety budget would be spent on resurfacing rather than on enforcement.", "Two other roads in the county have accident rates per vehicle-kilometre twice that of Road X."],
        "answer": 3,
    },
    "roh1-lr-12": {
        "options": ["A small number of very senior employees received large increases, which raised the mean far above the typical rise.", "The union counted only employees who are members of it, so its figure describes a subset of the staff.", "The firm's total salary bill rose by less than six per cent over the year in question.", "Most of the firm's employees were hired during the year at junior grades on the entry scale."],
        "answer": 0,
    },
    "roh2-lr-13": {
        "options": ["In the same year the city changed its recording rules so that a break-in counted as burglary only if entry was forced.", "The cameras were installed in streets that already had more police patrols than the rest of the city.", "Some residents said they felt safer after the cameras went up, which the council cites as support.", "Burglaries rose in a neighbouring city over the same year, for reasons nobody has established."],
        "answer": 0,
    },
    "roh1-lr-16": {"shortcut": "Check whether the groups compared at the end are the groups that were assigned at the start. Unequal dropout between the arms silently rebuilds both groups."},
    "roh3-lr-12": {"shortcut": "For any claim about a proportion, ask separately what happened to the numerator and to the denominator, and reject options that move the one in the wrong direction."},
})

FIXES_LATE.update({
    "roh1-lr-13": {
        "options": ["Whether other trusts in the region have introduced the same scheduling software and seen the same fall in their one-year waits.", "Whether the trust also changed the definition of a one-year wait during the year, so that more patients were reclassified as under a year.", "Whether the cost of the scheduling system was met from the trust's own capital budget or from a national fund for waiting-list work.", "Whether the trust employs more surgeons per head of population than comparable trusts elsewhere in the country."],
        "answer": 1,
    },
    "roh1-lr-15": {
        "options": ["The poll was conducted online and the magazine printed its own summary of the results alongside a feature on the four brands.", "Only readers who chose to respond were counted, and readers of a gardening magazine are not representative of people who buy secateurs.", "The magazine accepts advertising from garden-tool makers and gave the four brands equal space in the issue in which the poll appeared.", "Four brands is a small number to compare when the market for secateurs contains several dozen makers, most of them imported."],
        "answer": 1,
    },
    "roh1-lr-16": {
        "options": ["Some patients in the placebo group also improved, so the comparison between the arms rests on a difference smaller than the raw scores suggest.", "The patients who could not tolerate the drug left the trial, so the comparison at the end is between patients who tolerated it and a largely unselected placebo group.", "The trial did not last long enough to show whether the painkiller loses its effect after several months of continuous use by the same patients.", "Pain scores are subjective, and patients who expect a new drug to work may report less pain whether or not the drug is doing anything."],
        "answer": 1,
    },
    "roh1-lr-17": {
        "options": ["Its drivers receive regular training in defensive driving and the network has a lower staff turnover than the operators it is compared with.", "The railway runs far fewer train-kilometres than the operators it is being compared with, so no accident is what its exposure would predict.", "The railway has replaced much of its rolling stock over the five years, and the new trains have signalling that the old ones did not.", "The railway carried fewer passengers last year than five years ago, largely because a fare increase moved commuters onto the buses."],
        "answer": 1,
    },
    "roh2-lr-15": {
        "options": ["92 per cent is a high score for any service industry, and scores of that order usually place a firm in the top decile of its sector.", "The population surveyed consists only of customers whose problem was solved on the first call, so the score measures that group rather than customers in general.", "Support calls are expensive to run and the firm has an interest in showing that the calls it does take are resolving problems.", "Some customers prefer email to the telephone and never appear in any figure that is calculated from the calls that are made."],
        "answer": 1,
    },
    "roh2-lr-16": {
        "options": ["The reform is expensive to administer, and no figure is offered for what it will cost to run across the country as a whole.", "The pilot cannot attribute the reduction to the reform, because a second change in the same period provides an equally good explanation.", "One region is not the whole country, and the demand for hospital care varies with age profiles that differ between regions.", "Hospital admissions are hard to measure, and a fall in admissions may reflect a rise in day cases that never reach a ward."],
        "answer": 1,
    },
    "roh2-lr-17": {
        "options": ["Some practices are more harmful than others, and the ones employers are most likely to adopt are the ones that save the most labour.", "The absence of proof of harm is not proof of safety, and the burden of showing that something is safe has been silently reversed.", "The practice may be popular with employees, which tells you something about how it is received but nothing about its effects.", "Employers are not experts in occupational health, and a judgement of safety made from a desk is not the judgement of a clinician."],
        "answer": 1,
    },
    "roh3-lr-11": {
        "options": ["Breakfast cereals vary widely in their sugar content, so some children in the breakfast group were eating a substantially worse diet than others.", "Families that can provide a reliable breakfast also tend to have more books at home, steadier routines and more time to help with homework.", "Some children dislike eating in the morning, and forcing them to eat before school may make the morning less calm than for those who skip it.", "The test was taken in the morning, so the children who had eaten had more recent energy than the children who had eaten nothing."],
        "answer": 1,
    },
    "roh3-lr-12": {
        "options": ["The number of households in the country fell over the decade as the population aged, so the base against which the share is calculated shrank.", "The definition of a household changed in the middle of the decade to count single people living alone as separate households, which mechanically raised the ownership share.", "House prices rose faster than incomes over the decade, which made ownership harder to reach and would, if anything, push the share down.", "The government spent more on housing than the previous administration, which shows that housing was a priority but not that the policy worked."],
        "answer": 1,
    },
    "roh3-lr-13": {
        "options": ["Coffee contains caffeine, and caffeine raises the heart rate, which is at least a plausible route by which coffee might affect the heart.", "People who already have a heart condition or a family history of one may have been advised to avoid coffee, so the abstainers were the higher-risk group from the start.", "The study did not include people under 55, so it says nothing about the age group in which heart conditions most often first appear.", "Two cups is a modest amount, and the result may not hold at the higher intakes found in countries where coffee is drunk all day."],
        "answer": 1,
    },
    "roh3-lr-15": {
        "options": ["Some cyclists ride on the pavement rather than in the lanes, so the lanes are not where the injuries the city counted necessarily happened.", "The number of people cycling daily more than doubled over the same three years, and injuries per million kilometres cycled fell.", "The city's population grew over the same three years, which raises the number of people exposed to every kind of traffic injury.", "The lanes cost more per kilometre than expected, which is a reason to review the programme but not a reason to doubt the injury figures."],
        "answer": 1,
    },
    "roh3-lr-16": {
        "options": ["Some graduates work in law part-time, so the seventy per cent includes people whose connection with the profession is a few hours a week.", "The survey covered only graduates who responded to an emailed questionnaire, and graduates without law jobs were less likely to respond.", "Law salaries vary between cities, and a graduate in a small firm in a low-wage city may be earning less than a graduate elsewhere.", "The university's law programme is the largest in the country, so it produces more graduates than the market for law jobs can absorb."],
        "answer": 1,
    },
    "roh3-lr-17": {
        "options": ["The firm handled more orders in that year than in the previous one, so a rise in complaints would have been the natural outcome.", "The portal requires customers to select a category before submitting a complaint, and complaints that do not fit a category cannot be submitted.", "Some customers prefer to telephone rather than use a portal, and their calls are logged separately from the complaints in the portal.", "The portal was expensive to build, and the firm has an interest in showing the investment has produced an improvement in service."],
        "answer": 1,
    },
})

# ================================================================== #
# Three rohtak-03 QA items that shipped in the papers while every gate
# was green. Each is repaired from its own statement, not relabelled.
# ================================================================== #
FIXES_LATE.update({
    # Every option was priced in rupees on a question about a town's
    # population, and the stem contradicted itself: 1,38,000 next year with
    # 15% growth implies 1,20,000 today, not the 92%-of figure it also gave.
    # Rebuilt around the one relation that holds: today grows by 15% to
    # 1,38,000, so today is 1,38,000 / 1.15 = 1,20,000.
    "roh3-qa-02": {
        "prompt": "A town's population grows by 15% every year. Next year it "
                  "is projected to be 1,38,000. What is the town's population "
                  "today?",
        "options": ["1,20,000", "1,26,960", "1,58,700", "1,17,300"],
        "answer": 0,
        "explanation": "Next year's figure is this year's increased by 15%, so "
                       "this year's is next year's divided by 1.15: "
                       "1,38,000 / 1.15 = 1,20,000. Multiplying by 0.85 "
                       "instead subtracts 15% of the WRONG base.",
        "shortcut": "To undo a 15% rise, divide by 1.15 -- do not subtract 15%.",
        "trap": "1,17,300 is 1,38,000 less 15%, which removes 15% of next "
                "year's larger figure instead of finding the smaller base it "
                "grew from.",
    },
    # The third option read "₹-20 more": a minus sign and the word "more" in
    # one answer, which no candidate can interpret.
    "roh3-qa-07": {
        "options": ["₹20 less", "₹50 less", "₹20 more", "the same as ₹500"],
        "answer": 0,
        "trap": "A 20% rise and a 20% fall do not cancel: the fall is taken "
                "on the larger, increased price, so the final figure sits "
                "below the start.",
    },
    # The stem gave a rate for the upgraded line but none for the first
    # stage, so the first 12 cartons had no time attached and no answer
    # followed from it. Both rates are now stated and the key is derived.
    "roh3-qa-12": {
        "prompt": "A production line must pack 40 cartons to close a run. For "
                  "the first 12 cartons it packs 2 cartons a day. It is then "
                  "upgraded and packs 3 cartons a day. At the end of which day "
                  "does the run close?",
        "options": ["Day 15", "Day 16", "Day 17", "Day 18"],
        "answer": 1,
        "answerText": "Day 16",
        "explanation": "Two stages. The first 12 cartons at 2 a day take "
                       "12 / 2 = 6 days. The remaining 28 at 3 a day take "
                       "28 / 3 = 9 full days with 1 carton left, so 10 days "
                       "once the last part-day is counted. The run closes at "
                       "the end of day 6 + 10 = 16.",
        "shortcut": "Cost each stage separately and round the second one up: "
                    "a part-packed day still closes at the end of that day.",
        "trap": "Rounding 28 / 3 down to 9 loses the leftover carton and "
                "closes the run on day 15, a day early.",
    },
})

# ================================================================== #
# pct1-mcq-24 shipped with the wrong key. The stem gives 40% + 30% away,
# takes half of the remaining 30% for administration, so reserves are the
# other 15%, and 15% = ₹1,50,000 puts the budget at exactly ₹10,00,000. The
# stored key pointed at ₹15,00,000 and the stored working reached ₹10,00,000
# and then stopped -- the two never met, and no gate compared them until the
# Rohtak rebuild drew this item into a paper.
# ================================================================== #
FIXES_LATE.update({
    "pct1-mcq-24": {
        "options": ["₹10,00,000", "₹15,00,000", "₹12,00,000", "₹20,00,000"],
        "answer": 0,
        "explanation": "Key Concept: the shares are taken in order, so each "
                       "percentage applies to what is still there.\n"
                       "Step-by-Step Solution: R&D and marketing take "
                       "40% + 30% = 70%, leaving 30%. Administration takes half "
                       "of that, 15%, so reserves are the remaining 15%. Since "
                       "15% of the budget is ₹1,50,000, the budget is "
                       "1,50,000 / 0.15 = ₹10,00,000. Check: 40% is ₹4,00,000, "
                       "30% is ₹3,00,000, administration is ₹1,50,000, and "
                       "₹4,00,000 + ₹3,00,000 + ₹1,50,000 + ₹1,50,000 = "
                       "₹10,00,000.",
        "shortcut": "The last share is 15% of the total, so divide the reserve "
                    "figure by 0.15.",
        "trap": "₹15,00,000 is the budget if reserves were thought to be 10% "
                "of the total. Administration takes half the remainder, which "
                "is 15%, not 20%.",
    },
})

# ================================================================== #
# Six critical-reasoning items whose keyed option was the full explanation
# while the three distractors were one-line throwaways. Measured against the
# others the key ran 1.5x to 1.9x longer, so a candidate could score by
# picking the longest option without reading the argument. The key text is
# untouched -- it is the correct answer and was written first; the three
# decoys are rewritten to comparable weight so length carries no signal.
# ================================================================== #
FIXES_LATE.update({
    "cr-06-06": {"options": ["Online orders are small and are delivered individually, so the delivery and packaging cost per rupee of sales is far higher than in stores, and the migrating customers took their high-margin store purchases with them.", "Online prices are set to match store prices exactly, so the channel attracts customers who would have paid the same amount at a store counter.", "The retailer opened several new stores during the year, extending its reach into two regions it had not previously served.", "Online customers return fewer items than store customers do, which the operations team reads as a sign that its sizing guidance has improved."]},
    "cr-03-10": {"options": ["The number of households in the country fell slightly over the decade, as the population aged and adult children increasingly stayed in the family home.", "The government spent more on housing than the previous administration did, funding a programme of grants to first-time buyers.", "House prices rose faster than average incomes over the decade, particularly in the largest cities.", "The definition of a household changed in the middle of the decade to count single people living alone as separate households, which mechanically raised the ownership share."]},
    "cr-09-02": {"options": ["The larger, longer study is better able to separate the effect from confounding and chance, so reporting only the first study's larger figure gives the impression of a stronger finding than the evidence supports.", "Surveys of this kind are always unreliable, and no newspaper should report their findings at all.", "The first study was published earlier in the year, and the newspaper prefers to report findings as soon as they appear.", "The second study's authors are better known in the field, and their institution has a longer record of funding in the area."]},
    "cr-03-03": {"options": ["A small number of very senior employees received large increases, which raised the mean far more than the typical employee's rise.", "The union counted only employees who are members of the union, while the firm counts every person on its payroll.", "The firm made an arithmetic error when it computed the average and has since corrected the figure.", "The firm hired many new employees during the year at higher starting salaries than existing staff."]},
    # The key here is a long disjunctive sentence, so its decoys have to be
    # substantial too -- at 1.9x the longest of them, length still gave the
    # answer away. The decoys are now full sentences of comparable weight.
    "cr-04-05": {"options": [
        "Either employers absorbed the increase, passed it on in prices, or made "
        "offsetting savings elsewhere, since the same number of people are "
        "working fewer total hours at higher hourly pay is not the pattern shown.",
        "Raising the minimum wage never reduces employment in any sector, and "
        "this episode confirms that general rule for all low-wage labour markets.",
        "Workers in the covered sectors now earn more per hour than workers in "
        "the sectors the minimum wage does not reach, which narrows the gap "
        "between the two groups over the course of the year.",
        "The policy had no economic effect at all, since employment in the "
        "covered sectors did not change and average hourly earnings moved only "
        "as far as the wage floor itself required them to."]},
    "cr-03-07": {"options": ["The patients who could not tolerate the drug left the trial, so the comparison at the end is between patients who tolerated it and a largely unselected placebo group.", "Some patients in the placebo group also improved during the trial, which suggests the placebo was partly effective.", "The trial did not last long enough to establish whether the improvement persists after the drug is stopped.", "Pain scores are subjective, and patients may have reported improvements because they expected them."]},
})

# A shallow dict merge is not enough: the same id can appear in both dicts, one
# carrying the balanced options and the other a rewritten shortcut, and a plain
# update would throw the first away. Merge per id, field by field.
FIXES = {k: dict(v) for k, v in FIXES.items()}
for _qid, _patch in FIXES_LATE.items():
    FIXES.setdefault(_qid, {}).update(_patch)
del _qid, _patch

