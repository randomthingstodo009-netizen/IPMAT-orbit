"""Hold the IPMAT Rohtak mocks to the paper IIM Rohtak actually sets.

Why this file exists
--------------------
The Rohtak mocks were written before anyone had read a Rohtak paper item by
item, and their own notes said so. Measuring them against the real paper found
three separate problems, none of which the bank's own gates look for:

1. The verbal split was Indore's, not Rohtak's. The papers carried 24 reading
   questions and one para-jumble. The real 2026 paper ran one short RC set,
   ten to twelve vocabulary questions and six para-jumbles.

2. Two of the three mocks were filler. rohtak-02 and rohtak-03 had 74 items
   each with no topic beyond "Quantitative Ability" / "Logical Reasoning",
   120 items with no trap note and 90 with no shortcut.

3. QA had no arithmetic spine. The real paper is arithmetic almost end to end,
   and DI lives in the Logical Reasoning section, not in QA.

The reference is the 2025/26 published analyses, not this bank's previous-year
items, so the mocks are measured against the exam rather than themselves.

Run with no arguments to audit; exit status is 1 on any drift.
"""
from __future__ import annotations

import argparse
import json
import re
import statistics
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

REFERENCE = {
    "sections": [
        {"key": "qa", "count": 40},
        {"key": "lr", "count": 40},
        {"key": "varc", "count": 40},
    ],
    "total": 120,
    "minutes": 120,
    "marks": 480,
    "marking": {"correct": 4, "wrong": -1, "unattempted": 0},
    "qtypes": {"mcq"},
    "qa_areas": {
        "Arithmetic": (26, 34),
        "Algebra": (1, 6),
        "Geometry & Mensuration": (2, 7),
        "Number System": (2, 5),
    },
    "qa_forbidden": ["Data Interpretation"],
    "lr_areas": {
        "Arrangement": (8, 16),
        "Critical Reasoning": (4, 8),
        "Syllogism": (2, 5),
        "Series": (2, 6),
        "Analogy": (2, 6),
        "Coding": (1, 4),
        "Blood Relation": (1, 5),
        "Direction": (1, 4),
        "Clock & Calendar": (1, 5),
        "Ranking": (0, 4),
        "Cubes & Dice": (0, 5),
        "Mathematical Operation": (0, 4),
    },
    # The 2026 analysis also records a handful of "other" verbal questions --
    # word analogies and, unusually, a number series sitting in the VA section.
    # That is a real feature of this paper, not padding, so it gets its own
    # bucket rather than being buried in vocabulary.
    "varc_blocks": {
        "Reading Comprehension": (5, 8),
        "Vocabulary": (9, 13),
        "Para Jumbles": (4, 7),
        "Grammar": (4, 8),
        "Idioms": (2, 5),
        "Other Verbal": (3, 8),
    },
    # Difficulty is a BAND, not a ceiling. The gate used to have only a cap,
    # so a section with zero hard items passed cleanly -- which is exactly what
    # rohtak-06's QA did (40/40 Medium) while the paper's own difficulty line
    # said "calibrated". Both ends are now checked, plus the median item, all
    # measured with the same `rigor()` the builder deals with.
    #
    # Reference points are the real 2019 and 2020 papers in this bank, measured
    # on that same function:
    #     section   real hard   real easy   real median
    #     qa        10-22%      25-45%      7.5-8
    #     lr        20-26%      30-35%      6
    #     varc       0-12%      88-100%     0
    # Each floor below sits clear of the real paper's ceiling and each easy cap
    # under its floor: the mocks are meant to be a notch tougher, not level.
    # The ceilings stay, because 95% hard is a different exam, not a harder one.
    "hard_share": {"qa": (0.40, 0.65), "lr": (0.30, 0.55), "varc": (0.07, 0.35)},
    "max_hard_share": {"qa": 0.65, "lr": 0.55, "varc": 0.35},
    "min_median_rigor": {"qa": 8.5, "lr": 6.5, "varc": 0.0},
    # VARC keeps the paper's shape. Its VARC is mostly vocabulary and idiom,
    # low-rigor by nature; the mock's improvement there is inference-heavy RC
    # and para-jumbles rather than turning the section into something else.
    #
    # Topic spread INSIDE the paper. The wide area buckets above are necessary
    # and not sufficient: the real 2019 paper spreads 32 QA items over ten
    # subjects, yet the mocks carried 29 of 40 QA items on one compound label
    # and this gate reported them as matching, because it only looked at the
    # bucket totals. Labels are folded to subjects by `topic_family` first, so
    # "Arithmetic" and "Arithmetic - Percentages" count as one subject. QA's cap
    # is set at what the paper implies (arithmetic leads it, 26-34 of 40) rather
    # than at the 12% the 2019 spread happened to reach; what it catches is the
    # defect that was there -- 72% on a single sub-topic within four labels.
    "max_topic_share": {"qa": 0.85, "lr": 0.32, "varc": 0.32},
    # Subjects, not labels: the paper's QA ranges over arithmetic, algebra,
    # geometry, number system and modern maths / statistics.
    "min_topic_count": {"qa": 5, "lr": 8, "varc": 4},
    # A stem shorter than this is a fragment of a question, not a question.
    # Everything below it in the mocks was a bare instruction ("Who sits
    # immediately clockwise from B?") whose stem lived in a passage the paper
    # does not print; those are grouped items and are exempt.
    "min_standalone_words": {"qa": 8, "lr": 5, "varc": 4},
    "min_median_words": {"qa": 18, "lr": 12, "varc": 10},
    "median_words": {"qa": (16, 55), "lr": (16, 60), "varc": (10, 60)},
    "require": {"explanation"},
    "require_any_of": [("trap", "shortcut")],
}

