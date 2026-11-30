"""Move the topic drills out of Mock and rebuild them from their own subject.

Two changes, both requested after reviewing the live app:

1. The eleven 10-question topic drills were sitting under Mock -> Topic-wise,
   but they are practice material, not mocks. They move to a `practice` list in
   the data, which the Practice card renders.

2. Those drills were also built from the wrong questions. "Arithmetic Power
   Drill" contained data-interpretation caselet questions (Month 3 conversion,
   churn, MRR), "Algebra & Functions Drill" contained optimisation caselet
   questions, and "Number System & Sets Drill" opened with two set-theory
   caselet questions. 106 question slots were affected.

   Every drill is now rebuilt from questions whose own `topic` field belongs to
   that drill. Two further filters matter:

   * A caselet question is one whose id starts with "di-". Its `topic` names the
     maths the caselet happens to use ("Profit", "Ratio", "Percentages"), which
     is exactly why it used to land in the Arithmetic drill. Only the DI drill
     may contain them.
   * Every drill renders four options, so it may only contain MCQ items. A
     short-answer item would be silently dropped from the set.

Mock keeps the 13 full-length papers and the 47 sectional mocks; its second tab
is renamed from "Topic-wise" to "Sectional" and now lists the three exam
streams (QA, VARC, LRDI) instead of the old stream/pillar/subtopic hierarchy.

Run with --check to report without writing.
"""
import json

# How many questions each drill needs. The original drills were 10 each.
DRILL_SIZE = 10

# The eleven drills the app shipped with, keyed by their original data id so the
# Practice card keeps the same drills rather than inventing new ones.
# id -> (stream, title, subtitle, matcher over a question's own topic string)
DRILLS = {
    "drill-arith": (
        "QA", "Arithmetic",
        "Percentages, ratio, averages, interest, time-work and speed",
        lambda t: t.startswith("Arithmetic") or t in {
            "Percentages", "Profit & Loss", "Profit", "Ratio", "Averages",
            "Interest", "Time & Work", "Time, Speed & Distance", "Mixtures",
            "Boats & Streams", "Averages, Mixtures & Alligations",
        },
    ),
    "drill-algebra": (
        "QA", "Algebra & Functions",
        "Linear systems, quadratics, inequalities, logs, sequences, functions",
        lambda t: t.startswith("Algebra") or t in {
            "Algebra", "Quadratic Equations", "Functions", "Progressions",
            "Series", "Inequalities", "Logarithms", "Linear Algebra",
        },
    ),
    "drill-number": (
        "QA", "Number System & Sets",
        "Factors, remainders, divisibility, number theory and Venn counting",
        lambda t: t.startswith("Number") or t in {"Venn", "Set Theory"},
    ),
    "drill-modern": (
        "QA", "Modern Maths",
        "Probability, permutations, matrices and statistics",
        lambda t: t in {
            "Probability", "Permutations & Combinations", "Combinatorics",
            "Matrices & Determinants", "Statistics", "Modern Math",
        },
    ),
    "drill-di": (
        "LRDI", "Data Interpretation",
        "Caselets, tables and multi-step data questions",
        lambda t: t == "Data Interpretation",
    ),
    "drill-rc": (
        "VARC", "Reading Comprehension",
        "Passage-based inference, tone and vocabulary in context",
        lambda t: t == "Reading Comprehension",
    ),
    "drill-grammar": (
        "VARC", "Grammar & Usage",
        "Sentence correction and error spotting",
        lambda t: t in {"Grammar", "Sentence Correction", "Error Spotting"},
    ),
    "drill-vocab": (
        "VARC", "Vocabulary & Idioms",
        "Word meaning, idioms and usage in context",
        lambda t: t in {"Vocabulary", "Idioms", "Idioms & Phrases",
                        "Vocabulary in Context", "Sentence Completion", "Tone"},
    ),
    "drill-verbal-logic": (
        "VARC", "Para-jumbles & Critical Reasoning",
        "Para-jumbles, para completion, inference and critical reasoning",
        lambda t: t in {
            "Para Jumbles", "Para-Jumbles", "Para-jumbles", "Para Completion",
            "Critical Reasoning", "Inference",
        },
    ),
    "drill-arrange": (
        "LRDI", "Arrangements & Ranking",
        "Seating, floor puzzles, scheduling and ranking",
        lambda t: t in {
            "Seating Arrangement", "Circular Arrangement", "Linear Arrangement",
            "Parallel Rows", "Floor Puzzle", "Ranking", "Conference Scheduling",
            "Matrix Scheduling", "Scheduling", "Seating",
        },
    ),
    "drill-logic": (
        "LRDI", "Logical Reasoning",
        "Syllogisms, truth-tellers, coding and analytical puzzles",
        lambda t: t in {
            "Logical Reasoning", "Syllogisms", "Truth-tellers", "Coding",
            "Coding-Decoding", "Analytical Reasoning", "Logical Deduction",
            "Statement-Assumption", "Input-Output", "Directions", "Routes",
            "Selection", "Stack Puzzle", "Odd One Out", "Decision Making",
        },
    ),
}


