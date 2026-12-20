#!/usr/bin/env python3
"""Add/verify the 3-question Modern Maths topic drills in mock-data.js.

Run:
  python3 tools/new_topics/add_mm_mini_sets.py --check  # verify committed drills
  python3 tools/new_topics/add_mm_mini_sets.py           # add them once
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(Path(__file__).resolve().parent))
import mm_mini_sets as generator
sys.path.insert(0, str(ROOT / "tools" / "di_tables"))
import extract

DATA_PATH = ROOT / "src" / "mock-data.js"
PREFIX = "window.ORBIT_MOCK_DATA = "


def get_json(text):
    start = text.index("{")
    end = text.rindex("}") + 1
    return start, end, json.loads(text[start:end])


def find_practice_group(data):
    qa = next(p for p in data["practice"] if p.get("id") == "practice-QA")
    return next(g for g in qa["groups"] if g.get("group") == "Modern Maths")


def validate_new(data, drills):
    problems = []
    bank = data["bank"]
    group = find_practice_group(data)
    existing_sets = {s["id"] for s in group["items"]}
    new_ids = set()
    prompts = set()
    for subject, record, items in drills:
        if record["id"] in existing_sets:
            problems.append(f"{record['id']}: already exists in the Modern Maths shelf")
        if len(items) != 3 or record.get("questionCount") != 3:
            problems.append(f"{record['id']}: expected exactly three questions")
        if [q["qtype"] for q in items].count("mcq") != 2 or [q["qtype"] for q in items].count("sa") != 1:
            problems.append(f"{record['id']}: expected 2 MCQs and 1 typed answer")
        section = record["sections"][0]
        if section["count"] != 3 or section["questionIds"] != [q["id"] for q in items]:
            problems.append(f"{record['id']}: section count/order differs from its items")
        if record.get("durationMin") != section.get("durationMin"):
            problems.append(f"{record['id']}: section duration differs from paper duration")
        for q in items:
            qid = q["id"]
            if qid in bank or qid in new_ids:
                problems.append(f"{qid}: duplicate question id")
            new_ids.add(qid)
            if not q.get("prompt") or not q.get("explanation"):
                problems.append(f"{qid}: missing prompt/explanation")
            for tier in ("Key Concept:", "Step-by-Step Solution:", "Shortcut:", "Exam Trap:"):
                if tier not in q.get("explanation", ""):
                    problems.append(f"{qid}: missing explanation tier {tier}")
            if q["qtype"] == "mcq":
                options = q.get("options", [])
                if len(options) != 4 or len(set(map(str, options))) != 4:
                    problems.append(f"{qid}: MCQ needs four distinct choices")
                if not isinstance(q.get("answer"), int) or not 0 <= q["answer"] < 4:
                    problems.append(f"{qid}: invalid MCQ answer index")
            elif q["qtype"] == "sa" and not q.get("answerText"):
                problems.append(f"{qid}: typed question has no answer")
            prompt = " ".join(q["prompt"].lower().split())
            if prompt in prompts:
                problems.append(f"{qid}: duplicate prompt")
            prompts.add(prompt)
    return problems


def verify_stored(data, drills):
    problems = []
    group = find_practice_group(data)
    sets = {s["id"]: s for s in group["items"]}
    for _, expected, items in drills:
        actual = sets.get(expected["id"])
        if actual is None:
            problems.append(f"{expected['id']}: not found on Modern Maths shelf")
            continue
        for key in ("title", "subcategory", "subtopicGroup", "durationMin", "questionCount", "note"):
            if actual.get(key) != expected.get(key):
                problems.append(f"{expected['id']}: {key} differs")
        if actual.get("sections") != expected.get("sections"):
            problems.append(f"{expected['id']}: question order/section shape differs")
        for q in items:
            stored = data["bank"].get(q["id"])
            if stored is None:
                problems.append(f"{q['id']}: question missing from the bank")
                continue
            # The table pipeline moves a pipe-grid out of the passage and into
            # a drawn figure. Compare the authoring fields exactly, then compare
            # the transformed passage and drawn cells against that source grid.
            stable = set(q) | set(stored)
            stable -= {"passage", "figures"}
            if any(stored.get(key) != q.get(key) for key in stable):
                problems.append(f"{q['id']}: stored question differs from the builder")
                continue
            source_passage = q.get("passage")
            if source_passage:
                parsed = extract.read_passage(source_passage)
                table = parsed.get("table")
                if table:
                    expected_passage = extract.passage_without_grid(
                        source_passage, table["columns"], table["rows"])
                    if stored.get("passage") != expected_passage:
                        problems.append(f"{q['id']}: stored passage differs from the drawn-table source")
                    figures = stored.get("figures")
                    figures = figures if isinstance(figures, list) else [figures]
                    matches = [f for f in figures if f and f.get("origin") == extract.DRAWN
                               and f.get("spec", {}).get("columns") == table["columns"]
                               and f.get("spec", {}).get("rows") == table["rows"]]
                    if not matches:
                        problems.append(f"{q['id']}: drawn table differs from the source passage")
    return problems


def main(argv):
    source = DATA_PATH.read_text(encoding="utf-8")
    start, end, data = get_json(source)
    drills = [(topic, generator.to_record(topic, set_id, title, subtopic, items, minutes), items)
              for topic, set_id, title, subtopic, items, minutes in generator.build()]
    total = sum(len(items) for _, _, items in drills)
    if "--check" in argv:
        problems = verify_stored(data, drills)
        if problems:
            print(f"{len(problems)} PROBLEMS")
            for problem in problems[:40]:
                print(" -", problem)
            raise SystemExit(1)
        print(f"verified {len(drills)} Modern Maths mini-sets / {total} questions; "
              "builder content, answers, explanations and shelf links match")
        return

    group = find_practice_group(data)
    existing_ids = {record.get("id") for record in group["items"]}
    already_present = [drill for drill in drills if drill[1]["id"] in existing_ids]
    missing = [drill for drill in drills if drill[1]["id"] not in existing_ids]
    problems = verify_stored(data, already_present)
    problems.extend(validate_new(data, missing))
    if problems:
        print(f"{len(problems)} PROBLEMS")
        for problem in problems[:40]:
            print(" -", problem)
        raise SystemExit(1)
    if not missing:
        print(f"All {len(drills)} Modern Maths mini-sets are already installed")
        return

    bank = data["bank"]
    for _, record, items in missing:
        for q in items:
            bank[q["id"]] = q
        group["items"].append(record)
    DATA_PATH.write_text(source[:start] + json.dumps(data, ensure_ascii=False, indent=2) + source[end:],
                         encoding="utf-8")
    added_questions = sum(len(items) for _, _, items in missing)
    print(f"Added {len(missing)} Modern Maths mini-sets ({added_questions} questions) to {DATA_PATH}")


if __name__ == "__main__":
    main(sys.argv[1:])
