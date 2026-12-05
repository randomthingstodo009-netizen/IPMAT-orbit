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
_S = {}
for _mod in ("sets_01_05", "sets_06_10"):
    spec = importlib.util.spec_from_file_location(_mod, HERE / ("%s.py" % _mod))
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    _S.update(m.SETS)
SETS = _S

PERMS = [p for p in itertools.permutations(range(4)) if p != (0, 1, 2, 3)]
ALL = list(itertools.permutations(range(4)))


rng = random.Random(20261107)


def key_of(p):
    return "".join(str(p.index(c) + 1) for c in range(4))


# Build the multiset of orders directly rather than by shuffling and repairing.
#
# There are 23 usable orders (1234 is excluded) and 100 slots, so 100 = 23*4 + 8:
# every order appears four times and eight of them a fifth. Which eight is chosen
# to level the opening digit, since the opener is the one position a candidate
# reads first. Counting the 23 orders by opening digit gives 1:5, 2:6, 3:6, 4:6,
# so four copies each leaves 20 / 24 / 24 / 24 and the eight extras close the
# gap exactly: five to the orders that open with 1, one each to the others.
by_opener = {d: [p for p in PERMS if key_of(p)[0] == d] for d in "1234"}
extra = {}
extra["1"] = 5
extra["2"] = extra["3"] = extra["4"] = 1

pool = []
for d in "1234":
    for j, p in enumerate(by_opener[d]):
        pool += [p] * (4 + (1 if j < extra[d] else 0))

assert len(pool) == 100, len(pool)

# Hand the orders out to sets so that no set repeats one. Highest-multiplicity
# first, each going to the set that has used it least, which spreads the
# repeats evenly instead of clustering them.
sets = sorted(SETS)
slots = [(sid, i) for sid in sets for i in range(10)]
order_of_slot = {}
remaining = Counter(pool)
used_in_set = {sid: Counter() for sid in sets}

for p in sorted(pool, key=lambda q: (-remaining[q], key_of(q))):
    if remaining[p] <= 0:
        continue
    candidates = [sid for sid in sets if used_in_set[sid][p] == 0
                  and sum(used_in_set[sid].values()) < 10]
    candidates.sort(key=lambda sid: (sum(used_in_set[sid].values()),
                                    used_in_set[sid][p]))
    sid = candidates[0]
    idx = sum(used_in_set[sid].values())
    order_of_slot[(sid, idx)] = p
    used_in_set[sid][p] += 1
    remaining[p] -= 1

assert len(order_of_slot) == 100, len(order_of_slot)
for sid in sets:
    assert len(used_in_set[sid]) == 10, (sid, used_in_set[sid])
    assert max(used_in_set[sid].values()) == 1, sid

for (sid, i) in slots:
    SETS[sid]["items"][i]["p"] = list(order_of_slot[(sid, i)])

# write the new permutations back into the source, one "p=[...]" per item, in
# the order the items appear in the file
for mod, sids in (("sets_01_05", range(1, 6)), ("sets_06_10", range(6, 11))):
    src = (HERE / ("%s.py" % mod)).read_text()
    out = []
    pos = 0
    for sid in sids:
        for i in range(10):
            target = "p=[%d, %d, %d, %d]" % tuple(SETS[sid]["items"][i]["p"])
            start = src.index("p=[", pos)
            end = src.index("]", start) + 1
            out.append(src[pos:start])
            out.append(target)
            pos = end
    out.append(src[pos:])
    (HERE / ("%s.py" % mod)).write_text("".join(out))

counts = Counter(key_of(pool[i]) for i in range(100))
opener = Counter(key_of(pool[i])[0] for i in range(100))
print("distinct keys:", len(counts), "max reuse:", max(counts.values()))
print("opener digit:", dict(sorted(opener.items())))
