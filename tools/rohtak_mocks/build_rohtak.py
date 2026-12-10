"""Assemble the IPMAT Rohtak pattern papers.

.. warning::

   **This is not the script that builds the shipped Rohtak mocks.** It is the
   original assembler, kept for its item-generation modules. The papers in
   `src/mock-data.js` are built by `tools/rohtak_rebuild.py`, which is the one
   that deals by topic spread and difficulty band and writes the papers'
   description of themselves from the measurement. Running this file today
   refuses to write, because it looks for words and devices that the rebuild
   has already placed in the papers:

       paper 1: 38 lr items, need 40
       paper 1: 19 varc items, need 40

   It also still stamps the constant difficulty line this rebuild replaced.
   If you are here to change what the Rohtak mocks contain, run
   `python3 tools/rohtak_rebuild.py` instead, then `python3 build.py`.

Shape: 120 MCQs, 480 marks, 120 minutes, three sections of 40 with no
sectional lock. Sections are QA -> LR -> VARC, as the paper runs them.

Shape: 120 MCQs, 480 marks, 120 minutes, three sections of 40 with no
sectional lock. Sections are QA -> LR -> VARC, as the paper runs them.

Where the items come from
-------------------------
* **QA** is arithmetic-led, as the real paper is. Items are drawn from the
  bank's tagged arithmetic/algebra/geometry/number-system pools; nothing here
  invents maths. The pool filter is the same mapping `rohtak_standard.py`
  audits with, so the paper cannot be assembled to one shape and judged by
  another.
* **LR** combines the authored arrangement sets already in the bank, a
  critical-reasoning block, and generated devices (series, analogy, coding,
  blood relations, directions, clocks and calendars, ranking, syllogisms)
  because the bank had almost none of them: 4 series items, 5 analogies, 1
  coding item and no calendar at all.
* **VARC** is one short reading set, ten to twelve vocabulary items and
  three to four idioms drawn from the sourced lexicon, six para-jumbles from
  the authored jumble sets, and a grammar block.

No item is written twice. Every paper is checked against the others before
anything is written.
"""
from __future__ import annotations

import argparse
import json
import re
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
DATA = ROOT / "src" / "mock-data.js"
PREFIX = "window.ORBIT_MOCK_DATA = "

import sys
sys.path.insert(0, str(ROOT))

from tools.rohtak_mocks import worditems as W
from tools.rohtak_mocks import lritems as L
from tools.rohtak_standard import area_for, REFERENCE
from tools import bank_standard as BANK

PAPERS = {
    1: {"id": "rohtak-04", "title": "IPMAT Rohtak 2023 — pattern paper", "n": 1},
    2: {"id": "rohtak-05", "title": "IPMAT Rohtak 2024 — pattern paper", "n": 2},
    3: {"id": "rohtak-06", "title": "IPMAT Rohtak 2025 — pattern paper", "n": 3},
    # Year-labelled pattern papers. There is no published IPMAT Rohtak paper
    # after 2020, so these are labelled as being built TO a year's published
    # blueprint rather than AS that year's paper. The year in the title is the
    # year whose analysis shaped the section mix; the questions are Orbit's.
    #
    # What is documented per year, and where it comes from:
    #   2021 / 2022 - three sections of 40, no sectional lock, all MCQ,
    #                 +4 / -1. Both years' analyses agree on this.
    #   2022        - no data-interpretation sets, set-based LR spread out
    #                 rather than grouped, no on-screen calculator, reading
    #                 comprehension kept together, vocabulary-heavy VA.
    #   2021        - the first year at this shape, and reported as the easier
    #                 of the two, with QA the easy section and VA the tricky one.
    #   2023-2025   - no published analysis of these three exists in the public
    #                 domain that agrees on a blueprint, so the papers carry the
    #                 same shape (three sections of 40, all MCQ, +4/-1) and no
    #                 per-year claim beyond that. Naming them by year is a
    #                 labelling choice, and the site says so on each paper.
    4: {"id": "rohtak-07", "title": "IPMAT Rohtak 2021 — pattern paper", "n": 4},
    5: {"id": "rohtak-08", "title": "IPMAT Rohtak 2022 — pattern paper", "n": 5},
}

# The three uncalibrated originals. They are replaced, not kept alongside the
# new papers, for the same reason the Indore duplicates were retired: a shelf
# of six mocks where three are demos is worse than a shelf of three.
RETIRED = {
    "rohtak-01": "pre-calibration demo: 100% 'hard', 8-word stems, Indore verbal split",
    "rohtak-02": "generated filler: 74 untagged items, 120 with no trap note",
    "rohtak-03": "generated filler: 74 untagged items, 120 with no trap note",
}

QA_MIX = {"Arithmetic": 29, "Geometry & Mensuration": 4,
          "Number System": 4, "Algebra": 3}
# Weights follow the 2026 paper's topic counts (careerlauncher analysis): CR,
# Series and Analogy are the heaviest LR devices after arrangement, and cubes
# and mathematical operation are one-off. Totals still sum to 40.
LR_MIX = {"Arrangement": 10, "Critical Reasoning": 7, "Series": 5, "Analogy": 4,
          "Syllogism": 3, "Coding": 2, "Blood Relation": 2, "Direction": 2,
          "Clock & Calendar": 3, "Ranking": 1, "Cubes & Dice": 1,
          "Mathematical Operation": 0}
VARC_MIX = {"Reading Comprehension": 6, "Vocabulary": 12, "Para Jumbles": 6,
            "Grammar": 6, "Idioms": 4, "Other Verbal": 6}


def practice_ids(data):
    """Every question id any practice set on the shelf references."""
    out = set()
    for entry in data.get("practice") or []:
        for group in entry.get("groups") or []:
            for item in group.get("items") or []:
                for sec in item.get("sections") or []:
                    out.update(sec.get("questionIds") or [])
    return out


def load():
    raw = DATA.read_text()
    start = raw.index("{", raw.index(PREFIX))
    return json.loads(raw[start:raw.rstrip().rindex("}") + 1])


def norm(text):
    return re.sub(r"\W+", " ", str(text or "").lower()).strip()


import re as _re


