"""Independently verify the revised standalone items in QA papers 07/08/10/12."""
from __future__ import annotations

from fractions import Fraction as F
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import rohtak_standard as RS
import sectional_qa_indore as QA


def item(paper: int, question: int):
    qid = f"sec-qa-m{paper}-q{question:02d}"
    found = next(q for q in QA.as_bank_items(paper) if q["id"] == qid)
    return found, found["options"][found["answer"]]


# Paper 07 Q26: two-set inclusion-exclusion, exactly-one count.
q, answer = item(7, 26)
exactly_one = 240 // 5 + 240 // 6 - 2 * (240 // 30)
assert answer == str(exactly_one) == "72"
assert RS.rigor(q, "qa") < RS.HARD_CUT["qa"]

# Paper 08 Q7: derive A's rate, account for each work phase, then verify A's
# final time against the remaining fraction of one job.
q, answer = item(8, 7)
a_rate = F(1, 12) - F(1, 30)
remaining = 1 - F(6, 12) - 4 * a_rate - F(3, 30)
assert a_rate == F(1, 20) and remaining == F(1, 5)
assert answer == str(remaining / a_rate) == "4"
assert RS.rigor(q, "qa") >= RS.HARD_CUT["qa"]

# Paper 10 Q24: geometric-series eventual win, conditional decisive outcome,
# and complement of three consecutive draws.
draw = 1 - F(1, 2) - F(1, 4)
eventual_a = F(1, 2) / (1 - draw)
conditional_a = F(1, 2) / (F(1, 2) + F(1, 4))
decided_by_three = 1 - draw**3
q, answer = item(10, 24)
assert (eventual_a, conditional_a, decided_by_three) == (F(2, 3), F(2, 3), F(63, 64))
assert answer == "2/3, 2/3, 63/64"
assert RS.rigor(q, "qa") >= RS.HARD_CUT["qa"]

# Paper 12 Q22: the existing independent draft verifier re-derives this key;
# check its exported key here too, after the answer's format has been rotated.
q, answer = item(12, 22)
overlap = 40 // 2
union = 40 + 35 - overlap
assert answer == f"{F(40 + 35 - 2 * overlap, union)} and {80 - union}" == "7/11 and 25"
assert RS.rigor(q, "qa") >= RS.HARD_CUT["qa"]

print("four revised sectional items: independent answers and rigor checks passed")
