"""A printed figure must agree with the key that was computed from it.

    python3 tools/verify_figures.py

The five questions that carry a figure are the ones where a wrong drawing is
invisible: the chart looks plausible, the circle looks plausible, and the
student simply gets a different number from the one on the answer sheet. So the
drawing is never checked against itself here. Each figure's numbers are re-read,
the arithmetic the question asks for is re-done from those numbers, and the
answer is compared with the key the paper prints.

Three things are checked, and each has been wrong somewhere before:

  1. The slices of a chart add up to 100%. A pie chart that does not close is
     either a missing slice or a mis-typed one, and both make every question on
     it unanswerable.
  2. Every question that hangs off a figure re-derives to its own printed key.
     This is the check that proves the figure is the paper's figure and not a
     plausible reconstruction.
  3. A number circle prints exactly one unknown cell. Two question marks, or
     none, means the figure and the question have drifted apart.

Run after `tools/pypapers/build.py`; it reads the shipped data, not the spec.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "src" / "mock-data.js"
PREFIX = "window.ORBIT_MOCK_DATA = "

failures: list[str] = []


def check(ok, label, detail=""):
    if ok:
        print(f"  ok   {label}")
        return
    print(f"  FAIL {label}" + (f"  -> {detail}" if detail else ""))
    failures.append(label)


def load():
    raw = DATA.read_text(encoding="utf-8")
    assert raw.startswith(PREFIX), "mock-data.js no longer starts with the global"
    return json.loads(raw[len(PREFIX): raw.rindex("}") + 1])


def figured_questions(data):
    """{qid: figure} for every question that carries one."""
    out = {}
    for qid, item in data["bank"].items():
        fig = item.get("figures")
        if fig:
            out[qid] = fig
    return out


def main() -> int:
    data = load()
    bank = data["bank"]
    figures = figured_questions(data)

    print("\n1. The figures are on the questions that need them")
    expected = {"jip22-lr-19", "jip22-lr-20", "jip22-lr-21",
                "jip22-lr-25", "jip22-lr-29"}
    check(set(figures) == expected,
          "exactly the five questions that cannot be answered from words carry a figure",
          ", ".join(sorted(set(figures) ^ expected)) or "")
    kinds = sorted({f["kind"] for f in figures.values()})
    check(kinds == ["activity-pie", "number-ring"],
          "the figures are the two kinds the paper prints", ", ".join(kinds))

    # The site draws figures from these kinds and nothing else; a third kind
    # written into the bank would render as nothing at all.
    source = (ROOT / "src" / "figures.js").read_text(encoding="utf-8")
    for kind in kinds:
        check(f"'{kind}'" in source or f'"{kind}"' in source,
              f"src/figures.js knows how to draw {kind}")

    print("\n2. Every chart closes")
    pies = {qid: f for qid, f in figures.items() if f["kind"] == "activity-pie"}
    check(len(pies) == 3, "three questions share the activity chart", str(len(pies)))
    specs = {json.dumps(f["spec"], sort_keys=True) for f in pies.values()}
    check(len(specs) == 1, "they share one chart, not three near-copies", str(len(specs)))
    spec = next(iter(pies.values()))["spec"]
    total = sum(s["value"] for s in spec["sectors"])
    check(total == 100, "the slices add up to 100%", f"sum {total}")
    names = [s["label"] for s in spec["sectors"]]
    check(len(set(names)) == len(names), "no slice is printed twice", ", ".join(names))
    check(len(names) >= 4, "the chart has the slices the questions ask about", str(len(names)))

    print("\n3. Each question re-derives to its own printed key")
    share = {s["label"].lower(): s["value"] for s in spec["sectors"]}
    headcount = spec.get("total")
    check(isinstance(headcount, int) and headcount > 0,
          "the chart states how many students it counts", str(headcount))

    def of_total(pct):
        return pct * headcount / 100

    derived = [
        ("jip22-lr-19", of_total(share.get("mask making", 0) + share.get("paper quilling", 0)),
         "mask making + paper quilling, as a count of the whole"),
        ("jip22-lr-20", of_total(100 - share.get("toy making", 0)),
         "everyone who did not take toy making"),
        ("jip22-lr-21", of_total(share.get("flower making", 0)),
         "flower making, as a count of the whole"),
    ]
    for qid, value, what in derived:
        item = bank.get(qid) or {}
        options = item.get("options") or []
        keyed = options[item["answer"]] if options and isinstance(item.get("answer"), int) else None
        check(value == int(value) and str(int(value)) == str(keyed),
              f"{qid}: {what} gives the option the paper keys",
              f"figure {value} vs key {keyed}")

    print("\n4. Each number circle leaves exactly one cell unknown")
    rings = {qid: f for qid, f in figures.items() if f["kind"] == "number-ring"}
    check(sorted(rings) == ["jip22-lr-25", "jip22-lr-29"],
          "the two number circles are on the two questions that print one",
          ", ".join(sorted(rings)))
    for qid, fig in sorted(rings.items()):
        cells = fig["spec"]["cells"]
        unknown = [c for c in cells if c.get("unknown")]
        check(len(unknown) == 1, f"{qid}: exactly one cell is the unknown", str(len(unknown)))
        check(len(cells) >= 4, f"{qid}: enough printed cells to read the pattern", str(len(cells)))
        item = bank.get(qid) or {}
        options = item.get("options") or []
        keyed = options[item["answer"]] if options and isinstance(item.get("answer"), int) else None
        # The key must not be printed in one of the known cells, or the answer
        # would be visible in the figure itself.
        printed = {str(c.get("value")) for c in cells if not c.get("unknown")}
        check(str(keyed) not in printed,
              f"{qid}: the answer is not already printed in the figure", str(keyed))

    # The two circles state their rule in the working; check the rule gives the
    # key, so the explanation and the answer cannot say different things.
    cubes = sorted(c["value"] for c in rings["jip22-lr-25"]["spec"]["cells"] if not c.get("unknown"))
    check(cubes == [8, 27, 64, 125, 216], "the first circle is the cubes of 2 to 6", str(cubes))
    check(str(7 ** 3) == str(bank["jip22-lr-25"]["options"][bank["jip22-lr-25"]["answer"]]),
          "7 cubed is the option the paper keys")
    chain = [c["value"] for c in rings["jip22-lr-29"]["spec"]["cells"] if not c.get("unknown")]
    check(chain == [66, 198, 594], "the second circle is 66, 198, 594 anticlockwise", str(chain))
    check(all(b == a * 3 for a, b in zip(chain, chain[1:])),
          "each step in the second circle trebles the one before", str(chain))
    check(str(chain[0] // 3) == str(bank["jip22-lr-29"]["options"][bank["jip22-lr-29"]["answer"]]),
          "a third of 66 is the option the paper keys")

    print("\n5. A figure is never the reason a question is scored")
    for qid in figures:
        item = bank[qid]
        # LR-20 is void because the paper cancelled it, not because its chart is
        # missing; every other figure question is scored, and the drawing is the
        # only reason it can be.
        if item.get("void"):
            check("cancelled" in str(item.get("explanation") or "").lower(),
                  f"{qid}: the one void figure question gives the paper's reason",
                  str(item.get("explanation"))[:60])
    scored = [q for q in figures if not bank[q].get("void")]
    check(len(scored) == 4, "four of the five figure questions are scored", str(len(scored)))

    print("")
    if failures:
        print(f"FIGURES: {len(failures)} check(s) failed")
        return 1
    print("ALL FIGURE CHECKS PASSED")
    return 0


if __name__ == "__main__":
    sys.exit(main())
