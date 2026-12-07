"""Retire the practice mocks that are not up to exam standard.

Why this exists
---------------
Six of the twelve Indore-pattern mocks were written before the 2019-2026 papers
had been read, and they show it:

* the four **Foundation** mocks carry a verbal section of 12 comprehension
  questions, no typed para-jumbles, and a "critical reasoning" block that the
  real Indore paper has never contained;
* the two **Starter** mocks name themselves "single-step items, well below the
  real paper" in their own difficulty line, and their verbal comprehension
  passages run 220 to 365 words where every real paper runs 300 to 555.

Nothing in them is shared with another paper, so retiring them costs no
question that is still in use.

What this does
--------------
``fl_indore.rebuild`` builds the paper list from the modules under
``tools/fl_indore`` in a fixed order and refuses to write if a module fails the
house rules. Retiring a paper means moving its module out of that list; its
questions leave the bank with it, because nothing else references them.

    python3 tools/fl_indore/rebuild.py --dry-run
    python3 tools/fl_indore/rebuild.py
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "tools"))

from fl_indore import rebuild  # noqa: E402

DATA_PATH = ROOT / "src" / "mock-data.js"
PREFIX = "window.ORBIT_MOCK_DATA = "

BANK_ONLY_KEYS = {"id", "section", "qtype", "topic", "difficulty", "prompt", "options",
                  "answer", "answerText", "explanation", "shortcut", "trap", "passage",
                  "tags"}


def load():
    src = DATA_PATH.read_text(encoding="utf-8")
    assert src.startswith(PREFIX), "mock-data.js no longer starts with the global"
    payload = json.loads(src[len(PREFIX): src.rindex("}") + 1])
    return src, payload


def paper_ids(payload):
    used = set()
    for p in payload["papers"]:
        for s in p["sections"]:
            used.update(s["questionIds"])
    for t in payload.get("topics") or []:
        for s in t.get("sections") or []:
            used.update(s.get("questionIds") or [])
    return used


def main(argv):
    ap = argparse.ArgumentParser()
    ap.add_argument("--dry-run", action="store_true")
    args = ap.parse_args(argv[1:])

    sys.path.insert(0, str(ROOT / "tools"))
    from fl_indore.rebuild import PAPERS  # noqa: E402  (the list to keep)

    src, payload = load()
    before_papers = len(payload["papers"])
    before_bank = len(payload["bank"])

    old = {p["id"]: p for p in payload["papers"]}
    keep_ids = {spec["id"] for spec in PAPERS}
    # Only the hand-built pattern mocks are in scope. The previous-year papers are
    # the real papers and are owned by tools/pypapers/build.py, so they are never
    # retired by this tool even when they are not in PAPERS.
    gone = [pid for pid in old
            if pid not in keep_ids
            and old[pid].get("patternKey") == "indore"
            and "previous year" not in (old[pid].get("exam") or "").lower()]

    # Questions to drop: those used by a retired paper and by nothing else.
    still_used = set()
    for pid, p in old.items():
        if pid in gone:
            continue
        for s in p["sections"]:
            still_used.update(s["questionIds"])
    for t in payload.get("topics") or []:
        for s in t.get("sections") or []:
            still_used.update(s.get("questionIds") or [])

    doomed = set()
    for pid in gone:
        for s in old[pid]["sections"]:
            doomed.update(q for q in s["questionIds"] if q not in still_used)

    print(f"retiring {len(gone)} paper(s): {', '.join(sorted(gone))}")
    print(f"and {len(doomed)} question(s) that only those papers used")

    for pid in gone:
        payload["papers"].remove(old[pid])
    for qid in doomed:
        payload["bank"].pop(qid, None)

    # Deleting a paper deletes its questions, and any practice set built from
    # them is left pointing at nothing. That has happened once: three drills
    # silently shrank to four, four and eight questions while still claiming
    # fifteen minutes each. The shelf is checked here, before anything is
    # written, so a retirement cannot ship that state again.
    shelf = rebuild.check_shelf(payload)
    if shelf:
        print(f"{len(shelf)} practice-shelf problem(s) caused by this retirement:")
        for problem in shelf[:20]:
            print("  -", problem)
        print("\nre-run tools/fl_indore/repair_practice_gaps.py, then retire again")
        return 1

    out = PREFIX + json.dumps(payload, ensure_ascii=False, indent=2) + ";\n"
    print(f"papers {before_papers} -> {len(payload['papers'])}, "
          f"bank {before_bank} -> {len(payload['bank'])}, {len(out)} bytes")
    if args.dry_run:
        print("dry run: nothing written")
        return 0
    DATA_PATH.write_text(out, encoding="utf-8")
    print("wrote", DATA_PATH)
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
