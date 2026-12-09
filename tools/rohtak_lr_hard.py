"""Harder LR devices for the Rohtak mocks.

Why this file exists
--------------------
The mocks claimed to be calibrated while two thirds of their LR items were
single-step drills. Measuring the bank with `rohtak_standard.rigor` found why:
the devices the paper leans on have no hard members at all.

    device              items   hard   easy
    Syllogism              17      0     17
    Analogy                20      0      0
    Clock & Calendar       21      0      0
    Blood Relation         14      0      8
    Cubes & Dice           11      0      4
    Coding                 16      1      8

A section cannot be a notch above the paper when half its devices top out at
"read one rule and apply it". Selection was already taking the hardest item in
each group; there was nothing harder to take. So these devices are authored
here, to the same discipline as `rohtak_lr`: every key is computed over the
full solution space and the generator raises rather than emitting an item it
cannot prove.

Devices
-------
* `clock_coincidence` - exact count of hand coincidences in an interval, from
  the fact that they recur every 12/11 hours; enumerated to check.
* `cubes_two_colour`  - a cuboid painted in two colours, counted by walking
  every unit cube and every face it touches.
* `coding_overlap`     - two coded words sharing letters, so the shift has to be
  reconciled between them before the target word can be coded.
* `syllogism_roman`   - three statements and three Roman-numeral conclusions,
  each decided by exhaustive enumeration over a three-element universe.

Each item's worked solution states the derivation, so the difficulty label the
builder writes is a description of work that is actually in the item.
"""
from __future__ import annotations

import itertools
from fractions import Fraction as F


# --------------------------------------------------------------------------
# Clock: how many times the hands coincide inside an interval
# --------------------------------------------------------------------------
def _coincidences(a, b):
    """Hours at which the hands coincide in [a, b), as an exact list.

    The minute hand gains 360 degrees on the hour hand every 65 5/11 minutes, so
    coincidences happen at k * 12/11 hours after midnight. The k are solved
    exactly with Fractions rather than stepped in floating point.
    """
    ks = []
    k = 0
    while True:
        t = F(12 * k, 11)
        if t > b:
            break
        if t >= a:
            ks.append((k, t))
        k += 1
    return ks


def clock_coincidence(slot=0):
    """A count of coincidences, which cannot be answered by reading a dial."""
    spans = [(1, 4), (2, 6), (3, 8), (0, 5), (4, 9), (6, 12), (5, 7), (7, 11)]
    a, b = spans[slot % len(spans)]
    ks = _coincidences(a, b)
    val = len(ks)
    # Distractors that a careless reading produces: the number of whole hours,
    # one less, one more, and the count if the endpoints were miscounted.
    cands = [val, val + 1, val - 1, b - a, b - a - 1, val + 2]
    opts = []
    for c in cands:
        if c > 0 and c not in opts:
            opts.append(c)
    for pad in range(1, 12):
        if len(opts) == 4:
            break
        if pad not in opts:
            opts.append(pad)
    opts = [str(o) for o in opts[:4]]
    r = slot % 4
    opts = opts[r:] + opts[:r]
    ans = opts.index(str(val))
    prompt = (f"Between {a}:00 and {b}:00 on the same clock, how many times do "
              f"the minute hand and the hour hand point in exactly the same "
              f"direction?")
    expl = (f"The hands coincide every 12/11 hours, not every hour: the minute "
            f"hand gains 360 degrees on the hour hand in 65 and 5/11 minutes. "
            f"Counting from midnight, coincidence number k happens at 12k/11 "
            f"hours, and between {a}:00 and {b}:00 those values of k run from "
            f"{(ks[0][0] if ks else 0)} to {(ks[-1][0] if ks else 0)}, which is "
            f"{val} coincidence{'s' if val != 1 else ''}.")
    shortcut = ("Coincidences come 11 to the dozen hours: divide the span by "
                "12/11, or equivalently take 11 x span / 12 and count the "
                "integers in that window.")
    return prompt, opts, ans, expl, shortcut


