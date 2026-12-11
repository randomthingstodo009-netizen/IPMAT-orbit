"""Enumeration for the four seating shapes the papers set.

    row       n people in a line, all facing north (left -> right is positions 1..n)
    circle    n people round a table, facing the centre
    floor     n people on floors 1..n
    slot      n books / plays / events stacked or scheduled in slots 1..n

Each returns every arrangement satisfying the clues, so the key to every question
is a property of that whole set rather than of the one arrangement a solver
happened to build first. That distinction is the whole game in these items: "which
must be true" is true in all models, "which can be true" in at least one, and
"how many are determined" counts the people whose position never moves.

The clue language is the papers': 'A left of B' (not necessarily adjacent),
'A immediately left of B', 'A somewhere left of B with exactly k between',
'A at an end', 'A opposite B', 'A not adjacent to B'.
"""

import itertools


class Arrangement:
    def __init__(self, names, shape='row'):
        self.names = list(names)
        self.shape = shape
        # What an earlier position is *called* in this puzzle's own words. A race
        # has a finishing order, a building has floors, a shelf has a left edge.
        # Using one vocabulary for all of them produced "Divya finished ahead of
        # Ekta" in a seating row, which is simply the wrong question.
        self.vocab = {'row': 'left of', 'floor': 'above', 'slot': 'left of',
                      'circle': 'left of', 'order': 'ahead of'}.get(shape, 'left of')
        self.noun = {'row': 'seat', 'floor': 'floor', 'slot': 'position',
                     'circle': 'seat', 'order': 'place'}.get(shape, 'seat')
        self.n = len(names)
        self.clues = []          # [(fn, text)]

    # ---- clue constructors; each returns self.clues via .add -------------
    def add(self, fn, text):
        self.clues.append((fn, text))
        return self

    def pos(self, a, b):
        return self.index[a] - self.index[b]

    # ---- search ---------------------------------------------------------
    def models(self, extra=()):
        out = []
        rules = [fn for fn, _ in self.clues] + list(extra)
        for perm in itertools.permutations(self.names):
            self.index = {name: i for i, name in enumerate(perm)}
            self.perm = perm
            if all(fn(self) for fn in rules):
                out.append(perm)
        return out

    # ---- questions about the model set ---------------------------------
    def fixed(self, models, name):
        seen = {m.index(name) for m in models}
        return seen.pop() if len(seen) == 1 else None

    def arrangement_of(self, perm):
        return {name: i for i, name in enumerate(perm)}

    def determined(self, models, names):
        return [x for x in names if self.fixed(models, x) is not None]

    def must(self, models, pred):
        return bool(models) and all(pred(self.arrangement_of(m)) for m in models)

    def can(self, models, pred):
        return any(pred(self.arrangement_of(m)) for m in models)

    def count_can(self, models, preds):
        return sum(1 for p in preds if self.can(models, p))

    def count_must(self, models, preds):
        return sum(1 for p in preds if self.must(models, p))


# --------------------------------------------------------------------------
# clue builders, worded for the world they describe
# --------------------------------------------------------------------------
# The same relation reads differently in each puzzle: a race has runners ahead of
# one another, a building has people on higher floors, a shelf has subjects to the
# left. Printing row wording under a race ("Chirag sits immediately to the left of
# Dinesh, who finished second") is the sort of thing that tells a student the item
# was generated rather than written, so each builder takes the puzzle's shape and
# says it properly.
WORDS = {
    'left_of': {
        'row': '%s is somewhere to the left of %s',
        'slot': '%s is somewhere to the left of %s',
        'floor': '%s lives on a higher floor than %s',
        'order': '%s finished ahead of %s',
        'scored': '%s scored higher than %s',
        'circle': '%s is somewhere to the left of %s',
    },
    'imm_left': {
        'row': '%s sits immediately to the left of %s',
        'slot': '%s stands immediately to the left of %s',
        'floor': '%s lives on the floor immediately above %s',
        'order': '%s finished immediately ahead of %s',
        'scored': '%s was ranked immediately above %s',
        'circle': '%s sits immediately to the left of %s',
    },
    'gap': {
        'row': 'exactly %d %s between %s and %s',
        'slot': 'exactly %d %s between %s and %s',
        'floor': 'exactly %d %s between the floors of %s and %s',
        'order': 'exactly %d %s between %s and %s in the finishing order',
        'scored': 'exactly %d %s between the ranks of %s and %s',
        'circle': 'exactly %d %s between %s and %s',
    },
    'gapped_word': {'row': 'person', 'slot': 'position', 'floor': 'floor',
                    'order': 'runner', 'scored': 'colleague', 'circle': 'person'},
}


