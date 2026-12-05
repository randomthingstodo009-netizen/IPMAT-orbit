"""Publish the ten typed paragraph-jumble sets into the site's practice bank.

The exam asks these as TYPE-IN items: four printed sentences, a four-digit
answer, no options. The site already renders short answers, but its short-answer
path parses the key as a NUMBER (`parseTyped` -> Number), so a four-digit order
like `3142` would be read as three thousand one hundred and forty-two and the
order `1243` would collide with `1243` in any other sense. Worse, the `1234`
order normalises to 1234 and any order with a leading zero would break it, and
`parseTyped` strips commas and whitespace, so the sequence is never treated as a
sequence.

So the jumbles carry `qtype: 'pj'`: still a typed input, still no options, but
checked as a four-character string by the runner once it learns the type. This
module only writes the bank and the practice shelf; `src/app.js` renders `pj`.

The authoring data is the source of truth. This script reads SETS and the
rendered keys rather than retyping anything, so the site, the Drive documents
and `probe_parajumbles.py` cannot disagree.

    python3 tools/parajumbles/import_to_site.py          # write
    python3 tools/parajumbles/import_to_site.py --check   # verify only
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

sys.path.insert(0, str(HERE))

TITLES = {
    1: "Science and evidence",
    2: "Economics and incentives",
    3: "Language and meaning",
    4: "Technology and society",
    5: "History and institutions",
    6: "Cities and space",
    7: "Medicine and evidence",
    8: "Law and responsibility",
    9: "Ecology and the commons",
    10: "Schooling and learning",
}

NOTES = {
    1: "Replication, peer review, pre-registration, citation",
    2: "Measures, prices, and the contracts that set the terms",
    3: "Usage, ambiguity, and what a word carries",
    4: "Automation, algorithms, and the price of convenience",
    5: "Archives, constitutions, and how the past is made legible",
    6: "Rent, commuting, zoning, and who a street is for",
    7: "Screening, trials, and what a diagnosis settles",
    8: "Evidence, deterrence, and where blame stops",
    9: "Carbon, conservation, and the arithmetic of shared resources",
    10: "Assessment, streaming, and what a mark measures",
}


def load_module(name):
    spec = importlib.util.spec_from_file_location(name, HERE / (name + ".py"))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def load_sets():
    sets = {}
    for name in ("sets_01_05", "sets_06_10"):
        sets.update(load_module(name).SETS)
    return sets


def load_data():
    raw = TARGET.read_text(encoding="utf-8")
    assert raw.startswith(PREFIX), "mock-data.js does not start with %r" % PREFIX
    body = raw[len(PREFIX):].rstrip()
    assert body.endswith(";")
    return json.loads(body[:-1])


def build_items():
    """One bank item per question, with the key stored exactly as displayed."""
    sets = load_sets()
    items = {}
    for sid in sorted(sets):
        for idx, item in enumerate(sets[sid]["items"], 1):
            # `p` is the display order: shown[i] = correct[p[i]]. The typed key
            # is the order in which to READ the displayed sentences, i.e. for
            # each position in the coherent order, which displayed sentence sits
            # there. Verified against the printed Answer: line in output/ --
            # set 1 q2 is displayed 1,2,3,4 and keys 1342, not 1423.
            p = item["p"]
            correct = item["correct"]
            key = "".join(str(p.index(c) + 1) for c in range(4))
            prompt = "\n".join(
                "   %d. %s" % (i, correct[p[i - 1]]) for i in range(1, 5)
            )
            qid = "pj-%02d-%02d" % (sid, idx)
            items[qid] = {
                "id": qid,
                "section": "VARC",
                "qtype": "pj",
                "topic": "Para Jumbles",
                "difficulty": "exam-plus",
                "prompt": prompt,
                "options": [],
                "answer": None,
                "answerText": key,
                "explanation": item["why_display"] if "why_display" in item else None,
                "passage": None,
                "tags": ["Para Jumbles"],
                "shortcut": None,
                "trap": None,
            }
    return items


def explanations():
    why = load_module("why_tokens").WHY
    return why


def render_why(sets, why):
    """Fill explanation text: the {n} tokens are positions in the CORRECT order."""
    out = {}
    for sid in sorted(sets):
        for idx, item in enumerate(sets[sid]["items"], 1):
            tmpl = why[sid][idx - 1]
            # {k} names a position in the COHERENT order. The reader sees the
            # displayed sentences, so it must become the display number of the
            # sentence that holds position k -- the same mapping the key uses.
            p = sets[sid]["items"][idx - 1]["p"]
            text = tmpl
            for k in range(4):
                text = text.replace("{%d}" % k, str(p.index(k) + 1))
            out["pj-%02d-%02d" % (sid, idx)] = text
    return out


def build_practice_group():
    return {
        "group": "Para Jumbles (typed)",
        "blurb": "Ten sets of ten. Four sentences, type the order as four digits — no options, +4/0, as on the 2026 paper.",
        "items": [
            {
                "id": "pj-set-%02d" % sid,
                "kind": "sectional",
                "title": "Para Jumbles — Set %d: %s" % (sid, TITLES[sid]),
                "subject": "VARC",
                "category": "VARC",
                "subcategory": "Verbal Ability",
                "subtopicGroup": "Para Jumbles",
                "durationMin": 8,
                "questionCount": 10,
                "correct": 4,
                "negative": 0,
                "negativeSA": 0,
                "locked": False,
                "note": NOTES[sid],
                "difficulty": "Exam-plus · IIM Indore 2026 format",
                "sections": [
                    {
                        "key": "main",
                        "short": "PJ",
                        "label": "Para Jumbles — Set %d" % sid,
                        "qtype": "pj",
                        "count": 10,
                        "questionIds": [
                            "pj-%02d-%02d" % (sid, i) for i in range(1, 11)
                        ],
                    }
                ],
            }
            for sid in range(1, 11)
        ],
    }


def varc_group(data):
    """The VARC practice entry, creating the group list if VARC has none."""
    for entry in data["practice"]:
        if entry.get("stream") == "VARC":
            return entry
    entry = {"id": "practice-VARC", "stream": "VARC", "title": None, "groups": []}
    data["practice"].append(entry)
    return entry


def apply(data):
    items = build_items()
    why = explanations()
    sets = load_sets()
    for qid, text in render_why(sets, why).items():
        items[qid]["explanation"] = text

    data["bank"].update(items)

    group = build_practice_group()
    entry = varc_group(data)
    groups = entry["groups"]
    for i, g in enumerate(groups):
        if g.get("group") == group["group"]:
            groups[i] = group
            break
    else:
        groups.insert(0, group)
    return len(items)


def check(data):
    items = build_items()
    problems = []
    for qid, item in items.items():
        live = data["bank"].get(qid)
        if not live:
            problems.append("missing bank item %s" % qid)
            continue
        for field in ("prompt", "answerText", "qtype"):
            if live.get(field) != item[field]:
                problems.append("%s: %s drifted" % (qid, field))
        if live.get("options"):
            problems.append("%s: carries options" % qid)
        if not str(live.get("answerText", "")).isdigit() or len(live["answerText"]) != 4:
            problems.append("%s: key is not four digits" % qid)

    shelf = None
    for entry in data["practice"]:
        for g in entry.get("groups", []):
            if g.get("group") == "Para Jumbles (typed)":
                shelf = g
    if not shelf:
        problems.append("practice shelf group missing")
    else:
        if len(shelf["items"]) != 10:
            problems.append("shelf has %d sets" % len(shelf["items"]))
        for s in shelf["items"]:
            if len(s["sections"][0]["questionIds"]) != 10:
                problems.append("%s: not ten questions" % s["id"])
    return problems


def main():
    data = load_data()
    checking = "--check" in sys.argv
    if checking:
        problems = check(data)
        for p in problems:
            print("  " + p)
        print("\n%d problems" % len(problems) if problems else "\nimport is clean: 100 typed items and 10 shelf sets")
        return 1 if problems else 0

    n = apply(data)
    TARGET.write_text(
        PREFIX + json.dumps(data, indent=2, ensure_ascii=False) + ";\n",
        encoding="utf-8",
    )
    print("wrote %d typed para-jumble items and 10 practice sets into %s" % (n, TARGET.name))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