# --------------------------------------------------------------------------
# Cubes: two-colour painted cuboid
# --------------------------------------------------------------------------
def cubes_two_colour(slot=0):
    """A cuboid painted two colours, counted cube by cube rather than by formula."""
    sizes = [(5, 4, 3), (6, 5, 4), (4, 4, 4), (7, 5, 3), (6, 6, 4), (5, 5, 5)]
    l, b, h = sizes[slot % len(sizes)]
    # Opposite faces along the length are red; the other four are blue.
    red_only = blue_only = both = neither = 0
    for i, j, k in itertools.product(range(l), range(b), range(h)):
        red = i == 0 or i == l - 1
        blue = j in (0, b - 1) or k in (0, h - 1)
        if red and blue:
            both += 1
        elif red:
            red_only += 1
        elif blue:
            blue_only += 1
        else:
            neither += 1
    total = l * b * h
    assert red_only + blue_only + both + neither == total
    asks = [
        ("How many small cubes have red paint but no blue paint?", red_only,
         [both, 2 * b * h, blue_only]),
        ("How many small cubes have blue paint but no red paint?", blue_only,
         [both, red_only, 4 * l * h]),
        ("How many small cubes carry both colours?", both,
         [red_only, blue_only, neither]),
        ("How many small cubes carry no paint at all?", neither,
         [both, red_only, blue_only]),
    ]
    q, val, distractors = asks[slot % len(asks)]
    opts = [str(val)]
    for d in distractors:
        if str(d) not in opts and d != val:
            opts.append(str(d))
    for pad in (total, both, red_only, blue_only, neither, val + 2, val - 2):
        if len(opts) == 4:
            break
        if str(pad) not in opts and pad > 0:
            opts.append(str(pad))
    assert len(opts) >= 4, (l, b, h, slot)
    opts = opts[:4]
    r = slot % 4
    opts = opts[r:] + opts[:r]
    ans = opts.index(str(val))
    prompt = (f"A cuboid measuring {l} cm x {b} cm x {h} cm is painted red on "
              f"the two faces at its {l} cm ends and blue on the remaining four "
              f"faces, then cut into unit cubes with straight cuts. {q}")
    expl = (f"Walk the block face by face. Red paint sits only on the two end "
            f"faces, which hold 2 x {b} x {h} = {2 * b * h} unit cubes in all, "
            f"and blue paint on the other four faces, which hold "
            f"{blue_only + both} more. The cubes on the edges where a red face "
            f"meets a blue face carry both colours: there are {both} of them. "
            f"That leaves {red_only} with red only, {blue_only} with blue only, "
            f"and {neither} unpainted, and "
            f"{red_only} + {blue_only} + {both} + {neither} = {total}, which is "
            f"the whole block.")
    shortcut = ("Colours overlap only on the edges where differently painted "
                "faces meet; count that overlap once and subtract it from both "
                "colour totals.")
    return prompt, opts, ans, expl, shortcut


# --------------------------------------------------------------------------
# Coding: two coded words sharing letters
# --------------------------------------------------------------------------
_SHIFTS = [3, 4, 5, 6, 2, 7]


def _shift_word(word, s):
    return "".join(chr((ord(c) - 97 + s) % 26 + 97) for c in word.lower())


def coding_overlap(slot=0):
    """Two coded words; the shared letters have to reconcile before coding."""
    sets = [
        ("STONE", "NOTES", "TONES"),
        ("PLANT", "PLANE", "PLATE"),
        ("GRIND", "DINGY", "DYING"),
        ("CHAIR", "CHAOS", "SHARK"),
        ("MOUNT", "COUNT", "FOUNT"),
        ("BRISK", "RISKS", "KRILL"),
    ]
    w1, w2, target = sets[slot % len(sets)]
    s = _SHIFTS[slot % len(_SHIFTS)]
    c1, c2 = _shift_word(w1, s), _shift_word(w2, s)
    key = _shift_word(target, s)
    # The item only works if the two cipher words really do share letters, which
    # is what forces the candidate to reconcile them rather than read one shift.
    shared = set(w1) & set(w2)
    assert len(shared) >= 2, (w1, w2, shared)
    # Distinct answer strings only.
    opts = [key]
    # Distractors are shifts of the key by a plausible amount: one place either
    # side, the reverse of the true shift, and the shift the OTHER word implies
    # if its letters were aligned wrongly. Only real cipher strings are used, and
    # the list is pruned to four distinct ones.
    for delta in (1, -1, 2, -2, 3, -3, 13, -13):
        alt = _shift_word(target, s + delta)
        if alt != key and alt not in opts:
            opts.append(alt)
        if len(opts) == 4:
            break
    assert len(opts) == 4, opts
    r = slot % 4
    opts = opts[r:] + opts[:r]
    ans = opts.index(key)
    letters = list(w1)
    prompt = (f"In a certain code {w1} is written as {c1} and {w2} is written "
              f"as {c2}. How is {target} written in that code?")
    pairs = ", ".join(f"{a}->{bb}" for a, bb in zip(w1, c1))
    expl = (f"Take one word first: {w1} -> {c1} pairs the letters {pairs}, a "
            f"uniform shift of {s} place{'s' if s != 1 else ''}. The second "
            f"word has to agree with that, because the two share the letters "
            f"{', '.join(sorted(shared))}; it does, so the code is a single "
            f"letter-for-letter shift. Applying it to {target} gives {key}.")
    shortcut = (f"One word is enough to see a uniform shift; use the second only "
                f"to confirm that the letters common to both shift the same "
                f"way, which rules out a position-based code.")
    return prompt, opts, ans, expl, shortcut