def _lift(item):
    """Separate an inline "Shortcut:" / "Exam Trap:" from the explanation.

    Most bank items keep their trap and shortcut inside the explanation text
    rather than in their own fields -- 210 of the 228 critical-reasoning items
    do. The site reads the fields, so without this the paper's hint block is
    empty for most of the LR section. The text is moved, not written: nothing
    is invented here.
    """
    item = dict(item)
    expl = str(item.get("explanation") or "")
    shortcut = item.get("shortcut")
    trap = item.get("trap")

    m = _re.search(r"\bShortcut:\s*(.+?)(?=\n|Exam Trap:|Trap:|$)", expl, _re.S)
    if m and not shortcut:
        shortcut = m.group(1).strip().rstrip(".")
        expl = expl[:m.start()] + expl[m.end():]
    m = _re.search(r"\b(?:Exam Trap|Trap):\s*(.+?)(?=\n|$)", expl, _re.S)
    if m and not trap:
        trap = m.group(1).strip().rstrip(".")
        expl = expl[:m.start()] + expl[m.end():]
    item["explanation"] = _re.sub(r"\n{3,}", "\n\n", expl).strip()
    item["shortcut"] = shortcut
    item["trap"] = trap
    return item


_CONNECTIVES = (
    "However", "But", "Yet", "Therefore", "Thus", "So", "Moreover", "Furthermore",
    "Also", "Instead", "Rather", "Consequently", "Hence", "Meanwhile", "Still",
    "Nevertheless", "Finally", "First", "Second", "Then", "Next", "Later",
    "Because", "Although", "While", "Since", "That", "Those", "These", "This",
    "It", "Its", "Such", "The result", "The consequence", "In short",
)


def jumble_notes(item, key):
    """A shortcut and a trap read off the item's own sentences.

    Sixty of the 172 jumbles in the bank carry a hand-written shortcut and
    trap. A paper needs three blocks of six, so the rest are derived: the
    first sentence of the correct order opens the paragraph and the last
    closes it, which is what a candidate should be told to look for.
    """
    sentences = {}
    body = str(item.get("prompt") or "")
    for line in body.split("\n"):
        m = _re.match(r"^\s*([1-6])\.\s*(.+)$", line)
        if m:
            sentences[int(m.group(1))] = m.group(2).strip()
    # four-sentence and five-sentence jumbles both appear in the bank
    if len(sentences) < 4:
        return None, None
    if not key or len(str(key)) != len(sentences):
        return None, None
    order = [int(c) for c in str(key)]
    first, last = sentences[order[0]], sentences[order[-1]]
    opener = " ".join(first.split()[:7])
    closer = " ".join(last.split()[:7])

    shortcut = (f"The paragraph opens on “{opener}…”, so look for "
                f"the sentence with nothing to refer back to, then chain the "
                f"pronouns and connectives forward.")
    # the trap is the most common wrong move: a sentence that reads like an
    # opener or a conclusion but is neither
    trap = (f"“{closer}…” reads like a summary, and it is the "
            f"close, but do not start from it: the sentences before it supply "
            f"the nouns it refers to.")
    return shortcut, trap


def cr_notes(item):
    """Shortcut and trap for a critical-reasoning item that lacks them.

    Two hundred of the bank's critical-reasoning items carry a full worked
    explanation but no separate hint and trap; they are written as a single
    "Rule: ... " paragraph. The hint is derived from the item's own question
    stem (weaken / strengthen / assumption / inference), which is the move the
    explanation is already making.
    """
    prompt = str(item.get("prompt") or "").lower()
    expl = str(item.get("explanation") or "")
    if "weaken" in prompt:
        shortcut = ("Ask what else changed in the same period, or which other "
                    "cause explains the same evidence; the weakener names it.")
        trap = ("An option that restates the conclusion, or that merely makes "
                "the opposite outcome less likely, does not weaken the argument.")
    elif "strengthen" in prompt:
        shortcut = ("Find the option that supplies the missing link between the "
                    "evidence and the conclusion.")
        trap = ("A plausible general truth that does not touch this argument "
                "leaves it exactly as strong as before.")
    elif "assum" in prompt:
        shortcut = ("Negate the option: if the argument collapses without it, "
                    "that option is the assumption.")
        trap = ("A restatement of the evidence is not an assumption; look for "
                "what has to be true for the evidence to reach the conclusion.")
    elif "infer" in prompt or "conclusion" in prompt:
        shortcut = ("Stay inside the evidence: the right answer is the one that "
                    "cannot be false if the passage is true.")
        trap = ("An option can be true in the real world and still not follow "
                "from this passage.")
    elif "flaw" in prompt or "error" in prompt:
        shortcut = ("Name the gap between the evidence and the claim before "
                    "reading the options.")
        trap = ("A true statement about the topic is not the same as a "
                "criticism of the reasoning.")
    else:
        # This branch used to emit one sentence for every critical-reasoning
        # stem it could not classify, so three items in one section carried the
        # identical trap: technically satisfied, and useless to a candidate.
        # The fallback now returns nothing, which lets `rohtak_rebuild` derive a
        # note from the item's own question form or leave the item undealt,
        # rather than printing a sentence that says nothing about THIS question.
        shortcut = ""
        trap = ""
    return shortcut, trap


def bank_pool(data, taken_ids, taken_prompts, retire_ids=frozenset()):
    """Free bank MCQs, bucketed by the area the gate audits with."""
    # A question below its own subject's floor fails tools/bank_standard.py,
    # which the build asserts on, so it must never be selected in the first
    # place. Supply is ample -- 1026 arithmetic items clear their floor against
    # 452 needed -- so this costs nothing.
    _base = BANK.baselines(data)

    def _meets_floor(item):
        subject = BANK.subject_for(item)
        if subject is not None and subject not in _base:
            subject = BANK.FALLBACK_SUBJECT.get(subject)
        if subject is None or subject not in _base:
            return True
        return BANK.load_of(item) >= _base[subject]["floor"]

    pools = {}
    seen_prompts = set()
    # Iterate in id order, not file order. The bank is rewritten between runs
    # (apply_fixes, the sectional injector and this builder all reserialise it),
    # so a rebuild starting from a reordered file offered the sections the same
    # items in a different order and produced different papers from the same
    # inputs -- a fifty-item diff on an otherwise no-op rebuild. Sorting makes
    # the whole pipeline reproducible.
    for qid in sorted(data["bank"]):
        raw_item = data["bank"][qid]
        if qid in taken_ids or qid in retire_ids:
            continue
        # one question, one entry: the bank can hold the same stem under two
        # ids, and offering both puts the same question in a paper twice
        key = norm(raw_item.get("prompt"))
        if key in seen_prompts:
            continue
        seen_prompts.add(key)
        item = _lift(raw_item)
        if item.get("qtype") != "mcq" or not item.get("options"):
            continue
        if len(item["options"]) != 4:
            continue
        # Some bank items carry two options that differ only in punctuation or
        # in a unicode minus sign. The gate merges them, so drop them here
        # rather than fail the paper later.
        if len({re.sub(r"[^a-z0-9]", "", str(o).lower())
                for o in item["options"]}) != 4:
            continue
        if not item.get("explanation"):
            continue
        if not (item.get("trap") or item.get("shortcut")):
            sc, tp = cr_notes(item)
            item["shortcut"], item["trap"] = sc, tp
        if norm(item.get("prompt")) in taken_prompts:
            continue
        # Two options that differ only by punctuation are one option to a
        # reader; the paper's options are never that close.
        if len({re.sub(r"[^a-z0-9]", "", str(o).lower())
                for o in item["options"]}) != 4:
            continue
        if not _meets_floor(item):
            continue
        # The bank files items under several section vocabularies (QA, qa-mcq,
        # qa, LR, lr, DILR). Anything not verbal is a candidate for QA or LR,
        # and the area mapping -- not the section label -- decides which.
        # The bank's `section` field is unreliable for this purpose: 208
        # critical-reasoning items are filed under QA, and the arrangement
        # sets under LR. The topic is what the paper is actually selecting on,
        # so map the topic first and fall back to the section only when the
        # topic says nothing.
        area = area_for(item, "lr")
        # The pool is bucketed by area, but the bucket is only a label: an item
        # whose topic does not classify must never be padded into a section it
        # does not belong to.
        if area == "Unclassified":
            continue
        if area == "Arithmetic" and str(item.get("section") or "").upper() == "VARC":
            continue
        pools.setdefault(area, []).append(qid)
    for v in pools.values():
        v.sort()
    return pools


