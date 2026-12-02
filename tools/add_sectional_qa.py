"""Merge the six sectional QA papers into src/mock-data.js.

Run `python3 tools/sectional_qa_indore.py --check --json` first: that proves
every prompt is new and every key is inside its own options. This script only
writes what that check has already approved.

The file is rewritten with `json.dumps(..., indent=2, ensure_ascii=False)`,
which reproduces the committed file byte for byte, so the diff contains the new
questions and nothing else. Running the script twice is a no-op.
"""

from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
TARGET = ROOT / "src" / "mock-data.js"
PAYLOAD = ROOT / "tools" / "sectional_qa_indore.json"
PREFIX = "window.ORBIT_MOCK_DATA = "


def load(path):
    raw = path.read_text(encoding="utf-8")
    assert raw.startswith(PREFIX), f"{path} does not start with {PREFIX!r}"
    body = raw[len(PREFIX):].rstrip()
    assert body.endswith(";")
    return json.loads(body[:-1])


def merge(data, payload):
    bank = data["bank"]
    added = updated = 0
    for paper in payload["papers"].values():
        for item in paper["items"]:
            qid = item["id"]
            if qid in bank:
                bank[qid] = item
                updated += 1
            else:
                bank[qid] = item
                added += 1

    stream = next(p for p in data["practice"] if p.get("stream") == "QA")
    label = payload["group"]["subtopicGroup"]
    groups = stream.setdefault("groups", [])

    # One chip for the six papers. Find the existing chip before creating it, so
    # re-running never duplicates the shelf.
    target = None
    for group in groups:
        if group.get("group") == payload["group"]["group"]:
            target = group
            break
    if target is None:
        target = {
            "group": payload["group"]["group"],
            "blurb": payload["group"]["blurb"],
            "items": [],
        }
        groups.append(target)
    target["blurb"] = payload["group"]["blurb"]

    by_id = {s["id"]: i for i, s in enumerate(target["items"])}
    for paper_no in sorted(payload["papers"], key=int):
        new_set = payload["papers"][paper_no]["set"]
        assert new_set["subtopicGroup"] == label
        if new_set["id"] in by_id:
            target["items"][by_id[new_set["id"]]] = new_set
        else:
            target["items"].append(new_set)

    # The chip must not be empty by accident, and every card must be complete.
    assert len(target["items"]) == len(payload["papers"])
    for s in target["items"]:
        assert s["questionCount"] == sum(sec["count"] for sec in s["sections"])
        assert len(s["sections"][0]["questionIds"]) == s["questionCount"]
        missing = [q for q in s["sections"][0]["questionIds"] if q not in bank]
        assert not missing, (s["id"], missing)
    return added, updated


def main():
    payload = json.loads(PAYLOAD.read_text(encoding="utf-8"))
    data = load(TARGET)
    before = len(data["bank"])
    added, updated = merge(data, payload)
    after = len(data["bank"])

    text = PREFIX + json.dumps(data, indent=2, ensure_ascii=False) + ";\n"
    TARGET.write_text(text, encoding="utf-8")
    print(f"bank {before} -> {after} (+{added} new, {updated} refreshed)")
    print(f"wrote {TARGET.relative_to(ROOT)} ({TARGET.stat().st_size:,} bytes)")


if __name__ == "__main__":
    main()
