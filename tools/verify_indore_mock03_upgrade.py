"""Check the Mock 03 items shown in the difficulty report are genuinely upgraded."""
from __future__ import annotations

import json
import math
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools" / "indore_mocks"))
import legacy_mcq_replacements  # noqa: E402

PREFIX = "window.ORBIT_MOCK_DATA = "
data_text = (ROOT / "src" / "mock-data.js").read_text(encoding="utf-8")
assert data_text.startswith(PREFIX)
data = json.loads(data_text[len(PREFIX):].rstrip().rstrip(";"))
bank = data["bank"]

# Derive the seating count independently from the item payload.
all_adjacent = 10 * 2 * math.perm(9, 5)
c_at_an_end = 2 * 9 * 2 * math.perm(8, 4)
correct_mcq = all_adjacent - c_at_an_end
assert (all_adjacent, c_at_an_end, correct_mcq) == (302400, 60480, 241920)

mcq = bank["ind1-mcq-06"]
assert "A and B must sit in consecutive seats" in mcq["prompt"]
assert "C must occupy neither end seat" in mcq["prompt"]
assert mcq["difficulty"] == "Moderate"
assert len(mcq["options"]) == 4 and len(set(mcq["options"])) == 4
assert int(mcq["options"][mcq["answer"]]) == correct_mcq
assert "302400 - 60480 = 241920" in mcq["explanation"]

# The builder's durable replacement must reproduce every checked field.
rebuilt = {"id": "ind1-mcq-06"}
legacy_mcq_replacements.apply([rebuilt], paper=1)
for field in ("topic", "difficulty", "prompt", "explanation", "shortcut", "trap"):
    assert mcq[field] == rebuilt[field], f"built Mock 03 MCQ differs from its replacement source: {field}"
assert set(mcq["options"]) == set(rebuilt["options"]), "balanced options differ from the replacement source"
assert mcq["options"][mcq["answer"]] == rebuilt["options"][rebuilt["answer"]], "balanced key differs from the replacement source"

# Re-derive the sixth power-sum using the equation satisfied by each root.
# For r^2 = 7r - 1, S_n = 7*S_(n-1) - S_(n-2), with S_0=2 and S_1=7.
power_sums = [2, 7]
for _ in range(2, 7):
    power_sums.append(7 * power_sums[-1] - power_sums[-2])
sa = bank["ind1-sa-09"]
assert "α⁶ + β⁶" in sa["prompt"]
assert sa["answerText"] == str(power_sums[6]) == "103682"
assert sa["difficulty"] == "Moderate"
assert "S₆ = 103682" in sa["explanation"]

# The standalone app is the published artifact, so source-only corrections are
# insufficient: pin both revised prompts in the embedded production page too.
html = (ROOT / "index.html").read_text(encoding="utf-8")
marker = "window.ORBIT_MOCK_DATA ="
position = html.index(marker) + len(marker)
while html[position].isspace():
    position += 1
published, _ = json.JSONDecoder().raw_decode(html, position)
for qid, fields in (("ind1-mcq-06", ("prompt", "options", "answer")),
                    ("ind1-sa-09", ("prompt", "answerText"))):
    for field in fields:
        assert published["bank"][qid][field] == bank[qid][field], (
            f"{qid}.{field} differs between source and published index.html"
        )

print("Mock 03 sampled QA items and published page are upgraded; answers independently re-derived.")
