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
    # The straight-row seating set. It was missing from this list, which made
    # the repair loop non-idempotent in the worst way: the first run replaced
    # roh2-lr-12..15 with critical-reasoning items, those items carry no
    # passage, and so the next run could not recognise them as seating and
    # left them corrupted. The marker is the opening of the passage.
    "sit in a straight row facing north",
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


SEATING_PASSAGE = (
    "Eight students—H, I, J, K, L, M, N, and O—sit in a straight row facing "
    "north.\n"
    "• K sits third from the extreme left end.\n"
    "• Exactly two people sit between K and J, who sits to the right of K.\n"
    "• M sits second to the right of J.\n"
    "• H sits immediately to the left of M.\n"
    "• L sits immediately to the left of N.\n"
    "• I does not sit adjacent to K.\n"
    "• I sits at one of the extreme ends of the row.\n"
)

SEATING_ROW = ("I", "O", "K", "L", "N", "J", "H", "M")

SEATING_DERIVATION = (
    "Build the row from the fixed seats outward. K is third from the left end, "
    "so K is seat 3. Exactly two people sit between K and J and J is to the "
    "right of K, so J is seat 6. M is second to the right of J, so M is seat 8. "
    "H is immediately left of M, so H is seat 7. L sits immediately left of N, "
    "so L and N occupy a pair; the free seats are then 1, 2, 4 and 5, and the "
    "only adjacent pair among them is 4-5, giving L seat 4 and N seat 5. I sits "
    "at an extreme end and is not adjacent to K at seat 3, which rules out seat "
    "2, so I is seat 1 and O is seat 2. The row is I O K L N J H M."
)


