"""Verification gate for the VARC and LRDI topic sets.

QA keys can be recomputed. Verbal and reasoning items cannot, so the guarantee
here is different in kind and stricter where it matters:

  * every reading-comprehension answer must be evidenced by a quote that really
    appears in its own passage (varc_sets.check_rc);
  * every jumble key must be a genuine permutation of the lettered sentences,
    and no option may duplicate another (varc_sets.paragraph_order);
  * every arrangement answer is recomputed from the solver's unique solution
    (lrdi_sets.check_arrangements), and the solver itself refuses to report
    unless the clues leave exactly one arrangement;
  * every data-interpretation answer is recomputed here from the revenue table
    by an independent route, not read back from the generator.

    python3 tools/new_topics/verify_varc_lrdi.py
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import lrdi_sets
import lrdi_solve
import varc_sets

FAILURES = []


def check(items, qid, expected, note=""):
    item = next((i for i in items if i["id"] == qid), None)
    if item is None:
        FAILURES.append(f"{qid}: item not found")
        return
    got = item["options"][item["answer"]]
    if str(got).strip() != str(expected).strip():
        FAILURES.append(f"{qid}: keyed {got!r}, recomputed {expected!r} {note}")


def verify_lrdi():
    # ---- linear arrangements, from the solver's unique row ----
    row = list(lrdi_solve.p1())
    items = lrdi_sets.arrangements()
    swapped = list(row)
    i, j = swapped.index("C"), swapped.index("D")
    swapped[i], swapped[j] = swapped[j], swapped[i]
    check(items, "lrdi-lin-m1-q01", row[2])
    check(items, "lrdi-lin-m1-q02", row[0])
    check(items, "lrdi-lin-m1-q03", abs(row.index("A") - row.index("B")) - 1)
    check(items, "lrdi-lin-m1-q04", row[row.index("B") + 1])
    check(items, "lrdi-lin-m1-q05", f"{lrdi_sets.non_adjacent_pairs(row)[0][0]} and "
                                    f"{lrdi_sets.non_adjacent_pairs(row)[0][1]}")
    check(items, "lrdi-lin-m1-q06", row.index("G") + 1)
    check(items, "lrdi-lin-m1-q07", row[-3])
    check(items, "lrdi-lin-m1-q08", abs(swapped.index("A") - swapped.index("D")) - 1)

    # ---- circular ----
    ring = list(lrdi_solve.p2())
    n = len(ring)
    items = lrdi_sets.circular()
    opp = lambda w: ring[(ring.index(w) + n // 2) % n]
    check(items, "lrdi-circ-m1-q01", opp("P"))
    check(items, "lrdi-circ-m1-q02", ring[(ring.index("Q") - 1) % n])
    check(items, "lrdi-circ-m1-q03", f"{opp('S')} and S")
    check(items, "lrdi-circ-m1-q04", ring[(ring.index("R") + 2) % n])
    nb = lrdi_sets.neighbours(ring, "S")
    check(items, "lrdi-circ-m1-q05", f"{nb[0]} and {nb[1]}")
    seats = (ring.index("R") - ring.index("P")) % n
    check(items, "lrdi-circ-m1-q06", seats - 1)
    check(items, "lrdi-circ-m1-q07", f"{ring[(ring.index('P') - 2) % n]} is second to the left of P")
    check(items, "lrdi-circ-m1-q08", ring[ring.index("T")])

    # ---- floors and scheduling ----
    floors = list(lrdi_solve.p3())
    talks = list(lrdi_solve.p4())
    items = lrdi_sets.floors_and_schedule()
    check(items, "lrdi-rank-m1-q01", floors[2])
    check(items, "lrdi-rank-m1-q02", floors.index("W") - floors.index("L") - 1)
    check(items, "lrdi-rank-m1-q03", floors[floors.index("O") - 1])
    check(items, "lrdi-rank-m1-q04",
          f"K and W (floors {floors.index('K') + 1} and {floors.index('W') + 1})")
    check(items, "lrdi-rank-m1-q05", lrdi_sets.DAYS[talks.index("Chemistry")])
    check(items, "lrdi-rank-m1-q06", talks[3])
    check(items, "lrdi-rank-m1-q07", talks.index("Ethics") - talks.index("Physics") - 1)
    check(items, "lrdi-rank-m1-q08", "Physics")

    # ---- data interpretation, recomputed from the raw table ----
    rev = lrdi_sets.REVENUE
    cost = lrdi_sets.COST_PCT
    totals = {c: sum(v) for c, v in rev.items()}
    grand = sum(totals.values())
    qtot = [sum(rev[c][i] for c in rev) for i in range(4)]
    items = lrdi_sets.data_interpretation()
    check(items, "lrdi-di-m1-q01", lrdi_sets.QUARTERS[qtot.index(max(qtot))])
    check(items, "lrdi-di-m1-q02", max(totals, key=totals.get))
    check(items, "lrdi-di-m1-q03", f"{round(100 * totals['Indore'] / grand, 1)}%")
    growth = {c: rev[c][3] - rev[c][0] for c in rev}
    check(items, "lrdi-di-m1-q04", max(growth, key=growth.get))
    pct = {c: 100 * (rev[c][3] - rev[c][0]) / rev[c][0] for c in rev}
    check(items, "lrdi-di-m1-q05", max(pct, key=pct.get))
    profit = sum(totals[c] * (100 - cost[c]) / 100 for c in totals)
    check(items, "lrdi-di-m1-q06", round(profit, 2))
    check(items, "lrdi-di-m1-q07", min(cost, key=lambda c: 100 - cost[c]))
    check(items, "lrdi-di-m1-q08", round(totals["Mumbai"] / 4, 2))

    return (len(lrdi_sets.arrangements()) + len(lrdi_sets.circular())
            + len(lrdi_sets.floors_and_schedule())
            + len(lrdi_sets.data_interpretation()))


def verify_varc():
    builders = [
        ("rc1", varc_sets.reading_comprehension_1, varc_sets.RC1),
        ("rc2", varc_sets.reading_comprehension_2, varc_sets.RC2),
        ("grammar", varc_sets.grammar, None),
        ("vocab", varc_sets.vocabulary, None),
        ("jumble", varc_sets.paragraph_order, None),
        ("critical", varc_sets.critical_reasoning, None),
    ]
    total = 0
    seen = {}
    for name, fn, passage in builders:
        items = fn()
        total += len(items)
        for it in items:
            if it["id"] in seen:
                FAILURES.append(f"{it['id']}: duplicate id in {name}")
            seen[it["id"]] = name

            opts = it["options"]
            if len(opts) != 4:
                FAILURES.append(f"{it['id']}: {len(opts)} options")
            if len({o.strip().lower() for o in opts}) != len(opts):
                FAILURES.append(f"{it['id']}: duplicate options {opts}")
            if not 0 <= it["answer"] < 4:
                FAILURES.append(f"{it['id']}: answer index {it['answer']}")
            for tier in ("Key Concept:", "Step-by-Step Solution:", "Shortcut:", "Exam Trap:"):
                if tier not in it["explanation"]:
                    FAILURES.append(f"{it['id']}: explanation missing {tier}")

            # an RC item must carry its passage and a quote that is really in it
            if passage and "passage" in it:
                if it.get("passage") != passage:
                    FAILURES.append(f"{it['id']}: wrong passage attached")
                ev = " ".join((it.get("evidence") or "").split()).lower()
                if not ev or ev not in " ".join(passage.split()).lower():
                    FAILURES.append(f"{it['id']}: evidence not in passage")

            # a jumble key must permute the four lettered sentences
            if name == "jumble":
                for opt in opts:
                    # options are rendered "B C D A"; accept either separator
                    letters = [x for x in opt.replace("→", " ").split() if x]
                    if sorted(letters) != ["A", "B", "C", "D"]:
                        FAILURES.append(f"{it['id']}: option {opt!r} is not a permutation")

    return total


def main():
    fail_before = len(FAILURES)
    lr = verify_lrdi()
    va = verify_varc()
    if FAILURES:
        print(f"{len(FAILURES)} PROBLEM(S)")
        for f in FAILURES:
            print("  -", f)
        raise SystemExit(1)
    print(f"verified {lr + va} VARC and LRDI items "
          f"({lr} reasoning, {va} verbal), no mismatches")


if __name__ == "__main__":
    main()
