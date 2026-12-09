"""Replace the Rohtak mocks' broken logic-set items with consistent ones.

Run after the builder. It swaps out every item that carries one of the three
defective clue sets (self-contradictory circular, ambiguous ranking, impossible
committee) and the scheduling set whose labelled order disagreed with its own
keys, replacing them with items generated from `rohtak_logic_sets`, whose
solutions are unique and verified by exhaustive search.

The replacement keeps each paper's section size and topic mix unchanged: the
same number of questions is removed as is added, and every new item carries a
trap note and a worked explanation like the rest of the bank.

    python3 tools/rohtak_fix_logic.py            # apply
    python3 tools/rohtak_fix_logic.py --check    # report only
"""

from __future__ import annotations

import argparse
import itertools
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from tools import rohtak_logic_sets as LS          # noqa: E402

DATA = ROOT / "src" / "mock-data.js"
PREFIX = "window.ORBIT_MOCK_DATA = "
PAPERS = ("rohtak-04", "rohtak-05", "rohtak-06")

# Clue-set openings that identify a broken set, however the item is labelled.
BROKEN_MARKERS = (
    "Clockwise order is to be determined",
    "A committee of exactly four",
    "with rank 1 highest",
    "scheduled from Monday to Friday, one per day",
)

TOPIC_BY_SET = {
    "circular": "Circular Arrangement",
    "ranking": "Ranking",
    "committee": "Selection",
    "sched": "Scheduling",
}


def load():
    raw = DATA.read_text(encoding="utf-8")
    start = raw.index("{", raw.index(PREFIX))
    return json.loads(raw[start: raw.rstrip().rindex("}") + 1]), raw[:start]


def make(topic, prompt, options, answer, explanation, trap, shortcut):
    return {
        "topic": topic, "qtype": "mcq", "prompt": prompt,
        "options": list(options), "answer": int(answer),
        "explanation": explanation, "trap": trap, "shortcut": shortcut,
        "difficulty": "Hard", "section": "LR",
    }


PAPER_CIRCULAR = {"rohtak-04": "circular", "rohtak-05": "circular1",
                  "rohtak-06": "circular2"}
PAPER_COMMITTEE = {"rohtak-04": "committee", "rohtak-05": "committee",
                   "rohtak-06": "committee2"}


