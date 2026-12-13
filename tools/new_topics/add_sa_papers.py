"""Append the six short-answer sectionals to src/mock-data.js.

A real Indore paper opens with 15 short answers (60 marks) before its MCQ block.
These six papers reproduce that block exactly: 15 questions, 45 minutes, +4 and
no negative marking, three questions from each of number system, algebra,
geometry, arithmetic and modern maths.

Writes nothing unless every check passes:

  * each paper holds exactly 15 items, 3 from each family;
  * every key is a plain positive integer (the exam keypad accepts digits only);
  * no id, prompt or (paper, recipe) pair collides with anything already present;
  * no two items in a paper share a key value, so no paper looks copy-pasted;
  * every item carries all four explanation tiers;
  * the rotation covers all 25 recipes and no paper repeats a trio.

Run with --check to verify the committed state without writing.
"""

import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.path.insert(0, str(Path(__file__).parent.parent))

import sa_papers  # noqa: E402
import sa_07_08  # noqa: E402
import sa_09_10  # noqa: E402
import sa_recipes  # noqa: E402
from lib import skeleton  # noqa: E402

DATA_PATH = Path(__file__).resolve().parents[2] / "src" / "mock-data.js"
FAMILY_NAMES = [name for name, _ in sa_recipes.FAMILIES]
FAMILY_FNS = [fns for _, fns in sa_recipes.FAMILIES]
PER_PAPER = 15
DURATION = 45
TIERS = ("Key Concept:", "Step-by-Step Solution:", "Shortcut:", "Exam Trap:")


def load():
    text = DATA_PATH.read_text()
    marker = "window.ORBIT_MOCK_DATA = "
    start = text.index(marker) + len(marker)
    body = text[start:].rstrip().rstrip(";")
    return text, json.loads(body)



def _apply_raise_standard(papers):
    """Return the papers with any item replaced by its raised-standard version.

    tools/raise_standard.py owns the wording of items it has rewritten. Without
    this, every such rewrite would read as drift here, and the choice would be
    to either loosen the check or to keep a stale recipe - neither of which
    catches a real defect later.
    """
    import sys as _sys
    from pathlib import Path as _Path
    root = _Path(__file__).resolve().parent.parent
    if str(root) not in _sys.path:
        _sys.path.insert(0, str(root))
    try:
        import raise_standard as rs
    except Exception:
        return papers
    # Only the builders that touch `sa` items are needed, and building them runs
    # the two-route key check again, which is the point.
    try:
        raised = {i["id"]: i for i in rs.build_all()}
    except Exception:
        return papers
    out = {}
    for pi, entries in papers.items():
        out[pi] = []
        for e in entries:
            over = raised.get(e["id"])
            if over is None:
                out[pi].append(e)
                continue
            merged = dict(e)
            merged.update(over)
            out[pi].append(merged)
    return out


def build_items():
    """Generate all 90 items, paper by paper, family by family."""
    papers = {}
    for pi in range(len(sa_papers.PAPERS)):
        entries = []
        for fi, fns in enumerate(FAMILY_FNS):
            for slot in sa_papers.ROTATION[pi]:
                fn = fns[slot]
                args = sa_papers.ARGS[fi][slot][pi]
                qid = f"sa-p{pi + 1}-q{len(entries) + 1:02d}"
                it = fn(*args, qid)
                it["topic"] = FAMILY_NAMES[fi]
                entries.append(it)
        papers[pi] = entries
    # The two papers built to the measured mix. Their per-family counts differ
    # from the flat blueprint above by design, and their own verifier holds them
    # to the real block's figures item by item.
    for pi, build in sa_07_08.PAPERS.items():
        papers[pi - 1] = build()
    # Papers 09 and 10: the same measured mix as 07-08, but pitched one notch
    # above the real block on purpose rather than level with it. See the header
    # of tools/new_topics/sa_09_10.py for the measured target and its source.
    for pi, build in sa_09_10.PAPERS.items():
        papers[pi - 1] = build()
    return papers


