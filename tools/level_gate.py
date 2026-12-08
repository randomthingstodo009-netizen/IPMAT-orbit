"""Hold each practice set to the level of the real paper it prepares for.

The other gates check that a question is *correct*: the key follows from the
stem, the distractors are distinct, the explanation has four tiers. None of
them check that a question is at *exam level*, and that gap is why the rewritten
geometry and algebra sets could pass every gate while reading nothing like the
paper. Their median stem was 14 words. The real geometry questions in this bank
have a median of 30 and half of them run past 30; the real algebra questions
have a median of 25.

Word count is a proxy, not the thing itself. It is the right proxy because the
real paper's length comes from setup, not from padding: a question that fixes a
variable, states two conditions and asks for a third quantity needs those words.
A seven-word stem is almost always a single substitution, which is a drill
dressed as an exam question.

The baseline is computed from this bank's own previous-year papers, matched to
the set's subject area, so the comparison is against the paper a candidate will
actually sit rather than a number chosen by hand. It is split by area because
geometry and algebra are genuinely different: 30 words and 25 words, not one
blended figure that flatters whichever is shorter.

Run:  python3 tools/level_gate.py              # every rewritten set
      python3 tools/level_gate.py --items      # the items below the floor
      python3 tools/level_gate.py <set-id>     # one set, item by item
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
sys.path.insert(0, str(ROOT / "tools"))
DATA = ROOT / "src" / "mock-data.js"

import standard_gate as sg  # the real-paper loader and profile, reused

# The rewritten sets: everything this rewrite authored, by family.
REWRITTEN_PREFIXES = ("topic-qa-algebra-", "topic-qa-geo-")
REWRITTEN_SETS = {"drill-algebra", "drill-modern"}

# Which real-paper questions a set is measured against. A geometry set is
# measured against the real geometry questions, not against the paper as a
# whole: the whole-paper figure includes RC passages and would set a bar no
# geometry question has ever had to clear.
AREA_WORDS = {
    "geometry": r"\b(triangle|circle|polygon|angle|radius|diameter|chord|tangent|arc|sector|"
                r"perimeter|volume|surface|cube|cone|sphere|cylinder|rectangle|square|rhombus|"
                r"trapezium|parallelogram|diagonal|cuboid|area|mensuration|height|tower|ladder)\b",
    "algebra": r"\b(root|roots|equation|quadratic|logarithm|log_|inequalit|function|polynomial|"
               r"sequence|series|progression|discriminant|coefficient|satisf|value of|"
               r"greatest|least)\b",
}

# A set is at level when its median reaches this share of its area's real median.
# 1.0 would be "as hard as the paper"; the shelf is sold as exam-plus.
LEVEL_SHARE = 1.0
# The floor for a single question: below this many words it is a substitution
# regardless of how the set's median looks.
ITEM_FLOOR_SHARE = 0.55


def load() -> dict:
    raw = DATA.read_text(encoding="utf-8")
    return json.loads(raw[raw.index("{") : raw.rindex("}") + 1])


def words(text: str) -> int:
    return len(re.findall(r"[a-z]+", (text or "").lower()))


def load_of(item: dict) -> int:
    return words(item.get("prompt", "")) + words(item.get("passage") or "")


def area_of(set_id: str) -> str:
    return "geometry" if "geo" in set_id else "algebra"


def real_baseline(data: dict) -> dict[str, dict]:
    """Median and quartiles of the real questions, per subject area."""
    bank = data["bank"]
    qa = [q for q in sg.real_questions(data)
          if str(q["section"]).lower() in ("qa", "qa-mcq", "quant", "mat")]
    out = {}
    for area, pattern in AREA_WORDS.items():
        rx = re.compile(pattern, re.I)
        items = [bank[q["id"]] for q in qa if rx.search(bank[q["id"]].get("prompt", ""))]
        lengths = sorted(load_of(i) for i in items)
        out[area] = {
            "n": len(lengths),
            "median": statistics.median(lengths),
            "p25": lengths[len(lengths) // 4],
            "p75": lengths[(3 * len(lengths)) // 4],
        }
    return out


def rewritten_sets(data: dict) -> list[dict]:
    out = []
    for stream in data["practice"]:
        for group in stream["groups"]:
            for rec in group["items"]:
                if rec["id"].startswith(REWRITTEN_PREFIXES) or rec["id"] in REWRITTEN_SETS:
                    out.append(rec)
    return out


def items_of(data: dict, rec: dict) -> list[dict]:
    bank = data["bank"]
    return [bank[q] for q in rec["sections"][0]["questionIds"] if q in bank]


def report(data: dict, only: str | None) -> int:
    base = real_baseline(data)
    print("real-paper baseline, this bank's own previous-year questions")
    for area, b in base.items():
        print(f"  {area:9s} n={b['n']:3d}  p25={b['p25']:3.0f}  median={b['median']:5.1f}  p75={b['p75']:3.0f}")
    print()

    rows, offenders = [], []
    for rec in rewritten_sets(data):
        if only and rec["id"] != only:
            continue
        area = area_of(rec["id"])
        bar = base[area]["median"]
        items = items_of(data, rec)
        lengths = sorted(load_of(i) for i in items)
        med = statistics.median(lengths) if lengths else 0
        short = [i for i in items if load_of(i) < bar * ITEM_FLOOR_SHARE]
        rows.append({
            "set": rec["id"], "area": area, "n": len(items), "median": med,
            "bar": bar, "ratio": med / bar if bar else 0,
            "at_floor": 100 * sum(1 for x in lengths if x >= bar * ITEM_FLOOR_SHARE) / len(lengths),
            "short": len(short),
        })
        for i in short:
            offenders.append((rec["id"], i["id"], load_of(i), i["prompt"]))

    rows.sort(key=lambda r: r["ratio"])
    print(f"  {'set':32s} {'area':9s} {'med':>4s} {'bar':>5s} {'×bar':>6s} {'at floor':>9s} {'below':>6s}")
    for r in rows:
        state = "" if r["ratio"] >= LEVEL_SHARE else "  <-- below level"
        print(f"  {r['set']:32s} {r['area']:9s} {r['median']:4.0f} {r['bar']:5.0f} "
              f"{r['ratio']:6.2f} {r['at_floor']:8.0f}% {r['short']:6d}{state}")

    below = [r for r in rows if r["ratio"] < LEVEL_SHARE]
    print()
    print(f"sets below level: {len(below)} of {len(rows)}")
    print(f"individual questions below the floor: {len(offenders)}")

    if only:
        print()
        for it in items_of(data, next(r for r in rewritten_sets(data) if r["id"] == only)):
            print(f"  [{load_of(it):3d}w] {it['id']:22s} {it['prompt'][:110]}")
    return len(below)


def main(argv=None) -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("set_id", nargs="?", help="one set, listed item by item")
    ap.add_argument("--items", action="store_true", help="list every question below the floor")
    args = ap.parse_args(argv)

    data = load()
    below = report(data, args.set_id)

    if args.items:
        base = real_baseline(data)
        print()
        for rec in rewritten_sets(data):
            bar = base[area_of(rec["id"])]["median"] * ITEM_FLOOR_SHARE
            for it in items_of(data, rec):
                if load_of(it) < bar:
                    print(f"  {it['id']:24s} [{load_of(it):3d}w] {it['prompt'][:100]}")
    return 0 if below == 0 else 1


if __name__ == "__main__":
    raise SystemExit(main())
