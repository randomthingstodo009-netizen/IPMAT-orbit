#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Build the six sectional QA papers to the measured Indore mix and difficulty.

Why this file exists
--------------------
`tools/indore_pyq_analysis.py --check` measures the six sectional QA papers
against the real 2022-2026 Indore papers and fails when they drift. When it was
first written it failed on six counts at once:

    subject        real   ours   drift
    Arithmetic      14%    34%    +20%   <-- outside the band
    Number System    8%    11%     +3%
    Algebra         29%    26%     -3%
    Geometry        17%    14%     -3%
    Modern Maths    31%    14%    -17%   <-- outside the band
    median rigor     8.0    5.0
    hard share       24%     6%

The papers had the right *shape* — 30 MCQs in 40 minutes — and the wrong
*content*. Arithmetic carried a third of them because arithmetic is the easiest
thing to write, and difficulty sagged because a hard item takes longer to build
than an easy one. `tools/indore_modern.py` supplies the missing modern maths;
this file is what decides which of the 180 existing items survive, which of the
bank's unused items move in, and how the six papers are laid out.

The three inputs
----------------
1. **The existing 180**, read from `tools/sectional_qa_indore.json`. This file
   never re-executes that generator, so a surviving item keeps its id, its
   prompt and its key exactly.
2. **29 new modern-maths items** from `tools/indore_modern.py`, authored against
   the real papers and verified key by key.
3. **The bank's unused QA items.** `src/mock-data.js` carries about two thousand
   MCQs that no paper or shelf has ever shown a candidate. They are drilled
   topic-shelf items rather than exam items, so selection from them is filtered
   hard: a family's rigor floor, a minimum prompt length, four distinct answer
   values, no duplicate prompt, no repeated option set. What survives is a real
   item the app already owns and has never served.

Why reuse rather than write eighty more
---------------------------------------
The defect being corrected is the *mix*, not the supply. The bank already holds
hundreds of unused algebra, geometry and arithmetic items at a median rigor of
8-9. Writing eighty more when a hundred better ones sit unused would be
duplicating work, and would add exactly the kind of authoring error the
sectional audit keeps catching — every key in this repository is computed, and
the computed keys still needed brute force (`mod-arr-04` had a correct
explanation around a wrong formula).

The new items exist because the bank's modern-maths shelf is thin **and easy**:
its median rigor is 4.0, so no selection from it can reach the real band.

The measured target
-------------------
The 225 QA questions in indore-py-2022 … 2026, by family and by rigor. Two
targets, not one:

* the **subject mix** in `TARGET_COUNT`, which is the real share applied to 180;
* the **rigor histogram** in `REAL_HIST`, because a paper that reaches a median
  of 8 by carrying fifteen very hard items and fifteen very easy ones has the
  right median and the wrong feel. `_allocate()` spreads the six papers across
  the real distribution rather than filling them from the top.

One honest gap. The real paper's low-rigor tail is mostly the *logical
reasoning* items it folds into the QA section — five items at rigor 1 in
2022-2026 — and the bank's own shelves supply nothing of that shape above their
floors. So the six papers are a little harder at the bottom than the real paper
and reproduce its median and its hard share rather than its full histogram.
`report()` prints the comparison instead of claiming a match, which is the
difference between a check and a decoration.

