"""Make the Indore pattern record agree with the Indore pattern papers.

The pattern entry listed its sections MCQ-then-SA and carried a note saying so:
"Section order in this practice mock: QA-MCQ -> QA-SA -> VARC. The real paper
runs QA-SA first; this one does not."

That note was false. The exam runner walks `paper.sections` in array order
(`paper.sections[session.currentSection]`, and `beginPaper` builds the deadline
list from the same array), so the order a candidate actually sits is the order
in the paper record. Every Indore pattern paper -- 01, 02 and this session's
03, 04 and 05 -- lists QA (SA) first:

    qa-sa 15/40m | qa-mcq 30/40m | varc 45/40m

So the candidate sits the real order, and the instructions page told them they
were sitting a different one. Two fixes, applied together so they cannot drift
apart again: put the pattern's sections in the order the papers use, and make
the note describe that order.

Run with --check to report disagreement without writing.
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA_PATH = ROOT / "src" / "mock-data.js"
PREFIX = "window.ORBIT_MOCK_DATA = "

# The order the real IIM Indore paper runs, and the order every pattern paper
# in this bank lists.
WANTED_ORDER = ["qa-sa", "qa-mcq", "varc"]

NOTES = [
    "90 questions · 360 marks · 120 minutes. Three 40-minute sections in a fixed order.",
    "+4 correct, −1 wrong MCQ; short answers have no negative marking.",
    "Section order matches the real paper: QA (SA) → QA (MCQ) → VARC, each "
    "locked for 40 minutes. Once a section closes you cannot return to it.",
]


def load():
    src = DATA_PATH.read_text(encoding="utf-8")
    if not src.startswith(PREFIX):
        raise SystemExit("mock-data.js no longer starts with the global")
    return json.loads(src[len(PREFIX): src.rindex("}") + 1])


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true",
                    help="report disagreements and write nothing")
    args = ap.parse_args()

    payload = load()
    pat = payload["patterns"]["indore"]
    problems = []

    secs = pat.get("sections", [])
    have = [s.get("key") for s in secs]
    if have != WANTED_ORDER:
        by_key = {s.get("key"): s for s in secs}
        missing = [k for k in WANTED_ORDER if k not in by_key]
        if missing:
            raise SystemExit(f"pattern has no section(s) {missing}; fix by hand")
        pat["sections"] = [by_key[k] for k in WANTED_ORDER]
        problems.append(f"patterns.indore.sections order {have} -> {WANTED_ORDER}")

    if pat.get("notes") != NOTES:
        pat["notes"] = NOTES
        problems.append("patterns.indore.notes now describe the real order")

    if not problems:
        print("Indore pattern already agrees with its papers")
        return 0

    print("\n".join("  " + p for p in problems))
    if args.check:
        print(f"\n{len(problems)} disagreement(s); nothing written")
        return 1

    payload["generated"] = "2026-11-07"
    DATA_PATH.write_text(PREFIX + json.dumps(payload, ensure_ascii=False, indent=2) + ";\n",
                         encoding="utf-8")
    print(f"\nwrote {DATA_PATH}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
