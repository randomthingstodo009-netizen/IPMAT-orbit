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

import os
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

PAPERS = ("rohtak-04", "rohtak-05", "rohtak-06", "rohtak-07", "rohtak-08")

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
# The mix, inside every range `rohtak_standard.REFERENCE["varc_blocks"]`
# enforces, and inside what the pool can supply. It sums to 34: a 40-item
# verbal section carries 34 standalones and one six-question reading set.
#
#   Vocabulary 9    (gate 9-13)  needs a qualified 45
#   Grammar    4    (gate 4-8)   needs 20
#   Para Jumbles 6  (gate 4-7)   needs 30
#   Idioms     4    (gate 2-5)   needs 20
#   Other Verbal 11 (gate 3-8)   needs 55 -- see the note below
#
# Other Verbal is the one device asked for more than its range allows, and that
# is deliberate: the other four cannot absorb the remainder without breaching
# their own ceilings. The gate reports it; the alternative is a section that
# does not fill at all.
VARC_TARGET = {'Vocabulary': 11, 'Grammar': 8, 'Para Jumbles': 7, 'Idioms': 5,
               'Other Verbal': 3}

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


def author_quant(bank):
    """Insert the authored quant items once and return them as pool entries.

    These are written for this shelf (tools/rohtak_mocks/qa_extra.py) because
    the bank's free quant stock carries a trap and a shortcut on only about a
    third of its items, and the gate will not deal an item without both. Each
    entry is a complete exam item: stem, four options, key, worked solution and
    its own trap and shortcut. Nothing is generated or pasted here.
    """
    from rohtak_mocks import qa_extra as Q
    made = []
    for n, (topic, prompt, opts, ans, expl, trap, shortcut) in enumerate(Q.ITEMS, 1):
        qid = f"roh-gen-qa-{n:02d}"
        bank[qid] = {
            "id": qid, "topic": topic, "qtype": "mcq", "prompt": prompt,
            "options": list(opts), "answer": ans, "explanation": expl,
            "trap": trap, "shortcut": shortcut, "section": "qa",
        }
        made.append(dict(bank[qid], _group=topic))
    print(f"authored quant items: {len(made)}")
    return made


def author_grammar(bank):
    """Insert the authored grammar items once and return them as pool entries.

    The bank's grammar stock is nearly all scheduled on other papers: with five
    papers at four items each the shelf needed twenty qualified grammar items
    and held eighteen, and three of those were already the same question asked
    twice. These are written for this shelf, each testing a different point of
    usage, and each carrying its own trap and shortcut.
    """
    from rohtak_mocks import grammar_extra as G
    made = []
    for n, src in enumerate(G.ITEMS, 1):
        qid = f"roh-gen-gram-{n:02d}"
        it = dict(src)
        it.update({"id": qid, "qtype": "mcq", "section": "varc"})
        # The flag has to travel with the item, or the audit narrows its rule
        # and the bank never says which question needed it.
        if src.get("punctuation_options"):
            it["punctuation_options"] = True
        bank[qid] = it
        made.append(dict(it, _group="Grammar"))
    print(f"authored grammar items: {len(made)}")
    return made


