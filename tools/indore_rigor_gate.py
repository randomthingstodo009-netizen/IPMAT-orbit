"""Prove the mocks are above the real papers, instead of saying so.

Why this exists
---------------
`indore_level_gate.py` holds each section to a band of *Hard / Moderate / Easy*
labels, and every one of those labels is written by the builder. It proved that
a mock agreed with itself. It could not prove the mock was hard: a paper could
label a two-line linear equation "Hard" and pass, and that is exactly what one
did -- item ind7-mcq-10 carried the label Hard at a measured rigor of 3.

`rigor()` in `rohtak_standard.py` reads the *item* instead: rate and change
terms, distinct quantities, and separate conditions, plus a credit for a long
argumentative stem. It does not read the label, and it deliberately does not
read the explanation. `docs/indore-pyq-analysis.md` already uses it as the
yardstick for the real papers, so it is the one measure in this repo that can
compare a mock to a paper on equal terms.

What this gate asserts
----------------------
Against the mean of the two most recent real papers (2025 and 2026, the ones a
candidate will actually sit the pattern of):

  * every mock's QA median rigor is at or above the real median, and
  * every mock's QA hard share is at or above the real hard share.

The data caselet is excluded from both sides. A caselet's numbers live in a
drawn table that `rigor()` cannot see, so leaving it in compares a table on one
side with a paragraph on the other.

Both are required. The median alone would let a mock stack half its items at
the threshold and call the paper hard; the share alone would let it have one
very hard item and a soft middle.

The first run of this gate failed, which is the point of it:
Mock 07 measured a median rigor of 7.0 against the real paper's 8.0 and a hard
share of 20% against 31% -- it was *easier* than the paper it claimed to be
harder than, while `indore_level_gate` reported it green.

Run:  python3 tools/indore_rigor_gate.py
      python3 tools/indore_rigor_gate.py --items    # every QA item, by rigor
"""
from __future__ import annotations

import argparse
import json
import statistics
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))

import rohtak_standard as RS          # noqa: E402

DATA = ROOT / "src" / "mock-data.js"
PREFIX = "window.ORBIT_MOCK_DATA = "

MOCKS = ("indore-exam-05", "indore-exam-06", "indore-exam-07",
         "indore-exam-08", "indore-exam-09", "indore-exam-10", "indore-exam-11",
         "indore-exam-12", "indore-exam-13")
# The papers a candidate sitting a mock now is rehearsing for. 2025 and 2026 are
# the two most recent and the two hardest; averaging them avoids pinning the
# target to one paper whose difficulty was a one-off.
REAL = ("indore-py-2025", "indore-py-2026")
# The same threshold the previous-year analysis uses for "hard".
HARD = 10


def load():
    raw = DATA.read_text(encoding="utf-8")
    assert raw.startswith(PREFIX), "mock-data.js does not start with its payload prefix"
    return json.loads(raw[len(PREFIX):].rstrip()[:-1])


def qa_items(data, pid, include_di=False):
    """The quant items, minus the data caselet by default.

    A caselet's numbers live in a drawn table, and `rigor()` reads the passage
    and the prompt only -- so a caselet is scored as though its table were not
    there, and our drawn tables are not even in the passage any more. Comparing
    one side's caselet to the other side's therefore measures the storage format,
    not the difficulty. Both sides are measured with the caselet removed, which
    is the only like-for-like comparison available.
    """
    import exam_standard as ES
    bank = data["bank"]
    paper = next(p for p in data["papers"] if p["id"] == pid)
    items = [bank[q] for s in paper["sections"]
             if s["key"].startswith("qa") for q in s["questionIds"] if q in bank]
    if not include_di:
        items = [i for i in items if ES.area_of(i.get("topic")) != "Data Interpretation"]
    return items


def measure(data, pid):
    items = qa_items(data, pid)
    rig = [RS.rigor(i, "qa") for i in items]
    hard = sum(1 for r in rig if r >= HARD)
    return {"n": len(items), "median": statistics.median(rig),
            "hard": hard, "share": hard / len(rig) if rig else 0.0}


def audit(data=None, verbose=False):
    data = data or load()
    findings = []

    real = [measure(data, pid) for pid in REAL]
    target_median = statistics.mean(r["median"] for r in real)
    target_share = statistics.mean(r["share"] for r in real)

    print(f"Real papers ({', '.join(REAL)}):")
    for pid, r in zip(REAL, real):
        print(f"  {pid:16s} n={r['n']:3d}  median rigor {r['median']:.1f}  "
              f"hard {r['hard']:2d}/{r['n']} = {r['share']:.0%}")
    print(f"  {'TARGET':16s}          median rigor {target_median:.1f}  "
          f"hard share {target_share:.0%}")
    print()

    print(f"{'mock':16s} {'median':>7s} {'vs real':>8s} {'hard':>10s} "
          f"{'share':>6s} {'vs real':>8s}")
    for pid in MOCKS:
        m = measure(data, pid)
        d_med = m["median"] - target_median
        d_share = m["share"] - target_share
        print(f"  {pid:16s} {m['median']:6.1f} {d_med:+8.1f} "
              f"{m['hard']:4d}/{m['n']:3d} {m['share']:5.0%} {d_share:+8.0%}")
        if m["median"] < target_median:
            findings.append(
                f"{pid}: median QA rigor {m['median']:.1f} is below the real "
                f"papers' {target_median:.1f}")
        if m["share"] < target_share:
            findings.append(
                f"{pid}: hard share {m['share']:.0%} is below the real papers' "
                f"{target_share:.0%} ({m['hard']}/{m['n']} at rigor >= {HARD})")

    if verbose:
        for pid in MOCKS:
            print(f"\n{pid} — every QA item by rigor:")
            for it in sorted(qa_items(data, pid, include_di=True),
                             key=lambda i: RS.rigor(i, "qa")):
                r = RS.rigor(it, "qa")
                flag = "  <-- below the hard line" if r < HARD else ""
                print(f"  {r:3d} {it.get('difficulty', ''):9s} "
                      f"{it['id']:14s} {str(it.get('prompt', ''))[:52]}{flag}")
    return findings


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--items", action="store_true",
                    help="print every QA item with its measured rigor")
    args = ap.parse_args()
    findings = audit(verbose=args.items)
    if findings:
        print(f"\n{len(findings)} level defect(s): the mock set is not "
              f"measurably above the real papers")
        for f in findings:
            print("  -", f)
        return 1
    print("\nEvery mock measures at or above the two most recent real papers on "
          "both median rigor and hard share.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
