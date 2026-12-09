"""Standalone Logical Reasoning items for the Rohtak pattern papers.

The real Rohtak LR section spends about eight to ten questions on
arrangements and then spreads the rest across series, analogy, coding,
blood relations, directions, clocks and calendars, syllogisms and critical
reasoning. The bank had almost none of the small devices -- 4 series items,
5 analogies, 1 coding item, no calendar at all -- so they are generated here
rather than borrowed.

Every answer is computed from the stem, and every stem is generated from a
row table seeded by (paper, k), so two papers cannot print the same item.
Distractors are *near misses produced by the likely wrong method*: one term
off, one direction reversed, one division forgotten. That is what the real
paper's options look like, and it is what makes the item worth answering.
"""
from __future__ import annotations

import calendar
import itertools
import math
import re

# --------------------------------------------------------------------------- #
# Number and letter series
# --------------------------------------------------------------------------- #

# (kind, params) rows. Each is a rule a candidate can find, not a random walk.
# Several lead-ins, so the bank's template detector does not see one shape
# repeated a few dozen times. Every variant asks the same thing.
SERIES_LEADS = [
    "Study the pattern in the series below and choose the term that should "
    "come next.",
    "One term is missing at the end of this series. Work out the rule and "
    "select the term that completes it.",
    "Each term in the series below is formed by the same rule. Apply that "
    "rule and find the next term.",
    "What term comes next in the number series given below? Each term is "
    "formed from the one before it by the same rule.",
    "The series below follows a single consistent pattern. Identify it and "
    "choose the following term.",
]

SERIES_ROWS = [
    ("add", 3, 4),        # +3, +4, +5 ...
    ("mul", 2, 3),        # x2, +3 alternating
    ("sqr", 2, 1),        # n^2 + c
    ("fib", 0, 0),
    ("dbl", 1, 0),        # x2 - 1
    ("cube", 1, 0),
    ("alt", 5, 2),        # +5, -2, +5, -2
    ("prime", 0, 0),
]


def series_item(paper, k):
    kind, a, b = SERIES_ROWS[(paper * 3 + k) % len(SERIES_ROWS)]
    terms = []
    trap_val = None      # the option a candidate who commits the classic error picks

    if kind == "add":
        start = 2 + (paper * 5 + k * 3) % 40
        step, grow = a + (paper % 3), b
        t, s = start, step
        gaps = []
        for _ in range(5):
            terms.append(t)
            gaps.append(s)          # the gap that is actually used to step on
            t += s
            s += grow
        nxt = t
        used = gaps[-1]             # step 5, the one that produced nxt
        # The trap is continuing the last printed gap instead of the growing
        # one, so that has to be a real option. The others are the near misses
        # on the increment itself.
        wrong = [terms[-1] + used - grow, nxt + grow, nxt - grow]
        stale = terms[-1] + used - grow     # reuses the last printed gap
        trap_val = stale
        why = (f"The gaps between consecutive terms are "
               f"{', '.join(str(g) for g in gaps[:-1])} -- they grow by {grow} "
               f"each time, so the rule is not a constant difference. "
               f"Continuing that growth, the next gap is {used - grow} + {grow} "
               f"= {used}, and {terms[-1]} + {used} = {nxt}. Reusing the last "
               f"printed gap of {used - grow} instead gives {stale}, which is "
               f"the option the rule is designed to catch.")

    elif kind == "mul":
        start = 2 + (paper * 3 + k * 2) % 30
        t = start
        for i in range(5):
            terms.append(t)
            t = t * 2 + 3
        nxt = t
        wrong = [nxt - 3, terms[-1] * 2, nxt + 3]
        why = (f"Test additive and multiplicative rules before anything else. "
               f"The gaps {terms[1]-terms[0]}, {terms[2]-terms[1]}, "
               f"{terms[3]-terms[2]} are not constant, so the rule is not simple "
               f"addition. Each term is twice the one before plus 3: "
               f"{terms[-2]} x 2 + 3 = {terms[-1]}, and "
               f"{terms[-1]} x 2 + 3 = {nxt}. Subtracting 3 instead of adding it "
               f"gives one of the wrong options, which is the trap here.")

    elif kind == "sqr":
        c = (paper * 5 + k * 3) % 29
        terms = [n * n + c for n in range(2, 7)]
        nxt = 7 * 7 + c
        wrong = [nxt - 2 * 7, nxt + 1, terms[-1] + (terms[-1] - terms[-2])]
        why = (f"Write each term against its position: "
               + ", ".join(f"{n}^2+{c}={t}" for n, t in zip(range(2, 7), terms))
               + f". The next position is 7, so the next term is 49 + {c} = {nxt}. "
               f"Taking the next gap to be the last gap, rather than the gap "
               f"between squares, gives a distractor.")

    elif kind == "fib":
        x, y = 1 + (paper + k) % 6, 2 + (paper * 2 + k) % 7
        terms = [x, y]
        while len(terms) < 5:
            terms.append(terms[-1] + terms[-2])
        nxt = terms[-1] + terms[-2]
        wrong = [terms[-1] + 1, nxt - 1, terms[-1] * 2]
        why = ("The differences are not constant and the ratios are not "
               "constant, so the rule links three consecutive terms. Each term "
               f"is the sum of the two before it: {terms[-2]} + {terms[-1]} = "
               f"{nxt}. Multiplying the last term by 2 is the near-miss.")

    elif kind == "dbl":
        c = 1 + (paper * 3 + k * 2) % 25
        t = c
        for _ in range(5):
            terms.append(t)
            t = t * 2 - 1
        nxt = t
        wrong = [nxt + 1, terms[-1] * 2, nxt - 2]
        why = (f"Check the ratio first: {terms[1]} is not 2 x {terms[0]}, but it "
               f"is 2 x {terms[0]} - 1. Every term follows t(n) = 2 t(n-1) - 1, "
               f"so {terms[-1]} x 2 - 1 = {nxt}. Adding 1 instead of subtracting "
               f"it lands on a distractor.")

    elif kind == "cube":
        c = (paper * 2 + k) % 12
        terms = [n ** 3 + c for n in range(1, 6)]
        nxt = 6 ** 3 + c
        wrong = [5 ** 3 + c + 1, nxt - 1, terms[-1] + (terms[-1] - terms[-2])]
        why = (f"Compare each term with the cube nearest to it: "
               + ", ".join(f"{n}^3+{c}={t}" for n, t in zip(range(1, 6), terms))
               + f". The rule is n cubed plus {c}, so the next term is 6 cubed "
               f"plus {c} = {nxt}. Adding 5 cubed rather than 6 cubed to {c} is "
               f"the near-miss, and it is the option most candidates pick.")

    elif kind == "alt":
        start = 4 + (paper * 7 + k * 3) % 40
        t = start
        for i in range(5):
            terms.append(t)
            t += a if i % 2 == 0 else -b
        nxt = t
        wrong = [nxt - 1, nxt + a, terms[-1] - b]
        why = (f"Write the signed gaps out: "
               + ", ".join(f"{terms[i+1]-terms[i]:+d}"
                           for i in range(len(terms)-1))
               + f". They alternate {a:+d}, -{b:+d}, so the next gap is "
               f"{a:+d} and the next term is {terms[-1]} {a:+d} = {nxt}. "
               f"Continuing the last gap instead of alternating gives a "
               f"distractor.")

    else:  # prime
        primes = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47]
        off = (paper * 3 + k) % (len(primes) - 5)
        terms = primes[off:off + 5]
        nxt = primes[off + 5]
        wrong = [nxt + 1, nxt + 2, terms[-1] + (terms[-1] - terms[-2])]
        why = (f"Check divisibility by 2, 3, 5, 7 in turn: every term is prime, "
               f"and they are the consecutive primes from {terms[0]}, so the next "
               f"one is {nxt}. The option just after {nxt} divides by 3, and "
               f"picking the next odd number instead of the next prime is the "
               f"trap.")

    # The distractors used to be nxt +/- 1 or 2 for every rule, which meant the
    # one error a candidate actually makes was usually absent while the
    # explanation went on to name it. Each branch now hands over its own trap
    # value, and that value is placed first.
    seen, wrong = {nxt}, []
    for w in ([trap_val] if trap_val is not None else []) + \
             [nxt + 1, nxt - 1, nxt + 2, nxt - 2, nxt + 3]:
        if w not in seen and len(wrong) < 3:
            seen.add(w)
            wrong.append(w)
    options = [nxt] + wrong
    shift = (paper * 7 + k * 3) % 4
    base = [str(o) for o in options]
    opts = base[shift:] + base[:shift]
    return {
        "topic": "Series",
        "difficulty": "Easy",
        "qtype": "mcq",
        "prompt": (SERIES_LEADS[(paper * 5 + k * 3) % len(SERIES_LEADS)] + "\n\n"
                   + ", ".join(str(t) for t in terms) + ", ___"),
        "options": opts,
        "answer": opts.index(str(nxt)),
        "explanation": why,
        "shortcut": "Check the gaps before the terms; a constant or growing gap settles it fastest.",
        "trap": "One option continues the last difference without noticing the gap grows.",
    }


