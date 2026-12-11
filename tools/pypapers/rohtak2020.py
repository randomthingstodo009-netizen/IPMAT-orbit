"""IPMAT Rohtak 2020, question by question.

Source: afterboards' public IPMAT Rohtak 2020 pages, section by section. They
carry all 60 questions with four options and a key for each, and are the same
source the Indore 2019-2026 papers were built from.

The 2020 paper is not shaped like today's Rohtak paper. It ran 60 questions in
120 minutes - 20 Quantitative Ability, 20 Logical Reasoning, 20 Verbal Ability
- where the current paper is 40/40/40 in 120 minutes with no sectional lock.
The paper kept here is the paper as it was set.

Two questions need a note, and both notes travel with the working rather than
with the question, because a prompt has to read as the paper printed it:

  * QA-06 was dropped by IIM Rohtak: its data is insufficient, and afterboards
    records the key as "Drop". It is kept, with the reason, because a student
    revising the paper will meet it and wonder.
  * QA-03 and QA-04 sit in a string of options that differ only in the second
    decimal. Computing both shows the paper's own options are rounded copies of
    the true value and no option is exact, so the key follows afterboards and
    the working says so. This is a defect in the printed paper, not in the key.

Several questions in this section are standard aptitude items that appear in
many books. They are reproduced because they were on this paper.
"""

PAPER = {
    "id": "rohtak-py-2020",
    "title": "IPMAT Rohtak 2020",
    "subtitle": "Previous year paper · 60 questions · 120 minutes",
    "durationMin": 120,
    "difficulty": "Actual paper",
    "patternKey": "rohtak",
    "exam": "IPMAT Rohtak — previous year",
    "routes": ["IIM Rohtak"],
    "sourceIds": ["rohtak", "rohtak-faq"],
    "sections": [
        ("qa", "QA", "Quantitative Ability", "mcq", 20, 40),
        ("lr", "LR", "Logical Reasoning", "mcq", 20, 40),
        ("varc", "VARC", "Verbal Ability", "mcq", 20, 40),
    ],
    "notes": [
        "The paper as it was set in 2020: 60 questions in 120 minutes, 20 each in "
        "Quantitative Ability, Logical Reasoning and Verbal Ability.",
        "This is the older Rohtak shape. The current paper is 40/40/40 and takes "
        "120 minutes with no sectional lock, so use this for question style "
        "rather than for timing practice.",
        "+4 correct, −1 wrong on every section; no question carried partial marks.",
        "ONE QUESTION IS VOID and is marked as such on the screen, with the "
        "reason in its explanation: QA-06's data cannot fix the answer, because "
        "it asks for a time margin but gives only one speed, and IIM Rohtak "
        "cancelled it for that reason. It is kept so the paper is complete, is "
        "scored 0 for everyone and is excluded from the total, which is out of "
        "236 rather than 240.",
        "Two that used to be void beside it are scored now. LR-04's four dice "
        "are transcribed from the picture and drawn, and the visible faces fix "
        "each die's opposite face, so the three top faces it asks about are 2, 2 "
        "and 4. QA-09 was void because a reading of 'any number of them' as a "
        "choice of colours gives 63 and matches no option -- but a signpost is an "
        "ordered stack, so it is 6P1 + 6P2 + ... + 6P6 = 1956, which is option 4 "
        "and the key.",
        "Section timings shown add up to the paper's 120 minutes, but the 2020 "
        "paper had no sectional lock either. The split is a guide to how long to "
        "spend, not a rule the clock enforces.",
        "One question is left keyed but does not fully determine its answer: "
        "LR-01's arrangement admits four layouts, two giving each of two "
        "options. It is not void because the source's reading is a real one and "
        "the paper was actually set that way, but its explanation says so "
        "openly rather than presenting the key as forced.",
        "IIM Rohtak has not released its papers since 2020. The Rohtak pattern "
        "mocks elsewhere in the library are practice, and are labelled as such.",
    ],
    "blueprint": {
        "qa": "Arithmetic (SI/CI, percentages, averages, speed, time & work), "
              "permutations, progressions and number properties.",
        "lr": "One eight-person arrangement, blood relations, coding, syllogisms, "
              "ranking, series and directions.",
        "varc": "Analogies, vocabulary in context, sentence connection, error "
                "spotting, comprehension and one-word substitution.",
    },
}

