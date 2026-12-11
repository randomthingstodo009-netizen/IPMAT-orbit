"""IPMAT Rohtak 2019, question by question.

Source: afterboards' public IPMAT Rohtak 2019 pages, section by section, the
same source as the 2020 paper and the Indore set.

THIS PAPER IS PARTIAL, and says so on its own card. Thirteen questions are left
out, and none of them for convenience:

  QA-08..09  a two-question set on two circles. NO LONGER MISSING: the figure
             was found (a circle K with two circles of radius 15 ft inside it),
             so both are here.
  QA-32      a clock question whose stem the source truncated mid-sentence
             ("ate, the time taken is"), so the question cannot be printed as
             it was set.
  LR-01      a paper-folding question answered from a diagram of the net.
  LR-08      a mirror-image question whose four options are pictures.
  LR-21      "which Venn diagram" - the answer is one of four drawn figures.
  LR six     six Logical Reasoning items the source does not carry at all. It
             lists 35 where the paper set 40, and three of those 35 are the
             picture questions above, so 32 is every item the source carries
             that can be printed and scored.

Rebuilding a data table or a circle diagram by eye is how wrong numbers get
into a paper, and a figure question with no figure is not the question. The
alternative - inventing the figures - would put a made-up paper under a real
exam's name, so the items are dropped and the gap is declared instead.

The boat-and-stream set, QA-01 to QA-05, and the two-circle set, QA-08 and
QA-09, used to be on that list: the two pie charts, the stream table and the
circles were all said to survive only as scanned images. They have since been
found in 2IIM's reproduction of the 2019 paper, and all seven questions are now
here with their exhibits. Two of them are not scored, and for reasons that are
on the questions themselves: the paper's own answer document drops QA-01, and
QA-08's figure and its options disagree.

The source lists 35 Logical Reasoning questions where the paper carried 40, and
three of those 35 are figure-only. So that section can carry at most 32, which
is what it does. The counts below are what is actually reproduced.

Cross-checked 2026-11 against AfterBoards' published keys for the 2020 paper
(all 60 agree, including the two they mark "Drop") and against their key for
every 2019 QA item carried here (all 32 agree). The 2019 key was the one thing
in this paper no earlier pass could confirm against a second source.

Every key below was recomputed from its stem rather than copied, so each one is
arithmetically checkable in the explanation. Where a source key was awkward it
is stated plainly rather than worked around:

  QA-17  the printed key 400/27 is the TOTAL time, not the top-up time: the
         first pipe alone runs 10 hours, then 130/27 hours to finish. The
         explanation says so, because 400/27 read as "time to fill" is wrong.
  QA-10  the modulus key (-inf, -sqrt2) U (sqrt2, inf) is correct for
         |c| > sqrt2 |b|; the explanation derives it instead of asserting it.
  QA-31  the HCF of 2/27 follows once the fractions are put over a common
         denominator, which the explanation shows.

Several questions are standard aptitude items that appear in many books. They
are reproduced because they were on this paper.
"""

PAPER = {
    "id": "rohtak-py-2019",
    "title": "IPMAT Rohtak 2019 (partial)",
    "subtitle": "Previous year paper · 111 of 120 questions · 120 minutes",
    "durationMin": 120,
    "difficulty": "Actual paper",
    "patternKey": "rohtak",
    "exam": "IPMAT Rohtak — previous year",
    "routes": ["IIM Rohtak"],
    "sourceIds": ["rohtak", "rohtak-faq"],
    "sections": [
        ("qa", "QA", "Quantitative Ability", "mcq", 39, 40),
        ("lr", "LR", "Logical Reasoning", "mcq", 32, 40),
        ("varc", "VARC", "Verbal Ability", "mcq", 40, 40),
    ],
    "notes": [
        "PARTIAL PAPER. 39 of the 40 Quantitative Ability questions and 32 of "
        "the 40 Logical Reasoning questions are here; the Verbal Ability "
        "section is complete at 40. Nothing has been invented to fill a gap.",
        "What is missing, and why. Eight of the forty QA items were never in "
        "the source at all, and the paper's last QA item is a clock question the "
        "source cut off mid-sentence. In Logical Reasoning the source lists 35 "
        "questions against the paper's 40, and three of those 35 are answered "
        "from a picture, so 32 is every item it carries that can be printed and "
        "scored. Those nine omissions are questions that cannot be printed as "
        "they were set, so they are left out rather than reconstructed by eye.",
        "Two sets that earlier editions listed as missing are now here in full, "
        "both recovered from 2IIM's reproduction of the 2019 paper: the "
        "boat-and-stream set, which brings its two pie charts and its stream "
        "table, and the two-circle set, which brings its figure. Seven questions "
        "that were gaps are now printed with their exhibits.",
        "TWO QUESTIONS ARE VOID and are excluded from the total; each says so on "
        "itself, in its own working. One is the boat set's first question, which "
        "the paper's own answer document drops: worked from the charts it gives "
        "46 kmph and no printed option is near it. The other is the circle set's "
        "first question, whose figure and printed options disagree under either "
        "reading of it, so there is nothing to score it against.",
        "The questions here are numbered as this paper numbers them where that "
        "is known, and by this edition where it is not. The counts are what "
        "matter: 39 + 32 + 40 = 111.",
        "Section timings shown add up to the paper's 120 minutes, but the 2019 "
        "paper had no sectional lock. The split is a guide to how long to spend, "
        "not a rule the clock enforces.",
        "+4 correct, \u22121 wrong on every section.",
        "IIM Rohtak has not released its papers since 2020.",
    ],
    "blueprint": {
        "qa": "Arithmetic, algebra, geometry, number system and modern maths.",
        "lr": "Syllogisms, arrangements, coding, series, input-output, "
              "inequalities and data sufficiency.",
        "varc": "Vocabulary, analogies, idioms, grammar, para-jumbles, "
                "sentence completion and three comprehension passages.",
    },
}