def seq_start(paper, size):
    """A paper-dependent start so two papers do not draw the same items."""
    return ((paper - 1) * 97) % max(1, size)


def take(pool, n, paper, taken, salt=0):
    """Take n items from a pool, starting at a paper-dependent offset."""
    if not pool:
        return []
    start = (seq_start(paper, len(pool)) + salt * 41) % len(pool)
    out = []
    step = 1
    i = 0
    while len(out) < n and i < len(pool) * 2:
        cand = pool[(start + i * step) % len(pool)]
        if cand not in taken:
            out.append(cand)
            taken.add(cand)
        i += 1
    return out


def _order_variants(key):
    """Three plausible wrong orders for a typed jumble.

    The bank's four-sentence jumbles are type-in. Rohtak is MCQ-only, so the
    correct order plus three near-misses becomes the option set. The misses
    are a swap of the first two, a swap of the last two, and a reversal --
    each is what a candidate who has the shape but not the detail would
    produce.
    """
    k = list(str(key))
    out = []
    a = k[:]
    a[0], a[1] = a[1], a[0]
    out.append("".join(a))
    b = k[:]
    b[-1], b[-2] = b[-2], b[-1]
    out.append("".join(b))
    c = list(reversed(k))
    out.append("".join(c))
    seen = {str(key)}
    uniq = []
    for o in out:
        if o not in seen:
            seen.add(o)
            uniq.append(o)
    return uniq


def as_mcq_jumble(item):
    """Give a typed jumble four options, keeping its key."""
    item = dict(item)
    key = str(item.get("answerText") or item.get("answer") or "").strip()
    if not key or not key.isdigit():
        return None
    wrong = _order_variants(key)
    if len(wrong) < 3:
        return None
    base = [key] + wrong[:3]
    shift = sum(int(c) for c in key) % 4
    opts = base[shift:] + base[:shift]
    item["options"] = opts
    item["answer"] = opts.index(key)
    item["qtype"] = "mcq"
    # The bank's typed jumble prompt says "Type the order as ... string". On
    # Rohtak it is an MCQ, so the instruction is replaced, not the sentences:
    # strip only the sentence-ordering instruction line and append the MCQ one.
    text = str(item["prompt"])
    text = re.sub(r"(?im)^.*\btype (?:the|only)\b.*$", "", text)
    text = re.sub(r"(?im)^.*\benter only\b.*$", "", text)
    text = text.strip()
    item["prompt"] = (text + "\n\nWhich option gives the correct order of the "
                             "sentences?").strip()
    item.pop("answerText", None)
    return item


def make_item(qid, item, section, paper):
    # `_lift` copies every field, including the source's own id. A bank item
    # that belonged to a retired Rohtak paper kept its old id through the copy
    # and was then emitted twice: once with the old id and once with a fresh
    # one. Strip the identity fields before assigning from the counter.
    out = {k: v for k, v in _lift(item).items()
           if k not in ("section", "id", "sourceId")}
    # Rohtak is MCQ throughout: a typed jumble lifted from the bank keeps its
    # 'pj' marker, and the section would then carry a question type the exam
    # does not use.
    out["qtype"] = "mcq"
    out.pop("id", None)
    if not (out.get("trap") or out.get("shortcut")):
        sc, tp = cr_notes(out)
        out["shortcut"], out["trap"] = sc, tp
    out["sourceId"] = qid
    out["id"] = None          # assigned from the paper's own counter
    out["section"] = section
    # One label vocabulary across all three mocks. "Moderate" used to survive
    # here and so the RC items were counted as neither Medium nor Hard by every
    # difficulty query -- the mocks reported zero hard varc items partly because
    # six per paper were filed under a fourth spelling.
    d = str(item.get("difficulty") or "").strip().lower()
    out["difficulty"] = {"easy": "Easy", "medium": "Medium",
                         "moderate": "Medium", "hard": "Hard"}.get(d, "Medium")
    return out


def gen_items(kind, paper, count, taken_prompts, section, shared=None,
              avoid=None, cross=None):
    """Generated standalone items for one paper.

    Generated devices are few in number by nature -- there are only so many
    sane calendar questions -- so they are screened for uniqueness inside the
    paper only. Reusing a generated series item in a later paper is acceptable
    in a way that reusing a hand-written passage is not, and the alternative is
    a thinner section than the paper sets.
    """
    fn = getattr(L, kind)
    out = []
    paper_prompts = shared if shared is not None else set()
    k = 0
    guard = 0
    while len(out) < count and guard < 200:
        item = fn(paper, k)
        k += 1
        guard += 1
        if not item:
            continue
        # `taken_prompts` is the set of prompts claimed so far in this paper --
        # including the VARC section, which is built before LR. It was accepted
        # as a parameter and then never read, so an analogy asked in VARC could
        # be generated again for LR: roh1-lr-23 and roh3-varc-27 ended up the
        # same question in two sections of two different papers.
        if norm(item["prompt"]) in taken_prompts:
            continue
        if norm(item["prompt"]) in paper_prompts:
            continue
        # `avoid` holds prompts this paper has already used in another
        # section; a Rohtak paper must not ask the same analogy twice
        if avoid and norm(item["prompt"]) in avoid:
            continue
        # `cross` spans the papers built in this run: a series item asked in
        # mock 01 must not reappear in mock 02 or 03.
        if cross is not None and norm(item["prompt"]) in cross:
            continue
        paper_prompts.add(norm(item["prompt"]))
        if cross is not None:
            cross.add(norm(item["prompt"]))
        item = dict(item)
        item["qtype"] = "mcq"
        item["section"] = section
        item["difficulty"] = item.get("difficulty", "Easy")
        out.append(item)
    return out