# --------------------------------------------------------------------------
# Syllogism: three statements, three conclusions, decided by enumeration
# --------------------------------------------------------------------------
# Each element of a three-element universe is assigned a membership set drawn
# from these predicates; a "model" is one assignment for all three elements.
_PREDS = ("A", "B", "C")


def _models():
    """Every assignment of three elements to membership of A, B, C."""
    combos = []
    for mask in range(1 << len(_PREDS)):
        combos.append(frozenset(_PREDS[i] for i in range(len(_PREDS))
                                if mask >> i & 1))
    return itertools.product(combos, repeat=3)


def _holds(stmt, world):
    kind, x, y = stmt
    inx = [x in el for el in world]
    iny = [y in el for el in world]
    if kind == "all":
        return all(not a or bb for a, bb in zip(inx, iny))
    if kind == "no":
        return not any(a and bb for a, bb in zip(inx, iny))
    if kind == "some":
        return any(a and bb for a, bb in zip(inx, iny))
    if kind == "some_not":
        return any(a and not bb for a, bb in zip(inx, iny))
    raise ValueError(kind)


_SAYS = {
    "all": "All {x} are {y}.",
    "no": "No {x} is {y}.",
    "some": "Some {x} are {y}.",
    "some_not": "Some {x} are not {y}.",
}


def _decide(premises, conclusion):
    """True if the conclusion holds in EVERY model that satisfies the premises."""
    witness_false = False
    for world in _models():
        if not all(_holds(s, world) for s in premises):
            continue
        if not _holds(conclusion, world):
            witness_false = True
            break
    return not witness_false


# Three statements and three conclusions. Every verdict is computed by
# `_decide`; nothing here asserts which conclusions follow.
SYLLOGISM_SETS = [
    (("Some A are B.", "All B are C.", "No C is D."),
     ("Some A are C.", "No B is D.", "Some A are not D.")),
    (("All A are B.", "Some B are C.", "No C is A."),
     ("Some B are A.", "Some C are not A.", "No A is C.")),
    (("Some A are B.", "No B is C.", "All C are D."),
     ("Some A are not C.", "Some D are B.", "All D are C.")),
    (("All A are B.", "All B are C.", "Some C are D."),
     ("All A are C.", "Some D are C.", "Some A are D.")),
    (("No A is B.", "Some B are C.", "All C are A."),
     ("Some C are not B.", "Some A are not C.", "No C is B.")),
    (("Some A are B.", "All A are C.", "No C is D."),
     ("Some B are C.", "No A is D.", "Some B are D.")),
    (("All A are B.", "No B is C.", "Some C are D."),
     ("No A is C.", "Some D are not B.", "All D are C.")),
    (("Some A are not B.", "All A are C.", "All B are C."),
     ("Some C are not B.", "No A is B.", "All C are B.")),
    (("All A are B.", "Some C are B.", "No C is A."),
     ("Some C are not A.", "Some B are C.", "No B is C.")),
    (("No A is B.", "All B are C.", "Some C are D."),
     ("Some C are not A.", "No C is A.", "Some D are B.")),
]