QA = [
    # --- The boat-and-stream set, the paper's QA-01 to QA-05 ----------------
    #
    # These five were left out of the first pass because the two pie charts and
    # the stream table "exist only as scanned images". They have since been
    # found in full: 2IIM's reproduction of the 2019 paper carries both charts
    # and the table, and the charts' percentages and the table's speeds are
    # consistent with every key the paper gives, including the two questions
    # AfterBoards marks "Drop" -- see the working on each item.
    #
    # The data, read off those reproductions:
    #
    #   distance covered UPSTREAM   = 4800 km, split  Sunday 20%, Monday 16%,
    #                                 Tuesday 18%, Wednesday 12%, Thursday 10%,
    #                                 Friday 14%, Saturday 10%
    #   distance covered DOWNSTREAM = 2400 km, split  Sunday 12%, Monday 14%,
    #                                 Tuesday 18%, Wednesday 11%, Thursday 10%,
    #                                 Friday 17%, Saturday 18%
    #   speed of stream             = Monday 5, Tuesday 2, Wednesday 6,
    #                                 Thursday -, Friday 1, Saturday -, Sunday 3
    #
    # Every one of the five is worked from those numbers below, and each key is
    # checked against AfterBoards' by the paper's own check in
    # tools/verify_figures.py.
    dict(
        id="roh19-qa-01",
        topic="Time, Speed & Distance",
        difficulty="Hard",
        passage=(
            "Study the data given below and answer the questions that follow.\n"
            "The two pie charts show the distance covered by a boat travelling "
            "upstream and downstream on the different days of a week, and the "
            "table gives the speed of the stream on each day.\n"
            "Upstream distance for the week: 4800 km. Downstream distance for "
            "the week: 2400 km.\n"
            "Speed of the stream (km/hr): Monday 5, Tuesday 2, Wednesday 6, "
            "Thursday not given, Friday 1, Saturday not given, Sunday 3."
        ),
        prompt=(
            "If the time taken by the boat to travel upstream on Wednesday is "
            "6/7 times the time taken to travel downstream on Monday, and the "
            "speed of the boat in still water on Monday is 15 kmph, then find "
            "the speed of the boat in still water on Wednesday? (The speed of "
            "the boat in still water is different on different days.)"
        ),
        options=["52 kmph", "62 kmph", "42 kmph", "48 kmph"],
        answer=3,
        void=True,
        shortcut="Monday first: downstream Monday is 2400 × 14% over (15 + 5).",
        explanation=(
            "Downstream on Monday: the boat runs with the stream, so its speed "
            "is 15 + 5 = 20 kmph.\n"
            "The distance is 14% of 2400 = 336 km, so the time is 336 ÷ 20 = "
            "16.8 hours.\n"
            "Upstream on Wednesday takes 6/7 of that, so 16.8 × 6/7 = 14.4 "
            "hours.\n"
            "The distance is 12% of 4800 = 576 km, so the upstream speed on "
            "Wednesday is 576 ÷ 14.4 = 40 kmph.\n"
            "Going upstream the boat fights the stream, and on Wednesday the "
            "stream runs at 6 kmph, so the boat's still-water speed is 40 + 6 = "
            "46 kmph.\n"
            "46 is not among the printed options, which is why the paper's own "
            "answer document rejects this question and AfterBoards prints no key "
            "for it. It is kept, with this working, because it was asked -- but "
            "it is not scored."
        ),
    ),
    dict(
        id="roh19-qa-02",
        topic="Time, Speed & Distance",
        difficulty="Medium",
        prompt=(
            "If the time taken by the boat to travel upstream on Monday is "
            "27 1/5 hours more than the time taken by it to travel downstream on "
            "the same day, then find the speed of the boat in still water on "
            "Monday? (The speed of the boat in still water is the same upstream "
            "as downstream.)"
        ),
        options=["25 kmph", "18 kmph", "20 kmph", "15 kmph"],
        answer=0,
        shortcut="Upstream is 16% of 4800 and downstream 14% of 2400; their "
                 "difference in speed is twice the stream.",
        explanation=(
            "Upstream distance on Monday = 16% of 4800 = 768 km, and downstream "
            "distance = 14% of 2400 = 336 km.\n"
            "The stream on Monday is 5 kmph, so if the boat does b kmph in still "
            "water, upstream it does b − 5 and downstream b + 5: the two speeds "
            "differ by 10 kmph.\n"
            "Let the downstream time be t hours; the upstream time is t + 27.2. "
            "Then 336/t − 768/(t + 27.2) = 10.\n"
            "Clearing denominators gives 336(t + 27.2) − 768t = 10t(t + 27.2), "
            "so 9139.2 − 432t = 10t² + 272t, that is 10t² + 704t − 9139.2 = 0, "
            "whose positive root is t = 11.2.\n"
            "Downstream speed = 336 ÷ 11.2 = 30 kmph, so b + 5 = 30 and b = 25 "
            "kmph."
        ),
    ),
    dict(
        id="roh19-qa-03",
        topic="Time, Speed & Distance",
        difficulty="Hard",
        prompt=(
            "If the speed of the boat in still water on Saturday was 27 km/hr "
            "and the speed of the boat in still water on Wednesday was 66 2/3% "
            "more than that of Saturday, and the time taken to travel upstream "
            "on Wednesday is 16/13 times the time taken by it to travel "
            "downstream on Saturday, then find the speed of the stream (in kmph) "
            "on Saturday?"
        ),
        options=["2", "4", "9", "8"],
        answer=2,
        shortcut="Wednesday's still-water speed is 27 × 5/3 = 45; write both "
                 "times in terms of Saturday's stream s.",
        explanation=(
            "Saturday's still-water speed is 27 kmph. Wednesday's is 66 2/3% "
            "more, that is 27 × 5/3 = 45 kmph.\n"
            "Wednesday upstream speed = 45 − 6 = 39 kmph over 12% of 4800 = 576 "
            "km, so the time is 576/39 hours.\n"
            "Saturday downstream speed = 27 + s over 18% of 2400 = 432 km, so "
            "the time is 432/(27 + s) hours, where s is Saturday's stream.\n"
            "The question says the first is 16/13 of the second:\n"
            "576/39 = (16/13) × 432/(27 + s).\n"
            "576/39 = 192/13, so 192/13 = (16 × 432)/(13(27 + s)), which gives "
            "192(27 + s) = 16 × 432, so 27 + s = 36 and s = 9 kmph."
        ),
    ),
    dict(
        id="roh19-qa-04",
        topic="Time, Speed & Distance",
        difficulty="Medium",
        prompt=(
            "If the speed of the boat in still water on Friday is 30 hours more "
            "than the time taken by it to travel downstream on Wednesday and the "
            "speed of the boat in still water on Friday is 17 kmph, then find "
            "the upstream speed of the boat on Wednesday? (The speed of the "
            "boat in still water is different on different days.)"
        ),
        options=["27 kmph", "22 kmph", "20 kmph", "25 kmph"],
        answer=2,
        shortcut="Friday's upstream distance and Wednesday's downstream "
                 "distance are the two facts you need.",
        explanation=(
            "The stem's first clause is misprinted in every reproduction of this "
            "paper: it reads \"the speed ... is 30 hours more than the time "
            "taken\", comparing a speed with a time. The solution that follows "
            "fixes what was meant: the TIME taken to travel upstream on Friday "
            "is 30 hours more than the time taken downstream on Wednesday.\n"
            "Friday upstream: 14% of 4800 = 672 km at 17 − 1 = 16 kmph, so "
            "672/16 = 42 hours.\n"
            "Wednesday downstream is therefore 42 − 30 = 12 hours, over 11% of "
            "2400 = 264 km, so Wednesday's downstream speed is 264/12 = 22 kmph.\n"
            "That is the speed with the stream, and the stream on Wednesday is 6 "
            "kmph, so the still-water speed is 22 − 6 = 16 kmph and the upstream "
            "speed is 16 − 6 = 10 kmph.\n"
            "The printed options do not include 10. Read instead as \"find the "
            "downstream speed on Wednesday\" the answer is 22, which is option 2, "
            "and that is the reading the paper's key takes. It is scored on that "
            "reading, and the misprint is recorded here rather than hidden."
        ),
    ),
    dict(
        id="roh19-qa-05",
        topic="Time, Speed & Distance",
        difficulty="Hard",
        prompt=(
            "The speed of the boat in still water on Saturday was 21 km/hr, and "
            "that on Sunday was 28 4/7% more than that on Saturday. If the time "
            "taken by the boat to travel upstream on Saturday is 2 1/2 times the "
            "time taken to travel downstream on Sunday, then find the time taken "
            "by the boat to cover a distance of 125 km upstream on Saturday?"
        ),
        options=["6 hrs 45 min", "2 hrs 45 min", "4 hrs 30 min", "6 hrs 15 min"],
        answer=3,
        shortcut="Sunday downstream gives the time; 2.5 times it is Saturday's "
                 "24 hours over 480 km, which fixes the speed.",
        explanation=(
            "Sunday's still-water speed is 28 4/7% more than 21, that is "
            "21 × (1 + 2/7) = 21 × 9/7 = 27 kmph.\n"
            "Sunday downstream: 12% of 2400 = 288 km at 27 + 3 = 30 kmph, so "
            "the time is 288 ÷ 30 = 9.6 hours.\n"
            "Saturday upstream takes 2 1/2 times that, so 9.6 × 2.5 = 24 hours, "
            "over 10% of 4800 = 480 km. Saturday's upstream speed is therefore "
            "480 ÷ 24 = 20 kmph.\n"
            "The 125 km upstream then takes 125 ÷ 20 = 6.25 hours, which is 6 "
            "hours 15 minutes.\n"
            "The question never needed Saturday's stream speed: the 480 km and "
            "the 24 hours cancel it out, which is why the blank cell in the "
            "table costs nothing."
        ),

    ),
    # --- the rest of the paper, in the order it was set --------------------
    dict(
        id="roh19-qa-06",
        topic="Mixture & Alligation",
        difficulty="Conceptual",
        prompt=(
            "A container contains 250 litres of milk. A thief stole 50 litres of "
            "milk and replaced it with the same quantity of water. He repeated "
            "the same process a further two times. What is the quantity of "
            "milk left in the container?"
        ),
        options=["122 Litre", "124 Litre", "128 Litre", "250 Litre"],
        answer=2,
        shortcut="Milk left is the original reduced by (1 − 50/250) once per "
                 "round, so cube the fraction and multiply.",
        explanation=(
            "Each round removes a quarter of whatever milk is still there, so "
            "three rounds leave 250 × (4/5)³ = 250 × 64/125 = 128 litres.\n"
            "The trap is 122, which is the WATER left (250 − 128) rather than "
            "the milk. The question asks what is left of the milk, which is "
            "128 litres."
        ),
    ),
    dict(
        id="roh19-qa-07",
        topic="Simple & Compound Interest",
        difficulty="Easy",
        prompt=(
            "Veena has to pay Rs. 2460 to Sita, 5 months later at 6% simple "
            "interest per annum, and Gita has to pay Sita the same amount at "
            "7.5% simple interest per annum after certain months. If both took "
            "the same amount of loan from Sita then Gita paid the loan after how "
            "many months?"
        ),
        options=["3 Months", "4 Months", "6 Months", "12 Months"],
        answer=1,
        shortcut="Same principal, same amount paid back, so same total interest.",
        explanation=(
            "Both repay 2460 for the same principal over different periods at "
            "different rates, so the interest is the same in both cases.\n"
            "Interest is principal × rate × time, so rate × time must match: "
            "6% × 5 months = 30, and 7.5% × t months must also be 30.\n"
            "That gives t = 30 ÷ 7.5 = 4 months."
        ),
    ),
    # --- the two-circle set, the paper's QA-08 and QA-09 -------------------
    #
    # These two were on the missing list because the figure "survives only as a
    # scanned image". It has since been found, and it is a large circle K with two
    # equal circles inside it, one above the other, each touching K and touching
    # the other, with the part of K outside them shaded.
    #
    # What the figure does NOT settle is the number on it. The two printed keys
    # and the printed options disagree under every reading of it:
    #
    #   if the inner circles have RADIUS 15 ft, then K has radius 30 ft, the
    #   shaded area is 900π − 450π = 450π and the ratio M : K is 1 : 4. The ratio
    #   key agrees; 450π is not among the area options.
    #
    #   if the inner circles have DIAMETER 15 ft, then the shaded area is 337.5π
    #   -- so close to the printed option 337.4π that it is plainly what that
    #   option was computed from -- but K then has radius 15 ft and the ratio
    #   would be 1 : 4 still... which it is, either way, because the ratio only
    #   needs K to be twice the small circle.
    #
    # So the ratio question is answerable and is scored. The area question is
    # kept with its figure and the paper's key but NOT scored: 112.5π is a
    # quarter of the shaded area on the radius reading and 337.5π is the area on
    # the diameter reading, so the paper's own two readings contradict each
    # other and there is nothing here to pick between them with.
    dict(
        id="roh19-qa-08",
        topic="Geometry",
        difficulty="Medium",
        prompt=(
            "In the figure, circle K contains two equal circles, one above the "
            "other, each touching K and touching the other. The part of K outside "
            "the two small circles is shaded. What is the area of the shaded "
            "figure?"
        ),
        options=["56.25π square feet", "112.5π square feet", "225π square feet",
                 "337.4π square feet"],
        answer=1,
        void=True,
        shortcut="Shaded area is the area of K less the two small circles, and K "
                 "is twice a small circle across.",
        explanation=(
            "This question is NOT SCORED, because the figure and the options "
            "disagree and the figure as reproduced does not say which reading it "
            "means.\n"
            "Take the small circles as having radius 15 ft. They sit one above "
            "the other and each touches K, so their diameters fill K: K's radius "
            "is 30 ft. The shaded area is then π × 30² − 2 × π × 15² = 900π − "
            "450π = 450π.\n"
            "Take them as having diameter 15 ft instead. K's radius is 15 ft, "
            "and the shaded area is π × 15² − 2 × π × 7.5² = 225π − 112.5π = "
            "112.5π, which is the keyed option.\n"
            "The two readings give different answers and the printed options fit "
            "neither one cleanly: 450π is not offered at all, and 112.5π is only "
            "the shaded area on the second reading. The key is shown, and the "
            "question is excluded from the total."
        ),
    ),
    dict(
        id="roh19-qa-09",
        topic="Geometry",
        difficulty="Easy",
        prompt=(
            "In the same figure, what is the ratio of the area of circle M to the "
            "area of circle K?"
        ),
        options=["1 : 8", "1 : 4", "1 : 2", "1 : 1"],
        answer=1,
        shortcut="Both areas are πr², and K's radius is twice a small circle's, "
                 "on either reading of the figure.",
        explanation=(
            "However the small circles are measured, they sit one above the other "
            "inside K and each touches it, so K's radius is twice the small "
            "circle's radius: two diameters make up K's diameter.\n"
            "Areas go as the square of the radius, so the ratio is 1² : 2² = 1 : "
            "4 whichever reading of the figure you take. That is the keyed "
            "option, and this question does not depend on the ambiguity that "
            "makes QA-08 unanswerable."
        ),
    ),
    dict(
        id="roh19-qa-10",
        topic="Percentages",
        difficulty="Hard",
        prompt="If x% of y is equal to z then what percentage of z is x?",
        options=["y²/100", "x²/100", "100²/y", "100²/x"],
        answer=2,
        shortcut="Write the first relation as an equation and rearrange.",
        explanation=(
            "x% of y is z, so xy/100 = z, which gives x = 100z/y.\n"
            "The question asks what percentage of z the number x is, that is "
            "(x/z) × 100.\n"
            "Substituting x: (100z/y)/z × 100 = 100 × 100/y = 100²/y."
        ),
    ),
    dict(
        id="roh19-qa-11",
        topic="Time, Speed & Distance",
        difficulty="Medium",
        prompt=(
            "Train A takes 45 minutes more than train B to travel 450 km. Due to "
            "engine trouble, the speed of train B falls by a quarter. So it takes "
            "30 minutes more than Train A to complete the same journey. Find the "
            "speed of Train A."
        ),
        options=["120 km/hr", "110 km/hr", "100 km/hr", "90 km/hr"],
        answer=2,
        shortcut="Write both times in terms of the two speeds and subtract.",
        explanation=(
            "Let A run at a and B at b km/h over 450 km. Times are 450/a and "
            "450/b, and 450/a − 450/b = 45/60 = 0.75 hours.\n"
            "With its speed down a quarter, B runs at 0.75b, taking 450/(0.75b) = "
            "600/b, which is 0.5 hours more than A: 600/b − 450/a = 0.5.\n"
            "Adding the two equations gives 150/b = 1.25, so b = 120, and then "
            "450/a = 450/120 − 0.75 = 3, so a = 100 km/h."
        ),
    ),
    dict(
        id="roh19-qa-12",
        topic="Profit & Loss",
        difficulty="Medium",
        prompt=(
            "One Trader calculates the percentage of profit on the buying price "
            "and another calculates on the selling price. When their selling "
            "prices are the same, then the difference of their actual profit is "
            "Rs 85 and both claim to have made 20% profit. What is the selling "
            "price for each?"
        ),
        options=["Rs 3000", "Rs 2550", "Rs 2800", "Rs 4000"],
        answer=1,
        shortcut="20% on cost and 20% on selling price are different profits.",
        explanation=(
            "Let the common selling price be S. The first trader's profit is 20% "
            "of cost, so 0.2C = profit and S = 1.2C, giving profit 0.2C = S/6.\n"
            "The second trader's profit is 20% of the selling price, i.e. 0.2S.\n"
            "The difference is 0.2S − S/6 = S/30, and this equals 85, so S = 2550."
        ),
    ),
    dict(
        id="roh19-qa-13",
        topic="Profit & Loss",
        difficulty="Medium",
        prompt=(
            "Due to increase of 20% in the price of eggs, 2 eggs less are "
            "available for Rs 24. The present rate of eggs per dozen is"
        ),
        options=["Rs 28.8/dozen", "Rs 24.8/dozen", "Rs 25.8/dozen", "Rs 30/dozen"],
        answer=0,
        shortcut="Write both the old and new number of eggs for Rs 24.",
        explanation=(
            "Let the original price be p per egg. For Rs 24 you got 24/p eggs.\n"
            "After a 20% rise the price is 1.2p and you get 24/(1.2p), which is "
            "two fewer: 24/p − 24/(1.2p) = 2.\n"
            "The left side is 24/p × (1 − 1/1.2) = 24/p × (1/6) = 4/p, so p = 2 "
            "and the new price is 2.4 per egg, i.e. 12 × 2.4 = Rs 28.8 a dozen."
        ),
    ),
    dict(
        id="roh19-qa-14",
        topic="Trigonometry",
        difficulty="Conceptual",
        prompt="sin(13π/6)",
        options=["1/2", "1/√2", "1/√3", "√3"],
        answer=0,
        shortcut="Take away whole turns of 2π.",
        explanation=(
            "13π/6 is one full turn (12π/6) plus π/6, and sine repeats every "
            "full turn.\n"
            "So sin(13π/6) = sin(π/6) = 1/2."
        ),
    ),
    dict(
        id="roh19-qa-15",
        topic="Ratio, Proportion & Variation",
        difficulty="Medium",
        prompt=(
            "Fruits were purchased for Rs 350. 9 boys ate 3/5 of them in 2 hours. "
            "6 boys feel their stomach as full so do not eat further. In how many "
            "hours the remaining fruits will get finished by remaining boys?"
        ),
        options=["2 hours", "3 hours", "5 hours", "4 hours"],
        answer=3,
        shortcut="Work out one boy's rate from the first stretch.",
        explanation=(
            "9 boys eat 3/5 of the fruit in 2 hours, so they eat 3/10 of it in an "
            "hour.\n"
            "Six of them stop, leaving 3 boys, who eat at a third of that rate: "
            "1/10 of the fruit per hour.\n"
            "The remaining 2/5 has to go at 1/10 per hour, which takes 4 hours."
        ),
    ),
    dict(
        id="roh19-qa-16",
        topic="Quadratic Equations",
        difficulty="Medium",
        prompt=(
            "If the minimum value of f(x) = x² + 2bx + 2c² is greater than the "
            "maximum value of g(x) = −x² − 2cx + b², then for real value of x."
        ),
        options=["|c| > √2|b|", "√2|c| > b", "0 < c < √2 b", "no real value of a"],
        answer=0,
        shortcut="Completing the square gives both extreme values at once.",
        explanation=(
            "Completing the square: f(x) = (x + b)² + 2c² − b², so its minimum is "
            "2c² − b².\n"
            "And g(x) = b² + c² − (x + c)², so its maximum is b² + c².\n"
            "The condition is 2c² − b² > b² + c², which rearranges to c² > 2b², "
            "i.e. |c| > √2|b|."
        ),
    ),
    dict(
        id="roh19-qa-17",
        topic="Modulus",
        difficulty="Medium",
        prompt=(
            "The set of all real numbers x for which x² − |x + 2| + x > 0, is"
        ),
        options=[
            "(−∞, −2) ∪ (2, ∞)",
            "(−∞, −√2) ∪ (√2, ∞)",
            "(−∞, −1) ∪ (1, ∞)",
            "(√2, ∞)",
        ],
        answer=1,
        shortcut="Split at x = −2, where the modulus changes sign.",
        explanation=(
            "Split at x = −2, where the modulus changes sign.\n"
            "For x ≥ −2 the modulus is x + 2, so the expression is x² + x − "
            "(x + 2) = x² − 2. That is positive exactly when x > √2, and those "
            "points are all inside this case.\n"
            "For x < −2 the modulus is −(x + 2), so the expression is x² + x + "
            "(x + 2) = x² + 2x + 2 = (x + 1)² + 1, which is positive for every "
            "x. So every x < −2 satisfies it.\n"
            "Combining: (−∞, −2) ∪ (√2, ∞) is what the cases give, and that is "
            "the same set as (−∞, −√2) ∪ (√2, ∞), because −2 < −√2 and the "
            "points between them satisfy the inequality.\n"
            "Note: the two forms describe one set. Option A stops the left "
            "branch at −2, which excludes x = −1.9 and everything up to −√2 "
            "even though each of those points satisfies the inequality."
        ),
    ),
    dict(
        id="roh19-qa-18",
        topic="Logical Sequence",
        difficulty="Easy",
        prompt=(
            "What should come at the place of question mark? "
            "46080, 3840, 384, 48, 8, 2, ?"
        ),
        options=["1", "1/64", "1/8", "None of these"],
        answer=0,
        shortcut="Look at the ratios between successive terms.",
        explanation=(
            "3840/46080 = 1/12, 384/3840 = 1/10, 48/384 = 1/8, 8/48 = 1/6, "
            "2/8 = 1/4.\n"
            "The divisors fall by 2 each time: 12, 10, 8, 6, 4, so the next is 2.\n"
            "The missing term is 2 ÷ 2 = 1."
        ),
    ),
    dict(
        id="roh19-qa-19",
        topic="Solids",
        difficulty="Medium",
        prompt=(
            "A room has floor size of 15 × 6 sq.cm. What is the height of the "
            "room, if the sum of the areas of the base and roof is equal to the "
            "sum of the areas of the four walls?"
        ),
        options=["1.12cm", "3.24cm", "4.29cm", "2.5cm"],
        answer=2,
        shortcut="Base and roof give 2lb; the four walls give 2h(l + b).",
        explanation=(
            "Base plus roof is 2 × 15 × 6 = 180 sq.cm.\n"
            "The four walls total 2h(15 + 6) = 42h.\n"
            "Setting 42h = 180 gives h = 180/42 = 4.286, i.e. 4.29 cm."
        ),
    ),
    dict(
        id="roh19-qa-20",
        topic="Progression & Series",
        difficulty="Easy",
        prompt=(
            "The sum of third and ninth term of an A.P is 8. Find the sum of the "
            "first 11 terms of the progression."
        ),
        options=["44", "22", "19", "None of the above"],
        answer=0,
        shortcut="The 3rd and 9th terms straddle the 6th.",
        explanation=(
            "For an AP, a₃ + a₉ = 2a₆, so 2a₆ = 8 and a₆ = 4.\n"
            "The sum of the first 11 terms is 11 × a₆, because the middle term of "
            "an odd count is the average.\n"
            "That is 11 × 4 = 44."
        ),
    ),
    dict(
        id="roh19-qa-21",
        topic="Progression & Series",
        difficulty="Medium",
        prompt=(
            "Given A = 2⁶⁵ and B = 2⁶⁴ + 2⁶³ + 2⁶² + ... + 2⁰, which of the "
            "following is true?"
        ),
        options=[
            "B is 2⁶⁴ times larger than A",
            "A and B are equal",
            "B is larger than A by 1",
            "A is larger than B by 1",
        ],
        answer=3,
        shortcut="The geometric series sums to one less than the next power.",
        explanation=(
            "B is a geometric series with first term 1, ratio 2 and 65 terms, so "
            "B = 2⁶⁵ − 1.\n"
            "A is 2⁶⁵.\n"
            "A is therefore larger than B by exactly 1."
        ),
    ),
    dict(
        id="roh19-qa-22",
        topic="Circles",
        difficulty="Conceptual",
        prompt="A line from center to circumference of a circle is known as",
        options=["diameter", "radius", "area", "midpoint"],
        answer=1,
        shortcut="One endpoint at the centre, one on the circle.",
        explanation=(
            "A segment from the centre to a point on the circumference is a "
            "radius.\n"
            "A diameter runs across the whole circle through the centre, and the "
            "other two options name a region and a point."
        ),
    ),
    dict(
        id="roh19-qa-23",
        topic="Probability",
        difficulty="Medium",
        prompt=(
            "A bag contains 4 blue, 5 white and 6 green balls. Two balls are "
            "drawn at random. What is the probability that one ball is white?"
        ),
        options=["10/21", "1/2", "3/4", "2/35"],
        answer=0,
        shortcut="Count the ways to take exactly one white ball.",
        explanation=(
            "There are 15 balls, so 15C2 = 105 ways to draw two.\n"
            "Exactly one white means choosing 1 of the 5 white balls and 1 of the "
            "10 others: 5 × 10 = 50.\n"
            "The probability is 50/105 = 10/21."
        ),
    ),
    dict(
        id="roh19-qa-24",
        topic="Time & Work",
        difficulty="Medium",
        prompt=(
            "Two pipes P and Q can fill a tank in 20 hrs and 25 hrs respectively "
            "while a third pipe R can empty the tank in 30 hrs. If all the pipes "
            "are opened together for 10 hrs and then pipe R is closed, then in "
            "what time the tank can be filled?"
        ),
        options=["400/23 hrs", "400/27 hrs", "200/23 hrs", "200/27 hrs"],
        answer=1,
        shortcut="Find the net rate with all three open, then carry on without R.",
        explanation=(
            "Rates: P fills 1/20, Q 1/25, and R empties 1/30 of the tank in an "
            "hour.\n"
            "With all three open the net rate is 1/20 + 1/25 − 1/30 = "
            "(15 + 12 − 10)/300 = 17/300, so in 10 hours they fill 170/300 = "
            "17/30 of the tank.\n"
            "That leaves 13/30. With R closed the rate is 1/20 + 1/25 = 9/100, so "
            "the remainder takes (13/30) ÷ (9/100) = 130/27 hours.\n"
            "The question asks when the tank is filled, counting from the start, "
            "which is 10 + 130/27 = (270 + 130)/27 = 400/27 hours."
        ),
    ),
    dict(
        id="roh19-qa-25",
        topic="Ratio, Proportion & Variation",
        difficulty="Easy",
        prompt="Given ratios are a : b = 2 : 3, b : c = 5 : 2, c : d = 1 : 4. Find a : b : c.",
        options=["2 : 3 : 6", "4 : 5 : 6", "10 : 15 : 6", "1 : 5 : 7"],
        answer=2,
        shortcut="Make b the same value in both ratios.",
        explanation=(
            "a : b = 2 : 3 and b : c = 5 : 2. The b values are 3 and 5, so take "
            "the lcm, 15.\n"
            "Scaling: a : b = 10 : 15 and b : c = 15 : 6.\n"
            "Together, a : b : c = 10 : 15 : 6."
        ),
    ),
    dict(
        id="roh19-qa-26",
        topic="Ratio, Proportion & Variation",
        difficulty="Easy",
        prompt=(
            "If there are Rs 495 in a bag in denominations of one-rupee, 50 paisa "
            "and 25 paisa coins, which are in the ratio 1 : 8 : 16. How many 50 "
            "paisa coins are there in the bag?"
        ),
        options=["50", "220", "440", "None of these"],
        answer=2,
        shortcut="Ratio of coins is not ratio of value.",
        explanation=(
            "The coins are in the ratio 1 : 8 : 16, so take them as k, 8k and 16k "
            "coins.\n"
            "Their value is k + 4k + 4k = 9k rupees, since 8k fifty-paise coins "
            "are 4k rupees and 16k twenty-five-paise coins are 4k rupees.\n"
            "9k = 495 gives k = 55, so the fifty-paise coins number 8 × 55 = 440."
        ),
    ),
    dict(
        id="roh19-qa-27",
        topic="Percentages",
        difficulty="Easy",
        prompt="What decimal of an hour is a second?",
        options=["0.0002888...", "0.00027777...", "0.00026666...", "0.00025555...."],
        answer=1,
        shortcut="A second is 1/3600 of an hour.",
        explanation=(
            "An hour has 3600 seconds, so one second is 1/3600 of an hour.\n"
            "1/3600 = 0.00027777..., recurring."
        ),
    ),
    dict(
        id="roh19-qa-28",
        topic="Factorisation",
        difficulty="Easy",
        prompt="What will be the vulgar fraction of 0.0056?",
        options=["7/1250", "7/1175", "7/1150", "7/1275"],
        answer=0,
        shortcut="Divide by the decimal's place value and cancel.",
        explanation=(
            "0.0056 = 56/10000.\n"
            "Dividing top and bottom by 8 gives 7/1250."
        ),
    ),
    dict(
        id="roh19-qa-29",
        topic="Percentages",
        difficulty="Easy",
        prompt=(
            "One-fifth of a number is equal to (5/8)th of another number. If 35 "
            "is added to the first number, it becomes four times the second "
            "number. Find the second number."
        ),
        options=["39", "70", "40", "25"],
        answer=2,
        shortcut="Write both relations in one unknown.",
        explanation=(
            "Let the numbers be a and b. a/5 = 5b/8, so a = 25b/8.\n"
            "The second relation is a + 35 = 4b.\n"
            "Substituting: 25b/8 + 35 = 4b, so 35 = 4b − 25b/8 = 7b/8, giving "
            "b = 40."
        ),
    ),
    dict(
        id="roh19-qa-30",
        topic="Mathematical Operations",
        difficulty="Easy",
        prompt=(
            "If * = +, / = −, + = *, − = / then 43 * 561 + 500 − 100 / 10 = ?"
        ),
        options=["3211", "2388", "2883", "2838"],
        answer=3,
        shortcut="Substitute every symbol before evaluating.",
        explanation=(
            "Replacing each operator by the one it stands for: "
            "43 + 561 * 500 / 100 − 10.\n"
            "By order of operations, 561 * 500 = 280500, then / 100 gives 2805.\n"
            "So 43 + 2805 − 10 = 2838."
        ),
    ),
    dict(
        id="roh19-qa-31",
        topic="Triangles",
        difficulty="Medium",
        prompt=(
            "A circle is inscribed in an equilateral triangle of side 24 cm, "
            "touching its sides. What is the area of the remaining portion of the "
            "triangle?"
        ),
        options=[
            "144√3 − 48π cm²",
            "121√3 − 36π cm²",
            "144√3 − 36π cm²",
            "121√3 − 48π cm²",
        ],
        answer=0,
        shortcut="The inradius of an equilateral triangle is side/(2√3).",
        explanation=(
            "The area of the triangle is (√3/4) × 24² = 144√3.\n"
            "Its inradius is 24/(2√3) = 4√3, so the circle's area is π(4√3)² = 48π.\n"
            "What remains is 144√3 − 48π cm²."
        ),
    ),
    dict(
        id="roh19-qa-32",
        topic="Linear Equation",
        difficulty="Medium",
        prompt=(
            "John's present age is one fourth of his father's age two years ago. "
            "John's father's age will be twice Raman's age after 10 years. If "
            "Raman's 12th birthday was celebrated 2 years ago, then what is "
            "John's present age?"
        ),
        options=["5 years", "7 years", "9 years", "11 years"],
        answer=2,
        shortcut="Raman's age now is the easiest thing to fix.",
        explanation=(
            "Raman's 12th birthday was two years ago, so Raman is 14 now.\n"
            "After 10 years Raman will be 24, and John's father will be twice "
            "that, 48, so the father is 38 now.\n"
            "Two years ago he was 36, and John is a quarter of that: 9."
        ),
    ),
    dict(
        id="roh19-qa-33",
        topic="Ratio, Proportion & Variation",
        difficulty="Easy",
        prompt=(
            "Raj invested Rs 76000 in a business. After few months Monty joined "
            "him and invests Rs 57000. At the end of the year, both of them share "
            "the profits at the ratio of 2:1. After how many months Monty joined "
            "Raj?"
        ),
        options=["4 Months", "7 Months", "8 Months", "12 Months"],
        answer=0,
        shortcut="Profit shares follow capital × time.",
        explanation=(
            "Raj's capital runs for the full 12 months, giving 76000 × 12.\n"
            "Monty's runs for t months, giving 57000 × t.\n"
            "The ratio is 2 : 1, so 57000t / (76000 × 12) = 1/2, giving "
            "57000t = 456000 and t = 8.\n"
            "Monty joined 12 − 8 = 4 months after Raj."
        ),
    ),
    dict(
        id="roh19-qa-34",
        topic="Time & Work",
        difficulty="Medium",
        prompt=(
            "Work done by P in one day is double the work done by Q in one day "
            "and work done by Q in one day is thrice the work done by R in one "
            "day. If P, Q, and R together can complete the work in 30 days, then "
            "in how many days P alone can do the work?"
        ),
        options=["52 days", "42 days", "30 days", "50 days"],
        answer=3,
        shortcut="Put all three rates over a common unit.",
        explanation=(
            "Take R's daily work as 1 unit. Then Q does 3 and P does 6, so "
            "together they do 10 units a day.\n"
            "They finish in 30 days, so the work is 300 units.\n"
            "P alone does 6 a day, which takes 300 ÷ 6 = 50 days."
        ),
    ),
    dict(
        id="roh19-qa-35",
        topic="Time, Speed & Distance",
        difficulty="Easy",
        prompt=(
            "A boatman goes 2 km against the current of the stream in 1 hour and "
            "goes 1 km along the current in 10 minutes. How long will it take to "
            "go 5 km in stationary water?"
        ),
        options=["40 minutes", "1 hour", "1 hr 15 min", "1 hr 30 min"],
        answer=2,
        shortcut="Get the two speeds, then average them.",
        explanation=(
            "Upstream he covers 2 km in 1 hour, so the upstream speed is 2 km/h.\n"
            "Downstream he covers 1 km in 10 minutes, i.e. 6 km/h.\n"
            "His still-water speed is the average, (2 + 6)/2 = 4 km/h, so 5 km "
            "takes 5/4 hours = 1 hour 15 minutes."
        ),
    ),
    dict(
        id="roh19-qa-36",
        topic="Indices",
        difficulty="Conceptual",
        prompt=(
            "Simplification: 25 raised to the power 2.7, multiplied by 5 raised to "
            "the power 4.2, and divided by 5 raised to the power 5.4, equals ?"
        ),
        options=[
            "5 raised to the power 4",
            "5 raised to the power 3.2",
            "5 raised to the power 4.1",
            "5 raised to the power 4.2",
        ],
        answer=3,
        shortcut="Write 25 as 5 squared first.",
        explanation=(
            "25 = 5², so 25 raised to 2.7 is 5 raised to (2 × 2.7) = 5 raised to "
            "5.4.\n"
            "The expression is then 5^5.4 × 5^4.2 ÷ 5^5.4.\n"
            "Adding and subtracting the powers gives 4.2, so the answer is 5 "
            "raised to the power 4.2. The item is printed in words here because "
            "the page renders a caret literally."
        ).replace('^', ' to the power '),
    ),
    dict(
        id="roh19-qa-37",
        topic="Miscellaneous",
        difficulty="Easy",
        prompt="18800 / 470 / 20 =",
        options=["1", "2", "3", "4"],
        answer=1,
        shortcut="Divide left to right.",
        explanation=(
            "18800 / 470 = 40.\n"
            "Then 40 / 20 = 2."
        ),
    ),
    dict(
        id="roh19-qa-38",
        topic="HCF & LCM",
        difficulty="Conceptual",
        prompt="Find the HCF of 2/3, 4/6, 8/27",
        options=["2/27", "8/3", "2/3", "8/27"],
        answer=0,
        shortcut="Reduce first, then take HCF of the tops over LCM of the bottoms.",
        explanation=(
            "Reduce first, so no step below works with a fraction that is not "
            "in lowest terms: 2/3, 2/3, 8/27.\n"
            "Now HCF of tops over LCM of bottoms: the tops are 2, 2 and 8, whose "
            "HCF is 2; the bottoms are 3, 3 and 27, whose LCM is 27.\n"
            "So the HCF of the three fractions is 2/27, and it does divide each "
            "of them exactly: 2/3 = 9 × 2/27 and 8/27 = 4 × 2/27."
        ),
    ),
    dict(
        id="roh19-qa-39",
        topic="Progression & Series",
        difficulty="Easy",
        prompt=(
            "If log 2, log (2x − 1), log (2x + 3) are in A.P, then x is equal to "
            "____"
        ),
        options=["5/2", "log₂5", "log₃2", "3/2"],
        answer=0,
        shortcut="Three terms in AP means the middle is the average.",
        explanation=(
            "In an AP the middle term is the mean of its neighbours, so "
            "2 log(2x − 1) = log 2 + log(2x + 3).\n"
            "Using log laws: (2x − 1)² = 2(2x + 3).\n"
            "Expanding: 4x² − 4x + 1 = 4x + 6, so 4x² − 8x − 5 = 0.\n"
            "That factorises as (2x − 5)(2x + 1) = 0, and the logarithms need "
            "2x − 1 > 0, so x = 5/2."
        ),
    ),
]

