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
    "max_hard_share": {"qa": 0.35, "lr": 0.45, "varc": 0.35},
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


def is_hard(difficulty):
    label = str(difficulty or "").strip().lower()
    return label not in ("easy", "medium", "moderate", "")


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

        # --- difficulty ---------------------------------------------------- #
        for sec in sections:
            ids = [i for i in sec.get("questionIds", []) if i in bank]
            cap = REFERENCE["max_hard_share"].get(sec.get("key"))
            if not ids or cap is None:
                continue
            hard = sum(1 for i in ids if is_hard(bank[i].get("difficulty")))
            if hard / len(ids) > cap:
                findings.append(f"{pid}/{sec['key']}: {hard}/{len(ids)} "
                                f"({hard/len(ids):.0%}) labelled hard, the "
                                f"paper's ceiling is {cap:.0%}")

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
                if len({re.sub(r'\W+', '', str(o).lower()) for o in opts}) != 4:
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
                # grammar items deliberately share an instruction line and put
                # the sentence in the options, so they are not duplicates
                if key in seen and "grammatically" not in key:
                    findings.append(f"{pid}: {qid} repeats {seen[key]}'s prompt")
                seen.setdefault(key, qid)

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
