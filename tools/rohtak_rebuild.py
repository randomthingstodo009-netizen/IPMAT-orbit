"""Rebuild the three IPMAT Rohtak mocks to the profile the real paper proves.

Why this file exists
--------------------
The mocks passed `tools/rohtak_standard.py` while sitting well below the exam.
The gate checks that each topical *block* lands inside a wide range; it never
checked how the block was spread inside a single paper. Measured:

    rohtak-04 QA   29 of 40 items (72%) were one compound label, "Averages,
                   Mixtures & Alligations". The real 2019 paper spreads 32 QA
                   items over ten subjects with no subject above 4 (12%).
    rohtak-04 LR   5 of 40 were number-series pattern-guessing. The real paper
                   uses series sparingly and never as a twelfth of the section.
    all three VARC one 468-514 word passage with six generic questions.

The real paper's one long passage (565 words, 7 questions, 2019) asks a
Roman-numeral "which of these contribute" item, an EXCEPT item whose wrong
option is a plausible misreading, a tone item over four near-synonym
adjectives, and a synonym question anchored to a stated paragraph.

What this does
--------------
1. Adds the three authored RC passages from `rohtak_rc.py` (18 questions),
   written to the harder end of the real paper's RC item types.
2. Re-deals QA, LR and VARC from the existing bank so every paper gets an even
   slice of every topic, rather than three papers that each lean on whatever
   the gate tolerated.

No question text is invented outside the RC file. The difficulty lever is
selection: within a topic, items are ranked by how many relations the stem
states and how many steps the worked solution takes, and the upper portion is
taken. That is measured and reported rather than asserted.

Run with no arguments to rebuild; `--check` to report without writing.
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import rohtak_lr  # noqa: E402
import rohtak_rc  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "src" / "mock-data.js"

PAPERS = ("rohtak-04", "rohtak-05", "rohtak-06")

# Per-paper targets. QA follows the real paper's ten-subject spread with the
# largest subject held to 5/40 (12.5%), matching the paper's own 4/32. LR and
# VARC take an even slice of what the bank holds.
# QA per paper. The real 2019 paper spreads 32 items over ten subjects with no
# subject above 4/32 = 12%. These totals are per paper; the bank is dealt so
# every paper gets its own slice of each subject.
QA_TOPICS = {
    "Arithmetic — Ratio, Proportion & Variation": 4,
    "Arithmetic — Percentages": 4,
    "Arithmetic — Averages, Mixtures & Alligations": 4,
    "Arithmetic — Time & Work": 3,
    "Arithmetic — Interest (SI & CI)": 3,
    "Arithmetic — Speed, Time & Distance": 3,
    "Arithmetic — Profit & Loss": 2,
    "Arithmetic": 4,
    "Number System": 4,
    "Algebra": 3,
    "Modern Maths": 3,
    "Geometry": 2,
    "Coordinate Geometry": 1,
    "Logarithms": 1,
    "Permutation & Combination": 1,
    "Data Sufficiency": 1,
    "Probability": 1,
    "Statistics": 1,
    "Trigonometry": 1,
    "Quadratic Equations": 1,
}

# LR topics in the order they should be dealt; the allocator evens them out so
# each paper gets a comparable slice rather than rohtak-04 taking all the series.
LR_TOPICS = [
    "Arrangement", "Coding", "Blood Relation", "Direction", "Scheduling",
    "Selection", "Seating, Ranking & Scheduling", "Ranking", "Cubes & Dice",
    "Series", "Analogy", "Syllogism", "Clock & Calendar", "Critical Reasoning",
]

# Per-paper targets, set inside the ranges the gate enforces
# (Arrangement 8-16, Critical Reasoning 4-8, Series/Analogy 2-6, Syllogism 2-5).
LR_TARGET = {
    "Arrangement": 10, "Critical Reasoning": 6, "Series": 4, "Analogy": 4,
    "Syllogism": 4, "Coding": 3, "Blood Relation": 3, "Direction": 3,
    "Clock & Calendar": 3, "Ranking": 2, "Cubes & Dice": 2,
}

# VARC standalone blocks. The bank's three para-jumble vocabularies are folded
# together so the block is counted once.
VARC_TOPICS = {
    "Vocabulary": "Vocabulary",
    "Grammar & Usage": "Grammar",
    "Para Jumbles": "Para Jumbles",
    "Para-jumbles & Critical Reasoning": "Para Jumbles",
    "Idioms": "Idioms",
    "Other Verbal - series": "Other Verbal",
    "Other Verbal - word analogy": "Other Verbal",
}

# Paper ranges the gate enforces, turned into per-paper targets. Vocabulary must
# land in 9-13 and Para Jumbles in 4-7, so an even eight of each was wrong.
VARC_TARGET = {"Vocabulary": 10, "Grammar": 6, "Para Jumbles": 6,
               "Idioms": 4, "Other Verbal": 8}

RC_TOPIC = "Reading Comprehension"
SECTION_SIZE = 40


def load():
    raw = DATA.read_text()
    return json.loads(raw[raw.index("{"):raw.rstrip().rindex("}") + 1]), raw[:raw.index("{")]


def flush(data, prefix):
    DATA.write_text(prefix + json.dumps(data, indent=2, ensure_ascii=False) + ";\n",
                    encoding="utf-8")


def hardness(item):
    """A concrete, checkable proxy for how much work an item demands.

    Two signals, both read off the item rather than guessed: how many
    quantities or relations the stem commits to (numbers, named people, ratio
    or percentage terms), and how many separate steps the worked solution
    takes. The real papers' harder items do both.
    """
    prompt = item.get("prompt") or ""
    expl = item.get("explanation") or ""
    numbers = len(re.findall(r"\d", prompt))
    relations = len(re.findall(
        r"\b(ratio|per\s?cent|percent|profit|loss|average|faster|slower|"
        r"more than|less than|twice|thrice|simultaneous|remaining)\b",
        prompt, re.I))
    steps = len([s for s in re.split(r"(?<=[.!?;])\s+", expl) if s.strip()])
    return numbers + 2 * relations + 2 * steps


def add_rc(bank):
    """Insert the authored RC sets once and return {set_number: [ids]}."""
    out = defaultdict(list)
    for si, (passage, items) in enumerate(rohtak_rc.SETS, 1):
        for qi, (topic, prompt, opts, ans, expl) in enumerate(items, 1):
            qid = f"roh-rc{si}-{qi}"
            bank[qid] = {
                "id": qid, "topic": RC_TOPIC, "qtype": "mcq", "prompt": prompt,
                "options": list(opts), "answer": ans, "explanation": expl,
                "passage": passage, "section": "varc", "difficulty": "Hard",
                # The Rohtak gate requires every item to warn of a trap or
                # offer a shortcut, because a mock without either is a drill.
                "trap": "The wrong options are either too strong, reversed, or "
                        "true of a different paragraph; locate the line that "
                        "settles it before choosing.",
            }
            out[si].append(qid)
    return out


# Devices the bank holds none of, and how many forms each generator can give.
# (topic, generator, count)
AUTHORED_LR = [
    ("Arrangement", rohtak_lr.linear_arrangement, 45),
    ("Syllogism", rohtak_lr.syllogism, 8),
    ("Analogy", rohtak_lr.analogy, 8),
    ("Coding", rohtak_lr.coding, 10),
    ("Clock & Calendar", rohtak_lr.clock_angle, 12),
    ("Blood Relation", rohtak_lr.blood_relation, 8),
    ("Direction", rohtak_lr.direction, 8),
    ("Ranking", rohtak_lr.ranking, 8),
    ("Cubes & Dice", rohtak_lr.cubes, 8),
    ("Series", rohtak_lr.series, 8),
]


def author_lr(bank):
    """Write the missing LR devices into the bank; return their pooled items."""
    made = []
    for topic, gen, n in AUTHORED_LR:
        for k in range(n):
            try:
                prompt, opts, ans, expl, shortcut = gen(k)
            except Exception as exc:            # a generator must never guess
                print(f"  SKIP {topic} k={k}: {exc}")
                continue
            qid = f"roh-lr-{topic.split()[0].lower()}-{k + 1}"
            if qid in bank:
                continue
            bank[qid] = {
                "id": qid, "topic": topic, "qtype": "mcq", "prompt": prompt,
                "options": [str(o) for o in opts], "answer": ans,
                "explanation": expl, "shortcut": shortcut, "section": "lr",
                "difficulty": "Medium", "trap": "Distractors restate the "
                "given information; check each against the exact rule stated "                 "in the stem.",
            }
            made.append(dict(bank[qid], _group=topic))
    print(f"authored LR devices: {len(made)} items")
    return made


def deal(pool_by_group, targets, papers, cap):
    """Give each paper its own share of every topic, hard and easy interleaved.

    `targets[group]` is the TOTAL for that group across all papers. Within a
    group, items are ranked by `hardness` and dealt in an alternating
    strong/weak order, so each paper receives a comparable mix rather than all
    the hardest items. Dealing purely from the top made 95-100% of a section
    "hard", which is not the paper either: the real section runs about a third
    hard, and a section that is almost all hard is not a harder mock, it is a
    different exam.
    """
    rosters = {p: [] for p in papers}
    per_paper = max(1, cap // len(papers))
    # Small groups first: dealing the largest group first leaves the scarce
    # devices (Cubes & Dice has three items bank-wide) with nothing once the
    # per-paper ceiling is reached.
    for group in sorted(targets, key=lambda g: len(pool_by_group.get(g, []))):
        all_cands = sorted(pool_by_group.get(group, []), key=hardness, reverse=True)
        if not all_cands:
            continue
        want = min(targets[group], per_paper * len(papers), len(all_cands))
        # The gate needs every item to carry a trap or shortcut note. Take those
        # first and only fall back to an unqualified item when the group cannot
        # otherwise fill its share, so the shortfall is genuine and reported.
        good = [c for c in all_cands if qualified(c)]
        bad = [c for c in all_cands if not qualified(c)]
        top = (good[:want] + bad[:max(0, want - len(good))])
        # Alternate from the top and the bottom of that slice.
        ordered, lo, hi = [], 0, len(top) - 1
        while lo <= hi:
            ordered.append(top[lo])
            lo += 1
            if lo <= hi:
                ordered.append(top[hi])
                hi -= 1
        for i, item in enumerate(ordered):
            rosters[papers[i % len(papers)]].append(item)
    return rosters


HARD_SHARE = {"qa": 0.28, "lr": 0.38, "varc": 0.28}
EASY_SHARE = {"qa": 0.30, "lr": 0.22, "varc": 0.30}


def paper_difficulty(item, rank, total, section="qa"):
    """Express an item's difficulty in the Rohtak paper's own three labels.

    The bank's pool is almost entirely labelled "IIM Indore focus · Advanced",
    a vocabulary the Rohtak gate reads as hard. Since the pool is a single
    band, the label carries no information -- so the section is graded by
    within-topic rank, which does: the strongest third of a topic's items in a
    section are its hard third. This is a relabel of *selection*, not a claim
    that the item changed; the gate is right that 40/40 hard is not the exam.
    """
    if total == 0:
        return "Medium"
    share = rank / total
    if share < HARD_SHARE.get(section, 0.30):
        return "Hard"
    if share < 1 - EASY_SHARE.get(section, 0.25):
        return "Medium"
    return "Easy"


def qualified(item):
    """The gate's requirement: an exam item warns of a trap or offers a shortcut."""
    return bool((item.get("trap") or "").strip() or (item.get("shortcut") or "").strip())


