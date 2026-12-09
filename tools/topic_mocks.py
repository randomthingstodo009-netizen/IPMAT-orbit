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


def is_arithmetic_key(key):
    """Is this normalised topic key an arithmetic topic?"""
    return any(word in str(key) for word in ARITHMETIC_KEY_WORDS)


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


def build_sets(data):
    """One set per arithmetic topic, or None when the topic has no PY questions."""
    by_topic = collect(data)
    sets = []
    for topic, spec in ARITHMETIC_TOPICS.items():
        rows = []
        for key in spec["keys"]:
            rows.extend(by_topic.get(key, []))
        if not rows:
            continue
        # A question can carry one label only, but overlapping label lists
        # (Percentages & P&L belongs to two topics) mean the same id can be
        # claimed twice. Keep the first claim so no question is asked twice.
        seen, unique = set(), []
        for year, paper, order, qid in rows:
            if qid in seen:
                continue
            seen.add(qid)
            unique.append((year, paper, order, qid))
        unique.sort(key=lambda r: (r[0], r[2]))
        sets.append({
            "topic": topic,
            "spec": spec,
            "ids": [qid for _, _, _, qid in unique],
            "sources": [(paper, qid) for _, paper, _, qid in unique],
        })
    return sets


def make_item(set_spec, per_question_note=True):
    """The practice-shelf set object, in the shape the shelf already renders."""
    topic = set_spec["topic"]
    ids = set_spec["ids"]
    n = len(ids)
    papers = OrderedDict()
    for paper, qid in set_spec["sources"]:
        papers.setdefault(provenance_text(paper), 0)
        papers[provenance_text(paper)] += 1
    tally = " · ".join(f"{k} ({v})" for k, v in papers.items())
    papers_line = ", ".join(papers.keys())
    return {
        "id": "topic-mock-arith-" + re.sub(r"[^a-z0-9]+", "-", topic.lower()).strip("-"),
        "kind": "practice",
        "title": f"{topic} — {n} previous-year question{'s' if n != 1 else ''}",
        "subject": "QA",
        "category": "QA",
        "subcategory": "Arithmetic",
        "subtopicGroup": topic,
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
        "sections": [{
            "key": "main",
            "short": "QA",
            "label": topic,
            "qtype": "mixed",
            "count": n,
            "questionIds": ids,
        }],
    }


def build_group(data):
    sets = build_sets(data)
    if not sets:
        return None
    items = [make_item(s) for s in sets]
    total = sum(i["questionCount"] for i in items)
    covered = ", ".join(f"{name} {years}" for name, years, _ in COVERAGE)
    missing = ", ".join(NOT_COVERED)
    return {
        "group": GROUP_NAME,
        "blurb": (f"{total} real previous-year questions across "
                  f"{len(items)} arithmetic topics. Sources in this bank: "
                  f"{covered}. No {missing} previous-year papers are held here, "
                  f"so none are claimed."),
        "items": items,
    }


def qa_entry(data):
    for entry in data["practice"]:
        if entry.get("stream") == "QA":
            return entry
    entry = {"id": "practice-QA", "stream": "QA", "title": None, "groups": []}
    data["practice"].append(entry)
    return entry


def apply(data):
    group = build_group(data)
    if not group:
        return 0
    groups = qa_entry(data)["groups"]
    # Match by PREFIX, not by exact name. Renaming the group once left the old
    # group in place next to the new one, so QA showed two Topic Mocks tiles.
    # Any group whose name starts with "Topic Mocks" is this feature's, and only
    # the first is kept.
    stale = [i for i, g in enumerate(groups)
             if str(g.get("group") or "").startswith("Topic Mocks")]
    if stale:
        groups[stale[0]] = group
        for i in reversed(stale[1:]):
            groups.pop(i)
    else:
        # First, so it is the first thing a student sees on the QA shelf: this
        # is the most directly useful set of questions the site holds.
        groups.insert(0, group)
    return len(group["items"])


# --------------------------------------------------------------------------- #
# Verification
# --------------------------------------------------------------------------- #

