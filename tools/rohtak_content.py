"""Gate the content faults that shape checks cannot see.

`rohtak_standard.py` counts sections, topics and block ranges. Every one of
those checks passed on a build where:

* three quarters of the QA answer key sat on option A, so answering "A" to
  everything scored 25 out of 40;
* eleven analogy questions offered their own stem pair as the answer;
* two improve-the-sentence items had nothing to improve.

Those are content faults, not shape faults, and counting cannot catch them.
This gate fails the build instead:

    python3 tools/rohtak_content.py           # check
    python3 tools/rohtak_content.py --items   # list every offending item
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from collections import Counter

ROOT = __import__("pathlib").Path(__file__).resolve().parent.parent
DATA = ROOT / "src" / "mock-data.js"
PAPERS = ("rohtak-04", "rohtak-05", "rohtak-06")

# No single option position may hold more than this share of a section's key.
# An even split is 25%; allowing 33% covers the off-by-one that rounding gives
# a section of 40 split four ways (and a few items exempted from rotation).
MAX_KEY_SHARE = 1 / 3


def load():
    raw = DATA.read_text(encoding="utf-8")
    start = raw.index("{", raw.index("window.ORBIT_MOCK_DATA"))
    return json.loads(raw[start: raw.rstrip().rindex("}") + 1])


def norm(text) -> str:
    return re.sub(r"[^a-z0-9]", "", str(text).lower())


def paper_items(data, pid):
    paper = next(p for p in data["papers"] if p["id"] == pid)
    return paper, {s["key"]: [data["bank"][q] for q in s["questionIds"]
                             if q in data["bank"]]
                   for s in paper["sections"]}


def check_keys(data):
    """The answer key must not sit on one option position."""
    problems = []
    for pid in PAPERS:
        _, by_section = paper_items(data, pid)
        for key, items in by_section.items():
            if not items:
                continue
            counts = Counter(it.get("answer") for it in items)
            worst = max(counts.values())
            share = worst / len(items)
            if share > MAX_KEY_SHARE:
                d = counts.most_common(1)[0][0]
                problems.append(
                    f"{pid}/{key}: key '{'ABCD'[d] if isinstance(d, int) else d}' "
                    f"holds {worst}/{len(items)} = {share:.0%} (max "
                    f"{MAX_KEY_SHARE:.0%}); a candidate answering it blindly "
                    f"scores {worst}/{len(items)}")
    return problems


def check_self_answering(data):
    """No item may offer its own stem as an option."""
    problems = []
    for pid in PAPERS:
        _, by_section = paper_items(data, pid)
        for key, items in by_section.items():
            for it in items:
                topic = (it.get("topic") or "").lower()
                prompt = it.get("prompt") or ""
                opts = [norm(o) for o in (it.get("options") or [])]
                if "analog" in topic:
                    m = re.search(r"[\u201c\"']([^\u201d\"']{3,60})[\u201d\"']", prompt)
                    if m and norm(m.group(1)) in opts:
                        problems.append(f"{pid}/{key} {it.get('id')}: analogy offers "
                                        f"its own stem {m.group(1)!r}")
                if "grammar" not in topic:
                    continue
                # an improve-the-sentence item may quote the unchanged sentence
                # only if a no-change option exists and is keyed
                has_no_change = any(
                    re.match(r"^no (improvement|change|correction)", str(o).strip(), re.I)
                    for o in (it.get("options") or []))
                if has_no_change:
                    continue
                for q in re.findall(r"'([^']{12,200})'", prompt):
                    if norm(q) and norm(q) in opts:
                        problems.append(f"{pid}/{key} {it.get('id')}: asks to correct "
                                        f"a sentence already offered as an option")
                        break
    return problems


def check_verbal_has_no_arithmetic(data):
    """A number series belongs in LR, not in the verbal section."""
    problems = []
    for pid in PAPERS:
        _, by_section = paper_items(data, pid)
        for it in by_section.get("varc", []):
            prompt = it.get("prompt") or ""
            if re.search(r"\d+\s*,\s*\d+\s*,\s*\d+", prompt):
                problems.append(f"{pid}/varc {it.get('id')}: numeric sequence in "
                                f"the verbal section")
    return problems


def check_passage_length(data):
    """The agreed band: one 400-550 word passage per paper, six questions."""
    problems = []
    for pid in PAPERS:
        _, by_section = paper_items(data, pid)
        groups = {}
        for it in by_section.get("varc", []):
            passage = (it.get("passage") or "").strip()
            if passage:
                groups.setdefault(passage, []).append(it)
        if not groups:
            problems.append(f"{pid}/varc: no reading comprehension at all")
            continue
        for passage, qs in groups.items():
            words = len(passage.split())
            if not (400 <= words <= 550):
                problems.append(f"{pid}/varc: passage of {words} words is outside "
                                f"the agreed 400-550 band")
            if len(qs) != 6:
                problems.append(f"{pid}/varc: passage carries {len(qs)} questions, "
                                f"the paper asks 6")
    return problems


def check_no_duplicate_prompts(data):
    """The same question must not appear twice, in one paper or across papers."""
    problems = []
    owner = {}
    for pid in PAPERS:
        _, by_section = paper_items(data, pid)
        for key, items in by_section.items():
            for it in items:
                p = norm(it.get("prompt"))
                if not p:
                    continue
                if p in owner:
                    problems.append(f"{it.get('id')} repeats the question already "
                                    f"asked by {owner[p]}")
                else:
                    owner[p] = f"{pid}/{key} {it.get('id')}"
    return problems


CHECKS = (
    ("answer-key spread", check_keys),
    ("self-answering items", check_self_answering),
    ("arithmetic in the verbal section", check_verbal_has_no_arithmetic),
    ("reading passage band", check_passage_length),
    ("duplicate questions", check_no_duplicate_prompts),
)


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--items", action="store_true", help="list every offence")
    args = ap.parse_args()
    data = load()

    total = 0
    for name, fn in CHECKS:
        found = fn(data)
        total += len(found)
        status = "ok" if not found else f"{len(found)} PROBLEM(S)"
        print(f"{name:38s} {status}")
        limit = 40 if args.items else 8
        for line in found[:limit]:
            print(f"    {line}")
        if len(found) > limit:
            print(f"    ... and {len(found) - limit} more")

    if total:
        print(f"\n{total} content problem(s). Shape alone does not make a mock.")
        return 1
    print("\nno content problems")
    return 0


if __name__ == "__main__":
    sys.exit(main())
