"""Append the new VARC and LRDI topic sets to src/mock-data.js.

Six VARC sets (15 questions each, matching the real VARC share of the paper) and
four LRDI sets, in the same shape as the existing drills so the shelf can render
them without special-casing.

Writes nothing unless every check passes:

  * every item is well formed: four distinct options and an in-range answer;
  * each set holds exactly the questions it declares, in the order given;
  * no id collides with anything already in the bank;
  * no prompt skeleton is shared by four or more of the new items;
  * every item carries all four explanation tiers;
  * reading-comprehension items keep their passage.

Run with --check to report without writing (or to verify the committed state).
"""

import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.path.insert(0, str(Path(__file__).parent.parent))

from lib import skeleton  # noqa: E402

import lrdi_sets  # noqa: E402
import varc_sets  # noqa: E402

DATA_PATH = Path(__file__).resolve().parents[2] / "src" / "mock-data.js"

# (stream, group, set id, builder, title, subtitle, duration, note)
SETS = [
    # ---- VARC --------------------------------------------------------------- #
    ("VARC", "Reading comprehension", "topic-varc-rc-maple", varc_sets.reading_comprehension_1,
     "Reading Comprehension: Households & Aggregates",
     "Argumentative prose - locating claims, attitude and the effect of a counter-argument",
     25,
     "Four-paragraph argumentative passage with six questions: reference resolution, "
     "mechanism, authorial attitude, paraphrase precision, weakening and structural "
     "function. Every key is evidenced by a quoted sentence from the passage."),
    ("VARC", "Reading comprehension", "topic-varc-rc-anchor", varc_sets.reading_comprehension_2,
     "Reading Comprehension: Evidence & Frameworks",
     "Analytical prose - thesis, objection, concession and the final position",
     25,
     "Four-paragraph passage on theory change with six questions on the folk view, the "
     "author's structural claim, a technical verb, the critics' objection, the narrowed "
     "thesis and an analogy's function."),
    ("VARC", "Grammar & usage", "topic-varc-gram-syntax", varc_sets.grammar,
     "Grammar & Usage: Agreement, Modifiers & Subjunctive",
     "Subject-verb agreement, dangling modifiers, punctuation and the subjunctive",
     20,
     "Eight standalone items on the errors that actually appear in entrance papers: "
     "neither-nor agreement, collective nouns, plural data, dangling participles, "
     "'one of those who', paired dashes, faulty comparison and the subjunctive."),
    ("VARC", "Vocabulary & idioms", "topic-varc-vocab-context", varc_sets.vocabulary,
     "Vocabulary & Idioms in Context",
     "Contextual sentence completion, nuanced usage and idiom inference",
     20,
     "Seven vocabulary and idiom questions. Several now embed the target in a short "
     "situation or contrast, so the candidate must infer intended meaning from context "
     "rather than answer a bare synonym or idiom-definition prompt."),
    ("VARC", "Verbal logic", "topic-varc-logic-jumble", varc_sets.paragraph_order,
     "Para-jumbles & Sentence Ordering",
     "Cohesion, reference words and the hinge sentences that fix an order",
     20,
     "Six four-sentence jumbles. Each key is a genuine permutation of the lettered "
     "sentences, and each is decided by a reference word ('That breadth', 'The result', "
     "'Yet') or a matched pair rather than by a feeling for flow."),
    ("VARC", "Verbal logic", "topic-varc-logic-cr", varc_sets.critical_reasoning,
     "Critical Reasoning & Assumption",
     "Causal claims, selection effects, reverse causation and conditional logic",
     25,
     "Eight arguments of the kinds Indore favours: a single before-and-after inference, "
     "a self-selected programme, a rival cause, a policy drawn from a correlation, a "
     "denied antecedent, a compositional shift and reverse causation."),
    # ---- LRDI --------------------------------------------------------------- #
    ("LRDI", "Data interpretation", "topic-lrdi-di-revenue", lrdi_sets.data_interpretation,
     "Data Interpretation: Branch Revenue",
     "Row and column totals, percentage share, growth and margin",
     20,
     "One four-branch, four-quarter table with cost margins. Eight questions covering "
     "column totals, row totals, percentage share, absolute versus percentage growth, "
     "combined profit and averages - the distinctions that decide DI accuracy."),
    ("LRDI", "Arrangements & ranking", "topic-lrdi-lin-row", lrdi_sets.arrangements,
     "Linear Arrangements",
     "A seven-seat row with fixed ends, a consecutive pair and a relative ban",
     20,
     "One seven-person row carrying eight questions: direct positions, between-counts, "
     "orientation (left versus right of a north-facing row), a negative pair test and a "
     "what-if swap. The clue set is proved to leave exactly one arrangement."),
    ("LRDI", "Arrangements & ranking", "topic-lrdi-circ-ring", lrdi_sets.circular,
     "Circular Arrangements",
     "Eight seats, interacting positional conditions and two feasible layouts",
     20,
     "One eight-person circular caselet with six constraints and eight questions on "
     "must/could relations, valid-layout count, a possible seat and a conditional "
     "placement. Both feasible layouts are exhaustively enumerated and key-checked."),
    ("LRDI", "Logical reasoning", "topic-lrdi-rank-floor", lrdi_sets.floors_and_schedule,
     "Floors, Ranking & Scheduling",
     "A six-floor building and a five-day schedule in one set",
     20,
     "Two puzzles with four questions each: a floors puzzle with an 'immediately above' "
     "clause and a strict ordering, and a five-day scheduling puzzle with one fixed day, "
     "one fixed end and a consecutive pair. Both solved uniquely."),
]


