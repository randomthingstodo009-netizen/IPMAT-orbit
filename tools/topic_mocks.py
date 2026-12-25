"""Build the Topic Mocks: previous-year questions, grouped by topic.

What this is
------------
A topic mock is every genuine previous-year question this bank owns on one
topic, in one set, with the paper and year printed against each question. It
answers "show me every Percentages question IIM has ever asked" -- the thing a
student does before a topic test.

What it is NOT
--------------
It does not invent, retype or paraphrase anybody's questions, and it does not
copy them from another site. Each set is built by reading the previous-year
papers already in `src/mock-data.js` and looking up which paper asked each
question. That lookup is the whole trick: the bank has always known which paper
a question came from, because papers carry `questionIds`; it just was not being
used to group anything.

Honesty rules this module enforces
----------------------------------
1. A set only ever contains questions from `previous year` papers. Pattern
   mocks, practice sets and the topic drills are NOT previous-year questions,
   however similar they look, and must never appear here.
2. The count printed on the card is the count that ships. The first draft of
   this feature printed 30 for Percentages and shipped 15, because the builder
   overrode `questionCount` after the fact. `verify()` re-derives every number
   from the question list and fails on a disagreement.
3. Coverage is reported, not implied. We own Indore 2019-2026 and Rohtak
   2019/2020 and JIPMAT 2021–2026. CAT includes only the checked-in source
   records; partial extracts and unavailable slots/years are disclosed in the
   app. We do NOT own checked and catalogued IIM Bangalore DBE or IIM Kozhikode
   BMS PYQ banks, so their pattern mocks are never mislabeled as actual PYQs.

Run:  python3 tools/topic_mocks.py           # write
      python3 tools/topic_mocks.py --check   # verify only
"""

from __future__ import annotations

import argparse
import json
import re
import subprocess
import sys
from collections import Counter, OrderedDict, defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "src" / "mock-data.js"

# Short, because this becomes an area tile on the QA catalogue: a long name
# wraps the tile and crowds the count next to it. The explanation belongs
# in the blurb, which is rendered underneath.
GROUP_NAME = "Topic Mocks"

# --------------------------------------------------------------------------- #
# Which previous-year questions belong to which arithmetic topic.
#
# The bank's topic vocabulary is not the vocabulary a student uses. A question
# is filed under "Arithmetic - Percentages" (a builder's compound label) or
# under the bare "Percentages" (an older paper's label), and a student looking
# for "every percentage question" means both. Each entry below is therefore a
# list of bank labels, matched exactly, and every label in the bank's arithmetic
# family is accounted for below -- `verify()` fails if a future paper introduces
# an arithmetic label that belongs to no topic, so the shelf cannot silently
# start losing questions.
# --------------------------------------------------------------------------- #
# The bank labels the same topic in several ways. A sample of what it actually
# contains: "Compound interest" AND "Compound Interest" AND
# "Simple & Compound Interest"; "Time, speed and distance" AND
# "Speed Time & Distance" AND "Arithmetic — Speed, Time & Distance". Matching
# label strings exactly therefore looked correct and silently dropped real
# previous-year questions -- 3 compound-interest and 6 speed-distance questions
# were missing from the first build. Matching is therefore on a NORMALISED key:
# the compound "Arithmetic — X" prefix is stripped, case and punctuation are
# flattened, and a few spellings are folded together. Every label in the bank's
# arithmetic family must then match exactly one topic, and `verify()` fails if
# one matches none.
# --------------------------------------------------------------------------- #

# The topic families this shelf is for. A key is arithmetic if it names one of
# these, and the list is deliberately explicit: "arithmetic" appearing in a
# compound label is not the test, because "Arithmetic — Percentages" and
# "Percentages" have to land in the same place.
ARITHMETIC_KEY_WORDS = (
    "percentage", "profit loss", "ratio proportion", "average", "interest",
    "speed", "time work", "mixture", "partnership", "hcf", "lcm", "clock",
    "arithmetic", "simplification",
)

# Algebra. Which topics belong here is not obvious: "Sets" is counting, which is
# combinatorial, and sits with Permutation & Combination rather than with
# quadratics. Matrices, determinants and trigonometry are examined algebra but
# are taught as separate chapters, so they are kept apart too. The line drawn
# here is "the algebra IPMAT actually asks", and every arithmetic-family label is
# accounted for by one section or the other -- `verify()` fails on an orphan.
ALGEBRA_KEY_WORDS = (
    "logarithm", "sequences and series", "progression", "quadratic",
    "polynomial", "functions", "inequalit", "modulus", "binomial",
    "linear equations", "indices", "factorisation", "rational functions",
    "algebra",
)

# Geometry is examined as measurement: triangles, circles and polygons, plus
# coordinate work, trigonometry and solids. It is kept apart from arithmetic
# because a student revising geometry is not revising percentages.
GEOMETRY_KEY_WORDS = (
    "geometry", "triangle", "circle", "mensuration", "trigonometry",
    "heights and distances", "solid", "straight line", "coordinate",
)

# Verbal ability. Everything the paper files as VARC, plus the two labels the
# Rohtak paper uses for the same work ("spelling" sits with grammar here).
VARC_KEY_WORDS = (
    "reading comprehension", "vocabulary", "idioms", "para jumble", "parajumble",
    "jumble", "sentence correction", "error correction", "sentence completion",
    "paragraph completion", "word usage", "grammar", "spelling",
    "verbal analogies", "conversation analysis", "critical reasoning",
)

# Logical reasoning and data interpretation. A Rohtak LR block is its own
# section on that paper, so it gets its own shelf rather than being folded into
# verbal ability.
LRDI_KEY_WORDS = (
    "arrangement", "syllogism", "statement", "coding", "blood relation",
    "miscellaneous",
    "direction", "ranking", "input and output", "analogy", "logical sequence",
    "data sufficiency", "dices and cubes", "mathematical operations",
    "miscellaneous", "logical reasoning",
)

# A bar chart is as much a printed data set as a pie chart, and JIPMAT 2023 and
# 2024 both file one inside the reasoning section; without this the chart's
# questions belong to no shelf at all.
DATA_KEY_WORDS = ("data interpretation", "pie chart", "tabular data",
                  "bar graph", "bar chart")

NUMBER_KEY_WORDS = ("number system", "number theory", "divisibility", "sets")

MODERN_KEY_WORDS = (
    "permutation", "probability", "matrices", "statistics",
)

# Keys that LOOK like they belong to a section but do not. "Logical Sequence"
# is a verbal ordering question, not a series; matching on the bare word
# "sequence" filed five Rohtak verbal questions under Algebra.
NOT_ALGEBRA = {"logical sequence", "series completion"}


def is_arithmetic_key(key):
    """Is this normalised topic key an arithmetic topic?"""
    return any(word in str(key) for word in ARITHMETIC_KEY_WORDS)


def is_algebra_key(key):
    """Is this normalised topic key an algebra topic?"""
    if str(key) in NOT_ALGEBRA:
        return False
    return any(word in str(key) for word in ALGEBRA_KEY_WORDS)


def is_geometry_key(key):
    """Is this normalised topic key a geometry topic?"""
    return any(word in str(key) for word in GEOMETRY_KEY_WORDS)


def is_varc_key(key):
    """Is this normalised topic key a verbal-ability topic?"""
    return any(word in str(key) for word in VARC_KEY_WORDS)


def is_lrdi_key(key):
    """Is this normalised topic key a logical-reasoning topic?"""
    return any(word in str(key) for word in LRDI_KEY_WORDS)


def is_number_key(key):
    """Is this normalised topic key a number-system or set-theory topic?"""
    return any(word in str(key) for word in NUMBER_KEY_WORDS)


def is_modern_key(key):
    """Is this normalised topic key a modern-maths topic?"""
    return any(word in str(key) for word in MODERN_KEY_WORDS)


def is_data_key(key):
    """Is this normalised topic key a data-interpretation topic?"""
    return any(word in str(key) for word in DATA_KEY_WORDS)


def topic_key(label):
    """Normalise a bank topic label to a stable comparison key.

    'Arithmetic — Speed, Time & Distance', 'Speed Time & Distance' and
    'Time, speed and distance' all reduce to 'speed time distance', so one
    topic can own all three spellings without listing them.
    """
    text = str(label or "").lower()
    text = re.sub(r"^arithmetic\s*[\u2014\u2013-]\s*", "", text)   # builder prefix
    text = text.replace("&", " and ")
    text = re.sub(r"[^a-z0-9]+", " ", text)
    return " ".join(text.split())


# Spelling folds applied AFTER topic_key(). Left side is what the bank says,
# right side is the key the topic is filed under. Every one of these was seen in
# the previous-year papers.
KEY_FOLDS = {
    "time speed distance": "speed time distance",
    "time speed and distance": "speed time distance",
    "speed time and distance": "speed time distance",
    "simple and compound interest": "simple compound interest",
    "compound interest": "simple compound interest",
    "interest si and ci": "simple compound interest",
    "interest": "simple compound interest",
    "ratio and proportion": "ratio proportion",
    "ratio proportion and variation": "ratio proportion",
    "profit and loss": "profit loss",
    "percentages and p and l": "percentages profit loss overlap",
    "percentages and overlap": "percentages profit loss overlap",
    "time and work": "time work",
    "time work and pipes": "time work",
    "time work and wages": "time work",
    "mixtures and alligations": "mixtures",
    "mixture and alligation": "mixtures",
    "averages mixtures and alligations": "averages",
    "averages": "averages",
    "hcf and lcm": "hcf lcm",
    "clocks and calendar": "clocks and calendar",
    "clock and calendar": "clocks and calendar",
    # Algebra. The bank spells these several ways in the 2026 paper and the
    # Rohtak papers in particular.
    "progression and series": "sequences and series",
    "progressions": "sequences and series",
    "progression": "sequences and series",
    "sequences series": "sequences and series",
    "sequences and series": "sequences and series",
    "progressions infinite gp": "sequences and series",
    "quadratic equations": "quadratic equations",
    "quadratic equation": "quadratic equations",
    "polynomials": "polynomials",
    "polynomial": "polynomials",
    "functions": "functions",
    "functions and graphs": "functions",
    "function": "functions",
    "logarithms": "logarithms",
    "logarithm": "logarithms",
    "inequalities": "inequalities",
    "inequalities and modulus": "inequalities",
    "inequality": "inequalities",
    "modulus": "modulus",
    "binomial theorem": "binomial theorem",
    "binomial": "binomial theorem",
    "linear equations": "linear equations",
    "linear equation": "linear equations",
    "indices": "indices",
    "factorisation": "factorisation",
    "rational functions": "rational functions",
    "rational function": "rational functions",
    "algebra": "algebra",
    # Arithmetic simplification. The 2019 Rohtak paper files its symbol-
    # substitution questions under plain "Simplification", which is BODMAS work
    # on numbers rather than algebra.
    "simplification": "simplification",
    # Geometry. "geometry circles" is the 2019 paper's own spelling for what the
    # later papers file as circles, so both keys resolve to the Circles topic.
    "geometry circles": "circles",
    "circle": "circles",
    # Verbal ability. The Rohtak papers spell several of these with a space and
    # the Indore papers with a hyphen, and one paper writes "parajumbles".
    "parajumbles": "para jumbles",
    "para jumble": "para jumbles",
    "idiom and phrasal verbs": "idioms and phrases",
    "idioms and phrasal verbs": "idioms and phrases",
    "idiom": "idioms and phrases",
    # JIPMAT 2021 files a handful of questions with "and" where the Indore and
    # Rohtak papers use an ampersand. Without these six folds the questions sat
    # on no shelf at all, and the shelves-only gate said so.
    "triangles and polygons": "triangles and polygons",
    "hcf lcm and number properties": "hcf lcm",
    "profit loss and discount": "profit loss",
    "mixtures and alligation": "mixtures",
    "ranking and directions": "ranking",
    "grammar and usage": "grammar and usage",
    # A JIPMAT 2021 question that turns a symbol into an operator is filed by its
    # paper under "Mathematical Operations", which is the same BODMAS work the
    # Rohtak papers call Simplification. The rules of operation are applied in a
    # fixed order in both.
    "mathematical operations": "simplification",
    # JIPMAT 2021/2022 use these names for skills the shelf already has a home
    # for. Without the folds the questions existed in the bank and on no shelf,
    # which is the one thing the topic shelves exist to prevent.
    "identities": "algebra",            # algebraic identities (a^2 - b^2 and the like)
    "dice and cubes": "dices and cubes",
    "dices and cubes": "dices and cubes",
    "puzzles": "puzzles",
    "venn diagram": "sets",             # "which diagram shows these three sets"
    "sets and venn diagrams": "sets",
    "odd one out": "odd one out",       # classification: pick the term that does not fit
    "parts of speech": "parts of speech",
    "active and passive": "active and passive",
    "active and passive voice": "active and passive",
    "direct and indirect": "direct and indirect",
    "direct and indirect speech": "direct and indirect",
    "grammatical error": "grammatical error",
    "subject verb agreement": "grammatical error",   # one faulty word in a sentence
    "synonym": "synonyms",
    "antonym": "antonyms",
    # "Definition" is the papers' name for a word-in-context item: a sentence
    # with an underlined word and four meanings to choose from. That is
    # vocabulary, and filing it anywhere else left the question on no shelf at
    # all -- which is the one thing a shelf must not do.
    "definition": "vocabulary",
    "phrases": "idioms and phrases",
    "figures of speech": "vocabulary",
    # Logical reasoning and data interpretation.
    "arrangement": "arrangements",
    "statements and assumptions": "statement and conclusion",
    "statement and assumptions": "statement and conclusion",
    "verbal analogies": "analogy",
    "blood relations": "blood relation",
}