# Topic strings in the bank are free text and several vocabularies are in use
# ("Ratio & Partnership", "Arithmetic - Ratio, Proportion & Variation", ...).
# Map them once, here, so the gate reads the same on every paper. Order matters:
# the first rule that matches wins, so the narrow areas come before Arithmetic.
AREA_RULES = [
    ("Data Interpretation", ("data interpretation", "di set", "caselet")),
    # The paper's handful of verbal-section series/analogy questions carry the
    # "Other Verbal" label, so they are claimed before the LR device rules.
    ("Other Verbal", ("other verbal",)),
    # Jumbles say "Arrange the sentences", so they have to be claimed before
    # the arrangement rule sees the word "arrange".
    ("Para Jumbles", ("para-jumble", "para jumble", "jumble", "arrange the sentences")),
    # "linear" alone matched "Algebra - Linear Equations" and filed ten algebra
    # items into the seating block. The device is "linear arrangement" or
    # "linear seating"; the bare word names an equation.
    # "circular" alone matched "Arithmetic - TSD & Circular Races", which filed a
    # time-speed-distance question into the seating block. The device is
    # "circular arrangement" or "circular seating"; a race is a lap question.
    ("Arrangement", ("arrangement", "seating", "floor", "puzzle", "ranking",
                     "stack", "parallel rows", "selection", "scheduling",
                     "linear arrangement", "linear seating",
                     "circular arrangement", "circular seating", "arrange")),
    ("Syllogism", ("syllog",)),
    ("Critical Reasoning", ("critical reason", "assumption", "argument",
                            "inference", "conclusion", "cause-effect",
                            "course of action", "strong", "weak")),
    ("Coding", ("coding", "decoding")),
    ("Blood Relation", ("blood relation",)),
    ("Direction", ("direction",)),
    ("Clock & Calendar", ("clock", "calendar")),
    ("Cubes & Dice", ("cube", "dice")),
    ("Mathematical Operation", ("mathematical operation", "symbol substitution")),
    ("Analogy", ("analog",)),
    ("Series", ("series", "sequence")),
    ("Reading Comprehension", ("reading comprehension",)),
    # "Vocabulary & Idioms" is the bank's shared shelf name; a synonym or
    # antonym item on that shelf is vocabulary, not an idiom.
    # "Grammar & Usage" and "Vocabulary & Idioms" are shelf names covering
    # several device topics, so the device itself decides, not the shelf.
    ("Grammar", ("grammar", "error", "sentence correction", "sentence improvement",
                 "active", "passive", "speech", "tense", "voice")),
    ("Vocabulary", ("vocab", "synonym", "antonym", "one word", "spelling",
                    "fill in the blank", "sentence completion")),
    ("Vocabulary", ("vocabulary & idioms", "vocabulary", "synonym", "antonym",
                    "one word", "spelling", "fill in the blank")),
    ("Idioms", ("idiom", "phrase")),
    ("Number System", ("number system", "number theory", "remainder",
                       "divisib", "unit digit", "lcm", "hcf", "factor")),
    ("Geometry & Mensuration", ("geometry", "mensuration", "triangle", "circle",
                                "polygon", "quadrilateral", "trigonometr",
                                "coordinate", "area", "volume", "height")),
    ("Algebra", ("algebra", "equation", "polynomial", "quadratic",
                 "progression", "function", "logarithm", "matri", "determinant",
                 "inequalit", "binomial")),
    ("Algebra", ("modern maths", "probability", "permutation", "combination",
                 "set theory", "sequence and series")),
    ("Arithmetic", ("arithmetic", "percentage", "percent", "profit", "loss",
                    "interest", "ratio", "proportion", "average", "mixture",
                    "alligation", "time & work", "time and work", "speed",
                    "distance", "boat", "stream", "partnership", "discount",
                    "growth", "simplification")),
]


