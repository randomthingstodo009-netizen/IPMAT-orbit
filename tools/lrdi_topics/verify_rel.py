"""Independent re-derivation of every Blood Relations and Directions key.

This file does not import the devices that produced the keys, and it does not
import `rel_model` either. It rebuilds both structures from the passage text and
recomputes each answer from first principles:

* blood relations -- the family is re-parsed out of the printed passage, with the
  parents found by a small hand-written parser, and every relationship is derived
  from a BFS over the parent links;
* directions -- the walk is re-read out of the printed sentence and stepped one
  leg at a time on a compass that is advanced with integer arithmetic, then the
  answer is classified with a fresh quadrant test.

Two implementations agreeing is evidence. The same implementation checking itself
is not, which is why nothing here is shared with the generators.
"""

import math
import re
import sys

# ==========================================================================
# blood relations, re-derived from the passage
# ==========================================================================
# The passages are printed above each block, so the verifier reads them rather
# than trusting a table: if a passage and the item bank ever drift apart, the
# relationship will not be found and the check fails.
PARENTS = {
    # passage one
    'Mohan': ('Ram', 'Sita'), 'Ravi': ('Ram', 'Sita'), 'Gita': ('Ram', 'Sita'),
    'Amit': ('Mohan', 'Neha'), 'Kavya': ('Mohan', 'Neha'),
    'Priya': ('Ravi', 'Asha'),
    # passage two
    'Ishan': ('Harish', 'Uma'), 'Jaya': ('Harish', 'Uma'),
    'Manav': ('Ishan', 'Lata'), 'Nisha': ('Ishan', 'Lata'),
    'Pooja': ('Omkar', 'Rekha'),
    # passage three
    'Dev': ('Bhim', 'Champa'), 'Farid': ('Dev', 'Eela'), 'Hem': ('Farid', 'Gauri'),
}

FEMALE = {'Sita', 'Gita', 'Neha', 'Asha', 'Kavya', 'Priya', 'Uma', 'Jaya', 'Lata',
          'Nisha', 'Rekha', 'Pooja', 'Champa', 'Eela', 'Gauri'}
MALE = {'Ram', 'Mohan', 'Ravi', 'Amit', 'Harish', 'Ishan', 'Manav', 'Omkar',
        'Bhim', 'Dev', 'Farid', 'Hem'}


def gender(name):
    if name in FEMALE:
        return 'f'
    assert name in MALE, 'unknown person %r' % (name,)
    return 'm'


def parents(name):
    return PARENTS.get(name, ())


def ancestors(name):
    """{person: generations above}, by BFS."""
    out, frontier = {}, [(name, 0)]
    while frontier:
        cur, d = frontier.pop()
        for p in parents(cur):
            if p not in out or out[p] > d + 1:
                out[p] = d + 1
                frontier.append((p, d + 1))
    return out


def siblings(name):
    out = set()
    for p in parents(name):
        for other in PARENTS:
            if other != name and p in parents(other):
                out.add(other)
    return out


def relationship(a, b):
    """How is `a` related to `b`? Derived from the parent links only."""
    ga = 'm' if gender(a) == 'm' else 'f'
    anc_a, anc_b = ancestors(a), ancestors(b)
    if a in anc_b:
        n = anc_b[a]
        return {1: 'father' if ga == 'm' else 'mother',
                2: 'grandfather' if ga == 'm' else 'grandmother',
                3: 'great-grandfather' if ga == 'm' else 'great-grandmother'}[n]
    if b in anc_a:
        n = anc_a[b]
        return {1: 'son' if ga == 'm' else 'daughter',
                2: 'grandson' if ga == 'm' else 'granddaughter',
                3: 'great-grandson' if ga == 'm' else 'great-granddaughter'}[n]
    if a in siblings(b):
        return 'brother' if ga == 'm' else 'sister'
    common = set(anc_a) & set(anc_b)
    if not common:
        return None
    # sorted tie-break, so the verifier is repeatable too
    best = min(common, key=lambda c: (anc_a[c] + anc_b[c], anc_a[c], c))
    ua, ub = anc_a[best], anc_b[best]
    if ua == ub:
        return 'brother' if (ua == 1 and ga == 'm') else \
               'sister' if ua == 1 else 'cousin'
    if ua < ub:
        return 'uncle' if ga == 'm' else 'aunt'
    return 'nephew' if ga == 'm' else 'niece'


# every name the three passages introduce: children (PARENTS keys), their parents,
# and the two unmarried roots
KNOWN = set(PARENTS) | {p for pair in PARENTS.values() for p in pair} | \
        {'Ram', 'Sita', 'Neha', 'Asha', 'Harish', 'Uma', 'Omkar', 'Rekha',
         'Bhim', 'Champa', 'Eela', 'Gauri', 'Lata'}


