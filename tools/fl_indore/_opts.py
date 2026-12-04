"""Deterministic option shuffling.

Every item was drafted with the correct option first, which makes a paper
trivially guessable. This module permutes the options of each multiple-choice
item and rewrites the positional references in the explanation, shortcut and
trap so that "Option 2 misreads ..." still points at the same option it always
did. The permutation is seeded from the item id, so it is stable across runs
and the bank stays byte-stable.
"""

import random
import re

# "Option 3", "option 3", "Options 3", "the second option", "the third option"
_OPTION_WORD = {"first": 1, "second": 2, "third": 3, "fourth": 4}
_REF = re.compile(
    r"(?P<lead>\b(?:[Tt]he\s+)?)"
    r"(?P<what>[Oo]ptions?|[Oo]ption)"
    r"(?P<space>\s+)"
    r"(?P<num>\d)"
)
_WORDED = re.compile(
    r"\b(?P<lead>[Tt]he\s+)(?P<word>first|second|third|fourth)\s+option\b"
)
# "Options 1 and 3", "options 2, 3 and 4" — a list of positions
_REF_LIST = re.compile(
    r"(?P<what>[Oo]ptions)\s+(?P<list>\d(?:\s*(?:,|and|, and)\s*\d)+)"
)


def _permutation(item_id, n, salt=0):
    rng = random.Random(f"shuffle::{salt}::{item_id}")
    order = list(range(n))
    rng.shuffle(order)
    return order


def _rewrite(text, forward):
    """Rewrite positional option references using forward: old -> new (1-based).

    Lists such as "Options 3 and 4" are replaced first and parked behind
    placeholders, so the single-reference pass cannot rewrite them a second time.
    """
    if not text:
        return text

    parked = []

    def fix_list(match):
        nums = re.findall(r"\d", match.group("list"))
        moved = [str(forward[int(k)]) for k in nums]
        seps = re.findall(r"(\s*(?:, and|,|and)\s*)", match.group("list"))
        out = moved[0]
        for sep, num in zip(seps, moved[1:]):
            out += sep + num
        parked.append(f"{match.group('what')} {out}")
        return f"\x00{len(parked) - 1}\x00"

    text = _REF_LIST.sub(fix_list, text)

    def fix_num(match):
        old = int(match.group("num"))
        new = forward.get(old, old)
        return f"{match.group('lead')}{match.group('what')}{match.group('space')}{new}"

    text = _REF.sub(fix_num, text)

    def fix_worded(match):
        old = _OPTION_WORD[match.group("word")]
        new = forward.get(old, old)
        names = {1: "first", 2: "second", 3: "third", 4: "fourth"}
        return f"{match.group('lead')}{names[new]} option"

    text = _WORDED.sub(fix_worded, text)

    for i, chunk in enumerate(parked):
        text = text.replace(f"\x00{i}\x00", chunk)
    return text


def permute(item, salt=0):
    """Return a copy of an MCQ item with options shuffled and references rewritten."""
    if item.get("qtype") != "mcq":
        return item

    options = list(item["options"])
    n = len(options)
    if n < 2:
        return item

    order = _permutation(item["id"], n, salt)     # new position k holds old option order[k]
    forward = {old + 1: new + 1 for new, old in enumerate(order)}

    out = dict(item)
    out["options"] = [options[old] for old in order]
    out["answer"] = order.index(item["answer"])
    for field in ("explanation", "shortcut", "trap"):
        if out.get(field):
            out[field] = _rewrite(out[field], forward)
    return out


def permute_all(items, salt=0):
    return [permute(it, salt) for it in items]


def balanced_salt(items, limit=200):
    """Pick the salt whose key positions are the most evenly spread.

    A paper in which most correct answers land in the same slot is a giveaway,
    so the seed is chosen rather than trusted.
    """
    from collections import Counter

    graded = [it for it in items if it.get("qtype") == "mcq"]
    if not graded:
        return 0
    slots = max(len(it["options"]) for it in graded)
    best, best_score = 0, None
    for salt in range(limit):
        counts = Counter(permute(it, salt)["answer"] for it in graded)
        spread = [counts.get(k, 0) for k in range(slots)]
        score = max(spread) - min(spread)
        if best_score is None or score < best_score:
            best, best_score = salt, score
            if score <= 1:
                break
    return best