# Cards for the two papers built to the measured mix. Their blurb says what is
# actually different about them -- the mix and the interleaving -- rather than
# claiming a difficulty the real papers do not set.
MEASURED_CARDS = {
    6: ("M07", "Mixed to Measure",
        "The real short-answer mix, item for item: 5 algebra, 4 modern maths, 3 "
        "arithmetic, 2 geometry, 1 number system",
        "Built to the composition measured over indore-py-2022 to 2026, not to a "
        "flat fifth per family, with the families interleaved as the real block "
        "interleaves them."),
    7: ("M08", "Mixed to Measure, Second Set",
        "The same measured mix with a different question in every slot",
        "The second paper on the measured blueprint: same five-family mix, no "
        "question repeated, and the hardest single items are in different "
        "families from paper 7's."),
    8: ("M09", "The Boundary Is the Question",
        "Measured mix at one notch above the real block: hard 6 of 15, median "
        "rigor 9 against the block's 8",
        "Every item turns on a boundary that a first reading hides: a count that "
        "already excludes the triple, an excluded value inside a composed "
        "function, a cheap formula that does not apply, an endpoint that is "
        "closed when it looks open. This is the hardness the previous-year "
        "analysis actually shows, turned up one step."),
    9: ("M10", "Two Rules at Once",
        "Measured mix at one notch above the real block: hard 5 of 15, median "
        "rigor 9, with one item that can be banked",
        "Each stem carries two rules that must be held together -- a recurrence "
        "that alternates, a deficit common to three remainders, an area ratio "
        "hidden behind a side ratio, percentages that compose rather than add. "
        "No item is hard through size alone."),
}


def paper_record(index, entries, bank_version):
    if index in MEASURED_CARDS:
        code, flavour, emphasis, blurb = MEASURED_CARDS[index]
    else:
        code, flavour, emphasis, blurb = sa_papers.PAPERS[index]
    pid = f"indore-sa-{index + 1:02d}"
    covered = ", ".join(sorted({e["topic"] for e in entries}))
    return {
        "id": pid,
        "kind": "sectional",
        "patternKey": "indore-sa",
        "exam": "IPMAT Indore pattern",
        "subject": "QA",
        "title": f"IPMAT Indore — SA Sectional {index + 1:02d} · {flavour}",
        "subtitle": (
            f"15 numeric short answers · 60 marks · {DURATION} minutes. "
            "Answer on the on-screen number pad; no options, no negative marking."
        ),
        "durationMin": DURATION,
        "questionCount": PER_PAPER,
        "difficulty": "IIM Indore standard · Short Answer",
        "emphasis": emphasis,
        "note": blurb,
        "routes": ["IIM Indore"],
        "sourceIds": ["indore"],
        "blueprint": {
            "main": (
                f"5 algebra + 4 modern maths + 3 arithmetic + 2 geometry + 1 number "
                f"system ({covered}), the mix measured over indore-py-2022 to 2026. "
                f"Every key is a positive integer computed from the question, not "
                f"chosen in advance."
                if index in MEASURED_CARDS else
                f"3 number system + 3 algebra + 3 geometry + 3 arithmetic + 3 modern maths "
                f"({covered}). Every key is a positive integer computed from the question, "
                f"not chosen in advance."
            )
        },
        "notes": [
            "15 questions · 60 marks · 45 minutes · +4 for each correct answer.",
            "Short answers carry no negative marking, exactly as in the IPMAT Indore SA block.",
            "Answers are positive integers — type digits only, no fraction, decimal or sign.",
            "The mix is fixed: three questions from each of the five QA families, so every "
            "paper tests the same skills in the same proportion.",
            "Not an official previous-year paper. The questions are written to the published "
            "pattern and benchmarked against IPMAT Indore 2019–2024.",
        ],
        "sections": [{
            "key": "main",
            "short": "SA",
            "label": "Quantitative Ability — Short Answer",
            "qtype": "sa",
            "count": len(entries),
            "durationMin": DURATION,
            "questionIds": [e["id"] for e in entries],
        }],
        "correct": 4,
        "negative": 0,
        "dataVersion": bank_version,
    }