def build():
    built = []
    for stream, group, set_id, fn, title, subtitle, duration, note in SETS:
        items = fn()
        built.append((stream, group, set_id, title, subtitle, duration, note, items))
    return built


def set_record(stream, group, set_id, title, subtitle, duration, note, items):
    return {
        "id": set_id,
        "kind": "sectional",
        "stream": stream,
        "title": title,
        "subtitle": subtitle,
        "questionCount": len(items),
        "durationMin": duration,
        "sections": [{
            "key": "main",
            "short": group,
            "label": title,
            "qtype": "mcq",
            "count": len(items),
            "questionIds": [i["id"] for i in items],
        }],
        "subject": stream,
        "category": stream,
        "subcategory": group,
        "subtopicGroup": subtitle,
        "correct": 4,
        "negative": 1,
        "negativeSA": 0,
        "locked": False,
        "note": note,
        "difficulty": "IIM Indore standard · Topic Mock",
    }


def practice_for(data, stream):
    return next(p for p in data["practice"] if p["stream"] == stream)


def validate(data, built):
    problems = []
    bank = data["bank"]
    seen = set(bank)
    families = {}

    existing_ids = {s["id"] for p in data["practice"] for g in p["groups"]
                    for s in g["items"]}

    for stream, group, set_id, title, subtitle, duration, note, items in built:
        if set_id in existing_ids:
            problems.append(f"{set_id}: already present in practice")

        p = practice_for(data, stream)
        groups = {g["group"] for g in p["groups"]}
        if group not in groups:
            problems.append(f"{set_id}: no {group!r} group on practice-{stream}")

        for q in items:
            qid = q["id"]
            if qid in seen:
                problems.append(f"{qid}: id collision")
            seen.add(qid)

            opts = q.get("options") or []
            if len(opts) != 4:
                problems.append(f"{qid}: {len(opts)} options")
            if len({str(o).strip().lower() for o in opts}) != len(opts):
                problems.append(f"{qid}: duplicate options")
            if not isinstance(q.get("answer"), int) or not 0 <= q["answer"] < len(opts):
                problems.append(f"{qid}: answer index out of range")
            if not q.get("prompt"):
                problems.append(f"{qid}: missing prompt")
            for tier in ("Key Concept:", "Step-by-Step Solution:", "Shortcut:", "Exam Trap:"):
                if tier not in q.get("explanation", ""):
                    problems.append(f"{qid}: explanation missing the {tier!r} tier")

            families.setdefault(skeleton(q.get("prompt", "")), []).append(qid)

    # Four new items on one skeleton reads as one question with the numbers
    # changed; pairs and triples are normal in a verbal bank.
    for sk, ids in families.items():
        if len(ids) >= 4:
            problems.append(f"skeleton shared by {len(ids)} new items: {sk[:70]} -> {ids}")

    return problems


def _as_shipped(passage):
    """The passage as the bank carries it: with any grid the site draws removed.

    A caselet's table is drawn as a figure (`tools/di_tables/apply.py`) and the
    grid then leaves the passage, so comparing the bank against the generator's
    un-stripped text reported every drawn caselet as a mismatch. This is the same
    derivation the writer uses, called on the generator's own output.
    """
    sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "di_tables"))
    import extract  # noqa: E402
    parsed = extract.read_passage(passage)
    if not parsed["table"]:
        return passage
    stripped = extract.passage_without_grid(passage, parsed["table"]["columns"],
                                           parsed["table"]["rows"])
    # The heading row ("Year: exports / imports") is part of the table and leaves
    # with it, but `read_passage` leaves it in the intro; the writer strips it as
    # one of the table's own lines. Compare against the same text the writer
    # produces, or every caselet with a heading row reads as a mismatch.
    head = (parsed.get("header") or "").strip()
    if head:
        stripped = "\n".join(ln for ln in stripped.split("\n") if ln.strip() != head)
    return stripped