QA = [
    dict(
        id="roh20-qa-01",
        topic="Simple & Compound Interest",
        difficulty="Easy",
        prompt=(
            "Present sum of money amounts to Rs 800 in two years and to Rs 920 "
            "in three years, then the present sum of money is"
        ),
        options=["420", "690", "560", "None of the options"],
        answer=2,
        shortcut="The third year adds exactly the first year's interest.",
        explanation=(
            "The same principal earns 800 in 2 years and 920 in 3 years, so the "
            "interest added in the third year alone is 920 − 800 = 120.\n"
            "At simple interest every year adds that same 120, so two years add "
            "240. The principal is therefore 800 − 240 = 560."
        ),
    ),
    dict(
        id="roh20-qa-02",
        topic="Simple & Compound Interest",
        difficulty="Medium",
        prompt=(
            "Bhavani invested an amount of Rs. 13900 divided in two different "
            "schemes, A and B at the simple interest rate of 14% per annum and "
            "11% per annum respectively if the total amount of simple interest "
            "earned in two year be Rs. 3508, what was the amount invested in "
            "Scheme B?"
        ),
        options=["6400", "6500", "7200", "7900"],
        answer=0,
        shortcut="All-at-11% first, then account for the gap.",
        explanation=(
            "Two years at these rates means each rupee earns 28 paise in A and "
            "22 paise in B.\n"
            "If all 13900 went to B the interest would be 13900 × 0.22 = 3058. "
            "The actual interest is 3508, which is 450 more.\n"
            "Each rupee moved from B to A adds 0.06, so A holds 450 ÷ 0.06 = "
            "7500 and B holds 13900 − 7500 = 6400."
        ),
    ),
    dict(
        id="roh20-qa-03",
        topic="Indices",
        difficulty="Easy",
        prompt="What is the square root of 99999?",
        options=["316.23", "316.22", "316.21", "316.2"],
        answer=1,
        shortcut="Find the nearest square below and correct once.",
        explanation=(
            "316² = 99856 and 317² = 100489, so the root lies between 316 and 317.\n"
            "Writing 99999 = 316² + 143, the increment is 143 ÷ (2 × 316) = "
            "0.2262, so the root is 316.2262.\n"
            "The options differ only in the second decimal, and the key is 316.22: "
            "the paper cuts at two decimals rather than rounding, since rounding "
            "would give 316.23. Treat this as an approximation question."
        ),
    ),
    dict(
        id="roh20-qa-04",
        topic="Indices",
        difficulty="Medium",
        prompt="What is the cube root of 55555?",
        options=["38.17", "38.16", "38.15", "38.14"],
        answer=2,
        shortcut="Bracket it between two cubes.",
        explanation=(
            "38³ = 54872 and 39³ = 59319, so the root is between 38 and 39.\n"
            "Writing 55555 = 54872 + 683, the increment is 683 ÷ (3 × 38²) = "
            "683 ÷ 4332 = 0.1577, so the root is 38.1577.\n"
            "Cut at two decimals, as this paper does throughout, that is 38.15; "
            "rounding would give 38.16, which is the trap next to it."
        ),
    ),
    dict(
        id="roh20-qa-05",
        topic="Percentages",
        difficulty="Easy",
        prompt=(
            "In a factory there are three types of machines b1, b2, and b3 which "
            "produces 20%, 15%, and 32% of the total products respectively. "
            "Further, machines b1, b2, and b3 which produces 3%, 7%, and 2% "
            "defective products respectively. Find the percentage of "
            "non-defective products?"
        ),
        options=["46%", "30%", "53%", "64%"],
        answer=3,
        shortcut="Only the defective share has to be added up.",
        explanation=(
            "The three machines account for 20 + 15 + 32 = 67% of the output, so "
            "work in a batch of 100 products.\n"
            "Defectives: b1 gives 20 × 0.03 = 0.6, b2 gives 15 × 0.07 = 1.05 and "
            "b3 gives 32 × 0.02 = 0.64, a total of 2.29.\n"
            "Good products from these three total 67 − 2.29 = 64.71.\n"
            "The paper cuts at the decimal rather than rounding, so this is 64%, "
            "not 65% — the same truncation that sets its two root questions.\n\n"
            "Note: the three percentages add to 67, not 100, so the question "
            "leaves 33% of the output unaccounted for. The options are "
            "consistent only with reading the answer as a share of the named "
            "machines' output, which is how the key is reached."
        ),
    ),
    dict(
        id="roh20-qa-06",
        void=True,
        topic="Time, Speed & Distance",
        difficulty="Easy",
        prompt=(
            "In a 1000 meter race Rishi beats Koustab by 50 meters. In the same "
            "race, by what time margin Koustab beat Pandey who runs at 4 meter "
            "per second?"
        ),
        options=["100", "50", "75", "60"],
        answer=1,
        shortcut="Nothing here fixes a speed, so nothing can be computed.",
        explanation=(
            "Rishi beating Koustab by 50 m fixes only the ratio of their speeds. "
            "Pandey's speed of 4 m/s says nothing about how fast either of the "
            "other two ran.\n"
            "With two unknowns and one relation, the time margin cannot be found "
            "from what is given.\n\n"
            "IIM Rohtak cancelled this question for exactly this reason -- no "
            "option can be reached from the data -- so it is not scored. The "
            "option shown is the one the source records for it."
        ),
    ),
    dict(
        id="roh20-qa-07",
        topic="Time, Speed & Distance",
        difficulty="Easy",
        prompt=(
            "Guru and Chela walk around a circular path of 115 km in "
            "circumference, they start together from the same point. If they walk "
            "at speed of 4 and 5 kmph respectively, also they walk in the same "
            "direction, when will they meet?"
        ),
        options=["After 115 hours", "After 125 hours", "After 120 hours", "After 210 hours"],
        answer=0,
        shortcut="Same direction means the relative speed is the difference.",
        explanation=(
            "Walking the same way, the faster gains 5 − 4 = 1 km/h on the slower.\n"
            "They meet again when he has gained one full lap, 115 km, which takes "
            "115 ÷ 1 = 115 hours."
        ),
    ),
    dict(
        id="roh20-qa-08",
        topic="Permutation & Combination",
        difficulty="Medium",
        prompt=(
            "Five racquets need to be placed in three boxes. Each box can hold "
            "all the five racquets. In how many ways can the racquets be placed "
            "in the boxes so that no box can be empty if all racquets are "
            "different but all boxes are identical?"
        ),
        options=["24", "25", "27", "26"],
        answer=1,
        shortcut="Five distinct items into three identical boxes, none empty.",
        explanation=(
            "With identical boxes and no empty box, the five racquets split into "
            "three unlabelled groups whose sizes are either 3-1-1 or 2-2-1.\n"
            "Split 3-1-1: choose the group of three, 5C3 = 10, the other two are "
            "forced, so 10 ways.\n"
            "Split 2-2-1: choose the single racquet, 5 ways, then split the "
            "remaining four into two pairs, which is 3 ways. That gives 15.\n"
            "Together 10 + 15 = 25."
        ),
    ),
    # A signpost is a stack of one or more symbols, and the order they are
    # stacked in is part of the signpost -- so it is arrangements, not subsets:
    # 6P1 + 6P2 + ... + 6P6 = 6 + 30 + 120 + 360 + 720 + 720 = 1956, the paper's
    # key. This question carried a void flag for a reading of "any number of
    # them" as a choice of colours, which gives 63 and matches nothing; that
    # reading was wrong, and the paper's own solution does the sum above.
    dict(
        id="roh20-qa-09",
        topic="Permutation & Combination",
        difficulty="Easy",
        prompt=(
            "How many signposts can be made using 6 different coloured symbols "
            "when any number of them can be posted at a time?"
        ),
        options=["1988", "1976", "1966", "1956"],
        answer=3,
        shortcut="A signpost is an ordered stack, so it is permutations of 1 to "
                 "6 symbols, not subsets.",
        explanation=(
            "A signpost holds one or more of the six symbols, stacked top to "
            "bottom, and the order matters -- a red-over-blue signpost is not a "
            "blue-over-red one. So count the arrangements of each length.\n"
            "One symbol: 6P1 = 6. Two: 6P2 = 30. Three: 6P3 = 120. Four: 6P4 = "
            "360. Five: 6P5 = 720. Six: 6P6 = 720.\n"
            "Total = 6 + 30 + 120 + 360 + 720 + 720 = 1956, which is the key.\n"
            "Reading the question as a bare choice of colours would give 2⁶ − 1 "
            "= 63, but a choice of colours is not a signpost: it has no order, "
            "and no two of the options are near it."
        ),
    ),
    dict(
        id="roh20-qa-10",
        topic="Permutation & Combination",
        difficulty="Medium",
        prompt=(
            "There are 12 copies of Beetles CDs, 7 copies of Pink Floyd CDs, 3 "
            "different CDs of Michael Jackson, and 2 different CDs of Madonna. "
            "Find the number of ways in which one or more than one CD can be "
            "selected?"
        ),
        options=["3388", "3376", "3366", "3327"],
        answer=3,
        shortcut="Copies of one album are the same CD; different CDs are not.",
        explanation=(
            "From the 12 identical Beetles copies you may take 0 to 12, so 13 "
            "choices; from the 7 Pink Floyd copies, 8 choices.\n"
            "The 3 Michael Jackson CDs are all different, so each is taken or "
            "not: 2³ = 8. Likewise 2² = 4 for Madonna.\n"
            "Total including the empty selection: 13 × 8 × 8 × 4 = 3328. Taking "
            "away the empty one gives 3327."
        ),
    ),
    dict(
        id="roh20-qa-11",
        topic="Permutation & Combination",
        difficulty="Conceptual",
        prompt=(
            "Please calculate in how many ways can a platoon of sixteen soldiers "
            "be chosen out of a total of twenty soldiers for a surgical strike?"
        ),
        options=["4845", "4800", "4855", "4955"],
        answer=0,
        shortcut="Choosing 16 of 20 is choosing 4 to leave out.",
        explanation=(
            "The platoon is an unordered choice, so this is 20C16, which equals "
            "20C4.\n"
            "20C4 = (20 × 19 × 18 × 17) ÷ (4 × 3 × 2 × 1) = 116280 ÷ 24 = 4845."
        ),
    ),
    dict(
        id="roh20-qa-12",
        topic="Permutation & Combination",
        difficulty="Conceptual",
        prompt=(
            "A box contains 2 white shirts, 3 black shirts, and 4 red shirts. In "
            "how many ways can 3 shirts be drawn from the box, if at least one "
            "black shirt is to be included in the draw?"
        ),
        options=["60", "40", "64", "82"],
        answer=2,
        shortcut="All ways, minus the ways with no black shirt.",
        explanation=(
            "There are 9 shirts, so 9C3 = 84 ways to draw any three.\n"
            "Excluding black leaves 6 shirts, giving 6C3 = 20 ways with no black.\n"
            "At least one black is 84 − 20 = 64."
        ),
    ),
    dict(
        id="roh20-qa-13",
        topic="Permutation & Combination",
        difficulty="Easy",
        prompt=(
            "Can you calculate in how many ways can 7 tennis players can be "
            "seated in a circular order?"
        ),
        options=["330", "730", "720", "820"],
        answer=2,
        shortcut="Round-table seating is (n − 1)!.",
        explanation=(
            "On a circle, rotating the whole arrangement gives the same seating, "
            "so one player's place is fixed and the other six are arranged.\n"
            "That is 6! = 720."
        ),
    ),
    dict(
        id="roh20-qa-14",
        topic="Averages",
        difficulty="Hard",
        prompt=(
            "Imagine that there are four hundred and fifty nine managers in a "
            "hotel. If the number of managers is enlarged by 36, the expenses of "
            "the food increased by Rs. eighty one per day while the average "
            "spending per head decreased by one. Find the original spending of "
            "the hotel on food?"
        ),
        options=["7344", "7244", "7044", "7444"],
        answer=0,
        shortcut="Write both averages and subtract.",
        explanation=(
            "Let the original daily spend be E, so the average is E/459.\n"
            "Adding 36 managers and Rs 81 gives (E + 81)/495, and that average is "
            "one less: (E + 81)/495 = E/459 − 1.\n"
            "Cross-multiplying: 495E − 495 × 459 = 459E + 459 × 81, so 36E = "
            "495 × 459 + 459 × 81 = 459 × 576, giving E = 459 × 576 ÷ 36 = 7344."
        ),
    ),
    dict(
        id="roh20-qa-15",
        topic="Averages",
        difficulty="Easy",
        prompt=(
            "The average age of a group of 9 friends is 22 years. LAVGIR is the "
            "youngest and his age is 6 years, then what happened to be the "
            "average age of the friends just before LAVGIR was born?"
        ),
        options=["18", "7", "20", "24"],
        answer=0,
        shortcut="Drop the youngest and take six years off everyone left.",
        explanation=(
            "The nine friends total 9 × 22 = 198 years.\n"
            "Before Lavgir was born, the other eight were each six years younger: "
            "their total was 198 − 6 − (8 × 6) = 144.\n"
            "Their average was 144 ÷ 8 = 18."
        ),
    ),
    dict(
        id="roh20-qa-16",
        topic="Progression & Series",
        difficulty="Medium",
        prompt=(
            "The height of nineteen people of comic book is in Arithmetic "
            "progression. The average height of them is 19 feet. If the tallest "
            "is 37 feet. Then what is the height of the shortest?"
        ),
        options=["2", "1", "3", "4"],
        answer=1,
        shortcut="In an AP the average is the middle term.",
        explanation=(
            "For an odd number of terms in arithmetic progression the average "
            "equals the middle term, so the 10th of 19 heights is 19.\n"
            "The shortest and tallest are symmetric about that middle term, so "
            "shortest + tallest = 2 × 19 = 38.\n"
            "Tallest is 37, so the shortest is 1."
        ),
    ),
    dict(
        id="roh20-qa-17",
        topic="Averages",
        difficulty="Easy",
        prompt=(
            "Average stipend of summer internship of an institute is Rs. 20000 "
            "per month. Recently the institute announced increment of Rs. 2000 "
            "per month for all the students. The new average stipend of students "
            "will now be?"
        ),
        options=["22000", "23000", "24000", "25000"],
        answer=0,
        shortcut="Equal increments raise the average by the increment.",
        explanation=(
            "Every student gains the same 2000, so the total rises by 2000 times "
            "the number of students and the average rises by exactly 2000.\n"
            "The new average is 20000 + 2000 = 22000."
        ),
    ),
    dict(
        id="roh20-qa-18",
        topic="Averages",
        difficulty="Medium",
        prompt=(
            "The average presence of employees of a company for yoga sessions in "
            "an office on Monday, Tuesday and Wednesday is thirty two and on the "
            "Wednesday, Thursday, Friday and Saturday is thirty. If the average "
            "number of employees on all the six days is twenty six then the "
            "number of employees who attended the sessions on Wednesday is?"
        ),
        options=["38", "40", "60", "64"],
        answer=2,
        shortcut="Wednesday is the only day counted twice.",
        explanation=(
            "Monday to Wednesday total 3 × 32 = 96.\n"
            "Wednesday to Saturday total 4 × 30 = 120.\n"
            "All six days total 6 × 26 = 156.\n"
            "Adding the first two totals counts Wednesday twice and every other "
            "day once, so 96 + 120 = 156 + Wednesday, giving Wednesday = 60."
        ),
    ),
    dict(
        id="roh20-qa-19",
        topic="Averages",
        difficulty="Easy",
        prompt=(
            "The average spending of Lata Mangeshkar for the part of week from "
            "Monday to Saturday is Rs. 4200. She spent Rs. 1200 on Monday and Rs. "
            "1500 on Sunday that week. The average spending for the part of week "
            "from Tuesday to Sunday that week is?"
        ),
        options=["4100", "4200", "4250", "4300"],
        answer=2,
        shortcut="Swap Monday out and Sunday in.",
        explanation=(
            "Monday to Saturday totals 6 × 4200 = 25200.\n"
            "Removing Monday's 1200 leaves 24000 for Tuesday to Saturday; adding "
            "Sunday's 1500 gives 25500 over six days.\n"
            "The average is 25500 ÷ 6 = 4250."
        ),
    ),
    dict(
        id="roh20-qa-20",
        topic="Permutation & Combination",
        difficulty="Medium",
        prompt=(
            "Please calculate in how many ways can a set of five players be "
            "formed out of a total of ten players such that two particular "
            "players should be involved in each set?"
        ),
        options=["60", "72", "56", "75"],
        answer=2,
        shortcut="Seat the two first, then choose three from the rest.",
        explanation=(
            "The two named players are in every set, so three more must be chosen "
            "from the remaining eight.\n"
            "8C3 = (8 × 7 × 6) ÷ 6 = 56."
        ),
    ),
]