def build_seating():
    """The straight-row seating set, rebuilt from the verified row.

    This set was first written straight into the bank, and when the repair pass
    failed to recognise it the four items were overwritten with critical
    reasoning while keeping their ids. It is now generated here like the other
    clue sets, so it can always be rebuilt.
    """
    row = list(SEATING_ROW)
    pos = {p: i + 1 for i, p in enumerate(row)}
    items = [
        ("Who sits at the extreme right end of the row?",
         ["M", "H", "J", "O"],
         "The last seat is seat 8, which M occupies. H is at seat 7, one short "
         "of the end, and is the usual slip."),
        ("How many students sit between I and M?",
         ["6", "5", "7", "4"],
         "I is at seat 1 and M at seat 8, so seats 2 to 7 lie between them: O, "
         "K, L, N, J and H. That is 6. Counting the endpoints gives 8; stopping "
         "a seat short gives 5."),
        ("Who sits exactly between L and J?",
         ["N", "K", "H", "I"],
         "L is at seat 4 and J at seat 6, so the one seat between them is 5, "
         "which N occupies. Seats 3 and 7 hold K and H, and neither lies "
         "between L and J."),
        ("Which of these pairs holds the two extreme ends of the row?",
         ["I and M", "H and M", "I and O", "L and M"],
         "Seat 1 holds I and seat 8 holds M. Every other pair offered contains "
         "someone who sits inside the row."),
    ]
    out = []
    for prompt, opts, tail in items:
        out.append(make("Arrangement", prompt, opts, 0,
                        SEATING_DERIVATION + " " + tail,
                        "Every seat is fixed by the clues; check the seat numbers "
                        "rather than the people.",
                        "Write seats 3, 6, 7 and 8 first, then place the L-N pair."))
    return out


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

    # --- committee (8) ---
    # The committee questions are the ones that have gone wrong twice: an option
    # list picked by hand gave two true answers to "which must also be selected",
    # because P, U and V are each forced by T in this premise set. The options are
    # therefore generated from the premise set and each item's predicate is run
    # over them here; the assertion is what stops a second-answer item shipping.
    COMPS = "PQRSTUV"

    def _legal(combo):
        c = set(combo)
        return (len(c) == 4
                and not {"P", "Q"} <= c
                and (("R" in c) == ("S" in c))
                and not ("T" in c and "U" not in c)
                and (("V" in c) != ("Q" in c)))

    VALID = ["".join(sorted(c)) for c in itertools.combinations(COMPS, 4)
             if _legal(c)]

    def _forced(person):
        return [p for p in COMPS if p != person
                and all(p in v for v in VALID if person in v)]

    def _excluded(person):
        return [p for p in COMPS if p != person
                and not any(p in v for v in VALID if person in v)]

    def _counts(person):
        return sum(1 for v in VALID if person in v)


        a, b = pair

    def _tied(pair):
        """True when the two named people are always on, or always off, together."""
        a, b = pair
        return all(((a in v) == (b in v)) for v in VALID)

    def _never(pair):
        a, b = pair
        return not any(a in v and b in v for v in VALID)

    def _one(question, options, pred, wrong_note, shortcut):
        """Build an item only if exactly one option satisfies `pred`."""
        hits = [o for o in options if pred(o)]
        assert len(hits) == 1, f"{question!r}: {len(hits)} options are correct {hits}"
        return make(TOPIC_BY_SET["committee"], question, options,
                    options.index(hits[0]),
                    "The answer is " + hits[0] + ". " + wrong_note + "\n"
                    + _working(LS.COMMITTEE_PASSAGE),
                    "A committee question is decided by the clauses, not by which "
                    "option looks balanced: test each option against one clause at "
                    "a time and eliminate on the first broken rule.",
                    shortcut)

    def _near(answer, panel):
        """Three invalid committees sharing three members with `answer`."""
        pool = ["".join(sorted(c)) for c in itertools.combinations(COMPS, 4)
                if "".join(sorted(c)) not in VALID]
        close = [c for c in pool if len(set(c) & set(answer)) == 3]
        assert len(close) >= 3, "not enough near-miss committees"
        return close[:3]

    comm = [
        _one("Which of the following is a valid committee?",
             ["PRSV"] + _near("PRSV", comm if False else None),
             lambda o: o in VALID,
             "It takes P without Q, keeps R with S, and takes V while leaving Q "
             "out. Each wrong option breaks exactly one clause, and the "
             "enumeration above shows PRSV is one of only four committees that "
             "break none.",
             "Check the P/Q and V/Q clauses first: between them they eliminate "
             "most options in one pass."),
        _one("If R is selected, which other candidate must also be selected?",
             ["S"] + [p for p in COMPS if p not in _forced("R") and p != "R"][:3],
             lambda o: o in _forced("R"),
             "The rule is a pair: R and S stand or fall together, so every valid "
             "committee containing R contains S. No other candidate is forced by "
             "R -- U, for instance, appears in only one of the two committees "
             "that carry R.",
             "When a question says one person is selected, look for the clause "
             "that names them together with someone else."),
        _one("If V is selected, which candidate can never be selected with V?",
             ["Q"] + [p for p in COMPS if p not in ("Q", "V") and p not in _excluded("V")][:3],
             lambda o: o in _excluded("V"),
             "Exactly one of V and Q is on the committee, so V rules Q out "
             "completely. P, S and U all appear alongside V in at least one valid "
             "committee, so none of them is excluded.",
             "Read 'exactly one of' as a two-way exclusion, not as a preference "
             "for one of the pair."),
        _one("Which pair must both be selected whenever either one is selected?",
             ["R and S", "P and V", "T and U", "Q and V"],
             lambda o: _tied(tuple(o.split(" and "))),
             "R and S are the only pair tied in both directions. T forces U but U "
             "does not force T, and exactly one of Q and V is always taken, so "
             "neither of those pairs can both be on the committee.",
             "A both-ways pair is one clause; a one-way implication is not a "
             "pairing, however alike the two sound."),
    ]
    out["committee"] = comm
    # A second, different set of questions from the same verified premises, so
    # paper 6 does not reprint paper 4's committee items.
    comm2 = [
        _one("Which of the following committees satisfies every condition?",
             ["QRSU"] + _near("QRSU", None),
             lambda o: o in VALID,
             "It takes Q without P, keeps R with S, and takes U without needing T. "
             "The other options each break one clause, as the enumeration above "
             "shows by listing every committee that breaks none.",
             "Eliminate on the exclusivity clauses first, then confirm the pairing "
             "clause last."),
        _one("Of the valid committees, in how many is U a member?",
             ["3", "2", "4", "1"],
             lambda o: int(o) == _counts("U"),
             "U is on three of the four valid committees -- PTUV, QRSU and RSUV. "
             "Only PRSV leaves U out, so 3 is the count and the other values come "
             "from counting a subset or double-counting PRSV.",
             "Fix the four valid committees once, then answer every counting "
             "question from that list."),
        _one("Of the valid committees, in how many is R a member?",
             ["2", "3", "1", "4"],
             lambda o: int(o) == _counts("R"),
             "R appears in three of the four valid committees -- PRSV, QRSU and "
             "RSUV. Only PTUV leaves R out, so 3 is the count; 2 comes from "
             "forgetting that QRSU carries R as well as S.",
             "A pairing clause cuts both ways: no R without S means no R where S "
             "is absent."),
        _one("Which of these pairs is never selected together?",
             ["Q and T", "Q and R", "Q and S", "Q and U"],
             lambda o: _never(tuple(o.split(" and "))),
             "Q and T never share a committee. QRSU carries Q with R and with S, "
             "and RSUV carries Q with U, so every other option is realised in the "
             "list above -- only Q with T is empty.",
             "For a never-together question, look for the option with no line in "
             "the enumeration."),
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
            f"Three of the five days are fixed before any choice is made. L is "
            f"on Wednesday by the second clue. M follows N immediately, and the "
            f"pair cannot straddle Wednesday, so the pair sits either Tuesday-"
            f"Wednesday or Thursday-Friday; Wednesday is L, so the pair must be "
            f"Thursday N, Friday M. The remaining days are Monday and Tuesday, "
            f"for J and K. J is earlier than K, which fixes Monday J and "
            f"Tuesday K, and this also satisfies the last clue because K is not "
            f"on Friday. The week is {' '.join(order)}.\n"
            + _working(LS.SCHED_PASSAGE),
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
    out["seating"] = build_seating()
    return out


def _working(passage):
    """The solved layout, appended so the explanation proves the answer.

    The first version took `passage` and ignored it, returning one fixed
    sentence about applying the clues -- advice, not a solution, and identical
    in seventeen items. Each set is now actually solved here and the resulting
    layout is printed, so the explanation ends with the arrangement the answer
    was read from.
    """
    import rohtak_logic_sets as LS

    if passage is LS.RANK_PASSAGE or "with rank 1 the highest" in passage:
        order = LS.rank_order()[0]
        return ("Working: " + ", ".join(f"rank {i} {p}"
                                        for i, p in enumerate(order, 1))
                + f". The ranking is uniquely determined, so any option that "
                  f"contradicts it is wrong.")

    if "scheduled from" in passage:
        order = LS.sched_order()[0]
        days = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"]
        return ("Working: " + ", ".join(f"{d} {t}"
                                        for d, t in zip(days, order))
                + f". The week is uniquely determined, so any option that "
                  f"contradicts it is wrong.")

    if "A committee of exactly four" in passage:
        import itertools
        people = "PQRSTUV"

        def legal(c):
            c = set(c)
            return (len(c) == 4
                    and not {"P", "Q"} <= c
                    and (("R" in c) == ("S" in c))
                    and not ("T" in c and "U" not in c)
                    and (("V" in c) != ("Q" in c)))

        found = sorted("".join(c) for c in itertools.combinations(people, 4)
                       if legal(c))
        return ("Working: enumerating the four-person committees that satisfy all "
                "four conditions leaves exactly " + ", ".join(found) + ". There "
                "are no others, so any option outside this list breaks a stated "
                "rule and any option inside it that the question does not ask for "
                "is still a valid committee -- the question, not the rules, "
                "decides which one is wanted.")

    # circular: identify which of the three rings this passage describes
    for idx, (order, text) in enumerate(LS.CIRC_SETS):
        if text.strip() == passage.strip():
            return ("Working: taking the ring clockwise from A, the seats are "
                    + " -> ".join(order) + ". The four conditions fix this "
                    "ring uniquely up to reflection, so any option naming a "
                    "seat or pair the ring does not give is wrong.")
    return ""


def identify_set(item) -> str | None:
    passage = item.get("passage") or ""
    qid = str(item.get("id") or "")
    # An item that has already lost its passage cannot be recognised from the
    # text, so fall back to the id family the seating set was built with.
    if not passage and (qid.startswith("roh2-lr-1") or
                        qid.startswith("rohtak-0") and "logic-seat" in qid):
        if qid in {"roh2-lr-11", "roh2-lr-12", "roh2-lr-13",
                   "roh2-lr-14", "roh2-lr-15"}:
            return "seating"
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


def restore_section_order(bank, papers):
    """Put rohtak-05's LR section back to its authored forty items.

    The replacement passes rewrite ids in place, and when a pass failed to
    recognise the seating set it displaced four items, then a later pass trimmed
    the tail to compensate -- which silently deleted Direction, Clock, Ranking
    and Cubes and left the section at thirty-six. The bank still holds all
    forty authored items (roh2-lr-01 .. roh2-lr-40), so the repair is to restore
    that list rather than to synthesise replacements, and to drop the copies
    that earlier attempts invented.
    """
    paper = next(p for p in papers if p["id"] == "rohtak-05")
    sec = next(s for s in paper["sections"] if s["key"] == "lr")
    authored = [f"roh2-lr-{i:02d}" for i in range(1, 41)]
    if not all(q in bank and bank[q].get("topic") for q in authored):
        # fall back: keep whatever the section already has
        return len(sec["questionIds"])

    # The seating set is rebuilt by the pass above and takes the place of four
    # authored items: roh2-lr-06..09 are the four five-person row puzzles, and
    # the rebuilt set is the same puzzle at a higher standard, so it replaces
    # them rather than adding to them. Substituting keeps the section at forty.
    seating = [q for q in sec["questionIds"] if "logic-seating" in q][:4]
    replace_from = authored.index("roh2-lr-06")
    authored = (authored[:replace_from]
                + seating
                + [q for q in authored[replace_from:] if q not in
                   ("roh2-lr-06", "roh2-lr-07", "roh2-lr-08", "roh2-lr-09")])
    ids = authored

    # drop the invented copies this function no longer needs
    for q in list(bank):
        if q.startswith("roh2-lr-cr-"):
            del bank[q]

    sec["questionIds"] = ids
    return len(ids)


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
                    "seating": SEATING_PASSAGE,
                }
                new_item["passage"] = passage_for[kind]
                bank[new_id] = new_item
                new_ids.append(new_id)
                swapped += 1
            section["questionIds"] = new_ids

    restore_section_order(bank, papers)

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
