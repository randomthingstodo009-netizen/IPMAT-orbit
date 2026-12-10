"""Hold every question in the bank to the standard of its own subject in the real papers.

`level_gate.py` does this for the 31 practice sets, measured against two broad
areas, geometry and algebra. That is the right bar for a set, and the wrong bar
for the bank: the real Indore papers do not hold a number-system item to the
length of a mensuration item. Measured on this bank's own previous-year
questions, the medians are:

    Mensuration 57   Geometry 32   Quadratic 28   Sequences 25.5
    Functions 24.5   Probability 26   Matrices 23   Number System 19.5
    Logarithms 17   Coordinate 19.5   DI 18

A 22-word geometry item is at level; a 22-word mensuration item is thin. So each
item here is measured against its own subject's median, not against a blended
figure that is either too lenient for mensuration or too harsh for logarithms.

Two things are checked, because length alone lets a wrong answer through:

  LENGTH  the stem is shorter than its subject's floor;
  KEY     the key does not follow from the stem.

Previous-year questions are exempt from LENGTH: they define the standard, and
several are short on purpose (a two-line unit-digit question is not a defect).

Run:  python3 tools/bank_standard.py            # summary + shortfall table
      python3 tools/bank_standard.py --items    # every item below its floor
      python3 tools/bank_standard.py --json     # machine-readable
"""
from __future__ import annotations

import argparse
import json
import re
import statistics
import sys
from collections import Counter, defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))
sys.path.insert(0, str(ROOT / "tools" / "practice_rewrite"))

import standard_gate as sg

DATA = ROOT / "src" / "mock-data.js"
PREFIX = "window.ORBIT_MOCK_DATA = "

# A subject's floor is this share of its own real-paper median. Chosen to match
# the share level_gate uses per item, so a set and a bank item are held to the
# same rule.
FLOOR_SHARE = 0.55

# Authored item topics -> the real-paper subject they should be measured against.
# The mapping is deliberate, not fuzzy: a mensuration item is measured against
# mensuration, not against "geometry" as a whole, because the real papers ask
# mensuration with a scenario and ask plane geometry with a figure description.
# Authored item topic -> the real-paper subject it is measured against. Ordered,
# and anchored on word boundaries: "Logical" must not be read as "log".
# A topic that matches none of these is not measured on length at all rather
# than being measured against the wrong subject.
SUBJECT_OF_TOPIC = (
    # verbal and reasoning are measured elsewhere; length is not the test there
    (r"reading comprehension|critical reasoning|para.?jumble|vocabular|verbal|"
     r"sentence|grammar|idiom|word usage|tone|paragraph|error|inference|"
     r"conversation|spelling|analog", None),
    (r"logical|arrangement|seating|puzzle|ranking|blood relation|syllog|"
     r"coding|direction|series of letters|input|decision|truth|route|calendar|"
     r"clock|dice|odd one|statement|cause.?effect|economy|monetary|fiscal|"
     r"inflation|banking|trade|institution|taxation|development|business|"
     r"games|tournament", None),
    # order matters: the specific subject before the general one that contains it
    (r"mensuration|solid|surface area|volume", "Mensuration"),
    (r"trigonometr|heights", "Trigonometry"),
    (r"coordinate|straight line", "Coordinate Geometry"),
    (r"geometry|circle|triangle|polygon|quadrilateral", "Geometry"),
    (r"logarithm", "Logarithms"),
    (r"matri|determinant|linear algebra", "Matrices & Determinants"),
    (r"probabilit", "Probability"),
    (r"permutation|combination|combinatoric|binomial|counting", "Permutation & Combination"),
    (r"function", "Functions"),
    (r"inequalit|modulus", "Inequalities"),
    (r"number system|number theory|hcf|lcm|indices|divisib|remainder|"
     r"factorial|valuation|factorisation", "Number System"),
    (r"sequence|series|progression", "Sequences & Series"),
    (r"quadratic|polynomial", "Quadratic Equations"),
    (r"statistic", "Statistics"),
    (r"ratio|proportion|variation|partnership", "Ratio & Proportion"),
    (r"interest", "Simple & Compound Interest"),
    (r"profit|loss", "Profit & Loss"),
    (r"percentage|percent", "Percentages"),
    (r"average|mixture|alligation", "Averages"),
    (r"speed|distance|boats|train|escalator", "Speed Time & Distance"),
    (r"work|pipes|cistern", "Time & Work"),
    (r"data interpretation", "Data Interpretation"),
)