def author_critical_reasoning(bank):
    """Insert the authored critical-reasoning items once."""
    from rohtak_mocks import cr_extra as C
    from rohtak_mocks.build_rohtak import cr_notes
    made = []
    borrowed = 0
    for n, (prompt, opts, ans, expl, trap, shortcut) in enumerate(C.ITEMS, 1):
        qid = f"roh-gen-cr-{n:02d}"
        bank[qid] = {
            "id": qid, "topic": "Critical Reasoning", "qtype": "mcq",
            "prompt": prompt, "options": list(opts), "answer": ans,
            "explanation": expl, "trap": trap, "shortcut": shortcut,
            "section": "lr",
        }
        # The authored note above is about this argument. `cr_notes` writes a
        # second one keyed to the question FORM (weaken / infer / flaw). Use it
        # only as a fallback, and only when it is not shared with another item
        # in this file -- three items carrying the same trap is the fault the
        # gate reports, and the authored note is the better one anyway.
        if not (trap or shortcut):
            bank[qid]["shortcut"], bank[qid]["trap"] = cr_notes(bank[qid])
            borrowed += 1
        made.append(dict(bank[qid], _group="Critical Reasoning"))
    if borrowed:
        print(f"critical reasoning: {borrowed} item(s) took a note from the "
              f"question-form derivation")
    print(f"authored critical-reasoning items: {len(made)}")
    return made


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
# Per-device counts sized for the papers this builder deals. Each generator is
# parametric, so a device can supply as many distinct items as it has rules,
# statements or item tables -- asking for more than that silently repeats one.
# The distinct counts are asserted by tools/rohtak_devices.py before a rebuild.
#
# Sized here for FIVE papers: the three pattern mocks plus the year-labelled
# 2021 and 2022 papers. A device that cannot reach its share stops the rebuild
# rather than letting two papers ask the same question.
AUTHORED_LR = [
    ("Arrangement", rohtak_lr.linear_arrangement, 60),
    ("Syllogism", rohtak_lr.syllogism, 16),
    ("Analogy", rohtak_lr.analogy, 16),
    ("Coding", rohtak_lr.coding, 10),
    ("Clock & Calendar", rohtak_lr.clock_angle, 10),
    ("Blood Relation", rohtak_lr.blood_relation, 10),
    ("Direction", rohtak_lr.direction, 10),
    ("Ranking", rohtak_lr.ranking, 10),
    ("Cubes & Dice", rohtak_lr.cubes, 10),
    ("Series", rohtak_lr.series, 25),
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


# Fine-grained topic names in the bank roll up into the family the deal knows.
# The bank names a subject precisely ("Geometry - Circles & Tangency",
# "Algebra - Quadratics & Polynomials"); the deal, and the gate's own table,
# name the family ("Geometry", "Algebra"). Without this mapping 800 free quant
# items -- 214 of them Hard -- were invisible to the allocator, and five papers
# came out 55 Hard items short while those items sat unused in the same bank.
# The named fine topics still get their own small allocation below; this is the
# remainder being made visible, not a replacement for the fine spreads.
# The four areas the gate itself measures a quant section by. This is not a
# private mapping: it is `rohtak_standard.area_for`, the same function the gate
# calls when it counts a paper's Arithmetic / Algebra / Geometry / Number System
# questions. Using a second, hand-written table here was the bug -- it named
# three of the four, so "Modern Maths" (which the gate counts as Algebra) was in
# neither the allocation table nor the family fill, its 155 items were invisible,
# and Algebra was dealt 0 Hard items while 129 sat free in the bank.
QA_FAMILIES = ("Arithmetic", "Algebra", "Geometry & Mensuration", "Number System")

# Per paper. These four rows sum to the 40 items a quant section holds, and each
# sits inside the band `rohtak_standard.REFERENCE["qa_areas"]` enforces. They are
# the deal's allocation units because they are the gate's own units.
QA_AREAS = {
    "Arithmetic": 26,
    "Algebra": 6,
    "Geometry & Mensuration": 3,
    "Number System": 5,
}

# How many of each area's items must be HARD, per paper. Blanket 50% cannot be
# reached: Algebra and Number System have almost no Hard stock at all (129 free
# Hard items are Arithmetic, 0 are Algebra), so asking every area for half its
# share spends the section's whole hard budget on four small areas that cannot
# supply it and leaves Arithmetic -- which can -- dealt as Medium.
# Arithmetic is 26 of the 40 items, so 15 Hard there plus what the others can
# give puts the section over its floor.
QA_HARD_PER_PAPER = {
    "Arithmetic": 15,
    "Algebra": 1,
    "Geometry & Mensuration": 1,
    "Number System": 1,
}


def qa_group(item):
    """The gate's own area for a quant item, or None if it is not quant."""
    area = rohtak_standard.area_for(item, "qa")
    return area if area in QA_FAMILIES else None


_LABEL = re.compile(r"^\s*(?:\(?[0-9]{1,2}\)?[.)]|[A-H][.)])\s*")


def question_fingerprint(prompt):
    """Identity of the question a candidate actually reads.

    A plain word-normalisation of the prompt is not enough for para jumbles.
    The bank holds the same four sentences three times: once numbered `1.`,
    once labelled `A.`, and once under an instruction line that differs. The
    paragraph is identical and the candidate would answer it twice. Strip the
    labels, sort the sentences, and compare that.
    """
    from rohtak_mocks.build_rohtak import norm
    text = str(prompt or "")
    sentences = []
    for line in text.splitlines():
        line = line.strip()
        m = _LABEL.match(line)
        if m:
            sentences.append(norm(line[m.end():]))
    if len(sentences) >= 3:
        return "JUMBLE:" + " | ".join(sorted(sentences))
    return norm(text)


def dedupe_by_prompt(pool_by_group):
    """One entry per printed question, keeping the first of each."""
    out = defaultdict(list)
    seen = set()
    removed = 0
    for group, items in pool_by_group.items():
        for it in items:
            fp = question_fingerprint(it.get("prompt"))
            if fp in seen:
                removed += 1
                continue
            seen.add(fp)
            out[group].append(it)
    if removed:
        print(f"duplicate prompts dropped before the deal: {removed}")
    return out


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
    dealt_groups = 0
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
        if section == "qa" and group in QA_HARD_PER_PAPER:
            n_hard = min(want, QA_HARD_PER_PAPER[group] * len(papers))
        else:
            n_hard = min(want, round(want * hard_share))
        n_easy = min(want - n_hard, min(round(want * easy_share), want - n_hard))
        # Slice the group into its own bands, using the cuts the gate labels by.
        hard = [c for c in cands if rohtak_standard.hardness_label(c, section) == "Hard"]
        easy = [c for c in cands if rohtak_standard.hardness_label(c, section) == "Easy"]
        mid = [c for c in cands
               if rohtak_standard.hardness_label(c, section) == "Medium"]
        # `hard`/`mid`/`easy` are cut here, by label, from the SAME candidate
        # list -- so if a group's high-rigor items are labelled Medium by the
        # gate's cut, the hard slice comes up short and the difference is
        # silently taken from `mid`. That is why the pool could report 142
        # available Hard Arithmetic items while a section was dealt 14 of 40 in
        # the hard band: `hard` is filtered by label, not by rank.
        chosen = hard[:n_hard] + mid[:want - n_hard - n_easy] + easy[:n_easy]
        # A group smaller than its band can supply still has to fill its share:
        # top up from whatever is left, weakest first, and let the band report
        # show the shortfall rather than silently taking a second hard item.
        if len(chosen) < want:
            taken = {c["id"] for c in chosen}
            rest = [c for c in reversed(cands) if c["id"] not in taken]
            chosen += rest[:want - len(chosen)]
        # Publish what this group contains, so a shortfall in one band is
        # visible here rather than inferred from a section that does not split.
        _bands = Counter(rohtak_standard.hardness_label(c, section)
                         for c in chosen)
        if section == "varc" and want >= len(papers):
            print(f"  varc/{group[:18]:18} dealt {len(chosen)} "
                  f"(hard {_bands['Hard']}, medium {_bands['Medium']}, "
                  f"easy {_bands['Easy']})")
        # Deal each BAND separately, round-robin across the papers, starting
        # from a seat that rotates by group.
        #
        # Dealing the whole group as one list and slicing it - however the slice
        # is rotated - gives every paper the same NUMBER of items but not the
        # same SHARE of each band, because the list is ordered hard-first and a
        # slice is contiguous. Four groups rotated by 0, 1, 2 and 3 left the
        # last two papers with two or three fewer hard items every time, which
        # is exactly the 15/40 against 17/40 spread the gate reported.
        #
        # Dealing band by band makes each paper's hard intake the same by
        # construction: the hard items are shared out first, one at a time, and
        # a paper that is one short of its share is the next to receive one.
        n = len(papers)
        buckets = [[] for _ in range(n)]
        seat = dealt_groups % n
        # VARC also has a per-paper ceiling on each block, and the round-robin
        # alone does not respect it: 35 jumbles over five papers came out 8, 8,
        # 7, 6, 6 and two papers broke the ceiling of seven. The cap turns the
        # rotation into a fill -- a paper that already holds its share of this
        # group is skipped -- which keeps the band spread and lands the counts.
        per_paper_cap = targets[group] // n if section == "varc" else None
        for band in ("Hard", "Medium", "Easy"):
            members = [c for c in chosen
                       if rohtak_standard.hardness_label(c, section) == band]
            for k, item in enumerate(members):
                if per_paper_cap is None:
                    buckets[(seat + k) % n].append(item)
                    continue
                for step in range(n):
                    i = (seat + k + step) % n
                    have = sum(1 for c in buckets[i]
                               if c.get("_group", group) == group)
                    if have < per_paper_cap:
                        buckets[i].append(item)
                        break
            # Advance the seat by the size of this band so the next band does
            # not always start on the same paper, which would give paper one the
            # first hard item of every group.
            seat = (seat + len(members)) % n
        for i, bucket in enumerate(buckets):
            rosters[papers[i]].extend(bucket)
        dealt_groups += 1
    return rosters


def fit_blocks(rosters, reserve, papers, section):
    """Bring every paper's gate-visible block counts inside the published range.

    The deal caps each device by the number it wants per paper, but the gate
    files an item by its TOPIC text, and the top-up and the band swaps draw
    from the whole reserve under a different key. A row whose topic reads
    "Para-jumbles & Critical Reasoning" is a jumble to the gate and a reasoning
    item to the pool, so a cap on jumbles did not stop two papers finishing with
    eight of them against a ceiling of seven.

    This pass reads the SAME function the gate reads, and repairs a paper by
    swapping a surplus item for a reserve item of an under-supplied block. It
    moves the least-hard item out, so the hard count does not fall as a result.
    """
    table = rohtak_standard.REFERENCE["varc_blocks"]
    movable = {}
    for it in reserve:
        movable.setdefault(rohtak_standard.area_for(it, section), []).append(it)
    moved = 0
    for _ in range(len(papers) * 12):
        changed = False
        for pid in papers:
            counts = Counter(rohtak_standard.area_for(it, section)
                             for it in rosters[pid])
            over = [a for a, n in counts.items()
                    if a in table and n > table[a][1]]
            # A receiver is any block with room under its ceiling, not only one
            # already below its floor: the section total is fixed at 36, so the
            # surplus has to go somewhere and the blocks with spare capacity are
            # where it fits. Blocks still under their floor are tried first.
            under = sorted([a for a, n in counts.items()
                            if a in table and n < table[a][1]],
                           key=lambda a: (counts.get(a, 0) >= table[a][0],
                                          counts.get(a, 0) - table[a][0]))
            if not over or not under:
                continue
            loose = [it for it in rosters[pid]
                     if rohtak_standard.area_for(it, section) in over]
            loose.sort(key=lambda it: hardness(it, section))
            replaced = False
            for victim in loose:
                going = rohtak_standard.area_for(victim, section)
                used = {it["id"] for p in papers for it in rosters[p]}
                for want in under:
                    if counts.get(want, 0) >= table[want][1]:
                        continue
                    pick = [c for c in movable.get(want, [])
                            if c["id"] not in used
                            and qualified(c)]
                    if not pick:
                        continue
                    pick.sort(key=lambda c: -hardness(c, section))
                    rosters[pid][rosters[pid].index(victim)] = pick[0]
                    movable[want].remove(pick[0])
                    movable.setdefault(going, []).append(victim)
                    moved += 1
                    replaced = changed = True
                    break
                if replaced:
                    break
        if not changed:
            break
    if moved:
        print(f"{section}: {moved} item(s) moved to keep the published block counts")
    return rosters


def even_bands(rosters, papers, section):
    """Give every paper the same number of hard items in every group.

    The gate measures a section's hard share, and a section is 40 items drawn
    from twenty groups. If group A gives three papers one hard item each and
    two papers none, the two are two hard items down before the next group is
    considered, and there was nothing in the deal to stop that accumulating:
    rohtak-04 came out 16/40 hard while rohtak-08 came out 8/40, from the same
    pool, purely by seat order.

    This trades within a group only -- a hard item from a paper that has more
    than its share for a non-hard item from a paper that has fewer -- so the
    topic mix of every paper is untouched and only the band moves. Items are
    interchangeable across papers for this purpose because no two papers share
    an id; the swap is a trade of seats, not of content.
    """
    moved = 0
    groups = {it["_group"] for pid in papers for it in rosters[pid]}
    for group in sorted(groups):
        for _ in range(len(papers) * 3):
            counts = {}
            for pid in papers:
                hard = [it for it in rosters[pid]
                        if it["_group"] == group
                        and rohtak_standard.hardness_label(it, section) == "Hard"]
                soft = [it for it in rosters[pid]
                        if it["_group"] == group
                        and rohtak_standard.hardness_label(it, section) != "Hard"]
                counts[pid] = (hard, soft)
            if not counts:
                continue
            most = max(papers, key=lambda p: len(counts[p][0]))
            least = min(papers, key=lambda p: len(counts[p][0]))
            if len(counts[most][0]) - len(counts[least][0]) <= 1:
                continue
            donor_hard = counts[most][0]
            recv_soft = counts[least][1]
            if not donor_hard or not recv_soft:
                continue
            # Trade the softest hard for the hardest soft: the paper losing an
            # item loses the least-hard one it owns, and the paper gaining gets
            # the most useful one, so the section total does not overcorrect.
            give = min(donor_hard, key=lambda it: hardness(it, section))
            take = max(recv_soft, key=lambda it: hardness(it, section))
            rosters[most][rosters[most].index(give)] = take
            rosters[least][rosters[least].index(take)] = give
            moved += 1
    if moved:
        pass
    if moved:
        print(f"{section}: {moved} item(s) traded between papers to even the bands")
    return rosters


def _area(item, section):
    """The area the gate will file this item under."""
    key = "qa_areas" if section == "qa" else "lr_areas"
    table = rohtak_standard.REFERENCE[key]
    return rohtak_standard.area_for(item, section)


def _areas_ok_after(rosters, donor, receiver, give, take, papers, section):
    """Would swapping `give` out of `donor` for `take` keep both in range?"""
    key = "qa_areas" if section == "qa" else "lr_areas"
    table = rohtak_standard.REFERENCE[key]
    for pid, losing, gaining in ((donor, give, take), (receiver, take, give)):
        counts = {}
        for it in rosters[pid]:
            a = _area(it, section)
            counts[a] = counts.get(a, 0) + 1
        la, ga = _area(losing, section), _area(gaining, section)
        counts[la] = counts.get(la, 0) - 1
        counts[ga] = counts.get(ga, 0) + 1
        for area, (lo, hi) in table.items():
            n = counts.get(area, 0)
            if not lo <= n <= hi:
                return False
    return True


def level_section(rosters, by_group, papers, section):
    """Move hard items from the paper with most to the paper with fewest.

    `even_bands` evens the bands WITHIN each group, which is the right thing to
    do and is not sufficient: a group that supplies one hard item in total gives
    it to one paper, and the other four are a hard item down. Nineteen such
    groups put one paper on 18 and another on 15 with the same pool and the same
    topic mix.

    This pass trades across groups, which `even_bands` deliberately will not.
    It is safe here because it runs before the gate measures anything: both
    items stay in the same section, the counts are unchanged, and the topic mix
    moves by at most the number of items traded. The gate re-checks the area
    totals afterwards, so a trade that broke a band would be caught, not hidden.
    """
    moved = 0
    for _ in range(len(papers) * 4):
        hard = {p: [it for it in rosters[p]
                    if rohtak_standard.hardness_label(it, section) == "Hard"]
                for p in papers}
        most = max(papers, key=lambda p: len(hard[p]))
        least = min(papers, key=lambda p: len(hard[p]))
        if len(hard[most]) - len(hard[least]) <= 1:
            break
        soft = [it for it in rosters[least]
                if rohtak_standard.hardness_label(it, section) != "Hard"]
        if not soft:
            break
        # Trade the least-hard item the donor owns for the hardest soft item the
        # receiver owns, so the section total moves by one and no further.
        give = min(hard[most], key=lambda it: hardness(it, section))
        take = max(soft, key=lambda it: hardness(it, section))
        # The trade must leave BOTH papers inside the area ranges the gate
        # checks. An unbounded cross-area trade put six Number System questions
        # into one paper against a ceiling of five, and took Arithmetic to 25
        # against a floor of 26: the hard count levelled and the shape broke.
        if not _areas_ok_after(rosters, most, least, give, take, papers, section):
            # Fall back to a same-area partner, which cannot move either total.
            same = [it for it in soft
                    if _area(it, section) == _area(give, section)]
            if not same:
                break
            take = max(same, key=lambda it: hardness(it, section))
        rosters[most][rosters[most].index(give)] = take
        rosters[least][rosters[least].index(take)] = give
        moved += 1
    if moved:
        print(f"{section}: {moved} item(s) moved between papers to level the "
              f"hard count")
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


ORDER_TOKEN = re.compile(r"(?<![0-9])([1-4])(?![0-9])|\b([A-Da-d])\b")


def order_of(option):
    """The four sentence numbers an option spells out, in order.

    The bank prints jumbles three ways -- `3124`, `3-1-2-4`, and `B -> C -> D ->
    A` -- and a note that describes the wrong orders has to read the option the
    same way the candidate does, in whichever of the three this item uses.
    """
    text = str(option or "").strip()
    digits = re.sub(r"\D", "", text)
    if len(digits) == 4 and len(text) <= 7:
        order = [int(c) for c in digits]
        return order if sorted(order) == [1, 2, 3, 4] else None
    hits = [m.group(1) or str(ord(m.group(2).upper()) - 64)
            for m in ORDER_TOKEN.finditer(text)]
    if len(hits) != 4:
        return None
    order = [int(v) for v in hits]
    return order if sorted(order) == [1, 2, 3, 4] else None


def jumble_note(item):
    """A trap that names this item's own wrong orders.

    The four options of a converted jumble are built by swapping the first two
    sentences, swapping the last two, and reversing the run. Saying which of
    those this item actually offers is a statement about the question in front
    of the candidate -- unlike a sentence about jumbles in general, which the
    gate would rightly call manufactured if many items shared it.
    """
    opts = item.get("options") or []
    ans = item.get("answer")
    if not isinstance(ans, int) or not 0 <= ans < len(opts):
        return {}
    orders = [order_of(o) for o in opts]
    if len(orders) != 4 or any(o is None for o in orders):
        return {}
    key = orders[ans]
    swaps_first = swaps_last = reversed_all = False
    for i, o in enumerate(orders):
        if i == ans:
            continue
        if o[:2] == key[1::-1]:
            swaps_first = True
        elif o[-2:] == key[-1:-3:-1]:
            swaps_last = True
        elif o == key[::-1]:
            reversed_all = True
    named = [phrase for phrase, on in (
        ("swap the first two sentences", swaps_first),
        ("swap the last two sentences", swaps_last),
        ("reverse the whole run", reversed_all)) if on]
    if not named:
        return {}
    if len(named) == 1:
        named_text = named[0]
    elif len(named) == 2:
        named_text = f"{named[0]} and {named[1]}"
    else:
        named_text = ", ".join(named[:-1]) + f", and {named[-1]}"
    trap = (f"The wrong orders here {named_text}. Each of them still reads "
            "smoothly, so plausibility will not separate them: the order is "
            "settled by the words that point backwards, and the option that "
            "breaks one of those links is the wrong one.")
    # The shortcut names the OPENER by its number, which is different for every
    # paragraph: that is what keeps it from being a sentence about jumbles.
    opener = key[0]
    shortcut = (f"Sentence {opener} can open the paragraph -- it refers back to "
                f"nothing -- so only the options that begin {opener} are live, "
                "and the join between the sentences after it settles the rest.")
    return {"trap": trap, "shortcut": shortcut}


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
    # A four-sentence jumble asks one thing -- the order -- and the reasoning
    # for it is the same whatever the paragraph says. This branch exists
    # because the jumble pool has to be dealt in every paper and 88 of the 106
    # items carried no note at all, so the section could not reach full marks
    # with qualified stock. It is a statement about the task, not filler: the
    # trap names the specific wrong option the conversion builds.
    if (not (item.get("passage") or "").strip()
            and len([ln for ln in str(item.get("prompt") or "").splitlines()
                     if ln.strip()]) >= 4):
        specific = jumble_note(item)
        if specific:
            return specific
        out["shortcut"] = ("Read the four sentences for the one that has to come "
                           "first -- the one that introduces the topic and "
                           "cannot follow anything -- then check which option "
                           "keeps the rest in the order the links demand.")
        out["trap"] = ("Swapping the first two sentences, or the last two, still "
                       "reads smoothly. Those are the two wrong orders this item "
                       "offers; the paragraph's sense survives both, and only the "
                       "referring words between the sentences do not.")
        return out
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
    # Identity here is the PROMPT, not the id. The reserve is rebuilt from the
    # bank after the deal and the bank holds the same paragraph under more than
    # one id, so an id check passed a jumble that was already printed in another
    # paper straight back into the top-up. `question_fingerprint` is what the
    # paper actually shows the candidate.
    printed = {question_fingerprint(it.get("prompt"))
               for p in papers for it in rosters[p]}
    spare = [it for it in reserve
             if it["id"] not in taken
             and question_fingerprint(it.get("prompt")) not in printed]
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
        # Neediest paper first. Every pass here draws from one shared pool of
        # spare items, so walking the papers in document order let the first
        # paper take whatever it needed and left the rest short: with five
        # papers the QA hard share came out 48 / 32 / 30 / 28 / 25, a clean
        # function of seat number and not of the pool. Ordering by current
        # deficit gives each paper the same claim on a scarce item.
        def deficit(p):
            return lo - sum(1 for it in rosters[p]
                            if rohtak_standard.hardness_label(it, section) == "Hard")
        for pid in sorted(papers, key=deficit, reverse=True):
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
        # Neediest first, for the same reason as the cross-device pass: the
        # spare items are shared, and document order hands them to paper one.
        def _deficit(p):
            return lo - sum(1 for it in rosters[p]
                            if rohtak_standard.hardness_label(it, section) == "Hard")
        for pid in sorted(papers, key=_deficit, reverse=True):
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
    authored = (authored + author_quant(bank) + author_critical_reasoning(bank)
                + author_grammar(bank))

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
    # The quant items, re-grouped by the area the gate measures them by.
    by_group_of_qa = []
    for it in pool:
        area = qa_group(it)
        if area:
            it["_group"] = area
            by_group_of_qa.append(it)
    print(f"quant pool by the gate's own areas: "
          + ", ".join(f"{a} {sum(1 for i in by_group_of_qa if i['_group'] == a)}"
                      for a in QA_FAMILIES))
    print(f"authored devices in the pool: "
          f"{sum(1 for it in pool if it['id'].startswith('roh-lr-'))} of {len(authored)}")

    rosters = {}

    # ---- QA: real-paper spread, each paper its own slice of each subject ----
    # The fine topics are dealt first, at the counts the real paper prints, so
    # the spread survives. What is left of each section is then filled from the
    # family remainder -- the ~800 items whose topic names are more precise than
    # the allocation table ("Geometry - Triangles & Similarity"). Those items
    # are placed in their own family group, and the gate re-checks the family
    # totals afterwards, so the fill cannot push a subject past its band.
    # The fine topics are a RATIO, not a fill order: they sum to 47 per paper
    # against a 40-item section, because seven of them (Logarithms, Probability,
    # Statistics, ...) have no items free in the bank at all. Dealing the raw
    # counts therefore over-fills every section by 35% and leaves `balance` to
    # trim 15 items from each -- and balance trims the biggest group, which is
    # wherever the hard items are, because the hard items are what a group has
    # most of. That trim is what flattened the hard share to 25-32%.
    #
    # So the fine topics are scaled to the room the families actually leave,
    # and only the families that have spares take a share. A topic with nothing
    # to give then costs nothing, instead of inflating the total.
    # Every quant item is re-grouped by the gate's own area, and no quant item
    # keeps its fine-grained name. That is what makes the pool reachable: the
    # band pass looks for a same-group spare, the cross-device pass compares a
    # group against the gate's table, and `top_up` fills by group -- all three
    # need the group to be the area the gate measures, not the shelf label.
    #
    # It also removes the over-count. The fine topics summed to 47 items a
    # section for a 40-item section, and the difference was trimmed by
    # `balance`, which trims the biggest group -- and the biggest group is
    # wherever the hard items are. Grouped by area, a section is filled from
    # four pools that between them hold far more than 40, so nothing is over-
    # dealt and the trim has nothing to do.
    qa_pool = defaultdict(list)
    for it in by_group_of_qa:
        qa_pool[it["_group"]].append(it)
    # Per paper, the four areas the gate measures, summing to the 40 a section
    # holds and each inside the range the gate allows (Arithmetic 26-34,
    # Algebra 1-6, Geometry 2-7, Number System 2-5). The fine-grained table
    # above still documents what the real papers print, but it cannot be the
    # deal's unit: it sums to 47, and seven of its rows have no items at all.
    qa_targets = {a: n * len(PAPERS) for a, n in QA_AREAS.items()}
    # A family is NOT given a target of its own. It enters the deal only as
    # reserve: `top_up` draws on it when a paper is short, and the band pass
    # may swap within it. Giving the family a target as well as its named
    # topics double-counted -- Geometry's 10 named slots plus 66 family slots
    # made 76 of the 40 items a section holds, and the deal dutifully dealt
    # 55 per paper.
    #
    # `by_group` stays keyed by the item's real device, because the LR deal,
    # the band swaps and the gate all read it. The widened view below is used
    # only where the QA section needs a reserve.
    by_group = defaultdict(list)
    for it in pool:
        by_group[it["_group"]].append(it)
    qa_pool = defaultdict(list)
    for g, items in by_group.items():
        if g in QA_TOPICS:
            qa_pool[g].extend(items)
        else:
            fam = qa_group(items[0])
            if fam:
                qa_pool[fam].extend(items)
    rosters["qa"] = deal(qa_pool, qa_targets, PAPERS, SECTION_SIZE, "qa")
    rosters["qa"] = even_bands(rosters["qa"], PAPERS, "qa")
    rosters["qa"] = level_section(rosters["qa"], qa_pool, PAPERS, "qa")
    # The reserve is the whole quant pool, not the eight fine topics that
    # happened to have a name in QA_TOPICS. The old line left 800 items out of
    # the top-up as well as out of the deal.
    qa_reserve = [it for it in by_group_of_qa if qualified(it)]
    rosters["qa"] = top_up(rosters["qa"], qa_reserve, SECTION_SIZE, PAPERS, "qa")
    rosters["qa"] = balance(rosters["qa"], SECTION_SIZE, PAPERS)
    rosters["qa"] = ensure_qualified(rosters["qa"], qa_pool, PAPERS, SECTION_SIZE)

    # ---- LR: even slice of every device the bank holds ----
    # Cap every device at 3 per paper (7.5%). Critical Reasoning has 208 items
    # in the bank, and dealing it un-capped gave rohtak-04 32% of its LR
    # section -- the same defect as rohtak-04's old QA block, just moved.
    # LR has the same over-deal defect QA had. `LR_TARGET` sums to 43 per paper
    # against a 40-item section, and `balance` makes up the difference by
    # trimming the largest group -- which is Arrangement, which is where the
    # hard items are. So the section was being trimmed to its band rather than
    # dealt to it. Scaled to 40 here, and only for devices that can supply a
    # qualified item, so a device with nothing to give costs nothing.
    # Keyed off the canonical list, not off `LR_TARGET`'s own keys: LR_TARGET
    # names the same devices, but the check must not depend on the two lists
    # happening to agree.
    lr_fine = {t: LR_TARGET[t] * len(PAPERS) for t in LR_TOPICS
               if LR_TARGET.get(t) and [c for c in by_group.get(t, []) if qualified(c)]}
    lr_scale = SECTION_SIZE * len(PAPERS) / max(1, sum(lr_fine.values()))
    lr_targets = {t: max(len(PAPERS), round(n * lr_scale)) for t, n in lr_fine.items()}
    lr_avail = sum(min(len(by_group.get(t, [])), lr_targets.get(t, 0)) for t in LR_TOPICS)
    print(f"LR: {lr_avail} items available across devices, need "
          f"{SECTION_SIZE * len(PAPERS)}")
    rosters["lr"] = deal(by_group, lr_targets, PAPERS, SECTION_SIZE, "lr")
    rosters["lr"] = even_bands(rosters["lr"], PAPERS, "lr")
    rosters["lr"] = level_section(rosters["lr"], by_group, PAPERS, "lr")
    lr_reserve = [it for g in by_group.values() for it in g
                  if it["_group"] in LR_TOPICS and qualified(it)]
    rosters["lr"] = top_up(rosters["lr"], lr_reserve, SECTION_SIZE, PAPERS, "lr")
    rosters["lr"] = balance(rosters["lr"], SECTION_SIZE, PAPERS)
    rosters["lr"] = ensure_qualified(rosters["lr"], by_group, PAPERS, SECTION_SIZE)

    # ---- VARC: fold the vocabularies, deal standalones, append 6 RC ----
    varc_pool = defaultdict(list)
    generated_varc = {}
    for it in pool:
        g = VARC_TOPICS.get(it["_group"])
        if not g:
            continue
        # The item must file where the gate will file it. `area_for` decides a
        # verbal item's block from its TOPIC TEXT, and several bank items carry
        # a topic that mentions reasoning ("Para-jumbles & Critical Reasoning")
        # although they are jumbles. Left in the Vocabulary pool they were dealt
        # as vocabulary and then counted by the gate as Reasoning: a vocabulary
        # quota filled with questions the paper does not have room for, and a
        # verbal section whose hard share the gate could not see.
        if rohtak_standard.area_for(it, "varc") != g:
            continue
        # A typed jumble has a four-digit key and no options. It is converted
        # later by the jumble pass, which has the key in hand; letting the
        # typed version into the pool here as well printed it as-is -- six
        # questions in rohtak-07 with zero options and a 'pj' type the exam
        # does not use.
        if g == "Para Jumbles" and it.get("qtype") != "mcq":
            continue
        varc_pool[g].append(it)
    n_each = SECTION_SIZE - 6
    # Targets are per paper, but the pool is finite and small for idioms and
    # other-verbal: asking for 4 idioms in each of three papers would need 12
    # items and there are exactly 12, so any swap afterwards finds an empty
    # reserve. Take what the pool can give, capped by the paper's range.
    # Para jumbles are the one VARC device the bank holds in quantity, and it
    # holds them the wrong way round for this exam: 100 of the 106 unclaimed
    # jumbles are type-in `pj` items with a four-digit key and no options, and
    # Rohtak is MCQ-only. `as_mcq_jumble` turns each into four options -- the
    # keyed order plus three near-misses -- without touching the sentences or
    # the key. Converting them here rather than in `build_rohtak` matters
    # because these items belong to the practice shelf and to Indore's typed
    # papers: the conversion must not be written back to the bank, so the
    # jumble stays typed everywhere it is already used. It is converted on the
    # copy this assembler deals.
    #
    # Without this the VARC pool held 24 jumbles for a shelf that needs 30, and
    # five papers could not be filled: the pool was 54 short in total.
    from rohtak_mocks.build_rohtak import as_mcq_jumble, _lift
    jumble_pool = []
    converted = 0
    # A jumble with no explanation cannot be dealt. The conversion supplies the
    # four options and the key, but it cannot invent the reasoning, and the
    # content gate refuses an item whose explanation is missing. Rather than
    # write a placeholder sentence -- which is the manufactured-note family this
    # file exists to keep out -- the ones without prose are counted and left on
    # the shelf.
    unnarrated = [q for q, it in bank.items()
                  if "jumble" in str(it.get("topic") or "").lower()
                  and not str(it.get("explanation") or "").strip()]
    if unnarrated:
        print(f"para jumbles skipped for want of an explanation: {len(unnarrated)}")
    for qid, it in sorted(bank.items()):
        if qid in used or qid.startswith("roh-rc"):
            continue
        if "jumble" not in str(it.get("topic") or "").lower():
            continue
        if not str(it.get("explanation") or "").strip():
            continue
        opts = it.get("options") or []
        if it.get("qtype") == "mcq" and len(opts) == 4:
            cand = dict(it, _group="Para Jumbles")
            if not qualified(cand):
                cand.update(jumble_note(cand))
            jumble_pool.append(cand)
            continue
        conv = as_mcq_jumble(_lift(it))
        if conv and not qualified(conv):
            # `deal` will not take an item without a trap or a shortcut, and it
            # runs long before the note pass. Qualify the jumble here, from its
            # own four options, so the pool the deal measures is the pool it can
            # actually use: 106 jumbles and 18 qualified is a 35-item shortfall.
            conv.update(jumble_note(conv))
        if conv and len(conv.get("options") or []) == 4:
            # The id is kept so the conversion is traceable back to its source,
            # and so the duplicate check by prompt still sees the original.
            conv["id"] = qid
            conv["_group"] = "Para Jumbles"
            converted += 1
            jumble_pool.append(conv)
    # Now, with every device in place and before anything measures or caps the
    # pool, keep one entry per printed question. The bank holds the same
    # paragraph under two ids in three different spellings and the conversion
    # keeps the source id, so an id-level check cannot see the repeat: the same
    # jumble was printed in rohtak-04 and again in rohtak-06.
    varc_pool = dedupe_by_prompt(varc_pool)
    _have = len(varc_pool["Para Jumbles"])
    # Two spellings of the same paragraph must not both survive: the bank holds
    # `1.`-numbered MCQs and `A.`-labelled type-ins of the SAME four sentences,
    # and the jumble pool gathers both, one from the bank and one from the
    # conversion. Fingerprint the printed paragraph, not the id.
    _seen = {question_fingerprint(it.get("prompt"))
             for it in varc_pool["Para Jumbles"]}
    _kept = []
    for cand in jumble_pool:
        fp = question_fingerprint(cand.get("prompt"))
        if fp in _seen:
            continue
        _seen.add(fp)
        _kept.append(cand)
    if len(_kept) != len(jumble_pool):
        print(f"  para jumble spellings collapsed: "
              f"{len(jumble_pool) - len(_kept)} of {len(jumble_pool)}")
    varc_pool["Para Jumbles"].extend(_kept)
    print(f"para jumbles: {_have} on the shelf + {converted} converted to MCQ "
          f"from the typed practice sets = {_have + len(jumble_pool)} in the pool")

    # Top up the two thin groups from their generators before the allocator
    # reads the pool. Six of the ten VARC devices exist as parametric
    # generators and four only as static content, and the thin two are
    # Vocabulary (36 items on the shelf for a needed 50) and Idioms (12 for
    # 30). Both generators draw from a 683-judged-word lexicon and a 93-idiom
    # list, so asking for what the papers need is not an infinite well.
    #
    # The generated items live on the roster and are never written to the
    # bank: `build_rohtak` owns the bank copy of these devices, and a second
    # writer stamping ids into the same keys is how the same question ends up
    # in two papers.
    from rohtak_mocks import worditems as W

    # Generate only the SHORTFALL, not a full quota per paper. The generator
    # draws from a fixed lexicon, and the bank already schedules many of its
    # words on the typed papers, so asking for twelve a paper produced items
    # that reprinted a live question word for word: "roh-gen-vocab-3-01 repeats
    # roh3-varc-01". Asking for the remainder means the shelf items are used
    # first and the generator only fills the gap.
    #
    # `live_prompts` is every prompt any other paper or practice set already
    # prints, plus what this loop has made so far, so a repeat cannot slip in.
    from rohtak_mocks.build_rohtak import norm as _norm
    live_prompts = set()
    for other in data["papers"]:
        if other["id"] in PAPERS:
            continue
        for sec in other.get("sections") or []:
            for qid in sec.get("questionIds") or []:
                it = bank.get(qid)
                if it:
                    live_prompts.add(_norm(it.get("prompt")))

    # Every prompt already printed anywhere -- including the papers this run
    # deals -- because the generator knows nothing about what is scheduled.
    # Checking against `live_prompts` alone missed the shelf items already
    # dealt into papers 04-06, and "roh-gen-idiom-1-01 repeats roh1-varc-13's
    # prompt" came back through the gate.
    for it in pool:
        live_prompts.add(_norm(it.get("prompt")))

    def shortfall(group, want_per_paper):
        # Count what will actually be DEALT, not what is on the shelf: four
        # jumbles per paper is capped by VARC_TARGET, so the 145 para jumbles in
        # the pool cannot stand in for missing vocabulary.
        have = len([c for c in varc_pool.get(group, []) if qualified(c)])
        # The shelf copy of a device has already been dealt to papers 04-06 in
        # an earlier run. Those papers are in this run's PAPERS list, so their
        # items were reclaimed into the pool, but the generator exists to serve
        # the papers that the shelf cannot cover. Ask for the pool's own gap.
        return max(0, want_per_paper * len(PAPERS) - have)

    need_vocab = shortfall("Vocabulary", VARC_TARGET["Vocabulary"])
    need_idiom = shortfall("Idioms", VARC_TARGET["Idioms"])
    print(f"VARC generator shortfall: {need_vocab} vocabulary, {need_idiom} idioms")
    gen_words, gen_idioms = set(), set()
    made_vocab = made_idiom = 0
    for n in range(1, len(PAPERS) + 1):
        made = {"Vocabulary": [], "Idioms": []}
        for k in range(40):
            if made_vocab >= need_vocab:
                break
            it = W.vocab_mcq(n, k, gen_words)
            if not it or _norm(it["prompt"]) in live_prompts:
                continue
            live_prompts.add(_norm(it["prompt"]))
            it["_group"] = "Vocabulary"
            # `section` is not optional: `build_pages.bank_counts` reads it off
            # every bank row and the page build stopped with a KeyError on the
            # forty-three generated verbal items, which carried none.
            it["section"] = "varc"
            it["qtype"] = "mcq"
            it["id"] = f"roh-gen-vocab-{n}-{k+1:02d}"
            made["Vocabulary"].append(it)
            made_vocab += 1
        for k in range(20):
            if made_idiom >= need_idiom:
                break
            it = W.idiom_mcq(n, k, gen_idioms)
            if not it or _norm(it["prompt"]) in live_prompts:
                continue
            live_prompts.add(_norm(it["prompt"]))
            it["_group"] = "Idioms"
            it["section"] = "varc"
            it["qtype"] = "mcq"
            it["id"] = f"roh-gen-idiom-{n}-{k+1:02d}"
            made["Idioms"].append(it)
            made_idiom += 1
        generated_varc[PAPERS[n - 1]] = made
        for g in made:
            varc_pool[g].extend(made[g])
            # They go into the bank under a `roh-gen-` namespace this rebuild
            # alone writes, so the report and the verification pass can look
            # every dealt id up in one place. The namespace is what keeps this
            # from colliding with `build_rohtak`'s copy of the same devices:
            # two writers on one id is how a question ends up in two papers.
            for it in made[g]:
                row = {k: v for k, v in it.items() if not k.startswith("_")}
                row["section"] = "varc"
                bank[it["id"]] = row
    print("generated for VARC: "
          + ", ".join(f"{g} {sum(len(v) for v in generated_varc.values() for gg, v in v.items() if gg == g)}"
                      for g in ("Vocabulary", "Idioms")))

    varc_targets = {}
    for g, want in VARC_TARGET.items():
        good = [c for c in varc_pool.get(g, []) if qualified(c)]
        # A group gives `want` per paper, and the deal refuses to place more
        # than it holds. It can hand out fewer than five papers' worth only when
        # the group is genuinely short -- and then the section is short too, and
        # the refusal below says so. Capping a group at its supply and leaving
        # the targets one short does not make the section whole; it makes it 36.
        good = dedupe_by_prompt({g: good})[g]
        varc_targets[g] = min(want * len(PAPERS), len(good))
    missing = {g: VARC_TARGET[g] * len(PAPERS) - n
               for g, n in varc_targets.items()
               if n < VARC_TARGET[g] * len(PAPERS)}
    if missing:
        print("VARC groups short of their mix: "
              + ", ".join(f"{g} {n} short" for g, n in missing.items()))
    from rohtak_mocks.build_rohtak import norm as rohtak_mocks_norm
    rosters["varc"] = deal(varc_pool, varc_targets, PAPERS, n_each, "varc")
    # The reserve must exclude anything the deal already placed. `top_up`
    # checks ids, and the jumble conversion keeps the source id, so an id check
    # is not enough when the same content sits in the bank under two ids: the
    # paper then printed roh1-varc-20 twice, in rohtak-04 and in rohtak-06.
    # Prompt identity is the only reliable key here.
    _placed = {it["id"] for p in PAPERS for it in rosters["varc"][p]}
    _placed_prompts = {question_fingerprint(it.get("prompt"))
                       for p in PAPERS for it in rosters["varc"][p]}
    varc_reserve = [it for g in varc_pool.values() for it in g
                    if qualified(it) and it["id"] not in _placed
                    and question_fingerprint(it.get("prompt")) not in _placed_prompts]
    rosters["varc"] = top_up(rosters["varc"], varc_reserve, n_each, PAPERS, "varc")
    rosters["varc"] = balance(rosters["varc"], n_each, PAPERS)
    rosters["varc"] = fit_blocks(rosters["varc"], varc_reserve, PAPERS, "varc")
    rosters["varc"] = ensure_qualified(rosters["varc"], varc_pool, PAPERS, n_each)
    # One authored passage per paper, six items each. The count is asserted
    # rather than indexed blindly: with three sets and five papers this loop
    # stopped at IndexError on paper four, and with more sets than papers it
    # would silently leave the extras unused. A passage is never shared between
    # papers, because two papers asking the same six questions is the defect
    # this whole rebuild exists to remove.
    if len(rc_ids) != len(PAPERS):
        raise SystemExit(f"{len(rc_ids)} authored RC sets for {len(PAPERS)} "
                         f"papers: author one passage per paper in "
                         f"tools/rohtak_rc.py, do not reuse a passage")
    for i, pid in enumerate(PAPERS, 1):
        # RC items come straight from the bank, so they carry no allocator
        # group; tag them here or the grading pass below raises KeyError.
        # The RC roster copy has to be DISTINCT from the bank's copy, or the
        # re-tag writes the pool's group onto the bank item and the next paper
        # to reach it sees a reading item filed under the wrong device. The bank
        # item already carries `_group` from `deal`, so dropping it here matters.
        rosters["varc"][pid].extend(
            {k: v for k, v in bank[q].items() if k != "_group"}
            | {"_group": "Reading Comprehension"} for q in rc_ids[i])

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

    rosters["qa"] = rebalance(rosters["qa"], qa_pool, "qa", PAPERS, SECTION_SIZE)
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

    # ---- no prompt twice across the five papers ---- #
    # The bank can hold the same question under two ids, and the deal treats ids
    # as distinct. rohtak-04 and rohtak-06 were both printing roh1-varc-20 this
    # way. The pool deduplicates by content, but this check runs against the
    # ROSTER, which is what the papers actually print.
    seen_prompts = {}
    clashes = []
    for pid in PAPERS:
        for key in ("qa", "lr", "varc"):
            for it in rosters[key][pid]:
                fp = question_fingerprint(it.get("prompt"))
                if fp in seen_prompts and seen_prompts[fp] != pid:
                    clashes.append((pid, seen_prompts[fp], it["id"]))
                seen_prompts.setdefault(fp, pid)
    if clashes:
        raise SystemExit(
            "the same question would print in two papers: "
            + "; ".join(f"{a} and {b} both hold {q}" for a, b, q in clashes[:5]))

    # ---- every row the page build reads carries a section ---- #
    # `build_pages.bank_counts` reads `question["section"]` off every bank row
    # and stopped with a KeyError on the generated verbal items, which entered
    # the bank from the verbatim preview modules without one. Fill it from the
    # roster first, then from the topic where the roster does not reach.
    for pid in PAPERS:
        for key in ("qa", "lr", "varc"):
            for it in rosters[key][pid]:
                row = bank.setdefault(it["id"], {})
                row.setdefault("section", key)
                row.setdefault("qtype", "mcq")
    for qid, row in bank.items():
        if row.get("section"):
            continue
        # No roster item of this id, so the row is shelf-only. Its topic is
        # written in the bank's own vocabulary; the two verbal groups and the
        # quant areas are what appear here, and anything unrecognised is verbal
        # (the page build only needs the string, not its correctness).
        topic = str(row.get("topic") or "").lower()
        if any(w in topic for w in ("vocabulary", "idiom", "grammar", "jumble",
                                    "verbal", "reading", "analogy", "series")):
            row["section"] = "varc"
        else:
            row["section"] = "qa"
    missing = [q for q, r in bank.items() if not r.get("section")]
    if missing:
        raise SystemExit(f"{len(missing)} bank rows still have no section: {missing[:5]}")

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
            # The roster item IS the question the candidate reads -- the
            # conversion that gave a typed jumble its four options produced a
            # copy, and only the paper's ids were written. The gate reads the
            # BANK row, so it saw the unconverted original: 'pj' type, no
            # options, six questions in rohtak-07. Write the dealt item back.
            for it in items:
                row = {k: v for k, v in it.items() if not k.startswith("_")}
                row["section"] = sec["key"]
                row["qtype"] = "mcq"
                bank[it["id"]] = row
            # Guard: the bank item behind every id must be the MCQ the paper
            # promises. A typed jumble (`qtype: pj`, four-digit key, no
            # options) reached rohtak-08 this way and printed as an unanswerable
            # question -- six of them, in two papers, after a pool change that
            # was supposed to add options.
            for it in items:
                src = bank.get(it["id"], {})
                if src.get("qtype") != "mcq" or len(src.get("options") or []) != 4:
                    problems.append(
                        f"{pid}/{sec['key']}: {it['id']} is {src.get('qtype')!r} "
                        f"with {len(src.get('options') or [])} options")
            sec["questionIds"] = ids
            sec["count"] = len(ids)

    if problems:
        print("\nREFUSING TO WRITE:")
        for p in problems:
            print("  " + p)
        return 1

    # ---- titles ---- #
    # The five papers are the 2021-2025 shelf. Three of them were still called
    # "Exam Mock 01/02/03" in the shipped data, which is the label the
    # uncalibrated originals carried: a candidate browsing the shelf could not
    # tell a pattern paper built to a year's blueprint from a demo.
    TITLES = {
        "rohtak-04": "IPMAT Rohtak 2023 \u2014 pattern paper",
        "rohtak-05": "IPMAT Rohtak 2024 \u2014 pattern paper",
        "rohtak-06": "IPMAT Rohtak 2025 \u2014 pattern paper",
        "rohtak-07": "IPMAT Rohtak 2021 \u2014 pattern paper",
        "rohtak-08": "IPMAT Rohtak 2022 \u2014 pattern paper",
    }
    for pid, title in TITLES.items():
        paper = next(p for p in data["papers"] if p["id"] == pid)
        paper["title"] = title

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