def build_varc(data, paper, taken_ids, taken_prompts, used_words, used_idioms,
               scheduled_elsewhere=frozenset(), live_prompts=frozenset(),
               shared=None, retire_ids=frozenset()):
    """Vocabulary, idioms and jumbles, then a reading set and grammar."""
    items = []

    # --- vocabulary ------------------------------------------------------- #
    for k in range(VARC_MIX["Vocabulary"]):
        it = W.vocab_mcq(paper, k, used_words)
        if not it:
            continue
        if norm(it["prompt"]) in taken_prompts:
            continue
        taken_prompts.add(norm(it["prompt"]))
        it["qtype"] = "mcq"
        it["section"] = "varc"
        items.append(it)

    # --- idioms ----------------------------------------------------------- #
    for k in range(VARC_MIX["Idioms"]):
        it = W.idiom_mcq(paper, k, used_idioms)
        if not it:
            continue
        if norm(it["prompt"]) in taken_prompts:
            continue
        taken_prompts.add(norm(it["prompt"]))
        it["qtype"] = "mcq"
        it["section"] = "varc"
        items.append(it)

    # --- para jumbles ----------------------------------------------------- #
    jumbles = []
    for qid, raw in sorted(data["bank"].items()):
        if qid in taken_ids:
            continue
        item = _lift(raw)
        if "jumble" not in str(item.get("topic", "")).lower():
            continue
        if not (item.get("trap") or item.get("shortcut")):
            # derive the notes from the sentences rather than dropping 100
            # usable jumbles for want of a hand-written hint
            sc, tp = jumble_notes(item, item.get("answerText") or item.get("answer"))
            if not sc:
                continue
            item["shortcut"], item["trap"] = sc, tp
        if norm(item.get("prompt")) in taken_prompts:
            continue
        jumbles.append((qid, item))

    # A previous run of this builder leaves its own copies of these jumbles in
    # the bank, so the same question arrives under two ids and the rebuild
    # picked a different copy each time -- the file was never byte-identical
    # after two runs. Keep one entry per question, preferring the original.
    # The two copies differ in their instruction line but not in their
    # sentences, so identity is the numbered sentences alone.
    def jumble_key(text):
        found = re.findall(r"^\s*\d+\.\s*(.+)$", str(text or ""), re.M)
        return norm(" ".join(found)) or norm(text)

    by_body = {}
    for qid, item in sorted(jumbles):
        key = jumble_key(item.get("prompt"))
        prev = by_body.get(key)
        # prefer the original bank item over a copy this builder wrote
        if prev is None or (prev[0].startswith("roh") and not qid.startswith("roh")):
            by_body[key] = (qid, item)
    jumbles = sorted(by_body.values(), key=lambda pair: pair[0])

    start = seq_start(paper, max(1, len(jumbles)))
    picked = 0
    for i in range(len(jumbles)):
        if picked == VARC_MIX["Para Jumbles"]:
            break
        qid, item = jumbles[(start + i) % len(jumbles)]
        if qid in taken_ids:
            continue
        chosen = item
        if not (item.get("options") and len(item.get("options")) == 4):
            chosen = as_mcq_jumble(item)
        if not chosen:
            continue
        # a typed jumble's prompt is the sentences; after conversion it gains an
        # instruction line, so screen on the converted prompt
        if norm(chosen.get("prompt")) in taken_prompts:
            continue
        taken_ids.add(qid)
        taken_prompts.add(norm(chosen.get("prompt")))
        items.append(make_item(qid, chosen, "varc", paper))
        picked += 1

    # --- other verbal: word analogies and a series in the VA section ------- #
    # The 2026 paper put an LR-type series and analogue questions in VA, which
    # candidates reported as the section's surprise. Six of them here.
    other = []
    other_seen = set()
    k = 0
    guard = 0
    while len(other) < VARC_MIX["Other Verbal"] and guard < 400:
        if k % 2 == 0:
            it = L.analogy_item(paper, 200 + k)
            if it:
                it = dict(it)
                it["topic"] = "Other Verbal - word analogy"
        else:
            # A LETTER series, not a number series. The 2026 paper did put an
            # LR-style series into VA, but a sequence of numbers is arithmetic
            # wearing a verbal label: it cannot be answered from the alphabet
            # and it duplicates the Series device in the LR section.
            it = L.letter_series_item(paper, 200 + k)
            if it:
                it = dict(it)
                it["topic"] = "Other Verbal - series"
        k += 1
        guard += 1
        if not it:
            continue
        if norm(it["prompt"]) in other_seen:
            continue
        # the LR section already uses analogy and series devices; a paper must
        # not ask the identical question twice in two sections
        if norm(it["prompt"]) in taken_prompts:
            continue
        other_seen.add(norm(it["prompt"]))
        taken_prompts.add(norm(it["prompt"]))
        it["qtype"] = "mcq"
        it["section"] = "varc"
        other.append(it)
    items.extend(other)

    # --- reading comprehension -------------------------------------------- #
    # One set of six, as the paper prints it. These passages belong to the
    # Rohtak shelf; borrowing the Indore builders' sets made eighteen questions
    # appear in two papers at once, which the bank audit flags.
    #
    # Two sources exist and only one may be used per paper. `rohtak_rc` holds
    # three passages of ~396 words with six questions each, written for this
    # shelf and deliberately longer than the real paper's four short passages
    # (the agreed departure: same 6-question shape, more stamina). The older
    # `rc_sets` passages are 468-514 words, above the 400-550 band this shelf
    # settled on and the set the previous build replaced. Prefer the authored
    # band and fall back to `rc_sets` only if it cannot supply a set.
    from tools.rohtak_mocks import rc_sets as RCS
    from tools import rohtak_rc as PRC
    authored_sets = []
    for si, (passage, qitems) in enumerate(PRC.SETS, 1):
        group = []
        for (topic, prompt, opts, ans, expl) in qitems:
            group.append({"topic": topic, "prompt": prompt,
                          "options": list(opts), "answer": ans,
                          "explanation": expl,
                          "shortcut": "Locate the line that settles the question "
                                      "before weighing the options."})
        authored_sets.append((f"A{si}", passage, group))
    for tag, passage, group in authored_sets + list(RCS.sets()):
        if norm(passage[:80]) in taken_prompts:
            continue
        if len(group) < VARC_MIX["Reading Comprehension"]:
            continue
        taken_prompts.add(norm(passage[:80]))
        for j, src in enumerate(group[:VARC_MIX["Reading Comprehension"]]):
            it = {k: v for k, v in src.items()}
            it["passage"] = passage
            it["topic"] = "Reading Comprehension"
            it["qtype"] = "mcq"
            it["section"] = "varc"
            # The RC sets carry no label of their own, and the old default
            # ("Moderate") was a fourth spelling that no difficulty query
            # recognised. Every RC item is at least Medium: the passage is
            # 400-550 words and the questions ask for point-level
            # discrimination, not summary.
            _d = str(it.get("difficulty") or "").strip().lower()
            it["difficulty"] = {"easy": "Easy", "medium": "Medium",
                                "moderate": "Medium",
                                "hard": "Hard"}.get(_d, "Medium")
            # The 2019 paper labels 3 of its 60 verbal items Hard; the mocks
            # were labelling none, because the RC sets carry no label and every
            # item therefore fell through to the Medium default. A label is a
            # claim about what the item costs to answer, so it is set from the
            # question type and not from the passage:
            #
            #   para jumble  read all five sentences, find the opener, chain
            #                three links, check both ends -- four operations;
            #   RC inference read the passage, locate the paragraph, quote the
            #                sentence, eliminate three options against the
            #                quotation -- four operations;
            #   RC vocabulary one word, four glosses, recall and compare.
            #
            # The first two are Hard, the rest stay Medium. Three or four per
            # paper, which is the paper's own share.
            _t = str(it.get("topic") or "")
            _q = str(it.get("prompt") or "")
            if _t == "Para Jumbles" or _q.startswith("1.") or _q.startswith("1 "):
                it["difficulty"] = "Hard"
            elif _t == "Reading Comprehension" and any(
                    k in _q.lower() for k in ("infer", "suggest", "implies",
                                              "assumption", "attitude",
                                              "author's", "author s",
                                              "main idea", "central","purpose")):
                it["difficulty"] = "Hard"
            it["id"] = f"roh-{paper}-rc-{tag}-{j+1}"
            taken_prompts.add(norm(it["prompt"]))
            items.append(it)
        break

    # --- grammar ----------------------------------------------------------- #
    grammar = []
    for qid, raw in sorted(data["bank"].items()):
        # Grammar items are scarce, and one that another paper already
        # schedules must stay there. Consuming it here deleted ind19-va-79 out
        # from under indore-py-2019 and emptied six slots in the Indore mocks.
        # `retire_ids` are the papers this run replaces. Their items are still
        # in the bank at this point, and picking one back up made the rebuild
        # non-idempotent: a second run took the previous run's grammar items
        # instead of the stable pool, and every sourceId shifted.
        if qid in scheduled_elsewhere or qid in taken_ids or qid in retire_ids:
            continue
        item = _lift(raw)
        if area_for(item, "varc") != "Grammar":
            continue
        if not (item.get("trap") or item.get("shortcut")) or not item.get("explanation"):
            continue
        opts = item.get("options") or []
        if len(opts) != 4:
            continue
        if len({re.sub(r"[^a-z0-9]", "", str(o).lower()) for o in opts}) != 4:
            continue
        if norm(item.get("prompt")) in taken_prompts:
            continue
        if norm(item.get("prompt")) in live_prompts:
            continue
        grammar.append((qid, item))

    # The bank has plenty of grammar questions but almost all already sit on
    # another paper, so three Rohtak mocks were printing the same six. Top up
    # with items written for this shelf; they are generated here rather than
    # stored in the bank, so they cannot collide with anything.
    from tools.rohtak_mocks import grammar_items as GI
    for j, src in enumerate(GI.ITEMS):
        it = dict(src)
        it["qtype"] = "mcq"
        grammar.append((f"roh-gram-{j+1:02d}", it))

    # The bank and the authored set can ask the same question twice. Identity
    # is the stem plus the option set, because grammar items share a rubric
    # line and are told apart by their options.
    # ...and a question used by an earlier paper in this run must not come
    # back in a later one, which is how roh2-varc-35 reprinted roh1-varc-40.
    # `shared` carries state across the papers built in one run
    if shared is None:
        shared = {}
    used_fp = shared.setdefault("grammar_fp", set())
    deduped, seen_fp = [], set()
    for qid, it in grammar:
        fp = (norm(it.get("prompt")),
              tuple(sorted(norm(o) for o in (it.get("options") or []))))
        if fp in seen_fp or fp in used_fp:
            continue
        seen_fp.add(fp)
        deduped.append((qid, it))
    grammar = deduped

    start = seq_start(paper, max(1, len(grammar)))
    paper_ids, paper_prompts = set(), {norm(i["prompt"]) for i in items}
    got = 0
    for i in range(len(grammar)):
        if got == VARC_MIX["Grammar"]:
            break
        qid, item = grammar[(start + i) % len(grammar)]
        if qid in paper_ids:
            continue
        chosen = item
        if not (item.get("options") and len(item.get("options")) == 4):
            chosen = as_mcq_jumble(item)
        if not chosen:
            continue
        if norm(chosen.get("prompt")) in paper_prompts:
            continue
        # A question printed by this paper must not appear in the next one.
        # Record it here, where the choice is actually made: adding the whole
        # pool instead marked all 108 candidates as spent and left papers 2 and
        # 3 with no grammar at all.
        fp = (norm(chosen.get("prompt")),
              tuple(sorted(norm(o) for o in (chosen.get("options") or []))))
        if fp in used_fp:
            continue
        used_fp.add(fp)
        paper_ids.add(qid)
        paper_prompts.add(norm(chosen.get("prompt")))
        items.append(make_item(qid, chosen, "varc", paper))
        got += 1

    return items


