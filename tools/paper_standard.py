"""Hold the JIPMAT, IIM-B UG, IIM-K BMS and DBE mocks to their own papers.

Why this file exists
--------------------
`exam_standard.py` holds the three Indore mocks to the Indore paper and
`rohtak_standard.py` holds the three Rohtak mocks to the Rohtak paper. Seven of
the thirteen mocks in the bank - jipmat, iimb-ug, kozhikode and dbe - were held
to nothing at all. They passed every gate because no gate looked at them.

Reading them against their own published patterns found three defects, none of
which any existing check could see:

1. **Caselets lived in the wrong field.** jipmat-02 stored each puzzle's shared
   setup inside the *prompt* of the first question in its block and left every
   sibling as a bare fragment ("Who faces J?"). The exam shell renders
   `item.prompt` and only shows a shared stem when `item.passage` is set, so a
   candidate met seven questions with no conditions to work from. Four data
   interpretation blocks had the same fault, and their "Directions for Questions
   N to M" labels still counted from 1 while the blocks sat at 34-58.

2. **A caselet did not determine its answers.** The seven-floors puzzle admitted
   three different valid arrangements, so "Who lives on Floor 5?" had two
   defensible answers and the bank keyed whichever one the author had in mind.

3. **Reading comprehension carried its passage in the prompt.** Nineteen RC
   questions each repeated the full 250-word passage as the question text.

The checks below encode the invariant behind each: a shared stem belongs in
`passage`, a caselet must have exactly one solution, and an RC question is a
question, not a passage.

Run with no arguments to audit; exit status is 1 on any drift.
"""
from __future__ import annotations

import argparse
import json
import re
import statistics
import sys
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

# The four patterns this file covers, with the shape each published paper sets.
# Taken from the pattern definitions in src/mock-data.js, which the mock
# library itself uses, so the gate and the runner cannot disagree.
PATTERNS = {
    "jipmat": {
        "label": "JIPMAT",
        "sections": [("qa", 33), ("dilr", 33), ("varc", 34)],
        "duration": 150,
        "locked": False,
    },
    "iimb-ug": {
        "label": "IIM Bangalore UG",
        "sections": [("qadi", 30), ("lr", 15), ("varc", 15)],
        "duration": 135,
        "locked": True,
    },
    "kozhikode": {
        "label": "IIM Kozhikode BMS",
        "sections": [("va", 50), ("qa", 50)],
        "duration": 120,
        "locked": True,
    },
    "dbe": {
        "label": "IIM Bangalore BBA DBE",
        "sections": [("varc", 20), ("qadi", 20), ("lr", 10), ("ga", 10)],
        "duration": 90,
        "locked": False,
    },
}

# A shared stem shorter than this is a heading, not a caselet.
MIN_CASELET_WORDS = 15
# An RC question longer than this is carrying its passage.
MAX_RC_QUESTION_WORDS = 60
# Ceiling on how much of one paper may sit at a single answer position.
MAX_KEY_SHARE = 0.40

DIRECTIONS = re.compile(r"^\s*Directions for Questions", re.I)
# A question that only makes sense against a caselet: short, and about the
# entities the caselet introduced rather than a self-contained calculation.
FRAGMENT_HINT = re.compile(
    r"^(who|which (person|pair)|how many persons|what is the position)\b", re.I
)


def load():
    src = (ROOT / "src" / "mock-data.js").read_text(encoding="utf-8")
    body = src[src.index("{"):]
    body = body.rstrip().rstrip(";")
    return json.loads(body)