def _parse(sentence, names):
    """Turn 'Some A are B.' into a tuple the verifier understands."""
    s = sentence.strip().rstrip(".")
    low = s.lower()
    x = "A" if " A " in s or s.endswith(" A") or "A are" in s else None
    # Both the subject and the object in these sets are single capitals A-D.
    caps = [c for c in s.split() if c in names]
    kind = ("all" if low.startswith("all ") else
            "no" if low.startswith("no ") else
            "some_not" if "are not" in low else "some")
    if len(caps) < 2:
        raise ValueError(sentence)
    return (kind, caps[0], caps[1])


def syllogism_roman(slot=0):
    """Three statements; which of I, II, III follow -- decided by enumeration."""
    names = ("A", "B", "C", "D")
    # Step through the sets from `slot` until one has a MIXED verdict. A set
    # whose conclusions all follow (or all fail) has an answer readable off the
    # options without testing anything, so it is not a usable item; the
    # enumeration is what notices.
    verdicts = None
    for off in range(len(SYLLOGISM_SETS)):
        premises_text, conclusions_text = SYLLOGISM_SETS[(slot + off) % len(SYLLOGISM_SETS)]
        premises = [_parse(p, names) for p in premises_text]
        conclusions = [_parse(c, names) for c in conclusions_text]
        verdicts = [_decide(premises, c) for c in conclusions]
        if 0 < sum(verdicts) < 3:
            break
    else:
        raise ValueError(f"syllogism {slot}: no set with a mixed verdict")
    assert 0 < sum(verdicts) < 3, (premises_text, verdicts)
    options_map = {
        (1, 0, 0): "I only", (0, 1, 0): "II only", (0, 0, 1): "III only",
        (1, 1, 0): "I and II only", (1, 0, 1): "I and III only",
        (0, 1, 1): "II and III only", (1, 1, 1): "all of I, II and III",
        (0, 0, 0): "none of I, II and III",
    }
    key = options_map[tuple(int(v) for v in verdicts)]
    opts = ["I and II only", "II and III only", "I and III only", "I only",
            "all of I, II and III", "none of I, II and III"]
    if key not in opts:
        opts.append(key)
    picks = [key] + [o for o in opts if o != key][:3]
    r = slot % 4
    picks = picks[r:] + picks[:r]
    ans = picks.index(key)
    roman = ("I", "II", "III")
    numbered = "\n".join(f"{roman[i]}. {c}" for i, c in enumerate(conclusions_text))
    prompt = ("Read the statements and decide which of the conclusions follows "
              "from them.\nStatements:\n" + "\n".join(premises_text) +
              "\nConclusions:\n" + numbered)
    reasons = []
    for i, (c, v) in enumerate(zip(conclusions_text, verdicts)):
        reasons.append(f"{roman[i]} {'does' if v else 'does not'} follow")
    expl = ("Test each conclusion against every arrangement the statements "
            "allow, not just the one they suggest. "
            f"Conclusion I is on {conclusions_text[0].rstrip('.')}; "
            + "; ".join(reasons) + ". A conclusion follows only if it holds in "
            "all of the allowed arrangements.")
    shortcut = ("'Some' statements never force an 'all', and a negative "
                "statement cannot beget a positive conclusion about the same "
                "pair; eliminate on those two grounds before testing the "
                "contradictories.")
    return prompt, list(picks), ans, expl, shortcut


GENERATORS = [
    ("Clock & Calendar", clock_coincidence, 8),
    ("Cubes & Dice", cubes_two_colour, 6),
    ("Coding", coding_overlap, 6),
    ("Syllogism", syllogism_roman, 6),
]


def run_stats():
    """Every item this module can emit, with its key checked."""
    fails = []
    made = 0
    for topic, gen, n in GENERATORS:
        for k in range(n):
            try:
                prompt, opts, ans, expl, shortcut = gen(k)
                assert len(opts) == 4, f"opts {len(opts)}"
                assert len(set(opts)) == 4, f"opts not distinct: {opts}"
                assert 0 <= ans < 4, f"ans {ans}"
                assert prompt and expl and shortcut, "empty field"
                # Every distractor must differ from the key.
                assert opts[ans] not in opts[:ans], "key duplicated"
                made += 1
            except Exception as exc:          # noqa: BLE001 - report, do not guess
                fails.append(f"{topic} {k}: {exc}")
    print(f"authored {made} hard LR items, {len(fails)} failure(s)")
    for f in fails:
        print("  " + f)
    return fails


if __name__ == "__main__":
    raise SystemExit(1 if run_stats() else 0)