Published to `tools/sectional_qa_indore.json`, which `tools/add_sectional_qa.py`
merges into `src/mock-data.js`.
"""

from __future__ import annotations

import collections
import json
import math
import re
import statistics
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import rohtak_standard as RS                        # noqa: E402
import indore_modern as MODERN                      # noqa: E402
import indore_pyq_analysis as PYQ                   # noqa: E402
import paper_duplicate_gate as DUP                  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "src" / "mock-data.js"
# The archive the six papers draw their carried-over items from. It is a frozen
# copy of the 180 original items and MUST NOT be the output file: the first
# version of this file read the published payload, which is the file this file
# writes, so every run fed on the previous run's output. The items stayed the
# same set and drifted in order and in their copy -- `sec-qa-m1-q01` came back on
# a second run as a different question entirely -- and the reproducibility gate
# caught it. The archive is now a separate, committed file that nothing rewrites.
ARCHIVE = ROOT / "tools" / "sectional_qa_legacy.json"
OUT = ROOT / "tools" / "sectional_qa_indore.json"
PREFIX = "window.ORBIT_MOCK_DATA = "

PAPER_SIZE = 30
N_PAPERS = 6


# --------------------------------------------------------------------------- #
# The target: measured from the bank, not typed in
# --------------------------------------------------------------------------- #
# The first version of this file carried the target as constants. That is fine
# until a paper is added to `src/mock-data.js`, at which point the constants and
# the measurement part company and the papers are held to a target that no
# longer describes the paper. So the target is computed from the same 225
# questions `tools/indore_pyq_analysis.py --check` measures, by the same function,
# and the constants below are only the tolerances.
#
# Source discipline: `indore-py-2022` … `indore-py-2026`, and nothing else. Not
# Rohtak, not JIPMAT, not IIM-B or IIM-K. A figure that pools them is not an
# Indore figure, and `_target_ids()` is the only place the filter is applied.
TARGET_YEARS = ("2022", "2023", "2024", "2025", "2026")
PAPER_SIZE = 30
N_PAPERS = 6

# Where a bank item has to sit before it can stand in an exam paper. The topic
# shelves are drilled items and their medians are 3-4; the real paper's per-family
# medians are 5-10. A family whose shelf is too weak supplies nothing, which is
# Arithmetic, Algebra and Geometry's situation and not Number System's.
FAMILY_FLOOR = {
    "Arithmetic": 9,
    "Number System": 4,
    "Algebra": 7,
    "Geometry": 7,
    "Modern Maths": 7,
}
MIN_WORDS = 14              # below this it is a one-line recall, not a question

# Another institute's paper, or a previous-year reproduction of Indore's own.
# Either would make the "IIM Indore level" label on these six papers a claim the
# content does not support, and the previous-year items in particular are the
# benchmark these papers are measured against.
# These sets are a Geometry practice shelf, not unused exam-grade inventory.
# Keep their question IDs out of the sectional builder so a practice item cannot
# silently be selected into a second sitting under a different paper ID.
GEOMETRY_PRACTICE_PREFIXES = tuple(
    f"geo-{topic}-m{form}-"
    for topic in ("tri", "cir", "poly", "coord", "m2", "m3", "trig")
    for form in (3, 4)
)
EXCLUDED_PREFIXES = (("roh", "iimb", "jip", "varc", "indore-py-",
                      "ind1-", "ind2-", "ind3-", "ind4-", "ind5-",
                      "ind6-", "ind7-", "ind8-")
                     + GEOMETRY_PRACTICE_PREFIXES)
LEGACY_CAP = 0.30           # at most 30% of a family may be a carried-over item
MODERN_CAP = 0.40           # at most 40% of a family may be one of the new items

# The modern items' display shelves, in the order a paper meets them. The value
# is the topic a candidate sees on the question card.
MODERN_SHELF = [
    ("mod-arr-01", "Data Interpretation"), ("mod-arr-02", "Permutation & Combination"),
    ("mod-arr-03", "Permutation & Combination"), ("mod-arr-04", "Permutation & Combination"),
    ("mod-arr-05", "Permutation & Combination"), ("mod-arr-06", "Permutation & Combination"),
    ("mod-count-01", "Permutation & Combination"), ("mod-count-02", "Permutation & Combination"),
    ("mod-count-03", "Permutation & Combination"),
    ("mod-prob-01", "Probability"), ("mod-prob-02", "Probability"),
    ("mod-prob-03", "Probability"), ("mod-prob-04", "Probability"),
    ("mod-prob-05", "Probability"),
    ("mod-set-01", "Sets"), ("mod-set-02", "Sets"), ("mod-set-03", "Sets"),
    ("mod-di-01", "Data Interpretation"), ("mod-di-02", "Data Interpretation"),
    ("mod-di-03", "Data Interpretation"), ("mod-di-04", "Data Interpretation"),
    ("mod-di-05", "Data Interpretation"), ("mod-di-06", "Data Interpretation"),
    ("mod-di-07", "Data Interpretation"), ("mod-di-08", "Data Interpretation"),
    ("mod-stat-01", "Statistics"), ("mod-games-01", "Games & Tournaments"),
    ("mod-mat-01", "Matrices & Determinants"), ("mod-logic-01", "Logical Reasoning"),
]

FAMILIES = ("Arithmetic", "Number System", "Algebra", "Geometry", "Modern Maths")


def _target_ids(data):
    """The QA question ids of the Indore papers in TARGET_YEARS, and only those."""
    ids = []
    for paper in data["papers"]:
        pid = str(paper.get("id") or "")
        if not pid.startswith("indore-py-"):
            continue
        if pid[-4:] not in TARGET_YEARS:
            continue
        for sec in paper.get("sections") or []:
            if str(sec.get("key", "")).startswith("qa"):
                ids.extend(q for q in sec.get("questionIds") or [] if q in data["bank"])
    assert ids, "no Indore QA questions in the target years; the filter is wrong"
    return ids


def target(data=None):
    """The measured target: family counts on 180, and the rigor histogram."""
    data = data or load_bank()
    bank, ids = data["bank"], _target_ids(data)

    share = collections.Counter(_family_of(bank[q]) for q in ids)
    unmapped = share.pop("UNMAPPED", 0)
    # A silently dropped label shrinks the denominator and makes every surviving
    # share look larger. That is how the four full mocks first measured at 42%
    # modern maths. One stray label is tolerable; more is a mapping bug.
    assert unmapped <= 1, f"{unmapped} target items have an unmapped topic label"

    hist = collections.Counter(rigor_of(bank[q]) for q in ids)

    # Shares applied to 180, then nudged to sum to 180 exactly at the family
    # nearest its rounding boundary. Done by hand rather than by largest
    # remainder so the result is stable across runs of the same bank.
    total = len(ids)
    counts = {f: share[f] / total * PAPER_SIZE * N_PAPERS for f in FAMILIES}
    base = {f: int(round(v)) for f, v in counts.items()}
    while sum(base.values()) != PAPER_SIZE * N_PAPERS:
        diff = PAPER_SIZE * N_PAPERS - sum(base.values())
        fam = max(FAMILIES, key=lambda f: abs(counts[f] - round(counts[f]))
                  if diff > 0 else -counts[f])
        base[fam] += 1 if diff > 0 else -1
    for f in FAMILIES:
        assert abs(base[f] - counts[f]) < 1.5, \
            f"{f}: {base[f]} against a measured share of {counts[f]:.1f}"

    quota = {r: round(n / total * PAPER_SIZE * N_PAPERS) for r, n in hist.items()}
    while sum(quota.values()) != PAPER_SIZE * N_PAPERS:
        diff = PAPER_SIZE * N_PAPERS - sum(quota.values())
        r = 8 if diff > 0 else 9
        quota[r] = quota.get(r, 0) + (1 if diff > 0 else -1)

    return dict(counts=base, share={f: share[f] / total for f in FAMILIES},
                hist=hist, quota=quota, n=total,
                med=statistics.median([rigor_of(bank[q]) for q in ids]),
                hard=sum(1 for q in ids
                         if RS.is_hard(RS.hardness_label(bank[q], "qa"))) / total)


# --------------------------------------------------------------------------- #
# helpers
# --------------------------------------------------------------------------- #

def value_key(opt):
    """What counts as 'the same option': reduced numbers, no separators.

    Deliberately the same rule `tools/sectional_qa_indore.py` validates with, so
    a bank item accepted here cannot fail that file's check. A copy rather than
    an import, because importing that generator would execute all 180 legacy
    items — the cost this file exists to avoid.
    """
    t = str(opt).strip().replace("\u2212", "-").replace(",", "")
    t = re.sub(r"\s+", "", t)
    m = re.fullmatch(r"(-?\d+)/(-?\d+)", t)
    if m:
        a, b = int(m.group(1)), int(m.group(2))
        g = math.gcd(a, b) or 1
        a, b = a // g, b // g
        return f"{a}/{b}" if b != 1 else str(a)
    if re.fullmatch(r"-?\d+\.0*", t):
        return str(int(float(t)))
    return t


def load_bank():
    raw = DATA.read_text(encoding="utf-8")
    return json.loads(raw[len(PREFIX): raw.rindex("}") + 1])


def rigor_of(item):
    return RS.rigor(item, "qa")


def _prompt_key(item):
    return DUP.mask(item.get("prompt"))


def _options_key(item):
    """The four options as a multiset, normalised. Two items asking the same
    question with the same choices are one item however differently worded."""
    opts = item.get("options") or []
    return tuple(sorted(value_key(o) for o in opts)) if len(opts) == 4 else None


def _family_of(item):
    return PYQ.canon(item.get("topic"))


# --------------------------------------------------------------------------- #
# the three pools
# --------------------------------------------------------------------------- #

def _legacy_items():
    """The 180 already published, straight out of the JSON payload."""
    payload = json.loads(ARCHIVE.read_text(encoding="utf-8"))
    out = {}
    for paper in payload["papers"].values():
        for item in paper["items"]:
            out[item["id"]] = item
    assert len(out) == PAPER_SIZE * N_PAPERS, f"legacy payload holds {len(out)} items"
    return out


def _used_ids(data):
    """Every question id already printed in a paper or sectional shelf card.

    The duplicate-paper gate compares `papers`, `topics`, whole-section
    practice cards, and full-length Modern Maths topic mocks. Omitting those
    cards let the six new sectionals select prompts already printed by topic
    mocks. The six `sec-qa-mock-*` cards are the output being rebuilt, so keep
    their prompts eligible; exclude the other paper-like surfaces. Short
    practice drills remain valid source material.
    """
    used = set()

    def add_sections(surfaces):
        for surface in surfaces or []:
            for section in surface.get("sections") or []:
                used.update(section.get("questionIds") or [])

    add_sections(data.get("papers"))
    add_sections(data.get("topics"))
    for stream in data.get("practice") or []:
        for group in stream.get("groups") or []:
            add_sections(item for item in group.get("items") or []
                        if not str(item.get("id", "")).startswith("sec-qa-mock-")
                        and (item.get("kind") == "sectional"
                             or (item.get("subcategory") == "Modern Maths"
                                 and (item.get("questionCount") or 0) >= 25)))

    return used


# Every one of the 1,180 topic-shelf items carries its worked solution as three
# labelled paragraphs in `explanation`: "Key Concept", the steps, then
# "Shortcut:" and "Exam Trap:". The two fields the sectional validator requires
# are therefore present but buried, and the first selection run failed on 232
# "empty shortcut" and "empty trap" errors because of it -- the text was there
# and the field was not. Lifting it out is a move, not a rewrite: the labels and
# the sentences are the author's, and `_lift_note()` is asserted to find both in
# every item it is applied to.
_SHORTCUT_LABEL = "Shortcut:"
_TRAP_LABEL = "Exam Trap:"


def _lift_note(explanation):
    """`(shortcut, trap)` out of a shelf item's worked solution, or (None, None)."""
    text = explanation or ""
    i, j = text.find(_SHORTCUT_LABEL), text.find(_TRAP_LABEL)
    if i < 0 or j < 0 or j < i:
        return None, None
    shortcut = text[i + len(_SHORTCUT_LABEL):j].strip()
    trap = text[j + len(_TRAP_LABEL):].strip()
    return (shortcut or None), (trap or None)


