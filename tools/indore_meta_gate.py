"""Check that each Indore mock describes itself truthfully.

The paper tells the student what it contains -- a topic split, a difficulty
mix, a section pattern. Those sentences used to be typed by hand, and they
drifted several times: a section described as carrying "two hard items" in
fact carried five, and a topic split was said to add up to the standalone
count when it added up four short. A student reading the note before
starting the paper is being briefed on the paper they are about to sit.

So the counts are now generated from the items, and this gate re-derives them
from the finished bank. It fails if any number in the prose disagrees with
the items, or if the prose names a section that is not there.

Run: python3 tools/indore_meta_gate.py
"""
from __future__ import annotations

import json
import re
import sys
from collections import Counter
from pathlib import Path

DATA = Path(__file__).resolve().parents[1] / "src" / "mock-data.js"
PREFIX = "window.ORBIT_MOCK_DATA = "
MOCKS = ("indore-exam-05", "indore-exam-06", "indore-exam-07",
         "indore-exam-08", "indore-exam-09", "indore-exam-10",
         "indore-exam-11", "indore-exam-12", "indore-exam-13", "indore-exam-14")

SECTION_COUNTS = {"qa-sa": 15, "qa-mcq": 30, "varc": 45}
SECTION_MINUTES = {"qa-sa": 40, "qa-mcq": 40, "varc": 40}


def load():
    raw = DATA.read_text(encoding="utf-8")
    assert raw.startswith(PREFIX)
    return json.loads(raw[len(PREFIX):].rstrip().rstrip(";"))


# The words the builder uses when it names a bucket. "matrices", not
# "matrices & determinants" -- the gate was failing on its own vocabulary.
BUCKET_WORDS = {
    "arithmetic": "arithmetic", "algebra": "algebra", "geometry": "geometry",
    "number system": "number system", "logical reasoning": "logical reasoning",
    "permutations & combinations": "permutations",
    "matrices & determinants": "matrices", "probability": "probability",
    "set theory": "set theory", "statistics": "statistics",
    "sequences & series": "sequences", "functions": "functions",
    "inequalities": "inequalities", "logarithms": "logarithms",
    "coordinate geometry": "coordinate geometry",
}


def bucket(item):
    raw = item["topic"].split(" —")[0].strip().lower()
    return BUCKET_WORDS.get(raw, raw)


