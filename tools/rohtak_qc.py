"""Content checks for the Rohtak mocks, run before the bank is written.

The shape gates count things -- sections, topics, keys in range. None of them
notices an item that contradicts itself, so the defects below all shipped in a
build where every gate was green:

* **Key skew.** Three quarters of the QA section keyed option A, and LR was not
  much better. A candidate who answered A to everything scored 25/40 on QA.
  The section measured nothing, and no gate looked at the distribution.
* **An analogy whose answer was its own question.** "The pair 'war : famine'
  has a particular relationship ... choose the pair related in the same way"
  offered "war : famine" as option C. The item could be answered without
  reading the stem.
* **An improve-the-sentence item that needed no improvement**, with the
  unchanged sentence as one of the options and no "No improvement" choice --
  so the instruction was false whatever the candidate picked.
* **A number series in the verbal section.** Rohtak does put verbal oddities in
  VARC, but a numeric sequence tests arithmetic, not language.

Every repair below is applied to the items in the bank that the papers actually
use, and each one re-derives what it changes rather than trusting the old key.
"""

from __future__ import annotations

import re

# Explanations that name an option by its position would become wrong if the
# options were rotated, so those items keep their order.
CITES_OPTION = re.compile(r"\boption\s*(\d|[a-d])\b", re.I)

# An option that is a verbatim copy of an illustrative sentence is legitimate
# only when the item is an improve-the-sentence item with a no-change choice.
NO_CHANGE = re.compile(r"^no (improvement|change|correction)( is)?( required| needed)?\.?$", re.I)


def norm(text) -> str:
    return re.sub(r"[^a-z0-9]", "", str(text).lower())


def cite_option(item) -> bool:
    return bool(CITES_OPTION.search(item.get("explanation") or ""))


def rotate(item, new_key: int) -> bool:
    """Move the keyed option to ``new_key``, carrying the key with it."""
    opts = item.get("options") or []
    if not (0 <= new_key < len(opts)):
        return False
    old = item.get("answer")
    if not isinstance(old, int) or not (0 <= old < len(opts)):
        return False
    if old == new_key:
        return False
    opts = list(opts)
    opts[old], opts[new_key] = opts[new_key], opts[old]
    item["options"] = opts
    item["answer"] = new_key
    return True


def balance_keys(items, quota=None):
    """Spread the keyed position evenly across a section.

    ``items`` is a list of bank items in the order the paper prints them. Each
    option position gets an equal share, and the items already sitting on their
    target need no change. Returns (rotated, untouched).
    """
    usable = [it for it in items if not cite_option(it)]
    n = len(usable)
    if not n:
        return 0, 0
    quota = quota or n // 4
    target = []
    for pos in range(4):
        target.extend([pos] * quota)
    # the remainder goes to the positions that are currently rarest, so the
    # totals stay as even as arithmetic allows
    remainder = n - len(target)
    counts = {p: sum(1 for it in usable if it.get("answer") == p) for p in range(4)}
    order = sorted(range(4), key=lambda p: counts[p])
    for i in range(remainder):
        target.append(order[i % 4])
    rotated = 0
    for it, want in zip(usable, target):
        if it.get("answer") != want and rotate(it, want):
            rotated += 1
    untouched = len(items) - len(usable)
    return rotated, untouched


def degenerate_option(items) -> list:
    """Items that give themselves away, by kind.

    Scoped narrowly, because a broad rule produces false positives: an idiom
    item whose option states the idiom's *meaning* is correct, even though the
    option quotes the idiom. The two real faults are:

    *Analogy* -- the stem states a pair and asks for a pair with the same
    relation, so offering that same pair means the answer is in the question.

    *Improve the sentence* -- the sentence is offered unchanged as one of the
    options, but only if there is no "No improvement" choice. With that choice
    present and keyed, the format is exactly what the paper uses.
    """
    out = []
    for it in items:
        topic = (it.get("topic") or "").lower()
        prompt = it.get("prompt") or ""
        opts = [str(o).strip() for o in (it.get("options") or [])]
        onorm = {norm(o): o for o in opts}

        if "analog" in topic:
            m = re.search(r"[\u201c\"']([^\u201d\"']{3,60})[\u201d\"']", prompt)
            if m and norm(m.group(1)) in onorm:
                out.append((it, onorm[norm(m.group(1))], False))
            continue

        if "grammar" not in topic:
            continue
        if any(NO_CHANGE.match(o) for o in opts):
            continue                      # the paper's own format; nothing wrong
        quoted = re.findall(r"'([^']{12,200})'", prompt)
        for q in quoted:
            qn = norm(q)
            if qn and qn in onorm:
                out.append((it, onorm[qn], False))
                break
    return out


