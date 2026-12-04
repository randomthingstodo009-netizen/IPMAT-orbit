"""Write new full-length practice papers into src/mock-data.js.

Run with --dry-run to validate and report without touching the file.

The tool owns the mechanics so the paper content can be judged on its own:
it serialises the bank and the paper list back in the file's existing format,
refuses to write if any structural rule fails, and refuses to overwrite an
existing paper id.
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
DATA_PATH = ROOT / "src" / "mock-data.js"
PREFIX = "window.ORBIT_MOCK_DATA = "

# The real paper, as printed in IPMAT Indore 2025 and 2026.
SECTIONS = [
    ("qa-sa", "QA (SA)", "Quantitative Ability — Short Answer", "sa", 15, 40),
    # The data-interpretation caselet is the last five of the thirty MCQ questions,
    # exactly as in the real paper, so it shares the section's 40 minutes.
    ("qa-mcq", "QA (MCQ)", "Quantitative Ability — MCQ", "mcq", 30, 40),
    ("varc", "VARC", "Verbal Ability & Reading Comprehension", "mixed", 45, 40),
]

# One table caselet answers five DI questions, so the DI block is one passage.
REQUIRED_PASSAGES = {"qa-mcq": 5}


def norm(text: str) -> str:
    """Lower-case and collapse punctuation, but keep digits: 8 and 9 are
    different options, and a template skeleton must not confuse them."""
    t = text.lower()
    t = t.replace("\u2212", "-")
    t = re.sub(r"[^a-z0-9\- ]", " ", t)
    return " ".join(t.split())


def load():
    src = DATA_PATH.read_text(encoding="utf-8")
    assert src.startswith(PREFIX), "mock-data.js no longer starts with the global"
    payload = json.loads(src[len(PREFIX): src.rindex("}") + 1])
    return src, payload


def skeleton(prompt: str) -> str:
    """A prompt reduced to its shape, so two items cannot share a template."""
    s = re.sub(r"[\d][\d,\.]*", "#", prompt)
    s = re.sub(r"[A-Za-z]{2,}", "w", s)
    return re.sub(r"\s+", " ", s).strip()


def validate(paper, items, existing):
    """Every rule a paper must satisfy before it is allowed into the bank."""
    problems = []
    if len(items) != 90:
        problems.append(f"paper has {len(items)} items, not 90")

    by_section = {}
    for it in items:
        by_section.setdefault(it["section"], []).append(it)

    for key, _short, _label, qtype, count, _dur in SECTIONS:
        got = by_section.get(key, [])
        if len(got) != count:
            problems.append(f"{key}: {len(got)} items, expected {count}")
        allowed = {"mcq", "sa"} if qtype == "mixed" else {qtype}
        for it in got:
            if it["qtype"] not in allowed:
                problems.append(f"{it['id']}: qtype {it['qtype']} in a {qtype} section")
        if key in REQUIRED_PASSAGES:
            want = REQUIRED_PASSAGES[key]
            withpass = [i for i in got if i.get("passage")]
            if len(withpass) != want:
                problems.append(f"{key}: {len(withpass)} items carry a caselet, expected {want}")

    seen_ids = set()
    for it in items:
        qid = it["id"]
        if qid in seen_ids:
            problems.append(f"{qid}: duplicate id inside the paper")
        seen_ids.add(qid)
        if qid in existing:
            problems.append(f"{qid}: id already used elsewhere in the bank")
        if not it.get("prompt", "").strip():
            problems.append(f"{qid}: empty prompt")
        if not it.get("explanation", "").strip():
            problems.append(f"{qid}: empty explanation")
        opts = it.get("options")
        if it["qtype"] == "mcq":
            if not isinstance(opts, list) or len(opts) != 4:
                problems.append(f"{qid}: {0 if not opts else len(opts)} options, expected 4")
                continue
            if len({norm(o) for o in opts}) != 4:
                problems.append(f"{qid}: duplicate options")
            if not isinstance(it.get("answer"), int) or not 0 <= it["answer"] < 4:
                problems.append(f"{qid}: answer index out of range")
        else:
            if not str(it.get("answerText", "")).strip():
                problems.append(f"{qid}: short answer without answerText")
            if opts:
                problems.append(f"{qid}: short answer carrying options")

    # The template rule: no two items in the paper may share a prompt shape.
    shapes = {}
    for it in items:
        k = skeleton(it["prompt"])
        shapes.setdefault(k, []).append(it["id"])
    for k, ids in shapes.items():
        if len(ids) > 1:
            problems.append("same prompt shape: " + ", ".join(ids))

    # The duplicate rule across the whole bank happens in duplicate_gate.py; here
    # we only guard the exact prompt, which is cheap and catches copy-paste.
    prompts = {}
    for it in items:
        prompts.setdefault(norm(it["prompt"]), []).append(it["id"])
    for _k, ids in prompts.items():
        if len(ids) > 1:
            problems.append("identical prompt: " + ", ".join(ids))

    # A short-answer key must be something the exam's number pad can produce:
    # digits only, or a letter sequence for the typed jumbles. A ratio such as
    # "15 : 13" or a negative such as "-98" cannot be entered at all.
    for it in items:
        if it["qtype"] != "sa":
            continue
        key = str(it.get("answerText", "")).strip()
        if not (re.fullmatch(r"\d+", key) or (re.search(r"[A-Za-z]", key) and re.fullmatch(r"[A-Za-z0-9]+", key))):
            problems.append(f"{it['id']}: short-answer key {key!r} cannot be typed in the exam")

    return problems


def build_record(spec, items):
    sections = []
    for key, short, label, qtype, count, dur in SECTIONS:
        ids = [i["id"] for i in items if i["section"] == key]
        sec = {"key": key, "short": short, "label": label, "qtype": qtype,
               "count": count, "questionIds": ids}
        sec["durationMin"] = dur
        sections.append(sec)
    return {
        "id": spec["id"],
        "kind": "full",
        "patternKey": "indore",
        "exam": "IPMAT Indore pattern",
        "title": spec["title"],
        "subtitle": spec["subtitle"],
        "durationMin": 120,
        "questionCount": 90,
        "sections": sections,
        "notes": spec["notes"],
        "routes": ["IIM Indore"],
        "sourceIds": spec["sourceIds"],
        "difficulty": spec["difficulty"],
        "blueprint": spec["blueprint"],
    }


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("papers", nargs="+", help="module names under tools/fl_indore")
    args = ap.parse_args()

    sys.path.insert(0, str(ROOT / "tools"))
    src, payload = load()
    bank = payload["bank"]
    existing_ids = set(bank)
    existing_papers = {p["id"] for p in payload["papers"]}

    added_papers, added_items = [], {}
    all_problems = []
    for name in args.papers:
        mod = __import__(f"fl_indore.{name}", fromlist=["PAPER", "ITEMS"])
        paper = mod.PAPER
        items = mod.ITEMS
        if paper["id"] in existing_papers:
            all_problems.append(f"{paper['id']}: paper already exists")
            continue
        problems = validate(paper, items, existing_ids)
        if problems:
            all_problems.append(f"--- {paper['id']}")
            all_problems.extend("    " + p for p in problems)
            continue
        record = build_record(paper, items)
        added_papers.append(record)
        for it in items:
            added_items[it["id"]] = dict(it)
        existing_ids |= {i["id"] for i in items}

    if all_problems:
        print("\n".join(all_problems))
        print(f"\nrefusing to write: {len(all_problems) - len(added_papers)} problem line(s)")
        return 1

    for pid, rec in added_items.items():
        bank[pid] = rec
    payload["papers"].extend(added_papers)

    text = json.dumps(payload, ensure_ascii=False, indent=2)
    out = PREFIX + text + ";\n"
    if args.dry_run:
        print(f"dry run: would add {len(added_papers)} papers, {len(added_items)} items")
        for p in added_papers:
            print("  ", p["id"], p["title"], "->", [(s["key"], s["count"]) for s in p["sections"]])
        return 0

    DATA_PATH.write_text(out, encoding="utf-8")
    print(f"wrote {len(added_papers)} papers, {len(added_items)} items, {len(out)} bytes")
    for p in added_papers:
        print("  ", p["id"], p["title"])
    return 0


if __name__ == "__main__":
    sys.exit(main())