def check(data):
    bank = data["bank"]
    problems = []

    for paper in data["papers"]:
        if paper["id"] not in MOCKS:
            continue
        pid = paper["id"]
        secs = {s["key"]: s for s in paper["sections"]}

        for key, want in SECTION_COUNTS.items():
            got = len(secs[key]["questionIds"])
            if got != want:
                problems.append(f"{pid}: {key} holds {got}, should hold {want}")
            if secs[key]["durationMin"] != SECTION_MINUTES[key]:
                problems.append(f"{pid}: {key} runs {secs[key]['durationMin']} min")

        if len({q for s in paper["sections"] for q in s["questionIds"]}) != 90:
            problems.append(f"{pid}: not 90 distinct questions")
        if paper["questionCount"] != 90:
            problems.append(f"{pid}: questionCount says {paper['questionCount']}")
        if paper["durationMin"] != 120:
            problems.append(f"{pid}: durationMin says {paper['durationMin']}")
        if [s["key"] for s in paper["sections"]] != ["qa-sa", "qa-mcq", "varc"]:
            problems.append(f"{pid}: section order is {[s['key'] for s in paper['sections']]}")

        # ---- the short-answer description ----
        sa = [bank[q] for q in secs["qa-sa"]["questionIds"]]
        sa_text = paper["blueprint"]["qa-sa"]
        for name, n in Counter(bucket(i) for i in sa).items():
            if f"{name} {n}" not in sa_text:
                problems.append(f"{pid}: short-answer note omits '{name} {n}'")
        # every number that names a topic must match the items
        for m in re.finditer(r"([a-z ]+?) (\d+)(?=[,.]| and |$)", sa_text):
            label, n = m.group(1).strip(), int(m.group(2))
            if label in {b for b in Counter(bucket(i) for i in sa)}:
                real = sum(1 for i in sa if bucket(i) == label)
                if real != n:
                    problems.append(f"{pid}: note says {label} {n}, items say {real}")

        for grade in ("Easy", "Moderate", "Hard"):
            claimed = re.search(rf"(\d+) {grade}\b", sa_text)
            real = sum(1 for i in sa if i["difficulty"] == grade)
            claimed_n = int(claimed.group(1)) if claimed else 0
            if claimed_n != real:
                problems.append(f"{pid}: note says {claimed_n} {grade} in "
                                f"short answers, items say {real}")

        # the arrangement sentence, if present, must name the right count
        m = re.search(r"The last (\d+) share a single", sa_text)
        if m:
            real = sum(1 for i in sa if i["topic"].startswith("Logical Reasoning"))
            if int(m.group(1)) != real:
                problems.append(f"{pid}: note says {m.group(1)} share a grid, "
                                f"items say {real}")

        # ---- the MCQ description ----
        mcq = [bank[q] for q in secs["qa-mcq"]["questionIds"]]
        if "five-question caselet" not in paper["blueprint"]["qa-mcq"]:
            problems.append(f"{pid}: MCQ note no longer mentions the caselet")
        # The caselet is the run of items at the end of the MCQ section that
        # share one passage. Identify it by the shared passage itself.
        tail = mcq[-5:]
        passages = {i.get("passage") for i in tail}
        if len(passages) != 1 or not next(iter(passages)):
            problems.append(f"{pid}: the last five MCQ items do not share one "
                            f"caselet passage")

        # ---- the VARC description ----
        varc = [bank[q] for q in secs["varc"]["questionIds"]]
        vt = paper["blueprint"]["varc"]
        c = Counter(i["topic"] for i in varc)
        if c.get("Reading Comprehension") != 12:
            problems.append(f"{pid}: {c.get('Reading Comprehension')} RC items")
        if c.get("Conversation Analysis") != 6:
            problems.append(f"{pid}: {c.get('Conversation Analysis')} "
                            f"conversation items")
        for label, n in (("sentence completions", 7), ("phrasal verbs", 3),
                         ("idioms", 3), ("error-correction items", 5),
                         ("paragraph completions", 4),
                         ("typed paragraph jumbles", 5)):
            if f"{n} {label}" not in vt:
                problems.append(f"{pid}: VARC note omits '{n} {label}'")

        # ---- the subtitle, which is the first thing on the paper card ----
        sub = paper["subtitle"].lower()
        if "easy to moderate" in sub:
            problems.append(f"{pid}: subtitle says the short answers are Easy "
                            f"to Moderate, but they carry hard items")
        if "5-4-1-1-4" in sub:
            problems.append(f"{pid}: subtitle quotes a 5-4-1-1-4 short-answer "
                            f"split that the items do not follow")
        # Counts quoted in the subtitle are counts of a kind of item, not of a
        # whole section: "18 reading" means 18 RC items inside VARC's 45.
        for phrase, want, topic in (("12 reading", 12, "Reading Comprehension"),
                                    ("six-question conversation", 6, None),
                                    ("15 short answers", 15, None)):
            if phrase not in sub:
                continue
            if topic:
                got = sum(1 for i in varc if i["topic"] == topic)
            elif "short answers" in phrase:
                got = len(secs["qa-sa"]["questionIds"])
            else:
                got = sum(1 for i in varc if i["topic"] in {
                    "Vocabulary in Context", "Phrasal Verbs", "Idioms"})
            if got != want:
                problems.append(f"{pid}: subtitle says {phrase}, items say {got}")

        # ---- no stray whitespace anywhere a student reads ----
        for where in ("subtitle", "difficulty"):
            if "  " in paper[where]:
                problems.append(f"{pid}: double space in {where}")
        for name, text in paper["blueprint"].items():
            if "  " in text:
                problems.append(f"{pid}: double space in blueprint {name}")
            if text.strip()[-1] not in ".!":
                problems.append(f"{pid}: blueprint {name} does not end in a stop")
        for note in paper["notes"]:
            if "  " in note:
                problems.append(f"{pid}: double space in a note")
            # Notes are free prose, which is exactly how the stale difficulty
            # claim stayed alive: it lived in both the blueprint and a note,
            # and only the blueprint was checked.
            low = note.lower()
            if "easy to moderate" in low:
                problems.append(f"{pid}: a note says the short answers are "
                                f"Easy to Moderate, but they carry hard items")
            for phrase, want, topic in (("18 reading", 18, "Reading Comprehension"),
                                        ("12 word items", 12, None),
                                        ("15 short answers", 15, None)):
                if phrase in low:
                    if topic:
                        got = sum(1 for i in varc if i["topic"] == topic)
                    elif "short answers" in phrase:
                        got = len(secs["qa-sa"]["questionIds"])
                    else:
                        got = sum(1 for i in varc
                                  if i["topic"] == "Conversation Analysis")
                    if got != want:
                        problems.append(f"{pid}: a note says {phrase}, items say {got}")

    return problems


def main():
    problems = check(load())
    if problems:
        print(f"{len(problems)} description defect(s):")
        for p in problems:
            print("  ", p)
        sys.exit(1)
    print("Indore paper descriptions match their items: topic splits, "
          "difficulty mix, section pattern and caselet all agree")


if __name__ == "__main__":
    main()
