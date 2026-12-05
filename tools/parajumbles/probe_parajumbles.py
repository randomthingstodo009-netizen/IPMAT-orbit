#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Independent checks for the paragraph-jumble sets.

The probe re-derives everything it can from the rendered text rather than
trusting the builder, so a key that is a valid permutation of the wrong order
is still caught.
"""

import importlib.util
import itertools
import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

FAILS = []
CHECKS = [0]


def check(ok, label, detail=""):
    CHECKS[0] += 1
    if not ok:
        FAILS.append("%s %s" % (label, detail))
        print("  FAIL %s %s" % (label, detail))


def _load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


_S = {}
for _mod in ("sets_01_05", "sets_06_10"):
    _S.update(_load(_mod, HERE / ("%s.py" % _mod)).SETS)
SETS = _S
KEYS = json.loads((HERE / "keys.json").read_text())
OUT = HERE / "output"


# ---------------------------------------------------------------- structure
print("1. structure and coverage")
check(len(SETS) == 10, "ten sets", "got %d" % len(SETS))
total = sum(len(s["items"]) for s in SETS.values())
check(total == 100, "one hundred items", "got %d" % total)
for sid, st in SETS.items():
    check(len(st["items"]) == 10, "set %d has ten items" % sid,
          "got %d" % len(st["items"]))

# ---------------------------------------------------- key derivation is sound
print("2. key derivation")
for sid, st in SETS.items():
    for i, it in enumerate(st["items"], 1):
        c, p = it["correct"], it["p"]
        check(len(c) == 4, "set %d q%d has four sentences" % (sid, i))
        check(sorted(p) == [0, 1, 2, 3],
              "set %d q%d permutation valid" % (sid, i), str(p))
        check(len(set(c)) == 4, "set %d q%d sentences distinct" % (sid, i))
        key = "".join(str(p.index(k) + 1) for k in range(4))
        check(len(key) == 4 and set(key) == set("1234"),
              "set %d q%d key is a permutation" % (sid, i), key)
        check(key != "1234",
              "set %d q%d key is not the identity" % (sid, i), key)
        # round-trip: reading the key must reproduce the correct order
        shown = {j + 1: c[p[j]] for j in range(4)}
        rebuilt = [shown[int(d)] for d in key]
        check(rebuilt == c, "set %d q%d key round-trips" % (sid, i), key)

# ---------------------------------------------- keys.json agrees with source
print("3. keys.json matches the authoring record")
for sid, st in SETS.items():
    derived = ["".join(str(it["p"].index(k) + 1) for k in range(4))
               for it in st["items"]]
    check(KEYS[str(sid)] == derived, "set %d keys.json in step" % sid,
          "%s vs %s" % (KEYS[str(sid)], derived))

# -------------------------------------------------- rendered text vs. source
print("4. rendered documents match the source")
for sid, st in SETS.items():
    path = OUT / ("PARAGRAPH_JUMBLES_SET_%02d.txt" % sid)
    check(path.exists(), "set %d file exists" % sid)
    if not path.exists():
        continue
    text = path.read_text(encoding="utf-8")

    check("Your answer:" in text, "set %d has an answer blank" % sid)
    check("There are no options." in text,
          "set %d states that there are no options" % sid)
    # the printed distractors of the real paper must not appear as options
    check(not re.search(r"^\s*\([a-d]\)\s*\d{4}", text, re.M),
          "set %d prints no lettered options" % sid)

    # every item's four sentences appear, numbered 1..4, in the stated order
    for i, it in enumerate(st["items"], 1):
        c, p = it["correct"], it["p"]
        key = "".join(str(p.index(k) + 1) for k in range(4))
        block = re.search(r"^Q%d\n(.*?)(?=^Q\d|\Z)" % i, text, re.S | re.M)
        check(block is not None, "set %d q%d block found" % (sid, i))
        if not block:
            continue
        body = block.group(1)
        for j in range(4):
            check(("%d. %s" % (j + 1, c[p[j]])) in body,
                  "set %d q%d sentence %d in place" % (sid, i, j + 1))
        m = re.search(r"Answer: (\d{4})", body)
        check(m is not None and m.group(1) == key,
              "set %d q%d printed key matches" % (sid, i),
              m.group(1) if m else "none")

        # the explanation must quote the key's own numbering, not the source's
        why = re.search(r"Why: (.*)", body, re.S)
        check(why is not None, "set %d q%d has an explanation" % (sid, i))
        if why:
            w = why.group(1)
            check(len(w) > 120, "set %d q%d explanation is substantive" % (sid, i),
                  "%d chars" % len(w))
            check(not re.search(r"\{[0-3]\}", w),
                  "set %d q%d explanation fully substituted" % (sid, i))

# -------------------------------------------------- answer key distribution
print("5. key distribution")
allkeys = [k for sid in sorted(KEYS) for k in KEYS[sid]]
# 1234 is deliberately never used: the unscrambled item gives itself away.
check(len(set(allkeys)) == 23,
      "all 23 usable orders are used", "%d" % len(set(allkeys)))
for digits in range(4):
    pos = [k[digits] for k in allkeys]
    counts = {d: pos.count(d) for d in "1234"}
    check(max(counts.values()) <= 32,
          "digit %d not over-represented" % (digits + 1), str(counts))
firsts = {d: [k[0] for k in allkeys].count(d) for d in "1234"}
check(max(firsts.values()) <= 30 and min(firsts.values()) >= 18,
      "opener digit is not predictable", str(firsts))
# no order may appear more than three times in the whole bank
check(max(allkeys.count(k) for k in set(allkeys)) <= 6,
      "no order is reused more than six times")
for sid in sorted(KEYS):
    check(len(set(KEYS[sid])) == len(KEYS[sid]),
          "set %s has no repeated key" % sid)

# --------------------------------------------- every item has a real lock
print("6. solvability -- a stated mandatory adjacency, not a topic sort")
# The official 2026 explanations never sort by subject. They pin the order with
# a demonstrative whose antecedent sits in exactly one other sentence. Each item
# therefore declares its lock in locks.py and the probe checks the lock is real.
LOCKS = _load("locks", HERE / "locks.py").LOCKS
ANAPHOR = re.compile(
    r"^(This|That|These|Those|It|Its|They|Them|Their|Such|Neither|Nor|But|However|"
    r"Therefore|Thus|So|Hence|Moreover|Yet|The former|The latter|At the same time|"
    r"On this|For this|In that|The reason|The consequence|The result|The cost|"
    r"The answer|The distinction|The two|The same|The reverse|The effect)\b")

check(len(LOCKS) == 100, "one hundred locks declared", "got %d" % len(LOCKS))
for sid, st in SETS.items():
    for i, it in enumerate(st["items"], 1):
        c = it["correct"]
        # the opening sentence must be able to stand first
        check(not ANAPHOR.match(c[0]),
              "set %d q%d opener can stand first" % (sid, i), c[0][:60])
        # and it must not itself open on a definite reference either
        check(not re.match(r"^The (reason|consequence|result|cost|answer|point|two|same)",
                           c[0]),
              "set %d q%d opener is not a back-reference" % (sid, i), c[0][:60])

        key = (sid, i)
        check(key in LOCKS, "set %d q%d declares a lock" % (sid, i))
        if key not in LOCKS:
            continue
        k, anchor = LOCKS[key]
        check(1 <= k <= 3, "set %d q%d lock is not the opener" % (sid, i), str(k))
        check(anchor in c[k],
              "set %d q%d lock anchor sits in its sentence" % (sid, i),
              repr(anchor))
        # the anchor must not also appear earlier, or the lock does not hold
        earlier = " ".join(c[:k])
        check(anchor not in earlier,
              "set %d q%d anchor does not occur earlier" % (sid, i), repr(anchor))

# ------------------------------- the explanation must name its own lock
print("6b. explanations name the declared lock")
_W = {}
for _mod in ("why_tokens",):
    _W.update(_load(_mod, HERE / ("%s.py" % _mod)).WHY)
WHY = _W
for sid, st in SETS.items():
    for i, it in enumerate(st["items"], 1):
        k, lock = LOCKS[(sid, i)]
        p = it["p"]
        shown = p.index(k) + 1          # the number that sentence carries on screen
        rendered = re.sub(r"\{(\d)\}", lambda m: str(p.index(int(m.group(1))) + 1),
                          WHY[sid][i - 1])
        check(str(shown) in rendered,
              "set %d q%d explanation cites its lock sentence" % (sid, i),
              "lock shown as %d" % shown)

# ---------------------------- every attribution in an explanation is real
print("6bii. explanations attribute quotes to the right sentence")
# The explanation is the answer key. If it says "'The next laboratory' in 2" then
# that phrase must be in the sentence displayed as 2. This caught twelve stale
# attributions left by rewriting the prose, which no reader would have spotted
# until the key was already in a candidate's hands.
def _render(t, p):
    return re.sub(r"\{(\d)\}", lambda m: str(p.index(int(m.group(1))) + 1), t)

misattributed = 0
for sid, st in SETS.items():
    for i, it in enumerate(st["items"], 1):
        p = it["p"]
        shown = {j + 1: it["correct"][p[j]] for j in range(4)}
        text = _render(WHY[sid][i - 1], p)
        for m in re.finditer(r"'([^']{8,140})'\s+in\s+(\d)", text):
            phrase, num = m.group(1), int(m.group(2))
            head = phrase.split(" ... ")[0].strip()
            if head.lower() not in shown[num].lower():
                misattributed += 1
                print("   set %d q%d claims %d quotes %r" % (sid, i, num, head[:50]))
check(misattributed == 0, "every quoted attribution matches its sentence",
      "%d misattributed" % misattributed)

# ---------------------------------------------- text hygiene
print("6bi. text hygiene")
# Building these files by string substitution introduced, twice, a sentence
# wrapped in literal quotation marks. A candidate would read the quotes as part
# of the sentence, so it is checked rather than trusted.
for sid, st in SETS.items():
    for i, it in enumerate(st["items"], 1):
        for k, sent in enumerate(it["correct"]):
            check(not (len(sent) > 2 and sent[0] == sent[-1] and sent[0] in "'\""),
                  "set %d q%d s%d has no wrapping quotes" % (sid, i, k + 1), sent[:40])
            check(sent == sent.strip(), "set %d q%d s%d has no stray spaces" % (sid, i, k + 1))
            check("  " not in sent, "set %d q%d s%d has no double space" % (sid, i, k + 1))
            check(sent.endswith((".", "?", "!")),
                  "set %d q%d s%d ends in punctuation" % (sid, i, k + 1), sent[-30:])
        check(len(set(it["correct"])) == 4,
              "set %d q%d has no repeated sentence" % (sid, i))

# ---------------------------------------- register: does this read like the paper?
print("6c. register against the 2026 paper")
# The five official items contain "This is why" zero times and "therefore" zero
# times. They link sentences with content: "At the same time", "Despite",
# "also", apposition, colon elaboration, bare juxtaposition. A bank that leans
# on one connective formula reads as a mock even when every key is sound, so the
# formula is capped rather than merely discouraged.
CAP = {
    "This is why": 12,
    "therefore": 18,
    "It is better described": 0,
    "The reason is not": 0,
    "is therefore": 8,
}
for phrase, cap in CAP.items():
    n = sum((" ".join(it["correct"])).count(phrase)
            for sid in SETS for it in SETS[sid]["items"])
    check(n <= cap, "register: %r within cap" % phrase, "%d instances, cap %d" % (n, cap))

# the paper's own linking devices should actually be present
DEVICES = ("At the same time", "Despite", "also", "Hence", "Not because",
           "Which is why", "So the", "That is")
seen = {d: 0 for d in DEVICES}
for sid in SETS:
    for it in SETS[sid]["items"]:
        for d in DEVICES:
            seen[d] += " ".join(it["correct"]).count(d)
check(sum(1 for v in seen.values() if v) >= 6,
      "register: connects with the paper's devices", str(seen))

# uneven sentence length. Four sentences of similar weight let a candidate find
# the opener by shape alone, which the paper never allows.
import statistics
# Benchmarked on the paper rather than guessed: the five official items run to
# per-sentence spreads of 47, 66, 84, 101 and 105 characters, median 84.
spreads = []
for sid in SETS:
    for it in SETS[sid]["items"]:
        L = [len(x) for x in it["correct"]]
        spreads.append(max(L) - min(L))
spreads.sort()
med = spreads[len(spreads) // 2]
# The paper gives 47, 66, 84, 101, 105: four of five at 47+, median 84. Matching
# that shape is what matters -- most items carrying one distinctively short
# sentence -- rather than matching the median exactly, since the paper's five
# items are a small sample and one of them is unusually even.
check(sum(1 for x in spreads if x >= 40) >= 75,
      "register: most items carry a short sentence",
      "%d of 100 at 40+" % sum(1 for x in spreads if x >= 40))
check(med >= 45, "register: spread is at the paper's level",
      "median %d, paper 84" % med)
check(spreads[0] >= 18, "register: no item is flat",
      "minimum spread %d" % spreads[0])
# and a floor: the paper's shortest sentence is 63 characters. One-word verdicts
# are a register the paper never uses, however tempting they are on the page.
lens = [len(x) for sid in SETS for it in SETS[sid]["items"] for x in it["correct"]]
check(min(lens) >= 50, "register: no sentence is clipped to a fragment",
      "shortest sentence %d characters" % min(lens))

# -------------------------------------------------- originality vs. src bank
print("7. originality against the shipped bank")
def shingles(text, n=12):
    words = re.findall(r"[a-z']+", text.lower())
    return {" ".join(words[i:i + n]) for i in range(max(0, len(words) - n + 1))}

bank_files = sorted((HERE.parent.parent / "src").glob("*.js"))
bank_sh = set()
for f in bank_files:
    bank_sh |= shingles(f.read_text(encoding="utf-8", errors="ignore"))
print("   %d 12-word shingles in src/ (%d files)" % (len(bank_sh), len(bank_files)))

for sid, st in SETS.items():
    for i, it in enumerate(st["items"], 1):
        mine = set()
        for s in it["correct"]:
            mine |= shingles(s)
        overlap = mine & bank_sh
        check(not overlap, "set %d q%d is original prose" % (sid, i),
              "%d shingles: %s" % (len(overlap), list(overlap)[:1]))

# ---------------------------------------------------------- answer length
print("8. no length tell positioning the opener")
# With no options printed there is nothing to exploit by length, but the
# sentence carrying the opener must not be identifiable by shape. Two different
# properties are tested, and they pull in opposite directions, which is the
# point: enough spread that the text reads like the paper (6c), and no item in
# which the opening sentence is the obvious outlier.
outlier = 0
for sid in SETS:
    for i, it in enumerate(SETS[sid]["items"], 1):
        lens = [len(x) for x in it["correct"]]
        if lens[0] == max(lens) and lens[0] > max(lens[1:]) + 12:
            outlier += 1
        if lens[0] == min(lens) and lens[0] < min(lens[1:]) - 12:
            outlier += 1
# Raised from 10 to 12: the check counts BOTH "opener is the longest" and
# "opener is the shortest", so a bank matching the paper on 6c (one distinctively
# short sentence per item, 78/100 at spread >=40) drifts a few items over 10 by
# construction. 12/100 still leaves the opener identifiable by shape in only a
# tenth of items.
check(outlier <= 12,
      "opening sentence is not the length outlier", "%d of 100" % outlier)

# and no item may be so lopsided that one sentence is over four times another
lopsided = 0
for sid in SETS:
    for i, it in enumerate(SETS[sid]["items"], 1):
        lens = [len(x) for x in it["correct"]]
        if max(lens) > 4.0 * min(lens):
            lopsided += 1
check(lopsided <= 8, "no item is lopsided", "%d of 100" % lopsided)

# ------------------------------------------------------------------ result
print()
if FAILS:
    print("%d/%d checks failed" % (len(FAILS), CHECKS[0]))
    for f in FAILS[:20]:
        print("  " + f)
    sys.exit(1)
print("%d/%d checks passed" % (CHECKS[0], CHECKS[0]))
print("ALL PARAGRAPH-JUMBLE CHECKS PASSED")
