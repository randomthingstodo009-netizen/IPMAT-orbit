"""Practie sets are practice; only whole-section papers belong to Sectional.

Background: `kind` originally meant "how this paper runs" -- a timed sectional
versus a quick drill -- and an earlier migration (move_sectional_to_practice.py)
kept `kind: 'sectional'` on the 47 QA papers it moved into Practice precisely
because they were still timed 30-question papers.

Later, the Sectional tab started reading `kind` as "this paper belongs to me",
so every timed paper on a practice shelf appeared in two places. By the time this
was noticed the tab was listing 83 papers, 70 of which were topic drills:

    65 QA   topic mocks (16 Arithmetic, 16 Geometry, 15 Algebra, ...)
    12 VARC topic+whole-section
    6  SA topics

This module applies one rule, stated as the user did: **a sectional mock is a
whole section; everything else is practice**. A group that holds whole-section
papers keeps `kind: 'sectional'`; every other group's sets become
`kind: 'practice'`.

    python3 tools/practice_not_sectional.py           # write
    python3 tools/practice_not_sectional.py --check    # report only
"""

from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
TARGET = ROOT / "src" / "mock-data.js"
PREFIX = "window.ORBIT_MOCK_DATA = "

# The only practice groups whose papers cover a whole exam section and are
# therefore genuinely sectionals the Sectional tab should offer.
WHOLE_SECTION_GROUPS = {
    "Sectional Mocks",                    # six 30-question QA sectionals
    "IPMAT Indore VARC — Exam Standard",  # five 45-question VARC papers
    "VARC Sectionals — Starter",          # six 45-question VARC papers
    "IPMAT Indore VARC — 2025–26 pattern",  # two 45-question VARC papers
}


def load():
    raw = TARGET.read_text(encoding="utf-8")
    assert raw.startswith(PREFIX)
    body = raw[len(PREFIX):].rstrip()
    assert body.endswith(";")
    return json.loads(body[:-1])


def offenders(data):
    """Every set on a practice shelf that claims to be a sectional."""
    out = []
    for entry in data["practice"]:
        for group in entry.get("groups", []):
            if group["group"] in WHOLE_SECTION_GROUPS:
                continue
            for item in group.get("items", []):
                if item.get("kind") == "sectional":
                    out.append((entry["stream"], group["group"], item["id"], item["title"]))
    return out


def main():
    data = load()
    found = offenders(data)
    if "--check" in sys.argv:
        for stream, group, qid, title in found:
            print("  %-5s %-30s %s" % (stream, group, title[:48]))
        print("\n%d practice sets still flagged sectional" % len(found))
        return 1 if found else 0

    for entry in data["practice"]:
        for group in entry.get("groups", []):
            if group["group"] in WHOLE_SECTION_GROUPS:
                continue
            for item in group.get("items", []):
                if item.get("kind") == "sectional":
                    item["kind"] = "practice"

    TARGET.write_text(
        PREFIX + json.dumps(data, indent=2, ensure_ascii=False) + ";\n", encoding="utf-8"
    )
    print("re-flagged %d practice sets as practice" % len(found))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