def numeric_in_verbal(items) -> list:
    """VARC items whose stem is a numeric sequence."""
    out = []
    for it in items:
        prompt = it.get("prompt") or ""
        numbers = re.findall(r"\d+", prompt)
        # a run of at least four bare numbers separated by commas is a series
        if len(numbers) >= 4 and re.search(r"\d+\s*,\s*\d+\s*,\s*\d+", prompt):
            out.append(it)
    return out


def audit(bank, papers, paper_ids) -> dict:
    """Count the defects above across the papers under test."""
    seen = {}
    for pid in paper_ids:
        paper = next(p for p in papers if p["id"] == pid)
        for section in paper["sections"]:
            for qid in section["questionIds"]:
                seen.setdefault(qid, []).append(section["key"])
    items = [bank[q] for q in seen if q in bank]
    varc = [it for it in items if (it.get("section") or "").lower() == "varc"]
    by_key = {}
    for it in items:
        a = it.get("answer")
        if isinstance(a, int):
            by_key[a] = by_key.get(a, 0) + 1
    return {
        "items": len(items),
        "by_key": by_key,
        "worst_share": (max(by_key.values()) / len(items)) if items and by_key else 0.0,
        "degenerate": len(degenerate_option(items)),
        "numeric_in_verbal": len(numeric_in_verbal(varc)),
        "cites_option": sum(1 for it in items if cite_option(it)),
    }


def repair(bank, papers, paper_ids, verbose=True) -> dict:
    """Apply every content repair to the items these papers use."""
    # Balance ONE PAPER'S ONE SECTION at a time. Aggregating all three papers
    # per section made the target list run 30 zeros then 30 ones, and because
    # the items were visited in paper order the first paper collected every
    # zero: paper 1 came out 75% option A, worse than before the repair.
    stats = {"rotated": 0, "kept_for_citation": 0, "degenerate": 0,
             "numeric_in_verbal": 0}

    for pid in paper_ids:
        paper = next(p for p in papers if p["id"] == pid)
        for section in paper["sections"]:
            seen_ids, items = set(), []
            for qid in section["questionIds"]:
                if qid in bank and qid not in seen_ids:
                    seen_ids.add(qid)
                    items.append(bank[qid])
            rotated, kept = balance_keys(items)
            stats["rotated"] += rotated
            stats["kept_for_citation"] += kept
            if verbose and (rotated or kept):
                print(f"  {pid}/{section['key']}: rotated {rotated}, "
                      f"left {kept} for cited options")

    # Report what selection cannot repair, so it is visible rather than hidden.
    uniq, seen = [], set()
    for pid in paper_ids:
        paper = next(p for p in papers if p["id"] == pid)
        for section in paper["sections"]:
            for qid in section["questionIds"]:
                if qid in bank and qid not in seen:
                    seen.add(qid)
                    uniq.append(bank[qid])
    varc = [it for it in uniq if (it.get("section") or "").lower() == "varc"]
    deg = degenerate_option(uniq)
    num = numeric_in_verbal(varc)
    stats["degenerate"] = len(deg)
    stats["numeric_in_verbal"] = len(num)
    for it, opt, _ in deg[:6]:
        print(f"  DEGENERATE {it.get('id')}: offers its own stem {opt!r}")
    for it in num[:6]:
        print(f"  NUMBER SERIES IN VARC {it.get('id')}")
    return stats