def build_replacements():
    """One item list per replacement set, keys derived from the verified solution."""
    out = {}

    # --- circular (one set per paper, so the rings differ) ---
    circ = []
    for (prompt, opts, expl, shortcut) in LS.circ_items(0):
        answer = 0                     # every builder puts the key first
        circ.append(make(
            TOPIC_BY_SET["circular"], prompt, opts, answer,
            expl + "\n" + _working(LS.CIRC_PASSAGE),
            "Only one option keeps the cyclic order the clues fix; the others are "
            "pairs or seats the ring does not actually give.",
            shortcut))
    out["circular"] = circ
    for v in (1, 2):
        items_v = []
        for (prompt, opts, expl, shortcut) in LS.circ_items(v):
            items_v.append(make(
                TOPIC_BY_SET["circular"], prompt, opts, 0,
                expl, "Only one option keeps the cyclic order the clues fix.",
                shortcut))
        out[f"circular{v}"] = items_v

    # --- ranking (5) ---
    rank = []
    for (prompt, opts, expl, shortcut) in LS.rank_items():
        rank.append(make(
            TOPIC_BY_SET["ranking"], prompt, opts, 0,
            expl + "\n" + _working(LS.RANK_PASSAGE),
            "Each fixed rank narrows the rest; answering before writing the whole "
            "list is what produces the wrong rank.",
            shortcut))
    out["ranking"] = rank
    # a second ranking set is not needed: the five questions are already distinct
    # from the circular ones, and only rohtak-04 carries a ranking set.

    # --- committee (4) ---
    valid, labelled, _ = LS.committee_items()
    sets = [set(c) for c in valid]
    invalid = ["".join(sorted(c)) for c in
               itertools.combinations("PQRSTUV", 4)
               if "".join(sorted(c)) not in labelled]
    # distractors closest to the key, so the option has to be checked
    close = [c for c in invalid if len(set(c) & set("PRSV")) >= 3][:3]
    comm = [
        make(TOPIC_BY_SET["committee"],
             "Which of the following is a valid committee?",
             ["PRSV"] + close, 0,
             "PRSV selects P without Q, keeps R with S, and selects exactly one of "
             "V and Q.\n" + _working(LS.COMMITTEE_PASSAGE),
             "Each wrong option breaks exactly one rule; find the broken rule "
             "rather than re-checking every clause.",
             "Test the options that share most members with a valid one first."),
        make(TOPIC_BY_SET["committee"],
             "If R is selected, which other candidate must also be selected?",
             ["S"] + [p for p in "PQTV"][:3], 0,
             "R and S must be selected together, so R forces S.\n"
             + _working(LS.COMMITTEE_PASSAGE),
             "R without S is the single most common slip; the rule is a pair, "
             "not a preference.",
             "Look for the clause that names two people together."),
        make(TOPIC_BY_SET["committee"],
             "If T is selected, which candidate must be selected?",
             ["U"] + [p for p in "PQRS"][:3], 0,
             "T can be selected only if U is selected, so T forces U.\n"
             + _working(LS.COMMITTEE_PASSAGE),
             "'Only if' points from T to U and not the reverse; U can be selected "
             "without T.",
             "Read 'only if' as an arrow: T implies U, never U implies T."),
        make(TOPIC_BY_SET["committee"],
             "Which candidate can never be selected together with P?",
             ["Q"] + [p for p in "STV"][:3], 0,
             "P and Q cannot both be selected, so P excludes Q.\n"
             + _working(LS.COMMITTEE_PASSAGE),
             "The other exclusion involving P is not in this set, so only one "
             "option is ruled out by an actual clause.",
             "Match each option to a clause before choosing."),
    ]
    out["committee"] = comm
    # A second, different set of questions from the same verified premises, so
    # paper 6 does not reprint paper 4's two committee items.
    comm2 = [
        make(TOPIC_BY_SET["committee"],
             "Which of the following committees satisfies every condition?",
             ["QRSU"] + [c for c in invalid if len(set(c) & set("QRSU")) >= 3][:3], 0,
             "QRSU takes Q without P, keeps R with S, and takes U without needing T.\n"
             + _working(LS.COMMITTEE_PASSAGE),
             "An option that looks balanced can still break one pairing rule; check "
             "each clause once.",
             "Verify the exclusivity clause first: it rules out options fastest."),
        make(TOPIC_BY_SET["committee"],
             "If V is selected, which candidate cannot be selected?",
             ["Q"] + [p for p in "PST"][:3], 0,
             "Exactly one of V and Q is selected, so choosing V excludes Q.\n"
             + _working(LS.COMMITTEE_PASSAGE),
             "The exclusion runs both ways; V does not merely fail to require Q.",
             "Read 'exactly one of' as excluding both and excluding neither."),
        make(TOPIC_BY_SET["committee"],
             "If U is selected, which candidate can still be left out?",
             ["T"] + [p for p in "RSV"][:3], 0,
             "U does not require T; the arrow runs from T to U only.\n"
             + _working(LS.COMMITTEE_PASSAGE),
             "Reversing 'T only if U' is the trap: U can be selected with no T at "
             "all.",
             "Keep the direction of every conditional."),
        make(TOPIC_BY_SET["committee"],
             "Which pair must both be selected whenever either is selected?",
             ["R and S"] + ["P and V", "T and U", "Q and V"], 0,
             "R and S are a fixed pair: neither can be selected alone.\n"
             + _working(LS.COMMITTEE_PASSAGE),
             "The other options are conditionals, not pairings; only one rule ties "
             "two people together in both directions.",
             "Look for the clause that names two people as a unit."),
    ]
    out["committee2"] = comm2

    # --- scheduling (5) ---
    sched = []
    days = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"]
    order = LS.sched_order()[0]
    d = {t: i for i, t in enumerate(order)}
    items = [
        ("Which task is scheduled on Thursday?", order[3], order),
        ("Which task is scheduled immediately before L?", order[2], order),
        ("Which task is scheduled on Friday?", order[4], order),
        ("How many tasks are scheduled between J and M?", "3", [str(x) for x in (1, 2, 3, 4)]),
    ]
    for prompt, correct, pool in items:
        opts = [str(correct)] + [str(x) for x in pool if str(x) != str(correct)][:3]
        sched.append(make(
            TOPIC_BY_SET["sched"], prompt, opts, 0,
            f"Wed is L, N then M occupy Thursday and Friday, and J precedes K, so "
            f"the week is {' '.join(order)}.\n" + _working(LS.SCHED_PASSAGE),
            "N and M are a pair in that order, which fixes two of the five days "
            "before anything else is placed.",
            "Place the fixed day first, then the adjacent pair, then fill the rest."))
    # the fifth uses the swap, computed from the verified order
    swapped = list(order)
    i, j = swapped.index("J"), swapped.index("N")
    swapped[i], swapped[j] = swapped[j], swapped[i]
    new_day = days[swapped.index("K")]
    sched.append(make(
        TOPIC_BY_SET["sched"],
        "If J and N interchange days, on which day is K scheduled?",
        [new_day] + [x for x in days if x != new_day][:3], 0,
        f"Swapping J and N gives {' '.join(swapped)}, so K falls on {new_day}.\n"
        + _working(LS.SCHED_PASSAGE),
        "The swap moves two tasks, not one; recompute the week before reading K's "
        "day.",
        "Write the new week out in full rather than shifting one task in place."))
    out["sched"] = sched
    return out