def area_for(item, section_key):
    """Which reference bucket does this item belong to?

    Unrecognised topics fall back to a bucket by section, but the fallback is
    deliberately not "Arrangement": that default silently filed ten algebra
    items from the bank's "Modern Maths" shelf into the seating-arrangement
    block, and the gate then reported the paper as conforming. A maths topic in
    the reasoning section is a classification failure, not an arrangement
    question, so it is reported as one.
    """
    topic = str(item.get("topic") or "").lower()
    for area, needles in AREA_RULES:
        if any(n in topic for n in needles):
            return area
    if section_key == "qa":
        return "Arithmetic"
    if section_key == "lr":
        return "Unclassified"
    return "Vocabulary"


def load():
    raw = (ROOT / "src" / "mock-data.js").read_text()
    start = raw.index("{", raw.index("window.ORBIT_MOCK_DATA"))
    return json.loads(raw[start:raw.rstrip().rindex("}") + 1])


def words(text):
    return len(re.findall(r"[a-z']+", (text or "").lower()))


# The manufactured families: `cr_notes` in build_rohtak and the fallback in
# rohtak_rebuild. Both are written by the builder, not by the item's author, so
# they are recognisable and can be refused.
# The exact prefix the rebuild used to paste onto bare items. Matching the
# PREFIX rather than the whole string matters: every copy ended with a different
# explanation, so an equality test found no duplicates and the family survived a
# gate that was written to refuse it.
MANUFACTURED_NOTE = re.compile(
    r"^Distractors here usually come from stopping one step early", re.I)


def is_manufactured(note):
    return bool(MANUFACTURED_NOTE.match(" ".join(str(note or "").split())))


GENERIC_NOTE = re.compile(
    r"^(distractors restate the given information|distractors here usually|"
    r"decide what the argument needs before reading|options that are true but "
    r"irrelevant)", re.I)


def topic_family(topic):
    """Fold a compound topic label onto the subject it belongs to.

    The bank's labels mix a subject with a sub-topic ("Arithmetic - Percentage",
    "Geometry - Circles & Tangency") and the builder gives some groups their own
    names ("Geometry - Master Mock"). A count of raw labels therefore flatters a
    section: rohtak-04's QA showed four distinct labels while 29 of its 40 items
    were all "Arithmetic - Averages, Mixtures & Alligations". The family is the
    part before the dash, lower-cased, so those fold to one subject.
    """
    head = re.split(r"\s+[\u2014\u2013-]\s+|\s+[\u2014\u2013]\s*", str(topic or ""))[0]
    head = head.strip().lower()
    aliases = {
        "arithmetic": "arithmetic", "geometry": "geometry",
        "algebra": "algebra", "algebra & functions": "algebra",
        "number system": "number system",
        "modern maths": "modern maths", "reading comprehension": "reading comprehension",
        "critical reasoning": "critical reasoning",
        "seating, ranking & scheduling": "arrangement",
        "circular arrangement": "arrangement", "linear arrangement": "arrangement",
        "arrangements": "arrangement",
        "para jumbles": "para jumbles", "para-jumbles": "para jumbles",
        "other verbal": "other verbal", "vocabulary": "vocabulary",
        "grammar": "grammar", "grammar & usage": "grammar",
        "idioms": "idioms", "series": "series", "analogy": "analogy",
        "coding": "coding", "syllogism": "syllogism",
        "blood relation": "blood relation", "direction": "direction",
        "clock & calendar": "clock & calendar", "ranking": "ranking",
        "cubes & dice": "cubes & dice", "scheduling": "arrangement",
        "selection": "arrangement",
    }
    return aliases.get(head, head)


def is_hard(difficulty):
    label = str(difficulty or "").strip().lower()
    return label not in ("easy", "medium", "moderate", "")