# One topic -> the normalised keys that belong to it. A topic can own several
# keys, and a key can appear under more than one topic only where the bank's
# own label genuinely covers both (percentages/profit-loss overlap).
ARITHMETIC_TOPICS = OrderedDict([
    ("Percentages", {
        "blurb": "Successive change, price and consumption, election margins, "
                 "and percentage of a percentage.",
        "keys": ["percentages", "percentages profit loss overlap"],
    }),
    ("Profit, Loss & Discount", {
        "blurb": "Cost and selling price, mark-up and discount, and the "
                 "dishonest-dealer question in its several disguises.",
        "keys": ["profit loss", "percentages profit loss overlap"],
    }),
    ("Ratio, Proportion & Variation", {
        "blurb": "Ratios that have to be chained, part-to-whole splits, and "
                 "the proportionality questions.",
        # A 2025 paper files an ascending-order question on what happens to a
        # set of fractions when the same number is added to each numerator and
        # denominator under "Fractions". What it is really asking is how a part
        # compares with its whole, which is this topic, and it is the only place
        # in these papers that files the label at all.
        "keys": ["ratio proportion", "fractions"],
    }),
    ("Averages", {
        "blurb": "Average of a group that gains a member, weighted averages, "
                 "and the alligation cross.",
        "keys": ["averages"],
    }),
    ("Simple & Compound Interest", {
        "blurb": "SI and CI, the difference between them over two years, and "
                 "instalments.",
        "keys": ["simple compound interest"],
    }),
    ("Speed, Time & Distance", {
        "blurb": "Relative speed, trains, boats and streams, and the circular "
                 "track.",
        "keys": ["speed time distance"],
    }),
    ("Time, Work & Pipes", {
        "blurb": "Rates adding, work left unfinished, pipes filling and "
                 "emptying together, and wages.",
        "keys": ["time work"],
    }),
    ("Mixtures & Alligation", {
        "blurb": "Replacement, milk and water, and the two-vessel transfer.",
        "keys": ["mixtures"],
    }),
    ("HCF, LCM & Number Properties", {
        "blurb": "Highest common factor, lowest common multiple, and the "
                 "remainder questions built on them.",
        "keys": ["hcf lcm"],
    }),
    ("Clocks & Calendar", {
        "blurb": "Angle between the hands, and the calendar questions on odd "
                 "days and repeating dates.",
        "keys": ["clocks and calendar"],
    }),
    ("Simplification", {
        "blurb": "BODMAS, symbol substitution and the arithmetic that has to be "
                 "done in the right order.",
        "keys": ["simplification"],
    }),
])

# Algebra, topic by topic. Same shape as ARITHMETIC_TOPICS: the bank's label
# family per topic, folded onto normalised keys.
ALGEBRA_TOPICS = OrderedDict([
    ("Logarithms", {
        "blurb": "Laws of logs, change of base, and log equations that have to "
                 "be converted before they can be solved.",
        "keys": ["logarithms"],
    }),
    ("Sequences & Series", {
        "blurb": "APs and GPs, the terms they share, and sums to n or to "
                 "infinity.",
        "keys": ["sequences and series"],
    }),
    ("Quadratic Equations", {
        "blurb": "Roots, the discriminant, and the sum and product of roots.",
        "keys": ["quadratic equations"],
    }),
    ("Polynomials", {
        "blurb": "Remainder and factor theorems, and the behaviour of higher "
                 "degree expressions.",
        "keys": ["polynomials"],
    }),
    ("Functions & Graphs", {
        "blurb": "Domain and range, composition, and reading a function off its "
                 "graph.",
        "keys": ["functions", "rational functions"],
    }),
    ("Inequalities & Modulus", {
        "blurb": "Solving inequalities, and modulus as distance on the number "
                 "line.",
        "keys": ["inequalities", "modulus"],
    }),
    ("Binomial Theorem", {
        "blurb": "General term, a particular coefficient, and the middle term.",
        "keys": ["binomial theorem"],
    }),
    ("Linear Equations", {
        "blurb": "Systems in two or three unknowns, and the conditions for a "
                 "unique, none or infinite solution set.",
        "keys": ["linear equations"],
    }),
    ("Indices & Surds", {
        "blurb": "Powers, roots, and simplifying surds.",
        "keys": ["indices", "surds"],
    }),
    ("Factorisation", {
        "blurb": "Splitting an expression, and the identities that do it.",
        "keys": ["factorisation"],
    }),
    # The bank uses the bare label "Algebra" for a question it could not file
    # more finely. It is a real previous-year question, so it gets a set rather
    # than being dropped -- the one thing this shelf must not do.
    ("General Algebra", {
        "blurb": "Algebra questions the paper filed without a finer topic.",
        "keys": ["algebra"],
    }),
])

# Geometry, topic by topic. "geometry" is the papers' bare label for a
# measurement question they did not file more finely, and it gets its own topic
# for the same reason General Algebra does: it is a real previous-year question,
# and dropping it would be the one thing this shelf must never do.
GEOMETRY_TOPICS = OrderedDict([
    ("Triangles & Polygons", {
        "blurb": "Angles, sides, congruence, and the median and altitude inside "
                 "them.",
        "keys": ["geometry", "triangles", "triangles and polygons", "polygons"],
    }),
    ("Circles", {
        "blurb": "Chords, tangents, and the angles they make.",
        "keys": ["circles"],
    }),
    ("Mensuration", {
        "blurb": "Solids, surface area, volume, and the room-and-tank questions "
                 "Rohtak asks.",
        # A 2025 paper files a folded-box question under "Quadrilaterals", but
        # what it asks for is the volume of the box that folding makes, which is
        # mensuration and not the properties of a four-sided figure.
        "keys": ["mensuration", "solids", "quadrilaterals"],
    }),
    ("Coordinate Geometry", {
        "blurb": "Distance, section formula, and the geometry of a straight "
                 "line.",
        "keys": ["coordinate geometry", "straight lines"],
    }),
    ("Trigonometry", {
        "blurb": "Ratios, identities, and the heights-and-distances questions "
                 "built on them.",
        "keys": ["trigonometry", "heights and distances"],
    }),
])

# The remaining quantitative section: number system, counting, and the
# set-theory questions IPMAT files under the bare label "Sets".
NUMBER_TOPICS = OrderedDict([
    ("Number System", {
        "blurb": "Remainders, divisibility, factors, and the prime-factor "
                 "questions built on them.",
        "keys": ["number system", "number theory", "divisibility rules",
                 "divisibility"],
        # JIPMAT 2022 calls a two-digit number / reversed-digit relation "Unit
        # Digit"; it is a number-formation PYQ, not the unit-digit remainder
        # pattern used elsewhere. Keep its original source label, but file it in
        # the learner-facing Number System set so it is not orphaned.
        "ids": ["jip22-qa-31"],
    }),
    ("Sets & Venn Diagrams", {
        "blurb": "Two or three overlapping groups, and the region each question "
                 "asks for.",
        "keys": ["sets", "sets venn diagrams", "sets inclusion exclusion",
                 "sets and counting"],
    }),
])

# Modern maths. IPMAT files probability, counting, matrices and statistics under
# this one heading, and the site's own practice shelf already uses it, so the
# previous-year shelves use it too rather than inventing a division the exam
# does not make.
MODERN_TOPICS = OrderedDict([
    ("Permutation & Combination", {
        "blurb": "Arrangements, selections, and counting with a restriction.",
        "keys": ["permutation and combination", "permutations and combinations"],
        # A chess tournament is a counting question -- each of the five players
        # plays each other one, so it is a choice of two from five -- and so is
        # eight teams playing each other. The papers filed them under "Games and
        # tournaments" and "Tournaments", labels this bank uses once each, so
        # they are named by id rather than by a keyword nobody else uses.
        "ids": ["ind23-mc-32", "ind25-sa-04"],
    }),
    ("Probability", {
        "blurb": "Single and combined events, and the complement that makes the "
                 "count easy.",
        "keys": ["probability"],
    }),
    ("Matrices & Determinants", {
        "blurb": "Determinants, inverses, and the properties that let a "
                 "determinant be read without expanding it.",
        "keys": ["matrices and determinants", "matrices"],
    }),
    ("Statistics", {
        "blurb": "Mean, median, mode, and how a set of numbers moves when one "
                 "of them does.",
        "keys": ["statistics"],
    }),
])

# Verbal ability. One topic per question type the papers actually ask; the
# counts next to them are why this is a separate shelf rather than a footnote
# on the arithmetic one.
VARC_TOPICS = OrderedDict([
    ("Reading Comprehension", {
        "blurb": "One passage, then questions that have to be answered from the "
                 "text in front of you.",
        "keys": ["reading comprehension", "conversation analysis"],
    }),
    ("Vocabulary", {
        "blurb": "Synonyms, antonyms, one-word substitutions, and the "
                 "word-in-context items where a familiar word is used "
                 "precisely.",
        "keys": ["vocabulary", "vocabulary in context", "word usage",
                 "one word substitution"],
    }),
    ("Idioms & Phrases", {
        "blurb": "Idioms and phrasal verbs, asked as a meaning or as a fill in "
                 "the blank.",
        "keys": ["idioms and phrases", "idioms"],
    }),
    ("Para Jumbles", {
        "blurb": "Sentences of a paragraph in the wrong order, to be typed back "
                 "into the right one.",
        "keys": ["para jumbles"],
    }),
    ("Sentence Correction", {
        "blurb": "One sentence, one faulty part, and the correction that fixes "
                 "it.",
        "keys": ["sentence correction", "error correction"],
    }),
    # The grammar questions JIPMAT asks by name. They are four different jobs --
    # name the part of speech, turn active into passive, turn direct into
    # indirect, and find the faulty part of a sentence -- so they get four
    # topics rather than one bucket. The last covers agreement too.
    ("Parts of Speech", {
        "blurb": "Name the word class, or the preposition or adverb a sentence "
                 "needs.",
        "keys": ["parts of speech"],
    }),
    ("Active & Passive", {
        "blurb": "One sentence in the active voice, and the option that says the "
                 "same thing in the passive.",
        "keys": ["active and passive"],
    }),
    ("Direct & Indirect", {
        "blurb": "One sentence in direct speech, and the option that reports it.",
        "keys": ["direct and indirect"],
    }),
    ("Grammatical Error", {
        "blurb": "One sentence, one faulty part, and the correction that fixes "
                 "it.",
        "keys": ["grammatical error"],
    }),
    ("Synonyms & Antonyms", {
        "blurb": "One word, and the option closest to it or furthest from it.",
        "keys": ["synonyms", "antonyms"],
    }),
    ("Grammar & Usage", {
        "blurb": "Spelling, connectors, punctuation, tenses and the grammar a "
                 "paper asks in a single sentence.",
        "keys": ["grammar", "spelling", "grammar and usage", "punctuation",
                 "punctuations", "tenses", "subject verb agreement"],
    }),
    ("Sentence Completion", {
        "blurb": "One sentence, one blank, and the word the sentence needs.",
        "keys": ["sentence completion"],
    }),
    ("Paragraph Completion", {
        "blurb": "A paragraph with its last sentence removed, and the one that "
                 "finishes it.",
        "keys": ["paragraph completion"],
    }),
    ("Critical Reasoning", {
        "blurb": "An argument, and the assumption, inference or weakening the "
                 "question asks for.",
        "keys": ["critical reasoning"],
    }),
])