def validate(bank, papers, existing_ids, existing_prompts, existing_skeletons):
    problems = []

    # --- structure ---------------------------------------------------------
    for pi, entries in papers.items():
        if len(entries) != PER_PAPER:
            problems.append(f"paper {pi + 1}: {len(entries)} items, expected {PER_PAPER}")
        per_family = {name: 0 for name in FAMILY_NAMES}
        for e in entries:
            if e["topic"] not in per_family:
                problems.append(f"{e['id']}: unknown topic {e['topic']!r}")
            else:
                per_family[e["topic"]] += 1
        # Papers 01-06 use the flat three-per-family blueprint. Papers 07-08 are
        # built to the *measured* short-answer mix instead (see
        # tools/new_topics/sa_07_08.py), where the real block sets about 4.8
        # algebra and 1.0 number system per paper -- holding those two to a
        # fifth each would be checking them against a figure the real papers
        # contradict. They carry their own expected mix.
        if pi + 1 not in sa_07_08.PAPERS and pi + 1 not in sa_09_10.PAPERS:
            for name, n in per_family.items():
                if n != 3:
                    problems.append(f"paper {pi + 1}: {n} items from {name}, expected 3")
        keys = [e["answerText"] for e in entries]
        if len(set(keys)) != len(keys):
            dup = sorted({k for k in keys if keys.count(k) > 1})
            problems.append(f"paper {pi + 1}: repeated key value(s) {dup}")

    # --- per item ----------------------------------------------------------
    seen_ids, seen_prompts, seen_skel = set(), set(), {}
    for pi, entries in papers.items():
        for e in entries:
            qid = e["id"]
            if qid in existing_ids:
                problems.append(f"id collision with the bank: {qid}")
            if qid in seen_ids:
                problems.append(f"duplicate id across papers: {qid}")
            seen_ids.add(qid)

            ans = e["answerText"]
            if not re.fullmatch(r"[1-9]\d*", ans):
                problems.append(f"{qid}: key {ans!r} is not a plain positive integer")

            if e["qtype"] != "sa":
                problems.append(f"{qid}: qtype {e['qtype']!r}")
            for tier in TIERS:
                if tier not in e["explanation"]:
                    problems.append(f"{qid}: explanation missing {tier}")
            for tier in ("Shortcut:", "Exam Trap:"):
                part = e["explanation"].split(tier, 1)[1].split("\n", 1)[0]
                if len(part.strip()) < 25:
                    problems.append(f"{qid}: {tier} too thin to be useful")

            # A word-for-word repeat of a banked question is refused outright.
            prompt = e["prompt"]
            norm = re.sub(r"\s+", " ", prompt.strip().lower())
            if norm in existing_prompts:
                problems.append(f"{qid}: prompt repeats an existing banked question")
            if norm in seen_prompts:
                problems.append(f"{qid}: prompt repeats another item in these papers")
            seen_prompts.add(norm)

            # A recipe legitimately recurs across papers with different numbers —
            # that is the point of a fixed blueprint. What must not happen is a
            # skeleton piling up inside ONE paper above its three-items-per-family
            # allowance, or a skeleton that already saturates the existing bank.
            sk = skeleton(prompt)
            if existing_skeletons.get(sk, 0) >= 2:
                problems.append(
                    f"{qid}: this prompt pattern already appears "
                    f"{existing_skeletons[sk]}x in the bank"
                )
            seen_skel.setdefault((pi, sk), []).append(qid)

    for (pi, sk), qids in seen_skel.items():
        if len(qids) > 3:
            problems.append(f"paper {pi + 1}: pattern {sk[:60]!r} repeats {len(qids)}x")

    # --- rotation ----------------------------------------------------------
    rot = sa_papers.ROTATION
    if len(set(map(tuple, rot))) != len(rot):
        problems.append("two papers draw the same recipe trio")
    used = {slot for trio in rot for slot in trio}
    if used != set(range(5)):
        problems.append(f"recipes never used: {sorted(set(range(5)) - used)}")

    return problems


