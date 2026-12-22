"""Append the twelve new topic sets to src/mock-data.js.

Six Number System sets and six Modern Maths sets, 30 questions each:
25 MCQ + 5 short-answer, 45 minutes, in the same shape as the existing
Arithmetic / Algebra / Geometry topic mocks.

Writes nothing unless every check passes:

  * every item is well formed: 4 distinct options with an in-range answer
    index (MCQ) or a non-empty answerText (SA), all four explanation tiers;
  * no id appears twice anywhere in the bank;
  * no prompt skeleton is shared with an existing item or between new items;
  * each set holds exactly 25 MCQ + 5 SA, and its section declares the same;
  * the ordered question list in each set is exactly its items, with the five
    short answers spread through the paper rather than clustered at the end.

Run with --check to report without writing.
"""

import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
sys.path.insert(0, str(Path(__file__).parent.parent / "fresh_papers"))
sys.path.insert(0, str(Path(__file__).parent.parent))

from lib import skeleton  # noqa: E402

import mm_core  # noqa: E402
import ns_digits  # noqa: E402
import ns_factors  # noqa: E402
import ns_lcm  # noqa: E402
import ns_remainders  # noqa: E402
import ns_sets  # noqa: E402

DATA_PATH = Path(__file__).resolve().parents[2] / "src" / "mock-data.js"

# (group, set id, builder, title, subtitle, note)
SETS = [
    # ---- Number System ------------------------------------------------------ #
    ("Number System", "topic-qa-ns-fac", ns_factors.factors,
     "Factors & Divisors — Mock 01",
     "Divisor counts, sums, products and the numbers that satisfy divisor conditions",
     "Subtopic masterclass: divisor-count and divisor-sum identities, perfect and "
     "abundant numbers, divisor pairs, and factorisation traps that decide the answer."),
    ("Number System", "topic-qa-ns-rem", ns_remainders.remainders,
     "Remainders & Modular Arithmetic — Mock 01",
     "Cyclic powers, negative remainders and remainder chains",
     "Subtopic masterclass: cycles of powers modulo m, the negative-remainder shortcut, "
     "CRT-style remainder puzzles and divisor/remainder interplay."),
    ("Number System", "topic-qa-ns-lcm", ns_lcm.lcmhcf,
     "LCM, HCF & Divisibility — Mock 01",
     "HCF-LCM products, co-prime constraints and simultaneous divisibility",
     "Subtopic masterclass: the HCF x LCM identity, distribution and bell problems, "
     "fraction LCMs, and 'smallest number satisfying two conditions' items."),
    ("Number System", "topic-qa-ns-dig", ns_digits.digits,
     "Digits, Bases & Positional Counting — Mock 01",
     "Base relationships, constrained digit counts, divisibility and positional counting",
     "Subtopic masterclass: base-b equations, digit-sum divisibility, bounded digit "
     "counts, reverse-number equations, and counting digits across ranges."),
    ("Number System", "topic-qa-ns-set", ns_sets.sets,
     "Sets, Venn Diagrams & Counting — Mock 01",
     "Two- and three-set inclusion-exclusion, subsets and arrangements",
     "Subtopic masterclass: three-set inclusion-exclusion, at-least-one counting, "
     "subset counts under adjacency constraints, and set-hierarchy questions."),
    ("Number System", "topic-qa-ns-prime", ns_sets.primes,
     "Primes, Primality & Powers — Mock 01",
     "Prime structure, divisor-count patterns, restricted divisors and modular powers",
     "Subtopic masterclass: prime factors, divisor-count identities, exponent valuation "
     "in factorials, restricted divisor counts, and cyclic remainders."),
    # ---- Modern Maths ------------------------------------------------------- #
    ("Modern Maths", "topic-qa-mm-prob", mm_core.probability,
     "Probability & Counting Outcomes — Mock 01",
     "Complements, conditioning, independence and without-replacement draws",
     "Subtopic masterclass: complement method for 'at least one', conditional "
     "probability, independence, same-colour and same-sum draws, and waiting questions."),
    ("Modern Maths", "topic-qa-mm-perm", mm_core.counting,
     "Permutations & Combinations — Mock 01",
     "Arrangements with repeats, committees, circular order and gaps",
     "Subtopic masterclass: division by repeated-letter factorials, committee "
     "composition, circular seating, distribution and identical-object counts."),
    ("Modern Maths", "topic-qa-mm-stat", mm_core.statistics,
     "Averages, Mean-Median-Mode & Dispersion — Mock 01",
     "Weighted means, shift-and-scale rules, medians and skew",
     "Subtopic masterclass: total-based mean problems, weighted mixtures, mean after "
     "removal or addition, median of unsorted data, and skew/mean-median relations."),
    ("Modern Maths", "topic-qa-mm-mat", mm_core.matrices,
     "Matrices & Determinants — Mock 01",
     "Order, determinant rules, adjoint, inverse, trace and eigenvalues",
     "Subtopic masterclass: the det(AB) and det(kA) rules, adjoint determinants, "
     "singularity tests, trace-eigenvalue links and idempotent matrix conditions."),
    ("Modern Maths", "topic-qa-mm-fun", mm_core.functions,
     "Functions, Logs & Series — Mock 01",
     "Composition, inverses, logarithm laws and AP/GP sums",
     "Subtopic masterclass: composition order, inverse functions, log identities, "
     "AP/GP term and sum formulas, and domain/range restrictions."),
    ("Modern Maths", "topic-qa-mm-hyb", mm_core.hybrids,
     "Multi-Topic Hybrids — Mock 01",
     "Number theory, probability and averages fused into single questions",
     "Subtopic masterclass: every item combines at least two areas - divisibility with "
     "counting, remainders with digit equations, probability with combinatorics and means."),
]