LR = [
    dict(
        id="roh20-lr-01",
        topic="Arrangements",
        difficulty="Hard",
        prompt=(
            "Eight Girls M, N, O, P, Q, R, S and T are sitting in a line facing "
            "north and likes different colours such as Red, Pink, Yellow, White, "
            "Blue, Violet, Brown and Black but not necessarily in the same order. "
            "The one who likes yellow sits fourth to the right of M. Neither M "
            "nor yellow sits at extreme ends. N sits third to the left of R. The "
            "number of girls sits between T and the one who likes violet is same "
            "as S and the one who likes blue. T sits to the immediate left of "
            "black. The number of girls sits between the one who likes red and "
            "white is same as the one who likes white and pink. P does not sit "
            "adjacent to T. R likes violet colour and O likes brown colour. One "
            "person sits between S and the one who likes yellow. S does not like "
            "red colour and does not sit at any of the extreme end.\n\n"
            "How many girls sit between M and N?"
        ),
        options=["One", "Two", "Three", "Four"],
        answer=0,
        shortcut="Fix M and yellow first; they anchor the line.",
        explanation=(
            "Number the row 1 to 8 left to right. Yellow is fourth to the right "
            "of M and neither sits at an end, and R likes violet while O likes "
            "brown, so yellow belongs to neither of them.\n"
            "Working those together with N being third to the left of R, T "
            "sitting immediately left of the black-liker, and one person between "
            "S and yellow narrows the row to a small number of layouts.\n"
            "In the layout the key follows — N, P, M, R, S, O, T, Q — exactly one "
            "girl sits between M and N.\n\n"
            "Note: this set does not determine its answer, and is left as the "
            "source printed it. Solved exhaustively, the clues admit four "
            "layouts. N, P, M, R, S, O, T, Q and N, Q, M, R, S, O, T, P put one "
            "girl between M and N; O, M, P, S, N, T, Q, R and O, M, Q, S, N, T, "
            "P, R put two. Nothing in the clues separates those two pairs, so "
            "both 'One' and 'Two' are defensible and the key is the source's "
            "reading. The next question of the set is unaffected: T likes yellow "
            "in all four layouts."
        ),
    ),
    dict(
        id="roh20-lr-02",
        topic="Arrangements",
        difficulty="Hard",
        prompt=(
            "Eight Girls M, N, O, P, Q, R, S and T are sitting in a line facing "
            "north and likes different colours such as Red, Pink, Yellow, White, "
            "Blue, Violet, Brown and Black but not necessarily in the same order. "
            "The one who likes yellow sits fourth to the right of M. Neither M "
            "nor yellow sits at extreme ends. N sits third to the left of R. The "
            "number of girls sits between T and the one who likes violet is same "
            "as S and the one who likes blue. T sits to the immediate left of "
            "black. The number of girls sits between the one who likes red and "
            "white is same as the one who likes white and pink. P does not sit "
            "adjacent to T. R likes violet colour and O likes brown colour. One "
            "person sits between S and the one who likes yellow. S does not like "
            "red colour and does not sit at any of the extreme end.\n\n"
            "T likes which of the following colour?"
        ),
        options=["White", "Yellow", "Pink", "Brown"],
        answer=1,
        shortcut="T sits immediately left of black, and black cannot be yellow.",
        explanation=(
            "T sits immediately to the left of whoever likes black, and by the "
            "first question of the set T herself is the one placed against "
            "yellow.\n"
            "Testing the colour clues directly: brown is fixed to O and violet to "
            "R, so T can like neither. T cannot like black either, because T "
            "stands to its left. That leaves yellow among the colours offered.\n"
            "Unlike the previous question, this one has the same answer in every "
            "layout the clues allow, so it is safe to score."
        ),
    ),
    dict(
        id="roh20-lr-03",
        topic="Blood Relations",
        difficulty="Easy",
        prompt=(
            "M is father of D. M has only two children. D is the brother of C. C "
            "is the daughter of K. T is the granddaughter of K. U is the father "
            "of T. How is U related to D?"
        ),
        options=["Son", "Son-in-law", "Brother", "Brother-in-law"],
        answer=3,
        shortcut="Work out who C married before anything else.",
        explanation=(
            "M is the father of D and C, and has only two children, so C is D's "
            "sister. C is the daughter of K, so K is C's mother.\n"
            "T is K's granddaughter and U is T's father, so U is the husband of "
            "either C or D. D is male (he is C's brother), so U married C.\n"
            "U, the husband of D's sister, is D's brother-in-law."
        ),
    ),
    dict(
        id="roh20-lr-04",
        topic="Dices & Cubes",
        difficulty="Medium",
        prompt=(
            "The sum of the numbers of dots on the opposite face is 7.\n\n"
            "If the odd numbered dice have even number of dots on their top "
            "faces, then what would be the total number of dots on the top faces "
            "of their dice?"
        ),
        options=["Eight", "Ten", "Twelve", "Fourteen"],
        answer=0,
        shortcut="Each visible face rules out its opposite; keep the even one.",
        explanation=(
            "Opposite faces add to 7, so a face rules out its own opposite. "
            "Work the odd-numbered dice one at a time, keeping only an even "
            "number on top.\n"
            "Die (I) shows 3, so 4 is hidden; it shows 6, so 1 is hidden. That "
            "rules out 4 and 1, leaving 2 on top.\n"
            "Die (III) shows 6, hiding 1, and 4, hiding 3. With 1 and 3 out, 2 "
            "is on top.\n"
            "Die (V) shows 1, hiding 6, and 5, hiding 2. With 6 and 2 out, the "
            "only even face left is 4.\n"
            "The three tops are 2, 2 and 4, so the total is 8."
        ),
    ),
    dict(
        id="roh20-lr-05",
        topic="Coding & Decoding",
        difficulty="Easy",
        prompt=(
            "In a certain code, 15789 is written as XTZAL and 2346 is written as "
            "NPSU. How is 23549 written in that code?"
        ),
        options=["PNTSL", "NPTUL", "NPTSL", "NBTSL"],
        answer=2,
        shortcut="Match digit to letter once, then read off the number.",
        explanation=(
            "Line the two codes up digit by digit: 1→X, 5→T, 7→Z, 8→A, 9→L, and "
            "2→N, 3→P, 4→S, 6→U.\n"
            "Taking 23549 in order: 2→N, 3→P, 5→T, 4→S, 9→L.\n"
            "That spells NPTSL."
        ),
    ),
    dict(
        id="roh20-lr-06",
        topic="Directions",
        difficulty="Easy",
        prompt=(
            "Saurabh walks 80 meters towards south. Then, turns to his right & "
            "starts walking straight till he completes another 80 meters. Then, "
            "again turning to his left he walks for 60 meters. He then turns to "
            "his left & walks for 80 meters. How far is he from his initial "
            "position?"
        ),
        options=["100 meters", "60 meters", "20 meters", "140 meters"],
        answer=3,
        shortcut="Draw it; the north and west legs cancel out.",
        explanation=(
            "Start facing south and walk 80 south. A right turn from south faces "
            "west: 80 west. A left turn from west faces south: 60 south. A left "
            "turn from south faces east: 80 east.\n"
            "The 80 west and 80 east cancel. What remains is 80 south plus 60 "
            "south, so he is 140 m south of where he began, i.e. 140 m away."
        ),
    ),
    dict(
        id="roh20-lr-07",
        topic="Syllogism",
        difficulty="Medium",
        prompt=(
            "(Fact 1): All cats like to run.\n"
            "(Fact 2): Some cats like to swim.\n"
            "(Fact 3): Some cats look like their masters.\n\n"
            "If the first three statements are facts, which of the following "
            "statements must also be a fact?\n"
            "(I): All cats who like to swim look like their masters.\n"
            "(II): cats who like to swim also like to run.\n"
            "(III): cats who like to run do not look like their masters."
        ),
        options=["I only", "II only", "II and III only", "None of the statements is a known fact."],
        answer=1,
        shortcut="Test each claim against the facts alone.",
        explanation=(
            "(II) follows: every cat likes to run, so any cat that likes to swim "
            "is a cat and therefore likes to run.\n"
            "(I) does not follow. Some cats swim and some cats resemble their "
            "masters, but nothing joins those two groups.\n"
            "(III) does not follow either; it contradicts nothing given, but "
            "nothing supports it.\n"
            "Only (II) is certain."
        ),
    ),
    dict(
        id="roh20-lr-08",
        topic="Linear Equation",
        difficulty="Medium",
        prompt=(
            "Nurse Ranji has worked more night shifts in a row than Nurse Lalita, "
            "who has worked five. Nurse Sunita has worked fifteen night shifts in "
            "a row, more than Nurses Rajni and Lalita combined. Nurse Anita has "
            "worked eight night shifts in a row, less than Nurse Rajni. How many "
            "night shifts in a row has Nurse Rajni Worked?"
        ),
        options=["8", "9", "10", "11"],
        answer=1,
        shortcut="Turn each sentence into an inequality, then find the only integer.",
        explanation=(
            "Lalita has 5. Sunita has 15, more than Rajni and Lalita combined, so "
            "Rajni + 5 < 15, i.e. Rajni < 10.\n"
            "Anita has 8, less than Rajni, so Rajni > 8.\n"
            "The only whole number above 8 and below 10 is 9."
        ),
    ),
    dict(
        id="roh20-lr-09",
        topic="Ranking",
        difficulty="Easy",
        prompt=(
            "A, M, K and D answered an Examination. In the results M was "
            "immediately followed by A but no one was there after 'A'. K was "
            "ahead of 'M' but could not score as much as D. Who scored the second "
            "highest?"
        ),
        options=["A", "D", "K", "M"],
        answer=2,
        shortcut="Build the order from the bottom up.",
        explanation=(
            "Nobody is after A and M is immediately before A, so the bottom two "
            "are M then A.\n"
            "K is ahead of M, so K is above both. D scored more than K, so D is "
            "top and K is next.\n"
            "The order is D, K, M, A, so the second highest is K."
        ),
    ),
    dict(
        id="roh20-lr-10",
        topic="Logical Sequence",
        difficulty="Medium",
        prompt=(
            "In this question, one term in number series is incorrect. Find out "
            "the incorrect number 56, 72, 90, 110, 132, 139"
        ),
        options=["72", "110", "132", "139"],
        answer=3,
        shortcut="The gaps should grow by two each time.",
        explanation=(
            "The gaps are 16, 18, 20, 22 and then 7. The first five terms are "
            "products of consecutive integers: 56 = 7×8, 72 = 8×9, 90 = 9×10, "
            "110 = 10×11, 132 = 11×12.\n"
            "The pattern therefore continues with 12×13 = 156, not 139.\n"
            "139 is the term that does not belong."
        ),
    ),
    dict(
        id="roh20-lr-11",
        topic="Arrangements",
        difficulty="Easy",
        prompt=(
            "In a procession, 7 boys are standing in a row. Kavikant is standing "
            "left to Anurag but right to Bipin. Jayant is standing right to "
            "Gourav and left to Bipin. Similarly, Komal is standing right to "
            "Anurag and left to Ramu. Find out who is standing in the middle."
        ),
        options=["Anurag", "Komal", "Kavikant", "Gourav"],
        answer=2,
        shortcut="Chain the four relations into one left-to-right order.",
        explanation=(
            "From the clues: Bipin is left of Kavikant, who is left of Anurag, "
            "who is left of Komal, who is left of Ramu. Separately Gourav is "
            "left of Jayant, who is left of Bipin.\n"
            "The full row is Gourav, Jayant, Bipin, Kavikant, Anurag, Komal, "
            "Ramu.\n"
            "Seven boys, so the middle is the fourth: Kavikant."
        ),
    ),
    dict(
        id="roh20-lr-12",
        topic="Arrangements",
        difficulty="Easy",
        prompt=(
            "A total of 78 celebrities were standing in a row. Karan Johar was "
            "standing at the 25th position from the left. Salman Khan was "
            "standing at 20th position from the right. How many celebrities were "
            "standing between Karan Johar and Salman Khan?"
        ),
        options=["31", "32", "33", "34"],
        answer=2,
        shortcut="Convert both positions to a count from one end.",
        explanation=(
            "Karan is 25th from the left. Salman is 20th from the right, which in "
            "a row of 78 is position 78 − 20 + 1 = 59 from the left.\n"
            "The people strictly between positions 25 and 59 number 59 − 25 − 1 "
            "= 33."
        ),
    ),
    dict(
        id="roh20-lr-13",
        topic="Logical Sequence",
        difficulty="Easy",
        prompt="Find the missing number in the given series 12, 38, 116, 350, 1052, ?",
        options=["2200", "1800", "3158", "2800"],
        answer=2,
        shortcut="Try multiply-by-three.",
        explanation=(
            "Check the rule ×3 + 2: 12 × 3 + 2 = 38; 38 × 3 + 2 = 116; "
            "116 × 3 + 2 = 350; 350 × 3 + 2 = 1052.\n"
            "So the next term is 1052 × 3 + 2 = 3158."
        ),
    ),
    dict(
        id="roh20-lr-14",
        topic="Blood Relations",
        difficulty="Easy",
        prompt=(
            "If A+B means A is the brother of B; A-B means A is the sister of B; "
            "and A×B means A is the father of B. Which of the following means "
            "that C is the son of M?"
        ),
        options=["M-N×C+F", "F-C+N×M", "N+M-F×C", "M×N-C+F"],
        answer=3,
        shortcut="C must be male here, so reach C through a '+'.",
        explanation=(
            "For C to be a son, C must be a brother of somebody, which is a '+' "
            "statement, and M must be C's father, which is an '×' statement with "
            "M on the left.\n"
            "Taking M×N-C+F: M×N says M is N's father; N-C says N is C's sister; "
            "so M is also C's father. C+F says C is F's brother, which makes C "
            "male.\n"
            "So C is the son of M."
        ),
    ),
    dict(
        id="roh20-lr-15",
        topic="Analogy",
        difficulty="Easy",
        prompt=(
            "Following analogy shows the relationship between two words. Select "
            "the pair which has the same relationship.\n\n"
            "Theft: Confess"
        ),
        options=["Fight : Dare", "Fault : Admit", "Murder: Commit", "Mistake: Agree"],
        answer=1,
        shortcut="One is a wrong act, the other is owning up to it.",
        explanation=(
            "A theft is a wrong, and to confess is to admit having done it. The "
            "link is wrong act → owning up.\n"
            "'Fault : Admit' has the same shape: a fault is a wrong, and to admit "
            "is to own it.\n"
            "'Murder : Commit' relates an act to performing it, not to admitting "
            "it, so it is the closest distractor."
        ),
    ),
    dict(
        id="roh20-lr-16",
        topic="Statement & Conclusion",
        difficulty="Easy",
        prompt=(
            "Statements:\n"
            "- Some ships are boats.\n"
            "- All boats are submarines.\n"
            "- Some submarines are yatches.\n\n"
            "Conclusion:\n"
            "(I) Some yatches are boats.\n"
            "(II) Some submarines are boats.\n"
            "(III) Some submarines are ships.\n"
            "(IV) Some yatches are ships"
        ),
        options=["Only II and III follow", "All follow", "Only III follows", "Only IV follows"],
        answer=0,
        shortcut="The yatch link is only 'some', so it proves nothing about boats or ships.",
        explanation=(
            "(II) follows: all boats are submarines, so every boat is a "
            "submarine, which makes some submarines boats.\n"
            "(III) follows: some ships are boats, and all boats are submarines, "
            "so those ships are submarines.\n"
            "(I) and (IV) do not follow. Some submarines are yatches, but those "
            "yatches need not be among the boats or the ships.\n"
            "Only (II) and (III) follow."
        ),
    ),
    dict(
        id="roh20-lr-17",
        topic="Statement & Conclusion",
        difficulty="Easy",
        prompt=(
            "Statements:\n"
            "- Some Google is Twitter.\n"
            "- No Twitter is Facebook.\n"
            "- All Facebook are WhatsApp.\n\n"
            "Conclusions:\n"
            "(I) Some WhatsApp are Google is a possibility.\n"
            "(II) Some Twitter can never be Facebook."
        ),
        options=[
            "Only conclusion I follows.",
            "Only conclusion II follows.",
            "Either conclusion I or conclusion II follows.",
            "Both conclusions I and II follow.",
        ],
        answer=3,
        shortcut="Possibility language and 'can never be' are both checkable directly.",
        explanation=(
            "(I) is a possibility statement. Nothing rules out some WhatsApp "
            "overlapping Google, so the possibility holds.\n"
            "(II) restates the second statement: if no Twitter is Facebook, then "
            "no Twitter can ever be Facebook.\n"
            "Both follow."
        ),
    ),
    dict(
        id="roh20-lr-18",
        topic="Arrangements",
        difficulty="Medium",
        prompt=(
            "In a trade fair 7 cars of different companies - Cadillac, "
            "Ambassador, Fiat, Maruti, Mercedes, Bedford and Fargo are standing "
            "facing to east in the following order: Cadillac is next to right of "
            "Fargo. Fargo is fourth to the right of Fiat. Maruti car is between "
            "Ambassador and Bedford. Fiat which is third to the left of "
            "Ambassador, is at one end.\n\n"
            "Which of the cars are on both the sides of cadillac car?"
        ),
        options=[
            "Ambassador and Maruti",
            "Maruti and Fiat",
            "Fargo and Mercedes",
            "Ambassador and Fargo",
        ],
        answer=2,
        shortcut="Fiat at one end pins everything else.",
        explanation=(
            "Fiat is at one end and is third to the left of Ambassador, so Fiat "
            "is at the extreme left (position 1) and Ambassador at position 4.\n"
            "Fargo is fourth to the right of Fiat: position 5. Cadillac is next "
            "to the right of Fargo: position 6.\n"
            "Maruti sits between Ambassador and Bedford, and the only free places "
            "left are 2, 3 and 7. That puts Maruti at 3 and Bedford at 2, leaving "
            "Mercedes at 7.\n"
            "Cadillac at 6 has Fargo at 5 on its left and Mercedes at 7 on its "
            "right."
        ),
    ),
    dict(
        id="roh20-lr-19",
        topic="Arrangements",
        difficulty="Medium",
        prompt=(
            "In a trade fair 7 cars of different companies - Cadillac, "
            "Ambassador, Fiat, Maruti, Mercedes, Bedford and Fargo are standing "
            "facing to east in the following order: Cadillac is next to right of "
            "Fargo. Fargo is fourth to the right of Fiat. Maruti car is between "
            "Ambassador and Bedford. Fiat which is third to the left of "
            "Ambassador, is at one end.\n\n"
            "Which of the following statement is correct?"
        ),
        options=[
            "Maruti is next left of Ambassador.",
            "Bedford is next left of Fiat.",
            "Bedford is at one end.",
            "Fiat is next second to the right of Maruti.",
        ],
        answer=0,
        shortcut="Use the fixed row from the previous question.",
        explanation=(
            "The row is Fiat, Bedford, Maruti, Ambassador, Fargo, Cadillac, "
            "Mercedes.\n"
            "Maruti is at 3 and Ambassador at 4, so Maruti is immediately left of "
            "Ambassador, which is option 1.\n"
            "Bedford is at 2, not beside Fiat at 1, and not at an end. Fiat is "
            "two places to the left of Maruti, not the right."
        ),
    ),
    dict(
        id="roh20-lr-20",
        topic="Mathematical Operations",
        difficulty="Easy",
        prompt=(
            "If A stands for '+', B stands for '-', C stands for '*', what is the "
            "value of (10C4)(A)(4C4)B6?"
        ),
        options=["60", "50", "56", "46"],
        answer=1,
        shortcut="Substitute the symbols first, then multiply before adding.",
        explanation=(
            "Substituting: (10 × 4) + (4 × 4) − 6.\n"
            "That is 40 + 16 − 6 = 50."
        ),
    ),
]

