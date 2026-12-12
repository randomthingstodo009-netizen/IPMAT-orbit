"""No question may point at a set-up it does not print.

The defect this exists for
--------------------------
Three short answers in each of Mocks 03, 04 and 05 opened with the words
"(Same set-up as Q2.)" and printed with no set-up above them. The paragraph was
built by `qa_games.setsset()` and then dropped on the floor, so a candidate was
shown a question that referred to something they had not been given. Worse, the
question it named was not the set-up at all: the slot the linked set occupies in
the short-answer row belongs to the percentages shape, so "Q2" was a shirt
discount.

Every gate in the repo passed. `indore_meta_gate` counts topics and checks the
five caselet items share a passage; `indore_stem_gate` checks stems for splits
and repeats; `audit_bank` checks options and keys. None of them asked the one
question a candidate asks first: can this be answered from what is on the page?

What counts as pointed-at
-------------------------
A stem that names another question -- "as Q2", "the previous question", "the
question above" -- must carry the same `passage` the set-up carries, or be part
of a numbered set whose stimulus is present. The honest fix is always the same:
print the set-up with every question that uses it.

Stems that say "the table above" or "the paragraph" and carry their own passage
are fine; so is the previous-year papers' habit of writing the paragraph inline
after a colon, because nothing is missing from the page. What is never fine is a
stem that says its set-up is elsewhere when there is no elsewhere.

Run:  python3 tools/mock_answerable.py
      python3 tools/mock_answerable.py --all   # every paper, not just authored mocks
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "src" / "mock-data.js"
PREFIX = "window.ORBIT_MOCK_DATA = "

# A stem that defers to something off-screen.
DEFERS = re.compile(
    r"\(\s*same\s+set[-\s]?up"
    r"|\bas\s+Q\s*\d+"
    r"|\bin\s+Q\s*\d+"
    r"|\bthe\s+previous\s+question\b"
    r"|\bthe\s+question\s+above\b"
    r"|\bsame\s+(?:data|set|information|table|chart)\s+as\b",
    re.IGNORECASE,
)

# A stem that gives its own stimulus inline: "... completes the paragraph: <text>"
# Nothing is missing from the page, so these are not dangling.
INLINE_STIMULUS = re.compile(
    r"(?:completes?|opens|following)\s+the\s+paragraph\s*:\s*\S",
    re.IGNORECASE,
)


def load():
    raw = DATA.read_text(encoding="utf-8")
    assert raw.startswith(PREFIX), "mock-data.js does not start with the payload prefix"
    return json.loads(raw[len(PREFIX):].rstrip()[:-1])


def authored(data):
    return [p for p in data["papers"]
            if p.get("patternKey") == "indore" and p.get("kind") == "full"
            and "py-" not in str(p.get("id"))]


def audit(data=None, every_paper=False):
    data = data or load()
    bank = data["bank"]
    papers = data["papers"] if every_paper else authored(data)
    problems = []
    for paper in papers:
        for sec in paper.get("sections", []):
            ids = sec.get("questionIds", [])
            for pos, qid in enumerate(ids, 1):
                item = bank.get(qid)
                if not item:
                    problems.append(f"{paper['id']}: {qid} is not in the bank")
                    continue
                prompt = item.get("prompt") or ""
                if not DEFERS.search(prompt):
                    continue
                if INLINE_STIMULUS.search(prompt):
                    continue
                if (item.get("passage") or "").strip():
                    continue
                problems.append(
                    f"{paper['id']}/{sec['key']} question {pos} ({qid}): stem "
                    f"defers to a set-up that is not printed -- "
                    f"{prompt[:60]!r}")
    return problems


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--all", action="store_true",
                    help="check every paper in the bank, not only the authored mocks")
    args = ap.parse_args()
    data = load()
    problems = audit(data, every_paper=args.all)
    scope = ("every paper" if args.all else
             f"the {len(authored(data))} authored Indore mocks")
    if problems:
        print(f"{len(problems)} unanswerable question(s) in {scope}:")
        for p in problems:
            print("  -", p)
        return 1
    print(f"Answerability: no question in {scope} points at a set-up it does "
          f"not print")
    return 0


if __name__ == "__main__":
    sys.exit(main())
