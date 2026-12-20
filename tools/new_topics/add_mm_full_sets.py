#!/usr/bin/env python3
"""Install and verify the 21 full Modern Maths topic papers.

The five pre-existing 25-question masters are validated against mm_core.py.
Sixteen further masters are appended: two more each for those five topics and
three full sets each for Sets and Data Interpretation. Every paper is 40 min,
with 20 MCQs and 5 typed-answer items.

Usage:
  python3 tools/new_topics/add_mm_full_sets.py --check
  python3 tools/new_topics/add_mm_full_sets.py
  python3 tools/new_topics/add_mm_full_sets.py --rebuild  # rebuild un-published local copies
"""
from __future__ import annotations

import json
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(Path(__file__).resolve().parent))
import mm_full_sets as generator

DATA_PATH = ROOT / "src" / "mock-data.js"


def read_data():
    source = DATA_PATH.read_text(encoding="utf-8")
    start, end = source.index("{"), source.rindex("}") + 1
    return source, start, end, json.loads(source[start:end])


def modern_group(data):
    qa = next(p for p in data["practice"] if p.get("id") == "practice-QA")
    return next(g for g in qa["groups"] if g.get("group") == "Modern Maths")


def validate_rows(data, rows):
    problems = []
    bank = data["bank"]
    all_sets = {s["id"]: s for p in data.get("practice", []) for g in p.get("groups", []) for s in g.get("items", [])}
    known_prompts = {" ".join(q.get("prompt", "").lower().split()): qid for qid, q in bank.items() if not qid.startswith("mmf-")}
    legacy_ids = {record["id"] for _, _, record, _ in generator.legacy_rows()}
    seen_questions = set()
    generated_set_ids = set()
    generated_prompt_owners = {}

    for topic, version, record, items in rows:
        set_id = record["id"]
        generated_set_ids.add(set_id)
        if len(items) != 25 or Counter(q.get("qtype") for q in items) != {"mcq": 20, "sa": 5}:
            problems.append(f"{set_id}: expected 20 MCQ + 5 SA")
        if record.get("durationMin") != 40 or record.get("questionCount") != 25:
            problems.append(f"{set_id}: expected a 40-minute, 25-question paper")
        sections = record.get("sections", [])
        if len(sections) != 1 or sections[0].get("count") != 25 or (set_id not in legacy_ids and sections[0].get("durationMin") != 40):
            problems.append(f"{set_id}: malformed section metadata")
        expected_order = generator._question_order(items)
        if not sections or sections[0].get("questionIds") != expected_order:
            problems.append(f"{set_id}: section order differs from the 20-MCQ/5-SA bank")

        stored_set = all_sets.get(set_id)
        if stored_set is not None:
            for key in ("id", "kind", "title", "subcategory", "subtopicGroup", "questionCount", "durationMin"):
                if stored_set.get(key) != record.get(key):
                    problems.append(f"{set_id}: stored {key} differs")
            if stored_set.get("sections") != record.get("sections"):
                problems.append(f"{set_id}: stored section IDs/order differ")
        elif "--check" in sys.argv:
            problems.append(f"{set_id}: paper is missing from the Modern Maths shelf")

        local_prompts = set()
        for q in items:
            qid = q.get("id")
            if not qid or qid in seen_questions:
                problems.append(f"{qid}: duplicate or missing generated question ID")
            seen_questions.add(qid)
            prompt = " ".join(q.get("prompt", "").lower().split())
            if not prompt or prompt in local_prompts:
                problems.append(f"{qid}: empty or repeated prompt within its paper")
            local_prompts.add(prompt)
            previous = generated_prompt_owners.get(prompt)
            if previous and previous != qid:
                problems.append(f"{qid}: repeated generated prompt from {previous}")
            generated_prompt_owners[prompt] = qid
            if qid in bank:
                if set_id not in legacy_ids and bank[qid] != q:
                    problems.append(f"{qid}: stored bank item differs from its builder")
            elif "--check" in sys.argv:
                problems.append(f"{qid}: question is missing from the bank")
            if set_id not in legacy_ids and prompt in known_prompts and known_prompts[prompt] != qid:
                problems.append(f"{qid}: exact prompt collision with existing {known_prompts[prompt]}")
            for tier in ("Key Concept:", "Step-by-Step Solution:", "Shortcut:", "Exam Trap:"):
                if tier not in q.get("explanation", ""):
                    problems.append(f"{qid}: missing {tier} explanation tier")
            if set_id not in legacy_ids and ("{" in q.get("prompt", "") or "{" in q.get("explanation", "")):
                problems.append(f"{qid}: unresolved template placeholder")
            if q.get("qtype") == "mcq":
                options = q.get("options", [])
                if len(options) != 4 or len(set(map(str, options))) != 4:
                    problems.append(f"{qid}: MCQ needs four distinct options")
                if not isinstance(q.get("answer"), int) or not 0 <= q["answer"] < 4:
                    problems.append(f"{qid}: MCQ answer index is out of range")
            elif q.get("qtype") == "sa" and not q.get("answerText"):
                problems.append(f"{qid}: typed question has no accepted answer")

    if len(generated_set_ids) != 21:
        problems.append(f"expected 21 unique papers, got {len(generated_set_ids)}")
    return problems


def main():
    source, start, end, data = read_data()
    rows = generator.all_rows()
    if "--rebuild" in sys.argv:
        group = modern_group(data)
        generated_ids = {record["id"] for _, _, record, _ in generator.build_all()}
        existing = [paper for paper in group["items"] if paper.get("id") in generated_ids]
        qids = [qid for paper in existing for section in paper.get("sections", []) for qid in section.get("questionIds", [])]
        if any(not qid.startswith("mmf-") for qid in qids):
            raise SystemExit("refusing rebuild: a target set references a non-generated question ID")
        group["items"] = [paper for paper in group["items"] if paper.get("id") not in generated_ids]
        for qid in qids:
            data["bank"].pop(qid, None)
    problems = validate_rows(data, rows)
    if problems:
        print(f"{len(problems)} validation issue(s)")
        for problem in problems[:80]:
            print(" -", problem)
        raise SystemExit(1)

    group = modern_group(data)
    stored = {s["id"] for s in group["items"]}
    missing = [(topic, version, record, items) for topic, version, record, items in rows if record["id"] not in stored]
    if "--check" in sys.argv:
        if missing:
            raise SystemExit(f"{len(missing)} full topic papers are not installed")
        print("verified 21 Modern Maths topic papers / 525 questions; each set is 20 MCQ + 5 SA")
        return

    bank = data["bank"]
    for topic, version, record, items in missing:
        for q in items:
            bank[q["id"]] = q
        group["items"].append(record)
    if missing:
        DATA_PATH.write_text(source[:start] + json.dumps(data, ensure_ascii=False, indent=2) + source[end:], encoding="utf-8")
    print(f"installed {len(missing)} Modern Maths full papers ({len(missing)*25} questions); total shelf has {len(group['items'])} papers")


if __name__ == "__main__":
    main()