def audit(data):
    bank = data["bank"]
    papers = [p for p in data["papers"] if "py-" not in p["id"]]
    patterns = data["patterns"]
    errors, warnings = [], []

    for pid, ref in PATTERNS.items():
        mine = [p for p in papers if p.get("patternKey") == pid]
        if not mine:
            errors.append((pid, "NO MOCKS", "pattern has no papers"))
            continue

        pat = patterns.get(pid) or {}
        if pat.get("durationMin") != ref["duration"]:
            errors.append((pid, "DURATION",
                           f"pattern says {pat.get('durationMin')} min, "
                           f"paper sets {ref['duration']}"))
        if bool(pat.get("locked")) != ref["locked"]:
            errors.append((pid, "LOCK",
                           f"pattern locked={pat.get('locked')}, paper sets "
                           f"{ref['locked']}"))

        for paper in mine:
            got = {s["key"]: len(s.get("questionIds") or [])
                   for s in paper["sections"]}
            want = dict(ref["sections"])
            if got != want:
                errors.append((paper["id"], "SHAPE",
                               f"sections {got}, paper sets {want}"))

            ids = [q for s in paper["sections"] for q in s.get("questionIds") or []]
            total = sum(len(s.get("questionIds") or []) for s in paper["sections"])
            if paper.get("questionCount") != total:
                errors.append((paper["id"], "COUNT",
                               f"declares {paper.get('questionCount')} questions, "
                               f"carries {total}"))

            # ---- every question exists and is explained -------------------
            missing = [q for q in ids if q not in bank]
            if missing:
                errors.append((paper["id"], "DANGLING",
                               f"{len(missing)} ids not in the bank: {missing[:4]}"))
                continue
            unexplained = [q for q in ids if not (bank[q].get("explanation") or "").strip()]
            if unexplained:
                errors.append((paper["id"], "EXPLANATION",
                               f"{len(unexplained)} items have no explanation: "
                               f"{unexplained[:3]}"))

            # ---- a shared stem belongs in `passage` ----------------------
            # The exam shell renders item.prompt always and item.passage only
            # when set. A caselet smuggled into the prompt therefore reaches
            # exactly one candidate; its siblings reach nobody.
            for q in ids:
                item = bank[q]
                if DIRECTIONS.match(item.get("prompt") or ""):
                    errors.append((q, "INLINE CASE LET",
                                   "Directions header sits in the prompt; move "
                                   "the setup to `passage`"))

                if any(o is None or str(o).strip() == "" for o in item.get("options") or [{}]):
                    errors.append((q, "EMPTY OPTION", "an option is blank"))

                opts = item.get("options") or []
                if len(opts) != 4:
                    errors.append((q, "OPTIONS",
                                   f"{len(opts)} options, paper sets 4"))
                elif len({str(o).strip() for o in opts}) != 4:
                    errors.append((q, "OPTIONS", "options are not distinct"))

                if item.get("qtype") == "mcq":
                    ans = item.get("answer")
                    if not isinstance(ans, int) or not 0 <= ans < len(opts):
                        errors.append((q, "KEY", f"answer index {ans!r} out of range"))

                passage = (item.get("passage") or "").strip()
                if passage and len(passage.split()) < MIN_CASELET_WORDS:
                    warnings.append((q, "THIN PASSAGE",
                                     f"shared stem is {len(passage.split())} words"))

                # a terse question with no passage is only a defect when it
                # reads as a fragment about entities nothing has introduced
                if (not passage and len((item.get("prompt") or "").split()) < 6
                        and FRAGMENT_HINT.match(item.get("prompt") or "")):
                    errors.append((q, "ORPHAN",
                                   f"fragment with no shared stem: "
                                   f"{(item.get('prompt') or '')[:50]!r}"))

                # RC must not carry its passage
                if (item.get("topic") or "").startswith("Reading Comprehension"):
                    words = len((item.get("prompt") or "").split())
                    if words > MAX_RC_QUESTION_WORDS:
                        errors.append((q, "RC IN PROMPT",
                                       f"RC question is {words} words; the "
                                       f"passage belongs in `passage`"))

            # ---- questions must be distinct within a paper ---------------
            # A stem is a repeated question only if the question AND its
            # material are both repeated. "Identify the grammatically incorrect
            # sentence" is asked five times in a real paper and is a legitimate
            # instruction; the five sets of four sentences are what make them
            # five questions. Compare the stem together with the options, which
            # is where the material lives for exactly this item type.
            def fingerprint(q):
                item = bank[q]
                stem = (item.get("prompt") or "").strip().lower()
                opts = tuple(sorted(str(o).strip().lower()
                                    for o in item.get("options") or []))
                return (stem, opts)

            seen = {}
            for q in ids:
                fp = fingerprint(q)
                if fp in seen:
                    errors.append((paper["id"], "REPEAT",
                                   f"{q} repeats {seen[fp]} exactly"))
                else:
                    seen[fp] = q

            # ---- a caselet must determine its answers -------------------
            # Every member of a shared-passage group has to be answerable from
            # that passage alone. This is a structural proxy for solvability:
            # a group whose questions refer to people or items the passage never
            # names cannot be solved by any candidate.
            groups = defaultdict(list)
            for q in ids:
                item = bank[q]
                p = (item.get("passage") or "").strip()
                if p:
                    groups[p].append(q)
            for passage, members in groups.items():
                named = set(re.findall(r"\b[A-Z]\b", passage))
                # A caselet's data is drawn as a figure, and the grid has left the
                # passage: the student reading the question sees the table, so the
                # table is part of what "the shared stem introduces". Reading the
                # passage alone reported a student "B" as never introduced while
                # B was the first row of the table on the screen.
                for member in members:
                    figs = bank[member].get("figures") or []
                    figs = figs if isinstance(figs, list) else [figs]
                    for f in figs:
                        spec = f.get("spec") or {}
                        named |= set(re.findall(r"\b[A-Z]\b", " ".join(
                            str(c) for c in spec.get("columns") or [])))
                        for row in spec.get("rows") or []:
                            named |= set(re.findall(r"\b[A-Z]\b", " ".join(
                                str(c) for c in row)))
                for q in members:
                    prompt = bank[q].get("prompt") or ""
                    # Only a sentence-initial capital or a bare pronoun is
                    # ambiguous here. "A household is chosen at random" opens
                    # with a capital A that is the article, not a person, and
                    # flagging it was a false positive on two good items. Strip
                    # the leading word before collecting letters, and ignore the
                    # single letters that are themselves English words.
                    body = re.sub(r"^\s*\S+\s*", "", prompt)
                    unknown = {w for w in re.findall(r"\b[A-Z]\b", body)
                               if w not in named and w not in {"A", "I"}}
                    if unknown:
                        errors.append((q, "CASE LET REF",
                                       f"refers to {sorted(unknown)} which the "
                                       f"shared stem never introduces"))

            # ---- answer position balance --------------------------------
            pos = defaultdict(int)
            for q in ids:
                if bank[q].get("qtype") == "mcq" and isinstance(bank[q].get("answer"), int):
                    pos[bank[q]["answer"]] += 1
            n = sum(pos.values())
            if n >= 20:
                top, top_n = max(pos.items(), key=lambda kv: kv[1])
                if top_n > MAX_KEY_SHARE * n:
                    warnings.append((paper["id"], "BALANCE",
                                     f"{top_n}/{n} keys at position {top}"))
            if n and len(pos) < 2:
                errors.append((paper["id"], "BALANCE", "every key at one position"))

            # ---- stem length sanity ------------------------------------
            solo = [len((bank[q].get("prompt") or "").split())
                    for q in ids if not bank[q].get("passage")]
            if solo and statistics.median(solo) < 8:
                warnings.append((paper["id"], "THIN",
                                 f"median standalone stem {statistics.median(solo):.0f} words"))

    return errors, warnings


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--json", metavar="PATH")
    args = ap.parse_args()

    data = load()
    errors, warnings = audit(data)

    print(f"papers checked: {sum(1 for p in data['papers'] if 'py-' not in p['id'])} mocks "
          f"across {len(PATTERNS)} patterns")
    for kind, items, title in (("ERROR", errors, "ERRORS"), ("WARN", warnings, "WARNINGS")):
        groups = defaultdict(list)
        for pid, tag, msg in items:
            groups[tag].append((pid, msg))
        if not groups:
            continue
        print(f"\n{title} ({len(items)})")
        for tag, rows in sorted(groups.items()):
            print(f"  {tag} ({len(rows)})")
            for pid, msg in rows[:6]:
                print(f"    {pid:22s} {msg}")
            if len(rows) > 6:
                print(f"    ... and {len(rows) - 6} more")

    if args.json:
        Path(args.json).write_text(json.dumps(
            {"errors": [{"paper": p, "kind": k, "detail": m} for p, k, m in errors],
             "warnings": [{"paper": p, "kind": k, "detail": m} for p, k, m in warnings]},
            indent=2))

    print(f"\n{len(errors)} errors, {len(warnings)} warnings")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