# Logical reasoning and data interpretation.
LRDI_TOPICS = OrderedDict([
    ("Analogy", {
        "blurb": "Two words, one relationship, and the pair that shares it.",
        "keys": ["analogy"],
    }),
    ("Arrangements", {
        "blurb": "People in seats, and the fixed points that decide the order.",
        "keys": ["arrangements"],
    }),
    ("Series & Sequences", {
        "blurb": "Number series with a missing or wrong term.",
        "keys": ["logical sequence"],
    }),
    ("Coding & Decoding", {
        "blurb": "A code, and the word it stands for.",
        "keys": ["coding and decoding"],
    }),
    ("Blood Relations", {
        "blurb": "Family trees read off a statement or a conversation.",
        "keys": ["blood relation"],
    }),
    ("Statement & Conclusion", {
        "blurb": "Assumptions, conclusions and assumptions-in-statement "
                 "questions.",
        "keys": ["statement and conclusion"],
    }),
    ("Syllogism", {
        "blurb": "Two statements and the conclusion that must follow.",
        "keys": ["syllogism"],
    }),
    ("Ranking & Directions", {
        "blurb": "Position in a row, and where a walk ends up.",
        "keys": ["ranking", "directions"],
    }),
    ("Data Sufficiency", {
        "blurb": "Whether the data given is enough to answer the question, "
                 "without answering it.",
        "keys": ["data sufficiency"],
    }),
    ("Input & Output", {
        "blurb": "A machine that rearranges a line by a rule, step by step.",
        "keys": ["input and output"],
    }),
    ("Dice & Cubes", {
        "blurb": "Opposite faces, folded nets, and painted cubes cut into "
                 "smaller ones.",
        "keys": ["dices and cubes"],
    }),
    ("Puzzles", {
        "blurb": "A short set of facts about a group of people, and the one "
                 "arrangement that satisfies all of them.",
        "keys": ["puzzles"],
    }),
    ("Classification", {
        "blurb": "Four options, three of a kind: find the term that breaks the "
                 "rule the other three share.",
        "keys": ["odd one out"],
    }),
    ("Mathematical Operations", {
        "blurb": "Questions where a symbol stands for an operator and the "
                 "expression has to be read before it is worked out.",
        "keys": ["mathematical operations"],
    }),
    ("Logical Reasoning", {
        "blurb": "Roster and scheduling puzzles the paper filed without a "
                 "narrower name.",
        "keys": ["logical reasoning"],
    }),
    # The Rohtak papers use "Miscellaneous" for a handful of LR questions, and
    # one of them is an age question. They are real previous-year questions, so
    # they get a set rather than being dropped.
    ("Mixed Reasoning", {
        "blurb": "Reasoning questions the paper filed without a narrower name.",
        "keys": ["miscellaneous"],
    }),
])

DATA_TOPICS = OrderedDict([
    ("Data Interpretation", {
        "blurb": "A table or chart, then the arithmetic questions read off it.",
        "keys": ["data interpretation"],
    }),
    # A chart the paper printed and filed inside its reasoning section is still
    # a data set: the question is read off the figure, which is what puts it on
    # this shelf rather than in logical reasoning beside the number series.
    ("Pie Charts & Tables", {
        "blurb": "One printed chart or table, and the questions read off it.",
        "keys": ["pie chart", "tabular data", "bar graph", "bar chart"],
    }),
])

# The sections a student browses. Each is a separate shelf with its own
# institutes, so Arithmetic and Algebra never share a card.
#
# `marking` is what a set in that section is scored on, and it is NOT the same
# everywhere. Every Indore short-answer question is typed, so it carries no
# penalty; every Indore MCQ and every Rohtak question is multiple choice. A
# verbal set therefore has to be marked +4 / -1 while an arithmetic set stays
# +4 / no negative -- printing "no negative" on a verbal paper would misstate
# the paper it came from.
SECTIONS = OrderedDict([
    # Quantitative Ability, in the order the practice shelf and the sectional
    # library already use: the arithmetic core first, then the chapters that
    # build on it, then the two that a student meets last.
    ("arithmetic", {"label": "Arithmetic", "topics": ARITHMETIC_TOPICS,
                    "is_key": is_arithmetic_key, "marking": "mixed",
                    "group": "Quantitative Ability"}),
    ("algebra", {"label": "Algebra", "topics": ALGEBRA_TOPICS,
                 "is_key": is_algebra_key, "marking": "mixed",
                 "group": "Quantitative Ability"}),
    ("geometry", {"label": "Geometry", "topics": GEOMETRY_TOPICS,
                  "is_key": is_geometry_key, "marking": "mixed",
                  "group": "Quantitative Ability"}),
    ("numbers", {"label": "Number System", "topics": NUMBER_TOPICS,
                 "is_key": is_number_key, "marking": "mixed",
                 "group": "Quantitative Ability"}),
    ("modern", {"label": "Modern Maths", "topics": MODERN_TOPICS,
                "is_key": is_modern_key, "marking": "mixed",
                "group": "Quantitative Ability"}),
    # Then the two verbal sections, then data. This is how the papers set the
    # three areas, and how the rest of the site lists them.
    ("varc", {"label": "Verbal Ability", "topics": VARC_TOPICS,
              "is_key": is_varc_key, "marking": "mcq",
              "group": "Verbal Ability & Reading Comprehension"}),
    ("lrdi", {"label": "Logical Reasoning", "topics": LRDI_TOPICS,
              "is_key": is_lrdi_key, "marking": "mcq",
              "group": "Logical Reasoning"}),
    ("data", {"label": "Data Interpretation", "topics": DATA_TOPICS,
              "is_key": is_data_key, "marking": "mixed",
              "group": "Data Interpretation"}),
    # Source-complete QA prompts whose exact chapter is not clear from the
    # transcription stay available here instead of being guessed into a topic.
    ("cat-review", {"label": "CAT topic review", "topics": OrderedDict(),
                     "is_key": lambda _key: False, "marking": "mixed",
                     "group": "CAT source review"}),
])


def section_of_key(key):
    """Which section a normalised topic key belongs to, or None."""
    for name, spec in SECTIONS.items():
        if spec["is_key"](key):
            return name
    return None


def topics_for(section):
    return SECTIONS[section]["topics"]


# The order topics are shown in, which is not always the order they are
# declared. Declaration order is accidental -- it follows whenever a topic was
# added -- and it produced a shelf that opened on Logarithms and reached Linear
# Equations eighth. A student revises in the order the chapters build on each
# other, so anything not named here keeps its declared position at the end.
TOPIC_ORDER = {
    "arithmetic": [
        "Percentages", "Ratio, Proportion & Variation", "Averages",
        "Profit, Loss & Discount", "Simple & Compound Interest",
        "Speed, Time & Distance", "Time, Work & Pipes",
        "Mixtures & Alligation", "HCF, LCM & Number Properties",
        "Clocks & Calendar", "Simplification",
    ],
    "algebra": [
        "Linear Equations", "Indices & Surds", "Factorisation", "Polynomials",
        "Quadratic Equations", "Inequalities & Modulus", "Functions & Graphs",
        "Sequences & Series", "Logarithms", "Binomial Theorem",
        "General Algebra",
    ],
    "geometry": [
        "Triangles & Polygons", "Circles", "Mensuration",
        "Coordinate Geometry", "Trigonometry",
    ],
    "varc": [
        "Reading Comprehension", "Paragraph Completion",
        "Para Jumbles", "Sentence Correction", "Grammar & Usage",
        "Sentence Completion", "Vocabulary", "Synonyms & Antonyms",
        "Idioms & Phrases", "Parts of Speech", "Active & Passive",
        "Direct & Indirect", "Grammatical Error", "Critical Reasoning",
    ],
    "lrdi": [
        "Series & Sequences", "Analogy", "Coding & Decoding", "Puzzles",
        "Blood Relations", "Ranking & Directions", "Arrangements",
        "Classification",
        "Statement & Conclusion", "Syllogism", "Data Sufficiency",
        "Input & Output", "Mathematical Operations", "Dice & Cubes",
        "Logical Reasoning", "Mixed Reasoning",
    ],
}


def ordered_topics(section):
    """The section's topics as {topic: spec}, in the order a student meets them.

    A topic the order does not name keeps its declared position and follows the
    named ones, so adding a topic never silently drops it from the shelf.
    """
    topics = topics_for(section)
    order = TOPIC_ORDER.get(section) or []
    named = [t for t in order if t in topics]
    rest = [t for t in topics if t not in named]
    return OrderedDict((t, topics[t]) for t in named + rest)


