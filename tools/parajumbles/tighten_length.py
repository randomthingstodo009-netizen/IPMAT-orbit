#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Third pass on register: bring every sentence inside the paper's band.

Measured on the five official 2026 items, sentences run 63-213 characters. The
second pass overshot into one- and two-word verdicts, which is a register the
paper never uses: its short sentences are still full clauses ("There is also
other ways to approach this question", "Nine to five is still alive. Sort of.").

This pass replaces every sentence below 62 characters with one of 65-110, and
every sentence below 75 where the surrounding paragraph can carry it. The
target is the paper's own distribution rather than a tidier one.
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


EDITS = [
    # ---------------- set 1
    (1, 3, 3, "The estimate is drawn from a population it no longer describes."),
    (1, 4, 3, "That is the most a procedure can do, and more than most attempt."),
    (1, 5, 3, "Journals publish the first and present it as the second."),
    (1, 6, 3, "A better fit does not answer it; an experiment or an anomaly does."),
    (1, 7, 3, "The argument at the edges is not what threatens a consensus."),
    (1, 8, 3, "Nothing about the observation itself changed in that year."),
    (1, 10, 3, "Reporting the number without the chain is not a simplification of it."),
    # ---------------- set 2
    (2, 2, 3, "It leaves the argument weaker than the confidence it is advanced with."),
    (2, 3, 2, "The redrawing is invisible to everyone standing inside the market."),
    (2, 4, 2, "That spiral is not a failure of competition but one of its results."),
    (2, 6, 2, "The gap records past negotiation as much as present prejudice."),
    (2, 8, 3, "Politics follows the concentration, and the aggregate case loses."),
    (2, 9, 3, "The category describes the cost of exclusion at a particular moment."),
    (2, 10, 2, "Whether growth arrives is the one thing neither side knows."),
    # ---------------- set 3
    (3, 1, 2, "An entry can be written only once the trail has had years to form."),
    (3, 2, 2, "Both can be faithful and neither can produce the same sentences."),
    (3, 3, 2, "Each addition to the clause answers a specific loss in court."),
    (3, 5, 2, "The argument about the case has been made before the reasoning starts."),
    (3, 7, 2, "What a reader notices is that the sentence has become harder to hold."),
    (3, 9, 2, "Absence from the record is not evidence of absence from the language."),
    (3, 10, 2, "It has moved the argument onto ground that it chose in advance."),
    # ---------------- set 4
    (4, 1, 2, "The technology is identical in the two cases and the outcome is not."),
    (4, 2, 2, "The defence and the objection describe a single property."),
    (4, 3, 2, "The context is the whole of what was actually being protected."),
    (4, 5, 2, "The disagreement is about which question the machine inferred."),
    (4, 6, 2, "The two cannot be separated, which is the whole of the difficulty."),
    (4, 7, 2, "Neither fact shows up anywhere in the engagement figures."),
    (4, 9, 2, "Maintenance loses that competition every time it is held."),
    (4, 10, 2, "The cost of change falls on whoever is willing to move first."),
    # ---------------- set 5
    (5, 1, 2, "The silence in an archive is data, not an absence of anything."),
    (5, 2, 2, "Elasticity is the whole trick, and precision is what breaks it."),
    (5, 3, 2, "The two cannot be separated by appointing a better manager."),
    (5, 5, 2, "Contests fill the archive and consensus leaves no trace in it."),
    (5, 6, 2, "The questions were the administration's, and they were never neutral."),
    (5, 7, 2, "The quiet failures stand, and nobody has a reason to look at them."),
    (5, 8, 2, "A ministry without specialists depends on whoever briefs the minister."),
    (5, 9, 2, "The questionnaire produced the undercount, and it was not an error."),
    (5, 10, 2, "Its authority depends on the custom continuing afterwards."),
    # ---------------- set 6
    (6, 1, 2, "The landlord collects the improvement and the tenants move out."),
    (6, 5, 2, "A district can lose its poorer residents without gaining a building."),
    (6, 8, 3, "Rehousing reproduces the buildings and loses the arrangements inside them."),
    # ---------------- set 7
    (7, 1, 2, "The clinic was already selecting for the people likely to have it."),
    (7, 5, 2, "Neither of the two results is wrong, and only one is reported."),
    (7, 6, 3, "The ranking provoked the selection that it then adjusts for."),
    (7, 7, 2, "The record stays much quieter than the experience it describes."),
    (7, 10, 2, "The number describes the queue, and the queue is a decision."),
    # ---------------- set 8
    (8, 1, 2, "A person persuaded of their own guilt has no record to offer."),
    (8, 2, 2, "Certainty is visible at the moment of deciding and severity is not."),
    (8, 4, 2, "Neither jury is being perverse, and the law has no answer to that."),
    (8, 5, 2, "It is the mechanism by which a general rule reaches particular facts."),
    (8, 6, 2, "The second task contaminates the first, and procedure knows it."),
    (8, 9, 2, "The counting is deliberate, and improving the ratio would end the right."),
    (8, 10, 2, "Capture is not corruption, and nobody has to be bribed for it."),
    # ---------------- set 9
    (9, 1, 3, "Nobody failed to care; caring was never a unit of account."),
    (9, 2, 2, "That is why the instrument was adopted, and why it does so little."),
    (9, 3, 2, "Size matters more than the number of reserves on the map."),
    (9, 4, 2, "The border was never the point, and the language of invasion hides it."),
    (9, 5, 2, "Each of those defences is individually justified and jointly harmful."),
    (9, 6, 3, "It never measured the thing that it was taken to be measuring."),
    (9, 7, 3, "The baseline is the policy; the trees are only the decoration."),
    (9, 8, 2, "It has already ended, however many individuals are still counted."),
    (9, 10, 2, "The weather is the occasion, and the least informative part of it."),
    # ---------------- set 10
    (10, 1, 2, "The instrument cannot tell the two cases apart, and does not try."),
    (10, 4, 2, "The second kind needs a marker who has judgement of their own."),
    (10, 5, 2, "It goes first in a busy quarter, before anything visible does."),
    (10, 6, 2, "The assignment widens a gap that it was never designed to touch."),
    (10, 7, 2, "The marking is the part of the cost that is not in the budget."),
    (10, 8, 2, "The cycle runs in both directions and settles nowhere."),
    (10, 9, 3, "The syllabus is a map of the exam, and the map is accurate."),
    (10, 10, 2, "The same behaviour is a discipline problem in one school and a referral in another."),
]


def main():
    sets = {}
    for mod in ("sets_01_05", "sets_06_10"):
        sets.update(load(mod).SETS)

    n = 0
    for sid, qi, k, new in EDITS:
        sets[sid]["items"][qi - 1]["correct"][k] = new
        n += 1

    import statistics
    lens = [len(s) for sid in sets for it in sets[sid]["items"] for s in it["correct"]]
    spreads = []
    for sid in sets:
        for it in sets[sid]["items"]:
            L = [len(s) for s in it["correct"]]
            spreads.append(max(L) - min(L))
    print("applied %d replacements" % n)
    print("sentence length: min %d  median %d  max %d   (paper 63 / 130 / 213)"
          % (min(lens), statistics.median(lens), max(lens)))
    print("spread: median %.0f  min %d  (paper median 84, min 47)"
          % (statistics.median(spreads), min(spreads)))

    import serialize_sets as S
    for lo, hi, fname, doc in (
            (1, 5, "sets_01_05.py", "Paragraph-jumble authoring record, sets 1-5."),
            (6, 10, "sets_06_10.py", "Paragraph-jumble authoring record, sets 6-10.")):
        sub = {k: v for k, v in sets.items() if lo <= k <= hi}
        (HERE / fname).write_text(
            S.emit(sub, doc + "\n\nGenerated by serialize_sets.py; edit the data, not this file.\n"
                              "Sentences are stored in CORRECT order; p is assigned by rebalance.py."),
            encoding="utf-8")
    print("rewrote both authoring files")
    return 0


if __name__ == "__main__":
    sys.exit(main())
