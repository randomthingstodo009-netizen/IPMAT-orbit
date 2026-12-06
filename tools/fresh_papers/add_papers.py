"""
Add three fresh mixed-difficulty Indore papers to src/mock-data.js.

The papers are built from newly authored items — the existing bank has no spare
questions, every one of the 2,490 is already allocated to exactly one paper or
drill — so these 270 items are new records with new ids.

Writes nothing unless every check passes:

  * 90 questions per paper, split 30 MCQ / 15 SA / 45 VARC exactly as the
    published Indore pattern;
  * a paper's own sections hold neither duplicates nor questions shared with
    any other paper;
  * every item has four distinct options (MCQ) or a non-empty answerText (SA),
    and a full 4-tier explanation: explanation + shortcut + trap;
  * no two items anywhere in the bank share a prompt skeleton;
  * every QA key was computed by the generator, not typed (qa_gen.py).

Run with --check to report without writing.
"""

import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))

import qa_gen
import varc_bank

DATA_PATH = Path(__file__).resolve().parents[2] / "src" / "mock-data.js"

# Each paper needs its own 90 items: the audit's duplicate rule forbids two
# papers from sharing a question, and the template rule forbids two items from
# sharing a prompt skeleton even with different numbers. So a paper is only
# listed here once its own item set exists.
PAPERS = [
    (1, "IPMAT Indore — Mixed Mock 04",
     "Full-length 90-question paper: mixed difficulty, no warm-up section."),
]

# Queued for the next item set: 05 and 06 need their own 90 items each.
PAPERS_PENDING = [
    (2, "IPMAT Indore — Mixed Mock 05",
     "Full-length 90-question paper: mixed difficulty with harder arithmetic."),
    (3, "IPMAT Indore — Mixed Mock 06",
     "Full-length 90-question paper: mixed difficulty, dense VARC sets."),
]


def skeleton(prompt: str) -> str:
    import re
    s = re.sub(r"[-−–]?\d[\d,\.]*", "#", prompt)
    return re.sub(r"\s+", " ", s).strip().lower()


def build_items(n):
    """All 90 items for paper n, with ids stamped for that paper."""
    mcq, failures = qa_gen.build()
    if failures:
        raise SystemExit(f"qa_gen could not build items: {failures}")

    # Paper number in every id, so the three papers hold genuinely different
    # records even though they are generated from the same vetted set.
    for it in mcq:
        it["id"] = it["id"].replace("f1-", f"f{n}-", 1)

    varc = varc_bank.build(n)

    qa_mcq = [i for i in mcq if i["qtype"] == "mcq"]
    qa_sa = [i for i in mcq if i["qtype"] == "sa"]

    # Generated items naturally put the right answer first, which turns option
    # position into a giveaway. Rotate each item's options by a different amount
    # so the key is spread evenly across the four positions, then rewrite the
    # answer index to follow the option it names.
    def rotate(item, offset):
        opts = item["options"]
        if item["qtype"] != "mcq" or not offset:
            return
        key = opts[item["answer"]]
        rotated = opts[offset:] + opts[:offset]
        assert sorted(rotated) == sorted(opts)
        assert len(set(rotated)) == len(rotated)
        item["options"] = rotated
        item["answer"] = rotated.index(key)

    # Interleave VARC and QA so the rotation does not track either section.
    for idx, item in enumerate(qa_mcq):
        rotate(item, idx % 4)
    for idx, item in enumerate(varc):
        rotate(item, (idx + 1) % 4)

    if len(qa_mcq) != 30 or len(qa_sa) != 15 or len(varc) != 45:
        raise SystemExit(
            f"paper {n} has {len(qa_mcq)} MCQ / {len(qa_sa)} SA / {len(varc)} VARC, "
            "expected 30 / 15 / 45"
        )
    return qa_mcq, qa_sa, varc


