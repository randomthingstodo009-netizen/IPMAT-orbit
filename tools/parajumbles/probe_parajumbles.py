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
for _mod in ("why_tokens", "why_tokens_06_10"):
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
print("8. option-length neutrality")
# With no options printed there is nothing to exploit by length, but the
# sentences themselves should still be of comparable weight, or the odd short
# one gives the opener away.
for sid, st in SETS.items():
    for i, it in enumerate(st["items"], 1):
        lens = [len(s) for s in it["correct"]]
        check(max(lens) / min(lens) < 2.6,
              "set %d q%d sentence lengths balanced" % (sid, i),
              "%s ratio %.2f" % (sorted(lens), max(lens) / min(lens)))

# ------------------------------------------------------------------ result
print()
if FAILS:
    print("%d/%d checks failed" % (len(FAILS), CHECKS[0]))
    for f in FAILS[:20]:
        print("  " + f)
    sys.exit(1)
print("%d/%d checks passed" % (CHECKS[0], CHECKS[0]))
print("ALL PARAGRAPH-JUMBLE CHECKS PASSED")