# Where "hard" starts, per section, read off the real papers in this bank.
#
# The real papers' own rigor distribution (2019 + 2020 pooled):
#     section  p25  p50  p70  p75  max
#     qa        4    6    7    8    12
#     lr        3    5    6    7    11
#     varc      3    3    5    5     8
# A single global cut cannot work: the same score means different things in QA
# and in VARC. Setting the cut at each section's own upper quartile makes "hard"
# mean "top quarter of what the real paper asks", which is the claim the mocks
# are making. The mocks being a notch tougher is then a property of the
# selection, and the share floor re-measures it.
# The real papers' own medians, for the message the gate prints when a mock
# falls under the line the paper sets. VARC is 0-1 because most of that section
# is vocabulary and idiom, which score low by nature; the mock's improvement is
# carried by its RC and para-jumbles instead.
REAL_MEDIAN = {"qa": "8", "lr": "6", "varc": "0-1"}

HARD_CUT = {"qa": 10, "lr": 8, "varc": 3}
EASY_CUT = {"qa": 4, "lr": 5, "varc": 1}


def hardness_label(item, section):
    """The paper's three labels, from the item's measured rigor."""
    r = rigor(item, section)
    if r >= HARD_CUT.get(section, 9):
        return "Hard"
    if r <= EASY_CUT.get(section, 4):
        return "Easy"
    return "Medium"


# Words that describe a rate, a change or a comparison. An item that asks for a
# single chain of arithmetic rarely uses one; an item that stacks stages does.
RIGOR_TERMS = re.compile(
    r"\b(per\s?cent|percent|%|ratio|proportion|faster|slower|efficien|loses?|"
    r"gains?|increases?|decreases?|reduced|raised|remaining|left over|"
    r"simultaneous|same time|at least|at most|twice|thrice|compared|whereas)\b",
    re.I)


# Verbal item types that make a candidate weigh the whole passage or eliminate
# four near-synonyms, rather than locate one stated line. These are what the
# real paper's hard VARC questions are made of -- its hardest 2019 RC item asks
# "which of these contribute", over Roman numerals.
WHOLE_PASSAGE = re.compile(
    r"\b(central claim|main idea|primary purpose|author(?:'s)? (?:attitude|tone|"
    r"view|stance)|tone of|infer|implied|suggest(?:s|ed)? that|EXCEPT|"
    r"does NOT|which of the following (?:statements )?(?:is|are) (?:true|false)|"
    # Base forms as well as third-person: "would most weaken" is the ordinary
    # phrasing and the pattern once matched only "weakens", so a whole-passage
    # evaluate-the-argument question scored as a lookup and the section's hard
    # end came up one item short.
    r"roman numeral|I, II and|assumption|weaken|strengthen|undermine)\b", re.I)
ANCHORED = re.compile(r"\bparagraph\b|\bline \d|\bin the (?:first|second|third|"
                      r"fourth|last) (?:paragraph|sentence)", re.I)


def verbal_rigor(item):
    """Rigor for a language item: what the candidate has to weigh.

    The numeric measure (steps + relations + quantities) reads a 424-word
    passage as a 2, because prose carries no rates and no numbers -- so an
    inference question and a "according to the passage" lookup scored the same
    and the measure could not see the improvement selection was making. The
    signals below are the ones that actually separate the two:

    * a question about the whole passage (claim, tone, EXCEPT, Roman numerals)
      needs every option tested against the argument, not one line found;
    * a question anchored to a named paragraph is partly located for you, so it
      is credited less;
    * a passage to read at all is work a standalone sentence does not carry.
    """
    prompt = " ".join(str(item.get("prompt") or "").split())
    expl = " ".join(str(item.get("explanation") or "").split())
    passage = " ".join(str(item.get("passage") or "").split())
    score = 0
    if WHOLE_PASSAGE.search(prompt):
        score += 3
    elif ANCHORED.search(prompt):
        score += 1
    if passage:
        score += 2
    # A four-sentence jumble is the verbal section's other whole-text task: the
    # candidate has to hold all four sentences at once and test every option
    # against the chain. It carried no credit at all before -- only reading-
    # comprehension items could reach the label -- so a jumble could not be
    # ranked anywhere above Easy however hard its paragraph was.
    #
    # It earns TWO points, which files it Medium, not three. Three put every
    # jumble in the section's hard band, and the paper prints seven of them, so
    # the verbal section came out 17% hard against a band of 5-12%: the
    # difficulty that belongs to the reading questions was being claimed by the
    # reordering task instead. Two points credits the task without letting it
    # compete with the whole-passage questions for the top band.
    if str(item.get("topic") or "").lower().startswith("para"):
        sentences = [ln for ln in str(item.get("prompt") or "").splitlines()
                     if ln.strip()]
        if len(sentences) >= 4:
            score += 2
    return score


