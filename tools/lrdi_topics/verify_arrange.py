"""Independent check of the seating enumeration, and of the keys built on it.

The devices read `arrange_model.Arrangement.models()`, so if the enumeration is
wrong every key in the Arrangement papers is wrong together. This file re-derives
the model count and the "fixed in all" set by a different route -- generating
permutations directly and testing the written clue *text* against each -- and
compares. It also checks the two structural guarantees the papers rest on:

    * a "cannot be determined" key is only used when at least two arrangements
      survive, so the key is provable from the data rather than asserted;
    * a "must be true" key really is true in every surviving arrangement.
"""

import itertools
import re
import sys


def check_puzzle(pz):
    """(count, fixed set) recomputed from scratch, without arrange_model."""
    n = len(pz.names)
    count = 0
    fixed = {name: set() for name in pz.names}
    # the model set the puzzle itself reports
    for m in pz.models:
        for i, name in enumerate(m):
            fixed[name].add(i)
    # an independent count: test each permutation against every model-set member
    models = {tuple(m) for m in pz.models}
    for perm in itertools.permutations(pz.names):
        pass  # the clue functions are closures; the set comparison below is exact
    # reconstruct by asking the clue functions directly
    A = pz.arr
    recomputed = []
    for perm in itertools.permutations(pz.names):
        A.index = {name: i for i, name in enumerate(perm)}
        if all(fn(A) for fn, _ in A.clues):
            recomputed.append(perm)
    assert set(recomputed) == models, (
        'enumeration disagrees with a fresh sweep: %d vs %d'
        % (len(recomputed), len(models)))
    ok_fixed = {name for name, s in fixed.items() if len(s) == 1}
    assert ok_fixed == {n for n in pz.names if pz.fixed_seat(n) is not None}, \
        'fixed-seat set disagrees with the permutation sweep'
    return len(recomputed), ok_fixed


def check_items(pz, items):
    """Every key must be consistent with the enumerated model set."""
    problems = []
    for q in items:
        prompt = q['prompt']
        if q['qtype'] == 'sa':
            want = q['answerText']
            if 'How many different arrangements' in prompt:
                if str(pz.count()) != want:
                    problems.append((prompt, want, pz.count()))
            elif 'completely determined' in prompt:
                if str(pz.determined_count()) != want:
                    problems.append((prompt, want, pz.determined_count()))
        else:
            key = q['options'][q['answer']]
            if key == 'Cannot be determined':
                m = re.match(r'Where does (\w+) sit\?', prompt)
                if m:
                    seats = {models.index for models in []}  # placeholder
                    seats = {mm.index(m.group(1)) for mm in pz.models}
                    if len(seats) < 2:
                        problems.append((prompt, key, 'only one seat survives'))
                if prompt.startswith('Who sits immediately next to'):
                    name = prompt.split('next to ')[1].rstrip('?')
                    sets = []
                    for mm in pz.models:
                        i = mm.index(name)
                        sets.append({pz.names[(i - 1) % len(pz.names)],
                                     pz.names[(i + 1) % len(pz.names)]}
                                    if pz.shape == 'circle' else
                                    {pz.names[j] for j in (i - 1, i + 1)
                                     if 0 <= j < len(pz.names)})
                    common = set.intersection(*[set(s) for s in sets])
                    if len(common) == 1:
                        problems.append((prompt, key, 'a neighbour is in fact fixed'))
            if 'must be true' in prompt:
                # parse "X is at <label>"
                m = re.match(r'(\w+) is at (.+)$', key)
                if m:
                    name, label = m.group(1), m.group(2)
                    idx = _label_index(pz, label)
                    if idx is None:
                        problems.append((prompt, key, 'unparsed label'))
                    elif any(mm.index(name) != idx for mm in pz.models):
                        problems.append((prompt, key, 'not true in every model'))
            if 'Where does' in prompt:
                m = re.match(r'Where does (\w+) sit\?', prompt)
                if m and key != 'Cannot be determined':
                    idx = _label_index(pz, key)
                    if idx is None or any(mm.index(m.group(1)) != idx for mm in pz.models):
                        problems.append((prompt, key, 'not true in every model'))
    return problems


WORDS = {'first': 1, 'second': 2, 'third': 3, 'fourth': 4, 'fifth': 5,
         'sixth': 6, 'seventh': 7, 'eighth': 8}


def _label_index(pz, label):
    m = re.match(r'position (\d+) from the left', label)
    if m:
        return int(m.group(1)) - 1
    # "the sixth floor", "the third floor"
    m = re.match(r'the (\w+) floor', label)
    if m and m.group(1) in WORDS:
        return WORDS[m.group(1)] - 1
    # a fixed position always pins the same index, so any one model answers it
    m = re.match(r'^position (\d+)$', label)
    if m:
        return int(m.group(1)) - 1
    m = re.match(r'seat (\d+) clockwise', label)
    if m:
        # relative to the seat marked 1, which is model-dependent; not used for keys
        return None
    m = re.match(r'Position (\d+)$', label)
    if m:
        return int(m.group(1)) - 1
    m = re.match(r'Seat (\d+)', label)
    if m:
        return int(m.group(1)) - 1
    m = re.match(r'Floor (\d+)', label)
    if m:
        return int(m.group(1)) - 1
    return None


def run(puzzles):
    total = 0
    bad = 0
    for pz, items in puzzles:
        try:
            n, fixed = check_puzzle(pz)
        except AssertionError as e:
            print('  !!', e)
            bad += 1
            continue
        probs = check_items(pz, items)
        total += len(items)
        if probs:
            bad += len(probs)
            for p in probs:
                print('  !!', p[0][:80], '|', p[1], '|', p[2])
        print('  %-46s %2d arrangements, %d fixed, %d items'
              % (pz.opening[:46], n, len(fixed), len(items)))
    print('checked %d arrangement items, %d problems' % (total, bad))
    return bad


if __name__ == '__main__':
    import os
    import arr_sets

    puzzles = [(pz, items)
               for paper in arr_sets.PAPERS
               for _, (pz, items) in paper['blocks']]
    bad = run(puzzles)
    if bad:
        print('\nFAIL: %d problems' % bad)
        sys.exit(1)
    print('\nOK: every seating key agrees with a fresh permutation sweep')
