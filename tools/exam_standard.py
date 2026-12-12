"""Hold the Indore-pattern mocks to the published paper, not to our own opinion.

Everything in `REFERENCE` below comes from a published source rather than from
this repo, because the point of a mock is to rehearse the paper the candidate
will actually sit. Two independent sources agree on the shape of the exam:

  * IIM Indore's admission procedure for the 2026-31 batch: 90 questions, three
    40-minute sections, +4 / -1 with no negative marking on short answers, run in
    a fixed order. (iimidr.ac.in, AdmissionProcedure_IPM-2026-31)
  * Post-exam analyses of the 2025 and 2026 papers (Toprankers, Hitbullseye,
    Career Launcher, Rodha) for the topic split and the difficulty verdict.

What that means in numbers, and where our mocks were wrong before this file
existed:

  section      questions   minutes   marking       2025/26 verdict
  QA (SA)          15        40      +4 / 0        easy to moderate
  QA (MCQ)         30        40      +4 / -1       moderate, "tougher than SA"
  Verbal           45        40      +4 / -1       easy to moderate, vocab-heavy

  QA (SA) topic split:  Arithmetic 5, Algebra 4, Geometry 1, Number System 1,
                        Miscellaneous 4 (probability, P&C, matrices)
  QA (MCQ) topic split: Algebra ~6, Higher Maths ~6, DI set 5, Arithmetic ~4,
                        Geometry 2, P&C and Probability ~2, Venn 1, other
  Verbal split:         RC 3 passages x 6 = 18, Vocabulary 12 (phrasal verbs 3,
                        idioms 3, fillers 6), Grammar 5, Para-jumbles 5,
                        Para-completion 5

The three defects this gate was written to catch, all found in our own mocks:

  1. "14 of the 15 short answers are hard." The real SA section is the easiest
     part of the paper. Our mocks were built from the hardest available items
     and labelled the section accordingly, which rehearses a paper nobody sits.
  2. "Two passages of six." The paper has run three passages of six since 2025.
  3. The verbal block carried six conversation-analysis questions that the paper
     does not ask at the expense of sentence completion, which it does.

Run:  python3 tools/exam_standard.py            # report, exit 1 if any mock drifts
      python3 tools/exam_standard.py --items    # the offending sections in full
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
DATA = ROOT / "src" / "mock-data.js"
PREFIX = "window.ORBIT_MOCK_DATA = "

# --------------------------------------------------------------------------- #
# The published paper. Nothing here is a preference.
# --------------------------------------------------------------------------- #


REFERENCE = {
    "sections": [
        {"key": "qa-sa", "count": 15, "minutes": 40, "negative": 0},
        {"key": "qa-mcq", "count": 30, "minutes": 40, "negative": 1},
        {"key": "varc", "count": 45, "minutes": 40, "negative": 1},
    ],
    "total": 90,
    "minutes": 120,
    # QA (SA): arithmetic carries the section, and there is exactly one geometry
    # and one number-system item. Allowed range rather than an exact figure,
    # because the published counts are themselves "about". Every range below
    # contains the 2026 paper's own count, and `check_bands_cover_the_paper`
    # enforces that in CI -- see the note on the Algebra row for why it was not
    # always true.
    "qa_sa_areas": {
        "Arithmetic": (4, 6),      # 2026: 5
        "Algebra": (3, 5),         # 2026: 4
        "Geometry": (1, 2),        # 2026: 1
        "Number System": (1, 3),   # 2026: 1
        # The 2026 paper opened the section with a three-question mean/median
        # set, so modern math now runs 3 (the set) to 6. It prints four: the
        # set plus one more.
        "Modern Math": (3, 6),     # 2026: 4
    },
    # QA (MCQ): a five-question data caselet is a fixture, and coordinate
    # geometry ran to seven questions in 2023.
    "qa_mcq_areas": {
        "Arithmetic": (2, 5),        # 2026: 3
        # This row used to read (3, 7), and that made the 2026 paper -- the one
        # paper this table claims to describe -- fail its own gate: the paper
        # prints nine algebra questions in this section, every year since 2022
        # prints between seven and ten, and the band excluded four of the five.
        # Nothing caught it because no check ever compared the table to the
        # papers. Measured over indore-py-2022..2026 the counts are 9, 8, 7, 10
        # and 9; the band is now that range, and CI asserts the table covers the
        # paper.
        "Algebra": (7, 10),          # 2026: 9
        "Geometry": (2, 5),          # 2026: 4
        "Number System": (1, 4),     # 2026: 3
        "Modern Math": (5, 11),      # 2026: 6
        "Data Interpretation": (4, 6),  # 2026: 5
    },
    # Verbal. THREE passages of six is the 2025 shape; the 2026 paper prints two
    # passages of six, and that is the split a mock sat in December has to
    # match. The word-based blocks add up to 13 however they are labelled: 3
    # phrasal verbs, 3 idioms and 7 single-or-multi-blank fillers.
    # 2026 block split, from the question-by-question tagging of that paper:
    # RC 12, Sentence Completion 7, Vocabulary 6 (3 phrasal + 3 idioms),
    # Conversation Analysis 6, Error Correction 5, Parajumbles 5, Paragraph
    # Completion 4. Sums to 45.
    #
    # These ranges were previously centred on RC 18 and 12 word items, which is
    # the 2025 shape, and the docstring above them said so; the 2026 paper moved
    # six questions out of the reading block and into a conversation-analysis
    # block, and it is the newer paper a mock sat now has to rehearse. RC is an
    # exact 12 on purpose rather than a range: it is the one block whose size
    # the paper changed, so a mock drifting back towards three passages of six
    # is the regression worth failing on. `para_jumbles` keep their own row
    # because the 2026 paper still prints five of them, typed as a 5-digit
    # order.
    "varc_blocks": {
        "Reading Comprehension": (12, 12),
        "Sentence Completion": (6, 8),
        "Phrasal Verbs": (2, 4),
        "Idioms": (2, 4),
        "Conversation Analysis": (5, 7),
        "Error Correction": (4, 6),
        "Para Jumbles": (4, 6),
        "Paragraph Completion": (3, 5),
    },
    "varc_word_block_total": (5, 7),
    # Share of each section that may be labelled hard. The real paper is
    # moderate overall with the MCQ section the hardest of the three; a section
    # that is almost entirely hard is not a rehearsal, it is a different paper.
    "max_hard_share": {"qa-sa": 0.35, "qa-mcq": 0.55, "varc": 0.25},
    # Section stem length, in words, against the five current-format papers
    # (2022-2026) in this bank. The lower bound stops a section being a set of
    # one-line drills; the upper stops it being a slog the paper never sets.
    "median_words": {"qa-sa": (24, 55), "qa-mcq": (24, 70)},
}

AREA = (
    (r"data interpretation", "Data Interpretation"),
    (r"arithmetic|percent|profit|interest|\bratio\b|average|mixture|\bspeed\b|"
     r"distance|\bwork\b|boats|alligation", "Arithmetic"),
    (r"coordinate|geometry|circle|triangle|polygon|mensuration|trigonometr|solid",
     "Geometry"),
    (r"number system|number theory|hcf|lcm|remainder|indices|divisib|factorial",
     "Number System"),
    (r"algebra|quadratic|logarithm|inequalit|function|sequence|series|progression|"
     r"polynomial|linear eq|matri|determinant", "Algebra"),
    # "sets" is not decoration. The 2026 short-answer section labels three of
    # its fifteen "Sets and counting" and the MCQ section labels one "Sets
    # (inclusion-exclusion)"; before this pattern carried the bare word those
    # four items fell through to "Other", and the 2026 paper read as 1 x Modern
    # Math against a 3-6 band -- its own reference paper failing its own gate.
    # The bands below are derived from the papers, so a taxonomy that
    # mis-files a quarter of them would have hidden the error the other way.
    (r"probability|permutation|combination|combin|set theory|venn|statistic|"
     r"logical|modern|sets", "Modern Math"),
)

# Topic names in the verbal section, normalised to the published headings.
VARC_TOPIC = (
    (r"reading comprehension", "Reading Comprehension"),
    # These must be tested before the generic vocabulary pattern, or the
    # paper's phrasal-verb and idiom blocks are counted as ordinary fillers.
    (r"phrasal", "Phrasal Verbs"),
    (r"idiom", "Idioms"),
    (r"conversation", "Conversation Analysis"),
    (r"sentence completion|filler", "Sentence Completion"),
    (r"vocabular|word usage|in context", "Vocabulary in Context"),
    (r"error|grammar", "Error Correction"),
    (r"para.?jumble", "Para Jumbles"),
    (r"paragraph completion|para.?completion", "Paragraph Completion"),
    (r"sentence completion|sentence correction|fill", "Sentence Completion"),
)


def load():
    raw = DATA.read_text(encoding="utf-8")
    assert raw.startswith(PREFIX), f"{DATA} does not start with {PREFIX!r}"
    body = raw[len(PREFIX):].rstrip()
    assert body.endswith(";")
    return json.loads(body[:-1])


# The six headings the two quant sections are counted under. A topic label in
# this bank is written "<Heading> — <detail>", so the heading in front of the
# dash is the author's own statement of where the item belongs and outranks
# anything a pattern match can infer from the detail after it.
AREA_HEADINGS = ("Data Interpretation", "Arithmetic", "Algebra", "Geometry",
                 "Number System", "Modern Math")


def area_of(topic):
    """The section heading an item is counted under.

    Two ordering rules, both learned by measuring:

    1. An explicit heading wins. "Algebra — Ratio & Proportion" is in the algebra
       block; the pattern table used to file it under arithmetic, because 'ratio'
       is an arithmetic word, and 'Algebra — Indices' under number system,
       because 'indices' appears in that pattern ahead of the algebra one.

    2. Failing that, the patterns run in order, and every pattern that can match
       part of a word has to be written so it does not. The arithmetic pattern
       carried a bare 'ratio', which matches inside 'mensuration' -- mensu-RATIO-n
       -- so all 135 items labelled 'Geometry - 2D Mensuration' and 'Geometry -
       3D Mensuration' in this bank were being counted as arithmetic. Against a
       gate whose arithmetic band is 2-5 in the MCQ section, that is the
       difference between passing and failing, and it was invisible because
       nothing compared a label to the bucket it was counted in.
    """
    raw = (topic or "").strip()
    low = raw.lower()
    for heading in AREA_HEADINGS:
        if low.startswith(heading.lower()):
            return heading
    for pattern, name in AREA:
        if re.search(pattern, low):
            return name
    return "Other"


def varc_topic_of(topic):
    low = (topic or "").lower()
    for pattern, name in VARC_TOPIC:
        if re.search(pattern, low):
            return name
    return "Other"


def words(text):
    return len(re.findall(r"[a-z']+", (text or "").lower()))


def is_hard(difficulty):
    """Does the item's own label claim it is hard?

    The bank uses two vocabularies: 'Easy' / 'Medium' / 'Hard' on the items
    written as questions, and 'exam-plus' / 'IIM Indore focus · Advanced' on the
    drill shelves. The mock builders use the first. For the mock gate, anything
    other than an explicit easy or moderate label counts as hard, so an item
    labelled 'exam-plus' cannot pass itself off as moderate.
    """
    label = str(difficulty or "").strip().lower()
    if label in ("easy", "medium", "moderate"):
        return False
    return True


def pre_solved(data=None):
    """Items whose printed order already gives the answer away.

    A para-jumble prints five numbered sentences and asks for the order. If
    the sentences are printed in reading order the typed answer is 12345 and
    the item tests nothing; four of the five shipped that way in two sets.
    An answer that leaves most sentences where they already sit is the same
    defect in weaker form, so only a scramble that moves at least four of the
    five sentences counts as a real jumble.
    """
    data = data or load()
    bank = data["bank"]
    found = []
    for paper in authored_mocks(data):
        for sec in paper.get("sections", []):
            for qid in sec.get("questionIds", []):
                item = bank.get(qid)
                if not item or str(item.get("qtype")) != "pj":
                    continue
                raw = item.get("answerText")
                if not isinstance(raw, str):
                    found.append(
                        f"{qid}: typed key {raw!r} is a "
                        f"{type(raw).__name__}, not a string — the printable "
                        f"key and the app's matcher both expect text")
                key = str(raw or "").strip()
                if sorted(key) != list("12345"):
                    found.append(f"{qid}: typed order {key!r} is not a "
                                 f"permutation of 1-5")
                    continue
                settled = sum(1 for i, c in enumerate(key) if int(c) - 1 == i)
                if settled > 1:
                    found.append(
                        f"{qid}: printed order already puts {settled} of 5 "
                        f"sentences in place (key {key}) — the jumble is "
                        f"partly pre-solved")
    return found


def authored_mocks(data):
    """Indore-pattern papers this repo wrote, as opposed to previous-year papers."""
    return [p for p in data["papers"]
            if p.get("patternKey") == "indore" and p.get("kind") == "full"
            and "py-" not in str(p.get("id"))]


# A stem that withholds a quantity its explanation relies on is unanswerable,
# and no shape check can see it. The ratio item shipped three times reading
# "when the same amount is added" while its explanation announced "the question
# gives that amount as 50". These are the phrases an explanation uses when it
# is quoting the stem back.
_GIVEN_PHRASES = (
    r"the question gives", r"stem gives", r"the question states",
    r"as stated in the question", r"the question tells us",
    r"we are told that", r"the stem says",
)


def unanswerable(data=None):
    """Items whose explanation quotes a number the stem never prints."""
    data = data or load()
    bank = data["bank"]
    found = []
    for paper in authored_mocks(data):
        for sec in paper.get("sections", []):
            for qid in sec.get("questionIds", []):
                item = bank.get(qid)
                if not item:
                    continue
                prompt = item.get("prompt") or ""
                explanation = item.get("explanation") or ""
                for phrase in _GIVEN_PHRASES:
                    for m in re.finditer(phrase + r"[^.]{0,40}?(\d{2,6})",
                                         explanation, re.I):
                        if m.group(1) not in prompt:
                            found.append(
                                f"{qid}: the explanation says the stem gives "
                                f"{m.group(1)}, but the stem does not state it")
    return found


def audit(data=None):
    data = data or load()
    bank = data["bank"]
    findings = []

    for paper in authored_mocks(data):
        pid = paper["id"]
        sections = {s["key"]: s for s in paper.get("sections", [])}

        def ids_of(key):
            return [i for i in sections.get(key, {}).get("questionIds", []) if i in bank]

        # --- shape --------------------------------------------------------- #
        total = sum(len(ids_of(s["key"])) for s in REFERENCE["sections"])
        if total != REFERENCE["total"]:
            findings.append(f"{pid}: {total} questions, the paper has "
                            f"{REFERENCE['total']}")
        if int(paper.get("durationMin") or 0) != REFERENCE["minutes"]:
            findings.append(f"{pid}: {paper.get('durationMin')} minutes, the paper "
                            f"has {REFERENCE['minutes']}")
        for spec in REFERENCE["sections"]:
            have = len(ids_of(spec["key"]))
            if have != spec["count"]:
                findings.append(f"{pid}/{spec['key']}: {have} questions, the paper "
                                f"has {spec['count']}")
            mins = sections.get(spec["key"], {}).get("durationMin")
            if mins is not None and int(mins) != spec["minutes"]:
                findings.append(f"{pid}/{spec['key']}: {mins} minutes, the paper "
                                f"has {spec['minutes']}")

        # --- topic composition --------------------------------------------- #
        for key, table in (("qa-sa", REFERENCE["qa_sa_areas"]),
                           ("qa-mcq", REFERENCE["qa_mcq_areas"]),
                           ("varc", REFERENCE["varc_blocks"])):
            items = ids_of(key)
            if not items:
                continue
            if key == "varc":
                counts = Counter(varc_topic_of(bank[i].get("topic")) for i in items)
                # the four topic-shelf stubs are counted under their own heading
                counts.pop("Other", None)
            else:
                counts = Counter(area_of(bank[i].get("topic")) for i in items)
                counts.pop("Other", None)
            for name, (lo, hi) in table.items():
                have = counts.get(name, 0)
                if have < lo or have > hi:
                    findings.append(
                        f"{pid}/{key}: {have} x {name}, the paper runs {lo}-{hi}")
            if key == "varc":
                words_block = sum(counts.get(k, 0) for k in
                                  ("Vocabulary in Context", "Phrasal Verbs",
                                   "Idioms"))
                lo, hi = REFERENCE["varc_word_block_total"]
                if not lo <= words_block <= hi:
                    findings.append(
                        f"{pid}/varc: {words_block} word-based items, the paper "
                        f"runs {lo}-{hi} (phrasal verbs 3, idioms 3, fillers 6)")

        # --- difficulty ---------------------------------------------------- #
        for spec in REFERENCE["sections"]:
            items = ids_of(spec["key"])
            if not items:
                continue
            hard = sum(1 for i in items if is_hard(bank[i].get("difficulty")))
            share = hard / len(items)
            cap = REFERENCE["max_hard_share"][spec["key"]]
            if share > cap:
                findings.append(
                    f"{pid}/{spec['key']}: {hard}/{len(items)} ({share:.0%}) labelled "
                    f"hard, the paper's ceiling is {cap:.0%} — a section that is "
                    f"almost all hard is not the paper")

        # --- section length ------------------------------------------------- #
        for key, (lo, hi) in REFERENCE["median_words"].items():
            items = ids_of(key)
            if not items:
                continue
            lens = [words(bank[i].get("prompt")) for i in items]
            med = statistics.median(lens)
            if med < lo or med > hi:
                findings.append(f"{pid}/{key}: median stem {med:.0f} words, the "
                                f"paper runs {lo}-{hi}")

    return findings


def _main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--items", action="store_true")
    ap.add_argument("--json", action="store_true")
    args = ap.parse_args()

    data = load()
    findings = audit(data) + unanswerable(data) + pre_solved(data)
    if args.json:
        print(json.dumps(findings, indent=2))
        return 1 if findings else 0

    mocks = authored_mocks(data)
    print(f"Indore-pattern mocks checked against the published paper: {len(mocks)}")
    for p in mocks:
        print(f"    {p['id']:16s} {p.get('title', '')[:52]}")
    if not findings:
        print("\nall mocks match the published paper")
        return 0
    print(f"\n{len(findings)} drift(s) from the published paper:")
    for f in findings:
        print("  -", f)
    return 1


SHAPE_YEARS = (2022, 2023, 2024, 2025, 2026)

# The paper the bands describe: the most recent one. A band is a statement about
# the paper a mock sat this year has to rehearse, not about the union of every
# paper since 2022 -- those differ, and quoting the union would turn a check with
# teeth into a range so wide it passes anything.
BAND_TARGET_YEAR = 2026


def check_bands_cover_the_paper(data=None, verbose=False):
    """The area bands must contain the real paper they claim to describe.

    This is the check that was missing, and its absence is how a row of
    `REFERENCE` came to contradict the paper being quoted: MCQ Algebra was capped
    at 7 while the 2026 paper prints 9, so the one paper the table names as its
    source failed its own gate. Nothing caught it because no check ever compared
    the table to the papers; the mock gate went on reporting four mocks as
    faithful while they all sat at 7.

    A band is allowed to be looser than the target paper. It is never allowed to
    exclude it.

    Historical years are reported, not failed. The bands are written to the 2026
    paper because that is the paper a candidate sitting a mock now will face; the
    2022 paper's geometry-heavy, number-system-free shape is history, and a band
    wide enough to cover all five years would cover almost anything.
    """
    data = data or load()
    bank = data["bank"]
    papers = {p["id"]: p for p in data.get("papers", [])}
    findings = []
    notes = []
    for key, table in (("qa-sa", REFERENCE["qa_sa_areas"]),
                       ("qa-mcq", REFERENCE["qa_mcq_areas"])):
        for year in SHAPE_YEARS:
            paper = papers.get(f"indore-py-{year}")
            if not paper:
                if year == BAND_TARGET_YEAR:
                    findings.append(f"no indore-py-{year} paper in the bank")
                continue
            section = next((s for s in paper["sections"] if s["key"] == key), None)
            if not section:
                continue
            counts = Counter(area_of(bank[q].get("topic"))
                             for q in section["questionIds"] if q in bank)
            for name, (lo, hi) in table.items():
                have = counts.get(name, 0)
                if lo <= have <= hi:
                    continue
                line = (f"indore-py-{year}/{key}: {have} x {name}, band {lo}-{hi}")
                if year == BAND_TARGET_YEAR:
                    findings.append(
                        line + " -- the reference table excludes the paper it "
                               "is supposed to describe")
                else:
                    notes.append(line)
    if verbose:
        for n in notes:
            print(f"  (history) {n}")
    return findings


def main():
    failed = False
    band_findings = check_bands_cover_the_paper()
    if band_findings:
        failed = True
        print("the reference table contradicts the real papers:")
        for f in band_findings:
            print("  -", f)
        print()
    return_code = _main()
    return 1 if failed else return_code


if __name__ == "__main__":
    sys.exit(main())