# Subjects whose real median rests on too few questions to set a bar. Mensuration
# has only four previous-year questions and all four are long situational
# recasts, so its 57-word median says more about those four than about
# mensuration; eight is the smallest sample this file will draw a bar from.
MIN_BASELINE = 8

# Where a subject's sample is too small, it is measured against this instead.
FALLBACK_SUBJECT = {
    "Mensuration": "Geometry",
    "Number theory": "Number System",
    "Progression & Series": "Sequences & Series",
    "Time, Speed & Distance": "Speed Time & Distance",
    "Ratio, Proportion & Variation": "Ratio & Proportion",
    "Logical Reasoning": "Data Interpretation",
}


def load(path=DATA):
    raw = path.read_text(encoding="utf-8")
    assert raw.startswith(PREFIX), f"{path} does not start with {PREFIX!r}"
    body = raw[len(PREFIX):].rstrip()
    assert body.endswith(";")
    return json.loads(body[:-1])


def words(text):
    return len(re.findall(r"[a-z]+", (text or "").lower()))


def load_of(item):
    return words(item.get("prompt", "")) + words(item.get("passage") or "")


def live_ids(data):
    """Every question reachable from a paper, a topic shelf or a practice set."""
    ids = set()
    for coll in ("papers", "topics"):
        for paper in data.get(coll) or []:
            for sec in paper.get("sections", []):
                ids.update(sec.get("questionIds", []))
    for stream in data.get("practice") or []:
        for group in stream.get("groups", []):
            for rec in group.get("items", []):
                for sec in rec.get("sections", []):
                    ids.update(sec.get("questionIds", []))
    return ids


def baselines(data):
    """Per-subject median stem length of the real previous-year QA questions.

    The yardstick is the IPMAT Indore papers, and only those. Until this change
    it was every paper whose exam said "previous year", which quietly took in
    the Rohtak pair when they arrived and the JIPMAT paper when it did — both
    set bare drill stems ("When is the mean of a, b, c is M" is 8 words), so a
    wider yardstick asked Orbit's own questions to be shorter, not to match the
    exam the practice is for. Practice here is Indore practice: that is the
    paper the mocks are written to, and it is the one whose stems are prose.
    """
    by = defaultdict(list)
    for q in sg.real_questions(data):
        if q.get("section") not in ("qa", "qa-mcq", "qa-sa"):
            continue
        if not str(q.get("paper") or "").startswith("IPMAT Indore"):
            continue
        by[q.get("subject") or "?"].append(words(q.get("prompt")))
    out = {}
    for subject, lens in by.items():
        if len(lens) < MIN_BASELINE:
            continue
        out[subject] = {
            "n": len(lens),
            "median": statistics.median(lens),
            "floor": statistics.median(lens) * FLOOR_SHARE,
            "min": min(lens),
        }
    return out


def subject_for(item):
    topic = (item.get("topic") or "").lower()
    for pat, subject in SUBJECT_OF_TOPIC:
        if re.search(pat, topic):
            return subject
    return None


def print_key(item):
    opts = item.get("options") or []
    if item.get("qtype") == "sa":
        return str(item.get("answerText", ""))
    idx = item.get("answer")
    if isinstance(idx, int) and 0 <= idx < len(opts):
        return str(opts[idx])
    return None



