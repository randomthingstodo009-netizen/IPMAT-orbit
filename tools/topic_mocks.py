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
   2019/2020. We do NOT own JIPMAT, IIM Bangalore or IIM Kozhikode previous-year
   papers -- those exist on the site as pattern mocks. The shelf says so, so a
   student is never told a question is a real JIPMAT question when it is not.

Run:  python3 tools/topic_mocks.py           # write
      python3 tools/topic_mocks.py --check   # verify only
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from collections import OrderedDict, defaultdict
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
    "arithmetic",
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
        "keys": ["ratio proportion"],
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
        "keys": ["indices"],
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

# The sections a student browses. Each is a separate shelf with its own
# institutes, so Arithmetic and Algebra never share a card.
SECTIONS = OrderedDict([
    ("arithmetic", {"label": "Arithmetic", "topics": ARITHMETIC_TOPICS,
                    "is_key": is_arithmetic_key}),
    ("algebra", {"label": "Algebra", "topics": ALGEBRA_TOPICS,
                 "is_key": is_algebra_key}),
])


def section_of_key(key):
    """Which section a normalised topic key belongs to, or None."""
    for name, spec in SECTIONS.items():
        if spec["is_key"](key):
            return name
    return None


def topics_for(section):
    return SECTIONS[section]["topics"]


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
# read and assigned by hand. `verify()` checks each id exists, is a
# previous-year Indore question, and that its primary topic is one of the two.
#
# The pairing is symmetric: listing a question under A means it also appears
# under B, so the two sets always agree.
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
    ("IPMAT Rohtak", "2019, 2020", 2),
]
NOT_COVERED = ["JIPMAT", "IIM Bangalore (BBA DBE)", "IIM Kozhikode (BMS)"]


PREFIX = "window.ORBIT_MOCK_DATA = "
SUFFIX = ";"


def load():
    raw = DATA.read_text(encoding="utf-8")
    return json.loads(raw[raw.index("{"):raw.rstrip().rindex("}") + 1])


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
    """'IPMAT Indore' / 'IPMAT Rohtak' -- the institution, not the year.

    Two paper titles in this bank carry a qualifier after the year
    ("IPMAT Rohtak 2019 (partial)"), so trimming a year off the END of the
    string is not enough -- it produced "IPMAT Rohtak 2019 (partial) 2019" in
    the first run. The year is removed wherever it sits, and a trailing
    qualifier with it.
    """
    label = paper_label(paper)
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
        if not is_previous_year(paper):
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
    """'indore' or 'rohtak'. The two are never pooled in one set."""
    name = exam_short(paper).lower()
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
    """
    by_topic = collect(data)
    sets = []
    for topic, spec in topics_for(section).items():
        rows = []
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
                    "sources": [(paper, qid) for _, paper, _, qid in part],
                })
    return sets


INSTITUTE_LABEL = {"indore": "IIM Indore", "rohtak": "IIM Rohtak", "other": "Other IIMs"}


def make_item(set_spec):
    """The set object, in the shape the practice shelf already renders."""
    topic = set_spec["topic"]
    ids = set_spec["ids"]
    n = len(ids)
    inst = set_spec["institute"]
    section = set_spec.get("section", "arithmetic")
    section_slug = section[:3]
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
    title += f" — {n} previous-year question{'s' if n != 1 else ''}"
    return {
        "id": ("topic-mock-" + section_slug + "-" + inst + "-" +
               re.sub(r"[^a-z0-9]+", "-", topic.lower()).strip("-") +
               (f"-set-{part}" if parts > 1 else "")),
        "kind": "topicmock",
        "title": title,
        "subject": "QA",
        "category": "QA",
        "subcategory": SECTIONS[section]["label"],
        "section": section,
        "subtopicGroup": topic,
        "topicMock": {"institute": inst, "part": part, "parts": parts,
                      "topic": topic},
        "durationMin": max(10, round(n * 1.5)),
        "questionCount": n,
        "correct": 4,
        # Previous-year arithmetic is asked as short answer on the Indore paper,
        # so the negative marking has to be 0 where the paper gave none.
        "negative": 0,
        "negativeSA": 0,
        "locked": False,
        "note": f"Real previous-year questions only. By paper: {tally}.",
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
            "short": "QA",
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


def qa_entry(data):
    for entry in data["practice"]:
        if entry.get("stream") == "QA":
            return entry
    entry = {"id": "practice-QA", "stream": "QA", "title": None, "groups": []}
    data["practice"].append(entry)
    return entry


def apply(data):
    """Write the shelves into the data, and remove the old practice-shelf group.

    These sets now live under Mock -> Previous Year -> Topic Wise, which is
    where the user looked for them. Leaving a second copy on the practice shelf
    would mean the same question could be started from two places and scored
    into two attempt records.
    """
    shelves = build_shelves(data)
    data["topicMocks"] = {
        "shelves": shelves,
        "sections": [{"id": k, "label": v["label"]} for k, v in SECTIONS.items()],
        "note": (
            "Every genuine previous-year question this bank holds on one topic, "
            "with the paper and year printed against each question. Indore and "
            "Rohtak are kept apart because they are different exams; a topic "
            "with more than 30 questions is split into numbered sets. A question "
            "that genuinely needs two topics appears in both. No JIPMAT, IIM "
            "Bangalore or IIM Kozhikode previous-year papers are held here, so "
            "none are claimed."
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
        if not want_ids:
            # The papers we hold never asked this, or asked it under a label we
            # do not own. That is a coverage fact to report, not a failure:
            # inventing a question to fill the gap is the one thing this shelf
            # must never do.
            continue
        got = set()
        for inst, set_obj in all_sets(data):
            if (set_obj.get("topicMock") or {}).get("topic") == topic:
                got.update(qid for sec in set_obj["sections"]
                           for qid in sec["questionIds"])
        if not got:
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
    other = len({k for k in by_topic if k and section_of_key(k) is None})
    print(f"  topics in other sections, held back for a later pass: {other}")
    return total_all


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    args = ap.parse_args()

    data = load()
    if args.check:
        problems = verify(data)
        for p in problems[:40]:
            print("  " + p)
        if problems:
            print(f"\n{len(problems)} problems")
            return 1
        sets = all_sets(data)
        n = sum(s["questionCount"] for _, s in sets)
        bits = []
        for section, inst, items in all_shelves(data):
            bits.append(f"{SECTIONS[section]['label']}/{INSTITUTE_LABEL.get(inst, inst)} "
                        f"{len(items)}")
        print(f"topic mocks clean: {len(sets)} sets ({', '.join(bits)}), {n} "
              f"previous-year questions, every one traceable to a paper, filed "
              f"under the right institute and in the right section")
        return 0

    n = apply(data)
    report(data)
    problems = verify(data)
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