VA = [
    dict(
        id="roh20-va-01",
        topic="Verbal Analogies",
        difficulty="Medium",
        prompt=(
            "Question consist of two words which have a certain relationship to "
            "each other followed by four pairs of related words, Select the pair "
            "which has the same relationship.\n\n"
            "SEDATIVE : SLEEP"
        ),
        options=["challenging: knowledge", "mnemonic: memory", "vocal : eloquence", "dramatic: story"],
        answer=1,
        shortcut="What does the first thing produce or aid?",
        explanation=(
            "A sedative is something that induces or aids sleep.\n"
            "A mnemonic is something that aids memory, which is the same "
            "relationship: aid → the thing it helps.\n"
            "The other pairs put a describing word beside a noun without that "
            "causal link."
        ),
    ),
    dict(
        id="roh20-va-02",
        topic="Verbal Analogies",
        difficulty="Easy",
        prompt=(
            "Question consist of two words which have a certain relationship to "
            "each other followed by four pairs of related words, select the pair "
            "which has the same relationship.\n\n"
            "JEOPARDY : PERIL"
        ),
        options=["Jealousy : Envy", "Jealousy : Lust", "Jealousy : Secure", "Jealousy : Romance"],
        answer=0,
        shortcut="Both words in the stem mean the same thing.",
        explanation=(
            "Jeopardy and peril are synonyms, both meaning danger.\n"
            "Jealousy and envy are the closest synonym pair among the options; "
            "lust, secure and romance are different ideas or opposites."
        ),
    ),
    dict(
        id="roh20-va-03",
        topic="Vocabulary",
        difficulty="Easy",
        prompt=(
            "A word has been used in sentences in four different ways. Choose the "
            "option corresponding to the sentence in which the usage of the word "
            "is INCORRECT or INAPPROPRIATE.\n\n"
            "Agog"
        ),
        options=[
            "The boys were all agog to see their parents.",
            "She was all agog at the surprise announcement.",
            "The victory set the whole state agog with excitement.",
            "All are correct",
        ],
        answer=3,
        shortcut="'Agog' takes 'for' or 'to'; check each sentence against that.",
        explanation=(
            "'Agog' means eagerly expectant, and is used with 'to' or 'for' "
            "something, or with 'with' excitement.\n"
            "'Agog to see' and 'set the state agog with excitement' are both "
            "standard. 'All agog at' is looser but appears in edited writing and "
            "is not treated as an error here.\n"
            "Since no sentence is clearly wrong, the intended answer is that all "
            "are correct."
        ),
    ),
    dict(
        id="roh20-va-04",
        topic="Vocabulary",
        difficulty="Medium",
        prompt=(
            "A word has been used in sentences in four different ways. Choose the "
            "option corresponding to the sentence in which the usage of the word "
            "is INCORRECT or INAPPROPRIATE.\n\n"
            "Tantamount"
        ),
        options=[
            "To leave a pet home alone is tantamount to cruelty.",
            "Overlooking state norms tantamounts to a crime.",
            "His refusal to answer was tantamount to an admission of guilt.",
            "All are correct",
        ],
        answer=1,
        shortcut="Is the word an adjective or a verb?",
        explanation=(
            "'Tantamount' is an adjective meaning equivalent in effect, as in "
            "'tantamount to cruelty' and 'was tantamount to an admission'.\n"
            "'Tantamounts to a crime' uses it as a verb, which it is not.\n"
            "So the second sentence is the incorrect usage."
        ),
    ),
    dict(
        id="roh20-va-05",
        topic="Grammar",
        difficulty="Easy",
        prompt=(
            "In the question given below two statements are given which are "
            "grammatically correct and meaningful. Connect them by choosing the "
            "word given below the statements in the best possible way without "
            "changing the intended meaning.\n\n"
            "(I) especially in their own languages because it ensures a better "
            "understanding of subjects\n"
            "(II) of the important themes are to ensure that students have ready "
            "access to the right learning material"
        ),
        options=["each", "someone", "some", "one"],
        answer=2,
        shortcut="The second part needs a subject that can precede 'of the themes'.",
        explanation=(
            "The sentence has to read '... some of the important themes are to "
            "ensure ...'.\n"
            "'Each of the themes are' is wrong, since 'each' takes a singular "
            "verb. 'Someone' and 'one' cannot govern 'of the important themes' "
            "with a plural verb.\n"
            "'Some' fits both the sense and the grammar."
        ),
    ),
    dict(
        id="roh20-va-06",
        topic="Grammar",
        difficulty="Easy",
        prompt=(
            "In the question given below two statements are given which are "
            "grammatically correct and meaningful. Connect them by choosing the "
            "word given below the statements in the best possible way without "
            "changing the intended meaning.\n\n"
            "(I) The unemployment rate has dropped sharply this quarter.\n"
            "(II) It may only be temporary."
        ),
        options=["But", "Likewise", "Though", "Still"],
        answer=0,
        shortcut="The two halves pull in opposite directions.",
        explanation=(
            "The first statement reports good news; the second undercuts it by "
            "suggesting it may not last.\n"
            "That is a contrast, which 'But' supplies.\n"
            "'Likewise' agrees, 'Though' would need a subordinate structure, and "
            "'Still' as a connector would ordinarily follow the concession rather "
            "than introduce it."
        ),
    ),
    dict(
        id="roh20-va-07",
        topic="Parajumbles",
        difficulty="Easy",
        prompt=(
            "In the question given below few sentences are given which are "
            "grammatically correct and meaningful. Connect them by the word given "
            "before the statements in the best possible way without changing the "
            "intended meaning.\n\n"
            "\"But\"\n"
            "(I) Doordarshan is also a great window to the global market place. "
            "Goods and services are continuously being sold through Doordarshan's "
            "dream world.\n"
            "(II) All news is elite centered; but Doordarshan telecast is usually "
            "more ethnocentric. Its accent is on people, places and events.\n"
            "(III) With over 1 billion people talking in several languages and a "
            "variety of lifestyles to boot, it is obvious one cannot address all "
            "of them together all the time.\n"
            "(IV) Doordarshan's promotions must go beyond mere reportage of "
            "facts, and capture the story between the lines."
        ),
        options=["I - III", "II - IV", "III - IV", "I - II"],
        answer=1,
        shortcut="Look for a claim that the next sentence qualifies.",
        explanation=(
            "The pair has to hold a contrast. (II) describes what Doordarshan's "
            "telecast does, being ethnocentric and focused on people and events.\n"
            "(IV) then turns it: promotions must go beyond mere reportage and "
            "capture the story between the lines.\n"
            "That is a claim followed by a 'but' qualification, which is the pair "
            "the exam intends."
        ),
    ),
    dict(
        id="roh20-va-08",
        topic="Parajumbles",
        difficulty="Easy",
        prompt=(
            "In the question given below few sentences are given which are "
            "grammatically correct and meaningful. Connect them by the word given "
            "before the statements in the best possible way without changing the "
            "intended meaning.\n\n"
            "\"Because\"\n"
            "(I) It is ironic, not tragic, that minorities in our country have "
            "come to be identified with religion and not with community or "
            "profession.\n"
            "(II) The establishment of many such organizations are testimony to "
            "the growing antagonism to secularism.\n"
            "(III) Secularism today is being taken as a threat to religious "
            "identities, to the existence of religious diversities, though "
            "secularism was never conceived as such.\n"
            "(IV) This is the reason that secularism today has come to mean as "
            "preservation of religious minorities in their traditional modes."
        ),
        options=["II - III", "I - IV", "III - IV", "I - II"],
        answer=2,
        shortcut="'Because' wants a cause and its consequence.",
        explanation=(
            "(III) gives the cause: secularism is now seen as a threat to "
            "religious identities.\n"
            "(IV) gives the consequence that follows from it: which is why "
            "secularism has come to mean preserving religious minorities in their "
            "traditional modes.\n"
            "Read with 'Because', (III) leads into (IV)."
        ),
    ),
    dict(
        id="roh20-va-09",
        topic="Grammar",
        difficulty="Easy",
        prompt=(
            "Kindly choose the appropriate word for connecting the following "
            "sentences.\n\n"
            "(I) The milkman in my neighborhood likes to talk to his customers.\n"
            "(II) He provides them milk in every morning."
        ),
        options=["even if", "in addition", "rightly", "while"],
        answer=3,
        shortcut="Two things happening together want a simultaneity word.",
        explanation=(
            "The two statements describe what the milkman does at the same time: "
            "he talks and he delivers.\n"
            "'While' joins two simultaneous actions cleanly: 'While the milkman "
            "likes to talk to his customers, he provides them milk every "
            "morning.'\n"
            "'Even if' is concessive, 'in addition' is not a connector between "
            "clauses here, and 'rightly' is an adverb of judgement."
        ),
    ),
    dict(
        id="roh20-va-10",
        topic="Grammar",
        difficulty="Easy",
        prompt="Complete the following sentences. Naveen is so lazy that he .......",
        options=[
            "cannot depend on others for getting his work done",
            "cannot delay the schedule of completing the work",
            "can seldom complete his work on time",
            "dislike to postpone the work that he undertakes to do",
        ],
        answer=2,
        shortcut="A lazy person is slow, not punctual.",
        explanation=(
            "The clause 'so lazy that' needs a consequence of laziness.\n"
            "Being unable to finish work on time is exactly that consequence.\n"
            "Depending on others, delaying a schedule and disliking postponement "
            "all point the other way, and two of them are poorly formed as well."
        ),
    ),
    dict(
        id="roh20-va-11",
        topic="Critical Reasoning",
        difficulty="Easy",
        prompt=(
            "\"You are thinking very highly about Prashant but he is not so\" "
            "means"
        ),
        options=[
            "You have a good opinion about Prashant but he is not as good as you think",
            "Prashant is much better, than what you think of him",
            "Your view about Prashant is philosophical, keep it up",
            "Prashant is as good as you think about him",
        ],
        answer=0,
        shortcut="'Not so' contradicts the high opinion.",
        explanation=(
            "To think highly of someone is to have a good opinion of them. Saying "
            "he is 'not so' denies that he deserves it.\n"
            "So the sentence means your opinion is better than the reality, which "
            "is the first option.\n"
            "The second and fourth say the opposite; the third changes the subject."
        ),
    ),
    dict(
        id="roh20-va-12",
        topic="Grammar",
        difficulty="Medium",
        prompt=(
            "Find the erroneous part of the given sentence "
            "The war of Mahabharata (a) / is the full length illustration (b) / "
            "of a righteous war (c) / No error (d)"
        ),
        options=[
            "The war of Mahabharata",
            "is the full length illustration",
            "of a righteous war",
            "No error",
        ],
        answer=0,
        shortcut="Is it the war of Mahabharata or the Mahabharata war?",
        explanation=(
            "'The war of Mahabharata' is not idiomatic English; the epic is named "
            "and the war belongs to it, so it should read 'The Mahabharata war' or "
            "'the war described in the Mahabharata'.\n"
            "The other two parts are well formed.\n"
            "The error is in part (a)."
        ),
    ),
    dict(
        id="roh20-va-13",
        topic="Grammar",
        difficulty="Conceptual",
        prompt=(
            "Find the erroneous part of the given sentence "
            "To perform this experiment (a) / drop little sugar (b) / into a "
            "glass of water (c) / No error (d)"
        ),
        options=[
            "To perform this experiment",
            "drop little sugar",
            "into a glass of water",
            "No error",
        ],
        answer=1,
        shortcut="'Little' and 'a little' mean different amounts.",
        explanation=(
            "'Little sugar' means almost none, which is not the instruction. The "
            "instruction calls for some sugar, so it must be 'a little sugar'.\n"
            "The missing article is the error, and it sits in part (b)."
        ),
    ),
    dict(
        id="roh20-va-14",
        topic="Reading Comprehension",
        difficulty="Easy",
        passage=(
            "One spring, while visiting in the little village among the High "
            "Mountains where her ancestors had dwelt for _____ my Aunt kindled "
            "the callow fancy of my uncle, Howard Carpenter, then an idle, "
            "shiftless boy of twenty-one."
        ),
        prompt=(
            "Which word, if inserted in the blank, makes the most sense in the "
            "context of the passage?"
        ),
        options=["days", "seasons", "infinity", "generations"],
        answer=3,
        shortcut="Ancestors in a place points to a very long time.",
        explanation=(
            "The sentence says her ancestors lived in that village, which is a "
            "line of people rather than a stretch of days.\n"
            "'Generations' fits both the sense of ancestry and the length of time "
            "implied.\n"
            "'Days' and 'seasons' are too short, and 'infinity' cannot follow "
            "'for' with a finite dwelling."
        ),
    ),
    dict(
        id="roh20-va-15",
        topic="Reading Comprehension",
        difficulty="Easy",
        passage=(
            "One spring, while visiting in the little village among the High "
            "Mountains where her ancestors had dwelt for _____ my Aunt kindled "
            "the callow fancy of my uncle, Howard Carpenter, then an idle, "
            "shiftless boy of twenty-one."
        ),
        prompt=(
            "What is the meaning of the word shiftless as it is used in the "
            "passage?"
        ),
        options=["amiable", "ruthless", "lazy", "carefree"],
        answer=2,
        shortcut="It is paired with 'idle'.",
        explanation=(
            "'Shiftless' describes a person who cannot or will not look after "
            "themselves, who makes no effort.\n"
            "Placed beside 'idle' in the sentence, it means lazy.\n"
            "'Carefree' is too positive and 'ruthless' and 'amiable' are "
            "different qualities altogether."
        ),
    ),
    dict(
        id="roh20-va-16",
        topic="Reading Comprehension",
        difficulty="Easy",
        passage=(
            "Mahatma Gandhi believed that industrialisation was no answer to the "
            "problems that plague the mass of India's poor and that villagers "
            "should be taught to be self-sufficient in food, weave their own "
            "cloth from cotton and eschew the glittering prizes that the 20th "
            "century so temptingly offers. Such an idyllic and rural paradise did "
            "not appear to those who inherited the reins of political power."
        ),
        prompt=(
            "The meaning of 'glittering prizes that the 20th century so "
            "temptingly offers' is"
        ),
        options=[
            "pursuit of a commercialised material culture",
            "replacement of rural by urban interests",
            "complete removal of poverty",
            "absence of violence and corruption",
        ],
        answer=0,
        shortcut="The phrase is what Gandhi asked villagers to give up.",
        explanation=(
            "Gandhi sets self-sufficiency in food and home-woven cloth against "
            "these prizes, so the prizes are the opposite of a simple rural "
            "life.\n"
            "That is the pull of a commercialised, material culture, which is the "
            "first option.\n"
            "Removing poverty and ending violence are things Gandhi wanted, not "
            "things he asked people to eschew."
        ),
    ),
    dict(
        id="roh20-va-17",
        topic="Reading Comprehension",
        difficulty="Easy",
        passage=(
            "Mahatma Gandhi believed that industrialisation was no answer to the "
            "problems that plague the mass of India's poor and that villagers "
            "should be taught to be self-sufficient in food, weave their own "
            "cloth from cotton and eschew the glittering prizes that the 20th "
            "century so temptingly offers. Such an idyllic and rural paradise did "
            "not appear to those who inherited the reins of political power."
        ),
        prompt="The basis of 'an idyllic and rural paradise' is",
        options=[
            "rapid industrialisation of villages",
            "self-sufficiency in food clothes and simplicity of the lifestyle",
            "bringing to the villages the glittering prizes of the 20th century",
            "supporting those holdings powerful political positions",
        ],
        answer=1,
        shortcut="The paradise is whatever the previous sentence described.",
        explanation=(
            "The sentence before names exactly what the paradise consists of: "
            "villagers self-sufficient in food, weaving their own cloth, and "
            "turning away from the century's prizes.\n"
            "That is self-sufficiency and a simple life, the second option.\n"
            "Industrialisation is what Gandhi rejected, so the first option "
            "inverts the passage."
        ),
    ),
    dict(
        id="roh20-va-18",
        topic="Vocabulary",
        difficulty="Easy",
        prompt=(
            "In questions given below, out of the four alternatives, choose the "
            "one which can best substitute the given sentence.\n\n"
            "Someone who is willing to take risks or to do something shocking"
        ),
        options=["Bodacious", "Risk-taker", "Audacious", "Bold"],
        answer=2,
        shortcut="The one-word substitution should be a single adjective.",
        explanation=(
            "'Audacious' means willing to take bold risks, often shockingly so, "
            "which matches the description exactly.\n"
            "'Risk-taker' is a description rather than a one-word substitution, "
            "and 'bold' and 'bodacious' are looser fits.\n"
            "The option that carries the full sense is 'audacious'."
        ),
    ),
    dict(
        id="roh20-va-19",
        topic="Vocabulary",
        difficulty="Easy",
        prompt=(
            "In questions given below, out of the four alternatives, choose the "
            "one which can best substitute the given sentence.\n\n"
            "To use special chemicals, smoke or gas to destroy the harmful "
            "insects or bacteria in a place"
        ),
        options=["Spray", "Fumigate", "Decontaminate", "All of the above"],
        answer=1,
        shortcut="Which word names the smoke-and-gas method specifically?",
        explanation=(
            "'Fumigate' means exactly this: to disinfect a space by releasing "
            "chemical smoke or gas.\n"
            "'Spray' is one method but not the general act, and 'decontaminate' "
            "is wider and does not require insects.\n"
            "The precise substitution is 'fumigate'."
        ),
    ),
    dict(
        id="roh20-va-20",
        topic="Vocabulary",
        difficulty="Medium",
        prompt=(
            "In questions given below, out of the four alternatives, choose the "
            "one which can best substitute the given sentence.\n\n"
            "It's a state in which a person has apprehensions all the time about "
            "their well-being and considers that they are ill."
        ),
        options=["Hypoallergenic", "Hypochondriac", "Hypochondria", "All of the above"],
        answer=2,
        shortcut="The sentence describes a condition, not a person.",
        explanation=(
            "The sentence defines a state, a condition of anxious belief in one's "
            "own illness, and that condition is 'hypochondria'.\n"
            "A 'hypochondriac' is the person who has the condition, so it does not "
            "substitute for the state itself.\n"
            "'Hypoallergenic' is unrelated."
        ),
    ),
]

# A Rohtak paper has no short answers and no para-jumbles; every section is MCQ.
ITEMS = {"qa": QA, "lr": LR, "varc": VA}