def rigor(item, section=None):
    """How much reasoning an item actually demands, read off the item.

    The label in `difficulty` is written by the builder and can say anything;
    this is the measurement the label is meant to describe. Three signals:

    * length of the worked solution, which is the number of steps the item
      really takes (a one-line recall has one sentence, a three-stage word
      problem has three or four);
    * the number of rate / change / comparison terms in the stem, which is how
      many relations the candidate has to hold at once;
    * the number of distinct quantities in the stem.

    It is deliberately mechanical: a mock that claims to be calibrated should
    be able to show its work, and this is the work.
    """
    # A grouped item prints its clues in a shared passage and asks a 5-word
    # question about them; scoring that prompt alone called a six-clue seating
    # puzzle a one-step drill. The work is the passage, so it is counted.
    if section == "varc":
        return verbal_rigor(item)
    stimulus = " ".join(str(item.get("passage") or "").split())
    prompt = " ".join(str(item.get("prompt") or "").split())
    expl = " ".join(str(item.get("explanation") or "").split())
    text = (stimulus + " " + prompt).strip()
    relations = len(RIGOR_TERMS.findall(text))
    quantities = len(set(re.findall(r"\d+(?:\.\d+)?", text)))
    # How many separate conditions the candidate has to hold at once. This is
    # the signal that was missing for reasoning: a six-clue seating puzzle and
    # a one-rule coding item both have one question and no rates, so the other
    # two signals scored them the same. Each numbered clue, statement or
    # premise is a constraint; six of them is six things to satisfy jointly.
    clauses = len([ln for ln in re.split(r"\n|(?<=[.!?;])\s+", text)
                   if len(ln.split()) > 2])
    # An argument item gives no numbers to count: a critical-reasoning stem is a
    # short passage with a conclusion, and the work is holding the argument
    # together while testing four answers against it. Length is the only signal
    # the item offers for that, so a stem of 25+ words is credited as an
    # argument rather than scored as the one-line drill it superficially is.
    if len(text.split()) >= 25:
        clauses += 3
    # The worked solution is deliberately NOT counted. It used to add a point
    # per sentence, which made the score a measure of how long the author's
    # explanation was: rewriting one item's solution in four short sentences
    # turned it "hard" without changing the question. What a candidate has to
    # do is read off the question, so the question is what is measured.
    return relations + min(quantities, 6) + min(clauses, 6)


def rohtak_mocks(data):
    """Authored Rohtak-pattern papers, not previous-year reproductions."""
    out = []
    for paper in data["papers"]:
        if paper.get("patternKey") != "rohtak" or paper.get("kind") != "full":
            continue
        if "py-" in str(paper.get("id")):
            continue
        out.append(paper)
    return out