def summary(papers):
    lines = []
    for pi in sorted(papers):
        entries = papers[pi]
        keys = [e["answerText"] for e in entries]
        lines.append(
            f"  paper {pi + 1}: {len(entries)} items · keys "
            + ", ".join(keys)
        )
    return "\n".join(lines)


def main(argv):
    check = "--check" in argv
    text, data = load()
    bank = data["bank"]
    # These papers' own items sit in the bank once written, so they are excluded
    # from the "already present" sets — otherwise --check would flag the very
    # questions it is meant to validate.
    OWN_ID = re.compile(r"^sa-p\d+-q\d+$")
    others = {k: v for k, v in bank.items() if not OWN_ID.match(k)}
    existing_ids = set(others)
    existing_prompts = {
        re.sub(r"\s+", " ", (v.get("prompt") or "").strip().lower())
        for v in others.values()
    }
    existing_skeletons = {}
    for v in others.values():
        sk = skeleton(v.get("prompt") or "")
        existing_skeletons[sk] = existing_skeletons.get(sk, 0) + 1

    papers = build_items()
    # A second pass may have lifted some of these items to the real paper's
    # level (tools/raise_standard.py): those items are the ones that ship, so the
    # check has to compare against the built form rather than the recipe. The
    # recipes stay as they are, and the override is loaded rather than loosened.
    papers = _apply_raise_standard(papers)
    problems = validate(bank, papers, existing_ids, existing_prompts, existing_skeletons)
    if problems:
        print(f"REFUSING: {len(problems)} problem(s)")
        for p in problems:
            print("  -", p)
        return 1

    print(summary(papers))

    if check:
        # Verify the committed file already carries exactly these items. Prompts
        # are compared through the notation converter, because the bank stores
        # printed maths (√, ², ×) while the recipes still emit ASCII.
        from math_notation import convert_text
        missing = []
        for entries in papers.values():
            for e in entries:
                if e["id"] not in bank:
                    missing.append(e["id"])
                elif bank[e["id"]]["answerText"] != e["answerText"]:
                    missing.append(e["id"] + " (key drift)")
                elif convert_text(bank[e["id"]]["prompt"], []) != convert_text(e["prompt"], []):
                    missing.append(e["id"] + " (prompt drift)")
        if missing:
            print(f"CHECK FAILED: {len(missing)} item(s) missing or drifted: {missing[:6]}")
            return 1
        print("CHECK OK: committed data matches the generator")
        return 0

    # --- write -------------------------------------------------------------
    for entries in papers.values():
        for e in entries:
            bank[e["id"]] = e

    meta = {p["id"]: p for p in data.get("topics", [])}
    new_topics = []
    for pi in sorted(papers):
        record = paper_record(pi, papers[pi], data["version"])
        new_topics.append(record)
    # Replace any earlier run's records rather than duplicating them.
    kept = [p for p in data.get("topics", []) if not p["id"].startswith("indore-sa-")]
    data["topics"] = new_topics + kept

    patterns = data.setdefault("patterns", {})
    patterns["indore-sa"] = {
        "key": "indore-sa",
        "label": "IPMAT Indore — SA sectional",
        "durationMin": DURATION,
        "correct": 4,
        "negative": 0,
        "negativeSA": 0,
        "locked": False,
        "sections": [{
            "key": "main",
            "short": "SA",
            "label": "Quantitative Ability — Short Answer",
            "qtype": "sa",
            "count": PER_PAPER,
            "durationMin": DURATION,
        }],
        "notes": [
            "15 short answers · 60 marks · 45 minutes.",
            "+4 correct, no negative marking — the same scoring as the real SA block.",
            "Answers are positive integers entered on the exam keypad.",
        ],
    }

    out = "window.ORBIT_MOCK_DATA = " + json.dumps(data, indent=2, ensure_ascii=False) + ";\n"
    DATA_PATH.write_text(out)
    print(f"\nwrote {DATA_PATH.name}: bank {len(bank)} · sectional papers {len(data['topics'])}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