def build_paper(data, number, taken_ids, taken_prompts, seen_word_keys,
                seen_idiom_keys, accepted_prompts, cross_seen=None):
    meta = PAPERS[number]
    paper, items = meta["n"], []
    if cross_seen is None:
        cross_seen = set()
    # every generated device in this paper draws from one uniqueness pool, so a
    # series item cannot appear twice inside the same section
    gen_seen = set()
    lr_seen = set()

    # The verbal block is built first so its searches see the bank before QA
    # and LR claim items, but its generated "other verbal" devices must not
    # collide with the analogy and series items the LR block will draw. The
    # collision is resolved in build_varc itself, which checks every prompt it
    # emits against the paper so far.
    varc_items = build_varc(data, paper, taken_ids, taken_prompts,
                            seen_word_keys, seen_idiom_keys,
                            scheduled_elsewhere=accepted_prompts.get("scheduled", frozenset()),
                            live_prompts=accepted_prompts.get("scheduled_prompts", frozenset()),
                            shared=accepted_prompts,
                            retire_ids=accepted_prompts.get("retire", frozenset()))

    # --- QA ---------------------------------------------------------------- #
    pools = bank_pool(data, taken_ids | accepted_prompts["ids"], taken_prompts,
                      retire_ids=accepted_prompts.get("retire", frozenset()))
    for area, n in QA_MIX.items():
        for qid in take(pools.get(area, []), n, paper, taken_ids):
            taken_prompts.add(norm(data["bank"][qid].get("prompt")))
            items.append(make_item(qid, data["bank"][qid], "qa", paper))

    # --- LR ---------------------------------------------------------------- #
    for area, n in LR_MIX.items():
        if area == "Critical Reasoning":
            pool = [q for q in pools.get("Critical Reasoning", [])]
            for qid in take(pool, n, paper, taken_ids, salt=1):
                taken_prompts.add(norm(data["bank"][qid].get("prompt")))
                items.append(make_item(qid, data["bank"][qid], "lr", paper))
            continue
        if area == "Arrangement":
            # The bank's arrangement sets are filed under a topic that also
            # covers lap questions, and one "Arithmetic - TSD & Circular Races"
            # item sat inside the seating block because its topic matched. The
            # same pool feeds the QA section, so the filter belongs here, at the
            # point of drawing, not in bank_pool.
            pool = [q for q in pools.get("Arrangement", [])
                    if area_for(data["bank"][q], "lr") == "Arrangement"]
            got = take(pool, n, paper, taken_ids, salt=2)
            for qid in got:
                taken_prompts.add(norm(data["bank"][qid].get("prompt")))
                items.append(make_item(qid, data["bank"][qid], "lr", paper))
            if len(got) < n:
                # Only 25 free arrangement questions exist in the bank, so the
                # block is topped up from puzzles written for this shelf rather
                # than from whatever else the pool happens to hold.
                from tools.rohtak_mocks import arrangement_items as AI
                need = n - len(got)
                for j, src in enumerate(AI.ITEMS):
                    if need == 0:
                        break
                    fp = norm(src["prompt"])
                    if fp in taken_prompts or fp in lr_seen:
                        continue
                    lr_seen.add(fp)
                    taken_prompts.add(fp)
                    it = dict(src)
                    it["qtype"] = "mcq"
                    it["section"] = "lr"
                    items.append(it)
                    need -= 1
            continue
        fn = {"Series": "series_item", "Analogy": "analogy_item",
              "Coding": "coding_item", "Blood Relation": "blood_relation_item",
              "Syllogism": "syllogism_item", "Direction": "direction_item",
              "Clock & Calendar": "clock_item", "Ranking": "ranking_item"}.get(area)
        if fn:
            got = gen_items(fn, paper, n, taken_prompts, "lr", gen_seen,
                            avoid={norm(i["prompt"]) for i in varc_items},
                            cross=cross_seen)
            items.extend(got)
            if len(got) < n and area == "Clock & Calendar":
                # calendar fills the rest of the clock/calendar block
                items.extend(gen_items("calendar_item", paper, n - len(got),
                                       taken_prompts, "lr", gen_seen,
                                       avoid={norm(i["prompt"]) for i in varc_items},
                                       cross=cross_seen))
        else:
            fn = {"Cubes & Dice": "cube_item",
                  "Mathematical Operation": "mathop_item"}[area]
            items.extend(gen_items(fn, paper, n, taken_prompts, "lr", gen_seen,
                                   avoid={norm(i["prompt"]) for i in varc_items},
                                   cross=cross_seen))

    # --- VARC --------------------------------------------------------------- #
    # build_varc screens the whole bank for jumbles and grammar, and it does so
    # against prompts already claimed. Call it before the section it must
    # search has been emptied: passing the same set objects that QA and LR have
    # just filled makes every jumble look taken.
    items.extend(varc_items)
    return items