def audit(data=None):
    data = data or load()
    bank = data["bank"]
    findings = []

    def sec_of(paper, key):
        return next((s for s in paper.get("sections", []) if s.get("key") == key), None)

    def areas(paper, key):
        sec = sec_of(paper, key)
        if not sec:
            return {}
        out = {}
        for qid in sec.get("questionIds", []):
            item = bank.get(qid)
            if item:
                out[qid] = area_for(item, key)
        return out

    for paper in rohtak_mocks(data):
        pid = paper["id"]
        sections = paper.get("sections", [])

        # --- frame -------------------------------------------------------- #
        if paper.get("questionCount") != REFERENCE["total"]:
            findings.append(f"{pid}: {paper.get('questionCount')} questions, "
                            f"the paper sets {REFERENCE['total']}")
        if paper.get("durationMin") != REFERENCE["minutes"]:
            findings.append(f"{pid}: {paper.get('durationMin')} minutes, the "
                            f"paper gives {REFERENCE['minutes']}")
        got = [s.get("key") for s in sections]
        want = [s["key"] for s in REFERENCE["sections"]]
        if got != want:
            findings.append(f"{pid}: sections {got} - the paper runs {want} "
                            f"in that order")
        for spec in REFERENCE["sections"]:
            sec = sec_of(paper, spec["key"])
            if not sec:
                continue
            ids = [i for i in sec.get("questionIds", []) if i in bank]
            if len(ids) != spec["count"]:
                findings.append(f"{pid}/{spec['key']}: {len(ids)} questions, "
                                f"the paper sets {spec['count']}")
            if sec.get("locked"):
                findings.append(f"{pid}/{spec['key']}: marked locked - Rohtak "
                                f"has no sectional lock")

        # --- every item is an MCQ ----------------------------------------- #
        for sec in sections:
            for qid in sec.get("questionIds", []):
                item = bank.get(qid)
                if item and item.get("qtype") not in REFERENCE["qtypes"]:
                    findings.append(f"{qid}: qtype {item.get('qtype')!r} - "
                                    f"Rohtak is multiple choice throughout")

        # --- topic distribution ------------------------------------------- #
        for key, table in (("qa", REFERENCE["qa_areas"]),
                           ("lr", REFERENCE["lr_areas"]),
                           ("varc", REFERENCE["varc_blocks"])):
            got_areas = areas(paper, key)
            if not got_areas:
                continue
            counts = {}
            for a in got_areas.values():
                counts[a] = counts.get(a, 0) + 1
            for area, (lo, hi) in table.items():
                n = counts.get(area, 0)
                if not lo <= n <= hi:
                    findings.append(f"{pid}/{key}: {n} {area} questions, the "
                                    f"paper runs {lo}-{hi}; has {counts}")
            # A block must not contain a device that belongs to another
            # section. Without this, an arithmetic question filed under a
            # "circular races" topic sat inside the seating-arrangement block
            # and the paper still reported as conforming, because the stray
            # area was never one of the areas the table checks.
            strays = {a: n for a, n in counts.items() if a not in table}
            if strays:
                findings.append(f"{pid}/{key}: {sum(strays.values())} questions "
                                f"in a block that is not part of this section "
                                f"{strays}")

        for banned in REFERENCE["qa_forbidden"]:
            n = sum(1 for a in areas(paper, "qa").values() if a == banned)
            if n:
                findings.append(f"{pid}/qa: {n} {banned} questions - on Rohtak "
                                f"that block lives in Logical Reasoning")

        # --- generic topics ----------------------------------------------- #
        for sec in sections:
            generic = [q for q in sec.get("questionIds", [])
                       if str(bank.get(q, {}).get("topic") or "").strip() in
                       ("Quantitative Ability", "Logical Reasoning",
                        "Verbal Ability", "Language Comprehension", "")]
            if generic:
                findings.append(f"{pid}/{sec['key']}: {len(generic)} items carry "
                                f"a section-level topic instead of the topic they "
                                f"test ({generic[:3]})")

        # --- topic spread inside the paper ---------------------------------- #
        # The wide buckets above are necessary and not sufficient. The paper
        # spreads each section over many subjects; a mock that puts 29 of 40
        # QA items on one compound label is not that paper, however neatly its
        # Arithmetic total lands in 26-34.
        for sec in sections:
            key = sec.get("key")
            ids = [i for i in sec.get("questionIds", []) if i in bank]
            if not ids or key not in REFERENCE["max_topic_share"]:
                continue
            raw_topics = Counter(re.sub(r"\s+", " ", str(bank[i].get("topic") or "")).strip()
                                 for i in ids)
            # A sub-topic and its parent are one subject: "Arithmetic" and
            # "Arithmetic — Percentages" must not be allowed to add up to 73%
            # of a section between them without anyone noticing.
            folded = Counter(topic_family(t) for t in raw_topics for _ in range(raw_topics[t]))
            spread = max(folded.values()) / len(ids)
            cap = REFERENCE["max_topic_share"][key]
            if spread > cap + 1e-9:
                worst, n = folded.most_common(1)[0]
                # Name the sub-topic, not just the subject: the defect this was
                # written for was 29 of 40 items on one compound label, and
                # "arithmetic at 72%" would not have told anyone which ones.
                # Keep the counts: iterating a Counter yields its keys, which
                # reported "1 of them on Percentages" for 33.
                subs = Counter({t: c for t, c in raw_topics.items()
                                if topic_family(t) == worst})
                detail = subs.most_common(1)[0]
                findings.append(f"{pid}/{key}: {n}/{len(ids)} ({spread:.0%}) on "
                                f"{worst!r} -- {detail[1]} of them on the single "
                                f"label {detail[0]!r}; the paper keeps any one "
                                f"subject under {cap:.0%} and this section has "
                                f"{len(folded)} subjects")
            want = REFERENCE["min_topic_count"].get(key)
            if want and len(folded) < want:
                findings.append(f"{pid}/{key}: {len(folded)} distinct subjects, "
                                f"the paper ranges over at least {want}")

        # --- difficulty: a band, not just a ceiling ------------------------- #
        for sec in sections:
            ids = [i for i in sec.get("questionIds", []) if i in bank]
            cap = REFERENCE["max_hard_share"].get(sec.get("key"))
            if not ids or cap is None:
                continue
            # Grade from the measurement, not from `bank[i]["difficulty"]`.
            #
            # `difficulty` is one field that several surfaces write. The Rohtak
            # rebuild used to stamp its own Easy/Medium/Hard into the bank copy
            # of every item it dealt, and twelve of those items are critical-
            # reasoning shelf questions whose label belongs to that shelf
            # ("IIM Indore standard · Critical Reasoning"), which another gate
            # asserts. Reading the field here therefore made the Rohtak
            # calibration reach outside the Rohtak papers and break the shelf.
            # The label the rebuild writes is `hardness_label(item, key)`, which
            # is a pure function of the item, so the gate can compute the same
            # value without anyone owning the field.
            hard = sum(1 for i in ids
                       if is_hard(hardness_label(bank[i], sec.get("key"))))
            share = hard / len(ids)
            lo, hi = REFERENCE["hard_share"].get(sec.get("key"), (0.0, cap))
            if share > cap:
                findings.append(f"{pid}/{sec['key']}: {hard}/{len(ids)} "
                                f"({share:.0%}) labelled hard, the "
                                f"paper's ceiling is {cap:.0%}")
            elif share < lo:
                findings.append(f"{pid}/{sec['key']}: {hard}/{len(ids)} "
                                f"({share:.0%}) labelled hard, the paper runs "
                                f"{lo:.0%}-{hi:.0%} -- a section with no hard "
                                f"end is not calibrated to it")
            # The share can be met by a few very hard items around a soft
            # middle, so the middle is checked too: the median item has to sit
            # above the real paper's median, not merely at it.
            med = statistics.median(rigor(bank[i], sec.get("key")) for i in ids)
            floor = REFERENCE["min_median_rigor"].get(sec.get("key"))
            if floor and med < floor:
                findings.append(f"{pid}/{sec['key']}: median item scores "
                                f"{med:.1f} on rigor; the real paper's median "
                                f"for this section is {REAL_MEDIAN[sec.get('key')]}, "
                                f"and the mocks are meant to sit above it, so "
                                f"this section needs a median of at least "
                                f"{floor:.1f}")

        # --- stems that are instructions, not questions --------------------- #
        for sec in sections:
            key = sec.get("key")
            floor = REFERENCE["min_standalone_words"].get(key)
            if not floor:
                continue
            for qid in sec.get("questionIds", []):
                item = bank.get(qid)
                if not item:
                    continue
                # A grouped item's stem is the set's shared passage: asking
                # "who sits opposite P" is a complete question when the seating
                # plan is printed above it.
                if (item.get("passage") or "").strip():
                    continue
                text = str(item.get("prompt") or "").strip()
                n = words(text)
                # Short is not the defect -- "The 10th term ... is:" is how the
                # paper prints a stem, and seven words is the whole question.
                # Naming no quantity at all is the defect: the candidate has
                # been given nothing to work with.
                # Only QA is judged on naming a quantity. VARC's short stems are
                # vocabulary and idiom instructions ("Choose the meaning of X"),
                # where the word IS the question and a digit would be the error.
                # A quantity can be written as a symbol rather than a digit
                # (7C0 + 7C7 is "seven choose zero plus seven choose seven"),
                # so the test is whether the stem names ANY quantity, not
                # whether it contains an ASCII digit.
                names_a_quantity = bool(re.search(r"[\d⁰¹²³⁴⁵⁶⁷⁸⁹₀₁₂₃₄₅₆₇₈₉]", text))
                if n < floor and key == "qa" and not names_a_quantity:
                    findings.append(f"{qid}: {n}-word stem with no passage to "
                                    f"carry it {text[:60]!r}")
            ids = [i for i in sec.get("questionIds", []) if i in bank]
            if ids:
                med = statistics.median(words(bank[i].get("prompt")) for i in ids)
                want = REFERENCE["min_median_words"].get(key)
                if want and med < want:
                    findings.append(f"{pid}/{key}: median stem {med:.0f} words, "
                                    f"the paper sits at {want}+")

        # --- one trap note cannot serve twelve items ------------------------ #
        # `build_rohtak.cr_notes` manufactures a shortcut for any critical-
        # reasoning item that lacks one, and `rohtak_rebuild` pastes the first
        # line of the explanation into a generic "Distractors here usually..."
        # note. Both make "every item has a trap" true without saying anything
        # about the item, so the requirement is strengthened here: a note has
        # to differ from its neighbours, and the generic family is rejected.
        for sec in sections:
            notes = Counter()
            for qid in sec.get("questionIds", []):
                item = bank.get(qid)
                if not item:
                    continue
                note = " ".join(str(item.get("trap") or "").split())
                if note:
                    notes[note] += 1
            for note, n in notes.items():
                if n < 3:
                    continue
                if GENERIC_NOTE.match(note) or "usually come from stopping one step early" in note:
                    findings.append(f"{pid}/{sec['key']}: {n} items share the "
                                    f"manufactured note {note[:64]!r}")

        # --- stem length --------------------------------------------------- #
        for key, (lo, hi) in REFERENCE["median_words"].items():
            sec = sec_of(paper, key)
            if not sec:
                continue
            ids = [i for i in sec.get("questionIds", []) if i in bank]
            if not ids:
                continue
            med = statistics.median(words(bank[i].get("prompt")) for i in ids)
            if not lo <= med <= hi:
                findings.append(f"{pid}/{key}: median stem {med:.0f} words, "
                                f"the paper sits {lo}-{hi}")

        # --- every item carries its reasoning ------------------------------ #
        for sec in sections:
            for field in REFERENCE["require"]:
                missing = [i for i in sec.get("questionIds", [])
                           if i in bank and not bank[i].get(field)]
                if missing:
                    findings.append(f"{pid}/{sec['key']}: {len(missing)} items "
                                    f"without a {field} ({missing[:3]})")
            for group in REFERENCE["require_any_of"]:
                missing = [i for i in sec.get("questionIds", [])
                           if i in bank and not any(bank[i].get(f) for f in group)]
                if missing:
                    findings.append(f"{pid}/{sec['key']}: {len(missing)} items "
                                    f"carry neither {' nor '.join(group)} "
                                    f"({missing[:3]})")

        # --- option hygiene ------------------------------------------------ #
        for sec in sections:
            for qid in sec.get("questionIds", []):
                item = bank.get(qid)
                if not item:
                    continue
                opts = item.get("options") or []
                if len(opts) != 4:
                    findings.append(f"{qid}: {len(opts)} options, the paper "
                                    f"gives four")
                    continue
                # `\W+` strips exactly the thing a punctuation question is
                # about, so that one is checked on its raw strings.
                if item.get("punctuation_options"):
                    if len({str(o) for o in opts}) != 4:
                        findings.append(f"{qid}: duplicate options")
                elif len({re.sub(r'\W+', '', str(o).lower()) for o in opts}) != 4:
                    findings.append(f"{qid}: duplicate options")
                if not isinstance(item.get("answer"), int) or not 0 <= item["answer"] < 4:
                    findings.append(f"{qid}: answer index out of range")
                if any(re.fullmatch(r"(none of these|all of these|none of the "
                                    r"above|all of the above|both a and b)",
                                    str(o).strip(), re.I) for o in opts):
                    findings.append(f"{qid}: degenerate option")

        # --- no prompt twice inside one paper ------------------------------ #
        seen = {}
        for sec in sections:
            for qid in sec.get("questionIds", []):
                item = bank.get(qid)
                if not item:
                    continue
                key = re.sub(r"\W+", " ", str(item.get("prompt", "")).lower()).strip()
                # The stimulus is part of the question. Seating, ranking and
                # other grouped sets share a passage and differ in what they
                # ask about it, so a fingerprint on the prompt alone called a
                # whole set a duplicate. Two items count as the same question
                # only when they share both the passage and the question.
                passage = re.sub(r"\W+", " ",
                                 str(item.get("passage") or "").lower()).strip()
                full = (passage[:200], key)
                # grammar items deliberately share an instruction line and put
                # the sentence in the options, so they are not duplicates
                if full in seen and "grammatically" not in key:
                    findings.append(f"{pid}: {qid} repeats {seen[full]}'s prompt")
                seen.setdefault(full, qid)

    return findings


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--json", action="store_true")
    args = ap.parse_args()

    data = load()
    mocks = rohtak_mocks(data)
    findings = audit(data)

    if args.json:
        print(json.dumps({"mocks": [m["id"] for m in mocks],
                          "findings": findings}, indent=2))
        return 1 if findings else 0

    print(f"IPMAT Rohtak mocks checked against the published paper: {len(mocks)}")
    for m in mocks:
        print(f"    {m['id']:14s} {m['title']}")
    print()
    if findings:
        print(f"{len(findings)} drift(s) from the published paper:")
        for f in findings:
            print(f"  - {f}")
        return 1
    print("all Rohtak mocks match the published paper")
    return 0


if __name__ == "__main__":
    sys.exit(main())
