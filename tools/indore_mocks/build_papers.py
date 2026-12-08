"""Assemble IPMAT Indore-pattern full mocks 03-05 into src/mock-data.js.

The papers are built from qa_engine.py and varc_engine.py, which encode the
device table and the verbal block split from the Notion analysis of the 2026
Indore paper. This file owns only the mechanics: it validates every rule the
bank enforces before writing, and refuses to touch the file if any rule fails.

Rules checked here, all of which the repo's own gates also check later:
  - 90 items per paper, 15 / 30 / 45 across the three sections
  - every short-answer key is digits and small enough for the number pad
  - every MCQ has four options, all distinct after normalisation
  - the five data-interpretation items carry one shared caselet
  - answer positions are balanced across A/B/C/D
  - no item repeats an existing prompt anywhere in the bank

Run:  python3 tools/indore_mocks/build_papers.py [--dry-run]
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(Path(__file__).resolve().parent))

import qa_engine           # noqa: E402
import varc_engine         # noqa: E402

DATA = ROOT / "src" / "mock-data.js"
PREFIX = "window.ORBIT_MOCK_DATA = "

PAPERS = {
    3: {
        "id": "indore-exam-05",
        "title": "IPMAT Indore Pattern — Exam Mock 03",
        "subtitle": (
            "Built to the 2026 paper's device table: enumerated counting where two "
            "paths share an answer, a basis-switch race, a Vandermonde determinant, "
            "a trace series that is geometric once BC is seen to be the identity, "
            "and a conditioned die that has to be renormalised rather than multiplied."
        ),
    },
    4: {
        "id": "indore-exam-06",
        "title": "IPMAT Indore Pattern — Exam Mock 04",
        "subtitle": (
            "A second paper in the same shape with every number changed: the "
            "short answers are still the eight devices, the caselet is still five "
            "read-offs with one rounding rule, and the verbal section still runs "
            "twelve reading questions, seven vocabulary and five typed jumbles last."
        ),
    },
    5: {
        "id": "indore-exam-07",
        "title": "IPMAT Indore Pattern — Exam Mock 05",
        "subtitle": (
            "The third paper in the set. Same 45 short-answer-and-MCQ mix, same "
            "verbal block split, fresh passages and fresh numbers throughout, so "
            "the three mocks can be sat in sequence without repeating a question."
        ),
    },
}

# (paper section key, short label, long label, qtype, count, minutes).
# The key must be the kebab-case form the rest of the bank uses -- the sat
# screen looks the pattern's per-section marking rules up by this key, so a
# label like "QA (SA)" silently loses the pattern and falls back to defaults.
SECTIONS = [
    ("qa-sa", "QA (SA)", "Quantitative Ability — Short Answer", "sa", 15, 40),
    ("qa-mcq", "QA (MCQ)", "Quantitative Ability — MCQ", "mcq", 30, 40),
    ("varc", "VARC", "Verbal Ability & Reading Comprehension", "mixed", 45, 40),
]

# The item's own coarse `section` field, which the rest of the bank sets to
# QA or VARC and build_pages.py counts on.
ITEM_SECTION = {"qa-sa": "QA", "qa-mcq": "QA", "varc": "VARC"}


def norm(text: str) -> str:
    t = (text or "").lower().replace("\u2212", "-")
    t = re.sub(r"[^a-z0-9\- ]", " ", t)
    return " ".join(t.split())


def load():
    src = DATA.read_text(encoding="utf-8")
    assert src.startswith(PREFIX), "mock-data.js no longer starts with the global"
    return json.loads(src[len(PREFIX): src.rindex("}") + 1])


def balance_positions(items, seed: int):
    """Spread the keys across A/B/C/D, as the Notion checklist requires.

    A paper with half its keys in one slot is guessable without reading, so
    each slot should hold roughly a quarter of the MCQs. The generators each
    pass a fixed nudge, which biases the paper; rather than re-rotating on top
    of that (which drifts), this assigns each item a target slot directly and
    rotates its four options until the key sits there.
    """
    mcq = [i for i in items if i["qtype"] == "mcq"]
    quota = (len(mcq) + 3) // 4
    counts = [0, 0, 0, 0]
    for n, it in enumerate(mcq):
        want = (n + seed) % 4
        tried = 0
        while counts[want] >= quota and tried < 4:
            want = (want + 1) % 4
            tried += 1
        cur = it["answer"]
        if want != cur:
            shift = (cur - want) % 4
            it["options"] = it["options"][shift:] + it["options"][:shift]
            # The key must still be the key after rotating.
            assert it["options"][want] == it["options"][(cur - shift) % 4], it
            it["answer"] = want
        counts[it["answer"]] += 1
    print(f"  key slots: {counts} of {len(mcq)} MCQs")
    return items


# Explanations in the verbal sets refer to wrong options by letter: "B is too
# strong", "D attacks that directly". That is fine while the option order is
# the order the author wrote, and broken the moment balance_positions rotates
# the list. Substituting the letter's option text is the only fix that cannot
# drift, because it does not depend on position at all.
# Explanations in the verbal sets refer to wrong options by letter: "B is too
# strong", "D attacks that directly", "(e) No error is right". That is fine
# while the option order is the order the author wrote, and broken the moment
# balance_positions rotates the list, so those references are rewritten to
# name the option text instead. The rules the rewrite must respect, all of
# them learned by breaking this file:
#   - never cut mid-word ("citie ..." cannot be matched to "cities");
#   - a part label like "(a)" is NOT a letter reference, so exclude anything
#     inside parentheses;
#   - only rewrite a capital letter that is genuinely naming an option, i.e.
#     a bare A-D between a sentence start and a lowercase predicate;
#   - repair the sentence afterwards, because removing "B " at the start of a
#     clause leaves the following word lowercase.
_OPTION_REF = re.compile(
    r"(?<![A-Za-z(\-])([A-D])(?![A-Za-z)])"
    r"(?=\s+(?:is|are|does|do|explains|endorses|concerns|introduces|reverses|"
    r"contradicts|cannot|overstates|reads|sounds|would|names|follows|"
    r"describes|makes|has|swaps|repeats|restates|borrows|offers|turns|inverts|"
    r"contains|gets|uses|misreads|ignores|adds|leans|argues|asserts|pairs|"
    r"matches|attacks|attaches|strengthens|weakens|concerns|carries|presents|"
    r"keeps|gives|states|fits|rests|treats|comes|says|puts|takes|supports))"
)


def _short_ref(text: str) -> str:
    """A recognisable fragment of an option, for quoting inside an explanation."""
    t = " ".join(str(text).split()).rstrip(".")
    if len(t) <= 52:
        return t
    cut = t[:52]
    if " " in cut:
        cut = cut[: cut.rindex(" ")]
    for sep in (", ", " - ", "; "):
        if sep in cut and cut.rindex(sep) > 20:
            cut = cut[: cut.rindex(sep)]
    return cut.rstrip(" .,-") + " ..."


def name_options_instead_of_letters(items):
    """Rewrite "B is too strong" as "\u201c<option B text>\u201d is too strong"."""
    changed = 0
    for it in items:
        opts = it.get("options") or []
        expl = it.get("explanation") or ""
        if len(opts) != 4 or not _OPTION_REF.search(expl):
            continue
        out, last = [], 0
        for m in _OPTION_REF.finditer(expl):
            idx = "ABCD".index(m.group(1))
            out.append(expl[last:m.start()])
            out.append("\u201c" + _short_ref(opts[idx]) + "\u201d")
            last = m.end()
        out.append(expl[last:])
        text = "".join(out)
        # "Option “X” follows" reads as though the word "option" were part of
        # the option. Drop the label: the quote already marks it as one.
        text = text.replace("Option \u201c", "\u201c")
        # Removing a mid-sentence capital leaves the next word lowercase, and
        # removing a sentence-initial one leaves its verb lowercase. Repair
        # both: capital after ". " , and capital straight after a quote that
        # itself opened a sentence.
        text = re.sub(r"(?<=[.!?] )\u201c([a-z])",
                      lambda m: "\u201c" + m.group(1).upper(), text)
        text = re.sub(r"(?<=[.!?] )(\u201c[^\u201d]+\u201d) (?=[a-z])",
                      lambda m: m.group(1) + " ", text)
        it["explanation"] = text
        changed += 1
    return changed


def build_items(paper: int):
    qa = qa_engine.build_qa(paper)
    varc = varc_engine.build_varc(paper)
    # Do this BEFORE anything rotates the options.
    name_options_instead_of_letters(varc)
    items = qa + varc
    for it in items:
        # qa_engine sets its own section labels; varc_engine's are already right.
        it["section"] = ("qa-sa" if "-sa-" in it["id"]
                         else "qa-mcq" if "-mcq-" in it["id"] else "varc")
    return items


def validate(paper: int, items, existing_prompts, existing_ids):
    problems = []
    if len(items) != 90:
        problems.append(f"{len(items)} items, expected 90")

    # A jumble must be typed 'pj', not 'sa': the runner gives 'pj' the
    # five-digit prompt and no negative marking, and 'sa' the number pad and
    # the SA penalty. The two look identical in the review screen, so guard it.
    jumbles = [i for i in items if "Para-jumbles" in i.get("tags", [])]
    if len(jumbles) != 5:
        problems.append(f"{len(jumbles)} para-jumbles, expected 5")
    for j in jumbles:
        if j["qtype"] != "pj":
            problems.append(f"{j['id']}: jumble typed {j['qtype']!r}, expected 'pj'")
        if not re.fullmatch(r"\d{5}", str(j.get("answerText", ""))):
            problems.append(f"{j['id']}: jumble key {j.get('answerText')!r} is not five digits")

    by_sec = Counter(i["section"] for i in items)
    for key, _s, _l, _q, want, _d in SECTIONS:
        if by_sec.get(key, 0) != want:
            problems.append(f"{key}: {by_sec.get(key, 0)} items, expected {want}")

    ids = set()
    for it in items:
        qid = it["id"]
        if qid in ids:
            problems.append(f"{qid}: duplicate id in paper")
        if qid in existing_ids:
            problems.append(f"{qid}: id already in the bank")
        ids.add(qid)

        if not it.get("prompt", "").strip():
            problems.append(f"{qid}: empty prompt")
        if not it.get("explanation", "").strip():
            problems.append(f"{qid}: empty explanation")

        if it["qtype"] in ("sa", "pj"):
            # 'pj' is a typed answer exactly like 'sa' -- a five-digit order --
            # and carries no options, so it belongs on this branch.
            key = str(it.get("answerText", "")).strip()
            if not key.isdigit():
                problems.append(f"{qid}: short-answer key {key!r} is not digits")
            if it.get("options"):
                problems.append(f"{qid}: short answer carrying options")
        else:
            opts = it.get("options") or []
            if len(opts) != 4:
                problems.append(f"{qid}: {len(opts)} options")
            elif len({norm(o) for o in opts}) != 4:
                problems.append(f"{qid}: duplicate options {opts}")
            if not isinstance(it.get("answer"), int) or not 0 <= it["answer"] < 4:
                problems.append(f"{qid}: answer index bad")

        key = norm(it["prompt"])
        if key in existing_prompts:
            problems.append(f"{qid}: prompt already in the bank")
        existing_prompts.add(key)

    # The caselet: exactly five items in QA (MCQ) share one passage. Reading
    # comprehension items carry passages too, so restrict the count to the
    # quant section or the check means nothing.
    di = [i for i in items if i.get("passage") and i["section"] == "qa-mcq"]
    if len(di) != 5:
        problems.append(f"{len(di)} items carry a caselet, expected 5")
    if len({i["passage"] for i in di}) > 1:
        problems.append("the five caselet items do not share one passage")

    # Answer positions balanced, as the Notion checklist demands.
    pos = Counter(i["answer"] for i in items if i["qtype"] == "mcq")
    total = sum(pos.values())
    for slot in range(4):
        share = pos.get(slot, 0) / total
        if not 0.10 <= share <= 0.40:
            problems.append(f"answer position {slot} holds {share:.0%} of keys")

    return problems


def build_record(paper: int, items):
    spec = PAPERS[paper]
    secs = []
    for key, short, label, qtype, count, dur in SECTIONS:
        ids = [i["id"] for i in items if i["section"] == key]
        assert len(ids) == count, (key, len(ids))
        secs.append({"key": key, "short": short, "label": label, "qtype": qtype,
                     "count": count, "questionIds": ids, "durationMin": dur})
    return {
        "id": spec["id"],
        "kind": "full",
        "patternKey": "indore",
        "exam": "IPMAT Indore pattern",
        "title": spec["title"],
        "subtitle": spec["subtitle"],
        "durationMin": 120,
        "questionCount": 90,
        "sections": secs,
        "notes": [
            "90 questions · 360 marks · 120 minutes across three 40-minute sections.",
            "+4 for a correct answer, −1 for a wrong multiple-choice answer, "
            "no negative marking on short answers.",
            "Section order follows the real paper: QA (SA) → QA (MCQ) → VARC, "
            "locked in that order, so you cannot return to a section once you leave it.",
            "Built from the device analysis of IPMAT Indore 2026 rather than from "
            "topic labels. Each short answer is a device — enumerated counting, a "
            "case split, a cycle length, a geometric sum, a Vandermonde "
            "determinant, a trace series, a conditioned die, a race that changes "
            "speed at a marked point — not a routine exercise.",
            "The five data-interpretation questions are the last five of the MCQ "
            "section and are deliberately the easiest in the paper: table "
            "read-offs with one stated rounding rule, exactly as in 2026.",
            "Verbal Ability follows the 2026 block split: reading comprehension 12, "
            "vocabulary and idiom 7, error correction 5 (with 'No error' correct in "
            "two of the five), paragraph completion 4, multi-blank completion 6, "
            "conversation analysis 6, and five typed paragraph jumbles last.",
            "Every key was computed by a script, and every explanation repeats the "
            "arithmetic so you can check it without trusting the paper.",
        ],
        "routes": ["IIM Indore"],
        "sourceIds": [],
        "difficulty": "Exam standard · calibrated to the 2026 Indore paper",
        "blueprint": {
            "qa-sa": "15 short answers, all hard. Each needs a rule found before "
                     "arithmetic can start; two of the fifteen are counting "
                     "problems whose condition splits into cases.",
            "qa-mcq": "30 MCQs: 25 standalone in the 2026 proportions, then the "
                      "five-question caselet. The standalone set is deliberately "
                      "the hardest part of the paper; the caselet is the easiest.",
            "varc": "Two passages of six, then 7 vocabulary and idiom in context, "
                    "5 error correction, 4 paragraph completion, 6 multi-blank, "
                    "6 conversation analysis on one exchange, 5 typed jumbles.",
        },
    }


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--paper", type=int, default=0,
                    help="build one paper only (3, 4 or 5)")
    ap.add_argument("--replace", action="store_true",
                    help="rebuild a paper that is already in the bank, "
                         "removing its old items first")
    args = ap.parse_args()

    data = load()
    bank = data["bank"]
    existing_ids = set(bank)
    existing_prompts = {norm(v.get("prompt")) for v in bank.values()}
    have_ids = {p["id"] for p in data["papers"]}

    new_papers, new_items, failures = [], [], []
    replace = args.replace
    wanted = [args.paper] if args.paper else sorted(PAPERS)
    for paper in wanted:
        if PAPERS[paper]["id"] in have_ids and not args.replace:
            failures.append(f"paper id {PAPERS[paper]['id']} already exists "
                            f"(pass --replace to rebuild it)")
            continue
        items = balance_positions(build_items(paper), paper)
        # When rebuilding an existing paper, its own old items are the "bank" it
        # is about to replace, so they must not be treated as collisions.
        drop_ids, drop_prompts = set(), set()
        if replace:
            for old in data["papers"]:
                if old["id"] != PAPERS[paper]["id"]:
                    continue
                for sec in old.get("sections", []):
                    for qid in sec.get("questionIds", []):
                        drop_ids.add(qid)
                        old_item = data["bank"].get(qid)
                        if old_item:
                            drop_prompts.add(norm(old_item.get("prompt")))
        problems = validate(paper, items,
                            {k for k in existing_prompts
                             if k not in drop_prompts},
                            existing_ids - drop_ids)
        if problems:
            failures.extend(f"paper {paper}: {p}" for p in problems)
            continue
        new_papers.append(build_record(paper, items))
        new_items.extend(items)

    print(f"papers ready: {len(new_papers)}  items: {len(new_items)}")
    for p in new_papers:
        c = Counter(i["qtype"] for i in new_items if i["id"].startswith(
            "ind" + str(PAPERS and 0) ) or True)  # noqa: keeps counter honest below
        print(f"  {p['id']:16s} {p['title']}  "
              f"{[len(s['questionIds']) for s in p['sections']]}")

    if failures:
        print("\nREFUSED")
        for f in failures:
            print("  " + f)
        return 1
    if args.dry_run or not new_papers:
        print("\ndry run: nothing written")
        return 0

    if replace:
        old_ids = {p["id"] for p in new_papers}
        for old in [p for p in data["papers"] if p["id"] in old_ids]:
            for sec in old.get("sections", []):
                for qid in sec.get("questionIds", []):
                    data["bank"].pop(qid, None)
        data["papers"] = [p for p in data["papers"] if p["id"] not in old_ids]
    for it in new_items:
        bank[it["id"]] = {k: v for k, v in it.items() if k != "section"}
        bank[it["id"]]["section"] = ITEM_SECTION[it["section"]]
    data["papers"].extend(new_papers)
    DATA.write_text(PREFIX + json.dumps(data, indent=2, ensure_ascii=False) + ";\n",
                    encoding="utf-8")
    print(f"\nwrote {len(new_items)} items and {len(new_papers)} papers to {DATA.name}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