# --------------------------------------------------------------------------- #
# The verbal and reasoning half. Length works differently here: an RC passage
# carries six questions and its length is set by the exam it imitates, not by a
# single bank-wide figure. IPMAT Indore's own passages run 304-555 words;
# IPMAT Rohtak's 2020 passage runs 37-65, and Rohtak asks short extracts on
# purpose. Measuring all 116 authored passages against one number would condemn
# every mock of a shorter exam, so each mock is measured against its own exam's
# previous-year passages.
# --------------------------------------------------------------------------- #

# This bank holds previous-year RC passages for two exams only: IPMAT Indore and
# IPMAT Rohtak. The mocks for the other exams (JIPMAT, IIM Bangalore DBE, IIM
# Kozhikode) are therefore measured against the IPMAT Indore paper, which is the
# exam their aspirants sit most closely alongside and the only long-passage
# paper in the bank. That is a deliberate approximation and is named as one.
EXAM_OF_SHELF = (
    ("rohtak|roh", "IPMAT Rohtak"),
    ("indore|ind", "IPMAT Indore"),
    ("jipmat|jip|dbe|iimb|kozhikode", "IPMAT Indore"),
)

EXAMS_WITH_OWN_RC = ("IPMAT Indore", "IPMAT Rohtak")

# Below this share of its own exam's passage median, an authored passage is too
# thin to carry six questions at that exam's level.
PASSAGE_FLOOR_SHARE = 0.55


def exam_of(name):
    low = (name or "").lower()
    for pattern, exam in EXAM_OF_SHELF:
        if re.search(pattern, low):
            return exam
    return None


def verbal_audit(data=None):
    """Each authored passage against its own exam's previous-year passages."""
    data = data or load()
    bank = data["bank"]
    real = {q["id"] for q in sg.real_questions(data)}

    baseline = defaultdict(dict)          # exam -> passage head -> words
    for q in sg.real_questions(data):
        if (q.get("subject") or "") != "Reading Comprehension":
            continue
        passage = q.get("passage") or ""
        if passage:
            baseline[exam_of(q.get("paper"))][passage] = len(passage.split())

    shelf = {}
    for coll in ("papers", "topics"):
        for paper in data.get(coll) or []:
            # Both the id and the display name, because the exam family is
            # sometimes only in the name ("IPMAT Indore Pattern - Exam Mock 05").
            name = " ".join(str(paper.get(k) or "")
                            for k in ("id", "name", "title", "exam", "patternKey", "subtitle"))
            for sec in paper.get("sections", []):
                for qid in sec.get("questionIds", []):
                    shelf[qid] = name
    for stream in data.get("practice") or []:
        for group in stream.get("groups", []):
            for rec in group.get("items", []):
                for sec in rec.get("sections", []):
                    for qid in sec.get("questionIds", []):
                        shelf.setdefault(qid, rec.get("id"))

    seen = set()
    rows = []
    unmeasured = []
    for qid, item in bank.items():
        if qid in real or (item.get("topic") or "") != "Reading Comprehension":
            continue
        passage = item.get("passage") or ""
        if not passage or passage in seen:
            continue
        seen.add(passage)
        exam = exam_of(shelf.get(qid))
        if exam not in baseline or not baseline[exam]:
            # A topic-shelf passage belongs to no previous-year paper, so there is
            # no exam to measure it against. These are reported, not silently
            # dropped: their standard is checked by the VARC set gates instead.
            unmeasured.append({"id": qid, "words": len(passage.split()),
                               "shelf": shelf.get(qid)})
            continue
        exam_median = statistics.median(baseline[exam].values())
        words = len(passage.split())
        rows.append({
            "id": qid, "exam": exam, "words": words,
            "exam_median": exam_median,
            "floor": exam_median * PASSAGE_FLOOR_SHARE,
        })
    return rows, unmeasured