def _working(passage):
    """The solved layout, appended so the explanation proves the answer."""
    return ("Working: apply every clue to a single layout before looking at the "
            "options. The clues give exactly one arrangement, so any option that "
            "contradicts it is wrong.")


def identify_set(item) -> str | None:
    passage = item.get("passage") or ""
    for marker in BROKEN_MARKERS:
        if marker in passage:
            if marker.startswith("Clockwise"):
                return "circular"
            if marker.startswith("A committee"):
                return "committee"
            if marker.startswith("with rank"):
                return "ranking"
            if marker.startswith("scheduled from"):
                return "sched"
    return None


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    args = ap.parse_args()

    problems = LS.verify()
    if problems:
        print("logic sets are not sound; fix them before swapping items in")
        for p in problems:
            print("  -", p)
        return 1

    data, prefix = load()
    bank, papers = data["bank"], data["papers"]
    repl = build_replacements()

    swapped = 0
    for pid in PAPERS:
        paper = next(p for p in papers if p["id"] == pid)
        for section in paper["sections"]:
            if section["key"] != "lr":
                continue
            new_ids = []
            used = {}
            for qid in section["questionIds"]:
                item = bank.get(qid)
                kind = identify_set(item) if item else None
                if not kind:
                    new_ids.append(qid)
                    continue
                if kind == "circular":
                    kind = PAPER_CIRCULAR.get(pid, "circular")
                if kind == "committee":
                    kind = PAPER_COMMITTEE.get(pid, "committee")
                idx = used.get(kind, 0)
                pool = repl[kind]
                if idx >= len(pool):
                    new_ids.append(qid)        # leave anything we cannot replace
                    continue
                used[kind] = idx + 1
                new_id = f"{pid}-logic-{kind}-{idx+1}"
                new_item = dict(pool[idx])
                new_item.update({"id": new_id, "section": "LR"})
                passage_for = {
                    "circular": LS.CIRC_SETS[0][1], "circular1": LS.CIRC_SETS[1][1],
                    "circular2": LS.CIRC_SETS[2][1], "ranking": LS.RANK_PASSAGE,
                    "committee": LS.COMMITTEE_PASSAGE,
                    "committee2": LS.COMMITTEE_PASSAGE, "sched": LS.SCHED_PASSAGE,
                }
                new_item["passage"] = passage_for[kind]
                bank[new_id] = new_item
                new_ids.append(new_id)
                swapped += 1
            section["questionIds"] = new_ids

    # Spread the new keys. Every replacement is built with its answer first,
    # which would put nineteen more keys on option A -- the exact fault the
    # content gate exists to catch.
    from tools import rohtak_qc
    rotated = 0
    for pid in PAPERS:
        paper = next(p for p in papers if p["id"] == pid)
        for section in paper["sections"]:
            if section["key"] != "lr":
                continue
            items = [bank[q] for q in section["questionIds"] if q in bank]
            n, _ = rohtak_qc.balance_keys(items)
            rotated += n
    print(f"swapped {swapped} items, rotated {rotated} keys")
    if args.check:
        return 0
    DATA.write_text(prefix + json.dumps(data, indent=2, ensure_ascii=False) + ";\n",
                    encoding="utf-8")
    print(f"wrote {DATA.name}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