# Questions that genuinely need TWO topics, so they appear in both sets.
#
# Indore asks few *pure* arithmetic questions: 46 of the 670 across 2019-2026
# are labelled arithmetic at all, because the paper prefers a question that
# makes you combine ideas. A question about an alloy mixed in a ratio is a
# mixture question AND a ratio question, and a student revising either should
# meet it.
#
# This is an explicit list, not a keyword search. A word search over the bank
# put a paragraph-completion question into Time & Work because the passage
# contained the word "work", and filed a pure algebra question under Time &
# Work because its quadratic factorised as (x+5)(x+4). Every entry below was
# read and assigned by hand across the represented Indore, JIPMAT and CAT
# source banks. `verify()` checks each id exists in its held paper, that the
# primary topic is declared, and that every listed topic has the same question.
#
# The mapping is symmetric: listing a question under its topics means it
# appears in every one of those shelves, with source and unscored state intact.
CROSS_TOPIC = {
    # A alloy/mixture that can only be solved by alligation or ratio-chaining.
    "ind19-mc-53": ("Ratio, Proportion & Variation", "Mixtures & Alligation"),
    "ind20-mc-19": ("Ratio, Proportion & Variation", "Mixtures & Alligation"),
    # Concentration actually changing as a drink is consumed.
    "ind22-mc-30": ("Ratio, Proportion & Variation", "Mixtures & Alligation"),
    # Average marks across registered courses -- an average question that needs
    # percentages and a weighted mean.
    "ind21-sa-06": ("Averages", "Percentages"),
    # A 25% price cut with a 20% volume rise: profit/loss solved as percentages.
    "ind19-sa-07": ("Profit, Loss & Discount", "Percentages"),
    # Price raised then reduced by the same x%.
    "ind24-sa-14": ("Profit, Loss & Discount", "Percentages"),
    # Speed changing in proportion: ratio + relative speed.
    "ind22-sa-03": ("Speed, Time & Distance", "Ratio, Proportion & Variation"),
    "ind19-mc-52": ("Speed, Time & Distance", "Ratio, Proportion & Variation"),
    # Gear speeds as ratios of one another.
    "ind23-sa-01": ("Speed, Time & Distance", "Ratio, Proportion & Variation"),
    # Two people, one job, measured in days: a rate question with a ratio.
    "ind25-sa-01": ("Time, Work & Pipes", "Ratio, Proportion & Variation"),

    # ---- cross-section pairs ------------------------------------------- #
    # Two finite sets whose differences are in a ratio: set theory that cannot
    # be answered without ratio.
    "ind25-mc-38": ("Sets & Venn Diagrams", "Ratio, Proportion & Variation"),
    # The sum of an infinite GP and its first two terms: solving for the common
    # ratio means a quadratic in r.
    "ind24-mc-21": ("Sequences & Series", "Quadratic Equations"),

    # JIPMAT: manually reviewed questions that require both listed chapters.
    "jip23-qa-16": ("Ratio, Proportion & Variation", "Profit, Loss & Discount"),
    "jip21-qa-23": ("Mixtures & Alligation", "Percentages"),
    "jip22-qa-13": ("Mixtures & Alligation", "Percentages"),
    "jip25-qa-24": ("Mixtures & Alligation", "Ratio, Proportion & Variation"),
    "jip24-qa-23": ("Probability", "Percentages"),
    "jip25-qa-02": ("Probability", "Percentages"),
    "jip24-qa-22": ("Time, Work & Pipes", "Percentages"),

    # CAT: the checked-in records stay on CAT's own shelf, but appear in both
    # relevant topic sets when the item genuinely combines two skills.
    "cat-pyq-2023-qa-10": ("Averages", "Percentages", "Ratio, Proportion & Variation"),
    "cat-pyq-2023-qa-11": ("Mixtures & Alligation", "Ratio, Proportion & Variation"),
    "cat-pyq-2023-qa-12": ("Profit, Loss & Discount", "Percentages"),
    "cat-pyq-2023-qa-14": ("Time, Work & Pipes", "Sequences & Series"),
    "cat-pyq-2023-qa-15": ("Speed, Time & Distance", "Ratio, Proportion & Variation"),
    "cat-pyq-2024-qa-04": ("Time, Work & Pipes", "Ratio, Proportion & Variation"),
    "cat-pyq-2024-qa-12": ("Profit, Loss & Discount", "Percentages"),
    "cat-pyq-2024-qa-18": ("Percentages", "Ratio, Proportion & Variation"),
    # Current archive ID for the same recovered CAT 2025 Slot 1 item.
    "cat-archive-2025-s1-qa-09": ("Mixtures & Alligation", "Percentages"),
}


def cross_lists():
    """{topic: [qid]} derived from CROSS_TOPIC, both directions of each pair."""
    out = {}
    for qid, topics in CROSS_TOPIC.items():
        for topic in topics:
            out.setdefault(topic, []).append(qid)
    return out


# Arithmetic-family keys that deliberately belong to no topic. `arithmetic` is
# the bare, unclassified label: a question filed only as "Arithmetic" cannot be
# placed in a topic without guessing, and guessing is how a "Percentages" set
# ends up with an interest question in it. The report prints these counts so the
# gap is visible rather than hidden.
UNCLASSIFIED_LABELS = {"arithmetic"}

# Where our previous-year coverage actually comes from. Anything not in this
# list is a pattern mock, and saying otherwise would be a lie about provenance.
COVERAGE = [
    ("IPMAT Indore", "2019–2026", 8),
    ("IPMAT Rohtak", "2019 partial, 2020", 2),
    ("JIPMAT (IIM Jammu & Bodh Gaya)", "2021–2026", 6),
    ("CAT", "partial 2018/2019; checked-in source papers/extracts 2020, 2021 Slot 1, 2023 Slot 1, 2024 Slot 1, partial Slots 1–3 2025", 9),
]
# Named in a set's note only to say we hold NONE of it. JIPMAT used to be here
# and now has a paper on the shelf, so leaving it here made every "other"
# certificate note fail a rule that was still true about the other two.
NOT_COVERED = ["IIM Bangalore (BBA DBE)", "IIM Kozhikode (BMS)"]


PREFIX = "window.ORBIT_MOCK_DATA = "
SUFFIX = ";"


def load():
    raw = DATA.read_text(encoding="utf-8")
    return json.loads(raw[raw.index("{"):raw.rstrip().rindex("}") + 1])


def with_cat_records(data, cat_papers, cat_bank):
    """Validation view that resolves CAT ids without copying them into mock-data.js."""
    combined = dict(data)
    combined["papers"] = list(data.get("papers", [])) + list(cat_papers)
    combined["bank"] = {**data.get("bank", {}), **cat_bank}
    return combined


def flush(data):
    """Write the file back EXACTLY as the JS module it is.

    The first version of this wrote bare JSON and quietly dropped the
    `window.ORBIT_MOCK_DATA =` prefix and the trailing semicolon. build.py then
    failed with "Extra data: line 1 column 4" because it splits on '=' and
    parses the right-hand side. Keep the wrapper.
    """
    body = json.dumps(data, indent=2, ensure_ascii=False)
    DATA.write_text(PREFIX + body + SUFFIX + "\n", encoding="utf-8")


def is_previous_year(paper):
    """True only for a real past paper, not a pattern mock dressed as one.

    `kind` is 'full' for both, so the discriminator is the exam string the
    papers already carry. This is deliberately narrow: if a future import
    forgets the marker, its questions stay out of the shelf, and `verify()`
    reports the arithmetic questions that belong to no set rather than quietly
    including them.
    """
    return "previous year" in str(paper.get("exam") or "").lower()


def paper_label(paper):
    """How the paper is named to a student, e.g. 'IPMAT Indore 2023'."""
    title = str(paper.get("title") or "").strip()
    # The titles already read "IPMAT Indore 2023"; fall back to the exam string.
    return title or str(paper.get("exam") or paper.get("id"))


def year_of(paper):
    m = re.search(r"(19|20)\d{2}", str(paper.get("title") or ""))
    if m:
        return int(m.group(0))
    m = re.search(r"(19|20)\d{2}", str(paper.get("id") or ""))
    return int(m.group(0)) if m else None


def exam_short(paper):
    """The exam name without the year, suitable for a question badge."""
    label = paper_label(paper)
    if re.search(r"\bCAT\b", label, re.I):
        return "CAT"
    label = re.sub(r"\((?:partial|adapted|reconstructed)\)", "", label, flags=re.I)
    label = re.sub(r"(19|20)\d{2}", "", label)
    return " ".join(label.split()).strip(" -\u2013\u2014")


def provenance_text(paper):
    """'IPMAT Indore 2023' -- the line printed against each question."""
    year = year_of(paper)
    name = exam_short(paper)
    return f"{name} {year}".strip() if year else name


def collect(data):
    """{bank topic label: [(paper, question id), ...]} for previous-year papers.

    Ordering is by paper year then question order, so a set reads
    chronologically and the same build always produces the same shelf.
    """
    bank = data["bank"]
    by_topic = defaultdict(list)
    for paper in data["papers"]:
        if not is_previous_year(paper) or institute_of(paper) == "cat":
            # CAT questions are slotted by the explicit CAT mapping below:
            # section-wide topic labels cannot safely classify them.
            continue
        year = year_of(paper) or 0
        order = 0
        for section in paper.get("sections") or []:
            for qid in section.get("questionIds") or []:
                item = bank.get(qid)
                if not item:
                    continue
                order += 1
                key = topic_key(item.get("topic"))
                key = KEY_FOLDS.get(key, key)
                by_topic[key].append((year, paper, order, qid))
    for label in by_topic:
        by_topic[label].sort(key=lambda r: (r[0], r[2]))
    return by_topic


# (provenance_text is defined above, beside exam_short.)


# One topic test is one sitting. Past 30 questions a single test stops being a
# topic test and becomes an endurance test, so a topic with more than 30
# previous-year questions is split into numbered parts -- Set 1, Set 2 -- with
# each part printed honestly on its own card.
SET_SIZE = 30


def institute_of(paper):
    """Keep distinct exams in distinct previous-year topic shelves."""
    name = exam_short(paper).lower()
    if name == "cat":
        return "cat"
    if "jipmat" in name:
        return "jipmat"
    if "rohtak" in name:
        return "rohtak"
    if "indore" in name:
        return "indore"
    return "other"


def build_sets(data, institute=None, section="arithmetic"):
    """Sets for each topic in a section, per institute.

    Indore and Rohtak are kept apart on purpose: they are different exams with
    different marking and difficulty, and pooling them would let a student think
    a Rohtak question is an Indore one. A topic is therefore split by institute
    first, then chunked into parts of at most SET_SIZE.

    A topic spec may instead name `ids`, an explicit list of question ids. That
    is for the handful of topics whose name does not match the paper's label --
    a chess tournament is a Permutation & Combination question with a
    combinatorial answer, but the paper filed it under "Games and tournaments",
    and guessing from the label put it nowhere. The ids are read and checked by
    hand; `verify()` still holds the set to the same rules as any other.
    """
    by_topic = collect(data)
    # qid -> the question's own qtype, so a set can be marked by question type
    # rather than by the section it happens to sit in.
    qtype_of = {qid: (data["bank"].get(qid) or {}).get("qtype")
                for rows in by_topic.values() for *_, qid in rows}
    sets = []
    for topic, spec in ordered_topics(section).items():
        rows = []
        if spec.get("ids"):
            wanted = set(spec["ids"])
            for label_rows in by_topic.values():
                for row in label_rows:
                    if row[3] in wanted:
                        rows.append(row)
        for key in spec["keys"]:
            rows.extend(by_topic.get(key, []))
        if not rows:
            continue
        # A question can carry one label only, but overlapping key lists
        # (Percentages & P&L belongs to two topics) mean the same id can be
        # claimed twice. Keep the first claim so no question is asked twice.
        seen, unique = set(), []
        for year, paper, order, qid in rows:
            if qid in seen:
                continue
            seen.add(qid)
            unique.append((year, paper, order, qid))
        # Questions that belong to a second topic join this one too. They keep
        # their own paper and year, so the provenance line is unchanged.
        extra = cross_lists().get(topic, [])
        if extra:
            have = {qid for _, _, _, qid in unique}
            for qid in extra:
                if qid in have:
                    continue
                found = [r for label_rows in by_topic.values()
                         for r in label_rows if r[3] == qid]
                if not found:
                    continue
                unique.append(found[0])
                have.add(qid)
        unique.sort(key=lambda r: (r[0], r[2]))

        groups = OrderedDict()
        for row in unique:
            groups.setdefault(institute_of(row[1]), []).append(row)
        for inst, chunk_rows in groups.items():
            if institute and inst != institute:
                continue
            # Chronological, then split. Re-splitting on every build keeps the
            # parts stable: the same questions always land in Set 1.
            parts = [chunk_rows[i:i + SET_SIZE] for i in range(0, len(chunk_rows), SET_SIZE)]
            for index, part in enumerate(parts, start=1):
                sets.append({
                    "topic": topic,
                    "spec": spec,
                    "section": section,
                    "institute": inst,
                    "part": index,
                    "parts": len(parts),
                    "ids": [qid for _, _, _, qid in part],
                    "qtypes": [qtype_of.get(qid) for _, _, _, qid in part],
                    "sources": [(paper, qid) for _, paper, _, qid in part],
                })
    return sets


INSTITUTE_LABEL = {"indore": "IIM Indore", "rohtak": "IIM Rohtak",
                   "jipmat": "JIPMAT · IIM Jammu & Bodh Gaya", "cat": "CAT",
                   "other": "Other IIMs"}

# The stream a section belongs to, so a verbal set is filed as VARC in the
# runner and its palette and analysis screens say VARC rather than QA.
SUBJECT_OF = {"arithmetic": "QA", "algebra": "QA", "geometry": "QA",
              "numbers": "QA", "varc": "VARC", "lrdi": "LRDI", "data": "QA",
              "cat-review": "QA"}