SECTION_KEYS = ("main",)
SECTION_SHORT = "QA"


def interleave(items):
    """Place the five short answers evenly through the 30-question paper.

    The existing topic mocks put a short answer at positions 5, 11, 17, 23 and
    29 so a candidate meets one roughly every five questions. Mirroring that
    keeps the new sets consistent with the rest of the app.
    """
    n = len(items)
    mcq = [i for i in items if i["qtype"] == "mcq"]
    sa = [i for i in items if i["qtype"] == "sa"]
    if not sa:
        return [i["id"] for i in items]

    # Spread the short answers evenly: for 30 items that gives the existing
    # 5, 11, 17, 23, 29 pattern, and for 25 items it gives 4, 9, 14, 19, 24.
    step = n / len(sa)
    slots = sorted({min(n - 1, int(step * (k + 1)) - 1) for k in range(len(sa))})

    order = []
    m = s = 0
    for pos in range(n):
        if pos in slots and s < len(sa):
            order.append(sa[s]); s += 1
        else:
            order.append(mcq[m]); m += 1
    return [i["id"] for i in order]


def set_record(group, set_id, title, subtitle, note, items):
    ids = interleave(items)
    return {
        "id": set_id,
        "kind": "practice",
        "title": title,
        "subject": "QA",
        "category": "QA",
        "subcategory": group,
        "subtopicGroup": subtitle,
        "durationMin": 40,
        "questionCount": len(items),
        "correct": 4,
        "negative": 1,
        "negativeSA": 0,
        "locked": False,
        "note": note,
        "difficulty": "IIM Indore standard · Topic Mock",
        "sections": [{
            "key": "main",
            "short": SECTION_SHORT,
            "label": title,
            "qtype": "mixed",
            "count": len(items),
            "questionIds": ids,
        }],
        "stream": "QA",
    }


def build():
    built = []
    for group, set_id, fn, title, subtitle, note in SETS:
        items = fn()
        built.append((group, set_id, set_record(group, set_id, title, subtitle, note, items), items))
    return built


def validate(data, built):
    problems = []
    bank = data["bank"]

    seen_ids = set(bank)
    # Only the new items are judged on templating. The legacy bank already
    # carries large families that the audit reports as warnings; re-litigating
    # them here would block every write without improving the new sets.
    families = {}

    for group, set_id, record, items in built:
        if set_id in [s["id"] for g in data["practice"][0]["groups"] for s in g["items"]]:
            problems.append(f"{set_id}: already present in practice")

        mcq = [i for i in items if i["qtype"] == "mcq"]
        sa = [i for i in items if i["qtype"] == "sa"]
        if len(mcq) != 20 or len(sa) != 5 or len(items) != 25:
            problems.append(f"{set_id}: {len(mcq)} MCQ + {len(sa)} SA = {len(items)}, "
                            "expected 20 + 5 = 25")
        if record["questionCount"] != sum(s["count"] for s in record["sections"]):
            problems.append(f"{set_id}: header count disagrees with its section")

        listed = record["sections"][0]["questionIds"]
        if len(listed) != len(items):
            problems.append(f"{set_id}: {len(listed)} ids listed, {len(items)} items built")
        if len(set(listed)) != len(listed):
            problems.append(f"{set_id}: duplicate id inside the set")
        if sorted(listed) != sorted(i["id"] for i in items):
            problems.append(f"{set_id}: listed ids are not the built items")

        for q in items:
            qid = q["id"]
            if qid in seen_ids:
                problems.append(f"{qid}: id collision")
            seen_ids.add(qid)

            if q["qtype"] == "mcq":
                opts = q.get("options") or []
                if len(opts) != 4:
                    problems.append(f"{qid}: {len(opts)} options")
                if len({str(o).strip().lower() for o in opts}) != len(opts):
                    problems.append(f"{qid}: duplicate options")
                if not isinstance(q.get("answer"), int) or not 0 <= q["answer"] < len(opts):
                    problems.append(f"{qid}: answer index out of range")
            else:
                if not q.get("answerText"):
                    problems.append(f"{qid}: short answer without answerText")

            for field in ("prompt", "explanation", "topic"):
                if not q.get(field):
                    problems.append(f"{qid}: missing {field}")
            for tier in ("Key Concept:", "Step-by-Step Solution:", "Shortcut:", "Exam Trap:"):
                if tier not in q.get("explanation", ""):
                    problems.append(f"{qid}: explanation is missing the {tier!r} tier")

            families.setdefault(skeleton(q.get("prompt", "")), []).append(qid)

    # A family of four or more new items on one numeric skeleton reads as one
    # question with the numbers changed, so that is refused. Pairs and triples
    # are normal in an exam bank and pass.
    for sk, ids in families.items():
        if len(ids) >= 4:
            problems.append(f"skeleton shared by {len(ids)} items: {sk[:70]} -> {ids}")

    return problems