ITEM_SECTION = {"qa": "QA", "lr": "LR", "varc": "VARC"}


def _normalise_difficulty(items):
    """One label vocabulary per paper.

    The Rohtak items draw on the shared bank, which files a few as "Easy to
    Moderate" or "Moderate". Those spellings are invisible to any Hard / Medium /
    Easy query, so six RC items per paper were being counted as none of the
    three and every varc section reported zero hard questions. Fold them here,
    where the finished item list is in hand. Order matters: "Easy to Moderate"
    contains "moderate", so it folds to Medium rather than Easy.
    """
    for it in items:
        raw = str(it.get("difficulty") or "").strip().lower()
        if "hard" in raw:
            it["difficulty"] = "Hard"
        elif "moderate" in raw or "medium" in raw:
            it["difficulty"] = "Medium"
        else:
            it["difficulty"] = "Easy"
    return items


def validate(number, items, other_prompts):
    """Refuse a paper that cannot pass rohtak_standard, before writing it."""
    problems = []
    by_section = Counter(i["section"] for i in items)
    for key, want in (("qa", 40), ("lr", 40), ("varc", 40)):
        if by_section.get(key, 0) != want:
            problems.append(f"paper {number}: {by_section.get(key,0)} {key} "
                            f"items, need {want}")

    prompts = set()
    for it in items:
        prompt = norm(it.get("prompt"))
        # A stem shared with different options is a different question (the
        # grammar items name a sentence in their options), so the fingerprint
        # is the stem plus its option set.
        fingerprint = prompt + " || " + " | ".join(
            sorted(norm(o) for o in (it.get("options") or [])))
        if fingerprint in prompts:
            problems.append(f"paper {number}: duplicated prompt {str(it.get('prompt'))[:60]!r}")
        prompts.add(fingerprint)

        opts = it.get("options") or []
        if len(opts) != 4:
            problems.append(f"paper {number}: {len(opts)} options on {str(it.get('prompt'))[:40]!r}")
            continue
        merged = {re.sub(r"[^a-z0-9]", "", str(o).lower()) for o in opts}
        if len(merged) != 4:
            problems.append(f"paper {number}: duplicate options on {str(it.get('prompt'))[:40]!r}")
        if not isinstance(it.get("answer"), int) or not 0 <= it["answer"] < 4:
            problems.append(f"paper {number}: bad answer index on {str(it.get('prompt'))[:40]!r}")
        if not it.get("explanation"):
            problems.append(f"paper {number}: no explanation on {str(it.get('prompt'))[:40]!r}")
        if not (it.get("trap") or it.get("shortcut")):
            problems.append(f"paper {number}: no trap or shortcut on {str(it.get('prompt'))[:40]!r}")
        if any(str(o).strip().lower() in ("none of these", "all of these",
                                          "none of the above", "all of the above")
               for o in opts):
            problems.append(f"paper {number}: degenerate option on {str(it.get('prompt'))[:40]!r}")

    # area mix, using the same mapper the audit uses
    for key, table in (("qa", REFERENCE["qa_areas"]),
                       ("lr", REFERENCE["lr_areas"]),
                       ("varc", REFERENCE["varc_blocks"])):
        counts = Counter(area_for(i, key) for i in items if i["section"] == key)
        for area, (lo, hi) in table.items():
            n = counts.get(area, 0)
            if not lo <= n <= hi:
                problems.append(f"paper {number}/{key}: {n} {area}, needs "
                                f"{lo}-{hi} (has {dict(counts)})")
    return problems