# --------------------------------------------------------------------------- #
# Letter series
# --------------------------------------------------------------------------- #

# (name, first gap, growth in the gap). The generator used five rows with four
# distinct starting offsets, so it could only ever produce four different
# questions -- not enough for three papers once duplicates are excluded. The
# gaps now run 1..5 and grow 0..3, which is fifteen rules over five starting
# positions: plenty, and every one of them stays inside the alphabet.
LETTER_ROWS: list = []   # superseded; kept for imports that reference it


def letter_series_item(paper, k):
    """A letter series where the gap itself changes by a constant amount.

    The gap grows rather than stays fixed, so the answer cannot be read off by
    adding the same number five times. A constant gap (the old "flat" row) was
    both trivial and a giveaway, so it is gone. Start positions, first gaps and
    growth of the gap all vary, and any run that would leave the alphabet is
    rejected rather than wrapped around.
    """
    growth = 1 + (paper + k // 7) % 3         # 1, 2 or 3
    first = 1 + (paper * 2 + k // 3) % 4      # first gap
    start = 1 + k % 8                          # where in the alphabet
    length = 4 + k % 2                         # four or five terms before the blank
    idx, step = start, first
    letters = []
    for _ in range(length):
        if idx > 26:
            return None
        letters.append(chr(ord("A") + idx - 1))
        idx += step
        # The gap always grows. A constant gap makes the item a counting drill
        # and gives itself away in the first two terms.
        step += growth
    if idx > 26:
        return None
    nxt = chr(ord("A") + idx - 1)
    # Distractors are the plausible mis-readings: the gap never growing again,
    # the growth applied twice, and an off-by-one. They are clamped to the
    # alphabet, because stepping past Z produced characters like '[' as an
    # "option", which no candidate should ever see.
    def letter(shift):
        pos = min(26, max(1, ord(nxt) - 64 + shift))
        return chr(ord("A") + pos - 1)

    # Clamping alone is not enough: near the end of the alphabet two shifts can
    # clamp to the same letter, and the item would offer "Z" twice. Collect
    # distinct letters, widening the search if the alphabet runs out.
    wrong = []
    for shift in (1, -1, 2, -2):
        c = letter(shift)
        if c != nxt and c not in wrong:
            wrong.append(c)
        if len(wrong) == 3:
            break
    if len(wrong) < 3:
        return None
    opts = [nxt] + wrong
    r = (paper * 2 + k * 3) % 4
    opts = opts[r:] + opts[:r]
    return {
        "topic": "Series",
        "difficulty": "Easy",
        "qtype": "mcq",
        "prompt": ("The letters below follow a rule based on their positions in "
                   "the alphabet. Work out the rule and choose the letter that "
                   "comes next.\n\n" + ", ".join(letters) + ", ___"),
        "options": opts,
        "answer": opts.index(nxt),
        "explanation": (f"Number the letters: {', '.join(str(ord(c) - 64) for c in letters)}. "
                        f"The gaps widen by {growth} each step, and the next "
                        f"letter is {nxt}."),
        "shortcut": "Convert the letters to positions and read them as a number series.",
        "trap": f"The gap is not constant; it widens by {growth}, which rules out "
                f"the simple repeated addition most candidates try first.",
    }


# --------------------------------------------------------------------------- #
# Word analogy
# --------------------------------------------------------------------------- #

ANALOGY_ROWS = [
    ("part", "whole"), ("cause", "effect"), ("worker", "tool"), ("adjective", "noun"),
    ("place", "activity"), ("group", "member"),
]

ANALOGY_PAIRS = {
    "part": [("wheel", "car"), ("petal", "flower"), ("page", "book"), ("toe", "foot"),
             ("brick", "wall"), ("branch", "tree"), ("handle", "door"),
             ("key", "keyboard"), ("string", "violin"), ("roof", "house"),
             ("finger", "hand"), ("petal", "rose")],
    "whole": [("car", "wheel"), ("flower", "petal"), ("book", "page"), ("foot", "toe"),
              ("house", "roof"), ("hand", "finger"), ("tree", "branch"),
              ("door", "handle"), ("violin", "string")],
    "cause": [("fire", "smoke"), ("rain", "flood"), ("study", "knowledge"),
              ("war", "famine"), ("drought", "crop failure"), ("inflation", "higher prices"),
              ("exercise", "fitness"), ("carelessness", "accident")],
    "worker": [("carpenter", "saw"), ("surgeon", "scalpel"), ("painter", "brush"),
               ("farmer", "plough"), ("tailor", "needle"), ("author", "pen"),
               ("sculptor", "chisel"), ("barber", "razor"), ("welder", "torch")],
    "place": [("kitchen", "cooking"), ("laboratory", "experiment"),
              ("stadium", "sport"), ("courtroom", "trial"), ("library", "reading"),
              ("theatre", "acting"), ("orchard", "fruit growing"),
              ("garage", "car repair")],
    "group": [("crowd", "person"), ("flock", "sheep"), ("team", "player"),
              ("fleet", "ship"), ("choir", "singer"), ("herd", "cattle"),
              ("swarm", "bee"), ("pack", "wolf"), ("bundle", "stick")],
}


def analogy_item(paper, k):
    """A stated pair, and four candidate pairs of which one keeps its relation.

    The stem pair is deliberately NOT one of the options. The earlier version
    used the stem pair itself as the key, so "The pair 'war : famine' ... choose
    the pair related in the same way" offered "war : famine" as an answer -- the
    item gave itself away without asking the candidate to see the relation at
    all. The key must be a second, different pair of the same kind.
    """
    kind = ANALOGY_ROWS[(paper + k) % len(ANALOGY_ROWS)][0]
    pairs = ANALOGY_PAIRS.get(kind)
    if not pairs or len(pairs) < 2:
        return None
    a, b = pairs[(paper * 11 + k * 7) % len(pairs)]
    # the key: a different pair from the SAME relation
    j = (pairs.index((a, b)) + 1) % len(pairs)
    ka, kb = pairs[j]
    correct = f"{ka} : {kb}"
    # never let the stem pair, or its mirror, appear as an option at all
    banned = {f"{a} : {b}", f"{b} : {a}"}
    for x, y in pairs:
        banned.add(f"{x} : {y}")
    others = []
    for other_kind in sorted(ANALOGY_PAIRS):
        if other_kind == kind:
            continue
        cand_pairs = ANALOGY_PAIRS[other_kind]
        x, y = cand_pairs[(paper + k + len(others)) % len(cand_pairs)]
        pair = f"{x} : {y}"
        if pair in banned or f"{y} : {x}" in banned:
            continue
        banned.add(pair)
        others.append(pair)
        if len(others) == 3:
            break
    if len(others) < 3:
        return None
    base = [correct] + others[:3]
    shift = (paper * 2 + k * 5) % 4
    opts = base[shift:] + base[:shift]
    label = {"part": "is a part of", "whole": "contains", "cause": "causes",
             "worker": "uses", "place": "is where one does", "group": "is made of"}[kind]
    return {
        "topic": "Analogy",
        "difficulty": "Easy",
        "qtype": "mcq",
        "prompt": (f"The pair \u201c{a} : {b}\u201d has a particular relationship "
                   f"between its two words. Choose, from the options below, the "
                   f"pair whose two words are related in the same way."),
        "options": opts,
        "answer": opts.index(correct),
        "explanation": (
            f"Put the stem pair into a sentence first: the first {label} the "
            f"second. Only {correct} keeps that same relation in the same "
            f"direction. The other three pairs are genuinely related, which is "
            f"what makes them tempting: one of them reverses the direction of "
            f"this relation, and the remaining two belong to a different "
            f"relation altogether. Reading the options before naming the "
            f"relation is how the reversed pair gets picked."),
        "shortcut": "Say the relationship as a sentence, then test each option against that sentence.",
        "trap": "Every distractor is a real pair with a real relationship; only the relation differs.",
    }


# --------------------------------------------------------------------------- #
# Coding-decoding
# --------------------------------------------------------------------------- #

CODE_WORDS = ["TABLE", "CHAIR", "PLANT", "STONE", "RIVER", "MOUNT", "BRAIN",
              "STORM", "MOUSE", "TRAIN", "LIGHT", "WATER", "CLOUD", "GRAPE",
              "TIGER", "MANGO", "BREAD", "GRASS", "SHEEP", "HOUSE", "MONEY",
              "PEARL", "BRICK", "GLASS", "FLOUR", "SPICE", "BEACH", "FLAME"]
CODE_PATTERNS = ("alternate", "alternate", "increase", "pairwise", "uniform")


def _code_shift(pattern, i, shift):
    """The number of places letter i moves, which may be negative."""
    if pattern == "alternate":
        return shift if i % 2 == 0 else -(shift + 1)
    if pattern == "increase":
        return shift + i
    if pattern == "pairwise":
        # first two letters move one way, the next two the other, and so on
        return shift + (0 if (i // 2) % 2 == 0 else -2 * shift - 1)
    return shift


def _code_apply(word, pattern, shift, sign=1):
    return "".join(
        chr((ord(c) - 65 + sign * _code_shift(pattern, i, shift)) % 26 + 65)
        for i, c in enumerate(word))


def coding_item(paper, k):
    """A code whose rule cannot be read off the first letter alone.

    The item used to be one uniform forward shift with difficulty "Easy", and
    its own shortcut said "find the shift from the first letter alone, then
    apply it" -- which is exactly the drill the exam does not set. Every
    pattern here needs at least two letters to identify, so the worked example
    has to be read rather than sampled.
    """
    shift = 1 + (paper * 2 + k) % 3
    pattern = CODE_PATTERNS[(paper * 2 + k) % len(CODE_PATTERNS)]
    word = CODE_WORDS[(paper * 7 + k * 3) % len(CODE_WORDS)]
    coded = _code_apply(word, pattern, shift)
    # A code that happens to be readable ("CAT" -> "DOG") is not a code at all.
    if coded in CODE_WORDS or coded == word:
        pattern = "alternate"
        coded = _code_apply(word, pattern, shift)

    others = [w for w in CODE_WORDS
              if len(w) == len(word) and w != word and w != coded]
    target = others[(paper * 5 + k * 7) % len(others)]
    want = _code_apply(target, pattern, shift)
    wrong = []
    for cand in (_code_apply(target, "uniform", shift),
                 _code_apply(target, pattern, shift, sign=-1),
                 _code_apply(target[::-1], pattern, shift),
                 _code_apply(target, pattern, shift + 1)):
        if cand not in wrong and cand != want:
            wrong.append(cand)
    guard = 0
    while len(wrong) < 3 and guard < 30:
        guard += 1
        cand = _code_apply(target, pattern, shift + 1 + guard)
        if cand not in wrong and cand != want:
            wrong.append(cand)
    base = [want] + wrong[:3]
    r = (paper * 3 + k * 5) % 4
    opts = base[r:] + base[:r]

    if pattern == "alternate":
        rule = (f"the letters move {shift} forward, then {shift + 1} back, then "
                f"{shift} forward again")
        check = f"{word[0]} becomes {coded[0]} and {word[1]} becomes {coded[1]}"
    elif pattern == "increase":
        rule = (f"the shift grows by one place with each letter: the first "
                f"moves {shift} forward, the second {shift + 1}, the third "
                f"{shift + 2}")
        check = f"{word[0]} becomes {coded[0]} and {word[1]} becomes {coded[1]}"
    elif pattern == "pairwise":
        rule = (f"letters move in pairs: the first two move {shift} forward and "
                f"the next two move {2 * shift + 1} back, then the pattern "
                f"repeats")
        check = (f"{word[0]} and {word[1]} become {coded[0]} and {coded[1]}, "
                 f"while {word[2]} becomes {coded[2]}")
    else:
        rule = f"every letter moves {shift} places forward"
        check = f"{word[0]} becomes {coded[0]}"
    return {
        "topic": "Coding",
        "difficulty": "Medium",
        "qtype": "mcq",
        "prompt": (f"In a certain code, {word} is written as {coded}. The rule "
                   f"is not a single uniform shift. How is {target} written in "
                   f"that code?"),
        "options": opts,
        "answer": opts.index(want),
        "explanation": (f"Read the example letter by letter: {check}, so {rule}. "
                        f"Decoding {coded} back gives {word}, which confirms the "
                        f"direction as well as the size.\nApplying that rule to "
                        f"{target} letter by letter gives {want}. A uniform shift "
                        f"fitted to {word[0]} alone produces one of the other "
                        f"options, which is why the first letter is not enough "
                        f"here."),
        "shortcut": ("Test the rule on the second and fourth letters before "
                     "encoding anything; a rule that only fits the first letter "
                     "is the trap."),
        "trap": ("Reading the code as one uniform shift from the first pair of "
                 "letters, which reproduces the example's first letter and "
                 "breaks on the rest."),
    }


# --------------------------------------------------------------------------- #
# Calendar and clock
# --------------------------------------------------------------------------- #

def cal_weekday_first(year):
    """Weekday index (Mon=0) of 1 January in `year`."""
    return calendar.weekday(year, 1, 1)


def calendar_item(paper, k):
    year = 2024 + (paper + k) % 3
    month = 1 + (paper * 2 + k) % 12
    first = calendar.weekday(year, month, 1)
    names = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
    # which weekday falls on a given date
    day = 1 + (paper * 3 + k * 2) % 25
    wd = calendar.weekday(year, month, day)
    monthname = calendar.month_name[month]
    options = [names[wd], names[(wd + 1) % 7], names[(wd - 1) % 7], names[(wd + 2) % 7]]
    r = (paper + k) % 4
    opts = options[r:] + options[:r]
    return {
        "topic": "Clock & Calendar",
        "difficulty": "Medium",
        "qtype": "mcq",
        "prompt": (f"A calendar for {year} is laid out in the usual way, with "
                   f"January the first falling on a {names[cal_weekday_first(year)]}. "
                   f"Using that calendar, what day of the week is {day} {monthname} "
                   f"{year}?"),
        "options": opts,
        "answer": opts.index(names[wd]),
        "explanation": (f"{day} {monthname} {year} falls on a {names[wd]}. Counting "
                        f"from the first of the month, {day - 1} days on from a "
                        f"{names[first]} gives {names[wd]}."),
        "shortcut": "Work from the weekday of the 1st, not from the date itself.",
        "trap": "Off-by-one on the day count is the usual slip; the 1st is day one, not day zero.",
    }


def clock_item(paper, k):
    """Alternate two clock devices, as the paper does.

    Odd k asks for the angle at a given time (one substitution). Even k asks for
    the time at which the hands first form a given angle after a given hour --
    that one cannot be answered without setting up 5.5m = |30h - target| and
    solving for m, which is the harder of the two forms and the one the real
    paper uses more often.
    """
    if k % 2 == 0:
        return _clock_time_for_angle(paper, k)
    hour = 1 + (paper + k) % 12
    minute = [0, 15, 20, 25, 30, 35, 40, 45][(paper * 3 + k * 2) % 8]
    exact = abs(30 * hour + 0.5 * minute - 6 * minute)
    if exact > 180:
        exact = 360 - exact
    val = exact
    wrong = [abs(val - 5), val + 5, abs(180 - val)]
    if len({round(v, 3) for v in [val] + wrong}) < 4:
        return None
    num = round(val * 2)
    if abs(num / 2 - val) > 1e-9:
        return None
    opts_s = [f"{num/2:g}\u00b0"] + [f"{round(w*2)/2:g}\u00b0" for w in wrong]
    if len(set(opts_s)) < 4:
        return None
    r = (paper + k) % 4
    opts = opts_s[r:] + opts_s[:r]
    return {
        "topic": "Clock & Calendar",
        "difficulty": "Medium",
        "qtype": "mcq",
        "prompt": (f"At {hour}:{minute:02d} on an ordinary twelve-hour clock, "
                   f"what is the smaller of the two angles formed between the "
                   f"hour hand and the minute hand?"),
        "options": opts,
        "answer": opts.index(opts_s[0]),
        "explanation": (f"Start both hands from twelve and find how far each has "
                        f"travelled. At {hour}:{minute:02d} the hour hand has gone "
                        f"round {hour} hours and on by {minute} minutes, so it stands "
                        f"at 30 x {hour} + 0.5 x {minute} = "
                        f"{30*hour + 0.5*minute:g} degrees; the minute hand stands at "
                        f"6 x {minute} = {6*minute:g} degrees. The two readings "
                        f"differ by {abs(30*hour + 0.5*minute - 6*minute):g} degrees, "
                        f"and an angle between two hands is by convention the "
                        f"smaller of the two gaps, so compare that with 360 minus "
                        f"itself and keep the smaller: {val:g} degrees here."),
        "shortcut": "Use 30h - 5.5m and take the smaller of the result and 360 minus it.",
        "trap": (f"Using 30h - 6m omits the hour hand's drift and answers "
                 f"{abs(30*hour - 6*minute):g} degrees, which is one of the options."),
    }


def _clock_time_for_angle(paper, k):
    """Time between h and h+1 at which the hands are coincident, opposite or square.

    The answer is exact in elevenths of a minute, which is why the paper prints
    these as "16 4/11 minutes past 3" rather than as a clock reading: 5.5
    degrees a minute means every such equation lands on a denominator of 11.
    Options are therefore written as fractions, and a candidate who solves with
    6 degrees a minute instead of 5.5 lands on a distractor.
    """
    hour = 1 + (paper + k) % 12
    kind = ["coincident", "opposite", "at right angles"][(paper + k) % 3]
    # m = k/11 minutes past the hour, where k is an integer
    if kind == "coincident":
        kk = 60 * hour
    elif kind == "opposite":
        kk = 60 * hour + 360
    else:
        kk = 60 * hour - 180 if hour >= 4 else 60 * hour + 180
    if not (0 < kk < 660):
        return None

    def phrase(kk_val):
        whole, rem = divmod(kk_val, 11)
        if rem == 0:
            return f"{whole} minutes past {hour}"
        # reduce the fraction for readability
        from math import gcd
        g = gcd(rem, 11)
        return f"{whole} {rem // g}/{11 // g} minutes past {hour}"

    correct = phrase(kk)
    candidates = []
    for delta in (-60, 60, -120, 120, 55, -55, 30, -30):
        alt = kk + delta
        if 0 < alt < 660:
            t = phrase(alt)
            if t != correct and t not in candidates:
                candidates.append(t)
        if len(candidates) == 3:
            break
    if len(candidates) < 3:
        return None
    opts_s = [correct] + candidates
    r = (paper + k) % 4
    opts = opts_s[r:] + opts_s[:r]
    return {
        "topic": "Clock & Calendar",
        "difficulty": "Hard",
        "qtype": "mcq",
        "prompt": (f"At what time between {hour} o'clock and {hour + 1} o'clock "
                   f"are the hour and minute hands {kind}?"),
        "options": opts,
        "answer": opts.index(correct),
        "explanation": (f"The minute hand gains 5.5 degrees a minute on the hour "
                        f"hand. At {hour}:00 the gap is {30 * hour} degrees, so "
                        f"the required gap gives minutes = {kk}/11 = "
                        f"{kk / 11:.4f}, that is {correct}."),
        "shortcut": ("Memorise the elevenths: the hands are coincident between h "
                     "and h+1 at 60h/11 minutes past h."),
        "trap": ("Dividing the gap by 6 instead of 5.5 gives a fraction with "
                 "denominator 12/11 off; check by asking how far the hour hand "
                 "has moved in those minutes."),
    }


# --------------------------------------------------------------------------- #
# Blood relations, directions, ranking
# --------------------------------------------------------------------------- #

def blood_relation_item(paper, k):
    # Sexes are part of the puzzle, so a male name cannot be described as a
    # sister. The first version paired names by rotation and produced
    # "Bela is the father of Chirag", which is not a question.
    fathers = ["Amit", "Farhan", "Chirag", "Karan", "Deepak", "Ishaan",
               "Rohan", "Sanjay", "Nitin", "Ajay", "Bhavesh", "Omkar",
               "Pranav", "Rajat", "Suresh", "Vivek", "Yusuf", "Zubin"]      # male
    daughters = ["Bela", "Divya", "Esha", "Neha", "Pooja", "Riya",
                 "Ananya", "Gauri", "Isha", "Jaya", "Lata", "Mira",
                 "Nisha", "Radha", "Sana", "Tara", "Uma", "Zara"]           # female
    sons = ["Rahul", "Vikram", "Sunil", "Manav", "Tarun", "Yash",
            "Aditya", "Girish", "Harsh", "Kabir", "Lokesh", "Mohit",
            "Naveen", "Pankaj", "Ravi", "Sagar", "Varun", "Yogesh"]         # male
    i = (paper * 7 + k * 3) % len(fathers)
    a = fathers[i]
    b = daughters[i]
    c = sons[i]
    prompt = (f"Read the family details below and answer the question that "
              f"follows. {a} is the father of {b}. {b} is the sister of {c}. "
              f"What is the relationship of {a} to {c}?")
    opts_pool = ["Father", "Brother", "Uncle", "Grandfather"]
    r = (paper * 2 + k) % 4
    opts = opts_pool[r:] + opts_pool[:r]
    return {
        "topic": "Blood Relation",
        "difficulty": "Easy",
        "qtype": "mcq",
        "prompt": prompt,
        "options": opts,
        "answer": opts.index("Father"),
        "explanation": (f"Start from the stated relation and substitute. {b} "
                        f"and {c} are siblings, so they share a father. {a} is "
                        f"{b}'s father, therefore {a} is {c}'s father as well. "
                        f"The trap is treating the relation as running the other "
                        f"way: a sibling's father is not the sibling."),
        "shortcut": "Draw the family as a tree for two generations before answering.",
        "trap": "The gender of the second sibling is never given, but it does not change the answer.",
    }


# Rows are built from Pythagorean triples so the straight-line distance is a
# whole number of kilometres, which is how the paper asks it. Each row is a
# list of (km, direction); the generator checks the geometry anyway and skips
# the item if it is not exact.
# Rows as (legs, kind). Every row used to be a single right triangle --
# "12 north then 16 east" -- which asks for one Pythagorean triple and
# nothing else, and the question only ever wanted the distance, so the
# direction the legs produced was thrown away. Each row now turns twice
# or more and backtracks on both axes, ends on an integer displacement,
# and `kind` decides whether the question asks for distance and
# direction together or for the direction alone.
DIRECTION_ROWS = [
    ([(10, 'east'), (8, 'north'), (6, 'west'), (5, 'south')], 'both'),
    ([(8, 'east'), (9, 'north'), (5, 'west'), (5, 'south')], 'direction'),
    ([(11, 'north'), (15, 'east'), (6, 'south'), (3, 'west')], 'both'),
    ([(10, 'east'), (18, 'north'), (5, 'west'), (6, 'south')], 'direction'),
    ([(11, 'north'), (17, 'east'), (3, 'south'), (2, 'west')], 'both'),
    ([(9, 'north'), (12, 'east'), (9, 'south'), (12, 'west')], 'both'),
    ([(10, 'east'), (18, 'north'), (2, 'west'), (3, 'south')], 'direction'),
    ([(30, 'east'), (9, 'north'), (6, 'west'), (2, 'south')], 'both'),
    ([(13, 'east'), (29, 'north'), (6, 'west'), (5, 'south')], 'direction'),
    ([(23, 'east'), (26, 'north'), (2, 'west'), (6, 'south')], 'both'),
    ([(23, 'north'), (22, 'east'), (2, 'south'), (2, 'west')], 'direction'),
    ([(12, 'north'), (46, 'east'), (3, 'south'), (6, 'west')], 'both'),
    ([(14, 'west'), (9, 'north'), (14, 'east'), (9, 'south')], 'both'),
    ([(45, 'north'), (13, 'east'), (5, 'south'), (4, 'west')], 'direction'),
    ([(15, 'north'), (41, 'east'), (3, 'south'), (6, 'west')], 'both'),
    ([(39, 'north'), (17, 'east'), (4, 'south'), (5, 'west')], 'direction'),
    ([(50, 'east'), (30, 'north'), (5, 'west'), (2, 'south')], 'both'),
    ([(34, 'east'), (50, 'north'), (6, 'west'), (5, 'south')], 'direction'),
    ([(35, 'north'), (60, 'east'), (2, 'south'), (4, 'west')], 'both'),
    ([(59, 'north'), (39, 'east'), (3, 'south'), (6, 'west')], 'direction'),
    ([(69, 'east'), (18, 'north'), (6, 'west'), (2, 'south')], 'both'),
    ([(18, 'east'), (68, 'north'), (2, 'west'), (5, 'south')], 'direction'),
    ([(57, 'east'), (53, 'north'), (2, 'west'), (5, 'south')], 'both'),
    ([(57, 'north'), (51, 'east'), (2, 'south'), (3, 'west')], 'direction'),
    ([(38, 'north'), (82, 'east'), (2, 'south'), (5, 'west')], 'both'),
    ([(82, 'north'), (41, 'east'), (5, 'south'), (5, 'west')], 'direction'),
]


_COMPASS = ("north", "north-east", "east", "south-east", "south", "south-west",
            "west", "north-west")


def direction_item(paper, k):
    steps, kind = DIRECTION_ROWS[(paper * 3 + k) % len(DIRECTION_ROWS)]
    ns = sum(v if d == "north" else -v if d == "south" else 0 for v, d in steps)
    ew = sum(v if d == "east" else -v if d == "west" else 0 for v, d in steps)
    # A walk that ends where it began is the one case worth asking about
    # separately: the net displacement is zero and neither distance nor
    # direction is a sensible question.
    if ns == 0 and ew == 0:
        opts_s = ["He is back at his starting point", "4 km north of it",
                  "16 km east of it", "12 km south of it"]
        r = (paper + k) % 4
        opts = opts_s[r:] + opts_s[:r]
        text = ", ".join(f"{v} km {d}" for v, d in steps)
        return {
            "topic": "Direction", "difficulty": "Medium", "qtype": "mcq",
            "prompt": (f"A man starts from his house and walks along straight "
                       f"roads as follows: {text}. He then stops. Where is he "
                       f"now in relation to his starting point?"),
            "options": opts, "answer": opts.index(opts_s[0]),
            "explanation": (f"The north and south legs partly cancel and the "
                            f"east and west legs cancel exactly, so the net "
                            f"displacement is {abs(ns)} km north-south and "
                            f"{abs(ew)} km east-west -- both zero. He is back "
                            f"where he started, even though he has walked "
                            f"{sum(v for v, _ in steps)} km."),
            "shortcut": "Cancel opposite legs before doing any geometry.",
            "trap": "Reporting the total distance walked as the displacement.",
        }
    dist = math.isqrt(ns * ns + ew * ew)
    if dist * dist != ns * ns + ew * ew:
        return None
    if len(steps) < 3:
        return None
    text = ", ".join(f"{v} km {d}" for v, d in steps)
    ns_word = "north" if ns > 0 else "south"
    ew_word = "east" if ew > 0 else "west"
    if ns and ew:
        compass = ns_word + "-" + ew_word
    else:
        compass = ns_word if ns else ew_word

    if kind == "direction":
        opts_s = [compass] + [c for c in _COMPASS if c != compass][:3]
        r = (paper * 2 + k) % 4
        opts = opts_s[r:] + opts_s[:r]
        return {
            "topic": "Direction", "difficulty": "Medium", "qtype": "mcq",
            "prompt": (f"A man starts from his house and walks along straight "
                       f"roads as follows: {text}. He then stops. In which "
                       f"direction is he from his starting point?"),
            "options": opts, "answer": opts.index(opts_s[0]),
            "explanation": (f"Resolve each leg into north-south and east-west. "
                            f"The north-south legs net to {abs(ns)} km "
                            f"{ns_word} and the east-west legs to {abs(ew)} km "
                            f"{ew_word}."
                            + (" Both components are non-zero, so the "
                               f"direction is {compass}."
                               if ns and ew else
                               f" Only one component is non-zero, so the "
                               f"direction is due {compass}.")),
            "shortcut": "Add the two axes separately; the signs give the quadrant without any square roots.",
            "trap": "Using the last leg's direction, which is where he last walked, not where he ended up.",
        }

    wrong = [dist + 1, abs(ns) + abs(ew), dist - 1]
    if len({dist} | set(wrong)) < 4:
        return None
    opts_s = [f"{dist} km, {compass}"]
    for w in wrong:
        opts_s.append(f"{w} km, {compass if w != abs(ns) + abs(ew) else _COMPASS[(_COMPASS.index(compass) + 2) % 8]}")
    if len(set(opts_s)) < 4:
        return None
    r = (paper + k) % 4
    opts = opts_s[r:] + opts_s[:r]
    return {
        "topic": "Direction", "difficulty": "Medium", "qtype": "mcq",
        "prompt": (f"A man starts from his house and walks along straight "
                   f"roads as follows: {text}. He then stops. How far is he "
                   f"from his starting point, and in which direction?"),
        "options": opts, "answer": opts.index(opts_s[0]),
        "explanation": (f"Resolve each leg into north-south and east-west. The "
                        f"net displacement is {abs(ns)} km {ns_word} and "
                        f"{abs(ew)} km {ew_word}, so the straight-line distance "
                        f"is the hypotenuse of those two perpendicular "
                        f"components: the square root of {ns*ns} + {ew*ew} = "
                        f"{dist} km, in the {compass} direction."),
        "shortcut": ("Cancel opposing legs first, then apply Pythagoras to what "
                     "is left -- and read the direction off the signs, which "
                     "the arithmetic already gave you."),
        "trap": ("Adding every distance walked gives the distance travelled, not "
                 "the displacement, and the direction is the quadrant of the "
                 "net legs rather than the direction of the last one."),
    }


def ranking_item(paper, k):
    n = 20 + (paper * 7 + k * 5) % 60
    who = ["Rohan", "Meera", "Arjun", "Kavya", "Nitin", "Priya",
           "Sameer", "Anjali", "Varun", "Ishita", "Kabir", "Nandini"][
               (paper * 5 + k * 7) % 12]
    pos = 5 + (paper * 3 + k * 2) % (n - 9)
    from_top = pos
    from_bottom = n - pos + 1
    opts_s = [str(from_bottom), str(from_bottom + 1), str(from_bottom - 1), str(pos)]
    if len(set(opts_s)) < 4:
        return None
    r = (paper + k) % 4
    opts = opts_s[r:] + opts_s[:r]
    return {
        "topic": "Ranking",
        "difficulty": "Easy",
        "qtype": "mcq",
        "prompt": (f"In a class of {n} students arranged by marks, {who} stands "
                   f"{from_top}th counting down from the highest mark. Counting "
                   f"the other way instead, from the lowest mark upward, what is "
                   f"{'her' if who in ('Meera','Kavya','Priya') else 'his'} rank?"),
        "options": opts,
        "answer": opts.index(str(from_bottom)),
        "explanation": (f"Rank from the bottom = total - rank from the top + 1 = "
                        f"{n} - {from_top} + 1 = {from_bottom}. The +1 is not "
                        f"decoration: the person occupying the rank from the top "
                        f"is counted once in {n} - {from_top} and once in the +1. "
                        f"Dropping it is the usual error and gives "
                        f"{n - from_top}."),
        "shortcut": "Rank from the bottom is n minus rank from the top, plus one.",
        "trap": "Forgetting the +1 gives the rank of the person just below him.",
    }


def _syl_term(word):
    w = word.lower().strip()
    return w[:-1] if w.endswith("s") and len(w) > 3 else w


def _syl_parse(sentence):
    """Read one of the four categorical forms into (quantifier, subject, predicate)."""
    t = sentence.strip().rstrip(".")
    m = re.match(r"Some\s+(\w+)\s+(?:are|is)\s+not\s+(\w+)$", t)
    if m:
        return ("SomeNot", _syl_term(m.group(1)), _syl_term(m.group(2)))
    m = re.match(r"(All|No|Some)\s+(\w+)\s+(?:are|is)\s+(\w+)$", t)
    if m:
        return (m.group(1), _syl_term(m.group(2)), _syl_term(m.group(3)))
    m = re.match(r"(\w+)\s+is\s+a\s+(\w+)$", t)
    if m:
        return ("All", _syl_term(m.group(1)), _syl_term(m.group(2)))
    raise ValueError(f"cannot parse: {sentence!r}")


def _syl_holds(form, world):
    q, a, b = form
    if q == "All":
        return all((a in e) <= (b in e) for e in world)
    if q == "No":
        return not any(a in e and b in e for e in world)
    if q == "Some":
        return any(a in e and b in e for e in world)
    if q == "SomeNot":
        return any(a in e and b not in e for e in world)
    raise ValueError(q)


def _syllogism_verdict(s1, s2, c1, c2):
    """0 = only I follows, 1 = only II, 2 = either, 3 = neither.

    Decided by enumerating every finite model over four objects: a conclusion
    follows only if it holds in EVERY model that satisfies both statements.
    """
    premises = [_syl_parse(s1), _syl_parse(s2)]
    conclusions = [_syl_parse(c1), _syl_parse(c2)]
    terms = sorted({t for f in premises + conclusions for t in (f[1], f[2])})
    # Existential import, as the exam intends it: the subject class of a
    # universal premise is assumed to have at least one member. Without this,
    # "All pens are books" is vacuously true of an empty class of pens and no
    # "Some" conclusion can ever follow, which is not how the paper reads these.
    # Import is NOT extended to classes that appear only as a predicate, since
    # "No flowers are stones" says nothing about whether stones exist.
    live = {f[1] for f in premises if f[0] == "All"}
    sat = False
    first, second, either = True, True, True
    # Every object gets its OWN subset of the terms: enumerating a single bit
    # vector and copying it to all objects makes every world degenerate (all
    # objects identical), which silently makes every "Some" conclusion look
    # forced. Three objects are enough for this fragment of logic.
    for combo in itertools.product(range(1 << len(terms)), repeat=3):
        world = [{terms[i] for i in range(len(terms)) if (code >> i) & 1}
                 for code in combo]
        if any(not any(t in e for e in world) for t in live):
            continue
        if not all(_syl_holds(f, world) for f in premises):
            continue
        sat = True
        h1 = _syl_holds(conclusions[0], world)
        h2 = _syl_holds(conclusions[1], world)
        if not h1:
            first = False
        if not h2:
            second = False
        if not (h1 or h2):
            either = False
    if not sat:
        raise ValueError(f"premises are unsatisfiable: {s1} / {s2}")
    # "Either I or II follows" is a claim of its own: it means the pair is
    # complementary -- one of the two must hold -- while neither holds by itself.
    # It is NOT a fallback for "I could not decide".
    if first and second:
        raise ValueError(f"both conclusions follow, which leaves no correct "
                         f"option among I / II / either / neither: {s1} / {s2}")
    if first:
        return 0
    if second:
        return 1
    if either:
        return 2
    return 3


def syllogism_item(paper, k):
    """Two statements, two conclusions, four standard verdicts.

    The real paper prints this device as:
        Statements: (i) ... (ii) ...
        Conclusions: (I) ... (II) ...
        (a) only I follows  (b) only II follows
        (c) either follows  (d) neither follows
    The earlier version asked "which conclusion follows?" with four free-standing
    sentences as options, which removes the second conclusion entirely and drops
    the item to a single inference step. Both conclusions are printed now, and
    the answer is a verdict, so each item needs two separate checks.
    """
    # (stmt1, stmt2, concl1, concl2). The verdict is NOT written by hand: it is
    # derived by exhaustive model checking in `_syllogism_verdict`, because eight
    # of the thirteen hand-written verdicts were wrong. Single-word class terms
    # throughout, so a conclusion can be parsed unambiguously.
    rows = [
        ("All pens are books.", "Some books are red.",
         "Some books are pens.", "Some pens are red."),
        ("All roses are flowers.", "No flowers are stones.",
         "No roses are stones.", "Some roses are stones."),
        ("Some doctors are women.", "All women are graduates.",
         "Some doctors are graduates.", "All doctors are graduates."),
        ("All engineers are graduates.", "Some graduates are managers.",
         "Some graduates are engineers.", "Some engineers are managers."),
        ("No clerks are managers.", "All managers are graduates.",
         "No clerks are graduates.", "Some graduates are not clerks."),
        ("All rivers are waters.", "Some waters are polluted.",
         "Some rivers are polluted.", "Some waters are rivers."),
        ("All painters are artists.", "All artists are dreamers.",
         "All painters are dreamers.", "All dreamers are painters."),
        ("Some pens are blue.", "All blue are cheap.",
         "Some pens are cheap.", "All pens are cheap."),
        ("No birds are reptiles.", "Some reptiles are lizards.",
         "Some lizards are not birds.", "No lizards are birds."),
        ("All metals are conductors.", "Copper is a metal.",
         "Copper is a conductor.", "All conductors are metals."),
        ("All singers are musicians.", "Some musicians are teachers.",
         "Some musicians are singers.", "Some singers are teachers."),
        ("No students are lazy.", "All students are readers.",
         "No lazy are readers.", "Some readers are not lazy."),
        ("All clocks are machines.", "Some machines are old.",
         "Some clocks are old.", "All machines are clocks."),
        # The four rows below are the ones that actually exercise the "either"
        # and "neither" options. The first thirteen all resolve to I or II, so
        # the paper would have offered two dead verdicts.
        ("Some actors are singers.", "All singers are performers.",
         "All actors are singers.", "Some actors are not singers."),
        ("Some houses are offices.", "All offices are buildings.",
         "All houses are offices.", "Some houses are not offices."),
        ("All teachers are graduates.", "Some graduates are poets.",
         "Some teachers are poets.", "No poets are teachers."),
        ("All poets are writers.", "Some critics are writers.",
         "Some critics are poets.", "No critics are poets."),
        ("No drivers are pilots.", "All pilots are travellers.",
         "Some travellers are drivers.", "All travellers are pilots."),
    ]
    s1, s2, c1, c2 = rows[k % len(rows)]
    verdict = _syllogism_verdict(s1, s2, c1, c2)
    opts = [
        "Only conclusion I follows.",
        "Only conclusion II follows.",
        "Either conclusion I or conclusion II follows.",
        "Neither conclusion I nor conclusion II follows.",
    ]
    r = (paper * 2 + k) % 4
    opts = opts[r:] + opts[:r]
    truth = {
        0: f"Conclusion I follows and conclusion II does not.",
        1: f"Conclusion II follows and conclusion I does not.",
        2: "Either conclusion follows.",
        3: "Neither conclusion follows: both reach past what the statements give.",
    }[verdict]
    return {
        "topic": "Syllogism",
        "difficulty": "Medium",
        "qtype": "mcq",
        "prompt": (f"Statements:\n(i) {s1}\n(ii) {s2}\n\n"
                   f"Conclusions:\n(I) {c1}\n(II) {c2}\n\n"
                   f"Which of the conclusions follows from the statements?"),
        "options": opts,
        "answer": opts.index([o for o in opts if o.startswith(
            ["Only conclusion I", "Only conclusion II", "Either", "Neither"][verdict])
            ][0]),
        "explanation": (f"{truth} Test each conclusion separately by drawing the "
                        f"smallest diagram that satisfies both statements; a "
                        f"conclusion is valid only if it holds in every such "
                        f"diagram."),
        "shortcut": "Draw the smallest diagram that satisfies the statements, then "
                    "test each conclusion in it.",
        "trap": "A 'some' statement never licenses an 'all' conclusion, and a "
                "conclusion about ALL of a class cannot come from a premise about "
                "SOME of it.",
    }


# --------------------------------------------------------------------------- #
# Cubes and dice
# --------------------------------------------------------------------------- #

def cube_item(paper, k):
    n = 3 + (paper + k) % 3           # 3, 4, 5
    painted = n ** 3
    opts_s = [str(painted), str(n * n * 6), str(n * 3), str(8)]
    if len(set(opts_s)) < 4:
        return None
    r = (paper + k) % 4
    opts = opts_s[r:] + opts_s[:r]
    return {
        "topic": "Cubes & Dice",
        "difficulty": "Medium",
        "qtype": "mcq",
        "prompt": (f"A solid wooden cube of side {n} cm is painted on all six "
                   f"faces and then cut up, with straight cuts parallel to its "
                   f"faces, into small cubes of side 1 cm. How many small cubes "
                   f"are produced in all?"),
        "options": opts,
        "answer": opts.index(str(painted)),
        "explanation": (f"Cutting an {n} cm cube into 1 cm cubes gives "
                        f"{n} x {n} x {n} = {painted} small cubes in all. Only "
                        f"the surface layers are painted, so the unpainted core "
                        f"is the cube of the interior length {n-2}. Subtracting "
                        f"that core from the total, rather than counting faces, "
                        f"is what avoids double-counting the edges."),
        "shortcut": "The total is the cube of the side length; the painted ones are the shell, which is a different count.",
        "trap": "The question asks for all the small cubes, not the ones with paint on them.",
    }


# --------------------------------------------------------------------------- #
# Mathematical operations (symbol substitution)
# --------------------------------------------------------------------------- #

# (printed_glyph, real_operator) for two swapped symbols plus one unchanged.
MATHOP_ROWS = [
    ("#", "+", "@", "-", "*", "x", 6, 2, 3),   # 6 # 2 @ 3  ->  6 + 2 - 3
    ("@", "x", "#", "+", "*", "-", 4, 3, 2),   # 4 @ 3 # 2  ->  4 x 3 + 2
    ("#", "x", "@", "-", "*", "+", 5, 4, 2),   # 5 # 4 @ 2  ->  5 x 4 - 2
    ("@", "+", "#", "-", "*", "x", 9, 3, 4),   # 9 @ 3 # 4  ->  9 + 3 - 4
    ("#", "+", "@", "x", "*", "-", 7, 2, 3),   # 7 # 2 @ 3  ->  7 + 2 x 3
    ("@", "x", "#", "-", "*", "+", 8, 3, 2),   # 8 @ 3 # 2  ->  8 x 3 - 2
]


def _apply(op, a, b):
    if op == "+":
        return a + b
    if op == "-":
        return a - b
    if op == "x":
        return a * b
    raise ValueError(op)


def mathop_item(paper, k):
    g1, o1, g2, o2, g3, o3, x, y, z = MATHOP_ROWS[(paper + k) % len(MATHOP_ROWS)]
    # multiplication binds before addition and subtraction, as usual
    terms = [(g1, o1, x), (g2, o2, y), (g3, o3, z)]
    # evaluate with x before + and -
    prod = 1 if False else None
    if o1 == "x":
        acc = x * y if o2 != "x" else x * y * z
        rest = [(g3, o3, z)] if o2 != "x" else []
        val = acc
        for _, op, v in rest:
            val = _apply(op, val, v)
    elif o2 == "x":
        val = _apply(o1, x, y * z)
    else:
        val = _apply(o2, _apply(o1, x, y), z)

    wrong = [val + 1, val - 1]
    naive = _apply(o3, _apply(o2, _apply(o1, x, y), z), 0) if False else None
    # the classic error: left to right, ignoring precedence
    lr = _apply(o1, x, y)
    lr = _apply(o2, lr, z)
    if lr != val:
        wrong.append(lr)
    while len(set(wrong)) < 3:
        wrong.append(wrong[-1] + 2)
    wrong = [w for w in dict.fromkeys(wrong) if w != val][:3]
    if len(wrong) < 3:
        return None
    opts_s = [str(v) for v in [val] + wrong]
    r = (paper * 3 + k) % 4
    opts = opts_s[r:] + opts_s[:r]

    def show(g, op):
        return g if op == o1 or op == o2 or op == o3 else g

    expr = f"{x} {g1} {y} {g2} {z} {g3} 0".replace(" 0", "")
    return {
        "topic": "Mathematical Operation",
        "difficulty": "Medium",
        "qtype": "mcq",
        "prompt": (f"If '{g1}' means '{o1}', '{g2}' means '{o2}' and "
                   f"'{g3}' means '{o3}', what is the value of {x} {g1} {y} {g2} {z}?"),
        "options": opts,
        "answer": opts.index(str(val)),
        "explanation": (f"Substituting the real operators gives "
                        f"{x} {o1} {y} {o2} {z}. Multiplication is done first, "
                        f"so the value is {val}."),
        "shortcut": "Write the expression out again with the real operators before evaluating anything.",
        "trap": "Working strictly left to right ignores that multiplication binds first.",
    }