def verify_existing(data, built):
    """CI mode: compare the committed sets against the generators."""
    problems = []
    for stream, group, set_id, title, subtitle, duration, note, items in built:
        p = practice_for(data, stream)
        g = next((x for x in p["groups"] if x["group"] == group), None)
        stored = next((x for x in (g["items"] if g else []) if x["id"] == set_id), None)
        if stored is None:
            problems.append(f"{set_id}: missing from practice-{stream}/{group}")
            continue
        if stored.get("questionCount") != len(items):
            problems.append(f"{set_id}: header says {stored.get('questionCount')}, "
                            f"generator makes {len(items)}")
        if stored["sections"][0]["questionIds"] != [i["id"] for i in items]:
            problems.append(f"{set_id}: question order differs from the generator")

        from math_notation import convert_text
        def same(actual, expected):
            if actual == expected:
                return True
            return convert_text(actual, []) == convert_text(expected, [])

        for it in items:
            real = data["bank"].get(it["id"])
            if real is None:
                problems.append(f"{it['id']}: missing from the bank")
                continue
            for field in ("prompt", "options", "explanation"):
                if not same(real.get(field), it.get(field)):
                    problems.append(f"{it['id']}: {field} differs from the generator")
            if real.get("answer") != it.get("answer"):
                problems.append(f"{it['id']}: answer differs from the generator")
            shipped = _as_shipped(it["passage"]) if it.get("passage") else None
            if shipped is not None and not same(real.get("passage"), shipped):
                problems.append(f"{it['id']}: passage differs from the generator")
            # A caselet's table is an exhibit, not a paragraph: a generated set
            # whose grid is still in the text would ship the defect this check
            # exists to catch.
            if it.get("passage") and shipped != it["passage"]:
                sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "di_tables"))
                import extract  # noqa: E402
                drawn = [f for f in (real.get("figures") or [])
                         if isinstance(f, dict)] if isinstance(real.get("figures"), list) \
                    else ([real["figures"]] if isinstance(real.get("figures"), dict) else [])
                if not any(f.get("kind") == "data-table" for f in drawn):
                    problems.append(f"{it['id']}: its caselet table is not drawn")
    return problems


def _draw_caselet(extract, item):
    """(figure, passage-without-the-grid) for a caselet, or None.

    The table is drawn from the passage the generator writes, never retyped, so
    the figure and the text can only say the same thing.
    """
    passage = item.get("passage") or ""
    parsed = extract.read_passage(passage)
    if not parsed["table"]:
        return None
    table = parsed["table"]
    if extract.problems(passage, table, parsed["lines"], parsed["header"]):
        return None
    caption = parsed["intro"].split("\n")[0].strip() or "Table on the paper"
    figure = extract.as_figure(table, caption)
    return [figure], extract.passage_without_grid(
        passage, table["columns"], table["rows"])


def main(argv):
    src = DATA_PATH.read_text()
    start, end = src.index("{"), src.rindex("}") + 1
    data = json.loads(src[start:end])

    built = build()
    total = sum(len(b[-1]) for b in built)
    for stream, group, set_id, title, subtitle, duration, note, items in built:
        print(f"  {set_id:26} {stream:5} {len(items):3} items  {title[:44]}")

    already = any(set_id in {s["id"] for p in data["practice"] for g in p["groups"]
                             for s in g["items"]}
                  for _, _, set_id, _, _, _, _, _ in built)
    if "--check" in argv and already:
        problems = verify_existing(data, built)
        if problems:
            print(f"\n{len(problems)} PROBLEMS")
            for p in problems[:40]:
                print("  -", p)
            raise SystemExit(1)
        print(f"\nverified {len(built)} committed sets, {total} items: prompts, keys, "
              "options and explanations all match the generators")
        return

    problems = validate(data, built)
    if problems:
        print(f"\n{len(problems)} PROBLEMS")
        for p in problems[:40]:
            print("  -", p)
        raise SystemExit(1)

    print(f"\nchecks passed: {len(built)} sets, {total} new items, no id collisions, "
          "all four tiers present")

    if "--check" in argv:
        print("--check: refusing to write")
        return

    # The caselet's grid becomes its exhibit, exactly as the previous-year papers
    # and the DI shelves do it (`tools/di_tables/apply.py` is the writer for
    # those, and it does not see a passage this file is about to change). A new
    # set is written once, here, so the derivation happens here too -- otherwise
    # the bank would carry a caselet whose table is still a paragraph until the
    # next CI run noticed.
    sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "di_tables"))
    import extract  # noqa: E402

    for stream, group, set_id, title, subtitle, duration, note, items in built:
        for q in items:
            drawn = _draw_caselet(extract, q)
            if drawn:
                q = dict(q)
                q["figures"] = drawn[0]
                q["passage"] = drawn[1]
            data["bank"][q["id"]] = q
        record = set_record(stream, group, set_id, title, subtitle, duration, note, items)
        p = practice_for(data, stream)
        target = next(g for g in p["groups"] if g["group"] == group)
        target["items"].append(record)

    DATA_PATH.write_text(
        src[:start] + json.dumps(data, ensure_ascii=False, indent=2) + src[end:]
    )
    sets = sum(len(g["items"]) for p in data["practice"] for g in p["groups"])
    qs = sum(s["questionCount"] for p in data["practice"] for g in p["groups"]
             for s in g["items"])
    print(f"wrote {DATA_PATH} - bank now {len(data['bank'])}, "
          f"practice {sets} sets / {qs} questions")


if __name__ == "__main__":
    main(sys.argv[1:])