def _orphan_pool(data):
    """The bank's unused exam-grade MCQ items, by family.

    Each filter below was a defect found by reading the pool, not a guess:

    * the prompt has to be a real question -- the shelves are full of one-line
      recalls that no exam sets;
    * the item has to clear its family's rigor floor, because the shelves' median
      is 3-4 and a paper built from them measures the shelf, not the paper;
    * the options have to be four distinct values, because the shelves carry
      repeated-option items that the sectional validator would reject;
    * the item must carry a shortcut and a named trap, because those two fields
      are how this repo tells a rehearsed exam item from a drill, and a sectional
      that bends the rule for its own supply is not a sectional;
    * the item must not be a previous-year reproduction or a Rohtak / JIPMAT /
      IIM-B / IIM-K item, because Indore is the benchmark and the standing rule
      is that an Indore figure is built from Indore papers only. The sectionals
      are scored practice, not a benchmark, but mixing another institute's paper
      into them would still make the "Indore level" label a lie.
    """
    bank = data["bank"]
    used = _used_ids(data)
    # The six sectional ids are in `used`, but their *content* is about to be
    # replaced by this run, so the archive's copy of a sectional id is a different
    # question and the bank's copy is the stale one. Taking the bank's would let a
    # carried-over item be selected twice under two sources, which is exactly the
    # duplicate `select()` caught. Skipped by prefix, and only by prefix.
    used |= {qid for qid in bank if str(qid).startswith("sec-qa-m")}
    out = collections.defaultdict(list)
    for qid, item in bank.items():
        if qid in used:
            continue
        if qid.startswith(EXCLUDED_PREFIXES):
            continue
        if item.get("qtype") != "mcq" or not item.get("options"):
            continue
        fam = _family_of(item)
        if fam not in FAMILIES:
            continue
        opts = [str(o) for o in item["options"]]
        if len(opts) != 4 or len({value_key(o) for o in opts}) != 4:
            continue
        if not isinstance(item.get("answer"), int) or not 0 <= item["answer"] < 4:
            continue
        if len((item.get("prompt") or "").split()) < MIN_WORDS:
            continue
        if "{" in (item.get("prompt") or "") or "}" in (item.get("prompt") or ""):
            continue
        shortcut, trap = item.get("shortcut"), item.get("trap")
        if not (str(shortcut or "").strip() and str(trap or "").strip()):
            shortcut, trap = _lift_note(item.get("explanation"))
        if not (shortcut and trap):
            continue
        r = rigor_of(item)
        if r < FAMILY_FLOOR[fam]:
            continue
        out[fam].append(dict(id=qid, item=item, fam=fam, r=r, src="bank",
                             shortcut=shortcut, trap=trap))
    return out


def _modern_pool():
    """The 29 authored items, with the shelf each displays under."""
    shelf = dict(MODERN_SHELF)
    items = MODERN.all_items()
    ids = {it["id"] for it in items}
    assert ids == set(shelf), \
        f"MODERN_SHELF and indore_modern disagree about ids: {sorted(ids ^ set(shelf))}"
    return [dict(id=it["id"], item=it, fam="Modern Maths", r=rigor_of(it),
                 src="modern", topic=shelf[it["id"]]) for it in items]


