"""Rebuild the two practice mocks from their source modules.

The hand-assembled paper records used to be the only copy of these two papers,
which made every content fix a two-step edit: change the module, then remember
to change the record. This writes both from `p3.py` / `p4.py` in one go and
refuses to write anything if a paper fails the house rules in `rebuild.py`.

    python3 tools/fl_indore/rebuild_exam_mocks.py

The previous-year papers are not touched here: they belong to
`tools/pypapers/build.py` and are regenerated from that side.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent.parent
sys.path.insert(0, str(ROOT / "tools"))

from fl_indore import rebuild  # noqa: E402

DATA_PATH = ROOT / "src" / "mock-data.js"
PREFIX = "window.ORBIT_MOCK_DATA = "


def main() -> int:
    src = DATA_PATH.read_text()
    payload = json.loads(src[len(PREFIX):src.rindex("}") + 1])

    problems = rebuild.replace_papers(payload, [rebuild.p3, rebuild.p4])
    if problems:
        # Nothing is written on failure, so a bad edit cannot reach the site.
        print("\n".join(problems))
        return 1

    rebuild.write_bank(payload, DATA_PATH)
    papers = [p for p in payload["papers"] if p["patternKey"] == "indore"]
    practice = [p for p in papers if "previous year" not in p["exam"].lower()]
    print("practice mocks:", [p["id"] for p in practice])
    print("indore papers:", len(papers), "| bank items:", len(payload["bank"]))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