def _w(table, shape, plural=False):
    out = WORDS[table][shape]
    return out


def left_of(a, b, shape='row'):
    return (lambda A: A.index[a] < A.index[b],
            WORDS['left_of'][shape] % (a, b))


def immediately_left_of(a, b, shape='row'):
    return (lambda A: A.index[a] == A.index[b] - 1,
            WORDS['imm_left'][shape] % (a, b))


def gap_between(a, b, k, shape='row'):
    """'exactly k people between A and B', pluralised properly.

    "2 persons" reads like a form, not a question, and appending an "s" to
    "person" is exactly how that happens.
    """
    if k == 1:
        unit = {'row': 'person', 'circle': 'person', 'slot': 'position',
                'floor': 'floor', 'order': 'runner',
                'scored': 'colleague'}[shape]
    else:
        unit = {'row': 'people', 'circle': 'people', 'slot': 'positions',
                'floor': 'floors', 'order': 'runners',
                'scored': 'colleagues'}[shape]
    return (lambda A: abs(A.index[a] - A.index[b]) == k + 1,
            WORDS['gap'][shape] % (k, unit, a, b))


AT_END = {
    'row': {'left': '%s is at the left end', 'right': '%s is at the right end'},
    'slot': {'left': '%s is at the left end', 'right': '%s is at the right end'},
    'floor': {'left': '%s lives on the lowest floor',
              'right': '%s lives on the top floor'},
    'order': {'left': '%s finished first', 'right': '%s finished last'},
    'scored': {'left': '%s was ranked first', 'right': '%s was ranked last'},
    'circle': {'left': '%s is at the left end', 'right': '%s is at the right end'},
}


def at_end(a, end, shape='row'):
    if end == 'left':
        return (lambda A: A.index[a] == 0, AT_END[shape]['left'] % a)
    return (lambda A: A.index[a] == A.n - 1, AT_END[shape]['right'] % a)


def not_adjacent(a, b, shape='row'):
    text = {'row': '%s is not adjacent to %s',
            'slot': '%s is not adjacent to %s',
            'floor': '%s does not live next to %s',
            'order': '%s did not finish immediately before or after %s',
            'scored': '%s was not ranked immediately above or below %s',
            'circle': '%s is not adjacent to %s'}[shape]
    return (lambda A: abs(A.index[a] - A.index[b]) != 1, text % (a, b))


NTH = {
    'row': '%s is %s from the left end',
    'slot': '%s is %s from the left end',
    'floor': '%s lives on the %s floor',
    'order': '%s finished %s',
    'scored': '%s was ranked %s',
    'circle': '%s is %s from the left end',
}


def nth_from_left(a, k, shape='row'):
    return (lambda A: A.index[a] == k - 1, NTH[shape] % (a, ORD[k]))


def nth_from_right(a, k, shape='row'):
    return (lambda A: A.index[a] == A.n - k, NTH[shape] % (a, ORD[k]))


ORD = {1: 'first', 2: 'second', 3: 'third', 4: 'fourth', 5: 'fifth',
       6: 'sixth', 7: 'seventh', 8: 'eighth', 9: 'ninth', 10: 'tenth',
       11: 'eleventh', 12: 'twelfth'}

ORD_REV = {v: k for k, v in ORD.items()}

ORDINAL = {1: '1st', 2: '2nd', 3: '3rd', 4: '4th', 5: '5th', 6: '6th', 7: '7th',
           8: '8th', 9: '9th', 10: '10th', 11: '11th', 12: '12th', 13: '13th',
           14: '14th', 15: '15th', 16: '16th', 17: '17th', 18: '18th',
           19: '19th', 20: '20th', 21: '21st', 22: '22nd', 23: '23rd',
           24: '24th', 25: '25th', 26: '26th', 27: '27th', 28: '28th',
           29: '29th', 30: '30th', 31: '31st'}


# ---- circle --------------------------------------------------------------
def _steps_clockwise(A, a, b):
    """Seats clockwise from a to b, at a table facing the centre."""
    return (A.index[b] - A.index[a]) % A.n


def clockwise_of(a, b, k):
    return (lambda A: _steps_clockwise(A, b, a) == k,
            '%s sits %s to the right of %s' % (a, ORD[k], b))


def opposite(a, b):
    return (lambda A: (A.index[a] - A.index[b]) % A.n == A.n // 2,
            '%s sits opposite %s' % (a, b))


def circle_adjacent(a, b):
    return (lambda A: min((A.index[a] - A.index[b]) % A.n,
                          (A.index[b] - A.index[a]) % A.n) == 1,
            '%s sits immediately beside %s' % (a, b))
