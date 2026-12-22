"""Independently re-derive the 31 upgraded legacy Indore short-answer keys.

The builders store answers alongside their prompts; this check computes each
answer again from the scenario and conditions, rather than trusting those
stored values. Run after build_papers.py.
"""
from __future__ import annotations

import json
from fractions import Fraction as F
from pathlib import Path

DATA = Path(__file__).resolve().parents[1] / "src" / "mock-data.js"
PREFIX = "window.ORBIT_MOCK_DATA = "


def power_sum(n: int) -> int:
    """Compute alpha^n + beta^n from the printed quadratic's root sum/product."""
    values = [2, 7]
    for _ in range(2, n + 1):
        values.append(7 * values[-1] - values[-2])
    return values[n]


# IDs and independently recomputed answers. Keep the arithmetic in terms of
# the figures printed in each replacement stem so a changed key is caught.
expected = {
    # Mock 03
    "ind1-sa-01": 10,  # 1000*1.25*.9*.8 = 900; 10% loss
    "ind1-sa-05": (18 * 26 - 18 * 24 + 19 + 31 - 8) // 2,
    "ind1-sa-06": (3 - F(12, 60)) / (F(1, 60) + F(1, 120)),
    "ind1-sa-08": 5 * F(94 * 5 - 136 * 2, 3 * 5 - 2 * 2) -
                   2 * F(3 * 136 - 2 * 94, 3 * 5 - 2 * 2),
    "ind1-sa-09": power_sum(6),
    # Mock 04
    "ind2-sa-01": F(400, F(4, 5)) - F(400, F(5, 4)),
    "ind2-sa-05": F(15 * 2 + 123 - 7, 2),
    "ind2-sa-07": 2 * (F(310, 60) - F(10, 60)) / (F(1, 12) + F(1, 18)),
    "ind2-sa-09": (10**2 - 2 * 1) ** 2 - 2 * 1**4,
    # Mock 05
    "ind3-sa-01": F(600, F(40, 100) - F(20, 100)),
    "ind3-sa-05": F(64, F(8, 100) ** 2),
    "ind3-sa-06": (59 - 41),
    "ind3-sa-08": 4 * 12 + 3 * 15,
    # Mock 06
    "ind6-sa-04": F(600, F(20, 100) - F(10, 100)),
    "ind6-sa-05": F(310, F(331, 1000) - F(30, 100)),
    "ind6-sa-07": 2 * (F(265 - 15, 60) / (F(1, 24) + F(1, 36))),
    "ind6-sa-08": 2 * 12 + 5 * 15,
    "ind6-sa-09": (5**2 - 2 * 3) ** 2 - 2 * 3**2,
    "ind6-sa-11": F(9 * 12, 2) * F(84, 9 + 12 + 15) ** 2,
    # Mock 07
    "ind7-sa-03": F(40 * 3, 4) * F(2, 3) - F(40, 4),
    "ind7-sa-04": (2**2 - 1) * 100,
    "ind7-sa-09": 360 // (180 // 6),
    "ind7-sa-10": (4 // 2 + 1) * (3 // 2 + 1) * (2 // 2 + 1) - 1,
    # Mock 08
    "ind8-sa-01": 1240 - 1240 * F(3, 4) * F(4, 5),
    "ind8-sa-02": F(48, 1) / F(8, 100) ** 2,
    "ind8-sa-03": 10,  # derived below by the parallel-chord relation
    "ind8-sa-05": ((-3 + 1) ** 2 - 2) + ((2**2 - 2) + 1),
    # Mock 10
    "ind10-sa-01": 7 * 20 - 6 * 16,
    "ind10-sa-02": F(900, F(5, 4) * F(9, 10)),
    "ind10-sa-03": (1 / F(1, 2)) * (1 / F(1, 4)) / 2,
    "ind10-sa-04": F(2160, F(9, 10) * F(8, 10)),
}

# The chord question: r² = 8² + d² = 6² + (d+2)², so d=6 and r=10.
assert len(expected) == 31, len(expected)
raw = DATA.read_text(encoding="utf-8")
assert raw.startswith(PREFIX), "mock-data.js payload prefix changed"
data = json.loads(raw[len(PREFIX):].rstrip().rstrip(";"))
bank = data["bank"]

errors = []
for qid, answer in expected.items():
    item = bank.get(qid)
    if item is None:
        errors.append(f"{qid}: missing from mock-data.js")
        continue
    if item.get("answerText") != str(int(answer)):
        errors.append(f"{qid}: stored {item.get('answerText')!r}, recomputed {answer}")
    if item.get("difficulty") != "Moderate":
        errors.append(f"{qid}: replacement difficulty is {item.get('difficulty')!r}, expected Moderate")

if errors:
    raise SystemExit("\n".join(errors))
print(f"{len(expected)} upgraded short-answer keys independently re-derived; all agree.")