def make_item(set_spec):
    """The set object, in the shape the practice shelf already renders."""
    topic = set_spec["topic"]
    ids = set_spec["ids"]
    n = len(ids)
    inst = set_spec["institute"]
    section = set_spec.get("section", "arithmetic")
    # The whole section name, not its first three letters: "data" and "data
    # interpretation" both truncate to "dat", and two different sections would
    # then hand out the same set id.
    section_slug = re.sub(r"[^a-z0-9]+", "-", section.lower()).strip("-")
    part, parts = set_spec["part"], set_spec["parts"]
    papers = OrderedDict()
    for paper, qid in set_spec["sources"]:
        papers.setdefault(provenance_text(paper), 0)
        papers[provenance_text(paper)] += 1
    tally = " · ".join(f"{k} ({v})" for k, v in papers.items())
    papers_line = ", ".join(papers.keys())
    # "Percentages — 7 previous-year questions". The institute is NOT in the
    # title: the shelf is already one institute, and its badge and header say so.
    # Printing it a third time made every heading read "Percentages — IIM Indore
    # — 3 previous-year questions". A split topic carries its part instead, so
    # two parts of the same topic are never mistaken for each other.
    title = topic
    if parts > 1:
        title += f" — Set {part}"
    unscored = int(set_spec.get("voidCount", 0))
    if unscored:
        title += f" — {n - unscored} scored + {unscored} unscored"
    else:
        title += f" — {n} previous-year question{'s' if n != 1 else ''}"
    return {
        "id": ("topic-mock-" + section_slug + "-" + inst + "-" +
               re.sub(r"[^a-z0-9]+", "-", topic.lower()).strip("-") +
               (f"-set-{part}" if parts > 1 else "")),
        "kind": "topicmock",
        "title": title,
        "subject": SUBJECT_OF.get(section, "QA"),
        "category": SUBJECT_OF.get(section, "QA"),
        "subcategory": SECTIONS[section]["label"],
        "section": section,
        "subtopicGroup": topic,
        # What this set is scored on. A VARC shelf is all MCQ and carries the
        # paper's penalty; an arithmetic shelf mixes typed short answers, which
        # carry none. Derived from the questions themselves, not assumed.
        "negative": 1 if any(str(q) == "mcq" for q in set_spec["qtypes"]) else 0,
        "topicMock": {"institute": inst, "part": part, "parts": parts,
                      "topic": topic},
        "durationMin": max(10, round(n * 1.5)),
        "questionCount": n,
        "unscoredCount": unscored,
        "correct": 4,
        "negativeSA": 0,
        "locked": False,
        "note": (("CAT questions transcribed from supplied text exports; any cross-checks are secondary, "
                  "not official IIM response sheets. "
                  if inst == "cat" else "Real previous-year questions only. ")
                 + ("These QA questions need chapter review; they are shown in a transparent review queue, not assigned to an unverified topic. "
                    if section == "cat-review" else "")
                 + (f"{unscored} record(s) are explicitly void/unscored and excluded from scoring. "
                    if unscored else "")
                 + f"By paper: {tally}."),
        "difficulty": "Previous year · as asked",
        # A one-line "which papers" summary for the card face. Kept short: the
        # full per-paper tally lives in `note`, which the dialog shows on open.
        "sources": papers_line,
        # Printed against each question, as well as tallied on the card. The
        # runner reads this through content.js -> entriesOf, so a student always
        # sees which paper they are being asked a real question from.
        "sourceByQuestion": {qid: provenance_text(paper)
                             for paper, qid in set_spec["sources"]},
        # Which questions in this set also belong to another topic, and which
        # topic that is. Named on the card so a student who meets the same
        # question in two sets understands it is deliberate.
        "crossTopic": {
            qid: [t for t in CROSS_TOPIC[qid] if t != topic]
            for qid in ids if qid in CROSS_TOPIC
        },
        "sections": [{
            "key": "main",
            "short": SUBJECT_OF.get(section, "QA"),
            "label": topic,
            "qtype": "mixed",
            "count": n,
            "questionIds": ids,
        }],
    }


def build_shelves(data):
    """{section: {institute: [set, ...]}} -- one shelf per section per institute.

    Arithmetic and Algebra are separate shelves rather than one long list, so a
    student browsing Algebra never scrolls past Percentages to reach Logarithms.
    """
    shelves = OrderedDict()
    for section in SECTIONS:
        per_inst = OrderedDict()
        for inst in INSTITUTE_LABEL:
            items = [make_item(s) for s in build_sets(data, inst, section)]
            if items:
                per_inst[inst] = items
        if per_inst:
            shelves[section] = per_inst
    return shelves


CAT_DILR_GROUPS = {
    2020: [(1, 4), (5, 10), (11, 16), (17, 20), (21, 24)],
    2021: [(1, 4), (5, 10), (11, 14), (15, 20)],
    2023: [(1, 5), (6, 10), (11, 15), (16, 20)],
    2024: [(1, 4), (5, 9), (10, 14), (15, 18), (19, 22)],
}
CAT_RC_GROUPS = {
    2020: [(1, 5), (6, 9), (10, 13), (14, 18)],
    2021: [(1, 4), (5, 8), (9, 12), (13, 16)],
    2023: [(1, 4), (5, 8), (9, 12), (13, 16)],
    2024: [(1, 4), (6, 9), (14, 17), (18, 21)],
}
# CAT 2020–24 passage boundaries are audited against the available papers.
# CAT 2025 is a partial OCR extract, so shared passage strings identify only
# those intact groups that are present; every record stays explicitly unscored.
CAT_DI_CASELETS = {(2024, 1, 4), (2024, 15, 18)}


def load_cat_records():
    """Load the checked-in CAT records exactly as the built app does.

    The original text exports live outside Git, so CI cannot rebuild the CAT
    bank from those private inputs. `cat-pyq-data.js` is the canonical generated
    record set committed for the app; the 2018/2019 extracts register alongside
    it through their small source modules.
    """
    loader = (
        "global.window={};"
        "require('./src/mock-data.js');"
        "require('./src/cat-pyq-data.js');"
        "require('./src/cat-pyq-partial-2018.js');"
        "require('./src/cat-pyq-partial-2019.js');"
        "require('./src/cat-pyq-archive.js');"
        "process.stdout.write(JSON.stringify(window.ORBIT_MOCK_DATA));"
    )
    result = subprocess.run(["node", "-e", loader], cwd=ROOT, check=True,
                            capture_output=True, text=True)
    data = json.loads(result.stdout)
    papers = [p for p in data.get("papers", [])
              if str(p.get("id") or "").startswith("cat-pyq-")]
    return papers, data.get("bank", {})


CAT_QA_TOPIC_OVERRIDES = {
    "cat-pyq-2021-qa-22": ("algebra", "Sequences & Series"),
    "cat-2018-slot-1-qa-28": ("numbers", "Number System"),
    "cat-2018-slot-2-qa-28": ("algebra", "Inequalities & Modulus"),
    "cat-2018-slot-2-qa-30": ("algebra", "Sequences & Series"),
    "cat-2019-slot-1-qa-12": ("algebra", "Sequences & Series"),
    "cat-2019-slot-2-qa-29": ("algebra", "Sequences & Series"),
    # The supplied 2025 extract has this unscored linear-system item; keep it
    # visible on the same topic shelf as other simultaneous linear equations.
    "cat-pyq-2025-slot-1-qa-62": ("algebra", "Linear Equations"),
    # Additional answer-keyless 2025 records retained as unscored questions.
    "cat-pyq-2025-slot-1-qa-68": ("algebra", "Sequences & Series"),
    "cat-pyq-2025-slot-2-qa-49": ("algebra", "Inequalities & Modulus"),
    "cat-pyq-2025-slot-2-qa-53": ("algebra", "Sequences & Series"),
    "cat-pyq-2025-slot-2-qa-58": ("algebra", "General Algebra"),
    "cat-pyq-2025-slot-2-qa-60": ("algebra", "Indices & Surds"),
    "cat-pyq-2025-slot-2-qa-68": ("algebra", "General Algebra"),
    "cat-pyq-2025-slot-3-qa-61": ("arithmetic", "Ratio, Proportion & Variation"),
    "cat-pyq-2025-slot-3-qa-66": ("numbers", "Number System"),
    "cat-pyq-2025-slot-3-qa-68": ("algebra", "Quadratic Equations"),
}


def cat_qa_topic(qid, prompt):
    """Return the subject shelf and topic for a CAT QA item; fail closed."""
    if qid in CAT_QA_TOPIC_OVERRIDES:
        return CAT_QA_TOPIC_OVERRIDES[qid]
    p = str(prompt or "").casefold()
    # Named exceptional forms make these decisions explicit instead of relying
    # on broad words such as "number" or "group".
    if re.search(r"birthday|groups? of three or more|non-repeating digits|distinct digits|onto function|permutations?|number of all natural numbers up to", p):
        return "modern", "Permutation & Combination"
    if "set" in p and ("function" in p or "venn" in p or "members" in p):
        return "numbers", "Sets & Venn Diagrams"
    if re.search(r"circle|triangle|hexagon|polygon|quadrilateral|rhombus|cone|sphere|rectangle|area of the region|area, in square units|square units|incircle|tangent|altitude", p):
        return "geometry", "Mensuration" if re.search(r"volume|sphere|cone|sheet|area of the region", p) else "Triangles & Polygons"
    if re.search(r"log\b|log₁₀|log₄|log₃|log₂", p):
        return "algebra", "Logarithms"
    if re.search(r"square root|√|surds?|indices|ᵏ|⁽|\b2[⁰¹²³⁴⁵⁶⁷⁸⁹⁻]+|powers?", p):
        return "algebra", "Indices & Surds"
    if re.search(r"arithmetic progression|sequence|recurrence|groups as|first customer|second customer|third customer|divided by|remainder|divisib|prime|factor", p):
        if any(word in p for word in ("progression", "sequence", "recurrence", "groups as", "customer")):
            return "algebra", "Sequences & Series"
        return "numbers", "Number System"
    if re.search(r"interest|invest(?:ed|s|ment)|deposit(?:ed)? in bank|maturity", p):
        return "arithmetic", "Simple & Compound Interest"
    if re.search(r"train|speed|km/?h|kmph|travell?ed|travels? from|cross(?:es|ed)? (?:each other|them)|journey|race|reaches? (?:office|the destination)|railway track", p):
        return "arithmetic", "Speed, Time & Distance"
    if re.search(r"work(?:ing)? together|complete the (?:project|task|job)|job that|work alone|days needed to complete the work", p):
        return "arithmetic", "Time, Work & Pipes"
    if re.search(r"mixture|alloy|solution|milk|water|coffee|cocoa|dye|basket of|replace(?:ment|d)?", p):
        return "arithmetic", "Mixtures & Alligation"
    if re.search(r"average|mean|median", p):
        return "arithmetic", "Averages"
    if re.search(r"profit|loss|selling price|sold (?:the|these|at)|cost of|purchase price", p):
        return "arithmetic", "Profit, Loss & Discount"
    if re.search(r"percent|percentage|%", p):
        return "arithmetic", "Percentages"
    if re.search(r"ratio|proportion|proportional", p):
        return "arithmetic", "Ratio, Proportion & Variation"
    if re.search(r"greatest integer|floor function|domain of the function|range of the function|composition of functions", p):
        return "algebra", "Functions & Graphs"
    if re.search(r"integer solutions|real roots|roots of|equation|inequalit|function|\bf\(|x[²³]", p):
        return "algebra", "Inequalities & Modulus" if "inequalit" in p or "|" in p else "Quadratic Equations"
    if re.search(r"number of|how many|smallest possible|distinct numbers|digits", p):
        return "modern", "Permutation & Combination"
    # Do not misfile a real question merely to make the chapter totals look
    # neat. The prompt remains reachable in a dedicated CAT topic-review queue;
    # it is never treated as scored topic practice until classified.
    return "cat-review", "Topic classification pending"


