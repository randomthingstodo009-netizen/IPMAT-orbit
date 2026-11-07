"""Balance the position of the correct option across each paper.

Every paper's questions are used in exactly one paper (the topic drills point at
separate ids), so permuting a single question's options cannot disturb anything
else. For each paper the correct option is redistributed to be as even as the
question count allows, and the key is moved with it; the option text is never
changed, so no explanation has to be rewritten.

Run with --dry-run to see the before/after distribution.
"""
from __future__ import annotations

import argparse
import json
from collections import Counter

DATA_PATH = "src/mock-data.js"


def load():
    src = open(DATA_PATH, encoding="utf-8").read()
    payload = json.loads(src[src.index("{"): src.rindex("}") + 1])
    return src, payload


def plan_positions(targets, current):
    """Assign target slots so that no question keeps an invalid or repeated slot."""
    n = len(current)
    quota = [n // 4] * 4
    for i in range(n % 4):
        quota[i] += 1
    out = []
    idx = 0
    for slot in range(4):
        for _ in range(quota[slot]):
            out.append(slot)
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--threshold", type=float, default=0.45,
                    help="only rebalance a paper when one option is at least this share")
    args = ap.parse_args()

    src, payload = load()
    bank = payload["bank"]
    changed_total = 0

    for paper in payload["papers"]:
        items = []
        for sec in paper["sections"]:
            for qid in sec["questionIds"]:
                q = bank[qid]
                if q.get("qtype") == "mcq" and len(q.get("options") or []) == 4:
                    items.append(q)
        if not items:
            continue
        before = Counter(q["answer"] for q in items)
        share = max(before.values()) / sum(before.values())
        if share < args.threshold:
            continue

        targets = plan_positions(None, [q["answer"] for q in items])
        # keep as many existing slots as the plan allows: sort the plan so that
        # the questions that already sit on an over-represented slot are the ones
        # that move.
        order = sorted(range(len(items)), key=lambda i: (before[items[i]["answer"]], i))
        assign = {}
        pool = list(targets)
        for i in order:
            want = items[i]["answer"]
            if want in pool:
                pool.remove(want)
                assign[i] = want
        for i in order:
            if i in assign:
                continue
            assign[i] = pool.pop(0)

        moved = 0
        for i, q in enumerate(items):
            new = assign[i]
            if new == q["answer"]:
                continue
            opts = list(q["options"])
            correct = opts[q["answer"]]
            opts[q["answer"]] = opts[new]
            opts[new] = correct
            q["options"] = opts
            q["answer"] = new
            moved += 1
        after = Counter(q["answer"] for q in items)
        changed_total += moved
        print(f"{paper['title'][:44]:46s} moved {moved:3d}  "
              f"before {dict(sorted(before.items()))}  after {dict(sorted(after.items()))}")

    print(f"total options moved: {changed_total}")
    if args.dry_run:
        return
    head = src[: src.index("{")]
    tail = src[src.rindex("}") + 1:]
    open(DATA_PATH, "w", encoding="utf-8").write(
        head + json.dumps(payload, ensure_ascii=False, indent=2) + tail
    )
    print(f"wrote {DATA_PATH}")


if __name__ == "__main__":
    main()