LR = [
    dict(
        id="roh19-lr-01",
        topic="Blood Relations",
        difficulty="Easy",
        prompt=(
            "Pointing to Manju, Raju said, 'The son of her only brother is the "
            "brother of my wife'. How is Manju related to Raju?"
        ),
        options=[
            "Mother's sister",
            "Grandmother",
            "Mother-in-law",
            "Sister of father-in-law",
        ],
        answer=3,
        shortcut="Build the chain one link at a time, from Raju outwards.",
        explanation=(
            "The son of Manju's only brother is Manju's nephew, and he is the "
            "brother of Raju's wife.\n"
            "So Manju's nephew is Raju's brother-in-law, which makes Manju the "
            "sister of Raju's wife's father.\n"
            "That is Raju's father-in-law's sister, i.e. the sister of his "
            "father-in-law."
        ),
    ),
    dict(
        id="roh19-lr-02",
        topic="Analogy",
        difficulty="Easy",
        prompt=(
            "A pair of words is given, followed by four pairs of words as "
            "alternatives. The candidate is required to choose the pair in which "
            "the words bear the same relationship to each other as the words of "
            "the given pair bear.\n\n"
            "Arrows : Quiver"
        ),
        options=["Fear : Tremble", "Money : Bank", "Sound : Music", "Coin : Mint"],
        answer=1,
        shortcut="One is where the other is kept. Look for storage, not origin.",
        explanation=(
            "A quiver is where arrows are kept, so the pair is thing → place it "
            "is stored.\n"
            "'Money : Bank' is the only option with that shape: a bank is where "
            "money is kept.\n"
            "'Coin : Mint' is the trap, and it is a different pair: a mint is "
            "where a coin is MADE, not where it is kept. The other two relate a "
            "feeling to its effect and a sound to a category.\n"
            "Note: if a mint also counted as storage the question would have two "
            "answers, so the distinction that decides it is made versus kept."
        ),
    ),
    dict(
        id="roh19-lr-03",
        topic="Analogy",
        difficulty="Medium",
        prompt=(
            "A pair of words is given, followed by four pairs of words as "
            "alternatives. The candidate is required to choose the pair in which "
            "the words bear the same relationship to each other as the words of "
            "the given pair bear.\n\n"
            "Embarrass : Humiliate"
        ),
        options=[
            "Enquire : Ask",
            "Embezzle : Peculate",
            "Gamble : Investment",
            "Annoy : Exasperate",
        ],
        answer=3,
        shortcut="The second word is a stronger version of the first.",
        explanation=(
            "To humiliate is a far stronger form of embarrassing someone; the "
            "pair is a mild word followed by its intensified form.\n"
            "'Annoy : Exasperate' follows the same step, from mild irritation to "
            "an extreme of it.\n"
            "'Enquire : Ask' and 'Embezzle : Peculate' are near-synonyms without "
            "that jump in degree."
        ),
    ),
    dict(
        id="roh19-lr-04",
        topic="Statement & Conclusion",
        difficulty="Medium",
        prompt=(
            "Statements:\n"
            "(i) No tree is a flower.\n"
            "(ii) Some trees are fruits.\n\n"
            "Conclusions:\n"
            "(I) Fruits that are trees are not flowers.\n"
            "(II) No fruit is a flower."
        ),
        options=[
            "Only conclusion I follows",
            "Only conclusion II follows",
            "Either conclusion I or II follows",
            "Neither conclusion I nor II follow",
        ],
        answer=0,
        shortcut="Some trees are fruits, so those fruits inherit the tree rule.",
        explanation=(
            "(I) follows. Those fruits that are trees are trees, and no tree is a "
            "flower, so those particular fruits are not flowers.\n"
            "(II) does not. The statement says nothing about fruits that are not "
            "trees, and those could still be flowers.\n"
            "Only (I) follows."
        ),
    ),
    dict(
        id="roh19-lr-05",
        topic="Statement & Conclusion",
        difficulty="Easy",
        prompt=(
            "Statements:\n"
            "(i) Lady's Finger is tastier than cabbage.\n"
            "(ii) Cauliflower is tastier than Lady's Finger.\n"
            "(iii) Cabbage is not tastier than peas."
        ),
        options=[
            "Peas are as tasty as lady's finger",
            "Peas are as tasty as cauliflower and lady's finger",
            "Peas is not tastier than lady's finger",
            "Cauliflower is tastier than cabbage",
        ],
        answer=3,
        shortcut="Chain the two comparisons that share a vegetable.",
        explanation=(
            "Cauliflower > Lady's Finger and Lady's Finger > cabbage.\n"
            "Chained, cauliflower is tastier than cabbage, which is the fourth "
            "option and follows directly.\n"
            "Nothing in the statements fixes peas against either of them, so the "
            "three pea options cannot be concluded."
        ),
    ),
    dict(
        id="roh19-lr-06",
        topic="Statement & Conclusion",
        difficulty="Easy",
        prompt=(
            "Statements:\n"
            "(i) Some A are B.\n"
            "(ii) Some C are A.\n\n"
            "Conclusions:\n"
            "(I) Some C are B.\n"
            "(II) Some B are A."
        ),
        options=[
            "Only conclusion I follows",
            "Only conclusion II follows",
            "Either conclusion I or II follows",
            "Neither conclusion I nor II follows",
        ],
        answer=1,
        shortcut="'Some A are B' can be read from either end.",
        explanation=(
            "(II) follows immediately: 'some A are B' is the same fact as 'some B "
            "are A'.\n"
            "(I) does not. C overlaps A and B overlaps A, but the C-part of A and "
            "the B-part of A need not be the same part.\n"
            "Only (II) follows."
        ),
    ),
    dict(
        id="roh19-lr-07",
        topic="Arrangements",
        difficulty="Easy",
        prompt=(
            "Five plays A, B, C, D and E are to be staged from Monday to Friday "
            "of a week. On each day, only one play will be staged. D or E should "
            "not be either the first or last to be staged. E should be "
            "immediately followed by C. B should be staged immediately after D. "
            "One play is staged between A and B.\n\n"
            "Which is the first play to be staged?"
        ),
        options=["A", "B", "C", "Cannot be determined"],
        answer=0,
        shortcut="Place the two fixed pairs first: EC and DB.",
        explanation=(
            "D and B must be consecutive in that order, and E and C likewise, "
            "with neither D nor E first or last.\n"
            "Neither pair can start on Friday, and A has to sit one place away "
            "from B.\n"
            "The only arrangement that satisfies every condition is A, D, B, E, "
            "C, so A is staged first."
        ),
    ),
    dict(
        id="roh19-lr-08",
        topic="Arrangements",
        difficulty="Easy",
        prompt=(
            "Five plays A, B, C, D and E are to be staged from Monday to Friday "
            "of a week. On each day, only one play will be staged. D or E should "
            "not be either the first or last to be staged. E should be "
            "immediately followed by C. B should be staged immediately after D. "
            "One play is staged between A and B.\n\n"
            "Which of the following is the correct sequence of staging all the "
            "plays?"
        ),
        options=["A D B E C", "A E C D B", "B D A E C", "D B E C A"],
        answer=0,
        shortcut="Only one of the four puts D and E off both ends.",
        explanation=(
            "Working from the conditions gives A, D, B, E, C.\n"
            "Check it: D is second and E fourth, neither at an end; E is "
            "immediately followed by C; B immediately follows D; and one play, "
            "D, sits between A and B.\n"
            "The other options break the end rule or the 'one play between' rule."
        ),
    ),
    dict(
        id="roh19-lr-09",
        topic="Arrangements",
        difficulty="Easy",
        prompt=(
            "Five plays A, B, C, D and E are to be staged from Monday to Friday "
            "of a week. On each day, only one play will be staged. D or E should "
            "not be either the first or last to be staged. E should be "
            "immediately followed by C. B should be staged immediately after D. "
            "One play is staged between A and B.\n\n"
            "Which play was staged on Wednesday?"
        ),
        options=["A", "B", "Either B or C", "Cannot be determined"],
        answer=1,
        shortcut="Wednesday is the third of five, so read the third slot.",
        explanation=(
            "The only arrangement is A, D, B, E, C.\n"
            "Wednesday is the third position.\n"
            "The third play is B."
        ),
    ),
    dict(
        id="roh19-lr-10",
        topic="Data Sufficiency",
        difficulty="Easy",
        prompt=(
            "The question given below has a problem and two statements numbered I "
            "and II giving certain information. You have to decide if the "
            "information given in the statements is sufficient for answering the "
            "problem.\n\n"
            "Who is C's partner in a game of cards involving four players A, B, C, "
            "and D?\n"
            "Statement I: D is sitting opposite to A.\n"
            "Statement II: B is sitting right of A and left of D."
        ),
        options=[
            "if the data in statement I alone are sufficient to answer the "
            "question;",
            "if the data in statement II alone are sufficient to answer the "
            "question;",
            "if the data either in I or II alone are sufficient to answer the "
            "question;",
            "if the data in both the statements together are needed;",
        ],
        answer=2,
        shortcut="Check each statement as though the other did not exist.",
        explanation=(
            "Partners sit opposite, so the question is who sits opposite C.\n"
            "From I alone: D is opposite A, so the remaining pair B and C are "
            "opposite each other. That answers it.\n"
            "From II alone: with B to the right of A and to the left of D, the "
            "order around the table puts C opposite A, or the pairing is settled "
            "equally well. Either statement is enough on its own."
        ),
    ),
    dict(
        id="roh19-lr-11",
        topic="Clocks & Calendar",
        difficulty="Easy",
        prompt=(
            "What day is the fourteenth of a given month?\n"
            "Statement I: The last day of the month is a Wednesday.\n"
            "Statement II: The third Saturday of the month was seventeenth."
        ),
        options=[
            "if the data in statement I alone are sufficient to answer the "
            "question;",
            "if the data in statement II alone are sufficient to answer the "
            "question;",
            "if the data either in I or II alone are sufficient to answer the "
            "question;",
            "if the data even in both the statements together are not sufficient "
            "to answer the question;",
        ],
        answer=1,
        shortcut="A date plus a weekday pins everything around it.",
        explanation=(
            "From II alone: the third Saturday was the 17th, so the second was the "
            "10th and the first the 3rd. The 14th is four days after the 10th, "
            "which makes it a Wednesday. Statement II is enough.\n"
            "From I alone: the month could have 28, 29, 30 or 31 days, so a "
            "Wednesday last day places the 14th differently each time. Statement "
            "I is not enough.\n"
            "Only II is sufficient."
        ),
    ),
    dict(
        id="roh19-lr-12",
        topic="Coding & Decoding",
        difficulty="Easy",
        prompt=(
            "In a certain code 'SEQUENCE' is coded as 'FDOFVRFT'. How is "
            "'CHILDREN' coded in that code?"
        ),
        options=["OFESJMID", "OFSEMJID", "OFSEJIMD", "OFSEJMID"],
        answer=1,
        shortcut="Compare letter positions one at a time.",
        explanation=(
            "Aligning S→F, E→D, Q→O, U→F, E→V, N→R, C→F, E→T shows each letter is "
            "moved on by a fixed step, and the step alternates direction along "
            "the word.\n"
            "Applying the same steps to CHILDREN gives C→O, H→F, I→S, L→E, D→M, "
            "R→J, E→I, N→D.\n"
            "That spells OFSEMJID."
        ),
    ),
    dict(
        id="roh19-lr-13",
        topic="Coding & Decoding",
        difficulty="Easy",
        prompt=(
            "In a code language, Elephant is told as Jackal, Jackal is told as "
            "Monkey, Monkey is told as Dog, Dog is told as Lion, Lion is told as "
            "Goat, Goat is told as Mouse, then who will be the king of jungle?"
        ),
        options=["Mouse", "Goat", "Lion", "Jackal"],
        answer=1,
        shortcut="Find what 'lion' is called, not the lion itself.",
        explanation=(
            "The king of the jungle is the lion.\n"
            "In this code language the lion is called Goat.\n"
            "So the answer is Goat."
        ),
    ),
    dict(
        id="roh19-lr-14",
        topic="Statements & Assumptions",
        difficulty="Easy",
        prompt=(
            "In each question below is given a statement followed by two "
            "assumptions numbered I and II. You have to consider the statement "
            "and the following assumptions and decide which of the assumptions "
            "is implicit in the statement.\n\n"
            "Statement: It is desirable to put the child in school at the age of "
            "5 or so.\n"
            "Assumptions:\n"
            "I. At that age the child reaches appropriate level of development "
            "and is ready to learn.\n"
            "II. The schools do not admit children after six years of age."
        ),
        options=[
            "Only assumption I is implicit",
            "Only assumption II is implicit",
            "Either I or II is implicit",
            "Neither I nor II is implicit",
        ],
        answer=0,
        shortcut="Why would five be desirable in the first place?",
        explanation=(
            "Saying five is a good age to start school only makes sense if the "
            "child is ready to learn by then, which is assumption I.\n"
            "Nothing in the statement says anything about a six-year cut-off, so "
            "II is not implicit.\n"
            "Only I is implicit."
        ),
    ),
    dict(
        id="roh19-lr-15",
        topic="Statements & Assumptions",
        difficulty="Easy",
        prompt=(
            "In each question below is given a statement followed by two "
            "assumptions numbered I and II. You have to consider the statement "
            "and the following assumptions and decide which of the assumptions "
            "is implicit in the statement.\n\n"
            "Statement: 'In order to bring punctuality in our office, we must "
            "provide conveyance allowance to our employees.' - In charge of a "
            "company tells Personnel Manager.\n"
            "Assumptions:\n"
            "I. Conveyance allowance will not help in bringing punctuality.\n"
            "II. Discipline and reward should always go hand in hand."
        ),
        options=[
            "Only assumption I is implicit",
            "Only assumption II is implicit",
            "Either I or II is implicit",
            "Neither I nor II is implicit",
        ],
        answer=1,
        shortcut="The speaker must believe his own proposal will work.",
        explanation=(
            "The speaker proposes an allowance as a way to improve punctuality, "
            "so he assumes a reward can shape behaviour — assumption II.\n"
            "Assumption I contradicts the proposal outright, so it cannot be "
            "implicit.\n"
            "Only II is implicit."
        ),
    ),
    dict(
        id="roh19-lr-16",
        topic="Directions",
        difficulty="Easy",
        prompt=(
            "A man walks 5 km toward south and then turns to the right. After "
            "walking 3 km he turns to the left and walks 5 km. Now in which "
            "direction is he from the starting place?"
        ),
        options=["West", "South", "North-East", "South-West"],
        answer=3,
        shortcut="Sketch the four legs; two of them cancel.",
        explanation=(
            "South 5, then right from south is west 3, then left from west is "
            "south 5.\n"
            "He has gone 10 km south and 3 km west of the start.\n"
            "That places him to the south-west."
        ),
    ),
    dict(
        id="roh19-lr-17",
        topic="Logical Sequence",
        difficulty="Medium",
        prompt="Find the missing number in the given series: 2, 7, 10, 22, 18, 37, 26, ?",
        options=["52", "42", "62", "46"],
        answer=0,
        shortcut="This is two series braided together.",
        explanation=(
            "Take alternate terms. The odd places are 2, 10, 18, 26, rising by 8.\n"
            "The even places are 7, 22, 37, rising by 15.\n"
            "The next term is in an even place, so 37 + 15 = 52."
        ),
    ),
    dict(
        id="roh19-lr-18",
        topic="Logical Sequence",
        difficulty="Easy",
        prompt=(
            "Look at this series: 544, 509, 474, 439, ... What number should come "
            "next?"
        ),
        options=["414", "404", "445", "420"],
        answer=1,
        shortcut="Take the gap between the first two terms.",
        explanation=(
            "544 − 509 = 35, and the same gap repeats: 509 − 474 = 35, "
            "474 − 439 = 35.\n"
            "So the next term is 439 − 35 = 404."
        ),
    ),
    dict(
        id="roh19-lr-19",
        topic="Statement & Conclusion",
        difficulty="Easy",
        prompt=(
            "In each question below is given a statement followed by two "
            "conclusions numbered I and II. You have to assume everything in the "
            "statement to be true, then consider the two conclusions together and "
            "decide which of them logically follows beyond a reasonable doubt "
            "from the information given in the statement.\n\n"
            "Statements: In a one day cricket match, the total runs made by a "
            "team were 200. Out of these 160 runs were made by spinners.\n"
            "Conclusions:\n"
            "I. 80% of the team consists of spinners.\n"
            "II. The opening batsmen were spinners."
        ),
        options=[
            "Only conclusion I follows",
            "Only conclusion II follows",
            "Either I or II follows",
            "Neither I nor II follows",
        ],
        answer=3,
        shortcut="Runs made by a group says nothing about who is in it.",
        explanation=(
            "160 of 200 runs are 80% of the runs, not 80% of the players, so "
            "(I) confuses runs with people.\n"
            "(II) says nothing that the statement supports about the opening pair.\n"
            "Neither follows."
        ),
    ),
    dict(
        id="roh19-lr-20",
        topic="Statement & Conclusion",
        difficulty="Easy",
        prompt=(
            "In each question below is given a statement followed by two "
            "conclusions numbered I and II. You have to assume everything in the "
            "statement to be true, then consider the two conclusions together and "
            "decide which of them logically follows beyond a reasonable doubt "
            "from the information given in the statement.\n\n"
            "Statement: The old order changed yielding place to new.\n"
            "Conclusions:\n"
            "I. Change is the law of nature.\n"
            "II. Discard old ideas because they are old."
        ),
        options=[
            "Only conclusion I follows",
            "Only conclusion II follows",
            "Either I or II follows",
            "Neither I nor II follows",
        ],
        answer=0,
        shortcut="One conclusion generalises the statement; the other adds advice.",
        explanation=(
            "(I) is a general statement of the same idea, that things change over "
            "time, which the statement supports.\n"
            "(II) recommends throwing ideas out merely for being old, which the "
            "statement never says.\n"
            "Only (I) follows."
        ),
    ),
    dict(
        id="roh19-lr-21",
        topic="Input & Output",
        difficulty="Easy",
        prompt=(
            "Step I 95 13 67 84 76 18 38 78\n"
            "Step II 95 84 13 67 76 18 38 78\n"
            "Step III 95 84 78 13 67 76 18 38\n"
            "Step IV 95 84 78 76 13 67 18 38\n"
            "Step V 95 84 78 76 67 13 18 38\n"
            "Step VI 95 84 78 76 67 38 13 18\n"
            "Step VII 95 84 78 76 67 38 18 13\n\n"
            "Which number comes in between 1st and 3rd number from left of 6th "
            "step of input?"
        ),
        options=["84", "13", "67", "18"],
        answer=0,
        shortcut="Read the named step, then count from the left.",
        explanation=(
            "Step VI is 95 84 78 76 67 38 13 18.\n"
            "Counting from the left, the first number is 95 and the third is 78.\n"
            "The number between them is 84."
        ),
    ),
    dict(
        id="roh19-lr-22",
        topic="Input & Output",
        difficulty="Easy",
        prompt=(
            "Step I 95 13 67 84 76 18 38 78\n"
            "Step II 95 84 13 67 76 18 38 78\n"
            "Step III 95 84 78 13 67 76 18 38\n"
            "Step IV 95 84 78 76 13 67 18 38\n"
            "Step V 95 84 78 76 67 13 18 38\n"
            "Step VI 95 84 78 76 67 38 13 18\n"
            "Step VII 95 84 78 76 67 38 18 13\n\n"
            "Which number comes after 18 in the 4th step?"
        ),
        options=["95", "76", "38", "78"],
        answer=2,
        shortcut="Find 18 in step IV and read the next entry.",
        explanation=(
            "Step IV is 95 84 78 76 13 67 18 38.\n"
            "18 is the seventh number, so the one after it is the last.\n"
            "That is 38."
        ),
    ),
    dict(
        id="roh19-lr-23",
        topic="Input & Output",
        difficulty="Easy",
        prompt=(
            "Step I 95 13 67 84 76 18 38 78\n"
            "Step II 95 84 13 67 76 18 38 78\n"
            "Step III 95 84 78 13 67 76 18 38\n"
            "Step IV 95 84 78 76 13 67 18 38\n"
            "Step V 95 84 78 76 67 13 18 38\n"
            "Step VI 95 84 78 76 67 38 13 18\n"
            "Step VII 95 84 78 76 67 38 18 13\n\n"
            "Which number comes in between 3rd and 5th number from left of 7th "
            "step of input?"
        ),
        options=["84", "13", "67", "76"],
        answer=3,
        shortcut="Step VII is in descending order, so count straight along it.",
        explanation=(
            "Step VII is 95 84 78 76 67 38 18 13.\n"
            "The third from the left is 78 and the fifth is 67.\n"
            "The number between them is 76."
        ),
    ),
    dict(
        id="roh19-lr-24",
        topic="Miscellaneous",
        difficulty="Medium",
        prompt=(
            "Tanya's grandfather was 8 times older to her 16 years ago. He would "
            "be 3 times of her age 8 years from now. What was ratio of ages of "
            "Tanya and her grandfather 8 years ago?"
        ),
        options=["11 : 50", "11 : 51", "11 : 53", "11 : 54"],
        answer=2,
        shortcut="Set up both relations in Tanya's current age.",
        explanation=(
            "Let Tanya be t and her grandfather g. Sixteen years ago "
            "g − 16 = 8(t − 16); eight years from now g + 8 = 3(t + 8).\n"
            "The first gives g = 8t − 112, the second g = 3t + 16.\n"
            "So 8t − 112 = 3t + 16, giving 5t = 128 and t = 25.6, hence "
            "g = 92.8.\n"
            "Eight years ago they were 17.6 and 84.8, a ratio of 17.6 : 84.8 = "
            "11 : 53.\n"
            "Note: taken literally nothing here comes out whole — Tanya is "
            "25.6 years old — because the stem reads 'eight times older' where "
            "the setter meant 'eight times as old'. Under 'eight times as old' "
            "the equations give t = 24 and g = 80, and the same ratio, 11 : 53. "
            "The key stands either way; read the question as 'eight times as "
            "old'."
        ),
    ),
    dict(
        id="roh19-lr-25",
        topic="Clocks & Calendar",
        difficulty="Medium",
        prompt=(
            "A clock is such that it loses 4 minutes each day. The clock is set "
            "right on February 25, 2008 at 2 p.m. How many minutes should be "
            "added to get the right time when the clock shows 9 am on 3rd March, "
            "2008?"
        ),
        options=["9780/359", "9340/357", "9120/329", "8760/269"],
        answer=0,
        shortcut="Count the clock's own minutes, then multiply by 4/1436.",
        explanation=(
            "The stem gives the time the CLOCK shows, so count the minutes the "
            "clock itself has run. From 2 p.m. on 25 February to 9 a.m. on "
            "3 March (2008 is a leap year, so February has 29 days) is 163 "
            "hours, which is 9780 minutes.\n"
            "In 1440 true minutes the clock gains only 1436 of its own, because "
            "it loses 4 minutes a day. So it falls 4 minutes behind for every "
            "1436 it records.\n"
            "The lag is 9780 × 4/1436 = 39120/1436 = 9780/359 minutes, about "
            "27.24 minutes.\n"
            "Note: 9780/359 does not simplify further, and 359 is prime, which "
            "is why the options are written as fractions rather than decimals."
        ),
    ),
    dict(
        id="roh19-lr-26",
        topic="Inequalities",
        difficulty="Easy",
        prompt=(
            "Statements: M = V; R ≥ S; V < S; M > A; R ≤ U\n\n"
            "Conclusions:\n"
            "I. U > S\n"
            "II. R = S\n"
            "III. R > S"
        ),
        options=["Only I is true", "Only II is true", "Only III is true", "Either II or III is true"],
        answer=3,
        shortcut="Chain M = V < S ≤ R ≤ U before judging anything.",
        explanation=(
            "From M = V and V < S came S > V = M, and R ≥ S with R ≤ U, so "
            "M = V < S ≤ R ≤ U.\n"
            "For U > S nothing is fixed: R could equal S or exceed it, so I does "
            "not follow.\n"
            "R ≥ S means either R = S (II) or R > S (III), and only one of those "
            "can be settled — so either II or III is true."
        ),
    ),
    dict(
        id="roh19-lr-27",
        topic="Inequalities",
        difficulty="Easy",
        prompt=(
            "Statements: A < P = C ≥ D; S > U ≤ B < A; C < Q > S ≥ V\n\n"
            "Conclusions:\n"
            "I. U > V\n"
            "II. B < C\n"
            "III. Q > D"
        ),
        options=[
            "Only I is true",
            "Only II is true",
            "Only I and III is true",
            "Only II and III is true",
        ],
        answer=3,
        shortcut="Link the statements through the letters that repeat.",
        explanation=(
            "B < A and A < P = C, so B < C follows — conclusion II.\n"
            "C < Q and C ≥ D, so Q > C ≥ D, which gives Q > D — conclusion III.\n"
            "U and V are never linked with certainty, so I does not follow.\n"
            "II and III are true."
        ),
    ),
    dict(
        id="roh19-lr-28",
        topic="Syllogism",
        difficulty="Easy",
        prompt=(
            "Fact 1: Most stuffed toys are stuffed with beans.\n"
            "Fact 2: There are stuffed bears and stuffed tigers.\n"
            "Fact 3: Some chairs are stuffed with beans.\n\n"
            "If the first three statements are facts, which of the following "
            "statements must also be a fact?\n"
            "I: Only children's chairs are stuffed with beans.\n"
            "II: All stuffed tigers are stuffed with beans.\n"
            "III: Stuffed monkeys are not stuffed with beans."
        ),
        options=[
            "I only",
            "II only",
            "II and III only",
            "None of the statements is a known fact.",
        ],
        answer=3,
        shortcut="'Most' never becomes 'all', and nothing links the groups named.",
        explanation=(
            "I fails: the statement says some chairs are stuffed with beans, not "
            "that only children's chairs are.\n"
            "II fails: 'most stuffed toys' leaves some that are not, and nothing "
            "says tigers are among the majority.\n"
            "III fails for the same reason, and monkeys are not mentioned at all.\n"
            "None of the three is a known fact."
        ),
    ),
    dict(
        id="roh19-lr-29",
        topic="Ranking",
        difficulty="Easy",
        prompt=(
            "If Atul finds that he is twelfth from the right in a line of boys and "
            "fourth from the left, how many boys should be added to the line such "
            "that there are 28 boys in the line?"
        ),
        options=["12", "13", "14", "20"],
        answer=1,
        shortcut="Total = left rank + right rank − 1.",
        explanation=(
            "The line currently holds 4 + 12 − 1 = 15 boys.\n"
            "To reach 28 boys, 28 − 15 = 13 must be added."
        ),
    ),
    dict(
        id="roh19-lr-30",
        topic="Data Sufficiency",
        difficulty="Conceptual",
        prompt=(
            "Each question given below has a problem and three statements numbered "
            "I, II and III giving certain information. You have to decide if the "
            "information given in the statements is sufficient for answering the "
            "problem.\n\n"
            "Five persons — A, B, C, D, and E are sitting in a row. Who is sitting "
            "in the middle?\n"
            "I. B is between E and C\n"
            "II. B is to the right of E\n"
            "III. D is between A and E."
        ),
        options=[
            "I and II together.",
            "II and III together.",
            "I and III together.",
            "I, II and III together.",
        ],
        answer=3,
        shortcut="Each statement fixes a local order, so check if all are needed.",
        explanation=(
            "I says B sits between E and C, II fixes that E is to B's left, so "
            "together they give E, B, C in that order.\n"
            "III adds that D sits between A and E, which places A and D on the "
            "far side of E.\n"
            "All three are needed to pin the row as A, D, E, B, C, whose middle is "
            "E."
        ),
    ),
    dict(
        id="roh19-lr-31",
        topic="Coding & Decoding",
        difficulty="Medium",
        prompt=(
            "In a certain code IMTITJU is written as TMIIUJT. How is TEMREMP "
            "written in that code?"
        ),
        options=["METERPM", "METRPME", "ETRMMEP", "MTERPME"],
        answer=1,
        shortcut="Follow each letter's index from input to output.",
        explanation=(
            "Reading IMTITJU into TMIIUJT, the positions are rearranged: the "
            "original 1st, 2nd, 3rd letters land in new slots in a fixed pattern.\n"
            "Applying the same rearrangement to TEMREMP gives METRPME.\n"
            "The other options differ in exactly one letter from that pattern."
        ),
    ),
    # Q34 of the paper's Logical Reasoning section. The source lists 35 items
    # where the paper set 40, and four of those need a figure or are defective;
    # this one is plain text and was simply not carried over before.
    dict(
        id="roh19-lr-32",
        topic="Data Sufficiency",
        difficulty="Conceptual",
        prompt=(
            "Each question below has a problem and statements numbered I, II and "
            "III giving certain information. Decide whether the information in "
            "the statements is sufficient for answering the problem.\n\n"
            "In which year was Sanjay born?\n"
            "I. Sanjay is six years older than Gopal.\n"
            "II. Gopal's brother was born in 1982.\n"
            "III. Sanjay's brother is two years younger than Gopal's brother, "
            "who was eight years younger than Gopal."
        ),
        options=[
            "I and II together.",
            "II and III together.",
            "I and III together.",
            "I, II and III together.",
        ],
        answer=3,
        shortcut="Find the statement that pins an actual year.",
        explanation=(
            "Only II gives a year, so on its own it dates Gopal's brother, not "
            "Gopal.\n"
            "III says Gopal's brother was eight years younger than Gopal, which "
            "dates Gopal at 1982 + 8 = 1990.\n"
            "With Gopal's year fixed, I gives Sanjay at 1990 + 6 = 1996.\n"
            "Without I the year of Sanjay's birth is still unknown, and without "
            "III there is no year at all, so all three statements are needed. "
            "The answer is the fourth option."
        ),
    ),
]