def cat_varc_topic(prompt, passage="", qid=""):
    if qid == "cat-pyq-2025-slot-1-varc-20":
        return "Reading Comprehension"
    p = str(prompt or "").casefold()
    context = str(passage or "").casefold()
    both = p + " " + context
    if re.search(r"followed by .*summar|summari[sz]e|essence of the passage", both):
        return "Para Summary"
    if re.search(r"missing in the paragraph|sentence is missing|best fits among the options", both):
        return "Paragraph Completion"
    if re.search(r"jumbled (?:up )?sentences|properly sequenced|sequence of the sentences", both):
        return "Para Jumbles"
    if "odd sentence" in both:
        return "Odd Sentence Out"
    if re.search(r"passage below is accompanied|based on the passage|according to the passage|author over the course of this passage|inference.*passage", both):
        return "Reading Comprehension"
    if "paragraph" in p and ("complete" in p or "sentence" in p):
        return "Paragraph Completion"
    return "Critical Reasoning"


def cat_question_available(item):
    """Whether checked-in CAT source text is reconstructable as a question.

    Void records with a usable prompt remain on Topic Wise as unscored practice.
    Exclude only records whose supplied text explicitly says it could not be
    reconstructed, whose MCQ choices or required passage are missing, or whose
    MCQ source contains no options.
    """
    if not item:
        return False
    prompt = str(item.get("prompt") or "").strip()
    if not prompt or re.search(r"could not be reliably (?:reconstructed|recovered)", prompt, re.I):
        return False
    if (item.get("section") == "VARC" and len(prompt) < 180
            and not str(item.get("passage") or "").strip()
            and re.search(r"passage|author|mention of", prompt, re.I)
            and not re.search(r"Sentence:.*Paragraph:", prompt, re.I | re.S)):
        return False  # The question is present, but its required passage is not.
    if item.get("qtype") == "mcq" and not (item.get("options") or []):
        return False
    return True


def cat_source_index(papers, bank):
    """Reconstructable question id -> (paper, order), including void records."""
    out = {}
    for paper in papers:
        year = year_of(paper) or 0
        if not 2018 <= year <= 2025:
            continue
        order = 0
        for sec in paper.get("sections") or []:
            for qid in sec.get("questionIds") or []:
                order += 1
                item = bank.get(qid) or {}
                if cat_question_available(item):
                    out[qid] = (paper, order)
    return out


def cat_set_spec(topic, section, ids, sources, bank, part=1, parts=1):
    return {
        "topic": topic, "spec": {}, "section": section, "institute": "cat",
        "part": part, "parts": parts, "ids": ids,
        "qtypes": [(bank.get(qid) or {}).get("qtype") for qid in ids],
        "voidCount": sum(bool((bank.get(qid) or {}).get("void")) for qid in ids),
        "sources": [(sources[qid][0], qid) for qid in ids],
    }


def cat_questions_in_section(paper, short):
    return [qid for sec in paper.get("sections") or []
            if str(sec.get("short") or sec.get("key") or "").upper() == short
            for qid in sec.get("questionIds") or []]


def repeated_passage_groups(paper, short, bank, exclude_pattern=None):
    """Return intact repeated-passage clusters in source order."""
    by_passage = OrderedDict()
    for qid in cat_questions_in_section(paper, short):
        passage = str((bank.get(qid) or {}).get("passage") or "").strip()
        if passage and not (exclude_pattern and re.search(exclude_pattern, passage, re.I)):
            by_passage.setdefault(passage, []).append(qid)
    return [ids for ids in by_passage.values() if len(ids) > 1]


def cat_question_figures(item):
    figures = (item or {}).get("figures") or []
    if isinstance(figures, dict):
        return [figures]
    return figures if isinstance(figures, list) else []


def build_cat_topic_items(papers, bank):
    """Build CAT topic shelves from all reconstructable checked-in records.

    Complete passage/caselet groups stay together. Usable void/unscored records
    remain reachable but are clearly marked and excluded from grading; only
    records with missing choices or unreliable reconstruction are withheld.
    """
    source = cat_source_index(papers, bank)
    grouped = defaultdict(list)
    included = set()
    rc_sets = []
    di_sets = []

    # Quant: include every reconstructable record. Void source questions are
    # retained as unscored items, rather than silently disappearing.
    for qid, (paper, order) in source.items():
        q = bank.get(qid) or {}
        year = year_of(paper) or 0
        if q.get("section") != "QA":
            continue
        sec, topic = cat_qa_topic(qid, q.get("prompt"))
        grouped[(sec, topic)].append((year, order, qid))
        for extra_topic in CROSS_TOPIC.get(qid, ()):
            if extra_topic == topic:
                continue
            target_section = next((name for name, section_spec in SECTIONS.items()
                                   if extra_topic in section_spec["topics"]), None)
            if target_section is None:
                raise ValueError(f"{qid}: cross-topic target {extra_topic!r} has no shelf")
            grouped[(target_section, extra_topic)].append((year, order, qid))
        included.add(qid)

    # RC: retain every checked complete group from 2020–24. Add the repeated
    # passage clusters present in 2025's partial extract; do not infer missing
    # items or turn an isolated item into a complete passage set.
    rc_groups = []
    for year, groups in CAT_RC_GROUPS.items():
        for first, last in groups:
            rc_groups.append((year, first, last,
                              [f"cat-pyq-{year}-varc-{n:02d}" for n in range(first, last + 1)]))
    known_rc_ids = {qid for _year, _first, _last, ids in rc_groups for qid in ids}
    for paper in papers:
        year = year_of(paper) or 0
        by_passage = OrderedDict()
        for qid in cat_questions_in_section(paper, "VARC"):
            if qid not in source:
                continue
            q = bank.get(qid) or {}
            passage = str(q.get("passage") or "").strip()
            if passage and len(passage) >= 250:
                by_passage.setdefault(passage, []).append(qid)
        for ids in by_passage.values():
            # Preserve only repeated, complete shared-passage groups. Single
            # items whose instructions mention a "passage" are VA prompts such
            # as summaries, not RC groups.
            if len(ids) > 1:
                if not any(qid in known_rc_ids for qid in ids):
                    rc_groups.append((year, 0, 0, ids))
                    known_rc_ids.update(ids)
    rc_groups.sort(key=lambda row: (row[0], source.get(row[3][0], (None, 0))[1]))
    available_rc_groups = []
    for year, first, last, ids in rc_groups:
        ids = [qid for qid in ids if qid in source and qid in bank]
        if ids:
            available_rc_groups.append((year, first, last, ids))
    for part, (year, first, last, ids) in enumerate(available_rc_groups, start=1):
        passages = {(bank[qid].get("passage") or "").strip() for qid in ids}
        passage_text = next(iter(passages), "")
        if len(ids) > SET_SIZE or len(passages) != 1 or not passage_text:
            raise ValueError(f"CAT {year} VARC RC group {first}-{last}: incomplete shared passage")
        rc_sets.append(cat_set_spec("Reading Comprehension", "varc", ids, source, bank,
                                    part=part, parts=len(available_rc_groups)))
        included.update(ids)

    rc_ids_all = {qid for spec in rc_sets for qid in spec["ids"]}
    for qid, (paper, order) in source.items():
        q = bank.get(qid) or {}
        if q.get("section") != "VARC" or qid in rc_ids_all:
            continue
        sec, topic = "varc", cat_varc_topic(q.get("prompt"), q.get("passage"), qid)
        grouped[(sec, topic)].append((year_of(paper) or 0, order, qid))
        included.add(qid)

    # Keep every shared DILR caselet together. The legacy assignments retain
    # audited boundaries for the original Slot 1 records; repeated shared
    # source passages extend that grouping to all imported slots/years.
    dilr_groups = []
    for year, groups in CAT_DILR_GROUPS.items():
        for first, last in groups:
            dilr_groups.append((year, first, last,
                                [f"cat-pyq-{year}-dilr-{n:02d}" for n in range(first, last + 1)]))
    already_grouped_dilr = {qid for _year, _first, _last, ids in dilr_groups for qid in ids}
    for paper in papers:
        year = year_of(paper) or 0
        for ids in repeated_passage_groups(paper, "DILR", bank):
            if not any(qid in already_grouped_dilr for qid in ids):
                dilr_groups.append((year, 0, 0, ids))
                already_grouped_dilr.update(ids)

    caselets_by_topic = defaultdict(list)
    for year, first, last, raw_ids in dilr_groups:
        ids = [qid for qid in raw_ids if qid in source and qid in bank]
        if not ids:
            continue
        passages = {(bank[qid].get("passage") or "").strip() for qid in ids}
        if len(ids) > SET_SIZE or len(passages) != 1 or not next(iter(passages), ""):
            raise ValueError(f"CAT {year} DILR set {first}-{last}: incomplete caselet")
        has_data_exhibit = any(
            any(isinstance(figure, dict) and str(figure.get("kind") or "").lower() in
                {"data-table", "cat-pyq-embedded-image", "b2-image"}
                for figure in cat_question_figures(bank.get(qid)))
            for qid in ids)
        passage = next(iter(passages), "").casefold()
        data_language = re.search(
            r"bar chart|bar graph|pie chart|histogram|data table|table below|given in the table|"
            r"sales figures|frequency distribution|number of .* by|percentage of .* by",
            passage)
        topic = ("Data Interpretation"
                 if (year, first, last) in CAT_DI_CASELETS or has_data_exhibit or data_language
                 else "Logical Reasoning")
        caselets_by_topic[topic].append((year, first, last, ids))
        included.update(ids)

    # Standalone DILR questions (or one-off prompts not captured as a repeated
    # caselet) stay available in the Logical Reasoning topic. Never manufacture
    # a missing caselet passage; source limitations remain visible and all
    # unverified records stay void/unscored.
    for qid, (paper, order) in source.items():
        q = bank.get(qid) or {}
        if q.get("section") == "DILR" and qid not in included:
            grouped[("lrdi", "Logical Reasoning")].append(
                (year_of(paper) or 0, order, qid))
            included.add(qid)
    lr_groups = []
    for topic, sets in caselets_by_topic.items():
        section = "data" if topic == "Data Interpretation" else "lrdi"
        for part, (year, first, last, ids) in enumerate(sets, start=1):
            spec = cat_set_spec(topic, section, ids, source, bank, part=part,
                                parts=len(sets))
            (di_sets if section == "data" else lr_groups).append(spec)

    items = []
    # Keep QA/VA topic sets chronological, split long topics into readable cards.
    for (section, topic), rows in grouped.items():
        rows.sort(key=lambda r: (r[0], r[1]))
        chunks = [rows[i:i + SET_SIZE] for i in range(0, len(rows), SET_SIZE)]
        for part, chunk in enumerate(chunks, start=1):
            ids = [row[2] for row in chunk]
            items.append(make_item(cat_set_spec(topic, section, ids, source, bank,
                                                part=part, parts=len(chunks))))
    items.extend(make_item(spec) for spec in rc_sets)
    items.extend(make_item(spec) for spec in di_sets)
    items.extend(make_item(spec) for spec in lr_groups)

    # Fail closed if a new source section or ungrouped caselet is added without
    # topic filing. Exclude only no record at all: scoring voids remain visible.
    expected = set(source)
    unfiled = expected - included
    if unfiled:
        raise ValueError(f"CAT topic shelves leave {len(unfiled)} available records unfiled: "
                         + ", ".join(sorted(unfiled)[:8]))
    duplicates = len(included) != sum(len(spec["ids"]) for spec in rc_sets + di_sets + lr_groups)
    ids_by_item = [qid for item in items for sec in item["sections"] for qid in sec["questionIds"]]
    expected_occurrences = Counter({
        qid: (len(CROSS_TOPIC[qid]) if qid in CROSS_TOPIC else 1)
        for qid in source
    })
    actual_occurrences = Counter(ids_by_item)
    if actual_occurrences != expected_occurrences:
        raise ValueError(
            "CAT topic shelves have missing, extra, or undeclared cross-topic records "
            f"(missing {list((expected_occurrences - actual_occurrences).items())[:5]}, "
            f"extra {list((actual_occurrences - expected_occurrences).items())[:5]})")
    return items, included


