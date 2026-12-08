"""Splice the rewritten sets into src/mock-data.js.

The rewrite keeps every existing question id. That is deliberate: practice-set
records list their questions by id, the repaired-gap tool matches on ids, and
progress records on the live site are keyed by them. So a rewrite means "same
id, new question", not "delete and re-add" - the set keeps its slot in the
shelf, its duration, its negative marking and the user's history, and only the
content changes.

What this does, in order:

  1. loads the data object out of mock-data.js;
  2. builds each registered paper and runs the full verify gate on it, refusing
     to write anything if a single item fails;
  3. deletes the old bank entries whose id carries the paper's prefix;
  4. inserts the new items under the same ids;
  5. rewrites each set's questionIds to the builder's ordering, so the short
     answers land where the builder placed them;
  6. writes the file back through the same text splice the rest of tools/ uses,
     leaving the surrounding JavaScript untouched.

`--check` runs steps 1, 2 and a dry run of 3-5, reporting what would change.
"""
from __future__ import annotations

import argparse
import importlib
import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
if str(HERE) not in sys.path:
    sys.path.insert(0, str(HERE))

DATA_PATH = HERE.parent.parent / "src" / "mock-data.js"
PRE = r"window\.ORBIT_MOCK_DATA\s*=\s*(\{.*\})\s*;?\s*$"

# (module, paper, practice-set id) - one row per set being rewritten.
REGISTRY: list[tuple[str, int, str]] = [
    ("lin_part1", 1, "topic-qa-algebra-lin-01"),
    ("lin_part1", 2, "topic-qa-algebra-lin-02"),
    ("quad", 1, "topic-qa-algebra-quad-01"),
    ("quad", 2, "topic-qa-algebra-quad-02"),
    ("ineq", 1, "topic-qa-algebra-ineq-01"),
    ("ineq", 2, "topic-qa-algebra-ineq-02"),
    ("log", 1, "topic-qa-algebra-log-01"),
    ("log", 2, "topic-qa-algebra-log-02"),
    ("seq", 1, "topic-qa-algebra-seq-01"),
    ("seq", 2, "topic-qa-algebra-seq-02"),
    ("fun", 1, "topic-qa-algebra-fun-01"),
    ("fun", 2, "topic-qa-algebra-fun-02"),
    ("master", 1, "topic-qa-algebra-master-02"),
    ("geo_tri", 1, "topic-qa-geo-tri-01"),
    ("geo_tri", 2, "topic-qa-geo-tri-02"),
    ("geo_cir", 1, "topic-qa-geo-cir-01"),
    ("geo_cir", 2, "topic-qa-geo-cir-02"),
    ("geo_poly", 1, "topic-qa-geo-poly-01"),
    ("geo_poly", 2, "topic-qa-geo-poly-02"),
    ("geo_coord", 1, "topic-qa-geo-coord-01"),
    ("geo_coord", 2, "topic-qa-geo-coord-02"),
    ("geo_m2", 1, "topic-qa-geo-m2-01"),
    ("geo_m2", 2, "topic-qa-geo-m2-02"),
    ("geo_m3", 1, "topic-qa-geo-m3-01"),
    ("geo_m3", 2, "topic-qa-geo-m3-02"),
    ("geo_trig", 1, "topic-qa-geo-trig-01"),
    ("geo_trig", 2, "topic-qa-geo-trig-02"),
    ("geo_master", 1, "topic-qa-geo-master-01"),
    ("geo_master", 2, "topic-qa-geo-master-02"),
    ("drills", 1, "drill-algebra"),
    ("drills", 2, "drill-modern"),
]

# Drills are ten items, not thirty, and have no short answers. A module says so
# with EXPECT = (items, short_answers); everything else is a topic mock.
DRILL_SETS = {"drill-algebra", "drill-modern"}
# Master mocks are the cumulative papers: 20 MCQ + 10 SA, interleaved a short
# answer every third question. Two of them now - algebra and geometry - so the
# rule keys on the family name rather than on a single set id.
MASTER_SETS = re.compile(r"^topic-qa-(?:algebra|geo)-master-")


def load():
    src = DATA_PATH.read_text()
    m = re.search(PRE, src, re.S)
    if not m:
        raise SystemExit("could not find the data object in mock-data.js")
    return src, m.start(1), m.end(1), json.loads(m.group(1))


def find_set(data, set_id):
    """Practice records live under data['practice'] -> groups -> items."""
    for stream in data["practice"]:
        for group in stream.get("groups", []):
            for item in group.get("items", []):
                if item["id"] == set_id:
                    return item
    return None


def build_all():
    papers = {}
    for module_name, paper, set_id in REGISTRY:
        mod = importlib.import_module(module_name)
        fn = getattr(mod, "mock%02d" % paper)
        items, builder = fn()
        papers[set_id] = (items, builder)
    return papers