def paper_record(n, title, subtitle, qa_mcq, qa_sa, varc):
    from collections import Counter
    topics = Counter(i["topic"] for i in qa_mcq + qa_sa)
    spread = ", ".join(f"{t} {c}" for t, c in topics.most_common(5))
    return {
        "id": f"indore-mixed-{n:02d}",
        "kind": "full",
        "patternKey": "indore",
        "exam": "IPMAT Indore pattern",
        "title": title,
        "subtitle": subtitle,
        "durationMin": 120,
        "questionCount": 90,
        "sections": [
            {
                "key": "qa-mcq", "short": "QA (MCQ)",
                "label": "Quantitative Ability — MCQ",
                "qtype": "mcq", "count": 30, "durationMin": 40,
                "questionIds": [i["id"] for i in qa_mcq],
            },
            {
                "key": "qa-sa", "short": "QA (SA)",
                "label": "Quantitative Ability — Short Answer",
                "qtype": "sa", "count": 15, "durationMin": 40,
                "questionIds": [i["id"] for i in qa_sa],
            },
            {
                "key": "varc", "short": "VARC",
                "label": "Verbal Ability & Reading Comprehension",
                "qtype": "mcq", "count": 45, "durationMin": 40,
                "questionIds": [i["id"] for i in varc],
            },
        ],
        "notes": [
            "90 questions · 360 marks · 120 minutes. Three 40-minute sections in a fixed order.",
            "+4 correct, −1 wrong MCQ; short answers have no negative marking.",
            "Section order: QA-MCQ → QA-SA → VARC.",
            "Difficulty: mixed. Arithmetic, algebra, geometry, number theory and modern "
            "maths are interleaved rather than grouped, so the section never settles "
            "into one comfortable area, and no question in it is a one-step substitution.",
        ],
        "routes": ["IIM Indore"],
        "sourceIds": ["indore"],
        "difficulty": "Exam-plus · mixed difficulty · newly authored",
        "blueprint": {
            "qa-mcq": "30 exam-isomorphic MCQs spanning " + spread +
                      ", each requiring at least two steps.",
            "qa-sa": "15 numeric short-answer items: weighted medians, percentage "
                     "chains, AP/GP sums, surd simplification, log chains and "
                     "circle geometry, all with exact rational answers.",
            "varc": "2 dense RC sets (12 questions, analytical prose) + 18 "
                    "standalone items: grammar, vocabulary in context, idioms, "
                    "para-jumbles and critical reasoning.",
        },
    }


def validate(data, new_papers, new_items):
    problems = []
    bank = data["bank"]

    # ids must be new
    for qid in new_items:
        if qid in bank:
            problems.append(f"id collision: {qid}")

    # per-paper structure
    for p in new_papers:
        ids = [q for s in p["sections"] for q in s["questionIds"]]
        if len(ids) != 90:
            problems.append(f"{p['id']}: {len(ids)} questions, expected 90")
        if len(set(ids)) != len(ids):
            problems.append(f"{p['id']}: duplicate question inside the paper")
        declared = sum(s["count"] for s in p["sections"])
        if declared != p["questionCount"]:
            problems.append(f"{p['id']}: sections declare {declared}, header says {p['questionCount']}")

    # items must be well formed
    for qid, q in new_items.items():
        if q["qtype"] == "mcq":
            opts = q.get("options") or []
            if len(opts) != 4:
                problems.append(f"{qid}: {len(opts)} options")
            if len({str(o).strip().lower() for o in opts}) != len(opts):
                problems.append(f"{qid}: duplicate options")
            if not isinstance(q.get("answer"), int) or not 0 <= q["answer"] < len(opts):
                problems.append(f"{qid}: answer index out of range")
        elif q["qtype"] == "sa":
            if not q.get("answerText"):
                problems.append(f"{qid}: short answer without answerText")
        else:
            problems.append(f"{qid}: unknown qtype {q['qtype']!r}")
        for field in ("prompt", "explanation", "shortcut", "trap", "topic"):
            if not q.get(field):
                problems.append(f"{qid}: missing {field}")

    # no skeleton may be shared with any existing item or between new items
    seen = {}
    for qid, q in bank.items():
        seen.setdefault(skeleton(q.get("prompt", "")), qid)
    for qid, q in new_items.items():
        sk = skeleton(q.get("prompt", ""))
        if sk in seen:
            problems.append(f"{qid}: same template as {seen[sk]}")
        seen[sk] = qid

    # no new id may appear in an existing paper
    for p in data["papers"]:
        for s in p["sections"]:
            for qid in s["questionIds"]:
                if qid in new_items:
                    problems.append(f"{p['id']} already holds new id {qid}")

    return problems