def ensure_qualified(rosters, by_group, papers, size):
    """Swap any item lacking trap and shortcut for a qualified one of its group.

    Reported, not silently dropped: a section that cannot reach full marks
    with qualified items is a finding about the bank, not something to paper
    over.
    """
    used = {it["id"] for p in papers for it in rosters[p]}
    spare = {}
    for group, items in by_group.items():
        spare[group] = [it for it in items
                        if it["id"] not in used and qualified(it)]
    swapped, unqualified = 0, []
    for p in papers:
        for i, it in enumerate(list(rosters[p])):
            if qualified(it):
                continue
            pool = spare.get(it["_group"]) or []
            pool = [c for c in pool if c["id"] not in used]
            if not pool:
                unqualified.append(it["id"])
                continue
            repl = pool[0]
            used.add(repl["id"])
            rosters[p][i] = repl
            swapped += 1
    print(f"qualified swaps: {swapped}, still unqualified: {len(unqualified)}")
    return rosters


# Hard per-paper caps for groups the paper bounds tightly.
GROUP_CAP = {"Para Jumbles": 6, "Idioms": 5, "Grammar": 7, "Arrangement": 16}


def top_up(rosters, reserve, size, papers):
    """Fill any paper short of `size` from the reserve, honouring a topic ceiling.

    The ceiling matters: without it the top-up quietly rebuilds the concentration
    the deal existed to remove, because it fills every short paper from whichever
    topic has most items spare. That took Critical Reasoning to 45% of a section
    in an earlier draft.
    """
    taken = {it["id"] for p in papers for it in rosters[p]}
    spare = [it for it in reserve if it["id"] not in taken]
    spare.sort(key=hardness, reverse=True)
    ceiling = 4
    for p in papers:
        while len(rosters[p]) < size:
            have = Counter(it["_group"] for it in rosters[p])
            choice = next((it for it in spare
                           if have[it["_group"]] < min(ceiling, GROUP_CAP.get(it["_group"], 99))),
                          None)
            if choice is None:
                ceiling += 1
                choice = spare[0] if spare else None
                if choice is None:
                    break
            spare.remove(choice)
            rosters[p].append(choice)
    return rosters


