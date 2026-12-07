"""Correct what the library claims about IPMAT Rohtak.

Two things were wrong, and both were inherited from the Indore side rather
than checked against IIM Rohtak's own rules.

1. The Rohtak pattern was marked `locked: True`, which is Indore's rule. IIM
   Rohtak gives candidates one 120-minute window with open navigation: you may
   move between Quantitative Ability, Logical Reasoning and Verbal Ability at
   any point, and 40 minutes per section is a recommendation, not a lock. The
   pattern also carried no per-section time, so the runner showed no sectional
   clock at all, which is right, but the `locked` flag then popped an "IPMAT
   Indore sectional switching" notice on every section change of a Rohtak
   paper.

2. Nothing else about the Rohtak papers was wrong: the marking (+4, -1 on
   every section, all MCQ) is as IIM Rohtak sets it.

This tool rewrites the pattern entry and leaves every paper and item alone.
Run it with --check to see whether the file already agrees.
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA_PATH = ROOT / "src" / "mock-data.js"
PREFIX = "window.ORBIT_MOCK_DATA = "


def load():
    src = DATA_PATH.read_text(encoding="utf-8")
    if not src.startswith(PREFIX):
        raise SystemExit("mock-data.js no longer starts with the global")
    return src, json.loads(src[len(PREFIX): src.rindex("}") + 1])


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true",
                    help="report disagreements and write nothing")
    args = ap.parse_args()

    src, payload = load()
    pat = payload["patterns"]["rohtak"]

    want = {
        # IIM Rohtak runs one 120-minute window with open navigation, so there
        # is no per-section clock and no lock between sections.
        "locked": False,
        "durationMin": 120,
        "correct": 4,
        # Every section carries the same penalty; there is no short-answer
        # section at Rohtak at all.
        "negative": 1,
        "negativeSA": 0,
        "timeLimit": "One 120-minute window, no sectional lock. Move between "
                     "sections at any point; 40 minutes each is the usual split, "
                     "not a rule.",
    }

    problems = []
    for key, value in want.items():
        if pat.get(key) == value:
            continue
        problems.append(f"patterns.rohtak.{key}: {pat.get(key)!r} -> {value!r}")
        pat[key] = value

    # The per-section minutes are a recommendation, so they stay, but the note
    # that explains the marking has to stop implying a lock.
    notes = [
        "120 MCQs · 480 marks · 120 minutes in one sitting.",
        "+4 correct, −1 wrong in all three sections; 0 unattempted.",
        "No sectional time limit: you may move between Quantitative Ability, "
        "Logical Reasoning and Verbal Ability whenever you like. The usual "
        "split is 40 minutes each, but it is not enforced.",
    ]
    if pat.get("notes") != notes:
        pat["notes"] = notes
        problems.append("patterns.rohtak.notes rewritten")

    if not problems:
        print("Rohtak pattern already correct")
        return 0

    print("\n".join("  " + p for p in problems))
    if args.check:
        print(f"\n{len(problems)} disagreement(s); nothing written")
        return 1

    payload["generated"] = "2026-11-07"
    out = PREFIX + json.dumps(payload, ensure_ascii=False, indent=2) + ";\n"
    DATA_PATH.write_text(out, encoding="utf-8")
    print(f"\nwrote {DATA_PATH}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