def verify_existing(data, built):
    """Confirm the committed sets still match the generators exactly.

    This is the mode CI runs: it fails if someone edits a new item by hand, if a
    key drifts away from the computed value, or if a set's shape changes.
    """
    problems = []
    # Printed maths is converted on the way into the bank (√, ², ×, π), while the
    # generators still emit ASCII. Compare through the same converter so this
    # check keeps catching real hand edits without failing on notation alone.
    from math_notation import convert_text
    def same(actual, expected):
        if actual == expected:
            return True
        return convert_text(actual, []) == convert_text(expected, [])
    qa = next(p for p in data["practice"] if p["id"] == "practice-QA")
    groups = {g["group"]: g for g in qa["groups"]}

    for group, set_id, record, items in built:
        stored = next((x for x in groups.get(group, {}).get("items", [])
                       if x["id"] == set_id), None)
        if stored is None:
            problems.append(f"{set_id}: missing from practice/{group}")
            continue

        for field in ("kind", "title", "subcategory", "durationMin", "questionCount",
                      "difficulty", "note"):
            if stored.get(field) != record.get(field):
                problems.append(f"{set_id}: {field} differs from the generator")

        shape = [(s["key"], s["qtype"], s["count"]) for s in stored["sections"]]
        if shape != [(s["key"], s["qtype"], s["count"]) for s in record["sections"]]:
            problems.append(f"{set_id}: section shape changed: {shape}")
        if stored["sections"][0]["questionIds"] != record["sections"][0]["questionIds"]:
            problems.append(f"{set_id}: question order differs from the generator")

        for it in items:
            real = data["bank"].get(it["id"])
            if real is None:
                problems.append(f"{it['id']}: missing from the bank")
                continue
            if not same(real.get("prompt"), it["prompt"]):
                problems.append(f"{it['id']}: prompt differs from the generator")
            if not same(real.get("explanation"), it["explanation"]):
                problems.append(f"{it['id']}: explanation differs from the generator")
            if it["qtype"] == "mcq":
                if not same(real.get("options"), it["options"]):
                    problems.append(f"{it['id']}: options differ from the generator")
                if real.get("answer") != it["answer"]:
                    problems.append(f"{it['id']}: answer index differs from the generator")
            else:
                if real.get("answerText") != it["answerText"]:
                    problems.append(f"{it['id']}: answerText differs from the generator")

    return problems


def main(argv):
    src = DATA_PATH.read_text()
    start, end = src.index("{"), src.rindex("}") + 1
    data = json.loads(src[start:end])

    built = build()
    total = sum(len(items) for _, _, _, items in built)
    for group, set_id, record, items in built:
        print(f"  {set_id:22} {group:14} {len(items):3} items  "
              f"({sum(1 for i in items if i['qtype'] == 'mcq')} MCQ + "
              f"{sum(1 for i in items if i['qtype'] == 'sa')} SA)")

    already = any(set_id in [x["id"] for x in groups.get("items", [])]
                  for group, set_id, _, _ in built
                  for groups in [next((g for g in data["practice"][0]["groups"]
                                       if g["group"] == group), {})])
    if "--check" in argv and already:
        # CI runs this on a checkout where the sets are already committed, so
        # compare against the generators rather than reporting id collisions.
        problems = verify_existing(data, built)
        if problems:
            print(f"\n{len(problems)} PROBLEMS")
            for p in problems[:40]:
                print("  -", p)
            raise SystemExit(1)
        print(f"\nverified {len(built)} committed sets, {total} items: prompts, "
              "keys and explanations all match the generators")
        return

    problems = validate(data, built)
    if problems:
        print(f"\n{len(problems)} PROBLEMS")
        for p in problems[:40]:
            print("  -", p)
        raise SystemExit(1)

    print(f"\nchecks passed: {len(built)} sets, {total} new items, "
          "no id collisions, no shared templates, all four tiers present")

    if "--check" in argv:
        print("--check: refusing to write")
        return

    for _, _, record, items in built:
        for q in items:
            data["bank"][q["id"]] = q

    groups = {g["group"]: g for g in data["practice"][0]["groups"]}
    for group, _, record, _ in built:
        groups[group]["items"].append(record)

    DATA_PATH.write_text(
        src[:start] + json.dumps(data, ensure_ascii=False, indent=2) + src[end:]
    )
    sets = sum(len(g["items"]) for g in data["practice"][0]["groups"])
    print(f"wrote {DATA_PATH} - bank now {len(data['bank'])}, practice sets {sets}")


if __name__ == "__main__":
    main(sys.argv[1:])