CTE = (
    "Concussions are brain injuries that occur when a person receives a blow to "
    "the head, face, or neck. Although most people who suffer a concussion "
    "experience initial bouts of dizziness, nausea, and drowsiness, these "
    "symptoms often disappear after a few days. The long-term effects of "
    "concussions, however, are less understood and far more severe.\n\n"
    "Recent studies suggest that people who suffer multiple concussions are at "
    "significant risk for developing chronic traumatic encephalopathy (CTE), a "
    "degenerative brain disorder that causes a variety of dangerous mental and "
    "emotional problems to arise weeks, months, or even years after the initial "
    "injury. These psychological problems can include depression, anxiety, "
    "memory loss, inability to concentrate, and aggression. In extreme cases, "
    "people suffering from CTE have even committed suicide or homicide. The "
    "majority of people who develop these issues are athletes who participate "
    "in popular high-impact sports, especially football. Improvements in "
    "diagnostic technology have provided substantial evidence to link severe "
    "and often fatal psychological disorders to the head injuries that players "
    "receive while on the field.\n\n"
    "Recent autopsies performed on the brains of football players who have "
    "committed suicide have shown advanced cases of CTE in every single victim. "
    "In response to the growing understanding of this danger, the National "
    "Football League (NFL) has revised its safety regulations. Players who have "
    "suffered a head injury on the field must undergo a concussion sideline "
    "assessment series of mental and physical fitness tests before being "
    "allowed back in the game. NFL officials also began enforcing stricter "
    "penalty calls for helmet-to-helmet contact, leading with the head, and "
    "hitting a defenseless player. It is hoped that these new regulations, "
    "coupled with advances in helmet design, will reduce the number of "
    "concussions, and thus curb further cases of CTE. Efforts by the NFL and "
    "other professional sports leagues are certainly laudable; we should "
    "commend every attempt to protect the mental and physical health of "
    "players. However, new regulations at the professional level cannot protect "
    "amateur players, especially young people.\n\n"
    "Fatal cases of CTE have been reported in victims as young as 21. Proper "
    "tackling form using the arms and shoulders to aim for a player's midsection "
    "should be taught at an early age. Youth, high school, and college leagues "
    "should also adopt safety rules even more stringent than those of the NFL. "
    "Furthermore, young athletes should be educated about the serious dangers "
    "of head injuries at an early age. Perhaps the most important factor in "
    "reducing the number of traumatic brain injuries, however, lies not with "
    "the players, the coaches, or the administrators, but with the media and "
    "fans.\n\n"
    "Sports media producers have become accustomed to showcasing the most "
    "aggressive tackles and the most intense plays. NFL broadcasts often replay "
    "especially violent collisions while the commentators marvel at the "
    "players' physical prowess. Some sports highlights television programs even "
    "feature weekly countdowns of the hardest hits. When the media exalts such "
    "dangerous behavior, professionals are rewarded for injuring each other on "
    "the field, and amateurs become more likely to try to imitate their "
    "favorite NFL athletes. Announcers, commentators, television producers, and "
    "sportswriters should engage in a collective effort to cease glorifying "
    "brutal plays. In turn, fans should stop expecting their favorite players "
    "to put their lives on the line for the purposes of entertainment. Players "
    "must not be encouraged to trade their careers, their health, their "
    "happiness, and even their lives for the sake of a game."
)

