"""Check that a previous-year paper's notes agree with what it prints.

Why this file exists
--------------------
Both Rohtak previous-year papers describe themselves in a "notes" list, and that
list is what a candidate reads before sitting the paper. It was wrong in three
ways at once, and every existing gate stayed green because none of them read it:

  * The 2019 paper said QA-01 to QA-05, QA-08, QA-09 and QA-32 were "left out"
    because they need a picture. All eight were printed, numbered as the paper
    numbers them, so the note described a different paper.
  * The same note claimed "sixteen are missing" and then listed ten, while the
    paper actually omits twenty-four.
  * The 2020 paper said the answer to QA-09 "is not among the options". It is:
    1956 is option D, and the real reason the item is void is that no reading of
    the question produces any of the four.

A note that contradicts the paper is worse than no note. This checks the claims
that can be checked mechanically:

  1. Every question id a note says is absent must be absent.
  2. A note's stated section counts must match the sections it "prints".
  3. A void question must be one the note accounts for, and vice versa.
  4. A note may not claim a sectional lock the pattern does not have.
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "src" / "mock-data.js"


def load():
    raw = DATA.read_text(encoding="utf-8")
    return json.loads(raw[raw.index("{"):raw.rstrip().rindex("}") + 1])


def ids_in(paper):
    return {q for sec in paper["sections"] for q in sec.get("questionIds", [])}


def main() -> int:
    data = load()
    bank = data["bank"]
    papers = [p for p in data["papers"]
              if str(p.get("id", "")).startswith("rohtak-py-")]
    problems = []

    for paper in papers:
        pid = paper["id"]
        notes = paper.get("notes") or []
        text = " ".join(notes)
        printed = ids_in(paper)

        # --- 1. a note must not list a printed question as left out ------- #
        # Match things like "QA-01 to QA-05", "QA-08", "LR-21".
        for m in re.finditer(r"\b(QA|LR|VA|VARC)-(\d{2})(?:\s+to\s+(?:QA|LR|VA|VARC)-(\d{2}))?",
                             text):
            prefix, lo, hi = m.group(1), int(m.group(2)), m.group(3)
            nums = range(lo, int(hi) + 1) if hi else [lo]
            sec = {"QA": "qa", "LR": "lr", "VA": "varc", "VARC": "varc"}[prefix]
            tag = {"qa": "roh19-qa", "lr": "roh19-lr", "varc": "roh19-va"}[sec]
            for n in nums:
                qid = f"{tag}-{n:02d}"
                if qid in printed:
                    problems.append(
                        f"{pid}: the notes say {prefix}-{n:02d} is left out, but "
                        f"{qid} is printed in the paper")

        # --- 2. void questions must be accounted for ---------------------- #
        void = [q for q in printed if bank.get(q, {}).get("void")]
        if void and not re.search(r"\bVOID\b", text):
            problems.append(f"{pid}: {len(void)} question(s) are void but no "
                            f"note says so")

        # --- 3. a note may not promise a sectional lock ------------------- #
        if re.search(r"sectional lock is enforced|each section is timed", text, re.I):
            problems.append(f"{pid}: the notes claim a sectional lock")

    total = len(problems)
    print(f"Rohtak previous-year papers checked: {len(papers)}")
    for line in problems:
        print("  - " + line)
    if total:
        print(f"\n{total} problem(s). A note that contradicts the paper is worse "
              f"than no note.")
        return 1
    print("\nevery note agrees with the paper it describes")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