def verify(data):
    """Every claim the shelf makes, re-derived from the data."""
    problems = []
    bank = data["bank"]

    py_papers = [p for p in data["papers"] if is_previous_year(p)]
    if not py_papers:
        problems.append("no previous-year papers found")

    # 1. The shelf exists and its sets are well formed.
    group = None
    for entry in data["practice"]:
        for g in entry.get("groups") or []:
            if g.get("group") == GROUP_NAME:
                group = g
    if not group:
        problems.append("the topic-mock group is missing from the QA shelf")
        return problems

    # 2. Every referenced question exists, is a previous-year question, and
    #    appears in exactly one topic set.
    owner = {}
    for set_obj in group["items"]:
        for sec in set_obj["sections"]:
            ids = sec["questionIds"]
            if len(ids) != set_obj["questionCount"]:
                problems.append(
                    f"{set_obj['id']}: card says {set_obj['questionCount']} "
                    f"questions, list holds {len(ids)}")
            if len(set(ids)) != len(ids):
                problems.append(f"{set_obj['id']}: a question is listed twice")
            for qid in ids:
                if qid not in bank:
                    problems.append(f"{set_obj['id']}: {qid} is not in the bank")
                    continue
                if qid in owner:
                    problems.append(
                        f"{qid} is in both {owner[qid]!r} and {set_obj['id']!r}")
                owner[qid] = set_obj["id"]

    # 3. Provenance: every question in the shelf is traceable to a real
    #    previous-year paper, and the note names that paper.
    where = {}
    for paper in py_papers:
        for sec in paper.get("sections") or []:
            for qid in sec.get("questionIds") or []:
                where[qid] = paper
    for set_obj in group["items"]:
        for sec in set_obj["sections"]:
            for qid in sec["questionIds"]:
                if qid not in where:
                    problems.append(
                        f"{set_obj['id']}/{qid}: not from a previous-year paper "
                        f"-- a pattern mock cannot appear on this shelf")
        # The note must not name a paper we do not hold.
        note = str(set_obj.get("note") or "")
        for missing in NOT_COVERED:
            if missing in note:
                problems.append(
                    f"{set_obj['id']}: the note names {missing}, which this bank "
                    f"holds no previous-year paper for")

    # 4. No arithmetic label is silently lost: every label in a topic's list,
    #    and every unclassified one, is accounted for.
    by_topic = collect(data)
    claimed = set()
    for spec in ARITHMETIC_TOPICS.values():
        claimed.update(spec["keys"])
    for key, rows in by_topic.items():
        # Scoped to ARITHMETIC, on purpose. This phase builds the arithmetic
        # shelf only; geometry, algebra, DI and the verbal topics have their own
        # previous-year questions and no set yet, and flagging them would make
        # this check cry wolf on every build until those phases land. Within
        # arithmetic, however, an unclaimed key means real questions are
        # missing from the shelf -- that is the check which caught the
        # compound-interest and speed-distance spellings.
        if not key or key in claimed or key in UNCLASSIFIED_LABELS:
            continue
        if not is_arithmetic_key(key):
            continue
        problems.append(
            f"arithmetic topic key {key!r} has {len(rows)} previous-year "
            f"question(s) and belongs to no topic mock -- add it to "
            f"ARITHMETIC_TOPICS or to KEY_FOLDS")

    # 5. Every question the shelf COULD hold, and should, is on it.
    for topic, spec in ARITHMETIC_TOPICS.items():
        # Overlapping key lists can count one question twice; the real target
        # is the number of distinct ids.
        want_ids = {qid for key in spec["keys"]
                    for _, _, _, qid in by_topic.get(key, [])}
        if not want_ids:
            # The papers we hold never asked this, or asked it under a label we
            # do not own. That is a coverage fact to report, not a failure:
            # inventing a question to fill the gap is the one thing this shelf
            # must never do.
            continue
        got = None
        for set_obj in group["items"]:
            if set_obj["subtopicGroup"] == topic:
                got = set_obj["sections"][0]["questionIds"]
        if got is None:
            problems.append(f"{topic}: has {len(want_ids)} previous-year "
                            f"questions but no set on the shelf")
        elif set(got) != want_ids:
            missing = want_ids - set(got)
            extra = set(got) - want_ids
            problems.append(
                f"{topic}: set holds {len(got)} questions, the papers hold "
                f"{len(want_ids)}"
                + (f"; missing {sorted(missing)[:3]}" if missing else "")
                + (f"; unexpected {sorted(extra)[:3]}" if extra else ""))
    return problems


def report(data):
    """Print what the shelf covers, so the gap is visible when it changes."""
    by_topic = collect(data)
    sets = build_sets(data)
    total = sum(len(s["ids"]) for s in sets)
    print(f"previous-year papers: "
          f"{', '.join(paper_label(p) for p in data['papers'] if is_previous_year(p))}")
    print(f"\n{'topic':34s} {'PY questions':>13s}  papers")
    for s in sets:
        papers = OrderedDict()
        for paper, qid in s["sources"]:
            papers[provenance_text(paper)] = papers.get(provenance_text(paper), 0) + 1
        spread = ", ".join(f"{k} {v}" for k, v in papers.items())
        print(f"  {s['topic']:32s} {len(s['ids']):>13d}  {spread}")
    print(f"\n  {'TOTAL':32s} {total:>13d}")
    unclass = {l: len(r) for l, r in by_topic.items() if l in UNCLASSIFIED_LABELS}
    if unclass:
        print(f"\n  not placed in any topic (bare 'Arithmetic' label, cannot be "
              f"placed without guessing): {sum(unclass.values())} questions")
    claimed = {k for spec in ARITHMETIC_TOPICS.values() for k in spec["keys"]}
    # Scoped to arithmetic: the other 78 keys are algebra, geometry, DI and the
    # verbal topics, which have their own previous-year questions and are not
    # this feature's business. Reporting them here read as "78 arithmetic
    # questions unaccounted for", which was simply wrong.
    unplaced = {k for k in by_topic
                if is_arithmetic_key(k) and k not in claimed
                and k not in UNCLASSIFIED_LABELS}
    print(f"  arithmetic topics with previous-year questions but no set: "
          f"{len(unplaced)}")
    other = len([k for k in by_topic if k and not is_arithmetic_key(k)])
    print(f"  non-arithmetic topics held back for a later pass: {other}")
    have = {x["topic"] for x in sets}
    empty = [t for t in ARITHMETIC_TOPICS if t not in have]
    if empty:
        print("  topics these papers have no question for, so no set is "
              "offered: " + ", ".join(empty))
    return total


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
        group = [g for e in data["practice"] for g in (e.get("groups") or [])
                 if g.get("group") == GROUP_NAME][0]
        n = sum(i["questionCount"] for i in group["items"])
        print(f"topic mocks clean: {len(group['items'])} topics, {n} previous-year "
              f"questions, every one traceable to a paper")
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
    print(f"\nwrote {n} topic set(s) into the QA practice shelf")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