def qa_entry(data):
    for entry in data["practice"]:
        if entry.get("stream") == "QA":
            return entry
    entry = {"id": "practice-QA", "stream": "QA", "title": None, "groups": []}
    data["practice"].append(entry)
    return entry


def apply(data, cat_papers=None, cat_bank=None):
    """Write the shelves into the data, and remove the old practice-shelf group.

    CAT questions are stored in their own generated bank but are loaded by the
    app before topic sets are rendered. Their topic sets are built here with
    explicit topic/caselet assignments and remain on a distinct CAT shelf.
    """
    shelves = build_shelves(data)
    cat_papers = cat_papers or []
    cat_bank = cat_bank or {}
    cat_available = cat_source_index(cat_papers, cat_bank) if cat_papers and cat_bank else {}
    cat_papers_with_records = {
        qid for paper in cat_papers if 2018 <= (year_of(paper) or 0) <= 2025
        for sec in paper.get("sections") or [] for qid in sec.get("questionIds") or []
    }
    cat_unavailable = cat_papers_with_records - set(cat_available)
    cat_unscored = sum(bool((cat_bank.get(qid) or {}).get("void")) for qid in cat_available)
    cat_scored = len(cat_available) - cat_unscored
    cat_unscored_placements = cat_unscored
    indore_papers = [p for p in data.get("papers", [])
                      if is_previous_year(p) and institute_of(p) == "indore"]
    indore_inventory = ", ".join(
        f"{year_of(p)}: {sum(len(sec.get('questionIds') or []) for sec in p.get('sections') or [])}"
        for p in sorted(indore_papers, key=lambda p: year_of(p) or 0))
    indore_total = sum(len(sec.get("questionIds") or [])
                       for p in indore_papers for sec in p.get("sections") or [])
    unavailable_cat_note = ", ".join(sorted(cat_unavailable))
    if cat_papers and cat_bank:
        cat_items, _included = build_cat_topic_items(cat_papers, cat_bank)
        cat_unscored_placements = sum(
            bool((cat_bank.get(qid) or {}).get("void"))
            for item in cat_items
            for section in item["sections"]
            for qid in section["questionIds"]
        )
        for item in cat_items:
            shelves.setdefault(item["section"], OrderedDict()).setdefault("cat", []).append(item)
    data["topicMocks"] = {
        "shelves": shelves,
        "sections": [{"id": k, "label": v["label"], "group": v.get("group", "")}
                     for k, v in SECTIONS.items()],
        "note": (
            "Topic Wise includes every reconstructable previous-year question record currently held in Orbit, with its "
            "paper and year printed on the question. IIM Indore held-paper inventory (year: question IDs) is "
            f"{indore_inventory} ({indore_total} total); each listed question ID is checked against Topic Wise. "
            "IIM Rohtak has 2019 (partial) and 2020; JIPMAT (IIM Jammu and Bodh Gaya) has 2021–2026. CAT's native "
            "2018–2025 archive has 22 papers and 1,630 source records; the reconstructable records appear as interactive "
            "questions on CAT's topic shelves, not as third-party links or embedded PDFs. CAT has "
            f"{cat_scored:,} scored questions and {cat_unscored:,} distinct source-backed void/unscored questions included "
            f"({cat_unscored_placements:,} unscored topic placements because one void question is cross-listed); "
            f"{len(cat_unavailable)} held record(s) are withheld because choices, passage context, or reliable question "
            f"text are unavailable ({unavailable_cat_note}). A separate CAT 2026 Slot 1 entry on the full-length shelf contains only a 9-question memory-based partial (1 VARC, 8 QA; no DILR), not a complete paper, and is not counted in topic practice. IIM Bangalore DBE and IIM Kozhikode BMS question papers are not yet "
            "transcribed and verified here, so their pattern mocks are not presented as PYQs. CAT records marked void "
            "remain unscored; text and keys use secondary sources, not official response sheets. Every reconstructable "
            "CAT record and every held Indore, Rohtak and JIPMAT paper question is checked for topic-shelf coverage. "
            "Indore Mock 10–12 practice banks are not represented as PYQs because they have no held previous-year-paper records. "
            "A topic set never exceeds 30 items; exams are never mixed."
        ),
    }
    groups = qa_entry(data)["groups"]
    groups[:] = [g for g in groups
                 if not str(g.get("group") or "").startswith("Topic Mocks")]
    return sum(len(v) for per in shelves.values() for v in per.values())


# --------------------------------------------------------------------------- #
# Verification
# --------------------------------------------------------------------------- #

def all_sets(data):
    """Every set on every shelf, flattened to (institute, set)."""
    out = []
    shelves = (data.get("topicMocks") or {}).get("shelves") or {}
    for section, per_inst in shelves.items():
        for inst, items in per_inst.items():
            for set_obj in items:
                out.append((inst, set_obj))
    return out


def all_shelves(data):
    """(section, institute, [set]) for every shelf that exists."""
    shelves = (data.get("topicMocks") or {}).get("shelves") or {}
    for section, per_inst in shelves.items():
        for inst, items in per_inst.items():
            yield section, inst, items