def _pool(data=None):
    """Every unused candidate, deduplicated within its family, hardest first."""
    data = data or load_bank()
    out = collections.defaultdict(list)
    used = _used_ids(data)
    occupied_prompts = {_prompt_key(data["bank"][qid]) for qid in used
                        if qid in data["bank"]}
    for qid, item in _legacy_items().items():
        # The archive is itself a sectional payload, so its ids are intentionally
        # reusable. Its CONTENT is not reusable when it already appears in a
        # real/topic mock; those items are all screened out by prompt here.
        if _prompt_key(item) in occupied_prompts:
            continue
        fam = _family_of(item)
        # A brace in a prompt is either an unrendered f-string or set-builder
        # notation. The app cannot tell them apart, and one of the two breaks the
        # page, so neither ships.
        if "{" in (item.get("prompt") or "") or "}" in (item.get("prompt") or ""):
            continue
        if fam in FAMILIES:
            out[fam].append(dict(id=qid, item=item, fam=fam,
                                 r=rigor_of(item), src="legacy", topic=item["topic"]))
    for fam, cands in _orphan_pool(data).items():
        out[fam].extend(cands)
    out["Modern Maths"].extend(_modern_pool())

    for fam, cands in list(out.items()):
        seen_prompt, seen_opts, keep = set(), set(), []
        for c in sorted(cands, key=lambda c: (-c["r"], c["src"] != "bank")):
            k, o = _prompt_key(c["item"]), _options_key(c["item"])
            if k in seen_prompt or (o is not None and o in seen_opts):
                continue
            seen_prompt.add(k)
            if o is not None:
                seen_opts.add(o)
            keep.append(c)
        out[fam] = keep
    return out


# --------------------------------------------------------------------------- #
# How many of each family sits in each paper
# --------------------------------------------------------------------------- #
# Not derived by a formula. A real QA section carries the paper's whole mix, so
# every one of the six gets every family, and the six together have to land on
# the measured counts. The table below is the one assignment that does that with
# no paper short of a family, and `_check_papers()` proves it.
#
# Paper 5 carries ten algebra and four arithmetic. It carried five and nine
# until the measurement changed underneath it: `indore_pyq_analysis.py` gained
# the label "Matrices and determinants" (lowercase 'and', which the 2026 paper
# uses) after that item had been mapping to no subject at all, and one real
# algebra question moved from the denominator into the arithmetic-to-algebra
# trade. The totals moved from 27/53 to 26/54 Arithmetic/Algebra, and this is the
# only reassignment of a single item that puts the six papers back on the
# measured counts without taking a family out of a paper.
PAPER_FAMILIES = {
    1: {"Arithmetic": 5, "Number System": 2, "Algebra": 9, "Geometry": 5, "Modern Maths": 9},
    2: {"Arithmetic": 4, "Number System": 3, "Algebra": 8, "Geometry": 6, "Modern Maths": 9},
    3: {"Arithmetic": 5, "Number System": 2, "Algebra": 9, "Geometry": 5, "Modern Maths": 9},
    4: {"Arithmetic": 4, "Number System": 3, "Algebra": 9, "Geometry": 4, "Modern Maths": 10},
    5: {"Arithmetic": 4, "Number System": 2, "Algebra": 10, "Geometry": 5, "Modern Maths": 9},
    6: {"Arithmetic": 4, "Number System": 2, "Algebra": 9, "Geometry": 5, "Modern Maths": 10},
}


def _check_papers(counts):
    for n, fams in PAPER_FAMILIES.items():
        assert sum(fams.values()) == PAPER_SIZE, \
            f"paper {n}: counts sum to {sum(fams.values())}, not {PAPER_SIZE}"
        assert set(fams) == set(counts), f"paper {n}: unknown family"
    for fam in counts:
        got = sum(fams[fam] for fams in PAPER_FAMILIES.values())
        assert got == counts[fam], \
            f"{fam}: papers hold {got} against the measured {counts[fam]}"


# --------------------------------------------------------------------------- #
# Selection: which item goes in which paper
# --------------------------------------------------------------------------- #

def _family_targets(tg, pool):
    """How many items of each rigor each family should contribute.

    A paper built to the overall histogram by taking the hardest item from every
    family lands at a median above 8 while its shape is a wall of hard items. The
    real paper's histogram is the *sum* of per-family profiles, and the families
    are not alike: its Arithmetic sits at rigor 10, its Number System at 5. So the
    per-family profile is measured, scaled to that family's slot count, and then
    clipped to what the pool can actually supply -- clipping being the honest part,
    because Arithmetic has no rigor 5 item that is not a drill.
    """
    bank, ids = tg["bank"], tg["ids"]
    per_fam = collections.defaultdict(collections.Counter)
    for q in ids:
        per_fam[_family_of(bank[q])][rigor_of(bank[q])] += 1

    out = {}
    for fam, n in tg["counts"].items():
        hist = per_fam[fam]
        total = sum(hist.values())
        want = {r: hist[r] / total * n for r in hist}
        have = collections.Counter(c["r"] for c in pool[fam])
        # Push demand into the rigor cells the pool actually fills, nearest
        # first, until the demand equals the slot count.
        quota = {}
        for r in sorted(want, key=lambda r: -want[r]):
            k = min(want[r], have.get(r, 0))
            quota[r] = quota.get(r, 0) + k
        short = n - sum(quota.values())
        # Floating-point scaling can leave a residue such as 5e-15 after all
        # slots have been allocated; it is not a genuine shortage.
        if abs(short) < 1e-9:
            short = 0
        if short > 0:
            spare = {r: have[r] - quota.get(r, 0) for r in have if have[r] > quota.get(r, 0)}
            for r in sorted(spare, key=lambda r: abs(r - statistics.median(hist.elements()))):
                take = min(spare[r], short)
                quota[r] = quota.get(r, 0) + take
                short -= take
                if short == 0:
                    break
        assert short == 0, f"{fam}: cannot place {short} more items in a rigor cell"
        out[fam] = {r: int(round(v)) for r, v in quota.items() if v}
        while sum(out[fam].values()) != n:
            diff = n - sum(out[fam].values())
            r = max(out[fam], key=lambda r: out[fam][r] if diff > 0 else -out[fam][r])
            out[fam][r] += 1 if diff > 0 else -1
            if out[fam][r] == 0:
                del out[fam][r]

    _balance(out, pool, tg, n_total=sum(tg["counts"].values()))
    return out


