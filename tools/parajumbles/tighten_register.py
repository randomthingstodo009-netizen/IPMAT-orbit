#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Second pass on register: sentence-length spread.

The official 2026 items run, per sentence, to spreads of 47, 66, 84, 101 and
105 characters (median 84). A set whose four sentences all sit within a narrow
band lets a candidate find the opener from shape alone, and reads as a mock
rather than a paper. This pass gives the flattest items a sentence worth
cutting against -- an aphorism, a fragment, a refusal -- which is the device the
paper itself uses ("Nine to five is still alive. Sort of.").

Each edit replaces one sentence in one item, in place, preserving order. Run
serialize_sets.py afterwards. Anchors and explanations are re-derived by
derive_locks.py, so a replaced sentence that was carrying a lock will be caught
there rather than silently accepted.
"""

import importlib.util
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent


def load(mod):
    spec = importlib.util.spec_from_file_location(mod, HERE / ("%s.py" % mod))
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


# (set, question, index in correct order, new sentence)
EDITS = [
    # --- set 1
    (1, 3, 3, "The estimate is the wrong animal now."),
    (1, 4, 3, "That is the most any procedure can do."),
    (1, 5, 3, "No arithmetic has gone wrong."),
    (1, 6, 3, "Nothing better fitted would answer it."),
    (1, 7, 3, "Neither is the argument at the edges."),
    (1, 10, 3, "It is a different finding."),
    # --- set 2
    (2, 2, 3, "It makes the argument weaker than its tone."),
    (2, 3, 2, "Nobody inside sees the redrawing."),
    (2, 4, 2, "Not a failure of competition."),
    (2, 6, 2, "The two are inseparable afterwards."),
    (2, 8, 3, "Politics follows the concentration."),
    (2, 9, 3, "It is a claim about a moment."),
    (2, 10, 2, "Nobody knows."),
    # --- set 3
    (3, 1, 2, "The trail takes years."),
    (3, 2, 2, "Both are faithful."),
    (3, 3, 2, "Each addition answers a loss."),
    (3, 5, 2, "The argument is already made."),
    (3, 7, 2, "Nobody notices an error."),
    (3, 9, 2, "Absence is not evidence."),
    (3, 10, 2, "It has moved the ground."),
    # --- set 4
    (4, 1, 2, "The technology is the same."),
    (4, 2, 2, "The two are one property."),
    (4, 3, 2, "The context is the whole of it."),
    (4, 5, 2, "The disagreement is not about ranking."),
    (4, 6, 2, "The two cannot be separated."),
    (4, 7, 2, "Engagement cannot see either."),
    (4, 9, 2, "Maintenance loses."),
    (4, 10, 2, "Change is paid for once."),
    # --- set 5
    (5, 1, 2, "The silence is data."),
    (5, 2, 2, "Elasticity is the whole trick."),
    (5, 3, 2, "The two cannot be separated."),
    (5, 5, 2, "Contests fill it."),
    (5, 6, 2, "The questions were never neutral."),
    (5, 7, 2, "Quiet failures stand."),
    (5, 8, 2, "The ministry depends on its briefer."),
    (5, 9, 2, "The questionnaire did it."),
    (5, 10, 2, "The custom has to continue."),
    # --- set 6
    (6, 5, 2, "No new buildings are needed for that."),
    (6, 8, 3, "Rehousing loses the arrangements."),
    (6, 1, 2, "The landlord collects it."),
    # --- set 7
    (7, 5, 2, "Neither result is wrong."),
    (7, 6, 3, "The ranking provoked the selection."),
    (7, 7, 2, "The record stays quiet."),
    (7, 10, 2, "The queue is a decision."),
    (7, 1, 2, "The clinic was already selecting."),
    # --- set 8
    (8, 2, 2, "Certainty is visible. Severity is not."),
    (8, 4, 2, "No jury is being perverse."),
    (8, 5, 2, "It is the mechanism."),
    (8, 6, 2, "The second task ruins the first."),
    (8, 9, 2, "The counting is deliberate."),
    (8, 10, 2, "Capture is not corruption."),
    (8, 1, 2, "There is no record to offer."),
    # --- set 9
    (9, 3, 2, "Size matters more than number."),
    (9, 4, 2, "The border was never the point."),
    (9, 8, 2, "It has already ended."),
    (9, 10, 2, "The weather is the occasion."),
    (9, 2, 2, "That is why it was adopted."),
    (9, 5, 2, "Each one is justified."),
    # --- set 10
    (10, 10, 2, "Same behaviour, two labels."),
    (10, 4, 2, "The second needs a marker with judgement."),
    (10, 5, 2, "It goes first in a busy quarter."),
    (10, 7, 2, "The marking is not in the budget."),
    (10, 8, 2, "The cycle runs both ways."),
    (10, 9, 3, "The map is accurate."),
    (10, 1, 2, "It cannot tell the two apart."),
]


def main():
    sets = {}
    for mod in ("sets_01_05", "sets_06_10"):
        sets.update(load(mod).SETS)

    applied = 0
    for sid, qi, k, new in EDITS:
        item = sets[sid]["items"][qi - 1]
        old = item["correct"][k]
        item["correct"][k] = new
        applied += 1

    # spread report, against the paper's median of 84
    import statistics
    spreads = []
    for sid in sorted(sets):
        for it in sets[sid]["items"]:
            L = [len(s) for s in it["correct"]]
            spreads.append(max(L) - min(L))
    print("applied %d sentence replacements" % applied)
    print("spread: median %.0f  min %d  (paper: median 84, min 47)"
          % (statistics.median(spreads), min(spreads)))

    first = {k: v for k, v in sets.items() if k <= 5}
    second = {k: v for k, v in sets.items() if k > 5}
    import serialize_sets as S
    (HERE / "sets_01_05.py").write_text(
        S.emit(first, "Paragraph-jumble authoring record, sets 1-5.\n\n"
                      "Generated by serialize_sets.py; edit the data, not this file.\n"
                      "Sentences are stored in CORRECT order; p is assigned by rebalance.py."),
        encoding="utf-8")
    (HERE / "sets_06_10.py").write_text(
        S.emit(second, "Paragraph-jumble authoring record, sets 6-10.\n\n"
                       "Generated by serialize_sets.py; edit the data, not this file.\n"
                       "Sentences are stored in CORRECT order; p is assigned by rebalance.py."),
        encoding="utf-8")
    print("rewrote both authoring files")
    return 0


if __name__ == "__main__":
    sys.exit(main())