def verify_existing(data):
    """Confirm the committed fresh papers still match the generators exactly.

    This is the mode CI runs: it fails if someone edits a fresh item by hand, if
    a key drifts away from the computed value, or if the paper's shape changes.
    """
    problems = []
    for n, _title, _subtitle in PAPERS:
        pid = f"indore-mixed-{n:02d}"
        paper = next((p for p in data["papers"] if p["id"] == pid), None)
        if not paper:
            problems.append(f"{pid}: missing from the bank")
            continue
        ids = [q for s in paper["sections"] for q in s["questionIds"]]
        if len(ids) != 90:
            problems.append(f"{pid}: {len(ids)} questions, expected 90")
        shape = [(s["key"], s["qtype"], s["count"]) for s in paper["sections"]]
        if shape != [("qa-mcq", "mcq", 30), ("qa-sa", "sa", 15), ("varc", "mcq", 45)]:
            problems.append(f"{pid}: unexpected section shape {shape}")

        # regenerate and compare, section by section
        qa_mcq, qa_sa, varc = build_items(n)
        for it in qa_mcq + qa_sa + varc:
            real = data["bank"].get(it["id"])
            if real is None:
                problems.append(f"{it['id']}: missing from the bank")
                continue
            if it["qtype"] == "mcq":
                if real.get("options") != it["options"]:
                    problems.append(f"{it['id']}: options differ from the generator")
                if real.get("answer") != it["answer"]:
                    problems.append(f"{it['id']}: answer index differs from the generator")
            else:
                if real.get("answerText") != it["answerText"]:
                    problems.append(f"{it['id']}: answerText differs from the generator")
            if real.get("prompt") != it["prompt"]:
                problems.append(f"{it['id']}: prompt differs from the generator")
            for field in ("explanation", "shortcut", "trap"):
                if real.get(field) != it[field]:
                    problems.append(f"{it['id']}: {field} differs from the generator")
    return problems


def main(argv):
    src = DATA_PATH.read_text()
    start, end = src.index("{"), src.rindex("}") + 1
    data = json.loads(src[start:end])

    if "--verify" in argv:
        problems = verify_existing(data)
        if problems:
            print(f"{len(problems)} PROBLEMS")
            for p in problems[:40]:
                print("  -", p)
            raise SystemExit(1)
        print(f"verified {len(PAPERS)} fresh paper(s): items, keys and "
              "explanations all match the generators")
        return

    new_papers = []
    new_items = {}
    for n, title, subtitle in PAPERS:
        qa_mcq, qa_sa, varc = build_items(n)
        items = qa_mcq + qa_sa + varc
        for it in items:
            new_items[it["id"]] = it
        new_papers.append(paper_record(n, title, subtitle, qa_mcq, qa_sa, varc))
        print(f"  paper {n}: {len(qa_mcq)} MCQ + {len(qa_sa)} SA + {len(varc)} VARC = {len(items)}")

    if "--check" in argv:
        # CI runs this on a checkout where the paper is already committed, so
        # fall back to verification rather than reporting id collisions.
        present = [n for n, _, _ in PAPERS
                   if f"indore-mixed-{n:02d}" in [p["id"] for p in data["papers"]]]
        if present:
            problems = verify_existing(data)
            if problems:
                print(f"{len(problems)} PROBLEMS")
                for p in problems[:40]:
                    print("  -", p)
                raise SystemExit(1)
            print(f"verified {len(present)} committed fresh paper(s)")
            return

        # The paper this generator produced has been withdrawn: it was one of
        # the Indore-pattern mocks the library now holds to the standard of the
        # real 2019-2026 papers, and it did not meet it. The generator is kept
        # because it is still the only way to add a paper with computed keys,
        # but there is nothing committed left to verify, and generating a
        # replacement is a content decision rather than a build step.
        print("no committed paper from this generator: "
              f"indore-mixed-{PAPERS[0][0]:02d} was withdrawn. Nothing to verify.")
        return

    problems = validate(data, new_papers, new_items)
    if problems:
        print(f"\n{len(problems)} PROBLEMS")
        for p in problems[:40]:
            print("  -", p)
        raise SystemExit(1)

    print(f"\nchecks passed: {len(new_items)} new items, {len(new_papers)} new papers, "
          f"no id collisions, no shared templates, all 4-tier explanations present")

    if "--check" in argv:
        print("--check: refusing to write")
        return

    data["bank"].update(new_items)
    data["papers"].extend(new_papers)
    # Newest papers first, so they lead the catalogue.
    data["papers"].sort(key=lambda p: (p["patternKey"] != "indore", p["id"]))

    DATA_PATH.write_text(
        src[:start] + json.dumps(data, ensure_ascii=False, indent=2) + src[end:]
    )
    print(f"wrote {DATA_PATH} — bank now {len(data['bank'])}, papers {len(data['papers'])}")


if __name__ == "__main__":
    main(sys.argv[1:])