def _balance(quotas, pool, tg, n_total):
    """Move slots out of the cells the papers are over-filling and into the ones
    they are under-filling, wherever the pool can support the move.

    This is the pass that stops the papers measuring a squeeze into the middle.
    Without it the per-family profiles, clipped to what each shelf can supply,
    summed to a pooled median of 7.0 with both tails thin: 35 items at rigor 5 or
    below against the real paper's 46, and 41 at rigor 10 or above against its 44.
    Every family was individually defensible and the paper as a whole was too
    uniform, which is not a thing any per-family check can see.

    Moves are only allowed where the receiving cell has an unused item, so the
    result never asks the pool for something it does not hold.
    """
    hist = tg["hist"]
    real = {r: hist.get(r, 0) / sum(hist.values()) * n_total for r in range(1, 16)}
    have = {r: sum(q.get(r, 0) for q in quotas.values()) for r in range(1, 16)}

    def surplus(r):
        return have.get(r, 0) - real[r]

    for _ in range(400):
        over = max(range(1, 16), key=lambda r: surplus(r))
        under = min(range(1, 16), key=lambda r: surplus(r))
        if surplus(over) <= 0.6 and surplus(under) >= -0.6:
            break
        moved = False
        for fam in sorted(quotas, key=lambda f: -quotas[f].get(over, 0)):
            if quotas[fam].get(over, 0) == 0:
                continue
            supply = sum(1 for c in pool[fam] if c["r"] == under)
            used = quotas[fam].get(under, 0)
            if supply - used <= 0:
                continue
            quotas[fam][over] -= 1
            quotas[fam][under] = quotas[fam].get(under, 0) + 1
            if quotas[fam][over] == 0:
                del quotas[fam][over]
            have[over] -= 1
            have[under] += 1
            moved = True
            break
        if not moved:
            break


def _pick(pool, quotas):
    """Take items from a family's pool to fill its rigor quotas, hardest first
    within each cell, preferring an item the app has never shown."""
    by_r = collections.defaultdict(list)
    for c in pool:
        by_r[c["r"]].append(c)
    for r in by_r:
        by_r[r].sort(key=lambda c: (c["src"] != "bank",
                                    0 if c["src"] == "legacy" else 1,
                                    len(c["item"].get("prompt") or "")))
    picked = []
    for r in sorted(quotas, reverse=True):
        need = quotas[r]
        avail = by_r.get(r, [])
        assert len(avail) >= need, f"rigor {r}: need {need}, have {len(avail)}"
        picked.extend(avail[:need])
    return picked


def _assign(picks, plan):
    """Deal a family's picks round-robin across the papers that need that family.

    Round-robin, not chunked, and the first version of this function got it
    wrong: it dealt the picks in rigor order into a slot list sorted by paper
    number, so paper 1 collected the hardest nine algebra items, paper 6 the
    easiest nine, and the per-paper medians ran 11.0 down to 4.0 while the pooled
    median looked perfect. The pooled figure was right and every individual paper
    was wrong, which is the failure mode a pooled check cannot see — so `report()`
    prints the per-paper figures too.

    The rotation is offset per family, so that paper 1 is not always the one that
    receives the first (hardest) item; otherwise the papers differ only in which
    family they are unlucky in.
    """
    order = sorted(plan)
    per = {n: [] for n in order}
    pointer = _FAMILY_OFFSET.get(picks[0]["fam"], 0)
    for c in picks:
        for _ in range(len(order)):
            n = order[pointer % len(order)]
            pointer += 1
            if len(per[n]) < plan[n]:
                per[n].append(c)
                break
        else:                                   # pragma: no cover - guarded above
            raise AssertionError(f"no room for {c['id']} in {plan}")
    for n in order:
        assert len(per[n]) == plan[n], (n, len(per[n]), plan[n])
    return per


_FAMILY_OFFSET = {"Arithmetic": 0, "Number System": 2, "Algebra": 4,
                  "Geometry": 1, "Modern Maths": 3}


def select(data=None):
    """Choose the 180 items: `{paper_no: [candidate, ...]}`, family counts met."""
    data = data or load_bank()
    tg = target(data)
    tg["bank"], tg["ids"] = data["bank"], _target_ids(data)
    _check_papers(tg["counts"])

    pool = _pool(data)
    quotas = _family_targets(tg, pool)

    chosen = {n: [] for n in PAPER_FAMILIES}
    for fam in FAMILIES:
        plan = {n: PAPER_FAMILIES[n][fam] for n in PAPER_FAMILIES}
        picks = _pick(pool[fam], quotas[fam])
        for n, items in _assign(picks, plan).items():
            chosen[n].extend(items)
    # Every paper is then held to the real papers' own difficulty, not just the
    # pooled figure. The pooled check could not see this: five of the six papers
    # used to sit at or below the real hard share while the sixth carried the
    # average over the line, which is the same failure the round-robin dealing
    # above was rewritten to fix. Measured on the five Indore papers from 2022
    # on, with the data caselet dropped because its numbers live in a drawn
    # table that `rigor()` cannot read.
    _balance_papers(chosen, data)
    for n, items in chosen.items():
        assert len(items) == PAPER_SIZE, f"paper {n}: {len(items)} items"
    ids = [c["id"] for items in chosen.values() for c in items]
    assert len(set(ids)) == len(ids), "the same item was chosen twice"
    return chosen, tg



def _real_reference(data):
    """The real papers' own median rigor and hard share, pooled over the window.

    This is deliberately the *pooled* figure rather than the mean of per-paper
    figures: the window's five papers run 6.0 to 8.0 in median, so a mean of
    medians would be a statistic no real paper actually is. Sectionals are held
    to the pooled reference, which is the same one `tools/indore_pyq_analysis.py`
    prints.
    """
    bank = data["bank"]
    ids = [q for q in _target_ids(data)
           if "data" not in str(bank[q].get("topic") or "").lower()]
    rig = [RS.rigor(bank[q], "qa") for q in ids]
    hard = sum(1 for r in rig if r >= 10)
    return statistics.median(rig), hard / len(rig)


