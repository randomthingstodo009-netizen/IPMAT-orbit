#!/usr/bin/env python3
"""Import the CAT PYQ text exports migrated to dropbox/ as the site's test-bank add-on.

The source exports are kept outside Git. The generated in-app bank lives in
src/cat-pyq-data.js; rerun this importer after replacing the Dropbox copies.
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "dropbox"
OUT = ROOT / "src" / "cat-pyq-data.js"

FILES = {
    2020: "CAT PYQ 2020.txt",
    2021: "CAT PYQ 2021.txt",
    2023: "CAT PYQ 2023.txt",
    2024: "CAT PYQ 2024.txt",
}
FILE_2025 = "CAT PYQ 2025 all slots.txt"
SECTION_LABELS = {
    "varc": ("VARC", "Verbal Ability & Reading Comprehension"),
    "dilr": ("DILR", "Data Interpretation & Logical Reasoning"),
    "qa": ("QA", "Quantitative Aptitude"),
}
EXPLANATION = "Answer key transcribed from the supplied CAT PYQ source. A worked solution was not included in that export."

# The supplied CAT 2020 export omits this inline key even though it preserves
# the full question, passage and options. The answer is independently confirmed
# by Arun Sharma Academy and 2IIM, and follows directly from the set constraints.
# Keep the source-text guard so a future parser/source change cannot misapply it.
# Correct math typography that the source PDF's OCR/text layer flattens. These
# overrides are guarded by stable question text so a changed source cannot be
# silently rewritten as though it were the same item.
PROMPT_OVERRIDES = {
    "cat-pyq-2023-qa-01": ("If x and y are real numbers", "If x and y are real numbers such that x² + (x − 2y − 1)² = −4y(x + y), then the value of x − 2y is"),
    "cat-pyq-2023-qa-02": ("If 5 x + 9", "If √(5x + 9) + √(5x − 9) = 3(2 + √2), then √(10x + 9) is equal to"),
    "cat-pyq-2023-qa-03": ("least positive integer such that 168", "Let n be the least positive integer such that 168 is a factor of 1134ⁿ. If m is the least positive integer such that 1134ⁿ is a factor of 168ᵐ, then m + n equals"),
    "cat-pyq-2023-qa-04": ("x 2 + 12 = 4 and", "If x and y are positive real numbers such that logₓ(x² + 12) = 4 and 3 logᵧ x = 1, then x + y equals"),
    "cat-pyq-2023-qa-05": ("integer solutions of equation", "The number of integer solutions of the equation 2|x|(x² + 1) = 5x² is"),
    "cat-pyq-2023-qa-06": ("The equation x 3", "The equation x³ + (2r + 1)x² + (4r − 1)x + 2 = 0 has −2 as one of the roots. If the other two roots are real, then the minimum possible non-negative integer value of r is"),
    "cat-pyq-2023-qa-07": ("two distinct roots of the equation", "Let α and β be the two distinct roots of 2x² − 6x + k = 0, such that α + β and αβ are the distinct roots of x² + px + p = 0. Then the value of 8(k − p) is"),
    "cat-pyq-2023-qa-17": ("circle x 2 + y 2", "Let C be the circle x² + y² + 4x − 6y − 3 = 0, and L be the locus of the point of intersection of a pair of tangents to C with the angle between the two tangents equal to 60°. Then the point at which L touches the line x = 6 is"),
    "cat-pyq-2023-qa-21": ("positive and distinct real numbers", "For some positive and distinct real numbers x, y, and z, if 1/(√y + √z) is the arithmetic mean of 1/(√x + √z) and 1/(√x + √y), then the relationship which will always hold true is"),
    "cat-pyq-2020-qa-05": ("If log4 5", "If log₄ 5 = (log₄ y)(log₆ √5), then y equals"),
    "cat-pyq-2021-dilr-15": ("What is the correct sequence of number of papers written by B, C, E and G", "What is the correct sequence of number of papers written by B, C, E and G, respectively?"),
    "cat-pyq-2021-dilr-20": ("Which of the following is the correct sequence of number of papers by authors", "Which of the following is the correct sequence of number of papers by authors from Automation, Manufacturing and Logistics areas, respectively?"),
    "cat-pyq-2020-qa-06": ("number of real-valued solutions of the equation", "The number of real-valued solutions of the equation 2ˣ + 2⁻ˣ = 2 − (x − 2)² is"),
    "cat-pyq-2020-qa-11": ("number of distinct real roots of the equation", "The number of distinct real roots of the equation (x + 1/x)² − 3(x + 1/x) + 2 = 0 equals"),
    "cat-pyq-2020-qa-09": ("4096", "If x = 4096⁽⁷⁺⁴√³⁾, then which of the following equals 64?"),
    "cat-pyq-2020-qa-13": ("Among 100 students", "Among 100 students, x₁ have birthdays in January, x₂ have birthdays in February, and so on. If x₀ = max(x₁, x₂, …, x₁₂), then the smallest possible value of x₀ is"),
    "cat-pyq-2020-qa-15": ("distinct positive integer-valued solutions", "How many distinct positive integer-valued solutions exist to the equation (x² − 7x + 11)^(x² − 13x + 42) = 1?"),
    "cat-pyq-2020-qa-21": ("If y is a negative number such that", "If y is a negative number such that 2^(y² log₃ 5) = 5^(log₂ 3), then y equals"),
    "cat-pyq-2021-qa-04": ("If 5 - log10 root", "If 5 − log₁₀√(1 + x) + 4 log₁₀√(1 − x) = log₁₀(1 / √(1 − x²)), then 100x equals"),
    "cat-pyq-2021-qa-08": ("|x2 - 4 x - 13|", "If r is a constant such that |x² − 4x − 13| = r has exactly three distinct real roots, then the value of r is"),
    "cat-pyq-2021-qa-22": ("If x0 = 1, x1 = 2", "If x₀ = 1, x₁ = 2, and xₙ₊₂ = (1 + xₙ₊₁) / xₙ, n = 0, 1, 2, 3, …, then x₂₀₂₁ is equal to?"),
    "cat-pyq-2024-qa-01": ("area, in sq. units", "In the XY-plane, the area, in sq. units, of the region defined by the inequalities y ≥ x + 4 and −4 ≤ x² + y² + 4(x − y) ≤ 0 is"),
    "cat-pyq-2024-qa-02": ("sum of all real values of k", "The sum of all real values of k for which (1/8)ᵏ × (1/32768)^(1/3) = (1/8) × (1/32768)^(1/k), is"),
    "cat-pyq-2024-qa-05": ("For any natural number n", "For any natural number n, let aₙ = ⌊√n⌋, the largest integer not exceeding √n. Then the value of a₁ + a₂ + ⋯ + a₅₀ is"),
    "cat-pyq-2024-qa-07": ("positive real number", "If x is a positive real number such that 4 log₁₀ x + 4 log₁₀₀ x + 8 log₁₀₀₀ x = 13, then the greatest integer not exceeding x is"),
    "cat-pyq-2024-qa-08": ("positive square root of 29", "If a + b√n is the positive square root of 29 − 12√5, where a and b are integers and n is a natural number, then the maximum possible value of a + b + n is"),
    "cat-pyq-2024-qa-10": ("real numbers satisfying", "Let x, y, and z be real numbers satisfying 4(x² + y² + z²) = a and 4(x − y − z) = 3 + a. Then a equals"),
    "cat-pyq-2024-qa-17": ("common negative root", "If the equations x² + mx + 9 = 0, x² + nx + 17 = 0, and x² + (m + n)x + 35 = 0 have a common negative root, then the value of 2m + 3n is"),
    "cat-pyq-2024-qa-19": ("arithmetic progression", "Suppose x₁, x₂, x₃, …, x₁₀₀ are in arithmetic progression such that x₅ = −4 and 2x₆ + 2x₉ = x₁₁ + x₁₃. Then x₁₀₀ equals"),
    "cat-pyq-2024-qa-22": ("When 10100 is divided by 7", "When 10¹⁰⁰ is divided by 7, the remainder is"),
}

# Some table cells were dropped by the supplied PDF text extraction. Recover
# only the data needed to make those question sets answerable, and label any
# secondary-source reconstruction explicitly in the rendered caselet.
PASSAGE_APPEND_OVERRIDES = {
    "cat-pyq-2020-dilr-01": (
        "The partial information related to the ratings of the drivers",
        "Reconstructed driver-rating table (the supplied export omitted the table; values were transcribed from the secondary Apti4all table image and are not official IIM verification):\n"
        "Driver | P1 | P2 | P3 | P4 | P5 | Fixed payment | Bonus per rating point\n"
        "Arun | — | — | — | 4 | — | ₹1000 | ₹250\n"
        "Barun | 3 | — | — | — | — | ₹1200 | ₹200\n"
        "Chandan | — | — | 2 | — | — | ₹1400 | ₹100\n"
        "Damodaran | — | 3 | — | — | — | ₹1300 | ₹150\n"
        "Eman | — | — | — | — | 2 | ₹1100 | ₹200."
    ),
    "cat-pyq-2020-dilr-11": (
        "The marks obtained by six students in the examination are given in the table below",
        "Reconstructed marks table (the supplied export omitted the exhibit; values were transcribed from secondary CAT 2020 DILR table images and are not official IIM verification):\n"
        "Student | English | Hindi | Mathematics | Science | Social Science\n"
        "Alva | 80 | 75 | 70 | 75 | 60\n"
        "Bithi | 90 | 80 | 55 | 85 | 85\n"
        "Carl | 75 | 80 | 90 | 100 | 90\n"
        "Deep | 70 | 90 | 100 | 90 | 80\n"
        "Esha | 80 | 85 | 95 | 60 | 55\n"
        "Foni | 83 | 72 | 78 | 88 | 83."
    ),
    "cat-pyq-2021-dilr-05": (
        "Partial information about the number of friends",
        "Reconstructed count table (the supplied text export omitted several cells; counts were restored from the available secondary-source table/solution evidence and checked against the remaining source text. This is not official IIM verification):\n"
        "Person — friends, acquaintances, strangers\n"
        "Amudha — 1, 1, 4\n"
        "Bharatan — 1, 1, 4\n"
        "Chandran — 1, 1, 4\n"
        "Dhinesh — 2, 2, 2\n"
        "Ezhil — 3, 2, 1\n"
        "Fani — 1, 2, 3\n"
        "Gowtham — 1, 3, 2."
    ),
    "cat-pyq-2021-dilr-11": (
        "The amount, in rupees, received from sales (revenue)",
        "For clarity, the source's cost-plus-profit rule gives unit sale revenues of ₹12 for mango smoothie, "
        "₹11 for apple smoothie, ₹10 for banana smoothie, ₹19 for mixed-fruit smoothie and ₹12 for fruit salad.\n"
        "Hourly revenue table transcribed from the supplied text export (Ganga, Kaveri, Narmada): "
        "Hour 1 — ₹23, ₹19, ₹31; "
        "Hour 2 — ₹21, ₹22, ₹21; Hour 3 — ₹29, ₹30, ₹23; Hour 4 — ₹30, ₹27, ₹22.\n"
        "In the last hour, leftover raw materials are sold for one rupee less than their unit cost."
    ),
}

CAT2020_DRIVER_PROOF = (
    "Enumerating integer 1–5 rating vectors that fit the recovered partial table, require exactly one 5 for Arun/Barun and two 5s for Chandan, and never repeat any rating three times gives the following checks. Damodaran's no-bonus maximum is (1,3,4,5,5), total 18 and average 3.6. Eman's minimum bonus-eligible vector is (5,3,3,2,2), average 3. For all drivers bonus-eligible, the minimum attainable payments are Arun ₹1800, Barun ₹1800, Chandan ₹1740, Damodaran ₹1750, Eman ₹1700; the maximums are ₹1950, ₹1960, ₹1800, ₹1930 and ₹1900, respectively. Bonus requires at least one 5 and no 1. These are exhaustive checks of the stated rating constraints. "
)
CAT2020_MARKS_PROOF = (
    "Applying the award rule to each possible one- or two-subject absence, together with the attendance totals and the two Hindi/Science conditions, leaves exactly two assignments: Carl misses Mathematics only; Esha misses English only; Foni misses English and Social Science; Bithi misses Science and Social Science; and Alva/Deep split Hindi-only versus Hindi+Science in either order. Both assignments satisfy the best-three/best-two average rule against the reconstructed marks table. The four fixed absence patterns and the Alva/Deep swap produce the answers below. The missing table was recovered from secondary images; this is not official verification. "
)
CAT2021_SMOOTHIE_PROOF = (
    "Unit sale revenues are ₹12 (mango smoothie), ₹11 (apple smoothie), ₹10 (banana smoothie), "
    "₹19 (mixed-fruit smoothie), and ₹12 (fruit salad). Combining these products with the four "
    "hourly revenue totals and the permitted two one-unit leftovers gives these exhaustive daily cases: "
    "Ganga sells (apple+mango smoothies or apple smoothie+fruit salad), then apple+banana smoothies, "
    "then banana+mixed-fruit smoothies, and finally fruit salad+mango smoothie; her leftovers are "
    "mango and milk. Kaveri sells mixed-fruit smoothie, then banana smoothie+fruit salad, then "
    "apple+mixed-fruit smoothies, and finally either apple+banana smoothies (mango+milk leftover) "
    "or banana smoothie+fruit salad (apple+milk leftover). Narmada sells fruit salad+mixed-fruit "
    "smoothie, then apple+banana smoothies, then apple smoothie+fruit salad, and finally mixed-fruit "
    "smoothie; her leftovers are mango and apple. No banana is leftover. "
)
CAT2021_NETWORK_PROOF = (
    "The recovered count table gives friend/acquaintance/stranger degrees: Amudha 1/1/4, "
    "Bharatan 1/1/4, Chandran 1/1/4, Dhinesh 2/2/2, Ezhil 3/2/1, Fani 1/2/3, Gowtham 1/3/2. "
    "Applying the mutual-stranger, friendship, and Amudha/Bharatan swap constraints to all 21 "
    "unordered pairs yields one consistent relation map: Amudha is friends with Ezhil, acquainted "
    "with Dhinesh, and strangers with Bharatan, Chandran, Fani and Gowtham; Bharatan is friends "
    "with Dhinesh, acquainted with Ezhil, and strangers with Amudha, Chandran, Fani and Gowtham; "
    "Chandran is friends with Gowtham, acquainted with Fani, and strangers with Amudha, Bharatan, "
    "Dhinesh and Ezhil; Dhinesh is friends with Bharatan and Ezhil, acquainted with Amudha and "
    "Gowtham, and strangers with Chandran and Fani; Ezhil is friends with Amudha, Dhinesh and Fani, "
    "acquainted with Bharatan and Gowtham, and a stranger to Chandran; Fani is friends with Ezhil, "
    "acquainted with Chandran and Gowtham, and strangers with Amudha, Bharatan and Dhinesh; "
    "Gowtham is friends with Chandran, acquainted with Dhinesh, Ezhil and Fani, and strangers with "
    "Amudha and Bharatan. The result is independently solved from the recovered counts and constraints. "
)
CAT2021_JOURNAL_PROOF = (
    "Let S=A+D+G+H and T=B+C+E+F. Since S=2T and S+T=18, T=6 and S=12. F=1; C=E and "
    "E has consecutive-issue papers, so C=E≥2. With B≥1, T forces C=E=2 and B=1; the cap of "
    "three papers then makes A,D,G,H each 3. The country/area rules assign A,G to Automation, "
    "D,C to Manufacturing, and B,F,E,H to Logistics; A,G,B,F are Indian, while D,H are Japanese "
    "and C,E Chinese. A has Jan/Apr/Jul and H has the same issues; D has Jan/Apr/Oct; B has April; "
    "F has October; and G, which cannot share an issue with B, has Jan/Jul/Oct. Issue capacities "
    "then force E to April/July and C to January/October (the only consecutive/nonconsecutive "
    "pairing that fills the 5,5,4,4 issue totals). The resulting area totals are Automation 6, "
    "Manufacturing 5, Logistics 7. "
)
CAT2023_FACULTY_PROOF = (
    "Use the fixed candidate ballots P→R, Q→S, R→Q and S→P. Testing department placements "
    "against the four vote totals, one O&Q candidate, the two-candidate cap, and the same-vote "
    "rule for non-candidates leaves two layouts: P,Q in M&S and R in O&Q/S in B&H, or P,Q in "
    "M&S and S in O&Q/R in B&H. In both, the non-candidate blocs are F&A→Q (9 votes), "
    "M&S→R (5), O&Q→Q (4), B&H→P (2). Adding candidate ballots gives P=3, Q=14, R=6, S=1. "
)
CAT2023_HOUSING_PROOF = (
    "Exhausting the 12 occupied/vacant statuses under the row-1, empty-E-column and D/F "
    "occupancy rules, then applying the road/neighbor pricing formula and the single YY parking "
    "space, leaves two layouts. Both have B1, A2, C2, D2 and F1 occupied; F2 is vacant or occupied. "
    "In both, the three vacant XX houses A1, C1 and B2 quote 16, 21 and 24 lakhs. E1 has the "
    "only YY parking space and quotes 15. With F2 vacant, E2/F2 quote 18/18; with F2 occupied, "
    "E2 quotes 21. Thus row 2 has either three or two vacant houses, and both B1 and D2 are "
    "definitely occupied. This is an independent case enumeration against the secondary-source "
    "reconstruction; the original accepted-key issue remains disclosed. "
)
CAT2023_RATINGS_PROOF = (
    "Applying each worker's exact mean, median, mode and range to the five ratings, the supplied "
    "1/5 clues, and each restaurant's row total yields a unique matrix (columns U,V,W,X,Y): "
    "R1 1,4,5,3,4; R2 2,2,1,5,1; R3 4,4,5,5,1; R4 2,4,4,1,3; R5 2,5,2,4,4. "
    "Every row sums to its stated total (17,11,19,14,17), and all column summary statistics "
    "match the passage. "
)
CAT2023_VISA_PROOF = (
    "There are 200 applications, so 5 US applicants per slot and 5 per slot across UK, Schengen "
    "and Others. The named 9:15 Schengen trio forces at least 3 Schengen per slot; the named "
    "9:30 Others pair forces at least 2 Others. Therefore UK=0, Schengen=3 and Others=2 per slot. "
    "For Schengen, the third 9:00 applicant starts at 9:00+t and finishes at 9:00+2t. Ira starts "
    "at 9:20 and Vijay at 9:25, so 9:00+2t=9:25 and t=12.5 minutes. Nandini takes Ira's counter "
    "at 9:32.5 and finishes at 9:45. At 9:20 the 9:15 Others pair must have cleared its two "
    "counters, so Others service p≤5 minutes. There are 40 Others applicants total, hence their "
    "maximum aggregate processing time is 40×5=200 minutes. Mahira and Osman start at 9:30 and "
    "finish by 9:35. For US, 5 arrive every 15 minutes and 4 counters process one each per 10 "
    "minutes; the last-slot start times are 1:45, 1:45, 1:45, 1:50 and 1:55, so the final one ends "
    "at 2:05 pm. "
)

CAT2024_ELECTION_CASE = (
    "CAT 2024 Slot 1 DILR — shared election caselet reconstructed in normalized form from the supplied CAT PYQ text export; "
    "the source text was present but detached by the parser. Secondary Apti4all cross-check; not official IIM verification.\n\n"
    "Two students, Amiya and Ramya, are the only candidates for class representative. Students vote "
    "based on the intensity and type of campaigns. A staid campaign has level 1; a vigorous campaign "
    "has level 2. Campaigns either focus on issues or attack the other candidate.\n\n"
    "If both campaigns focus on issues, turnout is 20 times the sum of their campaign levels, as a "
    "percentage. For example, two vigorous campaigns produce 20×(2+2)=80% turnout. Among voters, "
    "vote shares are proportional to the campaign levels: if Amiya is staid and Ramya vigorous, their "
    "shares are 1/3 and 2/3.\n\n"
    "If Amiya attacks while Ramya focuses on issues, 10% of the students who would otherwise vote for "
    "Amiya switch to Ramya and another 10% of Amiya's would-be voters abstain. If Ramya attacks while "
    "Amiya focuses on issues, 20% of Ramya's would-be voters switch to Amiya and another 5% abstain. "
    "If both attack, 10% of the students who would otherwise vote for each candidate if both campaigns focused on issues do not vote at all."
)

CAT2024_QUIET_CASE = (
    "CAT 2024 Slot 1 DILR — shared QUIET tournament caselet reconstructed in normalized form from the supplied CAT PYQ text export; "
    "the source text was present but detached by the parser. Secondary Apti4all cross-check; not official IIM verification.\n\n"
    "The game of QUIET is played between two teams. Six teams, numbered 1–6, play in a tournament and "
    "are divided equally into two groups. Each team plays every other team in its group once and each "
    "team in the other group exactly twice. The tournament has several rounds, each consisting of a few "
    "games; every team plays exactly one game in each round.\n\n"
    "Additional schedule facts: (1) Each team plays a team from the other group in Round 8. (2) The "
    "match-ups in Rounds 4 and 7 are identical, and those in Rounds 5 and 8 are identical. (3) Team 4 "
    "plays Team 6 in both Rounds 1 and 2. (4) Team 1 plays Team 5 only once, in Round 2. (5) Team 3 "
    "plays Team 4 in Round 3; Team 1 plays Team 6 in Round 6. (6) In Round 8, Team 3 plays Team 6 "
    "and Team 2 plays Team 5."
)

# Explicit question ranges for source passages/caselets. Text extraction can
# attach an exhibit appendix only to the first question or drop later items'
# shared passage, so propagate the first complete passage throughout the set.
SHARED_PASSAGE_RANGES = {
    (2020, "varc"): [(1, 5, 1), (6, 9, 6), (10, 13, 10), (14, 18, 14)],
    (2020, "dilr"): [(1, 4, 1), (5, 10, 5), (11, 16, 11), (17, 20, 17), (21, 24, 21)],
    (2021, "varc"): [(1, 4, 1), (5, 8, 5), (9, 12, 9), (13, 16, 13)],
    (2021, "dilr"): [(1, 4, 1), (5, 10, 5), (11, 14, 11), (15, 20, 15)],
    (2023, "varc"): [(1, 4, 1), (5, 8, 5), (9, 12, 9), (13, 16, 13)],
    (2023, "dilr"): [(1, 5, 1), (6, 10, 6), (11, 15, 11), (16, 20, 16)],
    (2024, "varc"): [(1, 4, 1), (6, 9, 6), (14, 17, 14), (18, 21, 18)],
    (2024, "dilr"): [(1, 4, 1), (5, 9, 5), (10, 14, 10), (15, 18, 15), (19, 22, 19)],
}

EXPLANATION_OVERRIDES = {
    "cat-pyq-2020-qa-01": {
        "prompt_contains": "product of their digits is more than 2 but less than 7",
        "expected_answer_text": "21",
        "explanation": (
            "The digit product must be 3, 4, 5, or 6. The unordered digit multisets are "
            "(1,1,3), (1,1,4), (1,2,2), (1,1,5), (1,1,6), and (1,2,3), giving "
            "3+3+3+3+3+6=21 permutations. All digits are nonzero, so each permutation is a three-digit number."
        ),
    },
    "cat-pyq-2020-qa-02": {
        "prompt_contains": "f(5 + x) = f(5 - x)",
        "expected_answer": 3,
        "explanation": (
            "The identity makes f symmetric about x=5: whenever r is a root, 10−r is also a root. "
            "The four distinct roots therefore form two reflected pairs, each summing to 10. Their total is 20 (choice D)."
        ),
    },
    "cat-pyq-2020-qa-03": {
        "prompt_contains": "Veeru invested Rs 10000 at 5% simple annual interest",
        "expected_answer_text": "12",
        "explanation": (
            "After t years, Veeru has 10000+500t. For t≥2, Joy has 8000[1+0.10(t−2)]. "
            "Equating gives 10000+500t=6400+800t, so t=12 years. At that point both balances are Rs.16,000."
        ),
    },
    "cat-pyq-2020-qa-04": {
        "prompt_contains": "train travelled at one-thirds of its usual speed",
        "expected_answer": 1,
        "explanation": (
            "If the scheduled one-way time at usual speed is T, travelling at one-third speed takes 3T. "
            "The 30-minute delay means 2T=30, so T=15 minutes. On the return, 5 minutes of usual speed "
            "covers one-third of the route; after the 4-minute stop, the remaining two-thirds must be covered "
            "in 6 minutes. That requires 5/3 of usual speed, a 66.7% increase, nearest 67% (choice B)."
        ),
    },
    "cat-pyq-2020-qa-05": {
        "prompt_contains": "log₄ 5 = (log₄ y)(log₆ √5)",
        "expected_answer_text": "36",
        "explanation": (
            "Since log₆√5=(1/2)log₆5, the equation gives log₄y=2(log₄5)/(log₆5). "
            "The ratio (log₄5)/(log₆5)=log₄6, so log₄y=2log₄6=log₄36 and y=36."
        ),
    },
    "cat-pyq-2020-qa-07": {
        "prompt_contains": "After meeting each other, they take 45 minutes and 20 minutes",
        "expected_answer": 0,
        "explanation": (
            "Let the speeds be u=60 and v, and let the distances they travelled before meeting be d₁,d₂. "
            "Equal departure times give d₁/d₂=u/v. Their post-meeting times are d₂/u=45 and d₁/v=20 minutes, "
            "so 45/20=(v/u)². Thus v/u=3/2 and v=90 km/h (choice A)."
        ),
    },
    "cat-pyq-2020-qa-08": {
        "prompt_contains": "sum of A and the mean of B and C is 5",
        "expected_answer": 0,
        "explanation": (
            "The two conditions become 2A+B+C=10 and A+2B+C=14. Subtracting gives B−A=4. "
            "Substitute B=A+4 into the first equation: 3A+C=6. Since A and C are positive integers, "
            "A=1, C=3, and B=5. Therefore A+B=6 (choice A)."
        ),
    },
    "cat-pyq-2020-qa-12": {
        "prompt_contains": "spent Rs 50000 to purchase a desktop computer",
        "expected_answer_text": "20000",
        "explanation": (
            "The overall profit is 2% of Rs.50,000, or Rs.1,000. If the desktop cost x, the laptop cost "
            "50,000−x, and net profit is 0.20x−0.10(50,000−x). Setting this equal to 1,000 gives "
            "0.30x=6,000, so the desktop cost Rs.20,000."
        ),
    },
    "cat-pyq-2020-qa-13": {
        "prompt_contains": "Among 100 students",
        "expected_answer": 3,
        "explanation": (
            "There are 12 months, so by the pigeonhole principle some month must have at least "
            "ceil(100/12)=9 birthdays. This bound is attainable by putting 9 birthdays in four months "
            "and 8 in each of the other eight months (36+64=100). The minimum possible maximum is 9 (choice D)."
        ),
    },
    "cat-pyq-2020-qa-14": {
        "prompt_contains": "train came from behind them and crossed them in 90 and 100 seconds",
        "expected_answer": 1,
        "explanation": (
            "Let the train length be L metres. Its relative speeds against the 2 km/h and 4 km/h walkers "
            "are L/90 and L/100 m/s; their difference is 2 km/h=5/9 m/s. Hence L(1/90−1/100)=5/9, "
            "so L=500 m. The train speed is 500/90+2 km/h=22 km/h=55/9 m/s, and crossing a post takes "
            "500÷(55/9)=81.82 seconds, nearest 82 (choice B)."
        ),
    },
    "cat-pyq-2020-qa-16": {
        "prompt_contains": "area of the region satisfying the inequalities",
        "expected_answer_text": "3",
        "explanation": (
            "The inequality |x|−y≤1 is y≥|x|−1. For each 0≤y≤1, this gives "
            "−(y+1)≤x≤y+1, a horizontal width 2(y+1). The area is ∫₀¹2(y+1)dy=3 square units."
        ),
    },
    "cat-pyq-2020-qa-17": {
        "prompt_contains": "cone of height 27 cm is cut into 2 pieces",
        "expected_answer": 2,
        "explanation": (
            "The cutting plane is 18 cm above the base, so the smaller top cone has height 9 cm. "
            "By similarity its volume is (9/27)³=1/27 of the original; the frustum is 26/27. "
            "Their difference is 25/27 of the original volume, so (25/27)V=225 and V=243 cc (choice C)."
        ),
    },
    "cat-pyq-2020-qa-18": {
        "prompt_contains": "circle is inscribed in a rhombus with diagonals 12 cm and 16 cm",
        "expected_answer": 1,
        "explanation": (
            "The rhombus area is (12×16)/2=96. Its side is √(6²+8²)=10, so its semiperimeter is 20. "
            "For an incircle, area=r×semiperimeter, giving r=96/20=24/5. The area ratio is "
            "π(24/5)²/96=6π/25 (choice B)."
        ),
    },
    "cat-pyq-2020-qa-19": {
        "prompt_contains": "Leaving home at the same time, Amal reaches office at 10:15 am",
        "expected_answer": 0,
        "explanation": (
            "The 8 km/h journey takes 35 minutes longer than the 15 km/h journey: "
            "d/8−d/15=35/60=7/12 hours, so d=10 km. From 9:10 to 10:00 is 5/6 hour; "
            "the required speed is 10÷(5/6)=12 km/h (choice A)."
        ),
    },
    "cat-pyq-2020-qa-20": {
        "prompt_contains": "ab = 432, bc = 96 and c < 9",
        "expected_answer": 2,
        "explanation": (
            "Since a=432/b and c=96/b are integers, b divides gcd(432,96)=48. The condition c<9 "
            "requires b>96/9; the possible divisors are 12, 16, 24, and 48. They give (a,b,c) "
            "respectively (36,12,8), (27,16,6), (18,24,4), and (9,48,2), with sums 56, 49, 46, and 59. "
            "The minimum is 46 (choice C)."
        ),
    },
    "cat-pyq-2020-qa-23": {
        "prompt_contains": "28% of the members are young",
        "expected_answer": 2,
        "explanation": (
            "Out of 100 members, 65 are literate; 25% of them, or 16.25, are young. Since 28 are young "
            "in total, 11.75 young members are illiterate. There are 35 illiterates, so old illiterates are "
            "35−11.75=23.25. Their share is 23.25/35×100≈66.43%, nearest 66% (choice C)."
        ),
    },
    "cat-pyq-2020-qa-24": {
        "prompt_contains": "alloy is prepared by mixing metals A, B, C in the proportion 3 : 4 : 7",
        "expected_answer": 0,
        "explanation": (
            "For equal reference volumes, the mass contributions are 3×5, 4×2, and 7×6, i.e. "
            "15:8:42. Metal C is 42/65 of the total mass, so in 130 kg it weighs "
            "130×42/65=84 kg (choice A)."
        ),
    },
    "cat-pyq-2020-qa-25": {
        "prompt_contains": "gives half of his total stock of toffees and one extra",
        "expected_answer_text": "62",
        "explanation": (
            "If S toffees remain before a child, the child receives S/2+1 and the remainder is S/2−1. "
            "Working backwards from zero after the fifth child gives 2, 6, 14, 30, then 62 before the first. "
            "Thus the initial stock was 62 toffees."
        ),
    },
    "cat-pyq-2020-qa-26": {
        "prompt_contains": "one-fourths of this diluted solution is taken out",
        "expected_answer_text": "8",
        "explanation": (
            "Initially there are 16 L dye and 24 L water. To reach dye:water=2:5 with 16 L dye, "
            "water must be 40 L, so 16 L is added and the diluted volume is 56 L. Removing one-quarter "
            "removes 4 L dye and 10 L water, leaving 12 L dye and 30 L water. To restore 2:3, dye must "
            "become 20 L, so add 8 L."
        ),
    },
    "cat-pyq-2020-varc-01": {
        "prompt_contains": "similarity between American individualist anarchists and free-market liberals",
        "expected_answer": 1,
        "explanation": (
            "The last paragraph says both traditions value individual autonomy, but the American individualist "
            "anarchists also stress mutualism and distrust American capitalism. Choice B captures the shared "
            "priority and the distinction; the other options misstate one or both sides."
        ),
    },
    "cat-pyq-2020-varc-02": {
        "prompt_contains": "The author makes all of the following arguments in the passage, EXCEPT",
        "expected_answer": 1,
        "explanation": (
            "The passage discusses anarchism's opposition to state authority, the French Revolution's aftermath, "
            "and individualist traditions, but it never claims that a popular image of anarchism as lawless "
            "violence arose from mistrust of collectivism. That unsupported statement is the EXCEPT choice (B)."
        ),
    },
    "cat-pyq-2020-varc-03": {
        "prompt_contains": "one idea that is common to all forms of anarchism",
        "expected_answer": 3,
        "explanation": (
            "The passage identifies opposition to centralized authority as the shared principle: anarchist "
            "communism rejects central authority, while the state itself is described as the enemy of anarchists. "
            "Choice D states this common idea."
        ),
    },
    "cat-pyq-2020-varc-04": {
        "prompt_contains": "likeliest explanation of that betrayal",
        "expected_answer": 0,
        "explanation": (
            "Workers and peasants made the revolution against exploitation, but the new politicians restored "
            "centralized state power and used force to protect privilege. The option saying they rose on workers' "
            "anger and then oppressed those workers best explains the betrayal (A)."
        ),
    },
    "cat-pyq-2020-varc-05": {
        "prompt_contains": "set that is conceptually closest to the concerns of the passage",
        "expected_answer": 3,
        "explanation": (
            "The passage centres on anarchism's opposition to the state and its arguments about individual "
            "autonomy and freedom. Of the sets, only D captures those linked concerns without replacing them "
            "with a tangential idea such as strikes or betrayal."
        ),
    },
    "cat-pyq-2020-varc-06": {
        "prompt_contains": "conditions, if true, could have ensured that male northern elephant seal dialects did not disappear",
        "expected_answer": 3,
        "explanation": (
            "The dialects faded as immigrants from the founder colony pulled each site's average call tempo back "
            "toward the founder-colony mean. If immigrant males instead adapted their individual call tempo to "
            "the host colony's resident mean, that influx would not erase the local dialect (choice D)."
        ),
    },
    "cat-pyq-2020-varc-07": {
        "prompt_contains": "All of the following can be inferred from Le Boeuf’s study",
        "expected_answer": 1,
        "explanation": (
            "The study says immigrants caused local averages to move back toward the founder colony's pulse rate, "
            "not beyond it. The claim that Año Nuevo would soon exceed Isla Guadalupe is therefore not supported "
            "and is the EXCEPT answer (B). The passage separately says individual signatures stayed stable."
        ),
    },
    "cat-pyq-2020-varc-08": {
        "prompt_contains": "best sums up the overall history of transformation of male northern elephant seal calls",
        "expected_answer": 3,
        "explanation": (
            "Earlier colonies differed geographically in pulse tempo, while individual calls were relatively "
            "simple. Modern calls are more complex and males show greater individual diversity, as geographic "
            "dialects have faded. Choice D gives this before-and-after contrast."
        ),
    },
    "cat-pyq-2020-varc-09": {
        "prompt_contains": "pulse rate of male northern elephant seals in the southern rookeries was faster",
        "expected_answer": 1,
        "explanation": (
            "Le Boeuf and Petrinovich proposed that early settlers could establish a local tempo by chance. "
            "At faster-rate sites, seals with faster calls may simply have arrived first; this is the inference "
            "in choice B, not a claim that later migration or call complexity caused the original difference."
        ),
    },
    "cat-pyq-2020-varc-10": {
        "prompt_contains": "inferred with regard to the use of currency during the Tang era",
        "expected_answer": 0,
        "explanation": (
            "The passage describes several media used for different purposes: coins for smaller transactions, "
            "textiles for large payments, and grain in taxes and salary accounting. The author explicitly says "
            "today's system has similarities, so the inference in choice A is supported."
        ),
    },
    "cat-pyq-2020-varc-11": {
        "prompt_contains": "modern currency system shares all the following features with that of the Tang",
        "expected_answer": 3,
        "explanation": (
            "Both systems use multiple media and match them to different kinds of transactions. The passage "
            "contrasts the Tang arrangement with the modern shift toward electronic banking and online payment; "
            "ongoing transformation is the feature not shared (choice D)."
        ),
    },
    "cat-pyq-2020-varc-12": {
        "prompt_contains": "author uses the words “steady” and “stable”",
        "expected_answer": 3,
        "explanation": (
            "The passage links 'steady' to the standard dimensions of a silk bolt and 'stable' to textile value; "
            "it also describes widespread production and fewer supply problems. It discusses transport weight, "
            "not reliability of transportation, making that the EXCEPT choice (D)."
        ),
    },
    "cat-pyq-2020-varc-14": {
        "prompt_contains": "best captures the main concern of the passage",
        "expected_answer": 3,
        "explanation": (
            "The author argues that grammar organizes words into coherent sentences and that poor grammar "
            "produces poor sentences. The quote in choice D states this central concern directly; the other "
            "quotes are supporting details or qualifications."
        ),
    },
    "cat-pyq-2020-varc-15": {
        "prompt_contains": "if false, could be seen as supporting the arguments in the passage",
        "expected_answer": 1,
        "explanation": (
            "The passage insists that a sentence needs a noun (subject) and a verb (predicate). Choice B says "
            "the opposite; if that statement were false, it would affirm the passage's claim and so support it."
        ),
    },
    "cat-pyq-2020-varc-16": {
        "prompt_contains": "All of the following statements can be inferred from the passage EXCEPT",
        "expected_answer": 1,
        "explanation": (
            "The author calls simple noun-verb sentences a useful safety net, not grammar's primary purpose; "
            "indeed, the passage also recognizes flexible, more complex writing. The other statements follow "
            "from its definitions, its allowance for fragments, and its playful 'Grammar Police' metaphor. "
            "Thus choice B is the unsupported inference."
        ),
    },
    "cat-pyq-2020-varc-17": {
        "prompt_contains": "None of the following statements can be seen as similar EXCEPT",
        "expected_answer": 3,
        "explanation": (
            "The example pairs an input (a noun) with an action (a verb) to produce a new complete unit (a sentence). "
            "Choice D similarly combines a vegetable with an action involving spices to produce a dish; the other "
            "choices merely group or rearrange items without the same input-action-result structure."
        ),
    },
    "cat-pyq-2020-varc-18": {
        "prompt_contains": "author could be most supportive of which one of the following practices",
        "expected_answer": 3,
        "explanation": (
            "The author values grammar as a practical aid that helps writers judge and organize their sentences, "
            "while allowing skilled writers some flexibility. Language software that standardizes grammar as an "
            "aid directly serves that purpose (choice D); the other options reject or sidestep grammar."
        ),
    },
    "cat-pyq-2020-varc-19": {
        "prompt_contains": "Tensions and sometimes conflict remain an issue in and between the 11 states",
        "expected_answer_text": "CABD",
        "explanation": (
            "C opens with the period and broad changes since the 1990s. A gives a continuing regional condition; "
            "B introduces the specific new security concern (China's rise and claims); D's 'These concerns' "
            "refers back to B. The order is C-A-B-D, keyed as CABD."
        ),
    },
    "cat-pyq-2020-varc-20": {
        "prompt_contains": "Biologists ask if speaking of a single entity called “intelligence” is coherent",
        "expected_answer": 0,
        "explanation": (
            "The passage reports two linked criticisms: whether intelligence is a coherent single entity and "
            "whether human heritability estimates are valid. Choice A includes both. The other summaries either "
            "overstate immutability, omit the measurement issue, or misdescribe the criticism as about how a trait is inherited."
        ),
    },
    "cat-pyq-2020-varc-21": {
        "prompt_contains": "Relying on narrative structure alone, indigenous significances",
        "expected_answer_text": "ADCB",
        "explanation": (
            "A introduces the difficulty of interpreting San folktales from narrative alone. D offers the method "
            "for eliciting meaning; C then states what selected tales reveal about spiritual and social conflict; "
            "B specifies the shamans' role in that conflict. The coherent order is A-D-C-B (ADCB)."
        ),
    },
    "cat-pyq-2020-varc-22": {
        "prompt_contains": "paint an unrealistic picture of the “science of voices.",
        "expected_answer": 3,
        "explanation": (
            "The passage criticizes dramatic screen portrayals that make forensic voice analysis seem precise "
            "and reliable, creating unrealistic expectations in real cases. Choice D captures this 'CSI effect'; "
            "the alternatives either reverse the point or omit the media-driven misconception."
        ),
    },
    "cat-pyq-2020-varc-23": {
        "prompt_contains": "As Soviet power declined, the world became to some extent multipolar",
        "expected_answer": 3,
        "explanation": (
            "The passage's focus is Europe's recent response to a more multipolar order: a common currency and "
            "formal political structure intended to reduce economic and political divisions. Choice D captures "
            "that current adjustment, rather than only recounting Europe's long history of change."
        ),
    },
    "cat-pyq-2020-varc-24": {
        "prompt_contains": "Man has used poisons for assassination purposes",
        "expected_answer_text": "ACBD",
        "explanation": (
            "A gives the long history of poison use. C narrows the topic to biological weapons and explains the "
            "new capability microbiology created. B then refers to the resulting dangers and the treaties, while "
            "D evaluates those treaties' lack of enforcement. The order is A-C-B-D (ACBD)."
        ),
    },
    "cat-pyq-2020-varc-25": {
        "prompt_contains": "The documentation of this realization was one of the earliest tasks",
        "expected_answer_text": "3",
        "explanation": (
            "A introduces feminist inquiry into reading; E specifies the androcentric canon and its harm to women. "
            "D's 'this realization' refers to E, and B gives Showalter's work as an example. C makes a separate "
            "claim about how readers experience androcentric literature and does not continue that chain, so 3 is odd."
        ),
    },
    "cat-pyq-2020-varc-26": {
        "prompt_contains": "Talk was the most common way for enslaved men and women",
        "expected_answer_text": "3",
        "explanation": (
            "D frames how slavery depended on dialogue despite white control of speech. E elaborates slave-owners' "
            "fear of talk, A describes it as a means of resistance, and B generalizes its persistence under oppression. "
            "C shifts to the origins and spiritual practices of enslaved people rather than continuing this chain about talk, so 3 is odd."
        ),
    },
    "cat-pyq-2021-qa-01": {
        "prompt_contains": "f(x) = (x² + 2x − 15)",
        "expected_answer": 0,
        "explanation": (
            "Factor: f(x)=(x+5)(x−3)/((x−9)(x+2)). The critical points are −5, −2, 3 and 9; "
            "a sign chart shows the quotient is negative on (−5,−2) and (3,9). The zeros are excluded "
            "because the inequality is strict, and the poles are undefined. (choice A)"
        ),
    },
    "cat-pyq-2021-qa-02": {
        "prompt_contains": "|n - 60| < |n - 100|",
        "expected_answer": 3,
        "explanation": (
            "Squaring the first strict distance inequality gives n<80; squaring |n−100|<|n−20| "
            "gives n>60. Thus n is one of 61,62,…,79, for 19 integers."
        ),
    },
    "cat-pyq-2021-qa-03": {
        "prompt_contains": "selling price per gram of chocolate in the large box is 12% less",
        "expected_answer": 0,
        "explanation": (
            "Let the small box cost P and contain w grams. The large box costs 2P, while its unit price "
            "is 0.88(P/w); its weight is therefore 2P/[0.88(P/w)]=(25/11)w. The increase is "
            "(25/11−1)×100≈127.27%, nearest 127% (choice A)."
        ),
    },
    "cat-pyq-2021-qa-05": {
        "prompt_contains": "basket of 2 apples, 4 oranges and 6 mangoes",
        "expected_answer": 1,
        "explanation": (
            "Let unit costs be A,O,M. Equality of the first two baskets gives A=2M. Equality of the first "
            "and third gives 2A+4O+6M=8O+7M, hence 3M=4O. The common cost is then "
            "2A+4O+6M=4M+3M+6M=13M, so 13 mangoes have that cost."
        ),
    },
    "cat-pyq-2021-qa-06": {
        "prompt_contains": "area of a regular hexagon is equal to the area",
        "expected_answer": 2,
        "explanation": (
            "A regular hexagon of side s is six equilateral triangles, so its area is (3√3/2)s². "
            "The side-12 equilateral triangle has area 36√3. Equating gives s²=24 and s=2√6 cm (choice C)."
        ),
    },
    "cat-pyq-2021-qa-07": {
        "prompt_contains": "spends a fixed amount of money on onion",
        "expected_answer": 0,
        "explanation": (
            "Let the first-three-month expense be E each month, then E/2 in each later month. Total spend is 4E. "
            "The kilograms bought are E(1/10+1/20+1/25+1/50+1/100)=0.22E. The average price is "
            "4E/(0.22E)≈Rs.18.18/kg, nearest Rs.18 (choice A)."
        ),
    },
    "cat-pyq-2021-qa-08": {
        "prompt_contains": "|x² − 4x − 13| = r",
        "expected_answer": 2,
        "explanation": (
            "Write x²−4x−13=(x−2)²−17, whose minimum is −17. For r=17, the equation gives "
            "(x−2)²−17=17 (two roots) or (x−2)²−17=−17 (one root x=2), totaling exactly three. "
            "Other r values yield two or four distinct roots, so r=17 (choice C)."
        ),
    },
    "cat-pyq-2021-qa-09": {
        "prompt_contains": "makes a net profit of ₹ 300",
        "expected_answer_text": "1000",
        "explanation": (
            "Let N be the number of pens and W the wage. Profit with the remaining pens at Rs.11 gives "
            "(1200+11(N−100))−8N−W=300, so W=3N−200. A Rs.300 loss at Rs.9 gives "
            "(1200+9(N−100))−8N−W=−300, so W=N+600. Hence N=400 and W=Rs.1000."
        ),
    },
    "cat-pyq-2021-qa-10": {
        "prompt_contains": "interests accrued during the second and third year",
        "expected_answer": 0,
        "explanation": (
            "With principal P and annual rate i, second-year interest is Pi(1+i)=806.25 and third-year "
            "interest is Pi(1+i)²=866.72. Their ratio gives 1+i≈866.72/806.25≈1.075. The fourth-year "
            "interest is the third-year interest times 1+i, about Rs.931.72 (choice A)."
        ),
    },
    "cat-pyq-2021-qa-11": {
        "prompt_contains": "has now changed to 21%",
        "expected_answer_text": "200",
        "explanation": (
            "If v cc is replaced, the resulting first-bottle strength is "
            "[33(800−v)+17v]/800=21. Thus 26400−16v=16800, so v=600 cc was transferred from bottle 2. "
            "It has 800−600=200 cc left."
        ),
    },
    "cat-pyq-2021-qa-12": {
        "prompt_contains": "Amar, Akbar and Anthony are working on a project",
        "expected_answer_text": "32",
        "explanation": (
            "Let their annual work rates be A,B,C. From the pair times, A+B=1, B+C=12/16=3/4, and "
            "C+A=1/2. Therefore A=[(A+B)+(A+C)−(B+C)]/2=3/8 per year. The neither-fastest-nor-slowest "
            "worker is Amar, whose solo time is 8/3 years=32 months."
        ),
    },
    "cat-pyq-2021-qa-13": {
        "prompt_contains": "groups of three or more distinct numbers",
        "expected_answer_text": "47",
        "explanation": (
            "The group must contain 3 and 5. Choose any subset of the other six numbers, giving 2⁶=64 "
            "subsets; remove the empty subset because the group must have at least three elements. "
            "Among the remaining subsets, 2⁴=16 contain both 7 and 8 and are forbidden. Thus 64−1−16=47."
        ),
    },
    "cat-pyq-2021-qa-14": {
        "prompt_contains": "circle of diameter 8 inches is inscribed",
        "expected_answer_text": "120",
        "explanation": (
            "The right triangle has inradius 4 and leg BC=10. For a right triangle, r=(a+b−c)/2, so "
            "the hypotenuse is AB+BC−8=AB+2. By Pythagoras, AB²+100=(AB+2)², giving AB=24. "
            "Its area is (1/2)·24·10=120 square inches."
        ),
    },
    "cat-pyq-2021-qa-15": {
        "prompt_contains": "T is the mid point of CD",
        "expected_answer": 1,
        "explanation": (
            "Place a side-2 regular hexagon at A=(2,0), B=(1,√3), C=(−1,√3), D=(−2,0), etc. "
            "Then T, the midpoint of CD, is (−3/2,√3/2). Therefore "
            "AT²=(7/2)²+(√3/2)²=13 and AT=√13 cm (choice B)."
        ),
    },
    "cat-pyq-2021-qa-16": {
        "prompt_contains": "sum of recovery days for patients in hospitals A and B",
        "expected_answer_text": "35",
        "explanation": (
            "Let hospital A admit n patients and B n+21. The average-day condition is "
            "200/n=152/(n+21)+3. Clearing denominators gives n²+5n−1400=0, whose positive root is 35."
        ),
    },
    "cat-pyq-2021-qa-17": {
        "prompt_contains": "Neeta and Geeta together earn in a day",
        "expected_answer": 1,
        "explanation": (
            "Let daily earnings be N,G,S. The statements give N+G=6S and S+N=2G. Substituting the second "
            "into the first yields 7N=11G, so N=11G/7 and S=3G/7. Neeta earns the most and Sita the least; "
            "their ratio is 11:3 (choice B)."
        ),
    },
    "cat-pyq-2021-qa-18": {
        "prompt_contains": "natural numbers are divided into groups as",
        "expected_answer": 0,
        "explanation": (
            "Group k contains 2k−1 consecutive numbers. The first k groups contain k² numbers, so group 15 "
            "runs from 14²+1=197 to 15²=225, with 29 terms. Its sum is 29(197+225)/2=6119 (choice A)."
        ),
    },
    "cat-pyq-2021-qa-19": {
        "prompt_contains": "Vinu works everyday",
        "expected_answer": 3,
        "explanation": (
            "On odd days Anu and Vinu work: 1/15+1/12=3/20. On even days Manu and Vinu work: "
            "1/20+1/12=2/15. Each two-day pair completes 17/60 of the job; three pairs complete 51/60. "
            "Day 7 completes the remaining 9/60, so seven days are needed (choice D)."
        ),
    },
    "cat-pyq-2021-qa-20": {
        "prompt_contains": "increase by 198 when the three digits are arranged",
        "expected_answer_text": "70",
        "explanation": (
            "For a three-digit number abc, reversal changes it by 99(c−a). Setting this to 198 gives c−a=2. "
            "The hundreds digit a can be 1 through 7 (7 choices), the units digit is then fixed, and the tens "
            "digit has 10 choices. Thus there are 70 numbers."
        ),
    },
    "cat-pyq-2021-qa-21": {
        "prompt_contains": "cross each other in 14 seconds",
        "expected_answer": 2,
        "explanation": (
            "The faster train's speed is 160/12=40/3 m/s=48 km/h, so the other travels at 42 km/h=35/3 m/s. "
            "Their relative speed is 25 m/s; in 14 seconds they cover 350 m, the sum of their lengths. "
            "Subtracting the 160 m train gives 190 m. (choice C)"
        ),
    },
    "cat-pyq-2021-qa-22": {
        "prompt_contains": "xₙ₊₂ = (1 + xₙ₊₁) / xₙ",
        "expected_answer": 3,
        "explanation": (
            "The recurrence begins 1,2,3,2,1,1,2,3,2,1,…; from index 5 the five-term cycle is 1,2,3,2,1. "
            "Since (2021−5) mod 5=1, x₂₀₂₁ equals the second term of that cycle, 2 (choice D)."
        ),
    },
    "cat-pyq-2021-varc-02": {
        "prompt_contains": "tea is unlike other \"morality\" products because it",
        "expected_answer": 1,
        "explanation": (
            "Rappaport's distinctive claim is not merely that tea was marketed as virtuous: the review says tea "
            "also arguably advanced civilization, community, and human dialogue. Choice B captures that actual "
            "social benefit; the other choices misstate its reach or the groups behind it."
        ),
    },
    "cat-pyq-2021-varc-03": {
        "prompt_contains": "tea drinking was promoted in Britain by all of the following EXCEPT",
        "expected_answer": 1,
        "explanation": (
            "The passage names temperance advocates, industrialists, factory owners, and missionaries as promoters "
            "of tea. It gives no example of tea drinkers lobbying for product variety, so that is the EXCEPT choice (B)."
        ),
    },
    "cat-pyq-2021-varc-04": {
        "prompt_contains": "conflat[ing] consumption with virtue",
        "expected_answer": 0,
        "explanation": (
            "The passage says contemporary morality marketing is applied to food, fair-trade apparel, and eco-tourism. "
            "Sustainably farmed food combines a consumable product with an ethical claim, matching choice A."
        ),
    },
    "cat-pyq-2021-varc-05": {
        "prompt_contains": "invalidate the purpose of the iPhone example",
        "expected_answer": 0,
        "explanation": (
            "The iPhone example asks whether an object gains personhood from its usefulness or connection to a human; "
            "the passage says the Maya answer was no. If personhood actually depended on usefulness to humans, the "
            "example would no longer illustrate the Maya distinction, as choice A proposes."
        ),
    },
    "cat-pyq-2021-varc-06": {
        "prompt_contains": "would not undermine the democratising potential",
        "expected_answer": 3,
        "explanation": (
            "The Maya account allows categories to overlap: a nonhuman thing can retain its own nature while also "
            "being a person. Depicting human healers with plant attributes extends that porous human/plant relation "
            "rather than ranking humans above other persons (choice D)."
        ),
    },
    "cat-pyq-2021-varc-07": {
        "prompt_contains": "worldviews can be inferred to be closest to that of the Classic Maya",
        "expected_answer": 2,
        "explanation": (
            "Maya personhood is activated by bodily needs and community participation, not by usefulness to humans "
            "or resemblance to humans. A plant community whose members need nutrition and form an ecosystem reflects "
            "both dimensions, so choice C is the closest analogy. The supplied Careers360 key selected the "
            "hunting-weapons option, but the passage and Apti4all solution support the plants option; no official "
            "response sheet was available."
        ),
    },
    "cat-pyq-2021-varc-08": {
        "prompt_contains": "additional complexity",
        "expected_answer": 3,
        "explanation": (
            "The burner is not only an object and a person; the ceiba-tree appliques also let it be categorized as a tree. "
            "That third category participates in the same overlapping, nonbinary relation, which is choice D."
        ),
    },
    "cat-pyq-2021-varc-09": {
        "prompt_contains": "characteristic of a utopian society",
        "expected_answer": 1,
        "explanation": (
            "The first paragraph says Utopia secures order through relentless transparency and curtailed privacy. "
            "Institutional surveillance in the name of security is therefore a fitting characteristic (choice B); "
            "the passage does not portray competitive diversity or unchecked public power as the model."
        ),
    },
    "cat-pyq-2021-varc-10": {
        "prompt_contains": "best captures the narrative of the passage",
        "expected_answer": 3,
        "explanation": (
            "The passage moves from More's Utopia and its promise of security, through later emphasis on order and "
            "homogeneity, to consensual intentional communities as a contrast. Choice D preserves these central stages."
        ),
    },
    "cat-pyq-2021-varc-12": {
        "prompt_contains": "arguments are made in the passage EXCEPT",
        "expected_answer": 0,
        "explanation": (
            "The passage says that in More's time, the offered plenty and security made the restrictions seem less "
            "unreasonable; it does not argue that people therefore needed no restraints. That reverses or overstates "
            "the passage and is the EXCEPT choice (A)."
        ),
    },
    "cat-pyq-2021-varc-13": {
        "prompt_contains": "point of difference between the \"original\" and \"modified\" versions",
        "expected_answer": 0,
        "explanation": (
            "The original child study linked waiting with later success, but the cuttlefish experiment only tested "
            "delayed food choice; it did not establish a link to survival advantages. Thus the statement in choice A "
            "is not a supported point of difference, matching the EXCEPT question."
        ),
    },
    "cat-pyq-2021-varc-14": {
        "prompt_contains": "best complement the passage's findings",
        "expected_answer": 1,
        "explanation": (
            "The experiment found self-control in a normally solitary species, challenging the usual association "
            "between self-control and social life. If cuttlefish also lived in sociable groups, that would make their "
            "result consistent with the broader pattern described, so B complements the finding."
        ),
    },
    "cat-pyq-2021-varc-15": {
        "prompt_contains": "behaviour demonstrate self-control",
        "expected_answer": 0,
        "explanation": (
            "The cuttlefish prefer live grass shrimp to raw prawn and strongly dislike Asian shore crab. Choice A "
            "offers less-preferred immediate food while the preferred shrimp is delayed behind the triangle cue; "
            "waiting for it demonstrates resisting the immediate reward."
        ),
    },
    "cat-pyq-2021-varc-16": {
        "prompt_contains": "cannot be inferred from Alexandra Schnell's experiment",
        "expected_answer": 0,
        "explanation": (
            "The experiment shows that solitary cuttlefish can wait for a preferred reward, so self-control is not "
            "confined to social species. It cannot support the absolute claim that intelligence is impossible without "
            "sociability (choice A)."
        ),
    },
    "cat-pyq-2021-varc-17": {
        "prompt_contains": "McGurk effect",
        "expected_answer": 3,
        "explanation": (
            "The example shows incongruent visual speech changing the consonant perceived from otherwise clear audio. "
            "Choice D captures the mismatch, the resulting different percept, and the name of the illusion."
        ),
    },
    "cat-pyq-2021-varc-18": {
        "prompt_contains": "legal status of resources mined in space remains ambiguous",
        "expected_answer_text": "4",
        "explanation": (
            "Sentences 5, 2, 1, and 3 form a chain about commercial activity in space, outdated space law, asteroid "
            "resources, and initial national legislation. Sentence 4 shifts to a diplomatic dispute over the US's "
            "authority and is the odd sentence."
        ),
    },
    "cat-pyq-2021-varc-19": {
        "prompt_contains": "two poles, which we might call the artistic and the aesthetic",
        "expected_answer_text": "4312",
        "explanation": (
            "Sentence 4 introduces the artistic and aesthetic poles; 3 begins 'From this polarity' and must follow it. "
            "Sentence 1 explains how text comes alive through a reader's realization, and 2 restates their convergence "
            "as the literary work. The order is 4-3-1-2, or 4312."
        ),
    },
    "cat-pyq-2021-varc-20": {
        "prompt_contains": "A popular response is the exhortation to plant more trees",
        "expected_answer_text": "2143",
        "explanation": (
            "Sentence 2 introduces the warming problem. Sentence 1 gives the popular response (plant trees); 4 explains "
            "that trees absorb carbon dioxide, and 3's 'Burning them' refers back to those trees. The sequence is 2-1-4-3."
        ),
    },
    "cat-pyq-2021-varc-21": {
        "prompt_contains": "uniquely rapid form of regeneration",
        "expected_answer_text": "2341",
        "explanation": (
            "Sentence 2 introduces the zebrafish discovery. 'They' in 3 refers to the biologists and specifies the cells "
            "studied; 4's 'their ability' refers to those cells. Sentence 1 then contrasts the result with other species. "
            "The sequence is 2-3-4-1."
        ),
    },
    "cat-pyq-2021-varc-22": {
        "prompt_contains": "predatory journals",
        "expected_answer_text": "5",
        "explanation": (
            "Sentences 1, 4, 3, and 2 describe predatory journals: they are introduced, their credibility claims are "
            "listed, their appearance is compared with reputable journals, and the pay-to-publish reality is exposed. "
            "Sentence 5 shifts to a broader publishing scam and is the odd one out."
        ),
    },
    "cat-pyq-2021-varc-23": {
        "prompt_contains": "Developing countries are becoming hotbeds of business innovation",
        "expected_answer": 2,
        "explanation": (
            "The passage connects emerging economies' competitive pressure to new business models, movement up the "
            "value chain, and global expansion. Choice C includes that causal arc; the alternatives omit or distort "
            "one of those central points."
        ),
    },
    "cat-pyq-2021-varc-24": {
        "prompt_contains": "Foreign peacekeepers often exist in a bubble",
        "expected_answer": 2,
        "explanation": (
            "The paragraph acknowledges why foreign peacekeepers remain aloof and describes local resentment, then "
            "offers closer community work as the remedy. Choice C preserves both the qualification and proposed solution."
        ),
    },
    "cat-pyq-2020-dilr-05": {
        "prompt_contains": "years were there two or more contracts",
        "expected_answer": 3,
        "explanation": (
            "The constraints force the overlapping X contracts A/X (2010–12) and D/X (2012–15), and the Z contracts "
            "B/Z (2010–16) and C/Z (2017–19). Thus 2015 has both D/X and B/Z; among the listed years, it is the "
            "one with two or more contracts (choice D)."
        ),
    },
    "cat-pyq-2020-dilr-06": {
        "prompt_contains": "Which of the following is true?",
        "expected_answer": 3,
        "explanation": (
            "The schedule places Y with B in 2010 and with D in 2019. The other listed claims conflict with the "
            "deduced intervals: X is with D in 2012–15, and Z is with B in 2010–16 then C in 2017–19. "
            "Therefore only 'D had a contract with Y in 2019' is true (choice D)."
        ),
    },
    "cat-pyq-2020-dilr-07": {
        "prompt_contains": "years during this period was there only one contract",
        "expected_answer": 0,
        "explanation": (
            "Counting the reconstructed schedule by year, only B/Z occurs in 2016, only C/Z in 2017, and only C/Z "
            "in 2018. Other years have at least two contracts, so the count is 3 (choice A)."
        ),
    },
    "cat-pyq-2020-dilr-08": {
        "prompt_contains": "number of contracts in 2010",
        "expected_answer": 0,
        "explanation": (
            "In 2010 the forced contracts are A/X, B/Z, and B/Y. The 2012 W contracts, D/X interval, and C/Z "
            "interval do not add another 2010 contract. Hence exactly three contracts were in force/entered for 2010 (choice A)."
        ),
    },
    "cat-pyq-2020-dilr-09": {
        "prompt_contains": "institutes had multiple contracts during the same year",
        "expected_answer": 3,
        "explanation": (
            "A has X and W in 2012, and B has Z and Y in 2010. C and D each have multiple contracts across the "
            "decade but not in the same year. Thus the institutes with a same-year overlap are A and B (choice D)."
        ),
    },
    "cat-pyq-2020-dilr-10": {
        "prompt_contains": "institutes and vendors had more than one contracts in any year",
        "expected_answer": 2,
        "explanation": (
            "Same-year overlap occurs for institutes A (X and W in 2012) and B (Z and Y in 2010), and for vendors "
            "W (two 2012 contracts) and X (A and D in 2012). The union is A, B, W, and X (choice C)."
        ),
    },
    "cat-pyq-2020-dilr-17": {
        "prompt_contains": "DEFINITELY an expert in tabla but not in either mridangam or ghatam",
        "expected_answer": 2,
        "explanation": (
            "I cannot play tabla or mridangam and everyone plays at least one instrument, so I is G-only. Exactly one "
            "of H and I plays ghatam; therefore H is not G. H is also not M, so H must be T-only. Thus H is definitely "
            "in the tabla-only group (choice C)."
        ),
    },
    "cat-pyq-2020-dilr-19": {
        "prompt_contains": "pairs CANNOT have any musician who is an expert in both tabla and mridangam",
        "expected_answer": 2,
        "explanation": (
            "The region counts and clues force I=G-only, H=T-only, J=M-only, and D=TG. A/B split between M-only and "
            "TM-only; F/G split between T-only and TM-only; C/E split between T-only and M-only. Consequently C and E "
            "can never be in the tabla-and-mridangam-only region, whereas each other listed pair includes a member who can be. (choice C)"
        ),
    },
    "cat-pyq-2020-dilr-20": {
        "prompt_contains": "If C is an expert in mridangam and F is not",
        "expected_answer": 0,
        "explanation": (
            "C and E must split between T-only and M-only; if C is M-only, E is T-only. F/G split between T-only and "
            "TM-only; since F is not M, F is T-only and G is TM-only. H is already forced T-only. Therefore the three "
            "T-only musicians are E, F, and H (choice A)."
        ),
    },
    "cat-pyq-2020-dilr-21": {
        "prompt_contains": "How many patients were treated with medicine type B",
        "expected_answer_text": "340",
        "explanation": (
            "Exactly-one counts give B-only=75−25−20−10=20. A's total gives ABD-only=30; the exactly-three "
            "total then gives BCD-only=10, and C's total gives BC-only=20. Adding all other specified/derived "
            "Venn cells except BD-only gives 350 patients. The 500 treatment-group patients are partitioned by "
            "these regions, so BD-only=150. Type B therefore covers 20+20+20+150+40+30+10+50=340 patients."
        ),
    },
    "cat-pyq-2020-dilr-22": {
        "prompt_contains": "treated with medicine types B, C and D, but not type A",
        "expected_answer_text": "10",
        "explanation": (
            "Exactly 100 treatment patients received three medicines. The known triple-only regions are ABC=40, "
            "ACD=20, and ABD=30 (the latter follows from the 250-patient A total). The remaining triple region, "
            "BCD-only, is 100−40−20−30=10."
        ),
    },
    "cat-pyq-2020-dilr-23": {
        "prompt_contains": "medicine types B and D only",
        "expected_answer_text": "150",
        "explanation": (
            "From A's 250 total, ABD-only is 30. From the 100 patients on exactly three types, BCD-only is 10; "
            "C's total 210 then gives BC-only=20. Subtracting B-only 20, AB-only 20, BC-only 20, ABC-only 40, "
            "ABD-only 30, BCD-only 10, and all-four 50 from B's 340 leaves BD-only=150."
        ),
    },
    "cat-pyq-2020-dilr-24": {
        "prompt_contains": "number of patients who were treated with medicine type D",
        "expected_answer_text": "325",
        "explanation": (
            "The D regions are D-only 10, AD-only 35, CD-only 20, BD-only 150, ABD-only 30, ACD-only 20, "
            "BCD-only 10, and ABCD 50. Their sum is 325 patients."
        ),
    },
    "cat-pyq-2023-qa-01": {
        "prompt_contains": "x² + (x − 2y − 1)²",
        "expected_answer": 0,
        "explanation": (
            "Move the right side to the left and group terms: x²+4xy+4y²+(x−2y−1)²=0, "
            "so (x+2y)²+(x−2y−1)²=0. Both squares must vanish, giving x+2y=0 and "
            "x−2y−1=0. Hence x−2y=1 (choice A)."
        ),
    },
    "cat-pyq-2023-qa-02": {
        "prompt_contains": "If √(5x + 9) + √(5x − 9)",
        "expected_answer": 0,
        "explanation": (
            "Let A=√(5x+9), B=√(5x−9). Then (A+B)(A−B)=18. Since A+B=6+3√2, "
            "A−B=18/(6+3√2)=6−3√2. Thus A=6, B=3√2 and 10x=A²+B²=54. "
            "Therefore √(10x+9)=√63=3√7 (choice A)."
        ),
    },
    "cat-pyq-2023-qa-03": {
        "prompt_contains": "least positive integer such that 168 is a factor",
        "expected_answer": 0,
        "explanation": (
            "168=2³·3·7 and 1134=2·3⁴·7. For 168|1134ⁿ, the 2-adic exponent requires n≥3, "
            "so the least n is 3. For 1134ⁿ|168ᵐ, the 3-adic exponent requires m≥4n, while the "
            "2- and 7-adic requirements are weaker; hence m=12 and m+n=15 (choice A)."
        ),
    },
    "cat-pyq-2023-qa-04": {
        "prompt_contains": "logₓ(x² + 12) = 4",
        "expected_answer": 2,
        "explanation": (
            "The first logarithm gives x⁴=x²+12. With t=x², t²−t−12=0, so t=4 (the other root −3 "
            "is impossible) and x=2. From 3logᵧx=1, logᵧ2=1/3, hence y^(1/3)=2 and y=8. "
            "Thus x+y=10 (choice C)."
        ),
    },
    "cat-pyq-2023-qa-05": {
        "prompt_contains": "2|x|(x² + 1) = 5x²",
        "expected_answer_text": "3",
        "explanation": (
            "x=0 is one solution. For x≠0 divide by |x| and put t=|x|>0: "
            "2(t²+1)=5t, so (2t−1)(t−2)=0. Only t=2 gives integer x, namely x=±2. "
            "Including zero, there are 3 integer solutions."
        ),
    },
    "cat-pyq-2023-qa-06": {
        "prompt_contains": "has −2 as one of the roots",
        "expected_answer_text": "2",
        "explanation": (
            "Dividing by x+2 (since −2 is a root) gives x²+(2r−1)x+1. Its roots are real when "
            "(2r−1)²−4≥0. Testing non-negative integers: r=0 and r=1 give −3, while r=2 gives 5≥0. "
            "The minimum is 2."
        ),
    },
    "cat-pyq-2023-qa-07": {
        "prompt_contains": "α + β and αβ are the distinct roots",
        "expected_answer_text": "6",
        "explanation": (
            "For 2x²−6x+k=0, α+β=3 and αβ=k/2. These are the roots of x²+px+p=0, so their sum "
            "is −p and product is p. Thus p=3k/2 and 3+k/2=−p, giving k=−3/2 and p=−9/4. "
            "Therefore 8(k−p)=6."
        ),
    },
    "cat-pyq-2023-qa-08": {
        "prompt_contains": "average marks of 4 girls and 6 boys is 24",
        "expected_answer": 2,
        "explanation": (
            "Let each girl's and boy's marks be G and B. The total gives 4G+6B=240, so G=60−1.5B. "
            "The condition B≤G≤2B gives 120/7≤B≤24. The requested total is 2G+6B=120+3B, "
            "which ranges from 171.43… to 192. Every integer from 172 through 192 is attainable, "
            "so there are 21 (choice C)."
        ),
    },
    "cat-pyq-2023-qa-10": {
        "prompt_contains": "salary hikes of 20%,25% and 20%",
        "expected_answer": 1,
        "explanation": (
            "Scale initial salaries to 5, 6 and 7. After year 1 they are 6, 7.5 and 8.4. After year 2, "
            "Sita has 8.4 and Mita 10.5; if Gita's final salary is g, equality to the three-person mean gives "
            "g=(8.4+g+10.5)/3=>(g=9.45). Relative to 7.5, Gita's second-year hike is "
            "(9.45/7.5−1)×100=26% (choice B)."
        ),
    },
    "cat-pyq-2023-qa-11": {
        "prompt_contains": "ratio of coffee and cocoa in the mixture Q is 16:9",
        "expected_answer": 0,
        "explanation": (
            "If a fraction r is replaced each time, coffee's final fraction after two operations is "
            "(1−r)²=16/25, so 1−r=4/5 and r=1/5. Cocoa is 1/5 in P and 9/25 in Q. Their ratio "
            "is (1/5):(9/25)=5:9 (choice A)."
        ),
    },
    "cat-pyq-2023-qa-12": {
        "prompt_contains": "profit of 20% on object A and a loss of 10% on object B",
        "expected_answer": 0,
        "explanation": (
            "Let the equal original selling price be S. Then cost(A)=S/1.2=5S/6 and cost(B)=S/0.9=10S/9. "
            "A revised common price that gives B a 10% profit is 1.1·10S/9=11S/9. A's profit rate is "
            "(11S/9−5S/6)/(5S/6)=7/15≈46.67%, nearest 47% (choice A)."
        ),
    },
    "cat-pyq-2023-qa-13": {
        "prompt_contains": "26862 km till then",
        "expected_answer": 1,
        "explanation": (
            "The starting odometer x is a palindrome and 26862−x≤8×110=880, so x≥25982. The smallest "
            "five-digit palindrome in [25982,26862] is 26062. The trip is 26862−26062=800 km in 8 hours, "
            "an average of 100 km/h, which is the greatest possible. (choice B)"
        ),
    },
    "cat-pyq-2023-qa-14": {
        "prompt_contains": "amount of job that Amal, Sunil and Kamal can individually do in a day",
        "expected_answer_text": "27",
        "explanation": (
            "Let Amal's one-day work be A. Kamal takes twice Amal's time, so his rate is A/2. The rates "
            "A, S and A/2 are in harmonic progression, so their reciprocals are in arithmetic progression: "
            "2/S=1/A+2/A=3/A, hence S=2A/3. The completed job is 4A+9(2A/3)+16(A/2)=18A. "
            "Sunil alone therefore needs 18A/(2A/3)=27 days."
        ),
    },
    "cat-pyq-2023-qa-15": {
        "prompt_contains": "After meeting each other, Arvind takes 6 hours",
        "expected_answer_text": "972",
        "explanation": (
            "Let t be the time to meet and v Sunil's speed. Arvind's remaining 6-hour trip is the distance "
            "Sunil covered before meeting: vt=54×6=324. Sunil's remaining distance 24v equals Arvind's "
            "pre-meeting distance 54t. Combining gives t²=6×24=144, so t=12 and v=27 km/h. The route "
            "length is (54+27)×12=972 km."
        ),
    },
    "cat-pyq-2023-qa-16": {
        "prompt_contains": "invests Rs. 22000 for 6 years",
        "expected_answer_text": "20808",
        "explanation": (
            "At 4% compounded half-yearly, the six-year growth factor is 1.02¹². Sunil's five-year "
            "compounded investment followed by one year at 10% simple interest has factor 1.02¹⁰×1.10. "
            "Equating final amounts gives P=22000×1.02²/1.10=Rs.20,808."
        ),
    },
    "cat-pyq-2023-qa-17": {
        "prompt_contains": "angle between the two tangents equal to 60°",
        "expected_answer": 3,
        "explanation": (
            "The circle has center (−2,3) and radius 4. For two tangents meeting at 60°, the center-to-"
            "intersection line bisects that angle; the right triangle with tangent radius 4 has a 30° "
            "angle at the intersection, so its hypotenuse is 8. The locus is the concentric circle of radius 8. "
            "On x=6, the horizontal offset from the center is already 8, so y=3 and the point is (6,3) (choice D)."
        ),
    },
    "cat-pyq-2023-qa-18": {
        "prompt_contains": "AB : CD = 2:1 and BC : AD = 5:4",
        "expected_answer": 2,
        "explanation": (
            "Because A,B,C,D are cyclic, ∠ABD=∠ACD and ∠CBD=∠CAD. Using areas of triangles ABE and CBE "
            "with their common altitude to AC gives AE/CE=(AB/BC)(sin∠ABD/sin∠CBD). In triangle ACD, "
            "the sine ratio is AD/CD, so AE/CE=(AB/CD)(AD/BC)=2×4/5=8/5 (choice C)."
        ),
    },
    "cat-pyq-2023-qa-19": {
        "prompt_contains": "areas of Δ ABP",
        "expected_answer_text": "2",
        "explanation": (
            "Area ABC=(1/2)·5·12=30, so area ABP=30/1.5=20. The three areas in AP are therefore "
            "20,25,30. With the same altitude from A to BC, BP=2·20/5=8 and BQ=2·25/5=10; hence PQ=2 cm."
        ),
    },
    "cat-pyq-2023-qa-20": {
        "prompt_contains": "natural numbers up to 1000 with non-repeating digits",
        "expected_answer": 3,
        "explanation": (
            "Count by length: 9 one-digit numbers; 9×9=81 two-digit numbers; and 9×9×8=648 three-digit "
            "numbers. The four-digit number 1000 repeats zero, so it is excluded. Total=9+81+648=738 (choice D)."
        ),
    },
    "cat-pyq-2023-qa-21": {
        "prompt_contains": "1/(√y + √z) is the arithmetic mean",
        "expected_answer": 2,
        "explanation": (
            "Set a=√x, b=√y, c=√z. The condition is 2/(b+c)=1/(a+c)+1/(a+b). Clearing positive "
            "denominators and cancelling 2a(b+c) gives 2a²=b²+c², i.e. 2x=y+z. Thus x is the arithmetic "
            "mean of y and z, so y,x,z are in arithmetic progression (choice C)."
        ),
    },
    "cat-pyq-2023-qa-22": {
        "prompt_contains": "number of organisms at 8 am every day",
        "expected_answer_text": "19",
        "explanation": (
            "Let aₙ be the population on day n. Shifting by 3 gives aₙ+3=2(aₙ₋₁+3), so "
            "aₙ+3=5·2ⁿ⁻¹ and aₙ=5·2ⁿ⁻¹−3. At n=18 this is 655,357, below one million; "
            "at n=19 it is 1,310,717, so the least n is 19."
        ),
    },
    "cat-pyq-2020-qa-06": {
        "prompt_contains": "2ˣ + 2⁻ˣ",
        "expected_answer": 1,
        "explanation": (
            "For every real x, 2ˣ + 2⁻ˣ ≥ 2, with equality only at x = 0. "
            "The right side 2 − (x − 2)² is at most 2, with equality only at x = 2. "
            "The two sides therefore cannot be equal for any real x. There are 0 solutions (choice B)."
        ),
    },
    "cat-pyq-2020-qa-11": {
        "prompt_contains": "(x + 1/x)²",
        "expected_answer_text": "1",
        "explanation": (
            "Let t = x + 1/x, with x ≠ 0. Then t² − 3t + 2 = 0, so t = 1 or 2. "
            "For real nonzero x, x + 1/x ≤ −2 or ≥ 2, so t = 1 is impossible. "
            "The equation x + 1/x = 2 has the single solution x = 1. Thus there is 1 distinct real root."
        ),
    },
    "cat-pyq-2020-qa-21": {
        "prompt_contains": "2^(y² log₃ 5)",
        "expected_answer": 0,
        "explanation": (
            "Take log base 3 of both sides and divide by log₃ 5: "
            "y² log₃ 2 = log₂ 3. Since log₃ 2 = 1/log₂ 3, "
            "y² = (log₂ 3)². Given y < 0, y = −log₂ 3 = log₂(1/3), choice A."
        ),
    },
    "cat-pyq-2021-qa-04": {
        "prompt_contains": "log₁₀(1 / √(1 − x²))",
        "expected_answer_text": "99",
        "explanation": (
            "The source OCR flattened the square-root denominator. Apti4all's written "
            "solution uses log₁₀(1/√(1−x²)), consistent with the radical notation "
            "in the other terms. Let A=log₁₀(1+x), B=log₁₀(1−x). Then the equation is "
            "5−A/2+2B=−(A+B)/2, so 5=−5B/2 and B=−2. Thus 1−x=10⁻², "
            "x=0.99 and 100x=99. This repairs the OCR, not the source key; the result "
            "also matches the supplied key and the written secondary solution."
        ),
    },
    "cat-pyq-2020-dilr-01": {
        "prompt_contains": "If Damodaran does not get a bonus",
        "expected_answer": 1,
        "explanation": CAT2020_DRIVER_PROOF + "With a 1 and two 5s, Damodaran can reach a maximum total of 18, giving 18/5=3.6 (option B).",
    },
    "cat-pyq-2020-dilr-02": {
        "prompt_contains": "If Eman gets a bonus",
        "expected_answer": 2,
        "explanation": CAT2020_DRIVER_PROOF + "Eman's minimum bonus-eligible average is 3 (option C).",
    },
    "cat-pyq-2020-dilr-03": {
        "prompt_contains": "minimum possible value of the monthly payment",
        "expected_answer": 1,
        "explanation": CAT2020_DRIVER_PROOF + "The smallest of the five minimum payments is Eman's ₹1700 (option B).",
    },
    "cat-pyq-2020-dilr-04": {
        "prompt_contains": "maximum possible value of the monthly payment",
        "expected_answer": 0,
        "explanation": CAT2020_DRIVER_PROOF + "The largest of the five maximum payments is Barun's ₹1960 (option A).",
    },
    "cat-pyq-2020-dilr-11": {
        "prompt_contains": "did not appear for the Mathematics examination",
        "expected_answer": 0,
        "explanation": CAT2020_MARKS_PROOF + "Carl is the student who missed Mathematics (option A).",
    },
    "cat-pyq-2020-dilr-12": {
        "prompt_contains": "did not appear for the English examination",
        "expected_answer": 3,
        "explanation": CAT2020_MARKS_PROOF + "Esha and Foni are the two students who missed English (option D).",
    },
    "cat-pyq-2020-dilr-13": {
        "prompt_contains": "did not appear for the Hindi examination",
        "expected_answer": 2,
        "explanation": CAT2020_MARKS_PROOF + "Both Alva and Deep missed Hindi, though which one also missed Science is not fixed (option C).",
    },
    "cat-pyq-2020-dilr-14": {
        "prompt_contains": "missed the Science examination",
        "expected_answer": 3,
        "explanation": CAT2020_MARKS_PROOF + "Bithi definitely missed Science, as did exactly one of Alva and Deep (option D).",
    },
    "cat-pyq-2020-dilr-15": {
        "prompt_contains": "missed exactly one examination",
        "expected_answer_text": "3",
        "explanation": CAT2020_MARKS_PROOF + "Carl and Esha each missed one exam; one of Alva/Deep missed Hindi only. Hence 3 students missed exactly one.",
    },
    "cat-pyq-2020-dilr-16": {
        "prompt_contains": "definite about which examinations they missed",
        "expected_answer_text": "4",
        "explanation": CAT2020_MARKS_PROOF + "Bithi, Carl, Esha and Foni have fixed absence sets; Alva and Deep swap the Hindi-only and Hindi+Science roles. Hence 4 students are definite.",
    },
    "cat-pyq-2023-dilr-01": {
        "prompt_contains": "Which two candidates can belong to the same department?",
        "expected_answer": 0,
        "explanation": CAT2023_FACULTY_PROOF + "Only Pakrasi and Qureshi share a department in either feasible layout (choice A).",
    },
    "cat-pyq-2023-dilr-02": {
        "prompt_contains": "number of votes that Prof. Qureshi received from a single department",
        "expected_answer": 3,
        "explanation": CAT2023_FACULTY_PROOF + "All nine non-candidate F&A members vote for Qureshi, so 9 is possible (choice D).",
    },
    "cat-pyq-2023-dilr-03": {
        "prompt_contains": "If Prof. Samuel belongs to B&H",
        "expected_answer": 1,
        "explanation": CAT2023_FACULTY_PROOF + "With Samuel fixed in B&H, Ramaswamy must be the O&Q candidate and Pakrasi/Qureshi are the M&S pair; both statements follow (choice B).",
    },
    "cat-pyq-2023-dilr-04": {
        "prompt_contains": "What best can be concluded about the candidate from O&Q?",
        "expected_answer": 0,
        "explanation": CAT2023_FACULTY_PROOF + "The two feasible layouts put either Ramaswamy or Samuel in O&Q (choice A).",
    },
    "cat-pyq-2023-dilr-05": {
        "prompt_contains": "Non-candidates from M&S voted for Prof. Qureshi",
        "expected_answer": 3,
        "explanation": CAT2023_FACULTY_PROOF + "M&S non-candidates vote for Ramaswamy, while F&A non-candidates vote for Qureshi; only statement B is true (choice D).",
    },
    "cat-pyq-2023-dilr-06": {
        "prompt_contains": "How many houses are vacant in Block XX?",
        "expected_answer_text": "3",
        "explanation": CAT2023_HOUSING_PROOF + "A1, C1 and B2 are the three vacant houses in Block XX.",
    },
    "cat-pyq-2023-dilr-08": {
        "prompt_contains": "number of vacant houses in Row-2",
        "expected_answer": 0,
        "explanation": CAT2023_HOUSING_PROOF + "The two feasible layouts leave either B2/E2/F2 or B2/E2 vacant in Row 2, so the answer is either 3 or 2 (choice A).",
    },
    "cat-pyq-2023-dilr-09": {
        "prompt_contains": "maximum possible quoted price (in lakhs of Rs.) for a vacant house in Column-E",
        "expected_answer_text": "21",
        "explanation": CAT2023_HOUSING_PROOF + "E1 is fixed at 15 lakhs; E2 can reach 21 lakhs when both D2 and F2 are occupied, which is the maximum.",
    },
    "cat-pyq-2023-dilr-10": {
        "prompt_contains": "Which house in Block YY has parking space?",
        "expected_answer": 2,
        "explanation": CAT2023_HOUSING_PROOF + "E1 is vacant, has one occupied neighbor, and with parking is priced at 12 + 0 + 3 = 15 lakhs, the required YY minimum; the other YY houses cannot carry the sole parking space while preserving that minimum (choice C).",
    },
    "cat-pyq-2023-dilr-11": {
        "prompt_contains": "How many UK applications were scheduled on that day?",
        "expected_answer_text": "0",
        "explanation": CAT2023_VISA_PROOF + "No UK applications were scheduled; 20 slots × 0 gives 0 for the day.",
    },
    "cat-pyq-2023-dilr-12": {
        "prompt_contains": "maximum possible value of the total time",
        "expected_answer_text": "200",
        "explanation": CAT2023_VISA_PROOF + "The maximum is 40 Others applications × 5 minutes each = 200 aggregate processing minutes.",
    },
    "cat-pyq-2023-dilr-13": {
        "prompt_contains": "time when Nandini's application process got over",
        "expected_answer": 0,
        "explanation": CAT2023_VISA_PROOF + "Nandini starts at 9:32.5 after Ira's counter frees and finishes 12.5 minutes later, at 9:45 (choice A).",
    },
    "cat-pyq-2023-dilr-14": {
        "prompt_contains": "Which of the following statements is false?",
        "expected_answer": 1,
        "explanation": CAT2023_VISA_PROOF + "Mahira starts at 9:30, before Nandini starts at 9:32.5, so the claim that Mahira started after Nandini is false (choice B). Osman finishes by 9:35, before Vijay at 9:37.5 and before 9:45; Mahira also finishes before Nandini.",
    },
    "cat-pyq-2023-dilr-15": {
        "prompt_contains": "When did the application processing for all US applicants get over",
        "expected_answer": 3,
        "explanation": CAT2023_VISA_PROOF + "In the last 1:45 pm slot, the fifth US applicant starts at 1:55 and takes 10 minutes, finishing at 2:05 pm (choice D).",
    },
    "cat-pyq-2023-dilr-16": {
        "prompt_contains": "How many individual ratings cannot be determined",
        "expected_answer_text": "0",
        "explanation": CAT2023_RATINGS_PROOF + "The constraints determine all 25 cells, so none is undetermined.",
    },
    "cat-pyq-2023-dilr-17": {
        "prompt_contains": "To how many workers did R2 give a rating of 4?",
        "expected_answer_text": "0",
        "explanation": CAT2023_RATINGS_PROOF + "R2's row is 2,2,1,5,1; it contains no rating of 4.",
    },
    "cat-pyq-2023-dilr-18": {
        "prompt_contains": "What rating did R1 give to Xavier?",
        "expected_answer_text": "3",
        "explanation": CAT2023_RATINGS_PROOF + "In the unique matrix, the R1–Xavier cell is 3.",
    },
    "cat-pyq-2023-dilr-19": {
        "prompt_contains": "median of the ratings given by R3",
        "expected_answer_text": "4",
        "explanation": CAT2023_RATINGS_PROOF + "R3's sorted ratings are 1,4,4,5,5, so its median is 4.",
    },
    "cat-pyq-2023-dilr-20": {
        "prompt_contains": "gave its median rating to exactly one of the workers",
        "expected_answer": 2,
        "explanation": CAT2023_RATINGS_PROOF + "Restaurant medians are R1=4, R2=2, R3=4, R4=3 and R5=4. R1, R2, R3 and R5 each give their median to two workers; only R4 gives its median 3 to exactly one (choice C).",
    },
    "cat-pyq-2021-dilr-02": {
        "prompt_contains": "percentage increase in sales in Furniture category",
        "expected_answer": 1,
        "explanation": (
            "From the graph, 2019 furniture sales total 1.9 + 6.2 + 2.0 + 4.4 = ₹14.5m; "
            "2020 totals 2.2 + 7.0 + 2.1 + 4.5 = ₹15.8m. The increase is "
            "(15.8−14.5)/14.5 × 100 ≈ 8.97%, so the nearest listed value is 8%. "
            "This is recalculated from the embedded chart, not just copied from the key."
        ),
    },
    "cat-pyq-2021-dilr-03": {
        "prompt_contains": "sales of ₹ 4 million or more in 2019",
        "expected_answer_text": "1",
        "explanation": (
            "Among categories with 2019 sales of at least ₹4m, Chairs, Tables and Storage "
            "rise by less than 25% on the chart. Phones is the only one whose 2019 marker is "
            "at least ₹4m and whose 2020 bar exceeds it by more than 25%. The count is 1."
        ),
    },
    "cat-pyq-2021-dilr-04": {
        "prompt_contains": "improvement index for a category",
        "expected_answer": 3,
        "explanation": (
            "Read each category's largest subcategory percentage increase from the chart. "
            "Furniture is led by Chairs (about 13%); technology by Accessories (about 40%); "
            "office supplies by Appliances (about 60%). Thus the increasing order is "
            "furniture, technology, office supply."
        ),
    },
    "cat-pyq-2021-dilr-05": {
        "prompt_contains": "Who are Gowtham",
        "expected_answer": 1,
        "explanation": CAT2021_NETWORK_PROOF + "Gowtham's three acquaintances are Dhinesh, Ezhil and Fani (choice B).",
    },
    "cat-pyq-2021-dilr-06": {
        "prompt_contains": "Which of these pairs share the same type of relationship?",
        "expected_answer": 3,
        "explanation": CAT2021_NETWORK_PROOF + "Both Bharatan–Ezhil and Fani–Gowtham are acquaintances (choice D).",
    },
    "cat-pyq-2021-dilr-07": {
        "prompt_contains": "Who is an acquaintance of Amudha?",
        "expected_answer": 0,
        "explanation": CAT2021_NETWORK_PROOF + "Amudha's sole acquaintance is Dhinesh (choice A).",
    },
    "cat-pyq-2021-dilr-08": {
        "prompt_contains": "Who is an acquaintance of Chandran?",
        "expected_answer": 2,
        "explanation": CAT2021_NETWORK_PROOF + "Chandran's sole acquaintance is Fani (choice C).",
    },
    "cat-pyq-2021-dilr-09": {
        "prompt_contains": "How many friends does Ezhil have?",
        "expected_answer_text": "3",
        "explanation": CAT2021_NETWORK_PROOF + "Ezhil's friends are Amudha, Dhinesh and Fani, so the count is 3.",
    },
    "cat-pyq-2021-dilr-10": {
        "prompt_contains": "friend or a friend-of-a-friend of Ezhil",
        "expected_answer_text": "4",
        "explanation": CAT2021_NETWORK_PROOF + "Ezhil's direct friends are Amudha, Dhinesh and Fani. Dhinesh's friend Bharatan is the only additional person reached in two steps, so the total is 4.",
    },
    "cat-pyq-2021-dilr-11": {
        "prompt_contains": "number of units of fruit salad sold in the first hour",
        "expected_answer": 3,
        "explanation": CAT2021_SMOOTHIE_PROOF + "Narmada always sells one fruit salad in Hour 1; Kaveri sells none there, and Ganga may sell zero or one. Thus the total is either 1 or 2 (choice D).",
    },
    "cat-pyq-2021-dilr-12": {
        "prompt_contains": "Which of the following is NECESSARILY true?",
        "expected_answer": 2,
        "explanation": CAT2021_SMOOTHIE_PROOF + "Ganga's two feasible configurations both leave mango and milk, never apple. Therefore she did not sell leftover apples (choice C).",
    },
    "cat-pyq-2021-dilr-13": {
        "prompt_contains": "total number of units of milk the three women had in the beginning",
        "expected_answer": 0,
        "explanation": CAT2021_SMOOTHIE_PROOF + "Initial milk equals milk used in products plus the leftover unit (if milk is one of the two leftovers): Ganga has 7 or 8, Kaveri 6 or 7, and Narmada 5. The possible totals are 18, 19 and 20 (choice A).",
    },
    "cat-pyq-2021-dilr-14": {
        "prompt_contains": "three leftover units of mangoes were sold",
        "expected_answer_text": "6",
        "explanation": CAT2021_SMOOTHIE_PROOF + "Ganga and Narmada necessarily leave one mango each. Three mango leftovers therefore force Kaveri's mango+milk leftover case. The resulting apple-smoothie counts are Ganga 2, Kaveri 2 and Narmada 2, total 6.",
    },
    "cat-pyq-2021-dilr-15": {
        "prompt_contains": "sequence of number of papers written by B, C, E and G",
        "expected_answer": 2,
        "explanation": CAT2021_JOURNAL_PROOF + "B,C,E,G wrote 1,2,2,3 papers, respectively (choice C).",
    },
    "cat-pyq-2021-dilr-16": {
        "prompt_contains": "How many papers were written by Indian authors?",
        "expected_answer_text": "8",
        "explanation": CAT2021_JOURNAL_PROOF + "The Indian authors A, B, F and G wrote 3+1+1+3=8 papers.",
    },
    "cat-pyq-2021-dilr-17": {
        "prompt_contains": "Which of the following statement(s) MUST be true?",
        "expected_answer": 0,
        "explanation": CAT2021_JOURNAL_PROOF + "Every issue contains at least one paper from each country. Statement B fails: April has three Logistics papers (H, B and E). Only Statement A is true (choice A).",
    },
    "cat-pyq-2021-dilr-18": {
        "prompt_contains": "Which of the following statements is FALSE?",
        "expected_answer": 2,
        "explanation": CAT2021_JOURNAL_PROOF + "Chinese papers number one per issue; each issue has Automation; and Indian authors contribute two per issue. Logistics counts by issue are 1,3,2,1, so the false statement is that every issue has exactly two Logistics papers (choice C).",
    },
    "cat-pyq-2021-dilr-19": {
        "prompt_contains": "Which of the following statements is FALSE?",
        "expected_answer": 2,
        "explanation": CAT2021_JOURNAL_PROOF + "Manufacturing counts in January, April, July and October are 2,1,0,2. Therefore the statement claiming two Manufacturing papers in July is false (choice C).",
    },
    "cat-pyq-2021-dilr-20": {
        "prompt_contains": "sequence of number of papers by authors from Automation",
        "expected_answer": 0,
        "explanation": CAT2021_JOURNAL_PROOF + "There are six Automation, five Manufacturing and seven Logistics papers, respectively (choice A).",
    },
    "cat-pyq-2024-qa-01": {
        "prompt_contains": "area, in sq. units, of the region defined by the inequalities",
        "expected_answer": 1,
        "explanation": (
            "Complete squares: x²+y²+4(x−y)=(x+2)²+(y−2)²−8. The second inequality "
            "therefore describes the annulus 4≤(x+2)²+(y−2)²≤8, with radii 2 and 2√2. "
            "The line y=x+4 passes through the center (−2,2), so y≥x+4 cuts the annulus in exactly half. "
            "Its area is ½π[(2√2)²−2²]=2π (choice B)."
        ),
    },
    "cat-pyq-2024-qa-02": {
        "prompt_contains": "sum of all real values of k",
        "expected_answer": 3,
        "explanation": (
            "Write 1/8=2⁻³ and 1/32768=2⁻¹⁵. Equating powers gives −3k−5=−3−15/k, "
            "or 3k²+2k−15=0. The sum of the two real roots is −2/3. The supplied answer table keys choice D; the source's flattened final option is restored as −2/3."
        ),
    },
    "cat-pyq-2024-qa-03": {
        "prompt_contains": "sum of all four-digit numbers that can be formed",
        "expected_answer_text": "31",
        "explanation": (
            "There are 4! permutations, and each of a,b,c,d appears six times in each place. "
            "Their total is 6(a+b+c+d)×1111=6666(a+b+c+d). Since this equals 153310+n, "
            "the only single-digit n is 8 with digit-sum 23. Thus a+b+c+d+n=31."
        ),
    },
    "cat-pyq-2024-qa-04": {
        "prompt_contains": "Renu would take 15 days working 4 hours per day",
        "expected_answer_text": "6",
        "explanation": (
            "The task is 60 Renu-hours or 40 Seema-hours. If Seema works d days, Renu works 2d days; "
            "at 2 hours/day and 4 hours/day respectively, they complete 4d/60+d×4/40=d/15+d/10=d/6 "
            "of the job. Setting this to 1 gives d=6 days."
        ),
    },
    "cat-pyq-2024-qa-05": {
        "prompt_contains": "aₙ = ⌊√n⌋",
        "expected_answer_text": "217",
        "explanation": (
            "Group n by its integer square root: n=1 contributes 1; 2–3 contribute 1 each; "
            "4–8 contribute 2 each; 9–15 contribute 3 each; 16–24 contribute 4 each; "
            "25–35 contribute 5 each; 36–48 contribute 6 each; and 49–50 contribute 7 each. "
            "The sum is 1+2+10+21+36+55+78+14=217 (choice A)."
        ),
    },
    "cat-pyq-2024-qa-07": {
        "prompt_contains": "greatest integer not exceeding x",
        "expected_answer_text": "31",
        "explanation": (
            "Let L=log₁₀x. Then log₁₀₀x=L/2 and log₁₀₀₀x=L/3, so "
            "(4+2+8/3)L=13 and L=3/2. Hence x=10^(3/2)=10√10≈31.62 and ⌊x⌋=31."
        ),
    },
    "cat-pyq-2024-qa-09": {
        "prompt_contains": "Finally, when the shop sells half of the remaining quantity",
        "expected_answer": 2,
        "explanation": (
            "Reverse the final sale: if q is the starting quantity, the amounts remaining after each "
            "customer are q/2−3, q/4−4.5, and q/8−5.25. Setting the last to zero gives q=42 kg (choice C)."
        ),
    },
    "cat-pyq-2024-qa-10": {
        "prompt_contains": "4(x² + y² + z²) = a",
        "expected_answer": 1,
        "explanation": (
            "By Cauchy, x−y−z≤√(3(x²+y²+z²))=√(3a/4), so a+3=4(x−y−z)≤2√(3a). "
            "Squaring yields (a−3)²≤0, hence a=3; equality is attained at "
            "(x,y,z)=(1/2,−1/2,−1/2). The supplied answer table keys choice B; the A/B order is preserved from the source."
        ),
    },
    "cat-pyq-2024-qa-11": {
        "prompt_contains": "total number of such functions f",
        "expected_answer": 3,
        "explanation": (
            "Count onto maps from six elements to three labeled values by inclusion–exclusion: "
            "3⁶−3·2⁶+3·1⁶=729−192+3=540 (choice D)."
        ),
    },
    "cat-pyq-2024-qa-12": {
        "prompt_contains": "The selling price of a product is fixed to ensure 40% profit",
        "expected_answer": 2,
        "explanation": (
            "Let the original cost be C, so its selling price is 1.4C. With cost 40% lower and selling "
            "price Rs.5 lower, the new 50% profit equation is 1.4C−5=1.5(0.6C)=0.9C. Thus C=10 and "
            "the original selling price is Rs.14 (choice C)."
        ),
    },
    "cat-pyq-2024-qa-13": {
        "prompt_contains": "average of first two numbers is 1 more than the first number",
        "expected_answer_text": "15",
        "explanation": (
            "Let the first number be x. The first condition gives the second as x+2. The first-three "
            "average is then 2 more than x+1, namely x+3, forcing the third number to x+7. The first-four "
            "average is x+6, so the fourth number is x+15. The numbers increase, and largest−smallest=15."
        ),
    },
    "cat-pyq-2024-qa-14": {
        "prompt_contains": "If the interests received from bank A and bank B are in the ratio 10:13",
        "expected_answer": 0,
        "explanation": (
            "Bank A interest is 10000·0.05t=500t, leaving 10000+500t for bank B. Its five-year "
            "interest is 0.06·5(10000+500t)=3000+150t. Set 500t/(3000+150t)=10/13; solving gives t=6 years."
        ),
    },
    "cat-pyq-2024-qa-15": {
        "prompt_contains": "total number of unsold fruits",
        "expected_answer_text": "66",
        "explanation": (
            "Let apples and mangoes be 5k and 2k; oranges are 187−7k. The unsold apple/orange ratio gives "
            "2(5k−75)=3(187−7k)/2, hence k=21. Unsold counts are 30 apples, 16 mangoes and 20 oranges, "
            "for a total of 66."
        ),
    },
    "cat-pyq-2024-qa-16": {
        "prompt_contains": "radius of incircle of ADE",
        "expected_answer_text": "10",
        "explanation": (
            "Since E is the midpoint of CD, DE=28 and AD=45. Triangle ADE is right-angled at D, with "
            "AE=√(28²+45²)=53. The inradius of a right triangle is (legs−hypotenuse)/2, so "
            "r=(28+45−53)/2=10 cm."
        ),
    },
    "cat-pyq-2024-qa-17": {
        "prompt_contains": "common negative root",
        "expected_answer_text": "38",
        "explanation": (
            "Let r<0 be the common root. The third equation combined with the first gives nr=−26; "
            "substituting into the second yields r²=9, hence r=−3 and n=26/3. The first equation then "
            "gives m=6. Therefore 2m+3n=12+26=38."
        ),
    },
    "cat-pyq-2024-qa-18": {
        "prompt_contains": "percentage of their total income that will be paid as house rent",
        "expected_answer": 1,
        "explanation": (
            "Let September incomes be 8k, 6k and 5k. The fixed rent is 15%·8k+12%·6k+18%·5k=2.82k. "
            "October total income is 8.8k+6.72k+5.75k=21.27k, so the rent share is "
            "(2.82/21.27)×100≈13.26% (choice B)."
        ),
    },
    "cat-pyq-2024-qa-19": {
        "prompt_contains": "2x₆ + 2x₉ = x₁₁ + x₁₃",
        "expected_answer": 3,
        "explanation": (
            "Write xₙ=a+(n−1)d. The condition becomes 4a+26d=2a+22d, so a=−2d. "
            "Since x₅=a+4d=−4, d=−2 and a=4. Thus x₁₀₀=4+99(−2)=−194 (choice D)."
        ),
    },
    "cat-pyq-2024-qa-20": {
        "prompt_contains": "process of pouring out two-thirds the content and replacing with water",
        "expected_answer": 1,
        "explanation": (
            "Each operation leaves one-third of the milk then present. After four operations the milk "
            "fraction is (1/3)⁴=1/81; the remaining 80/81 is water. Therefore milk:water=1:80 (choice B)."
        ),
    },
    "cat-pyq-2024-qa-21": {
        "prompt_contains": "cross each other in exactly 1 hour 30 minutes",
        "expected_answer": 2,
        "explanation": (
            "Their combined speed is 45/1.5=30 km/h. If Anil's speed is v, the arrival-time difference "
            "is 45/v−45/(30−v)=1.25. v=12 satisfies this equation (3.75−2.5=1.25); solving the quadratic "
            "gives the other root outside 0<v<30, so Anil's speed is 12 km/h (choice C)."
        ),
    },
    "cat-pyq-2024-qa-22": {
        "prompt_contains": "When 10¹⁰⁰ is divided by 7",
        "expected_answer": 2,
        "explanation": (
            "Powers of 10 modulo 7 repeat every six: 3,2,6,4,5,1. Since 100≡4 (mod 6), "
            "10¹⁰⁰≡10⁴≡4 (mod 7), so the remainder is 4 (choice C)."
        ),
    },
    "cat-pyq-2024-qa-08": {
        "prompt_contains": "positive square root of 29 − 12√5",
        "expected_answer": 3,
        "explanation": (
            "Compute √(29−12√5) by writing 29−12√5=(2√5−3)²; since 2√5>3, "
            "the positive square root is 2√5−3. Therefore a=−3 and b√n=2√5. "
            "For integer b and natural n, b²n=20. The possible positive integer pairs "
            "(b,n) are (1,20) and (2,5), giving a+b+n values 18 and 4. The maximum is "
            "18 (choice D). The secondary answer agrees, although its written derivation "
            "is malformed; this result is independently derived here."
        ),
    },
    # CAT 2023 VARC: explanation overrides for the remaining scored items.
    # Answer indices/text are guarded against the established content crosswalk.
    "cat-pyq-2023-varc-02": {
        "prompt_contains": "would weaken the passage's claim about the relationship",
        "expected_answer": 1,
        "explanation": (
            "The passage says mainstream English fiction has privileged Christian, white, male travel "
            "experiences and metropolitan settings, unlike the Indian Ocean novels. Option B affirms that "
            "contrast, so it does not weaken the claim and is the EXCEPT answer. The other choices suggest "
            "Orientalist or nostalgic portrayals of Indian Ocean Africa, or deny the described mainstream focus."
        ),
    },
    "cat-pyq-2023-varc-04": {
        "prompt_contains": "claims contribute to the \"remapping\" discussed by the passage",
        "expected_answer": 1,
        "explanation": (
            "The passage locates early global connections in the Indian Ocean and describes movement and "
            "exchange across the southern world. It does not say cosmopolitanism originated in the West and "
            "travelled east; that reverses the passage's framing. The other options support the remapping "
            "through a global-south origin, regional histories beyond the nation, and non-European trade."
        ),
    },
    "cat-pyq-2023-varc-06": {
        "prompt_contains": "All of the following can be inferred from the passage EXCEPT",
        "expected_answer": 3,
        "explanation": (
            "The passage supports the historical racist use of some scholarship, colonial-era changes to "
            "Australian agriculture, and the limited role of individual contingency in the Inuit clothing "
            "example. It does not claim that most human phenomena are cultural/individual rather than "
            "geographic; the opening explicitly says both geographic and non-geographic factors matter."
        ),
    },
    "cat-pyq-2023-varc-08": {
        "prompt_contains": "scholars who are not geographers for all of the following reasons EXCEPT",
        "expected_answer": 1,
        "explanation": (
            "The passage criticises non-geographers' reflex rejection of geographic explanations, historians' "
            "habit of stressing contingency, and lack of technical geographic training. It does not accuse "
            "them of outdated interpretations of cultural and historical phenomena; that is the exception."
        ),
    },
    "cat-pyq-2023-varc-09": {
        "prompt_contains": "Sahlins's main goal in writing his essay",
        "expected_answer": 0,
        "explanation": (
            "The essay's empirical examples serve a philosophical and political project: challenging "
            "acquisitive capitalist life and making alternative, non-materialist ways of living imaginable. "
            "The first option captures that purpose; the passage does not claim that foragers were ignorant "
            "of alternatives or that material progress began with egalitarianism."
        ),
    },
    "cat-pyq-2023-varc-11": {
        "prompt_contains": "The author of the passage mentions Galbraith's",
        "expected_answer": 2,
        "explanation": (
            "The essay's title deliberately echoes Galbraith's skeptical account of American affluence and "
            "inequality. Sahlins uses foraging societies to challenge the same consumerist assumptions, so "
            "the reference highlights a shared critique of contemporary consumerism and inequality."
        ),
    },
    "cat-pyq-2023-varc-12": {
        "prompt_contains": "The author mentions Tanzania's Hadza community",
        "expected_answer": 2,
        "explanation": (
            "The Hadza lived near farmers and knew about that alternative, yet chose not to adopt it. Sahlins "
            "uses this to show that foraging was not simply ignorance or victimhood: societies can make "
            "deliberate choices about how they live."
        ),
    },
    "cat-pyq-2023-varc-13": {
        "prompt_contains": "Which one of the following has NOT contributed to the growing wolf population",
        "expected_answer": 2,
        "explanation": (
            "The passage attributes recovery to rural depopulation, forest expansion, fewer hunters, legal "
            "protection and monitoring. The royal Luparii were historic wolf-catchers whose office was "
            "created to eradicate wolves; its closure is not given as a recent cause of today's population growth."
        ),
    },
    "cat-pyq-2023-varc-15": {
        "prompt_contains": "Which one of the following statements, if true, would weaken the author's claims",
        "expected_answer": 3,
        "explanation": (
            "The author argues wolf parks and wolf-related tourism can bring income and jobs to rural areas, "
            "partly offsetting farmers' losses. Evidence that wolves are attacking tourists would undermine "
            "that benefit by discouraging visits and damaging the tourism case."
        ),
    },
    "cat-pyq-2023-varc-16": {
        "prompt_contains": "possible economic solution to an existing issue facing Lozère",
        "expected_answer": 3,
        "explanation": (
            "The passage recognises farmers' real livestock losses while also noting environmentalists' view "
            "that wolves indicate ecological health, and proposes tourism as another source of rural income. "
            "The competing interests at the centre are farmers and environmentalists."
        ),
    },
    "cat-pyq-2023-varc-17": {
        "prompt_contains": "This philosophical cut at one's core beliefs",
        "expected_answer": 3,
        "explanation": (
            "Place the sentence at blank (2). The preceding sentence says familiar beliefs can become "
            "implausible and require replacement; ‘this philosophical cut’ refers back to that rupture. "
            "The following ‘What's worse’ then escalates from that already difficult disruption to the "
            "distress of remaining without a defensible replacement. The answer text is Option 2."
        ),
    },
    "cat-pyq-2023-varc-18": {
        "prompt_contains": "The discovery helps to explain archeological similarities",
        "expected_answer": 0,
        "explanation": (
            "The sentence belongs at blank (3). It first refers back to the preceding discovery that an "
            "ancestral source contributed to the Japanese gene pool; the next sentence's ‘They’ then names "
            "the archaeological parallels—similar projectile points. Blank (3) creates the discovery-to-"
            "evidence link, before the closing sentence generalises the genetic and cultural connection."
        ),
    },
    "cat-pyq-2023-varc-19": {
        "prompt_contains": "Five jumbled up sentences (labelled 1, 2, 3, 4 and 5)",
        "expected_answer_text": "3",
        "explanation": (
            "Sentences 5, 1, 4 and 3 form the paragraph: 5 introduces the capacity to infer others' mental "
            "states; 1 names it as theory of mind; 4 traces its development from infancy to adulthood; and "
            "3 comments on its evolutionary origin. Sentence 2 shifts to the label ‘theory of mind’ and "
            "cognitive ability in a way that does not advance this sequence, so it is the odd sentence."
        ),
    },
    "cat-pyq-2023-varc-20": {
        "prompt_contains": "Five jumbled up sentences (labelled 1, 2, 3, 4 and 5)",
        "expected_answer_text": "2",
        "explanation": (
            "Sentences 1, 5, 4 and 2 stay on the irregular naming patterns for English numbers: the missing "
            "‘one-teen’ example, the general lack of rules, the teens, and the separate tens pattern. Sentence "
            "3 instead shifts to how long children take to learn the words; that developmental point is not "
            "continued by the other sentences and is the odd one out."
        ),
    },
    "cat-pyq-2023-varc-21": {
        "prompt_contains": "four sentences (labelled 1, 2, 3 and 4) given below, when properly sequenced",
        "expected_answer_text": "4123",
        "explanation": (
            "Sentence 4 opens with the broad question about why some crimes remain under scrutiny. Sentence "
            "1 narrows it to the ‘unusual elements’; 2 supplies examples (depravity or mystery); and 3 "
            "concludes that unsolved cases offer something ordinary murder does not. The order is 4-1-2-3."
        ),
    },
    "cat-pyq-2023-varc-22": {
        "prompt_contains": "four sentences (labelled 1, 2, 3 and 4) given below, when properly sequenced",
        "expected_answer_text": "4123",
        "explanation": (
            "Sentence 4 establishes the contrast between localised human bias and the wider reach of AI. "
            "Sentence 1 explains the scale effect; 2 clarifies that the bias is carried by training data "
            "rather than created by algorithms; and 3 concludes that AI bias is easier to identify and fix "
            "than entrenched human bias. The sequence is 4-1-2-3."
        ),
    },
    "cat-pyq-2023-varc-23": {
        "prompt_contains": "Manipulating information was a feature of history",
        "expected_answer": 3,
        "explanation": (
            "The passage's main point is that information manipulation is old, but modern technology and "
            "social networks have made its fabrication and amplification unprecedentedly easy and broad. "
            "The fourth summary captures both the historical continuity (Octavian) and the new technological "
            "scale; the other choices omit that central modern development or add advice not in the passage."
        ),
    },
    # CAT 2024 VARC: independent passage-based explanations for every remaining
    # scored item; the source page and Orbit use different question orders.
    "cat-pyq-2024-varc-01": {
        "prompt_contains": "Which one of the following statements provides a gist of this passage",
        "expected_answer": 2,
        "explanation": (
            "The passage traces the western barred bandicoot from long survival in the outback, through "
            "near-extinction after invasive animals arrived, to a mainland recovery effort using survivors "
            "from two predator-free islands. Option C preserves that problem-and-rescue arc. The species "
            "survived on the islands, so the options claiming extinction or blaming the nickname are wrong."
        ),
    },
    "cat-pyq-2024-varc-02": {
        "prompt_contains": "The text uses the word 'exclosures'",
        "expected_answer": 2,
        "explanation": (
            "The passage defines these as fenced areas cleared of invasive rabbits and feral cats. An "
            "exclosure keeps unwanted animals out, so the measure is to bar invasive species from the "
            "bandicoots; it is not an island enclosure or a project to remove bilbies."
        ),
    },
    "cat-pyq-2024-varc-03": {
        "prompt_contains": "does NOT represent the characteristics of the western barred bandicoot",
        "expected_answer": 1,
        "explanation": (
            "The passage calls it the smallest bandicoot, not the smallest marsupial. The remaining details—"
            "a long/slender snout, striped rump, pouch and digging—are supported. Option B therefore overstates "
            "the source by changing the comparison class from bandicoots to all marsupials."
        ),
    },
    "cat-pyq-2024-varc-04": {
        "prompt_contains": "western barred bandicoots now have a flattering name",
        "expected_answer": 0,
        "explanation": (
            "The final paragraph explains that digging traps moisture and helps seeds germinate, allowing "
            "the cattle-damaged desert to recover. ‘Ecosystem engineers’ refers to this landscape effect, "
            "not population growth or rainfall."
        ),
    },
    "cat-pyq-2024-varc-06": {
        "prompt_contains": "The author critiques Schiller's approach to behavioural economics",
        "expected_answer": 1,
        "explanation": (
            "The passage says Shiller links perceptions, behaviour and social outcomes, but removes the "
            "institutions that historically mediated that process—political parties, lobby groups and media. "
            "The criticism is omission of social-political mediation, not denigration of institutions or "
            "rejection of storytelling."
        ),
    },
    "cat-pyq-2024-varc-07": {
        "prompt_contains": "Times have changed for the once almighty discipline",
        "expected_answer": 1,
        "explanation": (
            "‘Once almighty’ is wryly ironic: the formerly imperial discipline is now being challenged and "
            "some economists are borrowing from psychology and history. The author presents this new openness "
            "as a change in economics, not as a failure to predict markets or a reason to reject collaboration."
        ),
    },
    "cat-pyq-2024-varc-08": {
        "prompt_contains": "term \"homo economicus\" refers to someone",
        "expected_answer": 2,
        "explanation": (
            "The passage describes the standard economic model as a person whose preferences precede action "
            "and are revealed by choices—choosing which need to satisfy when resources are scarce. Thus the "
            "term means a rational, preference-driven decision-maker; it is not defined by interdisciplinary "
            "work or by immunity to others' influence."
        ),
    },
    "cat-pyq-2024-varc-09": {
        "prompt_contains": "In the first paragraph the author is making the point that economists like Becker",
        "expected_answer": 0,
        "explanation": (
            "Becker carried market methods into topics such as crime and domestic life, yet did not let "
            "anthropology or history reshape economics. The author criticises this one-way disciplinary "
            "‘imperialism’; option A captures both the outward application and lack of reciprocal borrowing."
        ),
    },
    "cat-pyq-2024-varc-10": {
        "prompt_contains": "The brain isn't organized the way you might set up your home office",
        "expected_answer": 2,
        "explanation": (
            "The sentence belongs at blank (1). The next line—‘You can't just put things anywhere you want to’—"
            "depends on the just-introduced comparison with arranging an office or medicine cabinet. The rest "
            "explains that evolution produces a patchwork of systems rather than a deliberately organised design."
        ),
    },
    "cat-pyq-2024-varc-11": {
        "prompt_contains": "Scientific research shows that many animals are very intelligent",
        "expected_answer": 1,
        "explanation": (
            "The paragraph lists animal abilities and emotions, then explains the shared emotions through "
            "common limbic brain structures. Option B preserves that explicit explanatory link. The sensory "
            "abilities are examples, not the cause of emotion, and the passage does not claim animals are "
            "generally more intelligent than humans."
        ),
    },
    "cat-pyq-2024-varc-12": {
        "prompt_contains": "Peter Singer's Animal Liberation text in 1975",
        "expected_answer_text": "1",
        "explanation": (
            "Sentences 4-2-3-5 form the paragraph: 4 introduces Singer's book, 2 identifies his direct "
            "utilitarian account, 3 gives animals' significant interests as its basis, and 5 draws the "
            "conclusion about equal consideration and direct duties. Sentence 1 repeats the general moral "
            "conclusion without advancing that chain, so it is the odd sentence."
        ),
    },
    "cat-pyq-2024-varc-13": {
        "prompt_contains": "Certain codes may, of course, be so widely distributed",
        "expected_answer": 2,
        "explanation": (
            "The passage argues that codes are constructed, but some become so widespread and deeply learned "
            "that they appear natural. This apparent naturalness conceals the coding practices still at work. "
            "Option C captures both naturalisation and concealment without claiming that all signs are innate "
            "or that ideology deliberately creates them."
        ),
    },
    "cat-pyq-2024-varc-14": {
        "prompt_contains": "best invalidate the main argument of the passage",
        "expected_answer": 0,
        "explanation": (
            "The passage's central concern is insecure, contingent access to films across platforms and media. "
            "A binding promise of perpetual, platform-independent access to the original content people paid "
            "for would directly remove that vulnerability. VPNs address only geo-blocking, while storage and "
            "disc durability address only particular failure modes."
        ),
    },
    "cat-pyq-2024-varc-15": {
        "prompt_contains": "Netflix had begun editing old episodes of Stranger Things",
        "expected_answer": 1,
        "explanation": (
            "The example follows the removal of shows from HBO Max and is presented as further vindication "
            "for people wary of streaming platforms as cultural custodians: they may not only restrict access "
            "but alter works after release. The text notes the report was denied, so it is an example of the "
            "fear, not proof that every platform routinely edits its catalogue."
        ),
    },
    "cat-pyq-2024-varc-16": {
        "prompt_contains": "Which one of the following statements about art best captures",
        "expected_answer": 0,
        "explanation": (
            "Across the passage, access is threatened by platform removals, territorial rights, DRM lock-in, "
            "format changes, data decay and studio decisions. Option A's statement about digital art becoming "
            "harder to access through technological churn and host-platform control synthesises those examples; "
            "the other choices add a moral demand or focus on a single detail."
        ),
    },
    "cat-pyq-2024-varc-17": {
        "prompt_contains": "Back then, at least, cinema was defined by its ephemerality",
        "expected_answer": 3,
        "explanation": (
            "‘Back then, at least’ sets up a contrast: films once seemed gone after their cinema run, whereas "
            "today studios advertise extensive catalogues and audiences expect ongoing access. Option D "
            "expresses that modern expectation. The passage does not say preservation technology solved the "
            "problem; much of it argues the opposite."
        ),
    },
    "cat-pyq-2024-varc-18": {
        "prompt_contains": "medieval crafts guilds resembled mass production",
        "expected_answer": 2,
        "explanation": (
            "Mass production standardises work around efficiency, while medieval guilds could suppress "
            "innovation through monopolies, entry barriers and long hierarchies. The shared inference is that "
            "neither arrangement necessarily nurtures creativity; the passage does not establish a shared "
            "quality focus or egalitarian process."
        ),
    },
    "cat-pyq-2024-varc-19": {
        "prompt_contains": "NOT inconsistent with the views stated in the passage",
        "expected_answer": 2,
        "explanation": (
            "‘Not inconsistent’ asks for the claim that agrees with the author. The closing argument says "
            "craft workers can thrive only if they do not become too organised, because guild hierarchy and "
            "entry barriers can extinguish innovation. Option C restates that risk; the other choices reverse "
            "the passage's account of guilds, agile work or creativity."
        ),
    },
    "cat-pyq-2024-varc-20": {
        "prompt_contains": "questions the ability of crafts to create substantial employment",
        "expected_answer": 1,
        "explanation": (
            "The author asks whether automated workers can be retrained, then notes that regulatory hurdles "
            "usually favour large companies. That makes small craft businesses less able to compete and scale; "
            "the passage does not claim that workers are unwilling to retrain or that guilds bar modern entrants."
        ),
    },
    "cat-pyq-2024-varc-21": {
        "prompt_contains": "most recent revival in interest in the crafts",
        "expected_answer": 2,
        "explanation": (
            "The current revival is linked to environmental concern, premium demand for quality, and support "
            "for local makers/repair. A general preference for individual work over mass production belongs to "
            "earlier Arts and Crafts and ‘small is beautiful’ movements, not the specific causes of the latest revival."
        ),
    },
    "cat-pyq-2024-varc-23": {
        "prompt_contains": "Cartographers design and create maps to communicate information",
        "expected_answer": 1,
        "explanation": (
            "The passage contrasts mapmakers' former assumption that they knew how to make maps with today's "
            "interest in testing whether maps are efficient, effective and appreciated, a change driven by "
            "social and technological developments. Option B captures that usability shift; the other choices "
            "invent map-design experiments or a different reason for demanding readers."
        ),
    },
    "cat-pyq-2024-varc-24": {
        "prompt_contains": "Urbanites also have more and better options for getting around",
        "expected_answer_text": "2",
        "explanation": (
            "Sentences 5-3-4-1 form a coherent sequence: 5 introduces declining transit use, 3 gives the "
            "commonly blamed causes, and 4 offers the structural explanation that people need to travel less; "
            "1 adds new mobility alternatives. Sentence 2 says ridership growth usually improves service and "
            "does not fit that decline-and-explanations chain, so it is the odd sentence."
        ),
    },
    # CAT 2024 DILR: explanations for the remaining scored questions, matched
    # by content to the secondary source. The missing shared election/QUIET
    # caselets are reconstructed and provenance-labelled above.
    "cat-pyq-2024-dilr-01": {
        "prompt_contains": "Daily Share Price Variability (SPV) is defined",
        "expected_answer": 2,
        "explanation": (
            "Using the source chart: A has range 1200 and mean open/close 2000 (SPV .60); C has 600/1000 (.60); "
            "D has 900/750 (1.20); F has 800/1700 (about .47). D therefore has the largest SPV."
        ),
    },
    "cat-pyq-2024-dilr-02": {
        "prompt_contains": "How many shares had an SPV greater than 0.5",
        "expected_answer_text": "4",
        "explanation": (
            "Compute (high−low)/mean(open,close) for each chart row: A=.60, B≈.32, C=.60, D=1.20, E=.25, "
            "F≈.47 and G≈.62. A, C, D and G exceed .5, so the count is four."
        ),
    },
    "cat-pyq-2024-dilr-04": {
        "prompt_contains": "percentage wealth gain for a trader",
        "expected_answer": 1,
        "explanation": (
            "The bullish shares are C, D and G. Buying one of each costs 800+500+1200=2500; selling each at its "
            "high yields 1400+1200+1900=4500. The gain is 2000/2500=80%; equal quantities require dividing by "
            "total cost, not averaging individual percentage gains."
        ),
    },
    "cat-pyq-2024-dilr-05": {
        "prompt_contains": "both of them run staid campaigns attacking the other",
        "expected_answer": 3,
        "explanation": (
            "With issue campaigns at levels a and r, each candidate would receive 20a% and 20r% of all students. "
            "When both attack, 10% of each would-be vote abstains, leaving 18a+18r percent turnout. For a=r=1, "
            "turnout is 36%."
        ),
    },
    "cat-pyq-2024-dilr-06": {
        "prompt_contains": "minimum percentage of students who will vote",
        "expected_answer": 0,
        "explanation": (
            "Let a,r∈{1,2} be campaign levels. Turnout is 20(a+r) if both focus on issues; 18a+20r if Amiya attacks; "
            "20a+19r if Ramya attacks; and 18(a+r) if both attack. Each is increasing in a,r, so check a=r=1: "
            "40%, 38%, 39% and 36%. The minimum is 36%."
        ),
    },
    "cat-pyq-2024-dilr-07": {
        "prompt_contains": "If Amiya runs a campaign focusing on issues",
        "expected_answer": 2,
        "explanation": (
            "Amiya's issue campaign gives her 20a% of all students when Ramya also focuses on issues. If Ramya attacks, "
            "20% of Ramya's would-be voters transfer to Amiya, giving Amiya 20a+4r%. This is maximised at a=r=2: "
            "40+8=48%, above the issue-only maximum of 40%."
        ),
    },
    "cat-pyq-2024-dilr-08": {
        "prompt_contains": "If Ramya runs a campaign attacking Amiya",
        "expected_answer": 0,
        "explanation": (
            "If Ramya attacks while Amiya focuses on issues, 25% of Ramya's issue-based votes are lost: she keeps "
            "15r% of all students. If both attack she keeps 18r%. Across either Amiya strategy and either intensity, "
            "the smallest guaranteed value is 15% (r=1, Amiya focuses on issues)."
        ),
    },
    "cat-pyq-2024-dilr-10": {
        "prompt_contains": "How many rounds were there in the tournament",
        "expected_answer_text": "8",
        "explanation": (
            "Each team has two same-group opponents, played once each, and three cross-group opponents, played twice "
            "each: 2+2×3=8 games per team. Since every team plays exactly once per round, the tournament has eight rounds."
        ),
    },
    "cat-pyq-2024-dilr-11": {
        "prompt_contains": "played Team 1 in Round 5",
        "expected_answer_text": "4",
        "explanation": (
            "Round 5 repeats Round 8. Round 8 contains 3–6 and 2–5; the remaining match must be 1–4, so Team 4 "
            "played Team 1 in Round 5 as well."
        ),
    },
    "cat-pyq-2024-dilr-12": {
        "prompt_contains": "Which team among the teams numbered 2, 3, 4, and 5",
        "expected_answer": 3,
        "explanation": (
            "The constraints place teams {1,5,6} in one group and {2,3,4} in the other: 4 and 6 are opposite, "
            "1 and 5 are together, and the Round 8 cross-pairings fix the remaining placement. Thus 2, 3 and 4 "
            "share a group; team 5 is the outsider."
        ),
    },
    "cat-pyq-2024-dilr-13": {
        "prompt_contains": "played Team 1 in Round 7",
        "expected_answer_text": "3",
        "explanation": (
            "Round 4 and Round 7 have identical match-ups. Completing the schedule under the group and repeat-play "
            "constraints gives Round 4/7 as 1–3, 4–5 and 2–6. Therefore Team 3 played Team 1 in Round 7."
        ),
    },
    "cat-pyq-2024-dilr-14": {
        "prompt_contains": "played Team 6 in Round 3",
        "expected_answer_text": "5",
        "explanation": (
            "The shared tournament constraints force groups {1,5,6} and {2,3,4}. In Round 3, 3–4 is fixed; the "
            "remaining legal pairings are 1–2 and 5–6, since 2–5 has already been played in Round 8 and 1–5 must "
            "occur only once, in Round 2. Thus Team 5 played Team 6."
        ),
    },
    "cat-pyq-2024-dilr-15": {
        "prompt_contains": "total number of stars received by D",
        "expected_answer_text": "45",
        "explanation": (
            "Six surfers distribute 6×30=180 stars and all four bloggers receive equal totals, so each gets 180/4=45. "
            "The A/B chart rows each total 45, consistent with the common total; therefore D also receives 45 stars."
        ),
    },
    "cat-pyq-2024-dilr-16": {
        "prompt_contains": "number of stars received by D from Y",
        "expected_answer": 1,
        "explanation": (
            "From the chart, Y gives 5 stars to A and 20 to B, leaving 5 for C and D. The condition says D received "
            "more than C from Y, so the only multiple-of-five split is D=5 and C=0."
        ),
    },
    "cat-pyq-2024-dilr-17": {
        "prompt_contains": "distributed their stars among exactly 2 bloggers",
        "expected_answer_text": "2",
        "explanation": (
            "The chart and equal totals force M to split among A,C,D; N among A,D; P among A,B; and Y among A,B,D. "
            "O and X each give all 30 stars to one blogger. Thus exactly N and P split among two bloggers: 2 surfers."
        ),
    },
    "cat-pyq-2024-dilr-18": {
        "prompt_contains": "Which of the following can be determined with certainty",
        "expected_answer": 0,
        "explanation": (
            "The remaining stars for C and D are M=20, N=5, O=30, X=30 and Y=5. The distinct-M condition plus "
            "equal blogger totals forces C to receive 15 from M, so statement I is fixed. O and X each give all 30 "
            "to one blogger, but which of them gives to D can swap, so D's amount from O is not fixed. Only I follows."
        ),
    },
    "cat-pyq-2024-dilr-19": {
        "prompt_contains": "countries in Asia were visited by at least one",
        "expected_answer_text": "3",
        "explanation": (
            "Samantha has no Asian visits and Nitesh's sole Asian country is China, which is shared with Dheeraj. "
            "The chart gives Dheeraj three Asian countries; China is one, and his other two are not shared (the only "
            "D–N Asian overlap is China). The union in Asia is therefore 3."
        ),
    },
    "cat-pyq-2024-dilr-20": {
        "prompt_contains": "countries in Europe were visited only by Nitesh",
        "expected_answer_text": "2",
        "explanation": (
            "The chart gives Nitesh six European visits. France is the sole Dheeraj–Samantha overlap outside Asia, "
            "while their only Dheeraj–Nitesh overlap is China and USA; thus Nitesh shares no European country with "
            "Dheeraj. Four European countries are shared with Samantha, leaving 6−4=2 visited only by Nitesh."
        ),
    },
    "cat-pyq-2024-dilr-21": {
        "prompt_contains": "countries in the ROW were visited by both Nitesh and Samantha",
        "expected_answer_text": "4",
        "explanation": (
            "Let x be the Europe countries and y the non-USA ROW countries shared by Samantha and Nitesh. Their "
            "shared-country total is 1+x+y including USA, and half are European, so x=(1+x+y)/2, or x=y+1. "
            "Across the chart there are 43 visits; subtracting overlaps and restoring the triple USA gives union "
            "39−x−y=32, so x+y=7. Hence y=3 and the ROW overlap is USA plus those three: 4."
        ),
    },
    "cat-pyq-2024-dilr-22": {
        "prompt_contains": "countries in Europe were visited by exactly one",
        "expected_answer": 1,
        "explanation": (
            "The chart and overlap clues give 4 European countries shared by Samantha and Nitesh; France is the one "
            "shared by Dheeraj and Samantha. Dheeraj has 7 European visits, so 6 are D-only; Samantha has 9, so "
            "4 are S-only after subtracting France and the four shared with Nitesh; Nitesh has 6, so 2 are N-only. "
            "Exactly-one total = 6+4+2=12 (choice B)."
        ),
    },
}

UNSCORABLE_OVERRIDES = {
    "cat-pyq-2020-varc-13": {
        "prompt_contains": "would not be an economically sound decision for a small purchase",
        "options": [
            "Cutting one-eighth of the fabric from a new bolt to pay the amount.",
            "Making the payment with the appropriate weight of grain.",
            "Using coins issued by the government to make the payment.",
            "Paying with a faded bolt of cloth that has approximately the same value.",
        ],
        "explanation": (
            "This item is displayed but unscored because the supplied Careers360 export "
            "keys option A (cutting cloth from a new bolt), while Apti4all labels its answer D "
            "and its written rationale is internally inconsistent about which numbered choice "
            "is unsound. The differing source key/choice references cannot be reconciled from "
            "the available evidence, so Orbit does not score the item pending reliable or "
            "official option-key verification."
        ),
    },
    "cat-pyq-2021-varc-01": {
        "prompt_contains": "The author of this book review is LEAST likely to support the view that",
        "options": [
            "tea drinking was sometimes promoted as a patriotic duty.",
            "the ritual of drinking tea promotes congeniality and camaraderie.",
            "tea drinking has become a social ritual worldwide.",
            "tea became the leading drink in Britain in the nineteenth century.",
        ],
        "explanation": (
            "This item is displayed but unscored because the supplied Careers360 key text "
            "identifies a claim the passage appears to support, while Apti4all's worked solution "
            "identifies a different option and its choice ordering differs. The passage itself "
            "appears to leave option D unsupported, but without a reliable source-key mapping or "
            "official response sheet Orbit does not assign a scored key."
        ),
    },
    "cat-pyq-2021-varc-11": {
        "prompt_contains": "All of the following statements can be inferred from the passage EXCEPT that",
        "options": [
            "it is possible to see utopias as dystopias, with a change in perspective, because one person's utopia could be seen as another's dystopia.",
            "utopian and dystopian societies are twins, the progeny of the same parents.",
            "utopian societies exist in a long tradition of literature dealing with imaginary people practicing imaginary customs, in imaginary worlds.",
            "many conceptions of utopian societies emphasise the importance of social uniformity and cultural homogeneity.",
        ],
        "explanation": (
            "This item is displayed but unscored because the supplied Careers360 key text "
            "selects the passage's explicit statement that utopian and dystopian societies are twins, "
            "while Apti4all's worked answer and our passage reading identify a different option. "
            "The secondary sources therefore conflict on the key; without official response-sheet "
            "verification, Orbit does not assign a scored answer."
        ),
    },
    "cat-pyq-2023-dilr-07": {
        "prompt_contains": "Which of the following houses is definitely occupied?",
        "options": ["D2", "A1", "B1", "F2"],
        "explanation": (
            "This CAT 2023 question has two accepted correct choices, B1 and D2, "
            "as disclosed by the secondary solution page (which says both were "
            "accepted by IIM Lucknow). Orbit's current scoring model permits only "
            "one MCQ key, so this item is displayed but not scored rather than "
            "accepting only one of the reported valid choices."
        ),
    },
    "cat-pyq-2023-qa-09": {
        "prompt_contains": "The minor angle between the hours hand and minutes hand of a clock",
        "options": [],
        "explanation": (
            "This is displayed but unscored because the supplied source export "
            "does not preserve a complete option set. Apti4all's answer label says B, "
            "but its written calculation yields 24/11 minutes, and the extracted "
            "option layout is ambiguous about which listed choice contains that value. "
            "The key is therefore not assigned until the original choices are verified."
        ),
    },
}

VERIFIED_KEY_OVERRIDES = {
    "cat-pyq-2021-dilr-15": {
        "prompt_contains": "sequence of number of papers written by B, C, E and G",
        "source_options": [],
        "options": ["3, 1, 1, 3", "1, 2, 2, 1", "1, 2, 2, 3", "1, 3, 3, 1"],
        "answer": 2,
        "explanation": (
            "The source extract placed all four choices in the stem, so the parser "
            "had mistaken this MCQ for a typed-answer item. The choices are restored "
            "as A–D, and the supplied source key value 1, 2, 2, 3 maps to choice C. "
            "The schedule and answer are independently checked in the CAT 2021 DILR audit."
        ),
    },
    "cat-pyq-2021-dilr-20": {
        "prompt_contains": "sequence of number of papers by authors from Automation",
        "source_options": [],
        "options": ["6, 5, 7", "6, 7, 5", "5, 6, 7", "6, 6, 6"],
        "answer": 0,
        "explanation": (
            "The source extract placed all four choices in the stem, so the parser "
            "had mistaken this MCQ for a typed-answer item. The choices are restored "
            "as A–D, and the supplied source key value 6, 5, 7 maps to choice A. "
            "The schedule and answer are independently checked in the CAT 2021 DILR audit."
        ),
    },
    # Careers360's OCR adds the page-15 folio twice to option A. The publisher's
    # source key and the mean calculation both give 5544.
    "cat-pyq-2024-qa-06": {
        "prompt_contains": "surface area of a closed rectangular box",
        "source_options": ["750π", "1125π 2", "1125π", "750π 2"],
        "options": ["750π", "1125π√2", "1125π", "750π√2"],
        "answer": 1,
        "explanation": (
            "The total edge length gives 4(a+b+c)=144, so a+b+c=36. "
            "The surface area gives ab+bc+ca=423. Thus the squared space diagonal is "
            "a²+b²+c²=(a+b+c)²−2(ab+bc+ca)=1296−846=450. This is the sphere's "
            "diameter squared, so its radius is 15√2/2. Its volume is "
            "(4/3)π(15√2/2)³=1125π√2, choice B. The source OCR dropped the radical in "
            "the two affected options; this restores the notation from the secondary solution "
            "and verifies the keyed value independently."
        ),
    },
    "cat-pyq-2020-qa-10": {
        "prompt_contains": "mean of all 4 digit even natural numbers of the form",
        "options": ["5544", "4466", "4864", "5050"],
        "answer": 0,
        "explanation": (
            "Write each number as 1100a + 11b, where a = 1,…,9 and "
            "b = 0,2,4,6,8. The 45 choices pair every a with every b, so the "
            "mean is 1100·(1+…+9)/9 + 11·(0+2+4+6+8)/5 = 5500 + 44 = 5544 "
            "(option A). The repeated ‘15 15’ in the Careers360 text export was a page footer, not part of the option."
        ),
    },
    # Geometry restores the pi denominators lost by the source OCR in the
    # perimeter choices; keep the flattened source text as the override guard.
    "cat-pyq-2020-qa-22": {
        "prompt_contains": "On a rectangular metal sheet of area 135 sq in",
        "source_options": ["3√π(5 + 12π)", "4√π(3 + 12π)", "5√π(3 + 12π)", "3√π(52 + 6π)"],
        "options": ["3√π(5 + 12/π)", "4√π(3 + 12/π)", "5√π(3 + 12/π)", "3√π(52 + 6/π)"],
        "answer": 0,
        "explanation": (
            "The circle area is 3/5 of 135, or 81, so its radius is 9/√π and the "
            "rectangle's width is 18/√π. Its length is 135 ÷ (18/√π) = 15√π/2. "
            "Thus the perimeter is 2(15√π/2 + 18/√π) = 3√π(5 + 12/π), option A. "
            "The supplied OCR dropped the denominator in the option expressions; these "
            "choices are normalized to the geometry-derived formula. The Apti4all item is Q14 (not Q22) and its option order is different; its written calculation corroborates the formula, while Careers360 labels this text-extract choice A."
        ),
    },
    # The source OCR dropped the exponent marker, turning a power equation into
    # a product. Apti4all's written solution and direct case analysis confirm
    # the intended equation and the six positive integer solutions.
    "cat-pyq-2020-qa-15": {
        "prompt_contains": "positive integer-valued solutions",
        "options": ["6", "2", "4", "8"],
        "answer": 0,
        "explanation": (
            "Interpret the source equation as (x²−7x+11)^(x²−13x+42)=1; the OCR "
            "had lost the exponent marker. For positive integer x, the base is "
            "positive for x=1,2,5 and x≥8, and is −1 only at x=3,4. A positive "
            "base gives 1 when the base is 1 (x=2,5) or the exponent is 0 "
            "(x=6,7); base −1 gives 1 when the exponent is even (x=3,4). These "
            "six values give option A, 6. Cross-checked against the written "
            "secondary-source solution; the product rendering was incorrect."
        ),
    },
    "cat-pyq-2020-dilr-18": {
        "prompt_contains": "Who among the following is DEFINITELY an expert in mridangam",
        "options": ["B", "J", "G", "E"],
        "answer": 1,
        "explanation": (
            "I is not an expert in tabla or mridangam, and everyone is an expert "
            "in at least one instrument, so I must be ghatam-only. Since exactly "
            "one of H and I is an expert in ghatam, H is not; H is also not an "
            "expert in mridangam, so H must be tabla-only. The five stated "
            "exclusive regions contain 3 + 3 + 1 + 2 + 1 = 10 musicians, "
            "accounting for everyone and leaving no additional overlap region. "
            "J is not in tabla, and I is already the sole ghatam-only musician, "
            "so J must be mridangam-only. The answer is J (option B)."
        ),
    },
    # The transcript's key says 16.5, but the graph's 2019 office-supply
    # markers sum to 13.5; independent worked solutions also identify 13.5.
    # Keep a source-shape guard so this correction cannot drift to another item.
    "cat-pyq-2021-dilr-01": {
        "prompt_contains": "The total sales (in ₹ million) in 2019 from products in office supplies category",
        "options": ["16.5", "12.5", "18.0", "13.5"],
        "answer": 3,
        "explanation": (
            "Read the 2019 markers for the office-supply subcategories from the graph: "
            "Binders 3.6 + Art 0.4 + Appliances 1.9 + Envelopes 0.4 + Fasteners 0.1 "
            "+ Labels 0.2 + Paper 1.5 + Storage 4.3 + Supplies 1.1 = 13.5 million. "
            "The supplied transcript's answer line says 16.5, which conflicts with "
            "the graph; the graph gives option D, 13.5."
        ),
    },
    "cat-pyq-2024-dilr-03": {
        "prompt_contains": "Which among the shares A, B, F and G had the highest daily loss",
        "options": ["A", "B", "F", "G"],
        "answer": 0,
        "explanation": (
            "Daily loss is (open − close) / open. From the candlestick chart: "
            "A = (2200−1800)/2200 ≈ 18.2%; B = (2000−1700)/2000 = 15%; "
            "F = (1800−1600)/1800 ≈ 11.1%; G is bullish, so its value is negative. "
            "A is therefore largest (option A). The Apti4all page's answer label says B, "
            "but its own worked calculations identify A; the calculation and the source "
            "graph support A, so Orbit retains A rather than copying the conflicting label."
        ),
    },
    # CAT 2023 QA Q19 in the source page corresponds to Orbit Q2. OCR flattened
    # square roots in all four choices; the source solution and direct algebra
    # confirm the first choice is 3√7.
    "cat-pyq-2023-qa-02": {
        "prompt_contains": "If √(5x + 9) + √(5x − 9)",
        "source_options": ["3 7", "4 5", "3 31", "2 7"],
        "options": ["3√7", "4√5", "3√31", "2√7"],
        "answer": 0,
        "explanation": (
            "The source solution splits 3(2+√2) as 6+3√2 = √36+√18, so "
            "5x+9=36 and 5x−9=18, giving x=27/5. Therefore √(10x+9)="
            "√63=3√7 (option A). The text extraction flattened the radicals "
            "in each choice; the answer is verified from the equation."
        ),
    },
    # Two CAT 2023 DILR choices inherited nearby PDF folio numbers from OCR.
    # Retain the source option order, but remove only the confirmed suffixes.
    "cat-pyq-2023-dilr-03": {
        "prompt_contains": "If Prof. Samuel belongs to B&H",
        "source_options": ["Only statement A 14", "Both statements A and B", "Neither statement A nor statement B", "Only statement B"],
        "options": ["Only statement A", "Both statements A and B", "Neither statement A nor statement B", "Only statement B"],
        "answer": 1,
        "explanation": "With Samuel in B&H, the election deductions put Pakrasi and Qureshi in M&S and Ramaswamy in O&Q. Both statements are true (the second option). The trailing 14 on option A was a PDF folio artifact and is removed.",
    },
    "cat-pyq-2023-dilr-20": {
        "prompt_contains": "Which among the following restaurants gave its median rating to exactly one of the workers",
        "source_options": ["R3", "R5 19", "R4", "R2 20"],
        "options": ["R3", "R5", "R4", "R2"],
        "answer": 2,
        "explanation": "R4's median rating of 3 was given to exactly one worker; the other restaurants' median ratings were each shared by two workers. The key is R4 (the third option). The trailing 19 and 20 on other choices are PDF folios, not part of the option text.",
    },
    # CAT 2023 VARC source comparison found OCR debris in several options and
    # two keys that had followed the extracted choice index instead of the
    # source answer meaning. The source paper's numbering differs from the
    # Apti4all page for some sets, so these keys were checked by choice text.
    "cat-pyq-2023-varc-01": {
        "prompt_contains": "On the basis of the nature of the relationship between the items",
        "source_options": ["Postcolonial novels : Anti-colonial nationalism", "Indian Ocean novels : Outward-looking", "Indian Ocean world : Slavery", "ostcolonial novels : Border-crossing"],
        "options": ["Postcolonial novels : Anti-colonial nationalism", "Indian Ocean novels : Outward-looking", "Indian Ocean world : Slavery", "Postcolonial novels : Border-crossing"],
        "answer": 3,
        "explanation": "The source's fourth pair is ‘Postcolonial novels : Border-crossing’. Early postcolonial novels are described as land-focused and inward-looking, while border-crossing characterizes the Indian Ocean novels. The leading P was lost by OCR and is restored here; the source solution identifies this pair as odd.",
    },
    "cat-pyq-2023-varc-03": {
        "prompt_contains": "Which one of the following statements is not true about migration in the Indian Ocean world",
        "source_options": ["The Indian Ocean world's migration networks were shaped by religious and commercial histories of the region.", "Migration in the Indian Ocean world was an ambivalent experience.", "Geographical location rather than geographical proximity determined the choice of destination for migrants.", "The Indian Ocean world's migration networks connected the global north with the global south. 2"],
        "options": ["The Indian Ocean world's migration networks were shaped by religious and commercial histories of the region.", "Migration in the Indian Ocean world was an ambivalent experience.", "Geographical location rather than geographical proximity determined the choice of destination for migrants.", "The Indian Ocean world's migration networks connected the global north with the global south."],
        "answer": 3,
        "explanation": "The passage describes south-south interconnection and does not say these networks connected the global north with the global south. This is the not-true choice (option D in Orbit's reordered list). The trailing ‘2’ is a page-folio OCR artifact and is removed.",
    },
    "cat-pyq-2023-varc-05": {
        "prompt_contains": "The examples of the Inuit and Aboriginal Australians are offered in the passage to show",
        "options": ["that despite geographical isolation, traditional societies were self-sufficient and adaptive.", "how physical circumstances can dictate human behaviour and cultures.", "how environmental factors lead to comparatively divergent paths in livelihoods and development.", "human resourcefulness across cultures in adapting to their surroundings."],
        "answer": 1,
        "explanation": "The examples illustrate geographic factors shaping human behaviours and cultures; the source solution identifies that choice (option B in Orbit's list). The key was cross-checked by answer text because the secondary page and supplied paper use different question ordering.",
    },
    "cat-pyq-2023-varc-07": {
        "prompt_contains": "All of the following are advanced by the author as reasons why non-geographers disregard geographic influences",
        "options": ["belief in the central role of humans, unrelated to physical surroundings, in influencing phenomena.", "dismissal of explanations that involve geographical causes for human behaviour.", "lingering impressions of past geographic analyses that were politically offensive.", "disciplinary training which typically does not include technical knowledge of geography."],
        "answer": 0,
        "explanation": "The author lists racist associations of earlier geographic explanations, historians' emphasis on contingency, and lack of technical training as reasons. The general dismissal of geographic explanations is the behaviour being explained, not one of the reasons. The source solution marks the first choice as the exception.",
    },
    "cat-pyq-2023-varc-10": {
        "prompt_contains": "The author of the passage criticises Sahlins's essay for its",
        "source_options": ["cursory treatment of the effects of racism and colonialism on societies.", "failure to supplement its thesis with robust empirical data.", "outdated values regarding present-day foragers versus ancient foraging communities.", "critique of anthropologists who disparage the choices of foragers in today's society. 6"],
        "options": ["cursory treatment of the effects of racism and colonialism on societies.", "failure to supplement its thesis with robust empirical data.", "outdated values regarding present-day foragers versus ancient foraging communities.", "critique of anthropologists who disparage the choices of foragers in today's society."],
        "answer": 0,
        "explanation": "The passage criticises the essay for not thematizing colonialism, racism, and dispossession as heavily as contemporary readers might. The source solution identifies that choice; the trailing ‘6’ is a page-folio OCR artifact and is removed.",
    },
    "cat-pyq-2023-varc-14": {
        "prompt_contains": "The inhabitants of Lozère have to grapple with all of the following problems",
        "source_options": ["decline in the number of hunting licences.", "poor rural communication infrastructure.", "livestock losses. 8", "lack of educational facilities."],
        "options": ["decline in the number of hunting licences.", "poor rural communication infrastructure.", "livestock losses.", "lack of educational facilities."],
        "answer": 0,
        "explanation": "The passage identifies communication, education, jobs, and livestock losses as residents' problems, but the decline in hunting licences is discussed as a contributor to wolf recovery, not as a local problem. The source solution identifies this exception; the trailing ‘8’ page folio is removed.",
    },
    "cat-pyq-2023-varc-24": {
        "prompt_contains": "The passage given below is followed by four alternate summaries",
        "source_options": ["Colonialism surged in the 16th century due to advancements in navigation, enabling British settlements abroad and global dominance.", "As a result of developments in navigation technology, European colonialism, led to the displacement of indigenous populations and global political changes in the 16th century.", "Colonialism, conceptualized in the 16th century, allowed colonizers to expand their territories, establish settlements, and exercise political power.", "Technological advancements in navigation in the 16th century, transformed colonialism, enabling Europeans to establish settlements and exert political dominance over distant regions. 13"],
        "options": ["Colonialism surged in the 16th century due to advancements in navigation, enabling British settlements abroad and global dominance.", "As a result of developments in navigation technology, European colonialism, led to the displacement of indigenous populations and global political changes in the 16th century.", "Colonialism, conceptualized in the 16th century, allowed colonizers to expand their territories, establish settlements, and exercise political power.", "Technological advancements in navigation in the 16th century, transformed colonialism, enabling Europeans to establish settlements and exert political dominance over distant regions."],
        "answer": 3,
        "explanation": "The passage says navigation advances transformed European colonialism by enabling distant settlement and political control. The fourth summary captures that; the trailing ‘13’ is a page-folio OCR artifact and is removed.",
    },
    "cat-pyq-2021-varc-07": {
        "prompt_contains": "On the basis of the passage, which one of the following worldviews can be inferred",
        "options": [
            "A tribe that perceives its hunting weapons as sacred person-artefacts because of their significance to its survival.",
            "A futuristic society that perceives robots to be persons as well as robots because of their similarity to humans.",
            "A tribe that perceives plants as person-plants because they form an ecosystem and are marked by needs of nutrition.",
            "A tribe that perceives its utensils as person-utensils in light of their functionality and bodily needs.",
        ],
        "answer": 2,
        "explanation": (
            "The passage says Classic Maya personhood was activated by bodily needs and "
            "participation in social activity, and explicitly rejects personhood based on "
            "a human connection or usefulness to humans. The plant-ecosystem option applies "
            "both community and nutritional needs without reducing personhood to human utility. "
            "The supplied Careers360 key selected the hunting-weapons option; Apti4all's "
            "worked answer and the passage support the plants option (C in Orbit's ordering)."
        ),
    },
    "cat-pyq-2021-varc-01": {
        "prompt_contains": "The author of this book review is LEAST likely to support the view that",
        "options": [
            "tea drinking was sometimes promoted as a patriotic duty.",
            "the ritual of drinking tea promotes congeniality and camaraderie.",
            "tea drinking has become a social ritual worldwide.",
            "tea became the leading drink in Britain in the nineteenth century.",
        ],
        "answer": 3,
        "explanation": (
            "The passage explicitly says tea was presented as a patriotic activity during World War II, "
            "describes tea as advancing friendship and human dialogue, and gives examples of tea offered "
            "in social settings across several countries. It does not state that tea became Britain's "
            "leading drink in the nineteenth century. That unsupported claim is option D. The supplied "
            "Careers360 answer text points to option B, which the passage supports; Apti4all's written "
            "solution marks its option A unsupported, but its option order differs from Careers360. Orbit "
            "keys the semantically unsupported Careers360 choice D and records the source-key discrepancy."
        ),
    },
    "cat-pyq-2021-varc-11": {
        "prompt_contains": "All of the following statements can be inferred from the passage EXCEPT that",
        "options": [
            "it is possible to see utopias as dystopias, with a change in perspective, because one person's utopia could be seen as another's dystopia.",
            "utopian and dystopian societies are twins, the progeny of the same parents.",
            "utopian societies exist in a long tradition of literature dealing with imaginary people practicing imaginary customs, in imaginary worlds.",
            "many conceptions of utopian societies emphasise the importance of social uniformity and cultural homogeneity.",
        ],
        "answer": 0,
        "explanation": (
            "The passage explicitly proposes that utopia and dystopia may be twins, so option B is "
            "supported, not the exception. It also gives the tradition of utopian literature and the role "
            "of homogeneity. Option A extends this into the broader claim that one person's utopia can be "
            "another's dystopia, which the passage does not establish; it expressly cautions that this is "
            "not an argument that all utopias are or tend to produce dystopias. Apti4all's written solution "
            "supports A. The supplied Careers360 answer text says B, conflicting with the passage and the "
            "worked reasoning, so the key is corrected to A."
        ),
    },
    "cat-pyq-2024-dilr-09": {
        "prompt_contains": "What is the maximum possible voting margin with which one of the candidates can win",
        "options": ["29%", "26%", "20%", "28%"],
        "answer": 0,
        "explanation": (
            "Let a and r (each 1 or 2) be Amiya's and Ramya's campaign intensities. "
            "If both focus on issues, votes are 20a and 20r, so the maximum margin is 20 points. "
            "If Amiya attacks and Ramya focuses on issues, votes are 16a and 20r+2a; "
            "checking all four intensity pairs gives a largest margin of 26 points. "
            "If Ramya attacks and Amiya focuses on issues, votes are 20a+4r and 15r; "
            "at (a,r)=(2,1) the margin is 44−15=29 points, the largest. "
            "If both attack, votes are 18a and 18r, with maximum margin 18 points. "
            "Therefore the maximum possible winning margin is 29% (option A). "
            "Apti4all's page lists an answer label but says no written solution is available; "
            "this explanation independently checks all campaign cases."
        ),
    },
    "cat-pyq-2024-varc-05": {
        "prompt_contains": "There is a sentence that is missing in the paragraph below",
        "options": ["Option 3", "Option 1", "Option 2", "Option 4"],
        "answer": 0,
        "explanation": (
            "The inserted sentence describes Renaissance music's balanced, moderate emotional "
            "range. It belongs at blank (3), before the sentence explaining that extreme contrasts "
            "in dynamics, rhythm, and tone colour do not occur. The actual answer choice is the text "
            "‘Option 3’. The secondary page labels that choice D (fourth in its own list); Orbit's "
            "reordered list places ‘Option 3’ first, so the stored key must follow the choice text, not D."
        ),
    },
    "cat-pyq-2024-varc-22": {
        "prompt_contains": "There is a sentence that is missing in the paragraph below",
        "options": ["Option 1", "Option 3", "Option 4", "Option 2"],
        "answer": 2,
        "explanation": (
            "The sentence ‘Understanding central Asia's role helps developments make more sense not "
            "only across Asia but in Europe, the Americas and Africa’ belongs at blank (4): it names "
            "what ‘It’ refers to in the following sentence. Therefore the correct answer choice is "
            "‘Option 4’. The secondary solution identifies that choice as second in its own option "
            "order; Orbit's reordered list has ‘Option 4’ at index 2, so key by the choice text, not the letter."
        ),
    },

}


def clean_lines(value: str, *, keep_standalone_numbers: bool = False) -> list[str]:
    value = value.replace("\f", "\n").replace("\u200b", "").replace("\u200b", "")
    # CAREERS360's PDF text layer uses a private-use symbol font for common
    # Greek/geometry and inequality characters. Restore those glyphs instead
    # of leaking tofu/private-use characters into every paper.
    value = value.translate(str.maketrans({
        "\uf044": "Δ", "\uf061": "α", "\uf062": "β", "\uf070": "π",
        "\uf07b": "{", "\uf07d": "}", "\uf0a3": "≤", "\uf0b3": "≥",
        "\uf0bc": "…",
    }))
    value = value.replace("CAREERS360", "\n")
    out = []
    for raw in value.splitlines():
        line = raw.strip()
        if not line or line.startswith("http://") or line.startswith("https://"):
            continue
        if not keep_standalone_numbers and re.fullmatch(r"\d{1,3}", line):
            continue
        if re.match(r"CAT 20\d\d (?:QUESTION PAPER|Question Paper)", line, re.I):
            continue
        if line.startswith("Online CAT Courses:"):
            continue
        out.append(line)
    return out


def clean_text(value: str, *, keep_standalone_numbers: bool = False) -> str:
    # Publisher UI text is occasionally concatenated to stems by the source
    # extraction. It is not part of the exam question.
    value = re.split(
        r"(?i)(?:See Explanation|Download Now:|For the detailed question paper with solutions|"
        r"CAT 2025 Slot \d+ Question Paper with Solutions PDF)",
        value, maxsplit=1,
    )[0]
    lines = clean_lines(value, keep_standalone_numbers=keep_standalone_numbers)
    # Preserve line breaks between paragraphs and table rows; join hard-wrapped
    # prose lines within a paragraph for a readable question stem.
    paragraphs: list[str] = []
    current: list[str] = []
    for line in lines:
        if not line:
            if current:
                paragraphs.append(" ".join(current))
                current = []
        else:
            current.append(line)
    if current:
        paragraphs.append(" ".join(current))
    text = "\n\n".join(paragraphs)
    text = re.sub(r"[ \t]+", " ", text)
    return text.strip()


def clean_option(value: str) -> str:
    """Clean one labelled choice without discarding numeric answers.

    Some PDF exports put a fraction's numerator and denominator on separate
    lines. Preserve that meaning as `n/d` rather than either dropping digits or
    flattening the fraction into an ambiguous pair of numbers.
    """
    normalized = value.replace("\u200b", "").replace("−", "-").replace("–", "-")
    lines = [line.strip() for line in normalized.splitlines() if line.strip()]
    if len(lines) == 2 and lines[0] in ("-", "+") and re.fullmatch(r"\d+(?:\.\d+)?", lines[1]):
        return f"{lines[0]}{lines[1]}"
    if len(lines) == 2 and all(re.fullmatch(r"\d+(?:\.\d+)?", line) for line in lines):
        return f"{lines[0]}/{lines[1]}"
    if len(lines) == 3 and lines[0] in ("-", "+") and all(
        re.fullmatch(r"\d+(?:\.\d+)?", line) for line in lines[1:]
    ):
        return f"{lines[0]}{lines[1]}/{lines[2]}"
    text = clean_text(value, keep_standalone_numbers=True)
    # Careers360's PDF-to-text export inserts the page folio twice between
    # adjacent pages. When an option ends in the same standalone page number
    # twice (e.g. "3.2 20 20" or "Exactly 4 22 22"), those tokens are layout
    # debris, not part of the answer choice. A repeated numeric suffix is not a
    # valid CAT option form; strip only this guarded, trailing duplicate pair.
    text = re.sub(r"(?<!\S)(\d{1,3})\s+\1$", "", text).strip()
    return text


def locate_sections(year: int, text: str) -> list[tuple[str, str, str]]:
    """Return (section key, section label, raw section text) in exam order."""
    if year == 2020:
        marks = [
            ("varc", "Verbal Ability and Reading Comprehension (VARC)"),
            ("qa", "Quantitative Aptitude"),
            ("dilr", "Logical Reasoning and Data Interpretation"),
        ]
    elif year == 2021:
        marks = [
            ("qa", "CAT 2021 Question Paper Slot 1 | CAT Quants"),
            ("dilr", "CAT 2021 Question Paper Slot 1 | CAT DILR"),
            ("varc", "CAT 2021 Question Paper Slot 1 | CAT VARC"),
        ]
    elif year == 2023:
        marks = [
            ("varc", "Section 01: Verbal Ability and Reading Comprehension"),
            ("dilr", "Section 02: Data interpretation and Logical Reasoning"),
            ("qa", "Section 03: Quantitative Aptitude"),
        ]
    elif year == 2024:
        marks = [("varc", "Section: VARC"), ("dilr", "Section: DILR"), ("qa", "Section: Quant")]
    else:
        raise ValueError(year)
    found = []
    for key, marker in marks:
        at = text.find(marker)
        if at < 0:
            raise ValueError(f"CAT {year}: could not locate section heading {marker!r}")
        found.append((at, key, marker))
    found.sort()
    sections = []
    for i, (at, key, marker) in enumerate(found):
        end = found[i + 1][0] if i + 1 < len(found) else len(text)
        sections.append((key, SECTION_LABELS[key][1], text[at:end]))
    # 2023/24 append answer tables after the final section, so the question
    # parser will stop at the answer-key marker before scanning.
    return sections


def question_pattern(year: int) -> re.Pattern[str]:
    if year in (2020, 2021):
        return re.compile(r"(?i)Question\s+(\d+)\s*[-–:]")
    return re.compile(r"(?i)Q\s*[.>]\s*(\d+)\s*[).:-]")


def answer_tables_2023(text: str) -> dict[str, dict[int, str]]:
    marker = text.find("Answer Keys")
    if marker < 0:
        raise ValueError("CAT 2023 answer table missing")
    table = text[marker:]
    result = {"varc": {}, "dilr": {}, "qa": {}}
    header = next(i for i, line in enumerate(table.splitlines()) if "Q. No." in line)
    for line in table.splitlines()[header + 1:]:
        if not line.strip():
            continue
        parts = line.split()
        if not parts or not parts[0].isdigit():
            continue
        qn = int(parts[0])
        vals = parts[1:]
        if qn <= 20:
            if len(vals) >= 3:
                result["varc"][qn], result["dilr"][qn], result["qa"][qn] = vals[0], vals[1], vals[2]
            elif len(vals) == 2:
                # No DILR question exists after Q20; rows 21–24 have VARC and
                # QA only, and the extracted table collapses the empty cell.
                result["varc"][qn], result["qa"][qn] = vals[0], vals[1]
        else:
            if vals:
                result["varc"][qn] = vals[0]
            if len(vals) > 1:
                result["qa"][qn] = vals[-1]
    return result


def answer_tables_2024(text: str) -> dict[str, dict[int, str]]:
    result = {"varc": {}, "dilr": {}, "qa": {}}
    markers = [("varc", "Answer Key: VARC Section"), ("dilr", "Answer Key: DILR Section"), ("qa", "Answer Key: Quant Section")]
    for i, (key, marker) in enumerate(markers):
        start = text.find(marker)
        if start < 0:
            raise ValueError(f"CAT 2024 missing {marker}")
        end = text.find(markers[i + 1][1], start + len(marker)) if i + 1 < len(markers) else len(text)
        chunk = text[start:end]
        for line in chunk.splitlines():
            # Tables repeat (question, answer) pairs across each printed row.
            pairs = re.findall(r"(?<!\S)(\d{1,2})\s+([a-zA-Z]|\d{1,5})(?=\s|$)", line)
            for qn, answer in pairs:
                # Do not mistake the header's Q.No/Answer text for a row.
                n = int(qn)
                if 1 <= n <= 24:
                    result[key][n] = answer.lower()
    return result


def split_q_blocks(year: int, section_text: str, answer_at_end: bool) -> list[dict]:
    marker_re = question_pattern(year)
    if answer_at_end:
        stops = [m.start() for m in re.finditer(r"(?im)^\s*Answer Keys\s*$|^\s*Answer Key:\s", section_text)]
        if stops:
            section_text = section_text[:min(stops)]
    starts = list(marker_re.finditer(section_text))
    blocks = []
    for i, marker in enumerate(starts):
        start = marker.start()
        end = starts[i + 1].start() if i + 1 < len(starts) else len(section_text)
        blocks.append({"number": int(marker.group(1)), "start": start, "end": end,
                       "raw": section_text[start:end], "prefix": section_text[starts[i-1].end():start] if i else section_text[:start]})
    return blocks


OPTION_RE = re.compile(r"(?im)^\s*([A-E])\s*[.)]\s*")
ANSWER_RE = re.compile(r"(?i)Correct\s+Answer\s*(?:[-:]\s*)?(.*)")


def parse_inline_key(raw: str) -> str | None:
    m = ANSWER_RE.search(raw)
    if not m:
        return None
    # The key sometimes wraps onto a second line. Preserve numeric answers:
    # clean_text deliberately removes page-number-only lines, which a key such
    # as "19" would otherwise look exactly like.
    tail = raw[m.end():]
    tail = re.split(r"(?im)(?:^|\n)\s*(?:CAREERS360|CAT 20\d\d|\d{1,3})\s*$", tail)[0]
    parts = [m.group(1).strip()]
    parts.extend(line.strip() for line in tail.splitlines() if line.strip())
    answer = " ".join(parts).strip()
    # Inline answer exports sometimes concatenate the next DILR set immediately
    # after a short TITA key (for example, "Correct Answer- 4" followed by a
    # new caselet). Do not turn the caselet into part of the accepted response:
    # it makes the right numeric answer impossible to enter and can mis-score
    # students. Numeric keys are complete on their own line; preserve any
    # wrapped free-text/MCQ key wording for the option matcher below.
    first_line = (m.group(1).strip() or next(
        (line.strip() for line in tail.splitlines() if line.strip()), ""))
    if re.fullmatch(
        r"[-+−]?\d+(?:\.\d+)?(?:\s*,\s*[-+−]?\d+(?:\.\d+)?)*(?:\s*/\s*\d+)?",
        first_line,
    ):
        return first_line
    return answer or None


def find_options_and_prompt(raw: str, *, five_label_stem: bool = False) -> tuple[str, list[str]]:
    # The answer key is not part of the question stem.
    raw = ANSWER_RE.split(raw, maxsplit=1)[0]
    starts = list(OPTION_RE.finditer(raw))
    if len(starts) < 2:
        return clean_text(raw), []
    labels = [m.group(1).upper() for m in starts]
    # CAT 2023 VARC Q5 is transcribed with the stem itself prefixed "A." and
    # the four actual choices labelled B-E. Treat the first label as part of
    # the stem and the next four as the answer choices.
    five_label_question = five_label_stem and labels[:5] == ["A", "B", "C", "D", "E"]
    if five_label_question:
        prompt = clean_text(raw[:starts[1].start()])
        prompt = re.sub(r"(?is)^\s*Q\s*[.>]\s*\d+\s*[).:-]\s*", "", prompt).strip()
        prompt = re.sub(r"(?is)^A\s*[.)]\s*", "", prompt).strip()
        option_starts = starts[1:5]
    elif (labels[:5] == ["A", "B", "C", "D", "E"] and
          re.search(r"(?i)(?:jumbled|odd one out|properly sequenced|sequence of the sentences)",
                    clean_text(raw[:starts[0].start()]))):
        # Five labelled sentences in a para-jumble/odd-one-out stem are the
        # question data, not four MCQ choices with the fifth sentence appended.
        prompt = clean_text(raw[:starts[0].start()])
        option_starts = starts[:5]
    else:
        if labels[:4] != ["A", "B", "C", "D"]:
            # Ignore numbered prose and partial option-like text rather than
            # assigning an unreliable answer index.
            return clean_text(raw), []
        prompt = clean_text(raw[:starts[0].start()])
        option_starts = starts[:4]

    next_context = re.compile(
        r"(?is)(?:Comprehension:\s*(?:The passage below|The passage given below)|"
        r"The passage below is accompanied by|The passage given below is followed by|"
        r"DIRECTIONS for questions?\s+\d+|The schematic diagram below|"
        r"A visa processing office(?:\s*\([^)]*\))?\s+accepts|"
        r"The following information is also known|"
        r"The following additional facts are known|"
        r"The game of QUIET is played|"
        r"The chart below provides complete information|"
        r"Two students, Amiya and Ramya|"
        r"Five restaurants, coded|"
        r"(?:^|\s)2\.\s*Row-1 has two occupied houses|"
        r"(?:^|\s)[1-9]\.\s*(?:Team \d+|Half of the countries|In Round \d+|"
        r"Each (?:team|country|column)|Every team|Nepal is|The number of|"
        r"Both houses|All houses|There is only one))"
    )
    options = []
    for i, marker in enumerate(option_starts):
        end = option_starts[i + 1].start() if i + 1 < len(option_starts) else len(raw)
        value = clean_option(raw[marker.end():end])
        # A following passage or caselet can be concatenated onto the final
        # option by PDF text extraction. Stop at the next recognizable set cue.
        cue = next_context.search(value)
        if cue:
            value = value[:cue.start()]
        options.append(value.strip())
    return prompt, options


def key_to_answer(key: str | None, options: list[str]) -> tuple[str, int | None, str | None, bool]:
    """Return qtype, answer index, answer text, void."""
    if key is None:
        return ("sa", None, None, True)
    key = key.strip().strip(" .")
    complete_options = len(options) == 4 and all(str(option).strip() for option in options)
    letter = re.match(r"^\(?([A-Da-d])\)?(?:\s*[).:-].*|\s+.*)?$", key)
    if letter:
        if complete_options:
            return ("mcq", ord(letter.group(1).upper()) - 65, None, False)
        # A letter key cannot be applied when OCR has dropped one or more
        # choices; treating four empty strings as options silently created
        # scored questions with blank answer buttons.
        return ("mcq", None, None, True)
    if options and not complete_options:
        return ("mcq", None, None, True)
    if options:
        # The inline-key exports often repeat the answer wording after its
        # letter ("(B) wording"), while the table-key exports may contain only
        # the letter. Either form maps directly to the same option index.
        with_text = re.match(r"^\(?([A-Da-d])\)?\s*[).:-]\s*(.+)$", key)
        if with_text:
            return ("mcq", ord(with_text.group(1).upper()) - 65, None, False)
        norm = re.sub(r"[^\w]+", "", key.casefold())
        for i, option in enumerate(options):
            onorm = re.sub(r"[^\w]+", "", option.casefold())
            if norm and (norm == onorm or norm in onorm or onorm in norm):
                return ("mcq", i, None, False)
        # Answer tables use plain digits for TITA, even when OCR turned a
        # nearby line into an option-like fragment. Prefer a numeric key as a
        # typed answer unless the choice text itself matches it.
        if key.isdigit():
            return ("sa", None, key, False)
        return ("mcq", None, None, True)
    if re.fullmatch(r"\(?[A-Da-d]\)?", key):
        return ("sa", None, None, True)
    return ("sa", None, key, False)


def set_count_from_context(context: str) -> int:
    if re.search(r"(?i)schematic diagram.*12 rectangular houses", context, re.S):
        return 5
    m = re.search(r"(?i)(?:questions|question)\s+(\d+)\s*[–-]\s*(\d+)", context)
    if m:
        return max(1, int(m.group(2)) - int(m.group(1)) + 1)
    m = re.search(r"(?i)\b(one|two|three|four|five|six)\s+questions?\b", context)
    if m:
        return {"one": 1, "two": 2, "three": 3, "four": 4, "five": 5, "six": 6}[m.group(1).lower()]
    return 4


def clean_context(value: str) -> str:
    value = re.sub(r"(?im)^\s*(?:CAT 20\d\d[^\n]*|Question Paper[^\n]*|CAREERS360|Online CAT Courses:[^\n]*|https?://[^\n]*|\d{1,3})\s*$", "", value)
    value = re.sub(r"\f", "\n", value)
    return clean_text(value)


def context_after_block(raw: str, inline_key: bool) -> str:
    if inline_key:
        match = ANSWER_RE.search(raw)
        return raw[match.end():] if match else ""
    # This 2023 housing diagram follows Q5, while its first question is Q6.
    # Keep the complete exhibit preamble rather than only the final clue list.
    housing = re.search(r"(?is)(?:^|\n)\s*The schematic diagram below shows 12 rectangular houses", raw)
    if housing:
        return raw[housing.start():]
    # With end-of-document key tables, a new passage/set appears after the
    # previous question's options. The text export often places it in the same
    # block; recognize its own directions rather than mistaking option D for a
    # passage.
    cues = re.compile(
        r"(?im)(?:^|\n)\s*(?:The passage below|The passage given below|"
        r"Comprehension:|DIRECTIONS for questions|The following information|"
        r"The following facts|The chart below|The table below|A journal plans|"
        r"A visa processing office|A company |A group of |A round table|"
        r"Six web surfers|Five restaurants, coded|Five countries|A set of |The data below|"
        r"The information below|A factory |A tournament |A research journal)"
    )
    hits = list(cues.finditer(raw))
    return raw[hits[-1].start():] if hits else ""


def parse_section(year: int, key: str, label: str, raw_section: str, key_map: dict | None) -> list[dict]:
    blocks = split_q_blocks(year, raw_section, answer_at_end=year in (2023, 2024))
    cat2024_streaming_passage = ""
    if year == 2024 and key == "varc":
        # The source PDF export places the streaming-media RC passage after
        # Q13's summary and before the Q14 heading. Generic context carryover
        # mistakenly assigned Q11's animal-summary text to Q12–Q15 and lost
        # the shared RC passage for Q16–Q17. Bind the passage by its source
        # heading and explicit question boundary instead.
        q13 = next((block for block in blocks if block["number"] == 13), None)
        q14 = next((block for block in blocks if block["number"] == 14), None)
        passage_heading = re.compile(
            r"The passage below is accompanied by four questions\.\s+"
            r"Based on the passage, choose the best\s+answer for each question\.", re.I
        )
        if not q13 or not q14:
            raise ValueError("CAT 2024 VARC: missing Q13/Q14 boundary for streaming passage")
        between = raw_section[q13["start"]:q14["start"]]
        heading = passage_heading.search(between)
        if not heading:
            raise ValueError("CAT 2024 VARC: streaming passage heading not found before Q14")
        cat2024_streaming_passage = clean_context(between[heading.start():]).strip()
        if "HBO MAX" not in cat2024_streaming_passage or "digital rights management" not in cat2024_streaming_passage.casefold():
            raise ValueError("CAT 2024 VARC: extracted streaming passage is incomplete")
    out = []
    active_passage = ""
    remaining = 0
    previous_raw = ""
    for i, block in enumerate(blocks):
        raw = block["raw"]
        inline_source = year in (2020, 2021)
        inline_key = parse_inline_key(raw) if inline_source else None
        raw_question = ANSWER_RE.split(raw, maxsplit=1)[0] if inline_source else raw
        if i == 0:
            context_candidate = clean_context(raw_section[:block["start"]])
        else:
            context_candidate = clean_context(context_after_block(previous_raw, inline_source))
        if inline_source and key == "varc":
            # Careers360's inline-key text layer sometimes appends the previous
            # RC's final line before the next passage heading. Start the new
            # shared passage at its own heading rather than carrying that tail.
            passage_cues = list(re.finditer(
                r"(?i)(?:The passage below is accompanied by a set of questions|"
                r"The passage below is accompanied by four questions|"
                r"The passage given below is followed by four alternate summaries)",
                context_candidate,
            ))
            if passage_cues:
                context_candidate = context_candidate[passage_cues[-1].start():]
        if remaining <= 0 and len(context_candidate) > 180 and re.search(
            r"(?i)(passage|following information|following table|following chart|following figure|"
            r"the chart|the table|additional facts|following facts|following data|read the information|"
            r"comprehension|set of questions|question below|directions for questions|a journal|"
            r"visa processing office|round table|web surfers|countries engage|train travels|"
            r"horizontal bars|aggregate sales|schematic diagram|housing complex|"
            r"faculty members in a management school|five restaurants, coded)", context_candidate
        ):
            active_passage = context_candidate
            remaining = set_count_from_context(context_candidate)
        elif remaining <= 0:
            active_passage = ""
            remaining = 0

        prompt, options = find_options_and_prompt(
            raw_question,
            five_label_stem=(year == 2023 and key == "varc" and block["number"] == 5),
        )
        prompt = re.sub(r"(?is)^Q\s*[.>]\s*\d+\s*[).:-]\s*", "", prompt).strip()
        prompt = re.sub(r"(?is)^Question\s+\d+\s*[-–:]\s*", "", prompt).strip()
        if year == 2021 and key == "qa" and block["number"] == 1:
            # The text export loses the superscript and fraction layout. Restore
            # the expression from its source sequence so x2 cannot read as x·2.
            if re.search(r"(?i)f\(x\)\s*=\s*x2\+2x−15/x2−7x−18", prompt):
                prompt = "f(x) = (x² + 2x − 15) / (x² − 7x − 18) is negative if and only if"
        answer_key = inline_key if inline_source else (key_map or {}).get(key, {}).get(block["number"])
        # Para-jumbles and odd-one-out items use labelled sentences as the
        # question data, not selectable MCQ alternatives.
        para_jumble = bool(re.search(
            r"(?i)(?:sentences? .*properly sequenced|sentences? .*sequenced|"
            r"sequence of the sentences|sequence of number|odd one out|"
            r"key in the number of the sentence)", prompt
        ))
        if para_jumble and options:
            labels = "ABCDE" if len(options) == 5 else "ABCD"
            prompt += "\n\n" + "\n".join(
                f"{label}. {text}" for label, text in zip(labels, options)
            )
            if inline_source and answer_key and re.fullmatch(r"\(?[A-Ea-e]\)?", answer_key.strip()):
                answer_key = str(ord(answer_key.strip().strip("()").upper()) - ord("A") + 1)
            options = []
        # A few 2023 quantitative answer choices lost their letter labels in
        # the text extraction, but the four choices remain unambiguous.
        if year == 2023 and key == "qa" and not options and block["number"] in (17, 18):
            if block["number"] == 17:
                found = list(re.finditer(r"\(\s*6\s*,\s*\d+\s*\)", raw_question))
                if len(found) == 4:
                    options = [clean_text(m.group(0)) for m in found]
                    prompt = clean_text(raw_question[:found[0].start()])
                    prompt = re.sub(r"(?is)^Q\s*[.>]\s*\d+\s*[).:-]\s*", "", prompt).strip()
            else:
                found = list(re.finditer(r"\b\d+\s*:\s*\d+\b", raw_question))
                if len(found) >= 6:
                    found = found[-4:]
                    options = [clean_text(m.group(0)) for m in found]
                    prompt = clean_text(raw_question[:found[0].start()])
                    prompt = re.sub(r"(?is)^Q\s*[.>]\s*\d+\s*[).:-]\s*", "", prompt).strip()
        passage = active_passage if remaining > 0 else ""
        if passage:
            remaining -= 1
        if not prompt:
            prompt = clean_text(raw_question)
        qtype, answer, answer_text, void = key_to_answer(answer_key, options)
        qid = f"cat-pyq-{year}-{key}-{block['number']:02d}"
        passage_append = PASSAGE_APPEND_OVERRIDES.get(qid)
        if passage_append:
            expected, appendix = passage_append
            if expected.casefold() not in passage.casefold():
                raise ValueError(f"{qid}: source no longer matches the recovered passage data")
            passage = f"{passage}\n\n{appendix}"
        prompt_override = PROMPT_OVERRIDES.get(qid)
        if prompt_override:
            expected, corrected = prompt_override
            if expected.casefold() not in prompt.casefold():
                raise ValueError(f"{qid}: source no longer matches the math-notation repair")
            prompt = corrected
        if qid == "cat-pyq-2023-qa-21":
            if "arithmetic mean" not in prompt or len(options) != 4:
                raise ValueError(f"{qid}: source no longer matches the verified radical-option repair")
            options = [
                "√x, √y, and √z are in arithmetic progression",
                "√x, √z, and √y are in arithmetic progression",
                "y, x, and z are in arithmetic progression",
                "x, y, and z are in arithmetic progression",
            ]
            qtype, answer, answer_text, void = "mcq", 2, None, False
        if qid == "cat-pyq-2020-qa-15":
            if "positive integer-valued solutions" not in prompt or options != ["6", "2", "4", "8"]:
                raise ValueError(f"{qid}: source no longer matches the verified option cleanup")
            options = ["6", "2", "4", "8"]
        if qid == "cat-pyq-2024-qa-02":
            # The PDF text extraction flattens the final option's stacked
            # fraction. Keep the supplied A–D order and restore its D key using
            # the independently solved equation and source answer table.
            if "sum of all real values of k" not in prompt.casefold():
                raise ValueError(f"{qid}: source no longer matches the verified fraction repair")
            if options != ["3/4", "-3/2", "3/2", "-3"]:
                raise ValueError(f"{qid}: source no longer matches the flattened fraction choices")
            # Preserve the supplied source's A–D sequence and its answer-table
            # key D. The last flattened choice is the reconstructed -2/3.
            options = ["3/4", "-3/2", "3/2", "−2/3"]
            qtype, answer, answer_text, void = "mcq", 3, None, False
        if qid == "cat-pyq-2024-qa-10":
            if "real numbers satisfying" not in prompt or options != ["1", "3", "4/1", "13"]:
                raise ValueError(f"{qid}: source no longer matches the flattened fraction choices")
            # The source key is B. Reconstruct the vertically flattened C/D
            # fractions without moving the correctly ordered A/B choices.
            options = ["1", "3", "1/4", "1/3"]
            qtype, answer, answer_text, void = "mcq", 1, None, False
        extraction_warning = bool(
            re.search(r"(?i)(?:See Explanation|Download Now|CAT 20\d\d.*Question Paper)", prompt)
            or any(re.search(r"(?i)(?:See Explanation|Download Now|DIRECTIONS for questions?|"
                             r"A visa processing office|The following information is also known)", option)
                   for option in options)
            or any(len(option) > 500 for option in options)
        )
        if extraction_warning:
            void = True
            answer = None
            answer_text = None
        item = {
            "id": qid, "section": key.upper(), "topic": f"CAT {year} {label}",
            "difficulty": "CAT previous-year question",
            "qtype": qtype, "prompt": prompt,
            "explanation": EXPLANATION,
        }
        if passage:
            item["passage"] = passage
        if year == 2021 and key == "varc" and 18 <= block["number"] <= 21:
            # Q17 is a self-contained summary; the following VA questions must
            # not inherit its text as an RC passage.
            item.pop("passage", None)
        if year == 2023 and key == "varc" and block["number"] == 24:
            # Q24's summary text is in its prompt; it is not a shared RC passage.
            item.pop("passage", None)
        if year == 2024 and key == "varc" and block["number"] == 24:
            # The odd-sentence item is self-contained, not attached to Q23's summary.
            item.pop("passage", None)
        if year == 2024 and key == "varc":
            if block["number"] in (12, 13):
                # Q12's odd-sentence item and Q13's summary are self-contained;
                # neither inherits Q11's animal summary as a shared passage.
                item.pop("passage", None)
            elif 14 <= block["number"] <= 17:
                item["passage"] = cat2024_streaming_passage
        if year == 2024 and key == "dilr":
            if 5 <= block["number"] <= 9:
                item["passage"] = CAT2024_ELECTION_CASE
            elif 10 <= block["number"] <= 14:
                item["passage"] = CAT2024_QUIET_CASE
            if block["number"] == 14:
                # The supplied Careers360 extraction accidentally appended the
                # next stars caselet to this final QUIET item. Restore its exact
                # source-backed question stem rather than treating that caselet
                # as part of the prompt.
                marker = "Six web surfers M, N, O, P, X, and Y"
                if marker not in item["prompt"] or not item["prompt"].startswith(
                    "What is the number of the team that played Team 6 in Round 3?"
                ):
                    raise ValueError("CAT 2024 DILR Q14: unexpected source contamination; review the stem")
                item["prompt"] = item["prompt"].split(marker, 1)[0].strip()
        for first_question, last_question, source_question in SHARED_PASSAGE_RANGES.get((year, key), []):
            if first_question <= block["number"] <= last_question:
                if block["number"] == source_question:
                    if not item.get("passage"):
                        raise ValueError(f"{qid}: shared-passage anchor has no extracted caselet")
                else:
                    source_item = next((question for question in out if question["id"] ==
                                        f"cat-pyq-{year}-{key}-{source_question:02d}"), None)
                    if not source_item or not source_item.get("passage"):
                        raise ValueError(f"{qid}: shared-passage anchor Q{source_question} is missing")
                    item["passage"] = source_item["passage"]
                break
        figure_asset = None
        if year == 2021 and key == "dilr" and 1 <= block["number"] <= 4:
            figure_asset = "cat2021-sales"
        elif year == 2023 and key == "dilr" and 6 <= block["number"] <= 10:
            figure_asset = "cat2023-houses"
        elif year == 2024 and key == "dilr":
            if 1 <= block["number"] <= 4:
                figure_asset = "cat2024-candlesticks"
            elif 15 <= block["number"] <= 18:
                figure_asset = "cat2024-stars"
            elif 19 <= block["number"] <= 22:
                figure_asset = "cat2024-countries"
        if year == 2020 and key == "dilr" and block["number"] == 1:
            item["figures"] = {
                "kind": "data-table",
                "spec": {
                    "columns": ["Driver", "P1", "P2", "P3", "P4", "P5", "Fixed payment", "Bonus per rating point"],
                    "rows": [
                        ["Arun", "—", "—", "—", "4", "—", "₹1000", "₹250"],
                        ["Barun", "3", "—", "—", "—", "—", "₹1200", "₹200"],
                        ["Chandan", "—", "—", "2", "—", "—", "₹1400", "₹100"],
                        ["Damodaran", "—", "3", "—", "—", "—", "₹1300", "₹150"],
                        ["Eman", "—", "—", "—", "—", "2", "₹1100", "₹200"],
                    ],
                    "caption": "Reconstructed driver-rating/payment exhibit (secondary Apti4all source; not official IIM verification)",
                    "alt": "Reconstructed driver-rating and payment table from a secondary Apti4all source; values are also transcribed in the case passage.",
                },
            }
        elif year == 2020 and key == "dilr" and block["number"] == 11:
            item["figures"] = {
                "kind": "data-table",
                "spec": {
                    "columns": ["Student", "English", "Hindi", "Mathematics", "Science", "Social Science"],
                    "rows": [
                        ["Alva", "80", "75", "70", "75", "60"],
                        ["Bithi", "90", "80", "55", "85", "85"],
                        ["Carl", "75", "80", "90", "100", "90"],
                        ["Deep", "70", "90", "100", "90", "80"],
                        ["Esha", "80", "85", "95", "60", "55"],
                        ["Foni", "83", "72", "78", "88", "83"],
                    ],
                    "caption": "Reconstructed examination-marks exhibit (secondary CAT 2020 DILR source images; not official IIM verification)",
                    "alt": "Reconstructed examination-marks table from secondary CAT 2020 DILR source images; values are also transcribed in the case passage.",
                },
            }
        if figure_asset:
            item["figures"] = {
                "kind": "cat-pyq-embedded-image",
                "spec": {"asset": figure_asset},
            }
        if len(options) == 4 and all(option.strip() for option in options):
            item["options"] = options
        if answer is not None:
            item["answer"] = answer
        if answer_text is not None:
            item["answerText"] = answer_text
        if void:
            item["void"] = True
            item["explanation"] = "The supplied export does not provide a reliable answer for this question, so it is shown but not scored."
        override = VERIFIED_KEY_OVERRIDES.get(qid)
        if override:
            if (override["prompt_contains"] not in prompt or
                    options != override.get("source_options", override["options"])):
                raise ValueError(f"{qid}: question/options no longer match the verified-key override")
            item["qtype"] = "mcq"
            item["options"] = override["options"]
            item["answer"] = override["answer"]
            item["explanation"] = override["explanation"]
            item.pop("answerText", None)
            item.pop("void", None)
        explanation_override = EXPLANATION_OVERRIDES.get(qid)
        if explanation_override:
            if explanation_override["prompt_contains"] not in item["prompt"]:
                raise ValueError(f"{qid}: question no longer matches the worked-explanation override")
            if "expected_answer" in explanation_override and item.get("answer") != explanation_override["expected_answer"]:
                raise ValueError(f"{qid}: source key changed; recheck the independent derivation")
            if "expected_answer_text" in explanation_override and item.get("answerText") != explanation_override["expected_answer_text"]:
                raise ValueError(f"{qid}: source key changed; recheck the independent derivation")
            item["explanation"] = explanation_override["explanation"]
        unscorable = UNSCORABLE_OVERRIDES.get(qid)
        if unscorable:
            if unscorable["prompt_contains"] not in prompt or options != unscorable["options"]:
                raise ValueError(f"{qid}: question/options no longer match the unscorable-item record")
            item["void"] = True
            item.pop("answer", None)
            item.pop("answerText", None)
            item["explanation"] = unscorable["explanation"]
        out.append(item)
        previous_raw = raw

    # The Careers360 export omits the printed "Question 17" label, but the
    # complete VARC summary question (directions, passage, four options and
    # inline answer key) appears between Q16 and Q18. Recover it by its unique
    # directions sentence rather than silently shipping a 65-question sitting.
    if year == 2021 and key == "varc":
        if any(q["id"] == "cat-pyq-2021-varc-17" for q in out):
            raise ValueError("CAT 2021 VARC Q17 unexpectedly parsed twice")
        match = re.search(
            r"(?is)(The passage given below is followed by four alternate summaries\."
            r"\s*Choose the option that best\s+captures the essence of the passage\."
            r".*?)(?=Question\s+18\s*[-–:])",
            raw_section,
        )
        if not match:
            raise ValueError("CAT 2021 VARC Q17 source passage/options missing")
        raw_q17 = match.group(1)
        prompt, options = find_options_and_prompt(raw_q17)
        key_text = parse_inline_key(raw_q17)
        qtype, answer, answer_text, void = key_to_answer(key_text, options)
        if qtype != "mcq" or len(options) != 4 or answer != 3 or void:
            raise ValueError("CAT 2021 VARC Q17 source key/options failed validation")
        q17 = {
            "id": "cat-pyq-2021-varc-17", "section": "VARC",
            "topic": f"CAT {year} {label}",
            "difficulty": "CAT previous-year question", "qtype": "mcq",
            "prompt": prompt,
            "explanation": (
                "The clear audio alone is heard as 'ba', but pairing it with incongruent visual speech "
                "changes the perceived sound to 'da'. This demonstrates multisensory integration: visual "
                "and auditory inputs combine into a single percept. Choice D captures the mismatch and its effect."
            ),
            "options": options, "answer": answer,
        }
        insert_at = next((i for i, q in enumerate(out)
                          if q["id"] == "cat-pyq-2021-varc-18"), len(out))
        out.insert(insert_at, q17)
    return out


def locate_2025_sections(text: str, slot: int) -> list[tuple[str, str, str]]:
    starts = list(re.finditer(rf"(?im)^\s*CAT 2025 SLOT {slot} QUESTION PAPER\s*$", text))
    if not starts:
        raise ValueError(f"CAT 2025 Slot {slot}: heading missing")
    # The extract begins with a table of contents, then repeats the headings in
    # the full paper. Use the final occurrence of this slot heading.
    start_match = starts[-1]
    next_matches = list(re.finditer(rf"(?i)CAT 2025 SLOT {slot + 1} QUESTION PAPER", text[start_match.end():])) if slot < 3 else []
    end = start_match.end() + next_matches[0].start() if next_matches else len(text)
    slot_text = text[start_match.start():end]
    marks = [(key, f"CAT 2025 Slot {slot} {name}") for key, name in
             (("varc", "VARC"), ("dilr", "DILR"), ("qa", "QA"))]
    found = []
    for key, marker in marks:
        pos = slot_text.find(marker)
        if pos < 0:
            raise ValueError(f"CAT 2025 Slot {slot}: section heading {marker!r} missing")
        found.append((pos, key, marker))
    found.sort()
    return [(key, SECTION_LABELS[key][1], slot_text[pos:(found[i + 1][0] if i + 1 < len(found) else len(slot_text))])
            for i, (pos, key, _marker) in enumerate(found)]


def numeric_options(raw: str) -> tuple[str, list[str]]:
    """Split an extracted CAT 2025 block if it ends with four numbered options."""
    raw = raw.replace("\u200b", "")
    starts = list(re.finditer(r"(?m)(?:^|(?<=\s))([1-4])[.)]\s+", raw))
    groups = []
    for i in range(len(starts) - 3):
        group = starts[i:i + 4]
        if [int(m.group(1)) for m in group] == [1, 2, 3, 4]:
            groups.append(group)
    if not groups:
        return clean_text(raw), []
    # When a source block accidentally spans a later question, the first
    # complete 1-4 run belongs to the current item; later runs are usually the
    # next question's choices.
    group = groups[0]
    options = []
    for i, match in enumerate(group):
        start = match.end()
        end = group[i + 1].start() if i < 3 else len(raw)
        option = raw[start:end]
        if i == 3:
            cue = re.search(
                r"(?is)(?:DIRECTIONS|See Explanation|"
                r"CAT 2025(?: Slot \d+)? Question Paper|From the table in explanation|CAREERS360)", option
            )
            if cue:
                option = option[:cue.start()]
            # Column-layout OCR can leave a following formula/table attached
            # after a complete numeric choice (e.g. `54000 Monthly Cost Price`).
            first_value = re.match(r"\s*([-+]?\d+(?:\s*:\s*\d+)?%?)", option)
            if first_value and (
                re.search(
                    r"(?i)(?:Monthly\s+Cost|[𝑥𝑦𝑧xyz]\s*[+−=]|𝑓𝑥|f\s*\()",
                    option[first_value.end():],
                ) or re.match(r"\s*\n\s*\n", option[first_value.end():])
            ):
                option = option[:first_value.end()]
        numeric_value = re.sub(r"\s+", " ", option).strip()
        if re.fullmatch(r"[-+]?\d[\d,.]*(?:\s*%|\s*/\s*\d+)?", numeric_value):
            options.append(numeric_value)
        else:
            options.append(clean_option(option))
    prompt = clean_text(raw[:group[0].start()])
    return prompt, options


VARC_QUESTION_CUE = re.compile(
    r"(?i)^[\"“‘(]*(?:which|what|how|why|who|when|where|in |passage:|study |"
    r"all of the following|according to|"
    r"based on|the author|the given sentence|sentence:|the four sentences|"
    r"five jumbled|the goal|the mention|from the context|in the context|choose|identify|"
    r"select|the return|the question|the following|the best|the last paragraph|"
    r"the passage suggests|the passage refers|the passage compares|the statement)"
)


def parse_2025_section(key: str, label: str, raw_section: str, slot: int) -> list[dict]:
    if key == "varc":
        marker_re = re.compile(r"(?m)^\s*(\d{1,2})[.)]\s+(.+)$")
        low, high = 1, 24
    elif key == "dilr":
        marker_re = re.compile(r"(?m)^\s*(\d{2})[.)]\s+(.+)$")
        low, high = 25, 46
    else:
        marker_re = re.compile(r"(?m)^\s*(\d{2})[.:)]\s+(.+)$")
        low, high = 47, 68
    candidates = []
    inline_meta: dict[tuple[int, int], tuple[int, int, str, bool]] = {}
    for match in marker_re.finditer(raw_section):
        number = int(match.group(1))
        if not low <= number <= high:
            continue
        first_line = match.group(2).strip()
        if key == "varc":
            prompt_like = bool(VARC_QUESTION_CUE.match(first_line))
            if not prompt_like and first_line.startswith(('"', "“", "‘")):
                nearby = raw_section[match.start():match.start() + 600]
                prompt_like = bool(re.search(r"(?i)\b(?:which|what|how|why|who)\b", nearby))
            if not prompt_like:
                continue
        candidates.append((number, match.start(), match.end()))
    if key in ("dilr", "qa"):
        # Some CAT 2025 PDF lines concatenate the next printed question number
        # to a page fragment or previous option instead of starting a new line.
        # Recover those boundaries only when a section-range number is followed
        # by a recognizable question opening (not arbitrary arithmetic text).
        if key == "dilr":
            inline_re = re.compile(
                r"(?i)(2[5-9]|3\d|4[0-6])[.)]\s+"
                r"(?=(?:What|How|Which|Who|For|According|The|One|If|A|An|In|Among|At)\b)"
            )
        else:
            inline_re = re.compile(
                r"(?i)(4[7-9]|5\d|6[0-8])[.:)]\s+"
                r"(?=(?:If|For|The|What|How|Which|A|An|In|Let|Suppose|Given|Consider|At|Among|When|Two|There)\b)"
            )
        already_found = {candidate[0] for candidate in candidates}
        for match in inline_re.finditer(raw_section):
            number = int(match.group(1))
            if low <= number <= high and number not in already_found:
                marker_start = match.start()
                line_start = raw_section.rfind("\n", 0, marker_start) + 1
                prefix = raw_section[line_start:marker_start]
                math_prefix = bool(re.search(r"[=+×*/]|[𝑎-𝑧]", prefix))
                candidate_start = line_start if math_prefix else marker_start
                candidates.append((number, candidate_start, match.end()))
                inline_meta[(number, candidate_start)] = (marker_start, match.end(), prefix, math_prefix)
                already_found.add(number)
    if key == "varc":
        # Some para-jumble questions have the printed number on a line by
        # itself, with the task instructions immediately above it.
        for match in re.finditer(r"(?m)^\s*(\d{1,2})[.)]\s*$", raw_section):
            number = int(match.group(1))
            preceding = raw_section[max(0, match.start() - 600):match.start()]
            if (low <= number <= high and
                    re.search(r"(?i)(?:properly sequenced|key in the sequence|DIRECTIONS(?:\s*CAREERS360)?\s*for .*question)", preceding)):
                candidates.append((number, match.start(), match.end()))
        # CAREERS360 watermarks are sometimes concatenated with the next
        # printed VARC question number (e.g. "...framework.CAREERS3608.").
        glued_question = re.compile(r"(?i)CAREERS360\s*(\d{1,2})[.)]\s+([A-Z].*?)(?=\n|$)")
        for match in glued_question.finditer(raw_section):
            number = int(match.group(1))
            if low <= number <= high and VARC_QUESTION_CUE.match(match.group(2).strip()):
                marker = match.start(1)
                candidates.append((number, marker, match.end(2)))
    candidates.sort(key=lambda candidate: candidate[1])
    # A repeated number can be an answer choice or a page-layout artifact.
    # Keep the first prompt-like occurrence for each printed question number.
    unique = []
    seen = set()
    for candidate in candidates:
        if candidate[0] not in seen:
            unique.append(candidate)
            seen.add(candidate[0])
    if not unique:
        raise ValueError(f"CAT 2025 Slot {slot} {key}: no question prompts could be extracted")

    # Set up shared reading/caselet text using the printed range in its direction.
    group_passages: dict[int, str] = {}
    direction_re = re.compile(r"(?i)DIRECTIONS(?:\s*CAREERS360)?\s*for (?:the )?questions?\s+(\d+)(?:\s*[–-]\s*(\d+))?[^\n]*")
    for direction in direction_re.finditer(raw_section):
        first = int(direction.group(1))
        last = int(direction.group(2) or direction.group(1))
        next_direction = direction_re.search(raw_section, direction.end())
        end = next_direction.start() if next_direction else len(raw_section)
        first_q = next((pos for num, pos, _ in unique if first <= num <= last), end)
        context = clean_context(raw_section[direction.start():first_q])
        if len(context) > 120:
            for num in range(first, last + 1):
                group_passages[num] = context

    out = []
    for i, (number, start, end_marker) in enumerate(unique):
        end = unique[i + 1][1] if i + 1 < len(unique) else len(raw_section)
        raw = raw_section[start:end]
        inline_info = inline_meta.get((number, start))
        inline_boundary_unreliable = False
        if inline_info and inline_info[3]:
            marker_start, marker_end, prefix_on_line, _math_prefix = inline_info
            prefix_on_line = re.sub(r"(?i)CAREERS360", " ", prefix_on_line).strip()
            prefix_on_line = re.sub(r"^=\s*\d+\s*[.:)-]?\s*", "", prefix_on_line)
            raw = prefix_on_line + " " + raw[marker_end - start:]
        else:
            line_start = raw_section.rfind("\n", 0, start) + 1
            prefix_on_line = raw_section[line_start:start]
            inline_boundary_unreliable = bool(
                prefix_on_line.strip() and not re.search(r"(?i)CAREERS360\s*$", prefix_on_line)
            )
        # 2025 publisher watermarks can be inserted inside an option list or
        # between adjacent question fragments. Keep through the watermark only
        # when it sits between choices 1-4; otherwise stop before it.
        watermark = re.search(r"(?i)CAREERS360", raw)
        if watermark:
            prefix = raw[:watermark.start()]
            without_watermark = raw[:watermark.start()] + " " + raw[watermark.end():]
            labels_all = [int(m.group(1)) for m in re.finditer(
                r"(?m)(?:^|(?<=\s))([1-4])[.)]\s+", without_watermark.replace("\u200b", "")
            )]
            has_full_choices = any(labels_all[i:i + 4] == [1, 2, 3, 4]
                                   for i in range(max(0, len(labels_all) - 3)))
            raw = without_watermark if has_full_choices else prefix
        if key == "qa":
            page_bleed = re.search(r"\s*=\s*3\s*\.\s*The smallest natural number", raw)
            if page_bleed:
                raw = raw[:page_bleed.start()]
        question_core = re.split(r"(?i)DIRECTIONS", raw, maxsplit=1)[0]
        sequence_source = question_core + " " + group_passages.get(number, "")
        typed_sequence = bool(re.search(
            r"(?i)(?:jumbled sentences|sentences .*properly sequenced|odd sentence out|"
            r"key in (?:the )?(?:sequence|number)|properly sequenced|sequence of the sentences)", sequence_source))
        prompt, options = (clean_text(question_core), []) if typed_sequence else numeric_options(question_core)
        prompt = re.sub(r"(?is)^\s*\d{1,2}[.:)]\s*", "", prompt).strip()
        embedded_passage = ""
        if key == "varc" and re.match(r"(?is)^Passage:\s*", prompt):
            embedded_passage = re.sub(r"(?is)^Passage:\s*", "", prompt).strip()
            prompt = group_passages.get(number, "Choose the option that best captures the essence of the passage.")
        if inline_boundary_unreliable:
            prompt = "Question text could not be reliably recovered from the supplied source."
            options = []
        prompt = re.sub(r"(?is)^\s*\d{1,2}[.:)]\s*", "", prompt).strip()
        if not prompt:
            prompt = "Question text could not be reliably recovered from the supplied source."
        # Math-layout OCR occasionally puts all four answer labels into the
        # stem but loses their boundaries. Hiding that fragment is safer than
        # displaying a false choice set (these 2025 items are all void).
        if key == "qa" and not options:
            # Some math OCR attaches the choice labels to the end of each
            # fraction/expression (for example `... + p+1. 3 ... q2. 3 ...`).
            # Treat a compact ordered label run as a failed MCQ extraction;
            # do not present its option text as part of the stem.
            labels = list(re.finditer(r"(?<!\d)([1-4])\s*\.", prompt))
            has_choice_run = any(
                [int(m.group(1)) for m in labels[i:i + size]] == run and
                labels[i + size - 1].start() - labels[i].start() <= 100
                for size, run in ((4, [1, 2, 3, 4]), (3, [2, 3, 4]))
                for i in range(max(0, len(labels) - size + 1))
            )
            if has_choice_run:
                prompt = "Question text and choices could not be reliably reconstructed from the supplied source."
        qid = f"cat-pyq-2025-slot-{slot}-{key}-{number:02d}"
        item = {
            "id": qid, "section": key.upper(), "topic": f"CAT 2025 Slot {slot} {label}",
            "difficulty": "CAT previous-year question", "qtype": "mcq" if options else "sa",
            "prompt": prompt, "explanation": "The supplied 2025 text export contains no answer key; this item is shown but not scored.",
            "void": True,
        }
        if len(options) == 4 and all(option.strip() for option in options):
            item["options"] = options
        if embedded_passage:
            item["passage"] = embedded_passage
        elif number in group_passages:
            item["passage"] = group_passages[number]
        figure_asset = None
        if key == "dilr":
            if slot == 1 and 43 <= number <= 45:
                figure_asset = "cat2025-tariffs"
            elif slot == 2 and 39 <= number <= 42:
                figure_asset = "cat2025-research"
            elif slot == 3 and 34 <= number <= 37:
                figure_asset = "cat2025-puzzle-progress"
        if figure_asset:
            item["figures"] = {
                "kind": "cat-pyq-embedded-image",
                "spec": {"asset": figure_asset},
            }
        if slot == 1 and key == "dilr" and 43 <= number <= 45:
            item["figures"] = [
                {"kind": "cat-pyq-embedded-image", "spec": {"asset": "cat2025-tariff-radar"}},
                {"kind": "cat-pyq-embedded-image", "spec": {"asset": "cat2025-tariffs"}},
            ]
        out.append(item)
    out.sort(key=lambda item: int(item["id"].rsplit("-", 1)[1]))
    return out


def make_papers(year: int, sections: list[tuple[str, str, list[dict]]], slot: str = "") -> tuple[list[dict], dict]:
    paper_id = f"cat-pyq-{year}" + (f"-{slot.lower().replace(' ', '-') }" if slot else "")
    bank: dict = {}
    section_defs = []
    for key, label, questions in sections:
        question_ids = [q["id"] for q in questions]
        bank.update({q["id"]: q for q in questions})
        section_defs.append({
            "key": key, "short": SECTION_LABELS[key][0], "label": label,
            "qtype": "mixed", "count": len(question_ids), "durationMin": 40,
            "typedNoPenalty": True, "questionIds": question_ids,
        })
    count = sum(len(s["questionIds"]) for s in section_defs)
    title = f"CAT {year}" + (f" {slot}" if slot else "") + " — Previous-Year Paper"
    subtitle = f"{year} CAT PYQ transcribed from the supplied source export · {count} available questions."
    difficulty = "Actual CAT previous-year questions"
    if year == 2025:
        # This export contains a sparse, OCR-damaged subset and no answer key.
        # Never title it as a complete previous-year paper or a scored mock.
        question_ranges = {"varc": range(1, 25), "dilr": range(25, 47), "qa": range(47, 69)}
        missing = {}
        for key, _label, questions in sections:
            have = {int(q["id"].rsplit("-", 1)[1]) for q in questions}
            missing[key] = sorted(set(question_ranges[key]) - have)
        missing_note = "; ".join(
            f"{key.upper()} Q{', '.join(map(str, numbers))}"
            for key, numbers in missing.items() if numbers
        )
        title = f"CAT 2025 {slot} — Source extract (partial, unscored)"
        subtitle = (
            f"{count} source records from the 68-question slot; the export has no answer key, "
            "so none can be scored. Incomplete extract, not a full paper."
        )
        difficulty = "CAT source material · partial and unscored"
        notes = [
            f"Partial source extract only: {count} records represent fewer than all 68 printed questions. Missing question numbers are not reconstructed: {missing_note}.",
            "The supplied Careers360 text export contains no answer key; every included item is unscored. Several stems/options are incomplete or OCR-damaged, so do not treat this as a complete or scored interactive mock.",
            "The original CAT slot used a 120-minute sitting; that full-slot timing does not make this partial extract a full mock.",
        ]
    else:
        notes = [
            "This is a CAT previous-year paper, separate from Orbit’s original CAT-pattern practice mock.",
            "+3 for correct MCQ, −1 for incorrect MCQ; typed answers carry no penalty.",
            "The supplied text export omits some question content and/or answer keys; omitted or unkeyed items are not scored.",
        ]
    paper = {
        "id": paper_id, "kind": "full", "patternKey": "cat",
        "exam": "CAT previous year", "title": title,
        "subtitle": subtitle,
        "difficulty": difficulty,
        "durationMin": 120, "questionCount": count,
        "sections": section_defs,
        "notes": notes,
        "sourceIds": ["cat-careers360-exports"] + (
            ["cat-apti4all-cat-2020-varc", "cat-apti4all-cat-2020-dilr", "cat-apti4all-cat-2020-qa"] if year == 2020 else []
        ) + (
            ["cat-apti4all-cat-2021-varc", "cat-apti4all-cat-2021-dilr", "cat-apti4all-cat-2021-qa"] if year == 2021 else []
        ) + (
            ["cat-apti4all-cat-2023-varc", "cat-apti4all-cat-2023-dilr", "cat-apti4all-cat-2023-qa", "cat-2iim-cat-2023-dilr"] if year == 2023 else []
        ) + (
            ["cat-apti4all-cat-2024-varc", "cat-apti4all-cat-2024-dilr", "cat-apti4all-cat-2024-qa"] if year == 2024 else []
        ),
    }
    return [paper], bank


def build() -> tuple[list[dict], dict]:
    papers: list[dict] = []
    bank: dict = {}
    for year, filename in FILES.items():
        path = SOURCE / filename
        if not path.exists():
            raise SystemExit(f"Missing Drive export: {path}")
        text = path.read_text(encoding="utf-8", errors="replace")
        section_texts = locate_sections(year, text)
        if year == 2023:
            key_map = answer_tables_2023(text)
        elif year == 2024:
            key_map = answer_tables_2024(text)
        else:
            key_map = None
        parsed_sections = []
        for key, label, raw in section_texts:
            questions = parse_section(year, key, label, raw, key_map)
            parsed_sections.append((key, label, questions))
        created, new_bank = make_papers(year, parsed_sections, "Slot 1" if year in (2021, 2023, 2024) else "")
        papers.extend(created)
        bank.update(new_bank)
    path_2025 = SOURCE / FILE_2025
    if not path_2025.exists():
        raise SystemExit(f"Missing Dropbox export: {path_2025}")
    text_2025 = path_2025.read_text(encoding="utf-8", errors="replace")
    for slot in range(1, 4):
        parsed_sections = []
        for key, label, raw in locate_2025_sections(text_2025, slot):
            parsed_sections.append((key, label, parse_2025_section(key, label, raw, slot)))
        created, new_bank = make_papers(2025, parsed_sections, f"Slot {slot}")
        papers.extend(created)
        bank.update(new_bank)
    return papers, bank


def validate(papers: list[dict], bank: dict) -> None:
    referenced: list[str] = []
    for paper in papers:
        for section in paper["sections"]:
            referenced.extend(section["questionIds"])
    if len(referenced) != len(set(referenced)):
        raise ValueError("Duplicate CAT PYQ question IDs")
    if set(referenced) != set(bank):
        raise ValueError("CAT PYQ papers and question bank do not match")
    for qid, question in bank.items():
        if not question.get("prompt", "").strip():
            raise ValueError(f"{qid}: empty question prompt")
        if question["qtype"] == "mcq" and not question.get("void"):
            options = question.get("options", [])
            if len(options) != 4 or not isinstance(question.get("answer"), int) or not 0 <= question["answer"] < 4:
                raise ValueError(f"{qid}: invalid scored MCQ options/key")
        if question["qtype"] in ("sa", "pj") and not question.get("void") and not question.get("answerText"):
            raise ValueError(f"{qid}: missing scored typed answer")


def main() -> None:
    papers, bank = build()
    validate(papers, bank)
    summary = []
    for paper in papers:
        summary.append({"paper": paper["title"], "count": paper["questionCount"],
                        "void": sum(1 for sec in paper["sections"] for qid in sec["questionIds"] if bank[qid].get("void")),
                        "sections": {s["key"]: len(s["questionIds"]) for s in paper["sections"]}})
    if "--check" in sys.argv:
        print(json.dumps(summary, indent=2))
        return
    sources = [
        {
            "id": "cat-careers360-exports",
            "label": "Careers360 · CAT question-paper text exports (secondary source; not official IIM response sheets)",
            "url": "https://www.careers360.com/mba/articles/cat-question-papers",
        },
        {
            "id": "cat-apti4all-cat-2020-varc",
            "label": "Apti4all · CAT 2020 Slot 1 VARC questions, answer keys and written solutions (secondary cross-check)",
            "url": "https://www.apti4all.com/cat-mba/previous-year-papers/cat/cat-2020-varc-slot-1",
        },
        {
            "id": "cat-apti4all-cat-2020-dilr",
            "label": "Apti4all · CAT 2020 Slot 1 DILR questions, answer keys and written solutions (secondary cross-check)",
            "url": "https://www.apti4all.com/cat-mba/previous-year-papers/cat/cat-2020-lrdi-slot-1",
        },
        {
            "id": "cat-apti4all-cat-2020-qa",
            "label": "Apti4all · CAT 2020 Slot 1 QA questions, answer keys and written solutions (secondary cross-check)",
            "url": "https://www.apti4all.com/cat-mba/previous-year-papers/cat/cat-2020-qa-slot-1",
        },
        {
            "id": "cat-apti4all-cat-2021-varc",
            "label": "Apti4all · CAT 2021 Slot 1 VARC questions, answer keys and written solutions (secondary cross-check)",
            "url": "https://www.apti4all.com/cat-mba/previous-year-papers/cat/cat-2021-varc-slot-1",
        },
        {
            "id": "cat-apti4all-cat-2021-dilr",
            "label": "Apti4all · CAT 2021 Slot 1 DILR questions, answer keys and written solutions (secondary cross-check)",
            "url": "https://www.apti4all.com/cat-mba/previous-year-papers/cat/cat-2021-lrdi-slot-1",
        },
        {
            "id": "cat-apti4all-cat-2021-qa",
            "label": "Apti4all · CAT 2021 Slot 1 QA questions, answer keys and written solutions (secondary cross-check)",
            "url": "https://www.apti4all.com/cat-mba/previous-year-papers/cat/cat-2021-qa-slot-1",
        },
        {
            "id": "cat-2iim-cat-2023-dilr",
            "label": "2IIM · CAT 2023 Slot 1 DILR question text and set exhibits (secondary source; houses item modified on source page)",
            "url": "https://online.2iim.com/CAT-question-paper/CAT-2023-Question-Paper-Slot-1-DILR/",
        },
        {
            "id": "cat-apti4all-cat-2023-varc",
            "label": "Apti4all · CAT 2023 Slot 1 VARC questions, answer keys and written solutions (secondary cross-check)",
            "url": "https://www.apti4all.com/cat-mba/previous-year-papers/cat/cat-2023-varc-slot-1",
        },
        {
            "id": "cat-apti4all-cat-2023-dilr",
            "label": "Apti4all · CAT 2023 Slot 1 DILR questions, answer keys and written solutions (secondary cross-check)",
            "url": "https://www.apti4all.com/cat-mba/previous-year-papers/cat/cat-2023-lrdi-slot-1",
        },
        {
            "id": "cat-apti4all-cat-2023-qa",
            "label": "Apti4all · CAT 2023 Slot 1 QA questions, answer keys and written solutions (secondary cross-check)",
            "url": "https://www.apti4all.com/cat-mba/previous-year-papers/cat/cat-2023-qa-slot-1",
        },
        {
            "id": "cat-apti4all-cat-2024-varc",
            "label": "Apti4all · CAT 2024 Slot 1 VARC questions, answer keys and written solutions (secondary cross-check)",
            "url": "https://www.apti4all.com/cat-mba/previous-year-papers/cat/cat-2024-varc-slot-1",
        },
        {
            "id": "cat-apti4all-cat-2024-dilr",
            "label": "Apti4all · CAT 2024 Slot 1 DILR questions, answer keys and written solutions (secondary cross-check)",
            "url": "https://www.apti4all.com/cat-mba/previous-year-papers/cat/cat-2024-lrdi-slot-1",
        },
        {
            "id": "cat-apti4all-cat-2024-qa",
            "label": "Apti4all · CAT 2024 Slot 1 QA questions, answer keys and written solutions (secondary cross-check)",
            "url": "https://www.apti4all.com/cat-mba/previous-year-papers/cat/cat-2024-qa-slot-1",
        },
    ]
    OUT.write_text("/* Generated by tools/build_cat_pyq.py from private Dropbox exports. */\n" +
                   "(function () {\n  const data = window.ORBIT_MOCK_DATA;\n" +
                   "  if (!data) throw new Error('Mock data must load before CAT PYQ data');\n" +
                   "  data.sources.push(..." + json.dumps(sources, ensure_ascii=False, separators=(",", ":")) + ");\n" +
                   "  data.papers.push(..." + json.dumps(papers, ensure_ascii=False, separators=(",", ":")) + ");\n" +
                   "  Object.assign(data.bank, " + json.dumps(bank, ensure_ascii=False, separators=(",", ":")) + ");\n})();\n",
                   encoding="utf-8")
    print(f"Wrote {OUT.relative_to(ROOT)} with {len(papers)} papers and {len(bank)} questions")
    print(json.dumps(summary, indent=2))


if __name__ == "__main__":
    main()