def main(argv=None) -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true", help="report without writing")
    args = ap.parse_args(argv)

    src, start, end, data = load()
    bank = data["bank"]

    # ---- 1. gate: never write a paper that has not passed verify ---------- #
    import verify
    papers = build_all()
    for set_id, (items, builder) in papers.items():
        want = (10, 0) if set_id in DRILL_SETS else (30, 10 if MASTER_SETS.match(set_id) else 5)
        verify.check_structure(set_id, items, *want)
        verify.check_solver(set_id, items)
        if builder.filler:
            verify.fail(set_id, f"{builder.filler} fallback distractors")
        print(f"{set_id}: {len(items)} items, {builder.filler} fallback")
    if verify.failures:
        print(f"\n{len(verify.failures)} gate failures - nothing written")
        for f in verify.failures:
            print("  -", f)
        return 1

    # ---- 2. swap the bank entries ---------------------------------------- #
    # Only the ids this paper actually re-authors are replaced. A prefix sweep
    # looks tidier and is wrong: topic-qa-algebra-master-02 borrows alg-lin-m1-q26
    # and q27 from these papers, so deleting "everything with the prefix" would
    # break a set that has not been rewritten yet. Leftovers are reported, not
    # silently removed.
    replaced = 0
    for set_id, (items, builder) in papers.items():
        prefix = builder.prefix
        mine = {it["id"] for it in items}
        for it in items:
            if it["id"] in bank:
                replaced += 1
            bank[it["id"]] = it
        leftover = sorted(
            k for k in bank
            if (k == prefix or k.startswith(prefix + "-")) and k not in mine
        )
        if leftover:
            # An old id whose only reference was this set is dead weight: the
            # set's questionIds have just been rewritten, so nothing can reach
            # it any more. It survived the prefix sweep above only because the
            # sweep is per-set and the check is per-bank; distinguish the two
            # cases rather than reporting both as "still referenced".
            referenced = {
                q for stream in data["practice"] for group in stream.get("groups", [])
                for item in group.get("items", [])
                for sec in item.get("sections", []) for q in sec.get("questionIds", [])
            }
            orphaned = [k for k in leftover if k not in referenced]
            kept = [k for k in leftover if k in referenced]
            for k in orphaned:
                del bank[k]
            if orphaned:
                print(f"{set_id}: {len(orphaned)} orphaned ids removed "
                      f"(replaced by -sNN short answers): {', '.join(orphaned)}")
            if kept:
                print(f"{set_id}: {len(kept)} ids left in place (still referenced "
                      f"elsewhere): {', '.join(kept)}")
        print(f"{set_id}: {len(items)} items replaced in place")

    # ---- 3. rewire each set's question order ----------------------------- #
    touched = []
    for set_id, (items, builder) in papers.items():
        rec = find_set(data, set_id)
        if rec is None:
            print(f"  ! {set_id} is not on the practice shelf - bank only")
            continue
        if set_id in DRILL_SETS:
            from drills import drill_record
            order = drill_record(builder, set_id, rec)["sections"][0]["questionIds"]
        else:
            # The master mock is 20 MCQ + 10 SA; the topic mocks are 25 + 5.
            # A short answer every third question either way.
            want_sa = 10 if MASTER_SETS.match(set_id) else 5
            slots = ((2, 5, 8, 11, 14, 17, 20, 23, 26, 29) if want_sa == 10
                     else (5, 10, 15, 20, 25))
            order = builder.record(
                set_id, rec["title"], rec.get("subtopicGroup", ""), rec.get("note", "")
                , want_sa=want_sa, sa_slots=slots
            )["sections"][0]["questionIds"]
        if len(rec["sections"]) != 1:
            print(f"  ! {set_id} has {len(rec['sections'])} sections; updating the first only")
        before = rec["sections"][0]["questionIds"]
        rec["sections"][0]["questionIds"] = order
        rec["questionCount"] = len(order)
        touched.append((set_id, len(before), len(order)))
        print(f"{set_id}: rewired {len(before)} -> {len(order)} question ids")

    # ---- 4. sanity: every referenced id exists ---------------------------- #
    missing = []
    for stream in data["practice"]:
        for group in stream.get("groups", []):
            for item in group.get("items", []):
                for sec in item.get("sections", []):
                    for q in sec.get("questionIds", []):
                        if q not in bank:
                            missing.append((item["id"], q))
    if missing:
        print(f"\n{len(missing)} dangling references, refused to write")
        for row in missing[:10]:
            print("  -", row)
        return 1

    print(f"\nbank: {len(bank)} items, {replaced} replaced in place, {len(touched)} sets rewired")

    if args.check:
        print("--check: nothing written")
        return 0

    payload = json.dumps(data, ensure_ascii=False, indent=2)
    DATA_PATH.write_text(src[:start] + payload + src[end:])
    print(f"wrote {DATA_PATH}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