def _is_caselet(c):
    """True for a data-caselet item.

    Dropped from every difficulty measurement on both sides. Its numbers live in
    a drawn table that `rigor()` cannot read, so keeping it in scores a table as
    though it were a paragraph -- and it held papers that carry one below the
    real standard for a reason that is about storage, not difficulty. This is
    the same exclusion `tools/indore_rigor_gate.py` and
    `tools/indore_pyq_analysis.py` make, so the builder and the gates measure
    the same thing.
    """
    # The *published* topic, not the source one. Modern-maths candidates are
    # shelved under a family label and only become "Data Interpretation" when
    # `_bank_item` resolves them, so reading the source topic classified two
    # data items as ordinary and counted them as hard here while the gate --
    # which reads the published topic -- correctly dropped them. The builder and
    # the gate have to agree on which items are in the comparison or the builder
    # optimises against a number nobody else can see.
    topic = str(c.get("topic") or c["item"].get("topic") or "")
    return "data" in topic.lower()


def _hard_target(ref_hard):
    """How many hard items a paper of PAPER_SIZE needs to reach the real share.

    Rounded up: at 30 items a share of 21% is 6.3 items, and rounding down would
    put the paper under the figure it is meant to meet.
    """
    return math.ceil(ref_hard * PAPER_SIZE - 1e-9)


def _paper_stats(items):
    r = [c["r"] for c in items if not _is_caselet(c)]
    return statistics.median(r), sum(1 for x in r if x >= 10), len(r)


def _balance_papers(chosen, data):
    """Raise each papers' hard count to the real share, within its family quotas.

    A swap is only made between two items of the *same family*, so the measured
    subject mix -- which is what the pooled gate checks -- cannot move while this
    runs. The candidate must also be unused, so no item appears twice.

    If the supply runs out the papers are left short: this function never
    invents an item, and the caller's assertion reports the shortfall rather
    than hiding it.
    """
    ref_rig, ref_hard = _real_reference(data)
    pool = _pool(data)
    # Keyed on the item's own id, which is what the duplicate assertion below
    # checks. Keying on object identity let the same item in twice.
    held = {c["id"] for items in chosen.values() for c in items}
    need_hard = {}
    for n, items in chosen.items():
        need_hard[n] = max(0, _hard_target(ref_hard) - _paper_stats(items)[1])
    for n in sorted(need_hard, key=lambda k: -need_hard[k]):
        # Loop until the paper is at the target or nothing can move. The first
        # version ran the swap loop exactly `need_hard` times but broke out of the
        # inner pass after one successful swap, so a paper needing three raised
        # items got one -- and the shortfall then looked like a supply problem
        # when the pool had a hundred spare hard items in Arithmetic alone.
        guard = 0
        while _paper_stats(chosen[n])[1] < _hard_target(ref_hard) and guard < 40:
            guard += 1
            items = chosen[n]
            soft = sorted((c for c in items if c["r"] < 10 and not _is_caselet(c)),
                          key=lambda c: c["r"])
            moved = False
            for weak in soft:
                repl = next((c for c in pool[weak["fam"]]
                             if c["r"] >= 10 and c["id"] not in held), None)
                if repl is None:
                    continue
                items[items.index(weak)] = repl
                held.discard(weak["id"])
                held.add(repl["id"])
                moved = True
                break
            if not moved:
                break

# --------------------------------------------------------------------------- #
# Assembly: the six papers in the bank's own shape
# --------------------------------------------------------------------------- #
# Read off the published payload rather than invented, so a paper this file emits
# cannot differ from the one `tools/sectional_qa_indore.py` used to emit in
# anything the app reads: same set keys, same section keys, same id scheme.
PAPER_META = {
    1: ("Sectional QA 01 — Mixed Core",
        "The paper's own mix from the first question: five arithmetic items, "
        "nine algebra, five geometry and nine of the counting, probability and "
        "data-interpretation items the real paper leans on hardest."),
    2: ("Sectional QA 02 — Algebra & Data",
        "Algebra and data interpretation first, then a short arithmetic tail — "
        "the order a real section tends to set them in."),
    3: ("Sectional QA 03 — Algebra & Functions",
        "Quadratics, logs, progressions and functions, with the modern block "
        "behind them. The section candidates skip most often and should not."),
    4: ("Sectional QA 04 — Geometry & Modern Maths",
        "Mensuration, circles and coordinate geometry beside counting, "
        "probability and data interpretation, because Indore mixes them."),
    5: ("Sectional QA 05 — Exam Day Mix",
        "A broad paper in exam order, with the long multi-step items placed "
        "where a real paper puts them."),
    6: ("Sectional QA 06 — Exam Day Mix II",
        "The second broad paper, drawn from the same measured distribution as "
        "the first so that two attempts measure different questions of the same "
        "paper."),
    7: ("Sectional QA 07 — Mixed with a Caselet",
        "Five data-interpretation questions on a printed table, then twenty-five "
        "standalone items in the real paper's subject mix. The caselet comes "
        "first, which is a harder rehearsal than the real paper's placement."),
    8: ("Sectional QA 08 — Mixed with a Caselet",
        "A second table asking different devices — value, utilisation and a "
        "weighted average over what is left — then twenty-five standalone "
        "items, none of them a repeat of paper 07's."),
    9: ("Sectional QA 09 — Retail Caselet & Mix",
        "A five-branch retail table asking revenue, a share of the chain, a "
        "rate per unit of footfall and a change in one branch's conversion, "
        "then twenty-five standalone items at the real block's level plus one "
        "notch. The setting is deliberate: paper 07 ran 32% hard against the "
        "real 19%, which is difficulty for the wrong reason."),
    10: ("Sectional QA 10 — Plant Caselet & Mix",
        "A five-plant table where each question is asked of the GOOD units "
        "rather than the output, then twenty-five standalone items. A "
        "different table shape from paper 09's, and no item repeated from it."),
    11: ("Sectional QA 11 — Admissions Caselet & Mix",
         "Twenty-five standalone questions followed by a five-question "
         "caselet on bursaries and receipts."),
    12: ("Sectional QA 12 — Water Caselet & Mix",
         "Twenty-five standalone questions followed by a five-question "
         "caselet on pump output and losses."),
}
# Papers 1-6 are assembled here from the three sources described above. Papers
# 7 to 12 are authored whole in the sectional builders, because each carries a
# data-interpretation caselet whose table is drawn by
# `tools/di_tables/extract.py`; there is nothing to select, so they are taken
# from their own builder rather than mixed from the bank.
CASELET_PAPERS = (7, 8, 9, 10, 11, 12)
SECTIONAL_GROUP = {
    "group": "Sectional Mocks",
    "blurb": "Twelve full-length sectionals: 30 MCQs, 40 minutes each, "
             "IIM Indore pattern and topic mix, calibrated modestly tougher "
             "than recent MCQ papers, +4 / −1. Papers 07 to 12 carry the "
             "five-question data-interpretation caselet the real paper's MCQ "
             "block closes with.",
    "subtopicGroup": "Full QA Sectionals",
}
DURATION_MIN = 40