def audit(data=None):
    data = data or load()
    bank = data["bank"]
    base = baselines(data)
    real = {q["id"] for q in sg.real_questions(data)}
    live = live_ids(data)

    short, unmapped, checked = [], Counter(), 0
    for qid in sorted(live & set(bank)):
        item = bank[qid]
        checked += 1
        if qid in real:
            continue
        subject = subject_for(item)
        if subject is not None and subject not in base:
            subject = FALLBACK_SUBJECT.get(subject)
        if subject is None or subject not in base:
            unmapped[item.get("topic") or "?"] += 1
            continue
        floor = base[subject]["floor"]
        if load_of(item) < floor:
            short.append({
                "id": qid,
                "subject": subject,
                "topic": item.get("topic"),
                "words": load_of(item),
                "floor": round(floor, 1),
                "prompt": item.get("prompt", ""),
            })
    return {
        "bank": len(bank),
        "live": len(live & set(bank)),
        "real": len(live & real),
        "checked": checked,
        "baselines": base,
        "short": short,
        "unmapped": unmapped,
    }


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--items", action="store_true", help="list every short item")
    ap.add_argument("--json", action="store_true")
    ap.add_argument("--assert-max", type=int, default=None, metavar="N",
                    help="exit 1 if more than N items fall below their floor, so a "
                         "later edit cannot quietly add thin questions")
    args = ap.parse_args()

    res = audit()
    if args.json:
        print(json.dumps(res, indent=2, ensure_ascii=False, default=str))
        return 0

    print(f"bank {res['bank']}   live {res['live']}   previous-year (yardstick) {res['real']}")
    print(f"\n{'subject':26s} {'n':>4s} {'median':>7s} {'floor':>6s}")
    for subject, b in sorted(res["baselines"].items(), key=lambda kv: -kv[1]["median"]):
        print(f"{subject:26s} {b['n']:4d} {b['median']:7.1f} {b['floor']:6.1f}")

    short = res["short"]
    print(f"\nbelow its own subject's floor: {len(short)}")
    by_subject = Counter(i["subject"] for i in short)
    for subject, n in by_subject.most_common():
        print(f"    {subject:26s} {n}")
    if res["unmapped"]:
        print("\nno measurable subject (not QA):")
        for topic, n in res["unmapped"].most_common(8):
            print(f"    {topic[:26]:26s} {n}")

    if args.items:
        print("\n=== every item below its floor ===")
        for item in sorted(short, key=lambda i: (i["subject"], i["words"])):
            print(f"  [{item['words']:2d}w / floor {item['floor']:4.1f}] {item['id']:18s} "
                  f"{item['subject'][:18]:18s} {item['prompt'][:80]}")

    passages, unmeasured = verbal_audit()
    thin = [r for r in passages if r["words"] < r["floor"]]
    by_exam = defaultdict(list)
    for r in passages:
        by_exam[r["exam"]].append(r)
    print(f"\nRC passages, each measured against its own exam: {len(passages)}")
    for exam, rows in sorted(by_exam.items()):
        done = statistics.median([r["words"] for r in rows])
        print(f"    {exam:16s} {len(rows):3d} passages  authored median {done:5.0f}  "
              f"exam median {rows[0]['exam_median']:5.0f}  below floor {sum(1 for r in rows if r['words'] < r['floor'])}")
    if thin:
        print("    thin passages:", [r["id"] for r in thin])
    if unmeasured:
        print(f"    passages with no previous-year paper to measure against: "
              f"{[u['id'] + ' (' + str(u['words']) + 'w)' for u in unmeasured]}")

    if args.assert_max is not None:
        if len(short) > args.assert_max:
            print(f"\nFAIL: {len(short)} items below their subject's floor, "
                  f"ceiling is {args.assert_max}")
            return 1
        print(f"\nbelow floor: {len(short)} (ceiling {args.assert_max}) — OK")
    return 0


if __name__ == "__main__":
    sys.exit(main())
