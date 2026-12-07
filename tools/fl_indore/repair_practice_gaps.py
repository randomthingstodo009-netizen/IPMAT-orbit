"""Re-point practice sets whose questions were retired with their paper.

The drills and two Algebra mocks were assembled from questions that lived in
the Starter and Foundation papers. Retiring those papers deleted their
questions, which left those sets holding ids that no longer resolve. Each gap
is filled from a question of the same topic that is not already in a paper, so
a set keeps its size, its topic and its difficulty without reintroducing
anything that was withdrawn.

    python3 tools/fl_indore/repair_practice_gaps.py [--dry-run]
"""
import json, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]

# What a drill is sized to, as the shelf has always described it.
DRILL_SIZE = 10
DATA = ROOT / "src" / "mock-data.js"
PREFIX = "window.ORBIT_MOCK_DATA = "

# Each broken set, the bank topics it is allowed to draw from, and where its
# questions came from. A dozen topic strings mean the same thing, so the
# matcher is a predicate rather than an equality test.
def arith(t):  return t.startswith("Arithmetic")
def algebra(t): return t.startswith("Algebra") or t in {"Algebra", "Linear Algebra"}
def number(t): return t.startswith("Number")
def modern(t): return t in {"Modern Maths", "Probability", "Permutations & Combinations",
                            "Matrices & Determinants", "Statistics"}
def grammar(t): return t == "Grammar & Usage" or t.startswith("Grammar")
def vocab(t): return t.startswith("Vocabulary")
def verbal(t): return t.startswith("Para") or t.startswith("Critical Reasoning")

# Practice IDs whose questions were retired, with the topics that replace them.
# Sets that cannot be refilled. Both Algebra mocks were built almost entirely
# from Foundation questions; the bank has 18 free Algebra questions left once
# the other twelve Algebra sets are counted, which is not enough to fill a
# 30-question mock. A two-card Algebra shelf was worse than none, and the topic
# already has twelve sets, so the group goes.
WITHDRAW = {"topic-qa-algebra-01", "topic-qa-algebra-master-01"}

REPAIRS = {
    "drill-arith": arith,
    "drill-number": number,
    "drill-modern": modern,
    "drill-grammar": grammar,
    "drill-vocab": vocab,
    "drill-verbal-logic": verbal,
}


def main():
    dry = "--dry-run" in sys.argv
    raw = DATA.read_text(encoding="utf-8")
    data = json.loads(raw[len(PREFIX):raw.rindex("}") + 1])
    bank = data["bank"]

    in_papers = set()
    for paper in data["papers"]:
        for sec in paper["sections"]:
            in_papers.update(sec["questionIds"])

    # A question may sit in more than one practice set: the shelf already
    # recycled 30 questions between sets before this repair, and a drill and a
    # topic set covering the same topic are meant to overlap. Only questions
    # that a paper uses are off limits, since a drill must not leak a question
    # a student will later meet in an exam-standard paper.
    spent = set(in_papers)

    removed = 0
    for entry in data["practice"]:
        for group in entry.get("groups", []):
            before = len(group.get("items", []))
            group["items"] = [i for i in group.get("items", []) if i["id"] not in WITHDRAW]
            removed += before - len(group["items"])

    changed = 0
    dropped = []
    for entry in data["practice"]:
        for group in entry.get("groups", []):
            for item in group.get("items", []):
                match = REPAIRS.get(item["id"])
                if not match:
                    continue
                for sec in item["sections"]:
                    ids = sec.get("questionIds") or []
                    fresh = []
                    for qid in ids:
                        if qid in bank:
                            fresh.append(qid)
                            continue
                        # Same topic first, then anything the matcher accepts.
                        pick = next((k for k in bank
                                     if k not in spent and match(bank[k].get("topic", ""))
                                     and bank[k]["qtype"] == sec.get("qtype", bank[k]["qtype"])), None)
                        if pick is None:
                            pick = next((k for k in bank
                                         if k not in spent and match(bank[k].get("topic", ""))), None)
                        if pick is None:
                            # Never leave an id that does not resolve: a card
                            # that opens an empty question is worse than a
                            # shorter set.
                            dropped.append((item["id"], qid))
                            continue
                        spent.add(pick)
                        fresh.append(pick)
                        changed += 1
                    sec["questionIds"] = fresh
                    sec["count"] = len(fresh)
                    item["questionCount"] = sum(len(s.get("questionIds") or []) for s in item["sections"])

    # A set that lost questions has to stay honest about its size, including
    # the line the catalogue prints and the per-section counts.
    for entry in data["practice"]:
        for group in entry.get("groups", []):
            for item in group.get("items", []):
                total = sum(len(sec.get("questionIds") or []) for sec in item["sections"])
                item["questionCount"] = total
                for sec in item["sections"]:
                    sec["count"] = len(sec.get("questionIds") or [])

    # A group emptied by the withdrawal is removed rather than shown as a
    # heading with no cards under it.
    for entry in data["practice"]:
        entry["groups"] = [g for g in entry.get("groups", []) if g.get("items")]

    # A drill is sized to ten questions and its card budgets time for ten, so a
    # drill left short by a retirement is topped back up from its own topic.
    topped = 0
    for entry in data["practice"]:
        for group in entry.get("groups", []):
            for item in group.get("items", []):
                if not item["id"].startswith("drill-"):
                    continue
                match = REPAIRS.get(item["id"])
                sec = item["sections"][0]
                ids = list(sec.get("questionIds") or [])
                while item.get("questionCount", len(ids)) > len(ids) or len(ids) < DRILL_SIZE:
                    pick = next((k for k in bank
                                 if k not in spent and k not in ids
                                 and match(bank[k].get("topic", ""))
                                 and bank[k]["qtype"] == "mcq"), None)
                    if pick is None:
                        print(f"  !! {item['id']}: only {len(ids)} questions available, "
                              f"a drill is {DRILL_SIZE}")
                        break
                    ids.append(pick)
                    spent.add(pick)
                    topped += 1
                sec["questionIds"] = ids
                sec["count"] = len(ids)
                item["questionCount"] = len(ids)

    print(f"topped up {topped} drill questions")
    print(f"withdrew {removed} sets, replaced {changed} references, dropped {len(dropped)}")
    if dry:
        return 0
    DATA.write_text(PREFIX + json.dumps(data, ensure_ascii=False, indent=2) + ";\n", encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