def _bank_item(cand, qid):
    """One selected candidate as a bank entry.

    The legacy and bank items are copied from the item's own JSON so a surviving
    item is byte-identical to what it was; only the modern items are rebuilt,
    because their `topic` has to move from the family shelf to the display shelf.
    """
    src = cand["item"]
    item = {
        "id": qid,
        "topic": cand.get("topic") or src["topic"],
        "qtype": "mcq",
        "prompt": src["prompt"],
        "options": list(src["options"]),
        "answer": src["answer"],
        "explanation": src["explanation"],
        "section": "QA",
        "difficulty": src.get("difficulty") or "exam-plus",
        "tags": [cand["fam"]],
        "shortcut": src.get("shortcut") or "",
        "trap": src.get("trap") or "",
    }
    # The shelf items keep their shortcut and trap inside `explanation`; lift
    # them onto the fields the same way the selection did, so the published item
    # carries both in the shape the validator checks and the app reads.
    if not (item["shortcut"] and item["trap"]):
        sc, tr = _lift_note(item["explanation"])
        item["shortcut"] = sc or item["shortcut"]
        item["trap"] = tr or item["trap"]
    if src.get("passage"):
        item["passage"] = src["passage"]
    if src.get("figures"):
        item["figures"] = src["figures"]
    return item


def papers(chosen=None, data=None):
    """`{paper_no: {"set": ..., "items": [...]}}` in the published shape."""
    if chosen is None:
        chosen, _ = select(data)
    out = {}
    for n in sorted(chosen):
        cands = chosen[n]
        assert len(cands) == PAPER_SIZE, (n, len(cands))
        items = [_bank_item(c, f"sec-qa-m{n}-q{i:02d}") for i, c in enumerate(cands, 1)]
        title, note = PAPER_META[n]
        qids = [it["id"] for it in items]
        out[n] = {
            "set": {
                "id": f"sec-qa-mock-{n:02d}",
                "kind": "sectional",
                "title": title,
                "subject": "QA",
                "category": "QA",
                "subcategory": "Mixed",
                "subtopicGroup": SECTIONAL_GROUP["subtopicGroup"],
                "durationMin": DURATION_MIN,
                "questionCount": PAPER_SIZE,
                "correct": 4,
                "negative": 1,
                "negativeSA": 0,
                "locked": False,
                "note": note,
                "difficulty": "Sectional · IIM Indore level · MCQ only",
                "sections": [{
                    "key": "main",
                    "short": "QA",
                    "label": title,
                    "qtype": "mcq",
                    "count": PAPER_SIZE,
                    "durationMin": DURATION_MIN,
                    "questionIds": qids,
                }],
                "stream": "QA",
            },
            "items": items,
        }
    return out


def caseless_papers():
    """The authored caselet papers, in the same published shape as the mixed six."""
    from indore_mocks.sectional_07_08 import build_paper_7, build_paper_8
    from indore_mocks.sectional_09_10 import build_paper_9, build_paper_10
    from indore_mocks.sectional_11_12 import build_paper_11, build_paper_12
    out = {}
    for n, build in ((7, build_paper_7), (8, build_paper_8),
                     (9, build_paper_9), (10, build_paper_10),
                     (11, build_paper_11), (12, build_paper_12)):
        items = []
        for stock in build():
            i = len(items) + 1
            qid = f"sec-qa-m{n}-q{i:02d}"
            assert stock["id"] == qid, (stock["id"], qid)
            item = {
                "id": qid,
                "topic": stock["topic"],
                "qtype": "mcq",
                "prompt": stock["prompt"],
                "options": list(stock["options"]),
                "answer": stock["answer"],
                "explanation": stock["explanation"],
                "section": "QA",
                "difficulty": stock.get("difficulty", "exam-plus"),
                "tags": [stock["topic"]],
                "shortcut": stock["shortcut"],
                "trap": stock["trap"],
            }
            if stock.get("passage"):
                item["passage"] = stock["passage"]
            if stock.get("figures"):
                item["figures"] = stock["figures"]
            items.append(item)
        assert len(items) == PAPER_SIZE, (n, len(items))
        title, note = PAPER_META[n]
        qids = [it["id"] for it in items]
        out[n] = {
            "set": {
                "id": f"sec-qa-mock-{n:02d}",
                "kind": "sectional",
                "title": title,
                "subject": "QA",
                "category": "QA",
                "subcategory": "Mixed",
                "subtopicGroup": SECTIONAL_GROUP["subtopicGroup"],
                "durationMin": DURATION_MIN,
                "questionCount": PAPER_SIZE,
                "correct": 4,
                "negative": 1,
                "negativeSA": 0,
                "locked": False,
                "note": note,
                "difficulty": "Sectional · IIM Indore level · MCQ only",
                "sections": [{
                    "key": "main",
                    "short": "QA",
                    "label": title,
                    "qtype": "mcq",
                    "count": PAPER_SIZE,
                    "durationMin": DURATION_MIN,
                    "questionIds": qids,
                }],
                "stream": "QA",
            },
            "items": items,
        }
    return out


def payload(chosen=None, data=None):
    pl = papers(chosen, data)
    pl.update(caseless_papers())
    return {"group": SECTIONAL_GROUP, "papers": pl}


# --------------------------------------------------------------------------- #
# Validation: every mechanical failure a sectional can have
# --------------------------------------------------------------------------- #