def verify(data):
    """Every claim the shelves make, re-derived from the data."""
    problems = []
    bank = data["bank"]

    py_papers = [p for p in data["papers"] if is_previous_year(p)]
    if not py_papers:
        problems.append("no previous-year papers found")
    for paper in py_papers:
        paper_ids = [qid for sec in paper.get("sections") or []
                     for qid in sec.get("questionIds") or []]
        if len(paper_ids) != len(set(paper_ids)):
            problems.append(f"{paper_label(paper)} repeats a question ID in its paper")
        declared = paper.get("questionCount")
        if declared is not None and int(declared) != len(paper_ids):
            problems.append(
                f"{paper_label(paper)} declares {declared} questions but its sections hold "
                f"{len(paper_ids)}")
        absent = sorted(set(paper_ids) - set(bank))
        if absent:
            problems.append(
                f"{paper_label(paper)} references {len(absent)} question(s) missing from the bank: "
                f"{absent[:5]}")

    shelves = (data.get("topicMocks") or {}).get("shelves") or {}
    if not shelves:
        problems.append("no topic-mock shelves in the data")
        return problems

    # 1. The old practice-shelf group must be gone. Two copies of the same set
    #    meant the same question could be started from two places and recorded
    #    twice; this feature has exactly one home now.
    for entry in data["practice"]:
        for g in entry.get("groups") or []:
            if str(g.get("group") or "").startswith("Topic Mocks"):
                problems.append(
                    f"the practice shelf {entry.get('stream')!r} still carries a "
                    f"{g.get('group')!r} group -- topic mocks live under Mock -> "
                    f"Previous Year -> Topic Wise only")

    # 2. Every referenced question exists and appears in exactly one set
    #    (or in both of the two sets a cross-listing names).
    owner = {}
    owner_topic = {}
    for inst, set_obj in all_sets(data):
        tm = set_obj.get("topicMock") or {}
        if not tm:
            problems.append(f"{set_obj['id']}: no topicMock block")
            continue
        if tm.get("institute") != inst:
            problems.append(
                f"{set_obj['id']}: filed under {inst!r} but labelled "
                f"{tm.get('institute')!r} -- Indore and Rohtak must not mix")
        ids = [qid for sec in set_obj["sections"] for qid in sec["questionIds"]]
        if len(ids) != set_obj["questionCount"]:
            problems.append(
                f"{set_obj['id']}: card says {set_obj['questionCount']} "
                f"questions, list holds {len(ids)}")
        if len(set(ids)) != len(ids):
            problems.append(f"{set_obj['id']}: a question is listed twice")
        topic_name = tm.get("topic")
        for qid in ids:
            if qid not in bank:
                problems.append(f"{set_obj['id']}: {qid} is not in the bank")
                continue
            if qid in owner:
                # A question may sit in two sets only if it was deliberately
                # cross-listed, and only under the two topics that were declared
                # for it. Anything else is a duplicate that would be marked into
                # two attempt records.
                allowed = set(CROSS_TOPIC.get(qid, ()))
                if not (allowed and topic_name in allowed
                        and owner_topic.get(qid) in allowed):
                    problems.append(
                        f"{qid} is in both {owner[qid]!r} and "
                        f"{set_obj['id']!r}")
            owner.setdefault(qid, set_obj["id"])
            owner_topic.setdefault(qid, topic_name)


    # 3. No set is longer than one sitting, and the split is complete.
    per_topic = {}
    for inst, set_obj in all_sets(data):
        tm = set_obj.get("topicMock") or {}
        ids = [qid for sec in set_obj["sections"] for qid in sec["questionIds"]]
        if len(ids) > SET_SIZE:
            problems.append(
                f"{set_obj['id']}: {len(ids)} questions in one set -- over the "
                f"{SET_SIZE} ceiling, so it needed a second set")
        key = (inst, tm.get("topic"))
        per_topic.setdefault(key, []).append(tm.get("part"))
    for key, parts in per_topic.items():
        if sorted(parts) != list(range(1, len(parts) + 1)):
            problems.append(
                f"{key[1]} ({key[0]}): parts are {sorted(parts)}, expected "
                f"1..{len(parts)} -- a gap means a set was dropped")

    # 4. Provenance: every question is traceable to a previous-year paper, and
    #    every question in a set came from THAT set's institute.
    where = {}
    for paper in py_papers:
        for sec in paper.get("sections") or []:
            for qid in sec.get("questionIds") or []:
                where[qid] = paper
    for inst, set_obj in all_sets(data):
        tm = set_obj.get("topicMock") or {}
        if tm.get("institute") not in INSTITUTE_LABEL:
            problems.append(
                f"{set_obj['id']}: filed under {tm.get('institute')!r}, which is "
                f"not one of {sorted(INSTITUTE_LABEL)}")
        for sec in set_obj["sections"]:
            for qid in sec["questionIds"]:
                if qid not in where:
                    problems.append(
                        f"{set_obj['id']}/{qid}: not from a previous-year paper "
                        f"-- a pattern mock cannot appear on this shelf")
                    continue
                actual = institute_of(where[qid])
                if actual != tm.get("institute"):
                    problems.append(
                        f"{set_obj['id']}/{qid}: came from a {actual} paper but "
                        f"is filed under {tm.get('institute')}")
        note = str(set_obj.get("note") or "")
        for missing in NOT_COVERED:
            if missing in note:
                problems.append(
                    f"{set_obj['id']}: the note names {missing}, which this bank "
                    f"holds no previous-year paper for")

    # 5. No arithmetic label is silently lost.
    by_topic = collect(data)
    claimed = set()
    for spec in ARITHMETIC_TOPICS.values():
        claimed.update(spec["keys"])
    claimed = set()
    for spec in SECTIONS.values():
        for tspec in spec["topics"].values():
            claimed.update(tspec["keys"])
    # Institutes whose papers are held. A held institute's questions are
    # accounted for by the per-topic check below; one we do NOT hold is checked
    # against its certificate note instead, because the shelf exists only to say
    # "we hold none of this" and must not be deleted just because the other
    # institute now has questions.
    held = {institute_of(p) for p in py_papers}
    for key, rows in by_topic.items():
        # Within a section that HAS a shelf, an unclaimed key means real
        # questions are missing -- the check that caught the compound-interest
        # and speed-distance spellings. Sections with no shelf yet (geometry,
        # number system, modern maths, DI, verbal) are simply not this
        # feature's business, and flagging them would cry wolf on every build.
        if not key or key in claimed or key in UNCLASSIFIED_LABELS:
            continue
        if section_of_key(key) is None:
            continue
        problems.append(
            f"{section_of_key(key)} topic key {key!r} has {len(rows)} "
            f"previous-year question(s) and belongs to no topic mock -- add it "
            f"to that section's topic list or to KEY_FOLDS")

    # 5b. Cross-listed questions are on both shelves, and the listing is real.
    on_shelf = {}
    for inst, set_obj in all_sets(data):
        tm = set_obj.get("topicMock") or {}
        for sec in set_obj["sections"]:
            for qid in sec["questionIds"]:
                on_shelf.setdefault(qid, set()).add((tm.get("institute"), tm.get("topic")))
    for qid, topics in CROSS_TOPIC.items():
        where = on_shelf.get(qid, set())
        if not where:
            problems.append(f"cross-topic {qid} is not on any shelf")
            continue
        # The question's own paper decides its institute; it must appear under
        # both declared topics for that one institute.
        insts = {i for i, _ in where}
        if len(insts) != 1:
            problems.append(f"cross-topic {qid} spans institutes {sorted(insts)}")
        for topic in topics:
            if (next(iter(insts)), topic) not in where:
                problems.append(
                    f"cross-topic {qid} is declared for {topic!r} but is not "
                    f"on that shelf -- so a student revising it would miss it")

    # 6. Every question the shelves COULD hold, and should, is on them.
    for topic, spec in [(t, sp) for name in SECTIONS
                        for t, sp in SECTIONS[name]["topics"].items()]:
        want_ids = {qid for key in spec["keys"]
                    for _, _, _, qid in by_topic.get(key, [])}
        # A topic may also claim questions by id, because the paper's label for
        # them is one this bank uses once and a keyword on it would match
        # nothing else. Those ids are part of what the topic wants, so they are
        # not "extras" and must not be reported as undeclared cross-listings.
        want_ids |= set(spec.get("ids") or [])
        if not want_ids:
            # The papers we hold never asked this, or asked it under a label we
            # do not own. That is a coverage fact to report, not a failure:
            # inventing a question to fill the gap is the one thing this shelf
            # must never do.
            continue
        got = set()
        for inst, set_obj in all_sets(data):
            if inst != "cat" and (set_obj.get("topicMock") or {}).get("topic") == topic:
                got.update(qid for sec in set_obj["sections"]
                           for qid in sec["questionIds"])
        if not got:
            # A shelf is filed under the institute its questions came from. A
            # topic that JIPMAT 2022 asked and Indore/Rohtak did not has no In-
            # or-Rohtak questions to file and no certificate to keep, and
            # inventing a set for it would be inventing coverage. Report it.
            topic_insts = {institute_of(where[qid]) for key in spec["keys"]
                           for _, _, _, qid in by_topic.get(key, []) if qid in where}
            if topic_insts and topic_insts <= held and not (topic_insts & {"indore", "rohtak"}):
                print(f"  coverage: {topic} has {len(want_ids)} question(s) "
                      f"from a paper held with no topic shelf ({sorted(topic_insts)})")
                continue
            problems.append(f"{topic}: has {len(want_ids)} previous-year "
                            f"questions but no set on any shelf")
            continue
        missing = want_ids - got
        # A question from another topic is allowed here only when it was
        # deliberately cross-listed into this one.
        declared = set(cross_lists().get(topic, []))
        extra = got - want_ids - declared
        if missing:
            problems.append(
                f"{topic}: {len(missing)} previous-year question(s) missing "
                f"from the shelves: {sorted(missing)[:4]}")
        if extra:
            problems.append(
                f"{topic}: holds {len(extra)} question(s) from another topic "
                f"that were not declared in CROSS_TOPIC: {sorted(extra)[:4]}")

    # CAT has its own explicit topic classification. Every reconstructable
    # checked-in CAT record must be reachable once; void records are allowed
    # only as visibly unscored items. Unreconstructable source slots stay out.
    cat_papers = [p for p in py_papers if institute_of(p) == "cat"]
    if cat_papers:
        expected_items, expected_ids = build_cat_topic_items(cat_papers, bank)
        cat_items = [set_obj for inst, set_obj in all_sets(data) if inst == "cat"]
        actual_ids = {qid for item in cat_items for sec in item["sections"]
                      for qid in sec["questionIds"]}
        expected_occurrences = Counter(qid for item in expected_items
                                       for sec in item["sections"]
                                       for qid in sec["questionIds"])
        actual_occurrences = Counter(qid for item in cat_items
                                     for sec in item["sections"]
                                     for qid in sec["questionIds"])
        if (actual_ids != expected_ids or actual_occurrences != expected_occurrences):
            problems.append(
                "CAT topic coverage is incomplete or has incorrect cross-topic "
                f"placements (missing {sorted(expected_ids - actual_ids)[:5]}, "
                f"unexpected {sorted(actual_ids - expected_ids)[:5]})")
        rc = [item for item in cat_items
              if (item.get("topicMock") or {}).get("topic") == "Reading Comprehension"]
        di = [item for item in cat_items
              if (item.get("topicMock") or {}).get("topic") == "Data Interpretation"]
        if not rc:
            problems.append("CAT Reading Comprehension has no sets")
        if not di:
            problems.append("CAT Data Interpretation has no sets")
        for label, items in (("RC", rc), ("DI", di)):
            for item in items:
                ids = [qid for sec in item["sections"] for qid in sec["questionIds"]]
                passages = {(bank[qid].get("passage") or "").strip() for qid in ids}
                if len(ids) > SET_SIZE or len(passages) != 1 or not next(iter(passages), ""):
                    problems.append(f"{item['id']}: CAT {label} set is not one complete shared-passage set")
        for item in cat_items:
            ids = [qid for sec in item.get("sections") or []
                   for qid in sec.get("questionIds") or []]
            void_count = sum(bool((bank.get(qid) or {}).get("void")) for qid in ids)
            if item.get("unscoredCount", 0) != void_count:
                problems.append(
                    f"{item['id']}: advertises {item.get('unscoredCount', 0)} "
                    f"unscored records but contains {void_count}")
        expected_set_keys = {(x["id"], tuple(x["sections"][0]["questionIds"]))
                             for x in expected_items}
        actual_set_keys = {(x["id"], tuple(x["sections"][0]["questionIds"]))
                           for x in cat_items}
        if expected_set_keys != actual_set_keys:
            problems.append("CAT topic sets differ from the deterministic CAT topic builder")

    # Completeness is about every question in each held real paper, not only
    # questions whose label happens to match one of the topic keywords. This
    # whole-paper cross-check caught JIPMAT 2022 Q31 (labelled "Unit Digit"),
    # which was in the paper and full-paper runner but absent from Topic Wise.
    supported_iim_exams = {"indore", "rohtak", "jipmat"}
    expected_by_exam = {exam: set() for exam in supported_iim_exams}
    for paper in py_papers:
        exam = institute_of(paper)
        if exam not in supported_iim_exams:
            continue
        for sec in paper.get("sections") or []:
            for qid in sec.get("questionIds") or []:
                if qid in bank:
                    # Void items are still real questions asked in the paper;
                    # retain them on the topic shelf with their unscored state.
                    expected_by_exam[exam].add(qid)
    actual_by_exam = {exam: set() for exam in supported_iim_exams}
    for exam, set_obj in all_sets(data):
        if exam not in supported_iim_exams:
            continue
        for sec in set_obj.get("sections") or []:
            actual_by_exam[exam].update(sec.get("questionIds") or [])
    for exam in sorted(supported_iim_exams):
        missing = expected_by_exam[exam] - actual_by_exam[exam]
        unexpected = actual_by_exam[exam] - expected_by_exam[exam]
        if missing or unexpected:
            problems.append(
                f"{exam} topic-wise coverage differs from held paper bank "
                f"(missing {sorted(missing)[:5]}, unexpected {sorted(unexpected)[:5]})")
    return problems


def report(data):
    """Print what every shelf covers, per section and institute."""
    by_topic = collect(data)
    total_all = 0
    print("previous-year papers: "
          + ", ".join(paper_label(p) for p in data["papers"] if is_previous_year(p)))
    for section, spec in SECTIONS.items():
        sets = build_sets(data, None, section)
        if not sets:
            print(f"\n{spec['label']}: no previous-year questions in this bank")
            continue
        total = sum(len(x["ids"]) for x in sets)
        total_all += total
        print(f"\n== {spec['label']} == {total} previous-year questions "
              f"in {len(sets)} set(s)")
        for inst in list(INSTITUTE_LABEL):
            mine = [x for x in sets if x["institute"] == inst]
            if not mine:
                continue
            print(f"  {INSTITUTE_LABEL[inst]} — {sum(len(x['ids']) for x in mine)} "
                  f"questions in {len(mine)} set(s)")
            for x in mine:
                papers = OrderedDict()
                for paper, qid in x["sources"]:
                    k = provenance_text(paper)
                    papers[k] = papers.get(k, 0) + 1
                label = x["topic"] + (f" (set {x['part']}/{x['parts']})"
                                      if x["parts"] > 1 else "")
                print(f"    {label:34s} {len(x['ids']):>3d}   "
                      + ", ".join(f"{k} {v}" for k, v in papers.items()))
    print(f"\n  {'TOTAL':34s} {total_all:>3d}")

    unclass = {k: len(r) for k, r in by_topic.items() if k in UNCLASSIFIED_LABELS}
    if unclass:
        print(f"\n  not placed in any topic (bare 'Arithmetic' label): "
              f"{sum(unclass.values())} questions")
    for section, spec in SECTIONS.items():
        claimed = {k for tspec in spec["topics"].values() for k in tspec["keys"]}
        unplaced = {k for k in by_topic
                    if spec["is_key"](k) and k not in claimed
                    and k not in UNCLASSIFIED_LABELS}
        print(f"  {spec['label']}: topics with questions but no set: {len(unplaced)}")
        have = {x["topic"] for x in build_sets(data, None, section)}
        empty = [t for t in spec["topics"] if t not in have]
        if empty:
            print(f"  {spec['label']}: topics these papers never asked, so no "
                  f"set is offered: {', '.join(empty)}")
    # A key with no section is normally a topic a later pass will own. Some are
    # already owned: a topic whose spec names its questions by id claims them
    # even though its label belongs to no section. Those questions are on a
    # shelf, so counting them as held back would report a gap that is not there.
    by_id = {qid for spec in SECTIONS.values()
             for tspec in spec["topics"].values()
             for qid in (tspec.get("ids") or [])}
    other = len({k for k, rows in by_topic.items()
                 if k and section_of_key(k) is None
                 and any(qid not in by_id for *_, qid in rows)})
    print(f"  topics in other sections, held back for a later pass: {other}")
    return total_all


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    args = ap.parse_args()

    data = load()
    cat_papers, cat_bank = load_cat_records()
    combined = with_cat_records(data, cat_papers, cat_bank)
    if args.check:
        problems = verify(combined)
        for p in problems[:40]:
            print("  " + p)
        if problems:
            print(f"\n{len(problems)} problems")
            return 1
        sets = all_sets(combined)
        n = sum(s["questionCount"] for _, s in sets)
        bits = []
        for section, inst, items in all_shelves(combined):
            bits.append(f"{SECTIONS[section]['label']}/{INSTITUTE_LABEL.get(inst, inst)} "
                        f"{len(items)}")
        print(f"topic mocks clean: {len(sets)} sets ({', '.join(bits)}), {n} "
              f"previous-year questions, every one traceable to a paper, filed "
              f"under the right institute and in the right section")
        return 0

    n = apply(data, cat_papers, cat_bank)
    report(data)
    problems = verify(with_cat_records(data, cat_papers, cat_bank))
    if problems:
        for p in problems[:20]:
            print("  " + p)
        print(f"\nrefusing to write: {len(problems)} problems")
        return 1
    flush(data)
    print(f"\nwrote {n} topic set(s) into the previous-year topic shelves")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