def paper_record(number, items):
    meta = PAPERS[number]
    order = {"qa": 0, "lr": 1, "varc": 2}
    items = sorted(items, key=lambda i: (order[i["section"]],))
    sections = []
    labels = {"qa": ("QA", "Quantitative Ability"),
              "lr": ("LR", "Logical Reasoning"),
              "varc": ("VARC", "Verbal Ability")}
    for key, count in (("qa", 40), ("lr", 40), ("varc", 40)):
        short, label = labels[key]
        sections.append({
            "key": key, "short": short, "label": label, "qtype": "mcq",
            "count": count, "durationMin": 40,
            "questionIds": [i["id"] for i in items if i["section"] == key],
        })
    # What each year-labelled paper documents about its year. Kept here rather
    # than in the title so the card can carry it, and so a note can never claim
    # a fact about a year that the analysis does not support.
    YEAR_NOTES = {
        "rohtak-07": {
            "exam": "IPMAT Rohtak — pattern, 2021",
            "subtitle": ("Built to the shape IIM Rohtak used from 2021: 120 MCQs in three "
                         "40-question sections, no sectional lock, +4 / −1. The "
                         "questions are Orbit's, not the paper's."),
            "notes": [
                "NOT the 2021 paper. IIM Rohtak has published no paper since 2020, and "
                "no verified 2021 question text exists anywhere this site can attribute. "
                "This is a full-length paper built to the 2021 blueprint.",
                "Shape: QA 40 | LR 40 | VA 40, all MCQ, 120 minutes, no sectional lock.",
                "+4 for a correct answer, −1 for a wrong one, 0 for unattempted.",
                "2021 was the first year at this three-section shape, and was reported as "
                "the easier of the two new-pattern years, with Quantitative Ability the "
                "scoring section and Verbal Ability the tricky one.",
            ],
        },
        "rohtak-08": {
            "exam": "IPMAT Rohtak — pattern, 2022",
            "subtitle": ("Built to the 2022 paper's published shape and its reported quirks: "
                         "no data-interpretation sets, set-based LR spread through the "
                         "section, no on-screen calculator. The questions are Orbit's."),
            "notes": [
                "NOT the 2022 paper. IIM Rohtak has published no paper since 2020, and "
                "no verified 2022 question text exists anywhere this site can attribute. "
                "This is a full-length paper built to the 2022 blueprint.",
                "Shape: QA 40 | LR 40 | VA 40, all MCQ, 120 minutes, no sectional lock.",
                "+4 for a correct answer, −1 for a wrong one, 0 for unattempted.",
                "What the 2022 analysis reports: no data-interpretation sets; set-based "
                "logical reasoning dispersed rather than grouped into blocks; no "
                "on-screen calculator; reading comprehension kept together; a "
                "vocabulary-heavy Verbal Ability, reported as the year's hardest "
                "section.",
            ],
        },
    }
    year = YEAR_NOTES.get(meta["id"], {})
    return {
        "id": meta["id"],
        "kind": "full",
        "patternKey": "rohtak",
        "exam": year.get("exam", "IPMAT Rohtak pattern"),
        "title": meta["title"],
        "subtitle": year.get("subtitle") or (
                     "Built to the published shape: 120 MCQs in three "
                     "40-question sections with no sectional lock, arithmetic-led "
                     "QA, arrangement-and-device LR, and a verbal section that is "
                     "vocabulary-heavy with one short reading set and six jumbles."),
        "durationMin": 120,
        "questionCount": 120,
        "notes": year.get("notes") or [
            "120 MCQs \u00b7 480 marks \u00b7 120 minutes across three 40-question sections.",
            "+4 for a correct answer, \u22121 for a wrong one, 0 for unattempted.",
            "No sectional lock: you may move between QA, LR and VARC at any point, as on the real paper.",
            "Section mix follows the 2025/26 analyses: QA arithmetic-led, LR arrangement-led, VARC vocabulary-heavy.",
        ],
        "routes": ["IIM Rohtak"],
        "sourceIds": ["rohtak"],
        "difficulty": "Exam standard \u00b7 calibrated to the 2025/26 Rohtak papers",
        "blueprint": {
            "qa": "40 MCQs, arithmetic-led (percentages, profit & loss, SI-CI, ratio, "
                  "time & work, TSD, mixtures, mensuration) with a short algebra, "
                  "geometry and number-system tail. No DI: on Rohtak that sits in LR.",
            "lr": "40 MCQs: arrangements and critical reasoning carry the section, "
                  "then series, analogy, syllogisms, coding, blood relations, "
                  "directions, clocks and calendars, ranking, cubes and symbol "
                  "substitution.",
            "varc": "40 MCQs: one short reading set, twelve vocabulary, six "
                    "para-jumbles, six grammar and four idioms.",
        },
        "sections": sections,
    }


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--replace", action="store_true")
    ap.add_argument("--paper", type=int, default=0)
    args = ap.parse_args()

    data = load()
    wanted = [args.paper] if args.paper else sorted(PAPERS)
    if args.paper and not args.replace:
        raise SystemExit("--paper needs --replace, or it collides with the bank")

    # ids and prompts already scheduled anywhere
    taken_ids = set()
    taken_prompts = set()
    for paper in data["papers"]:
        for sec in paper.get("sections", []):
            for qid in sec.get("questionIds", []):
                taken_ids.add(qid)
                item = data["bank"].get(qid)
                if item:
                    taken_prompts.add(norm(item.get("prompt")))

    # when replacing, the papers going away free their items
    drop_ids, drop_prompts = set(), set()
    replace_ids = {PAPERS[n]["id"] for n in wanted}
    if args.replace:
        for old in data["papers"]:
            if old["id"] not in replace_ids:
                continue
            for sec in old.get("sections", []):
                for qid in sec.get("questionIds", []):
                    drop_ids.add(qid)
                    it = data["bank"].get(qid)
                    if it:
                        drop_prompts.add(norm(it.get("prompt")))
    taken_ids -= drop_ids
    taken_prompts -= drop_prompts

    # ids that another paper still schedules; the builder must not consume them
    replaced = {PAPERS[n]["id"] for n in wanted}
    scheduled = set()
    for paper in data["papers"]:
        if paper["id"] in replaced:
            continue
        for sec in paper.get("sections", []):
            scheduled.update(sec.get("questionIds", []))
    # `retire` names the ids of the papers this run replaces. Their items stay
    # in the bank until the write, so without this the pool offers a question
    # that is about to be retired and the same stem enters the new paper twice.
    retire = set()
    for paper in data["papers"]:
        if paper["id"] in replaced:
            for sec in paper.get("sections", []):
                retire.update(sec.get("questionIds", []))
    # prompts that a live paper already prints -- compared by text, because a
    # duplicate can appear under two ids in the bank
    scheduled_prompts = set()
    for paper in data["papers"]:
        if paper["id"] in replaced:
            continue
        for sec in paper.get("sections", []):
            for qid in sec.get("questionIds", []):
                it = data["bank"].get(qid)
                if it:
                    scheduled_prompts.add(norm(it.get("prompt")))
    accepted = {"ids": set(), "scheduled": scheduled, "retire": retire,
                "scheduled_prompts": scheduled_prompts}
    accepted_prompts = set()
    used_words, used_idioms = set(), set()
    # generated devices are unique across the mocks in this run, not just
    # inside one paper
    cross_seen = set()
    new_papers, new_items, failures = [], [], []

    for number in wanted:
        items = build_paper(data, number, taken_ids, taken_prompts,
                            used_words, used_idioms, accepted, cross_seen)
        items = _normalise_difficulty(items)
        problems = validate(number, items, accepted_prompts)
        if problems:
            failures.extend(problems)
            continue
        for it in items:
            if not it.get("id"):
                pass
        # assign ids once the set is final
        counters = Counter()
        for it in items:
            counters[it["section"]] += 1
            if not it.get("id"):
                it["id"] = f"roh{number}-{it['section']}-{counters[it['section']]:02d}"
        new_papers.append(paper_record(number, items))
        new_items.extend(items)
        accepted_prompts |= {norm(i.get("prompt")) for i in items}
        # Feed this paper's prompts back into the shared set. Without it, paper
        # 3 could not see what paper 1 had already used, and the same analogy
        # was generated for both: roh1-lr-23 and roh3-varc-27 are the same
        # question sitting in two different papers.
        taken_prompts |= {norm(i.get("prompt")) for i in items}

    print(f"papers ready: {len(new_papers)}  items: {len(new_items)}")
    for p in new_papers:
        print(f"  {p['id']:12s} {p['title']}  "
              f"{[len(s['questionIds']) for s in p['sections']]}")

    if failures:
        print("\nREFUSED")
        for f in failures:
            print("  " + f)
        return 1
    if args.dry_run or not new_papers:
        print("\ndry run: nothing written")
        return 0

    # retire the demos
    if args.replace:
        for pid, why in RETIRED.items():
            gone = [p for p in data["papers"] if p["id"] == pid]
            if not gone:
                continue
            # A practice set on the shelf is as much a consumer of a question
            # as another paper is; retiring a mock deleted the ten arrangement
            # items behind "Arrangements & Ranking".
            still = practice_ids(data)
            for other in data["papers"]:
                if other["id"] in RETIRED or other["id"] == pid:
                    continue
                for sec in other.get("sections", []):
                    still.update(sec.get("questionIds", []))
            for old in gone:
                for sec in old.get("sections", []):
                    for qid in sec.get("questionIds", []):
                        if qid not in still:
                            data["bank"].pop(qid, None)
            data["papers"] = [p for p in data["papers"] if p["id"] != pid]
            print(f"  retired {pid} ({why})")
        # Removing a paper's items must not remove an item another paper
        # still schedules. The grammar pool is shared, and an earlier version
        # of this loop deleted ind19-va-79 out from under indore-py-2019.
        # Anything another paper schedules, and every question a practice set
        # references. Retiring a mock used to delete the ten arrangement items
        # behind the "Arrangements & Ranking" practice set, which left the set
        # empty on the shelf.
        still_scheduled = practice_ids(data)
        for other in data["papers"]:
            if other["id"] in replace_ids or other["id"] in RETIRED:
                continue
            for sec in other.get("sections", []):
                still_scheduled.update(sec.get("questionIds", []))
        for old in [p for p in data["papers"] if p["id"] in replace_ids]:
            for sec in old.get("sections", []):
                for qid in sec.get("questionIds", []):
                    if qid not in still_scheduled:
                        data["bank"].pop(qid, None)
            data["papers"] = [p for p in data["papers"] if p["id"] != old["id"]]

    for it in new_items:
        rec = {k: v for k, v in it.items() if k != "section"}
        rec["section"] = ITEM_SECTION[it["section"]]
        data["bank"][it["id"]] = rec
    data["papers"].extend(new_papers)
    # Write the papers in one fixed order. Two builders run in different orders
    # in different sessions, and appending each time made the committed file
    # differ only in the sequence of the paper objects -- byte churn with no
    # change in content, which hides real changes in a diff.
    data["papers"].sort(key=lambda pp: (pp.get("kind") or "", str(pp.get("id"))))
    # Same reason, for the bank: a dict keeps insertion order, so the two
    # builders left the same questions in a different sequence depending on
    # which ran first.
    data["bank"] = {k: data["bank"][k] for k in sorted(data["bank"])}

    # Content checks the counting gates cannot make. The shape gates were all
    # green while three quarters of the QA key sat on option A and an analogy
    # offered its own stem as the answer, so those checks belong in the build.
    from tools import rohtak_qc
    print("\ncontent checks:")
    stats = rohtak_qc.repair(data["bank"], data["papers"],
                             [p["id"] for p in new_papers])
    print(f"  balanced {stats['rotated']} answer keys across "
          f"{len(new_papers)} papers x 3 sections")
    if stats["degenerate"] or stats["numeric_in_verbal"]:
        raise SystemExit("content check failed: fix the generators before writing")

    DATA.write_text(PREFIX + json.dumps(data, indent=2, ensure_ascii=False) + ";\n",
                    encoding="utf-8")
    print(f"\nwrote {len(new_items)} items and {len(new_papers)} papers to {DATA.name}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
