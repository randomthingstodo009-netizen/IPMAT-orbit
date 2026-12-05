"""Shared layout helpers: option order, key position, and letter relabelling.

The authored sets store options in the order they were written, which happens to
put the key at B in 162 of 200 items. `rebalance.py` decides a target position for
every item and records it in `keys.json`; this module applies that record at
import time.

Applying it means two things at once:

  * the options are permuted so the key really sits at the target position;
  * the explanation's option labels are relabelled through the same permutation,
    because the explanations argue against the distractors by letter ("B supplies
    exactly that overlap, A is a cost the proposal did not count").

Both happen from a single mapping, so no explanation can end up pointing at the
wrong option.
"""

from __future__ import annotations

import importlib.util
import json
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
FILES = ("sets_01_05", "sets_02_03", "sets_04_05", "sets_06_07", "sets_08_10")
LETTER = "ABCD"
KEYS_PATH = HERE / "keys.json"

_TOKEN = re.compile(r"(?<![A-Za-z'])([A-D])(?![A-Za-z'])")

# An option label is a capital letter followed by a verb or by 'and'. Anything
# else that looks like a capital A is the indefinite article ("A child born at
# five pounds ..."), which must be left alone.
_LABEL_FOLLOWERS = {
    "is", "are", "states", "state", "describes", "shows", "supplies", "would",
    "names", "concerns", "does", "explains", "gives", "contradicts", "changes",
    "introduces", "adds", "makes", "ignores", "identifies", "says", "restates",
    "reverses", "compares", "affects", "removes", "shrinks", "confuses",
    "reports", "concedes", "turns", "goes", "disputes", "mistakes",
    "overstates", "asks", "draws", "needs", "contradict", "supports", "attacks",
    "requires", "weakens", "has", "discards", "cuts", "breaks", "exhibits",
    "exceeds", "puts", "rescales", "refines", "convert", "fixes", "inverts",
    "narrows", "predicts", "suggests", "limits", "sends", "reconciles", "tests",
    "could", "raises", "alters", "also", "builds", "accounts", "restricts",
    "isolates", "quantifies", "dismisses", "generalises", "attributes", "and",
    "denies", "affirms", "accuses", "affect", "establishes", "spreads",
    "questions", "overcorrects", "lowers", "lists", "points", "accepts",
    "misreads", "stays", "shifts", "reads", "assumes", "draw", "actually",
    "merely", "only", "reveals", "applies", "counts",
}


def load(name):
    spec = importlib.util.spec_from_file_location(name, HERE / (name + ".py"))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def all_sets():
    sets = {}
    for name in FILES:
        sets.update(load(name).SETS)
    return sets


def is_label(text: str, start: int, end: int) -> bool:
    """True when the letter at [start:end] labels an option rather than the article.

    Every label except "A" is unambiguous. "A" is a label when a verb or 'and'
    follows it ("A is a cost", "A and C concern") and is the article when a noun
    follows ("A child born at five pounds"). A capital A followed by punctuation
    or by the end of the string is a label: the article always takes a noun.
    """
    if text[start:end] != "A":
        return True
    after = text[end : end + 24].lstrip()
    word = re.match(r"[A-Za-z']+", after)
    if not word:
        return True
    return word.group(0) in _LABEL_FOLLOWERS


def relabel(explanation: str, mapping: dict) -> str:
    out, last = [], 0
    for m in _TOKEN.finditer(explanation):
        if not is_label(explanation, m.start(), m.end()):
            continue
        out.append(explanation[last : m.start()])
        out.append(mapping[m.group(1)])
        last = m.end()
    out.append(explanation[last:])
    return "".join(out)


def load_keys() -> dict:
    if not KEYS_PATH.exists():
        return {}
    return json.loads(KEYS_PATH.read_text(encoding="utf-8"))


def layout_item(item: dict, record: dict | None) -> dict:
    """Return the item with its options permuted and its explanation relabelled."""
    if not record:
        return item
    order = record["order"]
    mapping = record["map"]
    assert sorted(order) == [0, 1, 2, 3], order
    opts = item["options"]
    # `{KEY}` lets an explanation name the keyed option without the author having
    # to know where the permutation will put it.
    why = relabel(item["why"], mapping).replace("{KEY}", LETTER[record["answer"]])
    return {
        **item,
        "options": [opts[o] for o in order],
        "answer": record["answer"],
        "why": why,
    }


def ordered_sets():
    """Every set with its items already laid out as they will be published."""
    sets = all_sets()
    keys = load_keys()
    out = {}
    for sid in sorted(sets):
        items = []
        for idx, item in enumerate(sets[sid]["items"], 1):
            record = keys.get("%d-%d" % (sid, idx))
            items.append(layout_item(item, record))
        out[sid] = {**sets[sid], "items": items}
    return out


def permutation_for(old: int, target: int, seed: int):
    """`order` such that new position k receives the old option at order[k]."""
    others = [i for i in range(4) if i != old]
    import random

    random.Random(seed).shuffle(others)
    order = others[:target] + [old] + others[target:]
    mapping = {LETTER[o]: LETTER[k] for k, o in enumerate(order)}
    return order, mapping