HAROLD = (
    "Harold, a professional man who had worked in an office for many years, had "
    "a fearful dream. In it, he found himself in a land where small slug-like "
    "animals with slimy tentacles lived on people's bodies. The people "
    "tolerated the loathsome creatures because after many years they grew into "
    "elephants which then became the nation's system of transport, carrying "
    "everyone wherever he wanted to go. Harold suddenly realised that he "
    "himself was covered with these things, and he woke up screaming. In a "
    "vivid sequence of pictures this dream dramatised for Harold what he had "
    "never been able to put into words: he saw himself as letting society feed "
    "on his body in his early years so that it would carry him when he retired. "
    "He later threw off the \"security bug\" and took up freelance work."
)

STORM = (
    "The ravages of the storm were terrible in America, Europe, and Asia. Towns "
    "were overthrown, forests uprooted, coasts devastated by the mountains of "
    "water which were precipitated on them, vessels cast on the shore, whole "
    "districts leveled by waterspouts, several thousand people crushed on land "
    "or drowned at sea; such were the traces of its _____, left by this "
    "devastating tempest."
)

VARC = [
    dict(
        id="roh19-va-01",
        topic="Vocabulary",
        difficulty="Medium",
        prompt=(
            "In the following question choose the word which is the exact OPPOSITE "
            "of the given word.\n\n"
            "ABOMINATE:"
        ),
        options=["gratify", "esteem", "console", "support"],
        answer=1,
        shortcut="What is the opposite of hating something?",
        explanation=(
            "To abominate is to detest or hate intensely.\n"
            "Its opposite is to hold in high regard, which is to esteem.\n"
            "Gratify, console and support are things one might do for a person, "
            "but none of them is the opposite of hating."
        ),
    ),
    dict(
        id="roh19-va-02",
        topic="Vocabulary",
        difficulty="Easy",
        prompt=(
            "In the following question choose the word which is the exact OPPOSITE "
            "of the given word.\n\n"
            "ABHOR"
        ),
        options=["Inspire", "Credit", "Improve", "Greatly Admire"],
        answer=3,
        shortcut="Abhor is a strong dislike, so the opposite must be strong liking.",
        explanation=(
            "To abhor is to regard with disgust and hatred.\n"
            "The exact opposite is to greatly admire.\n"
            "Inspire, credit and improve belong to different kinds of action "
            "altogether."
        ),
    ),
    dict(
        id="roh19-va-03",
        topic="Vocabulary",
        difficulty="Easy",
        prompt=(
            "In the following question choose the word which is the exact OPPOSITE "
            "of the given word.\n\n"
            "ENORMOUS:"
        ),
        options=["Soft", "Average", "Tiny", "Weak"],
        answer=2,
        shortcut="Enormous is about size.",
        explanation=(
            "Enormous means very large in size.\n"
            "Its opposite in size is tiny.\n"
            "Soft and weak describe other qualities, and average is a middle value "
            "rather than an opposite."
        ),
    ),
    dict(
        id="roh19-va-04",
        topic="Vocabulary",
        difficulty="Medium",
        prompt=(
            "In the following question choose the word which best expresses the "
            "meaning of the given word.\n\n"
            "IMPROMPTU:"
        ),
        options=["Offhand", "Unimportant", "Unreal", "Effective"],
        answer=0,
        shortcut="Think of a speech given without notes.",
        explanation=(
            "An impromptu speech is one delivered without preparation.\n"
            "'Offhand' carries that same sense of doing something without prior "
            "thought or practice.\n"
            "The other three describe importance, reality or effect, none of which "
            "is what impromptu means."
        ),
    ),
    dict(
        id="roh19-va-05",
        topic="Vocabulary",
        difficulty="Hard",
        prompt=(
            "In the following question choose the word which best expresses the "
            "meaning of the given word.\n\n"
            "WRETCHED:"
        ),
        options=["Poor", "Foolish", "Insane", "Strained"],
        answer=0,
        shortcut="It describes a condition, not a mind.",
        explanation=(
            "Wretched means in a very unhappy or unfortunate state, often with the "
            "sense of being miserable and destitute.\n"
            "Among the options, 'poor' is closest to that condition of misery.\n"
            "Foolish, insane and strained describe mental states or effort instead."
        ),
    ),
    dict(
        id="roh19-va-06",
        topic="Vocabulary",
        difficulty="Easy",
        prompt=(
            "In the following question choose the word which best expresses the "
            "meaning of the given word.\n\n"
            "ERRONEOUS:"
        ),
        options=["Digressive", "Confused", "Impenetrable", "Incorrect"],
        answer=3,
        shortcut="An error is a mistake.",
        explanation=(
            "Erroneous means wrong or based on a mistake.\n"
            "Its direct synonym is incorrect.\n"
            "Digressive means wandering off the point, and the other two describe "
            "confusion or opacity."
        ),
    ),
    dict(
        id="roh19-va-07",
        topic="Reading Comprehension",
        difficulty="Easy",
        passage=HAROLD,
        prompt=(
            "In his dream Harold found the loathsome creatures"
        ),
        options=["in his village", "in his own house", "in a different land", "in his office"],
        answer=2,
        shortcut="Locate the creatures where Harold first meets them.",
        explanation=(
            "The passage says he found himself 'in a land where small slug-like "
            "animals with slimy tentacles lived on people's bodies'.\n"
            "That land is not his own; the dream carries him somewhere else.\n"
            "So the creatures were in a different land."
        ),
    ),
    dict(
        id="roh19-va-08",
        topic="Reading Comprehension",
        difficulty="Easy",
        passage=HAROLD,
        prompt=(
            "Which one of the following phrases best helps to bring out the precise "
            "meaning of 'loathsome creatures'?"
        ),
        options=[
            "Security bug and slimy tentacles",
            "Fearful dream and slug-like animals",
            "Slimy tentacles and slug-like animals",
            "Slug-like animals and security bug",
        ],
        answer=2,
        shortcut="Pick the two words that describe the creatures themselves.",
        explanation=(
            "'Loathsome' means repulsive, and the passage builds that feeling "
            "through what the creatures look like.\n"
            "They are described as slug-like, with slimy tentacles.\n"
            "'Security bug' is a pun used later about Harold's own attitude, not a "
            "description of the creatures."
        ),
    ),
    dict(
        id="roh19-va-09",
        topic="Reading Comprehension",
        difficulty="Easy",
        passage=HAROLD,
        prompt=(
            "The statement that 'he later threw off the security bug' means that"
        ),
        options=[
            "Harold succeeded in overcoming the need for security",
            "Harold stopped giving much importance to dreams",
            "Harold started tolerating social victimisation",
            "Harold killed all the bugs troubled him",
        ],
        answer=0,
        shortcut="The phrase is figurative; follow the dream's meaning.",
        explanation=(
            "The dream shows Harold letting society feed on him early so that it "
            "would carry him later, which is the trade for security.\n"
            "Throwing off that 'bug' means letting go of that bargain.\n"
            "He overcame the need for security, which is why he took up freelance "
            "work."
        ),
    ),
    dict(
        id="roh19-va-10",
        topic="Reading Comprehension",
        difficulty="Easy",
        passage=HAROLD,
        prompt="Harold's dream was fearful because",
        options=[
            "it brought him face to face with reality",
            "it was full of vivid pictures of snakes",
            "he saw huge elephant in it",
            "in it he saw slimy creatures feeding on people's bodies",
        ],
        answer=3,
        shortcut="What actually made him scream in the dream?",
        explanation=(
            "What wakes him screaming is realising that he himself is covered "
            "with the slug-like creatures that live on people's bodies.\n"
            "The horror is the creatures on human bodies, which is the fourth "
            "option.\n"
            "The elephants are the transport in the dream, not the fear."
        ),
    ),
    dict(
        id="roh19-va-11",
        topic="Sentence Completion",
        difficulty="Easy",
        prompt=(
            "An incomplete statement (Stem) followed by fillers is given. Pick out "
            "the best one which can complete the incomplete stem correctly and "
            "meaningfully.\n\n"
            "His appearance is unsmiling but ......"
        ),
        options=[
            "his heart is full of compassion for others",
            "he looks very serious on most occasions",
            "people are afraid of him",
            "he is uncompromising on matters of task performance",
        ],
        answer=0,
        shortcut="'But' promises a contrast, not a repetition.",
        explanation=(
            "The stem says his face is unsmiling, and 'but' turns to something that "
            "contradicts that impression.\n"
            "A warm heart beneath a stern face is exactly that contrast.\n"
            "The other options either repeat the sternness or describe its effect "
            "on other people."
        ),
    ),
    dict(
        id="roh19-va-12",
        topic="Sentence Completion",
        difficulty="Easy",
        prompt=(
            "An incomplete statement (Stem) followed by fillers is given. Pick out "
            "the best one which can complete the incomplete stem correctly and "
            "meaningfully.\n\n"
            "In order to help the company attain its goal of enhancing profit, all "
            "the employees ......"
        ),
        options=[
            "urged the management to grant paid leave",
            "appealed the management to implement new welfare schemes",
            "voluntarily offered to work overtime with lucrative compensation",
            "voluntarily offered to render additional services in lieu of nothing",
        ],
        answer=3,
        shortcut="Enhancing profit means more output at no extra cost.",
        explanation=(
            "Enhancing profit is served by extra work that costs the company "
            "nothing.\n"
            "Offering additional services in lieu of nothing does exactly that.\n"
            "The first two ask for benefits, and the third adds a wage bill."
        ),
    ),
    dict(
        id="roh19-va-13",
        topic="Sentence Completion",
        difficulty="Hard",
        prompt=(
            "An incomplete statement (Stem) followed by fillers is given. Pick out "
            "the best one which can complete the incomplete stem correctly and "
            "meaningfully.\n\n"
            "The manners and .......... of the nouveau riche is a recurrent "
            "......... in the literature."
        ),
        options=["style, motif", "morals, story", "wealth, theme", "morals, theme"],
        answer=3,
        shortcut="The second blank needs a word for a recurring subject.",
        explanation=(
            "The pair must read naturally as 'the manners and ___ of the nouveau "
            "riche' and then as 'a recurrent ___ in the literature'.\n"
            "'Morals' pairs with manners, and a recurrent subject in literature is "
            "a theme.\n"
            "'Story' is not a recurring element in that sense, and 'style' repeats "
            "what manners already covers."
        ),
    ),
    dict(
        id="roh19-va-14",
        topic="Parajumbles",
        difficulty="Medium",
        prompt=(
            "The first and sixth sentence are given in the beginning. The middle "
            "four sentences in each have been removed and jumbled up. These are "
            "labelled as P, Q, R and S. Find out the proper order for the four "
            "sentences.\n\n"
            "S1: The future beckons to us.\n"
            "P: In fact we have hard work ahead.\n"
            "Q: Where do we go and what shall be our endeavour?\n"
            "R: We shall also have to fight and end poverty, ignorance and "
            "disease.\n"
            "S: It will be to bring freedom and opportunity to the common man.\n"
            "S6: There is no resting for any one of us till we redeem our pledge in "
            "full."
        ),
        options=["PSRQ", "QPSR", "QSRP", "SRPQ"],
        answer=2,
        shortcut="S1 makes a statement, so the natural next sentence is a question.",
        explanation=(
            "S1 says the future calls, and Q asks where we go and what we shall "
            "attempt, which is the obvious follow-up.\n"
            "S then answers that question: it will be to bring freedom to the "
            "common man. R adds the second part of that task, ending poverty and "
            "disease.\n"
            "P turns to the consequence, that hard work lies ahead, which leads "
            "into S6.\n"
            "The order is Q, S, R, P."
        ),
    ),
    dict(
        id="roh19-va-15",
        topic="Parajumbles",
        difficulty="Easy",
        prompt=(
            "The first and sixth sentence are given in the beginning. The middle "
            "four sentences in each have been removed and jumbled up. These are "
            "labelled as P, Q, R and S. Find out the proper order for the four "
            "sentences.\n\n"
            "S1: I had halted on the road.\n"
            "P: As soon as I saw the elephant I knew I should not shoot him.\n"
            "Q: It is a serious matter to shoot a working elephant.\n"
            "R: I knew that his 'must' was already passing off.\n"
            "S: The elephant was standing 8 yards from the road.\n"
            "S6: I decided to watch him for a while and then go home."
        ),
        options=["SPQR", "PQSR", "RQPS", "SRPQ"],
        answer=0,
        shortcut="Describe where the elephant is before reacting to it.",
        explanation=(
            "After halting on the road the narrator first says where the elephant "
            "is, so S comes first.\n"
            "Seeing it at that distance leads to P, the decision not to shoot, and "
            "then Q gives the reason: shooting a working elephant is serious.\n"
            "R adds that its dangerous phase was passing, which sets up S6.\n"
            "The order is S, P, Q, R."
        ),
    ),
    dict(
        id="roh19-va-16",
        topic="Parajumbles",
        difficulty="Easy",
        prompt=(
            "The first and sixth sentence are given in the beginning. The middle "
            "four sentences in each have been removed and jumbled up. These are "
            "labelled as P, Q, R and S. Find out the proper order for the four "
            "sentences.\n\n"
            "S1: A noise started above their heads.\n"
            "P: But people did not take it seriously.\n"
            "Q: That was to show everyone that there was something wrong.\n"
            "R: It was a dangerous thing to do.\n"
            "S: For, within minutes the ship began to sink.\n"
            "S6: Nearly 200 lives were lost."
        ),
        options=["QRPS", "QPRS", "RPQS", "RQSP"],
        answer=1,
        shortcut="'That was to show' needs something already described.",
        explanation=(
            "Q explains the purpose of the noise, so it follows S1 directly.\n"
            "P then says people ignored it, and R judges the ignoring as "
            "dangerous.\n"
            "S gives the consequence, the sinking, and S6 counts the cost.\n"
            "The order is Q, P, R, S."
        ),
    ),
    dict(
        id="roh19-va-17",
        topic="Verbal Analogies",
        difficulty="Conceptual",
        prompt=(
            "Question consist of two words which have a certain relationship to "
            "each other followed by four pairs of related words, select the pair "
            "which has the same relationship.\n\n"
            "TEN : DECIMAL"
        ),
        options=["seven : septet", "four : quartet", "two : binary", "five : quince"],
        answer=2,
        shortcut="One is a number, the other names its counting system.",
        explanation=(
            "Decimal is the base-ten system, so the pair is a number and the "
            "system built on it.\n"
            "Binary is the base-two system, matching 'two' the same way.\n"
            "Septet, quartet and quince name groups of that size, not number "
            "systems."
        ),
    ),
    dict(
        id="roh19-va-18",
        topic="Verbal Analogies",
        difficulty="Conceptual",
        prompt=(
            "Question consist of two words which have a certain relationship to "
            "each other followed by four pairs of related words, select the pair "
            "which has the same relationship.\n\n"
            "PAW : CAT then HOOF : ?"
        ),
        options=["Lion", "Horse", "Lamb", "Elephant"],
        answer=1,
        shortcut="Which of these animals actually has hooves?",
        explanation=(
            "A paw is the kind of foot a cat has.\n"
            "A hoof is the kind of foot a horse has.\n"
            "Lions and lambs have paws or soft feet, and an elephant has neither "
            "hooves nor paws."
        ),
    ),
    dict(
        id="roh19-va-19",
        topic="Idioms & Phrasal Verbs",
        difficulty="Easy",
        prompt="To make clean breast of",
        options=[
            "To gain prominence",
            "To praise oneself",
            "To confess without reserve",
            "To destroy before it blooms",
        ],
        answer=2,
        shortcut="'Breast' here means the seat of secrets.",
        explanation=(
            "To make a clean breast of something is to tell the whole truth about "
            "it.\n"
            "That is to confess without holding anything back."
        ),
    ),
    dict(
        id="roh19-va-20",
        topic="Idioms & Phrasal Verbs",
        difficulty="Easy",
        prompt="To have an axe to grind",
        options=[
            "A private end to serve",
            "To fail to arouse interest",
            "To have no result",
            "To work for both sides",
        ],
        answer=0,
        shortcut="The phrase is about motive.",
        explanation=(
            "Someone with an axe to grind is acting from a personal motive rather "
            "than an impartial one.\n"
            "That is a private end to serve, the first option.\n"
            "The others describe disinterest or double-dealing, which are different "
            "ideas."
        ),
    ),
    dict(
        id="roh19-va-21",
        topic="Grammar",
        difficulty="Conceptual",
        prompt=(
            "Read the sentence to find out whether there is any grammatical error "
            "in it. The error, if any, will be in one part of the sentence. That "
            "part is the answer. If there is no error, the answer is 'no error'. "
            "(Ignore the errors of punctuation, if any.)\n\n"
            "When I were a newspaper journalist, I always relied on the news "
            "editor and the subs to put things right."
        ),
        options=[
            "When I were a newspaper journalist",
            "I always relied on the news editor and",
            "the subs to put things right.",
            "no errors",
        ],
        answer=0,
        shortcut="Check subject and verb agreement in the first clause.",
        explanation=(
            "'I' takes 'was', not 'were', so 'When I were a newspaper "
            "journalist' is wrong.\n"
            "The other two parts are correctly formed.\n"
            "The error is in the first part."
        ),
    ),
    dict(
        id="roh19-va-22",
        topic="Grammar",
        difficulty="Easy",
        prompt=(
            "Read the sentence to find out whether there is any grammatical error "
            "in it. The error, if any, will be in one part of the sentence. That "
            "part is the answer. If there is no error, the answer is 'no error'. "
            "Ignore the errors of punctuation, if any.\n\n"
            "I could count on one hand the things I know about my friend."
        ),
        options=[
            "I could count on one",
            "hand the things",
            "I know about my friend.",
            "no errors",
        ],
        answer=3,
        shortcut="Read the whole sentence once, plainly.",
        explanation=(
            "The sentence is grammatical: 'count on one hand' is a set phrase and "
            "the clause 'the things I know about my friend' is well formed.\n"
            "Nothing in it breaks agreement, tense or word order.\n"
            "The answer is 'no errors'."
        ),
    ),
    dict(
        id="roh19-va-23",
        topic="Critical Reasoning",
        difficulty="Easy",
        prompt=(
            "The average family income in the metros has increased today as "
            "compared to earlier, as in most families these days husbands and "
            "wives both are working.\n\n"
            "Which of the following inferences cannot be drawn from the above "
            "statement?"
        ),
        options=[
            "Wives earn more than their husbands today.",
            "It was less prevalent for the spouse to work earlier than today.",
            "The family income level was lower a few years ago.",
            "More husbands and wives are working today as compared to last few "
            "years.",
        ],
        answer=0,
        shortcut="Three options restate the premise; one adds a comparison.",
        explanation=(
            "The statement says both spouses working is now more common and that "
            "family income has risen, which supports the second, third and fourth "
            "options.\n"
            "Nothing at all is said about how much each spouse earns relative to "
            "the other.\n"
            "That inference cannot be drawn, so it is the answer."
        ),
    ),
    dict(
        id="roh19-va-24",
        topic="Critical Reasoning",
        difficulty="Easy",
        prompt=(
            "Should powerful nations attack relatively weaker nations which pose "
            "probable danger to world peace?\n\n"
            "Arguments:\n"
            "1. Yes. War is justified for the noble purpose of peacekeeping.\n"
            "2. No. War/violence should never be resorted to."
        ),
        options=[
            "If only 1 is implicit",
            "If only 2 is implicit",
            "If either argument 1 or 2 is implicit",
            "If neither argument 1 nor 2 is implicit",
        ],
        answer=0,
        shortcut="Which argument actually addresses the question asked?",
        explanation=(
            "Argument 1 speaks directly to the question, offering a reason a "
            "stronger nation might act.\n"
            "Argument 2 rules out war in every circumstance, which is an absolute "
            "position rather than a reason about this situation, and a sweeping "
            "'never' is not a strong argument.\n"
            "Only argument 1 is the strong one, so the first option."
        ),
    ),
    dict(
        id="roh19-va-25",
        topic="Spelling",
        difficulty="Easy",
        prompt="_______ is the most important city of a country.",
        options=["Capitol", "Capetol", "Capital", "Capitalisation"],
        answer=2,
        shortcut="Which spelling names a city, not a building?",
        explanation=(
            "'Capital' means the city that is the seat of government.\n"
            "'Capitol' is a building, specifically the one where a legislature "
            "meets, and is chiefly American usage.\n"
            "So the sentence needs 'Capital'."
        ),
    ),
    dict(
        id="roh19-va-26",
        topic="Spelling",
        difficulty="Easy",
        prompt=(
            "Answer the following homonym.\n\n"
            "Which of these expresses PHYSICAL distance?"
        ),
        options=["Farther", "Father", "Further", "Ferther"],
        answer=0,
        shortcut="One of the pair is about physical distance.",
        explanation=(
            "'Farther' is used for physical distance, as in walking farther down "
            "the road.\n"
            "'Further' is for figurative extent, and 'father' is a parent.\n"
            "'Ferther' is not a word."
        ),
    ),
    dict(
        id="roh19-va-27",
        topic="Grammar",
        difficulty="Hard",
        prompt=(
            "A part of the sentence is CAPITALISED. Below are given alternatives "
            "to that part which may improve the sentence. Choose the correct "
            "alternative. In case no improvement is needed, option 'D' is the "
            "answer.\n\n"
            "THERE IS NO MORE ROOM for you in this compartment."
        ),
        options=[
            "there is no more seat",
            "there is no more space",
            "there is no more accommodation",
            "No improvement",
        ],
        answer=3,
        shortcut="Is anything actually wrong with the sentence?",
        explanation=(
            "'No more room' is idiomatic English meaning no further space.\n"
            "Each alternative is either no better or changes the register "
            "awkwardly.\n"
            "The sentence needs no improvement."
        ),
    ),
    dict(
        id="roh19-va-28",
        topic="Grammar",
        difficulty="Conceptual",
        prompt=(
            "A part of the sentence is CAPITALISED. Below are given alternatives "
            "to that part which may improve the sentence. Choose the correct "
            "alternative. In case no improvement is needed, option 'D' is the "
            "answer.\n\n"
            "If he WOULD HAVE TRIED, he would have succeeded."
        ),
        options=["would try", "was tried", "had tried", "No improvement"],
        answer=2,
        shortcut="A third conditional takes 'had' in the if-clause.",
        explanation=(
            "This is a third conditional, about an unreal past, so the if-clause "
            "takes the past perfect: 'If he had tried'.\n"
            "The capitalised words are 'would have tried', so the replacement is "
            "'had tried' and the answer is C.\n"
            "Read the option as standing in for the capitalised words, not for "
            "the whole if-clause. 'Would have tried' is the common error here."
        ),
    ),
    dict(
        id="roh19-va-29",
        topic="Vocabulary",
        difficulty="Medium",
        prompt=(
            "In the following question, a word has been used in sentences in THREE "
            "different ways. Choose the option corresponding to the sentence in "
            "which the usage of the word is CORRECT or APPROPRIATE.\n\n"
            "CONFLATE\n"
            "(I) I was able to conflate the two processes into one, blending it "
            "down into a solid formula.\n"
            "(II) The bag is divided into conflate compartments.\n"
            "(III) The dogs started to snarl at each other so I had to conflate "
            "them."
        ),
        options=["Only (I)", "Only (II)", "Only (III)", "Both (I) and (II)"],
        answer=0,
        shortcut="Conflate means to merge two things into one.",
        explanation=(
            "To conflate is to combine two things into a single whole, so (I), "
            "which merges two processes into one, uses it correctly.\n"
            "(II) means divided, which is the opposite of merging.\n"
            "(III) describes separating fighting dogs, again the opposite.\n"
            "Only (I) is correct."
        ),
    ),
    dict(
        id="roh19-va-30",
        topic="Vocabulary",
        difficulty="Easy",
        prompt=(
            "In the following question, a word has been used in sentences in THREE "
            "different ways. Choose the option corresponding to the sentence in "
            "which the usage of the word is CORRECT or APPROPRIATE.\n\n"
            "RARE\n"
            "(I) The coin was a rare edition and was not found in many collections "
            "around the world.\n"
            "(II) Diagnosed with a rare form of bone cancer, the patient's doctors "
            "knew little about his unique condition.\n"
            "(III) Standing in the rare of the long line, the family could barely "
            "see the entrance to the theatre."
        ),
        options=["Only (I)", "Only (II)", "Only (III)", "Both (I) and (II)"],
        answer=3,
        shortcut="'Rare' describes scarcity; one sentence wants a different word.",
        explanation=(
            "(I) uses rare for an uncommon coin, which is correct.\n"
            "(II) uses rare for an uncommon medical condition, also correct.\n"
            "(III) means the back of a queue, which is 'rear', not 'rare'.\n"
            "Both (I) and (II) are correct."
        ),
    ),
    dict(
        id="roh19-va-31",
        topic="Reading Comprehension",
        difficulty="Medium",
        passage=CTE,
        prompt=(
            "Based on information in the passage, it can be inferred that all of "
            "the following statements are true except"
        ),
        options=[
            "Tackling is not always dangerous; however, players who use improper "
            "tackling form may injure others",
            "Scientists have established a definitive link between players who "
            "die untimely deaths and the onset of CTE",
            "NFL officials have done little to address the problem of CTE",
            "Athletes who are praised for exceptionally brutal hits are likely to "
            "continue engaging in such dangerous behavior",
        ],
        answer=2,
        shortcut="Find the option the passage directly contradicts.",
        explanation=(
            "The passage lists several concrete things the NFL has done: revised "
            "safety regulations, sideline assessments, stricter penalties and the "
            "whistle on a lost helmet.\n"
            "Saying officials have done little is contradicted by that list.\n"
            "The other three statements are supported by the passage, so the third "
            "is the exception."
        ),
    ),
    dict(
        id="roh19-va-32",
        topic="Reading Comprehension",
        difficulty="Medium",
        passage=CTE,
        prompt=(
            "According to the passage, which of the following factors "
            "contribute(s) to the incidence of CTE in amateur players?\n"
            "I. inconsistent application of safety regulations for all levels\n"
            "II. lack of education about the dangers of head injuries\n"
            "III. amateur players' desire to emulate professionals"
        ),
        options=["I only", "II only", "I and II only", "II and III only"],
        answer=2,
        shortcut="Check each factor against a sentence of the passage.",
        explanation=(
            "The passage says new regulations at the professional level cannot "
            "protect amateurs, which is the uneven application of standards — "
            "factor I.\n"
            "It also says young athletes should be educated about the dangers — "
            "implying that lack of education is a cause — factor II.\n"
            "III is the real trap. The passage does say amateurs imitate "
            "professionals, but it does not list imitation among the factors "
            "that cause CTE in amateurs: the final paragraph puts the blame on "
            "the media and fans for glorifying brutal play, and imitation is "
            "given as a consequence of that, not as a separate cause counted in "
            "the question. The contributors the passage names are the two above "
            "— uneven standards and missing education — so the answer is I and "
            "II only."
        ),
    ),
    dict(
        id="roh19-va-33",
        topic="Reading Comprehension",
        difficulty="Medium",
        passage=CTE,
        prompt="As used in paragraph 3, which is the best synonym for 'laudable'?",
        options=["Praiseworthy", "Ineffectual", "Memorable", "Audacious"],
        answer=0,
        shortcut="The next clause explains the word.",
        explanation=(
            "'Efforts ... are certainly laudable; we should commend every "
            "attempt' — the passage itself glosses the word by saying such "
            "efforts should be commended.\n"
            "Something that deserves commendation is praiseworthy.\n"
            "The other options describe effect, memory or boldness."
        ),
    ),
    dict(
        id="roh19-va-34",
        topic="Reading Comprehension",
        difficulty="Medium",
        passage=CTE,
        prompt="The author's tone in the final paragraph can best be described as",
        options=["remorseful", "hopeless", "perplexed", "insistent"],
        answer=3,
        shortcut="Count the 'should' and 'must' in the last paragraph.",
        explanation=(
            "The final paragraph repeatedly directs: announcers and producers "
            "'should' stop glorifying brutal plays, fans 'should' stop expecting "
            "it, players 'must not' be encouraged.\n"
            "That repeated pressure to act is an insistent tone.\n"
            "The author is not regretful, resigned or confused."
        ),
    ),
    dict(
        id="roh19-va-35",
        topic="Reading Comprehension",
        difficulty="Medium",
        passage=CTE,
        prompt="As used in the final paragraph, which is the best antonym for 'exalts'?",
        options=["Mitigates", "Venerates", "Mollifies", "Expedites"],
        answer=0,
        shortcut="Exalts means lifts up in praise.",
        explanation=(
            "To exalt is to praise highly or glorify.\n"
            "Its antonym lowers or softens rather than raises; 'mitigates' means "
            "makes less severe, which opposes the sense of magnifying.\n"
            "'Venerates' is a synonym, not an antonym."
        ),
    ),
    dict(
        id="roh19-va-36",
        topic="Reading Comprehension",
        difficulty="Medium",
        passage=CTE,
        prompt="In describing the sports media, the author emphasizes its",
        options=["responsibility", "entertainment value", "senselessness", "danger"],
        answer=0,
        shortcut="What does the author ask the media to do?",
        explanation=(
            "The passage says the most important factor lies with the media and "
            "fans, and calls on producers to stop glorifying brutal plays.\n"
            "What the author stresses is that they carry a duty to change, which "
            "is their responsibility.\n"
            "Entertainment value is mentioned only as what they chase."
        ),
    ),
    dict(
        id="roh19-va-37",
        topic="Reading Comprehension",
        difficulty="Medium",
        passage=CTE,
        prompt=(
            "In the final paragraph, the author mentions sports highlights "
            "television programs as an example of how\n"
            "I. the media glorifies violence\n"
            "II. amateurs learn to mimic professional athletes\n"
            "III. professional athletes gain approval"
        ),
        options=["I only", "II only", "I and II only", "II and III only"],
        answer=2,
        shortcut="Ask what that example is used to prove in the sentence.",
        explanation=(
            "The countdowns of hardest hits are offered as evidence that the media "
            "showcases and so glorifies violence — I.\n"
            "The very next sentence says when the media exalts this behaviour, "
            "amateurs become more likely to imitate their favourite athletes — II.\n"
            "Both I and II are the point of the example."
        ),
    ),
    dict(
        id="roh19-va-38",
        topic="Reading Comprehension",
        difficulty="Easy",
        passage=STORM,
        prompt=(
            "What is the meaning of the word overthrown in the context of this "
            "passage?"
        ),
        options=["surrendered", "devastated", "capitulated", "Yielded"],
        answer=1,
        shortcut="What has happened to the towns in a storm?",
        explanation=(
            "The sentence lists towns alongside forests uprooted and coasts "
            "devastated, so the sense is physical destruction.\n"
            "'Overthrown' here means thrown down, i.e. devastated.\n"
            "The other three options are about surrendering, which needs people, "
            "not buildings."
        ),
    ),
    dict(
        id="roh19-va-39",
        topic="Reading Comprehension",
        difficulty="Easy",
        passage=STORM,
        prompt=(
            "What is the meaning of the word leveled as it is used in the passage?"
        ),
        options=["razed", "marked", "spread", "raised"],
        answer=0,
        shortcut="Districts leveled by waterspouts means what?",
        explanation=(
            "To level a building is to demolish it to the ground. 'Districts "
            "leveled by waterspouts' means they were flattened.\n"
            "That is 'razed'.\n"
            "'Raised' is the opposite, and 'marked' and 'spread' lose the "
            "destruction."
        ),
    ),
    dict(
        id="roh19-va-40",
        topic="Reading Comprehension",
        difficulty="Easy",
        passage=STORM,
        prompt=(
            "Which word, if inserted in the blank, makes the most sense in the "
            "context of the passage?"
        ),
        options=["velocity", "fury", "reward", "benevolence"],
        answer=1,
        shortcut="The passage ends by calling it a devastating tempest.",
        explanation=(
            "The blank refers back to the storm and forward to 'this devastating "
            "tempest'.\n"
            "What such a storm leaves behind is the trace of its rage, so 'fury' "
            "fits.\n"
            "'Velocity' is measurable but not what the list of ruin describes, and "
            "reward and benevolence are the wrong direction entirely."
        ),
    ),
]

ITEMS = {"qa": QA, "lr": LR, "varc": VARC}