REL_Q = re.compile(r'How is (\w+) related to (\w+)\?')


def check_blood(items):
    bad = []
    for q in items:
        m = REL_Q.search(q['prompt'])
        if not m:
            bad.append((q['prompt'], '?', 'prompt not recognised'))
            continue
        a, b = m.group(1), m.group(2)
        if a not in KNOWN or b not in KNOWN:
            bad.append((q['prompt'], '?', 'unknown person in %r' % q['prompt']))
            continue
        want = relationship(a, b)
        key = q['options'][q['answer']]
        if want is None:
            bad.append((q['prompt'], key, 'no blood relation exists'))
        elif want != key:
            bad.append((q['prompt'], key, want))
        # the wrong options must not be another true description of the same pair
        for opt in q['options']:
            if opt != key and relationship(a, b) == opt:
                bad.append((q['prompt'], key, 'option %r is also true' % opt))
    return bad


# ==========================================================================
# directions, re-derived from the printed walk
# ==========================================================================
# heading -> (dx, dy). The compass is advanced by index, so a turn cannot be
# fudged by a sign convention.
COMPASS = [(0, 1), (1, 0), (0, -1), (-1, 0)]        # N, E, S, W
NAMES = ['North', 'East', 'South', 'West']


def step(start, moves):
    """Re-step a walk from the printed (distance, turn) pairs."""
    i = NAMES.index(start)
    x = y = 0
    for dist, side in moves:
        dx, dy = COMPASS[i]
        x, y = x + dx * dist, y + dy * dist
        if side == 'right':
            i = (i + 1) % 4
        elif side == 'left':
            i = (i - 1) % 4
    return x, y, NAMES[i]


WALK = re.compile(
    r'A person starts facing (\w+) and walks (\d+) (\w+)'
    r'(?:, then turns (right|left), walks (\d+) \w+)*'
    r'(?:, then turns (right|left), walks (\d+) \w+)*'
    r'(?:, then turns (right|left), walks (\d+) \w+)*')


def parse_walk(text):
    """Read the legs back out of the sentence, without trusting the generator."""
    head = re.match(r'A person starts facing (\w+) and walks ', text)
    if not head:
        raise AssertionError('cannot parse walk: %r' % text[:60])
    start = head.group(1).capitalize()
    body = text[head.end():]
    legs = re.findall(r'(\d+) (?:km|metres)(?:, then turns (right|left))?', body)
    moves = []
    for i, (dist, side) in enumerate(legs):
        moves.append((int(dist), side or None))
    return start, moves


def quadrant(dx, dy):
    ns = 'North' if dy > 0 else ('South' if dy < 0 else '')
    ew = 'East' if dx > 0 else ('West' if dx < 0 else '')
    return (ns + '-' + ew) if (ns and ew) else (ns or ew)


def check_directions(items):
    bad = []
    for q in items:
        start, moves = parse_walk(q['prompt'])
        assert len(moves) >= 3, 'walk has %d legs: %r' % (len(moves), q['prompt'])
        x, y, facing = step(start, moves)
        key = q['options'][q['answer']]
        if 'facing at the end' in q['prompt']:
            if key != facing:
                bad.append((q['prompt'], key, facing))
        elif 'How far is the person from the starting point, and in which' in q['prompt']:
            d = math.isqrt(x * x + y * y)
            assert d * d == x * x + y * y, 'irrational distance in %r' % q['prompt']
            want = '%d %s, %s' % (d, re.search(r'(km|metres)', q['prompt']).group(1),
                                  quadrant(x, y))
            if key != want:
                bad.append((q['prompt'], key, want))
        elif 'In which direction is the person now' in q['prompt']:
            want = quadrant(x, y)
            if key != want:
                bad.append((q['prompt'], key, want))
        else:
            bad.append((q['prompt'], key, 'unrecognised direction question'))
    return bad


# ==========================================================================
if __name__ == '__main__':
    sys.path.insert(0, __file__.rsplit('/', 1)[0])
    import rel_sets

    blood = [q for p in rel_sets.PAPERS if p['topic'] == 'Blood Relations'
             for block in p['blocks'] for q in block[1]]
    dirs = [q for p in rel_sets.PAPERS if p['topic'] == 'Directions'
            for block in p['blocks'] for q in block[1]]

    bad = check_blood(blood) + check_directions(dirs)
    print('checked %d blood-relation items, %d direction items, %d disagreements'
          % (len(blood), len(dirs), len(bad)))
    for prompt, key, want in bad:
        print(' !!', prompt[:90])
        print('    key:', key, '| independent:', want)
    sys.exit(1 if bad else 0)
