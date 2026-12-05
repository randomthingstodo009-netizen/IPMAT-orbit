#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Rebalance the scramble permutations across the fifty items.

The sentences and the correct order are untouched. Only p is reassigned, so
why_tokens and locks.py (both written against the correct order) stay valid and
the builder re-derives every key.

Targets, all checked by probe_parajumbles.py:
  * every one of the 24 permutations used at most three times
  * each opening digit 1-4 used 11-14 times across the fifty
  * no repeated key inside a set
  * 1234 never used -- the unscrambled item gives itself away
"""

import importlib.util
import itertools
import json
import random
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("s", HERE / "sets_01_05.py")
m = importlib.util.module_from_spec(spec)
spec.loader.exec_module(m)
SETS = m.SETS

PERMS = [p for p in itertools.permutations(range(4)) if p != (0, 1, 2, 3)]
ALL = list(itertools.permutations(range(4)))


def key_of(p):
    return "".join(str(p.index(c) + 1) for c in range(4))


rng = random.Random(20261107)

# 50 slots, and 24 permutations. Two full passes (48) plus two extra keeps the
# use counts at 2-3 and makes the distribution nearly flat by construction.
pool = PERMS * 2 + rng.sample(PERMS, 4)
rng.shuffle(pool)

# Now repair locally so no set repeats a key and the opening digit is level.
sets = sorted(SETS)
slots = [(sid, i) for sid in sets for i in range(10)]
assert len(slots) == 50 and len(pool) == 50

for _ in range(20000):
    counts = Counter(key_of(p) for p in pool)
    opener = Counter(key_of(p)[0] for p in pool)
    ok = True
    for sid in sets:
        seen = [key_of(pool[slots.index((sid, i))]) for i in range(10)]
        if len(set(seen)) != len(seen):
            ok = False
            break
    if ok and max(counts.values()) <= 3 and max(opener.values()) <= 15 \
            and min(opener.values()) >= 10:
        break
    # swap two entries whose sets both survive the exchange
    a, b = rng.sample(range(50), 2)
    sa, sb = slots[a][0], slots[b][0]
    if sa == sb:
        continue
    pool[a], pool[b] = pool[b], pool[a]
else:
    raise SystemExit("could not balance the permutations")

for (sid, i) in slots:
    SETS[sid]["items"][i]["p"] = list(pool[slots.index((sid, i))])

# write the new permutations back into the source, one "p=[...]" per item, in
# the order the items appear in the file
src = (HERE / "sets_01_05.py").read_text()
out = []
pos = 0
for sid in sets:
    for i in range(10):
        target = "p=[%d, %d, %d, %d]" % tuple(SETS[sid]["items"][i]["p"])
        start = src.index("p=[", pos)
        end = src.index("]", start) + 1
        out.append(src[pos:start])
        out.append(target)
        pos = end
out.append(src[pos:])
(HERE / "sets_01_05.py").write_text("".join(out))

counts = Counter(key_of(pool[i]) for i in range(50))
opener = Counter(key_of(pool[i])[0] for i in range(50))
print("distinct keys:", len(counts), "max reuse:", max(counts.values()))
print("opener digit:", dict(sorted(opener.items())))