def main(argv):
    path = "src/mock-data.js"
    src = open(path).read()
    start, end = src.index("{"), src.rindex("}") + 1
    data = json.loads(src[start:end])
    bank = data["bank"]

    old_drills = [t for t in data["topics"]
                  if sum(len(s.get("questionIds", [])) for s in t["sections"]) == DRILL_SIZE]
    freed = set()
    for t in old_drills:
        for s in t["sections"]:
            freed.update(s.get("questionIds", []))
    print(f"old drills: {len(old_drills)}, freeing {len(freed)} question slots")

    # Keep only the 30-question sectional mocks in topics.
    sectional = [t for t in data["topics"] if t not in old_drills]
    print(f"sectional mocks kept in topics: {len(sectional)}")

    # Questions still referenced by the sectional mocks must not be reused in a
    # drill, or the duplicate rule would fire.
    in_sectional = set()
    for t in sectional:
        for s in t["sections"]:
            in_sectional.update(s.get("questionIds", []))

    practice = []
    missing = []
    for drill_id, (stream, title, subtitle, match) in DRILLS.items():
        wants_caselets = drill_id == "drill-di"
        pool = [qid for qid, q in bank.items()
                if qid not in in_sectional
                and match(q["topic"])
                and q.get("qtype") == "mcq"
                and (wants_caselets or not qid.startswith("di-"))]
        # Prefer items that carry the full 4-tier explanation (shortcut + trap as
        # well as the worked solution); those fields are sparse across the bank.
        pool.sort(key=lambda qid: (not (bank[qid].get("shortcut") and bank[qid].get("trap")), qid))
        if len(pool) < DRILL_SIZE:
            missing.append((drill_id, len(pool)))
            print(f"  {drill_id:20} TOO FEW ({len(pool)} in pool)")
            continue
        chosen = pool[:DRILL_SIZE]
        practice.append({
            "id": drill_id,
            "kind": "practice",
            "stream": stream,
            "title": title,
            "subtitle": subtitle,
            "questionCount": len(chosen),
            "durationMin": 15,
            "sections": [{
                "key": "drill", "short": title, "label": title,
                "qtype": "mcq", "count": len(chosen),
                "durationMin": 15, "questionIds": chosen,
            }],
        })
        print(f"  {drill_id:20} {len(chosen):2} questions  ({len(pool)} in pool)")

    if missing:
        raise SystemExit(f"not enough questions for: {missing}")

    # A question must not sit in two drills or the duplicate rule fires.
    seen = {}
    for drill in practice:
        for qid in drill["sections"][0]["questionIds"]:
            if qid in seen:
                raise SystemExit(f"{qid} is in both {seen[qid]} and {drill['id']}")
            seen[qid] = drill["id"]

    data["practice"] = practice
    data["topics"] = sectional

    print(f"\npractice drills: {len(practice)}")
    print(f"sectional mocks: {len(data['topics'])}")
    print(f"reference papers: {len(data['papers'])}")

    if "--check" in argv:
        print("\n--check: refusing to write")
        return

    # Re-serialise keeping the same indentation the rest of the file uses.
    open(path, "w").write(src[:start] + json.dumps(data, ensure_ascii=False, indent=2) + src[end:])
    print(f"wrote {path}")


if __name__ == "__main__":
    import sys
    main(sys.argv[1:])
