"""Decide and record the option order for all 200 critical-reasoning items.

The authored sets put the key at B in 162 of 200 items: a student who answered B
every time would score four times the chance rate on this shelf. This script
decides a target position for each item and writes `keys.json`, which
`layout.py` applies when the bank is built. Nothing in the authoring files is
edited, so the reasoning is written once and the layout is decided once.

The distractors and the explanation text are untouched in wording; only their
order changes, and the explanation's option labels move with them.

  * each letter used 48-52 times across the 200 items
  * no position used more than 7 times inside one 20-question set
  * deterministic, seeded on the paper date

    python3 tools/criticalreasoning/rebalance.py
    python3 tools/criticalreasoning/rebalance.py --check
"""

from __future__ import annotations

import json
import random
import sys
from collections import Counter

from layout import KEYS_PATH, LETTER, all_sets, permutation_for, relabel

SEED = 20261107
GLOBAL_TARGET = (50, 50, 50, 50)
SET_CAP = 7


def build_plan():
    sets = all_sets()
    rng = random.Random(SEED)
    plan = {}
    running = Counter()
    for sid in sorted(sets):
        items = sets[sid]["items"]
        n = len(items)
        # Start from an even quota, then repair so that every set ends within
        # SET_CAP of each position and the global totals stay even.
        quota = [i % 4 for i in range(n)]
        rng.shuffle(quota)
        per = Counter(quota)
        for pos in range(4):
            while per[pos] > SET_CAP:
                # move one from the fullest position to the emptiest one that
                # is under the cap and under its global target
                donors = [p for p in range(4) if per[p] == max(per.values()) and per[p] > 0]
                donors.sort(key=lambda p: (running[p], p), reverse=True)
                donor = donors[0]
                receivers = [p for p in range(4) if per[p] < SET_CAP and running[p] < GLOBAL_TARGET[p]]
                receivers.sort(key=lambda p: (running[p], p))
                if not receivers:
                    raise SystemExit("cannot place set %d keys" % sid)
                quota[quota.index(donor)] = receivers[0]
                per[donor] -= 1
                per[receivers[0]] += 1
        rng.shuffle(quota)
        for idx, (item, target) in enumerate(zip(items, quota), 1):
            order, mapping = permutation_for(item["answer"], target, SEED + sid * 1000 + idx)
            plan["%d-%d" % (sid, idx)] = {
                "order": order,
                "map": mapping,
                "answer": target,
            }
            running[target] += 1
    return plan, sets


def check(plan, sets):
    problems = []
    overall = Counter(r["answer"] for r in plan.values())
    if len(plan) != 200:
        problems.append("%d records, expected 200" % len(plan))
    for pos in range(4):
        if not 40 <= overall[pos] <= 60:
            problems.append("position %s used %d times" % (LETTER[pos], overall[pos]))
    for sid in sorted(sets):
        per = Counter(plan["%d-%d" % (sid, i)]["answer"] for i in range(1, 21))
        for pos in range(4):
            if per[pos] > SET_CAP:
                problems.append("set %d: position %s used %d times" % (sid, LETTER[pos], per[pos]))
    # the permutation must actually place the old key at the new position
    for sid in sorted(sets):
        for idx, item in enumerate(sets[sid]["items"], 1):
            rec = plan["%d-%d" % (sid, idx)]
            order, old = rec["order"], item["answer"]
            if order[rec["answer"]] != old:
                problems.append("set %d item %d: key would move" % (sid, idx))
    print("key distribution:", {LETTER[k]: v for k, v in sorted(overall.items())})
    for p in problems:
        print("  " + p)
    return problems


def self_test(sets):
    """The relabelling must not touch prose that is not an option label."""
    item = {
        "options": ["one", "two", "three", "four"],
        "answer": 1,
        "why": "A child born at five pounds is not the same. B supplies the bridge; A is a cost. "
        "A and C concern different things, and D says nothing.",
    }
    order, mapping = permutation_for(1, 3, 1)
    out = relabel(item["why"], mapping)
    assert "A child born at five pounds" in out, out
    assert mapping["B"] in out and " supplie" in out
    assert mapping["D"] in out
    return True


def main():
    plan, sets = build_plan()
    self_test(sets)
    if "--check" in sys.argv:
        problems = check(plan, sets)
        return 1 if problems else 0
    KEYS_PATH.write_text(json.dumps(plan, indent=1, sort_keys=True) + "\n", encoding="utf-8")
    print("wrote %d records to %s" % (len(plan), KEYS_PATH.name))
    problems = check(plan, sets)
    return 1 if problems else 0


if __name__ == "__main__":
    sys.path.insert(0, str(__import__("pathlib").Path(__file__).resolve().parent))
    raise SystemExit(main())
