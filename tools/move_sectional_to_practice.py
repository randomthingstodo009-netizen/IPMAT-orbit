"""
Move the 47 sectional papers out of Mock and into Practice.

The 47 thirty-question QA papers were sitting under Mock -> Sectional. They are
practice material, not mocks, so they now live under Practice alongside the
eleven 10-question drills, and Mock's Sectional tab becomes a set of exam-section
cards (QA / VARC / RC / LRDI) that report their own progress instead of listing
papers.

Practice QA is grouped by area so 51 sets stay navigable:

    Practice -> QA
        Arithmetic      (16 sectional papers, 480 questions)
        Algebra         (15 sectional papers, 450 questions)
        Geometry        (16 sectional papers, 480 questions)
        Number System   (nothing yet)
        Modern Maths    (nothing yet)
        Topic drills    (4 drills, 40 questions)

Each area is a `group` inside the practice list. The sectional papers carry
`kind: "sectional"` instead of `"topic"`, so the mocks engine still knows how to
run them (timed, +4/-1, 45 minutes) while the catalogue stops listing them.

Run with --check to report without writing.
"""

import json
from collections import Counter, OrderedDict

DATA_PATH = "src/mock-data.js"

# Practice QA areas, in the order the app shows them. `subcat` is the matching
# value of a sectional paper's `subcategory`; drills are attached separately.
QA_AREAS = [
    ("Arithmetic", "Percentages, ratio, averages, interest, time-work and speed"),
    ("Algebra", "Linear systems, quadratics, inequalities, logs, sequences, functions"),
    ("Geometry", "Triangles, circles, polygons, mensuration, coordinate geometry"),
    ("Number System", "Factors, remainders, divisibility, set counting"),
    ("Modern Maths", "Probability, permutations, matrices and statistics"),
]

TOPIC_DRILL_GROUP = ("Topic drills", "Ten quick questions against the clock")


def area_of(sectional):
    """Which Practice QA area a sectional paper belongs to."""
    sub = sectional.get("subcategory") or ""
    for name, _ in QA_AREAS:
        if sub == name:
            return name
    # Everything the bank labels "Number System" or "Modern Maths" is already
    # covered by the 47; anything unexpected falls back to its own label so it
    # can never be silently dropped.
    return sub or "Other"