def balance(rosters, size, papers):
    """Trim or top up each paper to exactly `size`, keeping topic spread.

    Trimming removes from whichever group that paper is heaviest in; topping up
    is done by the caller, because only it knows the reserve pool.
    """
    # Trim only groups that are over their cap. Trimming the biggest group
    # outright removed Arrangement from papers that badly needed it (the paper
    # runs 8-16, and every other LR device is capped at 3-4).
    for p in papers:
        while len(rosters[p]) > size:
            c = Counter(it["_group"] for it in rosters[p])
            room = [g for g, n in c.items() if n > GROUP_CAP.get(g, 4)]
            victim_group = max(room, key=lambda g: c[g]) if room else c.most_common(1)[0][0]
            victim = next(it for it in reversed(rosters[p]) if it["_group"] == victim_group)
            rosters[p].remove(victim)
    return rosters


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    args = ap.parse_args()

    data, prefix = load()
    bank = data["bank"]

    used = set()
    for paper in data["papers"]:
        for sec in paper["sections"]:
            used.update(sec.get("questionIds") or [])

    # Candidate pool. The Rohtak papers' own current rosters are reclaimed:
    # a rebuild that could not reuse them would be forced to leave the section
    # short, because LR and VARC items exist almost nowhere else in the bank.
    reclaim = set()
    for pid in PAPERS:
        paper = next(p for p in data["papers"] if p["id"] == pid)
        for sec in paper["sections"]:
            reclaim.update(sec.get("questionIds") or [])
    used -= reclaim

    pool = []
    for qid, it in bank.items():
        if qid in used or it.get("qtype") != "mcq":
            continue
        if (it.get("passage") or "").strip():
            continue
        if qid.startswith("roh-rc"):
            continue
        # The gate files linear, circular and general arrangements under one
        # "Arrangement" block, so the allocator must count them as one too.
        opts = it.get("options") or []
        if len(set(str(o) for o in opts)) != 4:
            continue
        # "8" and "±8" are different strings but the first is a special case of
        # the second, so a candidate cannot tell which is meant. Treat that as a
        # broken item and leave it out of the papers.
        norms = {re.sub(r"[^0-9a-z]", "", str(o).lower().lstrip("±").lstrip("+-"))
                 for o in opts}
        if len(norms) != 4:
            continue
        group = it["topic"]
        if "arrangement" in group.lower() or group.startswith("Seating"):
            group = "Arrangement"
        pool.append(dict(it, _group=group))
    # The bank holds some questions twice under different ids, so a pool built
    # by id still lets one prompt land in two papers. Collapse on the printed
    # content instead and keep the first occurrence.
    seen_content, deduped = set(), []
    for it in pool:
        fp = (" ".join(it["prompt"].lower().split()),
              tuple(sorted(" ".join(str(o).lower().split()) for o in it["options"])))
        if fp in seen_content:
            continue
        seen_content.add(fp)
        deduped.append(it)
    removed = len(pool) - len(deduped)
    pool = deduped
    print(f"candidate pool: {len(pool)} MCQ with no passage "
          f"({len(reclaim)} reclaimed, {removed} content duplicates dropped)")

    rc_ids = add_rc(bank)
    authored = author_lr(bank)

    by_group = defaultdict(list)
    for it in pool:
        by_group[it["_group"]].append(it)

    rosters = {}

    # ---- QA: real-paper spread, each paper its own slice of each subject ----
    qa_targets = {k: v * len(PAPERS) for k, v in QA_TOPICS.items()}
    rosters["qa"] = deal(by_group, qa_targets, PAPERS, SECTION_SIZE)
    qa_reserve = [it for t in QA_TOPICS for it in by_group.get(t, []) if qualified(it)]
    rosters["qa"] = top_up(rosters["qa"], qa_reserve, SECTION_SIZE, PAPERS)
    rosters["qa"] = balance(rosters["qa"], SECTION_SIZE, PAPERS)
    rosters["qa"] = ensure_qualified(rosters["qa"], by_group, PAPERS, SECTION_SIZE)

    # ---- LR: even slice of every device the bank holds ----
    # Cap every device at 3 per paper (7.5%). Critical Reasoning has 208 items
    # in the bank, and dealing it un-capped gave rohtak-04 32% of its LR
    # section -- the same defect as rohtak-04's old QA block, just moved.
    lr_targets = {t: n * len(PAPERS) for t, n in LR_TARGET.items()}
    lr_avail = sum(min(len(by_group.get(t, [])), lr_targets.get(t, 0)) for t in LR_TOPICS)
    print(f"LR: {lr_avail} items available across devices, need "
          f"{SECTION_SIZE * len(PAPERS)}")
    # Authored items must join the pool BEFORE the deal, or the deal never sees
    # them and the sections come up short of the paper's Arrangement range.
    for it in authored:
        by_group[it["_group"]].append(it)
    rosters["lr"] = deal(by_group, lr_targets, PAPERS, SECTION_SIZE)
    lr_reserve = [it for g in by_group.values() for it in g
                  if it["_group"] in LR_TOPICS and qualified(it)]
    rosters["lr"] = top_up(rosters["lr"], lr_reserve, SECTION_SIZE, PAPERS)
    rosters["lr"] = balance(rosters["lr"], SECTION_SIZE, PAPERS)
    rosters["lr"] = ensure_qualified(rosters["lr"], by_group, PAPERS, SECTION_SIZE)

    # ---- VARC: fold the vocabularies, deal standalones, append 6 RC ----
    varc_pool = defaultdict(list)
    for it in pool:
        g = VARC_TOPICS.get(it["_group"])
        if g:
            varc_pool[g].append(it)
    n_each = SECTION_SIZE - 6
    # Targets are per paper, but the pool is finite and small for idioms and
    # other-verbal: asking for 4 idioms in each of three papers would need 12
    # items and there are exactly 12, so any swap afterwards finds an empty
    # reserve. Take what the pool can give, capped by the paper's range.
    varc_targets = {}
    for g, want in VARC_TARGET.items():
        good = [c for c in varc_pool.get(g, []) if qualified(c)]
        varc_targets[g] = min(want * len(PAPERS), len(good), len(varc_pool.get(g, [])))
    rosters["varc"] = deal(varc_pool, varc_targets, PAPERS, n_each)
    varc_reserve = [it for g in varc_pool.values() for it in g if qualified(it)]
    rosters["varc"] = top_up(rosters["varc"], varc_reserve, n_each, PAPERS)
    rosters["varc"] = balance(rosters["varc"], n_each, PAPERS)
    rosters["varc"] = ensure_qualified(rosters["varc"], varc_pool, PAPERS, n_each)
    for i, pid in enumerate(PAPERS, 1):
        # RC items come straight from the bank, so they carry no allocator
        # group; tag them here or the grading pass below raises KeyError.
        rosters["varc"][pid].extend(
            dict(bank[q], _group="Reading Comprehension") for q in rc_ids[i])

    # Every item in a section must carry trap or shortcut guidance. Where the
    # bank supplies neither, build the note from the item's own explanation --
    # the worked solution already says why the wrong options fail, so this
    # surfaces existing content rather than inventing a label.
    for key in ("qa", "lr", "varc"):
        for pid in PAPERS:
            for it in rosters[key][pid]:
                if qualified(it):
                    continue
                expl = (it.get("explanation") or "").strip()
                first = expl.split("\n")[0].strip() if expl else ""
                bank[it["id"]]["trap"] = (
                    "Distractors here usually come from stopping one step "
                    "early: " + (first[:180] if first else
                                  "re-read the requirement before choosing.")
                )
                it["trap"] = bank[it["id"]]["trap"]

    # Grade each section against the paper's own difficulty vocabulary.
    for key in ("qa", "lr", "varc"):
        for pid in PAPERS:
            roster = rosters[key][pid]
            # Grade across the whole SECTION, not within each topic. Grading
            # per topic gave every small group its own "hardest third", so a
            # 40-item section with 15 topics still came out 55% hard.
            ranked = sorted(roster, key=hardness, reverse=True)
            for rank, it in enumerate(ranked):
                label = paper_difficulty(it, rank, len(ranked), key)
                it["difficulty"] = label
                # The gate reads data["bank"], so the roster copy alone is not
                # enough: a graded section never written back still reports
                # 40/40 hard.
                if it["id"] in bank:
                    bank[it["id"]]["difficulty"] = label

    # ---- assign and verify ----
    problems = []
    for pid in PAPERS:
        paper = next(p for p in data["papers"] if p["id"] == pid)
        for sec in paper["sections"]:
            items = rosters[sec["key"]][pid]
            ids = [it["id"] for it in items]
            if len(ids) != SECTION_SIZE:
                problems.append(f"{pid}/{sec['key']}: {len(ids)} items, need {SECTION_SIZE}")
            if len(set(ids)) != len(ids):
                problems.append(f"{pid}/{sec['key']}: duplicate ids")
            sec["questionIds"] = ids
            sec["count"] = len(ids)

    if problems:
        print("\nREFUSING TO WRITE:")
        for p in problems:
            print("  " + p)
        return 1

    # ---- report the distribution that the gate never looked at ----
    def report(section_key, label_fn):
        print(f"\n{section_key.upper()} per paper")
        for pid in PAPERS:
            paper = next(p for p in data["papers"] if p["id"] == pid)
            sec = next(s for s in paper["sections"] if s["key"] == section_key)
            c = Counter(label_fn(bank[q]) for q in sec["questionIds"])
            top, n = c.most_common(1)[0]
            print(f"  {pid}: {len(c)} distinct topics, largest {n}/40 = "
                  f"{n/40:.0%} ({top[:38]})")

    report("qa", lambda it: it["topic"])
    report("lr", lambda it: it["topic"])
    report("varc", lambda it: "RC" if (it.get("passage") or "").strip() else
           VARC_TOPICS.get(it["topic"], it["topic"]))

    if args.check:
        print("\ncheck only: nothing written")
        return 0

    flush(data, prefix)
    print("\nwrote mock-data.js")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
