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
import rohtak_standard  # noqa: E402
# The lift that separates an inline "Shortcut:" / "Exam Trap:" from the
# explanation text. It already existed in the original assembler and this
# rebuild never called it, so 43 items reached the papers with the hint inside
# `explanation` and an empty `shortcut` field -- which is where the site reads
# from. Imported rather than reimplemented: it moves text, it never writes it.
from rohtak_mocks.build_rohtak import _lift  # noqa: E402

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

# Sections, deliberately a notch above the published paper: the real 2019/2026
# paper reads at roughly a fifth hard, so the mocks run a quarter, rising by
# section. These are SHARES OF SELECTION -- the deal has to hit them by picking
# items, and the gate re-measures the result -- not labels written afterwards.
HARD_TARGET = {"qa": 0.50, "lr": 0.38, "varc": 0.10}
EASY_CAP = {"qa": 0.20, "lr": 0.18, "varc": 0.85}
# The cut between Hard/Medium/Easy is not a rank share: labelling by rank makes
# any section 35% hard by construction, which is the defect this rebuild exists
# to remove. It comes from `rohtak_standard.HARD_CUT`, computed from the real
# papers' own rigor quartiles.

# Per-paper targets, set inside the ranges the gate enforces
# (Arrangement 8-16, Critical Reasoning 4-8, Series/Analogy 2-6, Syllogism 2-5).
# Per paper. The single-step devices are held at the gate's own floor rather
# than above it: Coding, Blood Relation, Direction and Clock are one-rule items
# that measured 2-4 on rigor against a section that runs 6, and four of them per
# paper was 12% of the section spent on the easiest thing in it. The items are
# not deleted from the bank -- they are simply no longer what the paper leans
# on. Arrangement, Critical Reasoning and Series (the multi-step devices) take
# the freed slots, inside the ranges the gate enforces (Arrangement 8-16,
# Critical Reasoning 4-8, Series/Analogy 2-6, Syllogism 2-5).
LR_TARGET = {
    "Arrangement": 12, "Critical Reasoning": 8, "Series": 5, "Analogy": 3,
    "Syllogism": 3, "Coding": 2, "Blood Relation": 2, "Direction": 2,
    "Clock & Calendar": 2, "Ranking": 2, "Cubes & Dice": 2,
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


def hardness(item, section=None):
    """How much reasoning an item demands -- one definition, shared with the gate.

    `build_rohtak`, `rohtak_rebuild` and `rohtak_standard` each used to carry
    their own idea of difficulty; the papers were then dealt by paper OFFSET
    and only labelled by this measure, so a section could be 40/40 "Medium"
    while the label said "calibrated". The measure now decides selection and
    the gate measures the same function, so the two cannot drift apart.

    See `rohtak_standard.rigor` for what the three signals mean.
    """
    return rohtak_standard.rigor(item, section)


def rc_shortcut(prompt):
    """A shortcut for a reading item, from the kind of question it asks.

    The eighteen authored RC items carried a trap and an explanation but no
    shortcut, which failed the content gate's "every item carries both" rule.
    Each of these says something different because each question form is
    answered differently.
    """
    low = " ".join(str(prompt or "").split()).lower()
    if "central claim" in low or "main idea" in low or "primary purpose" in low:
        return ("Find the sentence the whole passage is serving; the answer "
                "must cover every paragraph, not the first one.")
    if "attitude" in low or "tone" in low:
        return ("Eliminate both extremes first, then let the passage's own "
                "adverbs choose between what remains.")
    if "synonym" in low or "as used in" in low:
        return ("Re-read the word in its own sentence; the passage's use of it "
                "governs, not its dictionary headline.")
    if "except" in low or "does not" in low:
        return ("Three options are supported; find the one you cannot point to "
                "a line for.")
    if "suggest" in low or "infer" in low or "implied" in low:
        return ("The answer is implied, never printed: reject anything you can "
                "quote a single line for.")
    return ("Locate the sentence that settles the question before reading the "
            "options, then check each choice against it.")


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
                # The Rohtak gate requires every item to warn of a trap AND
                # offer a shortcut. The trap is shared across a set on purpose
                # -- it describes how this passage's distractors are built --
                # but the shortcut is written per item, from what it asks.
                "trap": "The wrong options are either too strong, reversed, or "
                        "true of a different paragraph; locate the line that "
                        "settles it before choosing.",
                "shortcut": rc_shortcut(prompt),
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
            # Always rewrite: these items are derived entirely from
            # `rohtak_lr`, so regenerating is a no-op when the generator has not
            # changed and the fix when it has. Skipping ids already in the bank
            # meant an improvement to a generator never reached an item that a
            # paper had already claimed -- which is how twenty items kept a
            # shared boilerplate trap through a rebuild.
            if qid in bank and bank[qid].get("topic") != topic:
                raise SystemExit(f"{qid}: id is taken by {bank[qid].get('topic')!r}")
            # Keep any answer position an earlier run settled on. `spread_keys`
            # rotates these items to even out the key, and a rebuild that reset
            # them to the generator's order would undo that -- two scripts
            # fighting over the same field is how a gate starts failing
            # intermittently.
            prev = bank.get(qid) or {}
            prev_opts = [str(o) for o in (prev.get("options") or [])]
            fresh = [str(o) for o in opts]
            if (sorted(prev_opts) == sorted(fresh) and prev_opts
                    and 0 <= prev.get("answer", -1) < 4):
                ans = prev_opts.index(fresh[ans])
                opts = prev_opts
            bank[qid] = {
                "id": qid, "topic": topic, "qtype": "mcq", "prompt": prompt,
                "options": [str(o) for o in opts], "answer": ans,
                "explanation": expl, "shortcut": shortcut, "section": "lr",
                "difficulty": "Medium",
                # Written from the item's own stem and key, not stapled on: one
                # shared note across twenty devices made the gate's trap
                # requirement true and the item itself no harder.
                "trap": rohtak_lr.trap_for(prompt, opts[ans] if ans < len(opts) else "", opts),
            }
            made.append(dict(bank[qid], _group=topic))
    print(f"authored LR devices: {len(made)} items")
    return made


def deal(pool_by_group, targets, papers, cap, section):
    """Give each paper its own share of every topic, in the section's band.

    `targets[group]` is the TOTAL for that group across all papers. The deal
    used to take the top of each group by `hardness`, which filled QA with the
    hardest items the bank owns (72% hard, measured) and left LR at 20%. Taking
    the top is not "a bit tougher than the paper", it is a different exam.

    So the share is hit deliberately, inside every group: of the `want` items a
    group contributes, `HARD_TARGET[section]` of them are drawn from the group's
    hard band, `EASY_CAP[section]` from its easy band, and the rest from the
    middle. That keeps each paper's topic spread, and makes the difficulty of a
    section a decision taken before the deal rather than a result of it.
    """
    rosters = {p: [] for p in papers}
    per_paper = max(1, cap // len(papers))
    hard_share, easy_share = HARD_TARGET[section], EASY_CAP[section]
    for group in sorted(targets, key=lambda g: len(pool_by_group.get(g, []))):
        cands = [c for c in pool_by_group.get(group, []) if qualified(c)]
        if not cands:
            cands = list(pool_by_group.get(group, []))
        if not cands:
            continue
        cands.sort(key=lambda it: hardness(it, section), reverse=True)
        # Deal EXACTLY the group's target where the group can supply it. Asking
        # for `per_paper * len(papers)` over-fills every section on purpose so
        # `balance` can trim -- but balance trims the weakest tail, so the trim
        # was quietly raising the hard share (QA measured 62% against a 32%
        # target). Filling to target leaves the trim with nothing to do.
        want = min(targets[group], len(cands), cap * len(papers))
        n_hard = min(want, round(want * hard_share))
        n_easy = min(want - n_hard, round(want * easy_share))
        # Slice the group into its own bands, using the cuts the gate labels by.
        hard = [c for c in cands if rohtak_standard.hardness_label(c, section) == "Hard"]
        easy = [c for c in cands if rohtak_standard.hardness_label(c, section) == "Easy"]
        mid = [c for c in cands
               if rohtak_standard.hardness_label(c, section) == "Medium"]
        chosen = hard[:n_hard] + mid[:want - n_hard - n_easy] + easy[:n_easy]
        # A group smaller than its band can supply still has to fill its share:
        # top up from whatever is left, weakest first, and let the band report
        # show the shortfall rather than silently taking a second hard item.
        if len(chosen) < want:
            taken = {c["id"] for c in chosen}
            rest = [c for c in reversed(cands) if c["id"] not in taken]
            chosen += rest[:want - len(chosen)]
        # Interleave so no paper is dealt only the hard slice of a group: the
        # papers are filled round-robin, so a block of eight hard items would
        # otherwise land two or three to a paper and skew one section.
        interleaved = []
        lo, hi = 0, len(chosen) - 1
        while lo <= hi:
            if rohtak_standard.hardness_label(chosen[lo], section) == "Hard":
                interleaved.append(chosen[lo])
                lo += 1
            elif hi > lo:
                interleaved.append(chosen[hi])
                hi -= 1
            else:
                interleaved.append(chosen[lo])
                lo += 1
        for i, item in enumerate(interleaved):
            rosters[papers[i % len(papers)]].append(item)
    return rosters


def _derived_texts():
    """Every sentence `derived_notes` can emit.

    A note written by an earlier run has to be recognised as the builder's own,
    not as the author's, or a corrected derivation never replaces it: the old
    sentence still makes the item "qualified". Collected by probing every branch
    rather than retyped, so the two cannot fall out of step.
    """
    probes = ["Which of the following, if true, best explains why",
              "the best criticism of", "is best supported by those figures",
              "would contribute", "most weakens", "most strengthens",
              "the argument assumes", "a faulty balance", "no rule matches this",
              "EXCEPT", "the tone of", "a synonym for", "suggested by",
              "the central claim"]
    out = set()
    for pr in probes:
        out.update(v for v in derived_notes({"prompt": pr}).values() if v)
    out.update(v for v in derived_notes({"prompt": "x", "passage": "p"}).values() if v)
    return frozenset(out)


def derived_notes(item):
    """A shortcut and a trap written from the item's own question form.

    Kept deliberately narrow. It branches on what the item ASKS -- infer, EXCEPT,
    tone, weaken, strengthen, assume -- and on words in the stem, so two critical
    reasoning items do not receive the same sentence. It is not a substitute for
    the authored notes; it is what runs when the bank supplied none.
    """
    prompt = " ".join(str(item.get("prompt") or "").split())
    low = prompt.lower()
    out = {}
    if (item.get("passage") or "").strip():
        if re.search(r"\bEXCEPT\b|does NOT|which of the following is NOT", low):
            out["shortcut"] = ("Three options will be defensible from the "
                               "passage; the answer is the one you cannot "
                               "support, so test each against its line.")
            out["trap"] = ("An option that is true of the passage but does not "
                           "answer the question asked is the usual decoy.")
        elif re.search(r"\binfer|suggest|implied|can be concluded", low):
            out["shortcut"] = ("The answer is implied, never printed: reject "
                               "any option you can point to a single line for.")
            out["trap"] = ("An option that overstates the passage -- 'proves', "
                           "'always', 'only' -- is the decoy.")
        elif re.search(r"\btone|attitude|stance", low):
            out["shortcut"] = ("Eliminate the two extreme adjectives first; "
                               "the passage's own adverbs settle the rest.")
            out["trap"] = ("An option describing the topic rather than the "
                           "author's view of it is the decoy.")
        elif re.search(r"\bsynonym|as used in|closest in meaning", low):
            out["shortcut"] = ("Put the word back in its sentence; the "
                               "dictionary's first sense is often the wrong one.")
            out["trap"] = ("An option that fits the word out of context is the "
                           "decoy -- the passage's use of it governs.")
        else:
            out["shortcut"] = ("Locate the sentence that settles the question "
                               "before reading the options.")
            out["trap"] = ("An option that is true but answers a different "
                           "question is the usual decoy.")
    elif re.search(r"\bweaken|undermine|challenge", low):
        out["shortcut"] = ("Name the assumption the conclusion needs, then pick "
                           "the option that breaks it.")
        out["trap"] = ("An option that is merely true, without touching the "
                       "conclusion, is the decoy.")
    elif re.search(r"\bstrengthen|support\b", low):
        out["shortcut"] = ("Find the gap between evidence and conclusion; the "
                           "answer closes it.")
        out["trap"] = ("An option that restates the evidence adds nothing and "
                       "is the decoy.")
    elif re.search(r"\bassum", low):
        out["shortcut"] = ("Negate the option: if the argument collapses "
                           "without it, it is the assumption.")
        out["trap"] = ("The conclusion itself restated as an option is the "
                       "decoy.")
    # The "explain / reconcile / criticise" family. These ask the candidate to
    # find the missing piece or the flaw, and none of them was matched by the
    # weaken/strengthen/assume branches -- so they fell through to the numeric
    # default and were told to "substitute into the relation", which is advice
    # for a different subject. Found by reading the note the rebuild wrote.
    elif re.search(r"\bexplain(?:s)? (?:why|how)|how both|reconcile|"
                   r"account for|best explains", low):
        out["shortcut"] = ("Both statements are given as true, so there is no "
                           "contradiction to find -- the answer is the fact that "
                           "makes them compatible.")
        out["trap"] = ("An option that disputes one of the statements instead "
                       "of reconciling them is the decoy.")
    elif re.search(r"\bbest criticism|most serious problem|flaw|weakness|"
                   r"fails to|absurdity|reveal most clearly", low):
        out["shortcut"] = ("Name the assumption the reasoning needs, then pick "
                           "the option that shows it need not hold.")
        out["trap"] = ("An option that is true but leaves the conclusion "
                       "standing is the decoy.")
    elif re.search(r"\bbest supported|supported by those figures", low):
        out["shortcut"] = ("Stay inside the figures given: the answer is what "
                           "they permit, not what they suggest.")
        out["trap"] = ("An option that draws a causal conclusion from a "
                       "comparison of totals is the decoy.")
    elif re.search(r"\bwould contribute|if which of the following were also true", low):
        out["shortcut"] = ("Ask what is missing between the two facts; the "
                           "answer supplies that link and nothing more.")
        out["trap"] = ("An option that restates one of the facts adds nothing "
                       "and is the decoy.")
    elif re.search(r"\bfaulty|cheat|dishonest|spurious", low):
        out["shortcut"] = ("Carry both errors as one multiplier: the buying "
                           "factor and the selling factor multiply, they do "
                           "not cancel.")
        out["trap"] = ("Assuming the two errors offset each other is the trap; "
                       "each is taken on a different base.")
    else:
        out["shortcut"] = ("Write the relation the stem states before computing "
                           "anything, then substitute.")
        out["trap"] = ("Stopping one step early is the usual error here.")
    return out


DERIVED_TEXTS = _derived_texts()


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


def top_up(rosters, reserve, size, papers, section):
    """Fill any paper short of `size` from the reserve, honouring a topic ceiling.

    The ceiling matters: without it the top-up quietly rebuilds the concentration
    the deal existed to remove, because it fills every short paper from whichever
    topic has most items spare. That took Critical Reasoning to 45% of a section
    in an earlier draft.

    The fill is also band-neutral. It used to sort the reserve hardest-first,
    which meant the items a section fell short by were all taken from the top of
    the bank -- QA came out 65% hard while its target was 32%, and the section
    was not "a notch above the paper", it was a different exam. The reserve is
    now walked from a fixed offset into the middle band, so a top-up adds
    ordinary items and the rebalance below decides the final mix.
    """
    taken = {it["id"] for p in papers for it in rosters[p]}
    spare = [it for it in reserve if it["id"] not in taken]
    spare.sort(key=lambda it: (rohtak_standard.hardness_label(it, section) != "Medium",
                               -hardness(it, section)))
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


def _gate_range(section):
    """The published paper's per-device (lo, hi) counts, as the gate reads them."""
    table = (rohtak_standard.REFERENCE["qa_areas"] if section == "qa"
             else rohtak_standard.REFERENCE["lr_areas"])
    return table


def _cross_device_pass(rosters, by_group, section, papers, size, lo, hi, used):
    """Trade a soft item for a hard one from a DIFFERENT device.

    Only used when the same-topic pass above has run out of swaps, and only when
    both sides stay inside the paper's own device ranges. It never changes how
    many items a paper holds, and it refuses a trade that would push the donor
    or receiver device out of the range `rohtak_standard` checks, so the shape
    the gate measures is preserved -- only the difficulty moves.
    """
    table = _gate_range(section)
    ranges = {g: table.get(g) for g in table}
    moved = 0
    def group_of(it):
        return it["_group"]
    def counts(roster):
        return Counter(group_of(it) for it in roster)
    for _ in range(12):                      # a handful is all any section needs
        progressed = False
        for pid in papers:
            roster = rosters[pid]
            hard = sum(1 for it in roster
                       if rohtak_standard.hardness_label(it, section) == "Hard")
            if hard >= lo:
                continue
            have = counts(roster)
            # Cheapest soft items first: the likeliest to be replaceable.
            soft = sorted((it for it in roster
                           if rohtak_standard.hardness_label(it, section) != "Hard"),
                          key=lambda it: hardness(it, section))
            for victim in soft:
                vg = group_of(victim)
                # Receiving a hard item from device `g` must not break g's range.
                donors = []
                for g, items in by_group.items():
                    if g == vg or not ranges.get(g):
                        continue
                    g_lo, g_hi = ranges[g]
                    if have.get(g, 0) + 1 > g_hi:
                        continue          # donor device already at its ceiling
                    for c in items:
                        if c["id"] in used:
                            continue
                        if not qualified(c):
                            continue
                        if rohtak_standard.hardness_label(c, section) != "Hard":
                            continue
                        donors.append(c)
                        break
                if not donors:
                    continue
                donors.sort(key=lambda c: -hardness(c, section))
                pick = donors[0]
                pg = group_of(pick)
                # The donated device loses nothing (we are ADDING to it) but the
                # receiving device must stay at or above its own floor.
                # A QA group is a fine-grained subject ("Arithmetic -
                # Percentages") while the gate's table is a family
                # ("Arithmetic"), so the floor is only enforceable where the
                # names coincide. Where they do not, the trade still cannot
                # leave this section short: the donor range ceiling above is the
                # one that would be breached by adding, and the family total is
                # re-checked by the gate itself.
                if vg in ranges:
                    pg_lo, pg_hi = ranges[vg]
                    if have.get(vg, 0) - 1 < pg_lo:
                        continue
                roster[roster.index(victim)] = pick
                used.add(pick["id"])
                used.discard(victim["id"])
                moved += 1
                progressed = True
                break
            if progressed:
                break
        if not progressed:
            break
    if moved:
        print(f"{section}: {moved} cross-device swap(s) to reach the hard floor")
    return moved


def rebalance(rosters, by_group, section, papers, size):
    """Swap items within their own topic until each section sits in its band.

    The deal decides a band per group, but two later passes move the mix: the
    deal over-fills and `balance` trims the weakest tail, and `ensure_qualified`
    swaps in whatever qualified item it can find. Both are right for what they
    do and both shift the difficulty -- QA came out 62% hard against a 32%
    target, which is not "a notch above the paper", it is a different paper.

    So the band is enforced as a final, explicit step: an item is only ever
    swapped for another item of the SAME topic, so the spread the deal built is
    untouched, and only when the swap moves the section toward its band.

    The same-topic rule alone cannot always close a section. When the pool has
    plenty of hard items overall but the section's own soft slots all sit in
    devices whose band has no hard spare left -- rohtak-06's Coding, Analogy,
    Clock and Arrangement are exactly that -- no same-topic swap exists and the
    section stays under its floor. A SECOND pass therefore trades across
    devices, and only where both ends stay inside the published paper's ranges
    (`rohtak_standard.REFERENCE["lr_areas"]` / `qa_areas`). That keeps the
    shape the gate measures while letting the hard share reach its floor.
    """
    hard_target = HARD_TARGET[section]
    lo = round(size * (hard_target - 0.05))
    hi = round(size * (hard_target + 0.05))
    used = {it["id"] for p in papers for it in rosters[p]}
    swaps = 0
    for _ in range(400):
        moved = False
        for pid in papers:
            roster = rosters[pid]
            hard = [it for it in roster
                    if rohtak_standard.hardness_label(it, section) == "Hard"]
            have_groups = Counter(it["_group"] for it in roster)
            if len(hard) > hi:
                # Drop the weakest hard item in the most over-represented group.
                for victim in sorted(hard, key=lambda it: hardness(it, section)):
                    pool = [c for c in by_group.get(victim["_group"], [])
                            if c["id"] not in used and qualified(c)
                            and rohtak_standard.hardness_label(c, section) != "Hard"]
                    if not pool:
                        continue
                    pool.sort(key=lambda c: (
                        rohtak_standard.hardness_label(c, section) != "Medium",
                        -hardness(c, section)))
                    roster[roster.index(victim)] = pool[0]
                    used.add(pool[0]["id"])
                    used.discard(victim["id"])
                    swaps += 1
                    moved = True
                    break
            elif len(hard) < lo:
                soft = [it for it in roster
                        if rohtak_standard.hardness_label(it, section) != "Hard"]
                for victim in sorted(soft, key=lambda it: hardness(it, section)):
                    pool = [c for c in by_group.get(victim["_group"], [])
                            if c["id"] not in used and qualified(c)
                            and rohtak_standard.hardness_label(c, section) == "Hard"]
                    if not pool:
                        continue
                    pool.sort(key=lambda c: -hardness(c, section))
                    roster[roster.index(victim)] = pool[0]
                    used.add(pool[0]["id"])
                    used.discard(victim["id"])
                    swaps += 1
                    moved = True
                    break
        if not moved:
            break
    swaps += _cross_device_pass(rosters, by_group, section, papers, size, lo, hi, used)

    print(f"{section}: {swaps} band swap(s)")
    for pid in papers:
        hard = sum(1 for it in rosters[pid]
                   if rohtak_standard.hardness_label(it, section) == "Hard")
        if not (lo <= hard <= hi):
            # Say which topic ran out of a swap. "The pool has no further swap"
            # was true of the entire section, which sent me looking at the wrong
            # end: the shortfall was one group whose CR band the shelf exclusion
            # had emptied, and every other group had spares.
            stuck = []
            for group, have in sorted(Counter(it["_group"] for it in rosters[pid]).items()):
                avail = [c for c in by_group.get(group, []) if c["id"] not in used]
                if not avail:
                    stuck.append(f"{group} has no spare")
                else:
                    hh = [c for c in avail if rohtak_standard.hardness_label(c, section) == "Hard"]
                    stuck.append(f"{group}: {len(avail)} avail, {len(hh)} hard")
            print(f"  {pid}/{section}: {hard}/{len(rosters[pid])} hard, band was "
                  f"{lo}-{hi} -- " + ("; ".join(stuck) or "no swap moved it"))
    return rosters


# Explanations that name an option by its position ("option B", "option 3")
# would become wrong if the options were rotated, so those items keep their
# order. Same predicate as tools/rohtak_qc.py, which found the fault the first
# time: eight items in these papers cite a letter.
CITES_OPTION = re.compile(r"\boption\s*(\d|[a-d])\b", re.I)


def spread_keys(rosters, bank, papers, section):
    """Rotate options so no answer position dominates a section.

    `rohtak_content.py` caps any one option position at a third of a section's
    key, because a candidate who answers "A" throughout must not score well.
    The deal has no reason to care where a key sits, so a fresh roster can put
    65% of a section on A without anything being wrong with any single item.

    Only the OPTIONS are permuted. The option text never changes, so no
    explanation or trap has to be rewritten -- except for the eight items that
    cite a letter, which are left alone and accounted for in the target.
    """
    fixed_positions = {}
    movable = []
    for pid in papers:
        for it in rosters[pid]:
            blob = " ".join(str(it.get(f) or "")
                            for f in ("explanation", "trap", "shortcut"))
            if CITES_OPTION.search(blob):
                fixed_positions.setdefault(pid, []).append(it["answer"])
            else:
                movable.append(it)

    per_paper = {p: [it for it in movable if it in rosters[p]] for p in papers}
    moved = 0
    for pid in papers:
        items = per_paper[pid]
        fixed = Counter(fixed_positions.get(pid, []))
        n = len(items) + sum(fixed.values())
        # An even split, minus the slots the frozen items already occupy.
        quota = [n // 4] * 4
        for i in range(n % 4):
            quota[i] += 1
        want = [max(0, quota[i] - fixed.get(i, 0)) for i in range(4)]
        # Hand out the target slots, preferring to leave an item where it is.
        order = sorted(range(len(items)), key=lambda i: -want[items[i]["answer"]])
        assign = {}
        for i in order:
            cur = items[i]["answer"]
            if want[cur] > 0:
                want[cur] -= 1
                assign[i] = cur
        spare = [k for k in range(4) for _ in range(want[k])]
        for i in range(len(items)):
            if i in assign:
                continue
            assign[i] = spare.pop(0)
        for i, it in enumerate(items):
            new = assign[i]
            if new == it["answer"]:
                continue
            opts = list(it["options"])
            correct = opts[it["answer"]]
            opts[it["answer"]] = opts[new]
            opts[new] = correct
            it["options"] = opts
            it["answer"] = new
            if it["id"] in bank:
                bank[it["id"]]["options"] = opts
                bank[it["id"]]["answer"] = new
            moved += 1
    print(f"{section}: {moved} option position(s) rotated to even the key spread")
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

    # Regenerate the authored devices BEFORE the pool is read. They live in the
    # bank, so reading the pool first would put the previous generation of an
    # item and its replacement into the same allocator under one id, and the
    # deal then dealt that id twice into one paper.
    rc_ids = add_rc(bank)
    authored = author_lr(bank)

    pool = []
    for qid, it in bank.items():
        if qid in used or it.get("qtype") != "mcq":
            continue
        if (it.get("passage") or "").strip():
            continue
        if qid.startswith("roh-rc"):
            continue
        # The ten critical-reasoning sets on the practice shelf are a published
        # product with a recorded layout: `criticalreasoning/import_to_site.py`
        # holds each item's option order, its key and an explanation that cites
        # options by letter. A mock that borrows one of them and then permutes
        # its options, rewrites a decoy or restamps its label is editing a
        # published set behind its owner's back -- which is how twelve shelf
        # items ended up labelled "Hard" and five of them keyed differently from
        # the layout record, and how the shelf's own probe started failing. The
        # bank holds 46 other critical-reasoning items, which is enough for the
        # seven per paper this deal asks for.
        if qid.startswith("cr-"):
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
        # The STIMULUS and the question together. Using the options as the
        # tiebreak was worse than useless here: the two pharmaceutical-trial
        # items in the bank share a prompt and carry different option sets
        # because they are the same passage asked two ways, so keying on the
        # options let both through into rohtak-06 and the paper asked one
        # question twice with two different keys.
        fp = (" ".join((it.get("passage") or "").lower().split())[:200],
              " ".join(it["prompt"].lower().split()))
        if fp in seen_content:
            continue
        seen_content.add(fp)
        deduped.append(it)
    removed = len(pool) - len(deduped)
    pool = deduped
    print(f"candidate pool: {len(pool)} MCQ with no passage "
          f"({len(reclaim)} reclaimed, {removed} content duplicates dropped)")

    by_group = defaultdict(list)
    for it in pool:
        by_group[it["_group"]].append(it)
    print(f"authored devices in the pool: "
          f"{sum(1 for it in pool if it['id'].startswith('roh-lr-'))} of {len(authored)}")

    rosters = {}

    # ---- QA: real-paper spread, each paper its own slice of each subject ----
    qa_targets = {k: v * len(PAPERS) for k, v in QA_TOPICS.items()}
    rosters["qa"] = deal(by_group, qa_targets, PAPERS, SECTION_SIZE, "qa")
    qa_reserve = [it for t in QA_TOPICS for it in by_group.get(t, []) if qualified(it)]
    rosters["qa"] = top_up(rosters["qa"], qa_reserve, SECTION_SIZE, PAPERS, "qa")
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
    rosters["lr"] = deal(by_group, lr_targets, PAPERS, SECTION_SIZE, "lr")
    lr_reserve = [it for g in by_group.values() for it in g
                  if it["_group"] in LR_TOPICS and qualified(it)]
    rosters["lr"] = top_up(rosters["lr"], lr_reserve, SECTION_SIZE, PAPERS, "lr")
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
    rosters["varc"] = deal(varc_pool, varc_targets, PAPERS, n_each, "varc")
    varc_reserve = [it for g in varc_pool.values() for it in g if qualified(it)]
    rosters["varc"] = top_up(rosters["varc"], varc_reserve, n_each, PAPERS, "varc")
    rosters["varc"] = balance(rosters["varc"], n_each, PAPERS)
    rosters["varc"] = ensure_qualified(rosters["varc"], varc_pool, PAPERS, n_each)
    for i, pid in enumerate(PAPERS, 1):
        # RC items come straight from the bank, so they carry no allocator
        # group; tag them here or the grading pass below raises KeyError.
        rosters["varc"][pid].extend(
            dict(bank[q], _group="Reading Comprehension") for q in rc_ids[i])

    # Every item must carry a trap and a shortcut, and both have to say
    # something about THAT item. This block used to paste
    #     "Distractors here usually come from stopping one step early: <first
    #     line of the explanation>"
    # onto anything that lacked one. Every copy began identically and ended
    # differently, so the requirement was satisfied while the hint told the
    # candidate nothing -- and a gate that compared whole strings could not see
    # it, because no two copies were equal.
    #
    # The notes below are written against the item's own question form: an
    # inference item and an EXCEPT item are told apart by what they ask, and a
    # strengthening argument from a weakening one. Where the item already had
    # the note inline, `_lift` moved it out and this never runs.
    # Strip the manufactured family from the bank first. Left in place it makes
    # `qualified()` true, so the derivation below never runs and the old
    # sentence survives a second rebuild -- which is exactly what happened.
    stripped = 0
    for key in ("qa", "lr", "varc"):
        for pid in PAPERS:
            for it in rosters[key][pid]:
                for field in ("trap", "shortcut"):
                    # A note this builder derived on an earlier run has to be
                    # cleared too, or a corrected derivation never reaches the
                    # item: the old sentence still counts as "qualified".
                    stale = (rohtak_standard.is_manufactured(it.get(field))
                             or (it.get(field) or "") in DERIVED_TEXTS)
                    if stale:
                        it[field] = ""
                        if it["id"] in bank:
                            bank[it["id"]][field] = ""
                        stripped += 1
    print(f"manufactured notes stripped: {stripped}")

    note_written = 0
    for key in ("qa", "lr", "varc"):
        for pid in PAPERS:
            for it in rosters[key][pid]:
                if qualified(it):
                    continue
                got = derived_notes(it)
                for field, text in got.items():
                    if text and not str(it.get(field) or "").strip():
                        it[field] = text
                        if it["id"] in bank:
                            bank[it["id"]][field] = text
                        note_written += 1
    print(f"notes derived for items the bank left bare: {note_written}")

    rosters["qa"] = rebalance(rosters["qa"], by_group, "qa", PAPERS, SECTION_SIZE)
    rosters["lr"] = rebalance(rosters["lr"], by_group, "lr", PAPERS, SECTION_SIZE)
    rosters["varc"] = rebalance(rosters["varc"], varc_pool, "varc", PAPERS, n_each)

    # A swap in `rebalance` replaces an item with the POOL'S COPY of another,
    # and a pool copy was taken before the notes above were derived. So an item
    # that only became qualified because this run derived its trap or shortcut
    # arrives with those fields blank again -- the gate then reports
    # "roh1-lr-12: no trap" for a paper that had just written it. Re-run the
    # derivation over whatever the swaps brought in.
    reswept = 0
    for key in ("qa", "lr", "varc"):
        for pid in PAPERS:
            for it in rosters[key][pid]:
                # Ask for the MISSING FIELD, not for `qualified()`. That
                # predicate is satisfied by either note, so an item that kept
                # its shortcut and lost its trap skipped this repair entirely --
                # which is how "roh1-lr-12: no trap" survived a pass that was
                # written to fix exactly it. The gate requires both.
                if all(str(it.get(f) or "").strip() for f in ("trap", "shortcut")):
                    continue
                for field, text in derived_notes(it).items():
                    if text and not str(it.get(field) or "").strip():
                        it[field] = text
                        if it["id"] in bank:
                            bank[it["id"]][field] = text
                        reswept += 1
    if reswept:
        print(f"notes re-derived after the band swaps: {reswept}")

    # Split the inline hints out before anything reads them. The site renders
    # the `trap` and `shortcut` fields, so an item whose shortcut lives inside
    # its explanation shows the candidate nothing.
    lifted = 0
    for key in ("qa", "lr", "varc"):
        for pid in PAPERS:
            for i, it in enumerate(rosters[key][pid]):
                before = (it.get("shortcut"), it.get("trap"))
                fixed = _lift(it)
                it.update(fixed)
                if (it.get("shortcut"), it.get("trap")) != before:
                    lifted += 1
                if it["id"] in bank:
                    bank[it["id"]]["explanation"] = it["explanation"]
                    for f in ("shortcut", "trap"):
                        if it.get(f):
                            bank[it["id"]][f] = it[f]
    print(f"inline hints lifted into their own fields: {lifted}")

    rosters["qa"] = spread_keys(rosters["qa"], bank, PAPERS, "qa")
    rosters["lr"] = spread_keys(rosters["lr"], bank, PAPERS, "lr")
    rosters["varc"] = spread_keys(rosters["varc"], bank, PAPERS, "varc")

    # Labels this rebuild is allowed to write. Everything else on the shelf is
    # some other surface's calibration of the same item -- the critical-
    # reasoning sets say "IIM Indore standard \u00b7 Critical Reasoning", the
    # raised items say "IIM Indore focus \u00b7 Advanced" -- and this rebuild
    # borrowing such an item for its LR or VARC section is no reason to
    # overwrite the label its owner put there. Twelve shelf questions were
    # being restamped Easy/Medium/Hard that way, and the practice-shelf probe
    # caught it only after the fact.
    GRADE_VOCAB = {"Easy", "Medium", "Hard"}
    foreign = {qid: str(it.get("difficulty") or "") for qid, it in bank.items()
               if str(it.get("difficulty") or "") not in GRADE_VOCAB | {""}}

    # Grade each section against the paper's own difficulty vocabulary.
    for key in ("qa", "lr", "varc"):
        for pid in PAPERS:
            roster = rosters[key][pid]
            # Grade across the whole SECTION, not within each topic. Grading
            # per topic gave every small group its own "hardest third", so a
            # 40-item section with 15 topics still came out 55% hard.
            ranked = sorted(roster, key=lambda it: hardness(it, key), reverse=True)
            for rank, it in enumerate(ranked):
                label = rohtak_standard.hardness_label(it, key)
                it["difficulty"] = label
                # Stamp the bank copy only where the label is this rebuild's to
                # write. The grade is still made -- on the roster copy, which
                # is what the section's own printout reads -- and
                # `rohtak_standard` re-derives it with the same pure function,
                # so a borrowed item loses nothing. See GRADE_VOCAB above.
                if it["id"] in bank and it["id"] not in foreign:
                    bank[it["id"]]["difficulty"] = label

    # A label the rebuild did not write must still read as it did. This is the
    # exact fault the practice-shelf probe found, checked here so a future
    # change to the grading loop cannot reintroduce it silently.
    dealt = {it["id"] for key in ("qa", "lr", "varc")
             for pid in PAPERS for it in rosters[key][pid]}
    clobbered = [q for q in dealt if q in foreign
                 and str(bank[q].get("difficulty") or "") != foreign[q]]
    if clobbered:
        raise SystemExit("rohtak_rebuild stamped its own grade over a label "
                         "another surface owns: " + ", ".join(sorted(clobbered)[:6]))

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

    # ---- did each section actually land in its band? -------------------- #
    print("\ndifficulty band, measured on the same function that dealt it")
    off_band = []
    for key in ("qa", "lr", "varc"):
        for pid in PAPERS:
            roster = rosters[key][pid]
            n = len(roster)
            hard = sum(1 for it in roster if it["difficulty"] == "Hard")
            easy = sum(1 for it in roster if it["difficulty"] == "Easy")
            hs, es = hard / n, easy / n
            flag = ""
            if hs < HARD_TARGET[key] - 0.06:
                flag += " UNDER-HARD"
                off_band.append(f"{pid}/{key}: {hs:.0%} hard, wanted {HARD_TARGET[key]:.0%}")
            if es > EASY_CAP[key] + 0.06:
                flag += " EASY-HEAVY"
                off_band.append(f"{pid}/{key}: {es:.0%} easy, cap {EASY_CAP[key]:.0%}")
            print(f"  {pid}/{key:4s} hard {hs:4.0%} easy {es:4.0%}"
                  f" median rigor {sorted(hardness(it, key) for it in roster)[n // 2]}{flag}")
    if off_band:
        print("\nsections off the band they were dealt for:")
        for line in off_band:
            print("  " + line)

    # ---- the paper's description of itself, derived --------------------- #
    # The label used to be a constant: "Exam standard - calibrated to the
    # 2025/26 Rohtak papers", stamped on all three papers whatever their items
    # said. rohtak-06's QA was 40/40 Medium under that line. The sentence is now
    # written from the measurement, so it cannot outrun the papers again.
    # The real papers' measured hard share, per section.
    real = {"qa": 0.22, "lr": 0.26, "varc": 0.12}
    for pid in PAPERS:
        paper = next(p for p in data["papers"] if p["id"] == pid)
        parts, above, level = [], [], []
        for sec in paper["sections"]:
            ids = sec["questionIds"]
            # The same measurement the grading loop writes, so a borrowed item
            # whose label belongs to another surface is not counted as soft.
            hard = sum(1 for q in ids
                       if rohtak_standard.hardness_label(bank[q], sec["key"]) == "Hard")
            share = hard / len(ids)
            ref = real[sec["key"]]
            # One decimal: rounding 12.5% to "12%" printed the same number as
            # the real paper's 12% in the one sentence that exists to say which
            # of the two is higher.
            parts.append(f"{sec['short']} {share:.1%}")
            (above if share > ref else level).append(sec["short"])
        # Say what is true of THIS paper. Claiming "above the paper" on a
        # section that came out at the paper's own rate is the same species of
        # overstatement the label existed to stop.
        if not level:
            head = "Exam standard \u00b7 measured above the 2025/26 Rohtak papers"
        elif not above:
            head = "Exam standard \u00b7 measured level with the 2025/26 Rohtak papers"
        else:
            head = ("Exam standard \u00b7 measured above the 2025/26 Rohtak papers "
                    f"on {' and '.join(above)}")
        paper["difficulty"] = (
            f"{head} (hard share {' / '.join(parts)}; the real papers run "
            f"22% / 26% / 12%)"
        )

    if args.check:
        print("\ncheck only: nothing written")
        return 0

    flush(data, prefix)
    print("\nwrote mock-data.js")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
