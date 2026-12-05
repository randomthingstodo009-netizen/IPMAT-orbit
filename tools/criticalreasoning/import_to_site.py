"""Publish the ten critical-reasoning sets into the site's practice bank.

The items are four-option MCQs, which the site already renders and scores, so this
module adds no new question type. It writes 200 bank items and one practice shelf
group of ten sets, each set twenty questions at exam marking (+4/-1).

The authoring data is the single source of truth: the script reads SETS from the
`sets_*.py` modules rather than retyping anything, so the bank, the printed keys
and `probe_criticalreasoning.py` cannot disagree.

    python3 tools/criticalreasoning/import_to_site.py           # write
    python3 tools/criticalreasoning/import_to_site.py --check    # verify only
"""

from __future__ import annotations

import importlib.util
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
HERE = Path(__file__).resolve().parent
TARGET = ROOT / "src" / "mock-data.js"
PREFIX = "window.ORBIT_MOCK_DATA = "

GROUP_NAME = "Critical Reasoning (exam sets)"
DIFFICULTY = "IIM Indore standard \u00b7 Critical Reasoning"

sys.path.insert(0, str(HERE))
from layout import ordered_sets  # noqa: E402


def load_sets():
    """Authoring data with the recorded layout applied.

    `layout.ordered_sets()` returns each item with its options in published
    order, its key at the recorded position and its explanation's option labels
    relabelled to match. `rebalance.py` produced that record; nothing here
    decides an order of its own.
    """
    return ordered_sets()


def load_data():
    raw = TARGET.read_text(encoding="utf-8")
    assert raw.startswith(PREFIX), "mock-data.js does not start with %r" % PREFIX
    body = raw[len(PREFIX) :].rstrip()
    assert body.endswith(";")
    return json.loads(body[:-1])


def qid(sid: int, idx: int) -> str:
    return "cr-%02d-%02d" % (sid, idx)


def build_items():
    sets = load_sets()
    items = {}
    for sid in sorted(sets):
        for idx, item in enumerate(sets[sid]["items"], 1):
            key = qid(sid, idx)
            items[key] = {
                "id": key,
                "section": "VARC",
                "qtype": "mcq",
                "topic": "Critical Reasoning",
                "difficulty": DIFFICULTY,
                "prompt": item["stem"] + "\n\n" + item["q"],
                "options": list(item["options"]),
                "answer": item["answer"],
                "explanation": item["why"],
                "tags": ["Critical Reasoning", "Verbal Ability"],
            }
    return items


def build_practice_group():
    sets = load_sets()
    return {
        "group": GROUP_NAME,
        "blurb": (
            "Ten sets of twenty. Exam-level arguments: weaken, strengthen, assumption, flaw, "
            "paradox and inference. +4/\u22121, as on the paper."
        ),
        "items": [
            {
                "id": "cr-set-%02d" % sid,
                "kind": "sectional",
                "title": "Critical Reasoning \u2014 Set %d: %s" % (sid, sets[sid]["title"]),
                "subject": "VARC",
                "category": "VARC",
                "subcategory": "Verbal Ability",
                "subtopicGroup": "Critical Reasoning",
                "durationMin": 30,
                "questionCount": 20,
                "correct": 4,
                "negative": 1,
                "negativeSA": 0,
                "locked": False,
                "note": sets[sid]["note"],
                "difficulty": "Exam standard \u00b7 IIM Indore calibration",
                "sections": [
                    {
                        "key": "main",
                        "short": "CR",
                        "label": "Critical Reasoning \u2014 Set %d" % sid,
                        "qtype": "mcq",
                        "count": 20,
                        "questionIds": [qid(sid, i) for i in range(1, 21)],
                    }
                ],
            }
            for sid in sorted(sets)
        ],
    }


def varc_group(data):
    for entry in data["practice"]:
        if entry.get("stream") == "VARC":
            return entry
    entry = {"id": "practice-VARC", "stream": "VARC", "title": None, "groups": []}
    data["practice"].append(entry)
    return entry


def apply(data):
    items = build_items()
    data["bank"].update(items)
    group = build_practice_group()
    groups = varc_group(data)["groups"]
    for i, g in enumerate(groups):
        if g.get("group") == GROUP_NAME:
            groups[i] = group
            break
    else:
        # Sit under the typed para-jumble shelf so the two newest typed products
        # are adjacent and both above the older topic drills.
        groups.insert(0, group)
    return len(items)


def check(data):
    sets = load_sets()
    items = build_items()
    problems = []

    if len(sets) != 10:
        problems.append("authoring data holds %d sets, not 10" % len(sets))
    for sid, s in sorted(sets.items()):
        if len(s["items"]) != 20:
            problems.append("set %d holds %d items, not 20" % (sid, len(s["items"])))
        for idx, item in enumerate(s["items"], 1):
            if len(item["options"]) != 4:
                problems.append("%s has %d options" % (qid(sid, idx), len(item["options"])))
            if not isinstance(item["answer"], int) or not 0 <= item["answer"] <= 3:
                problems.append("%s key out of range" % qid(sid, idx))
            if len({o.strip().lower() for o in item["options"]}) != len(item["options"]):
                problems.append("%s has duplicate options" % qid(sid, idx))

    for key, item in items.items():
        live = data["bank"].get(key)
        if not live:
            problems.append("missing bank item %s" % key)
            continue
        for field in ("prompt", "answer", "qtype", "topic"):
            if live.get(field) != item[field]:
                problems.append("%s: %s drifted" % (key, field))
        if live.get("options") != item["options"]:
            problems.append("%s: options drifted" % key)
        if not live.get("explanation"):
            problems.append("%s: missing explanation" % key)

    group = None
    for entry in data["practice"]:
        for g in entry.get("groups", []):
            if g.get("group") == GROUP_NAME:
                group = g
    if not group:
        problems.append("practice shelf group missing")
    else:
        if len(group["items"]) != 10:
            problems.append("shelf holds %d sets" % len(group["items"]))
        for s in group["items"]:
            if len(s["sections"][0]["questionIds"]) != 20:
                problems.append("%s: not twenty questions" % s["id"])
            if s["correct"] != 4 or s["negative"] != 1:
                problems.append("%s: not keyed +4/-1" % s["id"])
        ids = [i for s in group["items"] for i in s["sections"][0]["questionIds"]]
        if len(ids) != len(set(ids)):
            problems.append("a question appears in two sets")
    return problems


def main():
    data = load_data()
    if "--check" in sys.argv:
        problems = check(data)
        for p in problems[:40]:
            print("  " + p)
        if problems:
            print("\n%d problems" % len(problems))
            return 1
        print("import is clean: 200 exam-level items and 10 shelf sets of 20")
        return 0

    n = apply(data)
    TARGET.write_text(
        PREFIX + json.dumps(data, indent=2, ensure_ascii=False) + ";\n", encoding="utf-8"
    )
    print(
        "wrote %d critical-reasoning items and 10 practice sets into %s"
        % (n, TARGET.name)
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