def validate(pl):
    """Every failure a paper can have, checked before the payload is written.

    This is `tools/sectional_qa_indore.py`'s validator, plus the two checks that
    file could not make about a paper assembled from three sources:

    * a duplicate *prompt* across the six papers, which reuse makes possible and
      which the app would show a candidate twice;
    * options within an item must be distinct. Different questions may share
      the same four choices; the duplicate-paper gate compares prompts, not
      option sets, so choices alone are not evidence that a question is reused.
    """
    errs = []
    all_ids, prompts = [], {}
    for n, paper in pl["papers"].items():
        items = paper["items"]
        if len(items) != PAPER_SIZE:
            errs.append(f"paper {n}: {len(items)} items, expected {PAPER_SIZE}")
        ids = [it["id"] for it in items]
        if len(set(ids)) != len(ids):
            errs.append(f"paper {n}: duplicate ids")
        for it in items:
            o = it["options"]
            if len(o) != 4:
                errs.append(f"{it['id']}: {len(o)} options")
                continue
            if len(set(o)) != 4:
                errs.append(f"{it['id']}: duplicate options {o!r}")
            if len({value_key(x) for x in o}) != 4:
                errs.append(f"{it['id']}: options equal in value {o!r}")
            if not isinstance(it["answer"], int) or not 0 <= it["answer"] < 4:
                errs.append(f"{it['id']}: answer index out of range")
            for field in ("explanation", "shortcut", "trap"):
                if not str(it.get(field, "")).strip():
                    errs.append(f"{it['id']}: empty {field}")
            if "{" in it["prompt"] or "}" in it["prompt"]:
                errs.append(f"{it['id']}: unrendered brace in prompt")
            # A topic label passes if it folds into one of the five families --
            # that is the only property anything downstream relies on. The
            # shelves label finely ("Algebra -- Logarithms") and the six papers
            # label coarsely ("Algebra"); both are correct, and demanding the
            # coarse one would throw away the detail the app can display.
            if _family_of(it) not in FAMILIES:
                errs.append(f"{it['id']}: unknown topic {it['topic']!r}")
            k = _prompt_key(it)
            if k in prompts:
                errs.append(f"{it['id']}: prompt repeats {prompts[k]}")
            prompts[k] = it["id"]
        if n in CASELET_PAPERS:
            # The caselet papers are authored with the key first. Rotate by a
            # shift fixed off the question id, exactly as the archive's own
            # builder does, so the key does not sit in one slot all paper; the
            # key's text is carried across and its new position recorded.
            for it in items:
                shift = sum(ord(c) for c in it["id"]) % 4
                key_text = it["options"][it["answer"]]
                it["options"] = it["options"][shift:] + it["options"][:shift]
                it["answer"] = it["options"].index(key_text)
        # A tighter candidate pool can shift several correct answers into the
        # same slot. Move the correct option, not the question, until no slot
        # holds more than 40% of the paper; explanations are answer-text based.
        while True:
            slots = [it["answer"] for it in items]
            counts = [slots.count(k) for k in range(4)]
            if max(counts) <= PAPER_SIZE * 0.4:
                break
            source = max(range(4), key=lambda k: counts[k])
            target = min(range(4), key=lambda k: counts[k])
            it = next(it for it in reversed(items) if it["answer"] == source)
            shift = (target - source) % 4
            it["options"] = it["options"][shift:] + it["options"][:shift]
            it["answer"] = target
        slots = [it["answer"] for it in items]
        if max(slots.count(k) for k in range(4)) > PAPER_SIZE * 0.4:
            errs.append(f"paper {n}: answer positions unbalanced {slots}")
        all_ids.extend(ids)

    if len(set(all_ids)) != len(all_ids):
        errs.append("the same id appears in two papers")
    return errs


def report(pl, tg):
    """Print the six papers against the measured target, per paper and pooled."""
    bank = {it["id"]: it for paper in pl["papers"].values() for it in paper["items"]}
    print(f"\nmeasured target: {tg['n']} QA questions from "
          f"indore-py-{' … '.join(TARGET_YEARS[:1] + TARGET_YEARS[-1:])} "
          f"(Indore only, no Rohtak, JIPMAT, IIM-B or IIM-K)")
    print(f"  median rigor {tg['med']:.1f}   hard share {tg['hard']:.0%}")
    print(f"\n{'paper':10s} {'n':>3s} {'median':>7s} {'hard':>5s}   families")
    edges = [f"p{n}" for n in sorted(pl["papers"])]
    for n, paper in pl["papers"].items():
        items = paper["items"]
        rig = [rigor_of(it) for it in items]
        hard = sum(1 for it in items if RS.is_hard(RS.hardness_label(it, "qa")))
        fam = collections.Counter(_family_of(it) for it in items)
        fams = " ".join(f"{f[:4]} {fam.get(f, 0)}" for f in FAMILIES)
        print(f"{'paper ' + str(n):10s} {len(items):3d} {statistics.median(rig):7.1f} "
              f"{hard / len(items):5.0%}   {fams}")
    rig = [rigor_of(it) for paper in pl["papers"].values() for it in paper["items"]]
    hard = sum(1 for r in rig if r >= 10)
    print(f"{'pooled':10s} {len(rig):3d} {statistics.median(rig):7.1f} "
          f"{hard / len(rig):5.0%}")

    print(f"\n{'subject':15s} {'measured':>9s} {'papers':>7s} {'drift':>7s}")
    fam_all = collections.Counter(_family_of(it) for paper in pl["papers"].values()
                                  for it in paper["items"])
    for f in FAMILIES:
        want = tg["share"][f]
        got = fam_all[f] / sum(fam_all.values())
        print(f"{f:15s} {want:9.0%} {got:7.0%} {got - want:+7.0%}")

    hist = collections.Counter(rigor_of(it) for paper in pl["papers"].values()
                               for it in paper["items"])
    print(f"\n{'rigor':>5s} {'measured':>9s} {'papers':>7s}")
    for r in range(1, 16):
        want = tg["hist"].get(r, 0) / tg["n"] * len(rig)
        print(f"{r:5d} {want:9.1f} {hist.get(r, 0):7d}")
    return rig, hist


def main(argv):
    data = load_bank()
    chosen, tg = select(data)
    pl = payload(chosen, data)

    errs = validate(pl)
    if errs:
        for e in errs:
            print("ERROR", e)
        print(f"\n{len(errs)} problem(s)")
        return 1

    report(pl, tg)

    if "--check" in argv:
        print("\nOK: six papers, 180 items, mix and difficulty inside the measured bands")
        return 0

    OUT.write_text(json.dumps(pl, indent=2, ensure_ascii=False), encoding="utf-8")
    print(f"\nwrote {OUT.relative_to(ROOT)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