def main(argv):
    src = open(DATA_PATH).read()
    start, end = src.index("{"), src.rindex("}") + 1
    data = json.loads(src[start:end])

    sectional = list(data.get("topics") or [])
    drills = list(data.get("practice") or [])
    print(f"sectional papers to move: {len(sectional)}")
    print(f"existing practice drills: {len(drills)}")

    # --- retag the sectional papers ------------------------------------- #
    for paper in sectional:
        if paper.get("kind") == "topic":
            paper["kind"] = "sectional"
        paper.setdefault("stream", "QA")

    # --- build the grouped practice list -------------------------------- #
    by_area = OrderedDict((name, []) for name, _ in QA_AREAS)
    for paper in sectional:
        by_area.setdefault(area_of(paper), []).append(paper)

    drills_by_stream = OrderedDict()
    for d in drills:
        drills_by_stream.setdefault(d.get("stream", "QA"), []).append(d)

    practice = []

    # QA: one group per area, plus a group for the quick drills.
    qa_groups = []
    for name, blurb in QA_AREAS:
        items = by_area.get(name, [])
        qa_groups.append({
            "group": name,
            "blurb": blurb,
            "items": items,
        })

    # Number System and Modern Maths have no sectional papers yet; the drills
    # that cover them still belong under those headings, so fold the matching
    # 10-question drills in as a second entry in the same area.
    drill_ids_in_area = {
        "Arithmetic": ["drill-arith"],
        "Algebra": ["drill-algebra"],
        "Number System": ["drill-number"],
        "Modern Maths": ["drill-modern"],
    }
    drills_used = set()
    for group in qa_groups:
        extra = [d for d in drills_by_stream.get("QA", [])
                 if d["id"] in drill_ids_in_area.get(group["group"], [])]
        for d in extra:
            drills_used.add(d["id"])
        if extra:
            group["items"] = group["items"] + extra

    # Any QA drill not matched to an area still needs a home, so it gets its own
    # group rather than vanishing from the list.
    leftover_qa = [d for d in drills_by_stream.get("QA", []) if d["id"] not in drills_used]
    if leftover_qa:
        qa_groups.append({
            "group": TOPIC_DRILL_GROUP[0],
            "blurb": TOPIC_DRILL_GROUP[1],
            "items": leftover_qa,
        })

    practice.append({
        "id": "practice-QA",
        "stream": "QA",
        "title": None,          # the dialog title already says the subject
        "groups": qa_groups,
    })

    # VARC / LRDI practice keeps the drills grouped by topic, as before.
    label_of = {
        "drill-rc": ("Reading comprehension", "Passage work: inference, tone and vocabulary"),
        "drill-grammar": ("Grammar & usage", "Sentence correction and error spotting"),
        "drill-vocab": ("Vocabulary & idioms", "Word meaning and usage in context"),
        "drill-verbal-logic": ("Verbal logic", "Para-jumbles and critical reasoning"),
        "drill-di": ("Data interpretation", "Caselets, tables and multi-step data"),
        "drill-arrange": ("Arrangements & ranking", "Seating, floor puzzles and ranking"),
        "drill-logic": ("Logical reasoning", "Syllogisms, truth-tellers and puzzles"),
    }
    for stream in ("VARC", "LRDI"):
        groups = []
        for d in drills_by_stream.get(stream, []):
            name, blurb = label_of.get(d["id"], (d.get("title", d["id"]), d.get("subtitle", "")))
            groups.append({"group": name, "blurb": blurb, "items": [d]})
        practice.append({"id": f"practice-{stream}", "stream": stream,
                         "title": None, "groups": groups})

    # --- report --------------------------------------------------------- #
    for entry in practice:
        total_items = sum(len(g["items"]) for g in entry["groups"])
        total_q = sum(i["questionCount"] for g in entry["groups"] for i in g["items"])
        print(f"\n  practice {entry['stream']}: {total_items} sets, {total_q} questions")
        for g in entry["groups"]:
            q = sum(i["questionCount"] for i in g["items"])
            print(f"      {g['group']:18} {len(g['items']):2} sets  {q:4} q")

    # --- checks --------------------------------------------------------- #
    problems = []
    all_ids = [i["id"] for e in practice for g in e["groups"] for i in g["items"]]
    if len(all_ids) != len(set(all_ids)):
        problems.append("the same set appears in two groups")
    if set(all_ids) != {p["id"] for p in sectional} | {d["id"] for d in drills}:
        missing = ({p["id"] for p in sectional} | {d["id"] for d in drills}) - set(all_ids)
        problems.append(f"sets dropped by the grouping: {sorted(missing)}")
    for entry in practice:
        for g in entry["groups"]:
            if not g["items"] and g["group"] not in ("Number System", "Modern Maths"):
                problems.append(f"{entry['stream']}/{g['group']} is empty")

    if problems:
        print("\nPROBLEMS")
        for p in problems:
            print("  -", p)
        raise SystemExit(1)

    print(f"\nchecks passed: {len(sectional)} sectional + {len(drills)} drills = "
          f"{len(all_ids)} sets, every one in exactly one group")

    if "--check" in argv:
        print("--check: refusing to write")
        return

    data["practice"] = practice
    data["topics"] = []          # Session/Mock no longer lists sectional papers.
    open(DATA_PATH, "w").write(
        src[:start] + json.dumps(data, ensure_ascii=False, indent=2) + src[end:]
    )
    print(f"wrote {DATA_PATH} — practice {len(practice)} entries, topics now empty")


if __name__ == "__main__":
    import sys
    main(sys.argv[1:])
